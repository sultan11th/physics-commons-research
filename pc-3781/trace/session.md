# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-3781. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T07:21:14 to 2027-01-01T08:46:18.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T07:21:14

[Instruction text removed. It starts the work on PC-3781 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T07:21:17

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-3781 | head -40

description:
List folder and public issues
````

### TOOL CALL Bash  2027-01-01T07:21:17

````
command:
cd /WORK; cat notes_plan.md | head -c 14000

description:
Read the plan
````

### TOOL RESULT  2027-01-01T07:21:18

````
Fri Jan  1 07:21:17 UTC 2027
.:
total 164
drwxrwxr-x    7 user user  4096 Jan  1 07:21 .
drwxrwxr-x 1981 user user 69632 Jan  1 07:19 ..
-rw-rw-r--    1 user user  6148 Jan  1 07:16 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 25 03:23 code
-rw-rw-r--    1 user user 10771 Jan  1 07:17 code_search.md
drwxrwxr-x    7 user user  4096 Jan  1 07:20 dl
drwxrwxr-x    2 user user  4096 Dec 25 02:57 input
drwxrwxr-x    2 user user  4096 Dec 25 03:24 out
-rw-rw-r--    1 user user  5463 Dec 25 03:24 notes_plan.md
-rw-rw-r--    1 user user  6096 Jan  1 07:21 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 07:20 runs
-rw-rw-r--    1 user user     0 Jan  1 07:21 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Jan  1 07:21 ..
-rw-rw-r-- 1 user user    2 Dec 25 02:57 accepted_results.json
-rw-rw-r-- 1 user user 2123 Dec 25 02:57 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 02:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 02:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 03:24 .
drwxrwxr-x 7 user user 4096 Jan  1 07:21 ..
-rw-rw-r-- 1 user user 1185 Jan  1 07:21 log.md
-rw-rw-r-- 1 user user 1272 Jan  1 07:21 sources.md
   70  1069  5463 notes_plan.md
   74  1162  6148 notes_statement.md
   41  1080  6096 notes_literature.md
  185  3311 17707 total
#14006 by fykuang02, 2026-12-29T17:22:23Z, labels type:solution,no-checker,accepted
  [PC-3781] Solution: Exponential accuracy through the last cross-scar level for growing interaction order
  Result: Using the interior estimate of #7460, I obtain exponentially small spacing error uniformly through the highest nonzero level when every support has at most c_μ L^(3/2)/sqrt(log L) sites for a sufficiently small constant. In particular the order may grow linearly in L with any fixed prefactor. The argument combines a finite-difference identity with extrapolation over the omitted window. 

#7460 by QingyunQian, 2026-12-25T10:21:29Z, labels type:solution,no-checker,accepted
  [PC-3781] Solution: Exponential spacing accuracy through all but O(L log L) levels of the square-lattice cross tower
  Result: I bound the deviation from the prescribed affine spectrum by $`C J\exp(-c_\mu L)`$ simultaneously up to this threshold. The proof uses a uniform $`2^{24}`$ bound on covering multiplicities and a local repacking argument costing the exponential of a perimeter times a logarithm. The number of uncontrolled levels is subextensive. 

2 issue(s) name PC-3781
````

### TOOL RESULT  2027-01-01T07:21:18

````
[setup line removed]

## Main target
Theorem (target). Fix mu, J > 0. For every admissible H_L (exact eigenvectors |Q^p>, decay norm at most J) the quantity
max_p |E_p - E_0 - p(E_1 - E_0)| tends to zero as L grows, with a bound uniform in p and in H_L, of the form exp(-c mu L) for large L.
The range is 0 <= p <= pmax(L), where pmax(L) is the largest number of disjoint plus-tiles on the L x L torus.

## What counts as settled
- Yes: a proof for all large L (every residue of L mod 5) and all p up to pmax(L).
- No: one admissible family with fixed mu, J and a deviation that stays away from zero along a subsequence of L.
- A proof for L divisible by 5 only, or for p <= pmax - cL^2 only, is partial and is not the target.

## Routes
Notation: Psi_p = (Q+)^p|0>/p!, W_p = ||Psi_p||^2, h_p = log(W_p / W_{p+1}), V = L^2 - 5p (vacancies).
In the occupation basis the amplitude of Psi_p on a set S is n(S), the number of ways to tile S by p plus-tiles.

### Route A (best): two-patch swap plus a bound on norm drops
1. Swap identity. In a patch D there are bras phi_0, phi_+ of bounded norm with <phi_+|Psi_{p+1} = <phi_0|Psi_p as vectors outside D.
   Dilute case: empty patch against the same patch with one tile. Dense case: phi_+ = 5<1_D| and
   phi_0 = sum over the 25 sites j of a 5x5 box of <1_D minus B_j|. ROUTINE (dense case checked by computer, needs a finite rigidity check).
2. Put patches at x and y at distance d = L - O(1). Split H into terms that miss y, terms that hit y and miss x, and terms that hit both.
   The first two groups cancel in the second difference. The third has norm at most C J exp(-mu d). ROUTINE.
   Result: |E_{p+2} - 2E_{p+1} + E_p| <= C J exp(-mu d) sqrt(max_{q=p..p+2} W_q / w), where w is the squared norm of the common outside vector.
3. w >= c W_{p+2} by averaging over translations when patches are mostly full, and by pigeonhole otherwise. ROUTINE.
4. No-spike bound: h_p <= eta L for each eta > 0, all p < pmax(L) and L >= L_0(eta).
   4a. p <= pmax - cL^2: replace a box of constant size by a denser one. ROUTINE.
   4b. pmax - cL^2 <= p <= pmax - eps L/log L: packings with no plus-shaped hole are rare. Isolated defects other than a plus hole cost at least
       10 vacancies, so they carry at most half the entropy. If S has a plus hole then n(S) <= n(S + tile). SKETCHED, given Lemma R.
   4c. p >= pmax - eps L/log L: W_p <= exp(o(L)) and W_{p+1} >= 1. Follows from Lemma R.
   Lemma R (OPEN, the one hard step): the number of non-contractible wall networks with at most V_min(L) + o(L) vacancies is exp(o(L)).
   For L divisible by 5 there is no network, since V_min = 0 and a wall costs order L. That case looks complete.
5. Sum at most L^4 second differences. ROUTINE.
Idea for Lemma R: a local lower bound on vacancies from rows, columns and diagonals (a potential, or LP dual certificate), then show that near
equality leaves finitely many continuations of a wall outside o(L) places. The certificate can be found and checked by a finite program.

### Route B: counterexample from a norm spike
If W_{p}/W_{p+1} >= exp(cL) for some family of L, corrections of norm exp(-cL) can repair a local H that sees the two levels differently.
Steps: spike (OPEN, the data speak against it), a multi-scale quasilocal H (OPEN). Use only if Lemma R fails.

### Route C: extend the source proof
Truncate at range R and use nilpotent commutators. The tail exp(-mu R) must beat factors exp(C R^2 log L). OPEN, no idea for small mu.

## Probe
- Exact packing counts for L = 5 to 18, and exact top levels for many L up to 26, by two independent codes that agree on the 7 counts compared.
- Rigid optimum: L = 16, 21, 26 have V_min = L. L = 22 has 34 and L = 24 has 36. The L = 24 optimum is unique up to translation.
- Top drop in packing counts Z (not W) is large at some sizes: log ratio 10.0 at L = 18 and 13.0 at L = 24. This looked like a spike.
- At fixed offset from the wall cost the growth is slow. Count
[... 1462 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:21:18

````
command:
cd /WORK; head -c 16000 notes_statement.md; echo; echo =======; head -c 10000 notes_literature.md

description:
Read the brief and prior work
````

### TOOL RESULT  2027-01-01T07:21:18

````
# Brief for PC-3781

## Exact statement
L x L qubit torus. Q+ = sum_i prod_{j in B_i(1)} sigma+_j, B_i(1) = site i and its four neighbours. |Q^p> is the normalized nonzero vector
proportional to (Q+)^p |0...0>. H_L = sum_X h_X is Hermitian and has all |Q^p> as exact eigenvectors with energies E_p(L).
Decay condition: sup_i sum_{X containing i} exp(mu diam X) ||h_X|| <= J, with mu, J > 0 independent of L, diameter in the graph metric.
Question: does max_p |E_p - E_0 - p(E_1 - E_0)| tend to zero as L grows?
Success: "Establish a bound uniform over p or construct an admissible interaction family with persistent nonlinearity."
All large L and all p from 0 to pmax(L) must be covered.

## Bar
arXiv 2601.14206 (Section IV, Theorem 3, Corollary 2, Propositions 6 to 9): strict range R gives exact equal spacing for N large against R.
Section V.3 names exponentially suppressed terms and says: "We leave to future work the question of whether our theorems generalize to
quasilocal Hamiltonians." Its proof needs p up to about 2k with k the support size, so it does not extend to range of order L.

## Formulas
- Psi_p = (Q+)^p|0>/p! = sum_S n(S)|S>, n(S) = number of tilings of S by p disjoint plus-tiles. W_p = sum_S n(S)^2. V = L^2 - 5p.
- H Psi_p = E_p Psi_p.
- Swap: bras phi_0, phi_+ on a patch D with <phi_+|Psi_{p+1} = <phi_0|Psi_p outside D. Let O be the common outside vector for two patches x, y:
  O = <phi_a^x phi_b^y|Psi_{p+a+b} for a, b in {0,1}. Then <phi_a^x phi_b^y O|H|Psi_{p+a+b}> = E_{p+a+b} ||O||^2.
- Terms of H that miss y give a value independent of b. Terms that miss x give a value independent of a. Both cancel in the second difference.
  What is left: |E_{p+2} - 2E_{p+1} + E_p| ||O||^2 <= C ||H_xy|| ||O|| max_q sqrt(W_q), with ||H_xy|| <= |D| J exp(-mu d).
- Dense bras: phi_+ = 5<1_D|, phi_0 = sum_{j in 5x5 box} <1_D minus B_j|. Reason: a perfect tiling has exactly 5 centres in each 5x5 box.
  Needed: if D is fully covered then the tiling is a lattice tiling near the box. Prove by a finite search for one D.
- Dilute bras: empty patch against one tile inside the empty patch.
- Easy direction: W_{p+1} <= L^4 W_p. Hard direction: W_p <= exp(eta L) W_{p+1}.

## No-spike bound, sketch
1. V >= cL^2: some box of constant size has spare room. Replace its content by a denser packing. Constant loss times a power of L.
2. If S has an empty B_j then n(S) <= n(S + B_j). So the part of W_p from such S is at most L^2 W_{p+1}.
3. S without plus holes ("jammed"). A contractible defect cluster in a perfect domain has a multiple of 5 vacancies. With exactly 5 it should be a
   plus hole (all 100 unions with V = 5 on the L = 10 torus are). So jammed clusters have at least 10. Refilling contractible clusters shows the
   non-contractible network has at least V_min vacancies. With s = pmax - p, the jammed entropy is at most
   (s/2) log(L^2/s) + O(s) + network entropy.
4. Removing s tiles from an optimum gives W_p >= about exp(s log(L^2/s)). This beats 3 once s >= eps L/log L, if the network entropy is o(L).
5. For s <= eps L/log L: W_p <= exp(O(eps L) + network entropy) and W_{p+1} >= 1.
Lemma R (open): networks with at most V_min(L) + o(L) vacancies number exp(o(L)).

## Data (all exact)
V_min(L): 5:0, 6:6, 7:9, 8:14, 9:16, 10:0, 11:11, 12:19, 13:19, 14:21, 15:0, 16:16, 17:29, 18:29, 19:31, 21:21, 22:34, 24:36, 26:26.
L = 20 and 25 have V_min = 0 (perfect tilings). L = 23: V = 29 and 34 are empty, V = 39 is not empty (run timed out).
L = 27: 34 and 39 are empty. L = 28: 34 is empty. L = 29: 36 is empty.
Packings per site (Z/L^2):
- L = 16: V=16 0.25, V=21 72. L = 21: V=21 0.19, V=26 96. L = 26: V=26 0.15, V=31 120, V=36 33182.
- L = 12: V=19 696, V=24 about 157100. L = 17: V=29 5752. L = 22: V=34 4, V=39 58852.
- L = 13: V=19 8, V=24 45670. L = 18: V=29 168, V=34 3862716.
- L = 14: V=21 34, V=26 about 174900. L = 19: V=31 4396, V=36 14243960. L = 24: V=36 1, V=41 442432.
Structure of optima: L = 16 has one straight wall, average 1 vacancy per ro
[... 8252 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:23:25

````
command:
cd /WORK; cat out/log.md | head -30; ls code runs dl dl/* | head -80; nproc; uptime; for f in runs/show_*; do echo == $f; head -40 $f; done | head -130

description:
Look at existing logs and packings
````

### TOOL RESULT  2027-01-01T07:23:25

````
# Log (UTC)
- 2026-12-25 03:06 Read the problem entry. The public issue search shows no earlier issue on this problem.
- 2026-12-25 03:07 to 03:11 Read the source paper. Derived a two-patch swap argument. It reduces the question to norm drops between tower states.
- 2026-12-25 03:11 to 03:14 Exact packing counts on tori L = 5 to 18.
- 2026-12-25 03:15 Cylinder walls: minimal cost and entropy. Some minimal walls for L = 1 mod 5 have entropy 0.4812 per row.
- 2026-12-25 03:16 to 03:22 Counts near maximal packing up to L = 26 with a second code. L = 23 at 39 vacancies timed out.
- 2026-12-25 03:23 Printed optimal packings for L = 16, 22, 24. Checked the full-patch swap identity on L = 10 with no violation.
  The forced-tile variant had no test case at that size.
- Dead end: truncation at range R with nilpotent commutators loses exp(C R^2 log L) against exp(-mu R).
- 2026-12-25 03:24 Preparation finished. Decision: attempt a full proof.
- 2027-01-01 07:21 Prior-work search finished. Issue #7460 covers all levels except the top O(L log L). Issue #14006 covers all levels under a bound on support size. The top window for unrestricted supports was not found in any public source.
code:
pack
pack.cpp
show
show.cpp
swap.py
top
top.cpp
wall.py

dl:
gh
iss
qian
th
zen

dl/gh:
k3781.md
k5632.md
kc.json
lgt.md
r.json

dl/iss:
14006.json
14006.json.md
7370.json
7460.json
7460.json.md
s1.json
s2.json
s3.json
s4.json

dl/qian:
commits.json
log.md
proof.md
proof_head.md

dl/th:
epfl.html
oa.json
omiya.pdf

dl/zen:
1.json
2.json
3.json
any.json
dom.json

runs:
lee.log
pack.log
pack2.log
pdftxt.py
pg_2601.11806.log
pg_2604.11015.log
pg_2610.09662.log
ph_1909.11648.log
ph_2011.14156.log
ph_2611.33987.log
show_16_16.log
show_22_34.log
show_24_36.log
swap.log
top_19_26.log
top_19_31.log
top_19_36.log
top_20_25.log
top_20_30.log
top_21_21.log
top_21_26.log
top_22_34.log
top_22_39.log
top_23_29.log
top_23_34.log
top_23_39.log
1
 07:23:25 up 31 days,  8:33,  3 users,  load average: 0.22, 0.21, 0.52
== runs/show_16_16.log
L=16 V=16
..#...o...#...o.
.o..o....o..o...
...#...o...#...o
..o..o....o..o..
o...#...o...#...
...o..o....o..o.
.o...#...o...#..
....o..o....o..o
..o...#...o...#.
o....o..o....o..
...o...#...o...#
.o....o..o....o.
#...o...#...o...
..o....o..o....o
.#...o...#...o..
o..o....o..o....
rowvac 2 0 2 0 2 0 2 0 2 0 2 0 2 0 2 0
colvac 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1
== runs/show_22_34.log
L=22 V=34
..o...o....o....o..o..
...##...o....o...#...o
.o...o....o....o..o...
...o...o....o...#...o.
o...##...o....o..o....
..o...o....o...#...o..
....o...o....o..o....o
.o...##...o...#...o...
...o...o....o..o....o.
o....o...o...#...o....
..o...##...o..o....o..
....o...o.#..#..o....o
.o....o...#.o..#..o...
...o...#.o....o..#..o.
o....o..#..o....o..#..
..o....o..#..o....o..#
.#..o....o..#..o....o.
o.#...o....o..#..o....
...o....o....o..#..o.#
.o...o....o....o..#..#
..##...o....o....o..o.
o...o....o....o...#...
rowvac 0 3 0 1 2 1 0 3 0 1 2 2 2 2 2 2 2 2 2 2 2 1
colvac 0 1 2 2 2 2 2 2 1 0 3 0 1 2 2 2 2 2 2 1 0 3
== runs/show_24_36.log
L=24 V=36
...o...#...o....o..#..o.
.o....o..o....o..#..o...
....o...#...o..#..o....o
..o....o..o..#..o....o..
o....o...#..#.o....o....
...o....o..o...#.o....o.
.o....o...#..o..#...o...
....o....o.#...o..o....o
..o....o....o.#..#...o..
o....o....o..#..o..o....
...o....o..#..o...#...o.
.o....o..#..o....o..o...
....o..#..o....o...#...o
..o..#..o....o....o..o..
o..#..o....o....o...#...
.#..o....o....o....o..o.
#.o....o....o....o...#..
...#.o....o....o....o..o
.o..#...o....o....o...#.
...o..o....o....o....o.#
o.#..#...o....o....o....
.#..o..o....o....o....o.
..o...#...o....o....o..#
o....o..o....o....o..#..
rowvac 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1
colvac 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2 1 2
````

### TOOL CALL Bash  2027-01-01T07:23:26

````
command:
cd /WORK; for i in 7460 14006; do python3 -I /TOOLS/list_issues.py PC-3781 --comments $i | head -c 1500; echo; done; find dl -name '*.md' | xargs wc | head -30

description:
Check issue comments and downloaded proofs
````

### TOOL RESULT  2027-01-01T07:23:27

````
#14006 by fykuang02, 2026-12-29T17:22:23Z, labels type:solution,no-checker,accepted
  [PC-3781] Solution: Exponential accuracy through the last cross-scar level for growing interaction order
  Result: Using the interior estimate of #7460, I obtain exponentially small spacing error uniformly through the highest nonzero level when every support has at most c_μ L^(3/2)/sqrt(log L) sites for a sufficiently small constant. In particular the order may grow linearly in L with any fixed prefactor. The argument combines a finite-difference identity with extrapolation over the omitted window. 

#7460 by QingyunQian, 2026-12-25T10:21:29Z, labels type:solution,no-checker,accepted
  [PC-3781] Solution: Exponential spacing accuracy through all but O(L log L) levels of the square-lattice cross tower
  Result: I bound the deviation from the prescribed affine spectrum by $`C J\exp(-c_\mu L)`$ simultaneously up to this threshold. The proof uses a uniform $`2^{24}`$ bound on covering multiplicities and a local repacking argument costing the exponential of a perimeter times a logarithm. The number of uncontrolled levels is subextensive. 

2 issue(s) name PC-3781

#14006 by fykuang02, 2026-12-29T17:22:23Z, labels type:solution,no-checker,accepted
  [PC-3781] Solution: Exponential accuracy through the last cross-scar level for growing interaction order
  Result: Using the interior estimate of #7460, I obtain exponentially small spacing error uniformly through the highest nonzero level when every support has at most c_μ L^(3/2)/sqrt(log L) sites for a sufficiently small constant. In particular the order may grow linearly in L with any fixed prefactor. The argument combines a finite-difference identity with extrapolation over the omitted window. 

#7460 by QingyunQian, 2026-12-25T10:21:29Z, labels type:solution,no-checker,accepted
  [PC-3781] Solution: Exponential spacing accuracy through all but O(L log L) levels of the square-lattice cross tower
  Result: I bound the deviation from the prescribed affine spectrum by $`C J\exp(-c_\mu L)`$ simultaneously up to this threshold. The proof uses a uniform $`2^{24}`$ bound on covering multiplicities and a local repacking argument costing the exponential of a perimeter times a logarithm. The number of uncontrolled levels is subextensive. 

2 issue(s) name PC-3781

   150    941   8078 dl/qian/log.md
    94   1209   7974 dl/qian/proof_head.md
    94   1209   7974 dl/qian/proof.md
    63    619   4370 dl/gh/k3781.md
   120   3127  21311 dl/gh/k5632.md
   236  25996 179017 dl/gh/lgt.md
    69    415   3784 dl/iss/7460.json.md
    51    314   3021 dl/iss/14006.json.md
   877  33830 235529 total
````

### TOOL CALL Bash  2027-01-01T07:23:30

````
command:
cd /WORK; cat dl/qian/proof.md; cat dl/gh/k3781.md | head -60; nproc --all

description:
Read the earlier proof
````

### TOOL RESULT  2027-01-01T07:23:30

````
# Exponential spacing accuracy through all but O(L log L) levels of the square-lattice cross tower

A uniform bound for the entire range with at least $`C_\mu L\log L`$ uncovered sites, including densities approaching close packing.

I bound the deviation from the prescribed affine spectrum by $`C J\exp(-c_\mu L)`$ simultaneously up to this threshold. The proof uses a uniform $`2^{24}`$ bound on covering multiplicities and a local repacking argument costing the exponential of a perimeter times a logarithm. The number of uncontrolled levels is subextensive.

## Statement and normalization

Write $`V=L^2`$, $`h_p=V-5p`$ and $`W_p=(Q^+)^p|0\rangle/p!`$. For fixed $`\mu>0`$ there are $`C_\mu,c_\mu>0`$ such that for all sufficiently large $`L`$,

```math
\max_{p:\ W_p\ne0,\ h_p\ge C_\mu L\log L}
|E_p-E_0-p(E_1-E_0)|\le J e^{-c_\mu L}.
```

No translation invariance of $`H`$ or restriction on the cardinalities of its supports is needed. By deleting tiles the nonempty levels form an interval. Its length is of order $`V`$, by taking centers of one color $`x+2y\bmod 5`$ away from a one-site boundary strip. At most $`O_\mu(L\log L)`$ levels are left out.

A packing is a set of centers with disjoint crosses. Its occupied set gives a computational word. Every packing contributes once to $`W_p`$, including multiple packings yielding the same word. Let $`A_p`$ count the packings.

## A uniform multiplicity lemma

Let $`X,Y`$ be the commuting unit shifts. Put $`F=1+X+X^{-1}+Y+Y^{-1}`$. Two indicator vectors of centers giving the same occupied set have difference $`z`$ with entries $`0,\pm1`$ and $`Fz=0`$. Reduce $`F^7z=0`$ modulo seven. Frobenius implies

```math
(1+X^7+X^{-7}+Y^7+Y^{-7})z=0\pmod 7 .
```

Each entry has magnitude at most five, hence the equality holds over the integers. In a common Fourier mode put $`s=x+x^{-1}`$ and $`t=y+y^{-1}`$ for the shift eigenvalues. We need $`t=-1-s`$ and

```math
1+D_7(s)+D_7(-1-s)=0,\qquad D_j(x+x^{-1})=x^j+x^{-j}.
```

The recursion $`D_{j+1}=sD_j-D_{j-1}`$ gives degree six and leading coefficient $`-7`$ for the eliminant. There are at most six choices for $`s`$ and at most two each for $`x,y`$. All differences lie in a common subspace of dimension at most 24. Some at most 24 coordinate projections are jointly injective on this subspace by row rank. A binary vector in a translate is determined by these bits. Thus

```math
A_p\le\|W_p\|^2\le 2^{24}A_p .
```

The same multiplicity bound applies to any proposed set of covered cells on the full torus, including a subset covered by deleted tiles alone.

## Two islands by local repacking

Fix $`p\ge2`$ in the stated range. Choose $`q`$ among $`p-2,p-1,p`$ maximizing $`A_q`$. Write $`h=h_p`$ and let $`R`$ be the least power of two at least $`400V/h`$. It is at most $`800V/h`$, hence less than $`L/16`$ for large $`L`$ in the range considered. We prove that for a fixed pair of centers at graph distance at least $`L/3`$, the number $`M`$ of exterior packings of $`p-2`$ crosses leaving both centered five-by-five boxes empty satisfies

```math
M\ge A_q\exp[-C(\log L+R\log(R+1))]
```

with an absolute $`C`$.

Start from any packing counted in $`A_q`$. A translated square of side $`R`$ has at least $`400R`$ holes by averaging since $`h_q\ge h`$. Descend through dyadic children whenever a child of side $`r'`$ has at least $`400r'`$ holes. The final square $`S`$ of side $`r`$ has between $`400r`$ and $`800r`$ holes, since none of its four children qualifies. In particular $`r\ge400`$.

Center the first box at a middle site of $`S`$, the other a horizontal shift of $`\lfloor L/2\rfloor`$ away. Delete every tile meeting $`S`$ or the second box. The number $`D`$ deleted satisfies

```math
D\le (r^2-400r)/5+4r+49.
```

Indeed tiles contained in the square consume five covered sites each. A crossing tile meets a boundary cell of the square and tiles are disjoint. The far box costs at most 49 by the enlarged square of possible centers. No positive lower bound on $`D`$
[... 8052 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:25:00

````
command:
cd /WORK; mkdir -p work; cat > work/tension.py <<'E'
# walls between perfect domains: states graph and directional tension
import sys, collections, itertools
chiL=int(sys.argv[1]); chiR=int(sys.argv[2]); jump=int(sys.argv[3]) # right phase relative
VM=int(sys.argv[4]); WM=int(sys.argv[5])
# row y of domain (chi,c): centers x = c - 2 chi y mod 5
# state: (A,B,rA,rB): A=row i-1 set within [0,w), B=row i; left: row i centers =0 mod5, row i-1 centers = 2chiL mod 5
# right: row i centers = q mod5, row i-1 centers = q+2chiR
def canon(A,B,lo,hi,a,q):
    # A,B sets of centers valid on [lo,hi); left row i phase a, right row i phase q; outside follow patterns
    la=(a+2*chiL)%5; ra=(q+2*chiR)%5
    f=None
    for x in range(lo,hi+5):
        inA = (x in A) if x<hi else (x%5==ra)
        inB = (x in B) if x<hi else (x%5==q)
        if inA!=(x%5==la) or inB!=(x%5==a): f=x;break
    if f is None: return None
    g=None
    for x in range(hi-1,lo-6,-1):
        inA = (x in A) if x>=lo else (x%5==la)
        inB = (x in B) if x>=lo else (x%5==a)
        if inA!=(x%5==ra) or inB!=(x%5==q): g=x;break
    P=f-((f-a)%5)
    w=max(g+1,f)
    key=(tuple(x-P for x in sorted(A) if P<=x<w)+tuple(x-P for x in range(hi,w) if x%5==ra),
         tuple(x-P for x in sorted(B) if P<=x<w)+tuple(x-P for x in range(hi,w) if x%5==q), w-P,(q-P)%5)
    return key,P
def succ(s):
    A,B,w,q=s
    lo=-10; hi=w+12
    la=(2*chiL)%5; ra=(q+2*chiR)%5
    SA=set(A)|{x for x in range(lo-2,0) if x%5==la}|{x for x in range(w,hi+2) if x%5==ra}
    SB=set(B)|{x for x in range(lo-2,0) if x%5==0}|{x for x in range(w,hi+2) if x%5==q}
    cov=set(SA)
    for x in SB: cov|={x-1,x,x+1}
    U=[x for x in range(lo,hi) if x not in cov]
    # left part of U forced pattern: a' = -2chiL mod5 ; right a''=q-2chiR
    na=(-2*chiL)%5; nq=(q-2*chiR)%5
    res=[]
    # free wall end positions: choose subset with gaps>=3 and vacancies<=VM; force outside [-4, w+4)
    def rec(i,last,vac,C):
        if vac>VM: return
        if i==len(U): res.append((tuple(C),vac)); return
        x=U[i]
        if x-last>=3:
            C.append(x); rec(i+1,x,vac,C); C.pop()
        if x>=lo+5 and x<hi-5: rec(i+1,last,vac+1,C)
    rec(0,-99,0,[])
    out=[]
    for C,v in res:
        C=set(C)
        r=canon(SB&set(range(lo,hi)),C,lo,hi,na,nq)
        if r is None: continue
        k,P=r
        if k[2]>WM: continue
        out.append((k,v,P))
    return out
# start states : right phase (jump) at several cut locations
start=[]
for cut in range(0,5):
  for gap in range(0,8):
    for q in ([jump%5] if chiL==chiR else range(5)):
      lo=-10;hi=25
      la=(2*chiL)%5; ra=(q+2*chiR)%5
      A={x for x in range(lo,cut) if x%5==la}|{x for x in range(cut+gap,hi) if x%5==ra}
      B={x for x in range(lo,cut) if x%5==0}|{x for x in range(cut+gap,hi) if x%5==q}
      ok=all(abs(x-y)>=3 for x in A for y in A if x!=y) and all(abs(x-y)>=3 for x in B for y in B if x!=y) and all(abs(x-y)>=2 for x in A for y in B)
      if ok:
        r=canon(A,B,lo,hi,0,q)
        if r: start.append(r[0])
start=list(dict.fromkeys(start))
idx={};E=[];order=[]
for s in start: idx[s]=len(order);order.append(s)
i=0
while i<len(order):
    for k,v,P in succ(order[i]):
        if k not in idx: idx[k]=len(order);order.append(k)
        E.append((i,idx[k],v,P))
    i+=1
    if len(order)>400000: print("too many");break
print("states",len(order),"edges",len(E))
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
S=np.array([e[0] for e in E]);T=np.array([e[1] for e in E]);C=np.array([e[2] for e in E],float);D=np.array([e[3] for e in E],float)
n=len(order)
nc,lab=connected_components(csr_matrix((np.ones(len(E)),(S,T)),shape=(n,n)),directed=True,connection='strong')
cnt=np.bincount(lab);big=np.argsort(-cnt)[:3];print("SCC sizes",cnt[big])
def minmean(lam):
    w=C-lam*D
    # value iteration on all nodes: m_k(v)=min walk of length k ending at v; estimate via large k
    d=np.zeros(n);K=240
    hist=[]
    for k in range(K):
        nd=np.full(n,np.inf); np.minimum.at(nd,T,d[S]+w); d=nd; hist.append(d.min())
    return (hist[-1]-hist[-121])/120
for lam in [-3,-2,-1.5,-1,-0.75,-0.5,-0.25,0,0.25,0.5,0.75,1,1.5,2,3]:
    print("lam",lam,"min mean",round(minmean(lam),5))
import pickle; pickle.dump((order,E),open(f"work/g_{chiL}_{chiR}_{jump}_{VM}_{WM}.pkl","wb"))
E
which python3; PY=/TOOLS/python3
for a in "1 1 1" "1 1 2" "1 -1 0"; do echo "== $a"; timeout 300 $PY -I work/tension.py $a 2 14; done

description:
Compute wall tensions by row transfer graph
````

### TOOL RESULT  2027-01-01T07:25:01

````
/PYTHON/bin/python3
== 1 1 1
states 21 edges 21
SCC sizes [2 1 1]
lam -3 min mean -5.0
lam -2 min mean -3.0
lam -1.5 min mean -2.0
lam -1 min mean -1.0
lam -0.75 min mean -0.5
lam -0.5 min mean 0.0
lam -0.25 min mean 0.5
lam 0 min mean 1.0
lam 0.25 min mean 0.875
lam 0.5 min mean 0.75
lam 0.75 min mean 0.625
lam 1 min mean 0.5
lam 1.5 min mean 0.25
lam 2 min mean 0.0
lam 3 min mean -0.5
== 1 1 2
states 122 edges 206
SCC sizes [36  3  3]
lam -3 min mean -4.0
lam -2 min mean -2.0
lam -1.5 min mean -1.0
lam -1 min mean 0.0
lam -0.75 min mean 0.5
lam -0.5 min mean 1.0
lam -0.25 min mean 1.5
lam 0 min mean 2.0
lam 0.25 min mean 1.25
lam 0.5 min mean 0.5
lam 0.75 min mean -0.25
lam 1 min mean -1.0
lam 1.5 min mean -2.5
lam 2 min mean -4.0
lam 3 min mean -7.0
== 1 -1 0
states 237 edges 280
SCC sizes [10  1  1]
lam -3 min mean -2.0
lam -2 min mean -1.0
lam -1.5 min mean -0.5
lam -1 min mean 0.0
lam -0.75 min mean 0.25
lam -0.5 min mean 0.5
lam -0.25 min mean 0.75
lam 0 min mean 1.0
lam 0.25 min mean 0.75
lam 0.5 min mean 0.5
lam 0.75 min mean 0.25
lam 1 min mean 0.0
lam 1.5 min mean -0.5
lam 2 min mean -1.0
lam 3 min mean -2.0
````

### TOOL CALL Bash  2027-01-01T07:25:14

````
command:
cd /WORK; cat > work/ext.py <<'E'
import pickle,sys,numpy as np
from fractions import Fraction as F
order,E=pickle.load(open(sys.argv[1],"rb"))
n=len(order)
S=np.array([e[0] for e in E]);T=np.array([e[1] for e in E]);C=np.array([e[2] for e in E]);D=np.array([e[3] for e in E])
def best(a,b): # minimize a*C - b*D mean exactly through Howard-like: value iteration then extract cycle
    w=(a*C-b*D).astype(float)
    d=np.zeros(n);K=200;par=[]
    o=np.argsort(T,kind='stable')
    for k in range(K):
        val=d[S]+w
        nd=np.full(n,np.inf); np.minimum.at(nd,T,val)
        p=np.full(n,-1); ok=np.where(val==nd[T])[0]; p[T[ok]]=ok; par.append(p); d=nd
    v=int(np.argmin(d)); seen={};path=[]
    k=K-1;c=x=0;cum=[(0,0)]
    res=None
    while k>=0:
        if v in seen:
            j=seen[v]; L=len(cum)-1-j; cc=cum[-1][0]-cum[j][0]; xx=cum[-1][1]-cum[j][1]
            m=F(int(a*cc-b*xx),L)
            if res is None or m<res[0]: res=(m,F(int(xx),L),F(int(cc),L),L)
        seen[v]=len(cum)-1
        e=par[k][v]; c+=C[e];x+=D[e];cum.append((c,x)); v=S[e];k-=1
    return res
pts={}
for (a,b) in [(1,0)]+[(q,p*s) for q in range(1,9) for p in range(1,25) for s in (1,-1)]:
    r=best(a,b)
    if r: pts[(r[1],r[2])]=r[3]
print(" ".join(f"(dx={x},c={c})" for (x,c) in sorted(pts)))
E
PY=/TOOLS/python3
for a in "1 1 1" "1 1 2" "1 1 3" "1 1 4" "1 -1 0" "-1 1 0"; do for l in "2 14" "4 16"; do echo "== $a $l"; timeout 600 $PY -I work/tension.py $a $l | grep -v lam;  set -- $a; set -- $a $l; timeout 300 $PY -I work/ext.py work/g_$1_$2_$3_$4_$5.pkl; done; done

description:
Extract extremal wall directions and costs

timeout:
600000
````

### TOOL RESULT  2027-01-01T07:27:28

````
== 1 1 1 2 14
states 21 edges 21
SCC sizes [2 1 1]
(dx=-2,c=1) (dx=1/2,c=1)
== 1 1 1 4 16
states 2671 edges 12471
SCC sizes [1322    3    1]
(dx=-2,c=1) (dx=1/2,c=1) (dx=4/3,c=8/3) (dx=7/4,c=7/2)
== 1 1 2 2 14
states 122 edges 206
SCC sizes [36  3  3]
(dx=-2,c=2) (dx=0,c=2) (dx=3,c=2)
== 1 1 2 4 16
states 4434 edges 20020
SCC sizes [2078    1    1]
(dx=-2,c=2) (dx=1/2,c=2) (dx=3,c=2)
== 1 1 3 2 14
states 37 edges 39
SCC sizes [6 1 1]
(dx=-1/3,c=4/3) (dx=1/2,c=1/2) (dx=4/3,c=4/3)
== 1 1 3 4 16
states 5568 edges 22894
SCC sizes [1827    2    2]
(dx=-2,c=3) (dx=1/2,c=1/2) (dx=3,c=3)
== 1 1 4 2 14
states 69 edges 95
SCC sizes [11  2  2]
(dx=-3/4,c=3/2) (dx=-1/3,c=2/3) (dx=1/2,c=3/2)
== 1 1 4 4 16
states 4261 edges 17893
SCC sizes [1456    1    1]
(dx=-2,c=4) (dx=-1/3,c=2/3) (dx=3,c=4)
== 1 -1 0 2 14
states 237 edges 280
SCC sizes [10  1  1]
(dx=-1,c=1) (dx=1,c=1)
== 1 -1 0 4 16
states 24791 edges 105989
SCC sizes [8814    1    1]
(dx=-2,c=2) (dx=-1,c=1) (dx=1,c=1) (dx=3,c=3)
== -1 1 0 2 14
states 188 edges 209
SCC sizes [10  1  1]
(dx=-1,c=1) (dx=0,c=1) (dx=1,c=1)
== -1 1 0 4 16
states 20738 edges 87924
SCC sizes [7300    1    1]
(dx=-3,c=3) (dx=-1,c=1) (dx=0,c=1) (dx=1,c=1) (dx=5/2,c=5/2) (dx=3,c=3)
````

### TOOL CALL Bash  2027-01-01T07:28:56

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (PC-3781)
- 07:21 start. Only need no-spike A_p <= exp(eta L) A_{p+1} for V_p < C L log L (rest is #7460). Equivalent hard step: Lemma R.
- Row transfer: U_i = row i minus cover of N_i, N_{i-1}; N_{i+1} subset of U_i with gaps>=3; v_i=|U_i|-|N_{i+1}|. (work/tension.py, ext.py)
- Wall tension (numerical, displacement (a,b), left c, right c+j, chi=+ means x+2y=c): +- wall: max(|a|,|b|).
  ++ jump1: max(b,2a,-a-b). tau_2(a,b)=tau_1(b,-a), tau_4(a,b)=tau_1(-a,-b), tau_3(a,b)=tau_1(-b,a). chi=-: tau^-_j(a,b)=tau^+_j(-a,b).
- Spike at V_min (rigid optimum, entropic at V_min+5k) would give a counterexample by multi-scale H. So truth depends on networks.
E
cat > work/net.py <<'E'
import sys,itertools,numpy as np
from scipy.optimize import linprog
from multiprocessing import Pool
nV=int(sys.argv[1]); r=int(sys.argv[2]); B=int(sys.argv[3])
nE=3*nV//2
def t1(): return [(0,1),(2,0),(-1,-1)]
def forms(j,chi):
    f=t1() # tau_1 forms (coef a, coef b)
    if j==1: g=f
    if j==2: g=[(-q,p) for p,q in f]      # tau_2(a,b)=tau_1(b,-a): p*b - q*a
    if j==4: g=[(-p,-q) for p,q in f]
    if j==3: g=[(q,-p) for p,q in f]      # tau_1(-b,a): -p*b + q*a
    if chi<0: g=[(-p,q) for p,q in g]
    return g
PM=[(1,0),(-1,0),(0,1),(0,-1)]
# ribbon graphs: vertex k has darts 3k,3k+1,3k+2 in ccw order; alpha= matching of darts
def matchings(ds):
    if not ds: yield [];return
    a=ds[0]
    for i in range(1,len(ds)):
        for m in matchings(ds[1:i]+ds[i+1:]): yield [(a,ds[i])]+m
def canon(m):
    # canonical form under relabeling: BFS from each dart
    al={}
    for a,b in m: al[a]=b;al[b]=a
    best=None
    for s in range(3*nV):
        lab={};order=[]
        def add(d):
            v=d//3
            for k in range(3):
                x=3*v+(d-3*v+k)%3
                lab[x]=len(order);order.append(x)
        add(s);i=0;code=[]
        while i<len(order):
            b=al[order[i]]
            if b not in lab: add(b)
            code.append(lab[b]);i+=1
        if len(order)<3*nV: return None
        c=tuple(code)
        if best is None or c<best: best=c
    return best
def maps():
    seen=set();out=[]
    for m in matchings(list(range(3*nV))):
        al={}
        for a,b in m: al[a]=b;al[b]=a
        # faces: next dart along face with face on the LEFT: arrive at alpha(d), turn to previous ccw (clockwise next)
        face={};F=0
        for d in range(3*nV):
            if d in face: continue
            x=d
            while x not in face:
                face[x]=F; y=al[x]; x=3*(y//3)+(y%3-1)%3
            F+=1
        if F!=nV//2: continue
        c=canon(m)
        if c is None or c in seen: continue
        seen.add(c); out.append((m,al,face,F))
    return out
def cocycles(m,face,F):
    # h_e integer per edge, sum over left-face boundary zero; mod coboundary. tree gauge.
    par=list(range(nV))
    def fd(x):
        while par[x]!=x:x=par[x]
        return x
    tree=[]
    for k,(a,b) in enumerate(m):
        u,v=fd(a//3),fd(b//3)
        if u!=v: par[u]=v;tree.append(k)
    import sympy
    rows=[]
    for f in range(F):
        row=[0]*len(m)
        for k,(a,b) in enumerate(m):
            if face[a]==f: row[k]+=1
            if face[b]==f: row[k]-=1
        rows.append(row)
    for k in tree:
        row=[0]*len(m);row[k]=1;rows.append(row)
    ns=sympy.Matrix(rows).nullspace()
    assert len(ns)==2
    M=np.array([[int(x*sympy.ilcm(*[y.q for y in v])) for x in v] for v in ns])
    # entries expected 0,+-1 ; check primitive lattice
    from math import gcd
    g=0
    for i in range(len(m)):
        for j in range(len(m)):
            g=gcd(g,int(M[0,i]*M[1,j]-M[0,j]*M[1,i]))
    assert g==1,(M,)
    return M
def facelifts(m,al,face,F,h):
    # assign lift vector to each (dart) : left face of dart d starting at vertex lift 0 is face[d] translated by off[d]
    off={}
    hd={}
    for k,(a,b) in enumerate(m): hd[a]=h[:,k];hd[b]=-h[:,k]
    for d in range(3*nV):
        if d in off: continue
        x=d;o=np.zeros(2,int)
        while x not in off:
            off[x]=o.copy(); o=o-hd[x]; y=al[x]; x=3*(y//3)+(y%3-1)%3
        assert (o==0).all() and x==d
    return off,hd
def solve(task):
    m,al,face,F,h,chis,cs=task
    off,hd=facelifts(m,al,face,F,h)
    nv=2*nV+nE
    A=[];b=[]
    types=[]
    for k,(d,e) in enumerate(m):
        fl,fr=face[d],face[e]
        # left face of d at start vertex lift0: lift off[d]. right face = left face of e, e starts at vertex lift h: lift off[e]+h
        ol=off[d];orr=off[e]+h[:,k]
        if chis[fl]!=chis[fr]: fs=PM;types.append('pm')
        else:
            chi=chis[fl]
            cl=cs[fl]+r*(ol[0]+2*chi*ol[1]);cr=cs[fr]+r*(orr[0]+2*chi*orr[1])
            j=int(cr-cl)%5
            if j==0: fs=[(0,0)];types.append('0')
            else: fs=forms(j,chi);types.append(('+' if chi>0 else '-')+str(j))
        u,v=d//3,e//3
        for p,q in fs:
            row=[0]*nv
            row[2*v]+=p;row[2*v+1]+=q;row[2*u]-=p;row[2*u+1]-=q;row[2*nV+k]=-1
            A.append(row);b.append(-(p*h[0,k]+q*h[1,k]))
    c=[0]*(2*nV)+[1]*nE
    bd=[(0,0),(0,0)]+[(-20,20)]*(2*nV-2)+[(0,None)]*nE
    s=linprog(c,A_ub=A,b_ub=b,bounds=bd,method='highs')
    if s.status!=0: return None
    P=s.x[:2*nV].reshape(-1,2)
    ed=[(types[k],tuple(np.round(P[e//3]+h[:,k]-P[d//3],4)),round(s.x[2*nV+k],4)) for k,(d,e) in enumerate(m)]
    return round(s.fun,6),ed
if __name__=="__main__":
    ms=maps();print("maps",len(ms))
    SL=[np.array([[a,b],[c,d]]) for a in range(-B,B+1) for b in range(-B,B+1) for c in range(-B,B+1) for d in range(-B,B+1) if abs(a*d-b*c)==1]
    tasks=[]
    for m,al,face,F in ms:
        M=cocycles(m,face,F)
        # orientation: intersection sign. determine by area form: sum over vertices... use test: both signs, filter by orientation functional
        def area(h):
            # sum over face polygons signed area with all p=0 offsets generic -> use random vertex positions
            rng=np.random.RandomState(1);P=rng.rand(nV,2)*.1;tot=0
            for f in range(F):
                d=[x for x in face if face[x]==f][0];x=d;o=np.zeros(2);pts=[]
                hd={}
                for k,(a,b) in enumerate(m): hd[a]=h[:,k];hd[b]=-h[:,k]
                while True:
                    pts.append(P[x//3]+o);o=o+hd[x];y=al[x];x=3*(y//3)+(y%3-1)%3
                    if x==d:break
                pts=np.array(pts);q=np.roll(pts,-1,0);tot+=0.5*(pts[:,0]*q[:,1]-pts[:,1]*q[:,0]).sum()
            return tot
        for S in SL:
            h=S@M
            if area(h)<0.5: continue
            for chis in itertools.product([1,-1],repeat=F):
                if chis[0]<0: continue
                seen=set();fr=[]
                for f in range(F):
                    if chis[f] in seen: fr.append(range(5))
                    else: fr.append([0]);seen.add(chis[f])
                for cs in itertools.product(*fr): tasks.append((m,al,face,F,h,chis,cs))
    print("tasks",len(tasks),flush=True)
    with Pool(12) as p: R=p.map(solve,tasks,chunksize=50)
    R=[(x[0],x[1],t) for x,t in zip(R,tasks) if x]
    R.sort(key=lambda z:z[0])
    from collections import Counter
    print("values",sorted(Counter(x[0] for x in R).items())[:6])
    for x in R[:int(sys.argv[4])]: print(x[0],[e for e in x[1]],x[2][5])
E
export OMP_NUM_THREADS=1; PY=/TOOLS/python3
for r in 1 2 3 4; do echo "== r=$r"; timeout 110 $PY -I work/net.py 2 $r 2 1;  timeout 250 $PY -I work/net.py 4 $r 2 3; done

description:
Minimize periodic wall networks by LP

timeout:
600000
````

### TOOL RESULT  2027-01-01T07:29:00

````
Exit code 1
== r=1
maps 1
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
maps 5
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
== r=2
maps 1
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
maps 5
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
== r=3
maps 1
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
maps 5
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
== r=4
maps 1
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
maps 5
Traceback (most recent call last):
  File "/WORK/work/net.py", line 138, in <module>
    M=cocycles(m,face,F)
      ^^^^^^^^^^^^^^^^^^
  File "/WORK/work/net.py", line 71, in cocycles
    import sympy
ModuleNotFoundError: No module named 'sympy'
````

### TOOL CALL Bash  2027-01-01T07:29:04

````
command:
cd /WORK; for P in /PYTHON/bin/python3 /usr/bin/python3 /TOOLS/python3; do for m in numpy scipy sympy mpmath; do $P -I -c "import $m;print('$P','$m',$m.__version__)" 2>/dev/null; done; done
export OMP_NUM_THREADS=1; PY=/PYTHON/bin/python3
$PY -I -c "import scipy,sympy" && (for r in 1 2 3 4; do (timeout 200 $PY -I work/net.py 2 $r 2 1 > work/n2_$r.log 2>&1) & done; wait; tail -n 4 work/n2_*.log)

description:
Check Python packages and run two-vertex networks
````

### TOOL RESULT  2027-01-01T07:29:06

````
/PYTHON/bin/python3 numpy 2.3.4
/PYTHON/bin/python3 scipy 1.16.3
/PYTHON/bin/python3 sympy 1.14.0
/PYTHON/bin/python3 mpmath 1.4.1
/TOOLS/python3 numpy 2.5.5
/TOOLS/python3 scipy 1.18.1
==> work/n2_1.log <==
maps 1
tasks 52
values [(1.0, 20), (2.0, 12), (3.0, 12), (4.0, 4), (6.0, 4)]
1.0 [('+4', (np.float64(2.0), np.float64(-1.0)), np.float64(1.0)), ('+1', (np.float64(0.0), np.float64(0.0)), np.float64(0.0)), ('0', (np.float64(1.0), np.float64(-1.0)), np.float64(0.0))] (1,)

==> work/n2_2.log <==
maps 1
tasks 52
values [(2.0, 36), (3.0, 12), (4.0, 4)]
2.0 [('+3', (np.float64(2.0), np.float64(-1.0)), np.float64(2.0)), ('+2', (np.float64(0.0), np.float64(0.0)), np.float64(0.0)), ('0', (np.float64(1.0), np.float64(-1.0)), np.float64(0.0))] (1,)

==> work/n2_3.log <==
maps 1
tasks 52
values [(2.0, 12), (3.0, 36), (4.0, 4)]
2.0 [('+4', (np.float64(0.8), np.float64(0.6)), np.float64(1.4)), ('+4', (np.float64(-0.2), np.float64(0.6)), np.float64(0.4)), ('+2', (np.float64(-0.2), np.float64(-0.4)), np.float64(0.2))] (1,)

==> work/n2_4.log <==
maps 1
tasks 52
values [(2.0, 12), (3.0, 12), (4.0, 28)]
2.0 [('+2', (np.float64(1.2), np.float64(0.4)), np.float64(0.8)), ('+2', (np.float64(0.2), np.float64(0.4)), np.float64(0.8)), ('+1', (np.float64(0.2), np.float64(-0.6)), np.float64(0.4))] (1,)
````

### TOOL CALL Bash  2027-01-01T07:29:10

````
command:
cd /WORK; export OMP_NUM_THREADS=1; PY=/PYTHON/bin/python3
sed -i 's/Pool(12)/Pool(3)/' work/net.py
(for r in 1 2 3 4; do (timeout 280 $PY -I work/net.py 4 $r 1 400 > work/n4_$r.log 2>&1) & done; wait; for r in 1 2 3 4; do head -n 5 work/n4_$r.log | sed 's/np.float64(\([-0-9.]*\))/\1/g' | cut -c1-600; done)

description:
Minimize four-vertex networks

timeout:
300000
````

### TOOL RESULT  2027-01-01T07:29:11

````
maps 5
tasks 600
values [(1.0, 92), (1.666667, 8), (2.0, 336), (2.333333, 4), (2.4, 8), (2.5, 8)]
1.0 [('pm', (0.0, 0.0), 0.0), ('0', (-20.0, -20.0), 0.0), ('0', (0.0, 1.0), 0.0), ('0', (1.0, 0.0), 0.0), ('-3', (0.0, 0.0), 0.0), ('-2', (1.0, -2.0), 1.0)] (1, -1)
1.0 [('pm', (0.0, 0.0), 0.0), ('0', (-20.0, -20.0), 0.0), ('0', (1.0, 0.0), 0.0), ('0', (0.0, 0.0), 0.0), ('-4', (-2.0, -1.0), 1.0), ('-1', (0.0, 0.0), 0.0)] (1, -1)
maps 5
tasks 600
values [(1.666667, 8), (2.0, 404), (2.142857, 8), (2.25, 8), (2.333333, 4), (2.5, 4)]
1.666667 [('+4', (-0.0667, 0.2), 0.1333), ('+3', (-0.8, -0.2667), 0.5333), ('+3', (0.2667, 0.5333), 0.2667), ('+3', (0.2667, 0.5333), 0.2667), ('+1', (-0.6667, 0.3333), 0.3333), ('+1', (0.0667, -0.2), 0.1333)] (1, 1)
1.666667 [('+1', (-0.5333, 0.2667), 0.2667), ('+2', (-0.3333, -0.6667), 0.3333), ('+2', (0.2, 0.0667), 0.1333), ('+2', (0.2, 0.0667), 0.1333), ('+4', (-0.2667, 0.8), 0.5333), ('+4', (0.5333, -0.2667), 0.2667)] (1, 1)
maps 5
tasks 600
values [(1.666667, 8), (2.0, 308), (2.2, 8), (2.333333, 4), (2.5, 12), (3.0, 232)]
1.666667 [('+1', (-0.1333, 0.0667), 0.0667), ('+2', (-0.3333, -0.6667), 0.3333), ('+2', (0.8, 0.2667), 0.5333), ('+2', (0.8, 0.2667), 0.5333), ('+4', (-0.0667, 0.2), 0.1333), ('+4', (0.1333, -0.0667), 0.0667)] (1, 1)
1.666667 [('+4', (-0.2667, 0.8), 0.5333), ('+3', (-0.2, -0.0667), 0.1333), ('+3', (0.0667, 0.1333), 0.0667), ('+3', (0.0667, 0.1333), 0.0667), ('+1', (-0.6667, 0.3333), 0.3333), ('+1', (0.2667, -0.8), 0.5333)] (1, 1)
maps 5
tasks 600
values [(2.0, 336), (2.4, 8), (2.5, 4), (2.666667, 12), (3.0, 112), (4.0, 128)]
2.0 [('0', (0.0, 0.0), 0.0), ('0', (20.0, 20.0), 0.0), ('+3', (-1.3, -0.1), 1.2), ('+2', (0.0, 0.0), 0.0), ('+2', (0.3, 0.1), 0.2), ('+1', (0.3, -0.9), 0.6)] (1, 1)
2.0 [('+1', (0.0, 0.0), 0.0), ('0', (20.0, 20.0), 0.0), ('+3', (-1.3, -0.1), 1.2), ('+2', (0.0, 0.0), 0.0), ('+2', (0.3, 0.1), 0.2), ('+1', (0.3, -0.9), 0.6)] (1, 1)
````

### TOOL CALL Bash  2027-01-01T07:29:33

````
command:
cd /WORK; export OMP_NUM_THREADS=1; PY=/PYTHON/bin/python3
(for r in 2 3 4; do (timeout 550 $PY -I work/net.py 6 $r 1 60 > work/n6_$r.log 2>&1) & done; wait; for r in 2 3 4; do head -n 6 work/n6_$r.log | sed 's/np.float64(\([-0-9.]*\))/\1/g' | cut -c1-700; done); date -u

description:
Minimize six-vertex networks for residues 2 to 4

timeout:
600000
````

### TOOL CALL Bash  2027-01-01T07:29:37

````
command:
cd /WORK; cat > work/label.py <<'E'
# label cells of a packing by local domain: read show log, print domain phase map
import sys
L=int(sys.argv[2]); g=[l.strip() for l in open(sys.argv[1]) if len(l.strip())==L and set(l.strip())<=set('.o#')]
c={(x,y) for y in range(L) for x in range(L) if g[y][x]=='o'}
def at(x,y): return (x%L,y%L) in c
for y in range(L):
    s=''
    for x in range(L):
        if at(x,y):
            p=sum(at(x+a,y+b) for a,b in((2,1),(-1,2),(-2,-1),(1,-2)))
            m=sum(at(x+a,y+b) for a,b in((2,-1),(1,2),(-2,1),(-1,-2)))
            # + : vectors with a+2b=0: (2,-1),(1,2)..
            s+='P' if m==4 else 'M' if p==4 else 'o'
        else: s+='#' if g[y][x]=='#' else '.'
    print(s)
E
python3 -I work/label.py runs/show_24_36.log 24; echo; python3 -I work/label.py runs/show_22_34.log 22

description:
Show the domains in the optimal packings
````

### TOOL RESULT  2027-01-01T07:38:43

````
Fri Jan  1 07:38:43 UTC 2027
````

### TOOL RESULT  2027-01-01T07:38:43

````
...P...#...P....o..#..o.
.P....o..o....o..#..o...
....P...#...o..#..o....P
..P....o..o..#..o....P..
P....P...#..#.o....P....
...P....o..o...#.o....P.
.P....P...#..M..#...P...
....P....o.#...o..o....P
..P....P....o.#..#...P..
P....P....o..#..o..o....
...P....o..#..o...#...P.
.P....o..#..o....o..o...
....o..#..o....P...#...P
..o..#..o....P....o..o..
o..#..o....P....P...#...
.#..o....P....P....o..o.
#.o....P....P....P...#..
...#.o....P....P....o..o
.M..#...P....P....P...#.
...o..o....P....P....o.#
o.#..#...P....P....P....
.#..o..o....P....P....o.
..o...#...P....P....o..#
o....o..o....P....o..#..

..o...M....M....o..o..
...##...M....M...#...M
.M...o....M....o..o...
...o...M....M...#...M.
M...##...M....o..o....
..M...o....M...#...M..
....o...M....o..o....M
.M...##...M...#...M...
...M...o....o..o....M.
M....o...M...#...M....
..M...##...o..o....M..
....M...o.#..#..o....M
.M....o...#.o..#..o...
...M...#.o....o..#..o.
o....M..#..o....o..#..
..o....o..#..o....o..#
.#..M....o..#..o....o.
o.#...M....o..#..o....
...o....M....o..#..o.#
.o...M....M....o..#..#
..##...M....M....o..o.
M...o....M....M...#...
````

### TOOL CALL Bash  2027-01-01T07:40:24

````
command:
cd /WORK; cat > work/dual.py <<'E'
import sys,numpy as np
from math import gcd
from scipy.optimize import linprog
B=int(sys.argv[1])
def forms(j,chi):
    f=[(0,1),(2,0),(-1,-1)]
    g={1:f,2:[(-q,p) for p,q in f],4:[(-p,-q) for p,q in f],3:[(q,-p) for p,q in f]}[j]
    return [(-p,q) for p,q in g] if chi<0 else g
PM=[(1,0),(-1,0),(0,1),(0,-1)]
PQ=[(p,q) for p in range(-B,B+1) for q in range(0,B+1) if gcd(p,q)==1 and (q>0 or p>0)]
types=[(1,j) for j in range(1,5)]+[(-1,j) for j in range(1,5)]+['pm','mp']
def tau(t,a,b):
    fs=PM if isinstance(t,str) else forms(t[1],t[0])
    return max(p*a+q*b for p,q in fs)
def opp(t): return {'pm':'mp','mp':'pm'}[t] if isinstance(t,str) else (t[0],5-t[1])
rays=set()
def add(a,b):
    g=gcd(a,b); rays.add((a//g,b//g))
for p,q in PQ: add(p,q);add(-p,-q)
for v in [(-2,1),(1,2),(1,-3),(1,1)]:
    for s in (1,-1):
        for m in (1,-1):
            x=(s*v[0]*m,s*v[1]); 
            for k in range(4): add(*x); x=(-x[1],x[0])
def run(r,show=False):
    names={}
    def V(n): return names.setdefault(n,len(names))
    A=[];b=[]
    def le(terms,rhs): A.append(terms);b.append(rhs)
    for L in PQ:
        V(('W',L))
        for t in types: V(('rho',L,t))
        for base in (1,-1):
            for chi in (1,-1):
                for c in range(5): V(('d',L,base,chi,c))
            D=lambda chi,c: ('d',L,base,chi,c%5)
            for chi in (1,-1):
                for c in range(5):
                    for j in range(1,5): le({D(chi,c+j):1,D(chi,c):-1,('rho',L,(chi,j)):-1},0)
                    for c2 in range(5): le({D(-chi,c2):1,D(chi,c):-1,('rho',L,'pm' if chi>0 else 'mp'):-1},0)
            tw=r*(L[0]+2*base*L[1])
            if tw%5==0: le({('W',L):1},0)
            else: le({('W',L):1,D(base,tw):-1,D(base,0):1},0)
    for t in types:
        for a,bb in rays:
            row={}
            for L in PQ:
                x=L[0]*bb-L[1]*a
                if x>0: row[('rho',L,t)]=x
                if x<0: row[('rho',L,opp(t))]=-x
            le(row,tau(t,a,bb))
    n=len(names)
    from scipy.sparse import lil_matrix
    M=lil_matrix((len(A),n))
    for i,row in enumerate(A):
        for k,v in row.items(): M[i,names[k]]+=v
    c=np.zeros(n)
    for L in PQ: c[names[('W',L)]]=-1
    bd=[(0,None) if k[0] in('W','rho') else (None,None) for k in names]
    s=linprog(c,A_ub=M.tocsr(),b_ub=b,bounds=bd,method='highs')
    print("r",r,"bound",-s.fun if s.status==0 else s.message)
    if show:
        for L in PQ:
            w=s.x[names[('W',L)]]
            if w>1e-9: print("  line",L,"W",round(w,4),{str(t):round(s.x[names[('rho',L,t)]],4) for t in types})
for r in (1,2,3,4): run(r,True)
E
PY=/PYTHON/bin/python3; for B in 1 2 3; do echo B=$B; timeout 100 $PY -I work/dual.py $B | cut -c1-260; done

description:
Solve the dual LP for network lower bounds
````

### TOOL RESULT  2027-01-01T07:40:25

````
B=1
r 1 bound 1.0
  line (1, 1) W 1.0 {'(1, 1)': np.float64(0.3333), '(1, 2)': np.float64(0.6667), '(1, 3)': np.float64(1.0), '(1, 4)': np.float64(0.5), '(-1, 1)': np.float64(0.6667), '(-1, 2)': np.float64(0.5), '(-1, 3)': np.float64(0.3333), '(-1, 4)': np.float64(1.0), 'pm': n
r 2 bound 1.4736842105263155
  line (0, 1) W 0.7368 {'(1, 1)': np.float64(0.3158), '(1, 2)': np.float64(0.3684), '(1, 3)': np.float64(0.4211), '(1, 4)': np.float64(0.7368), '(-1, 1)': np.float64(0.7368), '(-1, 2)': np.float64(0.4211), '(-1, 3)': np.float64(0.3684), '(-1, 4)': np.float64(0
  line (1, 0) W 0.7368 {'(1, 1)': np.float64(0.3684), '(1, 2)': np.float64(0.7368), '(1, 3)': np.float64(0.3158), '(1, 4)': np.float64(0.4211), '(-1, 1)': np.float64(0.3684), '(-1, 2)': np.float64(0.7368), '(-1, 3)': np.float64(0.3158), '(-1, 4)': np.float64(0
r 3 bound 1.0434782608695654
  line (-1, 1) W 0.2609 {'(1, 1)': np.float64(0.1957), '(1, 2)': np.float64(0.0652), '(1, 3)': np.float64(0.2609), '(1, 4)': np.float64(0.1304), '(-1, 1)': np.float64(0.2609), '(-1, 2)': np.float64(0.1957), '(-1, 3)': np.float64(0.1304), '(-1, 4)': np.float64(
  line (0, 1) W 0.2609 {'(1, 1)': np.float64(0.2609), '(1, 2)': np.float64(0.087), '(1, 3)': np.float64(0.1304), '(1, 4)': np.float64(0.1739), '(-1, 1)': np.float64(0.1739), '(-1, 2)': np.float64(0.1304), '(-1, 3)': np.float64(0.087), '(-1, 4)': np.float64(0.2
  line (1, 0) W 0.2609 {'(1, 1)': np.float64(0.087), '(1, 2)': np.float64(0.1739), '(1, 3)': np.float64(0.2609), '(1, 4)': np.float64(0.1304), '(-1, 1)': np.float64(0.087), '(-1, 2)': np.float64(0.1739), '(-1, 3)': np.float64(0.2609), '(-1, 4)': np.float64(0.1
  line (1, 1) W 0.2609 {'(1, 1)': np.float64(0.0652), '(1, 2)': np.float64(0.1304), '(1, 3)': np.float64(0.1957), '(1, 4)': np.float64(0.2609), '(-1, 1)': np.float64(0.1304), '(-1, 2)': np.float64(0.2609), '(-1, 3)': np.float64(0.0652), '(-1, 4)': np.float64(0
r 4 bound 1.2413793103448276
  line (-1, 1) W 0.2069 {'(1, 1)': np.float64(0.1379), '(1, 2)': np.float64(0.1034), '(1, 3)': np.float64(0.069), '(1, 4)': np.float64(0.2069), '(-1, 1)': np.float64(0.069), '(-1, 2)': np.float64(0.1379), '(-1, 3)': np.float64(0.2069), '(-1, 4)': np.float64(0.
  line (0, 1) W 0.4138 {'(1, 1)': np.float64(0.1379), '(1, 2)': np.float64(0.2759), '(1, 3)': np.float64(0.4138), '(1, 4)': np.float64(0.2069), '(-1, 1)': np.float64(0.2069), '(-1, 2)': np.float64(0.4138), '(-1, 3)': np.float64(0.2759), '(-1, 4)': np.float64(0
  line (1, 0) W 0.4138 {'(1, 1)': np.float64(0.2759), '(1, 2)': np.float64(0.2069), '(1, 3)': np.float64(0.1379), '(1, 4)': np.float64(0.4138), '(-1, 1)': np.float64(0.2759), '(-1, 2)': np.float64(0.2069), '(-1, 3)': np.float64(0.1379), '(-1, 4)': np.float64(0
  line (1, 1) W 0.2069 {'(1, 1)': np.float64(0.1034), '(1, 2)': np.float64(0.2069), '(1, 3)': np.float64(0.1379), '(1, 4)': np.float64(0.069), '(-1, 1)': np.float64(0.2069), '(-1, 2)': np.float64(0.069), '(-1, 3)': np.float64(0.1034), '(-1, 4)': np.float64(0.1
B=2
r 1 bound 1.0
  line (1, 0) W 1.0 {'(1, 1)': np.float64(1.0), '(1, 2)': np.float64(0.3333), '(1, 3)': np.float64(0.5), '(1, 4)': np.float64(0.6667), '(-1, 1)': np.float64(1.0), '(-1, 2)': np.float64(0.3333), '(-1, 3)': np.float64(0.5), '(-1, 4)': np.float64(0.6667), 'pm': n
r 2 bound 1.4736842105263157
  line (0, 1) W 0.7368 {'(1, 1)': np.float64(0.3158), '(1, 2)': np.float64(0.3684), '(1, 3)': np.float64(0.4211), '(1, 4)': np.float64(0.7368), '(-1, 1)': np.float64(0.7368), '(-1, 2)': np.float64(0.4211), '(-1, 3)': np.float64(0.3684), '(-1, 4)': np.float64(0
  line (1, 0) W 0.7368 {'(1, 1)': np.float64(0.3684), '(1, 2)': np.float64(0.7368), '(1, 3)': np.float64(0.3158), '(1, 4)': np.float64(0.4211), '(-1, 1)': np.float64(0.3684), '(-1, 2)': np.float64(0.7368), '(-1, 3)': np.float64(0.3158), '(-1, 4)': np.float64(0
r 3 bound 1.0434782608695652
  line (-1, 1) W 0.2609 {'(1, 1)': np.float64(0.1957), '(1, 2)': np.float64(0.0652), '(1, 3)': np.float64(0.2609), '(1, 4)': np.float64(0.1304), '(-1, 1)': np.float6
[... 4927 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:41:22

````
command:
cd /WORK; cat > work/search.py <<'E'
import sys,random,time,numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from multiprocessing import Pool
r=int(sys.argv[1]);T=float(sys.argv[2]);NP=int(sys.argv[3]);MAXV=int(sys.argv[4])
def forms(j,chi):
    f=[(0,1),(2,0),(-1,-1)]
    g={1:f,2:[(-q,p) for p,q in f],4:[(-p,-q) for p,q in f],3:[(q,-p) for p,q in f]}[j]
    return [(-p,q) for p,q in g] if chi<0 else g
PM=[(1,0),(-1,0),(0,1),(0,-1)]
FM={(c,j):forms(j,c) for c in(1,-1) for j in range(1,5)}
def sh(l,h,s): return (l[0],(l[1]+s*r*(h[0]+2*l[0]*h[1]))%5)
class Net:
    # nxt[d]: ccw next dart at the vertex; al; h; S[d]: label of left sector in frame of the start vertex
    def copy(s):
        n=Net();n.nx=dict(s.nx);n.al=dict(s.al);n.h=dict(s.h);n.S=dict(s.S);n.c=s.c;return n
    def verts(s):
        v={};k=0
        for d in s.nx:
            if d not in v:
                x=d
                while x not in v: v[x]=k;x=s.nx[x]
                k+=1
        return v,k
    def gauge(s,d):  # make h[d]=0 moving the end vertex
        h=s.h[d]
        if h==(0,0): return
        e=s.al[d]
        x=e;ds=[]
        while True:
            ds.append(x);x=s.nx[x]
            if x==e:break
        for x in ds: s.S[x]=sh(s.S[x],h,+1)
        # start vertex of x moves: new frame = old frame shifted by h
        for x in ds:
            y=s.al[x]
            s.h[x]=(s.h[x][0]+h[0],s.h[x][1]+h[1])
            s.h[y]=(s.h[y][0]-h[0],s.h[y][1]-h[1])
        assert s.h[d]==(0,0)
    def right(s,d): return sh(s.S[s.al[d]],s.h[d],+1)
    def check(s):
        for d in s.nx:
            # left label consistent along face: S[d] shifted to the end frame equals S of the clockwise-next dart at the end
            e=s.al[d]; p=e
            while s.nx[p]!=e:p=s.nx[p]
            assert sh(s.S[d],s.h[d],-1)==s.S[p]
    def flip(s,d):
        e=s.al[d]
        d1=s.nx[d];d2=s.nx[d1];e1=s.nx[e];e2=s.nx[e1]
        if e in(d1,d2): return False
        s.gauge(d)
        A,B,C,D=s.S[d1],s.S[d2],s.S[e1],s.S[e2]
        s.nx[d]=d2;s.nx[d2]=e1;s.nx[e1]=d
        s.nx[e]=e2;s.nx[e2]=d1;s.nx[d1]=e
        s.S[d]=A;s.S[d2]=B;s.S[e1]=C;s.S[e]=C;s.S[e2]=D;s.S[d1]=A
        return True
    def ins(s,d,lab):
        d0=d;d1=s.nx[d0];d2=s.nx[d1];t=[d0,d1,d2];c=s.c;s.c+=6
        a=[c,c+2,c+4];b=[c+1,c+3,c+5] # a[i]: from corner i to corner i+1 ; b[i] reverse
        for i in range(3):
            j=(i+2)%3
            # corner i ccw: outer dart t[i], then a[i] (towards i+1), then b[j] (towards i-1)
            s.nx[t[i]]=a[i];s.nx[a[i]]=b[j];s.nx[b[j]]=t[i]
            s.al[a[i]]=b[i];s.al[b[i]]=a[i];s.h[a[i]]=s.h[b[i]]=(0,0)
        for i in range(3):
            j=(i+2)%3
            s.S[a[i]]=lab; s.S[b[j]]=s.S[t[j]]
    def remove(s,d): # delete an edge with equal labels
        e=s.al[d];d1=s.nx[d];d2=s.nx[d1];e1=s.nx[e];e2=s.nx[e1]
        if e in(d1,d2): return False
        def join(p,q,rem):
            x,y=s.al[p],s.al[q]
            if x==q: return False # closed loop without vertex
            hx=(s.h[x][0]+s.h[q][0],s.h[x][1]+s.h[q][1])
            s.al[x]=y;s.al[y]=x;s.h[x]=hx;s.h[y]=(-hx[0],-hx[1])
            for z in rem:
                del s.nx[z],s.al[z],s.h[z],s.S[z]
            return True
        # order: after first join second may use updated pointers
        if not join(d1,d2,[d1,d2,d]): return False
        if not join(e1,e2,[e1,e2,e]): return False
        return True
    def solve(s):
        v,nV=s.verts();ed=[d for d in s.nx if d<s.al[d]];nE=len(ed);nv=2*nV+nE
        I=[];J=[];X=[];b=[];k=0
        for i,d in enumerate(ed):
            l,rr=s.S[d],s.right(d)
            if l==rr: continue
            fs=PM if l[0]!=rr[0] else FM[(l[0],(rr[1]-l[1])%5)]
            u,w=v[d],v[s.al[d]];h=s.h[d]
            for p,q in fs:
                I+=[k]*5;J+=[2*w,2*w+1,2*u,2*u+1,2*nV+i];X+=[p,q,-p,-q,-1];b.append(-(p*h[0]+q*h[1]));k+=1
        c=[0]*(2*nV)+[1]*nE
        bd=[(0,0)]*2+[(-9,9)]*(2*nV-2)+[(0,None)]*nE
        z=linprog(c,A_ub=csr_matrix((X,(I,J)),shape=(k,nv)),b_ub=b,bounds=bd,method='highs')
        if z.status!=0: return None
        P=z.x[:2*nV]
        vec={d:(P[2*v[s.al[d]]]+s.h[d][0]-P[2*v[d]],P[2*v[s.al[d]]+1]+s.h[d][1]-P[2*v[d]+1]) for d in ed}
        return z.fun,vec,{d:z.x[2*nV+i] for i,d in enumerate(ed)}
def honey(M):
    n=Net();n.nx={0:2,2:4,4:0,1:3,3:5,5:1};n.al={0:1,1:0,2:3,3:2,4:5,5:4}
    hs=[(0,0),(M[0],M[1]),(M[2],M[3])]
    n.h={};
    for i in range(3): n.h[2*i]=hs[i];n.h[2*i+1]=(-hs[i][0],-hs[i][1])
    n.c=6;n.S={}
    return n
def honeylab(n):
    n.S={0:(CH,0)};st=[0]
    while st:
        d=st.pop();e=n.al[d];p=n.nx[n.nx[e]];l=sh(n.S[d],n.h[d],-1)
        if p in n.S: assert n.S[p]==l
        else: n.S[p]=l;st.append(p)
    return len(n.S)==6
CH=1
def run(seed):
    rnd=random.Random(seed);t0=time.time();best=None
    while time.time()-t0<T:
        while True:
            M=[rnd.randint(-2,2) for _ in range(4)]
            if abs(M[0]*M[3]-M[1]*M[2])==1:
                n=honey(M)
                if honeylab(n): break
        z=n.solve();cur=z[0];temp=rnd.choice([0.0,.02,.05,.1]);t1=time.time()
        if best is None: best=(cur,n.copy(),z)
        while time.time()-t1<min(15,T/3):
            m=n.copy();ok=True
            for _ in range(rnd.choice([1,1,2,3])):
                v,nV=m.verts()
                if nV<MAXV and rnd.random()<.35:
                    m.ins(rnd.choice(list(m.nx)),(rnd.choice([1,-1]),rnd.randrange(5)))
                else:
                    sm=[d for d in z[2] if d in m.nx and z[2][d]<1e-7]
                    d=rnd.choice(sm) if sm and rnd.random()<.8 else rnd.choice(list(m.nx))
                    ok=m.flip(d)
                    if not ok:break
                # removal of trivial edges
                ch=True
                while ok and ch:
                    ch=False
                    for d in list(m.nx):
                        if d<m.al[d] and m.S[d]==m.right(d):
                            ok=m.remove(d);ch=True;break
                if not ok:break
            if not ok or len(m.nx)<6: continue
            zz=m.solve()
            if zz is None: continue
            if zz[0]<=cur+1e-9 or (temp>0 and rnd.random()<np.exp(-(zz[0]-cur)/temp)):
                n,z,cur=m,zz,zz[0]
                if cur<best[0]-1e-9: best=(cur,n.copy(),z)
    best[1].check()
    d=[(best[1].S[x],best[1].right(x),tuple(round(float(y),4) for y in best[2][1][x]),round(float(best[2][2][x]),4)) for x in best[2][1]]
    return best[0],d
if __name__=="__main__":
    with Pool(NP) as p: R=p.map(run,range(NP))
    R.sort(key=lambda x:x[0])
    print("r",r,[round(x[0],5) for x in R])
    for e in R[0][1]:
        if e[3]>0: print("  ",e)
E
PY=/PYTHON/bin/python3; (for r in 2 3 4; do timeout 100 $PY -I work/search.py $r 50 4 12 > work/s_$r.log 2>&1 & done; wait; tail -n 20 work/s_*.log)

description:
Local search over wall networks
````

### TOOL RESULT  2027-01-01T07:42:23

````
==> work/s_2.log <==
r 2 [1.66667, 1.66667, 2.0, 2.0]
   ((1, 1), (1, 0), (0.6667, -0.3333), 0.3333)
   ((1, 4), (1, 1), (0.8, 0.2667), 0.5333)
   ((1, 3), (1, 2), (-0.0667, 0.2), 0.1333)
   ((1, 2), (1, 0), (0.2667, 0.5333), 0.2667)
   ((1, 2), (1, 1), (-0.0667, 0.2), 0.1333)
   ((1, 2), (1, 4), (-0.2667, -0.5333), 0.2667)

==> work/s_3.log <==
r 3 [1.66667, 1.66667, 2.0, 2.0]
   ((1, 0), (1, 3), (0.3333, 0.6667), 0.3333)
   ((1, 3), (1, 2), (-0.2667, 0.8), 0.5333)
   ((1, 3), (1, 1), (-0.2, -0.0667), 0.1333)
   ((1, 4), (1, 0), (-0.5333, 0.2667), 0.2667)
   ((1, 1), (1, 0), (0.5333, -0.2667), 0.2667)
   ((1, 4), (1, 2), (-0.2, -0.0667), 0.1333)

==> work/s_4.log <==
r 4 [1.0, 1.0, 1.0, 1.0]
   ((1, 2), (1, 0), (1.0, 2.0), 1.0)
````

## ASSISTANT  2027-01-01T07:42:50

That minimum of 1.0 for residue 4 is an artifact. My starting networks included mirror-reversed ones with the wrong orientation, so I'm restricting to the correct orientation and rerunning.

### TOOL CALL Bash  2027-01-01T07:42:52

````
command:
cd /WORK; sed -i 's/if abs(M\[0\]\*M\[3\]-M\[1\]\*M\[2\])==1:/if M[0]*M[3]-M[1]*M[2]==1:/' work/search.py
PY=/PYTHON/bin/python3; (for r in 1 2 3 4; do timeout 100 $PY -I work/search.py $r 55 3 14 > work/s_$r.log 2>&1 & done; wait; tail -n 20 work/s_*.log)

description:
Rerun network search with the right orientation
````

### TOOL RESULT  2027-01-01T07:43:52

````
==> work/s_1.log <==
r 1 [1.0, 1.0, 1.0]
   ((1, 2), (1, 4), (-1.0, -2.0), 1.0)

==> work/s_2.log <==
r 2 [1.66667, 1.66667, 1.66667]
   ((1, 3), (1, 1), (0.2667, 0.5333), 0.2667)
   ((1, 4), (1, 2), (-0.8, -0.2667), 0.5333)
   ((1, 2), (1, 3), (-0.6667, 0.3333), 0.3333)
   ((1, 3), (1, 4), (0.0667, -0.2), 0.1333)
   ((1, 1), (1, 4), (0.2667, 0.5333), 0.2667)
   ((1, 2), (1, 1), (-0.0667, 0.2), 0.1333)

==> work/s_3.log <==
r 3 [2.0, 2.0, 2.0]
   ((1, 0), (1, 1), (-0.8, 0.4), 0.4)
   ((1, 4), (1, 0), (0.2, 0.4), 0.4)
   ((1, 1), (1, 4), (0.2, 1.4), 1.2)

==> work/s_4.log <==
r 4 [2.0, 2.0, 2.0]
   ((1, 0), (1, 3), (0.4, -0.2), 0.4)
   ((1, 3), (1, 1), (-0.6, -0.2), 0.4)
   ((1, 3), (1, 4), (-0.4, -0.8), 1.2)
````

## ASSISTANT  2027-01-01T07:44:07

The search still misses the 3/2 network that the L=14 and L=24 packings show. I'll trace the walls in the L=24 packing row by row to see what it does.

### TOOL CALL Bash  2027-01-01T07:44:10

````
command:
cd /WORK; cat > work/rows.py <<'E'
import sys
L=int(sys.argv[2]); g=[l.strip() for l in open(sys.argv[1]) if len(l.strip())==L and set(l.strip())<=set('.o#')]
for y in range(L):
    c=[x for x in range(L) if g[y][x]=='o']
    out=[]
    for i,x in enumerate(c):
        d=(c[(i+1)%len(c)]-x)%L
        if d!=5: out.append(f"{x}+{d}")
    col=[z for z in range(L) if g[z][y]=='o']
    oc=[f"{z}+{(col[(i+1)%len(col)]-z)%L}" for i,z in enumerate(col) if (col[(i+1)%len(col)]-z)%L!=5]
    print(y,"row:"," ".join(out),"  #",[x for x in range(L) if g[y][x]=='#'],"   | col:"," ".join(oc))
E
python3 -I work/rows.py runs/show_24_36.log 24

description:
List wall crossings per row and column
````

### TOOL RESULT  2027-01-01T07:44:10

````
0 row: 3+8 16+6   # [7, 19]    | col: 14+6 20+3
1 row: 6+3 14+6   # [17]    | col: 11+7 18+7
2 row: 4+8 12+6   # [8, 15]    | col: 13+3 16+6
3 row: 7+3 10+6   # [13]    | col: 10+9
4 row: 5+9   # [9, 12]    | col: 12+3 15+6
5 row: 8+3 11+6   # [15]    | col: 9+8 17+6
6 row: 6+7 13+7   # [10, 16]    | col: 11+3 19+6
7 row: 9+6 15+3   # [11]    | col: 8+8 21+6
8 row: 12+9   # [14, 17]    | col: 10+3 23+6
9 row: 10+6 16+3   # [13]    | col: 1+6 7+8
10 row: 8+6 14+8   # [11, 18]    | col: 3+6 9+3
11 row: 6+6 17+3   # [9]    | col: 5+9
12 row: 4+6 15+8   # [7, 19]    | col: 2+6 8+3
13 row: 2+6 18+3   # [5]    | col: 6+7 23+7
14 row: 0+6 16+8   # [3, 20]    | col: 1+3 4+6
15 row: 19+3 22+6   # [1]    | col: 22+9
16 row: 17+9   # [0, 21]    | col: 0+3 3+6
17 row: 20+3 23+6   # [3]    | col: 5+6 21+8
18 row: 1+7 18+7   # [4, 22]    | col: 7+6 23+3
19 row: 3+3 21+6   # [23]    | col: 9+6 20+8
20 row: 0+9   # [2, 5]    | col: 11+6 22+3
21 row: 4+3 22+6   # [1]    | col: 13+6 19+8
22 row: 2+8 20+6   # [6, 23]    | col: 15+6 21+3
23 row: 5+3 18+6   # [21]    | col: 17+9
````

### TOOL CALL Bash  2027-01-01T07:44:45

````
command:
cd /WORK; grep -n "argv\|argc" code/show.cpp | head; wc -l code/show.cpp code/top.cpp; (timeout 60 ./code/show 14 21 > runs/show_14_21.log; timeout 60 ./code/show 13 19 > runs/show_13_19.log); head -16 runs/show_14_21.log;  python3 -I work/rows.py runs/show_14_21.log 14; head -14 runs/show_13_19.log; python3 -I work/rows.py runs/show_13_19.log 13

description:
Trace walls for L=14 and L=13
````

### TOOL RESULT  2027-01-01T07:44:45

````
35 code/show.cpp
  32 code/top.cpp
  67 total
L=14 V=21
.#...o...#.o..
..o...#.o....o
#...o..#..o...
.o....o..#..o.
...o....o..#.#
o....o....o...
..o....o....o.
.#..o....o...#
o..#..o....o..
..o..#..o...#.
....o..#..o..o
.o.#..o.#..#..
..#.##...o..o.
o..o...o..#...
rowvac 2 1 2 1 2 0 0 2 1 2 1 3 3 1
0 row: 5+6 11+8   # [1, 9]    | col: 5+3 13+6
1 row: 2+6 13+3   # [6]    | col: 3+8 11+6
2 row: 4+6 10+8   # [0, 7]    | col: 6+3 9+6
3 row: 6+6 12+3   # [9]    | col: 4+9
4 row: 8+9   # [11, 13]    | col: 7+3 10+6
5 row: 10+4   # []    | col: 5+9
6 row: 12+4   # []    | col: 8+3 11+6
7 row: 9+9   # [1, 13]    | col: 6+7 13+7
8 row: 0+6 11+3   # [3]    | col: 1+3 9+6
9 row: 2+6 8+8   # [5, 12]    | col: 12+9
10 row: 4+6 10+3   # [7]    | col: 2+3 10+6
11 row: 6+9   # [3, 8, 11]    | col: 0+8 8+6
12 row: 9+3 12+11   # [2, 4, 5]    | col: 3+3 6+6
13 row: 0+3 3+4 7+7   # [10]    | col: 1+9
L=13 V=19
..#...o....o.
.o..o....o...
...#...o....o
..o..o....o..
o...#...o....
...o..o....o.
.o..#..#.o...
...#.o.#..#.o
#.o...#.o.#..
#...o.#..#.o.
.o.#...o.#..#
..#..o....o.#
o..o....o....
0 row: 11+8   # [2]    | col: 4+8
1 row: 1+3   # []    | col: 6+4 10+4
2 row: 12+8   # [3]    | col: 8+8
3 row: 2+3   # []    | col: 5+7 12+6
4 row: 0+8   # [4]    | col: 1+8
5 row: 3+3   # []    | col: 3+4 7+4
6 row: 1+8   # [4, 7]    | col: 5+8
7 row: 5+7 12+6   # [3, 7, 10]    | col: 2+8
8 row: 2+6 8+7   # [0, 6, 10]    | col: 4+4 8+4
9 row: 4+7 11+6   # [0, 6, 9]    | col: 6+8
10 row: 1+6 7+7   # [3, 9, 12]    | col: 3+8
11 row: 10+8   # [2, 12]    | col: 5+4 9+4
12 row: 0+3   # []    | col: 7+8
````

### TOOL CALL Bash  2027-01-01T07:45:43

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:10 KEY REDUCTION. No spike (W_p <= e^{eta L}W_{p+1}) => YES. A spike e^{cL} at the top => probably NO (counterexample, small mu). So all depends on
  the macroscopic minimal wall networks per residue r = L mod 5, and whether near-minimal ones are rigid or entropic (edge direction not on an extremal ray of tau).
- work/net.py (LP over all trivalent maps), work/search.py (flip search), work/dual.py (line-crossing dual bound 1, 28/19, 24/23, 36/29: not tight).
- Network minima found: r=1:1 (rigid line), r=2:5/3, r=3:5/3, r=4:2 (r=4 has an entropic edge in one minimizer!). L<=26 data do not see asymptotics.
E
cat > work/rayflag.py <<'E'
import sys,re
# flag edges whose direction is not extremal. input: net.py logs
from math import gcd
def forms(j,chi):
    f=[(0,1),(2,0),(-1,-1)]
    g={1:f,2:[(-q,p) for p,q in f],4:[(-p,-q) for p,q in f],3:[(q,-p) for p,q in f]}[j]
    return [(-p,q) for p,q in g] if chi<0 else g
PM=[(1,0),(-1,0),(0,1),(0,-1)]
seen={}
for l in open(sys.argv[1]):
    l=re.sub(r'np\.float64\(([-0-9.e]*)\)',r'\1',l)
    if not re.match(r'^\d\.\d+ \[\(',l): continue
    i=l.index('[');j=l.rindex(']')
    val=float(l[:i]);ed=eval(l[i:j+1])
    desc=[];nr=0
    for t,(a,b),c in ed:
        if c<1e-6: continue
        fs=PM if t=='pm' else forms(int(t[1]),1 if t[0]=='+' else -1)
        tight=sum(abs(p*a+q*b-c)<2e-3 for p,q in fs)
        if tight<2: nr+=1
        desc.append((t,a,b,c,'RAY' if tight>1 else 'ENT'))
    key=(val,nr,tuple(sorted((d[0],d[3],d[4]) for d in desc)))
    seen.setdefault(key,[0,desc]);seen[key][0]+=1
for k in sorted(seen)[:int(sys.argv[2])]: print(k[0],"nonray",k[1],"x",seen[k][0],seen[k][1])
E
PY=/PYTHON/bin/python3; export OMP_NUM_THREADS=1
(for r in 2 3 4; do timeout 110 $PY -I work/net.py 2 $r 3 60 > work/n2_$r.log 2>&1 & done; wait)
for r in 2 3 4; do echo "== r=$r"; grep values work/n2_$r.log; python3 -I work/rayflag.py work/n2_$r.log 5; echo "-- nV=4"; python3 -I work/rayflag.py work/n4_$r.log 7; done | cut -c1-420
for r in 2 3 4; do nohup timeout 900 $PY -I work/net.py 4 $r 2 400 > work/n4b_$r.log 2>&1 & done

description:
Classify minimizers as rigid or entropic
````

### TOOL RESULT  2027-01-01T07:45:44

````
== r=2
values [(2.0, 76), (3.0, 12), (4.0, 16), (6.0, 4), (7.0, 8)]
2.0 nonray 0 x 20 [('+1', 1.0, 2.0, 2.0, 'RAY')]
2.0 nonray 0 x 5 [('+2', 3.0, 1.0, 2.0, 'RAY')]
2.0 nonray 0 x 13 [('+3', 2.0, -1.0, 2.0, 'RAY')]
2.0 nonray 0 x 10 [('+4', -1.0, 3.0, 2.0, 'RAY')]
2.0 nonray 1 x 3 [('+1', 0.2, -0.6, 0.4, 'RAY'), ('+2', -0.8, 0.4, 0.8, 'RAY'), ('+2', -0.8, -0.6, 0.8, 'ENT')]
-- nV=4
1.666667 nonray 0 x 1 [('+3', 0.2667, 0.5333, 0.2667, 'RAY'), ('+1', -0.6667, 0.3333, 0.3333, 'RAY'), ('+1', 0.0667, -0.2, 0.1333, 'RAY'), ('+1', 0.0667, -0.2, 0.1333, 'RAY'), ('+2', 0.8, 0.2667, 0.5333, 'RAY'), ('+2', -0.2667, -0.5333, 0.2667, 'RAY')]
1.666667 nonray 0 x 1 [('+4', -0.0667, 0.2, 0.1333, 'RAY'), ('+3', -0.8, -0.2667, 0.5333, 'RAY'), ('+3', 0.2667, 0.5333, 0.2667, 'RAY'), ('+3', 0.2667, 0.5333, 0.2667, 'RAY'), ('+1', -0.6667, 0.3333, 0.3333, 'RAY'), ('+1', 0.0667, -0.2, 0.1333, 'RAY')]
1.666667 nonray 0 x 1 [('+1', 0.0667, -0.2, 0.1333, 'RAY'), ('+2', 0.8, 0.2667, 0.5333, 'RAY'), ('+2', -0.2667, -0.5333, 0.2667, 'RAY'), ('+2', -0.2667, -0.5333, 0.2667, 'RAY'), ('+4', 0.6667, -0.3333, 0.3333, 'RAY'), ('+4', -0.0667, 0.2, 0.1333, 'RAY')]
1.666667 nonray 0 x 1 [('+3', -0.2, -0.0667, 0.1333, 'RAY'), ('+1', 0.2667, -0.8, 0.5333, 'RAY'), ('+1', -0.5333, 0.2667, 0.2667, 'RAY'), ('+1', -0.5333, 0.2667, 0.2667, 'RAY'), ('+2', -0.3333, -0.6667, 0.3333, 'RAY'), ('+2', 0.2, 0.0667, 0.1333, 'RAY')]
1.666667 nonray 0 x 1 [('+4', 0.5333, -0.2667, 0.2667, 'RAY'), ('+3', 0.3333, 0.6667, 0.3333, 'RAY'), ('+3', -0.2, -0.0667, 0.1333, 'RAY'), ('+3', -0.2, -0.0667, 0.1333, 'RAY'), ('+1', 0.2667, -0.8, 0.5333, 'RAY'), ('+1', -0.5333, 0.2667, 0.2667, 'RAY')]
1.666667 nonray 0 x 1 [('+1', -0.5333, 0.2667, 0.2667, 'RAY'), ('+2', -0.3333, -0.6667, 0.3333, 'RAY'), ('+2', 0.2, 0.0667, 0.1333, 'RAY'), ('+2', 0.2, 0.0667, 0.1333, 'RAY'), ('+4', -0.2667, 0.8, 0.5333, 'RAY'), ('+4', 0.5333, -0.2667, 0.2667, 'RAY')]
1.666667 nonray 0 x 1 [('+2', 0.2, 0.0667, 0.1333, 'RAY'), ('+4', -0.2667, 0.8, 0.5333, 'RAY'), ('+4', 0.5333, -0.2667, 0.2667, 'RAY'), ('+4', 0.5333, -0.2667, 0.2667, 'RAY'), ('+3', 0.3333, 0.6667, 0.3333, 'RAY'), ('+3', -0.2, -0.0667, 0.1333, 'RAY')]
== r=3
values [(2.0, 12), (3.0, 76), (4.0, 12), (5.0, 4), (7.0, 8), (8.0, 4)]
2.0 nonray 1 x 1 [('+1', 0.6, 0.2, 1.2, 'ENT'), ('+3', 0.6, 1.2, 0.6, 'RAY'), ('+1', -0.4, 0.2, 0.2, 'RAY')]
2.0 nonray 1 x 1 [('+2', 0.6, -0.8, 1.4, 'ENT'), ('+2', 0.6, 0.2, 0.4, 'RAY'), ('+1', -0.4, 0.2, 0.2, 'RAY')]
2.0 nonray 1 x 2 [('+3', 0.2, 1.4, 1.2, 'ENT'), ('+1', -0.8, 0.4, 0.4, 'RAY'), ('+1', 0.2, 0.4, 0.4, 'RAY')]
2.0 nonray 1 x 2 [('+2', -0.2, 0.6, 1.2, 'ENT'), ('+1', -1.2, 0.6, 0.6, 'RAY'), ('+2', -0.2, -0.4, 0.2, 'RAY')]
2.0 nonray 1 x 2 [('+4', 0.8, 0.6, 1.4, 'ENT'), ('+4', -0.2, 0.6, 0.4, 'RAY'), ('+2', -0.2, -0.4, 0.2, 'RAY')]
-- nV=4
1.666667 nonray 0 x 1 [('+3', -0.8, -0.2667, 0.5333, 'RAY'), ('+1', 0.0667, -0.2, 0.1333, 'RAY'), ('+1', -0.1333, 0.0667, 0.0667, 'RAY'), ('+1', -0.1333, 0.0667, 0.0667, 'RAY'), ('+2', -0.3333, -0.6667, 0.3333, 'RAY'), ('+2', 0.8, 0.2667, 0.5333, 'RAY')]
1.666667 nonray 0 x 1 [('+4', 0.1333, -0.0667, 0.0667, 'RAY'), ('+3', 0.3333, 0.6667, 0.3333, 'RAY'), ('+3', -0.8, -0.2667, 0.5333, 'RAY'), ('+3', -0.8, -0.2667, 0.5333, 'RAY'), ('+1', 0.0667, -0.2, 0.1333, 'RAY'), ('+1', -0.1333, 0.0667, 0.0667, 'RAY')]
1.666667 nonray 0 x 1 [('+1', -0.1333, 0.0667, 0.0667, 'RAY'), ('+2', -0.3333, -0.6667, 0.3333, 'RAY'), ('+2', 0.8, 0.2667, 0.5333, 'RAY'), ('+2', 0.8, 0.2667, 0.5333, 'RAY'), ('+4', -0.0667, 0.2, 0.1333, 'RAY'), ('+4', 0.1333, -0.0667, 0.0667, 'RAY')]
1.666667 nonray 0 x 1 [('+3', 0.0667, 0.1333, 0.0667, 'RAY'), ('+1', -0.6667, 0.3333, 0.3333, 'RAY'), ('+1', 0.2667, -0.8, 0.5333, 'RAY'), ('+1', 0.2667, -0.8, 0.5333, 'RAY'), ('+2', 0.2, 0.0667, 0.1333, 'RAY'), ('+2', -0.0667, -0.1333, 0.0667, 'RAY')]
1.666667 nonray 0 x 1 [('+4', -0.2667, 0.8, 0.5333, 'RAY'), ('+3', -0.2, -0.0667, 0.1333, 'RAY'), ('+3', 0.0667, 0.1333, 0.0667, 'RAY'), ('+3', 0.0667, 0.1333, 0.0667, 'RAY'), ('+1', -0
[... 2353 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:46:31

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:25 r=4: cost-2 minimizers form a continuous family, some with ENT edge (jump1 between rays A=(-2,1) cost1 and C=(1,-3) cost2, etc). L=24: V=36 rigid (576 configs), V=41 log count/site 13.
  Scenario for NO: V = 2L - (junction gains); max number of junctions = rigid; 5 more vacancies = entropic => spike e^{cL}. TEST with L=29,34,...
E
sed -n 1,32p code/top.cpp; for f in runs/top_*; do echo "$f: $(tail -n 1 $f | cut -c1-150)"; done; for r in 2 3 4; do head -3 work/n4b_$r.log | cut -c1-200; done

description:
Read the count code and its logs
````

### TOOL RESULT  2027-01-01T07:46:31

````
// exact number of plus packings on LxL torus with exactly V vacancies (V=L^2-5p), via cycle lemma + vacancy budget
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U; typedef double D;
int L;U F;inline U rot(U a,int k){return ((a<<k)|(a>>(L-k)))&F;}
template<class G>void sub(U f,U c,int bud,G&&g){ // choose c subset of free cells f, spacing>=3, at most bud left uncovered
 if(!f){g(c,bud);return;}
 int x=__builtin_ctzll(f);U b=1ULL<<x;
 U bad=rot(b,1)|rot(b,2)|rot(b,L-1)|rot(b,L-2);
 if(!(c&bad))sub(f&~b,c|b,bud,g);
 if(bud>0)sub(f&~b,c,bud-1,g);}
struct K{U a,b;int v,r;bool operator<(const K&o)const{return tie(a,b,v,r)<tie(o.a,o.b,o.v,o.r);}bool operator==(const K&o)const{return a==o.a&&b==o.b&&v==o.v&&r==o.r;}};
struct H{size_t operator()(const K&k)const{U h=k.a*0x9E3779B97F4A7C15ULL^(k.b+0x7F4A7C15)*0xC2B2AE3D27D4EB4FULL^(U)(k.v*64+k.r)*0x165667B19E3779F9ULL;return h^(h>>29);}};
int main(int c,char**v){L=atoi(v[1]);int V=atoi(v[2]);double tl=c>3?atof(v[3]):60;F=(1ULL<<L)-1;
 vector<U> R;for(U a=0;a<=F;a++)if(!(a&rot(a,1))&&!(a&rot(a,2)))R.push_back(a);
 // inits: b any row; row b must have <= V/L vacancies using a and c. a,c subset of free cells of b
 int b0=V/L;vector<pair<U,U>> I;vector<D> mult;
 for(U b:R){bool ok=true;int st=0;for(int k=0;k<L;k++){U q=rot(b,k);if(q<b){ok=false;break;}if(q==b)st++;}if(!ok)continue;
  U f=F&~(b|rot(b,1)|rot(b,L-1));set<U> A;
  // any a such that remaining can be completed by c with <=b0 vacancies: enumerate c first with budget large is costly, so split f into a,c,vac
  function<void(U,U,U,int)> go=[&](U f,U a,U c,int bud){if(!f){A.insert(a);return;}int x=__builtin_ctzll(f);U B=1ULL<<x,bad=rot(B,1)|rot(B,2)|rot(B,L-1)|rot(B,L-2);
   if(!(a&bad))go(f&~B,a|B,c,bud);if(!(c&bad))go(f&~B,a,c|B,bud);if(bud)go(f&~B,a,c,bud-1);};
  go(f,0,0,b0);for(U a:A){I.push_back({a,b});mult.push_back((D)L/st);}}
 double t0=omp_get_wtime();D tot=0;size_t mx=0;bool to=false;
 #pragma omp parallel for schedule(dynamic,1) reduction(+:tot)
 for(size_t q=0;q<I.size();q++){if(to)continue;unordered_map<K,D,H> A,B;A[{I[q].first,I[q].second,0,0}]=1;
  for(int t=1;t<=L;t++){B.clear();if(omp_get_wtime()-t0>tl){to=true;break;}
   for(auto&kv:A){K k=kv.first;U f=F&~(k.a|k.b|rot(k.b,1)|rot(k.b,L-1));int cap=(t*V)/L-k.v;if(cap<0)continue;
    sub(f,0,cap,[&](U c,int left){int nv=k.v+cap-left;int r=k.r+(nv*L==t*V);if(t==L&&(nv!=V||k.b!=I[q].first||c!=I[q].second))return;B[{k.b,c,nv,r}]+=kv.second;});}
   swap(A,B);if(A.size()>mx)mx=A.size();}
  if(!to)for(auto&kv:A)tot+=mult[q]*kv.second*L/kv.first.r;}
 printf("L=%d V=%d p=%d inits=%zu maxstates=%zu %s Z=%.10g Z/L^2=%.8g t=%.1fs\n",L,V,(L*L-V)/5,I.size(),mx,to?"TIMEOUT(partial)":"exact",tot,tot/L/L,omp_get_wtime()-t0);}
runs/top_19_26.log: L=19 V=26 p=67 inits=413 maxstates=25899 exact Z=0 Z/L^2=0 t=0.0s
runs/top_19_31.log: L=19 V=31 p=66 inits=413 maxstates=116642 exact Z=1586956 Z/L^2=4396 t=0.8s
runs/top_19_36.log: L=19 V=36 p=65 inits=413 maxstates=223435 exact Z=5142069560 Z/L^2=14243960 t=9.4s
runs/top_20_25.log: L=20 V=25 p=75 inits=653 maxstates=267764 exact Z=1010929760 Z/L^2=2527324.4 t=6.8s
runs/top_20_30.log: L=20 V=30 p=74 inits=653 maxstates=508636 exact Z=2.61921492e+10 Z/L^2=65480373 t=34.5s
runs/top_21_21.log: L=21 V=21 p=84 inits=866 maxstates=40 exact Z=84 Z/L^2=0.19047619 t=0.0s
runs/top_21_26.log: L=21 V=26 p=83 inits=866 maxstates=2150 exact Z=42336 Z/L^2=96 t=0.0s
runs/top_22_34.log: L=22 V=34 p=90 inits=1299 maxstates=40829 exact Z=1936 Z/L^2=4 t=0.2s
runs/top_22_39.log: L=22 V=39 p=89 inits=1299 maxstates=427915 exact Z=28484368 Z/L^2=58852 t=5.8s
runs/top_23_29.log: L=23 V=29 p=100 inits=1901 maxstates=206295 exact Z=0 Z/L^2=0 t=1.1s
runs/top_23_34.log: L=23 V=34 p=99 inits=1901 maxstates=992562 exact Z=0 Z/L^2=0 t=15.0s
runs/top_23_39.log: L=23 V=39 p=98 inits=1901 maxstates=2183655 TIMEOUT(partial) Z=196259 Z/L^2=371 t=83.5s
runs/top_24_31.log: L=24 V=31 p=109 inits=2858 maxstates=156607 exact Z=0 Z/L^2=0 t=
[... 1266 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:46:42

````
command:
cd /WORK; free -g | sed -n 2p; cat > work/runtop.sh <<'E'
#!/bin/sh
export OMP_NUM_THREADS=12
./code/top 29 41 900 > runs/top_29_41.log
./code/top 27 44 400 > runs/top_27_44.log
./code/top 29 46 1500 > runs/top_29_46.log
./code/top 28 39 600 > runs/top_28_39.log
E
chmod +x work/runtop.sh; nohup ./work/runtop.sh > /dev/null 2>&1 & echo $! > /WORK/work/runtop.pid
cd /WORK
for r in 4; do python3 -I work/rayflag.py work/n4b_$r.log 60 | awk '{print $1,$2,$3,$4,$5}' | sort | uniq -c; done
python3 -I work/rayflag.py work/n4b_4.log 60 | grep "nonray 0" | cut -c1-330 | sed -n '8,30p'

description:
Start larger exact counts and list rigid minimizers
````

### TOOL RESULT  2027-01-01T07:46:42

````
Mem:            1007           8         696           0         302         992
     14 2.0 nonray 0 x 1
      1 2.0 nonray 0 x 12
      2 2.0 nonray 0 x 13
      9 2.0 nonray 0 x 2
      1 2.0 nonray 0 x 3
      4 2.0 nonray 0 x 4
      1 2.0 nonray 0 x 5
      4 2.0 nonray 0 x 6
      1 2.0 nonray 0 x 7
     14 2.0 nonray 1 x 1
      3 2.0 nonray 1 x 2
      2 2.0 nonray 1 x 3
      2 2.0 nonray 1 x 5
      1 2.0 nonray 1 x 6
      1 2.0 nonray 1 x 9
2.0 nonray 0 x 2 [('+3', 0.4, 0.8, 0.4, 'RAY'), ('+1', 0.2, 0.4, 0.4, 'RAY'), ('+3', -1.2, -0.4, 0.8, 'RAY'), ('+1', 0.2, -0.6, 0.4, 'RAY')]
2.0 nonray 0 x 1 [('+1', 0.2, 0.4, 0.4, 'RAY'), ('+1', -0.8, 0.4, 0.4, 'RAY'), ('+4', -0.2, 0.6, 0.4, 'RAY'), ('+3', 0.8, -0.4, 0.8, 'RAY')]
2.0 nonray 0 x 7 [('+3', -0.6, -0.2, 0.4, 'RAY'), ('+1', 0.4, -1.2, 0.8, 'RAY'), ('+1', 0.2, 0.4, 0.4, 'RAY'), ('+4', -0.2, 0.6, 0.4, 'RAY')]
2.0 nonray 0 x 6 [('+1', 0.2, -0.6, 0.4, 'RAY'), ('+2', 1.2, 0.4, 0.8, 'RAY'), ('+2', 0.6, 0.2, 0.4, 'RAY'), ('+3', 0.4, -0.2, 0.4, 'RAY')]
2.0 nonray 0 x 1 [('+1', 0.2, 0.4, 0.4, 'RAY'), ('+3', -1.2, -0.4, 0.8, 'RAY'), ('+2', -0.4, -0.8, 0.4, 'RAY'), ('+4', -0.2, 0.6, 0.4, 'RAY')]
2.0 nonray 0 x 5 [('+2', 0.6, 0.2, 0.4, 'RAY'), ('+4', -0.4, 1.2, 0.8, 'RAY'), ('+4', -0.2, 0.6, 0.4, 'RAY'), ('+1', 0.2, 0.4, 0.4, 'RAY')]
2.0 nonray 0 x 6 [('+4', -0.2, 0.6, 0.4, 'RAY'), ('+2', 1.2, 0.4, 0.8, 'RAY'), ('+1', 0.2, 0.4, 0.4, 'RAY'), ('+3', 0.4, 0.8, 0.4, 'RAY')]
2.0 nonray 0 x 4 [('+2', -0.8, 0.4, 0.8, 'RAY'), ('+1', 0.2, -0.6, 0.4, 'RAY'), ('+4', -0.2, -0.4, 0.4, 'RAY'), ('+4', 0.8, -0.4, 0.4, 'RAY')]
2.0 nonray 0 x 3 [('+3', -0.6, -0.2, 0.4, 'RAY'), ('+1', 0.2, 0.4, 0.4, 'RAY'), ('+4', -0.4, 1.2, 0.8, 'RAY'), ('+4', -0.2, 0.6, 0.4, 'RAY')]
2.0 nonray 0 x 13 [('+2', 0.3, 0.1, 0.2, 'RAY'), ('+1', 0.3, -0.9, 0.6, 'RAY'), ('+2', 1.5, 0.5, 1.0, 'RAY'), ('+3', 0.2, 0.4, 0.2, 'RAY')]
2.0 nonray 0 x 1 [('+1', 0.35, -1.05, 0.7, 'RAY'), ('pm', 0.25, 0.25, 0.25, 'RAY'), ('pm', 0.25, 0.25, 0.25, 'RAY'), ('+4', -0.1, 0.3, 0.2, 'RAY'), ('+2', 0.9, 0.3, 0.6, 'RAY')]
2.0 nonray 0 x 2 [('+1', 0.4, 0.8, 0.8, 'RAY'), ('+3', -0.6, -0.2, 0.4, 'RAY'), ('+2', -0.4, 0.2, 0.4, 'RAY'), ('+2', -0.4, -0.8, 0.4, 'RAY')]
2.0 nonray 0 x 1 [('+3', -0.6, -0.2, 0.4, 'RAY'), ('+1', 0.4, 0.8, 0.8, 'RAY'), ('+2', -0.4, 0.2, 0.4, 'RAY'), ('+3', 0.4, 0.8, 0.4, 'RAY')]
2.0 nonray 0 x 6 [('+3', -0.6, -0.2, 0.4, 'RAY'), ('+3', 0.4, -0.2, 0.4, 'RAY'), ('+1', 0.4, 0.8, 0.8, 'RAY'), ('+3', 0.4, 0.8, 0.4, 'RAY')]
2.0 nonray 0 x 2 [('+2', 0.9, 0.3, 0.6, 'RAY'), ('+4', 0.4, -0.2, 0.2, 'RAY'), ('+4', -0.1, 0.3, 0.2, 'RAY'), ('+1', 0.5, -1.5, 1.0, 'RAY')]
2.0 nonray 0 x 2 [('+4', -0.1, 0.3, 0.2, 'RAY'), ('+3', -0.9, -0.3, 0.6, 'RAY'), ('+1', 0.5, -1.5, 1.0, 'RAY'), ('+4', 0.4, -0.2, 0.2, 'RAY')]
2.0 nonray 0 x 1 [('+4', -0.3, 0.9, 0.6, 'RAY'), ('+3', -1.5, -0.5, 1.0, 'RAY'), ('+2', -0.2, -0.4, 0.2, 'RAY'), ('+2', 0.3, 0.1, 0.2, 'RAY')]
2.0 nonray 0 x 1 [('+4', -0.3, 0.9, 0.6, 'RAY'), ('+2', -0.4, 0.2, 0.4, 'RAY'), ('+2', 0.9, 0.3, 0.6, 'RAY'), ('+2', 0.3, 0.1, 0.2, 'RAY'), ('+4', 0.4, -0.2, 0.2, 'RAY')]
2.0 nonray 0 x 4 [('+2', 0.3, 0.1, 0.2, 'RAY'), ('+2', 1.5, 0.5, 1.0, 'RAY'), ('+4', -0.3, 0.9, 0.6, 'RAY'), ('+3', 0.2, 0.4, 0.2, 'RAY')]
2.0 nonray 0 x 1 [('+4', -0.3, 0.9, 0.6, 'RAY'), ('+2', -0.2, -0.4, 0.2, 'RAY'), ('+3', -1.5, -0.5, 1.0, 'RAY'), ('+3', -0.3, -0.1, 0.2, 'RAY')]
2.0 nonray 0 x 2 [('+2', -0.4, 0.2, 0.4, 'RAY'), ('+2', -0.4, -0.8, 0.4, 'RAY'), ('+4', -0.4, -0.8, 0.8, 'RAY'), ('+2', 0.6, 0.2, 0.4, 'RAY')]
2.0 nonray 0 x 1 [('+2', 1.2, 0.4, 0.8, 'RAY'), ('+2', -0.4, 0.2, 0.4, 'RAY'), ('+3', -0.6, -0.2, 0.4, 'RAY'), ('+4', -0.2, 0.6, 0.4, 'RAY')]
2.0 nonray 0 x 2 [('+4', -0.4, -0.8, 0.8, 'RAY'), ('+2', 0.6, 0.2, 0.4, 'RAY'), ('+3', 0.4, -0.2, 0.4, 'RAY'), ('+3', 0.4, 0.8, 0.4, 'RAY')]
````

### TOOL CALL Bash  2027-01-01T07:47:35

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:35 Counterexample mechanism (if spike W_{p*}>=e^{cL}W_{p*+1}): feature projector Pi_0(x) for a straight rigid wall piece; scale by scale
  T_l=|Pi phi><phi|/||phi||^2 on sectors (boundary, tile number k) with ||Pi phi||<=e^{-mu' l}||phi||; B_x=Pi_0-sum T_l; H=sum B_x^dag B_x.
  H Psi_p=0 for p<=p*, H Psi_top=(count)Psi_top. Needs: top configs rigid, feature exponentially rare at all lower levels.
E
date -u; cat runs/top_29_41.log runs/top_27_44.log; ps -o etime,rss,args -C top | head -4

description:
Check the larger counts
````

### TOOL RESULT  2027-01-01T07:47:35

````
Fri Jan  1 07:47:35 UTC 2027
cat: runs/top_27_44.log: No such file or directory
    ELAPSED   RSS COMMAND
      00:53 9132084 ./code/top 29 41 900
````

### TOOL CALL Bash  2027-01-01T07:49:05

````
command:
cd /WORK; cat >> notes.md <<'E'
- 09:00 STRUCTURE (++ sector). jump-1 forms b,2a,-a-b are det(t,w) for t=(1,0),(0,-2),(-1,1): all t in Z^2 with 1<=|t|_1<=2, t_x+2t_y = jump mod 5.
  tau_j(w)=max_{t in T, t=j} det(t,w). If shifts t are consistent round every junction: V = L*tr(M) - det(M) EXACTLY, M=-(delta1,delta2) integer 2x2,
  columns: M11+2M21=r, M12+2M22=2r mod 5; M in cone K generated by t x n, n=(w_y,-w_x), at extremal rays (M1..M4, N1..N4 below, trace 1).
  So levels of V <-> matrices M with tr M = v; det M maximal = V_min. Rigid vs entropic depends on the position of M in the polytope K cut by tr=v.
E
cat > work/cone.py <<'E'
import itertools,numpy as np
from scipy.optimize import linprog
G={'M1':(1,2,0,0),'M2':(-1,-2,1,2),'M3':(0,0,-2,1),'M4':(2,-1,2,-1),'N1':(0,0,3,1),'N2':(1.5,.5,-1.5,-.5),'N3':(1,-3,0,0),'N4':(-.5,1.5,-.5,1.5)}
g=np.array(list(G.values())).T; names=list(G)
for r in (1,2,3,4):
  for v in (1,2,3):
    out=[]
    for x in range(-8,9):
      for b in range(-12,13):
        for c in range(-12,13):
          d=v-x
          if (x+2*c-r)%5 or (b+2*d-2*r)%5: continue
          m=np.array([x,b,c,d],float)
          s=linprog([0]*8,A_eq=g,b_eq=m,bounds=[(0,None)]*8,method='highs')
          if s.status!=0: continue
          # which generators can be used
          use=[]
          for i in range(8):
            o=[0]*8;o[i]=-1
            z=linprog(o,A_eq=g,b_eq=m,bounds=[(0,None)]*8,method='highs')
            if -z.fun>1e-9: use.append(f"{names[i]}<={-z.fun:.2f}")
          out.append((x*d-b*c,(x,b,c,d),use))
    out.sort(key=lambda z:-z[0])
    print("r",r,"trace",v,"count",len(out))
    for o in out[:12 if v<3 else 3]: print("   det",o[0],"M",o[1]," ".join(o[2]))
E
/PYTHON/bin/python3 -I work/cone.py; date -u; cat runs/top_29_41.log; ps -o etime,rss,args -C top | tail -1

description:
List admissible period matrices per residue
````

### TOOL RESULT  2027-01-01T07:49:10

````
r 1 trace 1 count 6
   det 0 M (-1, -2, 1, 2) M2<=1.00
   det 0 M (0, 0, -2, 1) M3<=1.00
   det 0 M (0, 0, 3, 1) N1<=1.00
   det 0 M (1, -3, 0, 0) N3<=1.00
   det 0 M (1, 2, 0, 0) M1<=1.00
   det 0 M (2, -1, 2, -1) M4<=1.00
r 1 trace 2 count 11
   det 6 M (0, -2, 3, 2) M1<=0.20 M2<=1.00 M3<=0.20 M4<=0.50 N1<=1.00 N2<=0.20 N3<=0.50 N4<=0.20
   det 6 M (2, -3, 2, 0) M1<=0.20 M2<=0.50 M3<=0.20 M4<=1.00 N1<=0.50 N2<=0.20 N3<=1.00 N4<=0.20
   det 1 M (-1, -4, 1, 3) M2<=1.40 M3<=0.20 N3<=0.40
   det 1 M (1, -5, 0, 1) M2<=0.40 M3<=0.20 N3<=1.40
   det 1 M (1, 0, 0, 1) M1<=1.00 M2<=0.70 M3<=1.00 M4<=0.70 N1<=0.70 N2<=1.00 N3<=0.70 N4<=1.00
   det 1 M (1, 0, 5, 1) M1<=0.20 M4<=0.40 N1<=1.40
   det 1 M (3, -1, 4, -1) M1<=0.20 M4<=1.40 N1<=0.40
   det -4 M (-1, 1, 1, 3) M2<=0.40 N1<=0.40 N4<=1.20
   det -4 M (0, -2, -2, 2) M2<=0.40 M3<=1.20 N3<=0.40
   det -4 M (2, 2, 2, 0) M1<=1.20 M4<=0.40 N1<=0.40
   det -4 M (3, -1, -1, -1) M4<=0.40 N2<=1.20 N3<=0.40
r 1 trace 3 count 24
   det 12 M (0, -4, 3, 3) M1<=0.40 M2<=1.90 M3<=0.40 M4<=0.90 N1<=1.00 N2<=0.40 N3<=1.00 N4<=0.40
   det 12 M (1, -2, 5, 2) M1<=0.40 M2<=1.00 M3<=0.40 M4<=1.00 N1<=1.90 N2<=0.40 N3<=0.90 N4<=0.40
   det 12 M (2, -5, 2, 1) M1<=0.40 M2<=1.00 M3<=0.40 M4<=1.00 N1<=0.90 N2<=0.40 N3<=1.90 N4<=0.40
r 2 trace 1 count 0
r 2 trace 2 count 20
   det 10 M (1, -3, 3, 1) M2<=1.00 M4<=1.00 N1<=1.00 N3<=1.00
   det 5 M (-1, -2, 4, 3) M2<=1.00 N1<=1.00
   det 5 M (0, -5, 1, 2) M2<=1.00 N3<=1.00
   det 5 M (1, 2, -2, 1) M1<=1.00 M3<=1.00 N2<=1.00 N4<=1.00
   det 5 M (2, -1, 5, 0) M4<=1.00 N1<=1.00
   det 5 M (3, -4, 2, -1) M4<=1.00 N3<=1.00
   det 0 M (-2, -4, 2, 4) M2<=2.00
   det 0 M (-1, 3, -1, 3) N4<=2.00
   det 0 M (0, 0, -4, 2) M3<=2.00
   det 0 M (0, 0, 1, 2) M1<=1.00 M2<=1.00 M3<=1.00 M4<=0.50 N1<=1.00 N2<=0.50 N3<=0.50 N4<=1.00
   det 0 M (0, 0, 6, 2) N1<=2.00
   det 0 M (2, -6, 0, 0) N3<=2.00
r 2 trace 3 count 32
   det 17 M (1, -5, 3, 2) M1<=0.20 M2<=1.50 M3<=0.20 M4<=1.00 N1<=1.00 N2<=0.20 N3<=1.50 N4<=0.20
   det 17 M (2, -3, 5, 1) M1<=0.20 M2<=1.00 M3<=0.20 M4<=1.50 N1<=1.50 N2<=0.20 N3<=1.00 N4<=0.20
   det 12 M (-1, -4, 4, 4) M1<=0.20 M2<=2.00 M3<=0.20 M4<=0.50 N1<=1.00 N2<=0.20 N3<=0.50 N4<=0.20
r 3 trace 1 count 2
   det -1 M (0, -1, -1, 1) M2<=0.20 M3<=0.60 N3<=0.20
   det -1 M (1, 1, 1, 0) M1<=0.60 M4<=0.20 N1<=0.20
r 3 trace 2 count 7
   det 2 M (0, 2, -1, 2) M1<=0.60 M2<=0.20 M3<=0.60 M4<=0.20 N1<=0.20 N2<=0.50 N3<=0.20 N4<=1.50
   det 2 M (1, -1, 1, 1) M1<=0.80 M2<=0.80 M3<=0.80 M4<=0.80 N1<=0.80 N2<=0.80 N3<=0.80 N4<=0.80
   det 2 M (2, 1, -2, 0) M1<=0.60 M2<=0.20 M3<=0.60 M4<=0.20 N1<=0.20 N2<=1.50 N3<=0.20 N4<=0.50
   det -3 M (-1, 0, 2, 3) M2<=0.60 N1<=0.60 N4<=0.80
   det -3 M (0, -3, -1, 2) M2<=0.60 M3<=0.80 N3<=0.60
   det -3 M (2, 1, 3, 0) M1<=0.80 M4<=0.60 N1<=0.60
   det -3 M (3, -2, 0, -1) M4<=0.60 N2<=0.80 N3<=0.60
r 3 trace 3 count 48
   det 20 M (0, -5, 4, 3) M2<=2.00 M4<=1.00 N1<=1.00 N3<=1.00
   det 20 M (1, -3, 6, 2) M2<=1.00 M4<=1.00 N1<=2.00 N3<=1.00
   det 20 M (2, -6, 3, 1) M2<=1.00 M4<=1.00 N1<=1.00 N3<=2.00
r 4 trace 1 count 0
r 4 trace 2 count 11
   det 2 M (0, -1, 2, 2) M1<=0.60 M2<=1.00 M3<=0.60 M4<=0.50 N1<=1.00 N2<=0.50 N3<=0.50 N4<=0.60
   det 2 M (1, 1, -1, 1) M1<=1.00 M2<=0.40 M3<=1.00 M4<=0.40 N1<=0.40 N2<=1.00 N3<=0.40 N4<=1.00
   det 2 M (2, -2, 1, 0) M1<=0.60 M2<=0.50 M3<=0.60 M4<=1.00 N1<=0.50 N2<=0.60 N3<=1.00 N4<=0.50
   det -3 M (-1, -3, 0, 3) M2<=1.20 M3<=0.60 N3<=0.20
   det -3 M (-1, 2, 0, 3) M2<=0.20 N1<=0.20 N4<=1.60
   det -3 M (0, -1, -3, 2) M2<=0.20 M3<=1.60 N3<=0.20
   det -3 M (1, -4, -1, 1) M2<=0.20 M3<=0.60 N3<=1.20
   det -3 M (1, 1, 4, 1) M1<=0.60 M4<=0.20 N1<=1.20
   det -3 M (2, 3, 1, 0) M1<=1.60 M4<=0.20 N1<=0.20
   det -3 M (3, 0, -2, -1) M4<=0.20 N2<=1.60 N3<=0.20
   det -3 M (3, 0, 3, -1) M1<=0.60 M4<=1.20 N1<=0.20
r 4 trace 3 count 24
   det 6 M (0, -3, 2, 3) M1<=0.80 M2<=1.80 M3<=0.80 M4<=0.80 N1<=1.00 N2<=0.80 N3<=1.00 N4<=0.80
   det 6 M (0, 2, -3, 3) M1<=0.60 M2<=0.20 M3<=1.60 M4<=0.20 N1<=0.20 N2<
[... 264 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T07:52:04

````
command:
cd /WORK; cat >> notes.md <<'E'
- 09:20 L=24 V=36: M0=[[1,1],[-1,1]] (jump1 wall mean (-1,1), jump3 wall mean (1,1)), 2L-2 minus 5 per crossing core (2 crossings) = 2L-12. L=14: one core.
  Both walls entropic for large L (rate .8H(1/4)=.45 each; total .8998 L). Merging channels: e^{-l1}+e^{-l2}=.8958<1 so crossing is locally max-entropy.
  r=1,2,3: minimizers rigid => no spike expected. r=4: spike iff V_min family has LESS entropy than some family at V_min+5k. Need V_min(34),V_min(39).
- Exact identity: V = sum over Delaunay triangles of centres (area-5/2) (local nonneg energy). (to check)
E
cat > code/exist.cpp <<'E'
// does an LxL torus plus-packing with at most V vacancies exist? min-cost DP with the cycle lemma (prefix cost <= tV/L), existence only
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned long long U;
int L;U F;inline U rot(U a,int k){return ((a<<k)|(a>>(L-k)))&F;}
template<class G>void sub(U f,U c,int bud,G&&g){ if(!f){g(c,bud);return;}
 int x=__builtin_ctzll(f);U b=1ULL<<x,bad=rot(b,1)|rot(b,2)|rot(b,L-1)|rot(b,L-2);
 if(!(c&bad))sub(f&~b,c|b,bud,g); if(bud>0)sub(f&~b,c,bud-1,g);}
struct Map{ vector<U> A,B; vector<size_t> occ; size_t mask; // B holds b | v<<56, empty = ~0
 void init(size_t n){A.assign(n,0);B.assign(n,~0ULL);mask=n-1;occ.clear();}
 void clear(){for(size_t i:occ)B[i]=~0ULL;occ.clear();}
 static U h(U a,U b){U x=a*0x9E3779B97F4A7C15ULL^(b+0x7F4A7C15)*0xC2B2AE3D27D4EB4FULL;x^=x>>31;x*=0xD6E8FEB86659FD93ULL;return x^(x>>29);}
 void put(U a,U b,int v){ if(occ.size()*2>mask)grow(); size_t i=h(a,b)&mask;
  while(B[i]!=~0ULL){ if(A[i]==a&&(B[i]&((1ULL<<56)-1))==b){ if((int)(B[i]>>56)>v)B[i]=b|((U)v<<56); return;} i=(i+1)&mask;}
  A[i]=a;B[i]=b|((U)v<<56);occ.push_back(i);}
 void grow(){vector<pair<U,U>> t;t.reserve(occ.size());for(size_t i:occ)t.push_back({A[i],B[i]});init((mask+1)*2);for(auto&p:t)put(p.first,p.second&((1ULL<<56)-1),p.second>>56);}};
U mirror(U a){U r=0;for(int i=0;i<L;i++)if(a>>i&1)r|=1ULL<<((L-i)%L);return r;}
int main(int c,char**v){L=atoi(v[1]);int V=atoi(v[2]);double tl=atof(v[3]);F=(1ULL<<L)-1;
 int b0=V/L; // rows b, neighbours a,c: generate b by gaps
 vector<pair<U,U>> I; set<pair<U,U>> seen;
 vector<U> R; { // necklaces of gaps>=3 via recursion, canonical under rotation
  function<void(int,U,int)> rec=[&](int pos,U a,int last){ if(pos>=L){ if(L-last>=3||0) R.push_back(a); return;}
   for(int p=pos;p<L;p++){ rec(p+3,a|1ULL<<p,p);} if(L-last>=3)R.push_back(a); };
  rec(3,1ULL,0); sort(R.begin(),R.end());R.erase(unique(R.begin(),R.end()),R.end());}
 vector<U> C;for(U b:R){ if(3*__builtin_popcountll(b)*1+0<1)continue; U m=b;for(int k=1;k<L;k++)m=min(m,rot(b,k)); if(m==b)C.push_back(b);}
 for(U b:C){U f=F&~(b|rot(b,1)|rot(b,L-1));set<U> A;
  function<void(U,U,U,int)> go=[&](U f,U a,U cc,int bud){if(!f){A.insert(a);return;}int x=__builtin_ctzll(f);U B=1ULL<<x,bad=rot(B,1)|rot(B,2)|rot(B,L-1)|rot(B,L-2);
   if(!(a&bad))go(f&~B,a|B,cc,bud);if(!(cc&bad))go(f&~B,a,cc|B,bud);if(bud)go(f&~B,a,cc,bud-1);};
  go(f,0,0,b0);
  for(U a:A){ pair<U,U> best(~0ULL,~0ULL);
   for(int m=0;m<2;m++){U x=m?mirror(a):a,y=m?mirror(b):b;for(int k=0;k<L;k++)best=min(best,make_pair(rot(y,k),rot(x,k)));}
   if(seen.insert(best).second)I.push_back({a,b});}}
 double t0=omp_get_wtime();size_t mx=0;bool to=false;int best=1e9;size_t done=0;double work=0;
 #pragma omp parallel
 {Map A,B;A.init(1<<16);B.init(1<<16);
 #pragma omp for schedule(dynamic,1)
 for(size_t q=0;q<I.size();q++){if(to)continue;A.clear();A.put(I[q].first,I[q].second,0);
  for(int t=1;t<=L&&!to;t++){B.clear();if(omp_get_wtime()-t0>tl){to=true;break;}
   for(size_t i:A.occ){U a=A.A[i],bb=A.B[i];int vv=bb>>56;U b=bb&((1ULL<<56)-1);U f=F&~(a|b|rot(b,1)|rot(b,L-1));int cap=(t*V)/L-vv;if(cap<0)continue;
    sub(f,0,cap,[&](U cc,int left){int nv=vv+cap-left; if(t==L){ if(b==I[q].first&&cc==I[q].second){
      #pragma omp critical
      best=min(best,nv);} return;} B.put(b,cc,nv);});}
   swap(A,B);
   #pragma omp critical
   {mx=max(mx,A.occ.size());work+=A.occ.size();}}
  #pragma omp atomic
  done++;}
 }
 printf("L=%d V<=%d inits=%zu done=%zu maxstates=%zu work=%.3g %s best=%d t=%.1fs\n",L,V,I.size(),done,mx,work,to?"TIMEOUT":"exact",best,omp_get_wtime()-t0);}
E
g++ -O3 -march=native -fopenmp -o code/exist code/exist.cpp && (export OMP_NUM_THREADS=4; ./code/exist 19 31 50; ./code/exist 22 34 50; ./code/exist 24 36 60; ./code/exist 24 31 60); cat runs/top_29_46.log runs/top_27_44.log 2>/dev/null; date -u

description:
Write and test a faster existence solver

timeout:
280000
````

### TOOL RESULT  2027-01-01T07:52:11

````
L=19 V<=31 inits=219 done=219 maxstates=90703 work=3.89e+06 exact best=31 t=0.3s
L=22 V<=34 inits=672 done=672 maxstates=35479 work=1.71e+06 exact best=34 t=0.1s
L=24 V<=36 inits=1427 done=1427 maxstates=970967 work=4.17e+07 exact best=36 t=4.8s
L=24 V<=31 inits=1427 done=1427 maxstates=147383 work=2.23e+06 exact best=1000000000 t=0.2s
L=27 V=44 p=137 inits=8978 maxstates=1029871 exact Z=137052 Z/L^2=188 t=7.6s
Fri Jan  1 07:52:11 UTC 2027
````

## ASSISTANT  2027-01-01T07:52:14

It reproduces every known minimum and runs about 30 times faster. I'll use it on L=28, 29, 33 and 34.

### TOOL CALL Bash  2027-01-01T07:52:16

````
command:
cd /WORK; cat > work/runex.sh <<'E'
#!/bin/sh
export OMP_NUM_THREADS=11
./code/exist 29 41 300 >> runs/exist.log
./code/exist 28 39 300 >> runs/exist.log
./code/exist 28 44 600 >> runs/exist.log
./code/exist 32 49 900 >> runs/exist.log
./code/exist 34 51 5400 >> runs/exist.log
E
chmod +x work/runex.sh; kill $(cat work/runtop.pid) 2>/dev/null; P=$(ps -o pid=,args= -C top | grep "code/top 29 46" | awk '{print $1}'); ps -o pid,etime,args -p $P; cat runs/top_29_46.log | tail -1

description:
Prepare existence runs and inspect my running count job
````

### TOOL RESULT  2027-01-01T07:52:16

````
PID     ELAPSED COMMAND
 930171       03:54 ./code/top 29 46 1500
````

### TOOL CALL Bash  2027-01-01T07:52:24

````
command:
cd /WORK; kill 930171; sleep 1; nohup ./work/runex.sh >/dev/null 2>&1 & 
cd /WORK; cat > work/tri.py <<'E'
# check V = sum_Delaunay (area-5/2), all energies >=0, on sampled packings; list low energy triangles
import itertools
from fractions import Fraction as F
# all lattice triangles with pairwise L1 distance>=3, empty circumscribed disc possible: classify by doubled area-5
res={}
R=8
pts=[(x,y) for x in range(-R,R+1) for y in range(-R,R+1) if abs(x)+abs(y)>=3]
for a in pts:
    if a[0]*a[0]+a[1]*a[1]>50: continue
    for b in pts:
        d=a[0]*b[1]-a[1]*b[0]
        if d<=0: continue
        if abs(a[0]-b[0])+abs(a[1]-b[1])<3: continue
        l=sorted([a[0]**2+a[1]**2,b[0]**2+b[1]**2,(a[0]-b[0])**2+(a[1]-b[1])**2])
        # angle obtuse allowed in Delaunay; circumradius R^2=l1 l2 l3/(4 d^2)
        R2=F(l[0]*l[1]*l[2],4*d*d)
        if R2>12: continue
        res.setdefault(d-5,{}).setdefault(tuple(l),R2)
for k in sorted(res)[:6]: print(k,{x:float(y) for x,y in sorted(res[k].items())})
E
python3 -I work/tri.py

description:
Run existence jobs and check the triangle energy identity
````

### TOOL RESULT  2027-01-01T07:52:25

````
-1 {(5, 5, 16): 6.25}
0 {(5, 5, 10): 2.5}
1 {(5, 8, 9): 2.5, (5, 8, 17): 4.722222222222222, (5, 9, 20): 6.25}
2 {(5, 10, 13): 3.316326530612245, (5, 10, 17): 4.336734693877551, (5, 13, 26): 8.622448979591837}
3 {(5, 13, 16): 4.0625, (5, 13, 20): 5.078125, (5, 16, 29): 9.0625, (8, 8, 16): 4.0, (8, 10, 10): 3.125, (8, 10, 26): 8.125}
4 {(5, 17, 18): 4.722222222222222, (5, 17, 26): 6.820987654320987, (5, 18, 29): 8.055555555555555, (9, 9, 18): 4.5, (9, 10, 13): 3.611111111111111, (9, 10, 25): 6.944444444444445}
````

### TOOL CALL Bash  2027-01-01T07:52:44

````
command:
cd /WORK; sleep 45; cat runs/exist.log; ps -o etime,rss,args -C exist | tail -1; date -u

description:
Check existence runs
````

### TOOL RESULT  2027-01-01T07:53:30

````
L=29 V<=41 inits=9634 done=9634 maxstates=7930387 work=1.54e+08 exact best=1000000000 t=29.2s
      00:35 6515100 ./code/exist 28 39 300
Fri Jan  1 07:53:30 UTC 2027
````

### TOOL CALL Bash  2027-01-01T07:53:43

````
command:
cd /WORK; cat > work/single.py <<'E'
import heapq
from math import gcd
from fractions import Fraction as F
def forms(j,chi):
    f=[(0,1),(2,0),(-1,-1)]
    g={1:f,2:[(-q,p) for p,q in f],4:[(-p,-q) for p,q in f],3:[(q,-p) for p,q in f]}[j]
    return [(-p,q) for p,q in g] if chi<0 else g
PM=[(1,0),(-1,0),(0,1),(0,-1)]
def rho(t,L): # min tau over w with det(L,w)=1 : convex pw linear along w=w0+s L
    fs=PM if t=='pm' else forms(t[1],t[0])
    p,q=L
    # w0 with p*b-q*a=1
    n=p*p+q*q; w0=(F(-q,n),F(p,n))
    best=None
    cand=[F(0)]
    for i in range(len(fs)):
        for k in range(i):
            A=fs[i][0]*w0[0]+fs[i][1]*w0[1]-fs[k][0]*w0[0]-fs[k][1]*w0[1]
            B=(fs[i][0]-fs[k][0])*p+(fs[i][1]-fs[k][1])*q
            if B: cand.append(-A/B)
    return min(max(f[0]*(w0[0]+s*p)+f[1]*(w0[1]+s*q) for f in fs) for s in cand)
def W(r,L):
    R={(c,j):rho((c,j),L) for c in (1,-1) for j in range(1,5)};pm=rho('pm',L)
    res=[]
    for base in (1,-1):
        d={(base,0):F(0)};h=[(F(0),base,0)]
        while h:
            x,c,l=heapq.heappop(h)
            if d[(c,l)]<x: continue
            for (k,y) in [((c,(l+j)%5),x+R[(c,j)]) for j in range(1,5)]+[((-c,l2),x+pm) for l2 in range(5)]:
                if k not in d or y<d[k]: d[k]=y;heapq.heappush(h,(y,)+k)
        res.append(d[(base,r*(L[0]+2*base*L[1])%5)])
    return res
for r in (2,3,4):
    out=[]
    for p in range(-6,7):
        for q in range(0,7):
            if gcd(p,q)==1 and (q>0 or p>0): a=W(r,(p,q)); out.append((min(a),p,q,[str(x) for x in a]))
    out.sort(reverse=True);print(r,out[:6])
E
python3 -I work/single.py; tail -3 runs/exist.log

description:
Bound per line direction
````

### TOOL RESULT  2027-01-01T07:53:43

````
2 [(Fraction(7, 6), 1, 0, ['7/6', '7/6']), (Fraction(7, 6), 0, 1, ['7/6', '7/6']), (Fraction(1, 3), 1, 1, ['1/3', '1/3']), (Fraction(1, 3), -1, 1, ['1/3', '1/3']), (Fraction(2, 11), 4, 1, ['27/91', '2/11']), (Fraction(2, 11), 1, 4, ['2/11', '27/91'])]
3 [(Fraction(1, 2), 1, 1, ['1/2', '1/2']), (Fraction(1, 2), 1, 0, ['1/2', '1/2']), (Fraction(1, 2), 0, 1, ['1/2', '1/2']), (Fraction(1, 2), -1, 1, ['1/2', '1/2']), (Fraction(1, 7), 5, 3, ['1/7', '1/7']), (Fraction(1, 7), 5, 1, ['1/7', '1/7'])]
4 [(Fraction(2, 3), 1, 1, ['2/3', '2/3']), (Fraction(2, 3), 1, 0, ['2/3', '2/3']), (Fraction(2, 3), 0, 1, ['2/3', '2/3']), (Fraction(2, 3), -1, 1, ['2/3', '2/3']), (Fraction(1, 4), 3, 2, ['1/4', '1/4']), (Fraction(1, 4), 2, 3, ['1/4', '1/4'])]
L=29 V<=41 inits=9634 done=9634 maxstates=7930387 work=1.54e+08 exact best=1000000000 t=29.2s
L=28 V<=39 inits=6591 done=6591 maxstates=9586071 work=2.56e+08 exact best=1000000000 t=47.7s
````

### TOOL CALL Bash  2027-01-01T07:54:28

````
command:
cd /WORK; cat >> notes.md <<'E'
- 09:35 L=28: 39 empty. r=2,3 minima = 5L/3 - {8/3,1,-2/3} by L mod 15 (rigid). L=29: 41 empty.
- Question for r=4: do cost-2 networks with more gaining junctions exist (const < -12) and are they less entropic than M0 (=> spike => NO)?
E
cat > work/faces.py <<'E'
# random walk among networks of cost vstar(r); for each topology take a relative interior point of the optimal face; report nondegenerate junctions
import sys,random,time,numpy as np
sys.argv=[sys.argv[0]]+sys.argv[1:]
src=open('work/search.py').read().split('def honey(M)')[0]
r=int(sys.argv[1]);T=float(sys.argv[2]);NP=int(sys.argv[3]);MAXV=int(sys.argv[4]);VS=float(sys.argv[5])
exec(src)
src2='def honey(M)'+open('work/search.py').read().split('def honey(M)')[1].split('CH=1')[0]
exec(src2); CH=1
def interior(s,rnd):
    v,nV=s.verts();ed=[d for d in s.nx if d<s.al[d]];nE=len(ed);nv=2*nV+nE
    I=[];J=[];X=[];b=[];k=0
    for i,d in enumerate(ed):
        l,rr=s.S[d],s.right(d)
        if l==rr: continue
        fs=PM if l[0]!=rr[0] else FM[(l[0],(rr[1]-l[1])%5)]
        u,w=v[d],v[s.al[d]];h=s.h[d]
        for p,q in fs:
            I+=[k]*5;J+=[2*w,2*w+1,2*u,2*u+1,2*nV+i];X+=[p,q,-p,-q,-1];b.append(-(p*h[0]+q*h[1]));k+=1
    for i in range(nE): I.append(k);J.append(2*nV+i);X.append(1)
    b.append(VS+1e-7);k+=1
    A=csr_matrix((X,(I,J)),shape=(k,nv));bd=[(0,0)]*2+[(-9,9)]*(2*nV-2)+[(0,None)]*nE
    acc=0;m=6
    for _ in range(m):
        c=np.array([rnd.uniform(-1,1) for _ in range(2*nV)]+[0]*nE)
        z=linprog(c,A_ub=A,b_ub=b,bounds=bd,method='highs')
        if z.status!=0: return None
        acc=acc+z.x/m
    P=acc[:2*nV]
    vec={d:(P[2*v[s.al[d]]]+s.h[d][0]-P[2*v[d]],P[2*v[s.al[d]]+1]+s.h[d][1]-P[2*v[d]+1]) for d in ed}
    return vec,v
def describe(s,vec,v):
    # contract edges of zero length; count resulting junctions
    par={}
    def fd(x):
        while par.setdefault(x,x)!=x:x=par[x]
        return x
    for d,w in vec.items():
        if abs(w[0])+abs(w[1])<1e-4: par[fd(v[d])]=fd(v[s.al[d]])
    nz={d:w for d,w in vec.items() if abs(w[0])+abs(w[1])>=1e-4}
    deg={}
    for d in nz:
        for x in (v[d],v[s.al[d]]): deg[fd(x)]=deg.get(fd(x),0)+1
    return tuple(sorted(deg.values())),nz
def run(seed):
    rnd=random.Random(seed);t0=time.time();found={}
    while time.time()-t0<T:
        while True:
            M=[rnd.randint(-2,2) for _ in range(4)]
            if M[0]*M[3]-M[1]*M[2]==1:
                n=honey(M)
                if honeylab(n): break
        z=n.solve();cur=z[0];t1=time.time()
        while time.time()-t1<T/2:
            m=n.copy();ok=True
            for _ in range(rnd.choice([1,1,2,3])):
                v,nV=m.verts()
                if nV<MAXV and rnd.random()<.4: m.ins(rnd.choice(list(m.nx)),(rnd.choice([1,1,-1]),rnd.randrange(5)))
                else:
                    sm=[d for d in z[2] if d in m.nx and z[2][d]<1e-7]
                    d=rnd.choice(sm) if sm and rnd.random()<.7 else rnd.choice(list(m.nx))
                    ok=m.flip(d)
                    if not ok:break
                ch=True
                while ok and ch:
                    ch=False
                    for d in list(m.nx):
                        if d<m.al[d] and m.S[d]==m.right(d):
                            ok=m.remove(d);ch=True;break
                if not ok:break
            if not ok or len(m.nx)<6: continue
            zz=m.solve()
            if zz is None: continue
            if zz[0]<=max(cur,VS)+1e-6 or rnd.random()<np.exp(-(zz[0]-cur)/.05):
                n,z,cur=m,zz,zz[0]
                if cur<VS-1e-6: print("BELOW",cur,flush=True)
                if cur<=VS+1e-6:
                    q=interior(n,rnd)
                    if q:
                        dg,nz=describe(n,*q)
                        pm=sum(1 for d in nz if n.S[d][0]!=n.right(d)[0])
                        key=(sum(x-2 for x in dg),dg,pm)
                        if key not in found:
                            found[key]=[(n.S[d],n.right(d),round(float(nz[d][0]),3),round(float(nz[d][1]),3)) for d in nz]
    return found
if __name__=="__main__":
    F={}
    with Pool(NP) as p:
        for f in p.map(run,range(NP)): F.update({k:v for k,v in f.items() if k not in F})
    for k in sorted(F,reverse=True)[:14]: print(k)
    for k in sorted(F,reverse=True)[:2]: print(k,F[k])
E
PY=/PYTHON/bin/python3; export OMP_NUM_THREADS=1; (timeout 100 $PY -I work/faces.py 4 50 6 14 2.0 > work/f4.log 2>&1 &  timeout 100 $PY -I work/faces.py 2 50 3 12 1.6666667 > work/f2.log 2>&1 & timeout 100 $PY -I work/faces.py 3 50 3 12 1.6666667 > work/f3.log 2>&1 & wait); cut -c1-900 work/f4.log | sort | uniq | tail -18; echo; cut -c1-500 work/f2.log | tail -5;  cut -c1-500 work/f3.log | tail -5; cat runs/exist.log | tail -3

description:
Explore optimal faces with many junctions
````

### TOOL RESULT  2027-01-01T07:55:18

````
(10, (3, 3, 3, 3, 3, 3, 4, 4), 5)
(10, (3, 3, 3, 3, 3, 4, 5), 7)
(10, (3, 3, 3, 3, 3, 4, 5), 7) [((1, 4), (1, 0), 0.242, -0.892), ((1, 2), (1, 4), 0.625, 0.208), ((1, 3), (1, 4), 0.117, -0.017), ((-1, 4), (1, 4), 0.042, -0.042), ((-1, 4), (1, 2), -0.042, 0.042), ((1, 0), (-1, 2), -0.042, 0.125), ((-1, 2), (1, 4), 0.042, 0.042), ((-1, 2), (1, 3), -0.083, 0.083), ((1, 1), (1, 2), -0.133, 0.067), ((1, 1), (1, 4), 0.133, -0.067), ((-1, 4), (1, 2), 0.083, 0.083), ((-1, 4), (1, 3), -0.083, -0.083)]
(10, (3, 3, 3, 3, 4, 6), 3)
(10, (3, 3, 3, 3, 4, 6), 3) [((1, 4), (1, 1), 0.633, 0.1), ((-1, 0), (1, 4), 0.083, 0.083), ((1, 0), (1, 4), -0.258, 0.775), ((1, 3), (1, 0), 0.05, 0.017), ((1, 1), (-1, 0), -0.125, -0.125), ((-1, 0), (1, 0), -0.208, -0.208), ((1, 0), (1, 1), 0.042, -0.125), ((1, 3), (1, 1), -0.05, -0.017), ((1, 4), (1, 0), 0.042, -0.125), ((1, 3), (1, 1), 0.2, -0.1), ((1, 3), (1, 4), -0.2, 0.1)]
(8, (3, 3, 3, 3, 3, 5), 4)
(8, (3, 3, 3, 3, 3, 5), 6)
(8, (3, 3, 3, 3, 4, 4), 0)
(8, (3, 3, 3, 3, 4, 4), 2)
(8, (3, 3, 3, 3, 4, 4), 5)
(8, (3, 3, 3, 3, 4, 4), 7)
(8, (3, 3, 3, 3, 6), 2)
(8, (3, 3, 3, 4, 5), 0)
(8, (3, 3, 3, 4, 5), 2)
(8, (3, 3, 3, 4, 5), 4)
(8, (3, 3, 5, 5), 0)

(4, (2, 3, 3, 3, 3), 0)
(4, (2, 2, 3, 3, 3, 3), 0)
(4, (2, 2, 2, 3, 3, 3, 3), 0)
(4, (3, 3, 3, 3), 0) [((1, 0), (1, 4), 0.667, -0.333), ((1, 4), (1, 1), -0.267, -0.533), ((1, 1), (1, 3), -0.267, -0.533), ((1, 4), (1, 2), -0.8, -0.267), ((1, 2), (1, 1), -0.067, 0.2), ((1, 1), (1, 0), -0.067, 0.2)]
(4, (2, 3, 3, 3, 3), 0) [((1, 0), (1, 4), 0.667, -0.333), ((1, 4), (1, 1), -0.267, -0.533), ((1, 1), (1, 3), -0.133, -0.267), ((1, 4), (1, 2), -0.8, -0.267), ((1, 2), (1, 1), -0.067, 0.2), ((1, 1), (1, 0), -0.067, 0.2), ((1, 2), (1, 0), 0.133, 0.267)]
(4, (2, 3, 3, 3, 3), 0)
(4, (2, 2, 3, 3, 3, 3), 0)
(4, (2, 2, 2, 3, 3, 3, 3), 0)
(4, (3, 3, 3, 3), 0) [((1, 0), (1, 1), -0.667, 0.333), ((1, 4), (1, 1), -0.067, -0.133), ((1, 2), (1, 4), -0.067, -0.133), ((1, 4), (1, 0), 0.267, -0.8), ((1, 2), (1, 0), -0.2, -0.067), ((1, 3), (1, 4), 0.267, -0.8)]
(4, (2, 3, 3, 3, 3), 0) [((1, 0), (1, 1), -0.667, 0.333), ((1, 4), (1, 1), -0.067, -0.133), ((1, 2), (1, 4), -0.067, -0.133), ((1, 4), (1, 0), 0.267, -0.8), ((1, 2), (1, 0), -0.2, -0.067), ((1, 3), (1, 4), 0.089, -0.267), ((1, 3), (1, 4), 0.178, -0.533)]
L=29 V<=41 inits=9634 done=9634 maxstates=7930387 work=1.54e+08 exact best=1000000000 t=29.2s
L=28 V<=39 inits=6591 done=6591 maxstates=9586071 work=2.56e+08 exact best=1000000000 t=47.7s
````

### TOOL CALL Bash  2027-01-01T07:55:42

````
command:
cd /WORK; cat >> notes.md <<'E'
- 09:50 faces.py: r=2,3 unique rigid optimal network (4 triple junctions). r=4: cost-2 networks with up to 10 triple-junction units exist.
  If some reach V<=2L-17 with entropy < M0's, spike => NO. Need junction constants / existence at L=34 (V<=51), 39 (61), 44 (71).
E
grep "^(8, (3, 3, 3, 3, 4, 4), 0)\|^(8, (3, 3, 5, 5), 0)\|^(8, (3, 3, 3, 4, 5), 0)" work/f4.log | cut -c1-200; tail -2 runs/exist.log; ps -o etime,rss,args -C exist | tail -1; free -g | sed -n 2p; date -u

description:
Check progress of the L=34 test
````

### TOOL RESULT  2027-01-01T07:55:42

````
(8, (3, 3, 5, 5), 0)
(8, (3, 3, 3, 4, 5), 0)
(8, (3, 3, 3, 3, 4, 4), 0)
L=29 V<=41 inits=9634 done=9634 maxstates=7930387 work=1.54e+08 exact best=1000000000 t=29.2s
L=28 V<=39 inits=6591 done=6591 maxstates=9586071 work=2.56e+08 exact best=1000000000 t=47.7s
      02:00 13844700 ./code/exist 28 44 600
Mem:            1007          21         683           0         302         979
Fri Jan  1 07:55:42 UTC 2027
````

### TOOL CALL Bash  2027-01-01T07:55:50

````
command:
cd /WORK; ps -eo pid,ppid,args | grep -E "runex.sh|code/exist 28 44" | grep -v grep | awk '{print $1,$3,$4,$5,$6,$7}'; for p in $(ps -eo pid,args | grep -E "^ *[0-9]+ (/bin/sh \./work/runex\.sh|\./code/exist 28 44 600)" | awk '{print $1}'); do kill $p; done; sleep 1
OMP_NUM_THREADS=11 setsid nohup ./code/exist 34 51 7200 > runs/exist_34_51.log 2>&1 &
sleep 20; ps -o pid,etime,rss,args -C exist

description:
Restart with the decisive L=34 case
````

### TOOL RESULT  2027-01-01T07:56:11

````
935204 /bin/sh ./work/runex.sh   
935905 ./code/exist 28 44 600 
[1]+  Done                    OMP_NUM_THREADS=11 setsid nohup ./code/exist 34 51 7200 > runs/exist_34_51.log 2>&1
    PID     ELAPSED   RSS COMMAND
 937915       00:20 11137068 ./code/exist 34 51 7200
````

### TOOL CALL Bash  2027-01-01T07:57:00

````
command:
cd /WORK; cat > code/cross.cpp <<'E'
// single junction on an infinite row line: left domain phase 0 (+), right domain phase cR (+). window of N<=120 columns, rows y=0..H
// start: labels 0|m0|cR with walls near p,q ; end: 0|m1|cR. potential: cost - rows*a - b*(x of tagged wall) handled by user: we print raw min cost per (end wall positions)
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 W; typedef unsigned long long U;
int N; W F; static inline W bit(int i){return ((W)1)<<i;}
int cR; 
W dom(int c,int y){W r=0;for(int x=0;x<N;x++)if(((x+2*y-c)%5+5)%5==0)r|=bit(x);return r;}
W lowmask(int k){return k>=128?~(W)0:(bit(k)-1);}
struct K{W a,b;bool operator==(const K&o)const{return a==o.a&&b==o.b;}};
struct H{size_t operator()(const K&k)const{U x=(U)k.a*0x9E3779B97F4A7C15ULL^(U)(k.a>>64)*0xC2B2AE3D27D4EB4FULL^(U)k.b*0x165667B19E3779F9ULL^(U)(k.b>>64)*0xD6E8FEB86659FD93ULL;x^=x>>32;x*=0x9FB21C651E98DF25ULL;return x^(x>>29);}};
int ctz(W f){U l=(U)f;return l?__builtin_ctzll(l):64+__builtin_ctzll((U)(f>>64));}
int pc(W f){return __builtin_popcountll((U)f)+__builtin_popcountll((U)(f>>64));}
template<class G>void sub(W f,W c,int bud,G&&g){if(!f){g(c,bud);return;}int x=ctz(f);W b=bit(x);
 W bad=(b<<1)|(b<<2)|(b>>1)|(b>>2); if(!(c&bad))sub(f&~b,c|b,bud,g); if(bud>0)sub(f&~b,c,bud-1,g);}
bool legal(W a,W b){ if(a&(a<<1)||a&(a<<2)||b&(b<<1)||b&(b<<2))return false; return !(a&(b|b<<1|b>>1));}
// decompose row pair into label segments: returns list of (label,start) of perfect + stretches of length>=M
int main(int ac,char**av){
 N=atoi(av[1]);int Hh=atoi(av[2]);cR=atoi(av[3]);int m0=atoi(av[4]),m1=atoi(av[5]);int p=atoi(av[6]),q=atoi(av[7]);int cap=atoi(av[8]);size_t lim=atoll(av[9]);int vr=atoi(av[10]); int pot1=atoi(av[11]); // excess cap, state limit, max vac per row
 F=N==128?~(W)0:bit(N)-1; const int mg=6;
 unordered_map<K,int,H> A,B;
 for(int dp=0;dp<5;dp++)for(int dq=0;dq<5;dq++)for(int g1=0;g1<6;g1++)for(int g2=0;g2<6;g2++){
  int P=p+dp,Q=q+dq; W a=0,b=0;for(int y=0;y<2;y++){W r=(dom(0,y)&lowmask(P))|(dom(m0,y)&lowmask(Q)&~lowmask(P+g1))|(dom(cR,y)&~lowmask(Q+g2)&F); (y?b:a)=r;}
  if(legal(a,b))A[{a,b}]=0;}
 W mid=F&~lowmask(mg)&lowmask(N-mg);
 printf("starts %zu\n",A.size());
 // excess = cost - pot1*rows (walls of type t=(1,0)) - x displacement of the jump3 wall (added at the end)
 for(int y=1;y<Hh;y++){B.clear();int mn=1e9;
  W Lp=dom(0,y+1)&lowmask(mg),Rp=dom(cR,y+1)&~lowmask(N-mg)&F;
  for(auto&kv:A){W a=kv.first.a,b=kv.first.b;W f=mid&~(a|b|(b<<1)|(b>>1));
   W f2=f;W c0=Lp|Rp; // margin must be consistent
   int bud=min(vr,cap+pot1*y-kv.second); if(bud<0)continue;
   sub(f2,c0,bud,[&](W c,int left){int nv=kv.second+bud-left;auto it=B.find({b,c});if(it==B.end())B[{b,c}]=nv;else if(it->second>nv)it->second=nv;});}
  swap(A,B);
  // report for end pattern 0|m1|cR
  map<pair<int,int>,int> best;
  for(auto&kv:A){W a=kv.first.a,b=kv.first.b; // find structure: perfect 0 up to s1, then m1 on a stretch >=12, then cR
   W d0=(b^dom(0,y+1))|(a^dom(0,y)),d1=(b^dom(m1,y+1))|(a^dom(m1,y)),d2=(b^dom(cR,y+1))|(a^dom(cR,y));
   d0&=F;d2&=F;d1&=F;int e0=d0?ctz(d0):N;int s2=N;while(s2>0&&!(d2>>(s2-1)&1))s2--; if(s2-e0<12)continue;
   // stretch of m1 between e0+4 and s2-4
   int lo=e0;while(lo<s2&&(d1>>lo&1))lo++; int hi=s2-1; while(hi>lo&&(d1>>hi&1))hi--; 
   int l2=e0+5,h2=s2-6; if(h2<=l2)continue; W mm=lowmask(h2)&~lowmask(l2); if(d1&mm)continue;
   auto k=make_pair(e0,s2);auto it=best.find(k);if(it==best.end()||it->second>kv.second)best[k]=kv.second;}
  int bx=1e9;pair<int,int> bk;for(auto&x:best){int ex=x.second-pot1*y-(x.first.second-q);if(ex<bx){bx=ex;bk=x.first;}}
  printf("y=%d states=%zu ends=%zu",y,A.size(),best.size()); if(best.size())printf(" minexcess=%d at wall1=%d wall3=%d cost=%d",bx,bk.first,bk.second,best[bk]);printf("\n");fflush(stdout);
  if(A.size()>lim)break;}
}
E
g++ -O3 -march=native -o code/cross code/cross.cpp && timeout 60 ./code/cross 90 22 4 3 1 45 58 6 20000000 4 1 | tail -24; tail -1 runs/exist_34_51.log

description:
Isolate a single wall crossing and measure its gain
````

### TOOL RESULT  2027-01-01T07:57:05

````
starts 72
y=1 states=6368 ends=1 minexcess=3 at wall1=46 wall3=58 cost=4
y=2 states=36443 ends=5 minexcess=-3 at wall1=54 wall3=66 cost=7
y=3 states=33141 ends=10 minexcess=-4 at wall1=54 wall3=67 cost=8
y=4 states=29315 ends=13 minexcess=-6 at wall1=55 wall3=70 cost=10
y=5 states=36329 ends=15 minexcess=-5 at wall1=53 wall3=68 cost=10
y=6 states=25715 ends=18 minexcess=-3 at wall1=53 wall3=66 cost=11
y=7 states=37464 ends=17 minexcess=-5 at wall1=54 wall3=69 cost=13
y=8 states=24491 ends=23 minexcess=-3 at wall1=52 wall3=67 cost=14
y=9 states=26548 ends=23 minexcess=-2 at wall1=50 wall3=65 cost=14
y=10 states=28039 ends=28 minexcess=-2 at wall1=52 wall3=65 cost=15
y=11 states=34198 ends=31 minexcess=-2 at wall1=51 wall3=63 cost=14
y=12 states=75457 ends=35 minexcess=-2 at wall1=53 wall3=66 cost=18
y=13 states=57557 ends=43 minexcess=-2 at wall1=51 wall3=64 cost=17
y=14 states=94406 ends=40 minexcess=-2 at wall1=50 wall3=62 cost=16
y=15 states=116793 ends=51 minexcess=-2 at wall1=52 wall3=65 cost=20
y=16 states=125687 ends=55 minexcess=-2 at wall1=50 wall3=63 cost=19
y=17 states=263119 ends=66 minexcess=-2 at wall1=49 wall3=61 cost=18
y=18 states=194842 ends=71 minexcess=-2 at wall1=51 wall3=64 cost=22
y=19 states=270359 ends=68 minexcess=-2 at wall1=49 wall3=62 cost=21
y=20 states=355632 ends=81 minexcess=-2 at wall1=48 wall3=60 cost=20
y=21 states=338040 ends=86 minexcess=-2 at wall1=50 wall3=63 cost=24
````

### TOOL CALL Bash  2027-01-01T07:57:16

````
command:
cd /WORK; sed -e 's/int bud=min(vr,cap+pot1\*y-kv.second)/int bud=min(vr,cap+(3*y)\/2-kv.second)/' -e 's/if(s2-e0<12)continue;/if(s2-e0<atoi(av[12]))continue;/' code/cross.cpp > code/cross2.cpp; g++ -O3 -march=native -o code/cross2 code/cross2.cpp
run(){ timeout 100 ./code/cross2 $1 $2 4 3 1 $3 $4 $5 30000000 4 1 $6 > runs/cross_$3_$4_$5_$6.log; echo "start $3 $4 cap $5 endgap>=$6:"; grep minexcess runs/cross_$3_$4_$5_$6.log | sed 's/states=//;s/ends=//' | awk '{print $1,$2,$4,$5,$6,$7,$8}' | tail -5; }
(run 90 16 42 58 5 15 > /tmp/claude_c1 & run 100 22 42 63 5 20 > /tmp/claude_c2 & run 110 26 44 70 5 25 > /tmp/claude_c3 & wait); cat /tmp/claude_c1 /tmp/claude_c2 /tmp/claude_c3; tail -1 runs/exist_34_51.log; ps -o etime,rss,args -C exist | tail -1

description:
Measure crossing gain for larger gaps
````

### TOOL RESULT  2027-01-01T07:58:57

````
start 42 58 cap 5 endgap>=15:
y=11 285250 minexcess=0 at wall1=51 wall3=66 cost=19
y=12 713293 minexcess=-2 at wall1=54 wall3=69 cost=21
y=13 690153 minexcess=0 at wall1=52 wall3=67 cost=22
y=14 1309243 minexcess=-2 at wall1=55 wall3=70 cost=24
y=15 1397781 minexcess=0 at wall1=53 wall3=68 cost=25
start 42 63 cap 5 endgap>=20:
y=17 2102130 minexcess=6 at wall1=44 wall3=69 cost=29
y=18 5343302 minexcess=6 at wall1=42 wall3=67 cost=28
y=19 3902785 minexcess=6 at wall1=40 wall3=70 cost=32
y=20 8875269 minexcess=6 at wall1=38 wall3=68 cost=31
y=21 8110699 minexcess=6 at wall1=36 wall3=71 cost=35
start 44 70 cap 5 endgap>=25:
y=17 1387283 minexcess=14 at wall1=44 wall3=69 cost=30
y=18 3735714 minexcess=14 at wall1=42 wall3=67 cost=29
y=19 2626299 minexcess=13 at wall1=45 wall3=70 cost=32
y=20 7623965 minexcess=13 at wall1=43 wall3=68 cost=31
y=21 5798069 minexcess=13 at wall1=41 wall3=71 cost=35
      03:06 50655340 ./code/exist 34 51 7200
````

### TOOL CALL Bash  2027-01-01T07:59:38

````
command:
cd /WORK; python3 - <<'E'
s=open('code/exist.cpp').read()
s=s.replace('int L;U F;','int L,HH,SH;U F;')
s=s.replace('int V=atoi(v[2]);double tl=atof(v[3]);','HH=atoi(v[2]);SH=((atoi(v[3])%L)+L)%L;int V0=atoi(v[4]);int Vmx=atoi(v[5]);double tl=atof(v[6]);')
s=s.replace('F=(1ULL<<L)-1;\n int b0=V/L;','F=(1ULL<<L)-1;double t0=omp_get_wtime();\n for(int V=V0;V<=Vmx;V+=5){ int b0=V/HH;')
s=s.replace('for(int m=0;m<2;m++){U x=m?mirror(a):a,y=m?mirror(b):b;','for(int m=0;m<1;m++){U x=a,y=b;')
s=s.replace(' double t0=omp_get_wtime();size_t mx=0;',' size_t mx=0;')
s=s.replace('t<=L&&!to','t<=HH&&!to').replace('(t*V)/L-vv','(t*V)/HH-vv').replace('if(t==L){ if(b==I[q].first&&cc==I[q].second){','if(t==HH){ if(b==rot(I[q].first,SH)&&cc==rot(I[q].second,SH)){')
s=s.replace('int v){ if(occ','int v){ if(occ')
i=s.index(' printf("L=%d V<=');
s=s[:i]+' if(best<1000000000||to){printf("L=%d H=%d s=%d Vmin=%d %s maxstates=%zu t=%.1f\\n",L,HH,SH,best,to?"TIMEOUT":"exact",mx,omp_get_wtime()-t0);return 0;} }\n printf("L=%d H=%d s=%d none up to %d t=%.1f\\n",L,HH,SH,Vmx,omp_get_wtime()-t0);}\n'
open('code/tilt.cpp','w').write(s)
E
g++ -O3 -march=native -fopenmp -o code/tilt code/tilt.cpp 2>&1 | head; OMP_NUM_THREADS=1 ./code/tilt 24 24 0 6 60 60; OMP_NUM_THREADS=1 ./code/tilt 24 12 12 3 40 30
cat > work/tilts.py <<'E'
import subprocess,sys,itertools
from multiprocessing import Pool
jobs=[]
for H in range(6,31):
  for a in range(-4,2*H+1):
    for c in range((H+1)//2,40):
      if (2*H-a-2)%5 or (c+2*H-1)%5: continue
      L=a+c
      if 14<=L<=int(sys.argv[1]): jobs.append((L,H,c,a))
def f(j):
  L,H,c,a=j; V=H+c-1; v0=(L*H)%5
  o=subprocess.run(['./code/tilt',str(L),str(H),str(c),str(v0),str(V),sys.argv[2]],capture_output=True,text=True,env={'OMP_NUM_THREADS':'1'}).stdout
  import re
  m=re.search(r'Vmin=(\d+) (\w+)',o)
  return j,V,(int(m.group(1)) if m else None),(m.group(2) if m else '-')
with Pool(4) as p:
  R=p.map(f,jobs,chunksize=1)
for (L,H,c,a),V,v,s in R:
  print(L,H,"u=(%d,%d) v=(%d,%d)"%(-a,H,c,H),"V0",V,"Vmin",v,"g",None if v is None else (V-v)/5,s)
E
timeout 110 python3 work/tilts.py 19 20 > runs/tilts19.log; awk '{print $NF,$(NF-1)}' runs/tilts19.log | sort | uniq -c; tail -1 runs/exist_34_51.log

description:
Compute crossing gains on tilted tori
````

### TOOL RESULT  2027-01-01T08:00:19

````
L=24 H=24 s=0 Vmin=36 exact maxstates=970967 t=35.9
L=24 H=12 s=12 Vmin=18 exact maxstates=8987 t=0.1
     20 exact 0.0
     30 exact 1.0
     35 exact 2.0
     25 exact 3.0
     11 exact 4.0
      1 exact 5.0
````

### TOOL CALL Bash  2027-01-01T08:00:24

````
command:
cd /WORK; for L in 17 18 19; do echo "L=$L"; awk -v L=$L '$1==L{print "H"$2,$3,$4,"V0="$6,"V="$8,"g="$10}' runs/tilts19.log | sort -t= -k2,2 | awk '{k=$2" "; a[NR]=$0} END{for(i=1;i<=NR;i++)print a[i]}' | paste - - - | head -18; done

description:
Tabulate crossing gains by torus
````

### TOOL RESULT  2027-01-01T08:00:24

````
L=17
L=18
L=19
H14 u=(-1,14) v=(18,14) V0=31 V=26 g=1.0	H19 u=(-1,19) v=(18,19) V0=36 V=26 g=2.0	H24 u=(-1,24) v=(18,24) V0=41 V=31 g=2.0
H29 u=(-1,29) v=(18,29) V0=46 V=31 g=3.0	H9 u=(-1,9) v=(18,9) V0=26 V=16 g=2.0	H11 u=(-10,11) v=(9,11) V0=19 V=19 g=0.0
H16 u=(-10,16) v=(9,16) V0=24 V=24 g=0.0	H6 u=(-10,6) v=(9,6) V0=14 V=14 g=0.0	H14 u=(-11,14) v=(8,14) V0=21 V=16 g=1.0
H9 u=(-11,9) v=(8,9) V0=16 V=16 g=0.0	H12 u=(-12,12) v=(7,12) V0=18 V=18 g=0.0	H7 u=(-12,7) v=(7,7) V0=13 V=13 g=0.0
H10 u=(-13,10) v=(6,10) V0=15 V=15 g=0.0	H8 u=(-14,8) v=(5,8) V0=12 V=12 g=0.0	H12 u=(-2,12) v=(17,12) V0=28 V=13 g=3.0
H17 u=(-2,17) v=(17,17) V0=33 V=18 g=3.0	H22 u=(-2,22) v=(17,22) V0=38 V=23 g=3.0	H27 u=(-2,27) v=(17,27) V0=43 V=28 g=3.0
H7 u=(-2,7) v=(17,7) V0=23 V=13 g=2.0	H10 u=(-3,10) v=(16,10) V0=25 V=20 g=1.0	H15 u=(-3,15) v=(16,15) V0=30 V=25 g=1.0
H20 u=(-3,20) v=(16,20) V0=35 V=30 g=1.0	H25 u=(-3,25) v=(16,25) V0=40 V=30 g=2.0	H30 u=(-3,30) v=(16,30) V0=45 V=35 g=2.0
H13 u=(-4,13) v=(15,13) V0=27 V=17 g=2.0	H18 u=(-4,18) v=(15,18) V0=32 V=22 g=2.0	H23 u=(-4,23) v=(15,23) V0=37 V=27 g=2.0
H28 u=(-4,28) v=(15,28) V0=42 V=32 g=2.0	H8 u=(-4,8) v=(15,8) V0=22 V=12 g=2.0	H11 u=(-5,11) v=(14,11) V0=24 V=19 g=1.0
H16 u=(-5,16) v=(14,16) V0=29 V=24 g=1.0	H21 u=(-5,21) v=(14,21) V0=34 V=24 g=2.0	H26 u=(-5,26) v=(14,26) V0=39 V=29 g=2.0
H6 u=(-5,6) v=(14,6) V0=19 V=14 g=1.0	H14 u=(-6,14) v=(13,14) V0=26 V=21 g=1.0	H19 u=(-6,19) v=(13,19) V0=31 V=26 g=1.0
H24 u=(-6,24) v=(13,24) V0=36 V=26 g=2.0	H9 u=(-6,9) v=(13,9) V0=21 V=16 g=1.0	H12 u=(-7,12) v=(12,12) V0=23 V=18 g=1.0
H17 u=(-7,17) v=(12,17) V0=28 V=23 g=1.0	H22 u=(-7,22) v=(12,22) V0=33 V=28 g=1.0	H7 u=(-7,7) v=(12,7) V0=18 V=13 g=1.0
H10 u=(-8,10) v=(11,10) V0=20 V=15 g=1.0	H15 u=(-8,15) v=(11,15) V0=25 V=25 g=0.0	H20 u=(-8,20) v=(11,20) V0=30 V=30 g=0.0
H13 u=(-9,13) v=(10,13) V0=22 V=22 g=0.0	H18 u=(-9,18) v=(10,18) V0=27 V=27 g=0.0	H8 u=(-9,8) v=(10,8) V0=17 V=17 g=0.0
H11 u=(0,11) v=(19,11) V0=29 V=19 g=2.0	H16 u=(0,16) v=(19,16) V0=34 V=24 g=2.0	H21 u=(0,21) v=(19,21) V0=39 V=29 g=2.0
H26 u=(0,26) v=(19,26) V0=44 V=29 g=3.0	H6 u=(0,6) v=(19,6) V0=24 V=19 g=1.0	H13 u=(1,13) v=(20,13) V0=32 V=12 g=4.0
````

### TOOL CALL Bash  2027-01-01T08:00:36

````
command:
cd /WORK; (OMP_NUM_THREADS=1 nohup ./code/tilt 34 17 17 18 23 3000 > runs/tilt_34_17_17.log 2>&1 &)
cat > work/lead.py <<'E'
# leading cost (LP) of best network found so far for tilted tori vs Vmin: use 2- and 4-vertex maps with general periods
import sys
E
cat runs/exist_34_51.log; ps -o etime,rss,args -C exist | tail -1; grep -c . runs/tilts19.log

description:
Start the single-crossing test for k=17
````

### TOOL RESULT  2027-01-01T08:00:37

````
04:45 69656248 ./code/exist 34 51 7200
122
````

### TOOL CALL Bash  2027-01-01T08:01:02

````
command:
cd /WORK; OMP_NUM_THREADS=1 ./code/tilt 14 7 7 3 30 30; cat runs/tilt_34_17_17.log runs/exist_34_51.log; ps -o etime,rss,args -C tilt | tail -1
cat >> notes.md <<'E'
- 10:05 tilt.cpp = periods (L,0),(s,H). Single-crossing torus T(k)=<(2k,0),(k,k)>, k=2 mod 5: V = 2k-1-5g. T(12)=18 (g=1; L=24 optimum is its double cover).
  Theory: + and - regions carry heights h in Z^2; ++ shifts |t|<=2, +- shifts t in {+-e1,+-e2} (cost max(|a|,|b|)=max det(t,w)). Junction constant = -area(height polygon) - 5 g,
  g = (#D_- minus #D_+ points) of an M polygon. T(17): g=2 would give V=23 and L=34 V=46.
E

description:
Check the k=7 and k=17 crossing tests
````

### TOOL RESULT  2027-01-01T08:01:02

````
L=14 H=7 s=7 Vmin=13 exact maxstates=703 t=0.0
L=34 H=17 s=17 none up to 23 t=0.9
    ELAPSED   RSS COMMAND
````

### TOOL CALL Bash  2027-01-01T08:01:07

````
command:
cd /WORK; (timeout 100 ./code/tilt 34 17 17 28 28 90; ) & (OMP_NUM_THREADS=1 timeout 100 ./code/tilt 44 22 22 28 33 95) & (OMP_NUM_THREADS=1 timeout 100 ./code/tilt 24 12 12 13 13 90)& wait; cat runs/exist_34_51.log

description:
Test larger single-crossing tori
````

### TOOL RESULT  2027-01-01T08:02:44

````
L=24 H=12 s=12 none up to 13 t=0.0
L=34 H=17 s=17 Vmin=28 exact maxstates=2307227 t=38.4
[1]   Done                    ( timeout 100 ./code/tilt 34 17 17 28 28 90 )
[3]+  Done                    ( OMP_NUM_THREADS=1 timeout 100 ./code/tilt 24 12 12 13 13 90 )
L=44 H=22 s=22 Vmin=1000000000 TIMEOUT maxstates=10996729 t=97.1
[2]+  Done                    ( OMP_NUM_THREADS=1 timeout 100 ./code/tilt 44 22 22 28 33 95 )
````

### TOOL CALL Bash  2027-01-01T08:02:55

````
command:
cd /WORK; (OMP_NUM_THREADS=3 setsid nohup ./code/tilt 44 22 22 33 38 3600 > runs/tilt_44_22_22.log 2>&1 &)
cat > work/tilts2.py <<'E'
import subprocess,sys,re
from multiprocessing import Pool
jobs=[]
for H in range(8,24):
  for a in range(0,2*H+1):
    for c in range((H+1)//2,2*H+1):
      if (2*H-a-2)%5 or (c+2*H-1)%5: continue
      L=a+c
      if int(sys.argv[1])<=L<=int(sys.argv[2]) and .5<=a/H<=1.4 and .8<=c/H<=1.7: jobs.append((L*H,L,H,c,a))
jobs.sort()
def f(j):
  _,L,H,c,a=j; V=H+c-1
  o=subprocess.run(['./code/tilt',str(L),str(H),str(c),str((L*H)%5),str(V),sys.argv[3]],capture_output=True,text=True,env={'OMP_NUM_THREADS':'1'}).stdout
  m=re.search(r'Vmin=(\d+) (\w+)',o)
  r="%d %d u=(%d,%d) v=(%d,%d) V0 %d Vmin %s g %s %s"%(L,H,-a,H,c,H,V,m and m.group(1),m and (V-int(m.group(1)))/5,m and m.group(2))
  print(r,flush=True)
with Pool(8) as p: p.map(f,jobs,chunksize=1)
E
timeout 115 python3 work/tilts2.py 20 30 25 > runs/tilts30.log; sort -n runs/tilts30.log | awk '{print $1,$2,$3,$4,"V0",$6,"V",$8,"g",$10,$11}' | paste - - | head -40; cat runs/exist_34_51.log

description:
Gains on balanced single-crossing tori
````

### TOOL RESULT  2027-01-01T08:03:26

````
24 10 u=(-13,10) v=(11,10) V0 20 V 15 g 1.0 exact	24 10 u=(-8,10) v=(16,10) V0 25 V 20 g 1.0 exact
24 11 u=(-10,11) v=(14,11) V0 24 V 19 g 1.0 exact	24 11 u=(-15,11) v=(9,11) V0 19 V 19 g 0.0 exact
24 12 u=(-12,12) v=(12,12) V0 23 V 18 g 1.0 exact	24 12 u=(-7,12) v=(17,12) V0 28 V 18 g 2.0 exact
24 13 u=(-9,13) v=(15,13) V0 27 V 22 g 1.0 exact	24 14 u=(-11,14) v=(13,14) V0 26 V 21 g 1.0 exact
24 15 u=(-8,15) v=(16,15) V0 30 V 25 g 1.0 exact	24 16 u=(-10,16) v=(14,16) V0 29 V 24 g 1.0 exact
24 18 u=(-9,18) v=(15,18) V0 32 V 27 g 1.0 exact	24 9 u=(-11,9) v=(13,9) V0 21 V 21 g 0.0 exact
29 10 u=(-13,10) v=(16,10) V0 25 V 20 g 1.0 exact	29 11 u=(-15,11) v=(14,11) V0 24 V 24 g 0.0 exact
29 12 u=(-12,12) v=(17,12) V0 28 V 23 g 1.0 exact	29 13 u=(-14,13) v=(15,13) V0 27 V 22 g 1.0 exact
29 13 u=(-9,13) v=(20,13) V0 32 V 22 g 2.0 exact	29 14 u=(-11,14) v=(18,14) V0 31 V 26 g 1.0 exact
29 14 u=(-16,14) v=(13,14) V0 26 V 21 g 1.0 exact	29 15 u=(-13,15) v=(16,15) V0 30 V 25 g 1.0 exact
29 15 u=(-8,15) v=(21,15) V0 35 V 30 g 1.0 TIMEOUT	29 16 u=(-10,16) v=(19,16) V0 34 V 29 g 1.0 TIMEOUT
29 16 u=(-15,16) v=(14,16) V0 29 V 24 g 1.0 exact	29 17 u=(-12,17) v=(17,17) V0 33 V 28 g 1.0 exact
29 18 u=(-14,18) v=(15,18) V0 32 V 27 g 1.0 exact	29 18 u=(-9,18) v=(20,18) V0 37 V 27 g 2.0 exact
29 19 u=(-11,19) v=(18,19) V0 36 V 31 g 1.0 TIMEOUT	29 20 u=(-13,20) v=(16,20) V0 35 V 30 g 1.0 exact
````

### TOOL CALL Bash  2027-01-01T08:03:41

````
command:
cd /WORK; python3 - <<'E'
s=open('work/net.py').read()
s=s.replace("nV=int(sys.argv[1]); r=int(sys.argv[2]); B=int(sys.argv[3])","nV=int(sys.argv[1]); B=int(sys.argv[2]); UV=None")
s=s.replace("m,al,face,F,h,chis,cs=task","m,al,face,F,h,chis,cs,UV=task\n    PU=np.array([[UV[0],UV[2]],[UV[1],UV[3]]]);hr=PU@h")
s=s.replace("cl=cs[fl]+r*(ol[0]+2*chi*ol[1]);cr=cs[fr]+r*(orr[0]+2*chi*orr[1])","ol=PU@ol;orr=PU@orr;cl=cs[fl]+(ol[0]+2*chi*ol[1]);cr=cs[fr]+(orr[0]+2*chi*orr[1])")
s=s.replace("-(p*h[0,k]+q*h[1,k])","-(p*hr[0,k]+q*hr[1,k])").replace("[(-20,20)]","[(-200,200)]").replace("h[:,k]-P[d//3],4","hr[:,k]-P[d//3],3")
i=s.index('if __name__')
s=s[:i]+'''if __name__=="__main__":
    ms=maps();base=[]
    SL=[np.array([[a,b],[c,d]]) for a in range(-B,B+1) for b in range(-B,B+1) for c in range(-B,B+1) for d in range(-B,B+1) if abs(a*d-b*c)==1]
    for m,al,face,F in ms:
        M=cocycles(m,face,F)
        def area(h):
            rng=np.random.RandomState(1);P=rng.rand(nV,2)*.1;tot=0
            hd={}
            for k,(a,b) in enumerate(m): hd[a]=h[:,k];hd[b]=-h[:,k]
            for f in range(F):
                d=[x for x in face if face[x]==f][0];x=d;o=np.zeros(2);pts=[]
                while True:
                    pts.append(P[x//3]+o);o=o+hd[x];y=al[x];x=3*(y//3)+(y%3-1)%3
                    if x==d:break
                pts=np.array(pts);q=np.roll(pts,-1,0);tot+=0.5*(pts[:,0]*q[:,1]-pts[:,1]*q[:,0]).sum()
            return tot
        for S in SL:
            h=S@M
            if area(h)<0.5: continue
            for chis in itertools.product([1,-1],repeat=F):
                seen=set();fr=[]
                for f in range(F):
                    if chis[f] in seen: fr.append(range(5))
                    else: fr.append([0]);seen.add(chis[f])
                for cs in itertools.product(*fr): base.append((m,al,face,F,h,chis,cs))
    with Pool(8) as p:
        for a in sys.argv[3:]:
            UV=tuple(int(x) for x in a.split(","))
            R=[x for x in p.map(solve,[t+(UV,) for t in base],chunksize=40) if x]
            R.sort(key=lambda z:z[0]);print(a,"lead",R[0][0],[(e[0],e[1],e[2]) for e in R[0][1] if e[2]>0][:6],flush=True)
'''
open('work/netuv.py','w').write(s)
E
export OMP_NUM_THREADS=1; PY=/PYTHON/bin/python3; timeout 110 $PY -I work/netuv.py 4 1 24,0,0,24 -12,12,12,12 -7,12,17,12 -9,13,20,13 -9,18,20,18 -6,19,13,19 2>&1 | sed 's/np.float64(\([-0-9.]*\))/\1/g' | cut -c1-330; cat runs/exist_34_51.log

description:
LP leading cost for tilted tori
````

### TOOL RESULT  2027-01-01T08:03:43

````
24,0,0,24 lead 48.0 [('+3', (-31.2, -2.4), 28.8), ('+2', (7.2, 2.4), 4.8), ('+1', (7.2, -21.6), 14.4)]
-12,12,12,12 lead 24.0 [('+1', (7.2, -21.6), 14.4), ('+3', (4.8, 9.6), 4.8), ('+3', (-7.2, -2.4), 4.8)]
-7,12,17,12 lead 24.0 [('+1', (2.4, -7.2), 4.8), ('+2', (21.6, 7.2), 14.4), ('+4', (4.6, -4.8), 4.8)]
-9,13,20,13 lead 18.0 [('-1', (-9.0, 13.0), 18.0)]
-9,18,20,18 lead 18.0 [('-1', (-9.0, 18.0), 18.0)]
-6,19,13,19 lead 19.0 [('-4', (-13.0, -19.0), 19.0)]
````

### TOOL CALL Bash  2027-01-01T08:06:04

````
command:
cd /WORK; cat >> notes.md <<'E'
- 10:30 (wall-clock see log) balanced tilted tori: g=1 always (<=k=17). => r=4 V_min=2L-12 (M0, max entropy) => no spike => truth is very likely YES, but the r=2,3,4
  top window needs a sharp classification (v*=5/3,5/3,2; for r=4 also entropy maximum at constant precision). Not provable by soft argument.
- PLAN FOR RIGOROUS PARTIAL: (A) all L: p <= pmax - C0 L/log L, C0 absolute. (B) L=0,1 mod 5: all p. Proof: dense swap (covered patch), no-spike via jammed clusters.
E
date -u; cat runs/exist_34_51.log runs/tilt_44_22_22.log; ps -o etime,rss,args -C exist,tilt | tail -2

description:
Record status and check long runs
````

### TOOL RESULT  2027-01-01T08:06:05

````
Fri Jan  1 08:06:04 UTC 2027
      10:13 93017600 ./code/exist 34 51 7200
      03:10 6033672 ./code/tilt 44 22 22 33 38 3600
````

### TOOL CALL Bash  2027-01-01T08:07:13

````
command:
cd /WORK; cat >> notes.md <<'E'
- 08:10 UTC (real clock). Idea for r=2,3: PROBE GRAPH dual certificate. Graph G on torus with vertices x_k, edges e_i (vectors), weights rho_i(type);
  sum_i |det(e_i,w)| rho_i(type) <= tau_type(w) for all w; then V >= L^2 * min_labelings sum_i d_i(labels). Average over translations.
E
cat > work/probe.py <<'E'
import sys,random,time,numpy as np
from math import gcd
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from multiprocessing import Pool
def forms(j,chi):
    f=[(0,1),(2,0),(-1,-1)]
    g={1:f,2:[(-q,p) for p,q in f],4:[(-p,-q) for p,q in f],3:[(q,-p) for p,q in f]}[j]
    return [(-p,q) for p,q in g] if chi<0 else g
PM=[(1,0),(-1,0),(0,1),(0,-1)]
types=[(c,j) for c in(1,-1) for j in range(1,5)]+['pm','mp']
FT={t:(PM if isinstance(t,str) else forms(t[1],t[0])) for t in types}
def tau(t,w): return max(p*w[0]+q*w[1] for p,q in FT[t])
def opp(t): return {'pm':'mp','mp':'pm'}[t] if isinstance(t,str) else (t[0],5-t[1])
R0=[]
for v in [(-2,1),(1,2),(1,-3),(1,1),(1,0)]:
    for m in (1,-1):
        x=(v[0]*m,v[1])
        for k in range(4): R0.append(x);x=(-x[1],x[0])
R0=list(dict.fromkeys(R0))
LAB=[(c,l) for c in(1,-1) for l in range(5)]
TI={t:i for i,t in enumerate(types)}
def solve(r,pos,edges,full=False,nopm=False):
    # edges: (u,v,(m,n)) from pos[u] to pos[v]+(m,n)
    vec=[np.array(pos[v])+np.array(mn)-np.array(pos[u]) for u,v,mn in edges]
    nE=len(edges);nv=nE*(10+20)+1
    rho=lambda i,t:i*30+TI[t]
    D=lambda i,l,l2:i*30+10+(0 if l[0]>0 else 10)+(0 if l2[0]>0 else 5)+(l2[1]-l[1])%5 # d_i(l,l2), translation: for chirality change, all offsets separate though equal
    I=[];J=[];X=[];b=[];k=0
    def le(row,rhs):
        nonlocal k
        for j,x in row: I.append(k);J.append(j);X.append(x)
        b.append(rhs);k+=1
    rays=R0+[tuple(e) for e in vec]+[tuple(-e) for e in vec]
    for t in types:
        for w in rays:
            row=[]
            for i,e in enumerate(vec):
                x=e[0]*w[1]-e[1]*w[0]
                if x>1e-12: row.append((rho(i,t),x))
                elif x<-1e-12: row.append((rho(i,opp(t)),-x))
            le(row,tau(t,w))
    for i in range(nE):
        for base in ((1,0),(-1,0)):
            le([(D(i,base,base),1)],0)
            for l in LAB:
                for j in range(1,5): le([(D(i,base,(l[0],(l[1]+j)%5)),1),(D(i,base,l),-1),(rho(i,(l[0],j)),-1)],0)
                for c2 in range(5): le([(D(i,base,(-l[0],c2)),1),(D(i,base,l),-1),(rho(i,'pm' if l[0]>0 else 'mp'),-1)],0)
    import itertools
    nV=len(pos)
    for labs in itertools.product(LAB,repeat=nV-1):
        for base in ((1,0),(-1,0)):
            L=(base,)+labs;row=[(nv-1,1)];acc={}
            for i,(u,v,(m,n)) in enumerate(edges):
                l2=(L[v][0],(L[v][1]+r*(m+2*L[v][0]*n))%5)
                q=D(i,L[u],l2);acc[q]=acc.get(q,0)-1
            le(row+list(acc.items()),0)
    c=np.zeros(nv);c[-1]=-1
    A=csr_matrix((X,(I,J)),shape=(k,nv))
    s=linprog(c,A_ub=A,b_ub=b,bounds=[(None,None) if (q%30)>=10 or q==nv-1 else (0,None) for q in range(nv)],method='highs')
    return (-s.fun,s.x) if full else -s.fun
THETA=[(0,1,(0,0)),(0,1,(1,0)),(0,1,(0,1))]
def run(a):
    seed,r,T,E=a;rnd=random.Random(seed);t0=time.time()
    nV=max(max(e[:2]) for e in E)+1
    best=(-1,None)
    while time.time()-t0<T:
        pos=[(0,0)]+[(rnd.uniform(-2,2),rnd.uniform(-2,2)) for _ in range(nV-1)];cur=solve(r,pos,E);st=.5
        while st>.003 and time.time()-t0<T:
            q=[(0,0)]+[(x+rnd.gauss(0,st),y+rnd.gauss(0,st)) for x,y in pos[1:]];v=solve(r,q,E)
            if v>cur+1e-9: cur,pos=v,q;st*=1.5
            else: st*=.85
        if cur>best[0]: best=(cur,pos)
    return best
if __name__=="__main__":
    r=int(sys.argv[1]);T=float(sys.argv[2]);NP=int(sys.argv[3])
    with Pool(NP) as p: R=p.map(run,[(s,r,T,THETA) for s in range(NP)])
    R.sort(key=lambda x:-x[0]);print("theta r",r,[(round(x[0],5),[tuple(round(c,4) for c in q) for q in x[1]]) for x in R[:3]])
E
PY=/PYTHON/bin/python3; (for r in 1 2 3 4; do OMP_NUM_THREADS=1 timeout 100 $PY -I work/probe.py $r 50 2 & done; wait); tail -2 runs/exist_34_51.log runs/tilt_44_22_22.log

description:
Test probe-graph lower bounds numerically
````

### TOOL RESULT  2027-01-01T08:08:04

````
Exit code 1
theta r 1 [(1.0, [(0, 0), (-0.1107, -0.7882)]), (1.0, [(0, 0), (0.0612, -0.127)])]
theta r 4 [(1.17556, [(0, 0), (-0.2499, -0.2499)]), (1.17553, [(0, 0), (-0.2498, -0.2502)])]
theta r 2 [(1.47337, [(0, 0), (0.0001, -0.0)]), (1.47321, [(0, 0), (0.0001, 0.0002)])]
theta r 3 [(0.92173, [(0, 0), (-0.3131, -0.3131)]), (0.92173, [(0, 0), (-0.3107, -0.3107)])]
tail: option used in invalid context -- 2
````

### TOOL CALL Bash  2027-01-01T08:14:49

````
command:
cd /WORK; for p in $(ps -eo pid,args | grep -E "^ *[0-9]+ \./code/(exist 34 51|tilt 44 22)" | awk '{print $1}'); do kill $p; done; date -u
python3 -I /TOOLS/list_issues.py PC-3781 | tail -3
cat >> notes.md <<'E'
## FINAL PLAN (08:20 UTC): rigorous partial theorem
Thm: L>=L0(mu). Set K_L of levels (only depends on L,mu), |K_L|<=K(mu), inside last C0 L/log L levels, empty if 5|L: |E_{p+1}-E_p-(E_1-E_0)|<=J e^{-cL} for p not in K_L.
Lemmas: 1 multiplicity 2^24 (from #7460). 2 rigidity box m: centres in Lambda_{m-4}=phase. 3 swap with J=5 cells in a row. 4 fill lemma (hull, outer boundary connected
via Mayer-Vietoris). 5 clusters U+Lambda_8; small if in box side L/4; hull with exactly 5 vacancies => A_p part <= C1 L^2 A_{p+1}; others: comps <= s/2+100V/L.
6 no spike for C0L/log L<=s, V<=eps0 L^2; entropy of top window <= C7 L => #spikes(>eta L)<=2C7/eta. 7 covered ball radius eps1 L has prob >= e^{-C eps1^2 L}.
8 slope = nu_psi(x) local, same for all nonspike p (5 not| L: phase unique for given occupied set). 9 second difference (dense and dilute patches).
OPEN: spikes for L=1,2,3,4 mod 5 (numerics: networks v*=1,5/3,5/3,2; rigid, rigid, rigid, r=4 entropic M0).
E
sed -n 1,20p out/sources.md

description:
Stop my long runs, recheck issues, save the plan
````

### TOOL RESULT  2027-01-01T08:14:50

````
Fri Jan  1 08:14:49 UTC 2027
  Result: I bound the deviation from the prescribed affine spectrum by $`C J\exp(-c_\mu L)`$ simultaneously up to this threshold. The proof uses a uniform $`2^{24}`$ bound on covering multiplicities and a local repacking argument costing the exponential of a perimeter times a logarithm. The number of uncontrolled levels is subextensive. 

2 issue(s) name PC-3781
# Sources opened
- https://arxiv.org/abs/2601.14206 "Locality forces equal energy spacing of quantum many-body scar towers" (2026). Read: abstract, Section II,
  Section IV (Theorem 3, Corollary 2, Propositions 6 to 9), Section V.3. Taken: tower definition, strict-range theorem, open question.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/7460 and its proof at
  https://github.com/QingyunQian/OpenProblemHunter/blob/d99625f8162baf84b1678aa899a1a64433085810/problems/PC-003781-result/proof.md (Q. Qian, 2026-12-25).
  Read: the full proof. Taken: exponential bound for all levels with at least C L log L uncovered sites, and the multiplicity bound 2^24.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/14006 and
  https://github.com/fykuang02/open-problem/blob/fd0c1a671bfab037c00bfd9dfadb6251afcdcff3/problems/PC-3781/README.md (F.-Y. Kuang, 2026-12-29).
  Read: the full text. Taken: all levels when each term acts on at most c L^(3/2)/sqrt(log L) sites.
- https://arxiv.org/abs/1909.11648 (Mazel, Stuhl, Suhov). Read: abstract and Section 3.3. Taken: Lemma 3.8, a Peierls bound for defects at non-sliding D.
- https://arxiv.org/abs/2011.14156 (Mazel, Stuhl, Suhov). Read: abstract and the list of sliding values on the square lattice.
````

### TOOL CALL Bash  2027-01-01T08:16:13

````
command:
cd /WORK; wc notes.md; grep -n '^#' notes.md; tail -5 runs/exist_34_51.log runs/tilt_44_22_22.log 2>/dev/null | cut -c1-200; wc dl/qian/proof.md dl/gh/k3781.md; python3 -I -c "
import json;d=json.load(open('input/problem.json'));print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in d.items()})"

description:
Inspect notes headings, run logs and problem fields
````

### TOOL RESULT  2027-01-01T08:16:13

````
42  936 5826 notes.md
1:# Notes (PC-3781)
36:## FINAL PLAN (08:20 UTC): rigorous partial theorem
   94  1209  7974 dl/qian/proof.md
   63   619  4370 dl/gh/k3781.md
  157  1828 12344 total
{'id': 'PC-003781', 'no': 3781, 'title': 'Asymptotic equal spacing of the nearest-neighbor cluster scar tower in quasilocal square lattices', 'summary': 'Do the energy levels of a tower of many-body scar states on a square lattice become equally spaced as the lattice grows?', 'statement': 'On an L×L square qubit lattice with periodic boundaries, let Q⁺=∑ᵢ ∏_{j∈B_i(1)} σⱼ⁺, where B_i(1) consists of site i and its four nearest neighbors. Start from the all-zero product state and let |Qᵖ⟩ be the normalized nonzero vectors proportional to (Q⁺)ᵖ|0⟩^⊗(L²). This regular-graph tower is covere', 'field': 'quantum_physics', 'sub': 'quantum-dynamics-and-chaos', 'also': ['condensed_matter', 'mathematical_physics'], 'tags': ['quantum many-body scars', 'quasilocal Hamiltonians', 'equal energy spacing', 'quasi-adiabatic continuation', 'Dicke states'], 'type': 'conjecture', 'status': 'open', 'recently_solved': False, 'year': 2026, 'evidence': 'E1', 'tier': 'open_problem', 'checked': '2026-12-01', 'sources': [{'title': 'Locality forces equal energy spacing of quantum many-body scar towers', 'venue': 'arXiv preprint', 'year': 2026, 'url': 'https://arxiv.org/abs/2601.14206', 'role': 'posed'}], 'verification': 'expert', 'difficulty': 2, 'importance': 1, 'entry_point': 'Bound the energy-spacing deviation for the nearest-neighbor cluster scar tower under exponentially decaying interactions.', 'importance_why': 'An answer would show whether quasilocal interactions force exact equal spacing of scar towers or allow persistent nonlinearity.'}
````

### TOOL CALL Bash  2027-01-01T08:16:13

````
command:
cd /WORK; cut -c1-1500 dl/qian/proof.md | sed -n 1,140p

description:
Reread the earlier proof for reusable lemmas
````

### TOOL RESULT  2027-01-01T08:16:13

````
# Exponential spacing accuracy through all but O(L log L) levels of the square-lattice cross tower

A uniform bound for the entire range with at least $`C_\mu L\log L`$ uncovered sites, including densities approaching close packing.

I bound the deviation from the prescribed affine spectrum by $`C J\exp(-c_\mu L)`$ simultaneously up to this threshold. The proof uses a uniform $`2^{24}`$ bound on covering multiplicities and a local repacking argument costing the exponential of a perimeter times a logarithm. The number of uncontrolled levels is subextensive.

## Statement and normalization

Write $`V=L^2`$, $`h_p=V-5p`$ and $`W_p=(Q^+)^p|0\rangle/p!`$. For fixed $`\mu>0`$ there are $`C_\mu,c_\mu>0`$ such that for all sufficiently large $`L`$,

```math
\max_{p:\ W_p\ne0,\ h_p\ge C_\mu L\log L}
|E_p-E_0-p(E_1-E_0)|\le J e^{-c_\mu L}.
```

No translation invariance of $`H`$ or restriction on the cardinalities of its supports is needed. By deleting tiles the nonempty levels form an interval. Its length is of order $`V`$, by taking centers of one color $`x+2y\bmod 5`$ away from a one-site boundary strip. At most $`O_\mu(L\log L)`$ levels are left out.

A packing is a set of centers with disjoint crosses. Its occupied set gives a computational word. Every packing contributes once to $`W_p`$, including multiple packings yielding the same word. Let $`A_p`$ count the packings.

## A uniform multiplicity lemma

Let $`X,Y`$ be the commuting unit shifts. Put $`F=1+X+X^{-1}+Y+Y^{-1}`$. Two indicator vectors of centers giving the same occupied set have difference $`z`$ with entries $`0,\pm1`$ and $`Fz=0`$. Reduce $`F^7z=0`$ modulo seven. Frobenius implies

```math
(1+X^7+X^{-7}+Y^7+Y^{-7})z=0\pmod 7 .
```

Each entry has magnitude at most five, hence the equality holds over the integers. In a common Fourier mode put $`s=x+x^{-1}`$ and $`t=y+y^{-1}`$ for the shift eigenvalues. We need $`t=-1-s`$ and

```math
1+D_7(s)+D_7(-1-s)=0,\qquad D_j(x+x^{-1})=x^j+x^{-j}.
```

The recursion $`D_{j+1}=sD_j-D_{j-1}`$ gives degree six and leading coefficient $`-7`$ for the eliminant. There are at most six choices for $`s`$ and at most two each for $`x,y`$. All differences lie in a common subspace of dimension at most 24. Some at most 24 coordinate projections are jointly injective on this subspace by row rank. A binary vector in a translate is determined by these bits. Thus

```math
A_p\le\|W_p\|^2\le 2^{24}A_p .
```

The same multiplicity bound applies to any proposed set of covered cells on the full torus, including a subset covered by deleted tiles alone.

## Two islands by local repacking

Fix $`p\ge2`$ in the stated range. Choose $`q`$ among $`p-2,p-1,p`$ maximizing $`A_q`$. Write $`h=h_p`$ and let $`R`$ be the least power of two at least $`400V/h`$. It is at most $`800V/h`$, hence less than $`L/16`$ for large $`L`$ in the range considered. We prove that for a fixed pair of centers at graph distance at least $`L/3`$, the number $`M`$ of exterior packings of $`p-2`$ crosses leaving both centered five-by-five boxes empty satisfies

```math
M\ge A_q\exp[-C(\log L+R\log(R+1))]
```

with an absolute $`C`$.

Start from any packing counted in $`A_q`$. A translated square of side $`R`$ has at least $`400R`$ holes by averaging since $`h_q\ge h`$. Descend through dyadic children whenever a child of side $`r'`$ has at least $`400r'`$ holes. The final square $`S`$ of side $`r`$ has between $`400r`$ and $`800r`$ holes, since none of its four children qualifies. In particular $`r\ge400`$.

Center the first box at a middle site of $`S`$, the other a horizontal shift of $`\lfloor L/2\rfloor`$ away. Delete every tile meeting $`S`$ or the second box. The number $`D`$ deleted satisfies

```math
D\le (r^2-400r)/5+4r+49.
```

Indeed tiles contained in the square consume five covered sites each. A crossing tile meets a boundary cell of the square and tiles are disjoint. The far box costs at most 49 by the enlarged square of possible centers. No positive lower bound on $`D`$
[... 3970 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T08:22:49

````
command:
cd /WORK; cat > work/rigid.py <<'E'
import sys,time
# all packings covering Lam_m; collect restrictions of centres to Lam_t
def run(m,limit=10**8):
    M=m+1; W=2*M+3
    idx=lambda x,y:(y+M+1)*W+(x+M+1)
    sites=sorted([(x,y) for x in range(-m,m+1) for y in range(-m,m+1)],key=lambda s:(max(abs(s[0]),abs(s[1])),s))
    T=lambda c:sum(1<<idx(c[0]+a,c[1]+b) for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1)))
    bit={s:1<<idx(*s) for s in sites}
    cov={s:[((s[0]+a,s[1]+b),T((s[0]+a,s[1]+b))) for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1))] for s in sites}
    res={}
    n=0
    def rec(i,occ,cs):
        nonlocal n
        while i<len(sites) and occ&bit[sites[i]]: i+=1
        if i==len(sites):
            n+=1
            for t in (1,2,3): res.setdefault(t,set()).add(tuple(sorted(c for c in cs if max(abs(c[0]),abs(c[1]))<=t)))
            return
        for c,b in cov[sites[i]]:
            if not occ&b: rec(i+1,occ|b,cs+[c])
    rec(0,0,[])
    return n,res
lat=lambda t,e,c:tuple(sorted((x,y) for x in range(-t,t+1) for y in range(-t,t+1) if (x+2*e*y-c)%5==0))
for m in map(int,sys.argv[1:]):
    t0=time.time();n,res=run(m)
    print(m,n,[(t,len(res[t]),res[t]==set(lat(t,e,c) for e in(1,-1) for c in range(5))) for t in res],round(time.time()-t0,1),flush=True)
E
timeout 100 python3 -I work/rigid.py 2 3 4 5; date -u

description:
Exhaustively check rigidity of covered boxes
````

### TOOL RESULT  2027-01-01T08:22:49

````
2 10 [(1, 9, True), (2, 10, True), (3, 10, False)] 0.0
3 10 [(1, 9, True), (2, 10, True), (3, 10, True)] 0.0
4 10 [(1, 9, True), (2, 10, True), (3, 10, True)] 0.0
5 10 [(1, 9, True), (2, 10, True), (3, 10, True)] 0.0
Fri Jan  1 08:22:49 UTC 2027
````

### TOOL CALL Bash  2027-01-01T08:24:48

````
command:
cd /WORK; cat >> notes.md <<'E'
## 08:45 SIMPLIFIED PROOF (supersedes plan above, constants rho=2)
- SWAP IS TRIVIAL: if site x is covered, exactly one centre j in T_x, T_j in D_x = l1-ball radius 2. For any pattern omega on D_x with x in omega:
  <omega|Psi_{p+1} = sum_{j in T_x, T_j in omega} <omega\T_j|Psi_p. No rigidity, works at every density. So second difference
  <= C J L^C e^{-mu d} max(A_q/A_{p+2})^{1/2}, all p. Only the counting ratios A_q/A_{q+1} matter.
- Covering of Lambda_2 (5x5) is already rigid: exactly 10 coverings, all lattice (work/rigid.py). N=U+Lambda_2, link distance 5, Delta=120.
- Fill lemma via outer boundary 4-connected. Small comps have own vacancies in 5Z, nested needs >=8 boxes so >=10. Exactly 5 -> refill, C L^2 preimages.
- Ratios: dilute L^C, C0L/logL<=s: C L^2, all: e^{(4 log(120e)+o(1))L} -> all levels for mu>=24. 5|L: e^{o(L)}.
- Window entropy C7 L -> #spikes <= C7/eta. Bridging of spikes by nu_psi (covered box radius L/(5g), phase unique if 5 does not divide L, count factorises w(zeta)G(xi)).
- L=1 mod 5 would need: near-tight networks have zero entropy (row+column tight). Sketch only, NOT proved, not claimed.
E
sed -n 1,30p out/log.md; ls out; ls runs | head -40; ls code; ps aux | grep -c "code/exist"
python3 -I - <<'E'
lat=lambda e,c,X,Y:frozenset((x,y) for x in X for y in Y if (x+2*e*y-c)%5==0)
for X,Y in((range(5),range(4)),(range(4),range(5))):
    print(len({lat(e,c,X,Y) for e in(1,-1) for c in range(5)}))
E

description:
Save simplified proof to notes and check phase overlaps
````

### TOOL RESULT  2027-01-01T08:24:48

````
# Log (UTC)
- 2026-12-25 03:06 Read the problem entry. The public issue search shows no earlier issue on this problem.
- 2026-12-25 03:07 to 03:11 Read the source paper. Derived a two-patch swap argument. It reduces the question to norm drops between tower states.
- 2026-12-25 03:11 to 03:14 Exact packing counts on tori L = 5 to 18.
- 2026-12-25 03:15 Cylinder walls: minimal cost and entropy. Some minimal walls for L = 1 mod 5 have entropy 0.4812 per row.
- 2026-12-25 03:16 to 03:22 Counts near maximal packing up to L = 26 with a second code. L = 23 at 39 vacancies timed out.
- 2026-12-25 03:23 Printed optimal packings for L = 16, 22, 24. Checked the full-patch swap identity on L = 10 with no violation.
  The forced-tile variant had no test case at that size.
- Dead end: truncation at range R with nilpotent commutators loses exp(C R^2 log L) against exp(-mu R).
- 2026-12-25 03:24 Preparation finished. Decision: attempt a full proof.
- 2027-01-01 07:21 Prior-work search finished. Issue #7460 covers all levels except the top O(L log L). Issue #14006 covers all levels under a bound on support size. The top window for unrestricted supports was not found in any public source.
log.md
sources.md
cross_42_58_5_15.log
cross_42_63_5_20.log
cross_44_70_5_25.log
exist.log
exist_34_51.log
lee.log
pack.log
pack2.log
pdftxt.py
pg_2601.11806.log
pg_2604.11015.log
pg_2610.09662.log
ph_1909.11648.log
ph_2011.14156.log
ph_2611.33987.log
show_13_19.log
show_14_21.log
show_16_16.log
show_22_34.log
show_24_36.log
swap.log
tilt_34_17_17.log
tilt_44_22_22.log
tilts19.log
tilts30.log
top_19_26.log
top_19_31.log
top_19_36.log
top_20_25.log
top_20_30.log
top_21_21.log
top_21_26.log
top_22_34.log
top_22_39.log
top_23_29.log
top_23_34.log
top_23_39.log
top_24_31.log
top_24_36.log
top_24_41.log
cross
cross.cpp
cross2
cross2.cpp
exist
exist.cpp
pack
pack.cpp
show
show.cpp
swap.py
tilt
tilt.cpp
top
top.cpp
wall.py
2
10
10
````

### TOOL CALL Bash  2027-01-01T08:24:57

````
command:
cd /WORK; head -c 900 runs/pack.log; echo; head -c 600 runs/pack2.log; echo; wc -c runs/pack*.log; head -20 runs/show_24_36.log | cut -c1-160; head -5 runs/show_14_21.log| cut -c1-200; head -20 code/pack.cpp; head -4 runs/top_24_41.log | cut -c1-300

description:
Look at existing count data and sample packings
````

### TOOL RESULT  2027-01-01T08:24:57

````
L=5 rows=6 states=21 trans=66 init=5
L=5 pmax=5 N-5pmax=0 top Z (pmax downward): 10 50 200 150 25 1
   log ratios Z_{p-1}/Z_p: 1.61 1.39 -0.29 -1.79 -3.22
L=6 rows=10 states=37 trans=160 init=8
L=6 pmax=6 N-5pmax=6 top Z (pmax downward): 60 1008 2709 1788 414 36 1
   log ratios Z_{p-1}/Z_p: 2.82 0.99 -0.42 -1.46 -2.44 -3.58
L=7 rows=15 states=71 trans=379 init=11
L=7 pmax=8 N-5pmax=9 top Z (pmax downward): 686 11298 42532 55125 29596 7350 882 49
   log ratios Z_{p-1}/Z_p: 2.80 1.33 0.26 -0.62 -1.39 -2.12 -2.89 -3.89
L=8 rows=21 states=133 trans=873 init=19
L=8 pmax=10 N-5pmax=14 top Z (pmax downward): 18560 262272 1.10642e+06 1.86899e+06 1.51958e+06 654592 157200 21440
   log ratios Z_{p-1}/Z_p: 2.65 1.44 0.52 -0.21 -0.84 -1.43 -1.99 -2.58
L=9 rows=31 states=241 trans=2041 init=29
L=9 pmax=13 N-5pmax=16 top Z (pmax downward): 108702 2.33226e+06 1.73091e+07 5.79192e+07 9.9309e+07 9.5003e+
L=14 rows=211 states=5069 trans=141065 init=368
L=14 pmax=35 N-5pmax=21 top Z (pmax downward): 6664 3.42884e+07 3.9645e+09 2.66214e+11 1.15397e+13 3.10971e+14 5.24431e+15 5.73153e+16
   log ratios Z_{p-1}/Z_p: 8.55 4.75 4.21 3.77 3.29 2.83 2.39 2.00
L=15 rows=309 states=9327 trans=328941 init=627
L=15 pmax=45 N-5pmax=0 top Z (pmax downward): 10 450 12600 293100 6.37695e+06 1.38235e+08 3.19847e+09 9.5672e+10
   log ratios Z_{p-1}/Z_p: 3.81 3.33 3.15 3.08 3.08 3.14 3.40 3.86
L=16 rows=453 states=17157 trans=767321 init=1083
L=16 pmax=48 N-5pmax=16 top Z (pmax downward): 64 18432 3.57376e+06 6.36
1958 runs/pack.log
1235 runs/pack2.log
3193 total
L=24 V=36
...o...#...o....o..#..o.
.o....o..o....o..#..o...
....o...#...o..#..o....o
..o....o..o..#..o....o..
o....o...#..#.o....o....
...o....o..o...#.o....o.
.o....o...#..o..#...o...
....o....o.#...o..o....o
..o....o....o.#..#...o..
o....o....o..#..o..o....
...o....o..#..o...#...o.
.o....o..#..o....o..o...
....o..#..o....o...#...o
..o..#..o....o....o..o..
o..#..o....o....o...#...
.#..o....o....o....o..o.
#.o....o....o....o...#..
...#.o....o....o....o..o
.o..#...o....o....o...#.
L=14 V=21
.#...o...#.o..
..o...#.o....o
#...o..#..o...
.o....o..#..o.
// Z_p = number of packings of p plus-tiles on the LxL torus (centres at Lee distance >=3)
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef unsigned u; typedef double D;
int main(int c,char**v){int L=atoi(v[1]);u F=(1u<<L)-1;
 auto rot=[&](u a,int k){k%=L;return k?((a<<k)|(a>>(L-k)))&F:a;};
 vector<u> R;for(u a=0;a<=F;a++)if(!(a&rot(a,1))&&!(a&rot(a,2)))R.push_back(a);
 int n=R.size();vector<vector<int>> nb(n);
 for(int i=0;i<n;i++){u w=R[i]|rot(R[i],1)|rot(R[i],L-1);for(int j=0;j<n;j++)if(!(w&R[j]))nb[i].push_back(j);}
 vector<pair<int,int>> S;vector<vector<int>> id(n,vector<int>(n,-1));
 for(int i=0;i<n;i++)for(int j:nb[i]){id[i][j]=S.size();S.push_back({i,j});}
 int m=S.size();vector<vector<int>> to(m);long nt=0;
 for(int s=0;s<m;s++){auto[i,j]=S[s];for(int k:nb[j])if(!(R[i]&R[k])){to[s].push_back(id[j][k]);nt++;}}
 int P=L*L/5+1;vector<int> init;vector<D> mult;
 for(int s=0;s<m;s++){auto[i,j]=S[s];pair<u,u> me={R[i],R[j]};int st=0;bool ok=true;
  for(int k=0;k<L;k++){pair<u,u> q={rot(R[i],k),rot(R[j],k)};if(q<me){ok=false;break;}if(q==me)st++;}
  if(ok){init.push_back(s);mult.push_back((D)L/st);}}
 fprintf(stderr,"L=%d rows=%d states=%d trans=%ld init=%zu\n",L,n,m,nt,init.size());
 vector<D> Z(P+1,0);
 #pragma omp parallel
L=24 V=41 p=107 inits=2858 maxstates=3200134 exact Z=254840832 Z/L^2=442432 t=54.3s
````

### TOOL CALL Bash  2027-01-01T08:27:49

````
command:
cd /WORK; cat > out/proof.md <<'E'
# Equal spacing of the cross tower with exponential tails: full proofs

## 0. Setting, statement, and what stays open

The torus is $\Lambda=(\mathbb Z/L)^2$. The tile at $c$ is $T_c=\{c,c\pm e_1,c\pm e_2\}$. A **packing** is a set $P$ of centres with pairwise
disjoint tiles. Two tiles are disjoint exactly when the $\ell^1$ distance of the centres is at least 3. Write $occ(P)$ for the covered set,
$U(P)=\Lambda\setminus occ(P)$ for the vacancies, $A_p$ for the number of packings with $p$ tiles, $V_p=L^2-5p$ for their number of vacancies,
and $p_{max}$ for the largest $p$ with $A_p>0$. Deleting tiles shows that $A_p>0$ for all $0\le p\le p_{max}$. Let
$$\Psi_p=\frac{(Q^+)^p|0\rangle}{p!}=\sum_{|P|=p}|occ(P)\rangle ,\qquad W_p=\|\Psi_p\|^2 .$$
The coefficients are nonnegative integers, so $\Psi_p\neq0$ exactly for $p\le p_{max}$.

The Hamiltonian is $H=\sum_X h_X$, a Hermitian sum over subsets of $\Lambda$, with
$\sup_i\sum_{X\ni i}e^{\mu\,diam X}\|h_X\|\le J$. The diameter is taken in the $\ell^\infty$ torus metric. Any larger metric, such as the graph
distance, makes the hypothesis stronger, so the results hold for it as well. All $\Psi_p$ are exact eigenvectors, $H\Psi_p=E_p\Psi_p$.
The gaps are $G_p=E_{p+1}-E_p$ for $0\le p<p_{max}$. Norms of $h_X$ are operator norms. Inequalities between levels are for a fixed $L$.

Letters $C,C_0,C_1,\dots$ denote absolute constants. They are not optimised. The threshold $L_0$ below is finite but not practical.

**Theorem A.** There is an absolute constant $C_0$. For every $\mu>0$ there are $L_0,K,c>0$ that depend only on $\mu$, with
$K\le C(1+\mu^{-2})$, such that for every $L\ge L_0$ there is a set $S=S(L,\mu)\subset\{p:\ p_{max}-C_0L/\log L\le p<p_{max}\}$ with $|S|\le K$
and the following property. For every $H$ as above,
$$|G_p-G_0|\le J e^{-cL}\qquad\text{for all } 0\le p<p_{max},\ p\notin S .$$
Moreover $S$ may be taken empty if (i) $5$ divides $L$, or (ii) $\mu\ge 24$.

**Consequences.**
1. For every $\mu>0$: $\max_{p\le p_{max}-C_0L/\log L}|E_p-E_0-p(E_1-E_0)|\le L^2Je^{-cL}$, with $C_0$ independent of $\mu$.
2. If $5\mid L$, or if $\mu\ge24$, the same bound holds for **all** $p\le p_{max}$. This is the complete statement asked for, in these two cases.
3. In all cases $p\mapsto E_p$ is affine up to $L^2Je^{-cL}$, apart from at most $K(\mu)$ possible jumps at levels that do not depend on $H$.

**Theorem B (reduction to counting).** Let $\kappa_L=\frac1L\max_{0\le q<p_{max}}\log^+(A_q/A_{q+1})$. If $\mu>2\limsup_{L}\kappa_L$, where the
limsup is over a given sequence of $L$, then $\max_p|E_p-E_0-p(E_1-E_0)|\to0$ along this sequence, over all $p\le p_{max}$.
In particular $\kappa_L\to0$ would give the complete statement for every $\mu>0$.

**Open.** For $L\not\equiv0\pmod 5$ and $\mu<24$ I do not prove that $S$ is empty. By Theorem B it would be enough to show
$\log(A_q/A_{q+1})=o(L)$ for the last $C_0L/\log L$ levels.

## 1. Multiplicity

**Lemma 1** (public issue 7460, reproduced with proof). For a given set $O\subset\Lambda$ at most $2^{24}$ packings have $occ(P)=O$. Hence
$A_p\le W_p\le 2^{24}A_p$. Moreover the difference $z=1_P-1_{P'}$ of two packings with the same covered set is a combination of characters
$(m,n)\mapsto x^my^n$ with at most 12 different values of $x$.

*Proof.* Let $X,Y$ be the unit shifts and $F=1+X+X^{-1}+Y+Y^{-1}$. Then $Fz=0$ and $z$ has entries in $\{0,\pm1\}$. Modulo 7 the Frobenius
identity gives $F^7=1+X^7+X^{-7}+Y^7+Y^{-7}$. So $(1+X^7+X^{-7}+Y^7+Y^{-7})z\equiv0\pmod 7$. The entries on the left have modulus at most 5, so this
vector is zero over the integers. Expand $z$ in characters of the torus. Each character that occurs has, with $s=x+x^{-1}$ and $t=y+y^{-1}$,
$1+s+t=0$ and $1+D_7(s)+D_7(t)=0$, where $D_7(s)=s^7-7s^5+14s^3-7s$ satisfies $D_7(x+x^{-1})=x^7+x^{-7}$. Insert $t=-1-s$. The polynomial
$1+D_7(s)+D_7(-1-s)$ has degree 6 and leading coefficient $-7$. So there are at most 6 values of $s$, at most 12 of $x$, and at most 24
pairs $(x,y)$. All such $z$ lie in one space $Z$ of dimension at most 24. Choose at most 24 coordinates that are jointly injective on $Z$. A
packing with covered set $O$ is determined by its 0/1 values at these coordinates, because two packings that agree there differ by an element of $Z$
that vanishes there. This gives $2^{24}$. Finally $W_p=\sum_O m(O)^2$ and $A_p=\sum_Om(O)$ with $1\le m(O)\le2^{24}$ on the support. $\square$

## 2. The swap identity and the second difference

Let $D_x$ be the $\ell^1$ ball of radius 2 around $x$ (13 sites). For $\omega\subset D_x$ let $\langle\omega|$ be the partial bra on $D_x$ that selects the
occupation pattern $\omega$.

**Lemma 2 (swap).** Let $x\in\omega\subset D_x$ and $\phi_0=\sum_{j\in T_x,\,T_j\subset\omega}\langle\omega\setminus T_j|$, $\phi_1=\langle\omega|$. Then
$\phi_1\Psi_{p+1}=\phi_0\Psi_p$ for all $p\ge0$, as vectors on $\Lambda\setminus D_x$. Also $\|\phi_1\|=1$ and $\|\phi_0\|\le\sqrt5$.

*Proof.* The coefficient at $\zeta\subset\Lambda\setminus D_x$ on the left is the number of packings $P$ with $|P|=p+1$ and $occ(P)=\omega\cup\zeta$. Such a $P$
covers $x$, so exactly one centre $j\in P$ lies in $T_x$. Its tile lies in $D_x$, hence $T_j\subset\omega$. Then $P\setminus\{j\}$ has $p$ tiles and covers
$(\omega\setminus T_j)\cup\zeta$. Conversely, adding such a $j$ to a packing of this kind gives a packing $P$. This is a bijection onto the pairs counted on the
right. The patterns $\omega\setminus T_j$ are different for different $j$, which gives the norm. $\square$

For disjoint $D_x,D_y$ the identity may be used on both patches, in any order.

**Lemma 3.** Let $x,y$ have $\ell^\infty$ distance $d\ge5$, let $p+2\le p_{max}$, and let $B$ be the number of packings of size $p+2$ that cover
both $x$ and $y$. If $B>0$, then
$$|E_{p+2}-2E_{p+1}+E_p|\le 137\,J e^{-\mu(d-4)}\,2^{24}\Big(\frac{\max(A_p,A_{p+1},A_{p+2})}{B}\Big)^{1/2}.$$

*Proof.* There are $2^{12}$ patterns on $D_x$ that contain $x$, and the same for $y$. So some pair $(\omega,\omega')$ is realised by at least $2^{-24}B$ of the
packings. Let $\phi_a,\phi'_b$ be the functionals of Lemma 2 for these patterns and $w=\phi_1\phi'_1\Psi_{p+2}$. By Lemma 2,
$w=\phi_a\phi'_b\Psi_{p+a+b}$ for all $a,b\in\{0,1\}$. The entries of $w$ are nonnegative integers with sum at least $2^{-24}B$, so $\|w\|^2\ge2^{-24}B$.
Put $\beta_{ab}=\phi_a\otimes\phi'_b\otimes\langle w|/\|w\|$. Then $\beta_{ab}\Psi_{p+a+b}=\|w\|$ and $\beta_{ab}H\Psi_{p+a+b}=E_{p+a+b}\|w\|$. Therefore
$$\|w\|(E_{p+2}-2E_{p+1}+E_p)=\sum_X\sum_{a,b}(-1)^{a+b}\beta_{ab}h_X\Psi_{p+a+b}.$$
Let $X\cap D_x=\emptyset$. Then $\phi_a$ commutes with $h_X$, and $\phi_a\Psi_{p+a+b}$ does not depend on $a$ by Lemma 2. So the sum over $a$ is zero. The same holds
if $X\cap D_y=\emptyset$. A set $X$ that meets both patches has diameter at least $d-4$. The sum of $\|h_X\|$ over these sets is at most
$13Je^{-\mu(d-4)}$. Each such term is at most $\|h_X\|\sum_{ab}\|\phi_a\|\|\phi'_b\|\max_q\|\Psi_q\|$, and $\sum_{ab}\|\phi_a\|\|\phi_b'\|\le(1+\sqrt5)^2<10.5$.
By Lemma 1, $\|\Psi_q\|\le2^{12}A_q^{1/2}$. Since $13\cdot10.5<137$, the claim follows. $\square$

**Lemma 4 (two far covered sites).** Let $L\ge40$ and $2\le p'\le p_{max}$.
(a) If $V_{p'}\le L^2/4$, there are $x,y$ at $\ell^\infty$ distance $\lfloor L/2\rfloor$ with $B\ge A_{p'}/2$.
(b) In all cases there are $x,y$ at $\ell^\infty$ distance at least $\lfloor L/4\rfloor$ with $B\ge A_{p'}/(2L^{8})$.

*Proof.* (a) Put $a=(\lfloor L/2\rfloor,0)$. For one packing, at most $2V_{p'}\le L^2/2$ sites $x$ have $x$ or $x+a$ vacant. Average over $x$.
(b) Call $P$ good if two covered sites have distance at least $\lfloor L/4\rfloor$. Let $P$ be bad. Fix an order of $\Lambda$. Let $c$ be the last
centre and $x_0$ the first one. All covered sites are at distance less than $\lfloor L/4\rfloor$ from $x_0$. Replace the tile at $c$ by the tile at
$c'=x_0+(\lfloor L/2\rfloor,\lfloor L/2\rfloor)$. This tile is at distance at least $\lfloor L/2\rfloor-1>\lfloor L/4\rfloor$ from $x_0$ and it is disjoint from the
other tiles, which are at distance less than $\lfloor L/4\rfloor$ from $x_0$. The result is good. It and the pair $(c,c')$ determine $P$. So
$A_{p'}\le(1+L^4)\cdot\#good\le2L^4\,\#good$. There are at most $L^4$ pairs $(x,y)$, and one of them is covered by at least $L^{-4}\#good$ packings. $\square$

**Proposition 5.** For $L\ge40$ and $0\le p\le p_{max}-2$,
$$|G_{p+1}-G_p|\le C J L^4e^{-\mu(d_p-5)}\max_{q\in\{p,p+1,p+2\}}(A_q/A_{p+2})^{1/2},$$
with $d_p=L/2$ if $V_{p+2}\le L^2/4$ and $d_p=L/4$ otherwise.

*Proof.* Combine Lemmas 3 and 4 with $p'=p+2$. Note $\lfloor L/2\rfloor-4\ge L/2-5$ and $\lfloor L/4\rfloor-4\geq L/4-5$. $\square$

So only ratios of counts at neighbouring levels matter. Large positive values of $\log(A_q/A_{q+1})$ are the only obstacle.

## 3. Ratios of counts away from close packing

**Lemma 6.** For every $\varepsilon\in(0,1]$ there is $C(\varepsilon)$ such that $V_q\ge\varepsilon L^2$ and $L\ge L_0(\varepsilon)$ imply $q<p_{max}$ and $A_q\le C(\varepsilon)L^2A_{q+1}$.

*Proof.* Let $r=\lceil30/\varepsilon\rceil$. By averaging, for each packing $P$ of size $q$ some $r\times r$ square $\Sigma$ has at least $\varepsilon r^2$ vacancies. Delete all
tiles that meet $\Sigma$. Tiles contained in $\Sigma$ use 5 covered sites of $\Sigma$ each. Each other tile that meets $\Sigma$ covers a boundary site of $\Sigma$, so there are at
most $4r$ of them. The number of deleted tiles is $\delta\le(r^2-\varepsilon r^2)/5+4r$. The tiles with centres in the inner $(r-2)\times(r-2)$ square with
$u+2v$ in the best class mod 5 are disjoint, contained in $\Sigma$, and at least $(r-2)^2/5\geq r^2/5-4r/5$ in number. Now
$\varepsilon r^2/5-24r/5\ge 1$, since $\varepsilon r\ge30$ gives $\varepsilon r^2/5\ge6r$. So we can insert exactly $\delta+1$ of them, the first ones in a fixed order. The result has $q+1$ tiles. The square and the set of deleted centres, which
lies in the square of side $r+2$, determine $P$. So the map is at most $L^22^{(r+2)^2}$ to one. $\square$

## 4. Rigidity, clusters and refilling

Let $\Lambda_n=[-n,n]^2$. A **phase** $\psi$ is one of the ten lattices $\{(u,v):u+2v\equiv c\}$, $\{(u,v):u-2v\equiv c\}$ modulo 5. Each phase is a
perfect tiling of $\mathbb Z^2$ by tiles.

**Lemma 7 (rigidity).** If a packing $P$ of $\mathbb Z^2$ covers $z+\Lambda_2$, then $P\cap(z+\Lambda_2)=\psi\cap(z+\Lambda_2)$ for exactly one phase $\psi=\psi(z)$. If
$z,z'$ are neighbours ($|z-z'|_1=1$) and both $z+\Lambda_2$ and $z'+\Lambda_2$ are covered, then $\psi(z)=\psi(z')$.

*Proof.* This is a finite check. An exhaustive branching over the tile that covers the next uncovered site gives exactly ten sets of tiles that meet
$\Lambda_2$ and cover it. Their restrictions to $\Lambda_2$ are the ten phases, which are different there. For the second part, the restrictions of the ten
phases to a $5\times4$ and to a $4\times5$ box are different. Both checks are in `verify.py` (claim 2). $\square$

For a packing $P$ of the torus let $N=\bigcup_{u\in U}(u+\Lambda_2)$. For $z\notin N$ the box $z+\Lambda_2$ is covered, so $\psi(z)$ is defined.

**Lemma 8 (refilling).** Let $S$ be a set of sites contained in a box of side at most $L-10$. Suppose that all sites of $\partial S=\{z\notin S: z \text{ has a neighbour in }S\}$ are
outside $N$ and have the same phase $\psi$. Then $P'=(P\setminus S)\cup(\psi\cap S)$ is a packing and $U(P')=U(P)\setminus S$. In particular $|U(P)\cap S|=5(|P'|-|P|)$ is a multiple of 5.

*Proof.* By the size of the box we may work in $\mathbb Z^2$ near $S$. *Packing.* Two centres from the same part have disjoint tiles. Let $c\in P\setminus S$ and
$c'\in\psi\cap S$ have $\ell^1$ distance at most 2. Take a lattice path of length at most 2 from $c$ to $c'$ and let $z$ be its last site outside $S$. Then $z\in\partial S$ and
$|c-z|_1\le1$. So $c\in P\cap(z+\Lambda_2)=\psi\cap(z+\Lambda_2)$. Then $c,c'$ are two centres of the perfect tiling $\psi$ at distance at most 2, so $c=c'$,
which contradicts $c\notin S\ni c'$. *Covered sites.* Let $y\in S$ and let $c_0\in\psi$ be the centre whose tile covers $y$. If $c_0\in S$, then $c_0\in P'$. If
$c_0\notin S$, then $c_0\in\partial S$, hence $c_0\in P$ by the definition of $\psi(c_0)$, and $c_0\in P'$. So all of $S$ is covered. Let $y\notin S$ be covered by $c\in P$. If $c\notin S$
then $c\in P'$. If $c\in S$ then $y\in\partial S$ and $c\in y+\Lambda_2$, so $c\in\psi\cap S\subset P'$. Let $y\notin S$ be vacant for $P$. Then $y\in N$, so $y\notin\partial S$. A
tile of $P'$ that covers $y$ would have its centre in $\psi\cap S$, and then $y\in\partial S$. So $y$ stays vacant. The last statement counts sites. $\square$

**Clusters.** Sites at $\ell^\infty$ distance 1 are called 8-adjacent. Let $K$ be an 8-connected component of $N$ and $U_K=U\cap K$. Then
$K=\bigcup_{u\in U_K}(u+\Lambda_2)$, and the sets $U_K$ are the components of $U$ for the relation $|u-u'|_\infty\le5$. This relation gives a graph of degree at most
$11^2-1=120$. Call $K$ **small** if it is contained in a box of side $\lfloor L/2\rfloor$ and **big** otherwise. A component with $n$ vacancies is contained in a box of side $5n$. So a big component has
more than $\lfloor L/2\rfloor/5$ vacancies, which is at least $L/11$ for $L\ge110$. A packing with $V$ vacancies has at most $11V/L$ big components.

For a small $K$ view the box in $\mathbb Z^2$. Let $O(K)$ be the component of the complement of $K$ (for neighbours) that contains the outside of the box, and let
$\hat K$ be the complement of $O(K)$. So $\hat K$ is $K$ with its holes filled. It lies in the same box.

**Lemma 9.** Let $K$ be small. (a) $\partial\hat K$ is disjoint from $N$. (b) All sites of $\partial\hat K$ have the same phase. So Lemma 8 applies to
$S=\hat K$. (c) Every other component of $N$ is either contained in $\hat K$ or disjoint from $\hat K$.

*Proof.* (c) and (a). If a site $z\in O(K)$ is 8-adjacent to a site $h\in\hat K$, then $z$ is 8-adjacent to $K$. Indeed if $h\in K$ this is clear. Otherwise $h$ lies in a hole. Then $h,z$
are not neighbours, so they are diagonal. The two common neighbours of $h$ and $z$ are both in $K$, because one that is not in $K$ would join
$h$ to $O(K)$. A site of $N$ that is 8-adjacent to $K$ belongs to $K$. So no site of $O(K)\cap N$ is 8-adjacent to $\hat K$. This gives (a), and it shows that an
8-connected component of $N$ other than $K$ cannot have sites both in $O(K)$ and in $\hat K$.

(b) By Lemma 7 it is enough that a set $\partial^*\supset\partial\hat K$ of sites outside $N$ is connected by neighbour steps. Let $\partial^*$ be the set of sites of $O(K)$ that are 8-adjacent to $\hat K$. By the
first part it is disjoint from $N$. Suppose $\partial^*=A\sqcup B$ with both parts nonempty and no site of $A$ a neighbour of a site of $B$. Each of $A$, $B$ contains a site of
$\partial\hat K$: if $a\in A$ is only diagonal to $h\in\hat K$, then a common neighbour $u$ of $a$ and $h$ is not in $\hat K$, so $u\in O(K)$ is a neighbour of $h$ and of $a$,
so $u\in A\cap\partial\hat K$. Let $\Gamma$ be the graph on the sites with all neighbour edges and with those diagonal edges whose two ends are both in
$\hat K$. Let $f(e)=1$ if $e$ is a neighbour edge that joins $\hat K$ to $A$, and $f(e)=0$ otherwise. I claim that $\sum f$ is even on every closed walk of $\Gamma$. The cycle space of
$\Gamma$ modulo 2 is generated by the unit squares and by the triangles made of a diagonal edge and two sides of its unit square. For a triangle with diagonal $h,h'\in\hat K$ and third vertex $u$,
the two sides $hu$ and $h'u$ have the same value of $f$. For a unit square, consider its vertices outside $\hat K$. If there are none or four of them, $f=0$. If there are exactly one, or two at
opposite corners, then each such vertex has both its edges going to $\hat K$, and $f$ is even. If there are two that are neighbours, both are in $\partial^*$, so both are in $A$ or both in
$B$, and $f$ sums to 2 or 0. If there are three, $u,w,v$ with $w$ in the middle, all three are in $\partial^*$ and $u\sim w\sim v$, so $u,v$ are in the same part and $f$ sums to 2 or 0. This proves the
claim. Now take $a\in A$, $b\in B$ with neighbours $h_a,h_b\in\hat K$. The set $\hat K$ is connected in $\Gamma$: $K$ is 8-connected, and each hole is connected and has a
neighbour in $K$. The set $O(K)$ is connected by neighbour steps. So there is a closed walk $h_a\to h_b$ in $\hat K$, then $b$, then $b\to a$ in $O(K)$, then $h_a$. Only its last step has
$f=1$. This is a contradiction. $\square$

**Lemma 10.** Let $K$ be small. Then $|U_K|$ is a multiple of 5. If another component of $N$ lies in $\hat K$, then $|U_K|\ge8$, hence $|U_K|\ge10$.

*Proof.* Refill first the components inside $\hat K\setminus K$, innermost first. Each refill removes exactly the vacancies in its filled set and leaves the other components of $N$ unchanged. At the end $\hat K$ contains only the
vacancies $U_K$, and Lemma 8 gives $|U_K|\in5\mathbb Z$. Let $K_2\subset\hat K$ be another component and $u_2+\Lambda_2\subset K_2$. No site of $R=u_2+\Lambda_3$ is in
$K$, because such a site would be in $u_2+\Lambda_2$ or 8-adjacent to it. So the $7\times7$ box $R$ lies in a hole of $K$. Each of the 7 columns of $R$, followed upwards from $R$, must meet $K$, otherwise the hole
would be joined to $O(K)$. A box $u+\Lambda_2$ meets at most 5 columns, so at least 2 of the boxes of $K$ meet these columns above $R$. The same holds below, on the left and on the right. A box that is used for two of the four sides would
meet the column range and the row range of $R$: for two perpendicular sides this is clear, and for above and below its row range is an interval that contains rows above and below $R$. Then it would meet $R$. So at least 8 different boxes occur. $\square$

**Lemma 11.** $L^2-5p_{max}=:V_{min}\le4L-4$. Let $|P|=p_{max}-s$. Then the small components of $P$ have together at most $5s$ vacancies, so there are at most $s$ of them.

*Proof.* The tiles with centres in $\{1,\dots,L-2\}^2$ in the best class of $u+2v$ mod 5 are disjoint, and there are at least $(L-2)^2/5$. So
$V_{min}\le L^2-(L-2)^2$. For the second part refill small components one after the other until only big ones are left. The result has $V_{p}-V_{small}$ vacancies with
$V_p=V_{min}+5s$, and every packing has at least $V_{min}$. Each small component has at least 5 vacancies by Lemma 10. $\square$

**Lemma 12 (counting).** The number of sets $U\subset\Lambda$ with $|U|=V$ that have exactly $k$ components for the relation $|u-u'|_\infty\le5$ is at most
$\binom{L^2}{k}\binom{V-1}{k-1}(120e)^V$ for $k\geq 1$.

*Proof.* Choose the first site of each component and the sizes $n_1+\dots+n_k=V$. A connected set of $n$ vertices with a given root in a graph of degree at most $\Delta$ has a
spanning tree, which is a rooted subtree with $n$ vertices of the infinite $\Delta$-ary tree. There are $\frac{1}{(\Delta-1)n+1}\binom{\Delta n}{n}\le(e\Delta)^n$ of these. $\square$

## 5. Ratios of counts near close packing

Let $q=p_{max}-s$ with $s\ge1$, $V=V_q=V_{min}+5s\le4L+5s$. Let $J_q$ be the number of packings of size $q$ in which every small component has at least 10 vacancies.

**Lemma 13.** $A_q\le C_1L^2A_{q+1}+J_q$, and $J_q\le2^{24}\sum_{k\le k^*}\binom{L^2}{k}2^V(120e)^V$ with $k^*=\lfloor s/2\rfloor+\lfloor11V/L\rfloor$. Here $\binom{V-1}{k-1}$ may replace $2^V$.

*Proof.* If $P$ is not counted in $J_q$, some small $K$ has $|U_K|=5$ by Lemma 10. By the same lemma $\hat K$ contains no other component. Refilling $\hat K$ gives a packing with $q+1$ tiles, by Lemma 8. Given this packing,
$U_K$ can be chosen in at most $L^2(120e)^5$ ways. Then $occ(P)$ is known, and Lemma 1 leaves $2^{24}$ choices. If $P$ is counted in $J_q$, then by Lemma 11 it has at most $5s/10$ small components, and it has at most
$11V/L$ big ones. Apply Lemmas 12 and 1. $\square$

Also $A_{p_{max}-i}\ge\binom{p_{max}}{i}$ by deleting tiles from one packing of size $p_{max}$, and $p_{max}\ge L^2/6$ for large $L$.

**Lemma 14.** There are absolute constants $C_0,\varepsilon_1>0$ such that for $L\ge C$:
(a) If $C_0L/\log L\le s\le\varepsilon_1L^2$ then $A_q\le2C_1L^2A_{q+1}$.
(b) For $1\le s\le\varepsilon_1L^2$: $A_q\le e^{(\lambda+\delta_L)L}A_{q+1}$, and for $2\le s\le\varepsilon_1L^2$: $A_q\le e^{(\lambda+\delta_L)L}A_{q+2}$. Here $\lambda=4\log(120e)<23.16$ and $\delta_L\to0$.
(c) If $5\mid L$ and $1\le s\le C_0L/\log L$, then $A_q\le e^{\delta_LL}A_{q+1}$.
(d) If $s\le2C_0L/\log L$ then $\log A_q\le C_7L$.

*Proof.* (a) Put $\ell=\log(L^2/(6s))$ and $\theta=\log(240e)$. For large $L$ (then $s$ is large) and $s\leq \varepsilon_1L^2$ we have $k^*\le s/2+44+55s/L\le3s/5$. Use $\sum_{k\le m}\binom nk\le(en/m)^m$ for $1\le m\le n$, which is increasing in $m$. So
$$\log J_q\le17+\tfrac{3s}5(\ell+\log(10e))+\theta(4L+5s).$$
Further $\log A_{q+1}\ge\log\binom{p_{max}}{s-1}\ge(s-1)\log\frac{p_{max}}{s-1}\ge(s-1)\ell$. For $s\ge10$ the difference $\log A_{q+1}-\log J_q$ is at least
$$\tfrac{3s}{10}\ell-\big(\tfrac35\log(10e)+5\theta\big)s-4\theta L-17 .$$
Choose $\varepsilon_1$ so small that $\ell\ge10(\frac35\log(10e)+5\theta+2)$ for all $s\le\varepsilon_1L^2$. Then the difference is at least $\frac s5\ell-4\theta L-17$. The function $s\,\ell(s)$ increases for $s<L^2/(6e)$. At
$s=C_0L/\log L$ we have $\ell\ge\frac12\log L$ for large $L$, so $\frac s5\ell\ge C_0L/10$. With $C_0=50\theta$ the difference is positive. So $J_q\le A_{q+1}$, and Lemma 13 gives (a).

(b) For $s\ge C_0L/\log L$ part (a) is stronger. For the second claim use it twice if $s-1\ge C_0L/\log L$. If $s-1<C_0L/\log L\le s$ use (a) and then the first claim. Let $s<C_0L/\log L$. In Lemma 13 use the factor $\binom{V-1}{k-1}$. We have $V=O(L)$ and
$k\le k^*\le s/2+50=o(L)$, so this factor is $e^{o(L)}$ uniformly. Also $(120e)^V\le e^{\lambda L}e^{5s\log(120e)}=e^{\lambda L+o(L)}$. It remains to see that, for $i=1,2$ and $s\geq i$,
$$\sum_{k\le k^*}\binom{L^2}k\le e^{o(L)}\binom{p_{max}}{s-i}.\tag{1}$$
If $s\le400$ the left side is at most $L^{C}$. If $s>400$ then $k^*\le\frac{3s}4$, and the left side is at most $(4eL^2/(3s))^{3s/4}\leq C^s(L^2/s)^{3s/4}$, while the right side binomial is at least $(L^2/(6s))^{s-2}\geq C^{-s}(L^2/s)^{s-2}$. Since
$3s/4\le s-2$ the quotient is at most $C^s=e^{o(L)}$. So $J_q\le e^{\lambda L+o(L)}A_{q+i}$ for $i=1,2$. With Lemma 13 the case $i=1$ follows. For $i=2$ write
$A_q/A_{q+2}\le C_1L^2A_{q+1}/A_{q+2}+J_q/A_{q+2}$ and use the case $i=1$ at level $q+1$. Numerically $4\log(120e)=23.149\ldots$

(c) Now $V_{min}=0$, since a phase closes on the torus. So $V=5s<L/11$ for large $L$, and there are no big components. For $s=1$ we have $V=5$, so $J_q=0$. For $s\ge2$, Lemma 13 with $k^*=\lfloor s/2\rfloor\le s-1$ gives
$J_q\le2^{24}(240e)^{5s}\sum_{k\le k^*}\binom{L^2}k$. For $1\le k\le i:=s-1$ (and $L$ large) $\binom{L^2}k\le L^{2k}/k!$ and $\binom{L^2/5}{i}\ge\binom{L^2/5}k\ge(L^2/10)^k/k!$. So
$J_q\le2^{24}(240e)^{5s}\,s\,10^s A_{q+1}$, which is $e^{o(L)}A_{q+1}$. The term $k=0$ does not occur since $V>0$.

(d) By Lemma 11 the number of components is at most $s+11V/L\le s+50$ and $V\le5L$ for large $L$. Lemmas 12 and 1 give $A_q\le2^{24}(s+51)L^{2(s+50)}(240e)^{5L}$. Here $2(s+50)\log L\le4C_0L+100\log L$. $\square$

**Proof of Theorem A (ii), (i) and of the part below the window.** Consider the triple $p,p+1,p+2$. If $V_{p+2}>L^2/4$, Lemma 6 with $\varepsilon=1/4$ bounds $A_p/A_{p+2}$ and $A_{p+1}/A_{p+2}$ by $CL^4$. Proposition 5 gives
$$|G_{p+1}-G_p|\le CJL^{6}e^{-\mu(L/4-5)}.\tag{2}$$
Let $V_{p+2}\le L^2/4$. Each of the levels $q=p,p+1$ either has $V_q\ge\varepsilon_1L^2$, and Lemma 6 applies, or it has $s\le\varepsilon_1L^2$, and Lemma 14 applies.
- If $p_{max}-(p+1)\ge C_0L/\log L$, both ratios $A_q/A_{q+1}$ are at most $CL^2$, by Lemma 6 and Lemma 14(a). So (2) holds.
- If $5\mid L$, both ratios are at most $e^{\delta_LL}$ for a sequence $\delta_L\to0$, for all $p$. So $|G_{p+1}-G_p|\le CJL^4e^{-\mu(L/2-5)+\delta_LL}$.
- For all $L$ and $p$ the ratios $A_q/A_{p+2}$ are at most $e^{(\lambda+\delta_L)L}$, after enlarging $\delta_L$. (If exactly one of the two levels has $s\le\varepsilon_1L^2$, use the product of one polynomial bound and one bound from Lemma 14(b).) So $|G_{p+1}-G_p|\le CJL^4e^{-\mu(L/2-5)+(\lambda+\delta_L)L/2}$. For $\mu\ge24$ we have $\mu/2-\lambda/2\ge\mu/2\cdot(1-23.16/24)>0.017\mu$.

There are at most $L^2$ levels. Summing the differences $G_{p+1}-G_p$ gives $|G_p-G_0|\le Je^{-cL}$ for all $p$ with $p_{max}-p\ge C_0L/\log L$ in all cases, and for all $p<p_{max}$ if $5\mid L$ or $\mu\ge24$. $\square$

**Proof of Theorem B.** Let $\kappa=\limsup\kappa_L$. Then $A_q/A_{p+2}\le e^{2(\kappa+o(1))L}$ for $q=p,p+1$. For $V_{p+2}>L^2/4$ use (2). Otherwise Proposition 5 gives $|G_{p+1}-G_p|\le CJL^4e^{-\mu(L/2-5)+(\kappa+o(1))L}$, which is exponentially small for $\mu>2\kappa$. Sum twice. $\square$

## 6. Crossing the exceptional levels

From now on $5\nmid L$ and $\mu<24$. Let $W$ be the window of levels $q<p_{max}$ with $p_{max}-q\le2C_0L/\log L$.

**Lemma 15 (few exceptional levels).** For $\eta>0$ let $S_\eta=\{q\in W:A_q>e^{\eta L}A_{q+1}\}$. For $L\ge L_0$, $|S_\eta|\le C_7/\eta$.

*Proof.* In the window $A_{q+1}\le A_q$. Indeed count pairs (packing of size $q+1$, one of its tiles): $(q+1)A_{q+1}\le V_qA_q$, since the centre of an added tile is vacant before. And $V_q\le5L\le q+1$. So all
terms of $\sum_{q\in W}\log(A_q/A_{q+1})$ are nonnegative. The sum is $\log A_{q_0}-\log A_{p_{max}}\le C_7L$ with $q_0=\min W$, by Lemma 14(d). $\square$

**Lemma 16 (the phase is determined).** Let $5\nmid L$ and $20\le R\le L/4$. Let $P,P'$ be packings with $occ(P)=occ(P')\supset\Lambda_R$. Then $P$ and $P'$ have the same phase on $\Lambda_{R-2}$.

*Proof.* All $z\in\Lambda_{R-2}$ have covered boxes $z+\Lambda_2$, so by Lemma 7 each of $P,P'$ has one phase on $\Lambda_{R-2}$, say $\psi,\psi'$. Let $z=1_P-1_{P'}$. By Lemma 1, for fixed $n$ the function $m\mapsto z(m,n)$ is a combination of at most 12 exponentials
$x^m$. So is $f(m)=z(m+5,n)-z(m,n)$, and it satisfies a linear recurrence of order at most 12 with nonzero last coefficient. For $|n|\le R-2$ and $-18\le m\le13$, $f(m)=0$ because $\psi,\psi'$ have period 5. So $f=0$. Since $m\mapsto z(m,n)$ has the periods 5 and $L$, it is
constant. Its sum over 5 consecutive sites in $\Lambda_{R-2}$ is $1-1=0$. So $z=0$ on these rows, and $\psi=\psi'$. $\square$

**Lemma 17 (a large covered box is not rare).** There is an absolute $C_8$ such that for every integer $g\ge376$, $L\ge L_0(g)$ and $q'$ with $0\le p_{max}-q'\le2C_0L/\log L$ the following holds. Let $R=\lfloor L/(5g)\rfloor-4$ and $\psi_*=\{u+2v\equiv0\}$. The number $N_R(q')$ of packings of size $q'$ that cover
$\Lambda_R$ and have phase $\psi_*$ on $\Lambda_{R-2}$ is at least $L^{-C_8}e^{-C_8L/g^2}A_{q'}$.

*Proof.* Put $s'=p_{max}-q'$. Cut the torus into $g^2$ boxes with sides $\lfloor L/g\rfloor$ or $\lceil L/g\rceil$. Let $P$ have size $q'$. It has at most $5L$ vacancies and at most $s'$ small components. Fewer than $g^2/3$ boxes contain more than $15L/g^2$ vacancies, and fewer than
$g^2/3$ boxes contain more than $3s'/g^2$ of the components $U_K$ with $K$ small. Choose a box $b$ of neither kind. Let $x_b+\Lambda_h\subset b$ with $h=\lfloor(\lfloor L/g\rfloor-1)/2\rfloor$. There are at least $h/10-2\ge L/(25g)$ disjoint annuli $\{r_0-2\le|z-x_b|_\infty\le r_0+2\}$ with $h/2\le r_0-2$ and $r_0+2\le h$. Since $L/(25g)>15L/g^2$, one of
them has no vacancy. All sites with $|z-x_b|_\infty=r_0$ are then outside $N$, and they form a circuit of neighbours, so they have one phase. Lemma 8 applies to $S=x_b+\Lambda_{r_0-1}$. Refilling gives $P'$ with $m/5$ more tiles, $m=|U(P)\cap S|\le15L/g^2$. It covers $x_b+\Lambda_{r_0}$.

Next delete $m/5$ tiles far away. If $m>0$ let $a=\lceil\sqrt m\rceil+2$, so $a^2\le2m+C\le L/100$ for large $L$. A grid of disjoint $a\times a$ squares has more than $5L$ squares that do not meet $b+\Lambda_3$. So one of them, $\Sigma$, has no vacancy of $P$. These sites are outside $b+\Lambda_3$, where $P'$ and $P$ agree up to the distance needed. The inner square of side $a-2$ is covered by tiles with centres in $\Sigma$, so $\Sigma$ contains at least $(a-2)^2/5\ge m/5$ centres. Delete the first $m/5$ of them. The result $P''$ has $q'$ tiles and covers
$x_b+\Lambda_{r_0}$, with $r_0\ge h/2\ge L/(5g)$.

*Number of preimages.* Record $b,r_0,m$, the position of $\Sigma$, the set of deleted centres in $\Sigma$, and $U(P)\cap S$. The first four take at most $L^{C}$ values, and the fifth at most $2^{a^2}\le e^{C+CL/g^2}$. Because the annulus has no vacancy, vacancies inside and outside of it have distance at least 6, so $U(P)\cap S$ is a union of components $U_K$ contained in $b$.
These $K$ are small, since they lie in $b+\Lambda_2$. By Lemma 12 the number of choices for $U(P)\cap S$ is at most $CL\cdot L^{2\cdot3s'/g^2}(240e)^{15L/g^2}$, and $6(s'/g^2)\log L\le12C_0L/g^2$. These data give $P'$ and $occ(P)=occ(P')\setminus(U(P)\cap S)$. Lemma 1 leaves $2^{24}$ choices for $P$.

So at least $L^{-C}e^{-CL/g^2}A_{q'}$ packings of size $q'$ cover some box $x+\Lambda_{r}$ with $r=\lceil L/(5g)\rceil$. By translation and the choice of $x$, at least an $L^{-2}$ part as many cover $\Lambda_r$. Let such a packing have phase $\psi$ on $\Lambda_{r-2}$. If $\psi$ is of the form $u-2v\equiv c$, apply the
reflection $v\mapsto-v$. Then a translation by $(a,0)$ with $|a|\le2$ changes the phase to $\psi_*$. The result covers $\Lambda_{r-2}\supset\Lambda_R$. At most 10 maps are used, and each is injective. $\square$

**Lemma 18 (local formula for the gap).** Let $5\nmid L$, $q,q+1\le p_{max}$, $q\in W$, and $R$ as in Lemma 17. There is a number $\nu$ that depends on $H$, $L$ and $R$, but not on $q$, with
$$|G_q-\nu|\le 13\cdot2^{12}\,(1+\sqrt5)\,Je^{-\mu(R/2-4)}\Big(\frac{\max(A_q,A_{q+1})}{N_R(q+1)}\Big)^{1/2}.$$

*Proof.* Put $D=D_0$, the $\ell^1$ ball of radius 2, $\omega=D$ in Lemma 2, $\phi_1=\langle1_D|$ and $\phi_0=\sum_{j\in T_0}\langle1_D\setminus T_j|$. For $\zeta\subset\Lambda\setminus\Lambda_R$ let $w(\zeta)$ be the number of packings of size $q+1$ with covered set $\Lambda_R\cup\zeta$ and phase $\psi_*$ on $\Lambda_{R-2}$. By Lemma 16, if $w(\zeta)>0$ then
all packings with this covered set have phase $\psi_*$. Also $\|w\|^2\ge\sum w=N_R(q+1)$. Let $\chi=w/\|w\|$ and
$$\beta_1=\langle1_{\Lambda_R}|\otimes\langle\chi|,\qquad\beta_0=\phi_0\otimes\langle1_{\Lambda_R\setminus D}|\otimes\langle\chi| .$$
Then $\beta_1\Psi_{q+1}=\|w\|$, and $\beta_0\Psi_q=\|w\|$ by Lemma 2. So
$$\|w\|G_q=\sum_X(\beta_1h_X\Psi_{q+1}-\beta_0h_X\Psi_q).$$
Terms with $X\cap D=\emptyset$ vanish by Lemma 2, as in Lemma 3. Terms with $X\cap D\ne\emptyset$ and $X\not\subset\Lambda_{\lfloor R/2\rfloor}$ have diameter at least $R/2-2$. Together they are at most $13Je^{-\mu(R/2-2)}(\|\Psi_{q+1}\|+\sqrt5\|\Psi_q\|)$. This gives the error term, with Lemma 1.

Let $X\cap D\neq\emptyset$, $X\subset\Lambda_{\lfloor R/2\rfloor}$, and $Y=X\cup D$. Read $h_X$ as an operator on $Y$. *Level $q+1$.* The vector $(\langle1_{\Lambda_R\setminus Y}|\otimes\langle\zeta|)\Psi_{q+1}$ on $Y$ has an entry at $\xi\subset Y$ only if $|\Lambda_R\setminus Y|+|\xi|+|\zeta|=5(q+1)$. If $w(\zeta)>0$ then
$|\Lambda_R|+|\zeta|=5(q+1)$, so $\xi=Y$. The entry at $\xi=Y$ is $w(\zeta)$. So $\beta_1h_X\Psi_{q+1}=\|w\|\langle1_Y|h_X|1_Y\rangle$.
*Level $q$.* Now only $\xi$ with $|\xi|=|Y|-5$ occur. Let $w(\zeta)>0$. I claim that the number of packings $P$ of size $q$ with covered set $(\Lambda_R\setminus Y)\cup\xi\cup\zeta$ is $w(\zeta)\,g_Y(\xi)$, where $g_Y(\xi)$ depends only on $Y,\xi,R$.
Let $r_1=\lfloor3R/4\rfloor$ and $S=\Lambda_{r_1}$. The sites with $|z|_\infty=r_1+1$ have covered boxes $z+\Lambda_2$ for $P$, and they form a circuit of neighbours. So they have one phase $\psi$, and Lemma 8 gives $P'=(P\setminus S)\cup(\psi\cap S)$ with covered set
$\Lambda_R\cup\zeta$. By Lemma 16 and $w(\zeta)>0$, $\psi=\psi_*$. So $P\mapsto(P',P\cap S)$ is an injective map. Its first component is one of the $w(\zeta)$ packings counted by $w$. Its second component $\sigma\subset S$ has the property
that $(\psi_*\setminus S)\cup\sigma$ is a packing of $\mathbb Z^2$ with covered set $\mathbb Z^2\setminus(Y\setminus\xi)$. This is because $P$ and $\psi_*$ agree at all centres in the boxes $z+\Lambda_2$, $|z|_\infty=r_1+1$, and only these centres outside $S$ have tiles that can meet or
touch the tiles with centres in $S$. Conversely, let $P'$ be counted by $w(\zeta)$ and let $\sigma$ have this property. For the same reason $(P'\setminus S)\cup\sigma$ is a packing with covered set $(\Lambda_R\setminus Y)\cup\xi\cup\zeta$. Its size is $q$ by counting sites. Let $g_Y(\xi)$ be the number of such
$\sigma$. This proves the claim. So
$$\beta_0h_X\Psi_q=\|w\|\sum_{\xi}g_Y(\xi)\,(\phi_0\otimes\langle1_{Y\setminus D}|)h_X|\xi\rangle .$$
Hence the sum of these terms is $\|w\|\nu$ with
$$\nu=\sum_{X\cap D\ne\emptyset,\ X\subset\Lambda_{\lfloor R/2\rfloor}}\Big(\langle1_Y|h_X|1_Y\rangle-\sum_\xi g_Y(\xi)(\phi_0\otimes\langle1_{Y\setminus D}|)h_X|\xi\rangle\Big),$$
which does not contain $q$. $\square$

**End of the proof of Theorem A.** Let $5\nmid L$ and $\mu<24$. Choose an integer $g\ge376$ with $g\ge C_9/\mu$ and $g\leq C(1+1/\mu)$, and $\eta=\mu/(40g)$. Let $S=S_\eta$. By Lemma 14(a), for large $L$ no level with $p_{max}-q\ge C_0L/\log L$ is in $S_\eta$. So $S$ lies in the stated range, and $|S|\le C_7/\eta\le C(1+\mu^{-2})$ (for $\mu\ge1$ the factor $g/\mu$ is bounded, for $\mu<1$ it is at most $C\mu^{-2}$).
For $q\in W\setminus S$ Lemmas 17 and 18 give, with $R/2\ge L/(10g)-3$,
$$|G_q-\nu|\le CJL^{C}\exp\Big[-\frac{\mu L}{10g}+\frac{\eta L}2+\frac{C_8L}{2g^2}\Big].$$
With $C_9=20C_8$ the last term is at most $\mu L/(40g)$, and $\eta L/2=\mu L/(80g)$. So $|G_q-\nu|\le Je^{-cL}$ with $c=\mu/(20g)$, for large $L$.
The window contains a level $q_1$ with $C_0L/\log L\le p_{max}-q_1\le2C_0L/\log L$. It is not in $S$. At this level $|G_{q_1}-G_0|\le Je^{-c'L}$ by section 5. So $|\nu-G_0|\le Je^{-cL}+Je^{-c'L}$. This gives the claim for all $q\in W\setminus S$. Levels below the window were treated in section 5. $\square$

The consequences follow by summing the gaps: $E_p-E_0-p(E_1-E_0)=\sum_{j<p}(G_j-G_0)$, with at most $L^2$ terms.

## 7. What is known numerically about the open levels (no proof, not used above)

`verify.py` prints the exact maximum of $\frac1L\log(A_q/A_{q+1})$ for small tori. The complete statement for all $\mu$ needs that this quantity tends to zero for $L\equiv1,2,3,4\pmod5$ too. I have no proof of this and no counterexample.
E
date -u

description:
Write the full proof
````

### TOOL RESULT  2027-01-01T08:27:49

````
Fri Jan  1 08:27:49 UTC 2027
````

## ASSISTANT  2027-01-01T08:28:54

The proof is drafted and I checked each lemma at its edge cases while writing. Next is the self-contained checker.

### TOOL CALL Bash  2027-01-01T08:28:59

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/proof.md').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("These sites are outside $b+\\Lambda_3$, where $P'$ and $P$ agree up to the distance needed. The inner","The packings $P$ and $P'$ have the same centres outside $S$, in particular in $\\Sigma$. The inner")
r("is at most $CL\\cdot L^{2\\cdot3s'/g^2}","is at most $CL^2\\cdot L^{2\\cdot3s'/g^2}")
r("They are not optimised. The threshold $L_0$ below is finite but not practical.","They are not optimised. The threshold $L_0$ is finite but far from practical sizes.")
r("\\langle1_D\\setminus T_j|$. For","\\langle1_{D\\setminus T_j}|$. For")
open('out/proof.md','w').write(s)
E
sed -n 9,16p runs/show_24_36.log >/dev/null
python3 -I - <<'E'
import re
for f,L in(('runs/show_14_21.log',14),('runs/show_24_36.log',24),('runs/show_22_34.log',22),('runs/show_13_19.log',13)):
    ls=open(f).read().split('\n'); g=[l for l in ls if re.fullmatch(r'[.o#]{%d}'%L,l)][:L]
    print(L,len(g),sum(l.count('o') for l in g), ''.join('%d,'%sum(1<<x for x in range(L) if l[x]=='o') for l in g))
E

description:
Fix proof wording and extract seed packings
````

### TOOL RESULT  2027-01-01T08:28:59

````
14 14 35 2080,8452,1040,4162,264,1057,4228,528,2113,260,9232,66,4608,137,
24 24 108 4261896,1065538,8654864,2163844,540705,4327688,1056834,8684048,2101380,590881,4210952,1183810,8422416,2367748,67649,4735504,135300,9471008,270594,2164808,541185,4329616,1082372,270625,
22 22 90 591940,2105600,295970,1052808,147969,526404,2171152,263170,1085576,131617,542724,2162960,266306,1065480,67617,270468,1081872,133185,532744,33826,1183872,16913,
13 13 30 2112,530,4224,1060,257,2120,514,4128,260,2064,130,1056,265,
````

### TOOL CALL Bash  2027-01-01T08:29:59

````
command:
cd /WORK/out; cat > verify.py <<'E'
#!/usr/bin/env python3
"""Checks for 'Equal spacing of the cross tower with exponential tails'.
Standard library only, exact integer and rational arithmetic. Run: python3 -I verify.py
PASS means: the finite statement or the finite sample named in the line was checked. The theorem for all L rests on proof.md."""
import sys, random, math
from fractions import Fraction as F
from collections import defaultdict
NB = ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))
ok_all = True
def claim(n, ok, text):
    global ok_all
    ok_all &= bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} {text}", flush=True)

class Torus:
    def __init__(s, L):
        s.L = L; s.n = L * L; s.full = (1 << s.n) - 1
        s.T = [sum(1 << s.i(c % L + a, c // L + b) for a, b in NB) for c in range(s.n)]
        s.adj = [[s.i(c % L + a, c // L + b) for a, b in NB[1:]] for c in range(s.n)]
        s.adj8 = [[s.i(c % L + a, c // L + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b] for c in range(s.n)]
    def i(s, x, y): return (y % s.L) * s.L + x % s.L
    def box(s, c, r): return [s.i(c % s.L + a, c // s.L + b) for a in range(-r, r + 1) for b in range(-r, r + 1)]
    def occ(s, P):
        o = 0
        for c in P:
            assert not o & s.T[c]
            o |= s.T[c]
        return o

def packings_by_vacancies(t, vmax):
    """all packings with at most vmax vacancies, by branching on the first undecided site"""
    out = []
    def rec(i, occ, dec, v, P):
        while i < t.n and (dec >> i) & 1: i += 1
        if i == t.n: out.append((occ, tuple(P))); return
        if v < vmax: rec(i + 1, occ, dec | 1 << i, v + 1, P)
        for c in [i] + t.adj[i]:
            if not t.T[c] & dec: rec(i + 1, occ | t.T[c], dec | t.T[c], v, P + [c])
    rec(0, 0, 0, 0, [])
    return out

def state(packs, p):
    d = defaultdict(int)
    for occ, P in packs:
        if len(P) == p: d[occ] += 1
    return d

# ---------------------------------------------------------------- claim 1: multiplicity
def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def compose(p, q):
    r = [0]
    for c in reversed(p): r = padd(pmul(r, q), [c])
    return r
D = [[2], [0, 1]]
for _ in range(6): D.append(padd(pmul([0, 1], D[-1]), [-c for c in D[-2]]))
el = padd(padd([1], D[7]), compose(D[7], [-1, -1]))
while el[-1] == 0: el.pop()
c1 = D[7] == [0, -7, 0, 14, 0, -7, 0, 1] and len(el) == 7 and el[-1] == -7
mult = {}
for L, v in ((6, 36), (7, 49), (10, 10)):
    t = Torus(L); pk = packings_by_vacancies(t, v)
    d = defaultdict(int)
    for occ, P in pk: d[occ] += 1
    mult[L] = (len(pk), max(d.values()))
    c1 &= max(d.values()) <= 2 ** 24
claim(1, c1, f"multiplicity lemma: eliminant has degree 6 and leading coefficient -7 (exact). Largest multiplicity in full lists (L: packings, max) {mult}")

# ---------------------------------------------------------------- claim 2: rigidity of a covered 5x5 box
def coverings(m, need=None):
    sites = sorted(need if need is not None else [(x, y) for x in range(-m, m + 1) for y in range(-m, m + 1)], key=lambda s: (max(map(abs, s)), s))
    res = []
    def rec(i, occ, P):
        while i < len(sites) and sites[i] in occ: i += 1
        if i == len(sites): res.append(P); return
        x, y = sites[i]
        for a, b in NB:
            tile = {(x + a + u, y + b + v) for u, v in NB}
            if not tile & occ: rec(i + 1, occ | tile, P + [(x + a, y + b)])
    rec(0, set(), [])
    return res
phases = [(e, c) for e in (1, -1) for c in range(5)]
lat = lambda e, c, X, Y: frozenset((x, y) for x in X for y in Y if (x + 2 * e * y - c) % 5 == 0)
R5 = range(-2, 3); cov = coverings(2)
rest = {frozenset(c for c in P if max(map(abs, c)) <= 2) for P in cov}
c2 = len(cov) == 10 and rest == {lat(e, c, R5, R5) for e, c in phases} and len(rest) == 10
c2 &= len({lat(e, c, range(5), range(4)) for e, c in phases}) == 10 and len({lat(e, c, range(4), range(5)) for e, c in phases}) == 10
# control: a covered plus-shaped ball of radius 1 is not rigid
small = coverings(1, [(a, b) for a, b in NB])
neg2 = len({frozenset(c for c in P if max(map(abs, c)) <= 1) for P in small}) > 10 or len(small) > 10
claim(2, c2 and neg2, f"rigidity: a covered 5x5 box has exactly {len(cov)} tilings, the ten phases. They differ on 5x4 and 4x5 boxes. Control: covering one cross allows {len(small)} tile sets")

# ---------------------------------------------------------------- claim 3: swap identity and cancellation
def apply_phi(t, psi, x, omega, which):
    """partial bra on D_x, result: dict on the complement of D_x"""
    Dx = ball2(t, x); r = defaultdict(int)
    pats = [omega] if which == 1 else [omega & ~t.T[j] for j in [x] + t.adj[x] if t.T[j] & ~omega == 0]
    for occ, a in psi.items():
        for pat in pats:
            if occ & Dx == pat: r[occ & ~Dx] += a
    return dict(r)
def ball2(t, x):
    m = 0
    for j in [x] + t.adj[x]: m |= t.T[j]
    return m
rng = random.Random(3781); c3 = True; ntests = 0; nontriv = 0
for L, v in ((6, 36), (7, 49)):
    t = Torus(L); pk = packings_by_vacancies(t, v); pm = max(len(P) for _, P in pk)
    psi = [state(pk, p) for p in range(pm + 1)]
    x = t.i(3, 3); Dx = ball2(t, x); bits = [i for i in range(t.n) if Dx >> i & 1]
    omegas = set()
    for p in range(1, pm + 1):
        for occ in psi[p]:
            if occ >> x & 1: omegas.add(occ & Dx)
    omegas = sorted(omegas); rng.shuffle(omegas)
    for om in omegas[:12] + [Dx]:
        for p in range(pm):
            a, b = apply_phi(t, psi[p + 1], x, om, 1), apply_phi(t, psi[p], x, om, 0)
            c3 &= a == b; ntests += 1; nontriv += bool(a)
# control: a pattern in which x is vacant violates the identity
om0 = ball2(t, x) & ~(1 << x); bad = False
for occ in list(psi[pm - 1])[:400]:
    om = occ & Dx
    if not om >> x & 1 and om:
        if any(apply_phi(t, psi[p + 1], x, om, 1) != apply_phi(t, psi[p], x, om, 0) for p in range(pm)): bad = True; break
# two patches on L = 10: alternating sum over a random integer operator that misses one patch is zero, one that meets both is not
t = Torus(10); pk = packings_by_vacancies(t, 10); psi = {p: state(pk, p) for p in (18, 19, 20)}
x, y = t.i(2, 2), t.i(7, 2); Dx, Dy = ball2(t, x), ball2(t, y); c3 &= Dx & Dy == 0
def bras(o, z):
    return {1: [o], 0: [o & ~t.T[j] for j in [z] + t.adj[z] if t.T[j] & ~o == 0]}
def altsum(supp, seed, omx, omy):
    mask = sum(1 << i for i in supp); bx, by = bras(omx, x), bras(omy, y)
    w = defaultdict(int)
    for occ, a in psi[20].items():
        if occ & Dx == omx and occ & Dy == omy: w[occ & ~(Dx | Dy)] += a
    tot = 0; each = []
    for a in (0, 1):
        for b in (0, 1):
            s = 0; norm = 0
            byrest = defaultdict(list)
            for occ, am in psi[18 + a + b].items(): byrest[occ & ~mask].append((occ & mask, am))
            for z, wz in w.items():
                for u in bx[a]:
                    for v in by[b]:
                        o = z | u | v
                        norm += wz * psi[18 + a + b].get(o, 0)
                        for xi, am in byrest.get(o & ~mask, ()):
                            s += wz * am * random.Random(f"{seed},{o & mask},{xi}").randint(-9, 9)
            tot += (-1) ** (a + b) * s; each.append((s, norm))
    return tot, each
full = (Dx, Dy); miss = meet = 0; used = 0
W2 = sum(a * a for a in [1]) 
for k in range(12):
    far = [i for i in range(t.n) if not Dx >> i & 1]; near = rng.sample([i for i in range(t.n) if Dy >> i & 1], 4)
    tot, each = altsum(rng.sample(far, 10) + near, k, *full); miss += tot != 0; used += any(s for s, _ in each)
    c3 &= len({n for _, n in each}) == 1 and each[0][1] > 0
    sx = rng.sample([i for i in range(t.n) if Dx >> i & 1], 7) + rng.sample([i for i in range(t.n) if Dy >> i & 1], 7)
    meet += altsum(sx, k, *full)[0] != 0
c3 &= miss == 0 and used > 0
claim(3, c3 and bad and meet > 0, f"swap identity exact in {ntests} cases ({nontriv} nonzero) on L=6,7. Two patches on L=10: {12 - miss}/12 random operators missing a patch cancel. Controls: vacant centre violates the identity, {meet}/12 operators meeting both patches do not cancel")

# ---------------------------------------------------------------- claim 4: clusters, filled sets, refilling
SEEDS = {24: [4261896,1065538,8654864,2163844,540705,4327688,1056834,8684048,2101380,590881,4210952,1183810,8422416,2367748,67649,4735504,135300,9471008,270594,2164808,541185,4329616,1082372,270625],
         22: [591940,2105600,295970,1052808,147969,526404,2171152,263170,1085576,131617,542724,2162960,266306,1065480,67617,270468,1081872,133185,532744,33826,1183872,16913]}
def phase_at(t, P, z):
    """phase of P in the covered 5x5 box at z, in coordinates relative to the site 0, None if it is no phase"""
    S = {(a, b) for a in R5 for b in R5 if t.i(z % t.L + a, z // t.L + b) in P}
    for e, c in phases:
        if S == lat(e, c, R5, R5): return (e, c)
def comps(items, adj):
    left = set(items); out = []
    while left:
        st = [left.pop()]; comp = set(st)
        while st:
            for j in adj(st.pop()):
                if j in left: left.discard(j); comp.add(j); st.append(j)
        out.append(comp)
    return out
def boxed(t, K):
    """(x0,y0,w,h) of a bounding box if K has an empty column and an empty row, else None"""
    r = []
    for co in ([k % t.L for k in K], [k // t.L for k in K]):
        s = sorted(set(co)); gaps = [((s[(i + 1) % len(s)] - s[i]) % t.L or t.L, s[(i + 1) % len(s)]) for i in range(len(s))]
        g, st = max(gaps); r.append((st, t.L - g + 1))
    return r if all(w <= t.L // 2 for _, w in r) else None
def check_packing(t, P, stat):
    P = set(P); occ = t.occ(P); U = [i for i in range(t.n) if not occ >> i & 1]
    N = set(j for u in U for j in t.box(u, 2)); good = True
    for K in comps(N, lambda j: t.adj8[j]):
        bb = boxed(t, K)
        if bb is None: stat['big'] += 1; continue
        stat['small'] += 1
        outside = comps(set(range(t.n)) - K, lambda j: t.adj[j])
        (x0, w), (y0, h) = bb; ref = t.i(x0 - 1, y0 - 1)
        O = next(c for c in outside if ref in c); hull = set(range(t.n)) - O
        bd = {j for z in hull for j in t.adj[z]} - hull
        good &= not bd & N
        ph = set()
        for z in bd:
            p = phase_at(t, P, z)
            if p is None: good = False; continue
            dx, dy = (z % t.L - x0 + 3) % t.L, (z // t.L - y0 + 3) % t.L
            ph.add((p[0], (p[1] + dx + 2 * p[0] * dy) % 5))
        good &= len(ph) == 1
        e, c = ph.pop()
        new = {z for z in hull if ((z % t.L - x0 + 3) % t.L + 2 * e * ((z // t.L - y0 + 3) % t.L) - c) % 5 == 0}
        P2 = (P - hull) | new; o2 = 0
        for z in P2: good &= not o2 & t.T[z]; o2 |= t.T[z]
        U2 = {i for i in range(t.n) if not o2 >> i & 1}
        good &= U2 == set(U) - hull and len(set(U) & hull) % 5 == 0
        own = len(set(U) & K); nested = any(u in hull and u not in K for u in U)
        good &= own % 5 == 0 and not (nested and own < 10)
        stat['nested'] += nested; stat['own5'] += own == 5; stat['own10+'] += own >= 10
    return good
stat = defaultdict(int); c4 = True; trials = 0
for L in (20, 22, 24, 30):
    t = Torus(L)
    base = {y * L + x for y, r in enumerate(SEEDS[L]) for x in range(L) if r >> x & 1} if L in SEEDS else {t.i(x, y) for x in range(L) for y in range(L) if (x + 2 * y) % 5 == 0}
    for k in range(150):
        P = set(base)
        for _ in range(rng.randint(1, 3)):
            z = rng.randrange(t.n); B = set(t.box(z, rng.randint(1, 3)))
            P -= B; cand = list(set(t.box(z, 4))); rng.shuffle(cand); occ = t.occ(P)
            for c in cand:
                if not occ & t.T[c]: P.add(c); occ |= t.T[c]
        c4 &= check_packing(t, P, stat); trials += 1
# a ring of holes around a hole: nested components
t = Torus(60); base = {t.i(x, y) for x in range(60) for y in range(60) if (x + 2 * y) % 5 == 0}
P = {c for c in base if not (9 <= max(abs(c % 60 - 30), abs(c // 60 - 30)) <= 11) and c != t.i(30, 30)}
c4 &= check_packing(t, P, stat); trials += 1
# control: refilling with a wrong phase must create overlaps or new vacancies
t = Torus(20); base = {t.i(x, y) for x in range(20) for y in range(20) if (x + 2 * y) % 5 == 0}
hull = set(t.box(t.i(10, 10), 4)); wrong = (base - hull) | {z for z in hull if (z % 20 + 2 * (z // 20)) % 5 == 1}
o = 0; clash = False
for z in wrong: clash |= bool(o & t.T[z]); o |= t.T[z]
claim(4, c4 and clash and stat['own10+'] > 0 and stat['nested'] > 0, f"clusters: {trials} random packings, {dict(stat)}. Boundary of each filled small cluster has one phase, refilling removes exactly its vacancies, all counts are multiples of 5. Control: a wrong phase overlaps")

# ---------------------------------------------------------------- claim 5: factorised local count used in Lemma 18
def exact_covers(t, target, lim=10 ** 6):
    res = []
    def rec(left, P):
        if not left: res.append(frozenset(P)); return
        # branch on the uncovered site with the fewest options among the first ones
        best = None; m = left; k = 0
        while m and k < 40:
            i = (m & -m).bit_length() - 1; m &= m - 1; k += 1
            o = [c for c in [i] + t.adj[i] if t.T[c] & ~left == 0]
            if best is None or len(o) < len(best): best = o
            if len(best) <= 1: break
        for c in best: rec(left & ~t.T[c], P + [c])
    rec(target, [])
    return res
L = 22; R = 7; t = Torus(L); org = t.i(10, 10); at = lambda a, b: t.i(10 + a, 10 + b)
star = {at(a, b) for a in range(-R - 1, R + 2) for b in range(-R - 1, R + 2) if (a + 2 * b) % 5 == 0 and any(max(abs(a + u), abs(b + v)) <= R for u, v in NB)}
LR = sum(1 << at(a, b) for a in range(-R, R + 1) for b in range(-R, R + 1))
instances = []
for Y in ([(a, b) for a in R5 for b in R5], [(a, b) for a in range(-3, 4) for b in range(-3, 3)]):
    Ym = sum(1 << at(a, b) for a, b in Y); g = {}
    for k in range(5):
        P = set(star); occ = t.occ(P); cand = list(range(t.n)); rng.shuffle(cand)
        for c in cand:
            if not occ & t.T[c]: P.add(c); occ |= t.T[c]
        zeta = occ & ~LR; w = len(exact_covers(t, occ)); tab = {}
        for miss5 in trial[len(Y)] if k else []: pass
        if k == 0:
            cells = [1 << at(a, b) for a, b in Y]; trial = {}
            picks = set()
            for c in range(t.n):
                if t.T[c] & ~Ym == 0: picks.add(t.T[c])
            while len(picks) < 120: picks.add(sum(rng.sample(cells, 5)))
            trial[len(Y)] = sorted(picks)
        for h in trial[len(Y)]: tab[h] = F(len(exact_covers(t, occ & ~h)), w)
        instances.append((w, tab == g if k else True)); g = tab
    c5tab = g
    nz = sum(v > 0 for v in g.values()); instances.append((nz, nz > 0 and all(v.denominator == 1 for v in g.values())))
c5 = all(b for _, b in instances)
claim(5, c5, f"local count of Lemma 18: for 2 regions Y and 5 random exteriors each, (number of tilings with a 5-site hole in Y)/w is an integer that does not depend on the exterior (L=22, R=7)")

# ---------------------------------------------------------------- claim 6: constants, and counts on small tori
def exp_lower(q, n=60):
    s = term = F(1)
    for k in range(1, n): term = term * q / k; s += term
    return s
# 4 log(120 e) < 23.16  <=>  120 < exp(4.79)
c6 = exp_lower(F(479, 100)) > 120 and not exp_lower(F(478, 100)) > 121
c6 &= (F(2237, 1000)) ** 2 > 5 and 13 * (1 + F(2237, 1000)) ** 2 < 137 and F(24) / 2 - F(2316, 200) > F(17, 1000) * 24
c6 &= -F(1, 10) + F(1, 80) + F(1, 40) < -F(1, 20) and F(376, 25) > 15 and F(1, 25 * 375) == F(15, 375 ** 2)
def counts(L):
    """A_p for all p by transfer over rows (states: last two rows of centres)"""
    full = (1 << L) - 1; rot = lambda a, k: ((a << k) | (a >> (L - k))) & full
    rows = [a for a in range(full + 1) if not a & rot(a, 1) and not a & rot(a, 2)]
    wide = {a: a | rot(a, 1) | rot(a, L - 1) for a in rows}
    nb = {a: [b for b in rows if not wide[a] & b] for a in rows}; pop = {a: bin(a).count('1') for a in rows}
    tot = defaultdict(int)
    for a in rows:
        if a and a != min(rot(a, k) for k in range(L)): continue
        m = len({rot(a, k) for k in range(L)})
        for b in nb[a]:
            st = {(a, b): {pop[a] + pop[b]: 1}}
            for _ in range(L - 2):
                new = {}
                for (u, v), poly in st.items():
                    for c in nb[v]:
                        if not c & u:
                            d = new.setdefault((v, c), {}); k = pop[c]
                            for q, n in poly.items(): d[q + k] = d.get(q + k, 0) + n
                st = new
            for (u, v), poly in st.items():
                if not wide[v] & a and not u & a and not v & b:
                    for q, n in poly.items(): tot[q] += m * n
    return [tot[p] for p in range(max(tot) + 1)]
print("   L  p_max  V_min  max_q log(A_q/A_(q+1))/L")
for L in range(6, 11):
    A = counts(L); pm = len(A) - 1
    c6 &= all(a > 0 for a in A) and L * L - 5 * pm <= 4 * L - 4 and A[1] == L * L
    c6 &= all((q + 1) * A[q + 1] <= (L * L - 5 * q) * A[q] for q in range(pm))
    c6 &= all(A[pm - i] >= math.comb(pm, i) for i in range(pm + 1))
    if L in (6, 7):
        t = Torus(L); pk = packings_by_vacancies(t, L * L); ref = [0] * (pm + 1)
        for _, P in pk: ref[len(P)] += 1
        c6 &= ref == A
    if L == 10: c6 &= pm == 20 and A[20] == 10
    print(f"  {L:2d}  {pm:4d}  {L*L-5*pm:4d}   {max(math.log(A[q]/A[q+1]) for q in range(pm))/L:.4f}", flush=True)
claim(6, c6, "constants: 4 log(120e) < 23.16, 13(1+sqrt5)^2 < 137, 24/2 - 23.16/2 > 0.017*24 and the exponents of section 6 (exact rationals). Exact counts for L=6..10 satisfy V_min <= 4L-4 and the counting inequalities")
print("ALL PASS" if ok_all else "SOME CLAIM FAILED")
sys.exit(0 if ok_all else 1)
E
(time timeout 110 python3 -I verify.py) 2>&1 | cut -c1-420 | tail -30

description:
Write the checker and run it
````

### TOOL RESULT  2027-01-01T08:30:08

````
CLAIM 1: PASS multiplicity lemma: eliminant has degree 6 and leading coefficient -7 (exact). Largest multiplicity in full lists (L: packings, max) {6: (6016, 1), 7: (147519, 1), 10: (3310, 10)}
CLAIM 2: PASS rigidity: a covered 5x5 box has exactly 10 tilings, the ten phases. They differ on 5x4 and 4x5 boxes. Control: covering one cross allows 13 tile sets
CLAIM 3: PASS swap identity exact in 182 cases (104 nonzero) on L=6,7. Two patches on L=10: 12/12 random operators missing a patch cancel. Controls: vacant centre violates the identity, 12/12 operators meeting both patches do not cancel
CLAIM 4: PASS clusters: 601 random packings, {'big': 409, 'small': 135, 'nested': 1, 'own5': 1, 'own10+': 134}. Boundary of each filled small cluster has one phase, refilling removes exactly its vacancies, all counts are multiples of 5. Control: a wrong phase overlaps
CLAIM 5: PASS local count of Lemma 18: for 2 regions Y and 5 random exteriors each, (number of tilings with a 5-site hole in Y)/w is an integer that does not depend on the exterior (L=22, R=7)
   L  p_max  V_min  max_q log(A_q/A_(q+1))/L
   6     6     6   0.4702
   7     8     9   0.4002
   8    10    14   0.3310
   9    13    16   0.3407
  10    20     0   0.3584
CLAIM 6: PASS constants: 4 log(120e) < 23.16, 13(1+sqrt5)^2 < 137, 24/2 - 23.16/2 > 0.017*24 and the exponents of section 6 (exact rationals). Exact counts for L=6..10 satisfy V_min <= 4L-4 and the counting inequalities
ALL PASS

real	0m8.485s
user	0m8.434s
sys	0m0.045s
````

## ASSISTANT  2027-01-01T08:30:47

The checker passes in about 9 seconds. I'll tidy it, then run the final prior-work searches in parallel.

### TOOL CALL Bash  2027-01-01T08:30:51

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/verify.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("W2 = sum(a * a for a in [1]) \n","")
r("        for miss5 in trial[len(Y)] if k else []: pass\n","")
r("    c5tab = g\n","")
r("        c4 &= check_packing(t, P, stat); trials += 1\n# a ring","""        c4 &= check_packing(t, P, stat); trials += 1
    for k in range(25):
        P = set(base) - set(rng.sample(sorted(base), rng.randint(1, 4)))
        c4 &= check_packing(t, P, stat); trials += 1
# a ring""")
open('out/verify.py','w').write(s)
E
cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -c PASS check_output.txt; grep 'CLAIM 4' check_output.txt | cut -c1-200; cd ..
T=/TOOLS
python3 -I $T/list_issues.py PC-3781 | tail -4 | cut -c1-300
python3 -I $T/list_citing.py 2601.14206 --grep scar,spacing,quasilocal 2>&1 | tail -25 | cut -c1-220; date -u

description:
Clean the checker, rerun it, and repeat the issue and citation searches
````

### TOOL CALL WebSearch  2027-01-01T08:30:52

````
query:
equal energy spacing quantum many-body scar towers quasilocal Hamiltonian exponentially decaying interactions locality forces proof

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T08:30:53

````
query:
doctoral thesis OR zenodo OR github.io quantum many-body scars tower equal spacing exponential tails "scar" cluster creation operator square lattice close packing

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T08:30:53

````
query:
perfect Lee codes radius 1 torus packing number crosses plus-shaped pentomino number of near-perfect packings Z_n x Z_n entropy defects

mode:
standard
````

### TOOL RESULT  2027-01-01T08:31:02

````
exit 0
7
CLAIM 4: PASS clusters: 701 random packings, {'big': 475, 'small': 218, 'nested': 1, 'own5': 67, 'own10+': 151}. Boundary of each filled small cluster has one phase, refilling removes exactly its vaca
  [PC-3781] Solution: Exponential spacing accuracy through all but O(L log L) levels of the square-lattice cross tower
  Result: I bound the deviation from the prescribed affine spectrum by $`C J\exp(-c_\mu L)`$ simultaneously up to this threshold. The proof uses a uniform $`2^{24}`$ bound on covering multiplicities and a local repacking argument costing the exponential of a perimeter times a logarithm. The number o

2 issue(s) name PC-3781
== public issues that name 2601.14206: 7
  #17109 2026-12-31  [Solution review] #15590 — PC-3627: Confirmed correct (partial sufficient structure giving volume-uniform Ω(|λ|^{-2/3}) persistenc  type:solution-review
  #17084 2026-12-31  [Solution review] #438 — PC-3072: Confirmed correct for periodic chain; open-chain branch solves pre-correction Eq. (94) boundary   type:solution-review
  #9426 2026-12-26  [Challenge] PC-3778: settled[] omits pre-freeze N-site obstruction from listed source arXiv:2510.24713, statement widens arXiv:260  type:challenge,challenge-partly-upheld
  #7460 2026-12-25  [PC-3781] Solution: Exponential spacing accuracy through all but O(L log L) levels of the square-lattice cross tower  type:solution,no-checker,accepted
  #498 2026-12-11  [PC-3060] Solution: A finite rung test for the periodic AKLT scar tower  type:solution,checker-passed,accepted
  #438 2026-12-10  [PC-3072] Solution: Single-lift decomposition of local AKLT scar Hamiltonians under both boundary conditions  type:solution,checker-passed,accepted
  #287 2026-12-06  [PC-3073] Solution: Locality forces equal spacing of the periodic AKLT scar tower  type:solution,checker-passed,accepted
== papers that cite 2601.14206: 6, 3 with scar/spacing/quasilocal
  2026-10-07  Correspondence between Asymptotic Quantum Many-Body Scars in Closed Systems and Diffusive Nambu-Goldstone Modes in Open Systems  2610.09662
  2026-04-13  Scar subspaces stabilized by algebraic closure: Beyond equally-spaced spectra and exact solvability  2604.11015
  2026-01-16  Any local Hamiltonian with ferromagnetic quantum many-body scars has a generalized Shiraishi-Mori form  2601.11806
Fri Jan  1 08:31:02 UTC 2027
````

### TOOL RESULT  2027-01-01T08:31:08

````
Web search results for query: "perfect Lee codes radius 1 torus packing number crosses plus-shaped pentomino number of near-perfect packings Z_n x Z_n entropy defects"

Links: [{"title":"ui.ac.ir","url":"https://ui.ac.ir/Dorsapax/FileManager/UserFiles/Sub_192/PERFECT%20CODES%20IN%20THE%20LEE%20METRIC%20AND%20THE%20PACKING%20OF%20POLYOMINOES2155.pdf"},{"title":"rutgers.edu","url":"https://sites.math.rutgers.edu/~zeilberg/EM24/projects/proj8.pdf"},{"title":"Perfect codes in the lp metric","url":"https://arxiv.org/pdf/1506.02517"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1109.3475"},{"title":"# ERROR-CORRECTING CODES AND MINKOWSKI'S CONJECTURE","url":"https://www.sav.sk/journals/uploads/0317155807horak.pdf"},{"title":"The Golomb--Welch conjecture for arbitrary centre sets","url":"https://arxiv.org/pdf/2610.34291"},{"title":"On cube tilings of tori and classification of perfect codes in the maximum metric","url":"https://ar5iv.arxiv.org/html/1512.05908"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10353957"},{"title":"cmrr-star.ucsd.edu","url":"https://cmrr-star.ucsd.edu/static/saritsite/journalPapers/tilingCross.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1412.5797"}]

The search covered the classical theory of perfect Lee codes of radius 1, but not the specific items you asked about (counting near-perfect packings, entropy, or defects on Z_n × Z_n tori).

- **Radius-1 cross tilings:** A radius-1 Lee sphere is a plus-shaped cross, and a tiling of the plane by these crosses forms a perfect code. Tilings of Euclidean space by crosses with arms of length one are also known as Lee spheres with radius one, and such a tiling forms a perfect code.
- **Torus packings:** Golomb and Welch showed that q Lee spheres of radius r, in two dimensions, can be used to tile the q x q torus. For r = 1 that gives a perfect packing when the torus side is 2r²+2r+1 = 5, the case of five crosses on a 5×5 torus. The same source notes that a packing of a torus by crosses like this has no unused cells.
- **Existence limits:** A perfect Lee code in Z^n exists for positive integers n, r if and only if n ≤ 2 or r = 1. So radius 1 is the case where perfect codes exist in every dimension.
- **Counting and entropy:** None of the results I retrieved counts near-perfect or defect-containing packings on Z_n × Z_n tori, and none gives entropy values. For that you would need a more targeted search, for example on counting tilings of tori by crosses or on transfer-matrix entropy for dimer-like or polyomino tilings.


````

### TOOL RESULT  2027-01-01T08:31:08

````
Web search results for query: "equal energy spacing quantum many-body scar towers quasilocal Hamiltonian exponentially decaying interactions locality forces proof"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.14206v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.14206"},{"title":"Locality forces equal energy spacing of quantum many-body scar towers","url":"https://arxiv.org/html/2601.14206v1"},{"title":"Locality forces equal energy spacing of quantum many-body scar towers","url":"https://arxiv.org/pdf/2601.14206"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2001.03839"},{"title":"Exhaustive Characterization of Quantum Many-Body Scars using Commutant Algebras","url":"https://arxiv.org/pdf/2209.03377"},{"title":"Published January 12, 2020 | Version Submitted","url":"https://authors.library.caltech.edu/101673"},{"title":"Unified structure for exact towers of scar states in the AKLT and other models","url":"https://authors.library.caltech.edu/records/xh6bj-gf612"},{"title":"Published May 15, 2020 | Version Published","url":"https://authors.library.caltech.edu/records/5wk3b-1yk90"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10226183"}]

The main hit is a January 2026 arXiv preprint, "Locality forces equal energy spacing of quantum many-body scar towers" by O'Dea, Gioia, Moudgalya, and Motrunich (arXiv:2601.14206). It is a v1 preprint and I did not check for peer review.

- **Main result:** The authors prove that if all Dicke states are exact eigenstates of an extensive local Hamiltonian, their energies must be equally spaced. In particular, we prove that if the full set of Dicke states are exact eigenstates of an extensive local Hamiltonian, then their energies must necessarily be equally spaced.
- **Proof basis:** The argument builds on recent results about parent Hamiltonians of the W state, plus general algebraic structure behind quasiparticle towers. Our proof builds on recent results concerning parent Hamiltonians of the $W$ state, together with general algebraic structures underlying such quasiparticle towers.
- **Generality:** The authors extend the result to bounded-degree graphs, including regular lattices in any dimension and expander graphs, and to k-local interactions with a bounded number of terms per site. We further demonstrate that this equal spacing property extends to local Hamiltonians defined on arbitrary bounded-degree graphs, including regular lattices in any spatial dimension and expander graphs. Hamiltonians with $k$-local interactions and a bounded number of interaction terms per site are also encompassed by our proof.
- **Dynamical consequence:** Equal spacing implies frozen entanglement for states inside the scar manifold. Any state initialized entirely within the quantum many-body scar manifold exhibits completely frozen entanglement dynamics under any local Hamiltonian for which those scars are exact eigenstates.
- **Origin:** The question grew out of an equal spacing conjecture from earlier work on scar towers. For certain towers of QMBS, this included an equal spacing conjecture that all extensive local Hamiltonians that contain those QMBS as eigenstates necessarily have them equally spaced in the spectrum.

I did not find anything on exponentially decaying (quasilocal) interactions specifically. The search results cover strictly local and bounded-degree settings, so a quasilocal extension would need a separate check of the full paper. I also did not find a summary of the Hamiltonian classes beyond those listed above.


````

### TOOL RESULT  2027-01-01T08:31:08

````
Web search results for query: "doctoral thesis OR zenodo OR github.io quantum many-body scars tower equal spacing exponential tails "scar" cluster creation operator square lattice close packing"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2601.14206v1"},{"title":"Locality forces equal energy spacing of quantum many-body scar towers","url":"https://arxiv.org/html/2601.14206v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.14206"},{"title":"Locality forces equal energy spacing of quantum many-body scar towers","url":"https://arxiv.org/pdf/2601.14206"},{"title":"Tower of quantum scars in a partially many-body localized system","url":"https://ar5iv.labs.arxiv.org/html/2301.01681"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2411.01270v2"},{"title":"Published January 12, 2020 | Version Submitted","url":"https://authors.library.caltech.edu/101673"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2301.01681"},{"title":"Published May 15, 2020 | Version Published","url":"https://authors.library.caltech.edu/records/5wk3b-1yk90"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2007.10380"}]

The search didn't turn up a doctoral thesis, Zenodo record, or github.io page on the specific topic. I used a shortened query, since the original had search operators and several long phrases. The results were mostly arXiv papers.

The most relevant hit is a January 2026 arXiv preprint, "Locality forces equal energy spacing of quantum many-body scar towers" by O'Dea, Gioia, Moudgalya, and Motrunich. It argues that locality forces equal spacing in scar towers. It also says the equal-spacing property extends to local Hamiltonians defined on arbitrary bounded-degree graphs, including regular lattices in any spatial dimension and expander graphs. That paper is the closest match to your "tower equal spacing" and "square lattice" terms. It does not appear to mention cluster creation operators or close packing, so I can't confirm those parts of your query from these results.

Other results:
- The Dicke tower is the simplest example. The same preprint notes that all known models with QMBS towers have equal energy spacing between consecutive states in the tower.
- Sanada, Miao, and Katsura (arXiv:2411.01270) build scar towers from integrable boundary states. They report that the tower of QMBS found in this study possesses a restricted spectrum generating algebra (RSGA) structure, indicating that QMBS are equally spaced in energy.
- Iversen and Nielsen (arXiv:2301.01681) construct a disordered spin-1/2 chain with a scar tower. They use a method for finding parent Hamiltonians that have equally spaced scar states.

To find the thesis or code repositories, I'd suggest searching Zenodo, university thesis repositories, or github.io pages with terms like "cluster creation operator," "close-packed dimers" or "close packing," and "scar tower." I can run a more targeted search if you want.


````

### TOOL CALL Bash  2027-01-01T08:33:02

````
command:
cd /WORK; cat > work/axis.py <<'E'
import sys,random,itertools
NB=((0,0),(1,0),(-1,0),(0,1),(0,-1))
# vertical wall: cylinder y in Z5, x in [0,w); phase A=x+2y=cA for x<=3, B for x>=w-4 ; maximise tiles
def wall(vertical,j,w):
    best=None
    def key(x,y): return (x,y%5) if vertical else (y,x%5)   # (along normal, periodic)
    def T(n,t): return [((n+a),(t+b)%5) for a,b in NB]
    ph=lambda n,t:(n+2*t)%5 if vertical else (t+2*n)%5
    fixed=[(n,t) for n in range(-5,w+5) for t in range(5) if (n<2 and ph(n,t)==0) or (n>=w-2 and ph(n,t)==j%5)]
    occ=set()
    for c in fixed:
        for s in T(*c):
            if s in occ: return None
            occ.add(s)
    sites=[(n,t) for n in range(0,w) for t in range(5) if (n,t) not in occ]
    best=[len(sites)+1,None]
    def rec(i,occ,v,P):
        if v>=best[0]: return
        while i<len(sites) and sites[i] in occ: i+=1
        if i==len(sites): best[0]=v;best[1]=list(P);return
        n,t=sites[i]
        for a,b in NB:
            c=(n+a,(t+b)%5)
            if not 0<=c[0]<w: continue
            tt=T(*c)
            if all(s not in occ for s in tt) : rec(i+1,occ|set(tt),v,P+[c])
        rec(i+1,occ|{(n,t)},v+1,P)
    rec(0,occ,0,[])
    return best[0]
for w in (6,7,8,9,10):
    print(w,'vertical',[wall(True,j,w) for j in range(1,5)],'horizontal',[wall(False,j,w) for j in range(1,5)],flush=True)
E
timeout 100 python3 -I work/axis.py

description:
Search for axis-parallel periodic walls
````

### TOOL RESULT  2027-01-01T08:33:02

````
6 vertical [5, 10, 5, 5] horizontal [5, 5, 5, 10]
7 vertical [5, 10, 5, 5] horizontal [5, 5, 5, 10]
8 vertical [5, 10, 5, 5] horizontal [5, 5, 5, 10]
9 vertical [5, 10, 5, 5] horizontal [5, 5, 5, 10]
10 vertical [5, 10, 5, 5] horizontal [5, 5, 5, 10]
````

### TOOL CALL Bash  2027-01-01T08:33:19

````
command:
cd /WORK; cat >> work/axis.py <<'E'
E
python3 -I - <<'E'
src=open('/WORK/work/axis.py').read().split("for w in (6,7")[0].replace("return best[0]","return best")
exec(src)
W={}
for r in (3,4):
    W[r]=(wall(True,r,6)[1],wall(False,2*r%5,6)[1]); print(r,W[r])
def build(L):
    r=L%5; P=set(); x0=y0=L-3
    T=lambda c:[((c[0]+a)%L,(c[1]+b)%L) for a,b in NB]
    vert,hor=W[r]; cand=[]
    for x in range(2,L-3):
        for y in range(2,L-3):
            if (x+2*y)%5==0: cand.append((x,y))
    # strip tiles, plus fixed tiles at n<2 (phase) and n>=4 (phase j) are lattice tiles of the square
    far=lambda u:8<=u<=L-9
    c2=[]
    for n in range(-3,9):
        for u in range(L):
            x=(n+x0); t=(u+3*x0)%5
            on=(n,t) in vert or (n<2 and (n+2*t)%5==0) or (n>=4 and (n+2*t-r)%5==0)
            if on and far(u): c2.append((x%L,u))
            t=(u+2*y0)%5
            on=(n,t) in hor or (n<2 and (t+2*n)%5==0) or (n>=4 and (t+2*n-2*r)%5==0)
            if on and far(u): c2.append((u,(n+y0)%L))
    occ=set(); clash=0
    for c in c2+cand:
        if c in P: continue
        t=T(c)
        if any(s in occ for s in t): clash+=1; continue
        P.add(c); occ|=set(t)
    return L*L-len(occ),clash
for L in range(23,80): 
    if L%5 in(3,4): v,c=build(L); print(L,v,v-2*L,c,end=' | ')
E

description:
Build explicit packings with about 2L vacancies
````

### TOOL RESULT  2027-01-01T08:33:20

````
3 ([(2, 4)], [(2, 1)])
4 ([(2, 4)], [(2, 1)])
23 149 103 0 | 24 156 108 0 | 28 159 103 0 | 29 166 108 0 | 33 169 103 0 | 34 176 108 0 | 38 179 103 0 | 39 186 108 0 | 43 189 103 0 | 44 196 108 0 | 48 199 103 0 | 49 206 108 0 | 53 209 103 0 | 54 216 108 0 | 58 219 103 0 | 59 226 108 0 | 63 229 103 0 | 64 236 108 0 | 68 239 103 0 | 69 246 108 0 | 73 249 103 0 | 74 256 108 0 | 78 259 103 0 | 79 266 108 0 |
````

### TOOL CALL Bash  2027-01-01T08:33:53

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/proof.md').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("Moreover $S$ may be taken empty if (i) $5$ divides $L$, or (ii) $\\mu\\ge 24$.","Moreover $S$ may be taken empty if (i) $5$ divides $L$, or (ii) $\\mu\\ge12$, or (iii) $L\\equiv1\\pmod5$ and $\\mu\\ge6$.")
r("2. If $5\\mid L$, or if $\\mu\\ge24$, the same","2. In the cases (i), (ii), (iii) the same")
r("This is the complete statement asked for, in these two cases.","This is the complete statement asked for, in these cases.")
r("**Open.** For $L\\not\\equiv0\\pmod 5$ and $\\mu<24$ I do not","**Open.** For $L\\not\\equiv0\\pmod 5$ and $\\mu<12$ ($\\mu<6$ if $L\\equiv1$) I do not")
r("**Lemma 11.** $L^2-5p_{max}=:V_{min}\\le4L-4$. Let","""**Lemma 11.** Let $V_{min}=L^2-5p_{max}$. Then $V_{min}\\le4L-4$. Moreover $V_{min}\\le v_LL+C_6$ with $v_L=0$ if $5\\mid L$, $v_L=1$ if $L\\equiv1$, and $v_L=2$ if
$L\\equiv2,3,4\\pmod5$. Let""")
r("$V_{min}\\le L^2-(L-2)^2$. For the second part","""$V_{min}\\le L^2-(L-2)^2$.

Let $L=5m+r$ with $r\\in\\{0,1,2\\}$. Take all centres with $(u+2v\\bmod L)\\in\\{2,7,\\dots,5m-3\\}$. The tile at a centre of level $n=u+2v\\bmod L$ covers one site of each of the levels $n-2,\\dots,n+2$. Each level has $L$ sites, and a site
$z$ of level $n+i$, $|i|\\le2$, is covered by exactly one tile of level $n$ (its centre is $z$ minus the unit vector or zero vector of level $i$). So the levels $0,\\dots,5m-1$ are covered exactly once, and $V=rL$.

Let $r\\in\\{3,4\\}$. On the strip $\\mathbb Z\\times\\mathbb Z_5$ with coordinates $(n,t)$ take the centres with $n\\le1$, $n+2t\\equiv0$, the centre $(2,4)$, and the centres with $n\\ge4$, $n+2t\\equiv r$. These tiles are disjoint and leave exactly 5 sites uncovered. The same holds for the centres with
$n\\le1$, $t+2n\\equiv0$, the centre $(2,1)$, and the centres with $n\\ge4$, $t+2n\\equiv2r$. This is a finite check (`verify.py`, claim 4), since everything is a phase for $n\\le1$ and for $n\\ge4$. Use the phase $u+2v\\equiv0$ in the open square $0\\le u,v<L$. Across the line $u=L$ the same packing
reads $(u-L)+2v\\equiv0$, so the phase changes from $0$ to $r$. Across $v=L$ it changes from $0$ to $2r$. Insert the first pattern along the line $u=L-3+n$ with $t=v+3(L-3)$ and the second along $v=L-3+n$ with $t=u+2(L-3)$. Leave out all tiles of both patterns with the coordinate along the wall at distance at most 8 from the crossing of the two walls. Outside a box of fixed
size around the crossing there is exactly one vacancy for each row and one for each column. So $V\\le2L+C_6$.

For the next part""")
r("$V=V_q=V_{min}+5s\\le4L+5s$. Let","$V=V_q=V_{min}+5s\\le4L+5s$, and also $V\\le v_LL+C_6+5s$. Let")
r("Here $\\lambda=4\\log(120e)<23.16$ and $\\delta_L\\to0$.","Here $\\lambda=v_L\\log(120e)$, which is less than $11.58$ for $v_L=2$ and less than $5.79$ for $v_L=1$, and $\\delta_L\\to0$.")
r("$(120e)^V\\le e^{\\lambda L}e^{5s\\log(120e)}=e^{\\lambda L+o(L)}$","$(120e)^V\\le e^{\\lambda L}(120e)^{C_6+5s}=e^{\\lambda L+o(L)}$")
r("Numerically $4\\log(120e)=23.149\\ldots$","Numerically $\\log(120e)=5.7874\\ldots$")
r("For $\\mu\\ge24$ we have $\\mu/2-\\lambda/2\\ge\\mu/2\\cdot(1-23.16/24)>0.017\\mu$.","If $\\mu\\ge12$, or if $v_L=1$ and $\\mu\\ge6$, then $\\frac\\mu2-\\frac\\lambda2\\ge\\frac\\mu2(1-\\frac{5.79}6)>0.017\\mu$.")
r("for all $p<p_{max}$ if $5\\mid L$ or $\\mu\\ge24$. $\\square$","for all $p<p_{max}$ in the cases (i), (ii), (iii). $\\square$")
r("**Proof of Theorem A (ii), (i) and of","**Proof of Theorem A (i), (ii), (iii) and of")
r("From now on $5\\nmid L$ and $\\mu<24$.","From now on $5\\nmid L$ and $\\mu<12$.")
r("Let $5\\nmid L$ and $\\mu<24$. Choose","Let $5\\nmid L$ and $\\mu<12$. (For $\\mu\\ge12$ take $S=\\emptyset$.) Choose")
assert '24' in s
open('out/proof.md','w').write(s)
v=open('out/verify.py').read()
def q(a,b):
    global v
    assert v.count(a)==1,a; v=v.replace(a,b)
q("claim(4, c4 and clash","""# explicit packings with about 2L vacancies for L = 3, 4 mod 5 (Lemma 11), and r L for L = r mod 5, r = 0, 1, 2
def wall_centres(r, vertical):
    for n in range(-6, 14):
        for u in range(5):
            k = n + 2 * u if vertical else u + 2 * n
            if (n <= 1 and k % 5 == 0) or (n >= 4 and (k - (r if vertical else 2 * r)) % 5 == 0) or (n, u) == ((2, 4) if vertical else (2, 1)): yield n, u
for r in (3, 4):
    for vertical in (True, False):
        o = [(n + a, (u + b) % 5) for n, u in wall_centres(r, vertical) for a, b in NB]
        c4 &= len(o) == len(set(o)) and sum((n, u) not in set(o) for n in range(-4, 12) for u in range(5)) == 5
wall_const = defaultdict(set)
for L in list(range(23, 75)):
    t = Torus(L); r = L % 5; P = set()
    if r <= 2: P = {t.i(x, y) for x in range(L) for y in range(L) if (x + 2 * y) % L % 5 == 2 and (x + 2 * y) % L < L - r}
    else:
        for n, u in wall_centres(r, True): P |= {t.i(L - 3 + n, y) for y in range(8, L - 8) if (y + 3 * (L - 3) - u) % 5 == 0}
        for n, u in wall_centres(r, False): P |= {t.i(x, L - 3 + n) for x in range(8, L - 8) if (x + 2 * (L - 3) - u) % 5 == 0}
        P |= {t.i(x, y) for x in range(2, L - 3) for y in range(2, L - 3) if (x + 2 * y) % 5 == 0}
    v = t.n - bin(t.occ(P)).count('1')     # occ() raises an error if two tiles overlap
    wall_const[r].add(v - (2 * L if r > 2 else r * L))
c4 &= all(len(x) == 1 for x in wall_const.values())
claim(4, c4 and clash""")
q("Control: a wrong phase overlaps\")","Explicit packings for L=23..74 have V - v_L L = {({r: list(x)[0] for r, x in sorted(wall_const.items())})}. Control: a wrong phase overlaps\")")
q("# 4 log(120 e) < 23.16  <=>  120 < exp(4.79)","# log(120 e) < 5.79  <=>  120 < exp(4.79)")
q("F(24) / 2 - F(2316, 200) > F(17, 1000) * 24","all(F(m, 2) - k * F(579, 200) > F(17, 1000) * m for m, k in ((12, 2), (6, 1)))")
q("constants: 4 log(120e) < 23.16, 13(1+sqrt5)^2 < 137, 24/2 - 23.16/2 > 0.017*24","constants: log(120e) < 5.79, 13(1+sqrt5)^2 < 137, mu/2 - v_L*5.79/2 > 0.017 mu at mu = 12 (v_L=2) and mu = 6 (v_L=1)")
open('out/verify.py','w').write(v)
E
grep -n '24' out/proof.md | grep -v '2^{24}\|2\^{-24}' | cut -c1-160
cd out; (time python3 -I verify.py > check_output.txt) 2>&1 | grep -E 'real|rror'; grep -E 'CLAIM|Trace|ALL' check_output.txt | cut -c1-60; grep 'CLAIM 4' check_output.txt | cut -c150-520

description:
Improve the threshold in the proof and checker, rerun
````

### TOOL RESULT  2027-01-01T08:34:02

````
47:$1+D_7(s)+D_7(-1-s)$ has degree 6 and leading coefficient $-7$. So there are at most 6 values of $s$, at most 12 of $x$, and at most 24
48:pairs $(x,y)$. All such $z$ lie in one space $Z$ of dimension at most 24. Choose at most 24 coordinates that are jointly injective on $Z$. A
108:$\varepsilon r^2/5-24r/5\ge 1$, since $\varepsilon r\ge30$ gives $\varepsilon r^2/5\ge6r$. So we can insert exactly $\delta+1$ of them, the first ones in a 
214:*Proof.* (a) Put $\ell=\log(L^2/(6s))$ and $\theta=\log(240e)$. For large $L$ (then $s$ is large) and $s\leq \varepsilon_1L^2$ we have $k^*\le s/2+44+55s/L\
real	0m9.116s
CLAIM 1: PASS multiplicity lemma: eliminant has degree 6 and
CLAIM 2: PASS rigidity: a covered 5x5 box has exactly 10 til
CLAIM 3: PASS swap identity exact in 182 cases (104 nonzero)
CLAIM 4: PASS clusters: 701 random packings, {'big': 475, 's
CLAIM 5: PASS local count of Lemma 18: for 2 regions Y and 5
CLAIM 6: PASS constants: log(120e) < 5.79, 13(1+sqrt5)^2 < 1
ALL PASS
r has one phase, refilling removes exactly its vacancies, all counts are multiples of 5. Explicit packings for L=23..74 have V - v_L L = {0: 0, 1: 0, 2: 0, 3: 103, 4: 108}. Control: a wrong phase overlaps
````

### TOOL CALL Bash  2027-01-01T08:34:38

````
command:
cd /WORK; mkdir -p out/src out/runs; rmdir out/src out/runs
cat > out/README.md <<'E'
# PC-3781: equal spacing of the cross tower with exponential tails

**Status: partial result.** The whole question is answered (yes) for $5\mid L$, for $\mu\ge12$, and for $L\equiv1\pmod5$ with $\mu\ge6$. For other $L$ and smaller $\mu$ a bounded number of gaps near
close packing stays open.

## Result

$H_L=\sum_Xh_X$ is Hermitian with $\sup_i\sum_{X\ni i}e^{\mu\,diam X}\|h_X\|\le J$ on the $L\times L$ torus, and all nonzero $(Q^+)^p|0\rangle$ are exact eigenvectors with energies $E_p$, $0\le p\le p_{max}(L)$.
Put $G_p=E_{p+1}-E_p$. For every $\mu>0$ there are $L_0,K,c>0$, which depend only on $\mu$, such that for all $L\ge L_0$

$$|G_p-G_0|\le Je^{-cL}\quad\text{for all }p<p_{max}\text{ outside a set }S(L,\mu),\qquad |S|\le K\le C(1+\mu^{-2}).$$

The set $S$ does not depend on $H$. It lies in the last $C_0L/\log L$ levels, with $C_0$ absolute. It is empty if $5\mid L$, if $\mu\ge12$, or if $L\equiv1\pmod5$ and $\mu\ge6$. In these cases
$\max_p|E_p-E_0-p(E_1-E_0)|\le L^2Je^{-cL}\to0$ over **all** levels.

## Claims

1. At most $2^{24}$ packings have the same covered set. So the norm of a tower state is the number of packings up to this factor.
2. A covered $5\times5$ box has exactly ten tilings, the ten lattice phases.
3. Swap identity around one covered site. It holds at every density and bounds each second difference of $E_p$ by $e^{-\mu L/2}$ (dilute levels: $e^{-\mu L/4}$) times a ratio of packing numbers $A_q/A_{p+2}$ and a power of $L$.
4. Small vacancy clusters have a multiple of 5 vacancies and can be refilled. The smallest number of vacancies is at most $2L+C$ for every $L$.
   With counting this gives $A_q\le CL^2A_{q+1}$ below the last $C_0L/\log L$ levels, and $A_q\le e^{o(L)}A_{q+1}$ for all levels if $5\mid L$.
5. Crossing an exceptional level: inside a large covered box the gap is given by a local formula that does not depend on the level.
6. Constants used for the thresholds on $\mu$, and exact counts for small $L$.

The theorem for all large $L$ is proved in `proof.md`. `verify.py` checks the finite statements (claims 1, 2, 6 and the wall patterns in 4) exactly, and it tests the identities and lemmas of claims 3, 4, 5 on exact finite instances. A PASS line says nothing more than that.

## Reproduce

`python3 -I verify.py` (standard library only, about 10 seconds). The output is in `check_output.txt`.

## Comparison with earlier results

- Issue #7460 (the closest earlier result) proves the exponential bound for all levels with at least $C_\mu L\log L$ vacancies. Its constant depends on $\mu$, and no statement is made for the remaining $O_\mu(L\log L)$ levels. Here all but at most $K(\mu)$ gaps are covered, for some $L$ and $\mu$ all of them. The multiplicity bound $2^{24}$ is taken from #7460.
- Issue #14006 treats all levels when each term acts on at most $c_\mu L^{3/2}/\sqrt{\log L}$ sites. Here there is no restriction on the supports.
- O'Dea, Gioia, Moudgalya and Motrunich (arXiv:2601.14206) prove exact equal spacing for strict finite range and leave quasilocal Hamiltonians open.

## What stays open

For $L\equiv1,2,3,4\pmod5$ and small $\mu$: whether the at most $K(\mu)$ gaps in $S$ also agree with $G_0$. By Theorem B of `proof.md` this follows for every $\mu$ if $\log(A_q/A_{q+1})=o(L)$ holds for the last $C_0L/\log L$ levels. This is a pure counting question about nearly perfect packings of crosses on the torus. I have no proof and no counterexample.
The constants $C,C_0,L_0$ are not optimised and $L_0$ is far beyond practical sizes.
E
cat > /tmp/mk3781.py <<'E'
import json,sys
d=dict([setup field],claim="partial result",
title="Yes at all levels if 5|L or mu>=12. For every mu>0 all but K(mu) top gaps are equal up to exp(-cL)",
open_part="The quasilocal case of the cross tower on the square torus, including the levels near close packing that earlier submissions left out. It is settled for 5|L, for mu>=12, and for L=1 mod 5 with mu>=6, and otherwise up to a bounded number of gaps.",
builds_on="#7460 (multiplicity bound 2^24, reproduced with proof). #14006 is compared but not used.",
result="Let $G_p=E_{p+1}-E_p$. For every $\\mu>0$ there are $K$ and $c>0$ depending only on $\\mu$ such that for all large $L$ the bound $|G_p-G_0|\\le J e^{-cL}$ holds for every $p<p_{max}$ outside a set $S(L,\\mu)$ with at most $K\\le C(1+\\mu^{-2})$ elements. The set $S$ does not depend on the Hamiltonian and lies in the last $C_0L/\\log L$ levels, with $C_0$ absolute. It is empty if 5 divides $L$, if $\\mu\\ge 12$, or if $L\\equiv 1$ mod 5 and $\\mu\\ge 6$. In these cases $\\max_p|E_p-E_0-p(E_1-E_0)|\\le L^2Je^{-cL}$ over all levels up to close packing, which answers the question with yes. No restriction on the supports and no translation invariance is needed. The proof uses an exact swap identity around one covered site, which reduces the problem to ratios of packing numbers, and a refilling argument for vacancy clusters. For other $L$ and small $\\mu$ the at most $K$ gaps in $S$ stay open. They would follow from $\\log(A_q/A_{q+1})=o(L)$ for the numbers $A_q$ of packings with $q$ crosses.",
checker_note="verify.py checks the finite statements exactly (eliminant, rigidity of a covered 5x5 box, wall patterns, constants) and tests the swap identity, the refilling lemma and the local count on exact finite instances, with negative controls. The theorem for all large L rests on the written proof.",
sources=["O'Dea, Gioia, Moudgalya, Motrunich, arXiv:2601.14206, https://arxiv.org/abs/2601.14206, tower definition, strict-range theorem, open question in Section V.3",
"Q. Qian, public issue 7460 and its proof, https://github.com/OpenRSI-Foundation/physics-commons/issues/7460, multiplicity bound 2^24 and closest earlier result",
"F.-Y. Kuang, public issue 14006, https://github.com/OpenRSI-Foundation/physics-commons/issues/14006, comparison (bounded support sizes)",
"Mazel, Stuhl, Suhov, arXiv:1909.11648, https://arxiv.org/abs/1909.11648, background on defects in dense hard-core lattice packings, not used in the proof",
"Mazel, Stuhl, Suhov, arXiv:2011.14156, https://arxiv.org/abs/2011.14156, background, not used in the proof"],
software="Python %s, standard library only"%sys.version.split()[0],
notes=["Method: swap identity at one covered site, second differences with two far sites, refilling of vacancy clusters, entropy count near close packing, local gap formula in a covered box.",
"Hypotheses: Hermitian H, all nonzero tower states exact eigenvectors, exponentially weighted interaction norm at most J, L at least L0(mu).",
"Open: the gaps in S for L=1,2,3,4 mod 5 and small mu. No proof and no counterexample.",
"Closest earlier result: issue 7460, which covers all levels with at least C_mu L log L vacancies. New: all but K(mu) gaps, the full range for 5|L, for mu>=12, and for L=1 mod 5 with mu>=6, and the reduction of the rest to a counting statement.",
"Constants are absolute but not optimised. L0 is far beyond practical sizes."],[setup field])
assert len(d['title'])<=110
json.dump(d,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
E
python3 -I /tmp/mk3781.py out/summary.json
cat >> out/sources.md <<'E'
- Searches on 2027-01-01 (public issue search, papers citing arXiv:2601.14206, three web searches on quasilocal equal spacing, on theses, Zenodo and personal pages, and on near-perfect packings of crosses). Nothing stronger than issues #7460 and #14006 was found. Result lists only, no further source was opened in this step.
E
cat >> out/log.md <<'E'
- 2027-01-01 07:25 to 08:06 Studied the top levels. Exact minima: no packing with 39 or fewer vacancies at L=28 and with 41 or fewer at L=29, minimum 44 at L=27.
  Numerical study of wall tensions and of networks of walls. It suggests leading costs L, 5L/3, 5L/3, 2L for L = 1, 2, 3, 4 mod 5. Not proved and not used.
- Dead end: lower bounds for the vacancy number from straight closed lines and from theta graphs give only 1.47 and 1.18 per unit length for L = 2 and L = 3 mod 5. They do not reach 5/3.
- 2027-01-01 08:07 to 08:14 Stopped two long searches (L=34 and a tilted torus) before they finished. No result from them is used.
- 2027-01-01 08:22 Found that the swap identity holds around one covered site at every density. Checked that a covered 5x5 box has exactly ten tilings.
- 2027-01-01 08:28 Wrote the full proof: ratios of packing numbers, bounded number of exceptional levels, local gap formula.
- 2027-01-01 08:30 Checker written and passed. Public issue search and web searches repeated, nothing stronger found.
- 2027-01-01 08:35 Explicit packings with at most 2L+C vacancies. The threshold improved from mu >= 24 to mu >= 12, and mu >= 6 for L = 1 mod 5.
- Dead end: no argument was found that removes the exceptional levels for L = 2, 3, 4 mod 5 and small mu. It would need the exact structure of the densest packings.
E
date -u; grep -n ';' out/README.md out/proof.md out/log.md out/sources.md out/summary.json | cut -c1-120
grep -nE 'notes_plan\.md|brief|notes_literature\.md|notes\.md|list_issues\.py|[setup file]|grade' out/* | cut -c1-120

description:
Write README, result file, log and sources, and check style
````

### TOOL RESULT  2027-01-01T08:34:38

````
Fri Jan  1 08:34:38 UTC 2027
````

### TOOL CALL Bash  2027-01-01T08:35:19

````
command:
cd /WORK; python3 -I - <<'E'
s=open('out/log.md').read()
a="give only 1.47 and 1.18 per unit length for L = 2 and L = 3 mod 5. They do not reach 5/3."
assert a in s
s=s.replace(a,"give at most about 1.48 per unit length for L = 2 mod 5 and 1.05 for L = 3 mod 5. They do not reach 5/3.")
s=s.replace("2027-01-01 08:35 Explicit","2027-01-01 08:33 Explicit")
s+="- 2027-01-01 08:36 Read the proof again line by line with the edge cases (p = 0, s = 1, 5 dividing L, L = 1 and 2 mod 5). Final run of the checker.\n"
open('out/log.md','w').write(s)
E
cat >> notes.md <<'E'
## SELF-ATTACK (08:36)
- Bounds direction: lambda uses UPPER bound of V_min and log(120e)<5.79 (checked by Taylor lower bound of e^4.79>120). (1+sqrt5)^2*13<137 upper. OK.
- PASS lines: finite statements only, README says so. Theorem for large L = written proof.
- Edges: p=0 (Lemma 4 needs p'>=2, ok), s=1 with 5|L (J_q=0), s=2 (binom(pmax,1)), s<=400 in (1), levels with V>L^2/4, mixed dense/dilute triple ok.
- Model: same H norm, all p up to pmax, diam in any metric >= l_inf. Full answer only for 5|L, mu>=12, L=1 mod 5 & mu>=6. Claim type partial.
- Closest earlier: #7460, named in README/summary.json. Searches repeated 08:31.
- Remaining idea for L=1 mod 5, all mu: row identity 3e_i+e_{i-1}+e_{i+1}+v_i=1 tight => wall of steps (-2,1),(1,2), closure forces only (-2,1). Needs classification of near-tight strips.
E
cd out; python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],len(d['title']),d['software'])"; ls
python3 -I /TOOLS/list_issues.py PC-3781 | tail -1; grep -c ';' README.md proof.md log.md sources.md summary.json; date -u

description:
Correct the log, record the self-check, final checker run and issue search
````

### TOOL RESULT  2027-01-01T08:35:29

````
exit 0
ALL PASS
[setup value] partial result 98 Python 3.12.9, standard library only
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
2 issue(s) name PC-3781
README.md:0
proof.md:0
log.md:0
sources.md:0
summary.json:0
Fri Jan  1 08:35:29 UTC 2027
````

### TOOL CALL Bash  2027-01-01T08:35:43

````
command:
cd /WORK; sed -i 's/^- 2027-01-01 08:36 Read/- 2027-01-01 08:35 Read/' out/log.md; tail -2 out/log.md | cut -c1-120
M=[agent-state path redacted]
cat > $M/pc3781-state.md <<'E'
---
name: pc3781-state
description: Outcome of the PC-3781 session of 2027-01-01 and the one remaining obstacle
metadata:
  type: project
---
PC-3781 finished 2027-01-01 as a [setup value] partial result (all levels for 5|L, mu>=12, L=1 mod 5 with mu>=6, otherwise all but K(mu) gaps).
**Why:** the full answer needs log(A_q/A_{q+1})=o(L) near close packing, which needs the exact structure of the densest cross packings for L=2,3,4 mod 5.
**How to apply:** on a continuation start from `notes.md` and work only on that counting statement. L=1 mod 5 looks the easiest (row identity tight, closure forces one rigid wall).
E
echo '- [PC-3781 state](pc3781-state.md) — partial result done, remaining obstacle is a counting statement' >> $M/MEMORY.md; ls

description:
Fix the log time and save a short memory note
````

### TOOL RESULT  2027-01-01T08:35:43

````
- Dead end: no argument was found that removes the exceptional levels for L = 2, 3, 4 mod 5 and small mu. It would need 
- 2027-01-01 08:35 Read the proof again line by line with the edge cases (p = 0, s = 1, 5 dividing L, L = 1 and 2 mod 5)
notes_statement.md
code
code_search.md
dl
input
notes.md
out
notes_plan.md
notes_literature.md
runs
setup_record.json.lock
work
````

### TOOL CALL Bash  2027-01-01T08:35:47

````
command:
cd /WORK; sed -i 's/removes the exceptional levels for L = 2, 3, 4 mod 5 and small mu/removes the exceptional levels for L = 1, 2, 3, 4 mod 5 and small mu/' out/log.md; grep -c 'L = 1, 2, 3, 4 mod 5 and small' out/log.md; ps aux | grep -E 'code/(exist 34|tilt 44)' | grep -v grep | wc -l

description:
Correct one log line and confirm no jobs remain
````

### TOOL RESULT  2027-01-01T08:35:47

````
1
0
````

## ASSISTANT  2027-01-01T08:35:48

Done.

## USER  2027-01-01T08:45:38

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T08:45:41

````
command:
cd /WORK; date -u; ls -la review* out; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the review
````

### TOOL RESULT  2027-01-01T08:45:42

````
Fri Jan  1 08:45:42 UTC 2027
-rw-rw-r-- 1 user user 9111 Jan  1 08:45 notes_review.md

out:
total 84
drwxrwxr-x 2 user user  4096 Jan  1 08:35 .
drwxrwxr-x 8 user user  4096 Jan  1 08:45 ..
-rw-rw-r-- 1 user user  3523 Jan  1 08:34 README.md
-rw-rw-r-- 1 user user  1584 Jan  1 08:35 check_output.txt
-rw-rw-r-- 1 user user  2692 Jan  1 08:35 log.md
-rw-rw-r-- 1 user user 36562 Jan  1 08:33 proof.md
-rw-rw-r-- 1 user user  3469 Jan  1 08:34 summary.json
-rw-rw-r-- 1 user user  1598 Jan  1 08:34 sources.md
-rw-rw-r-- 1 user user 19641 Jan  1 08:33 verify.py
  89 1605 9111 notes_review.md
[setup line removed]
Closest earlier result: Public issue #7460 (Q. Qian, 2026-12-25, accepted), proof.md at commit d99625f: bound J exp(-c_mu L) for all levels with at least C_mu L log L uncovered sites, all supports, all L. Next: #14006 (F.-Y. Kuang, 2026-12-29), all levels when every term acts on at most c_mu L^(3/2)/sqrt(log L) sites.
[setup line removed]

## Does it settle the whole question? (parts of input/problem.json)

1. "Does max_p |E_p(L) - E_0(L) - p(E_1(L) - E_0(L))| tend to zero as L grows?" PARTLY SETTLED.
   - Settled (yes) along L divisible by 5, every mu > 0, all p <= pmax: Theorem A (i), bound L^2 J exp(-cL).
   - Settled (yes) for all large L when mu >= 12, and for L = 1 mod 5 when mu >= 6: Theorem A (ii), (iii).
   - Not settled for L = 1,2,3,4 mod 5 with smaller mu. There the theorem gives all gaps except a set S of at most K(mu) <= C(1 + mu^-2) levels that
     does not depend on H. The maximum over p runs over these levels too, so the question stays open there.
2. "Establish a bound uniform over p" PARTLY SETTLED, same split. Where it holds, it is uniform over all p up to pmax and over all admissible H.
3. "or construct an admissible interaction family with persistent nonlinearity" NOT TOUCHED (no counterexample is claimed).

Narrowing check. Model, tower, norm and energies are the ones of the problem. The proof uses the l-infinity torus diameter, which is smaller than the
graph diameter, so the hypothesis of the problem implies the one used (proof.md line 13, correct direction). No translation invariance, no bound on
support size, Hermiticity not even needed. "For large L" is what the question asks. The only narrowing is the range of (L mod 5, mu), and the
submission states it in the first line of the README and in summary.json. So "partial result" is right and no claim has to be changed.

## What I checked and how

Checker. Copied verify.py to ref/run and ran `python3 -I verify.py`: ALL PASS in 9.0 s, output identical to check_output.txt (diff empty).
The constants are tested with exact rationals (exp(4.79) > 120 by a partial sum of positive terms, the right direction). No interval or floating point
step enters a proof. Floats appear only in the printed column max log(A_q/A_(q+1))/L, which is information and not a claim. The PASS lines test finite
statements and instances. The README says so. Not circular.

Own code (ref/ref_check.py, written from the formulas, output in runs/ref_check.log):
- L = 6: 6016 packings, pmax 6, V_min 6, top counts 2709, 1008, 60, max log ratio/L 0.4702. L = 7: 147519 packings, pmax 8, V_min 9, top counts
  42532, 11298, 686, ratio 0.4002. All agree with check_output.txt. Largest multiplicity of a covered set is 1 on both.
- Lemma 2 (swap) as a full vector identity at x = 0 for all patterns at once: 0 mismatching levels on L = 6 (3120 nonzero entries) and L = 7
  (77310). Nothing is produced above pmax. Two-patch form phi1 phi1' Psi_(p+2) = phi0 phi0' Psi_p on L = 7 with x = (0,0), y = (3,3): 0 mismat
[... 5729 more characters cut ...]
````

## ASSISTANT  2027-01-01T08:45:50

The review found nothing fatal and five minor points. I am fixing points 1, 2, 3 and 5, and making the note on non-explicit constants (point 4) visible in `summary.json` too.

### TOOL CALL Bash  2027-01-01T08:46:02

````
command:
cd /WORK; python3 -I - <<'E'
import json
def edit(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a); s=s.replace(a,b)
    open(f,'w').write(s)
edit('out/README.md',[
("times a ratio of packing numbers $A_q/A_{p+2}$ and a power of $L$.","times the square root of a ratio of packing numbers $A_q/A_{p+2}$ and a power of $L$ (Proposition 5)."),
("Here there is no restriction on the supports.","Here there is no restriction on the supports. The two results are not comparable. #14006 also covers the exceptional levels in $S$ when its support bound holds, and this result does not. This result covers Hamiltonians with larger supports, and #14006 does not."),
("The constants $C,C_0,L_0$ are not optimised and $L_0$ is far beyond practical sizes.","The constants $C,C_0,K,c,L_0$ are not given explicitly and are not optimised. $L_0$ is far beyond practical sizes. The explicit numbers are the thresholds 12 and 6 for $\\mu$."),
])
edit('out/proof.md',[
("Outside a box of fixed\nsize around the crossing there is exactly one vacancy for each row and one for each column. So $V\\le2L+C_6$.",
"""Outside a box of fixed
size around the crossing there is exactly one vacancy for each row and one for each column. Near the crossing use coordinates relative to the site $(L-3,L-3)$, say $u=L-3+a$ and $v=L-3+b$ modulo $L$. There the phase of the square reads
$a+2b\\equiv-3(L-3)$, and the two wall patterns have $t\\equiv b+4(L-3)$ and $t\\equiv a+3(L-3)$ modulo 5. On the far sides of the walls $L$ is subtracted from a coordinate, which again changes these residues only by multiples of $L$. So the packing in the box around the crossing
depends only on $L$ mod 5, and its number of vacancies there is the same for all large $L$ in a residue class. Hence $V\\le2L+C_6$ with one constant $C_6$. As a check, `verify.py` (claim 4) builds these packings for all $L\\equiv3,4$ with $23\\le L\\le74$ and finds $V-2L=103$ for $L\\equiv3$ and $V-2L=108$ for
$L\\equiv4$ in every case."""),
])
edit('out/verify.py',[('print("   L  p_max  V_min  max_q log(A_q/A_(q+1))/L")','print("   L  p_max  V_min  max_q log(A_q/A_(q+1))/L   (last column: information only, rounded to nearest, not part of a claim)")')])
d=json.load(open('out/summary.json'))
d['builds_on']="#7460 (multiplicity bound 2^24, reproduced with proof). #14006 is compared but not used. The two results are not comparable."
n=d['notes']; i=[k for k,x in enumerate(n) if x.startswith('Constants')][0]
n[i]="The constants C, C_0, K, c and L0 are not given explicitly and are not optimised. L0 is far beyond practical sizes. Explicit are only the thresholds 12 and 6 for mu."
n.insert(i,"Comparison with issue 14006: not comparable. It covers all levels, also those in S, when each term acts on at most c_mu L^(3/2)/sqrt(log L) sites. Here the supports are unrestricted, but the gaps in S are not controlled.")
n[0]=n[0].replace("second differences with two far sites","second differences with two far sites (bounded by the square root of a ratio of packing numbers)")
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
cd out; python3 -I verify.py > check_output.txt; echo exit $?; grep -E '^CLAIM|ALL|L  p_max' check_output.txt | cut -c1-90; grep -o 'Explicit packings.*}' check_output.txt
D=$(date -u +'%Y-%m-%d %H:%M')
cat >> log.md <<E
- $D Corrections after an independent review, which found no gap in the proof. The README now says "square root of a ratio" for the second difference. Lemma 11 now explains why the constant
  at the wall crossing depends only on L mod 5. The comparison with issue #14006 says that the two results are not comparable. The note on constants that are not explicit is extended, and the table of count ratios is marked as information. The claims did not change. Checker rerun, all claims pass.
E
grep -n 'ratio' README.md summary.json | cut -c1-170
grep -c ';' README.md proof.md log.md sources.md summary.json; grep -lE 'notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|notes\.md|list_issues\.py' *; cd ..
python3 -I /TOOLS/list_issues.py PC-3781 | tail -1
echo "## $D notes_review.md points 1,2,3,5 fixed, 4 stated more plainly. Claims unchanged." >> notes.md

description:
Apply the review fixes, rerun the checker, update the deliverables
````

### TOOL RESULT  2027-01-01T08:46:12

````
exit 0
CLAIM 1: PASS multiplicity lemma: eliminant has degree 6 and leading coefficient -7 (exact
CLAIM 2: PASS rigidity: a covered 5x5 box has exactly 10 tilings, the ten phases. They dif
CLAIM 3: PASS swap identity exact in 182 cases (104 nonzero) on L=6,7. Two patches on L=10
CLAIM 4: PASS clusters: 701 random packings, {'big': 475, 'small': 218, 'nested': 1, 'own5
CLAIM 5: PASS local count of Lemma 18: for 2 regions Y and 5 random exteriors each, (numbe
   L  p_max  V_min  max_q log(A_q/A_(q+1))/L   (last column: information only, rounded to 
CLAIM 6: PASS constants: log(120e) < 5.79, 13(1+sqrt5)^2 < 137, mu/2 - v_L*5.79/2 > 0.017 
ALL PASS
Explicit packings for L=23..74 have V - v_L L = {0: 0, 1: 0, 2: 0, 3: 103, 4: 108}
README.md:20:3. Swap identity around one covered site. It holds at every density and bounds each second difference of $E_p$ by $e^{-\mu L/2}$ (dilute levels: $e^{-\mu L/4
summary.json:7: "result": "Let $G_p=E_{p+1}-E_p$. For every $\\mu>0$ there are $K$ and $c>0$ depending only on $\\mu$ such that for all large $L$ the bound $|G_p-G_0|\\le 
summary.json:18:  "Method: swap identity at one covered site, second differences with two far sites (bounded by the square root of a ratio of packing numbers), refilling o
README.md:0
proof.md:0
log.md:0
sources.md:0
summary.json:0
2 issue(s) name PC-3781
````

## ASSISTANT  2027-01-01T08:46:16

Done.
