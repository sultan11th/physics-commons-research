# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4687. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T07:59:16 to 2026-12-25T12:23:18.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T07:59:16

[Instruction text removed. It starts the work on PC-4687 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T07:59:19

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md; python3 -I /TOOLS/list_issues.py PC-4687 | head -40

description:
List the folder and check public issues
````

### TOOL RESULT  2026-12-25T07:59:20

````
Fri Dec 25 07:59:19 UTC 2026
.:
total 96
drwxrwxr-x   7 user user  4096 Dec 25 07:59 .
drwxrwxr-x 530 user user 20480 Dec 25 07:57 ..
-rw-rw-r--   1 user user  4386 Dec 25 03:00 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 03:00 code
drwxrwxr-x   5 user user  4096 Dec 25 07:58 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 03:00 out
-rw-rw-r--   1 user user  3693 Dec 25 03:00 notes_plan.md
-rw-rw-r--   1 user user  5337 Dec 25 07:59 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 03:00 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Dec 25 07:59 ..
-rw-rw-r-- 1 user user    2 Dec 25 02:57 accepted_results.json
-rw-rw-r-- 1 user user 2072 Dec 25 02:57 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 02:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 02:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 03:00 .
drwxrwxr-x 7 user user 4096 Dec 25 07:59 ..
-rw-rw-r-- 1 user user 1076 Dec 25 07:59 log.md
-rw-rw-r-- 1 user user  921 Dec 25 07:59 sources.md
   49   757  4386 notes_statement.md
   52   612  3693 notes_plan.md
   68   883  5337 notes_literature.md
  309  4268 25645 total
0 issue(s) name PC-4687
````

### TOOL CALL Bash  2026-12-25T07:59:20

````
command:
cd /WORK; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-25T07:59:20

````
[setup line removed]

# Main target
Theorem. The answer is no. Already for a triangle (hence for every triangle, by affine equivalence) there is an open set of
starting points whose strip counts are (0,2,0) on the first round and (2,0,2) on the second. So |N-N'| = 2 on every transition.
For triangles the sharp bound is 2.

# What counts as settled
One nice polygon, one starting point with all iterates in open strips, and one transition with |N-N'| >= 2, checked exactly.
This is already in hand (see Probe). The statement asks "for every such polygon and every starting point", so one case suffices.

# Routes
1. Triangle by hand (best, no open step).
   - Barycentric heights d0+d1+d2=1, strips 0<d_i<2, vectors change two heights by +2 and -2: routine.
   - Write d_i = r_i+2q_i with 0<r_i<2. Then q0+q1+q2 = -s with s in {0,1,2}: routine.
   - Starting with q0=0, the counts are (|q1|,|q2|,|q1|) then (|q2|,|q1|,|q2|): routine, derived below and in the brief.
   - Since q1+q2=-s, the difference | |q1|-|q2| | is at most 2. It equals 2 exactly when s=2 and (q1,q2) is not (-1,-1): routine.
2. Exact rational computation from the literal definitions, without barycentric coordinates: done, agrees with route 1.
3. Strengthenings, to make the result more than one example:
   - A counterexample for every n >= 3 (for example by cutting tiny corners off a triangle): plausible, not checked.
   - Every nice polygon violates the bound: supported numerically, open.
   - The best constant, per n or uniform: open. Samples suggest 3 for n >= 4, but this is not proved.

# Probe
- Exact arithmetic, triangle (0,0),(1,0),(0,1), start (-7/3,5/3): signed counts (-2,0,-2) then (0,-2,0). All iterates are interior.
- Far from the triangle, start (416/21,49/36): counts 9,11,9 then 11,9,11. The second iterate of the true (inverse) outer
  billiards map gives the same six numbers. So the effect is not an artefact near the polygon.
- Random polygons, n = 3 to 20 (floating point): every polygon sampled reached at least 2. The largest value was 2 for n=3 and 3 for n >= 4.
- Regular n-gons for odd n up to 101: maximum 2 in the samples.
- Hill climbing reached 4 for n=9 in floating point. The one hit that was retested was not confirmed in exact arithmetic. Treat 4 as unverified.
- Violations are common: 10 percent of sampled starts for the regular triangle, 27 percent for the regular pentagon.

# The bar
No proof or refutation was found in the two searches made. The source only reports experiments (Schwartz, Luminy notes, Section 3.5).
Closest earlier work: Schwartz, Outer Billiards and the Pinwheel Map, arXiv 1004.3025, which defines the strips and the map.

# Open statement
"Experimentally, all the entries in S(p) lie in {-1,0,1}, but I don't know if this always happens."
Source: Schwartz, Luminy notes, Section 3.5, just after equation (10). https://www.math.brown.edu/reschwar/MathNotes/luminy.pdf

# Risks
- Violations are frequent, yet the author reports none. His program may use another convention that the text does not state.
  The next stage must check the definition once more against Sections 2.6, 3.3 and 3.5, and state the discrepancy openly.
- The core argument is short. Graders may call it simple. A general-n family or a sharp constant would add weight.
- Kite orbits on the lines y odd also reach 2 (exact arithmetic, four rational kites), so restricting to them does not explain the discrepancy.

# Problem faults
None that blocks an attempt. The entry matches the source text. The entry's type is "conjecture", but the source only
reports an experimental observation and says it is not known to hold always.
````

### TOOL CALL Bash  2026-12-25T07:59:21

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 10000 notes_literature.md

description:
Read the brief and prior-work report
````

### TOOL RESULT  2026-12-25T07:59:21

````
# Exact statement (from the problem entry)
Convex planar n-gon, no parallel sides. The strip of an edge has the edge line as one boundary and the parallel line through the
farthest vertex as its center. Order the strips cyclically by unoriented edge direction. For consecutive strips choose v such that
(a) the integer translates by v of either strip tile the plane, and (b) a line parallel to v far from the polygon meets the two strips
with no other strip in between. This fixes v up to sign. One step sends a point of the first strip to the interior of the next strip by
the unique translation mv, m an integer. Points landing on boundaries are omitted. Start in the first strip and traverse the list
twice. N and N' are |m| on the two visits of a transition. Question: must |N-N'| <= 1 for every transition, polygon and start?
Success: an exact counterexample with a proof, plus a fast independent checker.

# The bar
- Source: "Experimentally, all the entries in S(p) lie in {-1,0,1}, but I don't know if this always happens."
  (Schwartz, Luminy notes, Section 3.5, after eq. (10), where S(p) = (N_0-N_{2n}, ..., N_{2n-2}-N_{4n-2}).)
- No earlier solution in the issue index. Two web searches found none. Run one more search before release.

# Proof for triangles
Let d_i be the distance to edge line i divided by the height on that edge, so d0+d1+d2=1 and strip i is 0<d_i<2.
For the transition i to j the vector v fixes d_k (k the third index) and changes d_i, d_j by +2, -2. It is parallel to edge k. The other
diagonal of the parallelogram changes both by +2 and has direction between edges i and j, on the side that puts strip k in between.
Write d_i = r_i+2q_i, 0<r_i<2, q_i an integer. The r_i never change. From sum d_i = 1 we get sum r_i in {1,3,5}, and q0+q1+q2 = -s
with s = 0,1,2. Start in strip 0, so q0=0 and q1+q2=-s.
- Step 0 to 1: (0,q1,q2) goes to (q1,0,q2), count |q1|.
- Step 1 to 2: goes to (q1,q2,0), count |q2|.
- Step 2 to 0: goes to (0,q2,q1), count |q1|.
Round two has q1 and q2 swapped: counts |q2|,|q1|,|q2|. Then | |q1|-|q2| | <= |q1+q2| = s <= 2.
Equality 2 holds exactly when s=2 (sum r_i = 5) and (q1,q2) is not (-1,-1). Taking q1=K, q2=-K-2 gives violations arbitrarily far out.
Example: r=(5/3,5/3,5/3), q=(0,-2,0), so d=(5/3,-7/3,5/3), counts (2,0,2) then (0,2,0). The set of such starts is open.
Orientation of the list and the choice of first strip do not matter, by the symmetry of the triangle.

# Files
- code/exact.py: exact rational check from the definitions, with a comparison to true outer billiards. Output runs/exact.log.
  Start (-7/3,5/3) for triangle (0,0),(1,0),(0,1). Far start (416/21,49/36) gives 9,11,9 then 11,9,11, equal to true billiards counts.
- code/probe.py: random polygons, floating point. runs/probe.log. Max 2 for n=3, 3 for n=4,5,6,7,9,12.
- code/growth.py: regular n-gons to n=101 (max 2), random n to 20 (max 3, every polygon reaches 2). runs/growth.log.
- code/hill.py: hill climbing. runs/hill.log. Reached 4 for n=9 in floating point only.
- code/check2.py: exact retest and kites. runs/check2.log. The value 4 was NOT confirmed. Kites on y odd reach 2 exactly.
Run with /TOOLS/python3 -I (the system python3 lacks at least one of numpy, scipy, sympy).
runs/luminy.txt is the extracted text of the notes. The PDF is dl/luminy/luminy.pdf.

# Source notes
- Luminy notes: Section 2.6 strip PETs and the vectors v_k. Section 3.3 strips, lattices, pinwheel map, and the claim that far out the map
  agrees with the square of outer billiards. Section 3.5 the spectrum S(p) and the open sentence. No proof of any bound on S(p).
- arXiv 1004.3025, Section 1.2: strips and vectors V=2(w-v), stepwise pinwheel map, Theorem 1.1. No count comparison in the part read.

# Suggested order for the next stage
1. Write the triangle theorem with the sharp constant 2 and the exact description of the violating set.
2. Prove a counterexample for every n >= 3. Idea: cut tiny corners so that the new strips act almost trivially. C
[... 5704 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T07:59:23

````
command:
cd /WORK; cat input/problem.json; cat out/log.md out/sources.md; ls runs code dl dl/*; grep -n "3\.5\|3\.3\|2\.6" runs/luminy.txt | head -20; cat code/exact.py | head -120

description:
Show the problem entry, logs, and exact checker
````

### TOOL RESULT  2026-12-25T07:59:23

````
{
 "id": "PC-004687",
 "no": 4687,
 "title": "Unit bound on pinwheel strip-count differences",
 "summary": "In a geometric game that shifts points between strips around a polygon, do step counts on successive rounds differ by at most one?",
 "statement": "Take a convex planar n-gon with no parallel sides. The strip for an edge has the edge’s supporting line as one boundary and the parallel line through the farthest vertex as its center. Order these strips cyclically by their unoriented edge directions. For each consecutive pair choose a vector v as follows. The integer translates by v of either strip tile the plane with disjoint interiors, and a line parallel to v sufficiently far from the polygon meets the two strips with no other strip in between. This fixes v up to sign. One step sends a point in the first strip of the pair to the interior of the next strip by the unique translation mv with m an integer, omitting points that land on boundaries. Starting in the first strip of the list, traverse the list twice. For each transition let N and N′ be |m| on its two visits. Must |N−N′|≤1 for every transition, for every such polygon and every starting point with defined iterates?",
 "field": "nonlinear_dynamics",
 "sub": "billiards",
 "also": [
  "mathematical_physics"
 ],
 "tags": [
  "outer billiards",
  "pinwheel map",
  "piecewise isometries",
  "arithmetic graphs"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2026,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-05",
 "sources": [
  {
   "venue": "Schwartz, Luminy lecture notes",
   "year": 2026,
   "url": "https://www.math.brown.edu/reschwar/MathNotes/luminy.pdf",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Search numerically over random triangles and quadrilaterals for violations, then attempt a proof for triangles.",
 "importance_why": "It would give a precise regularity property of the pinwheel map, a tool used to study orbits in polygonal outer billiards."
}# Log
- 2026-12-25 02:57 UTC: Opened the lecture notes that pose the question. Section 3.5 leaves the bound open. No earlier solution in the public issue search.
- 2026-12-25 02:58 UTC: Simulated random polygons. Differences of 2 appear for triangles and 3 for n >= 4.
- 2026-12-25 02:59 UTC: Regular polygons up to 101 sides reach 2 in samples. Random polygons up to 20 sides reach 2 or 3.
- 2026-12-25 02:59 UTC: Exact rational check of a triangle counterexample, after fixing a crash for v parallel to a third strip. Far starts agree with true outer billiards counts.
- 2026-12-25 02:59 UTC: Hill climbing reached 4 for n=9 in floating point.
- 2026-12-25 03:00 UTC: The value 4 was not confirmed in exact arithmetic. Rational kites on the lines y odd reach 2 exactly.
- 2026-12-25 03:00 UTC: Wrote the plan. The triangle case has a short complete proof.
- 2026-12-25 07:59 UTC: Prior-work search done. No public answer to the unit bound found. A finite bound depending on the polygon is known (arXiv 1006.2782, Section 2.3, remark iii). No public issue names the problem.
# Sources opened
- R. E. Schwartz, PETs and Polygonal Outer Billiards (Luminy lecture notes). https://www.math.brown.edu/reschwar/MathNotes/luminy.pdf
  Taken: strip construction and lattices (Sections 2.6, 3.3), definition of the spectrum S(p) and the open sentence (Section 3.5).
- R. E. Schwartz, Outer Billiards and the Pinwheel Map, arXiv 1004.3025. https://arxiv.org/abs/1004.3025
  Taken: definition of the pinwheel strips, vectors and map (Section 1.2).
- R. E. Schwartz, Outer Billiards, Arithmetic Graphs, and the Octagon, arXiv 1006.2782. https://arxiv.org/abs/1006.2782
  Taken: Section 2.3, remark (iii), the bound |m_{k+n}-m_k| < C' with C' depending only on the polygon. Closest earlier result.
- Dissipative outer billiards: a case study, arXiv 1310.4724. https://arxiv.org/abs/1310.4724
  Taken: introduction, every outer billiard orbit about th
[... 5992 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:02:48

````
command:
cd /WORK; sed -n '577,640p;735,800p' runs/luminy.txt | cut -c1-150

description:
Read the source definitions
````

### TOOL RESULT  2026-12-25T08:02:48

````
2.6    PETs Constructed from Strips
                       Suppose now we have a bipartite graph which is a 2n-cycle. Suppose that to
                       the black vertices we have associated infinite strips Σ ,Σ ,,...,Σ     ⊂R2.
                                                                             0   2       2n−2
                       Weinsist that cyclically consecutive strips are not parallel.
                          For each odd index k there are two rank-1 sublattices having both strips
                       Σ    and Σ      as fundamental domains. Both choices have the form Zv
                        k−1        k+1                                                             k
                       where vk is a vector which is the difference between a pair of opposite vertices
                       of the parallelogram Π = Σ      ∩Σ .
                                              k     k−1    k+1
                          We suppose that the kth white vertex is decorated by one of these sub-
                                           k
                       lattices. So, up to 2 choices, our strips define for us a sublattice PET.
                       Quasi-Rationality: ThereisanequivalenceamongstthesesublatticePETs.
                       If A is any affine transformation, then the strips A(Σ ),...,A(Σ     ) define
                                                                              0         2n−2
                       an affinely conjugate PET provided that we make the correct choices for the
                       sublattices. We say that the PET is quasi-rational if A may be chosen so
                       that all the parallelograms considered above have integer area. This notion is
                       closely related to the notion of quasi-rationality in polygonal outer billiards.
                       Wewill discuss this in the next chapter.
                       Parallelogram Rotations: Thereisanalternate way to view these kinds of
                       PETs. Each planar parallelogram is preserved by an order 4 group of affine
                       symmetries. For the square this is just the group of rotations of the square.
                       In general, we say that the order 4 affine symmetry that rotates counter-
                       clockwise by “one click” is the fundamental rotation of the parallelogram,
                       even though it is only a rotation in the affine sense.
                          Saythataparallelogram tiling of an infinite strip Σ is a partition of Σ into
                       parallelograms which are all translates of each other. Say that a parallelogram
                       map of Σ is the piecewise affine map obtained by applying the fundamental
                       rotation to each parallelogram separately. It is a fun exercise to show that
                       PETswehaveconstructed here are compositions of n parallelogram maps of
                       the strip Σ .
                                  0
                          In the quasi-rational case, the parallelogram widths are all commensu-
                       rable, and we can scale so that they are integers. In this case, all the paral-
                       lelogram tilings are simultaneously invariant under a single translation. This
                       fact is the key to understanding quasi-rational outer billiards.
                                                            19
                           3 Polygonal Outer Billiards
                           3.1     Basic Definitions
                           Outer billiards goes back at least to B. Neumann’s short article [N]. J. Moser
                           considered outer billiardcqu as a toy model for planetery motion [M1], [M2].
                           I will concentrate on the case of polygons.
                               Polygonal outer billiards 
[... 7314 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:02:49

````
command:
cd /WORK; sed -n '801,860p;928,1010p' runs/luminy.txt | cut -c1-150; head -c 600 runs/four.json; tail -5 runs/check2.log | cut -c1-600

description:
Read the arithmetic graph section and probe logs
````

### TOOL RESULT  2026-12-25T08:02:49

````
Theorem 3.5 (Deep Equivalence) There exists a large disk K ⊂ R2,
                         centered at the origin, with the following two properties:
                             • Let p ∈ R2 be any point for which the first n iterates of ψ are defined,
                                                   n                                               ∗
                               and both p and ψ (p) are outside K. Then there is some n > 0 such
                                                ∗               ∗                            ∗ n∗
                               that the first n iterates of ψ are defined on p and (ψ ) (p) = ψ(p).
                                           2                                     ∗              ∗
                             • Let p ∈ R be any point for which the first n iterates of ψ are defined,
                                                   ∗ n∗
                               and both p and (ψ ) (p) are outside K. Then there is some n > 0 such
                                                                                                       ∗
                                                                                         n          ∗ n
                               that the first n iterates of ψ are defined on p and ψ (p) = (ψ ) (p).
                                                                   27
                  The analogous result holds for n < 0. We have stated the case n > 0 just
               for ease of exposition.
                  Theorem 3.5 says that near K the action of outer billiards and the pin-
               wheel map, though perhaps quite different from each other, is “removable”.
               Thetwodifferent dynamical systems might do very different things to a point
               once it wanders into K, but the point emerges from K in the same way for
               both systems. I like to describe this theorem intuitively as saying that “what
               happens in Las Vegas stays in Las Vegas”. The unequal behavior of the two
               systems is entirely trapped in K, and it has no impact on what happens
               outside of K.
                  Theorem 3.5 immediately implies, for instance, that ψ has an unbounded
               orbit if and only if ψ∗ has an unbounded orbit.
               3.4  Quasi-Periodic Polygons
               We call the polygon P quasi-rational if the associated sublattice PET is
               quasi-rational. Let us unpack this definition. The polygon P defines the
               strips X ,X ,... as above. We have the parallelograms Π ,Π ,... where
                     0  2                             1  3
                                   Π =X ∩X .
                                    k   k−1  k+1
               The polygon P is quasi-rational if it may be scaled so that all these par-
               allelograms have integer areas. Semi-regular and regular polygons are all
               quasi-rational, and so are polygons whose vertices have rational coordinates.
                  Here is a well-known result about polygonal outer billiards.
               Theorem 3.6 All the orbits are bounded for quasi-rational polygons.
               This result is the main result proved in 3 separate papers, namely [VS], [Ko],
               and [GS]. The essential idea in the proof is that there are certain periodic
               islands which fit together to make a “necklace” as in Figure 3.3. Each neck-
               lace surrounds the origin, and there are infinitely many necklaces of growing
               diameter. All the other orbits are trapped between consecutive necklaces,
               and this makes all the orbits bounded. Let me attempt my own proof; it
               essentially has the same idea as all the other proofs.
               Proof of Theorem 3.6: We keep the notation from the previous section.
               We think of our subl
[... 7941 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:03:21

````
command:
cd /WORK; date -u
cat > notes.md <<'E'
# Notes (session 2026-12-25, started 07:59 UTC)
KEY IDEA (complete answer): c_n = max |N-N'| over nice n-gons: c_3=2, c_4=3, c_n=4 for n>=5. And EVERY nice polygon violates 1 on positive density.
Setup: edge e_i (ccw vector), w_i=farthest vertex, T_i=area(e_i,w_i), V_i=2(b_i-a_i) antipodal diagonals rotating, V_n=-V_0,
 V_i-V_{i-1}=2 eps_i e_i (eps=+1 iff e_i on b side). F_i=cross(V_i,.) is preserved by step i. F_i-F_{i-1} at p_i is affine in height u_i in (0,1), slope 8T_i.
 x_i=u_i-1/2. kappa_i=8T_i/Area(strip0 cap strip1). D=m_0+m_n (same V_0). ||m|-|m'||<=|D|.
 Same case (eps0=eps1): D= x0-x1(1-k1)+xn(1-k0)-x_{n+1}+sum_{2..n-1} eps_i k_i x_i   (up to overall sign)
 Opposite case: D=1+x0+x1(1-k1)+xn(1-k0)+x_{n+1}+sum_{2..n-1} eps_i k_i x_i.
 Half range R=1/2[4+area(P-P)-2l0-2l1], quarter parallelogram normalised to unit square, l0,l1 = lengths of e0,e1 there. P-P in [-1,1]^2 so R<=4.
 n=4 opposite: R<=5/2. n=3: R=3/2.
Sharpness: P near unit square with tiny l0,l1 at opposite corners (hexagon, or pentagon without the third corner). n+1 from n by cutting a tiny corner
 whose new direction is outside the wedge (theta_0,theta_1): counts at that transition do not change.
EVERY polygon: some transition is opposite. u_i uniform on average over {|F_0|<rho}, so mean D -> 1. If no violation then D=1 with density 1.
 But points on two sides of a tile boundary segment (direction e_0 in strip 1) travel together, m_0 differs by 1, and D=1 for both would put the
 image segment on a line of direction e_1. Contradiction. So |D|>=2 on positive density.
TODO: numeric check of formula, exact examples n=4 (3), n=5 (4), n=6 (4), write proof.
E
cat > code/fast.py <<'E'
import numpy as np, sys, functools
cr=lambda a,b:a[0]*b[1]-a[1]*b[0]
def setup(P):
    n=len(P);S=[]
    for i in range(n):
        A=P[i];e=P[(i+1)%n]-A
        h=[cr(e,q-A) for q in P]; k=int(np.argmax(h)); e2=-e if (e[1]<0 or (e[1]==0 and e[0]<0)) else e
        S.append((np.arctan2(e2[1],e2[0])%np.pi,e,A,2*h[k],k,i))
    S.sort(key=lambda s:s[0]); return S
def vecs(S):
    n=len(S);V=[]
    for i in range(n):
        s,t=S[i],S[(i+1)%n]; th0=s[0]; w=(t[0]-s[0])%np.pi
        for sg in (1,-1):
            M=np.array([[-s[1][1],s[1][0]],[-t[1][1],t[1][0]]]); v=np.linalg.solve(M,[s[3],sg*t[3]])
            if not (0<(np.arctan2(v[1],v[0])-th0)%np.pi<w): V.append((v,sg)); break
    return V
def run(P,X,start=0):
    S=setup(P);S=S[start:]+S[:start];V=vecs(S);n=len(P);M=[];U=[];x=X.copy()
    H=lambda s,x:(s[1][0]*(x[1]-s[2][1])-s[1][1]*(x[0]-s[2][0]))/s[3]
    u=H(S[0],x);U.append(u)
    for k in range(2*n):
        t=S[(k+1)%n];h=H(t,x);v,sg=V[k%n];m=-np.floor(h)*sg;x=x+np.outer(v,m);M.append(m);U.append(H(t,x))
    return S,V,np.array(M),np.array(U)
def starts(P,start,N,rng,R):
    S=setup(P);S=S[start:]+S[:start];s=S[0];e=s[1];L=np.hypot(*e);d=e/L;nn=np.array([-d[1],d[0]])
    return s[2][:,None]+np.outer(d,rng.uniform(-R,R,N))+np.outer(nn,rng.uniform(0,1,N)*s[3]/L)
def kap(P):
    S=setup(P);n=len(S);out=[]
    return S
if __name__=="__main__":
    n=int(sys.argv[1]);rng=np.random.default_rng(int(sys.argv[2]));best=0
    for it in range(int(sys.argv[3])):
        l=10**rng.uniform(-2.5,-.3,2);e=10**rng.uniform(-3,-.7,6)
        if n==4: l[0]=1-l[0]; P=[(1-l[0],0),(1,0),(0,1),(0,1-l[1])]
        if n==5: P=[(1-l[0],0),(1,0),(1-e[0],1-e[1]),(0,1),(0,1-l[1])]
        if n==6: P=[(1-l[0],0),(1,0),(1-e[0],1-e[1]),(0,1),(0,1-l[1]),(e[2],e[3])]
        P=np.array(P,float)
        c=[cr(P[(i+1)%n]-P[i],P[(i+2)%n]-P[(i+1)%n]) for i in range(n)]
        if min(c)<=0: continue
        S=setup(P)
        # first strip horizontal edge index 0 -> list start
        j=[k for k in range(n) if S[k][5]==0][0]
        X=starts(P,j,400000,rng,60)
        S,V,M,U=run(P,X,j); D=np.abs(M[0]+M[n]);D2=np.abs(np.abs(M[0])-np.abs(M[n]));q=D2.max()
        if q>best: best=q;k=int(np.argmax(D2));print(n,it,q,int((D2==q).sum()),P.tolist(),X[:,k].tolist(),M[:,k].astype(int).tolist(),flush=True)
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for n in 4 5 6; do for s in 1 2 3 4 5; do timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1 & done; done; wait; tail -qn1 runs/fast_*.log | cut -c1-420

description:
Save key ideas, write a fast search, and run it on 15 cores

timeout:
500000
````

### TOOL RESULT  2026-12-25T08:04:47

````
Fri Dec 25 08:03:21 UTC 2026
[1]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[3]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[4]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[5]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[2]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[6]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[7]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[8]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[9]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[10]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[11]   Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[14]-  Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[15]+  Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[12]-  Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
[13]+  Done                    timeout 400 $PY -I code/fast.py $n $s 1000 > runs/fast_$n.$s.log 2>&1
4 1 3.0 279 [[0.11692916534465181, 0.0], [1.0, 0.0], [0.0, 1.0], [0.0, 0.9655802292121632]] [43.977209716227655, 1.6813085938525194] [21, -4, -26, 25, -24, 3, 25, -27]
4 1 3.0 147 [[0.2165260965222482, 0.0], [1.0, 0.0], [0.0, 1.0], [0.0, 0.9612397589909214]] [35.61381743305348, 1.8926978820945926] [17, -6, -24, 23, -20, 5, 23, -25]
4 2 3.0 24 [[0.04430036509233304, 0.0], [1.0, 0.0], [0.0, 1.0], [0.0, 0.9773123319929448]] [41.99008988577301, 1.6174042909078752] [20, -2, -23, 22, -23, 1, 22, -24]
4 0 3.0 9 [[0.3755981394205836, 0.0], [1.0, 0.0], [0.0, 1.0], [0.0, 0.9578380570576547]] [11.943341932061054, 1.9955596091339975] [5, -5, -11, 10, -8, 4, 10, -12]
4 0 3.0 4 [[0.18664073335775544, 0.0], [1.0, 0.0], [0.0, 1.0], [0.0, 0.8105608495543967]] [-28.099012696620832, 1.9477516253636553] [-15, 3, 15, -17, 12, -4, -16, 15]
5 43 4.0 21 [[0.9192268730856517, 0.0], [1.0, 0.0], [0.9866409919572144, 0.9688166587359628], [0.0, 1.0], [0.0, 0.9900480445498128]] [-40.40847532153133, 1.983283128877467] [-21, -1, -19, 19, -2, 17, -1, 17, -19, 0]
5 68 4.0 12 [[0.9648347876420228, 0.0], [1.0, 0.0], [0.9286451124051257, 0.9713607899965263], [0.0, 1.0], [0.0, 0.9950146750300849]] [-38.04941372681333, 1.9425947157114103] [-20, 0, -20, 19, -2, 16, -2, 18, -19, 0]
5 54 4.0 1 [[0.939993990224765, 0.0], [1.0, 0.0], [0.9721424830525265, 0.9265326669037152], [0.0, 1.0], [0.0, 0.9805941181746789]] [-16.253323149706837, 1.9287188247302798] [-9, -1, -8, 7, -2, 5, -1, 6, -7, 0]
5 119 4.0 2 [[0.9864444415110255, 0.0], [1.0, 0.0], [0.94291365699826, 0.9851706438642118], [0.0, 1.0], [0.0, 0.9396265283469398]] [51.97561481550618, 1.9997981260616267] [25, -3, 28, -28, -1, -29, 1, -30, 28, -1]
5 87 4.0 3 [[0.9503813203386431, 0.0], [1.0, 0.0], [0.9904722030806586, 0.9772172024003573], [0.0, 1.0], [0.0, 0.9924974355438555]] [-58.01332129198857, 1.9936262588071985] [-30, -1, -28, 28, -2, 26, -1, 26, -28, 0]
6 1 4.0 76 [[0.8830708346553482, 0.0], [1.0, 0.0], [0.9929838759143119, 0.9175497652440731], [0.0, 1.0], [0.0, 0.9655802292121632], [0.07257667478173387, 0.011369723173064835]] [-44.616735561196414, 1.9806480697868587] [-23, -1, -2, 21, -2, 1, 19, -1, 1, -21, 1, 0]
6 0 4.0 2 [[0.9881000072898072, 0.0], [1.0, 0.0], [0.925403370812388, 0.9983729283916303], [0.0, 1.0], [0.0, 0.9856556618208708], [0.024001103498346794, 0.047390273123392786]] [21.418551196020452, 1.9992631338923932] [10, -1, -1, 12, -1, -1, -14, 0, 0, -14, 0, -1]
6 2 4.0 213 [[0.955699634907667,
[... 768 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:06:37

````
command:
cd /WORK; 
cat >> notes.md <<'E'
08:15 UTC: numerics confirm: n=4 reaches 3, n=5 and 6 reach 4 (runs/fast_*.log, code/fast.py).
CLEAN FORM (theta_{i+n}=theta_i+pi, eps_{i+n}=-eps_i, V_i=2(b_i-a_i), V_{i+n}=-V_i, p_{i+1}=p_i+m_iV_i, D=m_0-m_n, h_i=2T_i, A=Area(Pi)/4, k_i=h_i/A):
 D=(eps0-eps1)/2+eps0 x0+eps0(1-k0)x_n-eps1(1-k1)x_1-eps1 x_{n+1}+sum_{2}^{n-1} eps_i k_i x_i.  sum h_i=area(P-P)<=4A.
 Positive density proof: fix the case where the last cut (H_0 at p_{n-1}) is parallel to the segment H_0=k: then x_n also jumps by -1, and
 jump of (D-1) = -1-(1-k0)+dx_{n+1} <= -2c <0, since frac stays in [c,1-c] on a good box. Otherwise the jump is -1+O(delta).
E
cat > code/nice.py <<'E'
import sys,numpy as np,itertools
sys.path.insert(0,sys.argv[1]);from fast import *
n=int(sys.argv[2]);seed=int(sys.argv[3]);K=int(sys.argv[4]);tgt={4:3,5:4,6:4}[n];rng=np.random.default_rng(seed)
for it in range(K):
    q=int(rng.choice([8,10,12,16,20,24,30,32,40])); r=lambda hi:int(rng.integers(1,max(2,int(q*hi)+1)))
    if n==4: P=[(r(.4),0),(q,0),(0,q),(0,q-r(.2))]
    if n==5: P=[(q-r(.2),0),(q,0),(q-r(.2),q-r(.2)),(0,q),(0,q-r(.2))]
    if n==6: P=[(q-r(.2),0),(q,0),(q-r(.2),q-r(.2)),(0,q),(0,q-r(.2)),(r(.2),r(.2))]
    P=np.array(P,float);E=[P[(i+1)%n]-P[i] for i in range(n)]
    if min(cr(E[i],E[(i+1)%n]) for i in range(n))<=0 or any(cr(E[i],E[j])==0 for i in range(n) for j in range(i)): continue
    S=setup(P);j=[k for k in range(n) if S[k][5]==0][0]
    X=starts(P,j,150000,rng,8*q)
    S,V,M,U=run(P,X,j);D2=np.abs(np.abs(M[0])-np.abs(M[n]));g=(D2>=tgt)&(np.minimum(U,1-U).min(0)>1e-3)
    if g.any():
        w=np.where(g)[0];k=w[np.argmin(np.abs(M[:,w]).sum(0))];print(q,int(g.sum()),int(np.abs(M[:,k]).sum()),P.astype(int).tolist(),X[:,k].round(4).tolist(),float(np.minimum(U,1-U).min(0)[k].round(4)),M[:,k].astype(int).tolist(),flush=True)
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
for n in 4 5 6; do for s in 1 2 3 4 5 6 7 8; do timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1 & done; done; wait
for n in 4 5 6; do echo n=$n; cat runs/nice_$n.*.log | wc -l; cat runs/nice_$n.*.log | sort -k1n -k3n | head -5; echo; cat runs/nice_$n.*.log | sort -k2nr | head -2; done

description:
Search small integer polygons attaining the maxima, 24 processes, one minute

timeout:
100000
````

### TOOL RESULT  2026-12-25T08:07:37

````
[1]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[4]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[2]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[3]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[5]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[6]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[11]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[12]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[13]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[15]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[23]-  Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[7]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[16]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[8]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[9]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[10]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[14]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[17]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[18]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[19]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[20]   Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[22]-  Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[24]+  Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
[21]+  Exit 124                timeout 60 $PY code/nice.py code $n $s 5000 > runs/nice_$n.$s.log 2>&1
n=4
5619
10 20 17 [[4, 0], [10, 0], [0, 10], [0, 9]] [19.7869, 19.1718] 0.0107 [0, -2, -3, 2, -3, 1, 2, -4]
10 24 17 [[4, 0], [10, 0], [0, 10], [0, 9]] [19.7763, 19.3864] 0.0112 [0, -2, -3, 2, -3, 1, 2, -4]
10 25 17 [[4, 0], [10, 0], [0, 10], [0, 9]] [19.6582, 19.6329] 0.0171 [0, -2, -3, 2, -3, 1, 2, -4]
10 25 17 [[4, 0], [10, 0], [0, 10], [0, 9]] [19.6699, 18.8568] 0.0042 [0, -2, -3, 2, -3, 1, 2, -4]
10 25 17 [[4, 0], [10, 0], [0, 10], [0, 9]] [19.8619, 19.7667] 0.0069 [0, -2, -3, 2, -3, 1, 2, -4]

32 153 35 [[6, 0], [32, 0], [0, 32], [0, 28]] [249.9067, 59.4025] 0.0252 [3, -2, -6, 5, -6, 1, 5, -7]
40 152 29 [[9, 0], [40, 0], [0, 40], [0, 35]] [235.7348, 76.635] 0.0283 [2, -2, -5, 4, -5, 1, 4, -6]
n=5
14
24 13 32 [[23, 0], [24, 0], [21, 22], [0, 24], [0, 21]] [143.5828, 47.5433] 0.0087 [2, -2, 4, -5, -1, -6, 0, -6, 5, -1]
24 13 32 [[23, 0], [24, 0], [21, 22], [0, 24], [0, 21]] [143.7325, 47.8395] 0.0033 [2, -2, 4, -5, -1, -6, 0, -6, 5, -1]
24 14 32 [[23, 0], [24, 0], [21, 22], [0, 24], [0, 21]] [143.4244, 47.5081] 0.0093 [2, -2, 4, -5, -1, -6, 0, -6, 5, -1]
24 5 32 [[23, 0], [24, 0], [21, 22], [0, 24], [0, 21]] [142.7671, 47.7902] 0.0024 [2, -2, 4, -5, -1, -6, 0, -6, 5, -1]
24 7 32 [[23, 0], [24, 0], [21, 22], [0, 24], [0, 21]] [143.7044, 47.6861] 0.0062 [2, -2, 4, -5, -1, -6, 0, -6, 5, -1]

24 14 32 [[23, 0], [24, 0], [21, 22], [0, 24], [0, 21]] [143.4244, 47.5081] 0.0093 [2, -2, 4, -5, -1, -6, 0, -6, 5, -1]
24 13 32 [[23, 0], [24, 0], [21, 22], [0, 24], [0, 21]] [143.5828, 47.5433] 0.0087 [2, -2, 4, -5, -1, -6, 0, -6, 5, -1]
n=6
285
[... 940 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:08:50

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Exact checker (standard library only, all arithmetic in Fraction). Run: python3 -I verify.py
The pinwheel step is coded from the wording of the question: strips from edges, the vector v from
condition (a) both strips tiled by Zv, (b) order of crossing of a far line parallel to v.
The formulas of proof.md are tested against this code, they are never used by it."""
import json, os, random, sys
from fractions import Fraction as F
from functools import cmp_to_key
from math import floor

def cr(a, b): return a[0]*b[1] - a[1]*b[0]
def sub(a, b): return (a[0]-b[0], a[1]-b[1])

class Undefined(Exception): pass

class Pin:
    """Pinwheel data of a convex polygon P (counterclockwise vertex list)."""
    def __init__(s, P):
        s.P = P = [(F(x), F(y)) for x, y in P]; n = s.n = len(P)
        E = [sub(P[(i+1) % n], P[i]) for i in range(n)]
        for i in range(n):
            # strict convexity and no parallel sides, from the definition
            assert all(cr(E[i], sub(q, P[i])) > 0 for k, q in enumerate(P) if k not in (i, (i+1) % n)), "not convex"
            assert all(cr(E[i], E[j]) != 0 for j in range(i)), "parallel sides"
        S = []
        for i in range(n):
            hs = [cr(E[i], sub(q, P[i])) for q in P]; h = max(hs)
            assert hs.count(h) == 1
            d = E[i] if (E[i][1] > 0 or (E[i][1] == 0 and E[i][0] > 0)) else (-E[i][0], -E[i][1])
            # strip: 0 < H < 1 with H(x) = cr(E, x-tail)/(2h). H=0 is the edge line, H=1/2 passes through the farthest vertex.
            S.append(dict(edge=i, E=E[i], tail=P[i], h=h, d=d, far=P[hs.index(h)]))
        S.sort(key=cmp_to_key(lambda a, b: -1 if cr(a['d'], b['d']) > 0 else 1))
        s.S = S; s.V = [s.vector(i) for i in range(n)]
    def H(s, i, x): t = s.S[i % s.n]; return cr(t['E'], sub(x, t['tail']))/(2*t['h'])
    def L(s, i, v): t = s.S[i % s.n]; return cr(t['E'], v)/(2*t['h'])
    def consecutive(s, i, j, v, c):
        """Does the line {x : cr(v,x)=c} meet strips i and j with no other strip in between?"""
        q = (-v[1]*c/(v[0]**2+v[1]**2), v[0]*c/(v[0]**2+v[1]**2)); iv = {}
        for k in range(s.n):
            l = s.L(k, v)
            if l != 0:                       # parameter interval of the line q+t v inside strip k
                a = -s.H(k, q)/l; b = (1-s.H(k, q))/l; iv[k] = (min(a, b), max(a, b))
            else: assert not 0 <= s.H(k, q) <= 1, "line not far enough"
        o = sorted(iv, key=lambda k: iv[k])
        assert all(iv[a][1] < iv[b][0] for a, b in zip(o, o[1:])), "line not far enough"
        return abs(o.index(i) - o.index(j)) == 1
    def vector(s, i):
        j = (i+1) % s.n; a, b = s.S[i], s.S[j]; good = []; D = cr(a['E'], b['E'])
        size = max(abs(c) for q in s.P for c in q) + 1
        for sg in (1, -1):                   # Zv tiles by strip k exactly when |L_k(v)| = 1
            r1, r2 = 2*a['h'], sg*2*b['h']
            v = ((r1*b['E'][0]-r2*a['E'][0])/D, (r1*b['E'][1]-r2*a['E'][1])/D)
            assert s.L(i, v) == 1 and s.L(j, v) == sg
            t = {s.consecutive(i, j, v, sgn*c*size**2) for c in (10**15, 10**24) for sgn in (1, -1)}
            assert len(t) == 1
            if t.pop(): good.append(v)
        assert len(good) == 1, "vector not unique"
        return good[0]
    def run(s, p, first=0, steps=None):
        """signed integers m and the points, along the list started at strip `first`, traversed twice"""
        p = (F(p[0]), F(p[1])); n = s.n; m = []; pts = [p]
        if not 0 < s.H(first, p) < 1: raise Undefined
        for k in range(2*n if steps is None else steps):
            i = (first+k) % n; v = s.V[i]; h = s.H(i+1, p)
            if h.denominator == 1: raise Undefined
            t = -floor(h)*s.L(i+1, v); p = (p[0]+t*v[0], p[1]+t*v[1])
            assert t.denominator == 1 and 0 < s.H(i+1, p) < 1
            m.append(int(t)); pts.append(p)
        return m, pts
    def random_start(s, rng, first=0, reach=12, den=9973):
        t = s.S[first]; e = t['E']; l2 = e[0]**2+e[1]**2; nn = (-e[1]/l2*2*t['h'], e[0]/l2*2*t['h'])
        a = F(rng.randint(-reach*den, reach*den), den)*max(1, 2*t['h']/l2); b = F(rng.randint(1, den-1), den)
        return (t['tail'][0]+a*e[0]+b*nn[0], t['tail'][1]+a*e[1]+b*nn[1])

def diffs(m):
    n = len(m)//2; return [abs(abs(m[k])-abs(m[k+n])) for k in range(n)]

def random_polygon(rng, n, size=60):
    """integer points on random convex position: hull of random points, retried until it is a nice n-gon"""
    while True:
        k = rng.choice([n, n+1, n+3, 3*n, 8*n]); a, b, c, d = [rng.randint(-3, 3) for _ in range(4)]
        if a*d-b*c == 0: continue
        pts = set()
        while len(pts) < k:
            x, y = rng.randint(-size, size), rng.randint(-size, size)
            if n < 6 or size*size*.6 < x*x+y*y <= size*size: pts.add((a*x+b*y, c*x+d*y))
        pts = sorted(pts); low = []; up = []
        for ch, seq in ((low, pts), (up, pts[::-1])):
            for q in seq:
                while len(ch) > 1 and cr(sub(ch[-1], ch[-2]), sub(q, ch[-1])) <= 0: ch.pop()
                ch.append(q)
        P = low[:-1]+up[:-1]
        if len(P) != n: continue
        try: return Pin(P)
        except AssertionError as e:
            if str(e) not in ("parallel sides", "not convex"): raise

# ---- the statements of proof.md, evaluated exactly -------------------------------------------------------------
def structure(Q, first):
    """eps_i, a_i, b_i, h_i for i=0..n+1 along the extended list started at strip `first`"""
    n = Q.n; eps = []; h = []; a = []; b = []; far = []
    for k in range(n+2):
        w = (first+k)//n; t = Q.S[(first+k) % n]; d = t['d'] if w % 2 == 0 else (-t['d'][0], -t['d'][1])
        eps.append(1 if t['E'][0]*d[0]+t['E'][1]*d[1] > 0 else -1); h.append(t['h']); far.append(t['far'])
        head = (t['tail'][0]+t['E'][0], t['tail'][1]+t['E'][1])
        if eps[-1] == 1: b.append(head); a.append(t['far'])
        else: a.append(head); b.append(t['far'])
    return eps, a, b, h

def area(P): return sum(cr(P[i], P[(i+1) % len(P)]) for i in range(len(P)))/2
def area_PP(P):
    pts = sorted({sub(p, q) for p in P for q in P}); low = []; up = []
    for ch, seq in ((low, pts), (up, pts[::-1])):
        for q in seq:
            while len(ch) > 1 and cr(sub(ch[-1], ch[-2]), sub(q, ch[-1])) <= 0: ch.pop()
            ch.append(q)
    return area(low[:-1]+up[:-1])

def quarter(Q, first):
    """A = a quarter of the area of (strip first) cap (strip first+1)"""
    s, t = Q.S[first % Q.n], Q.S[(first+1) % Q.n]
    return s['h']*t['h']/abs(cr(s['E'], t['E']))

def check_identity(Q, p, first, sabotage=False):
    n = Q.n; m, pts = Q.run(p, first); eps, a, b, h = structure(Q, first); A = quarter(Q, first)
    # signs of the extended vectors V_i = 2(b_i-a_i): recover the signed integers of proof.md
    sg = []
    for k in (0, n):
        V = (2*(b[k][0]-a[k][0]), 2*(b[k][1]-a[k][1])); v = Q.V[first % n]
        assert V in (v, (-v[0], -v[1])), "Lemma 1 fails"
        sg.append(1 if V == v else -1)
    D = m[0]*sg[0] - m[n]*sg[1]
    x = [Q.H(first+k, pts[k]) - F(1, 2) for k in range(n+2)]; ka = [t/A for t in h]
    rhs = F(eps[0]-eps[1], 2) + eps[0]*x[0] + eps[0]*(1-ka[0])*x[n] - eps[1]*(1-ka[1])*x[1] - eps[1]*x[n+1]
    rhs += sum(eps[k]*ka[k]*x[k] for k in range(2, n))
    if sabotage: rhs -= F(eps[0]-eps[1], 2)      # negative control: constant term dropped
    R = (2 + (1-ka[0]) + (1-ka[1]) + sum(ka[2:n]))/2
    return D, rhs, abs(abs(m[0])-abs(m[n])), eps[0] != eps[1], R, ka

def claim1(rng):
    cnt = 0; ctrl = 0; top = {}
    for n in range(3, 10):
        for _ in range(12):
            Q = random_polygon(rng, n); pp = area_PP(Q.P)
            assert sum(t['h'] for t in Q.S) == pp                       # Lemma 4(i)
            for first in range(n):
                got = 0
                while got < 3:
                    p = Q.random_start(rng, first)
                    try: D, rhs, df, opp, R, ka = check_identity(Q, p, first)
                    except Undefined: continue
                    got += 1; cnt += 1
                    if D != rhs or df > abs(D): return False, "identity fails"
                    if not (ka[0] <= 1 and ka[1] <= 1 and pp <= 4*quarter(Q, first) and R < 4): return False, "Lemma 4 fails"
                    if n == 3 and not (opp and R == F(3, 2)): return False, "n=3"
                    if n == 4 and opp and R > F(5, 2): return False, "n=4"
                    if not abs(D) < R + (1 if opp else 0): return False, "bound"
                    top[n] = max(top.get(n, 0), df)
                    if opp: ctrl += check_identity(Q, p, first, True)[1] != D
    ok = ctrl > 0 and all(v <= {3: 2, 4: 3}.get(n, 4) for n, v in top.items())
    return ok, f"difference identity and the bounds exact on {cnt} random (polygon, transition, start) triples, " \
               f"sabotaged identity rejected {ctrl} times"

def check_cert(c):
    """returns the difference at the first transition and the counts"""
    Q = Pin([tuple(map(F, v)) for v in c['P']]); m, pts = Q.run(tuple(map(F, c['p'])), c['first'])
    return Q, m, pts, diffs(m)

def cert_claim(certs, ns, value):
    out = []
    for n in ns:
        L = [c for c in certs if c['n'] == n]
        if not L: return False, f"no certificate for n={n}"
        for c in L:
            Q, m, pts, d = check_cert(c)
            if Q.n != n or d[0] != value or max(d) != value or [abs(t) for t in m] != c['counts']: return False, f"n={n} fails"
        out.append(n)
    return True, out

def f_back(P, x):
    """outer billiards map and its inverse as a pair"""
    r = [None, None]
    for v in P:
        d = sub(v, x); s = [cr(d, sub(q, x)) for q in P if q != v]
        if all(t > 0 for t in s): r[0] = (2*v[0]-x[0], 2*v[1]-x[1])
        if all(t < 0 for t in s): r[1] = (2*v[0]-x[0], 2*v[1]-x[1])
    if None in r: raise Undefined
    return r

def billiard_counts(P, pts, m):
    for w in (0, 1):
        x = pts[0]; ok = True; out = []
        for k, t in enumerate(m):
            c = 0
            while x != pts[k+1] and c <= abs(t): x = f_back(P, f_back(P, x)[w])[w]; c += 1
            if x != pts[k+1]: ok = False; break
            out.append(c)
        if ok: return out
    return None

def main():
    rng = random.Random(4687); here = os.path.dirname(os.path.abspath(__file__)); allok = True
    certs = json.load(open(os.path.join(here, 'certificates.json')))
    near = [c for c in certs if c['kind'] == 'max']; far = [c for c in certs if c['kind'] == 'far']
    def say(k, ok, msg):
        nonlocal allok; allok &= bool(ok); print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {msg}", flush=True)
    ok, msg = claim1(rng); say(1, ok, msg)
    ok, msg = cert_claim(near, [3], 2); say(2, ok, "triangle with difference 2 (upper bound 2: proof.md, tested in claim 1)" if ok else msg)
    ok, msg = cert_claim(near, [4], 3); say(3, ok, "quadrilateral with difference 3 (upper bound 3: proof.md, tested in claim 1)" if ok else msg)
    ok, msg = cert_claim(near, range(5, 13), 4); say(4, ok, f"difference 4 for n = {msg} (all n >= 5 and the upper bound 4: proof.md)" if ok else msg)
    # claim 5: every polygon violates. Test on random polygons and all choices of the first strip.
    tot = 0; bad = 0; hit = 0; runs = 0
    for n in range(3, 13):
        for _ in range(10):
            Q = random_polygon(rng, n); first = rng.randrange(n); found = False; tot += 1
            for _ in range(3000):
                try: m, _p = Q.run(Q.random_start(rng, first, 40), first)
                except Undefined: continue
                runs += 1
                if max(diffs(m)) >= 2: found = True; break
            bad += not found
    say(5, bad == 0, f"a start with difference at least 2 found exactly for {tot-bad} of {tot} random polygons, n = 3..12 ({runs} starts used, proof in proof.md)")
    ok = len(far) >= 3; txt = []
    for c in far:
        Q, m, pts, d = check_cert(c); b = billiard_counts(Q.P, pts, m)
        ok &= b == [abs(t) for t in m] and d[0] == {3: 2, 4: 3}.get(Q.n, 4); txt.append(f"n={Q.n}: {b[0]} and {b[Q.n]}" if b else "mismatch")
    say(6, ok, "far starts, counts equal those of the squared outer billiards map, first transition " + ", ".join(txt))
    # negative controls
    c = next(c for c in near if c['n'] == 5); Q = Pin([tuple(map(F, v)) for v in c['P']]); q = Q.S[c['first']]['tail']
    inner = tuple(sum(v[k] for v in Q.P)/5 for k in (0, 1)); m, _ = Q.run(inner, c['first'])
    n1 = max(diffs(m)) == 0
    try: Pin([(0, 0), (1, 0), (1, 1), (0, 1)]); n2 = False
    except AssertionError: n2 = True
    bad = dict(c, counts=[t+1 for t in c['counts']]); n3 = not cert_claim([bad], [5], 4)[0]
    print(f"NEGATIVE CONTROLS: {'PASS' if n1 and n2 and n3 else 'FAIL'}  inner point gives difference 0, square rejected, altered certificate rejected")
    sys.exit(0 if allok and n1 and n2 and n3 else 1)

if __name__ == '__main__': main()
E
cat > out/src/make_certificates.py <<'E'
"""Builds certificates.json. Usage: python3 make_certificates.py OUT_DIR. Uses the exact step of verify.py.
n=3,4,5: polygons and starting regions found by a floating point search. n=6..12: successive corner cuts (Lemma 7 of proof.md)."""
import sys, json, random
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
from verify import *
rng = random.Random(1)
def first_of(Q, a, b):      # list position of the edge from a to b
    return [k for k in range(Q.n) if Q.P[Q.S[k]['edge']] == a and Q.P[(Q.S[k]['edge']+1) % Q.n] == b][0]
def d0(Q, p, first):
    try: m, pts = Q.run(p, first)
    except Undefined: return None
    marg = min(min(Q.H(first+k, x), 1-Q.H(first+k, x)) for k, x in enumerate(pts)); return diffs(m), m, marg
def simplest(Q, first, c, rad, val):
    for den in range(1, 60):
        L = []
        for a in range(int((c[0]-rad)*den), int((c[0]+rad)*den)+2):
            for b in range(int((c[1]-rad)*den), int((c[1]+rad)*den)+2):
                p = (F(a, den), F(b, den)); r = d0(Q, p, first)
                if r and r[0][0] == val: L.append((r[2], p))
        if L: return max(L)[1]
def cert(kind, Q, p, first, note):
    r = d0(Q, p, first); print(kind, Q.n, r[0], [abs(t) for t in r[1]], 'margin', float(r[2]), 'p', *map(str, p), flush=True)
    return dict(kind=kind, n=Q.n, P=[[str(c) for c in v] for v in Q.P], p=[str(c) for c in p], first=first, counts=[abs(t) for t in r[1]], note=note)
def shift(Q, p, first, big):
    """grand translation: g_i along edge i with F_i(g_i)=c for all i, c chosen so that the g_i-g_(i-1) are integer multiples of V"""
    eps, a, b, h = structure(Q, first); n = Q.n; from_ = []
    V = [(2*(b[k][0]-a[k][0]), 2*(b[k][1]-a[k][1])) for k in range(n+1)]
    d = []
    for k in range(n+1): t = Q.S[(first+k) % n]; d.append((eps[k]*t['E'][0], eps[k]*t['E'][1]))
    g = [(d[k][0]/cr(V[k], d[k]), d[k][1]/cr(V[k], d[k])) for k in range(n+1)]
    assert (g[n][0], g[n][1]) == (-g[0][0], -g[0][1])
    L = 1
    from math import lcm
    for k in range(n):
        w = sub(g[k+1], g[k]); assert cr(w, V[k]) == 0
        L = lcm(L, (w[0]/V[k][0] if V[k][0] else w[1]/V[k][1]).denominator)
    return (p[0]+big*L*g[0][0], p[1]+big*L*g[0][1])
out = []
T = Pin([(0, 0), (1, 0), (0, 1)]); f = first_of(T, (0, 0), (1, 0)); p3 = simplest(T, f, (0, 1), 3, 2); out.append(cert('max', T, p3, f, 'triangle'))
Q4 = Pin([(4, 0), (10, 0), (0, 10), (0, 9)]); f4 = first_of(Q4, (4, 0), (10, 0)); p4 = simplest(Q4, f4, (19.75, 19.3), .5, 3); out.append(cert('max', Q4, p4, f4, 'search'))
Q5 = Pin([(23, 0), (24, 0), (21, 22), (0, 24), (0, 21)]); f5 = first_of(Q5, (23, 0), (24, 0)); p5 = simplest(Q5, f5, (143.55, 47.5), .4, 4); out.append(cert('max', Q5, p5, f5, 'search'))
for Q, p, f, bigs in ((T, p3, f, (30, -30)), (Q4, p4, f4, (1, -1)), (Q5, p5, f5, (1, -1))):
    for big in bigs:
        q = shift(Q, p, f, big); m = d0(Q, q, f)
        print('shift', Q.n, big, [abs(t) for t in m[1]][:3])
        if max(map(abs, m[1])) < 60000: out.append(cert('far', Q, q, f, 'grand translation of the n=%d start' % Q.n))
Q, p = Q5, p5; s0 = Q.S[f5]; s1 = Q.S[(f5+1) % 5]
u0, u1 = s0['d'], s1['d']
if cr(u0, u1) < 0: u1 = (-u1[0], -u1[1])
inwedge = lambda w: cr(u0, w)*cr(w, u1) >= 0
e0 = Q5.P[s0['edge']], Q5.P[(s0['edge']+1) % 5]
while Q.n < 12:
    n = Q.n; done = False
    for t in [F(1, 2**k) for k in range(2, 14)]:
        cand = []
        for i in range(n):
            a, v, b = Q.P[i-1], Q.P[i], Q.P[(i+1) % n]; A = sub(v, a); B = sub(b, v)
            for r in (F(1, 3), F(1, 2), F(1), F(2), F(3)):
                x = (v[0]-t*A[0], v[1]-t*A[1]); y = (v[0]+t*r*B[0], v[1]+t*r*B[1])
                if t*r > F(1, 2) or inwedge(sub(y, x)): continue
                try: Z = Pin(Q.P[:i]+[x, y]+Q.P[i+1:])
                except AssertionError: continue
                k = [k for k in range(n+1) if cr(Z.S[k]['E'], s0['E']) == 0][0]; R = d0(Z, p, k)
                if R and R[0][0] == 4: cand.append((R[2], rng.random(), Z, k))
        if cand: _, _, Q, k = max(cand); out.append(cert('max', Q, p, k, 'corner cut')); done = True; break
    assert done
json.dump(out, open(sys.argv[1]+'/certificates.json', 'w'), indent=0)
E
date -u; time timeout 110 python3 -I out/src/make_certificates.py $PWD/out > runs/cert.log 2>&1; cut -c1-260 runs/cert.log

description:
Write the exact checker and certificate builder, then build certificates

timeout:
120000
````

### TOOL RESULT  2026-12-25T08:08:53

````
Fri Dec 25 08:08:50 UTC 2026

real	0m3.482s
user	0m3.475s
sys	0m0.004s
max 3 [2, 2, 2] [0, 2, 0, 2, 0, 2] margin 0.16666666666666666 p 5/3 5/3
max 4 [3, 1, 1, 2] [0, 2, 3, 2, 3, 1, 2, 4] margin 0.013888888888888888 p 39/2 39/2
max 5 [4, 2, 2, 0, 0] [2, 2, 4, 5, 1, 6, 0, 6, 5, 1] margin 0.009279475982532752 p 287/2 95/2
shift 3 30 [30, 32, 30]
far 3 [2, 2, 2] [30, 32, 30, 32, 30, 32] margin 0.16666666666666666 p 185/3 5/3
shift 3 -30 [30, 28, 30]
far 3 [2, 2, 2] [30, 28, 30, 28, 30, 28] margin 0.16666666666666666 p -175/3 5/3
shift 4 1 [81, 62, 128]
far 4 [3, 1, 1, 2] [81, 62, 128, 137, 84, 61, 127, 139] margin 0.013888888888888888 p 3279/2 39/2
shift 4 -1 [81, 58, 122]
far 4 [3, 1, 1, 2] [81, 58, 122, 133, 78, 59, 123, 131] margin 0.013888888888888888 p -3201/2 39/2
shift 5 1 [1029357, 159386, 1217368]
shift 5 -1 [1029353, 159382, 1217360]
max 6 [4, 2, 2, 0, 0, 0] [2, 2, 4, 0, 5, 1, 6, 0, 6, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
max 7 [4, 2, 2, 0, 0, 0, 0] [2, 2, 4, 0, 0, 5, 1, 6, 0, 6, 0, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
max 8 [4, 2, 2, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 5, 1, 6, 0, 6, 0, 0, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
max 9 [4, 2, 2, 0, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 0, 5, 1, 6, 0, 6, 0, 0, 0, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
max 10 [4, 2, 2, 0, 0, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 0, 0, 5, 1, 6, 0, 6, 0, 0, 0, 0, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
max 11 [4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 0, 0, 0, 5, 1, 6, 0, 6, 0, 0, 0, 0, 0, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
max 12 [4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 5, 1, 6, 0, 6, 0, 0, 0, 0, 0, 0, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
````

### TOOL CALL Bash  2026-12-25T08:09:04

````
command:
cd /WORK; PY=/TOOLS/python3
cat > code/far5.py <<'E'
import sys,json
sys.path[:0]=[sys.argv[1],sys.argv[2]]
from fast import *
import verify as v
from fractions import Fraction as F
P=[(23,0),(24,0),(21,22),(0,24),(0,21)];A=np.array(P,float);S=setup(A);j=[k for k in range(5) if S[k][5]==0][0];rng=np.random.default_rng(5)
Q=v.Pin(P)
c=[x for x in json.load(open(sys.argv[2]+'/certificates.json')) if x['n']==5][0];m,pts=Q.run(tuple(map(F,c['p'])),c['first']);print('near n=5 billiards',v.billiard_counts(Q.P,pts,m))
got=0
for it in range(400):
    X=starts(A,j,300000,rng,3000);_,_,M,U=run(A,X,j);D=np.abs(np.abs(M[0])-np.abs(M[5]))
    for k in np.where((D==4)&(np.minimum(U,1-U).min(0)>4e-3)&(abs(M[0])>20))[0]:
        for den in (1,2,3,4,5,6,8,10,20,50):
            p=(F(round(X[0,k]*den),den),F(round(X[1,k]*den),den))
            try: m,pts=Q.run(p,j)
            except v.Undefined: continue
            if v.diffs(m)[0]==4:
                b=v.billiard_counts(Q.P,pts,m);print(*map(str,p),j,[abs(t) for t in m],b==[abs(t) for t in m],flush=True);got+=1;break
    if got>=4: break
print(it)
E
(timeout 100 $PY code/far5.py code out > runs/far5.log 2>&1; cat runs/far5.log | cut -c1-250) &
(cd out; time timeout 600 python3 -I verify.py > ../runs/v1.log 2>&1; cat ../runs/v1.log) & wait

description:
Run the checker and find a far pentagon start

timeout:
600000
````

### TOOL CALL WebSearch  2026-12-25T08:09:05

````
query:
pinwheel map outer billiards strip counts successive rounds differ sharp bound convex polygon Schwartz spectrum "outer billiards"

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:09:05

````
query:
github.io OR zenodo 2026 "pinwheel map" OR "strip map" polygonal outer billiards counterexample difference of counts at most one arithmetic graph spectrum

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:09:06

````
query:
polygonal outer billiards bounded change per revolution number of steps in each sector uniform bound independent of polygon difference body area dual billiards

mode:
standard
````

### TOOL RESULT  2026-12-25T08:09:12

````
real	0m3.079s
user	0m3.066s
sys	0m0.011s
CLAIM 1: PASS  difference identity and the bounds exact on 1512 random (polygon, transition, start) triples, sabotaged identity rejected 1074 times
CLAIM 2: PASS  triangle with difference 2 (upper bound 2: proof.md, tested in claim 1)
CLAIM 3: PASS  quadrilateral with difference 3 (upper bound 3: proof.md, tested in claim 1)
CLAIM 4: PASS  difference 4 for n = [5, 6, 7, 8, 9, 10, 11, 12] (all n >= 5 and the upper bound 4: proof.md)
CLAIM 5: PASS  a start with difference at least 2 found exactly for 100 of 100 random polygons, n = 3..12 (347 starts used, proof in proof.md)
CLAIM 6: PASS  far starts, counts equal those of the squared outer billiards map, first transition n=3: 30 and 32, n=3: 30 and 28, n=4: 81 and 84, n=4: 81 and 78
NEGATIVE CONTROLS: PASS  inner point gives difference 0, square rejected, altered certificate rejected
near n=5 billiards None
399
[1]-  Done                    ( timeout 100 $PY code/far5.py code out > runs/far5.log 2>&1; cat runs/far5.log | cut -c1-250 )
[2]+  Done                    ( cd out; time timeout 600 python3 -I verify.py > ../runs/v1.log 2>&1; cat ../runs/v1.log )
````

### TOOL RESULT  2026-12-25T08:09:17

````
Web search results for query: "polygonal outer billiards bounded change per revolution number of steps in each sector uniform bound independent of polygon difference body area dual billiards"

Links: [{"title":"Mathematics > Dynamical Systems","url":"https://arxiv.org/abs/1311.6763v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2311.09643.pdf"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1502.02359"},{"title":"Outer Billiards on Regular Polygons","url":"https://arxiv.org/pdf/1311.6763"},{"title":"Outer length billiards on polygons","url":"https://arxiv.org/html/2510.11869v1"},{"title":"Outer billiard outside regular polygons","url":"https://arxiv.org/pdf/0912.5263"},{"title":"Outer length billiards on polygons","url":"https://arxiv.org/pdf/2510.11869"},{"title":"Polygonal Refractive Outer Billiards","url":"https://arxiv.org/pdf/2608.02936"},{"title":"Outer Billiards, Arithmetic Graphs, and the Octagon","url":"https://arxiv.org/pdf/1006.2782"},{"title":"Outer billiards","url":"https://en.wikipedia.org/wiki/Outer_billiards"}]

The search didn't turn up the specific result you're after (a uniform bound on steps per sector for polygonal outer billiards). It did surface a closely related result.

The closest match is Edwards-Costa's paper on outer length billiards on polygons. It reports that the outer length billiard map and the outer area billiard map differ by a uniformly bounded amount, and it restates an earlier lemma from the smooth-table case to make that precise ([arxiv.org/pdf/2510.11869](https://arxiv.org/pdf/2510.11869)). The same paper notes that inner and outer billiards are dual on the sphere, and that the outer-length variant is less studied ([arxiv.org/html/2510.11869v1](https://arxiv.org/html/2510.11869v1)).

Other results on the bounded-orbit question:
- Gutkin and Tabachnikov proved that the complexity function for a quasi-rational polygon is bounded by a polynomial ([arxiv.org/pdf/0912.5263](https://arxiv.org/pdf/0912.5263)).
- Gutkin and Simányi showed that orbits about quasi-rational polygons are bounded, and that orbits about rational polygons are periodic ([arxiv.org/pdf/2608.02936](https://arxiv.org/pdf/2608.02936)).
- Schwartz found convex quadrilaterals with unbounded orbits, and Jeong studied outer billiards with contraction on regular polygons ([arxiv.org/pdf/1502.02359](https://arxiv.org/pdf/1502.02359)).

For the sector-step bound itself, I'd search for the Edwards-Costa paper's Lemma 4.5 or the Gutkin–Tabachnikov complexity paper directly.


````

### TOOL RESULT  2026-12-25T08:09:19

````
Web search results for query: "github.io OR zenodo 2026 "pinwheel map" OR "strip map" polygonal outer billiards counterexample difference of counts at most one arithmetic graph spectrum"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1004.3025"},{"title":"Outer Billiards and The Pinwheel Map","url":"https://ar5iv.arxiv.org/html/1004.3025"},{"title":"www.math.brown.edu","url":"https://www.math.brown.edu/reschwar/MathNotes/luminy.pdf"},{"title":"www.math.brown.edu","url":"https://www.math.brown.edu/reschwar/Papers/pinwheel.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2311.09643v3"},{"title":"Outer Billiards and the Pinwheel Map","url":"https://arxiv.org/pdf/1004.3025"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2311.09643v4"},{"title":"Mathematics > Dynamical Systems","url":"https://doi.org/10.48550/arXiv.1004.3025"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2311.09643v2"},{"title":"Outer Billiards on the Penrose Kite: Compactification and Renormalizaiton","url":"https://arxiv.org/pdf/1102.4635"}]

The search didn't turn up what you were looking for. I found no 2026 paper or Zenodo record on a counterexample involving "difference of counts at most one," arithmetic graphs, or spectra. The results are mostly background on polygonal outer billiards and the pinwheel map.

- **Schwartz's pinwheel paper (2010/2011):** It establishes a correspondence between polygonal outer billiards orbits and a simpler system called the pinwheel map. The outer billiards system has unbounded orbits if and only if the pinwheel map has unbounded orbits. The 2011 version is hosted on Schwartz's Brown page.
- **Pinwheel map definition:** The map is built from strip maps, and the pinwheel map is essentially the composition of strip maps. The "Pinwheel Theorem" relates the two systems for points far from the polygon and, in the stronger form, across the whole plane.
- **Schwartz's 2026 article:** A paper by Schwartz dated April 1, 2026 on polytope exchange transformations and polygonal outer billiards turned up. It is about flux, renormalization, and compactification, and it describes the pinwheel map as an associated unbounded PET. It doesn't appear to address the counterexample you described.
- **Aperiodic points paper (Belyi et al.):** This arXiv paper concerns regular polygons and aperiodic points for outer billiards, and answers a question of R. Schwartz posed at ICM 2022.

I ran one search, using a shortened query, because the full query with quotes and OR operators is a poor fit for the search tool. The 2026 counterexample and any arithmetic-graph or spectrum link are still unverified. A narrower search on the specific claim, or on the author and year, might find it.


````

### TOOL RESULT  2026-12-25T08:09:19

````
Web search results for query: "pinwheel map outer billiards strip counts successive rounds differ sharp bound convex polygon Schwartz spectrum "outer billiards""

Links: [{"title":"Outer Billiards and The Pinwheel Map","url":"https://ar5iv.arxiv.org/html/1004.3025"},{"title":"www.math.brown.edu","url":"https://www.math.brown.edu/reschwar/Papers/pinwheel.pdf"},{"title":"Outer Billiards and the Pinwheel Map","url":"https://arxiv.org/pdf/1004.3025"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1004.3025"},{"title":"Mathematics > Dynamical Systems","url":"https://doi.org/10.48550/arXiv.1004.3025"},{"title":"Outer Billiards, Arithmetic Graphs, and the Octagon","url":"https://arxiv.org/pdf/1006.2782"},{"title":"Outer Billiards on the Penrose Kite: Compactification and Renormalizaiton","url":"https://arxiv.org/pdf/1102.4635"},{"title":"Unbounded Orbits for Outer Billiards","url":"https://arxiv.org/pdf/math/0702073"},{"title":"www.math.brown.edu","url":"https://www.math.brown.edu/reschwar/MathNotes/luminy.pdf"},{"title":"www.math.brown.edu","url":"https://www.math.brown.edu/reschwar/Papers/penrose2.pdf"}]

The search turned up Richard Schwartz's paper "Outer Billiards and the Pinwheel Map," which covers the strip-counting question you're asking about, though it doesn't settle the sharp bound.

- **Setup:** Schwartz works with a nice convex n-gon (no parallel sides) and the second iterate of the outer billiards map. He defines a pinwheel map as an auxiliary map, and his main theorem expresses each second iterate as a power of the pinwheel map, with an exponent k(p) that depends on the point. The paper states the theorem with k = k(p) taking values in {1, ..., 3n}, and the relation holds at every point where the map is well defined.
- **Strip counts:** The exponent is usually 1. Far from the origin, k(p) = 1 unless the point's image lies in a pinwheel strip, in which case k(p) = 2 because one extra iterate of the pinwheel map is needed to shift the index.
- **Bound:** The 3n bound is not claimed to be tight. The paper says the bound k(p) ≤ 3n is not sharp, but one can easily generalize the example to show that k(p) = n−2 is attained, in some examples, for all n. The author then states: "We think that the bound k(p) ≤ n− 2 is sharp." That is a conjecture, not a proof.
- **Caveat on the source:** The same paper notes that the bound we get on k(p) probably isn't sharp but it has the right order of dependence on n. So the sharp k(p) ≤ n−2 bound appears to be open in this source. I found no later result in these search results that proves it.


````

### TOOL CALL Bash  2026-12-25T08:09:29

````
command:
cd /WORK; PY=/TOOLS/python3; export OMP_NUM_THREADS=1
cat > code/far56.py <<'E'
import sys,json
sys.path[:0]=[sys.argv[1],sys.argv[2]]
from fast import *
import verify as v
from fractions import Fraction as F
P=json.loads(sys.argv[3]);n=len(P);A=np.array(P,float);S=setup(A);j=[k for k in range(n) if S[k][5]==0][0];rng=np.random.default_rng(5)
Q=v.Pin(P);got=0
for it in range(120):
    X=starts(A,j,300000,rng,80*A.max());_,_,M,U=run(A,X,j);D=np.abs(np.abs(M[0])-np.abs(M[n]))
    for k in np.where((D==4)&(np.minimum(U,1-U).min(0)>2e-3)&(abs(M[0])>20))[0]:
        for den in (1,2,3,4,5,6,8,10,20,50):
            p=(F(round(X[0,k]*den),den),F(round(X[1,k]*den),den))
            try: m,pts=Q.run(p,j)
            except v.Undefined: continue
            if v.diffs(m)[0]==4:
                b=v.billiard_counts(Q.P,pts,m);print(den,*map(str,p),j,[abs(t) for t in m],b==[abs(t) for t in m],flush=True);got+=1;break
        if got>=6: break
    if got>=6: break
print('batches',it+1)
E
i=0; for P in "[[92,0],[100,0],[99,97],[0,100],[0,99]]" "[[96,0],[100,0],[93,97],[0,100],[0,99]]" "[[39,0],[40,0],[39,39],[0,40],[0,39]]" "[[29,0],[30,0],[26,29],[0,30],[0,29],[1,4]]"; do i=$((i+1)); timeout 80 $PY code/far56.py code out "$P" > runs/far56.$i.log 2>&1 & done; wait; for i in 1 2 3 4; do echo "== $i"; cut -c1-200 runs/far56.$i.log | tail -7; done

description:
Find far starts with difference 4 for a pentagon and a hexagon

timeout:
90000
````

### TOOL RESULT  2026-12-25T08:09:32

````
[1]   Done                    timeout 80 $PY code/far56.py code out "$P" > runs/far56.$i.log 2>&1
[4]+  Done                    timeout 80 $PY code/far56.py code out "$P" > runs/far56.$i.log 2>&1
[2]-  Done                    timeout 80 $PY code/far56.py code out "$P" > runs/far56.$i.log 2>&1
[3]+  Done                    timeout 80 $PY code/far56.py code out "$P" > runs/far56.$i.log 2>&1
== 1
batches 120
== 2
batches 120
== 3
batches 120
== 4
4 -5073/4 119/2 0 [22, 0, 2, 22, 2, 2, 18, 1, 3, 20, 3, 0] True
4 -5073/4 239/4 0 [22, 0, 2, 22, 2, 2, 18, 1, 3, 20, 3, 0] True
2 3595/2 105/2 0 [29, 2, 4, 33, 4, 0, 33, 1, 3, 35, 3, 2] True
2 3595/2 107/2 0 [29, 2, 4, 33, 4, 0, 33, 1, 3, 35, 3, 2] True
3 -3805/3 178/3 0 [22, 0, 2, 22, 2, 2, 18, 1, 3, 20, 3, 0] True
3 5393/3 157/3 0 [29, 2, 4, 33, 4, 0, 33, 1, 3, 35, 3, 2] True
batches 7
````

### TOOL CALL Bash  2026-12-25T08:10:04

````
command:
cd /WORK; PY=/TOOLS/python3; export OMP_NUM_THREADS=1
echo "08:20 UTC: out/verify.py, certificates built and pass. Next: proof.md, README, summary.json" >> notes.md
cat > /tmp/ed.py <<'E'
import re
p='out/verify.py';s=open(p).read()
s=s.replace("""    say(5, bad == 0, f"a start""","""    # special shapes: kites, rational near-regular polygons, near-parallelograms
    special = [[(-1, 0), (0, -1), (F(a, 7), 0), (0, 1)] for a in (1, 3, 8, 9, 20)]
    for n in (5, 7, 9, 11):
        pts = [2*F(k, 1) for k in range(n)]; pts = [F(round(10**4*tan_half(k, n)), 10**4) for k in range(n)]
        special.append([((1-t*t)/(1+t*t), 2*t/(1+t*t)) for t in pts])
    special += [[(0, 0), (1, 0), (1+F(1, k), 1+F(1, k+1)), (0, 1)] for k in (5, 50)]
    for P in special:
        Q = Pin(P); found = False; tot += 1
        for _ in range(3000):
            try: m, _p = Q.run(Q.random_start(rng, 0, 40), 0)
            except Undefined: continue
            runs += 1
            if max(diffs(m)) >= 2: found = True; break
        bad += not found
    say(5, bad == 0, f"a start""")
s=s.replace("        pts = [2*F(k, 1) for k in range(n)]; pts = ","        pts = ")
s=s.replace("of {tot} random polygons, n = 3..12","of {tot} polygons (random n = 3..12, kites, near-regular, near-parallelograms)")
s=s.replace("def main():","""def tan_half(k, n):
    \"\"\"float tan of half the angle -pi+(2k+1)pi/n, used only to choose rational points of the unit circle\"\"\"
    from math import tan, pi
    return tan((-pi+(2*k+1)*pi/n)/2)

def main():""",1)
s=s.replace("ok = len(far) >= 3","ok = {c['n'] for c in far} >= {3, 4, 6}")
open(p,'w').write(s)
p='out/src/make_certificates.py';s=open(p).read()
s=s.replace("Q, p = Q5, p5; s0","""Q6 = Pin([(29, 0), (30, 0), (26, 29), (0, 30), (0, 29), (1, 4)]); f6 = first_of(Q6, (29, 0), (30, 0))
for q in ((F(3595, 2), F(105, 2)), (F(-3805, 3), F(178, 3))): out.append(cert('far', Q6, q, f6, 'search'))
Q, p = Q5, p5; s0""")
s=s.replace("n=3,4,5: polygons","n=3,4,5 and the far starts for n=6: polygons")
s=s.replace("        if max(map(abs, m[1])) < 60000: out","        if Q.n < 5: out")
open(p,'w').write(s)
E
python3 -I /tmp/ed.py; rm /tmp/ed.py
timeout 100 python3 -I out/src/make_certificates.py $PWD/out > out/runs/certificates.log 2>&1; tail -2 out/runs/certificates.log | cut -c1-150; ls -la out/certificates.json
cat > out/src/averages.py <<'E'
"""Floating point illustration of Theorem C (not part of the proof). Usage: python3 averages.py SEED N_MIN N_MAX
For random polygons: mean of D over far starts for transitions with eps_i != eps_(i+1) and with eps_i = eps_(i+1),
fraction of starts with a difference >= 2, and the largest difference seen."""
import numpy as np, sys
rng = np.random.default_rng(int(sys.argv[1])); cr = lambda a, b: a[0]*b[1]-a[1]*b[0]
for n in range(int(sys.argv[2]), int(sys.argv[3])+1):
    mo = []; ms = []; fr = []; top = 0
    for _ in range(12):
        while True:                                   # random edge vectors of a convex polygon, closed by sorting by angle
            E = rng.normal(size=(n, 2)); E -= E.mean(0); E = E[np.argsort(np.arctan2(E[:, 1], E[:, 0]))]; P = np.cumsum(E, 0) - E
            th = np.sort(np.arctan2(E[:, 1], E[:, 0]) % np.pi)
            if min(np.diff(th)) > 1e-3: break
        A = P @ rng.normal(size=(2, 2)).T
        if np.sum(A[:, 0]*np.roll(A[:, 1], -1)-A[:, 1]*np.roll(A[:, 0], -1)) < 0: A = A[::-1]
        P = A; E = np.roll(P, -1, 0)-P; S = []
        for i in range(n):
            h = [cr(E[i], q-P[i]) for q in P]; eps = 1 if (E[i][1] > 0) else -1
            S.append((np.arctan2(eps*E[i][1], eps*E[i][0]), eps, E[i], P[i], P[int(np.argmax(h))], max(h)))
        S.sort(key=lambda s: s[0]); V = []
        for i in range(n):                            # V_i = 2(b_i-a_i), Lemma 1
            _, eps, e, t, far, h = S[i]; V.append(2*((t+e)-far) if eps == 1 else 2*(far-(t+e)))
        H = lambda i, x: (S[i % n][2][0]*(x[1]-S[i % n][3][1])-S[i % n][2][1]*(x[0]-S[i % n][3][0]))/(2*S[i % n][5])
        N = 40000; e = S[0][2]; l2 = e@e; r = 2*S[0][5]/l2
        c = rng.choice([-1, 1], N)*rng.uniform(2000, 4000, N)*max(1, r)
        x = S[0][3][:, None]+np.outer(e, c)+np.outer(np.array([-e[1], e[0]])*r, rng.uniform(0, 1, N)); m = []
        for k in range(2*n):
            i = k % n; v = V[i]*(1 if k < n else -1); L = cr(S[(k+1) % n][2], v)/(2*S[(k+1) % n][5])
            t = -np.floor(H(k+1, x))*np.round(L); x = x+np.outer(v, t); m.append(t)
        m = np.array(m); D = m[:n]-m[n:]; d = np.abs(np.abs(m[:n])-np.abs(m[n:])); top = max(top, d.max()); fr.append((d.max(0) >= 2).mean())
        for i in range(n): (mo if S[i][1] != (S[i+1][1] if i < n-1 else -S[0][1]) else ms).append((D[i].mean(), S[i][1]))
    a = [abs(q-e) for q, e in mo]; b = [abs(q) for q, e in ms]
    print(f"n={n}: opposite transitions: max |mean D - eps_i| = {max(a):.3f}, equal transitions: max |mean D| = {max(b, default=0):.3f}, "
          f"violating fraction {min(fr):.3f}..{max(fr):.3f}, largest difference {int(top)}", flush=True)
E
for r in "1 3 8" "2 9 13" "3 14 17" "4 24 25"; do timeout 100 $PY -I out/src/averages.py $r > runs/av.${r%% *} 2>&1 & done
(cd out; timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt); wait
cat runs/av.[1-4] > out/runs/averages.log; cat out/runs/averages.log

description:
Extend checker and certificates, run them with the averages experiment

timeout:
400000
````

### TOOL RESULT  2026-12-25T08:10:11

````
max 11 [4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 0, 0, 0, 5, 1, 6, 0, 6, 0, 0, 0, 0, 0, 0, 5, 1] margin 0.010416666666666666 p 287/2 95/2
max 12 [4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 5, 1, 6, 0, 6, 0, 0, 0, 0, 0, 0, 0, 5, 1] margin 0.010416666666666666 p 287
-rw-rw-r-- 1 user user 4383 Dec 25 08:10 out/certificates.json
exit 0
CLAIM 1: PASS  difference identity and the bounds exact on 1512 random (polygon, transition, start) triples, sabotaged identity rejected 1074 times
CLAIM 2: PASS  triangle with difference 2 (upper bound 2: proof.md, tested in claim 1)
CLAIM 3: PASS  quadrilateral with difference 3 (upper bound 3: proof.md, tested in claim 1)
CLAIM 4: PASS  difference 4 for n = [5, 6, 7, 8, 9, 10, 11, 12] (all n >= 5 and the upper bound 4: proof.md)
CLAIM 5: PASS  a start with difference at least 2 found exactly for 111 of 111 polygons (random n = 3..12, kites, near-regular, near-parallelograms) (404 starts used, proof in proof.md)
CLAIM 6: PASS  far starts, counts equal those of the squared outer billiards map, first transition n=3: 30 and 32, n=3: 30 and 28, n=4: 81 and 84, n=4: 81 and 78, n=6: 29 and 33, n=6: 22 and 18
NEGATIVE CONTROLS: PASS  inner point gives difference 0, square rejected, altered certificate rejected
[1]   Done                    timeout 100 $PY -I out/src/averages.py $r > runs/av.${r%% *} 2>&1
[2]   Done                    timeout 100 $PY -I out/src/averages.py $r > runs/av.${r%% *} 2>&1
[3]-  Done                    timeout 100 $PY -I out/src/averages.py $r > runs/av.${r%% *} 2>&1
[4]+  Done                    timeout 100 $PY -I out/src/averages.py $r > runs/av.${r%% *} 2>&1
n=3: opposite transitions: max |mean D - eps_i| = 0.005, equal transitions: max |mean D| = 0.000, violating fraction 0.122..0.128, largest difference 2
n=4: opposite transitions: max |mean D - eps_i| = 0.006, equal transitions: max |mean D| = 0.004, violating fraction 0.245..0.314, largest difference 3
n=5: opposite transitions: max |mean D - eps_i| = 0.005, equal transitions: max |mean D| = 0.005, violating fraction 0.288..0.390, largest difference 3
n=6: opposite transitions: max |mean D - eps_i| = 0.005, equal transitions: max |mean D| = 0.006, violating fraction 0.332..0.440, largest difference 3
n=7: opposite transitions: max |mean D - eps_i| = 0.007, equal transitions: max |mean D| = 0.007, violating fraction 0.338..0.488, largest difference 3
n=8: opposite transitions: max |mean D - eps_i| = 0.006, equal transitions: max |mean D| = 0.007, violating fraction 0.368..0.528, largest difference 3
n=9: opposite transitions: max |mean D - eps_i| = 0.006, equal transitions: max |mean D| = 0.006, violating fraction 0.356..0.605, largest difference 3
n=10: opposite transitions: max |mean D - eps_i| = 0.007, equal transitions: max |mean D| = 0.007, violating fraction 0.402..0.599, largest difference 3
n=11: opposite transitions: max |mean D - eps_i| = 0.007, equal transitions: max |mean D| = 0.008, violating fraction 0.397..0.647, largest difference 3
n=12: opposite transitions: max |mean D - eps_i| = 0.008, equal transitions: max |mean D| = 0.007, violating fraction 0.506..0.680, largest difference 3
n=13: opposite transitions: max |mean D - eps_i| = 0.008, equal transitions: max |mean D| = 0.008, violating fraction 0.513..0.670, largest difference 3
n=14: opposite transitions: max |mean D - eps_i| = 0.010, equal transitions: max |mean D| = 0.008, violating fraction 0.534..0.715, largest difference 3
n=15: opposite transitions: max |mean D - eps_i| = 0.008, equal transitions: max |mean D| = 0.008, violating fraction 0.559..0.727, largest difference 3
n=16: opposite transitions: max |mean D - eps_i| = 0.008, equal transitions: max |mean D| = 0.007, violating fraction 0.651..0.759, largest difference 3
n=17: opposite transitions: max |mean D - eps_i| = 0.008, equal transitions: max |mean D| = 0.009, violating fraction 0.635..0.747, largest difference 3
n=24: opposite transitions: max |me
[... 270 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:12:29

````
command:
cd /WORK; cat > out/proof.md <<'E'
# The change of the pinwheel strip counts between two rounds: sharp constants 2, 3, 4, 4, 4, ...

## 0. The question and the result

**Setting.** `P` is a convex `n`-gon, `n >= 3`, with no parallel sides (a *nice* polygon). `S_0, ..., S_{n-1}` are its open strips in cyclic
order of the unoriented edge directions. For consecutive strips, `v` is the vector (unique up to sign) such that (a) the translates of
either strip by `Zv` tile the plane, and (b) a far line parallel to `v` meets the two strips with no other strip in between. A step moves a point of the first
strip into the open next strip by the unique translation `mv`, `m` an integer. The list is traversed twice, and `N`, `N'` are the two values of `|m|` for the
same transition. The question is whether `|N-N'| <= 1` always. R. Schwartz asks it in his Luminy lecture notes, Section 3.5: "Experimentally, all the
entries in S(p) lie in {-1,0,1}, but I don't know if this always happens."

**Answer: no.** More precisely, let `c_n` be the largest value of `|N-N'|` over all nice `n`-gons, all transitions, all choices of the first strip
and all starts with defined iterates.

- **Theorem A (upper bounds).** `c_3 <= 2`, `c_4 <= 3`, and `c_n <= 4` for every `n >= 5`.
- **Theorem B (sharpness).** `c_3 = 2`, `c_4 = 3`, and `c_n = 4` for every `n >= 5`.
- **Theorem C (every polygon fails).** For every nice polygon and every choice of the first strip, the set of starts with `|N-N'| >= 2` for some
  transition has positive lower density in the first strip. In particular it contains points arbitrarily far from `P`.
- **Theorem D (far starts).** If `P` has rational vertices and some start has `|N-N'| = d >= 2` at a transition, where `d` is the maximal value for `P` at this transition, then
  starts with the value `d` at this transition exist arbitrarily far from `P`.

**A counterexample by hand.** `P` is the triangle `(0,0),(1,0),(0,1)`. The strips in cyclic order are `S_0: 0<y<2`, `S_1: 0<x<2`, `S_2: -1<x+y<1`. The vectors are
`v_0=(2,-2)`, `v_1=(2,0)`, `v_2=(0,2)` up to sign. Start at `(5/3,5/3)`, which lies in `S_0`.

| step | target strip | m times v | new point | count |
|---|---|---|---|---|
| 1 | `S_1` | none | `(5/3,5/3)` | 0 |
| 2 | `S_2` | `-2 (2,0)` | `(-7/3,5/3)` | 2 |
| 3 | `S_0` | none | `(-7/3,5/3)` | 0 |
| 4 | `S_1` | `2 (2,-2)` | `(5/3,-7/3)` | 2 |
| 5 | `S_2` | none | `(5/3,-7/3)` | 0 |
| 6 | `S_0` | `2 (0,2)` | `(5/3,5/3)` | 2 |

The counts are `(0,2,0)` and then `(2,0,2)`. Every transition changes by 2. All points are interior, so an open set of starts has the same counts.

## 1. Notation

`cr(a,b) = a_1 b_2 - a_2 b_1`. The polygon is oriented counterclockwise. `theta_0 < ... < theta_{n-1} < theta_0 + pi` are the unoriented edge directions, and `d_i` is
the unit vector at angle `theta_i`. `E_i` is the counterclockwise edge vector of edge `i`, and `E_i = eps_i |E_i| d_i` with `eps_i = 1` or `-1`. `w_i` is the
vertex farthest from edge `i`. It is unique because no side is parallel to edge `i`. Put

`h_i = cr(E_i, w_i - tail_i) > 0` (twice the area of the triangle on edge `i` with apex `w_i`), and `H_i(x) = cr(E_i, x - tail_i) / (2 h_i)`.

So `H_i = 0` on the edge line, `H_i(w_i) = 1/2`, `S_i = {0 < H_i < 1}`, and `0 <= H_i <= 1/2` on `P`. We write `L_i` for the linear part of `H_i`.

**Extended list.** Put `theta_{i+n} = theta_i + pi`, so `d_{i+n} = -d_i`. The objects `E_i, w_i, h_i, H_i, S_i` have period `n`, and `eps_{i+n} = -eps_i`.

**Antipodal vertices.** For an angle `theta` that is not an edge direction mod `pi`, let `b(theta)` and `a(theta)` be the vertices where
`cr(d_theta, .)` is minimal and maximal on `P`. They are constant on each interval `(theta_i, theta_{i+1})`. Call them `b_i` and `a_i` there. When `theta` increases through
`theta_i` the following happens. If `eps_i = 1`, edge `i` is the minimal side, `b` moves from the tail to the head of `E_i`, and `a = w_i` on both sides. If
`eps_i = -1`, edge `i` is the maximal side, `a` moves from the tail to the head of `E_i`, and `b = w_i` on both sides. Hence

(1.1) `(b_i - a_i) - (b_{i-1} - a_{i-1}) = eps_i E_i`, and `a_{i+n} = b_i`, `b_{i+n} = a_i`.

Put `V_i = 2 (b_i - a_i)`. Then `V_{i+n} = -V_i`.

**Lemma 1.** `V_i` is, up to sign, the vector `v` of the question for the strips `S_i, S_{i+1}`. Moreover `L_i(V_i) = L_i(V_{i-1}) = -eps_i`.

*Proof.* If `eps_i = 1`, then `b_{i-1}` and `b_i` lie on edge `i` and `a_{i-1} = a_i = w_i`. So `L_i(V_i) = 2(0 - 1/2) = -1`, and the same holds for `V_{i-1}`. If `eps_i = -1`,
the roles of `a` and `b` are exchanged and the value is `+1`. In particular `|L_i(V_i)| = |L_{i+1}(V_i)| = 1`. The translates of `S_i` by `Zv` tile the plane exactly when
`|L_i(v)| = 1`. So (a) leaves exactly two vectors up to sign: `V_i`, and a vector `V'` with `L_i(V') = L_i(V_i)` and `L_{i+1}(V') = -L_{i+1}(V_i)`.

A line parallel to `v`, far from the origin, meets each strip not parallel to `v` in a bounded interval. Along the line the angle of the point runs monotonically through an open interval
of length `pi` between the direction of `v` and its opposite. Far out, the intervals are disjoint and they are ordered by the angles of the strips, counted mod `pi` from the
direction of `v`. If the direction of `v` is not in the closed wedge `[theta_i, theta_{i+1}]` mod `pi`, then `S_i` and `S_{i+1}` are neighbours in this order. If it is in the open
wedge, then `S_i` and `S_{i+1}` are the first and the last strip, and the other `n-2 >= 1` strips lie between them.

For `theta` in the closed wedge, `cr(d_theta, b_i - a_i)` is the minimum minus the maximum of `cr(d_theta, .)` on `P`, so it is negative. Hence no direction in the
closed wedge is parallel to `V_i`, and `V_i` satisfies (b). Since `L_i = eps_i |E_i| cr(d_i, .) / (2 h_i)`, the vector `V'` has
`cr(d_i, V')` and `cr(d_{i+1}, V')` of opposite signs. So some direction in the open wedge is parallel to `V'`, and `V'` fails (b). QED

**The orbit.** Let `p_0` be a start with defined iterates. Write `p_{i+1} = p_i + m_i V_i` for `0 <= i <= 2n-1`, with `p_i` in `S_i` and `m_i` an integer. For the transition
from `S_j` to `S_{j+1}` with `0 <= j <= n-1` we have `N = |m_j|` and `N' = |m_{j+n}|`. Put `D_j = m_j - m_{j+n}`. Then

(1.2) `|N - N'| <= |D_j|`, with equality when `m_j` and `m_{j+n}` do not have opposite signs.

Everything below uses only the points `p_j, ..., p_{j+n+1}`, and `j+n+1 <= 2n`. The extended list can be started at any index. So we take `j = 0` in the notation, and write `D = D_0`.

## 2. The difference identity

Put `x_i = H_i(p_i) - 1/2`, which lies in the open interval `(-1/2, 1/2)`. Let `Pi = S_0 cap S_1`, `A = area(Pi)/4`, and `k_i = h_i / A`. Note that `k_n = k_0`.

**Lemma 2.** `D = (eps_0 - eps_1)/2 + eps_0 x_0 + eps_0 (1 - k_0) x_n - eps_1 (1 - k_1) x_1 - eps_1 x_{n+1} + sum_{i=2}^{n-1} eps_i k_i x_i`.

*Proof.* Let `F_i(x) = cr(V_i, x)`. Then `F_i(p_{i+1}) = F_i(p_i)` and `F_{i+n} = -F_i`. By (1.1),

`F_i(x) - F_{i-1}(x) = 2 eps_i cr(E_i, x) = 4 eps_i h_i (H_i(x) - 1/2) + 2 eps_i cr(E_i, w_i)`.

If `eps_i = 1`, then `eps_i cr(E_i, w_i) = cr(b_i - b_{i-1}, a_i)`. If `eps_i = -1`, it is `-cr(a_i - a_{i-1}, b_i)`. In both cases it equals
`cr(b_i, a_i) - cr(b_{i-1}, a_{i-1})`, which telescopes. Therefore

`F_n(p_n) - F_0(p_0) = sum_{i=1}^n (F_i(p_i) - F_{i-1}(p_i)) = 4 sum_{i=1}^n eps_i h_i x_i + 2 (cr(b_n,a_n) - cr(b_0,a_0))`,

and the last term is `4 cr(a_0, b_0)`, because `a_n = b_0` and `b_n = a_0`. The left side is `-F_0(p_0 + p_n)`. Also `F_0(a_0 + b_0) = 2 cr(b_0 - a_0, a_0 + b_0) = -4 cr(a_0, b_0)`. With
`z = p_0 + p_n - a_0 - b_0` this gives

(2.1) `F_0(z) = -4 sum_{i=1}^n eps_i h_i x_i`.

For both `i = 0` and `i = 1`, one of `a_0, b_0` is `w_i` and the other lies on edge `i`, so `H_i(a_0) + H_i(b_0) = 1/2`. Hence `L_0(z) = x_0 + x_n + 1/2`. The vector
`z' = p_1 + p_{n+1} - a_0 - b_0` equals `z + (m_0 - m_n) V_0 = z + D V_0`, since `V_n = -V_0`. So `L_1(z) = L_1(z') + eps_1 D = x_1 + x_{n+1} + 1/2 + eps_1 D`.

By Lemma 1, `eps_0 L_0` and `eps_1 L_1` both equal `-1` at `V_0`. So `eps_1 L_1 - eps_0 L_0 = lambda F_0` for a constant `lambda`. Evaluate at `d_0`. There `L_0(d_0) = 0`, and
`eps_1 L_1(d_0) = |E_1| cr(d_1, d_0)/(2 h_1) = -|E_1| s/(2 h_1)` with `s = sin(theta_1 - theta_0) > 0`, and `F_0(d_0) = 2 cr(d_0, a_0 - b_0) = 2 h_0/|E_0|`. So
`lambda = -s |E_0||E_1| / (4 h_0 h_1)`. The strips have widths `2h_0/|E_0|` and `2h_1/|E_1|`, so `area(Pi) = 4 h_0 h_1/(|E_0||E_1| s)` and `lambda = -1/area(Pi) = -1/(4A)`. Apply the relation to `z`:

`eps_1 (x_1 + x_{n+1} + 1/2) + D - eps_0 (x_0 + x_n + 1/2) = (1/A) sum_{i=1}^n eps_i h_i x_i`.

Solve for `D` and use `eps_n = -eps_0`, `k_n = k_0`. This is the claim. QED

## 3. The area lemma and Theorem A

**Lemma 3.** (i) `sum_{i=0}^{n-1} h_i = area(P - P)`, where `P - P` is the difference body. (ii) `sum_{i=0}^{n-1} k_i <= 4`. (iii) `k_0 <= 1` and `k_1 <= 1`.

*Proof.* (i) `P` has no parallel sides, so `P - P` is a centrally symmetric `2n`-gon with edges `+-E_i`. The distance from the origin to an edge line parallel to `E_i` is the width of `P` orthogonal to
`E_i`, which is `h_i/|E_i|`. Summing the `2n` triangles with apex at the origin gives `2 sum (1/2) |E_i| h_i/|E_i|`.
(ii) `P` lies in the parallelogram `Q = {0 <= H_0 <= 1/2, 0 <= H_1 <= 1/2}`, which has area `A`. So `P - P` lies in `Q - Q`, which has area `4A`.
(iii) Edge 0 lies on the side of `Q` on the line `H_0 = 0`. Let this side have length `l`. The height of `Q` over it is `h_0/|E_0|`, so `A = l h_0/|E_0|` and
`k_0 = |E_0|/l <= 1`. The same argument works for `k_1`. QED

Let `R = (1/2)(2 + (1-k_0) + (1-k_1) + sum_{i=2}^{n-1} k_i)`. All `x_i` lie in the open interval `(-1/2,1/2)`, and the coefficient of `x_0` is not zero. So Lemma 2 gives

(3.1) `|D - (eps_0 - eps_1)/2| < R`, and `2R = 4 - 2k_0 - 2k_1 + sum_{i=0}^{n-1} k_i <= 8 - 2k_0 - 2k_1 < 8`.

Call the transition *opposite* if `eps_0 != eps_1` and *equal* otherwise.

**All n.** For an equal transition `|D| < 4`, so `|D| <= 3`. For an opposite transition `|D| < 5`, so `|D| <= 4`. By (1.2), `c_n <= 4`.

**Coordinates for an opposite transition.** The cases `eps_0 = 1` and `eps_0 = -1` are exchanged by a rotation of `P` by `pi`, which changes no count. So let `eps_0 = 1`, `eps_1 = -1`.
Then `b_0` is the head of `E_0` and `b_0 = w_1`. Also `a_1 = a_0 + E_1`, so `a_0` is the tail of `E_1`, and `a_0 = w_0`. Use the affine coordinates `X = 2H_1`, `Y = 2H_0`. The numbers `k_i` are ratios of areas, so
they do not change. Now `Q` is the unit square, `A = 1`, `b_0 = (1,0)`, `a_0 = (0,1)`, edge 0 goes from `(1-s,0)` to `(1,0)`, and edge 1 goes from `(0,1)` to `(0,1-t)`, with `k_0 = s` and `k_1 = t`. Along the boundary there are
`u >= 1` edges from `b_0` to `a_0` and `u' >= 0` edges from the head of `E_1` to the tail of `E_0`, and `u + u' = n - 2`.

**n = 3.** Two different edges of a triangle have different farthest vertices. If `eps_0 = eps_1 = 1`, then `w_0 = a_0 = w_1`, a contradiction. If both are `-1`, then `w_0 = b_0 = w_1`, a contradiction. So every transition is opposite,
`u = 1`, `u' = 0`, and edges 0 and 1 meet at `(0,0)`. Hence `s = t = 1`, `P` is half of the unit square, all `k_i = 1`, and `R = 3/2`. So `|D| < 5/2` and `c_3 <= 2`.

**n = 4.** Equal transitions give `|D| <= 3`. For an opposite transition there are two cases.
If `u = 2` and `u' = 0`, then edges 0 and 1 meet at `(0,0)`, so `s = t = 1` and `2R <= 8 - 4 = 4` by (3.1). Hence `|D| < 3`.
If `u = u' = 1`, then `P` has the vertices `(1-s,0), (1,0), (0,1), (0,1-t)` with `0 < s, t < 1`. For the edge from `(1,0)` to `(0,1)`, the values of `cr(E, . - tail)` at the two other vertices are `s` and `t`. So its `h`
is `max(s,t)`. For the edge from `(0,1-t)` to `(1-s,0)` the values at `(1,0)` and `(0,1)` are `s(1-t)` and `t(1-s)`, so its `h` is the larger one. By symmetry let `s >= t`. Then
`2R = 4 - s - t + s + s(1-t) = 4 - t + s(1-t) <= 5`. Hence `|D| < 7/2`, so `|D| <= 3`.
In all cases `|D| <= 3`, and `c_4 <= 3`. This completes the proof of Theorem A. QED

## 4. Theorem B

**Base cases.** The following exact data are in `certificates.json`, and `verify.py` checks them from the definitions in rational arithmetic. The first strip belongs to the horizontal edge in each case.

| n | polygon | start | counts, round 1 | counts, round 2 | change at the first transition |
|---|---|---|---|---|---|
| 3 | (0,0),(1,0),(0,1) | (5/3, 5/3) | 0,2,0 | 2,0,2 | 2 |
| 4 | (4,0),(10,0),(0,10),(0,9) | (39/2, 39/2) | 0,2,3,2 | 3,1,2,4 | 3 |
| 5 | (23,0),(24,0),(21,22),(0,24),(0,21) | (287/2, 95/2) | 2,2,4,5,1 | 6,0,6,5,1 | 4 |

**Lemma 4 (corner cutting).** Let `P` be a nice `n`-gon with a start that has `|N - N'| = d` at the transition from `S_0` to `S_1`. Then there is a nice `(n+1)`-gon with a start that has `|N - N'| = d` at its first transition.

*Proof.* For a vertex `q` with incoming edge `E` and outgoing edge `E'`, the exterior arc is the open arc of directions from `E` to `E'`, counterclockwise. The closed exterior arcs cover the circle of
directions. The closed wedge `[theta_0, theta_1]` and its opposite do not cover the circle. So we can choose a direction `phi`, not in the wedge or its opposite, not parallel to any edge, in the open exterior arc of a vertex `q`.
For small `t > 0` let `P_t` be `P` with the corner `q` cut off by a line of direction `phi` at distance `t` from `q`. This is a nice `(n+1)`-gon with one new short edge.

In the list for `P_t` the new strip `S^t` is inserted between `S_r` and `S_{r+1}` for one index `r` in `{1,...,n-1}` (here `S_n = S_0`, and `r != 0` by the choice of `phi`). As `t -> 0`, the vertices of `P_t`
converge to vertices of `P`. So the old strips converge. The strip `S^t` converges to the strip `S*` with one boundary line through `q` in direction `phi` and its centre through the vertex of `P` farthest from this line. This has positive width. By Lemma 1,
the vector of a transition of `P_t` is twice the difference of the antipodal vertices for the directions in the corresponding wedge. So the vectors of the old transitions other than `r` converge to `V_i`, and the vectors of both new transitions `S_r -> S^t` and
`S^t -> S_{r+1}` converge to `V_r`. Passing to the limit in Lemma 1, the linear form of `S*` has absolute value 1 at `V_r`.

The starts with the given integers `m_0, ..., m_{2n-1}` form an open set. Choose `p_0` in it such that no point `p_r + k V_r` and no point `p_{r+n} + k V_r`, `k` an integer, lies on the boundary of `S*`. This excludes only countably many lines.
Then there is a unique integer `m'` with `p_r + m' V_r` in `S*`, and with `m'' = m_r - m'` we have `p_r + m' V_r + m'' V_r = p_{r+1}` in `S_{r+1}`. The same holds in the second round. All these points lie in open strips, and there are finitely many of
them. So for small `t` the orbit of `p_0` for `P_t` has the integers `m_i` at the old transitions `i != r, r+n`. In particular `m_0` and `m_n` do not change. QED

Starting from the pentagon in the table, Lemma 4 gives `c_n >= 4` for every `n >= 5`. With Theorem A this proves Theorem B. QED

(`certificates.json` also holds explicit polygons for `n = 6, ..., 12`, made by such cuts.)

## 5. Theorem C: every nice polygon violates the unit bound

Constants `C`, `C'`, ... depend only on `P`. Since `eps_n = -eps_0`, some transition `j` in `{0,...,n-1}` is opposite. Shift the notation so that `j = 0`. The first strip of the list is then some `S_{-r}` with `0 <= r <= n-1`. We first study starts `p_0` in `S_0`
and return to `S_{-r}` at the end.

For `rho > 0` let `B_i(rho) = {x in S_i : |F_i(x)| < rho}`. `V_i` is not parallel to `S_i`, so this is a parallelogram with area proportional to `rho`. Let `psi_i : S_i -> S_{i+1}` be the step. Both strips are fundamental domains for `Z V_i`, so `psi_i` is
a bijection up to null sets, and it preserves area because it is a piecewise translation. It preserves `F_i`. On `S_{i+1}` the function `F_{i+1} - F_i` is bounded, because it is an affine function of `H_{i+1}` by Section 2. So, up to null sets, the points `p_i` with `p_0` in `B_0(rho)` fill a set
`Omega_i` with

(5.1) `B_i(rho - C)` contained in `Omega_i`, and `Omega_i` contained in `B_i(rho + C)`, for `0 <= i <= n+1`.

**Lemma 5 (mean value).** Let `D' = eps_0 D`. Then the absolute value of the integral of `D' - 1` over `B_0(rho)` is at most `C`, for all `rho`.

*Proof.* Here `eps_1 = -eps_0`, so Lemma 2 reads

(5.2) `D' - 1 = x_0 + (1-k_0) x_n + (1-k_1) x_1 + x_{n+1} + eps_0 sum_{i=2}^{n-1} eps_i k_i x_i`.

The integral of `x_i` over `p_0` in `B_0(rho)` equals the integral of `H_i - 1/2` over `Omega_i`. Over the parallelogram `B_i(rho - C)` this integral is 0 by symmetry. The rest of `Omega_i` has bounded area by (5.1), and `|H_i - 1/2| <= 1/2`. QED

**Lemma 6 (D' is not constant).** There is `eta > 0`, depending only on `P` and the transition, such that the set of `p_0` in `B_0(rho)` with `D' != 1` has area at least `eta rho - C`.

*Proof.* Use the point `p_1` in `S_1` instead of `p_0`, and the affine coordinates `(h, y) = (H_0(p_1), H_1(p_1))` with `0 < y < 1`. If `h` is fixed and `y` varies, `p_1` moves in the direction `d_0`. By Lemma 1, `L_i(V_i)` and `L_i(V_{i-1})` are `+-1`. So, with `{.}` the fractional part,

(5.3) `x_0 = {h} - 1/2`, `x_1 = y - 1/2`, `x_i = {H_i(p_{i-1})} - 1/2` for `2 <= i <= n+1`, where `H_n = H_0` and `H_{n+1} = H_1`.

*Interval remark.* An interval `I` of length `l` contains a subinterval of length `min(l,1)/4` at distance at least `min(l,1)/8` from all integers. To see this, take a subinterval `I'` of `I` of length `l' = min(l,1)`. If an integer lies in the interior of `I'`,
replace `I'` by the longer of the two parts, which has length at least `l'/2` and no integer in its interior. Take the middle half.

*Step 1.* Fix an integer `k`. We choose intervals `(0,1) = J_1`, `J_2`, ..., `J_{n-1}`, each inside the one before, such that for `h = k` and `y` in `J_i` the numbers `H_2(p_1), ..., H_i(p_{i-1})` stay at distance at least `delta_1` from the integers. Suppose `J_{i-1}` is chosen.
Then `m_1, ..., m_{i-2}` are constant for `h = k`, `y` in `J_{i-1}`, so `p_{i-1} - p_1` is constant. For `2 <= i <= n-1` the edge direction `d_i` is not parallel to `d_0`. So `H_i(p_{i-1})` is an affine function of `y` with slope `g_i != 0` that
depends only on `P`. The interval remark gives `J_i`, with length bounded below by a constant that depends only on `P`. The number `delta_1 > 0` also depends only on `P`.

Let `K` be the largest absolute value of the derivative of `H_i` with respect to `h` at constant `y`, `2 <= i <= n-1`. Put `K = 0` if there is no such `i`. For `delta` with `K delta <= delta_1/2`, the numbers `H_i(p_{i-1})`, `2 <= i <= n-1`, stay at distance at least `delta_1/2` from the integers for all
`(h,y)` with `|h - k| < delta` and `y` in `J_{n-1}`. So on this box `p_{n-1} = p_1 + tau` with a constant vector `tau`.

*Step 2.* On the box, `H_0(p_{n-1}) = h + r` with `r = L_0(tau)`. The next step is discontinuous where `h + r` is an integer. Let `delta < 1/4`. There are two cases.

- Case I: there is a number `k*` with `k* + r` an integer and `|k* - k| < delta/2`. Then `k*` is unique in `(k-delta, k+delta)`. Let the left part be `k - delta < h < k - delta/2` and the right part `k + delta/2 < h < k + delta`. Pair `(h,y)` in the left part with `(h + 3 delta/2, y)` in the right part.
- Case II: there is no such number. Let the left part be `k - delta/2 < h < k` and the right part `k < h < k + delta/2`. Pair `(h,y)` with `(h + delta/2, y)`.

In both cases `p_n - p_1` is constant on the left part and constant on the right part. In Case II the two constants agree. So on each part `H_1(p_n)` equals `y` plus a constant. Apply the interval remark twice, once for each part, and get an interval `J` inside `J_{n-1}`, of length bounded below, such that for `y` in `J` the
number `H_1(p_n)` has distance at least `delta_2` from the integers on both parts. Here `delta_2` in `(0,1/2)` depends only on `P`.

*Step 3.* Compare the right side of (5.2) at paired points with `y` in `J`. Write `Delta` for the value at the right point minus the value at the left point. Then `Delta x_1 = 0`. For `2 <= i <= n-1` no integer is crossed, so `|Delta x_i| <= 2 K delta`. By (5.3), `Delta x_0 <= -1 + 3 delta/2` because `h` crosses the integer `k`.

- Case I: `h + r` crosses exactly one integer, so `Delta x_n = -1 + 3 delta/2 < 0`. Both values of `{H_1(p_n)}` lie in `[delta_2, 1 - delta_2]`, so `Delta x_{n+1} <= 1 - 2 delta_2`. Since `1 - k_0 >= 0` and `sum k_i <= 4` by Lemma 3, the change of (5.2) is at most
  `-1 + 3 delta/2 + 0 + 1 - 2 delta_2 + 8 K delta = -2 delta_2 + (3/2 + 8K) delta`.
- Case II: no integer is crossed by `h + r`, so `Delta x_n = delta/2`. The numbers `H_1(p_n)` agree at paired points, so `Delta x_{n+1} = 0`. The change of (5.2) is at most `-1 + 3 delta/2 + delta/2 + 8 K delta`.

Why no integer is crossed in Case II: `h + r` is an integer for no `h` with `|h - k| < delta/2`.

Now fix `delta` so small that both bounds are negative and the earlier conditions hold. It depends only on `P`. Then `D' - 1` takes different values at paired points, so `D' != 1` at one of them. Pairing is a translation in `(h,y)`. So in each box
`|h - k| < delta`, `y` in `J`, the set `D' != 1` has area at least `eta_0 > 0`, with `eta_0` independent of `k`. The boxes for different `k` are disjoint.

*Step 4.* The points `p_1` with `p_0` in `B_0(rho)` fill `{x in S_1 : |F_0(x)| < rho}` up to null sets. In the coordinates, `F_0 = alpha h + beta y + gamma`. So this set contains the box of every integer `k` with `|alpha|(|k|+1) + |beta| + |gamma| < rho`. Here `alpha != 0`, because `V_0` is not parallel to `d_1`. There are at least
`rho/|alpha| - C` such `k`. The step from `p_0` to `p_1` preserves area, which proves the lemma. QED

**Proof of Theorem C.** By Lemmas 5 and 6, the integrals of `(D'-1)^+` and `(D'-1)^-` over `B_0(rho)` differ by at most `C`. Their sum is at least `eta rho - C`, because `D'` is an integer. So the integral of `(D'-1)^+` is at least `eta rho/2 - C`. By Theorem A `D' - 1 <= 3`. So the set of `p_0` in
`B_0(rho)` with `D' >= 2` has area at least `eta rho/6 - C`.

Next, `|m_0| >= |H_1(p_0)| - 1`, since `|L_1(V_0)| = 1` and `H_1(p_1)` is in `(0,1)`. So `|m_0| >= 5` outside a bounded part of `S_0`. There `|m_0 - m_n| <= 4` forces `m_0` and `m_n` to have the same sign, and (1.2) gives `|N - N'| = |D|`. Hence the set `G` of
`p_0` in `S_0` with `|N - N'| >= 2` at the opposite transition satisfies `area(G cap B_0(rho)) >= eta rho/6 - C'`.

Finally let the list start at `S_{-r}`. The map from the start to `p_0` is a composition of at most `n-1` steps. It is an area preserving bijection up to null sets, and it carries `B_{-r}(rho)` into `B_0(rho + C)` and onto a set that contains `B_0(rho - C)`. So the starts in `B_{-r}(rho)` that violate the unit bound have area at least
`eta rho/6 - C''`. The area of `B_{-r}(rho)` is a constant times `rho`. In a strip, `|F_{-r}(x)|` and `|x|` have a quotient that tends to a positive constant at infinity, so the lower density is positive also when measured by disks. QED

## 6. Theorem D and true outer billiards

**Proof of Theorem D.** Let `P` have rational vertices. Replace `d_i` by the rational vector `D_i = eps_i E_i`, a positive multiple of `d_i`, for `0 <= i <= 2n`. Then `F_i(D_i) != 0`. For a real number `c` put `g_i = c D_i/F_i(D_i)`. Then `F_i(g_i) = c`. The linear form `F_i - F_{i-1} = 2 cr(eps_i E_i, .)`
vanishes on `D_i`, so `F_{i-1}(g_i) = c` too. Hence `F_i(g_{i+1} - g_i) = 0`, and `g_{i+1} - g_i = t_i V_i` with `t_i = c t_i'`, `t_i'` rational. It is not zero, because `g_i` and `g_{i+1}` are not parallel. Take `c` to be a multiple of a common denominator of the `t_i'`. Then all `t_i` are integers. The vector `g_i` is parallel to `S_i`, so
`p_i + g_i` lies in `S_i`, and `(p_i + g_i) + (m_i + t_i) V_i = p_{i+1} + g_{i+1}`. So `p_0 + g_0` has the integers `m_i + t_i`. From `D_{i+n} = -D_i` and `F_{i+n} = -F_i` we get `g_{i+n} = -g_i` and then `t_{i+n} = t_i`. So `D_j = m_j - m_{j+n}` does not change. For large `|c|` the integers `m_j + t_j` and
`m_{j+n} + t_j` have the same sign, and `|N - N'| = |D_j|` for the new start. This is at least the old value `d` by (1.2), so it equals `d` because `d` is maximal. The new starts `p_0 + g_0` leave every bounded set as `|c|` grows. QED

In particular the values 2, 3 and 4 occur arbitrarily far from the polygons in the table of Section 4.

**Outer billiards.** Schwartz states (Luminy notes, Section 3.3, Theorem 3.4 and the text before it, with proofs in arXiv 1004.3025) that far from `P` the square of the outer billiards map moves a point of one strip by single steps `+-v` until it reaches the next strip. So for far starts the counts `N` are
numbers of iterates of the squared outer billiards map. By Theorems C and D the violations are visible in outer billiards itself. `verify.py` confirms this for six far starts (`n = 3, 4, 6`) by iterating the squared map in exact arithmetic.
For example, the hexagon `(29,0),(30,0),(26,29),(0,30),(0,29),(1,4)` with start `(3595/2, 105/2)` has the counts 29 and 33 at the first transition.

## 7. Relation to earlier work

- Schwartz, *Outer Billiards, Arithmetic Graphs, and the Octagon* (arXiv 1006.2782), Section 2.3, remark (iii), notes that for each fixed polygon the difference is bounded by some constant that depends on the polygon. No value is given. New here are a bound
  that does not depend on the polygon, the exact constants for every `n`, and the failure of the bound 1 for every polygon.
- The Luminy notes report experiments in which only the values -1, 0, 1 appeared. Our computations disagree, also for true outer billiards orbits. We do not know which starts or polygons were used in those experiments, and we do not know the reason for the discrepancy.

## 8. What stays open

The exact maximum for one given polygon is not determined. For it we have only the bound (3.1), and Theorem C shows that it is at least 2.
E
grep -n ";" out/proof.md | head; python3 - <<'E'
import re
t=open('/WORK/out/proof.md').read()
print(len(t), [w for w in ('notes_plan.md','brief','prior','review','[setup file]','list_issues.py','notes.md') if w in t])
E

description:
Write the full proof document
````

### TOOL RESULT  2026-12-25T08:12:29

````
25960 []
````

## ASSISTANT  2026-12-25T08:12:46

The proof is written out in full and I've re-read it line by line. What's left is to confirm the two citations it relies on, check for new public issues, and write the summary files.

### TOOL CALL Bash  2026-12-25T08:12:48

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/list_issues.py PC-4687 | head -5; python3 -I $T/read_paper.py 1006.2782 --lines 598-614; grep -n "\[S8\]\|S8\b" runs/luminy.txt | tail -3; python3 -I $T/read_paper.py 1004.3025 --lines 150-182; python3 --version; /TOOLS/python3 -c "import numpy,sys;print(sys.version.split()[0],numpy.__version__)"; date -u

description:
Recheck issues and verify the citations
````

### TOOL RESULT  2026-12-25T08:12:49

````
0 issue(s) name PC-4687
  598: (ii)
  599: By construction the arithmetic graph is a lattice path
  600: in that its vertices lie in $Z$ $\mbox{\boldmath{$ $}}^{n}$. As remarked in the
  601: introduction, one should compare the lattice paths of
  602: [ V ].
  603: 
  604: (iii)
  605: There is a constant $C^{\prime}$, depending only on $P$,
  606: such that $|m_{k+n}-m_{k}|<C^{\prime}$. The reason is that
  607: the successive points $p_{1},...,p_{2n}$ are the
  608: vertices of a convex polygon that is centrally symmetric
  609: to within a bounded error. Hence,
  610: the edges of $\Gamma(P,p)$ have length at most $C$,
  611: for some constant $C$ depending only on $P$.
  612: This property is important when we take
  613: rescaled limits of the graph.
  614: 
799:                             Wenowmentionthemainresultof[S8], which establishes a much deeper
1315:                   1. Replace outer billiards with the pinwheel map. See [S8].
1373:          [S8] R. E. Schwartz, Outer Billiards and the Pinwheel Map, J. Modern Dy-
  150: whichever point is closer to $\Sigma$.
  151: 
  152: The map $\mu$ moves points “one step” closer to
  153: lying in $\Sigma$, if they don’t already lie in $\Sigma$.
  154: Note that $\mu$ is not defined on the boundary $\partial\Sigma$.
  155: 
  156: Let $R$ $R$ $\mbox{\boldmath{$ $}}^{2}_{n}=\mbox{\boldmath{$ $}}^{2}\times\{1,...,n\}$, with indices taken
  157: mod $n$. We define the
  158: pinwheel map $R$ $R$ $\psi^{*}:\mbox{\boldmath{$ $}}^{2}_{n}\to\mbox{\boldmath{$ $}}^{2}_{n}$ by the
  159: following conditions.
  160: 
  161: •
  162: 
  163: $\psi^{*}(p,k)=(\mu_{k+1}(p),k+1)$ if $\mu_{k+1}(p)=p$.
  164: 
  165: •
  166: 
  167: $\psi^{*}(p,k)=(\mu_{k+1}(p),k)$ if $\mu_{k+1}(p)\not=p$.
  168: 
  169: In other words, we try to move $p$ by the $(k+1)$st strip map.
  170: If the point doesn’t move, we increment the index and
  171: give the next strip map a chance to move the point.
  172: 
  173: Let $\psi$ denote the second iterate of the
  174: outer billiards map. We define $\psi$ to be
  175: the identity inside the polygon $P$.
  176: Let $R$ $R$ $\pi:\mbox{\boldmath{$ $}}_{n}^{2}\to\mbox{\boldmath{$ $}}^{2}$ be the projection map.
  177: A section is a map $R$ $R$ $\iota:\mbox{\boldmath{$ $}}^{2}\to\mbox{\boldmath{$ $}}^{2}_{n}$
  178: such that $\pi\circ\iota$ is the identity.
  179: 
  180: ###### Theorem 1.1 (Pinwheel)
  181: 
  182: There is a section $R$ $R$ $\iota:\mbox{\boldmath{$ $}}^{2}\to\mbox{\boldmath{$ $}}^{2}_{n}$ such that
Python 3.12.9
3.12.9 2.5.5
Fri Dec 25 08:12:49 UTC 2026
````

### TOOL CALL Bash  2026-12-25T08:13:23

````
command:
cd /WORK
sed -i 's/Lemma 7 of proof.md/Lemma 4 of proof.md/' out/src/make_certificates.py
sed -i 's/# Lemma 4(i)/# Lemma 3(i)/; s/"Lemma 4 fails"/"Lemma 3 fails"/' out/verify.py
sed -i 's/^08:15 UTC/08:05 UTC/; s/^08:20 UTC/08:10 UTC/' notes.md; echo "08:13 UTC: proof.md written. Remaining: README, summary.json, sources, log." >> notes.md
cp code/fast.py out/src/search.py; sed -i '1i """Floating point search near the extremal shapes (n = 4, 5, 6). Usage: python3 search.py N SEED POLYGONS. Prints improvements only."""' out/src/search.py
for n in 4 5 6; do tail -qn1 runs/fast_$n.*.log; done | cut -c1-420 > out/runs/search_best.log
cat > out/README.md <<'E'
# PC-4687: the unit bound on pinwheel strip-count differences is false

**Answer: no.** The triangle (0,0),(1,0),(0,1) with the start (5/3,5/3) has the strip counts (0,2,0) in the first round and (2,0,2) in the second.
The full picture is as follows. Let `c_n` be the largest `|N-N'|` over all convex n-gons without parallel sides, all transitions and all starts. Then
`c_3 = 2`, `c_4 = 3`, and `c_n = 4` for every `n >= 5`. Moreover every such polygon violates the bound 1, on a set of starts of positive lower density.

## Claims

1. **Identity and upper bounds.** The signed difference is an explicit affine function of the relative heights of the orbit points in their strips. With an area bound for the
   difference body this gives `|N-N'| <= 4` for every polygon, `<= 3` for quadrilaterals and `<= 2` for triangles. (Proof: Sections 2 and 3. The program tests the identity and the bounds exactly on random data.)
2. **Triangles.** The value 2 is attained, so `c_3 = 2`.
3. **Quadrilaterals.** The value 3 is attained, by (4,0),(10,0),(0,10),(0,9) with the start (39/2,39/2). So `c_4 = 3`.
4. **All n >= 5.** The value 4 is attained, by (23,0),(24,0),(21,22),(0,24),(0,21) with the start (287/2,95/2), and for every larger n by cutting small corners. So `c_n = 4`. (The program checks explicit examples for n = 5 to 12.)
5. **Every polygon fails.** For every polygon without parallel sides and every first strip, the starts with `|N-N'| >= 2` have positive lower density. (Proof: Section 5. The program finds a violating start for each of 111 test polygons.)
6. **Far starts and outer billiards.** For polygons with rational vertices the maximal differences occur arbitrarily far away. The counts of six far starts agree with the numbers of iterates of the squared outer billiards map.

## Reproduce

`python3 -I verify.py` (standard library only, exact rational arithmetic, a few seconds). It reads `certificates.json`, prints one line per claim and runs negative controls. The output is in `check_output.txt`.

- `proof.md`: full proofs.
- `src/search.py`, `runs/search_best.log`: the floating point search that suggested the examples.
- `src/make_certificates.py`, `runs/certificates.log`: construction of `certificates.json`. Run `python3 -I src/make_certificates.py PATH_OF_THIS_FOLDER`.
- `src/averages.py`, `runs/averages.log`: an illustration of the mean value argument behind claim 5 (floating point, not part of the proof).

## What stays open

The exact maximum for one given polygon. The proof gives an explicit upper bound for it and the lower bound 2.

The source reports that experiments showed only the values -1, 0, 1. Our exact computations disagree. We do not know the reason for the discrepancy.

## Closest earlier result

R. Schwartz, arXiv 1006.2782, Section 2.3, remark (iii): for each fixed polygon the difference is bounded by a constant that depends on the polygon, with no value given.
New here are a bound independent of the polygon, the exact constants for every n, and the failure of the unit bound for every polygon.
E
cat >> out/sources.md <<'E'

Opened again in this session: Luminy notes, Sections 2.6, 3.3, 3.4 (statement), 3.5. arXiv 1006.2782, Section 2.3, remark (iii). arXiv 1004.3025, Section 1.2.

Searches repeated on 2026-12-25 (result pages only): the exact claim, personal pages and Zenodo records on the pinwheel map, and the general statement (uniform bound for the change of step counts per turn).
Nothing on this question was found. The public issue search shows no issue on this problem.
E
cat >> out/log.md <<'E'
- 2026-12-25 07:59 UTC: Started the main session. Checked the definitions again in Sections 2.6, 3.3 and 3.5 of the notes. No public issue on the problem.
- 2026-12-25 08:03 UTC: Derived the difference identity and the bound by the area of the difference body. It predicts the maxima 2, 3, 4, 4, ... and shows which shapes are extremal. A search near these shapes (15 processes) reached 3 for n = 4 and 4 for n = 5, 6, never more.
- 2026-12-25 08:08 UTC: Built exact certificates for n = 3 to 12 (corner cuts from n = 6 on) and the checker.
- 2026-12-25 08:09 UTC: Dead end: no far pentagon start with difference 4 and a comparison with outer billiards was found by random sampling. The translated start has counts near one million. Used a hexagon for the comparison.
- 2026-12-25 08:10 UTC: The proof that every polygon violates the bound first missed the case of a cut parallel to the tile boundary. The jump of the identity covers this case too. The averages over far starts agree with the mean value lemma.
- 2026-12-25 08:12 UTC: Wrote the proof. Repeated the public issue search and the web searches. Nothing new.
E
cat > /tmp/r.py <<'E'
import json,sys
r=dict([setup field],claim="full solution",
title="No: the sharp bound is 2 for triangles, 3 for quadrilaterals, 4 for n >= 5, and every polygon exceeds 1",
open_part="The whole question: must |N-N'| <= 1 for every transition, polygon and start? Schwartz's Luminy notes (Section 3.5) leave this open: \"I don't know if this always happens.\"",
builds_on="None",
result="The answer is no. For the triangle (0,0),(1,0),(0,1) and the start (5/3,5/3) the strip counts are (0,2,0) in the first round and (2,0,2) in the second. The sharp constant is found for every n: the largest value of $|N-N'|$ over all convex n-gons without parallel sides is 2 for n = 3, 3 for n = 4, and 4 for every n >= 5. The upper bounds follow from an exact identity that writes the signed difference as an affine function of the relative heights of the orbit points in their strips, combined with an area bound for the difference body P - P. The value 3 is attained by the quadrilateral (4,0),(10,0),(0,10),(0,9) from (39/2,39/2), and the value 4 by the pentagon (23,0),(24,0),(21,22),(0,24),(0,21) from (287/2,95/2). Cutting small corners gives 4 for every larger n. Moreover every convex polygon without parallel sides violates the unit bound, on a set of starts of positive lower density, so violations occur arbitrarily far from every polygon. For six far starts the counts were also compared with the squared outer billiards map, and they agree exactly.",
checker_note="verify.py codes the pinwheel step from the wording of the question in exact rational arithmetic, checks the certificates for n = 3 to 12, and tests the identity and the bounds on 1512 random cases. The upper bounds, the case of all n and the density statement are proved in proof.md.",
sources=["R. E. Schwartz, PETs and Polygonal Outer Billiards (Luminy lecture notes), https://www.math.brown.edu/reschwar/MathNotes/luminy.pdf, strips, lattices and pinwheel map (Sections 2.6, 3.3), the spectrum and the open sentence (Section 3.5)",
"R. E. Schwartz, Outer Billiards and the Pinwheel Map, arXiv 1004.3025, https://arxiv.org/abs/1004.3025, definition of strips and pinwheel map (Section 1.2)",
"R. E. Schwartz, Outer Billiards, Arithmetic Graphs, and the Octagon, arXiv 1006.2782, https://arxiv.org/abs/1006.2782, Section 2.3, remark (iii), bound by a constant depending on the polygon",
"Dissipative outer billiards: a case study, arXiv 1310.4724, https://arxiv.org/abs/1310.4724, introduction, orbits about the equilateral triangle are periodic (background only)"],
software="Python 3.12.9 (standard library for the checker), numpy 2.5.5 (search and illustration only)",
notes=["Method: a telescoping identity for the signed difference, the bound area(P-P) <= 4A for a parallelogram of area A around P, and a mean value plus jump argument for the density statement.",
"Hypotheses: convex polygon without parallel sides, starts with defined iterates, any choice of the first strip.",
"Stays open: the exact maximum for one given polygon. The proof gives an explicit upper bound and the lower bound 2.",
"Closest earlier result: arXiv 1006.2782, Section 2.3, remark (iii), a bound by an unspecified constant depending on the polygon. New: a bound independent of the polygon, the sharp constants for every n, and failure of the unit bound for every polygon.",
"The source reports experiments with only the values -1, 0, 1. The exact computations here disagree, also for true outer billiards orbits. The reason for the discrepancy is not known.",
"The comparison with outer billiards for all far starts uses Theorem 3.4 of the Luminy notes. The main claims do not depend on it."],
[setup field])
assert len(r['title'])<=110,len(r['title'])
json.dump(r,open(sys.argv[1],'w'),indent=1)
print(len(r['title']),[k for k,v in r.items() if ';' in str(v)])
E
python3 -I /tmp/r.py $PWD/out/summary.json; rm /tmp/r.py
rm -rf out/__pycache__; T=$(mktemp -d); cp -r out/. $T/; (cd $T && python3 -I verify.py > o.txt; echo exit $?; cp o.txt $OLDPWD/out/check_output.txt); cut -c1-110 out/check_output.txt; rm -r $T
grep -l ";" out/*.md; grep -nE "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|list_issues\.py|notes\.md|[setup file]" -r out | head; ls -R out | head -30; du -sh out; date -u

description:
Write remaining deliverables and rerun the checker from a clean copy
````

### TOOL RESULT  2026-12-25T08:13:26

````
103 []
exit 0
CLAIM 1: PASS  difference identity and the bounds exact on 1512 random (polygon, transition, start) triples, s
CLAIM 2: PASS  triangle with difference 2 (upper bound 2: proof.md, tested in claim 1)
CLAIM 3: PASS  quadrilateral with difference 3 (upper bound 3: proof.md, tested in claim 1)
CLAIM 4: PASS  difference 4 for n = [5, 6, 7, 8, 9, 10, 11, 12] (all n >= 5 and the upper bound 4: proof.md)
CLAIM 5: PASS  a start with difference at least 2 found exactly for 111 of 111 polygons (random n = 3..12, kit
CLAIM 6: PASS  far starts, counts equal those of the squared outer billiards map, first transition n=3: 30 and
NEGATIVE CONTROLS: PASS  inner point gives difference 0, square rejected, altered certificate rejected
out:
README.md
certificates.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
averages.log
certificates.log
search_best.log

out/src:
averages.py
make_certificates.py
search.py
112K	out
Fri Dec 25 08:13:26 UTC 2026
````

## ASSISTANT  2026-12-25T08:13:29

Done.

## USER  2026-12-25T12:21:00

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T12:21:05

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 15000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-4687 | head

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-25T12:21:05

````
Fri Dec 25 12:21:05 UTC 2026
.:
total 116
drwxrwxr-x   7 user user  4096 Dec 25 12:21 .
drwxrwxr-x 541 user user 24576 Dec 25 12:21 ..
-rw-rw-r--   1 user user  4386 Dec 25 03:00 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 08:09 code
drwxrwxr-x   5 user user  4096 Dec 25 07:58 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
-rw-rw-r--   1 user user  2446 Dec 25 08:13 notes.md
drwxrwxr-x   4 user user  4096 Dec 25 08:13 out
-rw-rw-r--   1 user user  3693 Dec 25 03:00 notes_plan.md
-rw-rw-r--   1 user user  5337 Dec 25 07:59 notes_literature.md
-rw-rw-r--   1 user user  7708 Dec 25 12:21 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 25 08:10 runs

out:
total 88
drwxrwxr-x 4 user user  4096 Dec 25 08:13 .
drwxrwxr-x 7 user user  4096 Dec 25 12:21 ..
-rw-rw-r-- 1 user user  3055 Dec 25 08:13 README.md
-rw-rw-r-- 1 user user  4383 Dec 25 08:10 certificates.json
-rw-rw-r-- 1 user user   919 Dec 25 08:13 check_output.txt
-rw-rw-r-- 1 user user  2196 Dec 25 08:13 log.md
-rw-rw-r-- 1 user user 25960 Dec 25 08:12 proof.md
-rw-rw-r-- 1 user user  3722 Dec 25 08:13 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 08:13 runs
-rw-rw-r-- 1 user user  1381 Dec 25 08:13 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 08:13 src
-rw-rw-r-- 1 user user 13912 Dec 25 08:13 verify.py
  52 1334 7708 notes_review.md
[setup line removed]
Closest earlier result: Schwartz, arXiv 1006.2782, Section 2.3, remark (iii): |m_{k+n}-m_k| < C' with C' depending only on P, no value, no counterexample to the bound 1
[setup line removed]

# Does it settle the whole question?

The question has one part: "Must |N-N'| <= 1 for every transition, for every such polygon and every starting point with defined iterates?"

- Status: settled. The answer is no.
- Settling claim: the triangle (0,0),(1,0),(0,1) with start (5/3,5/3) has counts (0,2,0) and then (2,0,2). All iterates are interior points of the strips.
- Narrowing: none. The model is the one in the problem entry (convex polygon without parallel sides, strip with the edge line as one boundary and the line through the farthest vertex as centre, cyclic order by unoriented direction, v fixed by the two stated conditions, list traversed twice, N and N' the two values of |m|). One exact counterexample answers a "for every" question in full.
- The submission proves more than was asked: sharp constants 2, 3, 4 for n = 3, n = 4, n >= 5, and failure of the bound for every polygon.

# What I checked and how

All code is my own, in exact rational arithmetic, written from the wording of the question. The vector v is found by testing the two literal conditions (tiling and "no other strip in between" on a far line), not by a formula.

1. Statement. I read Sections 3.3 and 3.5 of the Luminy notes. The strips, the two conditions on v and the quoted open sentence agree with the problem entry and with the submission. The spectrum is (N_0 - N_{2n}, ..., N_{2n-2} - N_{4n-2}) with strips X_0, X_2, ... and indices mod 2n, so it compares a transition with the same transition one round later. This is the comparison in the problem entry and in remark (iii) of arXiv 1006.2782.
2. Base examples (my code).
   - Triangle, start (5/3,5/3): counts [0,2,0] and [2,0,2]. I also checked the table in Section 0 of
[... 5745 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:31

````
command:
cd /WORK; PY=/TOOLS/python3; export OMP_NUM_THREADS=1
cat > code/two.py <<'E'
import sys
sys.path.insert(0,sys.argv[1]);import verify as v
from fractions import Fraction as F
Q=v.Pin([(4,0),(10,0),(0,10),(0,9)])
for first in range(4):
    try: m,p=Q.run((F(-799,2),F(5,2)),first,16)
    except v.Undefined: print(first,'undef');continue
    print('first',first,[[abs(t) for t in m[i:i+4]] for i in (0,4,8,12)],'billiards',v.billiard_counts(Q.P,p,m)==[abs(t) for t in m])
E
python3 -I code/two.py out
cat > out/src/two_rounds.py <<'E'
"""Floating point samples for the second reading of the spectrum (transition k against k+2n, two rounds later).
Usage: python3 two_rounds.py. Prints, per polygon, the largest difference and the fraction of starts with a difference >= 2, for both readings."""
import numpy as np
rng = np.random.default_rng(7); cr = lambda a, b: a[0]*b[1]-a[1]*b[0]
def sample(P, N=60000):
    n = len(P); S = []
    for i in range(n):
        e = P[(i+1) % n]-P[i]; h = [cr(e, q-P[i]) for q in P]; s = 1 if (e[1] > 1e-12 or (abs(e[1]) <= 1e-12 and e[0] > 0)) else -1
        S.append((np.arctan2(s*e[1], s*e[0]) % np.pi, s, e, P[i], P[int(np.argmax(h))], max(h)))
    S.sort(key=lambda t: t[0]); V = [2*((t+e)-f) if s == 1 else 2*(f-(t+e)) for _, s, e, t, f, h in S]
    H = lambda i, x: (S[i % n][2][0]*(x[1]-S[i % n][3][1])-S[i % n][2][1]*(x[0]-S[i % n][3][0]))/(2*S[i % n][5])
    e = S[0][2]; r = 2*S[0][5]/(e@e); c = rng.uniform(-300, 300, N)*max(1, r)
    x = S[0][3][:, None]+np.outer(e, c)+np.outer(np.array([-e[1], e[0]])*r, rng.uniform(0, 1, N)); m = []
    for k in range(4*n):
        v = V[k % n]; L = cr(S[(k+1) % n][2], v)/(2*S[(k+1) % n][5]); t = -np.floor(H(k+1, x))*np.round(L); x = x+np.outer(v, t); m.append(np.abs(t))
    m = np.array(m).reshape(4, n, -1); out = []
    for lag in (1, 2): d = np.abs(m[:2]-m[lag:lag+2]).max((0, 1)); out.append((int(d.max()), round(float((d >= 2).mean()), 4)))
    return out
print("polygon | one round later (max, fraction >=2) | two rounds later (max, fraction >=2)")
for n in (3, 5, 7, 9, 11, 13):
    a = 2*np.pi*np.arange(n)/n+.1; print(f"regular {n} |", *sample(np.stack([np.cos(a), np.sin(a)], 1)), sep="  ")
print("quadrilateral of the table |", *sample(np.array([(4, 0), (10, 0), (0, 10), (0, 9)], float)), sep="  ")
for A in (.3, .618034, 1.7): print(f"kite {A} |", *sample(np.array([(-1, 0), (0, -1), (A, 0), (0, 1)], float)), sep="  ")
E
$PY -I out/src/two_rounds.py | tee out/runs/two_rounds.log; rm -rf out/__pycache__

description:
Reproduce the two-round example exactly and sample the second reading
````

### TOOL RESULT  2026-12-25T12:21:31

````
first 0 [[20, 16, 31, 35], [20, 16, 33, 35], [22, 16, 33, 37], [21, 17, 34, 37]] billiards True
1 undef
2 undef
3 undef
polygon | one round later (max, fraction >=2) | two rounds later (max, fraction >=2)
regular 3 |  (2, 0.1229)  (0, 0.0)
regular 5 |  (2, 0.3953)  (1, 0.0)
regular 7 |  (2, 0.5108)  (1, 0.0)
regular 9 |  (2, 0.4307)  (1, 0.0)
regular 11 |  (2, 0.6302)  (1, 0.0)
regular 13 |  (2, 0.6627)  (1, 0.0)
quadrilateral of the table |  (3, 0.329)  (2, 0.0368)
kite 0.3 |  (2, 0.2827)  (2, 0.0965)
kite 0.618034 |  (2, 0.3473)  (2, 0.1395)
kite 1.7 |  (2, 0.345)  (2, 0.1355)
````

### TOOL CALL WebSearch  2026-12-25T12:21:32

````
query:
Gutkin Simanyi "Dual polygonal billiards and necklace dynamics" pdf quasi-rational polygon proof necklaces

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T12:21:33

````
query:
Vivaldi Shaidenko "Global stability of a class of discontinuous dual billiards" OR Kolodziej "The antibilliard outside a polygon" full text pdf

mode:
standard
````

### TOOL RESULT  2026-12-25T12:21:38

````
Web search results for query: "Vivaldi Shaidenko "Global stability of a class of discontinuous dual billiards" OR Kolodziej "The antibilliard outside a polygon" full text pdf"

Links: [{"title":"Global stability of a class of discontinuous dual billiards","url":"https://portal.mardi4nfdi.de/wiki/Publication:1107889"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/on-mosers-boundedness-problem-of-dual-billiards/8E51EF2DD4162CE51DC0C3F92ECD6F03"},{"title":"Pointwise periodic maps with quantized first integrals","url":"https://arxiv.org/pdf/2010.12901"},{"title":"Hyperbolic outer billiards : a first example","url":"https://arxiv.org/pdf/math/0601338"},{"title":"On some rational piecewise linear rotations","url":"https://arxiv.org/pdf/2306.17543"},{"title":"Complexity of piecewise convex transformations in two dimensions, with applications to polygonal billiards","url":"https://arxiv.org/pdf/math/0412335"},{"title":"On three-periodic trajectories of multi-dimensional dual billiards","url":"https://arxiv.org/pdf/math/0302254"},{"title":"Aperiodic points for outer billiards","url":"https://arxiv.org/pdf/2311.09643"},{"title":"Unbounded orbits in $C^1$-generic centrally symmetric strictly convex outer billiards","url":"https://arxiv.org/pdf/2610.06418"},{"title":"Outer Billiards and Tilings of the Hyperbolic Plane","url":"https://arxiv.org/pdf/1311.1930"}]

I didn't find a full-text PDF for either paper in this search. The results only show bibliographic references to them.

- **Vivaldi & Shaidenko, "Global stability of a class of discontinuous dual billiards":** Several papers cite it as Comm. Math. Phys. 110 (1987), 625–640. The MaRDI portal page for the title lists citing works but no full text. Its entry is at portal.mardi4nfdi.de/wiki/Publication:1107889.
- **Kolodziej, "The antibilliard outside a polygon":** The only hit is a reference in Li's arXiv paper on outer billiards, which cites it as R. Kolodziej, The antibilliard outside a polygon. Bull. Pol. Acad. Sci. 37 (1989), 163–168. That is a 1989 Polish Academy of Sciences bulletin article, so I'd check the Polish journal archive or a library for a copy.

For a free copy, try a university library, the Communications in Mathematical Physics archive on Springer, or the Bulletin of the Polish Academy of Sciences archive. Searching with the exact titles plus "Springer" or "Bull. Pol. Acad. Sci." may also turn up a scan.


````

### TOOL RESULT  2026-12-25T12:21:38

````
Web search results for query: "Gutkin Simanyi "Dual polygonal billiards and necklace dynamics" pdf quasi-rational polygon proof necklaces"

Links: [{"title":"Aperiodic points for dual billiards","url":"https://ar5iv.labs.arxiv.org/html/2311.09643"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0704.0390v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0412335v2"},{"title":"Outer billiard outside regular polygons","url":"https://arxiv.org/pdf/0912.5263"},{"title":"www.math.brown.edu","url":"https://www.math.brown.edu/reschwar/MathNotes/luminy.pdf"},{"title":"math.mit.edu","url":"https://math.mit.edu/research/highschool/primes/materials/2025/Park.pdf"},{"title":"Hyperbolic outer billiards : a first example","url":"https://arxiv.org/pdf/math/0601338"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2311.09643.pdf"},{"title":"Aperiodic points for outer billiards","url":"https://arxiv.org/html/2311.09643v4"},{"title":"On three-periodic trajectories of multi-dimensional dual billiards","url":"https://arxiv.org/pdf/math/0302254"}]

The search didn't turn up the Gutkin–Simanyi paper itself or a PDF of it. It did turn up secondary sources that describe the paper's results and citation details.

- **Citation details conflict.** One reference lists it as *Comm. Math. Phys.* 143 (1989), pp. 431–450 (Gutkin, E. and Simanyi, N. Dual polygonal billiards and necklace dynamics. Comm. Math. Phys., 143:431–450, 1989.). Another gives the same pages with 1991 (Gutkin, N. Simanyi, Dual polygonal billiards and necklace dynamics. Comm. Math. Phys., 143 (1991), 431–450.). The volume and pages match, so the year is the only discrepancy.
- **Main result.** Papers that cite it say that Gutkin and Simányi showed in 1992 that for regular outer billiards, orbits about a certain class of polygons called quasi-rational polygons are bounded. The truncated sentence is cut off in the snippet, so the exact wording is unknown. Another source notes that the boundedness result for quasi-rational polygons is the celebrated result of Vivaldi-Shaidenko, Kolodziej, and Gutkin-Simanyi that all orbits are bounded for so-called quasi-rational polygons.
- **Necklace construction.** Gutkin's necklace construction is described in a 2026 MIT high-school paper, which says the necklace polygon is the polygonal line traced by a process that is closed; i.e., A2n+1 = A1. That paper's definition of quasi-rationality is built on this necklace polygon.
- **Open question.** The 2023 paper "Aperiodic points for outer billiards" cites Gutkin–Simányi's open question about whether quasi-rational but non-rational polygons can have non-periodic outer billiard orbits, and says it settles the conjecture. That paper concerns regular polygons, and the snippet doesn't establish the full scope of the answer.

For the proof itself, I'd check the Comm. Math. Phys. article directly through Springer or a university library, or try a search for the paper's arXiv or author-hosted copy.


````

### TOOL CALL Bash  2026-12-25T12:22:44

````
command:
cd /WORK; cp -r out runs/out_before_revision
cat > code/revise.py <<'E'
import json
def sub(path,pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
    open(path,'w').write(s)
# ---------------- verify.py
sub('out/verify.py',[
('def check_identity(Q, p, first, sabotage=False):','''SABOTAGE = ("constant term dropped", "all k_i halved", "one middle sign flipped", "x_1 and x_(n+1) exchanged", "k_0 replaced by 1")
def check_identity(Q, p, first):'''),
('''    rhs = F(eps[0]-eps[1], 2) + eps[0]*x[0] + eps[0]*(1-ka[0])*x[n] - eps[1]*(1-ka[1])*x[1] - eps[1]*x[n+1]
    rhs += sum(eps[k]*ka[k]*x[k] for k in range(2, n))
    if sabotage: rhs -= F(eps[0]-eps[1], 2)      # negative control: constant term dropped
''','''    def formula(const, ka, eps, x, k0):
        return const + eps[0]*x[0] + eps[0]*(1-k0)*x[n] - eps[1]*(1-ka[1])*x[1] - eps[1]*x[n+1] + sum(eps[k]*ka[k]*x[k] for k in range(2, n))
    const = F(eps[0]-eps[1], 2); rhs = formula(const, ka, eps, x, ka[0])
    # negative controls: five wrong versions of the identity. None marks a case where the wrong version coincides with the true one.
    half = [t/2 for t in ka]; flip = eps[:2]+[-eps[2]]+eps[3:]; swap = [x[0], x[n+1]]+x[2:n+1]+[x[1]]
    wrong = [formula(F(0), ka, eps, x, ka[0]) if const else None, formula(const, half, eps, x, half[0]),
             formula(const, ka, flip, x, ka[0]), formula(const, ka, eps, swap, ka[0]) if x[1] != x[n+1] else None,
             formula(const, ka, eps, x, F(1)) if ka[0] != 1 else None]
'''),
('eps[0] != eps[1], R, ka\n','eps[0] != eps[1], R, ka, wrong\n'),
('cnt = 0; ctrl = 0; top = {}','cnt = 0; tried = [0]*5; rejected = [0]*5; top = {}'),
('D, rhs, df, opp, R, ka = check_identity','D, rhs, df, opp, R, ka, wrong = check_identity'),
('                    if opp: ctrl += check_identity(Q, p, first, True)[1] != D\n','''                    for k, w in enumerate(wrong):
                        if w is not None: tried[k] += 1; rejected[k] += w != D
'''),
('ok = ctrl > 0 and all(','ok = all(t > 100 and r >= F(99, 100)*t for t, r in zip(tried, rejected)) and all('),
('f"sabotaged identity rejected {ctrl} times"','"wrong versions rejected: " + ", ".join(f"{s} {r}/{t}" for s, r, t in zip(SABOTAGE, rejected, tried))'),
('def main():','''def second_reading(c, rng):
    """transition k against k+2n (two rounds later). Exact example with a change of 2, and random tests of the remarks in Section 7 of proof.md"""
    Q = Pin([tuple(map(F, v)) for v in c['P']]); n = Q.n; m, pts = Q.run(tuple(map(F, c['p'])), c['first'], 4*n)
    ab = [abs(t) for t in m]; ok = ab == c['counts'] and abs(ab[0]-ab[2*n]) == 2 and billiard_counts(Q.P, pts, m) == ab
    top = {}
    for n in range(3, 9):
        for _ in range(8):
            Z = random_polygon(rng, n); got = 0
            while got < 20:
                try: m, _p = Z.run(Z.random_start(rng), 0, 4*n)
                except Undefined: continue
                got += 1; top[n] = max(top.get(n, 0), max(abs(abs(m[k])-abs(m[k+2*n])) for k in range(2*n)))
    ok &= top[3] == 0 and max(top.values()) <= 7
    return ok, f"transition k against k+2n: exact quadrilateral example changes from {ab[0]} to {ab[2*c['n']]}, equal to outer billiards counts. Random tests: 0 for triangles, never above 7"

def main():'''),
('    # negative controls\n','''    sr, msg = second_reading(next(c for c in certs if c['kind'] == 'two rounds'), rng); allok &= sr
    print(f"SECOND READING: {'PASS' if sr else 'FAIL'}  {msg}", flush=True)
    # negative controls
'''),
])
sub('out/src/make_certificates.py',[
("def cert(kind, Q, p, first, note):\n","def cert(kind, Q, p, first, note):\n"),
("Q, p = Q5, p5; s0","""p2 = (F(-799, 2), F(5, 2)); m2, _ = Q4.run(p2, f4, 16)      # second reading: four rounds
out.append(dict(kind='two rounds', n=4, P=[[str(c) for c in v] for v in Q4.P], p=[str(c) for c in p2], first=f4, counts=[abs(t) for t in m2], note='four rounds'))
Q, p = Q5, p5; s0"""),
("successive corner cuts (Lemma 4 of proof.md)","successive corner cuts, not small, each checked exactly"),
])
# ---------------- proof.md
sub('out/proof.md',[
('''## 1. Notation
''','''**Which rounds are compared.** The question as stated compares the two visits of a transition when the list is traversed twice, so it compares consecutive rounds. This is the reading used in Sections 1 to 6.
The printed indices in Section 3.5 of the notes can also be read as a comparison two rounds apart. Section 7 shows by an exact example that the bound 1 fails for that reading too.

## 1. Notation
'''),
('''A line parallel to `v`, far from the origin, meets each strip not parallel to `v` in a bounded interval. Along the line the angle of the point runs monotonically through an open interval
of length `pi` between the direction of `v` and its opposite. Far out, the intervals are disjoint and they are ordered by the angles of the strips, counted mod `pi` from the
direction of `v`.''','''Consider the line `{x : cr(v,x) = c}`, with the coordinate `t = <x,v>/|v|^2` along it, for large `|c|`. A strip parallel to `v` does not meet it. Let `S_i` be not parallel to `v`, and let `alpha_i` in `(0,pi)` be the angle from `v` to the
unoriented direction of `S_i`, counted counterclockwise. The line meets `S_i` in an interval whose length does not depend on `c`. The centre line of `S_i` consists of the points `w_i + r u` with a unit vector `u` at the angle `alpha_i` from `v`. It meets the
line where `r |v| sin(alpha_i) = c - cr(v,w_i)`. There `t = r cos(alpha_i)/|v| + <w_i,v>/|v|^2 = c cot(alpha_i)/|v|^2 + O(1)`, with a bounded term that does not depend on `c`. The angles `alpha_i` are different and the cotangent is strictly decreasing on `(0,pi)`.
So for large `|c|` the intervals are disjoint, and they are ordered along the line by the angles `alpha_i` (in one or the other sense, according to the sign of `c`).'''),
('''(`certificates.json` also holds explicit polygons for `n = 6, ..., 12`, made by such cuts.)''','''(`certificates.json` also holds explicit polygons for `n = 6, ..., 12`. They are made by cutting corners one after the other. These cuts are not small, so Lemma 4 is not used for them. Each polygon is checked exactly.)'''),
('''Suppose `J_{i-1}` is chosen.
''','''Suppose `J_{i-1}` is chosen.
The line `h = k` serves only as a reference inside the box. For `h = k` the point `p_0` would lie on the boundary of `S_0`, but `p_1` is an interior point of `S_1`. In this step `p_2, ..., p_{n-1}` are computed from `p_1` alone, and `p_0` is not used. Step 3 uses only points with `h != k`, where `p_0` is defined.
'''),
('## 7. Relation to earlier work\n','''## 7. The comparison two rounds apart

In Section 3.5 of the notes, `N_k` is introduced through `p_{2k+2} - p_{2k}`, but the spectrum is written as `(N_0 - N_{2n}, N_2 - N_{2n+2}, ..., N_{2n-2} - N_{4n-2})`. The strips there are `X_0, X_2, ..., X_{2n-2}`. If the subscript of `N` is the index of the point
or strip, then `N_0` and `N_{2n}` belong to the same transition in consecutive rounds. This is the question as stated at the top, and it is also the comparison of `m_k` and `m_{k+n}` in arXiv 1006.2782. If `N_k` is taken literally from `p_{2k+2} - p_{2k}`, then `N_0` and `N_{2n}` are two rounds apart.

**The bound 1 fails for the second reading too.** Take the quadrilateral `(4,0),(10,0),(0,10),(0,9)`, the first strip of the horizontal edge, and the start `(-799/2, 5/2)`. The counts in four rounds are

`20,16,31,35`, then `20,16,33,35`, then `22,16,33,37`, then `21,17,34,37`.

The first transition changes from 20 in round 1 to 22 in round 3. `verify.py` checks this exactly, and also that the 16 counts are those of the squared outer billiards map. So the answer to the question is no for both readings.

**What is known for the second reading.** Continue the orbit for four rounds with `V_{i+n} = -V_i`. Then `m_0 - m_{2n} = D_0 + D_n` with `D_0 = m_0 - m_n` and `D_n = m_n - m_{2n}`.

- *At most 7 for every polygon.* The constant term of `D_n` in Lemma 2 is `(eps_n - eps_{n+1})/2 = -(eps_0 - eps_1)/2`, and the number `R` is the same for both. So (3.1) gives `|D_0 + D_n| < 2R < 8`, and the difference is at most 7. We do not claim that 7 is sharp.
- *Zero for triangles.* The vertices `a_i, b_i` are `w_i` and `w_{i+1}` in some order, by Section 3. So `V_i` is parallel to edge `i+2`, and the step from `S_i` to `S_{i+1}` fixes `H_{i+2}`. The sum `H_0 + H_1 + H_2` is constant (it is 1/2 at each vertex). So the step changes `H_i` and `H_{i+1}` by opposite integers.
  Write `H_i = r_i + q_i` with `0 < r_i < 1` and integers `q_i`. The `r_i` never change. In `S_0` we have `q_0 = 0`, and one round takes `(0,q_1,q_2)` to `(q_1,0,q_2)`, `(q_1,q_2,0)` and `(0,q_2,q_1)`. So one round exchanges `q_1` and `q_2`, two rounds give the identity, and all counts repeat.
- *Samples.* In floating point samples (`src/two_rounds.py`) the regular polygons with 3, 5, 7, 9, 11 and 13 sides gave at most 1 for this reading, and 2 for consecutive rounds. Kites gave 2 for both readings. This is numerical evidence only.

## 8. Relation to earlier work
'''),
('''We do not know which starts or polygons were used in those experiments, and we do not know the reason for the discrepancy.
''','''A possible reason is the reading of Section 7. If the program behind the notes
  compares counts two rounds apart and was used mostly with regular polygons, then our samples would agree with the reported observation. We could not check this, so the reason stays unknown.
- The boundedness proofs for quasi-rational polygons (Vivaldi and Shaidenko, Kolodziej, Gutkin and Simanyi, cited as [VS], [Ko], [GS] in the Luminy notes) were not opened, because we found no accessible full text. Triangles are quasi-rational and their orbits are classical. The triangle example is elementary, and
  counts of the form `K, K+2` may be implicit in the classical picture. We make no claim of depth for `n = 3`. The new content is mainly the uniform bound 4, the exact constants for `n >= 4`, and Theorem C.
'''),
('## 8. What stays open\n','## 9. What stays open\n'),
('and Theorem C shows that it is at least 2.\n','and Theorem C shows that it is at least 2. For the comparison two rounds apart the best constant is not known. By Section 7 it is between 2 and 7.\n'),
])
# ---------------- README
sub('out/README.md',[
('''## Claims
''','''The question compares consecutive rounds, and all claims below use this reading. The printed indices of the source (Section 3.5) can also be read as a comparison two rounds apart. The bound 1 fails for that reading too:
the quadrilateral (4,0),(10,0),(0,10),(0,9) with the start (-799/2,5/2) has the count 20 at the first transition in round 1 and 22 in round 3. So the answer does not depend on the reading (`proof.md`, Section 7).

## Claims
'''),
('and for every larger n by cutting small corners. So `c_n = 4`. (The program checks explicit examples for n = 5 to 12.)','and for every larger n by cutting off a small corner (Lemma 4). So `c_n = 4`. (The program checks explicit examples for n = 5 to 12. Those for n = 6 to 12 are made by cutting corners, and these cuts are not small.)'),
('prints one line per claim and runs negative controls.','prints one line per claim and one for the second reading, and runs negative controls (among them five wrong versions of the identity).'),
('''## What stays open
''','''- `src/two_rounds.py`, `runs/two_rounds.log`: floating point samples for both readings (numerical evidence only).

## What stays open
'''),
('The proof gives an explicit upper bound for it and the lower bound 2.\n','The proof gives an explicit upper bound for it and the lower bound 2. For the comparison two rounds apart, the best constant is only known to lie between 2 and 7.\n'),
('We do not know the reason for the discrepancy.','A possible reason is the second reading, since regular polygons gave at most 1 for it in our samples. We could not check this.'),
('and the failure of the unit bound for every polygon.\n','and the failure of the unit bound for every polygon.\nThe triangle example is elementary and close to classical facts on triangle orbits. The classical papers on quasi-rational polygons (Vivaldi and Shaidenko, Kolodziej, Gutkin and Simanyi) were not opened, because no accessible full text was found.\n'),
])
# ---------------- sources, log
open('out/sources.md','a').write('''
Revision on 2026-12-25: Section 3.5 of the Luminy notes read again for the indices of the spectrum. Two web searches for the full texts of the classical papers on quasi-rational polygons.

Not opened (no accessible full text found): Vivaldi and Shaidenko, Global stability of a class of discontinuous dual billiards. Kolodziej, The antibilliard outside a polygon.
Gutkin and Simanyi, Dual polygonal billiards and necklace dynamics. They are named only as the known boundedness results that the Luminy notes cite as [VS], [Ko], [GS].
''')
r=json.load(open('out/summary.json'))
a="Moreover every convex polygon without parallel sides violates the unit bound, on a set of starts of positive lower density, so violations occur arbitrarily far from every polygon. For six far starts the counts were also compared with the squared outer billiards map, and they agree exactly."
assert a in r['result']
r['result']=r['result'].replace(a,"Moreover every convex polygon without parallel sides violates the unit bound, on a set of starts of positive lower density, so violations occur arbitrarily far from every polygon (six far starts were also checked against the squared outer billiards map). If the indices in the source are read as a comparison two rounds apart, the bound 1 fails as well: the same quadrilateral from (-799/2,5/2) has the count 20 in round 1 and 22 in round 3.")
r['checker_note']="verify.py codes the pinwheel step from the wording of the question in exact rational arithmetic, checks the certificates for n = 3 to 12, tests the identity and the bounds on 1512 random cases, and rejects five wrong versions of the identity. The upper bounds, the case of all n and the density statement are proved in proof.md."
n=r['notes']
i=[k for k,t in enumerate(n) if t.startswith('The source reports')][0]
n[i]="The source reports experiments with only the values -1, 0, 1. The exact computations here disagree, also for true outer billiards orbits. A possible reason is a comparison two rounds apart, for which regular polygons gave at most 1 in floating point samples. This could not be checked."
i=[k for k,t in enumerate(n) if t.startswith('Stays open')][0]
n[i]="Stays open: the exact maximum for one given polygon (the proof gives an explicit upper bound and the lower bound 2), and the best constant for the comparison two rounds apart (between 2 and 7)."
n.append("The question as stated compares consecutive rounds, and the constants 2, 3, 4 are for this reading.")
n.append("The triangle case is elementary and close to classical facts. The classical papers on quasi-rational polygons were not opened, because no accessible full text was found.")
json.dump(r,open('out/summary.json','w'),indent=1)
E
python3 -I code/revise.py && cp out/certificates.json runs/cert_old.json && python3 -I out/src/make_certificates.py $PWD/out > out/runs/certificates.log 2>&1; tail -1 out/runs/certificates.log | cut -c1-80
python3 - <<'E'
import json
a=json.load(open('runs/cert_old.json'));b=json.load(open('out/certificates.json'));print(len(a),len(b),[c['kind'] for c in b if c not in a],all(c in b for c in a))
E
cd out && (time python3 -I verify.py > check_output.txt); echo exit $?; cat check_output.txt; rm -rf __pycache__; date -u

description:
Apply all review fixes, rebuild certificates, rerun the checker
````

### TOOL RESULT  2026-12-25T12:22:51

````
max 12 [4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0] [2, 2, 4, 0, 0, 0, 0, 0, 0, 0, 5, 1,
16 17 ['two rounds'] True

real	0m3.682s
user	0m3.680s
sys	0m0.001s
exit 0
CLAIM 1: PASS  difference identity and the bounds exact on 1512 random (polygon, transition, start) triples, wrong versions rejected: constant term dropped 1074/1074, all k_i halved 1512/1512, one middle sign flipped 1512/1512, x_1 and x_(n+1) exchanged 1346/1346, k_0 replaced by 1 1365/1365
CLAIM 2: PASS  triangle with difference 2 (upper bound 2: proof.md, tested in claim 1)
CLAIM 3: PASS  quadrilateral with difference 3 (upper bound 3: proof.md, tested in claim 1)
CLAIM 4: PASS  difference 4 for n = [5, 6, 7, 8, 9, 10, 11, 12] (all n >= 5 and the upper bound 4: proof.md)
CLAIM 5: PASS  a start with difference at least 2 found exactly for 111 of 111 polygons (random n = 3..12, kites, near-regular, near-parallelograms) (404 starts used, proof in proof.md)
CLAIM 6: PASS  far starts, counts equal those of the squared outer billiards map, first transition n=3: 30 and 32, n=3: 30 and 28, n=4: 81 and 84, n=4: 81 and 78, n=6: 29 and 33, n=6: 22 and 18
SECOND READING: PASS  transition k against k+2n: exact quadrilateral example changes from 20 to 22, equal to outer billiards counts. Random tests: 0 for triangles, never above 7
NEGATIVE CONTROLS: PASS  inner point gives difference 0, square rejected, altered certificate rejected
Fri Dec 25 12:22:51 UTC 2026
````

### TOOL CALL Bash  2026-12-25T12:23:05

````
command:
cd /WORK; cat >> out/log.md <<'E'
- 2026-12-25 12:21 UTC: Started the revision after an independent report with six minor points and no fatal one. No public issue on the problem.
- 2026-12-25 12:22 UTC: Point 1, the reading of the indices. Reproduced a quadrilateral example in which the bound 1 also fails two rounds apart, exactly and against outer billiards. Added the bound 7 and the value 0 for triangles for this reading. Regular polygons gave at most 1 for it in samples, a possible but unchecked reason for the reported experiments.
- 2026-12-25 12:22 UTC: Points 2 to 4. Corrected the wording on the corner cuts (the stored ones are not small). Added the computation of the crossing order to Lemma 1. Explained the reference line in Lemma 6.
- 2026-12-25 12:22 UTC: Points 5 and 6. Searched for the classical papers on quasi-rational polygons, found no accessible full text, and said so. Replaced the weak control by five wrong versions of the identity, all rejected.
- 2026-12-25 12:22 UTC: Rebuilt the certificates (the 16 old entries are unchanged, one was added) and reran the checker. All claims pass.
E
echo "12:23 UTC: revision done, six review points fixed, old out/ saved in runs/out_before_revision" >> notes.md
T=$(mktemp -d); cp -r out/. $T/; (cd $T; python3 -I verify.py | cmp - check_output.txt && echo identical); rm -r $T
grep -l ";" out/*.md; grep -rnE "notes_plan\.md|brief|notes_literature\.md|review|list_issues\.py|notes\.md|[setup file]" out | head -5
python3 -I - out/summary.json <<'E'
import json,sys,re
r=json.load(open(sys.argv[1]));print(r['setup field'],r['claim'],len(r['title']),len(re.findall(r'\.(?:\s|$)',r['result'])),[k for k,v in r.items() if ';' in str(v)]);print(r['result'][-420:])
E
grep -n "^## " out/proof.md; sed -n 1,20p out/README.md; du -sh out; ls out; python3 -I /TOOLS/list_issues.py PC-4687 | head -3

description:
Log the revision and run final consistency checks
````

### TOOL RESULT  2026-12-25T12:23:10

````
identical
[setup value] full solution 103 8 []
 polygon without parallel sides violates the unit bound, on a set of starts of positive lower density, so violations occur arbitrarily far from every polygon (six far starts were also checked against the squared outer billiards map). If the indices in the source are read as a comparison two rounds apart, the bound 1 fails as well: the same quadrilateral from (-799/2,5/2) has the count 20 in round 1 and 22 in round 3.
3:## 0. The question and the result
39:## 1. Notation
83:## 2. The difference identity
114:## 3. The area lemma and Theorem A
147:## 4. Theorem B
176:## 5. Theorem C: every nice polygon violates the unit bound
243:## 6. Theorem D and true outer billiards
256:## 7. The comparison two rounds apart
274:## 8. Relation to earlier work
283:## 9. What stays open
# PC-4687: the unit bound on pinwheel strip-count differences is false

**Answer: no.** The triangle (0,0),(1,0),(0,1) with the start (5/3,5/3) has the strip counts (0,2,0) in the first round and (2,0,2) in the second.
The full picture is as follows. Let `c_n` be the largest `|N-N'|` over all convex n-gons without parallel sides, all transitions and all starts. Then
`c_3 = 2`, `c_4 = 3`, and `c_n = 4` for every `n >= 5`. Moreover every such polygon violates the bound 1, on a set of starts of positive lower density.

The question compares consecutive rounds, and all claims below use this reading. The printed indices of the source (Section 3.5) can also be read as a comparison two rounds apart. The bound 1 fails for that reading too:
the quadrilateral (4,0),(10,0),(0,10),(0,9) with the start (-799/2,5/2) has the count 20 at the first transition in round 1 and 22 in round 3. So the answer does not depend on the reading (`proof.md`, Section 7).

## Claims

1. **Identity and upper bounds.** The signed difference is an explicit affine function of the relative heights of the orbit points in their strips. With an area bound for the
   difference body this gives `|N-N'| <= 4` for every polygon, `<= 3` for quadrilaterals and `<= 2` for triangles. (Proof: Sections 2 and 3. The program tests the identity and the bounds exactly on random data.)
2. **Triangles.** The value 2 is attained, so `c_3 = 2`.
3. **Quadrilaterals.** The value 3 is attained, by (4,0),(10,0),(0,10),(0,9) with the start (39/2,39/2). So `c_4 = 3`.
4. **All n >= 5.** The value 4 is attained, by (23,0),(24,0),(21,22),(0,24),(0,21) with the start (287/2,95/2), and for every larger n by cutting off a small corner (Lemma 4). So `c_n = 4`. (The program checks explicit examples for n = 5 to 12. Those for n = 6 to 12 are made by cutting corners, and these cuts are not small.)
5. **Every polygon fails.** For every polygon without parallel sides and every first strip, the starts with `|N-N'| >= 2` have positive lower density. (Proof: Section 5. The program finds a violating start for each of 111 test polygons.)
6. **Far starts and outer billiards.** For polygons with rational vertices the maximal differences occur arbitrarily far away. The counts of six far starts agree with the numbers of iterates of the squared outer billiards map.

## Reproduce
132K	out
README.md
certificates.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
0 issue(s) name PC-4687
````

## ASSISTANT  2026-12-25T12:23:15

All six points in `notes_review.md` are fixed, and the checker passes every claim (exit 0). Its output is identical when run from a clean copy. There are still no public issues on PC-4687.

1. **Reading of the indices:** the deliverables now say that the question compares consecutive rounds. The notes could also mean two rounds apart, and the unit bound fails there too: I reproduced the reviewer's quadrilateral example exactly (20 becomes 22). For that reading I also proved that the difference is at most 7, and 0 for triangles. The best constant for it stays open.
2. **Corner cuts:** the text now says that the stored polygons for n = 6 to 12 use cuts that are not small, and that each is checked exactly.
3. **Lemma 1:** the order in which a far line crosses the strips is now computed in full.
4. **Lemma 6:** the role of the reference line h = k is explained.
5. **Classical papers:** I found no accessible full text, so the deliverables say they were not opened and that the triangle case is elementary.
6. **Weak control:** it is replaced by five wrong versions of the identity, and all five were rejected in every case tried.

**Possible reason for the discrepancy:** in floating-point samples, regular polygons never exceed 1 when compared two rounds apart. That may explain why Schwartz's experiments showed no violations. I could not check this, and the text presents it only as a possibility.

Done.
