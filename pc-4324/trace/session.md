# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4324. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T02:20:15 to 2026-12-25T03:13:16.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T02:20:15

[Instruction text removed. It starts the work on PC-4324 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T02:20:18

````
command:
cd /WORK; date -u; ls -la . input out dl 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md; python3 -I /TOOLS/list_issues.py PC-4324 | head -40
````

### TOOL CALL Bash  2026-12-25T02:20:18

````
command:
cd /WORK; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-25T02:20:19

````
Fri Dec 25 02:20:18 UTC 2026
.:
total 100
drwxrwxr-x   7 user user  4096 Dec 25 02:20 .
drwxrwxr-x 483 user user 20480 Dec 25 02:20 ..
-rw-rw-r--   1 user user  6568 Dec 24 23:21 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 24 22:18 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 23:21 out
-rw-rw-r--   1 user user  6495 Dec 24 23:21 notes_plan.md
-rw-rw-r--   1 user user  7924 Dec 25 00:25 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 23:21 runs
drwxrwxr-x   3 user user  4096 Dec 24 23:21 scripts

dl:
total 8
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 02:20 ..

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 02:20 ..
-rw-rw-r-- 1 user user    2 Dec 25 00:16 accepted_results.json
-rw-rw-r-- 1 user user 2267 Dec 25 00:16 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 00:16 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 00:16 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 23:21 .
drwxrwxr-x 7 user user 4096 Dec 25 02:20 ..
-rw-rw-r-- 1 user user 1319 Dec 25 00:25 log.md
-rw-rw-r-- 1 user user 1718 Dec 25 00:25 sources.md
   68  1192  6495 notes_plan.md
   66  1227  6568 notes_statement.md
   65  1411  7924 notes_literature.md
wc: notes.md: No such file or directory
  199  3830 20987 total
0 issue(s) name PC-4324
````

### TOOL RESULT  2026-12-25T02:20:19

````
[setup line removed]

## Main target
Theorem to prove. Take 5D ungauged minimal supergravity, a biaxial near-horizon geometry with A_H = 8 pi^2, x in [-1,1], and primitive rod vectors a_+ and a_-. Use the potentials and charges of arXiv:1812.08285. Write J_+ = a_+^i J_i, J_- = a_-^i J_i and p = det(a_+, a_-). Define

- S^3 and L(p,q), in the gauge a_+.psi(1) = 0 and a_-.psi(-1) = 0 (this is the gauge where the potential A is globally regular):
  F = J_+ J_- + 4 p Q^3 / (3 sqrt3 pi).
  With a_+ = (1,0) and a_- = (q,p): F = J_1 (q J_1 + p J_2) + 4 p Q^3/(3 sqrt3 pi). S^3 is q = 0, p = 1.
- Ring, a_+ = a_- = (1,0) (eta_1 is the S^2 axis), in the gauge psi^1(-1) = 0 and psi^2(1) = 0:
  F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3).

Claims:
1. For every solution, with or without cone defects, L_+ L_- = (pi^2/F)^2. Here L_+ and L_- are the two limits in the problem.
2. A translation of s = artanh(x) multiplies L_+ by a positive factor and L_- by its inverse, and does not change the charges.
3. So both limits equal 1 in the same solution (after fixing that translation) if and only if |F| = pi^2.
4. If F = 0 there is no solution at all. If F is not 0 the solutions exist and form a two-parameter family (a hyperbolic plane) for fixed ideal end points, after the translation is fixed.
5. With the area restored: A_H = 8 pi sqrt|F|.

## What counts as settled
A written proof of claims 1 to 5 for all three topologies, with the ring charge convention stated, and one fast script that checks the algebra exactly and the limits numerically. The problem asks for explicit conditions on Q, J_1, J_2, D that enforce both limits. |F| = pi^2 together with the translation is that condition, and it is necessary and sufficient.

## Routes
Route A (chosen). Geodesics in G2(2)/SO(4).
1. The solution is M(s) = g D(s) g^T with M = N D N^T in the 7-dimensional representation. Known (1104.2260, 1812.08285), rebuilt here from the one-forms.
2. Near x = +1 and x = -1 the second exterior power of M is c_+ e^{4s} w_+ w_+^T and c_- e^{-4s} w_- w_-^T, where w = N(psi,chi,zeta)(e_3 ^ a). Routine.
3. L_+ = 16 c_+ and L_- = 16 c_-. Routine.
4. M eta M = eta gives c_+ c_- B^2 = 1 with B = eta(w_+, w_-). Hence L_+ L_- = 256/B^2. Routine, short.
5. B is an explicit polynomial in the end values, and F = (pi^2/16) B in the gauges above. Done by computer algebra.
6. Converse and existence. Two ideal points are joined by a geodesic exactly when B is not 0. The residual SL(2,R)/SO(2) carries (psi^2, lambda_22) at x = 1. Known symmetric-space theory, must be written out carefully.
No open step is left. The remaining work is step 6 and the ring charge convention.

Route B. Use explicit families (charged Myers-Perry, black lens, magnetic Kerr string) and target isometries that fix the charges. Known pieces, but it covers special rings only. Useful as a check.

Route C. Minimise the renormalised energy as in 1712.01764 and read off the area. Routine, but it needs a model map for each case. Worse than Route A.

## Probe
- `scripts/g2.py`: rebuilt the G2(2) matrices from the one-forms and computed B exactly. The Lie algebra closes and the invariant form is unique up to scale.
- `scripts/gauge.py`: B in the regular gauges. The S^3 and lens results contain no moduli. The ring result contains none in the gauge above.
- `scripts/test.py SEED CUTOFF DIGITS`: 24 random solutions from 3 seeds (each seed has 2 of S^3, L(2,1), L(5,2), L(7,-3), and 3 rings with Q, D, J_1, J_2 all present). With 90 digits and cutoff s = 30, L_+ L_- agrees with (pi^2/F)^2 to all 12 printed digits. After rescaling to |F| = pi^2 and translating, both limits are 1 to all 12 printed digits. The constants b^1, b^2, a are constant in x to 1e-19 or better.
- With 50 digits one ring with large charges (seed 2, F about -4221) agreed only to about 7 digits. The error vanished at 90 digits with the same cutoff, so it was rounding.
- `scripts/einstein.py`: the metric id
[... 2494 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:20:19

````
command:
cd /WORK; head -c 14000 notes_statement.md
````

### TOOL RESULT  2026-12-25T02:20:19

````
# Brief for PC-4324

## Exact statement (from `input/problem.json`)
5D ungauged minimal supergravity, biaxial near-horizon solution from the singular harmonic-map construction, horizon section S^3, S^1 x S^2 or L(p,q). eta_1, eta_2 have 2 pi periods, lambda_ij = g(eta_i, eta_j). Normalisation A_H = 8 pi^2. Orbit coordinate x in [-1,1], quotient metric dx^2/det(lambda). a_+ and a_- are the primitive integer vectors of the circles that collapse at x = +1 and x = -1.
Regularity: L_+ = lim (1-x^2)^2/[det(lambda) lambda_ij a_+^i a_+^j] = 1 at x = 1, and L_- = 1 at x = -1 with a_-.
Task: "Given the primitive rod vectors for the chosen topology, determine explicit conditions on the horizon electric charge Q, angular momenta J1,J2 and, for ring topology, dipole charge D that enforce both limits in the same solution."
Success: a necessary and sufficient explicit condition for all three topologies, with proof. Verification is by an expert.

## Conventions (1812.08285, section 3)
- Rods: a_+ = (1,0), a_- = (q,p). S^3 is (0,1), ring is (1,0), otherwise L(p,q). tau = det(lambda).
- d chi = Upsilon - (1/sqrt3)(psi1 dpsi2 - psi2 dpsi1). (3.18)
- d zeta^i = Theta^i - psi^i [d chi + (1/(3 sqrt3))(psi1 dpsi2 - psi2 dpsi1)]. (3.20)
- Target metric G: (3.28). Xi tau = 1 - x^2: (3.39).
- Q = (pi/4)(chi(1) - chi(-1)), J_i = (pi/4)(zeta^i(1) - zeta^i(-1)). (3.42), (3.43)
- D = a^i (psi^i(-1) - psi^i(1)) for the ring. (3.44)
- b^i and a from the potentials: (3.36), (3.37). Einstein equation used as a check: (3.10).

## Result to prove
F = J_+ J_- + 4 p Q^3/(3 sqrt3 pi) for S^3 and L(p,q), with J_+ = a_+.J, J_- = a_-.J, p = det(a_+, a_-), gauge a_+.psi(1) = 0 and a_-.psi(-1) = 0.
F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3) for the ring, gauge psi1(-1) = 0 and psi2(1) = 0. The mirror gauge psi1(1) = 0, psi2(-1) = 0 flips the sign of the D Q J_1 term.
L_+ L_- = (pi^2/F)^2 always. Both limits are 1 after a translation of s = artanh x if and only if |F| = pi^2. Restoring the scale, A_H = 8 pi sqrt|F|.

## Proof skeleton
1. Basis of R^7: slots 1,2 carry lambda_ij, slot 3 carries 1/tau, slots 4,5 carry the inverse of lambda, slot 6 carries tau, slot 7 carries 1. M = N D N^T.
   N = exp(zeta_i Z_i) exp(chi X) exp(psi_i T_i), with [T1,T2] = -(2/sqrt3) X and [T_i,X] = -Z_i. This gives N^-1 dN = dpsi_i T_i + Upsilon X + Theta_i Z_i exactly.
   Explicit matrices are in `scripts/g2.py`. eta pairs slots (1,4), (2,5), (3,6) with -1 and (7,7) with +1. N preserves eta, and M eta M = eta.
2. x = tanh s. The solution is M(s) = g D(s) g^T with D = diag(e^-2s, 1, e^2s, e^2s, 1, e^-2s, 1).
3. w = N(e_3 ^ (a^1 e_4 + a^2 e_5)). Near s = +infinity the second exterior power of M is (1/(tau a.lambda.a)) w_+ w_+^T to leading order, which equals c_+ e^{4s} w_+ w_+^T. The same holds at the other end with e^{-4s}.
   Since 1 - x^2 is about 4 e^{-2|s|}, L_+ = 16 c_+ and L_- = 16 c_-.
4. Apply (ext^2 M)(ext^2 eta) twice to w_-. The result is c_+ c_- B^2 = 1 with B = det of the 2x2 matrix of eta products. So B is never 0 on a solution and L_+ L_- = 256/B^2.
5. s -> s + s0 gives L_+ -> e^{4 s0} L_+ and L_- -> e^{-4 s0} L_-. End values of the potentials do not change.
6. F = (pi^2/16) B in the gauges above.
7. Still to write: for B not 0 a geodesic of this type exists between the two ideal points, and the parallel set is R x H^2. The H^2 coordinates are (psi2(1), lambda_22(1)) when a_+ = (1,0). For the ring this is what allows the gauge psi2(1) = 0 with lambda_22(1) still free.

## General ring formulas (Delta chi = X, Delta zeta^i = j_i, all from `scripts/gauge.py`)
- psi1(-1) = 0, psi1(1) = -D, psi2(1) = k: B = j1^2 - D X j1 + D^2 X^2/3 - (sqrt3/9) D^3 j2 - (sqrt3/9) D^2 k j1.
- Symmetric gauge psi1(1) = -D/2, psi1(-1) = D/2, psi2(1) = m = -psi2(-1):
  B = j1^2 + D^2 X^2/12 - (sqrt3/9) D^3 j2 - (2 sqrt3/9) D^2 m j1.
- Completing squares there: B = u^2 + D^2 X^2/12 - (sqrt3/9) D^3 v, with u = j1 - (sqrt3/9) D^2 m and v = j2 + D m^2/(3 sqrt3).
- In this gauge X equals the t
[... 2567 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:20:19

````
command:
cd /WORK; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-25T02:20:19

````
[setup line removed]
Closest earlier result: arXiv:1712.01764 Theorem 2.1 (S^3 area law, gives all L(p,q) by a covering argument), and for rings hep-th/0505152 eqs. (11) to (14) (heuristic, with Q, D, J_1, J_2) and arXiv:1404.2602 eqs. (8.8), (8.21) (4D law S = 2 pi sqrt|J^2 + Delta|)

## Summary
- The polynomial F is not new. In every topology it equals J^2 + I_4, where J is the 4D spin and I_4 is the quartic invariant of the 4D t^3 model. The law S = 2 pi sqrt|J^2 + I_4| is published.
- No source was found that states the balancing condition for general L(p,q) with charge, or for rings with Q and D, as a theorem. No source was found for F = 0 as an obstruction.
- Still worth work, if anything: a rigorous proof for the ring with Q and D together, with the F = 0 obstruction. The S^3 and lens parts should be credited as corollaries. The plan's estimate of 88 percent for a full, new answer looks too high.
- The plan says "Four quick searches found no earlier general formula" and lists general L(p,q) and rings with Q and D as new. As formulas, both statements are wrong.

## Target 1. Area law (claims 1 and 5)
Abstract statement: a geodesic in G2(2)/SO(4) that joins two opposite ideal points of a fixed type has a product of end-point normalisations equal to an explicit polynomial in the end-point data, namely (pi^2/F)^2.

### Vacuum, all topologies: KNOWN
arXiv:1110.5814, eqs. (3.38), (3.39), cache lines 530 to 543. Both axis limits equal C_0^2 with C_0 = 2 (2 pi)^(n-3) / (8 pi |J_+ J_-|^(1/2)). For n = 5, C_0 = 1 is exactly |J_+ J_-| = pi^2. Lines 265 to 266 give J_- = q J_1 + p J_2 for L(p,q). The plan used only the abstract of this paper.

### S^3 with charge: KNOWN as an area formula
- arXiv:1712.01764, Theorem 2.1, lines 133 to 146. Equality case A = 8 pi sqrt|J_1 J_2 + 4 Q^3/(3 pi sqrt3)|.
- arXiv:2606.26263 (June 2026), eqs. (4.22), (4.23), (4.27), lines 815 to 846 and 962 to 966. The same relation holds on the charged Myers-Perry horizons and on two further three-parameter families. The plan does not cite this paper. It must be cited.

### General L(p,q) with charge: SHORT COROLLARY of the S^3 law
Not found stated for general q and independent spins. The published case is L(p,1) with J_1 = -J_2 (1712.01764 Theorem 2.3). My derivation of the general case:
1. A regular L(p,q) horizon lifts to its universal cover S^3. The vectors a_+, a_- are the 2 pi basis there.
2. The cover has area p A, charge p Q, and spins p J_+, p J_-.
3. The S^3 law gives p A = 8 pi sqrt|p^2 J_+ J_- + 4 p^3 Q^3/(3 sqrt3 pi)|. Dividing by p gives A = 8 pi sqrt|J_+ J_- + 4 p Q^3/(3 sqrt3 pi)|, which is the plan's F.
I checked step 3 with sympy. A reviewer can find this in minutes.

### Ring with Q, D, J_1, J_2: formula PUBLIC, theorem not found
- hep-th/0505152 (Larsen 2005), eqs. (11) to (14), lines 440 to 495. It gives the entropy of extremal rings with three charges, three dipoles, the S^1 momentum p and the S^2 spin J. The argument is microscopic, and the paper calls part of it "somewhat heuristic". It says these rings were not yet constructed.
- arXiv:0803.1801, eq. (19), lines 280 to 290. It gives the entropy of an explicit family of extremal non-BPS charged dipole rings. With equal charges it becomes 2 pi sqrt|-J_1 n^3 + (3/4) N^2 n^2|. There J_2 is not independent (eq. (17)).
- arXiv:1104.2260, eqs. (126), (127), lines 940 to 975. The case Q = 0. Eq. (126) is for an explicit string, and (127) is a speculation for rings.
- arXiv:1712.01764, Theorem 2.2. The case Q = 0.
- The brief's symmetric-gauge form u^2 + D^2 X^2/12 - (sqrt3/9) D^3 v has exactly this J^2 + I_4 structure, with u as the S^2 spin and v as the S^1 momentum.

### The 4D law behind all cases: PUBLIC
- arXiv:1404.2602, section 6 eq. (6.12) for Delta, eq. (8.8) S = 2 pi sqrt(Delta + J^2) (fast), eq. (8.21) S = 2 pi sqrt(-Delta - J^2) (slow). Lines 1798 to 1815, 2482 to 2503, 2604 to 2630. Both limits carry four electric and four magnetic charges. The paper says that it does "not attempt a classifica
[... 3923 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:20:23

````
command:
cd /WORK; cat input/problem.json; cat out/log.md out/sources.md; ls -la scripts runs; wc -l scripts/*.py; python3 -c "
import sys;print(sys.version)
import numpy,scipy,sympy,mpmath
print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-25T02:20:23

````
{
 "id": "PC-004324",
 "no": 4324,
 "title": "Conical-singularity balancing conditions for bi-axisymmetric 5D minimal supergravity near-horizon geometries",
 "summary": "What relations among charge and spin make the geometry near a five-dimensional black hole horizon free of cone-like defects?",
 "statement": "In five-dimensional ungauged minimal supergravity, take a biaxial near-horizon solution from the singular harmonic-map construction for a compact spatial horizon section of topology S³, S¹ × S² or L(p,q). Fix the angular generators η₁,η₂ to have 2π periods and set λᵢⱼ = g(ηᵢ,ηⱼ). In the horizon-area normalization A_H = 8π², use the orbit coordinate x ∈ [−1,1] in which the quotient metric is dx²/det(λ). Let a₊,a₋ be the primitive integer vectors of the circles that collapse at x = ±1. Absence of an axial conical defect requires (1−x²)²/[det(λ) λᵢⱼ a₊ⁱ a₊ʲ] → 1 at x = 1 and the corresponding limit with a₋ at x = −1. Given the primitive rod vectors for the chosen topology, determine explicit conditions on the horizon electric charge Q, angular momenta J₁,J₂ and, for ring topology, dipole charge D that enforce both limits in the same solution.",
 "field": "gravitation",
 "sub": "quantum-gravity",
 "also": [
  "mathematical_physics",
  "high_energy"
 ],
 "tags": [
  "near-horizon geometry",
  "conical singularities",
  "minimal supergravity",
  "harmonic maps",
  "black lenses",
  "horizon topology"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2018,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Existence and Uniqueness of Near-Horizon Geometries for 5-Dimensional Black Holes",
   "venue": "J. Geom. Phys., 144 (2019), 370-387",
   "year": 2019,
   "url": "https://arxiv.org/abs/1812.08285",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 1,
 "importance": 1,
 "entry_point": "Evaluate the two axis limits on known explicit near-horizon solutions with spherical topology and express them through the charges.",
 "importance_why": "It would turn abstract regularity conditions into explicit charge constraints for smooth five-dimensional near-horizon geometries."
}# Log
- 2026-12-24 23:14 UTC. Read the problem entry. No earlier issue names it.
- 2026-12-24 23:16 UTC. Read the posing paper and searched for area formulas. Special cases exist in 1712.01764.
- 2026-12-24 23:17 UTC. First script run failed because that Python had no sympy. The system Python works. Derived the invariant B exactly.
- 2026-12-24 23:19 UTC. Tested the product of the axis limits on 8 random solutions (S^3, three lens spaces, three rings). Agreement to about 11 digits. Einstein equation (3.10) checked on one further solution.
- 2026-12-24 23:19 UTC. Black lens family checked symbolically for all n. Compared with the speculated ring formula in 1104.2260.
- 2026-12-24 23:21 UTC. Decision: attempt the full question.
- 2026-12-24 23:21 UTC. Two more seeds, 24 solutions in all. One large-charge ring agreed only to 7 digits at 50-digit precision. At 90 digits all 24 agree to 12 printed digits, so the gap was rounding.
- 2026-12-25 00:25 UTC. Prior-work search. The area polynomial equals J^2 plus the 4D quartic invariant, which is a published entropy law. General lenses follow from the S^3 law by the universal cover. Ring formula with all charges appears in hep-th/0505152 on heuristic grounds. Not found: a proof for rings with Q and D, or the F = 0 obstruction. Public issue search: 0 issues.
# Sources opened
- https://arxiv.org/abs/1812.08285 (Alaee, Khuri, Kunduri). Sections 1 to 3. Statement of the question after Theorem 2.1, potentials, charges, regularity condition (3.7).
- https://arxiv.org/abs/1712.01764 (Alaee, Khuri, Kunduri). Theorems 2.1 to 2.3, part of section 3, Appendix D. Area formulas for special families, black lens potentials.
- https://arxiv.org/abs/1104.2260 (Kunduri, Lucietti). Sections 3.3 and 5. Two-chart charges, speculated ring area fo
[... 3917 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:20:23

````
command:
cd /WORK; cat scripts/g2.py scripts/gauge.py
````

### TOOL RESULT  2026-12-25T02:20:23

````
# M = N D N^T for G2(2)/SO(4), built from the one-forms (3.18),(3.20) of 1812.08285.
import sympy as sp, itertools
R=sp.Rational; r2=sp.sqrt(2); r3=sp.sqrt(3)
def E(i,j):
    m=sp.zeros(7,7); m[i-1,j-1]=1; return m
def gens(e,sc):
    # e = sign of epsilon, sc = sign of chi generator; psi=-sqrt3 nu, chi=sqrt3 mu
    eps={(1,2):e,(2,1):-e}; T=[]
    for i in (1,2):
        j=3-i
        n=r2*E(i,7)+r2*E(7,3+i)-eps[(i,j)]*E(3+j,3)-eps[(j,i)]*E(6,j)
        T.append(-n/r3)
    X=sc*(-r2*E(7,3)-r2*E(6,7)-e*(E(1,5)-E(2,4)))/r3
    return T,X
def comm(A,B): return A*B-B*A
found=[]
for e in (1,-1):
    for sc in (1,-1):
        T,X=gens(e,sc)
        if sp.simplify(comm(T[0],T[1])+2/r3*X)==sp.zeros(7,7): found.append((e,sc))
print('sign choices with [T1,T2]=-(2/sqrt3)Tchi:',found)
e,sc=found[0]; T,X=gens(e,sc); Z=[-comm(T[0],X),-comm(T[1],X)]
print('Z1 nonzero',[(i+1,j+1,sp.simplify(Z[0][i,j])) for i in range(7) for j in range(7) if Z[0][i,j]!=0])
print('central/closing:',all(sp.simplify(comm(a,b))==sp.zeros(7,7) for a,b in [(Z[0],Z[1]),(X,Z[0]),(X,Z[1]),(T[0],Z[0]),(T[1],Z[1]),(T[0],Z[1]),(T[1],Z[0])]))
def expn(A):
    S=sp.eye(7);P=sp.eye(7)
    for k in range(1,7): P=(P*A/k).applyfunc(sp.expand); S+=P
    return S.applyfunc(sp.expand)
def N(p1,p2,ch,z1,z2):
    return (expn(z1*Z[0]+z2*Z[1])*expn(ch*X)*expn(p1*T[0]+p2*T[1])).applyfunc(sp.expand)
# invariant form
u=sp.symbols('u0:28'); H=sp.zeros(7,7); k=0
for i in range(7):
    for j in range(i,7): H[i,j]=H[j,i]=u[k]; k+=1
eqs=[]
for g in (T[0],T[1],X,T[0].T,T[1].T,X.T): eqs+=list(g.T*H+H*g)
sol=sp.solve(eqs,u,dict=True)[0]; H=H.subs(sol); fr=list(H.free_symbols); H=H.subs({f:1 for f in fr})
if __name__=='__main__':
    print('eta params',len(fr)); sp.pprint(H)
    P=sp.symbols('p1 p2 c z1 z2',real=True); M=sp.symbols('q1 q2 d w1 w2',real=True); a=sp.symbols('a1 a2'); b=sp.symbols('b1 b2')
    def om(pot,a):
        n=N(*pot); return n[:,2], (n[:,3]*a[0]+n[:,4]*a[1])
    v=om(P,a); w=om(M,b)
    G=sp.Matrix(2,2,lambda i,j:(v[i].T*H*w[j])[0]); B=sp.expand(G.det())
    import pickle; pickle.dump(B,open('runs/B.pkl','wb')); print('terms',len(B.args))
    s3=B.subs({a[0]:1,a[1]:0,b[0]:0,b[1]:1})
    print('S3 gauge psi1(+)=0,psi2(-)=0:',sp.factor(sp.expand(s3.subs({P[0]:0,M[1]:0}))))
    print('S3 general depends on p2,q1?',s3.has(P[1]),s3.has(M[0]))
    ring=sp.expand(B.subs({a[0]:1,a[1]:0,b[0]:1,b[1]:0}))
    D,Qh,J1,J2=sp.symbols('D Qh j1 j2')
    r=sp.expand(ring.subs({P[0]:M[0]-D,P[2]:M[2]+Qh,P[3]:M[3]+J1,P[4]:M[4]+J2})); print('ring:',r)
    p,q=sp.symbols('p q')
    L=sp.expand(B.subs({a[0]:1,a[1]:0,b[0]:q,b[1]:p,M[0]:0,M[1]:0,P[0]:0,P[2]:M[2]+Qh,P[3]:M[3]+J1,P[4]:M[4]+J2}))
    print('lens gauge psi(-)=0,psi1(+)=0:',sp.factor(L))
import sympy as sp, pickle
B=pickle.load(open('runs/B.pkl','rb'))
P=sp.symbols('p1 p2 c z1 z2',real=True); M=sp.symbols('q1 q2 d w1 w2',real=True); a=sp.symbols('a1 a2'); b=sp.symbols('b1 b2')
D,X,j1,j2,m,p,q,t,s,k,l=sp.symbols('D X j1 j2 m p q t s k l')
def sub(ap,am,psp,psm):
    return sp.factor(sp.expand(B.subs({a[0]:ap[0],a[1]:ap[1],b[0]:am[0],b[1]:am[1],P[0]:psp[0],P[1]:psp[1],M[0]:psm[0],M[1]:psm[1],P[2]:M[2]+X,P[3]:M[3]+j1,P[4]:M[4]+j2},simultaneous=True)))
print('S3 canonical  :',sub((1,0),(0,1),(0,s),(t,0)))
print('lens canonical:',sub((1,0),(q,p),(0,s),(p*t,-q*t)))
print('ring sym gauge:',sub((1,0),(1,0),(-D/2,m),(D/2,-m)))
print('ring sym psi1, general psi2:',sub((1,0),(1,0),(-D/2,k),(D/2,l)))
print('ring psi1(-)=0:',sub((1,0),(1,0),(-D,k),(0,l)))
print('ring psi1(+)=0:',sub((1,0),(1,0),(0,k),(D,l)))
````

### TOOL CALL Bash  2026-12-25T02:20:24

````
command:
cd /WORK; cat scripts/test.py scripts/einstein.py
````

### TOOL RESULT  2026-12-25T02:20:24

````
# Independent numerical test: random geodesics M(s), fields extracted from M, limits taken directly from lambda(x).
import sys,os; sys.path.insert(0,os.path.join(os.getcwd(),'scripts'))
import sympy as sp, mpmath as mp, random
from g2 import T,X,Z,H,N
mp.mp.dps=int(sys.argv[3]) if len(sys.argv)>3 else 50; random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
mm=lambda A: mp.matrix([[mp.mpf(sp.N(A[i,j],mp.mp.dps)) for j in range(7)] for i in range(7)])
Tn=[mm(t) for t in T]; Xn=mm(X); Zn=[mm(z) for z in Z]; low=[*Tn,Xn,*Zn]; Hn=mm(H)
P=sp.symbols('p1 p2 c z1 z2',real=True); Nsym=N(*P); 
col=[sp.lambdify(P,Nsym[i,2],'mpmath') for i in range(7)]; print('N col3:',[Nsym[i,2] for i in range(7)])
def D(s): 
    e=mp.e**(2*s); return mp.diag([1/e,1,e,e,1,1/e,1])
def rnd(): 
    g=mp.eye(7)
    for _ in range(3):
        A=mp.zeros(7)
        for L in low: A+=mp.mpf(random.uniform(-.5,.5))*L+mp.mpf(random.uniform(-.5,.5))*L.T
        g=g*mp.expm(A)
    return g
def fields(M):
    v=[M[i,2]/M[2,2] for i in range(7)]; tau=1/M[2,2]
    # rows 4,5 linear in psi, row 7 linear in chi, rows 1,2 linear in zeta
    c45=[[sp.N(sp.diff(Nsym[3+i,2],P[j]),mp.mp.dps) for j in range(2)] for i in range(2)]
    A=mp.matrix(2,2)
    for i in range(2):
        for j in range(2): A[i,j]=mp.mpf(c45[i][j])
    ps=mp.lu_solve(A,mp.matrix([v[3],v[4]])); a=[ps[0],ps[1],mp.mpf(0),mp.mpf(0),mp.mpf(0)]
    k=mp.mpf(sp.N(sp.diff(Nsym[6,2],P[2]),mp.mp.dps)); a[2]=(v[6]-col[6](*a))/k
    for i in range(2):
        k=mp.mpf(sp.N(sp.diff(Nsym[i,2],P[3+i]),mp.mp.dps)); a[3+i]=(v[i]-col[i](*a))/k
    n=mp.matrix([[mp.mpf(sp.N(Nsym[i,j].subs(dict(zip(P,[sp.Float(str(t),mp.mp.dps) for t in a]))),mp.mp.dps)) for j in range(7)] for i in range(7)])
    d=mp.inverse(n)*M*mp.inverse(n).T
    return d[0:2,0:2],tau,a,d
def rods(g):
    # eigenplanes: e3^e4 columns at +, e1^e6 at -; rod = combination of plane with no slot-3 part, slots 4,5
    out=[]
    for (i,j) in ((2,3),(0,5)):
        u=g[:,i]*g[2,j]-g[:,j]*g[2,i]; out.append((u[3],u[4]))
    return out
def gl(A):
    d=A[0,0]*A[1,1]-A[0,1]*A[1,0]; Ai=mp.inverse(A).T; G=mp.eye(7)
    for i in range(2):
        for j in range(2): G[i,j]=A[i,j]; G[3+i,3+j]=Ai[i,j]
    G[2,2]=1/d; G[5,5]=d; return G
def run(kind,p=1,q=0):
    g=rnd()
    if kind=='ring':
        base=rnd(); u=rnd(); 
        A0=mp.zeros(7)
        for L in low: A0+=mp.mpf(random.uniform(-.5,.5))*L+mp.mpf(random.uniform(-.5,.5))*L.T
        f=lambda t:(lambda r:(r[0][0]*r[1][1]-r[0][1]*r[1][0]))(rods(base*mp.expm(t*A0)))
        ts=[mp.mpf(k)/4 for k in range(-16,17)]; vs=[f(t) for t in ts]
        br=[(ts[i],ts[i+1]) for i in range(32) if vs[i]*vs[i+1]<0]
        if not br: return run(kind)
        t=mp.findroot(f,br[0],solver='anderson',tol=1e-45); g=base*mp.expm(t*A0)
    r=rods(g); ap=mp.matrix(r[0]); am=mp.matrix(r[1])
    # choose A with A^{-T} ap || (1,0), A^{-T} am || (q,p)
    if kind=='ring': S=mp.matrix([[ap[0],-ap[1]],[ap[1],ap[0]]]); K=mp.inverse(S)
    else:
        S=mp.matrix([[ap[0],am[0]],[ap[1],am[1]]]); K=mp.matrix([[1,q],[0,p]])*mp.inverse(S)
    kap=mp.mpf(random.uniform(.6,1.6)); K=K*kap
    A=mp.inverse(K).T; g=gl(A)*g
    am_=(q,p) if kind!='ring' else (1,0); ap_=(1,0)
    def lims(g,s0=0,big=mp.mpf(sys.argv[2] if len(sys.argv)>2 else 22)):
        res=[]
        for s,a in ((big,ap_),(-big,am_)):
            x1=1/mp.cosh(s)**2   # 1-x^2
            lam,tau,pot,_=fields(g*D(s+s0)*g.T); w=mp.matrix(a); res.append((x1**2/(tau*(w.T*lam*w)[0]),pot))
        return res
    L=lims(g); pp,pm_=L[0][1],L[1][1]
    # gauge: shift psi via N0 on the left. canonical gauge of the plan
    if kind=='ring': sh=(-pm_[0],-pp[1])
    else:
        # psi1(+)=0 ; q psi1(-)+p psi2(-)=0
        s1=-pp[0]; s2=-(q*(pm_[0]+s1)+p*pm_[1])/p; sh=(s1,s2)
    N0=mp.expm(sh[0]*Tn[0]+sh[1]*Tn[1]); g=N0*g; L=lims(g); pp,pm_=L[0][1],L[1][1]
    Qc,j1,j2=[mp.pi/4*(pp[i]-pm_[i]) for i in (2,3,4)]; Dd=pm_[0]-pp[0]
    if kind=='ring': F=(j1-mp.pi*0-Dd*Qc/2)**2+Dd**2*Qc**2/
[... 2580 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:20:25

````
command:
cd /WORK; sed -n 95,420p /PAPERS/1812.08285.txt | cut -c1-1200
````

### TOOL RESULT  2026-12-25T02:20:25

````
(2.6)

$\displaystyle\begin{split}\text{Ric}(\gamma)_{ab}&=\frac{1}{2}\beta_{a}\beta_{b}-\nabla_{(a}\beta_{b)}+\frac{1}{2}\tilde{F}_{ac}\tilde{F}_{bd}\gamma^{cd}+\frac{1}{2}\varsigma^{2}\gamma_{ab}-\frac{\gamma_{ab}}{12}|\tilde{F}|^{2},\\
\alpha&=\frac{1}{2}\beta_{a}\beta^{a}-\frac{1}{2}\nabla_{a}\beta^{a}-\varsigma^{2}-\frac{|\tilde{F}|^{2}}{12},\\
d\star_{\gamma}\tilde{F}&=-\star_{\gamma}i_{\beta}\tilde{F}-\sqrt{3}\star_{\gamma}(d\varsigma-\varsigma\beta)+2\varsigma\tilde{F},\end{split}$

where $\nabla$ is the connection associated to $(\mathcal{H},\gamma)$. The above formulation of the field equations on near-horizon geometry spacetimes have many advantages over a standard spacetime approach. In particular, equations ( 2.6 ) are defined on a closed Riemannian manifold $(\mathcal{H},\gamma)$ as opposed to a non-compact Lorentzian one. This is a considerable simplification which facilitates global arguments.

The electric charge associated to the near-horizon geometry is given by

(2.7)

$\mathcal{Q}=\frac{1}{16\pi}\int_{\mathcal{H}}\left(\star F+\frac{1}{\sqrt{3}}\mathcal{A}\wedge F\right).$

Note that the field equations imply that the integrand is a closed 3-form. If $H_{2}(\mathcal{H})$ is nontrivial, then a dipole charge may be defined by

(2.8)

$\mathcal{D}[\mathbf{C}]=\frac{1}{2\pi}\int_{\mathbf{C}}F,$

for each homology class $[\mathbf{C}]\in H_{2}(\mathcal{H})$. This is a ‘local’ charge in the sense that it is not associated to a conserved magnetic charge. Furthermore, by introducing Killing fields $\eta_{(i)}$ that generate the $U(1)^{2}$ isometry with associated $2\pi$-orbits, so that

(2.9)

$\mathcal{L}_{\eta_{(i)}}\mathbf{g}=0\;,\qquad\mathcal{L}_{\eta_{(i)}}F=0\;,$

we may define angular momenta

(2.10)

$\mathcal{J}_{i}=\frac{1}{16\pi}\int_{\mathcal{H}}\star d\eta_{(i)}+\mathcal{A}(\eta_{(i)})\left(\star F+\frac{2}{3\sqrt{3}}\mathcal{A}\wedge F\right)$

where the same notation is used to denote the dual 1-form to the rotational Killing fields, and $\mathcal{L}$ represents Lie differentiation.
The field equations and the existence of the isometry imply once again that the integrand is a closed 3-form.

In the presence of a $U(1)^{2}$ isometry, solutions of the field equations for near-horizon geometries (or equivalently solutions $(\gamma,\beta,\varsigma,\tilde{F})$ of ( 2.6 )) can be interpreted as singular critical points of a weighted Dirichlet energy for maps from $(-1,1)\to G_{2(2)}/SO(4)$. The latter is an 8-dimensional non-compact Riemannian manifold equipped with a metric having non-positive sectional curvature.

###### Theorem 2.1 .

Given a cross-sectional horizon topology of $S^{3}$, $S^{1}\times S^{2}$, or $L(p,q)$ and values for the electric charge $\mathcal{Q}$, angular momenta $\mathcal{J}_{i}$, and dipole charge $\mathcal{D}$ (in the ring case), there exists a bi-axisymmetric near-horizon geometry solution of 5-dimensional minimal supergravity realizing these characteristics.
Moreover this solution is unique up to an isometry in the target space $G_{2(2)}/SO(4)$ and a translation in the arc length parameter for the harmonic map.

We note that this theorem includes the vacuum case [ 15 ] in which $\mathcal{Q}=\mathcal{D}=0$, and the target space is replaced by $SL(3,\mathbb{R})/SO(3)$. Furthermore, the solutions produced by this result may have conical singularities at the poles, although a proper balancing of angular momentum and charges should alleviate this type of irregularity.

## 3. Bi-Axisymmetric Near-Horizon Geometries

We are interested in proving existence and uniqueness properties of a class of solutions $(\mathbf{g},F)$ of the field equations that describe near-horizon geometries . Such geometries describe in a precise way the spacetime sufficiently close to a degenerate Killing horizon. The chief motivation for their study is that it is generally expected that any stationary, rotating extreme black hole must contain such a degenerate Killing horizon. In the analytic setting this ha
[... 21389 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:20:28

````
command:
cd /WORK; sed -n 420,760p /PAPERS/1812.08285.txt | cut -c1-1500 | grep -v '^$'
````

### TOOL RESULT  2026-12-25T02:20:28

````
$Q(x)=1-x^{2},$
as $Q(\pm 1)=\det\lambda(\pm 1)=0$ and $\Xi>0$. The requirement $\text{Ric}(h)_{rr}=0$ is automatically satisfied. The harmonic map equation ( 3.29 ) for $\mathcal{M}$ may now be expressed as
(3.40)
$\partial_{x}\left[(1-x^{2})\mathcal{M}^{-1}\partial_{x}\mathcal{M}\right]=0,$
which can be immediately be integrated to yield $(1-x^{2})\mathcal{M}^{-1}\partial_{x}\mathcal{M}=\mathcal{M}_{0}$ for some constant matrix $\mathcal{M}_{0}$.
Furthermore, using ( 3.39 ) produces
(3.41)
$\text{Ric}(h)_{xx}=\frac{2}{(1-x^{2})^{2}}$
which in turn yields, upon applying ( 3.29 ) the requirement that $\text{Tr}(\mathcal{M}_{0}^{2})=16$. We emphasize that the difference between our approach and that developed in [ 24 ] is that in the latter, the harmonic map equations ( 3.40 ) are solved for the matrix $\mathcal{M}(x)$ explicitly, in terms of a large set of integration constants. The downside of this approach, however, is that given the complicated form of $\mathcal{M}$ ( 3.30 ) it is not possible in practice to extract the harmonic map potentials, and hence the near-horizon geometry, from knowledge of $\mathcal{M}(x)$. Thus it is not clear how to obtain a classification following this method. In contrast, we will follow a more abstract approach focussing on properties of functional ( 3.27 ).
In summary we have shown that for a $U(1)^{2}$-invariant near-horizon geometry of the form ( 3.8 ), the field equations ( 2.2 ) reduce to solving the harmonic map equation (the second line of ( 3.29 )) for the 8 harmonic map scalars $(\lambda_{ij},\zeta^{i},\chi,\psi^{i})$, and then reconstructing the remaining near-horizon data $(\mathbf{a},\mathbf{b}^{i})$.
Before concluding this subsection we note that the electric charge ( 2.7 ), angular momenta ( 2.10 ), and dipole charge ( 2.8 ) (if $\mathcal{H}\cong S^{1}\times S^{2}$) can be expressed in terms of the boundary values of the harmonic map scalars. We refer to [ 4 ] for the details of the computation and simply give the results here, namely
(3.42)
$\mathcal{Q}=\frac{\pi}{4}\int_{-1}^{1}d\chi=\frac{\pi}{4}(\chi(1)-\chi(-1)),$
(3.43)
$\mathcal{J}_{i}=\frac{\pi}{4}\int_{-1}^{1}d\zeta^{i}=\frac{\pi}{4}(\zeta^{i}(1)-\zeta^{i}(-1)),$
and in the case of a ring horizon the dipole charge is
(3.44)
$\mathcal{D}=\frac{1}{2\pi}\int_{S^{2}}F=a^{i}(\psi^{i}(-1)-\psi^{i}(1)),$
where $\mathbf{v}=a^{i}\eta_{(i)}$ is the Killing field that vanishes at the poles of the $S^{2}$.
### 3.3. Relation to harmonic map energy
In order to perform the existence and uniqueness argument in the next section, it is advantageous to replace the matrix of scalars $\lambda_{ij}$ with a more convenient set of variables. This may be seen as a reparameterization of the target space. Firstly, note that for the near-horizon geometries discussed above the metric $h$ is completely determined by ( 3.39 ), and hence decouples from the harmonic map in the the functional ( 3.27 ). We may therefore view it as a functional of the variables $X$ alone defined on the closed interval $[-1,1]$ parameterized by the coordinate $x$. Explicitly, one finds that $\mathcal{S}[h,X]=-2\mathfrak{I}$ where
(3.45)
$\mathfrak{I}=\int_{-1}^{1}\left[(1-x^{2})G_{mn}\frac{dX^{m}}{dx}\frac{dX^{n}}{dx}-\frac{1}{1-x^{2}}\right]dx.$
Note that $\mathfrak{I}=0$ on critical points as a consequence of the 3-dimensional Einstein equation ( 3.29 ) upon using ( 3.41 ).
As explained in detail in [ 4 ] , we now introduce a convenient reparamterization of the target space. Firstly note that any $U(1)^{2}$-invariant horizon geometry must be diffeomorphic to $S^{1}\times S^{2}$ or the lens $L(p,q)$ [ 18 ] (see the discussion following ( 3.5 )); here $p$ and $q$ are coprime integers. In the case of the lens topology, introduce new variables $(U,V,W)$ as follows
(3.46)
$\displaystyle\begin{split}U=&\frac{1}{4}\log\left(\frac{\det\lambda}{p^{2}(1-x^{2})}\right),\\
V=&\frac{1}{2}\left(\frac{p^{2}(1+x)\lambda_{11}}{(1-x)\left[q^{2}\lambda_{11}-2q\lambda_{12}+\lambda_{22}\right
[... 17708 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:39

````
command:
cd /PAPERS; ls 2606.26263* 1104.2260*; sed -n 1,60p 2606.26263.txt | cut -c1-2500; grep -n -i "three-parameter\|classif\|lens\|open\|conical" 2606.26263.txt | cut -c1-300 | head -50
````

### TOOL RESULT  2026-12-25T02:22:39

````
1104.2260.txt
2606.26263.txt
# Charged and rotating near-horizon geometries in five dimensions

arXiv:2606.26263 (fetched 2026-12-25)

## Abstract

We present new charged and rotating near-horizon geometries in five-dimensional Einstein-Maxwell theory in closed analytic form. The solutions can be parametrised by the charge and two independent angular momenta. We also generalise these near-horizon geometries to theories with an additional Chern-Simons term in the action multiplied by an arbitrary coupling constant. The new solutions have the same entropy relations as expected for charged versions of extremal Myers-Perry black holes and for rotating versions of extremal Reissner-Nordström-Tangherlini black holes, but they do not reduce to the Myers-Perry horizon in the vacuum limit. The horizon cross-sections are spherical and carry a Sasakian structure. We exploit this structure to prove a characterisation of our solutions: without any symmetry assumptions, they are the most general rotating extremal horizons for which the co-rotating electric field is a (non-zero) constant. We further extend this construction to higher dimensions, where we show that any Sasaki-Einstein manifold generates a two-parameter family of charged and rotating horizons.

Full text source: arxiv html

# Charged and rotating near-horizon geometries in five dimensions

Alex Colling and Jun Liu
† † thanks: Email: [email redacted] † † thanks: Email: [email redacted]
Affiliation: Department of Applied Mathematics and Theoretical Physics,
University of Cambridge, Cambridge CB3 0WA, UK

###### Abstract

We present new charged and rotating near-horizon geometries in five-dimensional Einstein-Maxwell theory in closed analytic form. The solutions can be parametrised by the charge and two independent angular momenta. We also generalise these near-horizon geometries to theories with an additional Chern-Simons term in the action multiplied by an arbitrary coupling constant. The new solutions have the same entropy relations as expected for charged versions of extremal Myers-Perry black holes and for rotating versions of extremal Reissner-Nordström-Tangherlini black holes, but they do not reduce to the Myers-Perry horizon in the vacuum limit. The horizon cross-sections are spherical and carry a Sasakian structure. We exploit this structure to prove a characterisation of our solutions: without any symmetry assumptions, they are the most general rotating extremal horizons for which the co-rotating electric field is a (non-zero) constant. We further extend this construction to higher dimensions, where we show that any Sasaki-Einstein manifold generates a two-parameter family of charged and rotating horizons.

## 1 Introduction

A generalisation of the Kerr-Newman family of black holes to five-dimensional Einstein-Maxwell theory is not analytically known. This family of solutions should depend on four parameters: a mass, two independent angular momenta, and a charge. However, only special limits with either zero charge (Myers-Perry [ 48 ] ) or zero angular momenta (Reissner-Nordström-Tangherlini [ 54 ] ) are known in closed form. Charged and rotating solutions have only been constructed numerically [ 43 , 32 ] or perturbatively [ 1 ] , see also [ 11 ] . If one allows for an additional Chern-Simons term and fixes the Chern-Simons coupling to align with the bosonic part of five-dimensional minimal supergravity, a four-parameter family of solutions interpolating between these two limits is known analytically (Chong-Cvetic-Lü-Pope [ 7 ] ).

Restricting to extremal black holes, instead of the full black hole spacetime one can attempt to construct just the near-horizon geometry describing the intrinsic geometry of the (extremal) event horizon. This is a more tractable problem due to the presence of additional symmetries: the near-horizon geometry is invariant under a $SO(2,1)$ action preserving the Maxwell field [ 36 , 14 , 8 , 9 ] . The five-dimensional extremal Kerr-Newman hor
[... 11373 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:40

````
command:
cd /PAPERS; sed -n 805,850p 2606.26263.txt | cut -c1-900; echo ------; sed -n 955,975p 2606.26263.txt | cut -c1-900; echo; echo =====1104; grep -n "3.3\|(64)\|(6[0-9])" 1104.2260.txt | head -20
````

### TOOL RESULT  2026-12-25T02:22:40

````
(4.19)

where $\Lambda$ and $\Theta$ are Lagrange multipliers. The extremum is given by

$\Theta=\frac{\pi}{2}J_{1},\quad\Lambda=\pi Q,\quad\omega_{1}=\frac{4}{\omega_{2}}=2\sqrt{\frac{J_{2}}{J_{1}}},\quad\mu=0,$

(4.20)

and plugging these into ( 4.19 ) we get back $S=2\pi\sqrt{J_{1}J_{2}}$ (we have without loss of generality taken $J_{1}J_{2}>0$ in this calculation). Since the extremal charged Myers-Perry horizons are expected to satisfy the same entropy relation [ 32 ] , our analysis holds for those horizons as well.

### 4.3 Minimal supergravity family 1

As is the case for $\lambda=0$, a family of solutions at $\lambda=1$ connected to static solutions is missed by our rational parametrisation. The solution is

$\gamma=\frac{\Gamma(y)}{4y(1-y)}\differential y^{2}+\frac{c_{1}^{2}[3c_{1}^{2}y+q^{2}(1-y)]}{3\Gamma(y)}(1-y)\differential\phi_{1}^{2}\\
+\frac{2c_{1}c_{2}(3c_{1}c_{2}-q^{2})}{3\Gamma(y)}y(1-y)\differential\phi_{1}\differential\phi_{2}+\frac{c_{2}^{2}[3c_{2}^{2}(1-y)+q^{2}y]}{3\Gamma(y)^{2}}y\differential\phi_{2}^{2},$

(4.21a)

$\Gamma(y)=[c_{1}y+c_{2}(1-y)]^{2},\quad\psi(y)=-\frac{q}{\Gamma(y)},\quad B=\frac{\sqrt{3c_{1}c_{2}-q^{2}}}{2\Gamma(y)}\differential y\wedge\left(c_{1}^{2}\differential\phi_{1}+c_{2}^{2}\differential\phi_{2}\right),$

(4.21b)

$\omega_{1}=\frac{2c_{2}\sqrt{3c_{1}c_{2}-q^{2}}}{c_{1}q},\quad\omega_{2}=-\frac{2c_{1}\sqrt{3c_{1}c_{2}-q^{2}}}{c_{2}q},$

(4.21c)

where $c_{1},c_{2}>0$ and $0<q\leq\sqrt{3c_{1}c_{2}}$. This solution reduces to the $U(1)^{2}$-symmetric static solution ( A.1 ) (which solves the near-horizon equations for any $\lambda$) at $q^{2}=3c_{1}c_{2}$, but it does not have a vacuum limit. The homogeneous $(c_{1}=c_{2}$) case of this solution agrees with one branch of the CCLP solutions with equal angular momenta, the $\hat{\delta}=-1$ branch in conventions of [ 32 ] (see Appendix A.2 ). This is also the near-horizon geometry of the BMPV black hole [ 6 ] . Its conserved charges are given by

$Q=\frac{\sqrt{3}\pi}{4}c_{1}c_{2},\quad J_{1}=\frac{1}{4}c_{1}^{2}\pi\sqrt{c_{1}c_{2}-\frac{q^{2}}{3}},\quad J_{2}=-\frac{1}{4}c_{2}^{2}\pi\sqrt{c_{1}c_{2}-\frac{q^{2}}{3}},\quad S=\frac{\pi^{2}c_{1}c_{2}q}{2\sqrt{3}}.$

(4.22)

It has a simple entropy relation

$S=\sqrt{\frac{16\pi}{3\sqrt{3}}Q^{3}+4\pi^{2}J_{1}J_{2}}\,.$

(4.23)

Equation ( 4.23 ) also holds for the CCLP horizons, even though these solutions do not agree with ( 4.21 ) in the non-homogeneous case.

The family analogous to family 2 in § 4.2 for minimal supergravity is included in the general parametrisation below in § 4.4 , so we will not write it explicitly here. A major difference from the pure Einstein-Maxwell solution is that it has both vacuum and static limits.

### 4.4 General Chern-Simons coupling

There is a three-parameter family of solutions for any $\lambda$ extending the Kaluza-Klein family in § 4.2 . The solutions in fact consist of several disjoint regions. The entropy relation may differ between regions, but the fields have the same expression in terms of parameters $(c_{1},c_{2},\kappa,\lambda)$. Here $\kappa$ takes values in different ranges for different branches. Below we first present the general solution and then separate each region more carefully. The metric is
------
$\displaystyle=\kappa^{3}+3\lambda\kappa^{2}+(4\lambda^{2}-1)\kappa+\lambda(4\lambda^{2}-3),$

(4.26)

$\displaystyle\Sigma(\kappa,\lambda)$
$\displaystyle=\kappa^{5}+4\lambda\kappa^{4}+2(1+2\lambda^{2})\kappa^{3}+4\lambda\kappa^{2}+(4\lambda^{2}-3)\kappa+8\lambda(\lambda^{2}-1).$

At $\lambda=1$, the two three-parameter families in region I and V both satisfy a simple entropy relation agreeing with ( 4.23 ),

$\left.S^{(I,V)}\right|_{\lambda=1}=\sqrt{\left|\frac{16\pi}{3\sqrt{3}}(Q^{(I,V)})^{3}+4\pi^{2}J_{1}^{(I,V)}J_{2}^{(I,V)}\right|}.$

(4.27)

For general $\lambda$ we do not have a closed form expression for the entropy relations. For a fixed ratio $|J_{1}/J_{2}|=c_{1}^{2}/c_{2}^{2}$, we may plot the curves ( 4.25 ) as a function
[... 1531 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:44

````
command:
cd /WORK; sed -n 478,600p /PAPERS/1104.2260.txt | cut -c1-1500 | grep -v '^$'; sed -n 1286,1296p /PAPERS/2606.26263.txt | cut -c1-1500; sed -n 525,531p /PAPERS/2606.26263.txt | cut -c1-1200
````

### TOOL RESULT  2026-12-25T02:22:44

````
### 3.3 Physical charges
In this section we give explicit formulas for the various physical charges and horizon area, for spacetimes containing extremal Killing horizons whose near-horizon geometries are of the form we have derived, purely in terms of the potentials. We note that in this section our formulas are valid for any near-horizon geometry ( 24 ) in the general theory ( 2 ) with $U(1)^{D-3}$ rotational symmetry (i.e they do not require the sigma-model form of the equations of motion).
The area is the simplest to calculate (due to our choice of coordinates):
$A_{H}=\int_{\mathcal{H}}\epsilon_{\gamma}=\int_{\mathcal{H}}L^{D-2}dxd\phi^{1}\cdots d\phi^{D-3}=2(2\pi)^{D-3}L^{D-2}$
(57)
which shows that $L$ is an invariant quantity of a solution.
We define the electric charge by the conserved charge at spatial infinity:
$Q_{I}=\frac{1}{4\pi G}\int_{S_{\infty}}(g_{IJ}(\phi)\star F^{J}-S_{I})\;.$
(58)
Note that in four dimensions this expression is gauge invariant, as is the case in five dimensions assuming $F^{I}\to 0$ at spatial infinity. Using the Maxwell equation, one can then give an expression for this charge as an integral over $\mathcal{H}$:
$\displaystyle Q_{I}$
$\displaystyle=$
$\displaystyle\frac{1}{4\pi G}\int_{\mathcal{H}}\left(g_{IJ}(\phi)\star F^{J}-S_{I}\right)$
(59)
$\displaystyle=$
$\displaystyle\frac{1}{4\pi G}\int_{\mathcal{H}}g_{IJ}(\phi)\Delta^{J}\,\epsilon_{D-2}-\begin{cases}\frac{1}{4}h_{IJ}(\phi)F^{J}&\text{if }D=4\\
-\frac{1}{8}C_{IJK}A^{J}\wedge F^{K}&\text{if }D=5\end{cases}$
(60)
where in the second line we have written the integrand explicitly in terms of the near-horizon data. In four dimensions this may be evaluated explicitly using ( 33 ) and one finds
$Q_{I}=\frac{L}{2G}(\mu_{I}^{+}-\mu_{I}^{-})$
(61)
where $\mu^{\pm}_{I}={\mu_{I}}|_{x=\pm 1}$.
In five dimensions, one must take care to define the second term $\int_{\mathcal{H}}C_{IJK}A^{J}\wedge F^{K}$ properly, since in general we cannot assume the existence of a globally defined gauge field $A^{I}$ (in particular for $\mathcal{H}\cong S^{1}\times S^{2}$). For the topologies of interest it is sufficient to assume one can cover $\mathcal{H}$ with two charts such that $A^{I}$ can be made regular in each patch. Thus, split $\mathcal{H}=\mathcal{H}^{+}\cup\mathcal{H}^{-}\cup E$ where $\partial\mathcal{H}^{\pm}=\pm E$ and $A^{I}_{\pm}$ is regular in $\mathcal{H}^{\pm}$ and $A^{I}_{+}-A^{I}_{-}=\beta^{I}$. Then the correct definition is [ 14 ] 8 8
8
This is to ensure that $\int_{\mathcal{H}}A\wedge F=\int_{\Sigma}F\wedge F$ where $\Sigma$ is any manifold such that $\partial\Sigma=\mathcal{H}$.
$\int_{\mathcal{H}}C_{IJK}A^{J}\wedge F^{K}\equiv\int_{\mathcal{H}^{+}}C_{IJK}A^{J}_{+}\wedge F^{K}+\int_{\mathcal{H}^{-}}C_{IJK}A^{J}_{-}\wedge F^{K}+\int_{E}C_{IJK}A^{J}_{+}\wedge\beta^{K}\;.$
(62)
For our class of near-horizon geometries we can take $\mathcal{H}^{\pm}=\{0\leq\pm x\leq 1\}$ and $E=\{x=0\}$. We find that the charge formula then simplifies to
$Q_{I}=\frac{\pi L^{2}}{G}\left[\frac{1}{8}C_{IJK}(b_{2}^{J+}b_{1}^{K-}-b_{1}^{J+}b_{2}^{K-})+\int^{1}_{-1}dx\left(Lg_{IJ}\Delta^{J}-\frac{1}{8}C_{IJK}(b_{1}^{J}{b_{2}^{K}}^{\prime}-b^{J}_{2}{b^{K}_{1}}^{\prime})\right)\right]$
(63)
and thus using ( 33 ) we find
$Q_{I}=\frac{\pi L^{2}}{G}\left[\mu_{I}^{+}-\mu_{I}^{-}+\frac{1}{8}C_{IJK}(b_{2}^{J+}b_{1}^{K-}-b_{1}^{J+}b_{2}^{K-})\right]\;.$
(64)
One can check that this expression is in fact invariant under the gauge transformations ( 15 ) and ( 16 ).
Let us now consider magnetic charges. In four dimensions this is a genuine conserved charge given by
$P^{I}=\frac{1}{4\pi G}\int_{S_{\infty}}F^{I}=\frac{1}{4\pi G}\int_{\mathcal{H}}F^{I}$
(65)
where the second equality follows from using the Bianchi identity. This can be evaluated explicitly in terms of our potentials
$P^{I}=\frac{L}{2G}(b^{I+}-b^{I-})\;.$
(66)
In five dimensional asymptotically flat spacetimes there is no magnetic conserved charge. The closest analogue is the dipole charge which only exists fo
[... 6823 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:23:08

````
command:
cd /WORK; grep -n "at most five parameters" /PAPERS/2606.26263.txt | cut -c1-80; grep -o "This bound could be attained.*" /PAPERS/2606.26263.txt; grep -n -i "five parameters\|five-parameter\|five free" /PAPERS/2606.26263.txt | cut -c1-700
cat > scripts/rat.py <<'E'
import sympy as sp
from sympy import Rational as R
import sys; sys.path.insert(0,'scripts')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import g2
r2=sp.sqrt(2);r3=sp.sqrt(3)
for c in (r2,1/r2):
    S=sp.diag(1,1,1,1,1,1,c); Si=S.inv()
    f=lambda A,k: (S*A*Si*k).applyfunc(sp.nsimplify)
    T=[f(t,-r3) for t in g2.T]; X=f(g2.X,r3); Z=[f(z,1) for z in g2.Z]
    sh=lambda A:{(i+1,j+1):A[i,j] for i in range(7) for j in range(7) if A[i,j]!=0}
    print(c); [print(n,sh(A)) for n,A in (('Tnu1',T[0]),('Tnu2',T[1]),('Xmu',X),('Z1',Z[0]),('Z2',Z[1]))]
    print('eta',sh((Si.T*g2.H*Si).applyfunc(sp.simplify)))
E
python3 -I scripts/rat.py 2>&1 | tail -20 || true; sed -i "s#sys.path.insert(0,'scripts')#sys.path.insert(0,'/WORK/scripts')#" scripts/rat.py; python3 -I scripts/rat.py | tail -14
````

### TOOL RESULT  2026-12-25T02:23:10

````
486:Although we are not able to solve the near-horizon equations in full general
527:Turning our attention to the global solution on $H$, the only thing that is 
This bound could be attained for $\lambda=1$ by the horizons of the Kaluza-Klein black holes in [ 55 ] which, before imposing extremality, carry six independent charges. It is however still non-trivial to verify whether five of these charges remain independent in the near-horizon limit, which we have not carried out.
486:Although we are not able to solve the near-horizon equations in full generality, we are able to place an upper bound on the number of free continuous parameters. We show that any smooth family of solutions to ( 3.13 ), ( 3.14 ), consisting of the functions $(|K|^{2},\Gamma,\chi)$ and constants $(c,\beta)$, can be parametrised by at most five parameters 7 7
515:again evaluated at $y=0$. These equations are obtained from ( 3.3 ), ( 3.5 ) and ( 3.13c ). We will show that a solution to ( 3.13 ) is uniquely determined given generic values of $c$, $\beta$, $Q_{1}(0)$, $\Gamma(0)$, $\chi(0)$, $Q_{1}^{\prime}(0)$, $\Gamma^{\prime}(0)$, $\chi^{\prime}(0)$ subject to the constraints ( 3.14 , 3.15 ) or ( 3.16 ), resulting in a maximum of five parameters. The precise meaning of “generic” is explained below.
527:Turning our attention to the global solution on $H$, the only thing that is not fixed by the solution to the system ( 3.13 ) is the $GL(2,{{\mathbb{R}}})$ transformation relating $\varphi_{1},\varphi_{2}$ to the $2\pi$-periodic angles $\phi_{1},\phi_{2}$. Any regular solution must be such that at each endpoint $y=0$ or $y=1$, either $K=\partial_{\varphi_{1}}$ or $Q_{2}\partial_{\varphi_{1}}-\partial_{\varphi_{2}}$ vanishes. In the spherical case the Killing vectors vanishing at the two endpoints are different and correspond to $\partial_{\phi_{1}}$ and $\partial_{\phi_{2}}$ up to multiplicative constants, which are fixed by requiring the absence of conical singularities as in ( 3.10 ). H
529:For a ring $S^{2}\times S^{1}$ the situation is different: the same Killing vector vanishes at $y=0$ and $y=1$, so the removal of conical singularities imposes a constraint relating data at $y=0$ to data at $y=1$. There is no condition on the nowhere-vanishing Killing vector tangent to the $S^{1}$ factor, so the size of the circle is an additional free parameter. We expect the total number of parameters to still be at most five due to the constraint coming from removal of conical singularities, but it is not obvious that this constraint is independent of the other conditions above because it involves data at both endpoints. The near-horizon geometry of the most general known extremal bla
sqrt(2)
Tnu1 {(1, 7): 1, (5, 3): -1, (6, 2): 1, (7, 4): 2}
Tnu2 {(2, 7): 1, (4, 3): 1, (6, 1): -1, (7, 5): 2}
Xmu {(1, 5): -1, (2, 4): 1, (6, 7): -1, (7, 3): -2}
Z1 {(1, 3): -1, (6, 4): 1}
Z2 {(2, 3): -1, (6, 5): 1}
eta {(1, 4): -1, (2, 5): -1, (3, 6): -1, (4, 1): -1, (5, 2): -1, (6, 3): -1, (7, 7): 1/2}
sqrt(2)/2
Tnu1 {(1, 7): 2, (5, 3): -1, (6, 2): 1, (7, 4): 1}
Tnu2 {(2, 7): 2, (4, 3): 1, (6, 1): -1, (7, 5): 1}
Xmu {(1, 5): -1, (2, 4): 1, (6, 7): -2, (7, 3): -1}
Z1 {(1, 3): -1, (6, 4): 1}
Z2 {(2, 3): -1, (6, 5): 1}
eta {(1, 4): -1, (2, 5): -1, (3, 6): -1, (4, 1): -1, (5, 2): -1, (6, 3): -1, (7, 7): 2}
sqrt(2)
Tnu1 {(1, 7): 1, (5, 3): -1, (6, 2): 1, (7, 4): 2}
Tnu2 {(2, 7): 1, (4, 3): 1, (6, 1): -1, (7, 5): 2}
Xmu {(1, 5): -1, (2, 4): 1, (6, 7): -1, (7, 3): -2}
Z1 {(1, 3): -1, (6, 4): 1}
Z2 {(2, 3): -1, (6, 5): 1}
eta {(1, 4): -1, (2, 5): -1, (3, 6): -1, (4, 1): -1, (5, 2): -1, (6, 3): -1, (7, 7): 1/2}
sqrt(2)/2
Tnu1 {(1, 7): 2, (5, 3): -1, (6, 2): 1, (7, 4): 1}
Tnu2 {(2, 7): 2, (4, 3): 1, (6, 1): -1, (7, 5): 1}
Xmu {(1, 5): -1, (2, 4): 1, (6, 7): -2, (7, 3): -1}
Z1 {(1, 3): -1, (6, 4): 1}
Z2 {(2, 3): -1, (6, 5): 1}
eta {(1, 4): -1, (2, 5): -1, (3, 6): -1, (4, 1): -1, (5, 2): -1, (6, 3): -1, (7, 7): 2}
````

### TOOL CALL Bash  2026-12-25T02:24:48

````
command:
cd /WORK; cat > notes.md <<'E'
# notes (working memory)
- 02:35 UTC. Plan: rational basis (nu=-psi/sqrt3, mu=chi/sqrt3, e7 rescaled by 1/sqrt2) makes all matrices integer. scripts/rat.py prints them.
- Explicit general solution: M(s)=e^{2s}W+ sig W+^T + S0 + e^{-2s}W- sig^-1 W-^T, W-^T eta W+=1, sig any SPD 2x2. L+=16 det sig, L-=16/(B^2 det sig), B=det(W+^T eta W~-), F=pi^2 B/16.
- sig12/sig11 = shift of unseen psi(1) component, lam22(1)=det sig/sig11^2 for a+=(1,0).
- Any solution is such a geodesic: growth argument + tr S^4=(tr S^2)^2/4 gives eigenvalues (2,2,0,0,0,-2,-2).
- Existence elementary: grade-1 part of g2 kills V0 components (y1 x y2=0), grade-2 kills rest (isotropy). No Bruhat needed.
- NEW HOOK: arXiv:2606.26263 sect. 3.4 (line 527-529 of cache) says at most five parameters, "still non-trivial to verify" if attained at lambda=1. We get exactly five for S3, lens and ring. 
- Independent check planned: full 5D field equations exactly over Q with jets in x.
E
cat > scripts/master.py <<'E'
import sympy as sp
def mat(d):
    m=sp.zeros(7,7)
    for (i,j),v in d.items(): m[i-1,j-1]=v
    return m
T1=mat({(1,7):2,(5,3):-1,(6,2):1,(7,4):1}); T2=mat({(2,7):2,(4,3):1,(6,1):-1,(7,5):1})
X=mat({(1,5):-1,(2,4):1,(6,7):-2,(7,3):-1}); Z1=mat({(1,3):-1,(6,4):1}); Z2=mat({(2,3):-1,(6,5):1})
eta=mat({(1,4):-1,(4,1):-1,(2,5):-1,(5,2):-1,(3,6):-1,(6,3):-1,(7,7):2})
c=lambda A,B:A*B-B*A
print('comm T1T2 / X',c(T1,T2)==2*X,c(T1,T2)==-2*X,' T1X vs Z1',c(T1,X)==3*Z1,c(T1,X)==-3*Z1,c(T1,X)==-3*Z2)
print([ (g.T*eta+eta*g).is_zero_matrix for g in (T1,T2,X,Z1,Z2)])
def ex(A):
    S=sp.eye(7);P=sp.eye(7)
    for k in range(1,7): P=(P*A/k).applyfunc(sp.expand); S+=P
    return S.applyfunc(sp.expand)
def N(n1,n2,m,z1,z2): return (ex(z1*Z1+z2*Z2)*ex(m*X)*ex(n1*T1+n2*T2)).applyfunc(sp.expand)
P=sp.symbols('n1 n2 m z1 z2'); dP=sp.symbols('dn1 dn2 dm dz1 dz2')
n=N(*P); print('Ne3',list(n[:,2]))
ninv=(ex(-P[0]*T1-P[1]*T2)*ex(-P[2]*X)*ex(-P[3]*Z1-P[4]*Z2)).applyfunc(sp.expand)
dn=sum((n.diff(P[i])*dP[i] for i in range(5)),sp.zeros(7,7)); om=(ninv*dn).applyfunc(sp.expand)
U=dP[2]+P[0]*dP[1]-P[1]*dP[0]; Th=[dP[3+i]-P[i]*(3*dP[2]+P[0]*dP[1]-P[1]*dP[0]) for i in (0,1)]
print('MC form ok',(om-dP[0]*T1-dP[1]*T2-U*X-Th[0]*Z1-Th[1]*Z2).applyfunc(sp.expand).is_zero_matrix)
a=sp.symbols('a1 a2'); b=sp.symbols('b1 b2'); d1,d2,D1,D2,Xx,j1,j2,e1,e2=sp.symbols('d1 d2 D1 D2 X j1 j2 e1 e2')
def W(p,r): 
    q=N(*p); return sp.Matrix.hstack(q[:,2],q[:,3]*r[0]+q[:,4]*r[1])
def Bf(pp,ap,pm,am): return sp.expand((W(pp,ap).T*eta*W(pm,am)).det())
# centred gauge
Bc=Bf((d1,d2,Xx,j1,j2),a,(-d1,-d2,0,0,0),b)
print('centred terms',len(Bc.args)); 
print(sp.collect(Bc,[Xx,j1,j2]))
print('S3',sp.factor(Bf((0,d2,Xx,j1,j2),(1,0),(D1,0,0,0,0),(0,1))))
p,q=sp.symbols('p q'); print('lens',sp.factor(Bf((0,d2,Xx,j1,j2),(1,0),(p*D1,-q*D1,0,0,0),(q,p))))
D=sp.symbols('D')  # D=psi(-1)-psi(1) => nu(1)-nu(-1)= D' with D=sqrt3 D'
print('ring can',sp.factor(Bf((D,0,Xx,j1,j2),(1,0),(0,d2,0,0,0),(1,0))))
print('ring mirror',sp.factor(Bf((0,d2,Xx,j1,j2),(1,0),(-D,0,0,0,0),(1,0))))
print('ring centred',sp.factor(Bf((D/2,d2,Xx,j1,j2),(1,0),(-D/2,-d2,0,0,0),(1,0))))
E
python3 -I scripts/master.py
````

### TOOL RESULT  2026-12-25T02:24:48

````
comm T1T2 / X False True  T1X vs Z1 True False False
[True, True, True, True, True]
Ne3 [m*n1 - z1, m*n2 - z2, 1, n2, -n1, m**2 - n1*z2 + n2*z1, -m]
MC form ok True
centred terms 22
X**3*(a1*b2 - a2*b1) + X**2*(3*a1*b1*d1**2 + 3*a1*b2*d1*d2 + 3*a2*b1*d1*d2 + 3*a2*b2*d2**2) + X*(-3*a1*b2*d1*j2 + 3*a1*b2*d2*j1 + 3*a2*b1*d1*j2 - 3*a2*b1*d2*j1) + a1*b1*j1**2 + a2*b2*j2**2 + j1*(8*a1*b1*d1**2*d2 + 8*a1*b2*d1*d2**2 + a1*b2*j2 + 8*a2*b1*d1*d2**2 + a2*b1*j2 + 8*a2*b2*d2**3) + j2*(-8*a1*b1*d1**3 - 8*a1*b2*d1**2*d2 - 8*a2*b1*d1**2*d2 - 8*a2*b2*d1*d2**2)
S3 X**3 + j1*j2
lens X**3*p + j1**2*q + j1*j2*p
ring can -D**3*j2 + 3*D**2*X**2 - 3*D*X*j1 + j1**2
ring mirror -D**3*j2 + 3*D**2*X**2 + 3*D*X*j1 + j1**2
ring centred (-4*D**3*j2 + 3*D**2*X**2 + 8*D**2*d2*j1 + 4*j1**2)/4
````

### TOOL CALL Bash  2026-12-25T02:25:03

````
command:
cd /WORK; sed -n 50,94p /PAPERS/1812.08285.txt | cut -c1-1100 | grep -v '^$'
cat >> scripts/master.py <<'E'
print('--- gauge action and 3-form')
c1,c2=sp.symbols('c1 c2'); s=(N(c1,c2,0,0,0)*N(*P)).applyfunc(sp.expand)
print('shifted Ne3',list(s[:,2]))
import itertools
trip=list(itertools.combinations(range(7),3)); idx={t:i for i,t in enumerate(trip)}
gens=[T1,T2,X,Z1,Z2]; gens+= [ (eta.inv()*g.T*eta) for g in gens]  # check whether transposes
gensT=[g.T for g in gens[:5]]
# opposite nilpotents: M-dual: theta(g)=-D0 g^T D0^-1 with D0=diag(1..1,1/2)
D0=sp.diag(1,1,1,1,1,1,sp.Rational(1,2)); L=gens[:5]+[D0*g.T*D0.inv() for g in gens[:5]]
print('opp preserve eta',[(g.T*eta+eta*g).is_zero_matrix for g in L[5:]])
rows=[]
def act(g,t): # (g.phi)(e_t)=sum phi(g e_i,e_j,e_k)+...
    r=[0]*35
    for pos in range(3):
        for i in range(7):
            v=g[i,t[pos]]
            if v!=0:
                l=list(t); l[pos]=i
                if len(set(l))==3:
                    sg=1; m=l[:]
                    for x in range(3):
                        for y in range(x+1,3):
                            if m[x]>m[y]: sg=-sg
                    r[idx[tuple(sorted(l))]]+=sg*v
    return r
for g in L:
    for t in trip: rows.append(act(g,t))
ns=sp.Matrix(rows).nullspace(); print('dim inv 3-forms',len(ns)); ph=ns[0]
print({tuple(x+1 for x in trip[i]):ph[i] for i in range(35) if ph[i]!=0})
E
python3 -I scripts/master.py | sed -n '/---/,$p'
````

### TOOL RESULT  2026-12-25T02:25:04

````
As we explain below, the near-horizon limit zooms in on the region near the event horizon. This removes a radial degree of freedom. Thus instead of solving PDEs on a (stationary) Lorentzian manifold of dimension $D$, the field equations reduce to geometric equations on a $D-2$-dimensional closed Riemannian manifold (a spatial cross-section of the event horizon). This is clearly a considerable simplification, although it is still very difficult in general to perform a classification. Typically an additional assumption must be imposed. For example, a classification of supersymmetric near-horizon geometries is possible in $D=5$ supergravity [ 33 ] . In the problem at hand, $U(1)^{D-3}$-invariant near-horizon geometries of stationary, extreme black holes are cohomogeneity one. The near-horizon geometries reduce to harmonic maps from a closed interval to a target space with nonpositive sectional curvature. It turns out that these harmonic maps are singular in the sense that they will blow-up at the endpoints of the orbit space interval. Given a harmonic map satisfying appropriate boundary
For the large class of gravitational theories which admit a harmonic map formulation (e.g. pure vacuum and various supergravity models) it is possible to integrate the resulting ODEs explicitly to obtain an analytic expression for a coset representative matrix associated with the target space [ 24 ] . In the vacuum, it is possible to determine the harmonic map scalars explicitly and then obtain a full classification of near-horizon geometries of $D$-dimensional stationary extreme vacuum black holes admitting a $U(1)^{D-3}$ isometry subgroup [ 15 ] . However, in supergravity theories with more complicated matter content (scalar fields and multiple Maxwell fields) the problem of obtaining the harmonic map functions from the coset matrix reduces to solving a large set of algebraic constraints which is, in practice, not possible. This makes it impossible to reconstruct the near-horizon geometries from the harmonic map and prevents a classification, mainly because one cannot implement global regularity conditions on the local solutions. Thus neither the problem of existence nor uniqueness
In this work we will instead introduce an abstract approach into the study of this problem of existence and uniqueness for near-horizon geometries in theories admitting a harmonic map formulation. Of particular interest is $D=5$ minimal supergravity, as it arises within the context of string theory compactified on the torus $T^{5}$.
This approach is originally due to Weinstein [ 36 ] , who exploited the fact that the stationary, axisymmetric Einstein-Maxwell equations in 4-dimensions reduce to a harmonic map with prescribed singularities $\Psi:\mathbb{R}^{3}\setminus\Gamma\to\mathbb{H}_{\mathbb{C}}^{2}$ where $\Gamma$ represents the axis of symmetry. In particular he succeeded in proving the existence and uniqueness of such harmonic maps with prescribed singularities. This elegant technique yields solutions describing multiple rotating black hole configurations which are smooth away from the axis. Very recently, this method was extended to the $D=5$ bi-axisymmetric vacuum setting by one of the present authors, Weinstein, and Yamada [ 20 , 21 ] . This work achieved existence and uniqueness results for singular harmonic maps corresponding to black holes of lens and ring topology and having various asymptotics at infinity.
## 2. Statement of Main Results
We will consider five dimensional spacetimes $(M,\mathbf{g},F)$ where $M$ is a smooth, orientable manifold equipped with a Lorentzian metric $\mathbf{g}$ having signature $(-,+,+,+,+)$, and $F$ is a closed 2-form describing the Maxwell field. A solution $(M,\mathbf{g},F)$ of $D=5$ minimal supergravity is a critical point of the following action functional
(2.1)
$\mathcal{S}=\int_{M}R\star 1-\frac{1}{2}F\wedge\star F-\frac{1}{3\sqrt{3}}F\wedge F\wedge\mathcal{A},$
where $\star$ is the Hodge dual operator associated to $\m
[... 2917 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:25:37

````
command:
cd /WORK; cat > scripts/expl.py <<'E'
import sympy as sp, random, itertools, sys, time
R=sp.Rational
def mat(d):
    m=sp.zeros(7,7)
    for (i,j),v in d.items(): m[i-1,j-1]=v
    return m
T1=mat({(1,7):2,(5,3):-1,(6,2):1,(7,4):1}); T2=mat({(2,7):2,(4,3):1,(6,1):-1,(7,5):1})
X=mat({(1,5):-1,(2,4):1,(6,7):-2,(7,3):-1}); Z1=mat({(1,3):-1,(6,4):1}); Z2=mat({(2,3):-1,(6,5):1})
eta=mat({(1,4):-1,(4,1):-1,(2,5):-1,(5,2):-1,(3,6):-1,(6,3):-1,(7,7):2}); ei=eta.inv()
phi={}
for t in ((1,2,3),(1,4,7),(2,5,7),(3,6,7),(4,5,6)):
    for p in itertools.permutations(range(3)):
        s=sp.LeviCivita(*p); phi[tuple(t[k]-1 for k in p)]=s
def cross(x,y):
    v=sp.zeros(7,1)
    for (i,j,k),s in phi.items(): v[k]+=s*x[i]*y[j]
    return ei*v
def ex(A):
    S=sp.eye(7);P=sp.eye(7)
    for k in range(1,7): P=P*A/k; S+=P
    return S
def N(n1,n2,m,z1,z2): return ex(z1*Z1+z2*Z2)*ex(m*X)*ex(n1*T1+n2*T2)
def W(p,r):
    q=N(*p); return sp.Matrix.hstack(q[:,2],q[:,3]*r[0]+q[:,4]*r[1])
def solution(pp,ap,pm,am,sig,x):
    Wp=W(pp,ap); Wt=W(pm,am); G=Wp.T*eta*Wt; B=G.det(); Wm=Wt*G.inv()
    si=sig.inv(); z=[[cross(Wp[:,i],Wm[:,j]) for j in (0,1)] for i in (0,1)]
    S0=sp.zeros(7,7)
    for i,j,k,l in itertools.product((0,1),repeat=4): S0+=si[k,i]*sig[l,j]*z[l][k]*z[j][i].T
    e=(1+x)/(1-x)
    return B,Wp*sig*Wp.T,S0,Wm*si*Wm.T,z,Wp,Wm
if __name__=='__main__':
    random.seed(1); rr=lambda:R(random.randint(-5,5),random.randint(1,4))
    pp=[rr() for _ in range(5)]; pm=[rr() for _ in range(5)]
    sig=sp.Matrix([[2,1],[1,3]]); 
    B,Sp,S0,Sm,z,Wp,Wm=solution(pp,(1,0),pm,(2,5),sig,None)
    print('B',B,'trace z',(z[0][0]+z[1][1]).T, 'null',cross(Wp[:,0],Wp[:,1]).T,cross(Wm[:,0],Wm[:,1]).T)
    for c in (R(1,2),1,-1,2,-R(1,2),R(1,4),-R(1,4)):
        for t in (1,3):
            M=t*Sp+c*S0+Sm/t; print(c,t,(M*eta*M-ei).is_zero_matrix,end=' | ')
    P0=ei-Wp*Wm.T-Wm*Wp.T; Q=sum((z[i][j]*z[j][i].T for i in (0,1) for j in (0,1)),sp.zeros(7,7)); print('P0 ratio',[sp.simplify(P0[i,j]/Q[i,j]) for i in range(7) for j in range(7) if Q[i,j]!=0][:5])
E
python3 -I scripts/expl.py
````

### TOOL RESULT  2026-12-25T02:25:37

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/scripts/expl.py", line 36, in <module>
    B,Sp,S0,Sm,z,Wp,Wm=solution(pp,(1,0),pm,(2,5),sig,None)
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/scripts/expl.py", line 30, in solution
    e=(1+x)/(1-x)
       ~^~
TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'
````

### TOOL CALL Bash  2026-12-25T02:25:39

````
command:
cd /WORK; sed -i '/e=(1+x)/d' scripts/expl.py; python3 -I scripts/expl.py
````

### TOOL RESULT  2026-12-25T02:25:40

````
B 221495/576 trace z Matrix([[0, 0, 0, 0, 0, 0, 0]]) null Matrix([[0, 0, 0, 0, 0, 0, 0]]) Matrix([[0, 0, 0, 0, 0, 0, 0]])
1/2 1 False | 1/2 3 False | 1 1 True | 1 3 True | -1 1 True | -1 3 True | 2 1 False | 2 3 False | -1/2 1 False | -1/2 3 False | 1/4 1 False | 1/4 3 False | -1/4 1 False | -1/4 3 False | P0 ratio [1, 1, 1, 1, 1]
````

### TOOL CALL Bash  2026-12-25T02:25:53

````
command:
cd /WORK; cat > scripts/fields.py <<'E'
import sys; sys.path.insert(0,'/WORK/scripts')
from expl import *
x=sp.symbols('x')
def extract(pp,ap,pm,am,sig):
    B,Sp,S0,Sm,*_=solution(pp,ap,pm,am,sig,None)
    c=lambda f: sp.cancel(sp.together(f))
    M=(Sp*(1+x)**2+S0*(1-x**2)+Sm*(1-x)**2).applyfunc(sp.expand)  # times 1/(1-x^2)
    d=M[2,2]; tau=c((1-x**2)/d)
    v=[c(M[i,2]/d) for i in range(7)]
    n2=v[3]; n1=-v[4]; m=-v[6]; z1=c(m*n1-v[0]); z2=c(m*n2-v[1])
    # block 45: lam^{-1} = M45 - n n^T/tau , n=(n2,-n1)
    n=[n2,-n1]; Li=sp.Matrix(2,2,lambda i,j:c(M[3+i,3+j]/(1-x**2)-n[i]*n[j]/tau))
    lam=sp.Matrix([[Li[1,1],-Li[0,1]],[-Li[0,1],Li[0,0]]]).applyfunc(lambda f:c(f*tau))
    return B,lam,tau,(n1,n2),m,(z1,z2)
def nh(lam,tau,nu,m,z):
    c=lambda f: sp.cancel(sp.together(f)); D=lambda f:sp.diff(f,x)
    w=nu[0]*D(nu[1])-nu[1]*D(nu[0]); U=c(D(m)+w); Th=[c(D(z[i])-nu[i]*(3*D(m)+w)) for i in (0,1)]
    Xi=c((1-x**2)/tau); b=[c(Xi*(lam[1-i,1-i]*Th[i]-lam[0,1]*Th[1-i])/tau) for i in (0,1)]
    a=c(Xi*U-nu[0]*b[0]-nu[1]*b[1]); return Xi,b,a
if __name__=='__main__':
    random.seed(int(sys.argv[1])); rr=lambda:R(random.randint(-3,3),random.randint(1,2))
    for ap,am in (((1,0),(0,1)),((1,0),(2,5)),((1,0),(1,0)),((2,1),(-1,3))):
        pp=[rr() for _ in range(5)]; pm=[rr() for _ in range(5)]; sig=sp.Matrix([[R(1,3),R(1,5)],[R(1,5),2]])
        t0=time.time(); B,lam,tau,nu,m,z=extract(pp,ap,pm,am,sig); 
        print('B',B,'det lam=tau',sp.cancel(lam.det()-tau)==0,'M spd-ish lam(0)',lam.subs(x,0).evalf(5).tolist(),tau.subs(x,0).evalf(5))
        if B==0: continue
        Xi,b,a=nh(lam,tau,nu,m,z); print(' b',b,'a',a, 'Xi',sp.factor(Xi) if ap==(1,0) and am==(0,1) else '', round(time.time()-t0,1),'s')
        L=lambda r,e: sp.cancel((1-x**2)**2/(tau*sum(lam[i,j]*r[i]*r[j] for i in (0,1) for j in (0,1)))).subs(x,e)
        print(' L+,16det',L(ap,1),16*sig.det(),' L-',L(am,-1),16/(B**2*sig.det()))
        print(' end nu+',[f.subs(x,1) for f in nu],pp[:2],'nu-',[f.subs(x,-1) for f in nu],pm[:2],'lam+',lam.subs(x,1).tolist())
E
python3 -I scripts/fields.py 1
````

### TOOL RESULT  2026-12-25T02:25:55

````
B -77/8 det lam=tau True M spd-ish lam(0) [[0.44655, -0.19653], [-0.19653, 1.1792]] 0.48796
 b [-2/11, 78/77] a 40/77 Xi -2*(457409*x**2 - 158123*x - 856612)/835989 0.5 s
 L+,16det 752/75 752/75  L- 76800/278663 76800/278663
 end nu+ [-2, -2/5] [-2, -1] nu- [99/574, -3/2] [-3/2, -3/2] lam+ [[0, 0], [0, 141/25]]
B 1315/8 det lam=tau True M spd-ish lam(0) [[0.30340, -0.40822], [-0.40822, 1.2162]] 0.20237
 b [2248/1315, 1528/1315] a 868/1315 Xi  0.4 s
 L+,16det 752/75 752/75  L- 3072/3250943 3072/3250943
 end nu+ [1, -2/5] [1, -1] nu- [-360170/231401, 375469/231401] [0, 1] lam+ [[0, 0], [0, 141/25]]
B -98 det lam=tau True M spd-ish lam(0) [[0.37891, 0.15336], [0.15336, 1.2467]] 0.44887
 b [-1/4, 7/8] a -1/4 Xi  0.4 s
 L+,16det 752/75 752/75  L- 300/112847 300/112847
 end nu+ [2, 21/10] [2, 3/2] nu- [-3/2, -491/16429] [-3/2, 1] lam+ [[0, 0], [0, 141/25]]
B 487/4 det lam=tau True M spd-ish lam(0) [[0.13691, -0.12388], [-0.12388, 0.43368]] 0.044029
 b [596/487, -600/487] a -384/487 Xi  0.4 s
 L+,16det 752/75 752/75  L- 19200/11146943 19200/11146943
 end nu+ [9/10, 11/5] [3/2, 1] nu- [-145373/287626, -431959/287626] [-1/2, -3/2] lam+ [[141/25, -282/25], [-282/25, 564/25]]
````

### TOOL CALL Bash  2026-12-25T02:26:23

````
command:
cd /WORK; cat > scripts/five.py <<'E'
# Independent 5D check: metric (3.8), f=F/sqrt3, coordinates (v,r,x,p1,p2). Exact 2-variable jets in (r,x).
import itertools
from fractions import Fraction as Q
class J:  # truncated Taylor, coefficients c[(i,j)] of dr^i dx^j, i+j<=2
    K=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
    __slots__=('c',)
    def __init__(s,c): s.c=c
    @staticmethod
    def k(v): return J([Q(v)]+[Q(0)]*5)
    def __add__(s,o): o=o if isinstance(o,J) else J.k(o); return J([a+b for a,b in zip(s.c,o.c)])
    __radd__=__add__
    def __neg__(s): return J([-a for a in s.c])
    def __sub__(s,o): return s+(-(o if isinstance(o,J) else J.k(o)))
    def __mul__(s,o):
        if not isinstance(o,J): return J([a*o for a in s.c])
        a,b=s.c,o.c
        return J([a[0]*b[0],a[0]*b[1]+a[1]*b[0],a[0]*b[2]+a[2]*b[0],a[0]*b[3]+a[1]*b[1]+a[3]*b[0],
                  a[0]*b[4]+a[1]*b[2]+a[2]*b[1]+a[4]*b[0],a[0]*b[5]+a[2]*b[2]+a[5]*b[0]])
    __rmul__=__mul__
    def inv(s):
        i=J.k(1/s.c[0]); 
        for _ in range(2): i=i*(J.k(2)-s*i)
        return i
    def d(s,m): # derivative (valid to one order less)
        a=s.c
        if m==1: return J([a[1],2*a[3],a[4],Q(0),Q(0),Q(0)])
        if m==2: return J([a[2],a[4],2*a[5],Q(0),Q(0),Q(0)])
        return J.k(0)
def perm_sign(p):
    s=1
    for i in range(len(p)):
        for j in range(i): 
            if p[j]>p[i]: s=-s
    return s
def minv(A):
    n=len(A); A=[r[:]+[J.k(int(i==j)) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        p=next(k for k in range(i,n) if A[k][i].c[0]!=0); A[i],A[p]=A[p],A[i]
        iv=A[i][i].inv(); A[i]=[t*iv for t in A[i]]
        for k in range(n):
            if k!=i:
                f=A[k][i]; A[k]=[u-f*t for u,t in zip(A[k],A[i])]
    return [r[n:] for r in A]
def residual(Xi,tau,lam,nu,b,a,x0,r0):
    """fields: (value,first,second derivative) triples in x at x0; returns (max Einstein residual==0, gauge residuals for both orientations)"""
    X=lambda t:J([Q(t[0]),Q(0),Q(t[1]),Q(0),Q(0),Q(t[2])/2]); r=J([Q(r0),Q(1),Q(0),Q(0),Q(0),Q(0)])
    Xi=X(Xi); tau=X(tau); l=[[X(lam[i][j]) for j in (0,1)] for i in (0,1)]; n=[X(t) for t in nu]
    g=[[J.k(0) for _ in range(5)] for _ in range(5)]
    lb=[l[i][0]*b[0]+l[i][1]*b[1] for i in (0,1)]
    g[0][0]=(lb[0]*b[0]+lb[1]*b[1]-Xi)*r*r; g[0][1]=g[1][0]=Xi; g[2][2]=tau.inv()
    for i in (0,1):
        g[0][3+i]=g[3+i][0]=lb[i]*r
        for j in (0,1): g[3+i][3+j]=l[i][j]
    gi=minv(g); R5=range(5)
    dg=[[[g[i][j].d(m) for m in R5] for j in R5] for i in R5]
    low=[[[ (dg[i][j][k]+dg[i][k][j]-dg[j][k][i])*Q(1,2) for k in R5] for j in R5] for i in R5]
    Ga=[[[sum((gi[i][l_]*low[l_][j][k] for l_ in R5),J.k(0)) for k in R5] for j in R5] for i in R5]
    # potential A/sqrt3 = a r dv + nu_i (dp_i + b_i r dv), since psi=-sqrt3 nu
    A=[(J.k(a)+n[0]*b[0]+n[1]*b[1])*r,J.k(0),J.k(0),n[0],n[1]]
    f=[[A[j].d(i)-A[i].d(j) for j in R5] for i in R5]
    fu=[[sum((gi[i][k]*gi[j][l_]*f[k][l_] for k in R5 for l_ in R5),J.k(0)) for j in R5] for i in R5]
    f2=sum((f[i][j]*fu[i][j] for i in R5 for j in R5),J.k(0)).c[0]
    ok=True; size=Q(0)
    for i in R5:
        for j in R5:
            ric=sum((Ga[k][i][j].d(k)-Ga[k][i][k].d(j) for k in R5),J.k(0))+sum((Ga[k][k][l_]*Ga[l_][i][j]-Ga[k][j][l_]*Ga[l_][i][k] for k in R5 for l_ in R5),J.k(0))
            ff=sum((f[i][k]*gi[k][l_]*f[j][l_] for k in R5 for l_ in R5),J.k(0)).c[0]
            e=ric.c[0]-(Q(3,2)*ff-Q(1,4)*f2*g[i][j].c[0]); size+=abs(ric.c[0])
            ok&=(e==0)
    # sqrt(-g)=Xi (checked): div f^{ab} = o/(4) eps^{bcdef} f_cd f_ef
    det=J.k(0)
    for p in itertools.permutations(R5):
        t=J.k(perm_sign(p))
        for i in R5: t=t*g[i][p[i]]
        det=det+t
    ok&=all(u==0 for u in (det+Xi*Xi).c)
    res=[]
    for o in (1,-1):
        good=True
        for bb in R5:
            dv=sum(((Xi*fu[a_][bb]).d(a_) for a_ in R5),J.k(0)).c[0]
            cs=Q(0)
            for p in itertools.permutations([k for k in R5 if k!=bb]):
                cs+=perm_sign((bb,)+p)*f[p[0]][p[1]].c[0]*f[p[2]][p[3]].c[0]
            good&=(dv==Q(o,4)*cs)
        res.append(good)
    return ok,res,size
E
cat > scripts/t5.py <<'E'
import sys; sys.path.insert(0,'/WORK/scripts')
from fields import *; from five import residual, Q
random.seed(int(sys.argv[1])); rr=lambda:R(random.randint(-3,3),random.randint(1,2)); F=lambda e:Q(int(sp.Rational(e).p),int(sp.Rational(e).q))
for ap,am in (((1,0),(0,1)),((1,0),(2,5)),((1,0),(1,0)),((2,1),(-1,3))):
    pp=[rr() for _ in range(5)]; pm=[rr() for _ in range(5)]; sig=sp.Matrix([[R(1,3),R(1,5)],[R(1,5),2]])
    B,lam,tau,nu,m,z=extract(pp,ap,pm,am,sig); 
    if B==0: print('B=0');continue
    Xi,b,a=nh(lam,tau,nu,m,z); x0=R(1,3); tr=lambda f:tuple(F(sp.diff(f,x,k).subs(x,x0)) for k in (0,1,2))
    args=dict(Xi=tr(Xi),tau=tr(tau),lam=[[tr(lam[i,j]) for j in (0,1)] for i in (0,1)],nu=[tr(f) for f in nu],x0=F(x0),r0=Q(2,3))
    print(residual(b=[F(t) for t in b],a=F(a),**args)[:2], 'control',residual(b=[F(b[0])+Q(1,7),F(b[1])],a=F(a),**args)[:2])
    # closed form of b: compare with dlogB
    print(' b*B',[t*B for t in b],a*B)
E
time python3 -I scripts/t5.py 1
````

### TOOL RESULT  2026-12-25T02:26:26

````
(True, [True, False]) control (False, [False, False])
 b*B [7/4, -39/4] -5
(True, [True, False]) control (False, [False, False])
 b*B [281, 191] 217/2
(True, [True, False]) control (False, [False, False])
 b*B [49/2, -343/4] 49/2
(True, [True, False]) control (False, [False, False])
 b*B [149, -150] -96

real	0m3.252s
user	0m3.193s
sys	0m0.056s
````

### TOOL CALL Bash  2026-12-25T02:27:05

````
command:
cd /WORK; cat >> notes.md <<'E'
- 03:00 UTC. scripts/expl.py, fields.py, five.py, t5.py: explicit solution verified exactly against full 5D equations (R_ab, d*F+F^F/sqrt3=0) for S3, L(5,2), ring, general rods. c=1 in S0 formula. phi=e123+e147+e257+e367+e456.
- Master invariant formula (centred gauge psi(1)=-psi(-1)): B=pX^3+3al*be*X^2+j+j- -(3pX+8al*be)(d1j2-d2j1); SI: F=J+J- +4pQ^3/(3rt3 pi)+u+u-Q^2/3+(pQ+2pi u+u-/(3rt3))(dpsi1 J2-dpsi2 J1), u+-=a+-.(psi(1)-psi(-1))/2, dpsi=(psi(1)-psi(-1))/2.
- Shift: mu'=mu-w, zeta_i'=zeta_i+3c_i mu-(nu_i+2c_i)w, w=c1nu2-c2nu1.
- Ring in canonical gauge: sigma12=0, only modulus lam22(1). S3/lens: H^2. Total 5 parameters each.
- translation = scaling of sigma.
E
cat > scripts/btest.py <<'E'
import sys; sys.path.insert(0,'/WORK/scripts')
from fields import *
v=sp.symbols('n1 n2 m z1 z2'); w=sp.symbols('k1 k2 l y1 y2')
random.seed(1); rr=lambda:R(random.randint(-3,3),random.randint(1,2))
for ap,am in (((1,0),(0,1)),((1,0),(2,5)),((1,0),(1,0)),((2,1),(-1,3))):
    pp=[rr() for _ in range(5)]; pm=[rr() for _ in range(5)]
    Bs=sp.expand((W(v,ap).T*eta*W(pm,am)).det()); g=[sp.diff(Bs,t).subs(dict(zip(v,pp))) for t in v]
    print('dB/d(mu,z1,z2)',g[2:])
E
python3 -I scripts/btest.py
````

### TOOL RESULT  2026-12-25T02:27:06

````
dB/d(mu,z1,z2) [-15/2, 7/8, -39/8]
dB/d(mu,z1,z2) [651/4, 281/2, 191/2]
dB/d(mu,z1,z2) [147/4, 49/4, -343/8]
dB/d(mu,z1,z2) [-144, 149/2, -75]
````

### TOOL CALL WebSearch  2026-12-25T02:27:06

````
query:
classification near-horizon geometries five-dimensional minimal supergravity U(1)^2 five-parameter family explicit general solution lens space black ring conical singularity condition

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T02:27:07

````
query:
2026 arXiv general extremal horizons D=5 minimal supergravity all solutions G2(2) coset near-horizon geometry entropy relation charges five parameters

mode:
standard
````

### TOOL RESULT  2026-12-25T02:27:11

````
Web search results for query: "classification near-horizon geometries five-dimensional minimal supergravity U(1)^2 five-parameter family explicit general solution lens space black ring conical singularity condition"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10105937"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1712.07092v2"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/1104.2260"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0907.0410v1"},{"title":"Existence and Uniqueness of Near-Horizon Geometries for 5-Dimensional Black Holes","url":"https://inspirehep.net/literature/1710379"},{"title":"Existence and Uniqueness of Near-Horizon Geometries for 5-Dimensional Black Holes","url":"https://arxiv.org/pdf/1812.08285"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://ar5iv.labs.arxiv.org/html/1104.2260"},{"title":"Supersymmetric black holes with a single axial symmetry in five dimensions","url":"https://arxiv.org/pdf/2206.11782"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://arxiv.org/pdf/1104.2260"},{"title":"Bounding Horizon Area by Angular Momentum, Charge, and Cosmological Constant in 5-Dimensional Minimal Supergravity","url":"https://arxiv.org/pdf/1712.01764"}]

The search turned up the relevant literature, but not the specific explicit general solution with the conical-singularity condition you asked about. The closest match is Kunduri and Lucietti's paper (arXiv:1104.2260), which states that for any such near-horizon geometry the functional form may be determined. It applies this to five dimensional minimal supergravity and constructs an example of a five parameter near-horizon geometry solution with S1 × S2 horizon topology. The snippets I saw don't show the conical-singularity condition itself, so you'd need to check the full text for that.

For the classification itself:
- The supersymmetric case is settled. The near-horizon geometries of supersymmetric black holes in this theory were completely determined, and the horizon geometries are a (squashed) three-sphere, lens space L(p,q), and S1 × S2.
- Alaee, Khuri and Kunduri (arXiv:1812.08285) prove existence of all possible bi-axisymmetric near-horizon geometries of 5-dimensional minimal supergravity, and establish uniqueness up to an isometry of the symmetric space.
- Breunhölder and Lucietti (arXiv:1712.07092) construct the general smooth black hole solution for each allowed rod structure, including black lenses with a lens space L(p, 1) horizon.

Sources: par.nsf.gov/servlets/purl/10105937, arxiv.org/pdf/1104.2260, arxiv.org/pdf/1812.08285, arxiv.org/pdf/1712.07092v2, arxiv.org/pdf/2206.11782.


````

### TOOL RESULT  2026-12-25T02:27:12

````
Web search results for query: "2026 arXiv general extremal horizons D=5 minimal supergravity all solutions G2(2) coset near-horizon geometry entropy relation charges five parameters"

Links: [{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://ar5iv.labs.arxiv.org/html/1104.2260"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://ar5iv.arxiv.org/html/1104.2260"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10105933"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10105937"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1801.08833"},{"title":"arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1801.08833"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://arxiv.org/pdf/1104.2260"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1812.08285"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1004.5242"},{"title":"Extremal black holes in D=5: SUSY vs. Gauss-Bonnet corrections","url":"https://arxiv.org/pdf/0706.1167"}]

I didn't find a 2026 arXiv paper matching this query. The results are older background papers that cover the same setup.

- **Coset structure:** The D=5 minimal ungauged supergravity has a non-linear sigma model whose target is the coset G2(2)/SO(4) which has such a non-linear sigma model description with a target coset G2,2/SO(4). The near-horizon equations reduce to harmonic maps into that coset (singular maps taking [−1, 1] → G2(2)/SO(4)).
- **Five-parameter solutions:** Alaee, Khuri, and Kunduri's 2018 paper proves existence of all possible bi-axisymmetric near-horizon geometries of 5-dimensional minimal supergravity, with cross-sectional horizon topology S3, S1 × S2, or a lens space. An earlier paper by Kunduri and Lucietti constructs a five parameter near-horizon geometry solution to this theory with S1×S2 horizon topology.
- **Supersymmetric classification:** Kayani's 2018 paper notes that it remains to be determined if all supersymmetric near-horizon geometries fall into this class.
- **Entropy:** The entropy-function approach says the entropy is obtained by extremizing an entropy function which depends only on the near-horizon parameters and conserved charges.
- **Related G2(2) work:** Kim, Hornlund, Palmkvist, and Virmani study nilpotent K̃-orbits of G2(2) and briefly discuss their relation to black rings.

For the 2026 paper itself, a search on arXiv directly for the title or author names would be the next step.


````

### TOOL CALL Bash  2026-12-25T02:27:31

````
command:
cd /WORK; sed -n 640,760p /PAPERS/1104.2260.txt | grep -v '^$' | grep -v '^(' | cut -c1-900 | head -60
````

### TOOL RESULT  2026-12-25T02:27:31

````
$\displaystyle\left(\begin{array}[]{cc}b_{i}b^{j}-\frac{\mu}{\sqrt{\gamma}}\epsilon_{i}^{\phantom{j}j}+\frac{1}{\sqrt{\gamma}}\tilde{Y}_{i}b_{k}\epsilon^{kj}&\beta_{i}\\
-\frac{b_{k}\epsilon^{kj}}{\sqrt{\gamma}}&\frac{\mu^{2}}{\gamma}-\frac{\epsilon^{lm}b_{l}\tilde{Y}_{m}}{\sqrt{\gamma}}\end{array}\right)$
$\displaystyle C$
$\displaystyle=$
$\displaystyle\left(\begin{array}[]{cc}(1+b_{k}b^{k})\gamma^{ij}-b^{i}b^{j}&\tilde{Y}^{i}+(\frac{\mu^{2}}{\sqrt{\gamma}}-b_{l}\tilde{Y}_{m}\epsilon^{lm})\epsilon^{ik}b_{k}-\mu b^{i}\\
\tilde{Y}^{j}+(\frac{\mu^{2}}{\sqrt{\gamma}}-b_{l}\tilde{Y}_{m}\epsilon^{lm})\epsilon^{jk}b_{k}-\mu b^{j}&c\end{array}\right)$
where we raise and lower all indices with the metric $\gamma_{ij}$ and have defined
$\displaystyle\tilde{Y}_{i}$
$\displaystyle=$
$\displaystyle Y_{i}-\mu b_{i}$
$\displaystyle\beta_{i}$
$\displaystyle=$
$\displaystyle-\left(1-\frac{\mu^{2}}{\gamma}\right)\sqrt{\gamma}\epsilon_{i}^{\phantom{i}k}b_{k}-(2+b_{k}b^{k})\mu b_{i}+\gamma^{kl}b_{k}\tilde{Y}_{l}b_{i}+\left(-\frac{\mu^{2}}{\gamma}+\frac{\epsilon^{kl}b_{k}\tilde{Y}_{l}}{\sqrt{\gamma}}\right)\tilde{Y}_{i}-\frac{\mu}{\sqrt{\gamma}}\epsilon_{ik}\tilde{Y}^{k}$
$\displaystyle c$
$\displaystyle=$
$\displaystyle\tilde{Y}^{k}\tilde{Y}_{k}-2\mu b^{k}\tilde{Y}_{k}+\gamma[1+b_{k}b^{k}+(2+b_{k}b^{k})\gamma^{-1}\mu^{2}+\gamma^{-2}(\mu^{2}-b_{l}\tilde{Y}_{m}\sqrt{\gamma}\epsilon^{lm})^{2}]\;.$
Now let us introduce some notation regarding the matrix indices of $M$. We will refer to a general component by $M_{IJ}$ where $I,J=1,2,\dots,7$. An index $I=(i,3,j+3,6,7)$ where as always $i,j=1,2$, so for example
$\displaystyle M_{ij}=A_{ij}\qquad M_{i3}=A_{i3}\qquad M_{33}=A_{33}$
$\displaystyle M_{i\,j+3}=B_{i}^{\phantom{j}j}\qquad M_{i6}=\beta_{i}$
$\displaystyle M_{i+3\,j+3}=C^{ij}\qquad M_{66}=c$
$\displaystyle M_{i7}=\sqrt{2}U_{i}\qquad M_{i+3,7}=\sqrt{2}V^{i}\qquad M_{77}=S\;.$
It is useful to show how the vacuum case is embedded in this formalism. If one sets $b_{i}=\mu=0$ we see that $A=\chi$, $S=1$, $U=V=0$, $B=0$ and $C=\chi^{-1}$, where $\chi$ is the vacuum $SL(3,R)$ matrix ( 23 ),
and thus
$M=\left(\begin{array}[]{ccc}\chi&0&0\\
0&\chi^{-1}&0\\
0&0&1\end{array}\right)$
Note that using $A^{-1}dA=-AdA^{-1}$ it is easy to see that Tr$(M^{-1}dM)^{2}=$2Tr$(A^{-1}dA)^{2}$ and thus the above reduces correctly to the vacuum equations $R^{(3)}_{\mu\nu}=\frac{1}{4}$Tr$(\chi^{-1}\partial_{\mu}\chi)(\chi^{-1}\partial_{\nu}\chi)$.
Finally, we can now identify the 3d data associated with near-horizon solutions of minimal five-dimensional supergravity with two commuting spacelike Killing fields as discussed in Section 2 . It is convenient to rescale as
$e^{I}=\frac{\sqrt{3}e}{2},\qquad\Delta^{I}=\frac{\sqrt{3}\Delta}{2},$
in which case
$\displaystyle\mu^{\prime}$
$\displaystyle=$
$\displaystyle L\Delta-(b_{1}b_{2}^{\prime}-b_{2}b_{1}^{\prime})\;,$
$\displaystyle Y_{i}^{\prime}$
$\displaystyle=$
$\displaystyle\frac{\gamma_{ij}k^{j}}{\Gamma}+b_{i}\left[3\mu^{\prime}+(b_{1}b_{2}^{\prime}-b_{2}b_{1}^{\prime})\right]\;.$
Note that given the scalars $(\gamma_{ij},Y_{i},b_{i},\mu)$ we may invert the above relations to determine the near-horizon data $(k^{i},\Delta)$:
$\displaystyle k^{i}=\Gamma\gamma^{ij}\left[Y_{j}^{\prime}-b_{j}\left(3\mu^{\prime}+(b_{1}b_{2}^{\prime}-b_{2}b_{1}^{\prime})\right)\right]$
$\displaystyle L\Delta=\mu^{\prime}+(b_{1}b_{2}^{\prime}-b_{2}b_{1}^{\prime})\;.$
We now proceed to finding the general functional form of all near-horizon geometry solutions of minimal five-dimensional supergravity by equating our general solution ( 55 ) (with $m=2$ and $n=7$) and the explicit representation of $M$ of ( 73 ). Since $M$ is symmetric and unimodular it has 27 independent components and therefore this is the maximum number of equations for the 8 potentials. Therefore this algebraic system is highly overdetermined, which leads to additional constraints on the $S_{IJ}$.
The 33 component of this equation determines $\gamma(x)$ and hence from ( 40 ) 
[... 1068 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:27:32

````
command:
cd /WORK; sed -n 125,200p /PAPERS/1712.01764.txt | grep -v '^$' | cut -c1-900 | head -50; grep -n -i "discuss\|conclu" /PAPERS/1104.2260.txt | head; sed -n 935,985p /PAPERS/1104.2260.txt | grep -v '^$'| cut -c1-900
````

### TOOL RESULT  2026-12-25T02:27:32

````
(2.8)
$\mathcal{J}_{i}=\frac{1}{16\pi}\int_{\mathcal{B}}\star d[\mathbf{g}(\eta_{(i)},\cdot)]+\mathcal{A}(\eta_{(i)})\left(\star F+\frac{2}{3\sqrt{3}}\mathcal{A}\wedge F\right).$
The first term of the integrand comes from the standard Komar integral, and the remaining
terms are then appended in order to obtain a closed 3-form yielding a conserved quantity.
This is the spacetime version of the definition in terms of initial data used for the proof of the mass-angular momentum-charge inequality [ 2 ] . Moreover, when $F=0$ this reduces to the definition of angular momenta used in the proof of the vacuum inequality ( 1.2 ). Note that there is an $SL(2,\mathbb{Z})$ freedom in choosing a basis for the $U(1)^{2}$ generators $\eta_{(i)}$, and hence to define the two angular momenta.
###### Theorem 2.1 .
Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. If $\mathcal{B}$ is a bi-axisymmetric stable MOTS diffeomorphic to $S^{3}$ then
(2.9)
$A\geq 8\pi\sqrt{\left|\mathcal{J}_{1}\mathcal{J}_{2}+\frac{4Q^{3}}{3\pi\sqrt{3}}\right|},$
and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme charged Myers-Perry black hole.
It is important to note that the rigidity statement does not imply that the harmonic map data arising from $(\mathcal{B},\gamma,F)$ agree with that of the specified near-horizon geometry. Rather, by stating that the given data ‘arise’ from the near-horizon geometry of an extreme charged Myers-Perry black hole, we mean that the given data are related to this near-horizon geometry through an isometry in the target symmetric space $G_{2(2)}/SO(4)$.
The same interpretation applies to the remaining theorems of this section.
We remark that in the pure vacuum case $Q=0$ and the above inequality reduces to ( 1.2 ), whereas if either of the independent angular momenta $\mathcal{J}_{i}$ vanish then
(2.10)
$A\geq 16\sqrt{\frac{\pi|Q|^{3}}{3\sqrt{3}}},$
which is saturated if and only if the MOTS arises from the near-horizon geometry of the extreme Reissner-Nordström black hole.
###### Theorem 2.2 .
Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. Let $\mathcal{B}$ be a bi-axisymmetric stable MOTS diffeomorphic to $S^{1}\times S^{2}$ with $\mathcal{J}_{1}$, $\mathcal{J}_{2}$ representing the angular momentum associated with $S^{1}$, $S^{2}$ respectively.
(a)
If $Q=0$ and $\mathcal{J}_{2}=0$ then
(2.11)
$A\geq 4\pi\sqrt{\frac{\pi|\mathcal{J}_{1}\mathcal{D}^{3}|}{3\sqrt{3}}},$
and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme singly-spinning dipole black ring.
(b)
If $Q=0$ and $\mathcal{J}_{2}^{2}\geq\frac{\pi}{12\sqrt{3}}\mathcal{J}_{1}\mathcal{D}^{3}$ then
(2.12)
$A\geq 8\pi\sqrt{\mathcal{J}^{2}_{2}-\frac{\pi}{12\sqrt{3}}\mathcal{J}_{1}\mathcal{D}^{3}},$
and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme magnetic boosted Kerr string.
###### Theorem 2.3 .
Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. If $\mathcal{B}$ is a bi-axisymmetric stable MOTS diffeomorphic to the lens space $L(p,1)$, with $\mathcal{J}_{1}=-\mathcal{J}_{2}=\mathcal{J}$ and $4Q^{3}\geq 3p\sqrt{3}\pi\mathcal{J}^{2}$ then
(2.13)
$A\geq 8\pi\sqrt{\frac{4pQ^{3}}{3\sqrt{3}\pi}-p^{2}\mathcal{J}^{2}},$
and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme supersymmetric black lens solution [ 32 , 39 ] .
These three theorems yield area-angular momentum-charge inequalities for each of the
possible topologies associated with bi-axisymmetric stable MOTS. It should be noted that several of the results require certain restrictions on the parameters found within the inequalities. These
restrictions arise from the particular nature of the known near-horizon geometries on whi
[... 17677 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:30:53

````
command:
cd /WORK; cat >> notes.md <<'E'
- 03:15 UTC. b^i=2 dln|B|/dzeta^i(1), a=2 dln|B|/dchi(1) (proved via Noether charge tr(H Y)=4 dlnB(Y)). 
- 1104.2260 l.937: classification S1xS2 "did not quite achieve an explicit classification", eq (127) speculation Q=0. We settle both.
- Class. thm: S3/lens smooth <-> {F!=0} x (psi2(1), lam22(1)); ring <-> {F!=0} x lam22(1). sigma=diag(t,k), l=k/t, tk=1/16.
- Writing out/verify.py (claims 1..6), then proof.md.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the balancing conditions of biaxial near-horizon geometries (5D minimal supergravity).
Run: python3 -I verify.py      (needs sympy and mpmath, one core, well under 10 minutes)

Rational variables used throughout:  psi^i = -sqrt3 nu_i,  chi = sqrt3 mu,  zeta^i = zeta_i.
Charges: Q = (sqrt3 pi/4) X,  J_i = (pi/4) j_i,  D = sqrt3 d,  F = (pi^2/16) B.
Part A: exact algebra of the proof.  Part B: exact solutions with rational data.
Part C: the full 5D field equations by exact Taylor jets (shares no code with parts A and B).
"""
import itertools, random, sys, time
from fractions import Fraction as Q
import sympy as sp
import mpmath as mp

R = sp.Rational
RESULT = {n: [] for n in range(1, 7)}
T0 = time.time()

def check(claim, name, ok):
    ok = bool(ok)
    RESULT[claim].append(ok)
    print(f"  [{'ok' if ok else 'FAILED'}] ({claim}) {name}", flush=True)

# ---------------------------------------------------------------- Part A: algebra
def mat(d):
    m = sp.zeros(7, 7)
    for (i, j), v in d.items():
        m[i-1, j-1] = v
    return m

T1 = mat({(1,7):2, (5,3):-1, (6,2):1, (7,4):1})
T2 = mat({(2,7):2, (4,3):1, (6,1):-1, (7,5):1})
XX = mat({(1,5):-1, (2,4):1, (6,7):-2, (7,3):-1})
Z1 = mat({(1,3):-1, (6,4):1})
Z2 = mat({(2,3):-1, (6,5):1})
eta = mat({(1,4):-1, (4,1):-1, (2,5):-1, (5,2):-1, (3,6):-1, (6,3):-1, (7,7):2})
etai = eta.inv()
D0 = sp.diag(1, 1, 1, 1, 1, 1, R(1, 2))
PHI = {}
for t in ((1,2,3), (1,4,7), (2,5,7), (3,6,7), (4,5,6)):
    for p in itertools.permutations(range(3)):
        PHI[tuple(t[k]-1 for k in p)] = int(sp.LeviCivita(*p))

def zero(A): return all(sp.expand(t) == 0 for t in A)
def comm(A, B): return A*B - B*A
def gl2(a11, a12, a21, a22):
    A = sp.Matrix([[a11, a12], [a21, a22]]); m = sp.zeros(7, 7); tr = a11 + a22
    for i in (0, 1):
        for j in (0, 1):
            m[i, j] = A[i, j]; m[3+i, 3+j] = -A[j, i]
    m[2, 2] = -tr; m[5, 5] = tr
    return m
LOW = [T1, T2, XX, Z1, Z2]
OPP = [D0*g.T*D0.inv() for g in LOW]
GL = [gl2(1,0,0,0), gl2(0,1,0,0), gl2(0,0,1,0), gl2(0,0,0,1)]
G2 = LOW + OPP + GL

def expn(A):
    S = sp.eye(7); P = sp.eye(7)
    for k in range(1, 7):
        P = (P*A/k).applyfunc(sp.expand); S += P
    return S.applyfunc(sp.expand)
def N(n1, n2, m, z1, z2):
    return (expn(z1*Z1 + z2*Z2)*expn(m*XX)*expn(n1*T1 + n2*T2)).applyfunc(sp.expand)
def W(p, a):
    n = N(*p); return sp.Matrix.hstack(n[:, 2], n[:, 3]*a[0] + n[:, 4]*a[1])
def Bpair(pp, ap, pm, am): return sp.expand((W(pp, ap).T*eta*W(pm, am)).det())
def cross(x, y):
    v = sp.zeros(7, 1)
    for (i, j, k), s in PHI.items(): v[k] += s*x[i]*y[j]
    return etai*v
def lie_phi_zero(g):
    # (g.phi)(e_i,e_j,e_k) = 0 for all i<j<k
    for i, j, k in itertools.combinations(range(7), 3):
        s = 0
        for l in range(7):
            s += g[l, i]*PHI.get((l, j, k), 0) + g[l, j]*PHI.get((i, l, k), 0) + g[l, k]*PHI.get((i, j, l), 0)
        if s != 0: return False
    return True

def part_A():
    print("Part A: exact algebra")
    flat = lambda g: list(g)
    basis = sp.Matrix([flat(g) for g in G2])
    closed = basis.rank() == 14
    aug = [flat(comm(a, b)) for a, b in itertools.combinations(G2, 2)]
    closed &= sp.Matrix([flat(g) for g in G2] + aug).rank() == 14
    check(3, "14 generators span a Lie algebra of dimension 14 that preserves eta and phi",
          closed and all((g.T*eta + eta*g).is_zero_matrix and lie_phi_zero(g) for g in G2))
    # stabiliser of D0 has dimension 6
    cs = sp.symbols('c0:14'); Y = sum((c*g for c, g in zip(cs, G2)), sp.zeros(7, 7))
    eqs = list((Y*D0 + D0*Y.T).applyfunc(sp.expand))
    rk = sp.Matrix([[sp.diff(e, c) for c in cs] for e in eqs if e != 0]).rank()
    check(3, "orbit of D0 has dimension 8 (stabiliser 6)", rk == 8)
    # -D0 eta preserves phi, so A(s) = -M(s) eta is an automorphism
    C = -D0*eta; ok = True
    for i, j, k in itertools.combinations(range(7), 3):
        s = sum(v*C[a, i]*C[b, j]*C[c, k] for (a, b, c), v in PHI.items()); ok &= (s == PHI.get((i, j, k), 0))
    check(3, "-D0 eta preserves phi and D0 eta D0 = eta^-1", ok and (D0*eta*D0 - etai).is_zero_matrix)
    # Maurer-Cartan form and target metric
    P = sp.symbols('n1 n2 m z1 z2'); dP = sp.symbols('dn1 dn2 dm dz1 dz2')
    n = N(*P)
    ninv = (expn(-P[0]*T1 - P[1]*T2)*expn(-P[2]*XX)*expn(-P[3]*Z1 - P[4]*Z2)).applyfunc(sp.expand)
    om = (ninv*sum((n.diff(P[i])*dP[i] for i in range(5)), sp.zeros(7, 7))).applyfunc(sp.expand)
    w = P[0]*dP[1] - P[1]*dP[0]; U = dP[2] + w; Th = [dP[3+i] - P[i]*(3*dP[2] + w) for i in (0, 1)]
    check(1, "N^-1 dN = dnu.T + Upsilon' X + Theta.Z", zero(om - dP[0]*T1 - dP[1]*T2 - U*XX - Th[0]*Z1 - Th[1]*Z2))
    l11, l12, l22, k11, k12, k22, u, t1, t2 = sp.symbols('l11 l12 l22 k11 k12 k22 u t1 t2')
    lam = sp.Matrix([[l11, l12], [l12, l22]]); dl = sp.Matrix([[k11, k12], [k12, k22]]); tau = lam.det(); li = lam.inv()
    dtau = l11*k22 + l22*k11 - 2*l12*k12
    DD = sp.diag(lam, 1/tau, li, tau, R(1, 2)); dD = sp.diag(dl, -dtau/tau**2, -li*dl*li, dtau, 0)
    o = dP[0]*T1 + dP[1]*T2 + u*XX + t1*Z1 + t2*Z2; Di = sp.diag(li, tau, lam, 1/tau, 2)
    E = (Di*dD + Di*o*DD + o.T).applyfunc(sp.together)
    lhs = sum(E[i, j]*E[j, i] for i in range(7) for j in range(7))
    dn = sp.Matrix(dP[:2]); th = sp.Matrix([t1, t2]); q = li*dl
    G = (dtau/tau)**2/8 + (q*q).trace()/8 + (th.T*li*th)[0]/(4*tau) + 3*u**2/(4*tau) + 3*(dn.T*li*dn)[0]/4
    check(1, "tr (M^-1 dM)^2 = 16 G with G the target metric (3.28)", sp.cancel(sp.together(lhs - 16*G)) == 0)
    # trace identity on the Lie algebra
    ring, *g = sp.ring('g0:14', sp.QQ)
    A = [[ring(0)]*7 for _ in range(7)]
    for c, Yk in zip(g, G2):
        for i in range(7):
            for j in range(7):
                if Yk[i, j] != 0: A[i][j] = A[i][j] + c*sp.QQ(int(Yk[i, j].p), int(Yk[i, j].q))
    A2 = [[sum((A[i][k]*A[k][j] for k in range(7)), ring(0)) for j in range(7)] for i in range(7)]
    t2_ = sum((A2[i][i] for i in range(7)), ring(0)); t4 = sum((A2[i][j]*A2[j][i] for i in range(7) for j in range(7)), ring(0))
    check(1, "4 tr Y^4 = (tr Y^2)^2 on the whole Lie algebra", 4*t4 - t2_**2 == 0 and t2_ != 0)
    # graded lemma for the pair (span(e3,e4), span(e6,e1))
    e = [sp.Matrix([int(i == j) for i in range(7)]) for j in range(7)]
    H = gl2(-1, 0, 0, 0); q1, q2 = -e[5], -e[0]     # eta-dual to p1=e3, p2=e4
    ok = (e[2].T*eta*q1)[0] == 1 and (e[3].T*eta*q2)[0] == 1 and H == sp.diag(-1, 0, 1, 1, 0, -1, 0)
    gr = {}
    for d in range(-2, 3):
        sol = sp.Matrix([[sp.diff(x_, c) for c in cs] for x_ in (comm(H, Y) - d*Y).applyfunc(sp.expand) if x_ != 0]).nullspace()
        gr[d] = [sum((v[i]*G2[i] for i in range(14)), sp.zeros(7, 7)) for v in sol]
    ok &= [len(gr[d]) for d in range(-2, 3)] == [1, 4, 4, 4, 1]
    img = sp.Matrix([list(y*q1) + list(y*q2) for y in gr[1]])
    V0 = [e[1], e[4], e[6]]; rows = []
    for v in V0: rows.append(list(cross(v, q2)))      # v1 = v
    for v in V0: rows.append(list(cross(q1, v)))      # v2 = v
    con = sp.Matrix(rows).T; sols = con.nullspace()
    pairs = sp.Matrix([list(sum((s[i]*V0[i] for i in range(3)), sp.zeros(7, 1))) + list(sum((s[3+i]*V0[i] for i in range(3)), sp.zeros(7, 1))) for s in sols])
    ok &= img.rank() == 4 and pairs.rank() == 4 and sp.Matrix.vstack(img, pairs).rank() == 4
    Y2 = gr[2][0]; ok &= (Y2*q1).T*e[2] == sp.zeros(1, 1) and not (Y2*q1).is_zero_matrix and (Y2*q1)[3] == -(Y2*q2)[2]
    check(3, "graded lemma: null planes opposite to a given one are moved to standard form", ok)
    ok = sp.Matrix([[(y*e[2])[2], (y*e[2])[3], (y*e[3])[2], (y*e[3])[3]] for y in gr[0]]).rank() == 4
    check(3, "the grade zero part acts on span(e3,e4) as the full gl(2)", ok)
    check(3, "e3 x e4 = 0", cross(e[2], e[3]).is_zero_matrix)
    # B polynomials
    X, j1, j2, d1, d2, d, p, q_, r, s_ = sp.symbols('X j1 j2 d1 d2 d p q r s')
    S3 = Bpair((0, r, X, j1, j2), (1, 0), (s_, 0, 0, 0, 0), (0, 1))
    LE = Bpair((0, r, X, j1, j2), (1, 0), (p*s_, -q_*s_, 0, 0, 0), (q_, p))
    RI = Bpair((d, 0, X, j1, j2), (1, 0), (0, s_, 0, 0, 0), (1, 0))
    RM = Bpair((0, r, X, j1, j2), (1, 0), (-d, 0, 0, 0, 0), (1, 0))
    check(1, "S^3:  B = j1 j2 + X^3, free of the pole moduli", sp.expand(S3 - j1*j2 - X**3) == 0)
    check(1, "lens: B = j1 (q j1 + p j2) + p X^3, free of the pole moduli", sp.expand(LE - j1*(q_*j1 + p*j2) - p*X**3) == 0)
    check(1, "ring: B = j1^2 - 3 d X j1 + 3 d^2 X^2 - d^3 j2, free of the pole modulus", sp.expand(RI - j1**2 + 3*d*X*j1 - 3*d**2*X**2 + d**3*j2) == 0)
    check(1, "ring, mirror gauge: sign of the term d X j1 flips", sp.expand(RM - j1**2 - 3*d*X*j1 - 3*d**2*X**2 + d**3*j2) == 0)
    # conversion to Q, J, D
    q0, J1, J2, Dd = sp.symbols('Q J1 J2 D'); conv = {X: 4*q0/(sp.sqrt(3)*sp.pi), j1: 4*J1/sp.pi, j2: 4*J2/sp.pi, d: Dd/sp.sqrt(3)}
    f = lambda e_: sp.expand(sp.pi**2/16*e_.subs(conv, simultaneous=True))
    check(1, "conversion to F(Q,J1,J2,D)", sp.simplify(f(LE) - J1*(q_*J1 + p*J2) - 4*p*q0**3/(3*sp.sqrt(3)*sp.pi)) == 0 and
          sp.simplify(f(RI) - J1**2 + Dd*q0*J1 - Dd**2*q0**2/3 + sp.pi*Dd**3*J2/(12*sp.sqrt(3))) == 0)
    # general gauge
    a = sp.symbols('a1 a2'); b = sp.symbols('b1 b2'); det = a[0]*b[1] - a[1]*b[0]
    al = a[0]*d1 + a[1]*d2; be = b[0]*d1 + b[1]*d2; ja = a[0]*j1 + a[1]*j2; jb = b[0]*j1 + b[1]*j2
    master = det*X**3 + 3*al*be*X**2 + ja*jb - (3*det*X + 8*al*be)*(d1*j2 - d2*j1)
    BC = Bpair((d1, d2, X, j1, j2), a, (-d1, -d2, 0, 0, 0), b)
    check(5, "centred gauge: master formula for all rod vectors at once", sp.expand(BC - master) == 0)
    u1, u2 = a[0]*sp.Symbol('y1') + a[1]*sp.Symbol('y2'), b[0]*sp.Symbol('y1') + b[1]*sp.Symbol('y2'); y1, y2 = sp.symbols('y1 y2')
    FS = (a[0]*J1 + a[1]*J2)*(b[0]*J1 + b[1]*J2) + 4*det*q0**3/(3*sp.sqrt(3)*sp.pi) + u1*u2*q0**2/3 + (det*q0 + 2*sp.pi*u1*u2/(3*sp.sqrt(3)))*(y1*J2 - y2*J1)
    FM = sp.pi**2/16*master.subs({**conv, d1: -y1/sp.sqrt(3), d2: -y2/sp.sqrt(3)}, simultaneous=True)
    check(5, "master formula in the variables Q, J, psi", sp.simplify(sp.expand(FS - FM)) == 0)
    c1, c2 = sp.symbols('c1 c2'); n1, n2, m, z1, z2 = P; ww = c1*n2 - c2*n1
    sh = (n1 + c1, n2 + c2, m - ww, z1 + 3*c1*m - (n1 + 2*c1)*ww, z2 + 3*c2*m - (n2 + 2*c2)*ww)
    check(5, "constant shift of the potentials is left multiplication by N(c,0,0)", zero(N(c1, c2, 0, 0, 0)*n - N(*sh)))
    M2 = sp.symbols('m1 m2 mm w1 w2'); wm = c1*M2[1] - c2*M2[0]
    shm = (M2[0] + c1, M2[1] + c2, M2[2] - wm, M2[3] + 3*c1*M2[2] - (M2[0] + 2*c1)*wm, M2[4] + 3*c2*M2[2] - (M2[1] + 2*c2)*wm)
    G0 = W(P, a).T*eta*W(M2, b); G1 = W(sh, a).T*eta*W(shm, b)
    check(5, "B is invariant under constant shifts", zero(G0 - G1))
    # closed form of b^i, a
    ni = (ninv*XX*n).applyfunc(sp.expand); ok = zero(ni - XX + 3*n1*Z1 + 3*n2*Z2) and all(zero(ninv*z*n - z) for z in (Z1, Z2))
    ok &= zero(n.diff(m) - XX*n) and zero(n.diff(z1) - Z1*n) and zero(n.diff(z2) - Z2*n)
    Zs = (Z1, Z2)
    ok &= all(sp.cancel((DD*Zs[j].T*Di*Zs[i]).trace() - 2*li[i, j]/tau) == 0 for i in (0, 1) for j in (0, 1))
    ok &= sp.cancel((DD*XX.T*Di*XX).trace() - 6/tau) == 0
    ok &= all(sp.cancel((DD*g.T*Di*z).trace()) == 0 for g, z in [(T1, Z1), (T1, Z2), (T2, Z1), (T2, Z2), (XX, Z1), (XX, Z2), (T1, XX), (T2, XX), (Z1, XX), (Z2, XX)])
    check(4, "trace identities behind b^i = 2 dlog|F|/dzeta^i(1), a = 2 dlog|F|/dchi(1)", ok)

# ---------------------------------------------------------------- Part B: exact solutions
x = sp.symbols('x')
def cc(f): return sp.cancel(sp.together(f))

def geodesic(pp, ap, pm, am, sig):
    """S+, S0, S- of M = (1+x)/(1-x) S+ + S0 + (1-x)/(1+x) S-  from the end data and a positive matrix sig"""
    Wp = W(pp, ap); Wt = W(pm, am); G = Wp.T*eta*Wt; B = G.det()
    if B == 0: return None
    Wm = Wt*G.inv(); si = sig.inv()
    z = [[cross(Wp[:, i], Wm[:, j]) for j in (0, 1)] for i in (0, 1)]
    S0 = sp.zeros(7, 7)
    for i, j, k, l in itertools.product((0, 1), repeat=4): S0 += si[k, i]*sig[l, j]*z[l][k]*z[j][i].T
    return B, Wp*sig*Wp.T, S0, Wm*si*Wm.T

def fields(S):
    B, Sp, S0, Sm = S
    M = (Sp*(1 + x)**2 + S0*(1 - x**2) + Sm*(1 - x)**2).applyfunc(sp.expand)
    tau = cc((1 - x**2)/M[2, 2]); v = [cc(M[i, 2]/M[2, 2]) for i in range(7)]
    n1, n2, m = -v[4], v[3], -v[6]; z1 = cc(m*n1 - v[0]); z2 = cc(m*n2 - v[1]); n = (n2, -n1)
    Li = [[cc(M[3+i, 3+j]/(1 - x**2) - n[i]*n[j]/tau) for j in (0, 1)] for i in (0, 1)]
    lam = sp.Matrix([[cc(tau*Li[1][1]), cc(-tau*Li[0][1])], [cc(-tau*Li[0][1]), cc(tau*Li[0][0])]])
    return lam, tau, (n1, n2), m, (z1, z2)

def nh_data(lam, tau, nu, m, z):
    D = lambda f: sp.diff(f, x); w = nu[0]*D(nu[1]) - nu[1]*D(nu[0])
    U = cc(D(m) + w); Th = [cc(D(z[i]) - nu[i]*(3*D(m) + w)) for i in (0, 1)]; Xi = cc((1 - x**2)/tau)
    b = [cc(Xi*(lam[1-i, 1-i]*Th[i] - lam[0, 1]*Th[1-i])/tau) for i in (0, 1)]
    return Xi, b, cc(Xi*U - nu[0]*b[0] - nu[1]*b[1])

def cone(lam, tau, a, end):
    q = sum(lam[i, j]*a[i]*a[j] for i in (0, 1) for j in (0, 1))
    return cc((1 - x**2)**2/(tau*q)).subs(x, end)

def canonical(kind, X, j1, j2, d=0, p=1, q=0, k=0):
    """end data in the canonical gauge. k is nu_2(1) (S^3, lens)"""
    if kind == 'ring': return (d, 0, X, j1, j2), (1, 0), (0, 0, 0, 0, 0), (1, 0)
    return (0, k, X, j1, j2), (1, 0), (0, 0, 0, 0, 0), (q, p)
def Bcan(kind, X, j1, j2, d=0, p=1, q=0, k=0):
    return j1**2 - 3*d*X*j1 + 3*d**2*X**2 - d**3*j2 if kind == 'ring' else j1*(q*j1 + p*j2) + p*X**3

def posdef(A):
    A = [[A[i, j] for j in range(A.shape[0])] for i in range(A.shape[0])]; n = len(A)
    for i in range(n):
        if A[i][i] <= 0: return False
        for k in range(i+1, n):
            f = A[k][i]/A[i][i]; A[k] = [u - f*v for u, v in zip(A[k], A[i])]
    return True

def frac(e): e = R(e); return Q(int(e.p), int(e.q))

def part_B():
    print("Part B: exact rational solutions")
    rnd = random.Random(4324); rr = lambda: R(rnd.randint(-4, 4), rnd.randint(1, 3))
    rods = [('S^3', (1, 0), (0, 1)), ('L(2,1)', (1, 0), (1, 2)), ('L(5,2)', (1, 0), (2, 5)), ('L(7,-3)', (1, 0), (-3, 7)),
            ('ring', (1, 0), (1, 0)), ('S^3, other basis', (2, 1), (1, 1)), ('ring, other basis', (3, 2), (3, 2))]
    store = []
    for name, ap, am in rods:
        for rep in range(2):
            while True:
                pp = [rr() for _ in range(5)]; pm = [rr() for _ in range(5)]
                sig = sp.Matrix([[R(rnd.randint(1, 5), 3), R(rnd.randint(-2, 2), 4)], [0, R(rnd.randint(1, 5), 2)]]); sig[1, 0] = sig[0, 1]
                S = geodesic(pp, ap, pm, am, sig) if sig.det() > 0 else None
                if S is not None: break
            B, Sp, S0, Sm = S; ok = True
            for t in (1, R(3, 2)):
                M = t*Sp + S0 + Sm/t; A = -M*eta
                ok &= (M*eta*M - etai).is_zero_matrix and (M - M.T).is_zero_matrix and posdef(M)
                for i, j in itertools.combinations(range(7), 2):
                    ei = sp.eye(7); ok &= (A*cross(ei[:, i], ei[:, j]) - cross(A[:, i], A[:, j])).is_zero_matrix
            F = fields(S); lam, tau, nu, m, z = F
            ok &= cc(lam.det() - tau) == 0 and all(posdef(lam.subs(x, R(k, 4))) for k in (-3, 0, 3))
            av = sp.Matrix(ap); bv = sp.Matrix(am)
            ok &= (lam.subs(x, 1)*av).is_zero_matrix and (lam.subs(x, -1)*bv).is_zero_matrix and lam.subs(x, 1).trace() > 0 and lam.subs(x, -1).trace() > 0
            # prescribed ideal points are reached: actual end potentials span the same planes
            endp = [nu[0], nu[1], m, z[0], z[1]]
            for end, a, pt in ((1, ap, pp), (-1, am, pm)):
                Wa = W([t.subs(x, end) for t in endp], a); ok &= sp.Matrix.hstack(Wa, W(pt, a)).rank() == 2
            check(3, f"{name}: explicit solution is positive, lies in the orbit and has the prescribed poles (B={B})", ok)
            Lp, Lm = cone(lam, tau, ap, 1), cone(lam, tau, am, -1)
            Bend = (W([t.subs(x, 1) for t in endp], ap).T*eta*W([t.subs(x, -1) for t in endp], am)).det()
            check(1, f"{name}: L+ = 16 det sigma, L- = 16/(B^2 det sigma), L+ L- = 256/B^2", Lp == 16*sig.det() and Lp*Lm == 256/B**2 and Bend == B)
            store.append((name, ap, am, pp, pm, B, F))
    # F = 0
    ok = True
    for args in [('S', 0, 0, 3), ('S', -1, 1, 1), ('ring', 0, 0, 5, 0), ('ring', 1, 1, 1, 1)]:
        pp, ap, pm, am = canonical(*args)
        ok &= Bcan(*args) == 0 and geodesic(pp, ap, pm, am, sp.eye(2)) is None
    check(3, "F = 0 examples (vacuum S^3 with J1=0, charged S^3, rings): planes are not opposite", ok)
    # perturbation control: the construction needs matching sigma in S-
    S = geodesic(*canonical('S', 1, 2, 3), sp.eye(2)); M = S[1] + S[2] + 2*S[3]
    check(3, "negative control: a wrong S- leaves the orbit", not (M*eta*M - etai).is_zero_matrix)

    print("  balanced examples")
    ex = [('S', dict(X=0, j1=4, j2=4)), ('S', dict(X=2, j1=2, j2=4, k=R(1, 2))), ('S', dict(X=-2, j1=2, j2=-4, k=-1)), ('S', dict(X=1, j1=3, j2=5, k=1)),
          ('L', dict(X=1, j1=1, j2=6, p=2, q=1, k=R(1, 3)) ), ('L', dict(X=1, j1=1, j2=R(9, 5), p=5, q=2)), ('L', dict(X=-1, j1=2, j2=R(-3, 14), p=7, q=-3)),
          ('ring', dict(X=0, j1=4, j2=7, d=0)), ('ring', dict(X=1, j1=2, j2=-15, d=1)), ('ring', dict(X=1, j1=2, j2=17, d=1)), ('ring', dict(X=R(1, 2), j1=1, j2=0, d=2))]
    n_bal = 0
    for kind, a in ex:
        B = Bcan(kind, **a); pp, ap, pm, am = canonical(kind, **a); balanced = abs(B) == 16
        for l in (1, R(9, 4)):                       # l = lambda_22(1), sigma = diag(t, l t), det sigma = 1/16
            t = 1/(4*sp.sqrt(l)); S = geodesic(pp, ap, pm, am, sp.diag(t, l*t)); lam, tau, nu, m, z = F = fields(S)
            Lp, Lm = cone(lam, tau, ap, 1), cone(lam, tau, am, -1)
            if balanced:
                n_bal += 1
                dX = (m.subs(x, 1) - m.subs(x, -1)); dj = [f.subs(x, 1) - f.subs(x, -1) for f in z]
                ok = Lp == 1 and Lm == 1 and dX == a['X'] and dj == [a['j1'], a['j2']]
                dot = lambda v, e_: sum(v[i]*nu[i].subs(x, e_) for i in (0, 1))
                if kind == 'ring': ok &= nu[0].subs(x, -1) == 0 and nu[1].subs(x, 1) == 0 and nu[0].subs(x, 1) == a['d']
                else: ok &= dot(ap, 1) == 0 and dot(am, -1) == 0
                check(2, f"{kind} {a}, lambda_22(1)={l}: |B|=16 and both limits are exactly 1 with the stated charges", ok)
                ok6 = lam[1, 1].subs(x, 1) == l and (kind == 'ring' or nu[1].subs(x, 1) == a.get('k', 0))
                check(6, f"{kind} {a}: moduli are read back from the geometry", ok6)
                store.append((kind, ap, am, pp, pm, S[0], F))
            else:
                # translation e^{2 s0}=k: L+ -> k^2 L+, L- -> L-/k^2. Both 1 iff product 1
                check(2, f"negative control {kind} {a}, B={B}: product of limits is {Lp*Lm}, no translation helps", Lp == 1 and Lp*Lm == R(256)/B**2 != 1)
    check(2, "balanced examples cover all topologies and both signs of B", n_bal >= 12)
    # translation law, exactly
    pp, ap, pm, am = canonical('L', X=1, j1=1, j2=6, p=2, q=1); ok = True
    Bv = Bcan('L', X=1, j1=1, j2=6, p=2, q=1)
    for k in (R(1, 3), 5):
        F1 = fields(geodesic(pp, ap, pm, am, k*sp.Matrix([[1, 0], [0, 2]]))); F0 = fields(geodesic(pp, ap, pm, am, sp.Matrix([[1, 0], [0, 2]])))
        mob = ((k-1) + (k+1)*x)/((k+1) + (k-1)*x)    # (1+x')/(1-x') = k (1+x)/(1-x)
        ok &= all(cc(u - v.subs(x, mob)) == 0 for u, v in zip(list(F1[0]) + list(F1[2]) + [F1[3]], list(F0[0]) + list(F0[2]) + [F0[3]]))
        ok &= cone(F1[0], F1[1], ap, 1) == k**2*cone(F0[0], F0[1], ap, 1) and cone(F1[0], F1[1], am, -1)*k**2 == cone(F0[0], F0[1], am, -1)
    check(2, "scaling sigma by k is the translation of artanh(x) by log(k)/2, limits scale by k^2 and k^-2, charges fixed", ok)
    # scaling weights of F (area law with units)
    k, X, j1, j2, d, p, q = sp.symbols('k X j1 j2 d p q')
    ok = all(sp.expand(Bcan(kd, k**2*X, k**3*j1, k**3*j2, k*d, p, q) - k**6*Bcan(kd, X, j1, j2, d, p, q)) == 0 for kd in ('ring', 'S'))
    check(2, "F has weight 6 under length scaling, so A_H = 8 pi^2 L^3 = 8 pi sqrt|F|", ok)
    return store

def part_B_ring_gauge(store):
    # gauge invariant master formula evaluated on the actual end values of every stored solution
    ok = True
    for name, ap, am, pp, pm, B, (lam, tau, nu, m, z) in store:
        e = lambda f, s: f.subs(x, s)
        mid = [(e(f, 1) + e(f, -1))/2 for f in nu]; dl = [(e(f, 1) - e(f, -1))/2 for f in nu]; c = [-t for t in mid]
        w = lambda s: c[0]*e(nu[1], s) - c[1]*e(nu[0], s)
        X = e(m, 1) - e(m, -1) - w(1) + w(-1)
        jh = [e(z[i], 1) - e(z[i], -1) + 3*c[i]*(e(m, 1) - e(m, -1)) - (e(nu[i], 1) + 2*c[i])*w(1) + (e(nu[i], -1) + 2*c[i])*w(-1) for i in (0, 1)]
        det = ap[0]*am[1] - ap[1]*am[0]; al = ap[0]*dl[0] + ap[1]*dl[1]; be = am[0]*dl[0] + am[1]*dl[1]
        val = det*X**3 + 3*al*be*X**2 + (ap[0]*jh[0] + ap[1]*jh[1])*(am[0]*jh[0] + am[1]*jh[1]) - (3*det*X + 8*al*be)*(dl[0]*jh[1] - dl[1]*jh[0])
        ok &= val == B
        if name == 'S^3': ok &= (val + 1 != B)
    check(5, f"master formula with shift invariant charges equals B on all {len(store)} exact solutions", ok)

# ---------------------------------------------------------------- Part C: 5D field equations, exact jets
class J:
    """Taylor polynomial in (dr, dx) up to total degree 2 with Fraction coefficients"""
    __slots__ = ('c',)
    def __init__(s, c): s.c = c
    @staticmethod
    def k(v): return J([Q(v)] + [Q(0)]*5)
    def __add__(s, o): o = o if isinstance(o, J) else J.k(o); return J([a + b for a, b in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s): return J([-a for a in s.c])
    def __sub__(s, o): return s + (-(o if isinstance(o, J) else J.k(o)))
    def __mul__(s, o):
        if not isinstance(o, J): return J([a*o for a in s.c])
        a, b = s.c, o.c
        return J([a[0]*b[0], a[0]*b[1] + a[1]*b[0], a[0]*b[2] + a[2]*b[0], a[0]*b[3] + a[1]*b[1] + a[3]*b[0],
                  a[0]*b[4] + a[1]*b[2] + a[2]*b[1] + a[4]*b[0], a[0]*b[5] + a[2]*b[2] + a[5]*b[0]])
    __rmul__ = __mul__
    def inv(s):
        i = J.k(1/s.c[0])
        for _ in range(2): i = i*(J.k(2) - s*i)
        return i
    def d(s, m):
        a = s.c; z = Q(0)
        if m == 1: return J([a[1], 2*a[3], a[4], z, z, z])
        if m == 2: return J([a[2], a[4], 2*a[5], z, z, z])
        return J.k(0)

def psign(p):
    s = 1
    for i in range(len(p)):
        for j in range(i):
            if p[j] > p[i]: s = -s
    return s

def field_equations(Xi, tau, lam, nu, b, a, r0):
    """Coordinates (v,r,x,phi1,phi2), metric (3.8), F = sqrt3 f with f = d(a r dv + nu_i (dphi^i + b^i r dv)).
    Scalars are given as (value, first, second x-derivative) at one point.
    Returns (Einstein ok, Maxwell-Chern-Simons ok, a nonzero size of the Ricci tensor)."""
    X = lambda t: J([Q(t[0]), Q(0), Q(t[1]), Q(0), Q(0), Q(t[2])/2]); r = J([Q(r0), Q(1), Q(0), Q(0), Q(0), Q(0)]); I = range(5)
    Xi = X(Xi); tau = X(tau); l = [[X(lam[i][j]) for j in (0, 1)] for i in (0, 1)]; n = [X(t) for t in nu]
    g = [[J.k(0) for _ in I] for _ in I]; lb = [l[i][0]*b[0] + l[i][1]*b[1] for i in (0, 1)]
    g[0][0] = (lb[0]*b[0] + lb[1]*b[1] - Xi)*r*r; g[0][1] = g[1][0] = Xi; g[2][2] = tau.inv()
    for i in (0, 1):
        g[0][3+i] = g[3+i][0] = lb[i]*r
        for j in (0, 1): g[3+i][3+j] = l[i][j]
    A = [row[:] + [J.k(int(i == j)) for j in I] for i, row in enumerate(g)]
    for i in I:
        p = next(k for k in range(i, 5) if A[k][i].c[0] != 0); A[i], A[p] = A[p], A[i]
        iv = A[i][i].inv(); A[i] = [t*iv for t in A[i]]
        for k in I:
            if k != i: f_ = A[k][i]; A[k] = [u - f_*t for u, t in zip(A[k], A[i])]
    gi = [row[5:] for row in A]
    dg = [[[g[i][j].d(m) for m in I] for j in I] for i in I]
    low = [[[(dg[i][j][k] + dg[i][k][j] - dg[j][k][i])*Q(1, 2) for k in I] for j in I] for i in I]
    Ga = [[[sum((gi[i][l_]*low[l_][j][k] for l_ in I), J.k(0)) for k in I] for j in I] for i in I]
    pot = [(J.k(a) + n[0]*b[0] + n[1]*b[1])*r, J.k(0), J.k(0), n[0], n[1]]
    f = [[pot[j].d(i) - pot[i].d(j) for j in I] for i in I]
    fu = [[sum((gi[i][k]*gi[j][l_]*f[k][l_] for k in I for l_ in I), J.k(0)) for j in I] for i in I]
    f2 = sum((f[i][j]*fu[i][j] for i in I for j in I), J.k(0)).c[0]
    ein = True; size = Q(0)
    for i in I:
        for j in I:
            ric = sum((Ga[k][i][j].d(k) - Ga[k][i][k].d(j) for k in I), J.k(0)) + sum((Ga[k][k][l_]*Ga[l_][i][j] - Ga[k][j][l_]*Ga[l_][i][k] for k in I for l_ in I), J.k(0))
            ff = sum((f[i][k]*gi[k][l_]*f[j][l_] for k in I for l_ in I), J.k(0)).c[0]
            ein &= ric.c[0] == Q(3, 2)*ff - Q(1, 4)*f2*g[i][j].c[0]; size += abs(ric.c[0])
    det = J.k(0)
    for p in itertools.permutations(I):
        t = J.k(psign(p))
        for i in I: t = t*g[i][p[i]]
        det = det + t
    ein &= all(u == 0 for u in (det + Xi*Xi).c)          # sqrt(-g) = Xi
    mx = True
    for q in I:
        dv = sum(((Xi*fu[k][q]).d(k) for k in I), J.k(0)).c[0]; cs = Q(0)
        for p in itertools.permutations([k for k in I if k != q]): cs += psign((q,) + p)*f[p[0]][p[1]].c[0]*f[p[2]][p[3]].c[0]
        mx &= dv == Q(1, 4)*cs                            # d*f + f^f = 0 for the orientation (v,r,x,phi1,phi2)
    return ein, mx, size

def part_C(store):
    print("Part C: 5D field equations R_ab = F_ac F_b^c/2 - g_ab F^2/12, d*F + F^F/sqrt3 = 0")
    v = sp.symbols('n1 n2 m z1 z2'); bad = 0
    for idx, (name, ap, am, pp, pm, B, F) in enumerate(store):
        lam, tau, nu, m, z = F; Xi, b, a = nh_data(*F)
        const = all(not t.has(x) for t in (b[0], b[1], a))
        endp = [nu[0], nu[1], m, z[0], z[1]]; e1 = [t.subs(x, 1) for t in endp]; e2 = [t.subs(x, -1) for t in endp]
        Bs = Bpair(v, ap, e2, am); g = [sp.diff(Bs, t).subs(dict(zip(v, e1)))/B for t in v[2:]]
        closed = b[0] == 2*g[1] and b[1] == 2*g[2] and a == R(2, 3)*g[0]
        ok = const and closed
        for x0 in (R(1, 3), R(-3, 5)):
            tr = lambda f: tuple(frac(sp.diff(f, x, k).subs(x, x0)) for k in (0, 1, 2))
            arg = dict(Xi=tr(Xi), tau=tr(tau), lam=[[tr(lam[i, j]) for j in (0, 1)] for i in (0, 1)], nu=[tr(f) for f in nu], r0=Q(2, 3))
            ein, mx, size = field_equations(b=[frac(t) for t in b], a=frac(a), **arg); ok &= ein and mx and size > 0
        check(4, f"solution {idx+1} ({name}, B={B}): b, a constant with the closed form, all 5D equations hold exactly at two points", ok)
        if idx % 5 == 0:
            e, mx, _ = field_equations(b=[frac(b[0]) + Q(1, 7), frac(b[1])], a=frac(a), **arg)
            bad += (not e) and (not mx)
    check(4, "negative control: a changed b^1 violates both equations", bad == len(range(0, len(store), 5)))

def published_family():
    """Published three parameter S^3 family (arXiv:2606.26263, eqs. (4.21), (4.22)): rebuild it from its charges and two moduli."""
    mp.mp.dps = 50; worst = mp.mpf(0); area = mp.mpf(0); wrong = mp.inf
    for c1, c2, q1 in ((2, 1, R(1, 2)), (R(3, 2), R(5, 3), 1), (R(1, 2), 3, R(4, 5))):      # q = sqrt3 q1
        c1, c2, q1 = [mp.mpf(int(R(t).p))/int(R(t).q) for t in (c1, c2, q1)]; s = mp.sqrt(c1*c2 - q1**2)
        X, j1, j2 = c1*c2, c1**2*s, -c2**2*s                      # from Q = sqrt3 pi c1 c2/4, J1, J2
        Lc = c1*c2*q1/4                                            # L^3 = A_H/(8 pi^2), A_H = 4 S
        L = mp.cbrt(Lc); area = max(area, abs(abs(j1*j2 + X**3)/16 - Lc**2))
        gam = lambda y: (c1*y + c2*(1 - y))**2
        l22 = lambda y: c2**2*(c2**2*(1 - y) + q1**2*y)*y/gam(y); l11 = lambda y: c1**2*(c1**2*y + q1**2*(1 - y))*(1 - y)/gam(y)
        l12 = lambda y: c1*c2*(c1*c2 - q1**2)*y*(1 - y)/gam(y)
        errs = []
        for sg in (1, -1):
            k = sg*s*c2/c1
            pp = [0, k/L, X/L**2, j1/L**3, j2/L**3]; num = lambda A: mp.matrix(A.rows, A.cols, [mp.mpf(sp.Float(t, 50)) if not isinstance(t, mp.mpf) else t for t in A]) if False else A
            P = sp.symbols('n1 n2 m z1 z2'); Wf = sp.lambdify(P, W(P, (1, 0)), 'mpmath')
            Wp = Wf(*pp); Wt = mp.matrix(W((0,)*5, (0, 1)).tolist()); E = mp.matrix(eta.tolist()); Ei = mp.matrix([[mp.mpf(int(R(t).p))/int(R(t).q) for t in row] for row in etai.tolist()])
            G = Wp.T*E*Wt; Wm = Wt*mp.inverse(G); l = l22(mp.mpf(1))/L**2; t = 1/(4*mp.sqrt(l)); sig = [t, l*t]
            def cr(u, w):
                r = mp.matrix(7, 1)
                for (i, j, kk), sgn in PHI.items(): r[kk] += sgn*u[i]*w[j]
                return Ei*r
            z = [[cr(Wp[:, i], Wm[:, j]) for j in (0, 1)] for i in (0, 1)]; S0 = mp.zeros(7)
            for i in (0, 1):
                for j in (0, 1): S0 += sig[j]/sig[i]*z[j][i]*z[j][i].T
            Sp = Wp*mp.diag(sig)*Wp.T; Sm = Wm*mp.diag([1/sig[0], 1/sig[1]])*Wm.T; err = mp.mpf(0)
            for y in ('0.1', '0.37', '0.5', '0.83'):
                y = mp.mpf(y); r = y/(1 - y); M = r*Sp + S0 + Sm/r; ta = 1/M[2, 2]; n = (M[3, 2]*ta, M[4, 2]*ta)
                Li = mp.matrix(2, 2)
                for i in (0, 1):
                    for j in (0, 1): Li[i, j] = M[3+i, 3+j] - n[i]*n[j]/ta
                err = max(err, abs(ta*Li[1, 1]*L**2 - l11(y)), abs(ta*Li[0, 0]*L**2 - l22(y)), abs(-ta*Li[0, 1]*L**2 - l12(y)))
            errs.append(err)
        worst = max(worst, min(errs)); wrong = min(wrong, max(errs))
    check(6, f"published S^3 family: area law holds (error {mp.nstr(area, 2)}), and its metric is rebuilt from charges and moduli (error {mp.nstr(worst, 2)})", area < 1e-40 and worst < 1e-35)
    check(6, f"negative control: the wrong sign of the modulus psi^2(1) misses the metric by {mp.nstr(wrong, 2)}", wrong > 1e-3)

def part_param():
    """dimension count: the map (charges, moduli) -> (value of the fields at x=0) has rank 5 in each topology"""
    for kind in ('S', 'ring'):
        base = dict(X=R(1), j1=R(3), j2=R(5)); names = ['X', 'j1', 'j2'] + (['d'] if kind == 'ring' else ['k']) + ['l']
        base.update({'d': R(1)} if kind == 'ring' else {'k': R(1, 2)}); base['l'] = R(1)
        P = 10**12
        def inv(vals):
            v = dict(vals); l = v.pop('l'); B = Bcan(kind, **v); pp, ap, pm, am = canonical(kind, **v)
            # smooth representative of any area: normalise with the scale L^6 = |B|/16 (floating point, 40 digits)
            L = sp.Float(abs(R(B)/16), 40)**R(1, 6); w = {'X': 2, 'j1': 3, 'j2': 3, 'd': 1, 'k': 1}
            u = {a: sp.Float(b, 40)/L**w[a] for a, b in v.items()}; pp, ap, pm, am = canonical(kind, **u); ll = sp.Float(l, 40)/L**2
            t = 1/(4*sp.sqrt(ll)); B_, Sp, S0, Sm = geodesic(pp, ap, pm, am, sp.diag(t, ll*t)); M = Sp + S0 + Sm
            ta = 1/M[2, 2]; n = (M[3, 2]*ta, M[4, 2]*ta); Li = [[M[3+i, 3+j] - n[i]*n[j]/ta for j in (0, 1)] for i in (0, 1)]
            H = 2*(W(pp, ap)*(W(pp, ap).T*eta*W(pm, am)).inv().T*W(pm, am).T*eta)
            # gauge invariant local data: L^2 lambda(0), L^3 (scale), L^2 Xi(0)
            return [ta*Li[1][1]*L**2, ta*Li[0][0]*L**2, ta*Li[0][1]*L**2, L**3, L**2/ta]
        b0 = inv(base); rows = []
        for nme in names:
            v = dict(base); v[nme] = v[nme] + R(1, P); rows.append([(a - b)*P for a, b in zip(inv(v), b0)])
        det = sp.Matrix(rows).det()
        check(6, f"{'ring' if kind == 'ring' else 'S^3'}: five parameters act independently on metric data at x=0 (Jacobian {sp.N(det, 5)})", abs(det) > R(1, 10**6))

def main():
    part_A(); store = part_B(); part_B_ring_gauge(store); part_C(store); published_family(); part_param()
    text = {1: "L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring",
            2: "both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|",
            3: "solutions exist iff F != 0, and all of them are given by the explicit formula",
            4: "the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form",
            5: "one gauge invariant formula for F covers all rod vectors",
            6: "smooth horizons form exactly five parameter families, labelled by charges and moduli"}
    print(); good = True
    for n in range(1, 7):
        ok = bool(RESULT[n]) and all(RESULT[n]); good &= ok
        print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  ({len(RESULT[n])} checks) {text[n]}")
    print(f"time {time.time() - T0:.0f} s"); return 0 if good else 1

if __name__ == '__main__':
    sys.exit(main())
E
cd out; (time python3 -I verify.py) > ../runs/v1.log 2>&1; grep -n "FAIL\|Error\|CLAIM\|real\|time" ../runs/v1.log; tail -5 ../runs/v1.log
````

### TOOL RESULT  2026-12-25T02:31:21

````
110:  [FAILED] (4) solution 15 (S, B=16): b, a constant with the closed form, all 5D equations hold exactly at two points
111:  [FAILED] (4) solution 16 (S, B=16): b, a constant with the closed form, all 5D equations hold exactly at two points
120:  [FAILED] (4) solution 25 (ring, B=16): b, a constant with the closed form, all 5D equations hold exactly at two points
121:  [FAILED] (4) solution 26 (ring, B=16): b, a constant with the closed form, all 5D equations hold exactly at two points
126:  [FAILED] (4) negative control: a changed b^1 violates both equations
129:  [FAILED] (6) S^3: five parameters act independently on metric data at x=0 (Jacobian 3.1839E-14)
130:  [FAILED] (6) ring: five parameters act independently on metric data at x=0 (Jacobian -1.1640E-13)
132:CLAIM 1: PASS  (22 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
133:CLAIM 2: PASS  (25 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
134:CLAIM 3: PASS  (22 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
135:CLAIM 4: FAIL  (32 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
136:CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
137:CLAIM 6: FAIL  (20 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
138:time 27 s
140:real	0m27.527s
time 27 s

real	0m27.527s
user	0m27.439s
sys	0m0.073s
````

### TOOL CALL Bash  2026-12-25T02:31:37

````
command:
cd /WORK; cat > scripts/dbg.py <<'E'
import importlib.util,sys,io,contextlib
s=importlib.util.spec_from_file_location('v',sys.argv[1]); v=importlib.util.module_from_spec(s); s.loader.exec_module(v)
sp=v.sp;R=v.R;x=v.x
for kind,a in (('S',dict(X=0,j1=4,j2=4)),('ring',dict(X=0,j1=4,j2=7,d=0)),('S',dict(X=2,j1=2,j2=4,k=R(1,2)))):
    pp,ap,pm,am=v.canonical(kind,**a); S=v.geodesic(pp,ap,pm,am,sp.diag(R(1,4),R(1,4))); F=v.fields(S); lam,tau,nu,m,z=F; Xi,b,aa=v.nh_data(*F)
    tr=lambda f:tuple(v.frac(sp.diff(f,x,k).subs(x,R(1,3))) for k in (0,1,2))
    arg=dict(Xi=tr(Xi),tau=tr(tau),lam=[[tr(lam[i,j]) for j in (0,1)] for i in (0,1)],nu=[tr(f) for f in nu],r0=v.Q(2,3))
    print(kind,a,'nu',nu,'b',b,'a',aa,'->',v.field_equations(b=[v.frac(t) for t in b],a=v.frac(aa),**arg),'ctrl',v.field_equations(b=[v.frac(b[0])+v.Q(1,7),v.frac(b[1])],a=v.frac(aa),**arg)[:2])
E
python3 -I scripts/dbg.py $PWD/out/verify.py
python3 - <<'E'
p='/WORK/out/verify.py'; s=open(p).read()
s=s.replace("ok &= ein and mx and size > 0","ok &= ein and mx and (size > 0) == (not vac)")
s=s.replace("        ok = const and closed\n","        ok = const and closed\n        vac = all(sp.diff(t, x) == 0 for t in (nu[0], nu[1], m))     # vacuum solutions are Ricci flat\n")
s=s.replace("bad = 0\n","bad = 0; tried = 0\n",1)
s=s.replace("        if idx % 5 == 0:\n","        if idx % 5 == 0 and not vac:                # f = 0 has no Maxwell equation to violate\n            tried += 1\n")
s=s.replace("bad == len(range(0, len(store), 5))","bad == tried >= 4")
s=s.replace("""            H = 2*(W(pp, ap)*(W(pp, ap).T*eta*W(pm, am)).inv().T*W(pm, am).T*eta)
            # gauge invariant local data: L^2 lambda(0), L^3 (scale), L^2 Xi(0)
            return [ta*Li[1][1]*L**2, ta*Li[0][0]*L**2, ta*Li[0][1]*L**2, L**3, L**2/ta]""","""            # metric data: L^2 lambda(0), L^3 = A_H/(8 pi^2), and L^2 lambda_11(1/2)
            M = 3*Sp + S0 + Sm/3; tb = 1/M[2, 2]
            return [ta*Li[1][1]*L**2, ta*Li[0][0]*L**2, ta*Li[0][1]*L**2, L**3, tb*(M[4, 4] - (M[4, 2]*tb)**2/tb)*L**2]""")
s=s.replace("act independently on metric data at x=0 (","act independently on the metric at x=0 and x=1/2 (")
s=s.replace("""; num = lambda A: mp.matrix(A.rows, A.cols, [mp.mpf(sp.Float(t, 50)) if not isinstance(t, mp.mpf) else t for t in A]) if False else A
""","\n")
open(p,'w').write(s)
E
cd out; (time python3 -I verify.py) > ../runs/v2.log 2>&1; grep -n "FAIL\|Error\|CLAIM\|real\|time\|Jacob\|control" ../runs/v2.log
````

### TOOL RESULT  2026-12-25T02:32:06

````
S {'X': 0, 'j1': 4, 'j2': 4} nu (0, 0) b [1/2, 1/2] a 0 -> (True, True, Fraction(0, 1)) ctrl (False, True)
ring {'X': 0, 'j1': 4, 'j2': 7, 'd': 0} nu (0, 0) b [1, 0] a 0 -> (True, True, Fraction(0, 1)) ctrl (False, True)
S {'X': 2, 'j1': 2, 'j2': 4, 'k': 1/2} nu (-(400*x**2 - 352*x - 48)/(199*x**2 + 96*x + 729), (-206*x**2 + 256*x + 462)/(199*x**2 + 96*x + 729)) b [1/2, 1/4] a 1/2 -> (True, True, Fraction(4525300299310256445, 935158974712522562)) ctrl (False, False)
51:  [ok] (3) negative control: a wrong S- leaves the orbit
69:  [ok] (2) negative control L {'X': 1, 'j1': 1, 'j2': 6, 'p': 2, 'q': 1, 'k': 1/3}, B=15: product of limits is 256/225, no translation helps
70:  [ok] (2) negative control L {'X': 1, 'j1': 1, 'j2': 6, 'p': 2, 'q': 1, 'k': 1/3}, B=15: product of limits is 256/225, no translation helps
75:  [ok] (2) negative control L {'X': -1, 'j1': 2, 'j2': -3/14, 'p': 7, 'q': -3}, B=-22: product of limits is 64/121, no translation helps
76:  [ok] (2) negative control L {'X': -1, 'j1': 2, 'j2': -3/14, 'p': 7, 'q': -3}, B=-22: product of limits is 64/121, no translation helps
89:  [ok] (2) negative control ring {'X': 1/2, 'j1': 1, 'j2': 0, 'd': 2}, B=1: product of limits is 256, no translation helps
90:  [ok] (2) negative control ring {'X': 1/2, 'j1': 1, 'j2': 0, 'd': 2}, B=1: product of limits is 256, no translation helps
126:  [ok] (4) negative control: a changed b^1 violates both equations
128:  [ok] (6) negative control: the wrong sign of the modulus psi^2(1) misses the metric by 0.69
129:  [ok] (6) S^3: five parameters act independently on the metric at x=0 and x=1/2 (Jacobian -0.0021526)
130:  [ok] (6) ring: five parameters act independently on the metric at x=0 and x=1/2 (Jacobian 0.000034357)
132:CLAIM 1: PASS  (22 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
133:CLAIM 2: PASS  (25 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
134:CLAIM 3: PASS  (22 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
135:CLAIM 4: PASS  (32 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
136:CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
137:CLAIM 6: PASS  (20 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
138:time 27 s
140:real	0m27.289s
````

### TOOL CALL Bash  2026-12-25T02:32:55

````
command:
cd /WORK; cat >> notes.md <<'E'
- 03:45 UTC. out/verify.py passes 6/6 in 27 s. Two earlier failures were check faults (vacuum is Ricci flat, dependent Jacobian data). Next: proof.md, README, summary.json, sources, final searches.
- Ring space {F!=0} has 3 components (F>0 one, F<0 two by sign D), lens/S3 has 2.
E
python3 - <<'E'
p='/WORK/out/verify.py'; s=open(p).read()
s=s.replace("""('L', dict(X=-1, j1=2, j2=R(-3, 14), p=7, q=-3)),""","""('L', dict(X=1, j1=1, j2=R(13, 2), p=2, q=1, k=-1)), ('L', dict(X=-1, j1=2, j2=R(3, 14), p=7, q=-3)),""")
s=s.replace("""    check(3, "e3 x e4 = 0", cross(e[2], e[3]).is_zero_matrix)
""","""    check(3, "e3 x e4 = 0", cross(e[2], e[3]).is_zero_matrix)
    pq = ([e[2], e[3]], [q1, q2]); zz = [[cross(pq[0][i], pq[1][j]) for j in (0, 1)] for i in (0, 1)]
    P0 = etai - sum((pq[0][i]*pq[1][i].T + pq[1][i]*pq[0][i].T for i in (0, 1)), sp.zeros(7, 7))
    ok = P0 == sum((zz[i][j]*zz[j][i].T for i in (0, 1) for j in (0, 1)), sp.zeros(7, 7))
    ok &= sp.Matrix.hstack(*[zz[i][j] for i in (0, 1) for j in (0, 1)], e[1], e[4], e[6]).rank() == 3 and sp.Matrix.hstack(*[zz[i][j] for i in (0, 1) for j in (0, 1)]).rank() == 3
    check(3, "standard pair: products p_i x q_j span the zero space and sum z_ij z_ji^T is its inverse form", ok)
""")
open(p,'w').write(s)
E
cd out; (time python3 -I verify.py) > ../runs/v3.log 2>&1; grep -n "FAIL\|Error\|CLAIM\|real\|standard pair" ../runs/v3.log; date -u
````

### TOOL RESULT  2026-12-25T02:33:26

````
11:  [ok] (3) standard pair: products p_i x q_j span the zero space and sum z_ij z_ji^T is its inverse form
143:CLAIM 1: PASS  (22 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
144:CLAIM 2: PASS  (27 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
145:CLAIM 3: PASS  (23 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
146:CLAIM 4: PASS  (36 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
147:CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
148:CLAIM 6: PASS  (24 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
151:real	0m31.012s
Fri Dec 25 02:33:26 UTC 2026
````

### TOOL CALL Bash  2026-12-25T02:33:52

````
command:
cd /WORK; sed -i -E 's/^- 0[23]:[0-9]{2} UTC\. /- /' notes.md; echo "- $(date -u +'%F %H:%M') UTC. notes above were written between 02:22 and 02:33 UTC. Adding charge density check (sign of Q vs CS orientation)." >> notes.md
python3 - <<'E'
p='/WORK/out/verify.py'; s=open(p).read()
s=s.replace("""    return ein, mx, size

""","""    # densities on a horizon section, orientation (x,phi1,phi2), integrands of
    # Q = (1/16 pi) int *F + A^F/sqrt3  and  J_i = (1/16 pi) int *d eta_i + A(eta_i)(*F + 2 A^F/(3 sqrt3))
    flux = (Xi*fu[0][1]).c[0]; w = (n[0]*n[1].d(2) - n[1]*n[0].d(2)).c[0]; dens = [flux - w]
    for i in (0, 1):
        de = [[g[k][3+i].d(j) - g[j][3+i].d(k) for k in I] for j in I]
        kom = sum((gi[0][k]*gi[1][l_]*de[k][l_] for k in I for l_ in I), J.k(0))
        dens.append((Xi*kom).c[0] + n[i].c[0]*(3*flux - 2*w))
    return ein, mx, size, dens

""")
s=s.replace("Returns (Einstein ok, Maxwell-Chern-Simons ok, a nonzero size of the Ricci tensor).","Returns (Einstein ok, Maxwell-Chern-Simons ok, size of the Ricci tensor, densities of Q/sqrt3, J_1, J_2).")
s=s.replace("ein, mx, size = field_equations(","ein, mx, size, dens = field_equations(").replace("e, mx, _ = field_equations(","e, mx, *_ = field_equations(")
s=s.replace("(size > 0) == (not vac)","(size > 0) == (not vac)\n            ok &= dens == [frac(sp.diff(t, x).subs(x, x0)) for t in (m, z[0], z[1])]")
s=s.replace("all 5D equations hold exactly at two points","all 5D equations and the charge densities hold exactly at two points")
open(p,'w').write(s)
E
cd out; (time python3 -I verify.py) > ../runs/v4.log 2>&1; grep -n "FAIL\|Error\|CLAIM\|real" ../runs/v4.log
````

### TOOL CALL WebSearch  2026-12-25T02:33:53

````
query:
black lens OR black ring horizon area formula "near-horizon" minimal supergravity angular momenta charge dipole "A_H" "8\pi" sqrt J^2 + quartic invariant proof all extremal horizons, github.io OR Zenodo

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T02:33:54

````
query:
Colling Liu Kunduri Lucietti 2026 classification of U(1)^2 invariant extremal horizons five-dimensional minimal supergravity near-horizon geometry five parameters

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T02:33:54

````
query:
existence of geodesic joining two opposite boundary points flag manifold symmetric space noncompact type parallel set, singular geodesics symmetric space opposite parabolic

mode:
standard
````

### TOOL RESULT  2026-12-25T02:34:23

````
143:CLAIM 1: PASS  (22 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
144:CLAIM 2: PASS  (27 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
145:CLAIM 3: PASS  (23 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
146:CLAIM 4: PASS  (36 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
147:CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
148:CLAIM 6: PASS  (24 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
151:real	0m31.036s
````

### TOOL RESULT  2026-12-25T02:34:29

````
Web search results for query: "black lens OR black ring horizon area formula "near-horizon" minimal supergravity angular momenta charge dipole "A_H" "8\pi" sqrt J^2 + quartic invariant proof all extremal horizons, github.io OR Zenodo"

Links: [{"title":"Bounding Horizon Area by Angular Momentum, Charge, and Cosmological Constant in 5-Dimensional Minimal Supergravity","url":"https://arxiv.org/html/1712.01764"},{"title":"arXiv:1712.01764v2 [hep-th] 16 Jan 2021","url":"https://arxiv.org/pdf/1712.01764"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://arxiv.org/html/1104.2260"},{"title":"Supersymmetric AdS Black Rings","url":"https://arxiv.org/pdf/1306.0017"},{"title":"Comments on Charges and Near-Horizon Data of Black Rings","url":"https://arxiv.org/pdf/0704.1819"},{"title":"Classification of Near-Horizon Geometries of Extremal Black Holes","url":"https://link.springer.com/article/10.12942/lrr-2013-8"},{"title":"1Introduction","url":"https://arxiv.org/html/hep-th/0408010v1"},{"title":"Comments on Charges and Near-Horizon Data of Black Rings","url":"https://arxiv.org/html/0704.1819"},{"title":"Contents","url":"https://arxiv.org/html/hep-th/0408120"},{"title":"1Introduction and Summary","url":"https://arxiv.org/html/hep-th/0611166"}]

I ran one search. It found the key paper, but nothing from github.io or Zenodo, and no source proving the formula for all extremal horizons.

- **Main hit (arXiv:1712.01764, Area-Angular Momentum-Charge Inequalities in 5D minimal supergravity):** The paper gives area lower bounds for stable horizons with fixed angular momentum and charge. For the case with zero charge and one vanishing angular momentum, equality holds only for the near-horizon geometry of an extremal singly-spinning dipole black ring. A second case gives equality only for an extremal supersymmetric black lens near-horizon geometry. The authors say their method covers all such inequalities, but only "modulo the classification of near-horizon geometries" for D=5 minimal supergravity. So a complete proof across all extremal horizons is not established in this source.
- **Related paper (arXiv:1104.2260):** It derives a lower bound on the rotational angular momentum for the black ring branch. It also says the area formula for all extremal doubly spinning dipole black rings is only speculated, and that a full classification of near-horizon geometries in minimal supergravity is not yet achieved.
- **Other results:** Papers on supersymmetric black rings and near-horizon charges (arXiv:0704.1819, arXiv:hep-th/0408010) confirm the AdS₃×S² near-horizon structure for the black ring, but do not address the general formula.

The search did not return the specific "8π" or quartic-invariant form you mentioned, so I can't confirm those details from these results. A follow-up search could target the quartic-invariant area formula or any github.io or Zenodo supplementary material.


````

### TOOL RESULT  2026-12-25T02:34:29

````
Web search results for query: "Colling Liu Kunduri Lucietti 2026 classification of U(1)^2 invariant extremal horizons five-dimensional minimal supergravity near-horizon geometry five parameters"

Links: [{"title":"Charged and rotating near-horizon geometries in five dimensions","url":"https://arxiv.org/pdf/2606.26263"},{"title":"Symmetries of Extremal Horizons","url":"https://link.springer.com/article/10.1007/s00220-026-05781-4"},{"title":"James LUCIETTI","url":"https://www.researchgate.net/profile/James-Lucietti"},{"title":"Alex Colling","url":"http://www.damtp.cam.ac.uk/research/hep/person/aec200"},{"title":"Supersymmetric near-horizon geometries in D = 6 supergravity: Lichnerowicz theorems, index theory and symmetry enhancement","url":"https://arxiv.org/pdf/1912.04249"},{"title":"Bounding Horizon Area by Angular Momentum, Charge, and Cosmological Constant in 5-Dimensional Minimal Supergravity","url":"https://arxiv.org/pdf/1712.01764"},{"title":"Spinorial geometry, horizons and superconformal symmetry in six dimensions","url":"https://arxiv.org/pdf/1404.3976"},{"title":"Charged and rotating near-horizon geometries in five dimensions","url":"https://link.springer.com/article/10.1007/JHEP10(2026)011"},{"title":"Classification of Near-Horizon Geometries of Extremal Black Holes","url":"https://link.springer.com/article/10.12942/lrr-2013-8"},{"title":"Symmetries of extremal horizons","url":"https://arxiv.org/pdf/2512.10200"}]

The search turned up the paper you're looking for, but with a different author list than your query, and I couldn't confirm the five-parameter count.

- **Authorship:** The paper is by Alex Colling and Jun Liu, "Charged and rotating near-horizon geometries in five dimensions." It appears in the Journal of High Energy Physics, 2026, Charged and rotating near-horizon geometries in five dimensions. Kunduri and Lucietti are not listed as authors of this paper. They co-authored a different 2026 paper with Colling and Dunajski, New Quasi-Einstein metrics on a two-sphere.
- **Content:** The paper studies the equations of motion for U(1)2 symmetric extremal horizons. It treats the minimal supergravity case, and for the specific coupling corresponding to the bosonic part of minimal supergravity, our solutions share the same entropy relation with the extremal CCLP black holes, but the horizons differ except when the angular momenta are equal.
- **Parameter count:** I could not find the "five parameters" claim in the results. The only parameter count I found concerns the extremal Kerr-Newman horizon, which should depend on three parameters (a charge and two angular momenta). The full abstract or the JHEP article would be needed to check the five-parameter family.
- **Context:** The earlier rigidity work by Dunajski and Lucietti is the relevant background. The Colling–Liu paper cites it, and the near-horizon geometry is invariant under a SO(2, 1) action preserving the Maxwell field.


````

### TOOL RESULT  2026-12-25T02:34:29

````
Web search results for query: "existence of geodesic joining two opposite boundary points flag manifold symmetric space noncompact type parallel set, singular geodesics symmetric space opposite parabolic"

Links: [{"title":"Cross ratios on boundaries of symmetric spaces and Euclidean buildings","url":"https://arxiv.org/pdf/1701.09096"},{"title":"Hinges and geometric constructions of boundaries of symmetric spaces","url":"https://arxiv.org/pdf/dg-ga/9606012"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/2507.12785"},{"title":"Lyapunov exponents and partial hyperbolicity of chain control sets on flag manifolds","url":"https://arxiv.org/pdf/1803.05292"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/0904.3770"},{"title":"arxiv.org","url":"https://arxiv.org/abs/0904.3770v1"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1803.01290"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2010.00542"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1010.4246v1"},{"title":"Geodesics in generalized Wallach spaces","url":"https://arxiv.org/pdf/1503.04279"}]

The search only partly answers your question. None of the results address parallel sets or singular geodesics in noncompact symmetric spaces directly, but two give useful framing.

- **Opposition via geodesics:** One arXiv paper on cross ratios defines boundary points as opposite when a bi-infinite geodesic joins them. It also states that this holds exactly when the unique simplices containing the points in the Tits boundary are opposite, with matching types (arXiv 1701.09096). The same paper notes that for a symmetric space, the simplices opposite a given flag point form an open dense set (arXiv 1701.09096).
- **Flag manifolds as boundaries:** The same source says the flag spaces are identified with G/P_x, the Furstenberg boundaries, which are compact connected manifolds (arXiv 1701.09096).
- **Uniqueness of geodesics to boundary points:** A paper on boundaries of symmetric spaces states that for a point and a boundary point in a noncompact symmetric space G/K, there is a unique geodesic joining them (arXiv dg-ga/9606012). This concerns geodesics from a point to infinity, not the boundary-to-boundary case you asked about.

I did not find a source stating whether two opposite boundary points in a noncompact-type space are always joined by a geodesic lying in a parallel set, or what the singular geodesic condition is. For that, I'd look at Eberlein's *Geometry of Nonpositively Curved Manifolds* (Ch. 2 and 3), which the first paper cites, or Kapovich–Leeb–Porti's work on Morse theory in symmetric and Euclidean buildings.


````

### TOOL CALL Bash  2026-12-25T02:34:34

````
command:
cd /WORK; P=/TOOLS/read_paper.py; python3 -I $P 1701.09096 --grep opposite 2>&1 | cut -c1-420 | head -14; echo ======; sed -n 1265,1282p /PAPERS/2606.26263.txt | grep -v '^$' | cut -c1-1500; echo =====; python3 -I /TOOLS/list_issues.py PC-4324 | tail -3; date -u
````

### TOOL CALL Bash  2026-12-25T02:34:35

````
command:
cd /WORK; sed -n 740,800p /PAPERS/1104.2260.txt | grep -v '^$' | cut -c1-800; grep -n "(8.8)\|(8.21)\|(6.12)" /PAPERS/1404.2602.txt | head; sed -n 1806,1815p /PAPERS/1404.2602.txt | cut -c1-500
````

### TOOL RESULT  2026-12-25T02:34:38

````
203: Opposite simplices [ 18 , Sc.2.2, 2.4] : There is a natural notion of opposition in spherical buildings. This corresponds to the following: Let $x,y\in\Delta_{\infty}M$ and let $A_{\infty}$ be an apartment in $\Delta_{\infty}M$ such that $x,y\in A_{\infty}$. Since $A_{\infty}$ can be identified with
  204: Then $x$ is opposite of $y$, denoted by $x\texttt{\hskip 2.84526ptop\hskip 2.84526pt}y$, if and only if $x=-\mathrm{id}(y)$. The action of the spherical Coxeter group $W$ leaves the type invariant. Therefore, assume for the moment that $W$ is modeled in $A_{\infty}$ and $x$ is a face of the positive
  214: Opposition of simplices has the following important connection to bi-infinite geodesics: Let $z_{1},z_{2}\in\partial_{\infty}M$ and $A\subset M$ an affine apartment with $z_{1},z_{2}\in\partial_{\infty}A$. Then one can show that there exists a bi-infinite geodesics joining $z_{1}$ and $z_{2}$ if and
  216: We will call points $z_{1},z_{2}\in\partial_{\infty}M$ opposite if they can be joined by a bi-infinite geodesic and denote this also by $z_{1}\texttt{\hskip 2.84526ptop\hskip 2.84526pt}z_{2}$.
  217: Moreover, for every $\xi\in\tau$ and $(x,y)\in\mathrm{Flag}_{\tau}\times\mathrm{Flag}_{\iota\tau}$ with $x\texttt{\hskip 2.84526ptop\hskip 2.84526pt}y$, it follows that $x_{\xi}$ is opposite to $y_{\iota\xi}$.
  219: Symmetric spaces, Langlands decomposition [ 13 , Sc.2.17] , [ 18 , Sc.2.10] : In case of a symmetric space $X$ and given $x\in\mathrm{Flag}_{\tau}(X)$, the set of simplices opposite to $x$ is an open and dense subset of $\mathrm{Flag}_{\iota\tau}(X)$ (which can be deduced from the Bruhat decompositi
  224: moreover, $N_{x}$ acts simply transitive on the set of simplices opposite to $x$. If $x$ is a chamber, i.e. $x\in\mathrm{Flag}_{\sigma}(M)$, then $N_{x}$ acts simply transitive on the set of maximal flats containing $x$ in its boundary.
  289: for all $o,p\in M$ and $\xi\in\sigma$. Moreover, it is known that two opposite chambers $x,y\in\mathrm{Flag}_{\sigma}$ are contained in an unique apartment $A_{\infty}$ of $\Delta_{\infty}M$ and this corresponds to an unique affine apartment $A_{xy}\subset M$. Hence to $x,y\in\mathrm{Flag}_{\sigma}$
  295: We remark that $x\texttt{\hskip 2.84526ptop\hskip 2.84526pt}y$ implies that such $c_{x},c_{y}\in\mathrm{Flag}_{\sigma}$ always exist. Namely, take an apartment containing $x$ and $y$. Take $c_{x}\in\mathrm{Flag}_{\sigma}$ such that $x$ is a face of $c_{x}$. Take $c_{y}\in\mathrm{Flag}_{\sigma}$ the 
  363: In case of a Euclidean building $E$, let $A_{o}$ be an affine apartment containing $\gamma_{ox_{\xi}}(t)$, let $d_{x}\in\mathrm{Flag}_{\sigma}$ be such that $d_{x}\subset\partial_{\infty}A_{o}$ and $x\subset d_{x}$. Moreover, be $d_{y}\in\mathrm{Flag}_{\sigma}$ a chamber opposite to $d_{x}$ such tha
  444: By construction $\rho_{y,x}(o),\rho_{y,x}(\hat{o})\in P(x,y)$. Moreover $x,y$ are opposite and hence by Lemma 2.2 and equation ( 2.2 )
  468: The types are exactly determined by the angle $\alpha$ and the opposition involution equals the identity. In particular every type is self opposite.
  667: We assume for this section that $\tau$ is self-opposite , i.e. $\tau=\iota\tau$. Moreover denote by $Iso_{e}(M)$ the subgroup of $Iso(M)$ such that $g_{\sigma}=\mathrm{id}$ for all $g\in Iso_{e}(M)$ - in particular $G=Iso_{e}(X)$ for a symmetric space $X$. Let $g\in Iso_{e}(M)$ such that $g$ stabili
  687: Since $o,g\cdot o\in P(g^{-},g^{+})$ and $g_{\iota\xi_{i}}^{+}\in g^{+}$ is the point opposite to $g_{\xi_{i}}^{-}\in g^{-}$, Lemma 2.2 implies $b_{g_{\xi_{i}}^{-}}(o,g\cdot o)=-b_{g_{\iota\xi_{i}}^{+}}(o,g\cdot o)$. In particular $\mathrm{cr}_{\xi_{i}}(g^{-},g\cdot x,g^{+},x)=\frac{1}{2}b_{g_{\xi_{
======
## 6 Conclusion
In this work we have presented new charged and rotating near-horizon geometries in five dimensions with two independent angular momenta. At vanishing Chern-Simons coupling, we found two three-parameter families of solutions extending the known homo
[... 5636 more characters cut ...]
````

### TOOL RESULT  2026-12-25T02:34:38

````
$\tilde{Y}_{i}=\frac{\Gamma_{+}\tilde{Y}^{+}_{i}(1+x)^{2}+\Gamma_{-}\tilde{Y}_{i}^{-}(1-x)^{2}-4\alpha^{2}(1-x^{2})\sum_{K=5}^{7}S_{Ki}S_{K3}}{4\Gamma(x)}$
(101)
and
$\mu=\frac{\Gamma_{+}\mu_{+}(1+x)^{2}+\Gamma_{-}\mu_{-}(1-x)^{2}-2\sqrt{2}\alpha^{2}(1-x^{2})\sum_{K=5}^{7}S_{K3}S_{K7}}{4\Gamma(x)}$
(102)
respectively, where
$\displaystyle\tilde{Y}_{i}^{+}=-\frac{S_{1i}S_{13}+S_{2i}S_{23}}{S_{13}^{2}+S_{23}^{2}}\qquad\tilde{Y}_{i}^{-}=-\frac{S_{3i}S_{33}+S_{4i}S_{43}}{S_{33}^{2}+S_{43}^{2}}$
(103)
$\displaystyle\mu_{+}=-\frac{S_{13}S_{17}+S_{23}S_{27}}{\sqrt{2}(S_{13}^{2}+S_{23}^{2})}\qquad\mu_{-}=-\frac{S_{33}S_{37}+S_{43}S_{47}}{\sqrt{2}(S_{33}^{2}+S_{43}^{2})}$
(104)
Next, the $3\;3+i$ component of ( 73 ) can be solved for the potential $b_{i}$ giving:
$b_{i}=\frac{\Gamma_{+}b_{i}^{+}(1+x)^{2}+\Gamma_{-}b^{-}_{i}(1-x)^{2}-4\eta_{ij}\alpha^{2}(1-x^{2})\sum_{K=5}^{7}S_{K3}S_{K}^{\phantom{K}j}}{4\Gamma(x)}$
(105)
where $\eta_{ij}=\epsilon_{ij}/\sqrt{\gamma}$ is a tensor density ($\eta_{12}=+1$), we have used the notation $S_{1j+3}=S_{1}^{\phantom{1}j}$ etc in order to maintain manifest covariance, and
$b_{i}^{+}=-\frac{\eta_{ij}(S_{13}S_{1}^{\phantom{1}j}+S_{23}S_{2}^{\phantom{1}j})}{S_{13}^{2}+S_{23}^{2}}\qquad b_{i}^{-}=-\frac{\eta_{ij}(S_{33}S_{3}^{\phantom{1}j}+S_{43}S_{4}^{\phantom{1}j})}{S_{33}^{2}+S_{43}^{2}}\;.$
(106)
It is clear that these expressions for ($\mu,b_{i},Y_{i}$) are regular at the endpoints, as required by our general analysis above. The final potentials to determine are the horizon metric components $\gamma_{ij}$. To do so, it proves convenient to first find expressions for $b^{i}=\gamma^{ij}b_{j}$ and thus $b^{i}b_{i}$. From the $i+3\,7$ component of ( 73 ) we find
$\displaystyle b^{i}=\frac{M_{i+3\,7}}{\sqrt{2}}+\mu M_{3\,3+i}\;.$
(107)
The final scalars to be determined are the metric components $\gamma_{ij}$. These can now be reconstructed from the $ij$ component of ( 73 ) which gives
$\gamma_{ij}=\frac{\gamma M_{ij}-\tilde{Y}_{i}\tilde{Y}_{j}-(2+b_{k}b^{k})\gamma b_{i}b_{j}+2\mu\sqrt{\gamma}b_{(i}\epsilon_{j)k}b^{k}}{\gamma+\mu^{2}}\;.$
(108)
We have explicit expressions for all quantities on the RHS and hence for $\gamma_{ij}$.
The formulas discussed so far thus give us the explicit $x$ dependence of the $8$ potentials and using ( 97 ) and ( 98 ) that of the near-horizon data. It is worth observing that $\gamma_{ij}$ are always rational functions of the geometrically defined coordinate $x$, in general a quotient of two octic polynomials.
Clearly, we have not yet used all components of ( 73 ), which will impose additional non-trivial constraints on the $S_{IJ}$. For example, the 77 component requires
$b_{k}b^{k}=\frac{M_{77}}{2}-\frac{1}{2}-\frac{\mu^{2}}{\gamma}\;.$
(109)
Evaluating this expression at the endpoints and comparing to the same quantity computed by contracting ( 107 ) with ( 105 ) yields the constraints
$\sqrt{2}\eta_{ij}S_{1}^{\phantom{1}i}S_{2}^{\phantom{5}j}=S_{13}S_{27}-S_{17}S_{23}\qquad\qquad\sqrt{2}\eta_{ij}S_{3}^{\phantom{1}i}S_{4}^{\phantom{4}j}=S_{33}S_{47}-S_{37}S_{43}\;.$
(110)
We have derived the full set of such constraints evaluated at the endpoints, which take the form of higher-order polynomial equations relating the $S_{IJ}$. We do not display them here as they are cumbersome expressions. Nonetheless, we may still deduce general properties of our solutions. For example in the Appendix, these constraints can be used to show $\gamma_{ij}$ is rank-1 at the endpoints, as required by regularity.
1817:(6.12)
2500:(8.8)
2625:(8.21)

where $\lozenge$ is the Cartan–Cremmer–Julia $\textrm{E}_{7(7)}$ quartic invariant. See [ 118 ] for further details of the definitions of $\lozenge$. Specializing to $STU$ supergravity, the $\textrm{E}_{7(7)}$ quartic invariant $\lozenge$ reduces to an $\textrm{SL}(2,\mathbb{R})^{3}$-invariant, the Cayley hyperdeterminant $\Delta$. Consequently, the entropy reduces to (see e.g. [ 18 ] )

$S_{+}=2\pi\sqrt{|\Delta|},$

(6.11)

where the hyperdetermi
[... 163 more characters cut ...]
````

## ASSISTANT  2026-12-25T02:34:41

Nothing public settles the question, and there are still 0 issues on it. arXiv:1701.09096 states the general principle on opposite boundary points, so I'll credit it. Now the proof write-up.

### TOOL CALL Bash  2026-12-25T02:36:00

````
command:
cd /WORK; cat > out/proof.md <<'E'
# Balancing conditions for biaxial near-horizon geometries of 5D minimal supergravity

## 0. Setting and results

All conventions are those of Alaee, Khuri and Kunduri, arXiv:1812.08285 (called [AKK]). The theory is
`R_ab = F_ac F_b^c/2 - g_ab F^2/12`, `d*F + F^F/sqrt3 = 0`. A biaxial near-horizon geometry with `A_H = 8 pi^2` is

    g = Xi(-r^2 dv^2 + 2 dv dr) + dx^2/tau + lam_ij (dphi^i + b^i r dv)(dphi^j + b^j r dv),   tau = det lam,
    F = d[ a r dv - psi^i (dphi^i + b^i r dv) ],     Xi tau = 1 - x^2,    x in (-1,1).

The potentials `chi`, `zeta^i` are defined by [AKK, (3.18), (3.20)]. With `w = psi^1 dpsi^2 - psi^2 dpsi^1`,

    Ups = dchi + w/sqrt3,        Theta^i = dzeta^i + psi^i (dchi + w/(3 sqrt3)).

Charges [AKK, (3.42) to (3.44)]: `Q = (pi/4)[chi]`, `J_i = (pi/4)[zeta^i]`, `D = a^i(psi^i(-1) - psi^i(1))` for a ring,
where `[f] = f(1) - f(-1)`.

**Definition (solution).** Let `a_+`, `a_-` be nonzero vectors. A solution with rods `a_+`, `a_-` is a smooth set
`(lam > 0, psi, chi, zeta)` on `(-1,1)` that satisfies the field equations in the reduced form of [AKK, Section 3.2]:
the harmonic map equation for the target metric G of [AKK, (3.28)] and `G(X',X') = 1/(1-x^2)^2`. At `x = 1` and `x = -1` the
potentials have finite limits, and `lam` has a finite limit of rank one whose kernel is spanned by `a_+`, respectively `a_-`.
Conical singularities are allowed. The topology is `S^3` for `det(a_+,a_-) = +-1`, the ring `S^1 x S^2` for `a_- = +-a_+`,
and `L(p,q)` for `a_+ = (1,0)`, `a_- = (q,p)`.

The two limits of the problem are `L_+- = lim_{x -> +-1} (1-x^2)^2 / (tau lam_ij a_+-^i a_+-^j)`.

**Gauge.** A constant shift `psi -> psi + c` changes `chi` and `zeta` (Lemma 9). The canonical gauge is

- `S^3` and `L(p,q)`: `a_+.psi(1) = 0` and `a_-.psi(-1) = 0`. This fixes `c` uniquely because `a_+`, `a_-` are independent.
  It is the gauge in which the potential `-psi^i dphi^i` is regular on the whole horizon.
- ring with `a_+ = a_- = (1,0)`: `psi^1(-1) = 0` and `psi^2(1) = 0`. This also fixes `c` uniquely. If `D != 0` no gauge is regular at both poles.

**The function F.** Put `J_+ = a_+.J`, `J_- = a_-.J`, `p = det(a_+,a_-)`. With the charges of the canonical gauge

    S^3 and L(p,q):  F = J_+ J_- + 4 p Q^3/(3 sqrt3 pi)          [ S^3: J_1 J_2 + 4Q^3/(3 sqrt3 pi),  lens: J_1(q J_1 + p J_2) + 4pQ^3/(3 sqrt3 pi) ]
    ring:            F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3).

For the ring `eta_1` rotates the `S^2`. In the mirror gauge `psi^1(1) = 0`, `psi^2(-1) = 0` the term `D Q J_1` changes sign.

**Theorem 1.** Every solution satisfies `L_+ L_- = (pi^2/F)^2`. In particular `F != 0`.

**Theorem 2 (balancing).** The translation `artanh x -> artanh x + s0` maps solutions to solutions with the same rods and charges,
and `L_+ -> e^{4 s0} L_+`, `L_- -> e^{-4 s0} L_-`. Hence, for given charges, both limits equal 1 in the same solution if and only if

    |F| = pi^2,

and the translation is the one that makes `L_+ = 1`. The horizon metric and the Maxwell field are then smooth at both poles.
With the length scale restored the condition reads `A_H = 8 pi sqrt|F|`.

**Theorem 3 (existence, all solutions).** For given rods and canonical charges a solution exists if and only if `F != 0`. All
solutions are given by formula (6) below, with a free positive 2x2 matrix `sigma`, and `L_+ = 16 det sigma`.
Thus the existence statement of [AKK, Theorem 2.1] needs the extra hypothesis `F != 0`. For example there is no solution on `S^3`
with `Q = 0`, `J_1 = 0`, and none on the ring with `D = 0`, `J_1 = 0` (in this second case the statement does not depend on the gauge).

**Theorem 4 (constants).** `b^i = 2 d log|F| / dzeta^i(1)` and `a = 2 d log|F| / dchi(1)`, where F is regarded as a function of the end values
of the potentials (formula (8), all gauges).

**Theorem 5 (all gauges, all rods).** Put `y = (psi(1) - psi(-1))/2`, `u_+- = a_+-.y`, and let `Q^`, `J^_i` be the charges in the centred gauge
`psi(1) = -psi(-1)`. They are invariant under constant shifts of `psi`, and

    F = J^_+ J^_- + 4 p Q^^3/(3 sqrt3 pi) + u_+ u_- Q^^2/3 + ( p Q^ + 2 pi u_+ u_-/(3 sqrt3) ) ( y^1 J^_2 - y^2 J^_1 ).       (1)

**Theorem 6 (classification).** Take `a_+ = (1,0)`. Horizons without conical singularities, of any area, modulo constant shifts of the
potentials, are in bijection with

- `{(Q,J_1,J_2) : F != 0} x {(psi^2(1), lam_22(1)) in R x (0,inf)}` for `S^3` and each `L(p,q)`,
- `{(Q,J_1,J_2,D) : F != 0} x {lam_22(1) in (0,inf)}` for the ring.

So there are exactly five parameters in each topology. The set `{F != 0}` has two connected components for `S^3` and `L(p,q)`, and three for the ring.

### Relation to earlier work

- The polynomial F itself is not new. For `S^3` it is the area law of Alaee, Khuri and Kunduri, arXiv:1712.01764, Theorem 2.1, and also
  Colling and Liu, arXiv:2606.26263, (4.23), (4.27) for explicit families. In vacuum the limits are in Hollands, arXiv:1110.5814, (3.38), (3.39).
  General lenses follow from `S^3` by the universal cover once the `S^3` law is known for all solutions. For `Q = 0` rings the formula is
  proved for the boosted Kerr string in arXiv:1712.01764, Theorem 2.2, and conjectured in general in Kunduri and Lucietti,
  arXiv:1104.2260, (127). With all ring charges the entropy appears on heuristic grounds in hep-th/0505152, (11) to (14), and for an explicit family in
  arXiv:0803.1801, (19). In all cases F is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602, (8.8), (8.21).
- arXiv:1104.2260, Section 4, gives the functional form of the fields with constants that must obey a set of algebraic constraints, left unsolved there
  ("we did not quite achieve an explicit classification"). arXiv:2606.26263, Section 3.4, shows that a spherical family has at most five parameters and
  says that it is "still non-trivial to verify" whether five are attained.
- That two boundary points of a symmetric space are joined by a geodesic exactly when they are opposite is a general fact (see arXiv:1701.09096, Section 2).
  The proof below does not use it.
- New here: the law and the balancing condition as theorems for all solutions (general lenses, rings with Q, D and both spins, conical defects included),
  the obstruction `F = 0`, the converse with all solutions in closed form, the closed form of `a` and `b^i`, formula (1), and the exact parameter count.

## 1. Algebra

Use the rational variables `psi^i = -sqrt3 nu_i`, `chi = sqrt3 mu`. Let `E_ij` be the 7x7 matrix units and

    T1 = 2E_17 - E_53 + E_62 + E_74,   T2 = 2E_27 + E_43 - E_61 + E_75,   X = -E_15 + E_24 - 2E_67 - E_73,
    Z1 = -E_13 + E_64,                 Z2 = -E_23 + E_65,
    eta: eta_14 = eta_25 = eta_36 = -1 (symmetric), eta_77 = 2, other entries 0,       D0 = diag(1,1,1,1,1,1,1/2),
    phi = e^123 + e^147 + e^257 + e^367 + e^456   (a 3-form).

For `A` in gl(2) let `g(A)` be the block matrix with `A` on slots 1,2, `-A^T` on slots 4,5, `-tr A` on slot 3, `tr A` on slot 6 and 0 on slot 7.
Let **g** be the span of the five matrices above, of their opposites `D0 Y^T D0^-1`, and of all `g(A)`. Let `G` be the connected group generated by `exp(g)`.
The product `x × y` is defined by `eta(x × y, z) = phi(x,y,z)`.

**Lemma 1.** (a) **g** is a Lie algebra of dimension 14, and every `g` in `G` preserves `eta` and `phi`, hence `g(x × y) = gx × gy`.
(b) `4 tr Y^4 = (tr Y^2)^2` for `Y` in **g**. (c) `{Y in g : Y D0 + D0 Y^T = 0}` has dimension 6.
(d) `D0 eta D0 = eta^-1`, and `-D0 eta` preserves `phi` and `eta`. (e) `[T1,T2] = -2X`, `[T_i,X] = 3Z_i`, and `Z_1,Z_2` commute with all five matrices.
(f) `e3 × e4 = 0`.

*Proof.* These are finite exact computations with integer matrices. The program `verify.py` does (a) to (d) and (f), (b) as an identity of
polynomials in 14 variables. Part (e) is a direct multiplication and enters through (2) and (9), which the program checks. ∎

Define `N(nu,mu,zeta) = exp(zeta_1 Z1 + zeta_2 Z2) exp(mu X) exp(nu_1 T1 + nu_2 T2)` and, for `lam > 0`,
`Dg(lam) = diag(lam, 1/tau, lam^-1, tau, 1/2)` with `tau = det lam`. Put `M = N Dg(lam) N^T`.

**Lemma 2.** (a) With `U = dmu + nu_1 dnu_2 - nu_2 dnu_1 = Ups/sqrt3`,

    N^-1 dN = dnu_1 T1 + dnu_2 T2 + U X + Theta_1 Z1 + Theta_2 Z2.                                          (2)

(b) `tr (M^-1 dM)^2 = 16 G`, where G is the target metric [AKK, (3.28)].
(c) The third column is `N e3 = (mu nu_1 - zeta_1, mu nu_2 - zeta_2, 1, nu_2, -nu_1, mu^2 - nu_1 zeta_2 + nu_2 zeta_1, -mu)`. So `N` is a polynomial
function of `N e3 = M e3/M_33`, and `1/tau = M_33`.
(d) `(lam,nu,mu,zeta) -> M` is a bijection onto the orbit `O = {g D0 g^T : g in G}`.

*Proof.* (a), (b), (c) are exact symbolic identities (`verify.py`). For (b) note that `Theta_i`, `Ups` are the forms of Section 0. For (d), `Dg(lam) = g D0 g^T` with
`g = exp g(A)`, `lam = exp(2A)`, `A` symmetric. So the image lies in `O`. The map is injective by (c), since `N` and then `Dg = N^-1 M N^-T` are recovered.
It is continuous on a set homeomorphic to `R^8`. By Lemma 1(c) `O` is a manifold of dimension 14 - 6 = 8, connected because `G` is, so the image is open by invariance of domain.
It is closed in `O`: if `M_k -> M` in `O`, then `M` is positive definite, `1/tau_k = (M_k)_33` converges to `M_33 > 0`, `N_k` converges by (c), and
`Dg_k` converges to the positive definite matrix `N^-1 M N^-T` of the same block form with the same relations. Hence the image is `O`. ∎

**Lemma 3 (equations).** Put `x = tanh s`. The data `(lam,psi,chi,zeta)` satisfy the field equations if and only if
`M(s) = e^{sH} M(0)` with a constant `H` in **g** such that `H M(0)` is symmetric and `tr H^2 = 16`.

*Proof.* `(1-x^2) d/dx = d/ds`, so the harmonic map equation is the geodesic equation of G in the parameter `s`, and the second condition is `G(X_s,X_s) = 1`.
For a curve in `O`, `P = M_s M^-1` lies in **g**: with `M = g D0 g^T` and `Y = g_s g^-1` we get `P = Y + M Y^T M^-1`, and
`M Y^T M^-1 = g D0 (g^-1 Y g)^T D0^-1 g^-1` lies in **g** because **g** is stable under `Y -> D0 Y^T D0^-1`. Vary `M` by `delta M = R M + M R^T`, `R(s)` in **g** with
compact support. All variations in `O` have this form. The energy `(1/2) int tr P^2 ds` changes by `2 int tr(P R_s) ds`. So the equation is `tr(P_s R) = 0` for all `R` in **g**.
The trace form on **g** is nondegenerate: if `tr(YR) = 0` for all `R`, take `R = D0 Y^T D0^-1`, and `tr(Y D0 Y^T D0^-1)` is a positive multiple sum of squares of the entries of `Y`, so `Y = 0`.
Hence `P = H` is constant, and `M(s) = e^{sH} M(0)`. Symmetry of `M_s` gives symmetry of `H M(0)`. By Lemma 2(b), `tr H^2 = 16 G(X_s,X_s) = 16`. The converse is the same
computation backwards. If `H M(0)` is symmetric then `e^{sH} M(0) = e^{sH/2} M(0) e^{sH^T/2}` stays in `O`. ∎

## 2. Behaviour at the poles

For end data `P = (nu,mu,zeta)` and a rod `a` put `W(P,a) = ( N(P)e3 , N(P)(a^1 e4 + a^2 e5) )`, a 7x2 matrix.

**Lemma 4.** For a solution, `H` is diagonalizable with eigenvalues `2,2,0,0,0,-2,-2`. So `M(s) = e^{2s} S_+ + S_0 + e^{-2s} S_-`, and

    S_+ = W_+ diag(t, k) W_+^T,   t, k > 0,   W_+ = W(P_+, a_+),  P_+ = potentials at x = 1,                  (3)
    lam(1) = (k/t) n n^T,  n = (-a_+^2, a_+^1),      L_+ = 16 t k,      Xi(1) = 4t.                             (4)

The same holds at `x = -1` with `S_-`, `W(P_-,a_-)` and constants `t', k' > 0`, `L_- = 16 t' k'`.

*Proof.* `M(0)` is positive definite, and `K = M(0)^{-1/2} H M(0)^{1/2}` is symmetric because `H M(0)` is. So `H` is diagonalizable with real eigenvalues, and
`M(s) = M(0)^{1/2} e^{sK} M(0)^{1/2}`. Since `H` preserves `eta`, the eigenvalues are `+-α, +-β, +-γ, 0` with `α >= β >= γ >= 0`. By min-max the two largest eigenvalues of `M(s)` are
bounded above and below by constants times `e^{αs}`, `e^{βs}` as `s -> inf`.
On the other side `M = N Dg N^T` with `N`, `N^-1` bounded near `x = 1`. As `x -> 1`, `tau -> 0`, one eigenvalue of `lam` has a positive limit and the other is `tau` divided by it.
So `Dg` has two eigenvalues comparable to `1/tau`, and the others are bounded. By min-max `e^{αs}` and `e^{βs}` are both comparable to `1/tau`, so `α = β`. Now `4α^2 + 2γ^2 = 16`, and Lemma 1(b)
gives `4(4α^4 + 2γ^4) = (4α^2 + 2γ^2)^2`, that is `4 γ^2 (γ^2 - 4α^2) = 0`. As `γ <= α` and `α > 0`, `γ = 0` and `α = 2`.

So `e^{-2s} M -> S_+`, of rank 2, and `N -> N_+ = N(P_+)`. Hence `e^{-2s} Dg -> N_+^-1 S_+ N_+^-T`, which must be `diag(0, t, C, 0, 0)` with `t = lim e^{-2s}/tau`,
`C = lim e^{-2s} lam^-1`. From `lam (e^{-2s} lam^-1) -> 0` we get `lam(1) C = 0`, so `C = k a_+ a_+^T`. Rank 2 and positivity force `t, k > 0`. This is (3).
The adjugate of `lam` is `tau lam^-1 = (e^{2s} tau)(e^{-2s} lam^-1) -> (k/t) a_+ a_+^T`, which gives `lam(1)` in (4).

For `L_+` put `y = e^{-2s}`. By Lemma 2(c) `N` is a rational function of `y`, finite at `y = 0`, so analytic there, and so are `tau/y` and `y lam^-1`, hence also
`lam = (tau/y) adj(y lam^-1)`. Choose `c` with `det(a_+,c) = 1`. Then `lam(1) a_+ = 0` gives `a_+^T lam c = O(y)`, while `c^T lam c -> k/t` since `(n.c)^2 = 1`. From
`(a_+^T lam a_+)(c^T lam c) - (a_+^T lam c)^2 = tau` we get `a_+^T lam a_+ / tau -> t/k`. Finally `1 - x^2 = 4y(1+O(y))` and `tau = y/t (1+O(y))`, so
`L_+ = lim (1-x^2)^2/(tau^2 t/k) = 16 t k` and `Xi(1) = lim (1-x^2)/tau = 4t`. The other end is the same with `s -> -s`. ∎

## 3. Theorem 1

For end data put `B = det( W(P_+,a_+)^T eta W(P_-,a_-) )`.

**Proposition 5.** `L_+ L_- B^2 = 256`. In particular `B != 0`.

*Proof.* Since `M` is in `O`, `M eta M = eta^-1` by Lemma 1(a),(d), so `M eta M eta M = M`. The matrix `eta` pairs the `2`-eigenspace of `H` only with the `-2`-eigenspace and the kernel with
itself, because `H^T eta = -eta H`. The ranges of `S_+`, `S_0`, `S_-` are these eigenspaces. So in `M eta M eta M` the coefficient of `e^{2s}` coming from `S_+` is
`S_+ eta S_- eta S_+ = S_+`, since all other products with leftmost and rightmost range in the `2`-eigenspace vanish. Insert (3) with `Σ = diag(t,k)`, `Σ' = diag(t',k')`,
`Gm = W_+^T eta W_-`: `W_+ Σ Gm Σ' Gm^T Σ W_+^T = W_+ Σ W_+^T`. As `W_+` has rank 2, `Σ Gm Σ' Gm^T Σ = Σ`, and the determinant gives `(tk)(t'k') B^2 = 1`. Use (4). ∎

**Proposition 6.** Let `Q = (sqrt3 pi/4) X`, `J_i = (pi/4) j_i`, `D = sqrt3 d`. In the canonical gauge

    S^3, L(p,q), a_+ = (1,0), a_- = (q,p):   B = j_1 (q j_1 + p j_2) + p X^3,
    ring:                                     B = j_1^2 - 3 d X j_1 + 3 d^2 X^2 - d^3 j_2,

and `F = (pi^2/16) B`. The value of `B` does not depend on the remaining end values of `psi`.

*Proof.* Left multiplication of `N` by `exp(m0 X + z0.Z)` adds the constants `m0`, `z0` to `mu`, `zeta`, and it preserves `eta`. So we may take `chi(-1) = zeta(-1) = 0`. Then
`P_+ = (nu(1), X, j)` and `P_- = (nu(-1),0,0)`. In the canonical gauge `nu(1) = (0,r)`, `nu(-1) = s'(p,-q)` for lenses, and `nu(1) = (d,0)`, `nu(-1) = (0,s')` for the ring.
The two determinants are exact polynomial identities, and `r`, `s'` drop out (`verify.py`). The substitution of units gives `F`. For other rods with `p != 0`, change the basis of the
torus by the block matrices of Section 1 (`B` is invariant under `W -> gW`), or use Theorem 5. ∎

Propositions 5 and 6 give Theorem 1: `L_+ L_- = 256/B^2 = (pi^2/F)^2`. ∎

## 4. Theorem 2

`M(s) -> M(s+s0)` maps `S_+-` to `e^{+-2 s0} S_+-`. It keeps the end values of all potentials, and `tk -> e^{4 s0} tk`, `t'k' -> e^{-4 s0} t'k'`. By (4) the limits scale as stated.
If both limits are 1 then `|F| = pi^2` by Theorem 1. Conversely, if `|F| = pi^2` then `L_+ L_- = 1` in every solution with these charges, and `s0 = -(1/4) log L_+` makes both limits 1.

*Smoothness.* Let `L_+ = 1`. The function `y = (1-x)/(1+x)` is analytic in `x` near 1, so by the proof of Lemma 4 all fields are analytic in `x` up to `x = 1`. Complete the primitive vector
`a_+` to a basis `(a_+, c)` of `Z^2`, with angles `(α, β)` of period `2 pi`, and let `R^2 = 1 - x`. By Lemma 4, `tau = tau_1 R^2 (1+O(R^2))`, `a_+^T lam a_+ = l_1 R^2 (1+O(R^2))`,
`a_+^T lam c = R^2 × (analytic in R^2)` and `c^T lam c > 0`. So the metric is

    4 dR^2/tau_1 (1+O(R^2)) + l_1 R^2 (1+O(R^2)) dα^2 + 2 R^2 (analytic) dα dβ + (positive analytic) dβ^2 .

A metric `f(R^2) dR^2 + h(R^2) R^2 dα^2` with `f, h` smooth and positive is smooth in the Cartesian coordinates `R cos α`, `R sin α` if and only if `f(0) = h(0)`. Also `R^2 dα` is a smooth 1-form there.
So the metric is smooth if and only if `4/tau_1 = l_1`. And `L_+ = 4R^4/(tau_1 l_1 R^4) = 4/(tau_1 l_1)` in the limit. In the general case `f(0)/h(0) = 4/(tau_1 l_1) = L_+`. So `L_+ = 1` is exactly smoothness.
The Maxwell field on the horizon is `-dpsi^i ∧ dphi^i`. Its potential in a gauge with `a_+.psi(1) = 0` is `-(a_+.psi) dα - (c.psi) dβ`, where `a_+.psi = R^2 × (analytic)`, so it is smooth.
`Xi` is analytic with `Xi(1) = 4t > 0`, and `a - psi^i b^i` is analytic. So the full near-horizon geometry is smooth at `x = 1`. The other end is the same.

*Area.* If the lengths are multiplied by `L`, then `lam -> L^2 lam`, `psi -> L psi`, `chi -> L^2 chi`, `zeta -> L^3 zeta`, so `Q, J, D` scale with weights 2, 3, 1 and `F -> L^6 F`, while `A_H -> L^3 A_H`.
A smooth horizon has `A_H = 8 pi^2 L^3` with `|F| = pi^2 L^6`, so `A_H = 8 pi sqrt|F|`. ∎

## 5. Theorem 3

Let rods and end data `P_+`, `P_-` with `B != 0` be given. Put `W_+ = W(P_+,a_+)`, `Wt = W(P_-,a_-)`, `W_- = Wt (W_+^T eta Wt)^-1`, so that `W_+^T eta W_- = 1`.
Let `p_i`, `q_i` be the columns of `W_+`, `W_-`, and `z_ij = p_i × q_j`.

**Lemma 7.** There is `g` in `G` with `g e3 = p_1`, `g e4 = p_2`, `g(-e6) = q_1`, `g(-e1) = q_2`.

*Proof.* Both planes `span W_+` and `span Wt` have the form `h span(e3,e4)` with `h` in `G`: a rod `a` is `A'e_1` for some `A'` in `GL(2)` with positive determinant, and the block matrix
of Section 1 with `-A^T` replaced by its group version maps `span(e3,e4)` to `span(e3, a^1 e4 + a^2 e5)`. Apply `h^-1` for the first plane. We may assume that the first plane is
`Π = span(e3,e4)`. Call the second plane `Π'`. It is `eta`-isotropic, `x × y = 0` on it by Lemma 1(f), and `eta` pairs it nondegenerately with `Π`.

Let `E = g(diag(-1,0)) = diag(-1,0,1,1,0,-1,0)`. It lies in **g**. Its eigenspaces are `Π` (value 1), `V0 = span(e2,e5,e7)` (value 0) and `span(e6,e1)` (value -1), and **g** splits into
eigenspaces `g_d` of `ad E`, `d = -2,...,2`, of dimensions 1, 4, 4, 4, 1. Write `f_1 = -e6`, `f_2 = -e1`, so `eta(e3,f_1) = eta(e4,f_2) = 1` and the other two pairings vanish.
Choose the basis `y_1, y_2` of `Π'` dual to `e3, e4`. Then `y_i = f_i + v_i + (element of Π)` with `v_i` in `V0`. The component of `y_1 × y_2 = 0` of `E`-value -1 is
`f_1 × v_2 + v_1 × f_2 = 0`. The solutions `(v_1,v_2)` of this linear equation form a space of dimension 4, equal to `{(Y f_1, Y f_2) : Y in g_1}` (`verify.py`, exact linear algebra).
So there is `Y` in `g_1` with `Y f_i = v_i`, and `e^{-Y} y_i = f_i + r_i` with `r_i` in `Π`, because `Y` raises the value by 1. Isotropy gives `eta(f_i, r_j) + eta(f_j, r_i) = 0`, so
`r_1 = ρ e4`, `r_2 = -ρ e3`. The space `g_2` is spanned by one `Y_2` with `Y_2 f_1 = κ e4`, `Y_2 f_2 = -κ e3`, `κ != 0` (`verify.py`). So `e^{-(ρ/κ) Y_2}` maps `f_i + r_i` to `f_i`.
Both exponentials fix `Π` pointwise. So some `h` in `G` maps `(Π, span(f_1,f_2))` to the two given planes. The algebra `g_0` acts on `Π` as the full `gl(2)` (`verify.py`), so its group reaches every basis
change of positive determinant. `h` can be corrected so that `h e3 = p_1`, `h e4 = ± p_2`. For the sign, the group element `exp(pi (Z - Z'))`-type rotation is not needed if `det > 0`.
If the sign is negative, replace `h` by `h k` with `k = diag(1,-1,-1,1,-1,-1,1)`. This `k` preserves `eta` and `phi`, normalizes everything above, fixes `Π` and changes its orientation. It lies in `G`, see below.
Finally the `q_i` are determined by duality in the second plane, so `h f_i = q_i`.

`k` is in `G`: the matrix `r = e_12 - e_21` in gl(2) gives `exp(pi g(r)) = diag(-1,-1,1,-1,-1,1,1)`, which is in `G` and changes only the sign of `e4` on `Π`. We can use this element instead of `k`. ∎
E
echo
````

### TOOL RESULT  2026-12-25T02:36:00

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-25T02:36:51

````
command:
cd /WORK; cat > scripts/edit1.py <<'E'
p='/WORK/out/proof.md'; s=open(p).read()
i=s.index("change of positive determinant. `h` can be corrected")
s=s[:i]+"""change of `Π` of positive determinant. The element `r = exp(pi g(e_12 - e_21)) = diag(-1,-1,1,-1,-1,1,1)` of `G` fixes `e3`, changes the sign of `e4` and preserves `span(f_1,f_2)`.
So every basis change of `Π` is reached by elements of `G` that preserve both standard planes. Hence `h` can be chosen with `h e3 = p_1`, `h e4 = p_2`. The vectors `h f_i` lie in the
second plane and are dual to `p_1, p_2`, so `h f_i = q_i`. ∎

**Proposition 8.** For every positive definite 2x2 matrix `σ` there is exactly one solution curve `M(s)` in `O` with `S_+ = W_+ σ W_+^T` whose `-2`-eigenspace of `H` is `span W_-`. It is

    M(s) = e^{2s} W_+ σ W_+^T + S_0 + e^{-2s} W_- σ^-1 W_-^T,    S_0 = sum_{ijkl} (σ^-1)_{ki} σ_{lj} z_lk z_ji^T .        (5)

In terms of `x`, with `e^{2s} = (1+x)/(1-x)`,

    M(x) = (1+x)/(1-x) W_+ σ W_+^T + S_0 + (1-x)/(1+x) W_- σ^-1 W_-^T,                                                 (6)

and the fields are read off from `M` by `1/tau = M_33`, `N e3 = M e3/M_33` (Lemma 2(c)) and `lam^-1 = (M_{3+i,3+j}) - (1/tau) m m^T`, `m = (nu_2,-nu_1)`.

*Proof.* Existence. The curve `Dg(s) = diag(e^{-2s},1,e^{2s},e^{2s},1,e^{-2s},1/2) = e^{2sE} D0` satisfies the conditions of Lemma 3, since `tr (2E)^2 = 16`. Choose a real matrix `R` with
`R R^T = σ`. Lemma 7 applied to the pair `W_+ R`, `W_- R^-T` (planes unchanged, still dual, and the proof allows any basis of the first plane) gives `g` in `G`. Then `g Dg(s) g^T` is a solution curve with
`S_+ = W_+ R R^T W_+^T`.

Uniqueness and formula. Let `M` be a curve as in the statement. As in Proposition 5, `S_a = P_a S_a P_a^T` with the spectral projectors `P_a` of `H`, and `P_a^T eta = eta P_{-a}`.
So `S_- = W_- σ' W_-^T`, and `S_+ eta S_- eta S_+ = S_+` gives `σ' = σ^-1`. Hence `S_+ eta q_j = sum_l σ_lj p_l` and `S_- eta p_i = sum_k (σ^-1)_ki q_k`, while
`S_0 eta`, `S_- eta` kill `q_j` and `S_0 eta`, `S_+ eta` kill `p_i`. The map `A = -M eta = g(-D0 eta)g^-1` for some `g` in `G`, so `A(x × y) = Ax × Ay` by Lemma 1. For `z_ij = p_i × q_j` this reads
`-S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj q_k × p_l`, that is `S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj z_lk`. For the standard pair `(e3,e4;f_1,f_2)` the four products span `V0` and
`sum_{ij} z_ij z_ji^T = eta^-1 - sum_i (p_i q_i^T + q_i p_i^T)`, the inverse form on `V0` (`verify.py`). Both facts are carried to our pair by `g` of Lemma 7. The right side is `P_0 eta^-1`, so
`S_0 = S_0 eta P_0 eta^-1 = sum_{ij} (S_0 eta z_ij) z_ji^T`, which is (5). ∎

*Proof of Theorem 3.* If `F = 0`, then `B = 0`, and no solution exists by Proposition 5. Let `F != 0`. Take `chi(-1) = zeta(-1) = 0`, as in Proposition 6, and let `P_+`, `P_-` be end data in the canonical gauge
with the given charges, with the components of `psi(+-1)` that the gauge leaves free set to any value. For the ring these are `psi^2(-1)`, and for the others the component along `u_+` or `u_-`, where `a_+-.u_+- = 0`.
Any of the curves (6) gives fields by Lemma 2(d). We check the behaviour at `x = 1`. Write `y = e^{-2s}`. Row 3 of `N` is `e3^T`, so the third row of `W_+` is `(1,0)` and
`y M_33 -> σ_11 > 0`, `M e3/M_33 -> W_+ (1, σ_12/σ_11)^T = N(P_+)(e3 + κ(a_+^1 e4 + a_+^2 e5))` with `κ = σ_12/σ_11`. Now `e3 + κ(a^1 e4 + a^2 e5) = exp(κ(-a^2 T1 + a^1 T2)) e3` because the vector
`(-a^2,a^1)` is annihilated by `a`, and the same exponential fixes `a^1 e4 + a^2 e5`. So the potentials have finite limits `P_+'` with `N(P_+') = N(P_+) exp(κ(-a_+^2 T1 + a_+^1 T2))`, and `span W(P_+',a_+) = span W_+`.
Then `y Dg(lam) = y N^-1 M N^-T` converges to `diag(0,t,C,0,0)` with `C = k a_+ a_+^T`, `t = σ_11`, `k = det σ/σ_11`, and exactly as in Lemma 4 `lam -> (k/t) n n^T`. So the curve is a solution with rod `a_+` at `x = 1`, and
`L_+ = 16 t k = 16 det σ`. The end `x = -1` is the same. If `σ_12 = 0` then `P_+' = P_+`.

The charges are the given ones. For `S^3` and lenses, `a_+.nu(1) = 0` means that `nu(1)` is parallel to `(-a_+^2,a_+^1)`, so the two exponentials of `T` commute, only `nu(1)` along this direction
changes, and `mu(1)`, `zeta(1)` do not. The same holds at `x = -1`. For the ring we take `σ_12 = 0`, so nothing changes at `x = 1`, and at `x = -1` we have `nu_1(-1) = 0`, `a_- = (1,0)`, and only `nu_2(-1)`
changes. So the canonical gauge and all charges are kept.

All solutions arise in this way. By Lemma 4 every solution has `S_+ = W(P_+,a_+) diag(t,k) W(P_+,a_+)^T` with its own end data, and the `-2`-eigenspace is `span W(P_-,a_-)`. So Proposition 8 applies with
`σ = diag(t,k)`. ∎

## 6. Theorem 4

Let `R` be in **g** and let `δ_R log|B|` be the derivative of `log|B|` when `W_+` is replaced by `e^{εR} W_+` and `Wt` is kept. By Jacobi's formula and `W_+^T eta W_- = 1`,
`δ_R log|B| = tr( (R W_+)^T eta W_- ) = tr(R P_+)`, where `P_+ = W_+ W_-^T eta` is the projector on the `2`-eigenspace of `H`, and `P_- = W_- W_+^T eta`. As `R` preserves `eta`, `tr(R P_-) = -tr(R P_+)`. Since `H = 2(P_+ - P_-)`,

    tr(H R) = 4 δ_R log|B| .                                                                                       (7)

Now `d/dzeta_i N = Z_i N` and `d/dmu N = X N`, so for `R = Z_i`, `X` the right side is `4 d log|B|/dzeta_i(1)`, `4 d log|B|/dmu(1)`. For the left side, `H = M_s M^-1 = N( ω + Dg_s Dg^-1 + Dg ω^T Dg^-1 )N^-1` with
`ω = N^-1 N_s` from (2). Also `N^-1 Z_i N = Z_i` and `N^-1 X N = X - 3 nu_1 Z1 - 3 nu_2 Z2`. In the trace only `Dg ω^T Dg^-1` contributes, because the products of `Z_i`, `X` with `ω` and with the block diagonal
`Dg_s Dg^-1` have zero trace. The exact identities `tr(Dg Z_j^T Dg^-1 Z_i) = 2 lam^{ij}/tau`, `tr(Dg X^T Dg^-1 X) = 6/tau`, all other mixed traces being 0 (`verify.py`), give

    tr(H Z_i) = 2 lam^{ij} Theta_j(∂_s)/tau = 2 b^i,      tr(H X) = 6 U(∂_s)/tau - 6 nu_i b^i = 6 a/sqrt3 .

Here we used `b^i = Xi lam^{ij} Theta_j(∂_x)`, `(a - psi.b)/Xi = Ups(∂_x)` [AKK, (3.35), (3.36)], `Xi tau = 1-x^2` and `∂_s = (1-x^2) ∂_x`. So `b^i = 2 d log|B|/dzeta_i(1)` and
`a = (2/sqrt3) d log|B|/dmu(1) = 2 d log|B|/dchi(1)`, because `chi = sqrt3 mu`. ∎

For the canonical gauge on `S^3` this gives `b^1 = 2 (pi/4) J_2/F` and `b^2 = 2 (pi/4) J_1/F`, and in general `b^i` is `pi/2` times `d log|F|/dJ_i`.                          (8)

## 7. Theorem 5

**Lemma 9.** Under `nu -> nu + c`, with `w_c = c_1 nu_2 - c_2 nu_1`, the forms `U`, `Theta_i` are unchanged if

    mu -> mu - w_c,       zeta_i -> zeta_i + 3 c_i mu - (nu_i + 2 c_i) w_c,                                         (9)

and this is left multiplication `N -> exp(c_1 T1 + c_2 T2) N`. So `B` is unchanged.

*Proof.* The identity `exp(c.T) N(nu,mu,zeta) = N(new values)` is checked exactly (`verify.py`). Left multiplication by a constant does not change `N^-1 dN`, so (2) gives the first statement.
`exp(c.T)` preserves `eta`, so `W_+^T eta W_-` is unchanged. ∎

*Proof of Theorem 5.* Shift by `c = -(nu(1)+nu(-1))/2`. The new charges depend only on differences of end values of functions that do not see the original gauge, so they are shift invariant. With
`δ = (nu(1)-nu(-1))/2`, `α = a_+.δ`, `β = a_-.δ`, `P_+ = (δ, X, j)`, `P_- = (-δ,0,0)`, the exact polynomial identity (`verify.py`) is

    B = p X^3 + 3 α β X^2 + (a_+.j)(a_-.j) - (3 p X + 8 α β)(δ_1 j_2 - δ_2 j_1).

Insert `δ = -y/sqrt3` and the units of Proposition 6. ∎

For a ring `u_+ = u_- = -D/2`, `p = 0`, and (1) reads `F = J^_1^2 + D^2 Q^^2/12 - pi D^3 J^_2/(12 sqrt3) - (pi D^2/(6 sqrt3)) y^2 J^_1`.

## 8. Theorem 6

Let a horizon without conical singularities be given. Scale it to `A_H = 8 pi^2`, shift `psi` to the canonical gauge and set `chi(-1) = zeta(-1) = 0`. By Lemma 4, `S_+ = W(P_+,a_+) diag(t,k) W(P_+,a_+)^T` with
`t k = 1/16` and `k/t = lam_22(1)` since `n = (0,1)`. So `t`, `k` are fixed by `lam_22(1)`. The end data are `P_+ = (0, nu_2(1), X, j)` for `S^3` and lenses, `P_+ = (d, 0, X, j)` for the ring. The plane `span W(P_-,a_-)` does not
depend on the free component of `nu(-1)` by the exponential argument in the proof of Theorem 3. So by Proposition 8 the solution is determined by the listed data. Conversely, for listed data with `|F| = pi^2`,
Theorem 3 with `σ = diag(t,k)`, `t k = 1/16`, gives a solution with `L_+ = 1`, hence `L_- = 1`, with these charges and with the prescribed `psi^2(1)`, `lam_22(1)`. By Theorem 2 it is smooth. Undoing the scaling, where
`|F| = pi^2 L^6` fixes `L`, gives the bijection for all areas.

Every listed number is an invariant of the horizon with its labelled torus action, so different data give different horizons up to relabelling of the torus and orientation, a countable group. So the count of five parameters
has no hidden redundancy. (The check in `verify.py` also shows this numerically: five parameters move the metric at two values of `x` with nonzero Jacobian.)

*Components.* Lens case, `p != 0`: `F = 0` is the graph of a continuous function `Q = f(J_1,J_2)`, so `{F != 0}` has two components. Ring: for `D != 0`, `F = 0` is the graph of a continuous function
`J_2 = f(Q,J_1,D)`. For `D = 0`, `F = J_1^2`. So `{F < 0}` lies in `D != 0` and has two components, `D > 0` and `D < 0`. The set `{F > 0}` has one connected part for each sign of `D`, and both have the points `D = 0`, `J_1 != 0`
in their closure. As `{F > 0}` is open, it is connected. Total three. ∎

## 9. Remarks

1. *Charges and orientation.* For the orientation `(v,r,x,phi^1,phi^2)`, `∂_x chi` is the `x phi^1 phi^2` component of `*F + A∧F/sqrt3`, and `∂_x zeta^i` is the one of
   `*dη_i + A(η_i)(*F + 2A∧F/(3 sqrt3))`, for `A = a r dv - psi^i(dphi^i + b^i r dv)`. This is the orientation in which the second field equation holds with the stated sign. `verify.py` checks both facts from the 5D metric.
   This matters because F contains `Q^3`.
2. *Test of the field equations.* `verify.py` inserts exact solutions (6) into the full 5D equations, with a program that uses only the metric and `F`. All components vanish exactly.
3. *Published examples.* The three-parameter family (4.21) of arXiv:2606.26263 is recovered from its charges and the two moduli to more than 35 digits.
4. *What is not claimed.* Which of these horizons belong to asymptotically flat black holes is not addressed. The field equations are used in the reduced form of [AKK, Section 3], which assumes the `U(1)^2` symmetry and
   the near-horizon form of the metric. A cosmological constant is not covered.
"""
open(p,'w').write(s)
E
python3 -I scripts/edit1.py; grep -n ";" out/proof.md | head; wc out/proof.md; date -u
````

### TOOL RESULT  2026-12-25T02:36:51

````
247:`-S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj q_k × p_l`, that is `S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj z_lk`. For the standard pair `(e3,e4;f_1,f_2)` the four products span `V0` and
  327  5625 29850 out/proof.md
Fri Dec 25 02:36:51 UTC 2026
````

### TOOL CALL Bash  2026-12-25T02:37:56

````
command:
cd /WORK; cat > scripts/edit2.py <<'E'
p='/WORK/out/proof.md'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,(a[:60],s.count(a)); 
    if n==1: assert s.count(a)==1,(a[:60],s.count(a))
    s=s.replace(a,b)
r("solutions are given by formula (6) below, with a free positive 2x2 matrix `sigma`, and `L_+ = 16 det sigma`.","solutions are given by formula (6) below, with a positive 2x2 matrix `σ`, free for `S^3` and `L(p,q)` and diagonal for the ring, and `L_+ = 16 det σ`.")
r("where F is regarded as a function of the end values\nof the potentials (formula (8), all gauges).","where `F = (pi^2/16) B` is regarded as a function of the end values\nof the potentials, with `B` the determinant defined in Section 3 (any gauge).")
r("(e3,e4;f_1,f_2)","`(e3,e4)`, `(f_1,f_2)`".replace("`(e3,e4)`, `(f_1,f_2)`","(e3,e4),(f_1,f_2)"))
r("with the spectral projectors `P_a` of `H`, and `P_a^T eta = eta P_{-a}`.","with the spectral projectors `Pr_a` of `H` (`a = +,0,-` for the eigenvalues 2, 0, -2), and `Pr_a^T eta = eta Pr_{-a}`.")
r("`S_a = P_a S_a P_a^T`","`S_a = Pr_a S_a Pr_a^T`")
r("The right side is `P_0 eta^-1`, so\n`S_0 = S_0 eta P_0 eta^-1 =","The right side is `Pr_0 eta^-1`, so\n`S_0 = S_0 eta Pr_0 eta^-1 =")
r("= tr(R P_+)`, where `P_+ = W_+ W_-^T eta` is the projector on the `2`-eigenspace of `H`, and `P_- = W_- W_+^T eta`. As `R` preserves `eta`, `tr(R P_-) = -tr(R P_+)`. Since `H = 2(P_+ - P_-)`,",
  "= tr(R Pr_+)`, where `Pr_+ = W_+ W_-^T eta` is the projector on the `2`-eigenspace of `H`, and `Pr_- = W_- W_+^T eta`. As `R` preserves `eta`, `tr(R Pr_-) = -tr(R Pr_+)`. Since `H = 2(Pr_+ - Pr_-)`,")
r("itself, because `H^T eta = -eta H`. The ranges of `S_+`, `S_0`, `S_-` are these eigenspaces. So in `M eta M eta M` the coefficient of `e^{2s}` coming from `S_+` is\n`S_+ eta S_- eta S_+ = S_+`, since all other products with leftmost and rightmost range in the `2`-eigenspace vanish.",
  "itself, because `H^T eta = -eta H`. The matrices `S_a`, `a = +,0,-`, are symmetric with range in the eigenspace of `H` for `2, 0, -2`. So `S_a eta S_b = 0` unless `b = -a`, and the only products `S_a eta S_b eta S_c`\nthat do not vanish have `(b,c) = (-a,a)`. Comparison of the coefficients of `e^{2s}` gives `S_+ eta S_- eta S_+ = S_+`.")
r("For other rods with `p != 0`, change the basis of the\ntorus by the block matrices of Section 1 (`B` is invariant under `W -> gW`), or use Theorem 5. ∎","For arbitrary rods with `p != 0` the canonical gauge means `nu(1) = r(-a_+^2, a_+^1)`, `nu(-1) = s'(-a_-^2, a_-^1)`,\nand the identity is `B = (a_+.j)(a_-.j) + p X^3` (`verify.py`). ∎")
r("and for the others the component along `u_+` or `u_-`, where `a_+-.u_+- = 0`.","and for the others the component of `psi(+-1)` along `(-a_+-^2, a_+-^1)`.")
r("the block matrix\nof Section 1 with `-A^T` replaced by its group version maps","the element `diag(A, 1/det A, A^-T, det A, 1)` of `G` with `A = A'^-T` maps")
r("Shift by `c = -(nu(1)+nu(-1))/2`. The new charges depend only on differences of end values of functions that do not see the original gauge, so they are shift invariant. With",
  "Shift by `c = -(nu(1)+nu(-1))/2`. By Lemma 1(e), `exp(c.T) exp(c'.T) = exp(m0 X + z0.Z) exp((c+c').T)` for some constants `m0`, `z0`. So two shifts act like their sum followed by the addition of constants to\n`mu` and `zeta`, which does not change the charges. Hence the charges after centring do not depend on the gauge we started from (and the same holds for the canonical gauge). With")
r("It is continuous on a set homeomorphic to `R^8`. By Lemma 1(c) `O` is a manifold of dimension 14 - 6 = 8, connected because `G` is, so the image is open by invariance of domain.",
  "Give `O` the topology of `G/K`, `K` the stabilizer of `D0`. By Lemma 1(c) this is a manifold of dimension 14 - 6 = 8, connected because `G` is. The map lifts to `g = N exp g(A)`, so it is a continuous injection\nof a set homeomorphic to `R^8` into `O`, and its image is open by invariance of domain.")
r("`Xi` is analytic with `Xi(1) = 4t > 0`, and `a - psi^i b^i` is analytic.","`Xi` is analytic with `Xi(1) = 4t > 0`, `a - psi^i b^i` is analytic, and the terms with `b^i` are contractions of the smooth horizon metric with the smooth vector field `b^i ∂_i`.")
r("This is (3).","This is (3), where `k` denotes the factor in `C`.")
open(p,'w').write(s)
p='/WORK/out/verify.py'; s=open(p).read()
r("""    # conversion to Q, J, D
""","""    a = sp.symbols('a1 a2'); b = sp.symbols('b1 b2')
    GE = Bpair((-r*a[1], r*a[0], X, j1, j2), a, (-s_*b[1], s_*b[0], 0, 0, 0), b)
    check(1, "arbitrary rods, canonical gauge: B = (a+.j)(a-.j) + det(a+,a-) X^3", sp.expand(GE - (a[0]*j1 + a[1]*j2)*(b[0]*j1 + b[1]*j2) - (a[0]*b[1] - a[1]*b[0])*X**3) == 0)
    # conversion to Q, J, D
""")
r("""    check(3, "the grade zero part acts on span(e3,e4) as the full gl(2)", ok)
""","""    rot = sp.simplify((sp.pi*gl2(0, 1, -1, 0)).exp())
    ok &= rot == sp.diag(-1, -1, 1, -1, -1, 1, 1)
    check(3, "the grade zero part acts on span(e3,e4) as the full gl(2), and exp(pi g(e12-e21)) flips one axis", ok)
""")
r("""    # Maurer-Cartan form and target metric
""","""    check(3, "commutators [T1,T2]=-2X, [Ti,X]=3Zi, Z central", comm(T1, T2) == -2*XX and comm(T1, XX) == 3*Z1 and comm(T2, XX) == 3*Z2 and
          all(comm(z, y).is_zero_matrix for z in (Z1, Z2) for y in LOW))
    # Maurer-Cartan form and target metric
""")
open(p,'w').write(s)
E
python3 -I scripts/edit2.py && cd out && (time python3 -I verify.py) > ../runs/v5.log 2>&1; grep -n "FAIL\|Error\|CLAIM\|real" ../runs/v5.log; grep -n ";" proof.md; grep -n "P_a\b\|Pr_" proof.md | wc -l
````

### TOOL RESULT  2026-12-25T02:38:27

````
145:CLAIM 1: PASS  (23 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
146:CLAIM 2: PASS  (27 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
147:CLAIM 3: PASS  (24 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
148:CLAIM 4: PASS  (36 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
149:CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
150:CLAIM 6: PASS  (24 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
153:real	0m31.186s
4
````

### TOOL CALL Bash  2026-12-25T02:38:37

````
command:
cd /WORK/out; python3 - <<'E'
import re
s=open('proof.md').read()
s=s.replace('Q^^','Qc^').replace('J^_','Jc_'); s=re.sub(r'Q\^(?![0-9])','Qc',s)
a="`J_1 = 0` (in this second case the statement does not depend on the gauge)."
assert a in s.replace('\n',' ') or a in s
s=s.replace(a,"`J_1 = 0`. In the ring example\nthe gauge `psi^1 = 0` at the poles is regular on the whole horizon, and `J_1` does not change under the remaining shifts of `psi^2`.")
open('proof.md','w').write(s)
E
grep -n "Qc\|Jc_" proof.md | cut -c1-170; sed -n 196,232p proof.md; date -u
````

### TOOL RESULT  2026-12-25T02:38:37

````
59:**Theorem 5 (all gauges, all rods).** Put `y = (psi(1) - psi(-1))/2`, `u_+- = a_+-.y`, and let `Qc`, `Jc_i` be the charges in the centred gauge
62:    F = Jc_+ Jc_- + 4 p Qc^3/(3 sqrt3 pi) + u_+ u_- Qc^2/3 + ( p Qc + 2 pi u_+ u_-/(3 sqrt3) ) ( y^1 Jc_2 - y^2 Jc_1 ).       (1)
304:For a ring `u_+ = u_- = -D/2`, `p = 0`, and (1) reads `F = Jc_1^2 + D^2 Qc^2/12 - pi D^3 Jc_2/(12 sqrt3) - (pi D^2/(6 sqrt3)) y^2 Jc_1`.
*Smoothness.* Let `L_+ = 1`. The function `y = (1-x)/(1+x)` is analytic in `x` near 1, so by the proof of Lemma 4 all fields are analytic in `x` up to `x = 1`. Complete the primitive vector
`a_+` to a basis `(a_+, c)` of `Z^2`, with angles `(α, β)` of period `2 pi`, and let `R^2 = 1 - x`. By Lemma 4, `tau = tau_1 R^2 (1+O(R^2))`, `a_+^T lam a_+ = l_1 R^2 (1+O(R^2))`,
`a_+^T lam c = R^2 × (analytic in R^2)` and `c^T lam c > 0`. So the metric is

    4 dR^2/tau_1 (1+O(R^2)) + l_1 R^2 (1+O(R^2)) dα^2 + 2 R^2 (analytic) dα dβ + (positive analytic) dβ^2 .

A metric `f(R^2) dR^2 + h(R^2) R^2 dα^2` with `f, h` smooth and positive is smooth in the Cartesian coordinates `R cos α`, `R sin α` if and only if `f(0) = h(0)`. Also `R^2 dα` is a smooth 1-form there.
So the metric is smooth if and only if `4/tau_1 = l_1`. And `L_+ = 4R^4/(tau_1 l_1 R^4) = 4/(tau_1 l_1)` in the limit. In the general case `f(0)/h(0) = 4/(tau_1 l_1) = L_+`. So `L_+ = 1` is exactly smoothness.
The Maxwell field on the horizon is `-dpsi^i ∧ dphi^i`. Its potential in a gauge with `a_+.psi(1) = 0` is `-(a_+.psi) dα - (c.psi) dβ`, where `a_+.psi = R^2 × (analytic)`, so it is smooth.
`Xi` is analytic with `Xi(1) = 4t > 0`, `a - psi^i b^i` is analytic, and the terms with `b^i` are contractions of the smooth horizon metric with the smooth vector field `b^i ∂_i`. So the full near-horizon geometry is smooth at `x = 1`. The other end is the same.

*Area.* If the lengths are multiplied by `L`, then `lam -> L^2 lam`, `psi -> L psi`, `chi -> L^2 chi`, `zeta -> L^3 zeta`, so `Q, J, D` scale with weights 2, 3, 1 and `F -> L^6 F`, while `A_H -> L^3 A_H`.
A smooth horizon has `A_H = 8 pi^2 L^3` with `|F| = pi^2 L^6`, so `A_H = 8 pi sqrt|F|`. ∎

## 5. Theorem 3

Let rods and end data `P_+`, `P_-` with `B != 0` be given. Put `W_+ = W(P_+,a_+)`, `Wt = W(P_-,a_-)`, `W_- = Wt (W_+^T eta Wt)^-1`, so that `W_+^T eta W_- = 1`.
Let `p_i`, `q_i` be the columns of `W_+`, `W_-`, and `z_ij = p_i × q_j`.

**Lemma 7.** There is `g` in `G` with `g e3 = p_1`, `g e4 = p_2`, `g(-e6) = q_1`, `g(-e1) = q_2`.

*Proof.* Both planes `span W_+` and `span Wt` have the form `h span(e3,e4)` with `h` in `G`: a rod `a` is `A'e_1` for some `A'` in `GL(2)` with positive determinant, and the element `diag(A, 1/det A, A^-T, det A, 1)` of `G` with `A = A'^-T` maps `span(e3,e4)` to `span(e3, a^1 e4 + a^2 e5)`. Apply `h^-1` for the first plane. We may assume that the first plane is
`Π = span(e3,e4)`. Call the second plane `Π'`. It is `eta`-isotropic, `x × y = 0` on it by Lemma 1(f), and `eta` pairs it nondegenerately with `Π`.

Let `E = g(diag(-1,0)) = diag(-1,0,1,1,0,-1,0)`. It lies in **g**. Its eigenspaces are `Π` (value 1), `V0 = span(e2,e5,e7)` (value 0) and `span(e6,e1)` (value -1), and **g** splits into
eigenspaces `g_d` of `ad E`, `d = -2,...,2`, of dimensions 1, 4, 4, 4, 1. Write `f_1 = -e6`, `f_2 = -e1`, so `eta(e3,f_1) = eta(e4,f_2) = 1` and the other two pairings vanish.
Choose the basis `y_1, y_2` of `Π'` dual to `e3, e4`. Then `y_i = f_i + v_i + (element of Π)` with `v_i` in `V0`. The component of `y_1 × y_2 = 0` of `E`-value -1 is
`f_1 × v_2 + v_1 × f_2 = 0`. The solutions `(v_1,v_2)` of this linear equation form a space of dimension 4, equal to `{(Y f_1, Y f_2) : Y in g_1}` (`verify.py`, exact linear algebra).
So there is `Y` in `g_1` with `Y f_i = v_i`, and `e^{-Y} y_i = f_i + r_i` with `r_i` in `Π`, because `Y` raises the value by 1. Isotropy gives `eta(f_i, r_j) + eta(f_j, r_i) = 0`, so
`r_1 = ρ e4`, `r_2 = -ρ e3`. The space `g_2` is spanned by one `Y_2` with `Y_2 f_1 = κ e4`, `Y_2 f_2
[... 929 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:39:05

````
command:
cd /WORK; 
for s in 11 12 13 14 15 16 17 18; do OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1 & done; wait; grep -h "^(" runs/t5_1[1-8].log | sort | uniq -c; grep -l Error runs/t5_1[1-8].log
cat > out/README.md <<'E'
# Balancing conditions for biaxial near-horizon geometries of 5D minimal supergravity

**Answer.** Fix the rod vectors `a_+`, `a_-` and put `J_+ = a_+.J`, `J_- = a_-.J`, `p = det(a_+,a_-)`. Both axis limits equal 1 in the same solution if and only if

    |F| = pi^2     (with A_H = 8 pi^2),    that is   A_H = 8 pi sqrt|F|   in general units,

together with the translation of `artanh(x)` that makes the limit at `x = 1` equal to 1. This translation does not change the charges. Here

| horizon | F |
|---|---|
| `S^3` | `J_1 J_2 + 4 Q^3/(3 sqrt3 pi)` |
| `L(p,q)`, `a_+ = (1,0)`, `a_- = (q,p)` | `J_1 (q J_1 + p J_2) + 4 p Q^3/(3 sqrt3 pi)` |
| ring, `a_+ = a_- = (1,0)` | `J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3)` |

The charges are those of arXiv:1812.08285, (3.42) to (3.44), in the gauge `a_+.psi(1) = 0`, `a_-.psi(-1) = 0` for `S^3` and `L(p,q)`, and `psi^1(-1) = 0`, `psi^2(1) = 0` for the ring.
Formula (1) in `proof.md` covers every gauge and all rod vectors at once. The condition `|F| = pi^2` alone gives product 1 of the two limits. The translation is needed to make each of them 1.

## Claims

1. Every solution, with or without conical defects, satisfies `L_+ L_- = (pi^2/F)^2`.
2. For given charges both limits are 1 in the same solution if and only if `|F| = pi^2`, after the translation above. The geometry is then smooth at both poles. In general units `A_H = 8 pi sqrt|F|`.
3. Solutions exist if and only if `F != 0`, and all of them are given by one explicit formula, rational in `x`. So the existence statement in Theorem 2.1 of arXiv:1812.08285 needs the hypothesis `F != 0`.
   Example without solution: `S^3` with `Q = 0`, `J_1 = 0`.
4. The explicit solutions satisfy the full 5D field equations, and the constants are `b^i = 2 d log|F|/dzeta^i(1)`, `a = 2 d log|F|/dchi(1)`.
5. One formula for F, invariant under constant shifts of the gauge potential, covers all rod vectors.
6. Smooth horizons form exactly five-parameter families in each topology. They are labelled by the charges with `F != 0` and by the moduli `(psi^2(1), lam_22(1))` for `S^3` and `L(p,q)`, or `lam_22(1)` for the ring.

## Reproduce

    python3 -I verify.py

It needs sympy and mpmath, takes about half a minute on one core, and prints one line `CLAIM n: PASS` per claim. The output of a run is in `check_output.txt`. The proof is in `proof.md`.
The program checks the finite algebra of the proof exactly, builds 40 exact rational solutions, evaluates both limits exactly, and inserts the solutions into the 5D Einstein and Maxwell-Chern-Simons
equations with separate code. It has negative controls for claims 2, 3, 4 and 6. The logical steps (Lemma 4, uniqueness, smoothness, bijection) are proved in `proof.md`, not by the program.

## What is known and what is new

- F itself is known. `S^3`: arXiv:1712.01764, Theorem 2.1, and explicit families in arXiv:2606.26263. Vacuum: arXiv:1110.5814. Rings with `Q = 0`: arXiv:1712.01764, Theorem 2.2, for one family, and a conjecture in
  arXiv:1104.2260, (127). Rings with all charges: heuristic in hep-th/0505152. It is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602. General lenses follow from a general `S^3` law by the universal cover.
- The closest earlier result is arXiv:1712.01764, Theorems 2.1 to 2.3.
- New: the condition as a theorem for all solutions in all topologies, including rings with `Q`, `D` and both spins, its sufficiency and the role of the translation, the obstruction `F = 0`, all solutions in closed form,
  the constants `a`, `b^i`, the formula for all gauges, and the exact count of five parameters. arXiv:2606.26263 proves "at most five" for spherical horizons and calls it "still non-trivial to verify" that five are attained.
  arXiv:1104.2260 says of the ring case "we did not quite achieve an explicit classification".

## What stays open

Nothing in the question as stated. Not addressed: which of these horizons occur in asymptotically flat black holes, and horizons with a cosmological constant.
The reduction of the field equations to a harmonic map is taken from arXiv:1812.08285, Section 3, and tested on the exact solutions.
E
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/2606.26263 (Colling, Liu). Now also Sections 3.4 and 6, eqs. (4.21), (4.22). Upper bound of five parameters, the statement that attainment is still to be verified, and the explicit family used as an external test.
- https://arxiv.org/abs/1104.2260 (Kunduri, Lucietti). Now also Section 4 and all of Section 5. Functional form with unsolved algebraic constraints, statement on the missing classification for rings, charge formula (64).
- https://arxiv.org/abs/1812.08285 (Alaee, Khuri, Kunduri). Now also Section 4.1 and the start of 4.2. Asymptotics (4.1) to (4.4) and the existence argument.
- https://arxiv.org/abs/1701.09096 (Cross ratios on boundaries of symmetric spaces and Euclidean buildings). Preliminaries on opposite simplices. General fact that boundary points joined by a geodesic are the opposite ones. Cited for credit, not used in the proof.
E
cat >> out/log.md <<'E'
- 2026-12-25 02:20 UTC. Second session. Public issue search: 0 issues. Read the plan and the prior-work search.
- 2026-12-25 02:33 UTC. Between 02:22 and 02:33: rescaled the algebra to integer matrices, found the closed form of all solutions with a free positive 2x2 matrix, the formula for F in all gauges and the closed form of a and b^i. The solutions pass the full 5D field equations exactly. First full run of the checker had failures in claims 4 and 6. Cause: two faulty checks (vacuum solutions are Ricci flat, so a test for nonzero Ricci tensor cannot hold, and the five numbers used for the Jacobian were dependent). Both checks were corrected, no claim changed.
- 2026-12-25 02:33 UTC. Rebuilt the published S^3 family of arXiv:2606.26263 from its charges and moduli, error below 1e-35.
- 2026-12-25 02:34 UTC. Checked the sign of Q against the orientation of the Chern-Simons term from the 5D metric. Repeated the literature search (four searches, among them one aimed at personal pages and Zenodo). No earlier general theorem found. Public issue search: 0 issues.
- 2026-12-25 02:38 UTC. Proof written and reviewed. Corrections in review: for the ring the free matrix must be diagonal to keep the canonical gauge, general rods got their own identity, and the example with D = 0 needs psi^1 = 0 at the poles.
E
wc -c out/*; grep -n ";" out/README.md out/log.md out/sources.md | head
````

### TOOL CALL Bash  2026-12-25T02:39:06

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-4324 | tail -2; sed -n 60,82p out/proof.md; sed -n 236,275p out/proof.md
````

### TOOL RESULT  2026-12-25T02:39:08

````
[1]   Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
[3]   Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
[4]   Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
[5]   Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
[6]   Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
[7]-  Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
[8]+  Done                    OMP_NUM_THREADS=1 python3 -I scripts/t5.py $s > runs/t5_$s.log 2>&1
     32 (True, [True, False]) control (False, [False, False])
   4143 out/README.md
wc: out/__pycache__: Is a directory
      0 out/__pycache__
   2639 out/log.md
  30652 out/proof.md
   2600 out/sources.md
  34429 out/verify.py
  74463 total
````

### TOOL RESULT  2026-12-25T02:39:09

````
0 issue(s) name PC-4324
`psi(1) = -psi(-1)`. They are invariant under constant shifts of `psi`, and

    F = Jc_+ Jc_- + 4 p Qc^3/(3 sqrt3 pi) + u_+ u_- Qc^2/3 + ( p Qc + 2 pi u_+ u_-/(3 sqrt3) ) ( y^1 Jc_2 - y^2 Jc_1 ).       (1)

**Theorem 6 (classification).** Take `a_+ = (1,0)`. Horizons without conical singularities, of any area, modulo constant shifts of the
potentials, are in bijection with

- `{(Q,J_1,J_2) : F != 0} x {(psi^2(1), lam_22(1)) in R x (0,inf)}` for `S^3` and each `L(p,q)`,
- `{(Q,J_1,J_2,D) : F != 0} x {lam_22(1) in (0,inf)}` for the ring.

So there are exactly five parameters in each topology. The set `{F != 0}` has two connected components for `S^3` and `L(p,q)`, and three for the ring.

### Relation to earlier work

- The polynomial F itself is not new. For `S^3` it is the area law of Alaee, Khuri and Kunduri, arXiv:1712.01764, Theorem 2.1, and also
  Colling and Liu, arXiv:2606.26263, (4.23), (4.27) for explicit families. In vacuum the limits are in Hollands, arXiv:1110.5814, (3.38), (3.39).
  General lenses follow from `S^3` by the universal cover once the `S^3` law is known for all solutions. For `Q = 0` rings the formula is
  proved for the boosted Kerr string in arXiv:1712.01764, Theorem 2.2, and conjectured in general in Kunduri and Lucietti,
  arXiv:1104.2260, (127). With all ring charges the entropy appears on heuristic grounds in hep-th/0505152, (11) to (14), and for an explicit family in
  arXiv:0803.1801, (19). In all cases F is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602, (8.8), (8.21).
- arXiv:1104.2260, Section 4, gives the functional form of the fields with constants that must obey a set of algebraic constraints, left unsolved there
  ("we did not quite achieve an explicit classification"). arXiv:2606.26263, Section 3.4, shows that a spherical family has at most five parameters and
  says that it is "still non-trivial to verify" whether five are attained.

    M(x) = (1+x)/(1-x) W_+ σ W_+^T + S_0 + (1-x)/(1+x) W_- σ^-1 W_-^T,                                                 (6)

and the fields are read off from `M` by `1/tau = M_33`, `N e3 = M e3/M_33` (Lemma 2(c)) and `lam^-1 = (M_{3+i,3+j}) - (1/tau) m m^T`, `m = (nu_2,-nu_1)`.

*Proof.* Existence. The curve `Dg(s) = diag(e^{-2s},1,e^{2s},e^{2s},1,e^{-2s},1/2) = e^{2sE} D0` satisfies the conditions of Lemma 3, since `tr (2E)^2 = 16`. Choose a real matrix `R` with
`R R^T = σ`. Lemma 7 applied to the pair `W_+ R`, `W_- R^-T` (planes unchanged, still dual, and the proof allows any basis of the first plane) gives `g` in `G`. Then `g Dg(s) g^T` is a solution curve with
`S_+ = W_+ R R^T W_+^T`.

Uniqueness and formula. Let `M` be a curve as in the statement. As in Proposition 5, `S_a = Pr_a S_a Pr_a^T` with the spectral projectors `Pr_a` of `H` (`a = +,0,-` for the eigenvalues 2, 0, -2), and `Pr_a^T eta = eta Pr_{-a}`.
So `S_- = W_- σ' W_-^T`, and `S_+ eta S_- eta S_+ = S_+` gives `σ' = σ^-1`. Hence `S_+ eta q_j = sum_l σ_lj p_l` and `S_- eta p_i = sum_k (σ^-1)_ki q_k`, while
`S_0 eta`, `S_- eta` kill `q_j` and `S_0 eta`, `S_+ eta` kill `p_i`. The map `A = -M eta = g(-D0 eta)g^-1` for some `g` in `G`, so `A(x × y) = Ax × Ay` by Lemma 1. For `z_ij = p_i × q_j` this reads
`-S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj q_k × p_l`, that is `S_0 eta z_ij = sum_{kl} (σ^-1)_ki σ_lj z_lk`. For the standard pair `(e3,e4),(f_1,f_2)` the four products span `V0` and
`sum_{ij} z_ij z_ji^T = eta^-1 - sum_i (p_i q_i^T + q_i p_i^T)`, the inverse form on `V0` (`verify.py`). Both facts are carried to our pair by `g` of Lemma 7. The right side is `Pr_0 eta^-1`, so
`S_0 = S_0 eta Pr_0 eta^-1 = sum_{ij} (S_0 eta z_ij) z_ji^T`, which is (5). ∎

*Proof of Theorem 3.* If `F = 0`, then `B = 0`, and no solution exists by Proposition 5. Let `F != 0`. Take `chi(-1) = zeta(-1) = 0`, as in Proposition 6, and let `P_+`, `P_-` be end data in the canonical gauge
with the given charges, with the components of `psi(+-1)` that the gauge leaves free set to any value
[... 2671 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:39:34

````
command:
cd /WORK; ls out/__pycache__ && rm -r out/__pycache__
python3 - <<'E'
import json
p='out/proof.md'; s=open(p).read()
a="3. *Published examples.* The three-parameter family (4.21) of arXiv:2606.26263 is recovered from its charges and the two moduli to more than 35 digits."
assert a in s
s=s.replace(a,a[:-1]+".\n   (In the last term of (4.21a) we read `Gamma` instead of `Gamma^2`, as the symmetry between the two angles and the constancy of `gamma_yy det lam` require.)".replace("..","."))
open(p,'w').write(s)
r={
[setup field],"claim":"full solution",
"title":"Both cone limits are 1 iff |F(Q,J,D)|=pi^2, with F explicit for S^3, L(p,q), ring; none exist if F=0",
"open_part":"The whole question: explicit conditions on Q, J_1, J_2 and D that enforce both axis limits in the same solution, for S^3, S^1 x S^2 and L(p,q). The posing paper says after its Theorem 2.1 that \"a proper balancing of angular momentum and charges should alleviate this type of irregularity\" and gives no condition.",
"builds_on":"None",
"result":"Let a_+ and a_- be the rod vectors, J_+ = a_+.J, J_- = a_-.J and p = det(a_+,a_-). For S^3 and L(p,q) put $F = J_+ J_- + 4pQ^3/(3\\sqrt{3}\\pi)$. For the ring with a_+ = a_- = (1,0) put $F = J_1^2 - DQJ_1 + D^2Q^2/3 - \\pi D^3 J_2/(12\\sqrt{3})$. The charges are those of arXiv:1812.08285 in the gauge a_+.psi(1) = 0, a_-.psi(-1) = 0, and for the ring psi^1(-1) = 0, psi^2(1) = 0. One further formula covers all gauges and rods. Every solution, with or without conical defects, satisfies $L_+ L_- = (\\pi^2/F)^2$, and a translation of artanh(x) rescales the two limits by inverse factors without changing the charges. So both limits are 1 in the same solution if and only if $|F| = \\pi^2$, after that translation, and in general units $A_H = 8\\pi\\sqrt{|F|}$. Solutions exist if and only if F is not 0, which corrects the existence statement of Theorem 2.1 of that paper (S^3 with Q = J_1 = 0 has no solution), and all of them are given in closed form, rational in x. Smooth horizons form exactly five-parameter families in each topology, a count that arXiv:2606.26263 bounds by five for spherical horizons and leaves unverified.",
"checker_note":"verify.py checks the finite algebra of the proof exactly, evaluates both limits on 40 exact rational solutions, and inserts these into the full 5D Einstein and Maxwell-Chern-Simons equations with separate exact code. It has negative controls, rebuilds a published S^3 family from its charges and moduli, and runs in about half a minute.",
"sources":[
"Alaee, Khuri, Kunduri, arXiv:1812.08285, https://arxiv.org/abs/1812.08285, statement of the problem, reduced field equations, charges, Theorem 2.1",
"Alaee, Khuri, Kunduri, arXiv:1712.01764, https://arxiv.org/abs/1712.01764, Theorems 2.1 to 2.3, closest earlier result (area laws for special families)",
"Kunduri, Lucietti, arXiv:1104.2260, https://arxiv.org/abs/1104.2260, Sections 3.3, 4, 5, functional form of solutions, conjectured ring formula (127)",
"Colling, Liu, arXiv:2606.26263, https://arxiv.org/abs/2606.26263, Sections 3.4, 4.3, 4.4, 6, at most five parameters, explicit S^3 family used as an external test",
"Hollands, arXiv:1110.5814, https://arxiv.org/abs/1110.5814, eqs. (3.38), (3.39), vacuum axis limits",
"arXiv:1404.2602, https://arxiv.org/abs/1404.2602, eqs. (6.12), (8.8), (8.21), 4D entropy law with J^2 and the quartic invariant",
"Larsen, arXiv:hep-th/0505152, https://arxiv.org/abs/hep-th/0505152, eqs. (11) to (14), heuristic entropy of extremal rings",
"arXiv:0803.1801, https://arxiv.org/abs/0803.1801, eqs. (17), (19), entropy of an explicit charged dipole ring family",
"arXiv:1701.09096, https://arxiv.org/abs/1701.09096, preliminaries on opposite simplices, general principle, not used in the proof"],
"software":"Python 3.12.9, sympy 1.14.0, mpmath 1.4.1",
"notes":[
"Method: solutions are geodesics of G2(2)/SO(4). The leading coefficients at the two poles pair to a 2x2 determinant, which is an explicit polynomial in the end values of the potentials.",
"Hypotheses: U(1)^2 symmetric near-horizon form and the harmonic map reduction of arXiv:1812.08285, Section 3, with finite potentials and rank one metric at the poles. No bound on conical defects is needed.",
"The condition |F| = pi^2 alone fixes the product of the limits. The translation of artanh(x) is needed for each limit to be 1.",
"The ring charges depend on the gauge when D is not 0. The gauge is stated and a shift invariant formula is given.",
"Closest earlier result: arXiv:1712.01764, Theorems 2.1 to 2.3. The polynomial F is known in many cases and equals the 4D combination J^2 plus quartic invariant. General lenses follow from a general S^3 law by the universal cover.",
"New: the necessary and sufficient condition as a theorem for all solutions in all topologies, the obstruction F = 0, all solutions in closed form, the closed form of a and b^i, the formula in all gauges, the exact parameter count.",
"Open: nothing in the stated question. Which of these horizons occur in asymptotically flat black holes, and the case of a cosmological constant, are not addressed."],
[setup field]}
print(len(r['title']))
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
bad=[k for k,v in r.items() if ';' in json.dumps(v)]; print('semicolons',bad)
E
cd out; python3 -I verify.py > check_output.txt; echo exit $?; tail -8 check_output.txt; grep -c "\[ok\]" check_output.txt; grep -c "all 5D equations" check_output.txt; grep -n "notes_plan.md\|notes_statement.md\|notes_literature.md\|list_issues.py\|[setup file]\|user" *.md *.py *.json *.txt; grep -n ";" *.md; rm -rf __pycache__; ls; date -u
````

### TOOL RESULT  2026-12-25T02:40:05

````
verify.cpython-312.pyc
100
semicolons ['title']
exit 0

CLAIM 1: PASS  (23 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
CLAIM 2: PASS  (27 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
CLAIM 3: PASS  (24 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
CLAIM 4: PASS  (36 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
CLAIM 6: PASS  (24 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
time 31 s
139
34
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Fri Dec 25 02:40:05 UTC 2026
````

## ASSISTANT  2026-12-25T02:40:10

The checker output lists 34 solutions put through the 5D equations, not the 40 I wrote. I'll count exactly and correct the text, along with the semicolon in the title.

### TOOL CALL Bash  2026-12-25T02:40:15

````
command:
cd /WORK/out; echo generic $(grep -c "(1) .*L+ = 16 det" check_output.txt) balanced $(grep -c "both limits are exactly 1" check_output.txt) controls $(grep -c "(2) negative control" check_output.txt)
python3 - <<'E'
import json,re
n_g=len(re.findall(r'\(1\) .*L\+ = 16 det',open('check_output.txt').read())); t=open('check_output.txt').read()
n_b=t.count('both limits are exactly 1'); n_c=t.count('(2) negative control'); tot=n_g+n_b+n_c; m=n_g+n_b
s=open('README.md').read(); a="builds 40 exact rational solutions, evaluates both limits exactly, and inserts the solutions into the 5D Einstein"
assert a in s; s=s.replace(a,f"evaluates both limits exactly on {tot} rational solutions, and inserts {m} of them into the 5D Einstein"); open('README.md','w').write(s)
r=json.load(open('summary.json')); b="evaluates both limits on 40 exact rational solutions, and inserts these into"
assert b in r['checker_note']; r['checker_note']=r['checker_note'].replace(b,f"evaluates both limits on {tot} exact rational solutions, and inserts {m} of them into")
r['title']="Both cone limits are 1 iff |F(Q,J,D)|=pi^2, F explicit for S^3, L(p,q) and ring, no solution if F=0"
print(tot,m,len(r['title']),';' in json.dumps(r)); json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
echo "- $(date -u +'%F %H:%M') UTC. Final run of the checker: all six claims pass in 31 s. Public issue search repeated at the end: 0 issues. Deliverables complete." >> log.md
echo "- $(date -u +'%F %H:%M') UTC. DONE, deliverables complete in out/." >> ../notes.md
python3 -I /TOOLS/list_issues.py PC-4324 | tail -1; python3 -c "import json;print(json.load(open('summary.json'))['checker_note'])"; ls
````

### TOOL RESULT  2026-12-25T02:40:16

````
generic 14 balanced 20 controls 4
38 34 99 False
0 issue(s) name PC-4324
verify.py checks the finite algebra of the proof exactly, evaluates both limits on 38 exact rational solutions, and inserts 34 of them into the full 5D Einstein and Maxwell-Chern-Simons equations with separate exact code. It has negative controls, rebuilds a published S^3 family from its charges and moduli, and runs in about half a minute.
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-25T02:40:17

Done.

## USER  2026-12-25T02:51:30

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T02:51:33

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md | head -c 16000; python3 -I /TOOLS/list_issues.py PC-4324 | tail -3; ls out
````

### TOOL RESULT  2026-12-25T02:51:34

````
Fri Dec 25 02:51:33 UTC 2026
   72  1802 10149 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1712.01764, Theorems 2.1 to 2.3 (area laws for S^3 with charge, rings with Q = 0, and L(p,1) quotients of BMPV), which says that all such laws follow "modulo the classification of near-horizon geometries"
[setup line removed]

# Review report for PC-4324

## Summary

The mathematics holds up under every test I ran. The checker passes. The result is stronger than anything I found in public.
One thing blocks release. The submission never compares its lens formula with the published lens theorem (Theorem 2.3 of arXiv:1712.01764), and at face value the two disagree.
They do not really disagree (I checked, see problem 1), but a reader who makes the obvious comparison will think the lens formula is wrong. This is a text and checker fix of well under 45 minutes.

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| 5D ungauged minimal supergravity, biaxial near-horizon solution of the harmonic map construction | settled, same model | proof Section 0, conventions of arXiv:1812.08285 (I compared (3.28), (3.40) to (3.44) with the text) |
| Topology S^3 | settled | F = J_1 J_2 + 4Q^3/(3 sqrt3 pi) |
| Topology L(p,q), rods (1,0) and (q,p) | settled for all coprime p, q | F = J_1(q J_1 + p J_2) + 4pQ^3/(3 sqrt3 pi) |
| Topology S^1 x S^2, with dipole charge D | settled, with all of Q, D, J_1, J_2 | F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3) |
| A_H = 8 pi^2, coordinate x, both limits equal to 1 "in the same solution" | settled | both limits are 1 if and only if abs(F) = pi^2, after one translation of artanh x |
| Explicit conditions on Q, J_1, J_2, D | settled | abs(F) = pi^2, necessary and sufficient |

No word of the question was narrowed. Two points a reader should know, both stated by the submission:
- The charges alone fix only the product of the two limits. The translation of artanh x fixes each of them. The posing paper (Theorem 2.1) names this translation as a freedom of the solution, so this is the right reading of "in the same solution".
- For rings with D not 0 the charges of (3.42), (3.43) depend on the gauge of psi. The posing paper fixes no gauge. The submission states its gauge and gives a formula for all gauges (Theorem 5). For S^3 and lenses its gauge is the one of the model map in the posing paper, eq. (4.3).

## What I checked and how

1. **Checker.** Ran `python3 -I verify.py` in a clean copy. 30 s, six `CLAIM n: PASS` lines, output identical to `check_output.txt` except the time line (30 s against 31 s).
   The proof-relevant parts are exact rational arithmetic in sympy. Floating point appears only in two supporting tests of claim 6: the published S^3 family (line 458, 50 digits, thresholds 1e-40 and 1e-35 on line 490, measured errors 1.3e-51 and 4.3e-50) and the Jacobian test (line 501, 40 digits, threshold 1e-6, values -0.0021526 and 0.000034357). No interval bound or rounding direction is used in a proof step, so the rounding audit finds nothing that can change a claim.
   The 5D field equation test (lines 382 to 431) uses second order jets, the metric and F only, with the right factors (F = sqrt3 f gives 3/2 and 1/4, and d*f + f^f = 0). Its negative control is real. I read it but did not rewrite it.
   The checks are not circular: the limits are computed from the fields, B is recomputed from the actual end values, and the canonical polynomials are separate symbolic identities.
2. **Own code, `ref/indep.py`.** I rebuilt the matrices, the cross product and formula (6) from the text of the proof, and wrote the Lagrangian of the target metric (3.28) of arXiv:1812.08285 myself. For three solutions with conical defects (rational end data, both signs of B):

   | case | Euler-Lagrange residual, two points | G(X_s,X_s) | L_+ | L_- | L_+ L_- B^2 
[... 6305 more characters cut ...]
````

## ASSISTANT  2026-12-25T02:51:36

The fatal item is the missing comparison with the published lens theorem. I'll read Theorem 2.3 and Appendix D at the source instead of copying the reviewer's numbers.

### TOOL CALL Bash  2026-12-25T02:51:37

````
command:
cd /PAPERS; F=1712.01764.txt; grep -n "4\\\\pi\|period\|Appendix D\|(D\.\|lens\|L(p" $F | cut -c1-260 | head -60; ls ../PC-4324/ref; wc -l ../PC-4324/ref/*
````

### TOOL RESULT  2026-12-25T02:51:37

````
Exit code 1
7:We establish a class of area-angular momentum-charge inequalities satisfied by stable marginally outer trapped surfaces in 5-dimensional minimal supergravity which admit a $U(1)^2$ symmetry. A novel feature is the fact that such surfaces can have the nontriv
39:We establish a class of area-angular momentum-charge inequalities satisfied by stable marginally outer trapped surfaces in 5-dimensional minimal supergravity which admit a $U(1)^{2}$ symmetry. A novel feature is the fact that such surfaces can have the nont
47:$A\geq 4\pi\sqrt{4\mathcal{J}^{2}+Q^{4}},$
55:This program has been initiated in the work of Hollands [ 21 ] (see also [ 41 ] ), who proved an extension of ( 1.1 ) to $D>4$ for vacuum spacetimes, possibly with a positive cosmological constant. The $(D-2)$-dimensional MOTS $\mathcal{B}$ was assumed to a
115:for each homology class $[\mathcal{C}]\in H_{2}(\mathcal{B})$. From the $D=4$ setting, this may seem reminiscent of the magnetic charge, however in $D=5$ it turns out that there is no natural notion of a conserved magnetic charge [ 2 ] . Note that if $\mat
117:In order to define a suitable notion of angular momenta, let $\eta_{(i)}$, $i=1,2$ denote the Killing fields with orbits of period $2\pi$ that generate the $U(1)^{2}$ isometry, so that
164:$A\geq 4\pi\sqrt{\frac{\pi|\mathcal{J}_{1}\mathcal{D}^{3}|}{3\sqrt{3}}},$
180:Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. If $\mathcal{B}$ is a bi-axisymmetric stable MOTS diffeomorphic to the lens space $L(p,1)$, with $\mathcal{J}_{1}=-\mathcal{J}_{2}=\mathcal{J}$ and
186:and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme supersymmetric black lens solution [ 32 , 39 ] .
217:$64\pi^{2}Q^{2}\leq 12\left(\frac{A\pi}{2}\right)^{4/3}-6\Lambda A^{2},$
289:the isometry generators $\eta_{(i)}$ are tangent to $\mathcal{B}$. We may then introduce $2\pi$-periodic angular coordinates $\phi^{i}$ on $\mathcal{B}$ adapted to the symmetries, so that $\eta_{(i)}=\partial/\partial\phi^{i}$. A third coordinate function 
301:$\int_{\mathcal{B}}\omega=4\pi^{2}\int_{-1}^{1}\iota_{\eta_{(2)}}\iota_{\eta_{(1)}}\omega.$
360:The topology of $\mathcal{B}$ is characterized by the integer linear combinations of Killing fields that vanish at the endpoints $x=\pm 1$, which represent the fixed points of the torus action. Suppose that $a_{\pm}^{i}\eta_{(i)}\to 0$ as $x\rightarrow\pm 
700:Suppose that $\mathcal{B}$ is diffeomorphic to $L(p,q)$ where $p$ and $q$ are mutually prime integers, and let $a^{i}_{+}\eta_{(i)}$ and $a^{i}_{-}\eta_{(i)}$ be the linear combinations of the $U(1)^{2}$ generators which vanish at $x=1$ and $x=-1$, respect
715:first transform the lens direction vectors to that of the sphere. Namely set
831:$\mathfrak{I}=\mathcal{I}_{L(p,q)}+\alpha_{\xi}\log\left(\frac{32\pi^{4}}{p^{2}A^{2}}\right)-\beta_{\xi}^{0},$
843:$\displaystyle\begin{split}&\mathcal{I}_{L(p,q)}(\Psi)\\
911:It turns out that the two classes of functionals may be expressed in a unified fashion with the help of a parameter $s$, which takes the value 0 for the lens family of topologies and the value 1 for the topology $S^{1}\times S^{2}$. The relation
917:\mathcal{B}\cong L(p,q),&s=0,\quad 1\leq q\leq p-1,\\
1130:$\displaystyle\begin{split}\mathcal{I}_{\mathcal{B}}(\Psi_{\varepsilon})|_{\sin\theta\leq\varepsilon}=&\frac{1}{4\pi^{2}}\int_{\sin\theta\leq\varepsilon}\xi\Bigg\{\underbrace{12(\partial_{\theta}U)^{2}}_{O(\sin^{2}\theta)}+\underbrace{(\partial_{\theta}V_
1139:$\displaystyle\begin{split}&+\frac{1}{4\pi^{2}}\int_{\sin\theta\leq\varepsilon}\xi\Bigg\{p^{2}\underbrace{e^{-2U+V_{0}}}_{\begin{cases}O(1)&s=0\\
1142:&-\frac{1}{4\pi^{2}}\int_{\sin\theta\leq\varepsilon}\Bigg\{\frac{12}{\sin\theta}\underbrace{U\partial_{\theta}\left(\cos\theta\xi\right)}_{O(1)}+\frac{2}{\sin\theta}\underbrace{\left(V_{0}+2sh_{1}+sh_{2}\right)\partial_{\theta}\left(\left[1-2s\cos^{2}\fra
1233:$E_{\Om
[... 3187 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:51:38

````
command:
cd /PAPERS; F=1712.01764.txt; n=$(grep -n "(D\.1)" $F | head -1 | cut -d: -f1); sed -n "$((n-25)),$((n+75))p" $F | grep -v '^$' | cut -c1-1800
````

### TOOL RESULT  2026-12-25T02:51:38

````
(C.17)
$\theta\to 0$ $\theta\to\pi$ $\zeta^{1}_{0}=-\frac{2\mathcal{J}_{1}}{\pi}+O(\sin^{2}\theta)\quad\text{ as $ $},\qquad\zeta^{1}_{0}=\frac{2\mathcal{J}_{1}}{\pi}+O(\sin^{2}\theta)\quad\text{ as $ $},$
(C.18)
$\theta\to 0$ $\theta\to\pi$ $\zeta^{2}_{0}=-\frac{2\mathcal{J}_{2}}{\pi}+O(\sin^{2}\theta)\quad\text{ as $ $},\qquad\zeta^{2}_{0}=\frac{2\mathcal{J}_{2}}{\pi}+O(\sin^{2}\theta)\quad\text{ as $ $},$
(C.19)
$\partial_{\theta}\psi^{2}_{0},{\partial_{\theta}\zeta^{1}_{0}},\,{\partial_{\theta}\zeta^{2}_{0}}=O(\sin\theta),$
(C.20)
$\theta\to 0,\pi$ $\Theta^{1}=O(\sin\theta)d\theta,\qquad\Theta^{2}=O(\sin^{2}\theta)d\theta\quad\text{ as $ $}.$
## Appendix D Lens Space $L(n,1)$ Horizons
The supergravity theory discussed here admits special classes of supersymmetric (BPS) solutions. These are solutions which admit Killing spinors with respect to an appropriate connection. Within the class of BPS solutions, there are asymptotically flat black hole solutions that must saturate the bound $M=\sqrt{3}Q$ [ 20 ] . A BPS black hole is necessarily extreme (see e.g. [ 28 ] ), so they immediately give rise to near-horizon geometries that will be critical points of our harmonic map equations.
There is a classification (without any isometry assumptions) of possible BPS near-horizon geometry solutions $(g,F)$ [ 35 ] . The only possibilities are: (i) $S^{1}\times S^{2}$ with a product metric and the $S^{2}$ metric is round; (ii) $S^{3}$ with a homogeneously squashed $SU(2)\times U(1)$ metric or a lens space quotient thereof. There is also a $T^{3}$ possibility with the flat metric, but this is ignored because such a horizon could not correspond to an asymptotically flat black hole [ 18 , 19 ] . Case (i) is realized by the family of BPS black ring solutions [ 11 ] . The $S^{3}$ possibility is realized by the asymptotically flat black hole solutions [ 3 , 31 ] , and more recently asymptotically flat black holes with lens horizon $L(n,1)$ have been constructed in [ 32 , 39 ] .
The near-horizon geometries of case (ii) above are all locally isometric, with
(D.1)
$\displaystyle\mathbf{g}_{NH}$
$\displaystyle=$
$\displaystyle-\frac{r^{2}dv^{2}}{\alpha^{2}}+\frac{4\alpha dvdr}{j}dvdr+\frac{4\beta}{n\alpha^{2}}rdv(d\phi^{1}+\frac{n}{2}\cos\theta d\phi^{2})+ds^{2}_{3},$
(D.2)
$\displaystyle F_{NH}$
$\displaystyle=$
$\displaystyle\frac{\sqrt{3}}{\alpha}d\left[rdv-\frac{2\beta}{n}(d\phi^{1}+\frac{n}{2}\cos\theta d\phi^{2})\right],$
where $j=\sqrt{2\alpha^{3}-\beta^{2}}$. The orientation is such that $\epsilon_{vr\theta\phi^{1}\phi^{2}}>0$. The solution has two continuous parameters $\alpha,\beta$ satisfying the regularity conditions $\alpha>0$, $2\alpha^{3}-\beta^{2}>0$. The angles $\phi^{i}$ both have period $2\pi$ and $\theta\in(0,\pi)$. The positive integer $n$ labels the horizon metric
(D.3)
$\gamma_{ml}dy^{m}dy^{l}=\frac{4j^{2}}{n^{2}\alpha^{2}}\left(d\phi^{1}+\frac{n}{2}\cos\theta d\phi^{2}\right)^{2}+2\alpha(d\theta^{2}+\sin^{2}\theta(d\phi^{2})^{2}).$
It is important to note that many references work with the angle $\hat{\phi}=2\phi^{1}$ with period $4\pi$. A computation yields the harmonic map
(D.4)
$\psi_{0}^{1}=\frac{2\sqrt{3}\beta}{n\alpha}\;,\qquad\psi_{0}^{2}=\frac{\sqrt{3}\beta\cos\theta}{\alpha},\qquad\chi_{0}=-\frac{4\sqrt{3}\alpha}{n}\cos\theta,$
(D.5)
$\zeta_{0}^{1}=\frac{16\beta\cos\theta}{n^{2}},\qquad\zeta_{0}^{2}=-\frac{4\beta\sin^{2}\theta}{n}.$
Thus the angular momenta and charge, as defined in terms of potentials given above, are
(D.6)
$\mathcal{J}_{1}=-\frac{4\pi\beta}{n^{2}},\qquad\mathcal{J}_{2}=0,\qquad Q=\frac{2\sqrt{3}\pi\alpha}{n}.$
Observe that the angular momentum associated to $\partial_{\phi^{2}}$ vanishes. However, the angular momenta defined on the horizon need not equal the ones computed at spatial infinity because the gauge fields carry angular momenta in the black hole exterior. This is related to the fact the Maxwell equation has a ‘source’ term so that there are additional volume contributions when comparing 
[... 2174 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:51:39

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2202.02213 2>&1 | head -40 | cut -c1-300; python3 -I $P 2202.02213 --grep "Gromov product" 2>&1 | cut -c1-500 | head -20
````

### TOOL RESULT  2026-12-25T02:51:39

````
cache file: /PAPERS/2202.02213.txt (2832 lines)
# A report on an ergodic dichotomy

arXiv:2202.02213 (fetched 2026-12-25)

## Abstract

We establish (some directions) of a Ledrappier correspondence between Hölder cocycles, Patterson-Sullivan measures, etc for word-hyperbolic groups with metric-Anosov Mineyev flow. We then study Patterson-Sullivan measures for $\theta$-Anosov representations over a local field and show that these ar

Full text source: arxiv html

section headings:
   11: # A report on an ergodic dichotomy Thanks: A.S. was partially financed by ANR DynGeo ANR-16-CE40-0025.
   15: ###### Abstract.
   19: ## 1. Introduction
   54: ###### Definition 1.0.1 .
   82: ###### Definition 1.0.2 .
  109: ###### Theorem A .
  130: ###### Theorem B (Theorem 5.13.3 ) .
  138: ### 1.1. General strategy for Theorem B
  156: ###### Remark 1.1.1 .
  177: ### 1.2. Plan of the paper
  193: ### 1.3. Acknowledgements
  197: ## 2. Skew-products over metric-Anosov flows
  201: ### 2.1. Thermodynamic Formalism and reparametrizations
  228: ###### Lemma 2.1.1 (S. [ 61 , Lemma 2.4] ) .
  243: ###### Remark 2.1.2 .
  247: ### 2.2. Metric-Anosov flows I: Livšic-cohomology
  259: ###### Definition 2.2.1 (Metric-Anosov) .
  299: ###### Theorem 2.2.2 (Livšic [ 43 ] ) .
  313: ###### Corollary 2.2.3 (S. [ 62 , Lemma 2.6] ) .
  317: ###### Proof.
  330: ###### Remark 2.2.4 .
  338: ###### Proposition 2.2.5 (Bowen-Ruelle [ 15 ] and Parry-Pollicott [ 49 , Prop. 4.10] ) .
  354: ###### Remark 2.2.6 .
  360: ###### Lemma 2.2.7 (Ledrappier [ 40 , Lemma 1] +S. [ 61 , Lemma 3.8] ) .
  382: ###### Lemma 2.2.8 .
  386: ###### Proof.
  394: ### 2.3. Metric-Anosov flows II: Ergodic Theory
  404: ###### Definition 2.3.1 (Markov coding) .
  880: A Gromov product for the ordered pair $(\bar{c},c)$ is a function $[\cdot,\cdot]:\partial^{2}\Upgamma\to\mathbb{R}$ such that for all $\gamma\in\Upgamma$ and $(x,y)\in\partial^{2}\Upgamma$ one has
  884: Consider a pair of dual cocycles $(\bar{c},c)$ and assume a Patterson-Sullivan measure of exponent $\delta$ exists for each $c$ and $\bar{c},$ denoted by $\mu$ and $\bar{\mu}$ respectively. Assume moreover that a Gromov product for the pair $(\bar{c},c)$ exists. The measure
  923: Margulis’s description of the measure maximizing entropy (§  2.3.4 ) then gives that $\delta=h_{c}$ and that $m$ maximizes entropy for $\phi^{c}.$ Thus, subject to the existence of the Patterson-Sullivan measures and the Gromov product, we summarize the above discussion in the following.
  941: Let $\bar{\kappa},\kappa$ be a pair of dual cocycles with non-negative periods and finite entropy. Assume Patterson-Sullivan measures, $\nu$ and $\bar{\nu},$ exist for $\kappa$ and $\bar{\kappa}$ respectively, together with a Gromov product for the pair. If $\nu$ has the same zero sets as $\mu$ then
 1067: a dual cocycle $\bar{c}_{\varphi}$ together with a Gromov product $[\cdot,\cdot]$ for the pair $(\bar{c}_{\varphi},c_{\varphi}),$
 1225: ### 4.7. Gromov product
 1227: As in S. [ 62 ] , the Gromov product $G_{\vartheta}:\cal F^{(2)}_{\vartheta}\to{\mathsf{E}}_{\vartheta}$ is defined such that, for every $(x,y)\in\cal F^{(2)}_{\vartheta}$ and $\sigma\in\vartheta,$ one has
 1620: is a Gromov product for the pair $(\bar{\upbeta}_{\varphi},\upbeta_{\varphi}).$ Finally, exchanging $\vartheta$ with $\ii\vartheta,$ Proposition 5.5.3 provides a Patterson-Sullivan measure for $\bar{\upbeta}_{\varphi}.$ We can thus apply the results from §  3.4 and §  3.5 .
````

### TOOL CALL Bash  2026-12-25T02:52:08

````
command:
cd /PAPERS; F=1712.01764.txt; sed -n 178,194p $F | grep -v '^$' | cut -c1-900; echo ----; sed -n 358,366p $F | cut -c1-1100; grep -n 'mathcal{J}_{i}=\|mathcal{J}_{1}=-\|Q=\\frac\|mathcal{J}_{1} *=' $F | cut -c1-250; echo ----; sed -n 698,735p $F | grep -v '^$' | cut -c1-700; echo ----; sed -n 2028,2110p $F | grep -v '^$' | cut -c1-500
````

### TOOL RESULT  2026-12-25T02:52:08

````
###### Theorem 2.3 .
Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. If $\mathcal{B}$ is a bi-axisymmetric stable MOTS diffeomorphic to the lens space $L(p,1)$, with $\mathcal{J}_{1}=-\mathcal{J}_{2}=\mathcal{J}$ and $4Q^{3}\geq 3p\sqrt{3}\pi\mathcal{J}^{2}$ then
(2.13)
$A\geq 8\pi\sqrt{\frac{4pQ^{3}}{3\sqrt{3}\pi}-p^{2}\mathcal{J}^{2}},$
and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme supersymmetric black lens solution [ 32 , 39 ] .
These three theorems yield area-angular momentum-charge inequalities for each of the
possible topologies associated with bi-axisymmetric stable MOTS. It should be noted that several of the results require certain restrictions on the parameters found within the inequalities. These
restrictions arise from the particular nature of the known near-horizon geometries on which the inequalities are modeled. Our method of proof is sufficiently robust that should new near-horizon geometries be found, an immediate consequence would be new area-angular momentum-charge inequalities for stable MOTS with the same topology. Thus modulo the
classification of near-horizon geometries for $D=5$ minimal supergravity, the techniques of this paper are able to produce all possible inequalities of this type.
The following result differs from those above in that it includes contributions from
a cosmological constant $\Lambda\geq 0$ within the inequality. We are only able to treat
----
$A=8\pi^{2}\mathcal{C}^{-1}.$

The topology of $\mathcal{B}$ is characterized by the integer linear combinations of Killing fields that vanish at the endpoints $x=\pm 1$, which represent the fixed points of the torus action. Suppose that $a_{\pm}^{i}\eta_{(i)}\to 0$ as $x\rightarrow\pm 1$, with $a^{i}_{\pm}\in\mathbb{Z}$. The matrix ${\lambda}_{ij}$ is rank 2 for $x\in(-1,1)$ and has a 1-dimensional kernel at $x=\pm 1$ spanned by $a_{\pm}^{i}$, that is ${\lambda}_{ij}a^{i}_{\pm}\to 0$ at the endpoints. Without loss of generality it may be assumed that $a_{+}=(1,0)$, $a_{-}=(q,p)$ for some $p,q\in\mathbb{Z}$ with $\mathrm{gcd}(p,q)=1$. We have $(q,p)=(0,\pm 1)$ for $S^{3}$ topology, $(q,p)=(\pm 1,0)$ for $S^{1}\times S^{2}$ topology, and $L(p,q)$ otherwise [ 21 ] . Note that the absence of conical singularities requires

(4.3)

$\lim_{x\to\pm 1}\frac{(1-x^{2})^{2}}{\det{\lambda}\cdot a^{i}_{\pm}a^{j}_{\pm}{\lambda}_{ij}}=\mathcal{C}^{2}.$

Following [ 21 , 22 , 34 ] , Gaussian null coordinates $(u,r,y^{m})$ may be introduced in a neighborhood of the MOTS $\mathcal{B}$. Here $\mathbf{n}=\partial_{u}$ and $\mathbf{l}=\partial_{r}$
107:$Q=\frac{1}{16\pi}\int_{\mathcal{B}}\left(\star F+\frac{1}{\sqrt{3}}\mathcal{A}\wedge F\right).$
127:$\mathcal{J}_{i}=\frac{1}{16\pi}\int_{\mathcal{B}}\star d[\mathbf{g}(\eta_{(i)},\cdot)]+\mathcal{A}(\eta_{(i)})\left(\star F+\frac{2}{3\sqrt{3}}\mathcal{A}\wedge F\right).$
180:Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. If $\mathcal{B}$ is a bi-axisymmetric stable MOTS diffeomorphic to the lens space $L(p,1)$, with $\mathcal{J}_{1}=-\mathcal{J}_{2}=\mathc
213:If $\mathcal{J}_{1}=\mathcal{J}_{2}=0$ then
307:$Q=\frac{\pi}{4}\int_{-1}^{1}d\chi=\frac{\pi}{4}\left(\chi(1)-\chi(-1)\right).$
340:$\mathcal{J}_{i}=\frac{\pi}{4}\int_{-1}^{1}\left(\Theta^{i}-\psi^{i}\left[d\chi+\frac{1}{3\sqrt{3}}\left(\psi^{1}d\psi^{2}-\psi^{2}d\psi^{1}\right)\right]\right)=\frac{\pi}{4}\int_{-1}^{1}d\zeta^{i}=\frac{\pi}{4}\left(\zeta^{i}(1)-\zeta^{i}(-1)\r
1415:(a) Given $(A,\mathcal{J}_{1},\mathcal{J}_{2})\in\mathbb{R}^{2}_{+}\times\mathbb{R}_{-}$ with $\mathcal{J}=\mathcal{J}_{1}=\pm\mathcal{J}_{2}$, there exists a unique $(\hat{A},\hat{\mathcal{J}}_{1},\hat{\mathcal{J}}_{2})\in\mathbb{R}^{2}_{+}\tim
1445:Consider part (a) when $\mathcal{J}_{1}=-\mathcal{J}_{2}$; similar arguments hold when $\mathcal{J}_{1}=\mathcal{J}_{2}$. We may assume without loss o
[... 5017 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:52:10

````
command:
cd /PAPERS; sed -n 1223,1262p 2202.02213.txt | grep -v '^$' | cut -c1-700; cd ../PC-4324; ls -la; grep -n "Theorem 2.2\|2.6\.\|Theorem 2.3\|9.3\|4.21\|38 \|34 " out/proof.md out/README.md | cut -c1-200
````

### TOOL RESULT  2026-12-25T02:52:10

````
where $v\in\Xi_{\upphi_{\sigma}}(x)\in\mathbb{P}({\mathsf{V}}_{\sigma})$ is non-zero.
### 4.7. Gromov product
As in S. [ 62 ] , the Gromov product $G_{\vartheta}:\cal F^{(2)}_{\vartheta}\to{\mathsf{E}}_{\vartheta}$ is defined such that, for every $(x,y)\in\cal F^{(2)}_{\vartheta}$ and $\sigma\in\vartheta,$ one has
$l_{\sigma}\varpi_{\sigma}\big(G_{\vartheta}(x,y)\big)=\log\frac{|\varphi(v)|}{\|\varphi\|_{\upphi_{\sigma}}\|v\|_{\upphi_{\sigma}}},$
where $\varphi\in\Xi^{*}_{\upphi_{\sigma}}(x)$ and $v\in\Xi_{\upphi_{\sigma}}(y)$ are the equivariant maps from equation ( 20 ).
###### Remark 4.7.1 .
Observe that the limiting situation $l_{\sigma}\varpi_{\sigma}\big(G_{\vartheta}(x,y)\big)=-\infty$ occurs when $v\in\ker\varphi,$ i.e. when $x$ and $y$ are no longer transverse flags, so a statement of the form $\varpi_{\sigma}G_{\vartheta}(x,y)\geq-\kappa$ for all $\sigma\in\vartheta$ is a quantitative version (that depends on ${\mathsf{K}}$) of the transversality between $x$ and $y.$
A straightforward computation (S. [ 62 , Lemma 4.12] ) gives, for all $g\in{\mathsf{G}}$ and $(x,y)\in\cal F^{(2)}_{\vartheta},$
(22)
$G_{\vartheta}(gx,gy)-G_{\vartheta}(x,y)=-\big(\ii\beta_{\ii\vartheta}(g,x)+\beta_{\vartheta}(g,y)\big).$
### 4.8. Proximality
Recall that $g\in\PGL_{d}({\mathsf{V}})$ is proximal if it has a unique eigenvalue with maximal modulus and that the multiplicity of this eigenvalue in the characteristic polynomial of $g$ is $1.$ The associated eigenline is denoted by $g^{+}\in\mathbb{P}({\mathsf{V}})$ and $g^{-}$ is its $g$-invariant complementary subspace.
We say then that $g\in{\mathsf{G}}$ is $\vartheta$- proximal if for every $\sigma\in\vartheta$ one has $\upphi_{\sigma}(g)$ is proximal. In this situation, there exists a pair $(g^{-}_{\vartheta},g^{+}_{\vartheta})\in\cal F^{(2)}_{\vartheta},$ defined by, for every $\sigma\in\vartheta,$ $\Xi_{\upphi_{\sigma}}\big(g^{+}_{\vartheta}\big)=\upphi_{\sigma}(g)^{+},$ and every flag $x\in\cal F_{\vartheta}$ in general position with $g^{-}_{\vartheta}$ verifies $g^{n}x\to g^{+}_{\vartheta}.$
It is also useful to consider a quantified version of proximality. Given $r,\varepsilon$ positive we say that $g$ is $(r,\varepsilon)$- proximal if it is proximal,
$\varpi_{\sigma}G_{\vartheta}(g_{\vartheta}^{-},g^{+}_{\vartheta})\geq-r$
for all $\sigma\in\vartheta$ and for every $x\in\cal F_{\vartheta}$ with $\min_{\sigma_{\in}\vartheta}\varpi_{\sigma}G_{\vartheta}(g_{\vartheta}^{-},x)\geq-\varepsilon^{-1}$ one has $d_{\cal F_{\vartheta}}(gx,g^{+}_{\vartheta})\leq\varepsilon.$ More details on the following can be found in S. [ 61 , Lemma 5.6]
###### Proposition 4.8.1 (Benoist [ 6 , Corollaire 6.3] ) .
For every $\delta>0$ there exist $r,\varepsilon>0$ such that if $g\in{\mathsf{G}}$ is $(r,\varepsilon)$-proximal then
$\big\|a_{\vartheta}(g)-\lambda_{\vartheta}(g)-G_{\vartheta}(g_{\vartheta}^{-},g^{+}_{\vartheta})\big\|\leq\delta.$
### 4.9. Cartan attractors
total 120
drwxrwxr-x   7 user user  4096 Dec 25 02:51 .
drwxrwxr-x 488 user user 20480 Dec 25 02:52 ..
-rw-rw-r--   1 user user  6568 Dec 24 23:21 notes_statement.md
drwxrwxr-x   2 user user  4096 Dec 24 22:18 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
-rw-rw-r--   1 user user  2476 Dec 25 02:40 notes.md
drwxrwxr-x   2 user user  4096 Dec 25 02:39 out
-rw-rw-r--   1 user user  6495 Dec 24 23:21 notes_plan.md
-rw-rw-r--   1 user user  7924 Dec 25 00:25 notes_literature.md
-rw-rw-r--   1 user user 10149 Dec 25 02:51 notes_review.md
-rw-rw-
[... 1110 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:23

````
command:
cd /WORK; sed -n 28,110p out/proof.md; echo =====; sed -n 312,335p out/proof.md; grep -n "2.3\|lens\|Appendix D" notes_review.md | cut -c1-600
````

### TOOL RESULT  2026-12-25T02:53:23

````
- `S^3` and `L(p,q)`: `a_+.psi(1) = 0` and `a_-.psi(-1) = 0`. This fixes `c` uniquely because `a_+`, `a_-` are independent.
  It is the gauge in which the potential `-psi^i dphi^i` is regular on the whole horizon.
- ring with `a_+ = a_- = (1,0)`: `psi^1(-1) = 0` and `psi^2(1) = 0`. This also fixes `c` uniquely. If `D != 0` no gauge is regular at both poles.

**The function F.** Put `J_+ = a_+.J`, `J_- = a_-.J`, `p = det(a_+,a_-)`. With the charges of the canonical gauge

    S^3 and L(p,q):  F = J_+ J_- + 4 p Q^3/(3 sqrt3 pi)          [ S^3: J_1 J_2 + 4Q^3/(3 sqrt3 pi),  lens: J_1(q J_1 + p J_2) + 4pQ^3/(3 sqrt3 pi) ]
    ring:            F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3).

For the ring `eta_1` rotates the `S^2`. In the mirror gauge `psi^1(1) = 0`, `psi^2(-1) = 0` the term `D Q J_1` changes sign.

**Theorem 1.** Every solution satisfies `L_+ L_- = (pi^2/F)^2`. In particular `F != 0`.

**Theorem 2 (balancing).** The translation `artanh x -> artanh x + s0` maps solutions to solutions with the same rods and charges,
and `L_+ -> e^{4 s0} L_+`, `L_- -> e^{-4 s0} L_-`. Hence, for given charges, both limits equal 1 in the same solution if and only if

    |F| = pi^2,

and the translation is the one that makes `L_+ = 1`. The horizon metric and the Maxwell field are then smooth at both poles.
With the length scale restored the condition reads `A_H = 8 pi sqrt|F|`.

**Theorem 3 (existence, all solutions).** For given rods and canonical charges a solution exists if and only if `F != 0`. All
solutions are given by formula (6) below, with a positive 2x2 matrix `σ`, free for `S^3` and `L(p,q)` and diagonal for the ring, and `L_+ = 16 det σ`.
Thus the existence statement of [AKK, Theorem 2.1] needs the extra hypothesis `F != 0`. For example there is no solution on `S^3`
with `Q = 0`, `J_1 = 0`, and none on the ring with `D = 0`, `J_1 = 0`. In the ring example
the gauge `psi^1 = 0` at the poles is regular on the whole horizon, and `J_1` does not change under the remaining shifts of `psi^2`.

**Theorem 4 (constants).** `b^i = 2 d log|F| / dzeta^i(1)` and `a = 2 d log|F| / dchi(1)`, where `F = (pi^2/16) B` is regarded as a function of the end values
of the potentials, with `B` the determinant defined in Section 3 (any gauge).

**Theorem 5 (all gauges, all rods).** Put `y = (psi(1) - psi(-1))/2`, `u_+- = a_+-.y`, and let `Qc`, `Jc_i` be the charges in the centred gauge
`psi(1) = -psi(-1)`. They are invariant under constant shifts of `psi`, and

    F = Jc_+ Jc_- + 4 p Qc^3/(3 sqrt3 pi) + u_+ u_- Qc^2/3 + ( p Qc + 2 pi u_+ u_-/(3 sqrt3) ) ( y^1 Jc_2 - y^2 Jc_1 ).       (1)

**Theorem 6 (classification).** Take `a_+ = (1,0)`. Horizons without conical singularities, of any area, modulo constant shifts of the
potentials, are in bijection with

- `{(Q,J_1,J_2) : F != 0} x {(psi^2(1), lam_22(1)) in R x (0,inf)}` for `S^3` and each `L(p,q)`,
- `{(Q,J_1,J_2,D) : F != 0} x {lam_22(1) in (0,inf)}` for the ring.

So there are exactly five parameters in each topology. The set `{F != 0}` has two connected components for `S^3` and `L(p,q)`, and three for the ring.

### Relation to earlier work

- The polynomial F itself is not new. For `S^3` it is the area law of Alaee, Khuri and Kunduri, arXiv:1712.01764, Theorem 2.1, and also
  Colling and Liu, arXiv:2606.26263, (4.23), (4.27) for explicit families. In vacuum the limits are in Hollands, arXiv:1110.5814, (3.38), (3.39).
  General lenses follow from `S^3` by the universal cover once the `S^3` law is known for all solutions. For `Q = 0` rings the formula is
  proved for the boosted Kerr string in arXiv:1712.01764, Theorem 2.2, and conjectured in general in Kunduri and Lucietti,
  arXiv:1104.2260, (127). With all ring charges the entropy appears on heuristic grounds in hep-th/0505152, (11) to (14), and for an explicit family in
  arXiv:0803.1801, (19). In all cases F is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602, (8.8), (8.21).
- arXiv:1104.2260, Section 4, gives the f
[... 8890 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:24

````
command:
cd /WORK; cat out/README.md; echo =====; python3 -I -c "
import json;d=json.load(open('out/summary.json'))
for k,v in d.items(): print(k,':',json.dumps(v,indent=1))"
````

### TOOL RESULT  2026-12-25T02:53:24

````
# Balancing conditions for biaxial near-horizon geometries of 5D minimal supergravity

**Answer.** Fix the rod vectors `a_+`, `a_-` and put `J_+ = a_+.J`, `J_- = a_-.J`, `p = det(a_+,a_-)`. Both axis limits equal 1 in the same solution if and only if

    |F| = pi^2     (with A_H = 8 pi^2),    that is   A_H = 8 pi sqrt|F|   in general units,

together with the translation of `artanh(x)` that makes the limit at `x = 1` equal to 1. This translation does not change the charges. Here

| horizon | F |
|---|---|
| `S^3` | `J_1 J_2 + 4 Q^3/(3 sqrt3 pi)` |
| `L(p,q)`, `a_+ = (1,0)`, `a_- = (q,p)` | `J_1 (q J_1 + p J_2) + 4 p Q^3/(3 sqrt3 pi)` |
| ring, `a_+ = a_- = (1,0)` | `J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3)` |

The charges are those of arXiv:1812.08285, (3.42) to (3.44), in the gauge `a_+.psi(1) = 0`, `a_-.psi(-1) = 0` for `S^3` and `L(p,q)`, and `psi^1(-1) = 0`, `psi^2(1) = 0` for the ring.
Formula (1) in `proof.md` covers every gauge and all rod vectors at once. The condition `|F| = pi^2` alone gives product 1 of the two limits. The translation is needed to make each of them 1.

## Claims

1. Every solution, with or without conical defects, satisfies `L_+ L_- = (pi^2/F)^2`.
2. For given charges both limits are 1 in the same solution if and only if `|F| = pi^2`, after the translation above. The geometry is then smooth at both poles. In general units `A_H = 8 pi sqrt|F|`.
3. Solutions exist if and only if `F != 0`, and all of them are given by one explicit formula, rational in `x`. So the existence statement in Theorem 2.1 of arXiv:1812.08285 needs the hypothesis `F != 0`.
   Example without solution: `S^3` with `Q = 0`, `J_1 = 0`.
4. The explicit solutions satisfy the full 5D field equations, and the constants are `b^i = 2 d log|F|/dzeta^i(1)`, `a = 2 d log|F|/dchi(1)`.
5. One formula for F, invariant under constant shifts of the gauge potential, covers all rod vectors.
6. Smooth horizons form exactly five-parameter families in each topology. They are labelled by the charges with `F != 0` and by the moduli `(psi^2(1), lam_22(1))` for `S^3` and `L(p,q)`, or `lam_22(1)` for the ring.

## Reproduce

    python3 -I verify.py

It needs sympy and mpmath, takes about half a minute on one core, and prints one line `CLAIM n: PASS` per claim. The output of a run is in `check_output.txt`. The proof is in `proof.md`.
The program checks the finite algebra of the proof exactly, evaluates both limits exactly on 38 rational solutions, and inserts 34 of them into the 5D Einstein and Maxwell-Chern-Simons
equations with separate code. It has negative controls for claims 2, 3, 4 and 6. The logical steps (Lemma 4, uniqueness, smoothness, bijection) are proved in `proof.md`, not by the program.

## What is known and what is new

- F itself is known. `S^3`: arXiv:1712.01764, Theorem 2.1, and explicit families in arXiv:2606.26263. Vacuum: arXiv:1110.5814. Rings with `Q = 0`: arXiv:1712.01764, Theorem 2.2, for one family, and a conjecture in
  arXiv:1104.2260, (127). Rings with all charges: heuristic in hep-th/0505152. It is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602. General lenses follow from a general `S^3` law by the universal cover.
- The closest earlier result is arXiv:1712.01764, Theorems 2.1 to 2.3.
- New: the condition as a theorem for all solutions in all topologies, including rings with `Q`, `D` and both spins, its sufficiency and the role of the translation, the obstruction `F = 0`, all solutions in closed form,
  the constants `a`, `b^i`, the formula for all gauges, and the exact count of five parameters. arXiv:2606.26263 proves "at most five" for spherical horizons and calls it "still non-trivial to verify" that five are attained.
  arXiv:1104.2260 says of the ring case "we did not quite achieve an explicit classification".

## What stays open

Nothing in the question as stated. Not addressed: which of these horizons occur in asymptotically flat black holes, and horizons with a cosmological constant.
The 
[... 4775 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:26

````
command:
cd /WORK; grep -n "^def \|^    def " out/verify.py; grep -n "negative control" out/verify.py; tail -25 out/log.md | cut -c1-300; grep -n "1712\|1701" out/sources.md; sed -n 1,20p out/check_output.txt | cut -c1-160; grep -n "control" out/check_output.txt | cut -c1-200
````

### TOOL RESULT  2026-12-25T02:53:26

````
19:def check(claim, name, ok):
25:def mat(d):
44:def zero(A): return all(sp.expand(t) == 0 for t in A)
45:def comm(A, B): return A*B - B*A
46:def gl2(a11, a12, a21, a22):
58:def expn(A):
63:def N(n1, n2, m, z1, z2):
65:def W(p, a):
67:def Bpair(pp, ap, pm, am): return sp.expand((W(pp, ap).T*eta*W(pm, am)).det())
68:def cross(x, y):
72:def lie_phi_zero(g):
81:def part_A():
203:def cc(f): return sp.cancel(sp.together(f))
205:def geodesic(pp, ap, pm, am, sig):
215:def fields(S):
224:def nh_data(lam, tau, nu, m, z):
230:def cone(lam, tau, a, end):
234:def canonical(kind, X, j1, j2, d=0, p=1, q=0, k=0):
238:def Bcan(kind, X, j1, j2, d=0, p=1, q=0, k=0):
241:def posdef(A):
249:def frac(e): e = R(e); return Q(int(e.p), int(e.q))
251:def part_B():
333:def part_B_ring_gauge(store):
352:    def __init__(s, c): s.c = c
354:    def k(v): return J([Q(v)] + [Q(0)]*5)
355:    def __add__(s, o): o = o if isinstance(o, J) else J.k(o); return J([a + b for a, b in zip(s.c, o.c)])
357:    def __neg__(s): return J([-a for a in s.c])
358:    def __sub__(s, o): return s + (-(o if isinstance(o, J) else J.k(o)))
359:    def __mul__(s, o):
365:    def inv(s):
369:    def d(s, m):
375:def psign(p):
382:def field_equations(Xi, tau, lam, nu, b, a, r0):
433:def part_C(store):
456:def published_family():
493:def part_param():
515:def main():
291:    check(3, "negative control: a wrong S- leaves the orbit", not (M*eta*M - etai).is_zero_matrix)
316:                check(2, f"negative control {kind} {a}, B={B}: product of limits is {Lp*Lm}, no translation helps", Lp == 1 and Lp*Lm == R(256)/B**2 != 1)
454:    check(4, "negative control: a changed b^1 violates both equations", bad == tried >= 4)
491:    check(6, f"negative control: the wrong sign of the modulus psi^2(1) misses the metric by {mp.nstr(wrong, 2)}", wrong > 1e-3)
# Log
- 2026-12-24 23:14 UTC. Read the problem entry. No earlier issue names it.
- 2026-12-24 23:16 UTC. Read the posing paper and searched for area formulas. Special cases exist in 1712.01764.
- 2026-12-24 23:17 UTC. First script run failed because that Python had no sympy. The system Python works. Derived the invariant B exactly.
- 2026-12-24 23:19 UTC. Tested the product of the axis limits on 8 random solutions (S^3, three lens spaces, three rings). Agreement to about 11 digits. Einstein equation (3.10) checked on one further solution.
- 2026-12-24 23:19 UTC. Black lens family checked symbolically for all n. Compared with the speculated ring formula in 1104.2260.
- 2026-12-24 23:21 UTC. Decision: attempt the full question.
- 2026-12-24 23:21 UTC. Two more seeds, 24 solutions in all. One large-charge ring agreed only to 7 digits at 50-digit precision. At 90 digits all 24 agree to 12 printed digits, so the gap was rounding.
- 2026-12-25 00:25 UTC. Prior-work search. The area polynomial equals J^2 plus the 4D quartic invariant, which is a published entropy law. General lenses follow from the S^3 law by the universal cover. Ring formula with all charges appears in hep-th/0505152 on heuristic grounds. Not found: a proof f
- 2026-12-25 02:20 UTC. Second session. Public issue search: 0 issues. Read the plan and the prior-work search.
- 2026-12-25 02:33 UTC. Between 02:22 and 02:33: rescaled the algebra to integer matrices, found the closed form of all solutions with a free positive 2x2 matrix, the formula for F in all gauges and the closed form of a and b^i. The solutions pass the full 5D field equations exactly. First full run 
- 2026-12-25 02:33 UTC. Rebuilt the published S^3 family of arXiv:2606.26263 from its charges and moduli, error below 1e-35.
- 2026-12-25 02:34 UTC. Checked the sign of Q against the orientation of the Chern-Simons term from the 5D metric. Repeated the literature search (four searches, among them one aimed at personal pages and Zenodo). No earlier general theorem found. Public issue search: 0 issues.
- 2026-12-25 02:38 UTC. Proof written and reviewed. Corrections in review: for the ring the free matrix must be diagonal
[... 2772 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:33

````
command:
cd /PAPERS; F=1712.01764.txt; grep -n "2\.3\b\|L(p,1)\|p\^{2}\|black lens\|D\.[0-9]" $F | cut -c1-260 | head -40; sed -n 735,775p $F | grep -v '^$' | cut -c1-600
````

### TOOL RESULT  2026-12-25T02:53:33

````
91:(2.3)
178:###### Theorem 2.3 .
180:Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. If $\mathcal{B}$ is a bi-axisymmetric stable MOTS diffeomorphic to the lens space $L(p,1)$, with $\mathcal{J}_{1}=-\mathcal{J}_{2}=\mathcal{J}$ and
184:$A\geq 8\pi\sqrt{\frac{4pQ^{3}}{3\sqrt{3}\pi}-p^{2}\mathcal{J}^{2}},$
186:and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme supersymmetric black lens solution [ 32 , 39 ] .
762:$\lambda_{22}=\frac{e^{2U}}{p^{2}}\left(q^{2}e^{V}(1-x)\cosh W-2q\sqrt{1-x^{2}}\sinh W+e^{-V}(1+x)\cosh W\right),$
768:$\displaystyle\begin{split}U&=\frac{1}{4}\log\left(\frac{\det\lambda}{p^{2}(1-x^{2})}\right),\\
769:V&=\frac{1}{2}\left(\frac{(1+x)\bar{\lambda}_{11}}{(1-x)\bar{\lambda}_{22}}\right)=\frac{1}{2}\left(\frac{p^{2}(1+x)\lambda_{11}}{(1-x)\left[q^{2}\lambda_{11}-2q\lambda_{12}+\lambda_{22}\right]}\right),\\
776:$\mathcal{C}^{2}=\lim_{x\to\pm 1}\frac{(1-x^{2})^{2}}{\det{\lambda}\cdot a^{i}_{\pm}a^{j}_{\pm}{\lambda}_{ij}}=\lim_{x\to\pm 1}\frac{p^{2}(1-x^{2})^{2}}{\det\bar{\lambda}\cdot\bar{a}^{i}_{\pm}\bar{a}^{j}_{\pm}\bar{\lambda}_{ij}},$
782:$\lim_{x\to\pm 1}e^{-6xU-V}=\frac{\mathcal{C}^{2}}{2p^{2}}.$
788:$\xi(V+6xU)\Bigg|_{x=-1}^{x=1}=-(\xi(1)+\xi(-1))\log\left(\frac{\mathcal{C}^{2}}{2p^{2}}\right)=-2\alpha_{\xi}\log\left(\frac{32\pi^{4}}{p^{2}A^{2}}\right),$
817:=&p^{2}\frac{e^{-6h_{1}-6U-h_{2}-V}}{\cosh W}(\bar{\Theta}^{1}_{x})^{2}+p^{2}e^{-6h_{1}-6U+h_{2}+V}\cosh W\left(e^{-h_{2}-V}\tanh W\bar{\Theta}^{1}_{x}-\bar{\Theta}^{2}_{x}\right)^{2}\\
818:&+p^{2}\frac{e^{-2h_{1}-2U-h_{2}-V}}{\cosh W}(\partial_{x}\bar{\psi}^{1})^{2}+p^{2}e^{-2h_{1}-2U+h_{2}+V}\cosh W(e^{-h_{2}-V}\tanh W\partial_{x}\bar{\psi}^{1}-\partial_{x}\bar{\psi}^{2})^{2}\\
819:&+p^{2}e^{-4h_{1}-4U}\Upsilon_{x}^{2},\end{split}$
831:$\mathfrak{I}=\mathcal{I}_{L(p,q)}+\alpha_{\xi}\log\left(\frac{32\pi^{4}}{p^{2}A^{2}}\right)-\beta_{\xi}^{0},$
845:&+p^{2}\frac{e^{-6h_{1}-6U-h_{2}-V}}{\cosh W}(\bar{\Theta}_{\theta}^{1})^{2}+p^{2}e^{-6h_{1}-6U+h_{2}+V}\cosh W\left(e^{-h_{2}-V}\tanh W\bar{\Theta}_{\theta}^{1}-\bar{\Theta}_{\theta}^{2}\right)^{2}\\
846:&+p^{2}\frac{e^{-2h_{1}-2U-h_{2}-V}}{\cosh W}(\partial_{\theta}\bar{\psi}^{1})^{2}+p^{2}e^{-2h_{1}-2U+h_{2}+V}\cosh W(e^{-h_{2}-V}\tanh W\partial_{\theta}\bar{\psi}^{1}-\partial_{\theta}\bar{\psi}^{2})^{2}\\
847:&+p^{2}e^{-4h_{1}-4U}\Upsilon_{\theta}^{2}+3p^{2}\Lambda\left(\frac{A}{2\sqrt{2}\pi^{2}}\right)^{2}e^{-4U}-\xi^{-1}\left[2V\partial_{\theta}\xi+12U\partial_{\theta}\left(\cos\theta\xi\right)\right]\partial_{\theta}h_{2}\Bigg\}\sin\theta d\theta,\end{split}
931:$\mathfrak{I}=\mathcal{I}_{\mathcal{B}}+\alpha_{\xi}\log\left(\frac{32\pi^{4}}{p^{2}A^{2}}\right)-\beta_{\xi}^{s},$
939:&+p^{2}\frac{e^{-6h_{1}-h_{2}-6U-V}}{\cosh W}(\bar{\Theta}^{1}_{\theta})^{2}+p^{2}e^{-6h_{1}+h_{2}-6U+V}\cosh W\left(e^{-h_{2}-V}\tanh W\bar{\Theta}^{1}_{\theta}-\bar{\Theta}^{2}_{\theta}\right)^{2}\\
940:&+p^{2}\frac{e^{-2h_{1}-h_{2}-2U-V}}{\cosh W}(\partial_{\theta}\bar{\psi}^{1})^{2}+p^{2}e^{-2h_{1}+h_{2}-2U+V}\cosh W(e^{-h_{2}-V}\tanh W\partial_{\theta}\bar{\psi}^{1}-\partial_{\theta}\bar{\psi}^{2})^{2}\\
941:&+p^{2}e^{-4h_{1}-4U}\Upsilon_{\theta}^{2}+3p^{2}\Lambda\left(\frac{A}{2\sqrt{2}\pi^{2}}\right)^{2}e^{-4U}\\
976:$\displaystyle\begin{split}G=&12du^{2}+\cosh^{2}wdv^{2}+dw^{2}+p^{2}\frac{e^{-6u-v}}{\cosh w}(\bar{\Theta}^{1})^{2}+p^{2}e^{-6u+v}\cosh w(e^{-v}\tanh w\bar{\Theta}^{1}-\bar{\Theta}^{2})^{2}\\
977:&+p^{2}\frac{e^{-2u-v}}{\cosh w}(d\bar{\psi}^{1})^{2}+p^{2}e^{-2u+v}\cosh w(e^{-v}\tanh wd\bar{\psi}^{1}-d\bar{\psi}^{2})^{2}+p^{2}e^{-4u}\Upsilon^{2}.\end{split}$
984:$\displaystyle\begin{split}E_{\Omega}(\tilde{\Psi})=&\frac{1}{\pi^{2}}\int_{\Omega}\xi\Bigg\{12(\partial_{\theta}u)^{2}+\cosh^{2}w(\partial_{\theta}v)^{2}+(\partial_{\theta}w)^{2}+p^{2}\frac{e^{-6u-v}}{\cosh w}(\bar{\Theta}^{1}_{\theta})^{2}\\
985:&+p^{2}e^{-6u+v}\cosh w\left(e^{-v}\tanh w\bar{\Theta}_{\theta}^{1}-\bar{\Th
[... 4054 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:34

````
command:
cd /WORK; sed -n 200,332p out/verify.py
````

### TOOL RESULT  2026-12-25T02:53:34

````
# ---------------------------------------------------------------- Part B: exact solutions
x = sp.symbols('x')
def cc(f): return sp.cancel(sp.together(f))

def geodesic(pp, ap, pm, am, sig):
    """S+, S0, S- of M = (1+x)/(1-x) S+ + S0 + (1-x)/(1+x) S-  from the end data and a positive matrix sig"""
    Wp = W(pp, ap); Wt = W(pm, am); G = Wp.T*eta*Wt; B = G.det()
    if B == 0: return None
    Wm = Wt*G.inv(); si = sig.inv()
    z = [[cross(Wp[:, i], Wm[:, j]) for j in (0, 1)] for i in (0, 1)]
    S0 = sp.zeros(7, 7)
    for i, j, k, l in itertools.product((0, 1), repeat=4): S0 += si[k, i]*sig[l, j]*z[l][k]*z[j][i].T
    return B, Wp*sig*Wp.T, S0, Wm*si*Wm.T

def fields(S):
    B, Sp, S0, Sm = S
    M = (Sp*(1 + x)**2 + S0*(1 - x**2) + Sm*(1 - x)**2).applyfunc(sp.expand)
    tau = cc((1 - x**2)/M[2, 2]); v = [cc(M[i, 2]/M[2, 2]) for i in range(7)]
    n1, n2, m = -v[4], v[3], -v[6]; z1 = cc(m*n1 - v[0]); z2 = cc(m*n2 - v[1]); n = (n2, -n1)
    Li = [[cc(M[3+i, 3+j]/(1 - x**2) - n[i]*n[j]/tau) for j in (0, 1)] for i in (0, 1)]
    lam = sp.Matrix([[cc(tau*Li[1][1]), cc(-tau*Li[0][1])], [cc(-tau*Li[0][1]), cc(tau*Li[0][0])]])
    return lam, tau, (n1, n2), m, (z1, z2)

def nh_data(lam, tau, nu, m, z):
    D = lambda f: sp.diff(f, x); w = nu[0]*D(nu[1]) - nu[1]*D(nu[0])
    U = cc(D(m) + w); Th = [cc(D(z[i]) - nu[i]*(3*D(m) + w)) for i in (0, 1)]; Xi = cc((1 - x**2)/tau)
    b = [cc(Xi*(lam[1-i, 1-i]*Th[i] - lam[0, 1]*Th[1-i])/tau) for i in (0, 1)]
    return Xi, b, cc(Xi*U - nu[0]*b[0] - nu[1]*b[1])

def cone(lam, tau, a, end):
    q = sum(lam[i, j]*a[i]*a[j] for i in (0, 1) for j in (0, 1))
    return cc((1 - x**2)**2/(tau*q)).subs(x, end)

def canonical(kind, X, j1, j2, d=0, p=1, q=0, k=0):
    """end data in the canonical gauge. k is nu_2(1) (S^3, lens)"""
    if kind == 'ring': return (d, 0, X, j1, j2), (1, 0), (0, 0, 0, 0, 0), (1, 0)
    return (0, k, X, j1, j2), (1, 0), (0, 0, 0, 0, 0), (q, p)
def Bcan(kind, X, j1, j2, d=0, p=1, q=0, k=0):
    return j1**2 - 3*d*X*j1 + 3*d**2*X**2 - d**3*j2 if kind == 'ring' else j1*(q*j1 + p*j2) + p*X**3

def posdef(A):
    A = [[A[i, j] for j in range(A.shape[0])] for i in range(A.shape[0])]; n = len(A)
    for i in range(n):
        if A[i][i] <= 0: return False
        for k in range(i+1, n):
            f = A[k][i]/A[i][i]; A[k] = [u - f*v for u, v in zip(A[k], A[i])]
    return True

def frac(e): e = R(e); return Q(int(e.p), int(e.q))

def part_B():
    print("Part B: exact rational solutions")
    rnd = random.Random(4324); rr = lambda: R(rnd.randint(-4, 4), rnd.randint(1, 3))
    rods = [('S^3', (1, 0), (0, 1)), ('L(2,1)', (1, 0), (1, 2)), ('L(5,2)', (1, 0), (2, 5)), ('L(7,-3)', (1, 0), (-3, 7)),
            ('ring', (1, 0), (1, 0)), ('S^3, other basis', (2, 1), (1, 1)), ('ring, other basis', (3, 2), (3, 2))]
    store = []
    for name, ap, am in rods:
        for rep in range(2):
            while True:
                pp = [rr() for _ in range(5)]; pm = [rr() for _ in range(5)]
                sig = sp.Matrix([[R(rnd.randint(1, 5), 3), R(rnd.randint(-2, 2), 4)], [0, R(rnd.randint(1, 5), 2)]]); sig[1, 0] = sig[0, 1]
                S = geodesic(pp, ap, pm, am, sig) if sig.det() > 0 else None
                if S is not None: break
            B, Sp, S0, Sm = S; ok = True
            for t in (1, R(3, 2)):
                M = t*Sp + S0 + Sm/t; A = -M*eta
                ok &= (M*eta*M - etai).is_zero_matrix and (M - M.T).is_zero_matrix and posdef(M)
                for i, j in itertools.combinations(range(7), 2):
                    ei = sp.eye(7); ok &= (A*cross(ei[:, i], ei[:, j]) - cross(A[:, i], A[:, j])).is_zero_matrix
            F = fields(S); lam, tau, nu, m, z = F
            ok &= cc(lam.det() - tau) == 0 and all(posdef(lam.subs(x, R(k, 4))) for k in (-3, 0, 3))
            av = sp.Matrix(ap); bv = sp.Matrix(am)
            ok &= (lam.subs(x, 1)*av).is_zero_matrix and (lam.subs(x, -1)*bv).is_zero_matrix and lam.subs(x, 1).trace() > 0 and lam.subs(x, -1).trace() > 0
     
[... 4792 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:53:48

````
command:
cd /PAPERS; F=1712.01764.txt; grep -n "D.2\|Theorems* *2\|lens" $F | cut -c1-330 | sed -n 1,40p; echo; sed -n 1957,2027p $F | grep -v '^$' | cut -c1-420; cd ../PC-4324; python3 -I /TOOLS/list_issues.py PC-4324 | tail -3; sed -n 224,229p out/verify.py >/dev/null; sed -n 493,560p out/verify.py; cat notes.md | tail -12 | cut -c1-300; sed -n 52,68p notes_review.md | cut -c1-900
````

### TOOL RESULT  2026-12-25T02:53:48

````
55:This program has been initiated in the work of Hollands [ 21 ] (see also [ 41 ] ), who proved an extension of ( 1.1 ) to $D>4$ for vacuum spacetimes, possibly with a positive cosmological constant. The $(D-2)$-dimensional MOTS $\mathcal{B}$ was assumed to admit a $U(1)^{D-3}$ isometry group. This requirement implies that $\ma
63:It is worthwhile to elaborate on this point. The term near-horizon geometry refers to the precise notion of the spacetime geometry in a neighborhood of a degenerate Killing horizon (for a comprehensive review, see [ 30 ] ). For example, the near-horizon geometry associated to the extreme Reissner-Nordström horizon is a produ
115:for each homology class $[\mathcal{C}]\in H_{2}(\mathcal{B})$. From the $D=4$ setting, this may seem reminiscent of the magnetic charge, however in $D=5$ it turns out that there is no natural notion of a conserved magnetic charge [ 2 ] . Note that if $\mathcal{B}=S^{3}$ (or indeed any lens space), $H_{2}(\mathcal{B})$ is tri
133:###### Theorem 2.1 .
154:###### Theorem 2.2 .
178:###### Theorem 2.3 .
180:Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. If $\mathcal{B}$ is a bi-axisymmetric stable MOTS diffeomorphic to the lens space $L(p,1)$, with $\mathcal{J}_{1}=-\mathcal{J}_{2}=\mathcal{J}$ and $4Q^{3}\geq 3p\sqrt{3}\pi\mathcal{J}^{2}$ then
186:and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme supersymmetric black lens solution [ 32 , 39 ] .
197:###### Theorem 2.4 .
715:first transform the lens direction vectors to that of the sphere. Namely set
911:It turns out that the two classes of functionals may be expressed in a unified fashion with the help of a parameter $s$, which takes the value 0 for the lens family of topologies and the value 1 for the topology $S^{1}\times S^{2}$. The relation
1391:Proof of Theorems 2.1 , 2.2, 2.3 .
1411:Before proceeding to the proof of Theorem 2.4 we need a preliminary result.
1472:Proof of Theorem 2.4 .
1508:hence $\hat{\Psi}=\Psi$, $\hat{\Psi}_{0}=\Psi_{0}$. Furthermore $\mathcal{I}_{S^{3}}(\Psi)=\mathcal{I}_{S^{3}}(\Psi_{0})$, which as in the above proof of Theorems 2.1 , 2.2, and 2.3 yields $\Psi=\Psi_{0}$ up to isometry in the target symmetric space. From here the same arguments apply to show that $(\mathcal{B},\gamma,F)$ m
1961:There is a classification (without any isometry assumptions) of possible BPS near-horizon geometry solutions $(g,F)$ [ 35 ] . The only possibilities are: (i) $S^{1}\times S^{2}$ with a product metric and the $S^{2}$ metric is round; (ii) $S^{3}$ with a homogeneously squashed $SU(2)\times U(1)$ metric or a lens space quotien
1971:(D.2)
1999:Observe that the angular momentum associated to $\partial_{\phi^{2}}$ vanishes. However, the angular momenta defined on the horizon need not equal the ones computed at spatial infinity because the gauge fields carry angular momenta in the black hole exterior. This is related to the fact the Maxwell equation has a ‘source�
2081:(D.20)
2359:Supersymmetric black holes with lens-space topology.
2419:Supersymmetric black lenses in five dimensions.

## Appendix D Lens Space $L(n,1)$ Horizons
The supergravity theory discussed here admits special classes of supersymmetric (BPS) solutions. These are solutions which admit Killing spinors with respect to an appropriate connection. Within the class of BPS solutions, there are asymptotically flat black hole solutions that must saturate the bound $M=\sqrt{3}Q$ [ 20 ] . A BPS black hole is necessarily extreme (see e.g. [ 28 ] ), so they immediately give rise to n
There is a classification (without any isometry assumptions) of possible BPS near-horizon geometry solutions $(g,F)$ [ 35 ] . The only possibilities are: (i) $S^{1}\times S^{2}$ with a product metric and the $S^{2}$ metric is round; (ii) $S^{3}$ with a homogeneously squashed $SU(2)\times U(1)$ metric or a lens space quotient thereof. There is also a $T^{3}$ possib
[... 10663 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:54:16

````
command:
cd /WORK; sed -n 154,176p /PAPERS/1712.01764.txt | grep -v '^$' | cut -c1-600; sed -n 1391,1409p /PAPERS/1712.01764.txt | grep -v '^$' | cut -c1-900; grep -n "Dg" out/verify.py | head -5; sed -n 30,66p out/verify.py; sed -n 333,348p out/verify.py; grep -n "Proposition 5\|Prop. 5" out/proof.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T02:54:16

````
###### Theorem 2.2 .
Let $(M,\mathbf{g},F)$ be a bi-axisymmetric solution of 5-dimensional minimal supergravity with $\Lambda=0$. Let $\mathcal{B}$ be a bi-axisymmetric stable MOTS diffeomorphic to $S^{1}\times S^{2}$ with $\mathcal{J}_{1}$, $\mathcal{J}_{2}$ representing the angular momentum associated with $S^{1}$, $S^{2}$ respectively.
(a)
If $Q=0$ and $\mathcal{J}_{2}=0$ then
(2.11)
$A\geq 4\pi\sqrt{\frac{\pi|\mathcal{J}_{1}\mathcal{D}^{3}|}{3\sqrt{3}}},$
and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme singly-spinning dipole black ring.
(b)
If $Q=0$ and $\mathcal{J}_{2}^{2}\geq\frac{\pi}{12\sqrt{3}}\mathcal{J}_{1}\mathcal{D}^{3}$ then
(2.12)
$A\geq 8\pi\sqrt{\mathcal{J}^{2}_{2}-\frac{\pi}{12\sqrt{3}}\mathcal{J}_{1}\mathcal{D}^{3}},$
and equality holds if and only if $(\mathcal{B},\gamma,F)$ arises from the near-horizon geometry of an extreme magnetic boosted Kerr string.
Proof of Theorems 2.1 , 2.2, 2.3 .
From the spacetime $(M,\mathbf{g},F)$ and stable MOTS we obtain the map $\Psi$ as explained in Sections 5 and 6 .
Since $\Lambda=0$ it holds that $\alpha_{\xi}=1$, so that by Proposition 6.1
(8.1)
$A\geq\frac{4\sqrt{3}\pi^{2}}{p}e^{\frac{\mathcal{I}_{\mathcal{B}}(\Psi)-\beta^{s}_{1}}{2}}.$
Let $\Psi_{0}$ be the renormalized harmonic map arising from the near horizon geometry of the relevant model extreme black hole (mentioned in the statement of each theorem) having angular momentum and charges that agree with those of the given MOTS. Then according Theorem 7.1
(8.2)
$\frac{4\sqrt{3}\pi^{2}}{p}e^{\frac{\mathcal{I}_{\mathcal{B}}(\Psi)-\beta^{s}_{1}}{2}}\geq\frac{4\sqrt{3}\pi^{2}}{p}e^{\frac{\mathcal{I}_{\mathcal{B}}(\Psi_{0})-\beta^{s}_{1}}{2}}=A_{0},$
where $A_{0}$ is the area of the horizon for the relevant model extreme black hole. Note that the equality in ( 8.2 ) follows from the fact that the function $\mathcal{M}$ vanishes
at $\Psi_{0}$, as is shown in Section 5 . In the appendices the value of $A_{0}$ is computed in terms of angular momentum and charges. This, together with ( 8.1 ) and ( 8.2 ) yields the desired area-angular momentum-charge inequality for each theorem.
In the case this inequality is saturated, we must have $\mathcal{I}_{\mathcal{B}}(\Psi)=\mathcal{I}_{\mathcal{B}}(\Psi_{0})$ which implies by the gap bound that $\mathrm{dist}_{G_{2(2)}/SO(4)}(\tilde{\Psi},\tilde{\Psi}_{0})$ is constant.
Since $\Psi$ realizes the infimum of the functional $\mathcal{I}_{\mathcal{B}}$, it is a critical point and hence a harmonic map. According to [ 1 ] the two maps $\Psi$ and $\Psi_{0}$ must then be related by an isometry in the target symmetric space. The Maxwell field $F$ may then be reconstructed from $\Psi$ via ( 4.15 ), and thus $(\mathcal{B},\gamma,F)$ must arise from the relevant near horizon geometry.
∎

T1 = mat({(1,7):2, (5,3):-1, (6,2):1, (7,4):1})
T2 = mat({(2,7):2, (4,3):1, (6,1):-1, (7,5):1})
XX = mat({(1,5):-1, (2,4):1, (6,7):-2, (7,3):-1})
Z1 = mat({(1,3):-1, (6,4):1})
Z2 = mat({(2,3):-1, (6,5):1})
eta = mat({(1,4):-1, (4,1):-1, (2,5):-1, (5,2):-1, (3,6):-1, (6,3):-1, (7,7):2})
etai = eta.inv()
D0 = sp.diag(1, 1, 1, 1, 1, 1, R(1, 2))
PHI = {}
for t in ((1,2,3), (1,4,7), (2,5,7), (3,6,7), (4,5,6)):
    for p in itertools.permutations(range(3)):
        PHI[tuple(t[k]-1 for k in p)] = int(sp.LeviCivita(*p))

def zero(A): return all(sp.expand(t) == 0 for t in A)
def comm(A, B): return A*B - B*A
def gl2(a11, a12, a21, a22):
    A = sp.Matrix([[a11, a12], [a21, a22]]); m = sp.zeros(7, 7); tr = a11 + a22
    for i in (0, 1):
        for j in (0, 1):
            m[i, j] = A[i, j]; m[3+i, 3+j] = -A[j, i]
    m[2, 2] = -tr; m[5, 5] = tr
    return m
LOW = [T1, T2, XX, Z1, Z2]
OPP = [D0*g.T*D0.inv() for g in LOW]
GL = [gl2(1,0,0,0), gl2(0,1,0,0), gl2(0,0,1,0), gl2(0,0,0,1)]
G2 = LOW + OPP + GL

def expn(A):
    S = sp.eye(7); P = sp.eye(7)
    for k in range(1, 7):
        P = (P*A/k).applyfunc(sp.expand); S += P
    return S.applyfunc(sp.expand)
def 
[... 1860 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:54:37

````
command:
cd /WORK; cat > scripts/edit3.py <<'E'
import sys
p = sys.argv[1]; s = open(p).read()
new = '''def part_lens_family():
    """black lens family, arXiv:1712.01764, (D.3) to (D.7), for symbolic n, alpha, beta. x = -cos(theta), rods (n/2, 1) and (n/2, -1)"""
    print("Published black lens family L(n,1), symbolic n, alpha, beta")
    al, be, n = sp.symbols('alpha beta n', positive=True); c = -x; h = R(1, 2); jj = 2*al**3 - be**2      # jj = j^2
    k = 4*jj/(n**2*al**2); s2 = 1 - x**2
    lam = sp.Matrix([[k, k*n*c/2], [k*n*c/2, k*n**2*c**2/4 + 2*al*s2]]); tau = cc(lam.det())
    nu = (-2*be/(n*al), -be*c/al); m = -4*al*c/n; z = (16*be*c/n**2, -4*be*s2/n)                         # psi = -sqrt3 nu, chi = sqrt3 mu
    ap, am = (n/2, sp.Integer(1)), (n/2, sp.Integer(-1)); e = lambda f, s: sp.sympify(f).subs(x, s)
    pp, pm = [[e(f, s) for f in (*nu, m, *z)] for s in (1, -1)]
    ok = all(cc(sum(a[i]*q[i] for i in (0, 1))) == 0 for a, q in ((ap, pp), (am, pm)))
    ok &= all((lam.subs(x, s)*sp.Matrix(a)).applyfunc(cc).is_zero_matrix for a, s in ((ap, 1), (am, -1)))
    check(1, "rods (n/2,1), (n/2,-1), and the printed potentials are in the canonical gauge", ok)
    X, j1, j2 = cc(pp[2] - pm[2]), cc(pp[3] - pm[3]), cc(pp[4] - pm[4])                                  # Q = (sqrt3 pi/4) X, J = (pi/4) j
    ok = cc(X - 8*al/n) == 0 and cc(j1 + 32*be/n**2) == 0 and j2 == 0
    check(1, "potentials give Q = 2 sqrt3 pi alpha/n, J_1 = -8 pi beta/n^2, J_2 = 0", ok)
    B = cc((W(pp, ap).T*eta*W(pm, am)).det()); det = ap[0]*am[1] - ap[1]*am[0]; jp = n*j1/2
    ok = cc(B + 256*jj/n**2) == 0 and cc(B - jp**2 - det*X**3) == 0
    check(1, "B = (a+.j)(a-.j) + det(a+,a-) X^3 = -256 (2 alpha^3 - beta^2)/n^2, so F = -16 pi^2 (2 alpha^3 - beta^2)/n^2", ok)
    Lp, Lm = cone(lam, tau, ap, 1), cone(lam, tau, am, -1)
    check(1, "limits of the metric (D.3): L+ = L- and L+ L- = 256/B^2 for every n", cc(Lp - Lm) == 0 and cc(Lp*Lm*B**2 - 256) == 0)
    # area element sqrt(det gamma) = 4 j sin(theta)/n, so A = 4 pi^2 * 8 j/n. In units of pi^4: A^2 = 1024 j^2/n^2, 64 pi^2 |F| = 4 pi^4 |B|
    A2 = (4*integrate_const(cc(k*4*al**2*s2/s2), n, jj))
    ok = cc(A2 - 1024*jj/n**2) == 0 and cc(A2 + 4*B) == 0
    check(2, "area of the metric (D.3): A = 32 pi^2 sqrt(2 alpha^3 - beta^2)/n = 8 pi sqrt|F|", ok)
    # printed formula 8 pi sqrt(4 n Q^3/(3 sqrt3 pi) - n^2 J^2), in the units of B: n X^3 - n^2 jJ^2 with J = (pi/4) jJ
    pr = lambda jJ: cc(4*(n*X**3 - n**2*jJ**2) - A2)
    check(2, "printed formula (D.7) with the printed J_1 = -4 pi beta/n^2 gives the same area, and |a+.J| = |a-.J| = n |printed J_1|", pr(-16*be/n**2) == 0 and cc(jp - n*(-16*be/n**2)) == 0)
    check(2, "negative control: (D.7) with the value -8 pi beta/n^2 of the potentials misses the area", pr(j1) != 0)
    # the family is an instance of the general solution: read sigma from the leading coefficient at x = 1
    Ni = N(*nu, m, *z); Dg = sp.diag(lam, sp.Matrix([[1/tau]]), lam.inv(), sp.Matrix([[tau]]), sp.Matrix([[h]]))
    M = (Ni*Dg*Ni.T*(1 - x**2)).applyfunc(cc); Sp = (M.subs(x, 1)/4).applyfunc(cc)
    w = W(pp, ap); g = (w.T*w).inv(); sig = (g*w.T*Sp*w*g).applyfunc(cc)
    _, S1, S0, S2 = geodesic(pp, ap, pm, am, sig)
    ok = (S1*(1 + x)**2 + S0*(1 - x**2) + S2*(1 - x)**2 - M).applyfunc(cc).is_zero_matrix
    check(3, "the family, with all its potentials, is the general solution for its end data and one positive matrix sigma", ok)

'''
new = new.replace("(4*integrate_const(cc(k*4*al**2*s2/s2), n, jj))", "64*cc(k*4*al**2*s2/s2)")
a = "# ---------------------------------------------------------------- Part C: 5D"
assert s.count(a) == 1; s = s.replace(a, new + a)
old = 'part_B_ring_gauge(store); part_C'; assert old in s; s = s.replace(old, 'part_B_ring_gauge(store); part_lens_family(); part_C')
old = 'f"negative control {kind} {a}, B={B}: product'; assert old in s; s = s.replace(old, 'f"negative control {kind} {a}, lambda_22(1)={l}, B={B}: product')
open(p, 'w').write(s)
E
cp out/verify.py runs/verify_before_review.py; python3 -I scripts/edit3.py out/verify.py
sed -n '/^def part_lens_family/,/^# -----/p' out/verify.py | grep -n "A2 =" ; cd out; time python3 -I verify.py > ../runs/v3.log 2>&1; echo rc $?; grep -n -A9 "Published black" ../runs/v3.log | cut -c1-170; grep -v "\[ok\]" ../runs/v3.log | tail -14 | cut -c1-200
````

### TOOL RESULT  2026-12-25T02:55:12

````
22:    A2 = 64*cc(k*4*al**2*s2/s2)

real	0m35.282s
user	0m35.079s
sys	0m0.176s
rc 0
104:Published black lens family L(n,1), symbolic n, alpha, beta
105-  [ok] (1) rods (n/2,1), (n/2,-1), and the printed potentials are in the canonical gauge
106-  [ok] (1) potentials give Q = 2 sqrt3 pi alpha/n, J_1 = -8 pi beta/n^2, J_2 = 0
107-  [ok] (1) B = (a+.j)(a-.j) + det(a+,a-) X^3 = -256 (2 alpha^3 - beta^2)/n^2, so F = -16 pi^2 (2 alpha^3 - beta^2)/n^2
108-  [ok] (1) limits of the metric (D.3): L+ = L- and L+ L- = 256/B^2 for every n
109-  [ok] (2) area of the metric (D.3): A = 32 pi^2 sqrt(2 alpha^3 - beta^2)/n = 8 pi sqrt|F|
110-  [ok] (2) printed formula (D.7) with the printed J_1 = -4 pi beta/n^2 gives the same area, and |a+.J| = |a-.J| = n |printed J_1|
111-  [ok] (2) negative control: (D.7) with the value -8 pi beta/n^2 of the potentials misses the area
112-  [ok] (3) the family, with all its potentials, is the general solution for its end data and one positive matrix sigma
113-Part C: 5D field equations R_ab = F_ac F_b^c/2 - g_ab F^2/12, d*F + F^F/sqrt3 = 0
Part A: exact algebra
Part B: exact rational solutions
  balanced examples
Published black lens family L(n,1), symbolic n, alpha, beta
Part C: 5D field equations R_ab = F_ac F_b^c/2 - g_ab F^2/12, d*F + F^F/sqrt3 = 0

CLAIM 1: PASS  (27 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
CLAIM 2: PASS  (30 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
CLAIM 3: PASS  (25 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
CLAIM 4: PASS  (36 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
CLAIM 6: PASS  (24 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
time 35 s
````

### TOOL CALL Bash  2026-12-25T02:55:26

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("    # area element sqrt(det gamma) = 4 j sin(theta)/n, so A = 4 pi^2 * 8 j/n. In units of pi^4: A^2 = 1024 j^2/n^2, 64 pi^2 |F| = 4 pi^4 |B|\n    A2 = 64*cc(k*4*al**2*s2/s2)\n",
  "    # det gamma = 2 alpha det lam = c0 sin^2(theta) with constant c0, so A^2 = (4 pi^2 * 2)^2 c0. In units of pi^4: A^2 = 64 c0 and 64 pi^2 |F| = 4 |B|\n    A2 = 64*cc(2*al*tau/s2)\n")
r("    ok = (S1*(1 + x)**2 +","    t = sp.symbols('t', positive=True); pos = lambda f: all(co > 0 for co in sp.Poly(sp.expand(sp.numer(sp.together(f.subs(al, ((be**2 + t)/2)**R(1, 3))))), be, t, n).coeffs()) if al not in f.free_symbols else None\n    ok = (S1*(1 + x)**2 +")
open(p,'w').write(s)
E
cat > scripts/lens.py <<'E'
import sys
sys.dont_write_bytecode = True
src = open(sys.argv[1]).read().replace("if __name__ == '__main__':", "if False:")
src = src.replace("    _, S1, S0, S2 = geodesic(pp", "    print('sigma', sig, 'det', sp.factor(sig.det()), 'L+/16', sp.factor(Lp/16))\n    _, S1, S0, S2 = geodesic(pp")
exec(compile(src, 'v', 'exec')); part_lens_family()
E
python3 -I scripts/lens.py out/verify.py 2>&1 | tail -14 | cut -c1-400
````

### TOOL RESULT  2026-12-25T02:55:31

````
Published black lens family L(n,1), symbolic n, alpha, beta
  [ok] (1) rods (n/2,1), (n/2,-1), and the printed potentials are in the canonical gauge
  [ok] (1) potentials give Q = 2 sqrt3 pi alpha/n, J_1 = -8 pi beta/n^2, J_2 = 0
  [ok] (1) B = (a+.j)(a-.j) + det(a+,a-) X^3 = -256 (2 alpha^3 - beta^2)/n^2, so F = -16 pi^2 (2 alpha^3 - beta^2)/n^2
  [ok] (1) limits of the metric (D.3): L+ = L- and L+ L- = 256/B^2 for every n
  [ok] (2) area of the metric (D.3): A = 32 pi^2 sqrt(2 alpha^3 - beta^2)/n = 8 pi sqrt|F|
  [ok] (2) printed formula (D.7) with the printed J_1 = -4 pi beta/n^2 gives the same area, and |a+.J| = |a-.J| = n |printed J_1|
  [ok] (2) negative control: (D.7) with the value -8 pi beta/n^2 of the potentials misses the area
sigma Matrix([[alpha*n**2/(64*alpha**3 - 32*beta**2), 0], [0, 1/(8*alpha)]]) det n**2/(256*(2*alpha**3 - beta**2)) L+/16 n**2/(256*(2*alpha**3 - beta**2))
  [ok] (3) the family, with all its potentials, is the general solution for its end data and one positive matrix sigma
````

### TOOL CALL Bash  2026-12-25T02:55:40

````
command:
cd /WORK; sed -n 1,27p out/proof.md | cut -c1-500; sed -n 160,185p out/proof.md | cut -c1-400; grep -n "for n in\|store\b" out/verify.py | sed -n 1,12p; sed -n '/^def part_C/,/^def pub/p' out/verify.py | head -12; sed -n 1,8p out/sources.md | cut -c1-300; tail -4 out/sources.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T02:55:40

````
# Balancing conditions for biaxial near-horizon geometries of 5D minimal supergravity

## 0. Setting and results

All conventions are those of Alaee, Khuri and Kunduri, arXiv:1812.08285 (called [AKK]). The theory is
`R_ab = F_ac F_b^c/2 - g_ab F^2/12`, `d*F + F^F/sqrt3 = 0`. A biaxial near-horizon geometry with `A_H = 8 pi^2` is

    g = Xi(-r^2 dv^2 + 2 dv dr) + dx^2/tau + lam_ij (dphi^i + b^i r dv)(dphi^j + b^j r dv),   tau = det lam,
    F = d[ a r dv - psi^i (dphi^i + b^i r dv) ],     Xi tau = 1 - x^2,    x in (-1,1).

The potentials `chi`, `zeta^i` are defined by [AKK, (3.18), (3.20)]. With `w = psi^1 dpsi^2 - psi^2 dpsi^1`,

    Ups = dchi + w/sqrt3,        Theta^i = dzeta^i + psi^i (dchi + w/(3 sqrt3)).

Charges [AKK, (3.42) to (3.44)]: `Q = (pi/4)[chi]`, `J_i = (pi/4)[zeta^i]`, `D = a^i(psi^i(-1) - psi^i(1))` for a ring,
where `[f] = f(1) - f(-1)`.

**Definition (solution).** Let `a_+`, `a_-` be nonzero vectors. A solution with rods `a_+`, `a_-` is a smooth set
`(lam > 0, psi, chi, zeta)` on `(-1,1)` that satisfies the field equations in the reduced form of [AKK, Section 3.2]:
the harmonic map equation for the target metric G of [AKK, (3.28)] and `G(X',X') = 1/(1-x^2)^2`. At `x = 1` and `x = -1` the
potentials have finite limits, and `lam` has a finite limit of rank one whose kernel is spanned by `a_+`, respectively `a_-`.
Conical singularities are allowed. The topology is `S^3` for `det(a_+,a_-) = +-1`, the ring `S^1 x S^2` for `a_- = +-a_+`,
and `L(p,q)` for `a_+ = (1,0)`, `a_- = (q,p)`.

The two limits of the problem are `L_+- = lim_{x -> +-1} (1-x^2)^2 / (tau lam_ij a_+-^i a_+-^j)`.

**Gauge.** A constant shift `psi -> psi + c` changes `chi` and `zeta` (Lemma 9). The canonical gauge is

For `L_+` put `y = e^{-2s}`. By Lemma 2(c) `N` is a rational function of `y`, finite at `y = 0`, so analytic there, and so are `tau/y` and `y lam^-1`, hence also
`lam = (tau/y) adj(y lam^-1)`. Choose `c` with `det(a_+,c) = 1`. Then `lam(1) a_+ = 0` gives `a_+^T lam c = O(y)`, while `c^T lam c -> k/t` since `(n.c)^2 = 1`. From
`(a_+^T lam a_+)(c^T lam c) - (a_+^T lam c)^2 = tau` we get `a_+^T lam a_+ / tau -> t/k`. Finally `1 - x^2 = 4y(1+O(y))` and `tau = y/t (1+O(y))`, so
`L_+ = lim (1-x^2)^2/(tau^2 t/k) = 16 t k` and `Xi(1) = lim (1-x^2)/tau = 4t`. The other end is the same with `s -> -s`. ∎

## 3. Theorem 1

For end data put `B = det( W(P_+,a_+)^T eta W(P_-,a_-) )`.

**Proposition 5.** `L_+ L_- B^2 = 256`. In particular `B != 0`.

*Proof.* Since `M` is in `O`, `M eta M = eta^-1` by Lemma 1(a),(d), so `M eta M eta M = M`. The matrix `eta` pairs the `2`-eigenspace of `H` only with the `-2`-eigenspace and the kernel with
itself, because `H^T eta = -eta H`. The matrices `S_a`, `a = +,0,-`, are symmetric with range in the eigenspace of `H` for `2, 0, -2`. So `S_a eta S_b = 0` unless `b = -a`, and the only products `S_a eta S_b eta S_c`
that do not vanish have `(b,c) = (-a,a)`. Comparison of the coefficients of `e^{2s}` gives `S_+ eta S_- eta S_+ = S_+`. Insert (3) with `Σ = diag(t,k)`, `Σ' = diag(t',k')`,
`Gm = W_+^T eta W_-`: `W_+ Σ Gm Σ' Gm^T Σ W_+^T = W_+ Σ W_+^T`. As `W_+` has rank 2, `Σ Gm Σ' Gm^T Σ = Σ`, and the determinant gives `(tk)(t'k') B^2 = 1`. Use (4). ∎

**Proposition 6.** Let `Q = (sqrt3 pi/4) X`, `J_i = (pi/4) j_i`, `D = sqrt3 d`. In the canonical gauge

    S^3, L(p,q), a_+ = (1,0), a_- = (q,p):   B = j_1 (q j_1 + p j_2) + p X^3,
    ring:                                     B = j_1^2 - 3 d X j_1 + 3 d^2 X^2 - d^3 j_2,

and `F = (pi^2/16) B`. The value of `B` does not depend on the remaining end values of `psi`.

*Proof.* Left multiplication of `N` by `exp(m0 X + z0.Z)` adds the constants `m0`, `z0` to `mu`, `zeta`, and it preserves `eta`. So we may take `chi(-1) = zeta(-1) = 0`. Then
`P_+ = (nu(1), X, j)` and `P_- = (nu(-1),0,0)`. In the canonical gauge `nu(1) = (0,r)`, `nu(-1) = s'(p,-q)` for lenses, and `nu(1) = (d,0)`, `nu(-1) = (0,s')` for the ring.
16:RESULT = {n: [] for n in range(1, 7)}
256:    store = []
282
[... 3394 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:56:24

````
command:
cd /WORK; cat > scripts/edit4.py <<'E'
import json
def ed(p, reps):
    s = open(p).read()
    for a, b in reps:
        assert s.count(a) == 1, (p, s.count(a), a[:70]); s = s.replace(a, b)
    open(p, 'w').write(s)
v = open('out/verify.py').read()
i = v.index("    t = sp.symbols('t', positive=True); pos = "); j = v.index("\n", i)
v = v[:i] + "    ok = (sig - sp.diag(al*n**2/(32*jj), 1/(8*al))).applyfunc(cc).is_zero_matrix      # positive because alpha > 0 and j^2 > 0" + v[j:]
v = v.replace("    ok = (S1*(1 + x)**2 +", "    ok &= (S1*(1 + x)**2 +"); v = v.replace("end data and one positive matrix sigma\"", "end data and sigma = diag(alpha n^2/(32 j^2), 1/(8 alpha)) > 0\"")
a = "    # the family is an instance of the general"; assert v.count(a) == 1
v = v.replace(a, '''    # Theorem 2.2 there: at Q = 0 the area is 8 pi sqrt(J_2^2 - pi J_1 D^3/(12 sqrt3)), J_1 the S^1 spin and J_2 the S^2 spin
    Js1, Js2, D_ = sp.symbols('Js1 Js2 D_'); f0 = sp.pi**2/16*Bcan('ring', 0, 4*Js2/sp.pi, 4*Js1/sp.pi, d=D_/sp.sqrt(3))
    check(1, "ring at Q = 0: F = J_S2^2 - pi J_S1 D^3/(12 sqrt3), as in arXiv:1712.01764, (2.11), (2.12), with the labels swapped", sp.simplify(f0 - Js2**2 + sp.pi*Js1*D_**3/(12*sp.sqrt(3))) == 0)
''' + a)
v = v.replace('print("Published black lens family L(n,1), symbolic n, alpha, beta")', 'print("Published area laws: black lens family L(n,1) with symbolic n, alpha, beta, and the ring at Q = 0")')
open('out/verify.py', 'w').write(v)

ed('out/proof.md', [
("Thus the existence statement of [AKK, Theorem 2.1] needs the extra hypothesis `F != 0`.",
 "Thus the existence statement of [AKK, Theorem 2.1] needs the extra hypothesis `F != 0`. Here \"solution\" has the meaning of the definition above:\nthe potentials are finite at both poles, and `lam` has a finite limit of rank one there with the prescribed kernel."),
("proved for the boosted Kerr string in arXiv:1712.01764, Theorem 2.2, and conjectured",
 "proved for the boosted Kerr string in arXiv:1712.01764, Theorem 2.2, (2.11), (2.12) (there `J_1` is the `S^1` spin and `J_2` the `S^2` spin, the opposite of our labels,\n  and after the swap both formulas agree with F at `Q = 0`), and conjectured"),
("- arXiv:1104.2260, Section 4, gives the functional form",
 "- For `L(p,1)` a special case is arXiv:1712.01764, Theorem 2.3, whose equality case is the supersymmetric black lens family of its Appendix D. Its formula looks different from ours because\n  the spins are normalised differently. Remark 4 in Section 9 gives the comparison, and both formulas give the same area on that family.\n- arXiv:1104.2260, Section 4, gives the functional form"),
("  The proof below does not use it.",
 "  The value of the pairing is also an instance of a known quantity. For two transverse flags the Gromov product is defined by `log( |phi(v)| / (|phi| |v|) )` in suitable representations\n  (arXiv:2202.02213, Section 4.7). Proposition 5 is its instance for the plane representation of `G2(2)`, up to normalisation: `B` is the pairing `phi(v)` of the two end planes, and `L_+`, `L_-` carry the two norms.\n  The proof below is self-contained and uses neither reference."),
("   (In the last term of (4.21a) we read `Gamma` instead of `Gamma^2`, as the symmetry between the two angles and the constancy of `gamma_yy det lam` require.)\n4. *What",
"""   This uses our own reading of one printed formula. In the last term of (4.21a) we read `Gamma` instead of `Gamma^2`, as the symmetry between the two angles and the constancy of `gamma_yy det lam` require.
   The source does not state this correction. No theorem above depends on it.
4. *Comparison with the published lens theorem.* arXiv:1712.01764, Theorem 2.3, states for `L(p,1)` with `J_1 = -J_2 = J` that `A >= 8 pi sqrt(4pQ^3/(3 sqrt3 pi) - p^2 J^2)`, with equality
   for the supersymmetric black lens. Our table with `q = 1` and `J_1 = -J_2 = J` gives `F = 4pQ^3/(3 sqrt3 pi) - (p-1) J^2`. The letters mean different things in the two formulas. The family itself decides the comparison.
   - *Family.* Its Appendix D gives the metric (D.3) on `L(n,1)` and the potentials (D.4), (D.5) with parameters `alpha > 0`, `j^2 = 2 alpha^3 - beta^2 > 0`. Put `x = -cos(theta)`. The vectors that vanish at `x = 1` and `x = -1`
     are `a_+ = (n/2, 1)` and `a_- = (n/2, -1)`, so `p = det(a_+,a_-) = -n`. The printed potentials satisfy `a_+.psi(1) = 0 = a_-.psi(-1)`, which is our canonical gauge.
     (For odd `n` these vectors are not integral in the basis `phi^1`, `phi^2`. The matrix C of (D.10) has determinant 1 and leads to an integral basis with rods `(1,0)` and `(1,n)`. F does not change under it.)
   - *Our formula.* The rule `J_i = (pi/4)[zeta^i]`, `Q = (pi/4)[chi]` applied to (D.4), (D.5) gives `Q = 2 sqrt3 pi alpha/n`, `J_1 = -8 pi beta/n^2`, `J_2 = 0`. So `J_+ = J_- = (n/2) J_1 = -4 pi beta/n` and

         F = J_+ J_- + 4 p Q^3/(3 sqrt3 pi) = 16 pi^2 beta^2/n^2 - 32 pi^2 alpha^3/n^2 = -16 pi^2 (2 alpha^3 - beta^2)/n^2.

     Hence `8 pi sqrt|F| = 32 pi^2 sqrt(2 alpha^3 - beta^2)/n`, which is the area of the metric (D.3).
   - *Printed formula.* (D.6) prints the same `Q` and `J_2`, and `J_1 = -4 pi beta/n^2`, half of the value above. With the printed value, (D.7) reads `8 pi sqrt(4nQ^3/(3 sqrt3 pi) - n^2 J_1^2)` and gives the same area.
     The half is the spin along the angle `2 phi^1` of period `4 pi`, which that paper mentions after (D.3). We do not know whether this is the intended normalisation. We only state the two values and that the areas agree.
   - *Dictionary.* On the family `|J_+| = |J_-| = n |J_1 printed|`. So the term `p^2 J^2` of Theorem 2.3 equals `|J_+ J_-|` when its `J` is normalised as in (D.6), and then the two laws coincide.
     In the basis of `phi^1`, `phi^2` the family has `J_2 = 0`, and in the basis with rods `(1,0)`, `(1,n)` its second spin is also 0. The hypothesis `J_1 = -J_2` holds for it in the basis of the two collapsing vectors
     `a_+`, `-a_-`, where the spins are `J_+` and `-J_-`. In our table `J_1 = -J_2` refers to the basis with rods `(1,0)`, `(q,p)`. There it gives `J_+ = J`, `J_- = -(p-1) J`, which is another set of charges.
   `verify.py` checks all of this exactly with symbolic `n`, `alpha`, `beta`, and also that the family is our solution (6) with `σ = diag(alpha n^2/(32 j^2), 1/(8 alpha))`.
5. *What"""),
])
ed('out/README.md', [
("   Example without solution: `S^3` with `Q = 0`, `J_1 = 0`.",
 "   A solution means here: the reduced field equations hold on `(-1,1)`, the potentials are finite at both poles, and the metric on the torus has a finite limit of rank one there with the prescribed kernel.\n   Example without solution: `S^3` with `Q = 0`, `J_1 = 0`."),
("evaluates both limits exactly on 38 rational solutions, and inserts 34 of them into the 5D Einstein and Maxwell-Chern-Simons\nequations with separate code.",
 "evaluates both limits exactly on 38 rational solutions, and inserts 34 of them into the 5D Einstein and Maxwell-Chern-Simons\nequations with separate code. The other four are the unbalanced negative controls of claim 2 (two sets of charges, each with two values of `lam_22(1)`). Only their limits are used.\nIt also checks the published black lens family of arXiv:1712.01764, (D.3) to (D.7), with symbolic `n`, `alpha`, `beta`."),
("arXiv:1712.01764, Theorem 2.2, for one family, and a conjecture in",
 "arXiv:1712.01764, Theorem 2.2, for one family (there `J_1` is the `S^1` spin and `J_2` the `S^2` spin, the opposite of our labels), and a conjecture in"),
("- The closest earlier result is arXiv:1712.01764, Theorems 2.1 to 2.3.\n",
"""- The closest earlier result is arXiv:1712.01764, Theorems 2.1 to 2.3.
- Comparison with its Theorem 2.3 for `L(p,1)`, `A >= 8 pi sqrt(4pQ^3/(3 sqrt3 pi) - p^2 J^2)` for `J_1 = -J_2 = J`. This looks different from our table because the spins are normalised in another way.
  On its equality case, the black lens family of its Appendix D, the rods are `(n/2, 1)` and `(n/2, -1)`. The printed potentials (D.5) with `J = (pi/4)[zeta]` give `J_1 = -8 pi beta/n^2`, `J_2 = 0`, so `J_+ = J_- = (n/2) J_1`
  and `F = -16 pi^2 (2 alpha^3 - beta^2)/n^2`. The printed charge (D.6) is `J_1 = -4 pi beta/n^2`, half of that. Our formula with the first value and the printed formula with the second give the same area
  `32 pi^2 sqrt(2 alpha^3 - beta^2)/n`, which is the area of the metric. Details are in Remark 4 of Section 9 of `proof.md`.
- General principle behind claim 1: the pairing of two transverse flags (Gromov product, arXiv:2202.02213, Section 4.7, and arXiv:1701.09096 for opposite boundary points). Proposition 5 is its instance for the plane representation of `G2(2)`.
"""),
])
p = 'out/summary.json'; d = json.load(open(p))
a = "which corrects the existence statement of Theorem 2.1 of that paper (S^3 with Q = J_1 = 0 has no solution)"; assert a in d['result']
d['result'] = d['result'].replace(a, "where a solution has finite potentials and a rank one metric at both poles, so the existence statement of Theorem 2.1 of that paper needs this hypothesis (S^3 with Q = J_1 = 0 has no solution)")
d['checker_note'] = "verify.py checks the finite algebra of the proof exactly, evaluates both limits on 38 exact rational solutions (four of them are unbalanced negative controls), and inserts the other 34 into the full 5D Einstein and Maxwell-Chern-Simons equations with separate exact code. It also checks the published black lens family for symbolic n, rebuilds a published S^3 family from its charges and moduli, has negative controls, and runs in under a minute."
i = [k for k, t in enumerate(d['sources']) if '1712.01764' in t]; assert len(i) == 1
d['sources'][i[0]] = "Alaee, Khuri, Kunduri, arXiv:1712.01764, https://arxiv.org/abs/1712.01764, Theorems 2.1 to 2.3, closest earlier result (area laws for special families), Appendix D, black lens family used as an exact test"
d['sources'].append("arXiv:2202.02213, https://arxiv.org/abs/2202.02213, Section 4.7, Gromov product of transverse flags, general principle behind Proposition 5, not used in the proof")
k = [k for k, t in enumerate(d['notes']) if t.startswith('Closest earlier')][0]
d['notes'][k:k+1] = [d['notes'][k],
 "Comparison with arXiv:1712.01764, Theorem 2.3 for L(p,1): its formula has p^2 J^2 with J normalised as in its (D.6), J_1 = -4 pi beta/n^2. The printed potentials (D.5) give -8 pi beta/n^2, so |J_+| = |J_-| = n |printed J_1|. Both formulas then give the same area on its black lens family.",
 "Ring labels: here J_1 is the S^2 spin and J_2 the S^1 spin. arXiv:1712.01764, Theorem 2.2, uses the opposite labels and agrees with F at Q = 0 after the swap.",
 "General principle: Proposition 5 of the proof is an instance of the Gromov product of two transverse flags (arXiv:2202.02213, Section 4.7), for the plane representation of G2(2).",
 "In the external test with arXiv:2606.26263 we read Gamma instead of Gamma^2 in the last term of (4.21a). This is our reading, and no theorem depends on it."]
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
E
grep -n '^ "\|^  "' out/summary.json | head -2; cp -r out runs/out_before_review_texts; python3 -I scripts/edit4.py && (python3 -I scripts/lens.py out/verify.py | cut -c1-190; sed -n 1395,1396p /dev/null)
````

### TOOL CALL WebSearch  2026-12-25T02:56:25

````
query:
classification near-horizon geometries five-dimensional minimal supergravity U(1)^2 conical singularity balancing condition lens space ring charges G2(2)/SO(4) geodesic

mode:
standard
````

### TOOL RESULT  2026-12-25T02:56:28

````
2: [setup field],
3: "claim": "full solution",
Published area laws: black lens family L(n,1) with symbolic n, alpha, beta, and the ring at Q = 0
  [ok] (1) rods (n/2,1), (n/2,-1), and the printed potentials are in the canonical gauge
  [ok] (1) potentials give Q = 2 sqrt3 pi alpha/n, J_1 = -8 pi beta/n^2, J_2 = 0
  [ok] (1) B = (a+.j)(a-.j) + det(a+,a-) X^3 = -256 (2 alpha^3 - beta^2)/n^2, so F = -16 pi^2 (2 alpha^3 - beta^2)/n^2
  [ok] (1) limits of the metric (D.3): L+ = L- and L+ L- = 256/B^2 for every n
  [ok] (2) area of the metric (D.3): A = 32 pi^2 sqrt(2 alpha^3 - beta^2)/n = 8 pi sqrt|F|
  [ok] (2) printed formula (D.7) with the printed J_1 = -4 pi beta/n^2 gives the same area, and |a+.J| = |a-.J| = n |printed J_1|
  [ok] (2) negative control: (D.7) with the value -8 pi beta/n^2 of the potentials misses the area
  [ok] (1) ring at Q = 0: F = J_S2^2 - pi J_S1 D^3/(12 sqrt3), as in arXiv:1712.01764, (2.11), (2.12), with the labels swapped
sigma Matrix([[alpha*n**2/(64*alpha**3 - 32*beta**2), 0], [0, 1/(8*alpha)]]) det n**2/(256*(2*alpha**3 - beta**2)) L+/16 n**2/(256*(2*alpha**3 - beta**2))
  [ok] (3) the family, with all its potentials, is the general solution for its end data and sigma = diag(alpha n^2/(32 j^2), 1/(8 alpha)) > 0
````

### TOOL RESULT  2026-12-25T02:56:35

````
Web search results for query: "classification near-horizon geometries five-dimensional minimal supergravity U(1)^2 conical singularity balancing condition lens space ring charges G2(2)/SO(4) geodesic"

Links: [{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/1104.2260"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://ar5iv.arxiv.org/html/1104.2260"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://ar5iv.labs.arxiv.org/html/1104.2260"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0907.0410"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10105937"},{"title":"Existence and Uniqueness of Near-Horizon Geometries for 5-Dimensional Black Holes","url":"https://arxiv.org/pdf/1812.08285"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0907.0410v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1104.2260"},{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://arxiv.org/pdf/1104.2260"},{"title":"Classification of near-horizon geometries of extremal black holes","url":"https://arxiv.org/pdf/1306.2517"}]

The search turned up the general background for your query, but nothing on the specific conical-singularity, balancing-condition, lens-space, or G2(2)/SO(4) geodesic details.

- **Background classification work:** Kunduri and Lucietti's 2011 paper shows how near-horizon geometries can be determined in theories with hidden symmetry, and applies this to five-dimensional minimal supergravity, including a five-parameter solution with S1×S2 horizon topology (As an example we apply this to five dimensional minimal supergravity. We also construct an example of a five parameter near-horizon geometry solution to this theory with S1 × S2 horizon topology.).
- **Sigma-model target:** The same paper notes that the reduction of minimal ungauged supergravity has a non-linear sigma model description with target G2,2/SO(4) (For example, we will apply our general results to D=5 minimal ungauged supergravity, which has such a non-linear sigma model description with a target coset G2,2/SO(4)).
- **Full classification for supersymmetric cases:** A complete classification exists for supersymmetric near-horizon geometries in N=1 ungauged supergravity (a full classification was made for supersymmetric near-horizon geometries in 𝒩=1 ungauged supergravity [17]). A review also lists the maximally supersymmetric solutions, AdS3×S2, R^{1,1}×T^3, and a near-horizon geometry of the extremal black ring (Any supersymmetric near-horizon geometry of minimal supergravity is locally isometric to one of the following maximally supersymmetric solutions: AdS_3 × S^2 , R^{1,1} × T^3 , or the near-horizon geometry of the).
- **Non-supersymmetric and existence results:** Kunduri and Lucietti's static classification finds more static geometries than AdS2×S3 when assuming R×U(1)^2 symmetry, but a general classification even with rotational symmetry was not achieved (We are not able to provide a general classification of static near-horizon geometries even assuming rotational symmetries.). Alaee, Khuri, and Kunduri later proved existence of all possible bi-axisymmetric near-horizon geometries of 5D minimal supergravity (We prove existence of all possible bi-axisymmetric near-horizon geometries of 5-dimensional minimal supergravity.).

For the conical-singularity, balancing-condition, lens-space, and ring-charge specifics, a follow-up search on the Alaee–Khuri–Kunduri paper (arXiv 1812.08285) would be the most direct route.


````

### TOOL CALL Bash  2026-12-25T02:56:41

````
command:
cd /WORK; grep -n -i "five.param\|5.param\|five param" /PAPERS/1104.2260.txt | cut -c1-900 | head -14; echo ---; grep -n -i "five" out/README.md out/proof.md out/summary.json out/sources.md | cut -c1-260; grep -n "1104.2260" notes_literature.md | cut -c1-400 | head
````

### TOOL RESULT  2026-12-25T02:56:41

````
7:We consider the classification of near-horizon geometries in a general two-derivative theory of gravity coupled to abelian gauge fields and uncharged scalars in four and five dimensions, with one and two commuting rotational symmetries respectively. Assuming that the theory of gravity reduces to a 3d non-linear sigma model (as is typically the case for ungauged supergravities), we show that the functional form of any such near-horizon geometry may be determined. As an example we apply this to five dimensional minimal supergravity. We also construct an example of a five parameter near-horizon geometry solution to this theory with S^1 X S^2 horizon topology. We discuss its relation to the near-horizon geometries of the yet to be constructed extremal black rings with both electric and dipole charges.
28:We consider the classification of near-horizon geometries in a general two-derivative theory of gravity coupled to abelian gauge fields and uncharged scalars in four and five dimensions, with one and two commuting rotational symmetries respectively. Assuming that the theory of gravity reduces to a 3d non-linear sigma model (as is typically the case for ungauged supergravities), we show that the functional form of any such near-horizon geometry may be determined. As an example we apply this to five dimensional minimal supergravity. We also construct an example of a five parameter near-horizon geometry solution to this theory with $S^{1}\times S^{2}$ horizon topology. We discuss its relation to the near-horizon geometries of the yet to be constructed extremal black rings with both electric and dipole charges.
58:This paper is organized as follows. In section 2 , we review the construction of using symmetries to rewrite solutions in terms of scalars. In section 3 , we show how these scalars are related to the canonical form of near-horizon geometries established in [ 27 ] , and give gauge invariant formulas for the charges. We also show how one can integrate for the general solution in the case the theory can be cast as a non-linear sigma model. In section 4 we consider applications of this method to minimal supergravity theory in $D=5$ and also construct a five parameter family of near-horizon geometries with $S^{1}\times S^{2}$ horizon topology. Finally, in section 5 we discuss our results and make some comments regarding the space of extremal black rings in minimal supergravity.
805:Five-parameter extremal black string
806:Now we present a five-parameter solution, describing the non-static 11 11
809:For examples of static near-horizon geometries of this theory, see [ 23 ] . near-horizon geometry of a five-parameter extremal black string, whose full solution was first constructed in [ 32 ] . This black string solution carries independent linear momentum $P$ and angular momentum $J$ along the $S^{1}$ and $S^{2}$ of the string respectively, as well as electric charge $Q_{e}$ and magnetic charge $Q_{m}$. The 8 scalars $\gamma_{ij},\mu,b_{i},\tilde{Y}_{i}$ that fully determine the solution are conveniently parameterized by five constants : $(a,\beta,\delta,\gamma,R)$ (the final parameter corresponds to the radius of the $S^{1}$ at spatial infinity). The explicit solution, which is fairly cumbersome, is given in full in the Appendix. For clarify, here we exhibit only the functional form of the near-horizon solution. The various constants and functions can be easily read off from ( 128
827:A considerable simplification of this five-parameter solution occurs if one considers an extremal black string with vanishing electric charge. We will refer to this solution as the ‘magnetic black string’ [ 33 ] and its near-horizon limit can be found by setting $\delta=0$ in the Appendix (see also [ 34 ] ). The resulting four-parameter solution has scalars:
930:We will only consider asymptotically flat solutions with a single regular horizon. We also restrict our discussion to the minimal theory, although there are analogous solutions in the more ge
[... 5699 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:56:42

````
command:
cd /WORK/out; python3 -I verify.py > ../runs/v4.log 2>&1; echo rc $?; grep -c "\[ok\]" ../runs/v4.log; grep -v "\[ok\]" ../runs/v4.log | tail -8 | cut -c1-160; grep "negative control" ../runs/v4.log | cut -c1-170; grep "\[ok\]" ../runs/v4.log | sort | uniq -d | wc -l
````

### TOOL RESULT  2026-12-25T02:57:18

````
rc 0
148

CLAIM 1: PASS  (28 checks) L+ L- = (pi^2/F)^2 for every solution, with the stated F for S^3, L(p,q) and the ring
CLAIM 2: PASS  (30 checks) both limits are 1 iff |F| = pi^2 (after the translation that makes L+ = 1), A_H = 8 pi sqrt|F|
CLAIM 3: PASS  (25 checks) solutions exist iff F != 0, and all of them are given by the explicit formula
CLAIM 4: PASS  (36 checks) the explicit solutions satisfy the full 5D field equations, with b^i and a in closed form
CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all rod vectors
CLAIM 6: PASS  (24 checks) smooth horizons form exactly five parameter families, labelled by charges and moduli
time 35 s
  [ok] (3) negative control: a wrong S- leaves the orbit
  [ok] (2) negative control L {'X': 1, 'j1': 1, 'j2': 6, 'p': 2, 'q': 1, 'k': 1/3}, lambda_22(1)=1, B=15: product of limits is 256/225, no translation helps
  [ok] (2) negative control L {'X': 1, 'j1': 1, 'j2': 6, 'p': 2, 'q': 1, 'k': 1/3}, lambda_22(1)=9/4, B=15: product of limits is 256/225, no translation helps
  [ok] (2) negative control ring {'X': 1/2, 'j1': 1, 'j2': 0, 'd': 2}, lambda_22(1)=1, B=1: product of limits is 256, no translation helps
  [ok] (2) negative control ring {'X': 1/2, 'j1': 1, 'j2': 0, 'd': 2}, lambda_22(1)=9/4, B=1: product of limits is 256, no translation helps
  [ok] (2) negative control: (D.7) with the value -8 pi beta/n^2 of the potentials misses the area
  [ok] (4) negative control: a changed b^1 violates both equations
  [ok] (6) negative control: the wrong sign of the modulus psi^2(1) misses the metric by 0.69
17
````

### TOOL CALL Bash  2026-12-25T02:57:35

````
command:
cd /WORK; sed -n 939,943p /PAPERS/1104.2260.txt | cut -c1-1900; cat > scripts/edit5.py <<'E'
import json
def ed(p, reps):
    s = open(p).read()
    for a, b in reps:
        assert s.count(a) == 1, (p, s.count(a), a[:70]); s = s.replace(a, b)
    open(p, 'w').write(s)
ed('out/verify.py', [
 ('f"{name}: L+ = 16 det sigma, L- = 16/(B^2 det sigma), L+ L- = 256/B^2"', 'f"{name}, B={B}: L+ = 16 det sigma, L- = 16/(B^2 det sigma), L+ L- = 256/B^2"'),
 ('f"{kind} {a}: moduli are read back from the geometry"', 'f"{kind} {a}, lambda_22(1)={l}: moduli are read back from the geometry"')])
ed('out/proof.md', [
 ('  says that it is "still non-trivial to verify" whether five are attained.',
  '  says that it is "still non-trivial to verify" whether five are attained. For ring topology an explicit five-parameter family is already in arXiv:1104.2260 (Section 4 and Appendix A),\n  the near-horizon limit of an extremal boosted black string. That paper calls it "the largest explicitly known family" of this topology. New for the ring is that no solution has more parameters, and which charges occur.')])
ed('out/README.md', [
 ('  arXiv:1104.2260 says of the ring case "we did not quite achieve an explicit classification".',
  '  arXiv:1104.2260 gives an explicit five-parameter family with ring topology (the near-horizon limit of a boosted black string) and says of the general ring case "we did not quite achieve an explicit classification".\n  So for the ring the new part of the count is that there is nothing beyond five parameters, with the exact set of charges.')])
p = 'out/summary.json'; d = json.load(open(p))
k = [k for k, t in enumerate(d['notes']) if t.startswith('New:')][0]
d['notes'][k] += " For ring topology an explicit five-parameter family was already known (arXiv:1104.2260, Section 4 and Appendix A). New there is that no solution lies outside five parameters, and which charges occur."
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
E
python3 -I scripts/edit5.py
cat >> out/sources.md <<'E'
- https://arxiv.org/abs/1712.01764 (Alaee, Khuri, Kunduri). Read again for the comparison of the lens and ring formulas. Theorem 2.2 with (2.11), (2.12) and its labels of the spins, Theorem 2.3 with (2.13), and Appendix D, (D.1) to (D.20). The family (D.3) to (D.7) is used as an exact test in the checker.
- https://arxiv.org/abs/2202.02213 (A report on an ergodic dichotomy). Section 4.7. Definition of the Gromov product of two transverse flags. Cited for the general principle behind Proposition 5, not used in the proof.
- https://arxiv.org/abs/1104.2260 (Kunduri, Lucietti). Read again: introduction, the paragraph on the five-parameter black string in Section 4, Section 5 and the start of Appendix A. Explicit five-parameter family with ring topology.
E
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo rc $?) &
python3 -I /TOOLS/list_issues.py PC-4324 | tail -2; date -u
cat > scripts/lint.py <<'E'
import json, re, sys, pathlib
o = pathlib.Path(sys.argv[1])
for f in ('README.md', 'proof.md', 'log.md', 'sources.md', 'summary.json'):
    t = (o/f).read_text()
    for w in (';', 'notes_plan.md', 'notes_statement.md', 'notes_literature.md', 'notes_review.md', 'list_issues.py', '[setup file]', 'notes.md', 'input/'):
        for m in re.finditer(re.escape(w), t): print(f, repr(w), t[max(0, m.start()-40):m.end()+20].replace('\n', ' '))
d = json.load(open(o/'summary.json')); print(len(d['title']), len(re.findall(r'\. (?=[A-Z])', d['result'])) + 1, 'sentences', '\\,' in d['result'], '\\\\' in d['result'], sorted(d))
E
python3 -I scripts/lint.py out; wait; grep "^CLAIM\|^time" out/check_output.txt | cut -c1-60; grep -c "\[ok\]" out/check_output.txt; grep "\[ok\]" out/check_output.txt | sort | uniq -d | wc -l; ls -A out
````

### TOOL RESULT  2026-12-25T02:58:11

````
In fact, the largest explicitly known family of near-horizon geometries with spatial horizon topology $S^{1}\times S^{2}$ in minimal supergravity, is a five-parameter solution corresponding to the near-horizon limit of an extremal boosted black string 15 15
15

In fact it was shown in [ 32 ] there are two other possible extremal limits (see also [ 37 ] ) but the associated near-horizon geometries are simply AdS${}_{3}\times S^{2}$. found in [ 32 ] . In this paper, we have constructed this rather complicated five parameter near-horizon geometry explicitly, see Appendix A . Now, as discussed in [ 32 ] , the subset of tensionless black string solutions (which correspond to fixing the boost to some value) is expected to describe the infinite radius limit of a yet-to-be found black ring with $(M,J_{1},J_{2},Q,\mathcal{D})$ (whether it is extremal or not). The tensionless condition for these extremal, charged black strings is given by ( 153 ). Interestingly, it turns out [ 32 ] that there are two distinct values of the boost which solve this condition, thus leading to two four parameter families of near-horizon geometries. These correspond to the ‘aligned’ and ‘anti-aligned’ cases in the nomenclature of [ 32 ] , referring to whether the linear momentum along the string is oriented with the magnetic charge or not.

0 issue(s) name PC-4324
Fri Dec 25 02:57:37 UTC 2026
99 9 sentences False False ['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
rc 0
[1]+  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo rc $? )
CLAIM 1: PASS  (28 checks) L+ L- = (pi^2/F)^2 for every solu
CLAIM 2: PASS  (30 checks) both limits are 1 iff |F| = pi^2 
CLAIM 3: PASS  (25 checks) solutions exist iff F != 0, and a
CLAIM 4: PASS  (36 checks) the explicit solutions satisfy th
CLAIM 5: PASS  (5 checks) one gauge invariant formula for F 
CLAIM 6: PASS  (24 checks) smooth horizons form exactly five
time 35 s
148
0
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

### TOOL CALL Bash  2026-12-25T02:58:21

````
command:
cd /WORK; grep -n "Remark" out/*.md out/summary.json | cut -c1-160; python3 -I - <<'E'
import json
p='out/summary.json'; d=json.load(open(p)); a=" for the ring psi^1(-1) = 0, psi^2(1) = 0. One further formula covers all gauges and rods."
assert a in d['result']; d['result']=d['result'].replace(a," for the ring psi^1(-1) = 0, psi^2(1) = 0, and one further formula covers all gauges and rods.")
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False); print(d['result'][380:])
E
T=$(date -u +"%Y-%m-%d %H:%M UTC"); cat >> out/log.md <<E
- $T. Revision after a report on the first version. Read Theorems 2.2, 2.3 and Appendix D of arXiv:1712.01764 again. The printed lens formula and ours look different because the spins are normalised differently (-4 pi beta/n^2 printed, -8 pi beta/n^2 from the printed potentials). Both give the area of the metric. Comparison added to the proof and the README.
- $T. Checker extended: the black lens family with symbolic n, alpha, beta, the printed formula, one more negative control, and the ring formula at Q = 0 with swapped labels. Repeated output lines now show the values that distinguish them. All six claims pass, 148 checks, 35 s.
- $T. Text changes: ring labels, definition of a solution next to the condition F != 0, credit for the Gromov product (arXiv:2202.02213), the reading of (4.21a) flagged as ours, use of the four extra solutions stated. Also credited the explicit five-parameter ring family of arXiv:1104.2260, so the new part of the parameter count for rings is only the upper bound and the set of charges.
- $T. One fresh web search: no earlier balancing theorem found. Public issue search: 0 issues.
E
echo "- $T. Revision after review done (lens comparison, new checks, credits). Scripts edit3 to edit5, lens.py, lint.py in scripts/. Old version in runs/out_before_review_texts." >> notes.md
python3 -I scripts/lint.py out; tail -4 out/log.md | cut -c1-120; ls -A out; du -sh out
````

### TOOL RESULT  2026-12-25T02:58:21

````
out/README.md:46:  `32 pi^2 sqrt(2 alpha^3 - beta^2)/n`, which is the area of the metric. Details are in Remark 4 of Section 9 of `proof.md`.
out/proof.md:83:  the spins are normalised differently. Remark 4 in Section 9 gives the comparison, and both formulas give the same area on that family.
out/proof.md:328:## 9. Remarks
 one further formula covers all gauges and rods. Every solution, with or without conical defects, satisfies $L_+ L_- = (\pi^2/F)^2$, and a translation of artanh(x) rescales the two limits by inverse factors without changing the charges. So both limits are 1 in the same solution if and only if $|F| = \pi^2$, after that translation, and in general units $A_H = 8\pi\sqrt{|F|}$. Solutions exist if and only if F is not 0, where a solution has finite potentials and a rank one metric at both poles, so the existence statement of Theorem 2.1 of that paper needs this hypothesis (S^3 with Q = J_1 = 0 has no solution), and all of them are given in closed form, rational in x. Smooth horizons form exactly five-parameter families in each topology, a count that arXiv:2606.26263 bounds by five for spherical horizons and leaves unverified.
99 8 sentences False False ['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
- 2026-12-25 02:58 UTC. Revision after a report on the first version. Read Theorems 2.2, 2.3 and Appendix D of arXiv:171
- 2026-12-25 02:58 UTC. Checker extended: the black lens family with symbolic n, alpha, beta, the printed formula, one m
- 2026-12-25 02:58 UTC. Text changes: ring labels, definition of a solution next to the condition F != 0, credit for the
- 2026-12-25 02:58 UTC. One fresh web search: no earlier balancing theorem found. Public issue search: 0 issues.
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
128K	out
````

## ASSISTANT  2026-12-25T02:58:23

Done.

## USER  2026-12-25T03:08:28

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

## ASSISTANT  2026-12-25T03:08:30

I'll check whether `notes_review.md` has changed since the last round.

### TOOL CALL Bash  2026-12-25T03:08:31

````
command:
cd /WORK; date -u; ls -la --time-sort=yes . out 2>/dev/null | head -40; wc notes_review.md; cut -c1-1500 notes_review.md; python3 -I /TOOLS/list_issues.py PC-4324 | tail -2
````

### TOOL RESULT  2026-12-25T03:08:32

````
Fri Dec 25 03:08:31 UTC 2026
  82 1765 9974 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1712.01764, Theorems 2.1 to 2.3 (area laws for S^3 with charge, rings with Q = 0, L(p,1) with J_1 = -J_2), with the vacuum axis limits for all topologies in arXiv:1110.5814, (3.38), (3.39)
[setup line removed]

# Report on the result for PC-4324

## 1. Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| 5D ungauged minimal supergravity, biaxial near-horizon solution of the singular harmonic-map construction | settled, same model | Section 0 uses the conventions of arXiv:1812.08285. Lemma 2(b) ties the 7x7 matrix to the target metric (3.28). I confirmed this identity with my own code (error 1.6e-58). |
| Horizon topology S^3, S^1 x S^2 or L(p,q) | settled, all three, all coprime (p,q) | Theorems 1 to 3. Proposition 6 holds for symbolic p, q. |
| eta_i with 2 pi periods, lambda_ij, A_H = 8 pi^2, coordinate x with quotient metric dx^2/det(lambda) | same conventions | Section 0. The area is 8 pi^2 for every solution in this coordinate. |
| Limits (1-x^2)^2/[det(lambda) lambda(a,a)] -> 1 at x = 1 with a_+ and at x = -1 with a_- | same quantity | L_+ and L_- of Section 0, Lemma 4: L_+ = 16 t k. |
| Explicit conditions on Q, J_1, J_2 (and D for the ring) that enforce both limits in the same solution | settled | Theorem 2: both limits are 1 if and only if \|F\| = pi^2, after the translation of artanh(x) that sets L_+ = 1. Theorem 3 gives existence for every set of charges with F not 0. |

No word of the question was narrowed. Two points need a remark, and neither is a narrowing.

- The charges alone cannot enforce both limits. They fix the product L_+ L_-. The translation, which the posing paper already names as a freedom of the solution, fixes the ratio. The submission proves this and says so.
- For the ring the charges Q, J_i of (3.42), (3.43) change under constant shifts of psi when D is not 0, and the posing paper does not fix this gauge (its (4.3) only asks psi = O(1) for the ring). The submission fixes psi^1(-1) = 0, psi^2(1) = 0, gives the mirror gauge, and gives formula (1) for every gauge. I verified all three forms exactly.

The claim type "full solution" is right.

## 2. What I checked and how

Statement. The result answers the problem as posed, in the posed normalisation. The restored-scale form A_H = 8 pi sqrt|F| agrees with the literature in every case I could compare: Theorem 2.1 of arXiv:1712.01764 (same polynomial for S^3), its Theorem 2.2(b) at Q = 0 after the swap of spin labels, the vacuum value C_0 = pi/|J_+ J_-|^(1/2) of arXiv:1110.5814, and the black lens area (D.7).

Proof, read line by line.
- Lemma 4. The eigenvalue argument is correct. The two largest eigenvalues of M are comparable to 1/tau, the third is bounded, so the spectrum of H is (2,2,0,0,0,-2,-2). The use of Lemma 1(b) is not needed (the bounded third eigenvalue already gives gamma = 0), which is harmless. I rechecked the limit L_+ = 16 t k by hand.
- Proposition 5. M eta M = eta^-1 and the grading by eigenvalues of H give S_+ eta S_- eta S_+ = S_+. The determinant step is correct. This is the core of the result and it is short and complete.
- Proposition 6, Lemma 9, Theorem 5. Exact identities. I recomputed them with my own sympy code: lens with symbolic p, q, ring, mirror gauge (the D Q J_1 term flips sign and psi^2(1) drops out), centred identity for general rods. All residuals are 0.
- Proposition 8 and Theorem 3. I rederived the formula for S_0 from the automorphism -M eta by hand. For 12 random sets of end data (S^3, L(2,1), L(5,2), L(7,-3), rings, both signs of F, non-diagonal sigma for lenses) my code built M(x) from formula (6) and confirmed: M is in
[... 6051 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T03:08:42

````
command:
cd /WORK; grep -n "commutators" -B4 out/verify.py | cut -c1-260; sed -n '/^class J/,/^def published/p' out/verify.py; grep -n "two points\|at two\|two values of" out/*.md out/summary.json | cut -c1-250; sed -n 118,160p out/proof.md | cut -c1-700
````

### TOOL RESULT  2026-12-25T03:08:42

````
96-    C = -D0*eta; ok = True
97-    for i, j, k in itertools.combinations(range(7), 3):
98-        s = sum(v*C[a, i]*C[b, j]*C[c, k] for (a, b, c), v in PHI.items()); ok &= (s == PHI.get((i, j, k), 0))
99-    check(3, "-D0 eta preserves phi and D0 eta D0 = eta^-1", ok and (D0*eta*D0 - etai).is_zero_matrix)
100:    check(3, "commutators [T1,T2]=-2X, [Ti,X]=3Zi, Z central", comm(T1, T2) == -2*XX and comm(T1, XX) == 3*Z1 and comm(T2, XX) == 3*Z2 and
class J:
    """Taylor polynomial in (dr, dx) up to total degree 2 with Fraction coefficients"""
    __slots__ = ('c',)
    def __init__(s, c): s.c = c
    @staticmethod
    def k(v): return J([Q(v)] + [Q(0)]*5)
    def __add__(s, o): o = o if isinstance(o, J) else J.k(o); return J([a + b for a, b in zip(s.c, o.c)])
    __radd__ = __add__
    def __neg__(s): return J([-a for a in s.c])
    def __sub__(s, o): return s + (-(o if isinstance(o, J) else J.k(o)))
    def __mul__(s, o):
        if not isinstance(o, J): return J([a*o for a in s.c])
        a, b = s.c, o.c
        return J([a[0]*b[0], a[0]*b[1] + a[1]*b[0], a[0]*b[2] + a[2]*b[0], a[0]*b[3] + a[1]*b[1] + a[3]*b[0],
                  a[0]*b[4] + a[1]*b[2] + a[2]*b[1] + a[4]*b[0], a[0]*b[5] + a[2]*b[2] + a[5]*b[0]])
    __rmul__ = __mul__
    def inv(s):
        i = J.k(1/s.c[0])
        for _ in range(2): i = i*(J.k(2) - s*i)
        return i
    def d(s, m):
        a = s.c; z = Q(0)
        if m == 1: return J([a[1], 2*a[3], a[4], z, z, z])
        if m == 2: return J([a[2], a[4], 2*a[5], z, z, z])
        return J.k(0)

def psign(p):
    s = 1
    for i in range(len(p)):
        for j in range(i):
            if p[j] > p[i]: s = -s
    return s

def field_equations(Xi, tau, lam, nu, b, a, r0):
    """Coordinates (v,r,x,phi1,phi2), metric (3.8), F = sqrt3 f with f = d(a r dv + nu_i (dphi^i + b^i r dv)).
    Scalars are given as (value, first, second x-derivative) at one point.
    Returns (Einstein ok, Maxwell-Chern-Simons ok, size of the Ricci tensor, densities of Q/sqrt3, J_1, J_2)."""
    X = lambda t: J([Q(t[0]), Q(0), Q(t[1]), Q(0), Q(0), Q(t[2])/2]); r = J([Q(r0), Q(1), Q(0), Q(0), Q(0), Q(0)]); I = range(5)
    Xi = X(Xi); tau = X(tau); l = [[X(lam[i][j]) for j in (0, 1)] for i in (0, 1)]; n = [X(t) for t in nu]
    g = [[J.k(0) for _ in I] for _ in I]; lb = [l[i][0]*b[0] + l[i][1]*b[1] for i in (0, 1)]
    g[0][0] = (lb[0]*b[0] + lb[1]*b[1] - Xi)*r*r; g[0][1] = g[1][0] = Xi; g[2][2] = tau.inv()
    for i in (0, 1):
        g[0][3+i] = g[3+i][0] = lb[i]*r
        for j in (0, 1): g[3+i][3+j] = l[i][j]
    A = [row[:] + [J.k(int(i == j)) for j in I] for i, row in enumerate(g)]
    for i in I:
        p = next(k for k in range(i, 5) if A[k][i].c[0] != 0); A[i], A[p] = A[p], A[i]
        iv = A[i][i].inv(); A[i] = [t*iv for t in A[i]]
        for k in I:
            if k != i: f_ = A[k][i]; A[k] = [u - f_*t for u, t in zip(A[k], A[i])]
    gi = [row[5:] for row in A]
    dg = [[[g[i][j].d(m) for m in I] for j in I] for i in I]
    low = [[[(dg[i][j][k] + dg[i][k][j] - dg[j][k][i])*Q(1, 2) for k in I] for j in I] for i in I]
    Ga = [[[sum((gi[i][l_]*low[l_][j][k] for l_ in I), J.k(0)) for k in I] for j in I] for i in I]
    pot = [(J.k(a) + n[0]*b[0] + n[1]*b[1])*r, J.k(0), J.k(0), n[0], n[1]]
    f = [[pot[j].d(i) - pot[i].d(j) for j in I] for i in I]
    fu = [[sum((gi[i][k]*gi[j][l_]*f[k][l_] for k in I for l_ in I), J.k(0)) for j in I] for i in I]
    f2 = sum((f[i][j]*fu[i][j] for i in I for j in I), J.k(0)).c[0]
    ein = True; size = Q(0)
    for i in I:
        for j in I:
            ric = sum((Ga[k][i][j].d(k) - Ga[k][i][k].d(j) for k in I), J.k(0)) + sum((Ga[k][k][l_]*Ga[l_][i][j] - Ga[k][j][l_]*Ga[l_][i][k] for k in I for l_ in I), J.k(0))
            ff = sum((f[i][k]*gi[k][l_]*f[j][l_] for k in I for l_ in I), J.k(0)).c[0]
            ein &= ric.c[0] == Q(3, 2)*ff - Q(1, 4)*f2*g[i][j].c[0]; size += abs(ric.c[0])
    det = J.k(0)
    for p in itertools.permutations(I):
        t = J.k(psign(p))
        for i
[... 7319 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T03:08:43

````
command:
cd /WORK; grep -n "Lemma 1" out/proof.md | cut -c1-260; sed -n 34,44p out/proof.md | cut -c1-300; sed -n 330,342p out/proof.md | cut -c1-400; grep -n "expert\|proved in\|What stays" -A3 out/README.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T03:08:43

````
108:**Lemma 1.** (a) **g** is a Lie algebra of dimension 14, and every `g` in `G` preserves `eta` and `phi`, hence `g(x × y) = gx × gy`.
130:Give `O` the topology of `G/K`, `K` the stabilizer of `D0`. By Lemma 1(c) this is a manifold of dimension 14 - 6 = 8, connected because `G` is. The map lifts to `g = N exp g(A)`, so it is a continuous injection
161:So `Dg` has two eigenvalues comparable to `1/tau`, and the others are bounded. By min-max `e^{αs}` and `e^{βs}` are both comparable to `1/tau`, so `α = β`. Now `4α^2 + 2γ^2 = 16`, and Lemma 1(b)
179:*Proof.* Since `M` is in `O`, `M eta M = eta^-1` by Lemma 1(a),(d), so `M eta M eta M = M`. The matrix `eta` pairs the `2`-eigenspace of `H` only with the `-2`-eigenspace and the kernel with
225:`Π = span(e3,e4)`. Call the second plane `Π'`. It is `eta`-isotropic, `x × y = 0` on it by Lemma 1(f), and `eta` pairs it nondegenerately with `Π`.
254:`S_0 eta`, `S_- eta` kill `q_j` and `S_0 eta`, `S_+ eta` kill `p_i`. The map `A = -M eta = g(-D0 eta)g^-1` for some `g` in `G`, so `A(x × y) = Ax × Ay` by Lemma 1. For `z_ij = p_i × q_j` this reads
303:*Proof of Theorem 5.* Shift by `c = -(nu(1)+nu(-1))/2`. By Lemma 1(e), `exp(c.T) exp(c'.T) = exp(m0 X + z0.Z) exp((c+c').T)` for some constants `m0`, `z0`. So two shifts act like their sum followed by the addition of constants to

    S^3 and L(p,q):  F = J_+ J_- + 4 p Q^3/(3 sqrt3 pi)          [ S^3: J_1 J_2 + 4Q^3/(3 sqrt3 pi),  lens: J_1(q J_1 + p J_2) + 4pQ^3/(3 sqrt3 pi) ]
    ring:            F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3).

For the ring `eta_1` rotates the `S^2`. In the mirror gauge `psi^1(1) = 0`, `psi^2(-1) = 0` the term `D Q J_1` changes sign.

**Theorem 1.** Every solution satisfies `L_+ L_- = (pi^2/F)^2`. In particular `F != 0`.

**Theorem 2 (balancing).** The translation `artanh x -> artanh x + s0` maps solutions to solutions with the same rods and charges,
and `L_+ -> e^{4 s0} L_+`, `L_- -> e^{-4 s0} L_-`. Hence, for given charges, both limits equal 1 in the same solution if and only if

1. *Charges and orientation.* For the orientation `(v,r,x,phi^1,phi^2)`, `∂_x chi` is the `x phi^1 phi^2` component of `*F + A∧F/sqrt3`, and `∂_x zeta^i` is the one of
   `*dη_i + A(η_i)(*F + 2A∧F/(3 sqrt3))`, for `A = a r dv - psi^i(dphi^i + b^i r dv)`. This is the orientation in which the second field equation holds with the stated sign. `verify.py` checks both facts from the 5D metric.
   This matters because F contains `Q^3`.
2. *Test of the field equations.* `verify.py` inserts exact solutions (6) into the full 5D equations, with a program that uses only the metric and `F`. All components vanish exactly.
3. *Published examples.* The three-parameter family (4.21) of arXiv:2606.26263 is recovered from its charges and the two moduli to more than 35 digits.
   This uses our own reading of one printed formula. In the last term of (4.21a) we read `Gamma` instead of `Gamma^2`, as the symmetry between the two angles and the constancy of `gamma_yy det lam` require.
   The source does not state this correction. No theorem above depends on it.
4. *Comparison with the published lens theorem.* arXiv:1712.01764, Theorem 2.3, states for `L(p,1)` with `J_1 = -J_2 = J` that `A >= 8 pi sqrt(4pQ^3/(3 sqrt3 pi) - p^2 J^2)`, with equality
   for the supersymmetric black lens. Our table with `q = 1` and `J_1 = -J_2 = J` gives `F = 4pQ^3/(3 sqrt3 pi) - (p-1) J^2`. The letters mean different things in the two formulas. The family itself decides the comparison.
   - *Family.* Its Appendix D gives the metric (D.3) on `L(n,1)` and the potentials (D.4), (D.5) with parameters `alpha > 0`, `j^2 = 2 alpha^3 - beta^2 > 0`. Put `x = -cos(theta)`. The vectors that vanish at `x = 1` and `x = -1`
     are `a_+ = (n/2, 1)` and `a_- = (n/2, -1)`, so `p = det(a_+,a_-) = -n`. The printed potentials satisfy `a_+.psi(1) = 0 = a_-.psi(-1)`, which is our canonical gauge.
     (For odd `n` these vectors are not integral in the basis `phi^1`, `phi^2`. The matrix 
[... 982 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T03:09:05

````
command:
cd /WORK; sed -n 158,166p out/proof.md; cp out/verify.py runs/verify_round2.py
python3 -I - <<'E'
import re
p='out/verify.py'; s=open(p).read()
i=s.index("class J:"); j=s.index("def part_C(store)"); b=s[i:j]
def r(a,c,n=1):
    global b
    assert b.count(a)==n,(a,b.count(a)); b=b.replace(a,c)
b=re.sub(r"\bQ\(",'num(',b)
r('with Fraction coefficients"""','with coefficients in the field of num"""')
r("    Scalars are given as (value, first, second x-derivative) at one point.\n","    Scalars are given as (value, first, second x-derivative), at one rational point or as elements of the field Q(x).\n")
r("size of the Ricci tensor,","Ricci tensor nonzero,")
r("size = num(0)","size = False"); r("size += abs(ric.c[0])","size |= ric.c[0] != 0")
r("Returns (Einstein ok","Returns (Einstein ok")
b=b.replace("# densities on a horizon section, orientation (x,phi1,phi2), integrands of","# densities on a horizon section, orientation (x,phi1,phi2), integrands of")
pre='''KX = sp.QQ.frac_field(x)
def num_x(p, q=1): return p/KX.from_sympy(R(q)) if isinstance(p, type(KX.one)) else KX.from_sympy(R(int(Q(p).numerator), int(Q(p).denominator))/q)
num = Q                      # number type of the jets: Fraction (one point) or Q(x) (identity in x)

'''
s=s[:i]+pre+b+s[j:]
s=s.replace("(size > 0) == (not vac)","size == (not vac)")
s=s.replace("def part_C(store):",'''def identity_in_x(F):
    """all 5D equations for one solution as identities in x, at r = 2/3. The isometry (v,r) -> (v/k, k r) gives all other r"""
    global num
    lam, tau, nu, m, z = F; Xi, b, a = nh_data(*F); num = num_x; el = KX.from_sympy
    tr = lambda f: tuple(el(cc(sp.diff(f, x, k))) for k in (0, 1, 2))
    try:
        ein, mx, _, dens = field_equations(tr(Xi), tr(tau), [[tr(lam[i, j]) for j in (0, 1)] for i in (0, 1)], [tr(f) for f in nu], [el(t) for t in b], el(a), Q(2, 3))
        bad = field_equations(tr(Xi), tr(tau), [[tr(lam[i, j]) for j in (0, 1)] for i in (0, 1)], [tr(f) for f in nu], [el(b[0] + R(1, 7)), el(b[1])], el(a), Q(2, 3)) if CONTROL else None
    finally: num = Q
    return ein and mx and dens == [el(cc(sp.diff(t, x))) for t in (m, z[0], z[1])]

def part_C(store):''',1)
s=s.replace("        bad = field_equations(tr(Xi), tr(tau), [[tr(lam[i, j]) for j in (0, 1)] for i in (0, 1)], [tr(f) for f in nu], [el(b[0] + R(1, 7)), el(b[1])], el(a), Q(2, 3)) if CONTROL else None\n","")
open(p,'w').write(s)
E
cat > scripts/idx.py <<'E'
import sys, time, contextlib, io
sys.dont_write_bytecode = True
exec(compile(open(sys.argv[1]).read().replace("if __name__ == '__main__':", "if False:"), 'v', 'exec'))
with contextlib.redirect_stdout(io.StringIO()): st = part_B()
i = int(sys.argv[2]); t = time.time(); print(i+1, st[i][0], st[i][5], identity_in_x(st[i][6]), round(time.time() - t, 1), flush=True)
E
export OMP_NUM_THREADS=1; seq 0 33 | timeout 110 xargs -P 28 -I{} python3 -I scripts/idx.py out/verify.py {} > runs/idx.log 2> runs/idx.err; sort -n runs/idx.log; tail -3 runs/idx.err
````

### TOOL RESULT  2026-12-25T03:09:25

````
`M(s) = M(0)^{1/2} e^{sK} M(0)^{1/2}`. Since `H` preserves `eta`, the eigenvalues are `+-α, +-β, +-γ, 0` with `α >= β >= γ >= 0`. By min-max the two largest eigenvalues of `M(s)` are
bounded above and below by constants times `e^{αs}`, `e^{βs}` as `s -> inf`.
On the other side `M = N Dg N^T` with `N`, `N^-1` bounded near `x = 1`. As `x -> 1`, `tau -> 0`, one eigenvalue of `lam` has a positive limit and the other is `tau` divided by it.
So `Dg` has two eigenvalues comparable to `1/tau`, and the others are bounded. By min-max `e^{αs}` and `e^{βs}` are both comparable to `1/tau`, so `α = β`. Now `4α^2 + 2γ^2 = 16`, and Lemma 1(b)
gives `4(4α^4 + 2γ^4) = (4α^2 + 2γ^2)^2`, that is `4 γ^2 (γ^2 - 4α^2) = 0`. As `γ <= α` and `α > 0`, `γ = 0` and `α = 2`.

So `e^{-2s} M -> S_+`, of rank 2, and `N -> N_+ = N(P_+)`. Hence `e^{-2s} Dg -> N_+^-1 S_+ N_+^-T`, which must be `diag(0, t, C, 0, 0)` with `t = lim e^{-2s}/tau`,
`C = lim e^{-2s} lam^-1`. From `lam (e^{-2s} lam^-1) -> 0` we get `lam(1) C = 0`, so `C = k a_+ a_+^T`. Rank 2 and positivity force `t, k > 0`. This is (3), where `k` denotes the factor in `C`.
The adjugate of `lam` is `tau lam^-1 = (e^{2s} tau)(e^{-2s} lam^-1) -> (k/t) a_+ a_+^T`, which gives `lam(1)` in (4).
1 S^3 -509/216 True 2.9
2 S^3 541/72 True 3.4
3 L(2,1) 31075/36 True 3.4
4 L(2,1) 21929/162 True 3.2
5 L(5,2) 4279/27 True 3.2
6 L(5,2) 764/81 True 3.1
7 L(7,-3) 2195/72 True 3.6
8 L(7,-3) -548611/108 True 3.8
9 ring 721/27 True 3.2
10 ring 3491/9 True 2.8
11 S^3, other basis 126815/72 True 3.4
12 S^3, other basis -415/72 True 3.5
13 ring, other basis -14836/9 True 3.7
14 ring, other basis 1525637/108 True 3.5
15 S 16 True 1.3
16 S 16 True 1.2
17 S 16 True 3.0
18 S 16 True 2.7
19 S -16 True 2.9
20 S -16 True 2.7
21 S 16 True 2.7
22 S 16 True 2.7
23 L 16 True 3.0
24 L 16 True 3.0
25 L 16 True 3.0
26 L 16 True 2.9
27 L -16 True 3.0
28 L -16 True 3.0
29 ring 16 True 0.7
30 ring 16 True 0.8
31 ring 16 True 2.7
32 ring 16 True 2.8
33 ring -16 True 2.7
34 ring -16 True 2.7
````

### TOOL CALL Bash  2026-12-25T03:09:58

````
command:
cd /WORK; cat > scripts/edit6.py <<'E'
import json
def ed(p, reps):
    s = open(p).read()
    for a, b in reps:
        assert s.count(a) == 1, (p, s.count(a), a[:80]); s = s.replace(a, b)
    open(p, 'w').write(s)
ed('out/verify.py', [
("def identity_in_x(F):\n    \"\"\"all 5D equations", "def identity_in_x(F, db=0):\n    \"\"\"all 5D equations"),
("The isometry (v,r) -> (v/k, k r) gives all other r\"\"\"", "The isometry (v,r) -> (v/k, k r) gives all other r. db changes b^1\"\"\""),
("[el(t) for t in b], el(a), Q(2, 3))", "[el(b[0] + db), el(b[1])], el(a), Q(2, 3))"),
("    return ein and mx and dens == [el(cc(sp.diff(t, x))) for t in (m, z[0], z[1])]\n",
'''    return ein, mx, dens == [el(cc(sp.diff(t, x))) for t in (m, z[0], z[1])]

STORE = []
def job(i): return identity_in_x(STORE[abs(i) - 1][6], R(1, 7) if i < 0 else 0)
def part_C_identities(store):
    print("Part C, continued: the same equations over the field Q(x)")
    STORE[:] = store; jobs = list(range(1, len(store) + 1)) + [-3, -9]                 # negative index: b^1 changed by 1/7
    if WORKERS > 1:
        with multiprocessing.get_context('fork').Pool(WORKERS) as pool: res = pool.map(job, jobs, chunksize=1)
    else: res = [job(i) for i in jobs]
    for i, r_ in zip(jobs, res):
        name, B = STORE[abs(i) - 1][0], STORE[abs(i) - 1][5]
        if i > 0: check(4, f"solution {i} ({name}, B={B}): all 5D equations and the charge densities are identities in x", all(r_))
        else: check(4, f"negative control, solution {-i} ({name}) with b^1 changed: both 5D equations fail as identities", not r_[0] and not r_[1])
'''),
("part_C(store); published", "part_C(store); part_C_identities(store); published"),
("RESULT = {n: [] for n in range(1, 7)}", "RESULT = {n: [] for n in range(1, 7)}\nWORKERS = int(sys.argv[1]) if len(sys.argv) > 1 else 1      # optional number of processes, only for speed"),
])
s = open('out/verify.py').read().split('\n'); k = next(i for i, l in enumerate(s) if l.startswith('import ')); s[k] += ', multiprocessing'
open('out/verify.py', 'w').write('\n'.join(s))

ed('out/proof.md', [
("bounded above and below by constants times `e^{αs}`, `e^{βs}` as `s -> inf`.", "bounded above and below by constants times `e^{αs}`, `e^{βs}` as `s -> inf`, and the third by constants times `e^{γs}`."),
("By min-max `e^{αs}` and `e^{βs}` are both comparable to `1/tau`, so `α = β`. Now `4α^2 + 2γ^2 = 16`, and Lemma 1(b)\ngives `4(4α^4 + 2γ^4) = (4α^2 + 2γ^2)^2`, that is `4 γ^2 (γ^2 - 4α^2) = 0`. As `γ <= α` and `α > 0`, `γ = 0` and `α = 2`.",
 "By min-max `e^{αs}` and `e^{βs}` are both comparable to `1/tau`, so `α = β`, and the third\neigenvalue of `M(s)` is bounded, so `γ = 0`. Then `tr H^2 = 16` reads `4α^2 = 16`, so `α = 2`."),
("The program `verify.py` does (a) to (d) and (f), (b) as an identity of\npolynomials in 14 variables. Part (e) is a direct multiplication and enters through (2) and (9), which the program checks. ∎",
 "The program `verify.py` does all of them, (b) as an identity of\npolynomials in 14 variables, and (e) by direct multiplication (the line \"commutators\"). Part (b) is not used in the proofs below. It is kept as a test of the algebra. ∎"),
("with a program that uses only the metric and `F`. All components vanish exactly.",
 "with a program that uses only the metric and `F`. For each of 34 solutions all components\n   vanish as identities in `x`, by exact arithmetic in the field `Q(x)` at `r = 2/3`. The map `(v,r) -> (v/k, k r)`, `k != 0`, is an isometry that preserves `F` and the orientation, so they vanish for all `r != 0`, and for `r = 0` by continuity.\n   A second run with rational numbers at `x = 1/3` and `x = -3/5` agrees."),
("    ring:            F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3).\n\nFor the ring `eta_1` rotates the `S^2`.",
 "    ring:            F = J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3)      [ in the gauge psi^1(-1) = 0, psi^2(1) = 0 ].\n\nFor the ring `eta_1` rotates the `S^2`. When `D != 0` the charges `Q`, `J_i` depend on the gauge of `psi`, and [AKK] fixes no gauge for the ring. So the gauge is part of the statement. Formula (1) below holds in every gauge."),
])
ed('out/README.md', [
("| ring, `a_+ = a_- = (1,0)` | `J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3)` |",
 "| ring, `a_+ = a_- = (1,0)`, charges in the gauge `psi^1(-1) = 0`, `psi^2(1) = 0` | `J_1^2 - D Q J_1 + D^2 Q^2/3 - pi D^3 J_2/(12 sqrt3)` |"),
("and `psi^1(-1) = 0`, `psi^2(1) = 0` for the ring.", "and `psi^1(-1) = 0`, `psi^2(1) = 0` for the ring.\nFor a ring with `D != 0` the charges `Q`, `J_i` change with the gauge, and the posing paper fixes none, so the gauge is part of the condition."),
("takes about half a minute on one core,", "takes TIME on one core (`python3 -I verify.py 12` uses 12 processes for one part, with the same output),"),
("equations with separate code. The other four", "equations with separate code. There all components vanish as identities in `x`, for all `r`. The other four"),
("The logical steps (Lemma 4, uniqueness, smoothness, bijection) are proved in `proof.md`, not by the program.",
 "The logical steps (Lemma 4, Lemma 7, uniqueness in Proposition 8, smoothness, bijection) are proved in `proof.md`, not by the program. They have not yet been confirmed by an outside expert."),
("- F itself is known. `S^3`:", "- F itself is known case by case, and so is the necessity of `|F| = pi^2` for smooth `S^3` horizons and in vacuum. `S^3`:"),
("General lenses follow from a general `S^3` law by the universal cover.", "For smooth lenses necessity follows from the `S^3` law by the universal cover."),
])
p = 'out/summary.json'; d = json.load(open(p)); t = d['result']
def rr(a, b):
    global t
    assert t.count(a) == 1, a; t = t.replace(a, b)
rr("$. For the ring with a_+ = a_- = (1,0) put $F", "$, and for the ring with a_+ = a_- = (1,0) put $F")
rr("and all of them are given in closed form, rational in x. Smooth", "and all of them are given in closed form, rational in x. The polynomial F was known case by case, also necessity for smooth S^3 horizons and in vacuum, and new are the theorem for all solutions, the ring with all charges, sufficiency and the obstruction F = 0. Smooth")
d['result'] = t
d['checker_note'] = "verify.py checks the finite algebra of the proof exactly, evaluates both limits on 38 exact rational solutions (four of them are unbalanced negative controls), and verifies for the other 34 that the full 5D Einstein and Maxwell-Chern-Simons equations hold as identities in x, with separate exact code. It also checks the published black lens family for symbolic n, rebuilds a published S^3 family from its charges and moduli, has negative controls, and runs in TIME."
k = [k for k, u in enumerate(d['notes']) if u.startswith('The ring charges depend')][0]
d['notes'][k] = "The ring charges depend on the gauge of psi when D is not 0, and the posing paper fixes no gauge. The condition is stated in the gauge psi^1(-1) = 0, psi^2(1) = 0, and a shift invariant formula covers every gauge."
k = [k for k, u in enumerate(d['notes']) if u.startswith('Closest earlier')][0]
d['notes'][k] = "Closest earlier result: arXiv:1712.01764, Theorems 2.1 to 2.3. The polynomial F is known case by case and equals the 4D combination J^2 plus quartic invariant. Necessity is known for smooth S^3 horizons and in vacuum (arXiv:1110.5814), and for smooth lenses it follows from the S^3 law by the universal cover."
d['notes'].append("Lemma 4, Lemma 7, uniqueness in Proposition 8, smoothness and the bijection are proved in the text, not by the program. No outside expert has confirmed them yet.")
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
E
python3 -I scripts/edit6.py && cd out && grep -n "^import" verify.py && (time python3 -I verify.py 25 > ../runs/v5.log 2>&1) 2>&1 | grep real; grep "^CLAIM\|^time\|Error" ../runs/v5.log | cut -c1-70; grep "negative control, sol" ../runs/v5.log; grep -c "identities in x" ../runs/v5.log; grep "\[ok\]" ../runs/v5.log | sort | uniq -d | wc -l
````

### TOOL RESULT  2026-12-25T03:10:39

````
10:import itertools, random, sys, time, multiprocessing
12:import sympy as sp
13:import mpmath as mp
real	0m41.230s
CLAIM 1: PASS  (28 checks) L+ L- = (pi^2/F)^2 for every solution, with
CLAIM 2: PASS  (30 checks) both limits are 1 iff |F| = pi^2 (after the
CLAIM 3: PASS  (25 checks) solutions exist iff F != 0, and all of them
CLAIM 4: PASS  (72 checks) the explicit solutions satisfy the full 5D 
CLAIM 5: PASS  (5 checks) one gauge invariant formula for F covers all
CLAIM 6: PASS  (24 checks) smooth horizons form exactly five parameter
time 41 s
  [ok] (4) negative control, solution 3 (L(2,1)) with b^1 changed: both 5D equations fail as identities
  [ok] (4) negative control, solution 9 (ring) with b^1 changed: both 5D equations fail as identities
34
0
````

## ASSISTANT  2026-12-25T03:10:44

All 36 new checks pass, and there are no duplicate output lines left. Now the official single-core run, with the text checks, the public issue search and one more prior-work search alongside it.

### TOOL CALL Bash  2026-12-25T03:10:46

````
command:
cd /WORK; (cd out && python3 -I verify.py > check_output.txt 2>&1; echo rc $?) &
python3 -I scripts/lint.py out; python3 -I /TOOLS/list_issues.py PC-4324 | tail -1; sed -n 155,166p out/proof.md | cut -c1-330; sed -n 29,42p out/README.md; wait
diff <(grep -v ^time out/check_output.txt) <(grep -v ^time runs/v5.log) && echo same; tail -1 out/check_output.txt; grep -c "\[ok\]" out/check_output.txt; grep -c "FAIL" out/check_output.txt

timeout:
400000
````

### TOOL CALL WebSearch  2026-12-25T03:10:47

````
query:
2026 arXiv extremal near-horizon geometry five-dimensional minimal supergravity biaxial all solutions explicit horizon area charges dipole black ring lens "conical" regularity theorem

mode:
standard
````

### TOOL RESULT  2026-12-25T03:13:00

````
99 8 sentences False False ['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
0 issue(s) name PC-4324
The same holds at `x = -1` with `S_-`, `W(P_-,a_-)` and constants `t', k' > 0`, `L_- = 16 t' k'`.

*Proof.* `M(0)` is positive definite, and `K = M(0)^{-1/2} H M(0)^{1/2}` is symmetric because `H M(0)` is. So `H` is diagonalizable with real eigenvalues, and
`M(s) = M(0)^{1/2} e^{sK} M(0)^{1/2}`. Since `H` preserves `eta`, the eigenvalues are `+-α, +-β, +-γ, 0` with `α >= β >= γ >= 0`. By min-max the two largest eigenvalues of `M(s)` are
bounded above and below by constants times `e^{αs}`, `e^{βs}` as `s -> inf`, and the third by constants times `e^{γs}`.
On the other side `M = N Dg N^T` with `N`, `N^-1` bounded near `x = 1`. As `x -> 1`, `tau -> 0`, one eigenvalue of `lam` has a positive limit and the other is `tau` divided by it.
So `Dg` has two eigenvalues comparable to `1/tau`, and the others are bounded. By min-max `e^{αs}` and `e^{βs}` are both comparable to `1/tau`, so `α = β`, and the third
eigenvalue of `M(s)` is bounded, so `γ = 0`. Then `tr H^2 = 16` reads `4α^2 = 16`, so `α = 2`.

So `e^{-2s} M -> S_+`, of rank 2, and `N -> N_+ = N(P_+)`. Hence `e^{-2s} Dg -> N_+^-1 S_+ N_+^-T`, which must be `diag(0, t, C, 0, 0)` with `t = lim e^{-2s}/tau`,
`C = lim e^{-2s} lam^-1`. From `lam (e^{-2s} lam^-1) -> 0` we get `lam(1) C = 0`, so `C = k a_+ a_+^T`. Rank 2 and positivity force `t, k > 0`. This is (3), where `k` denotes the factor in `C`.
The adjugate of `lam` is `tau lam^-1 = (e^{2s} tau)(e^{-2s} lam^-1) -> (k/t) a_+ a_+^T`, which gives `lam(1)` in (4).

## Reproduce

    python3 -I verify.py

It needs sympy and mpmath, takes TIME on one core (`python3 -I verify.py 12` uses 12 processes for one part, with the same output), and prints one line `CLAIM n: PASS` per claim. The output of a run is in `check_output.txt`. The proof is in `proof.md`.
The program checks the finite algebra of the proof exactly, evaluates both limits exactly on 38 rational solutions, and inserts 34 of them into the 5D Einstein and Maxwell-Chern-Simons
equations with separate code. There all components vanish as identities in `x`, for all `r`. The other four are the unbalanced negative controls of claim 2 (two sets of charges, each with two values of `lam_22(1)`). Only their limits are used.
It also checks the published black lens family of arXiv:1712.01764, (D.3) to (D.7), with symbolic `n`, `alpha`, `beta`. It has negative controls for claims 2, 3, 4 and 6. The logical steps (Lemma 4, Lemma 7, uniqueness in Proposition 8, smoothness, bijection) are proved in `proof.md`, not by the program. They have not yet been confirmed by an outside expert.

## What is known and what is new

- F itself is known case by case, and so is the necessity of `|F| = pi^2` for smooth `S^3` horizons and in vacuum. `S^3`: arXiv:1712.01764, Theorem 2.1, and explicit families in arXiv:2606.26263. Vacuum: arXiv:1110.5814. Rings with `Q = 0`: arXiv:1712.01764, Theorem 2.2, for one family (there `J_1` is the `S^1` spin and `J_2` the `S^2` spin, the opposite of our labels), and a conjecture in
  arXiv:1104.2260, (127). Rings with all charges: heuristic in hep-th/0505152. It is the 4D combination `J^2 + quartic invariant` of arXiv:1404.2602. For smooth lenses necessity follows from the `S^3` law by the universal cover.
rc 0
[1]+  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo rc $? )
same
time 133 s
184
0
````

### TOOL RESULT  2026-12-25T03:13:05

````
Web search results for query: "2026 arXiv extremal near-horizon geometry five-dimensional minimal supergravity biaxial all solutions explicit horizon area charges dipole black ring lens "conical" regularity theorem"

Links: [{"title":"Constructing near-horizon geometries in supergravities with hidden symmetry","url":"https://arxiv.org/pdf/1104.2260"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2606.26263"},{"title":"Electrovacuum Near-horizon Geometries in Four and Five Dimensions","url":"https://arxiv.org/pdf/1104.5072"},{"title":"Existence and Uniqueness of Near-Horizon Geometries for 5-Dimensional Black Holes","url":"https://arxiv.org/pdf/1812.08285"},{"title":"Static near-horizon geometries in five dimensions","url":"https://arxiv.org/pdf/0907.0410"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP02(2025)169"},{"title":"A classification of near-horizon geometries of extremal vacuum black holes","url":"https://arxiv.org/pdf/0806.2051"},{"title":"Classification of near-horizon geometries of extremal black holes","url":"https://arxiv.org/pdf/1306.2517"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP03%282025%29218"},{"title":"Moduli space of supersymmetric solitons and black holes in five dimensions","url":"https://arxiv.org/pdf/1712.07092"}]

The search didn't turn up the specific 2026 paper you described. No result claims an explicit classification of all biaxial extremal near-horizon solutions in 5D minimal supergravity, nor a lens-space or conical-regularity theorem.

The closest recent hit is an arXiv preprint from June 2026, Colling and Liu's work on charged and rotating near-horizon geometries in five-dimensional Einstein-Maxwell theory. It gives closed-form solutions with charge and two angular momenta, plus a Chern-Simons generalisation. It is not a minimal-supergravity classification, so it may not be the paper you want. The horizon cross-sections are spherical and carry a Sasakian structure.

The background literature is more useful:

- **Existence:** Alaee, Khuri and Kunduri prove existence of all bi-axisymmetric near-horizon geometries of 5D minimal supergravity (arXiv:1812.08285).
- **Explicit classification gap:** Kunduri and Lucietti's 2011 paper (arXiv:1104.2260) says an explicit classification in 5D minimal supergravity has not been achieved, though they determined the functional form of the geometries in their class. They also note the most general black ring solution to five dimensional minimal supergravity remains to be found.
- **Vacuum case:** Kunduri and Lucietti's 2008 paper (arXiv:0806.2051) determines all near-horizon geometries of extremal vacuum 5D black holes, including the S¹×S² family that contains the extremal vacuum black ring.
- **Static case:** Kunduri and Lucietti (arXiv:0907.0410) show that, with two rotational symmetries, static near-horizon geometries are either AdS₃×S² or a warped product of AdS₂ and a compact 3D space.

If you need the specific 2026 paper, try searching its arXiv listing directly or using its title keywords alone.


````

## ASSISTANT  2026-12-25T03:13:08

The one-core run passes in 133 s with 184 checks, and its output matches the parallel run. Last step: fill in the run time, write the log and run the final text check.

### TOOL CALL Bash  2026-12-25T03:13:12

````
command:
cd /WORK; sed -i 's/takes TIME on one core/takes about two and a half minutes on one core/' out/README.md; sed -i 's/and runs in TIME\./and runs in about two and a half minutes on one core./' out/summary.json
T=$(date -u +"%Y-%m-%d %H:%M UTC"); cat >> out/log.md <<E
- $T. Second report: no fatal problem, seven minor points. The 5D equations are now verified as identities in x for all 34 solutions (exact arithmetic in the field Q(x)), before that only at two points. Two more negative controls. The commutators of Lemma 1(e) were already tested by the program, and the proof now says so.
- $T. Text changes: Lemma 4 no longer cites Lemma 1(b), the gauge stands in the ring row of the table, the credit for the known cases of F and of necessity is explicit in the README and the result, and the steps proved only in the text are listed, with the remark that no outside expert has confirmed them yet. The wording on the hypothesis F != 0 and on (4.21a) is kept.
- $T. Checker rerun on one core: all six claims pass, 184 checks, 133 s. One fresh web search: no earlier balancing theorem found. Public issue search: 0 issues.
E
echo "- $T. Second review round done (edit6.py, idx.py). verify.py takes an optional worker count." >> notes.md
python3 -I scripts/lint.py out; grep -rn "TIME\b" out/README.md out/summary.json out/proof.md; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['result']);print(d['setup field'],repr(d['setup field']))"; ls -A out
````

### TOOL RESULT  2026-12-25T03:13:12

````
99 8 sentences False False ['builds_on', 'checker_note', 'claim', 'notes', 'open_part', 'result', 'software', 'sources', 'title', 'verdict']
Let a_+ and a_- be the rod vectors, J_+ = a_+.J, J_- = a_-.J and p = det(a_+,a_-). For S^3 and L(p,q) put $F = J_+ J_- + 4pQ^3/(3\sqrt{3}\pi)$, and for the ring with a_+ = a_- = (1,0) put $F = J_1^2 - DQJ_1 + D^2Q^2/3 - \pi D^3 J_2/(12\sqrt{3})$. The charges are those of arXiv:1812.08285 in the gauge a_+.psi(1) = 0, a_-.psi(-1) = 0, and for the ring psi^1(-1) = 0, psi^2(1) = 0, and one further formula covers all gauges and rods. Every solution, with or without conical defects, satisfies $L_+ L_- = (\pi^2/F)^2$, and a translation of artanh(x) rescales the two limits by inverse factors without changing the charges. So both limits are 1 in the same solution if and only if $|F| = \pi^2$, after that translation, and in general units $A_H = 8\pi\sqrt{|F|}$. Solutions exist if and only if F is not 0, where a solution has finite potentials and a rank one metric at both poles, so the existence statement of Theorem 2.1 of that paper needs this hypothesis (S^3 with Q = J_1 = 0 has no solution), and all of them are given in closed form, rational in x. The polynomial F was known case by case, also necessity for smooth S^3 horizons and in vacuum, and new are the theorem for all solutions, the ring with all charges, sufficiency and the obstruction F = 0. Smooth horizons form exactly five-parameter families in each topology, a count that arXiv:2606.26263 bounds by five for spherical horizons and leaves unverified.
[setup value] ''
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-25T03:13:14

Done.
