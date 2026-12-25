# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-3471. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T08:24:49 to 2026-12-25T12:25:48.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T08:24:50

[Instruction text removed. It starts the work on PC-3471 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T08:24:52

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-3471 | head -40
````

### TOOL RESULT  2026-12-25T08:24:53

````
Fri Dec 25 08:24:52 UTC 2026
.:
total 100
drwxrwxr-x   7 user user  4096 Dec 25 08:24 .
drwxrwxr-x 535 user user 20480 Dec 25 08:24 ..
-rw-rw-r--   1 user user  8181 Dec 24 22:42 notes_statement.md
drwxrwxr-x   9 user user  4096 Dec 25 08:13 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 22:42 out
-rw-rw-r--   1 user user  5915 Dec 24 22:42 notes_plan.md
-rw-rw-r--   1 user user  7922 Dec 25 08:14 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 22:40 runs
drwxrwxr-x   3 user user  4096 Dec 25 08:13 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 08:24 ..
-rw-rw-r-- 1 user user    2 Dec 25 00:16 accepted_results.json
-rw-rw-r-- 1 user user 3845 Dec 25 00:16 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 00:16 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 00:16 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 22:42 .
drwxrwxr-x 7 user user 4096 Dec 25 08:24 ..
-rw-rw-r-- 1 user user 3008 Dec 25 08:14 log.md
-rw-rw-r-- 1 user user 2177 Dec 25 08:14 sources.md
   60  1011  5915 notes_plan.md
   81  1425  8181 notes_statement.md
   80  1303  7922 notes_literature.md
  221  3739 22018 total
0 issue(s) name PC-3471
````

### TOOL CALL Bash  2026-12-25T08:24:53

````
command:
cd /WORK; cat notes_plan.md | head -150; echo ------; head -c 9000 notes_statement.md
````

### TOOL RESULT  2026-12-25T08:24:53

````
[setup line removed]

## Main target
The question has two parts. Both must be answered.
- Part (i), equivalence. Target theorem: the equivalence is false. For n=3 (and other |n| >= 3) there are rational data with h>0, d>0, all six residue signs correct and the four equations exact, but F_1 is not symmetric. The opposite direction (F_1 symmetric implies the four equations) should be proved. A strong form also says for which n the equivalence holds (the data suggest |n| <= 2).
- Part (ii), signs. Target theorem: the length and residue conditions with the four equations do imply w_1, w_3, w_4 > 0 and w_2 < 0 on the whole open rods. This must be proved on both branches of solutions (symmetric branch and extra branch).

## What counts as settled
1. One exact rational counterexample to (i), checked by a short program in rational arithmetic. This is in hand.
2. A complete proof of (ii), or an exact counterexample to (ii). A proof on the symmetric branch alone is not enough, because (ii) as stated does not assume symmetry.

## Routes
Route A (preferred)
1. Counterexample to (i). Done, exact. See Probe.
2. Four equations with h>0, d>0 imply either F_1 symmetric, or d+nq=0 and h+pA=0 (the extra branch). OPEN as a proof, routine in kind (ideal membership or hand elimination). Strong numerical support.
3. Extra branch is rational in (u,b,v). Follows by hand from step 2 (short derivation in the brief).
4. D rod, |n| >= 1, both branches. PROVED here. N_3 is a quadratic with leading coefficient (n^2-1)/2 >= 0 and is negative at both ends, so it is negative between them.
5. H rod, symmetric branch. PROVED here by inertia (argument in the brief).
6. R rod, symmetric branch. PROVED here from the residue signs and the residue sum 1/2.
7. L rod, symmetric branch. OPEN. It is enough to show h+(1-ua)-nq >= 0. This is the hardest step.
8. D rod for n=0. OPEN, looks easy. The extra branch is empty for n=0.
9. L, H, R rods on the extra branch. OPEN, but only polynomial inequalities in three variables (u,b,v) and n.

Route B: skip step 2. Prove the signs directly from the four equations, the residue inequalities and the explicit quadratics N_i. All steps open, but all are finite real algebra.

Route C: connectedness. Show that a sign change needs a double root somewhere in the moduli space and exclude it there. Open, two hard steps. Use only as a fallback.

## Probe
- Exact counterexample at n=3: (a,b,u,v,d,p,q) = (611133/625000, -1/250, 49/50, -4/7, 1337184783/78125000000, -33/2450, -445728261/78125000000). h = 8631381/218750000. The four equations hold exactly in rational arithmetic. Delta = 0.1535. The residues are w1@z1 -0.546, w2@z1 -0.00533, w2@z2 +2.55e-5, w3@z2 +113.6, w3@z3 -1.12, w4@z3 +0.0115, all with the required sign. F_1-F_1^T at k=-1 has entries -5.7e-6, 7.3e-4, -2.1e-3 in the original basis. A second program in the original basis at 60 digits agrees.
- A less marginal one at n=4: (u,b,v) = (24/25, -1/40, -3/5). Others found at n=5, 10 and -4.
- Extra branch, dense scan: valid points for n=3, 4, 10. No valid point in 12 million samples for n=1 and n=2 together.
- Signs: no violation in 379230 valid symmetric samples, nor in later runs with 1497505 more, nor on the extra branch (several million valid points). Three early alarms were rounding errors, cleared at 60 digits.
- Converse of (i): 55817 valid symmetric samples, no failure (n=0 may be missing from this run, see Risks).
- For n = 1, -1, 2, -2, 3, 5, -7 every asymmetric solution with positive lengths satisfied d+nq=0 and h+pA=0 to 1e-11.
- L rod: 1-ua-nq stayed positive on all valid samples of both branches, so h+(1-ua)-nq > 0 there.

## The bar
- arXiv:2012.00381, end of Section 2.1: states both parts as a conjecture and says the authors could not prove it. Known only in special cases (static, J_2=0, J_2+nJ_1=0) and numerically.
- arXiv:2008.12761, Conjectures 1 and 2: parent conjectures for general rod structure. Remark 3 belo
[... 10102 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:24:53

````
command:
cd /WORK; head -c 9000 notes_literature.md; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-25T08:24:54

````
[setup line removed]
Closest earlier result: J. Brofos, github.com/JamesBrofos/5d-vacuum-black-holes, commit 043074b (27 Nov 2026) and tag research-record, notes/exceptions-nonzero.md (n=3 rational witness, last paragraph) and RESULTS.md line 39. It already gives an exact counterexample to part (i).

## Summary
- Part (i), "the four equations do not imply symmetry": KNOWN. The same extra branch, with an exact n=3 point, has been public since 27 November 2026.
- Part (ii), whole-rod signs: no public proof or counterexample found. Still worth the work.
- The exact statement "off the extra branch the four equations do imply symmetry": not found. Worth doing as support for (ii).
- The full-answer case for this problem now rests on (ii). A result that only disproves (i) should not be released as new.

## Target 1: disproof of the equivalence, part (i)
Abstract statement: let F(k) be a product of three transfer factors with simple poles, depending on 7 real parameters. Under h>0, d>0 and six residue signs, four given polynomial equations do not imply F = F^T.

Found:
- Brofos, notes/exceptions-nonzero.md. The fiber is 1 - w1(w1 - n f0) = 0. In our notation this is u(u - np) = 1, that is uT = 1. The note derives n f1 = -d, that is d + nq = 0. These are our extra-branch relations. It is a rational three-parameter family (w, v, e), like ours in (u, b, v).
- The published n=3 point is (d, p, q, a, b, u, v) = (1940253/40000000, -13/380, -646751/40000000, 949943/1000000, -57/500000, 19/20, -213/380). The note says all six endpoint signs hold and gives a nonzero constant entry of P(x)(F_L - F_L^T). RESULTS.md line 39 says the left-rod matrix "violates (16), so it does not represent a vacuum spacetime". (16) is the symmetry equation.
- I checked this point with my own exact program (`scripts/check_public_witness.py`) against the definitions in the problem entry. The four equations hold exactly, h and d are positive, all six residues have the required sign, d+nq = 0 and h+pA = 0 exactly, and F_1 is not symmetric. So it is a direct counterexample to (i) as stated here.
- The same note proves that the extra branch has no admissible point for |n| = 2, and notes/n1-horizon-sign.md does the same for |n| = 1. For every |n| >= 3 the note shows an admissible family. The range "|n| >= 3" in the plan is therefore public too.
- The author does not present it as a disproof of the conjecture. notes/residues.md (end of the section before "Exact checks") still lists the equivalence and the interior signs as open conjectures. The mathematical content is public all the same.

Opposite direction (F_1 symmetric implies the four equations): essentially known. arXiv:2008.12761 states the converse for finite rods after Conjecture 1 (cache lines 1709-1713). github.com/Medrov/PC-3473, physical-bridge.md Section 2, derives the four equations from symmetry in the n=1 problem.

Still new: little. The plan's n=4, 5, 10, -4 points are further points on a public family. A proof of failure of symmetry on the whole branch would be a small extension.

## Target 2: signs on the whole open rods, part (ii)
Abstract statement: four functions w_i(k) = N_i(k)/((k-z1)(k-z2)(k-z3)) with N_i quadratic. The residue signs at the ends of the intervals and the four equations force a fixed sign of w_i on each whole interval.

Found:
- arXiv:2012.00381, end of Section 2.1 (cache lines 225-284): conjectured, not proved.
- Brofos, notes/residues.md: formulas for the six residues. It says sufficiency of the residue signs for the interior signature "remain[s]" a conjecture. Only the other direction (interior signs imply residue signs) is used.
- The research-record tag tests open rods by root counts and Bernstein coefficients at single points and on some five-rod families. I found no four-rod theorem of the needed kind there. I searched its 245 notes by keyword and did not read them all.
- arXiv:2612.14969 lists signature conditions as separate requirements (cache lines 2635 and 2671).
- General theory (sign
[... 3921 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:24:57

````
command:
cd /WORK; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:2500])"; ls scripts runs dl; cat out/log.md | tail -30; cat out/sources.md; wc -l scripts/*.py; cat scripts/ringF.py | head -90; python3 -c "import sympy,numpy,scipy;print(sympy.__version__,numpy.__version__,scipy.__version__)"; which Singular magma maple gp sage M2; nproc
````

### TOOL RESULT  2026-12-25T08:24:58

````
id : PC-003471
no : 3471
title : Equivalence of reduced moduli-space equations and automatic rod-signature positivity for unbalanced L(n,1) black lenses
summary : For a family of five-dimensional black holes with lens-shaped horizons, are certain matrix equations equivalent and do they guarantee a physical geometry?
statement : Use mass units M=3π/4 for candidate boundary data of a five-dimensional stationary, asymptotically flat, biaxisymmetric vacuum black hole. In the fixed basis of 2π-periodic rotations the rods from left to right are an axis L with vector (0,1), a horizon H, an axis D with vector (n,1), and an axis R with vector (1,0), for integer n. Let the ordered endpoints be z₁=0, z₂=h, z₃=h+d. Take real parameters (a,b,u,v,d,p,q) with h=1−ua−vb>0 and d>0. In physical data (a,b) are normalized angular momenta, (u,v)/√2 are the horizon angular velocities, and (p,q) are normalized Ernst potentials of D.

Define L₁=I₃, L₂=[[-u/√2,-v/√2,1],[1,0,0],[0,1,0]], L₃=[[1,0,0],[0,1,0],[0,-n,1]], and L₄ to exchange the last two coordinates of I₃. Write B(x,y)=(√2 x,2y) as a column. At each endpoint the columns cᵢ(z) for the adjacent rods, in left-to-right order, are
z₁: B(v−p,−va−q), 0
z₂: 2√2 (a,b), 0
z₃: B(p,q), B(−u+np,ub−nd−n²q).
Here zero denotes the two-component zero column. Define Xᵢ(z,k)=Lᵢ[[-I₂,cᵢ(z)],[0,2(k−z)]]Lᵢ⁻¹, Pᵢ(k)=Xᵢ(zᵢ,k)⁻¹Xᵢ₊₁(zᵢ,k), and C=diag(−1,1,−1). Set Fᵢ=−(P₁⋯Pᵢ₋₁)⁻¹ C⁻¹(Pᵢ⋯P₃)ᵀ with empty products equal to I₃. Let wᵢ be the bottom diagonal entry of Lᵢ⁻¹FᵢLᵢ⁻ᵀ. At each finite left or right endpoint of an axis require the residue of wᵢ to be positive or negative, respectively. For H require negative on the left and positive on the right.

Set A=b+na, B₀=n+b(u−nv), T=u−np and Δ=(1−ua)(1−a(u−nv))−Ap+[2nd−ub+(n²−1)q]B₀. Under these length and residue assumptions, prove or disprove that the rational identity F₁=F₁ᵀ is equivalent to the four equations
a=u−ub(v−p)+(d+nq)T
b=−p+(1−ua)(v−p)−qT
pΔ=d(A−B₀T)
qΔ=−B₀d².
Also determine whether the length and residue conditions together with these four equations imply wᵢ>0 throughout each open axis rod and w₂<0 throughout the open horizon rod. These are the determinant sign conditions because the corresponding metric-block determinant is −1/wᵢ. Conical balance may be imposed separately.
field : gravitation
sub : black-holes-uniqueness-and-stability
also : ['mathematical_physics']
tags : ['higher-dimensional black holes', 'black lenses', 'Belinski-Zakharov integrability', 'rod structure', 'moduli space', 'five-dimensional general relativity']
type : conjecture
status : open
recently_solved : False
year : 2021
evidence : E2
tier : open_problem
checked : 2026-12-01
sources : [{'venue': 'JHEP 02 (2021) 005', 'year': 2021, 'url': 'https://arxiv.org/abs/2012.00381', 'role': 'posed'}]
verification : expert
settled : [{'text': 'Constructs the Breitenlohner-Maison monodromy matrix and Riemann-Hilbert factorization reconstructing the singly rotating (J_2 = 0) Chen-Teo conically singular black lens, without resolving the doubly spinning moduli-space equivalence conjecture.', 'url': 'https://arxiv.org/abs/2510.02093', 'locator': ''}]
difficulty : 3
importance : 1
entry_point : Verify the claimed symmetry identity and four equations in the singly rotating case already solved by Sakamoto and Tomizawa.
importance_why : Would establish the moduli-space equations and metric regularity for doubly spinning black lenses, advancing five-dimensional black hole classification.
dl:
armas
brofos
ghs
irsi
medrov
rr
thesis

runs:
asym.log
check_n3.log
comp0.log
comp1.log
comp2.log
comp3.log
comp4.log
ex-1.log
ex-2.log
ex1.log
ex2.log
ex3.log
ex4.log
exactpts.log
famsym.log
gen.log
hp.log
lead.log
lead2.log
lemmaA.log
lemmaS.log
lemmahp.log
member1.log
member2.log
member3.log
n0_-1.1.log
n0_-1.2.log
n0_-2.1.log
n0_-2.2.log
n0_-7.1.log
n0_-7.2.log
n0_0.1.log
n0_0.2.log
n0_0.3.log
n0_0.4.log
n0_1.1.log
n0_1.2.log
n0_2.1.log
n0_2.2.log
n0_3.1.log
n0_3.2.log
n0_5.1.log
n0_5.2.log
num1.log
num10.log

[... 7803 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:24:58

````
command:
cd /WORK; cat runs/asym.log | head -c 5000; echo; cat runs/lead.log | head -c 5000; echo; head -c 3000 runs/famsym.log; ls dl/*
````

### TOOL RESULT  2026-12-25T08:24:58

````
0 1 k^2 59 16*(a - b*p*u + b*u*v + d*n*p - d*u + n**2*p*q - n*q*u - u)
0 1 k^1 359 -16*(-a**2*u + a*b*p*u**2 - a*b*u**2*v - 2*a*b*v - a*d*n*p*u + a*d*u**2 + a*d - a*n**2*p*q*u + a*n*q*u**2 + a*u**2 + a + 2*b**2*p*u*v - 2*b**2*u*v**2 - b*d*n*p*v - 2*b*d*p*u + 3*b*d*u*v - b*n**2*p*q*v - 2*b*n*p*q*u + 2*b*n*q*u*v - b*p*u + b*q*u**2 - b*q + 3*b*
0 1 k^0 796 -16*(-a**2*b*u*v + a*b**2*p*u**2*v - a*b**2*u**2*v**2 - a*b**2*v**2 - 2*a*b*d*p*u**2 + 2*a*b*d*u**2*v + a*b*d*v - 2*a*b*n*p*q*u**2 + 2*a*b*n*q*u**2*v - a*b*p*u**2 - a*b*q*u + a*b*u**2*v + a*b*v + a*d**2*n*p*u - a*d**2*n*u*v + 2*a*d*n**2*p*q*u - 2*a*d*n**2*q*u*
0 2 k^1 45 8*(a*p*u - a*u*v - b + n*p*q - 2*p - q*u + v)
0 2 k^0 197 8*(a**2*p*u**2 - a**2*u**2*v + a*b*p*u*v - a*b*u*v**2 - a*b*u + a*n*p*q*u - a*n*q*u*v - 2*a*p*u + 2*a*u*v - b**2*v + b*d + b*p**2 + b*p*q*u - 2*b*p*v - b*q*u*v + b*v**2 + b - n*p*q + n*q*v + p - v)
1 2 k^1 120 8*(a**2*u*v + a*p + 2*a*q*u - a*v - b**2*u*v + 2*b*d*u + 2*b*n*q*u + b*u - d**2*n - 2*d*n**2*q - n**3*q**2 + n*q**2 - q)
1 2 k^0 502 -8*(-a**3*u**2*v - a**2*b*u*v**2 - a**2*n*q*u*v - a**2*q*u**2 + 2*a**2*u*v + a*b**2*u**2*v - 2*a*b*d*u**2 - 2*a*b*n*q*u**2 - a*b*p*v - 2*a*b*q*u*v - a*b*u**2 + a*b*v**2 + a*d**2*n*u + 2*a*d*n**2*q*u + a*n**3*q**2*u - a*n*q**2*u + a*n*q*v + 2*a*q*u - a*v + b**3
[8, 7, 24, 22]

w1 deg 2 terms [1, 4, 9]
   lead k^2: -4 | k^3: 0
w2 deg 2 terms [2, 10, 39]
   lead k^2: 4*(u - v)*(u + v) | k^3: 0
w3 deg 2 terms [2, 8, 19]
   lead k^2: 4*(n - 1)*(n + 1) | k^3: 0
w4 deg 2 terms [1, 4, 5]
   lead k^2: 4 | k^3: 0
N1 k^1 : -4*(2*a*u + b*v + n*q - 2)
N1(0) : -4*(a**2*u**2 + a*b*u*v + a*n*q*u - 2*a*u + b*p + b*q*u - b*v - n*q + 1)

a (-b*n*u*v + b*u**2 - b + n*u)/n
d -(b*n**2*u**3*v**2 - b*n**2*u - 2*b*n*u**4*v + 2*b*n*u**2*v + b*u**5 - 2*b*u**3 + b*u - n**2*u**3*v + n**2*u*v + n*u**4 - 3*n*u**2 + 2*n)/n
h -(u - 1)*(u + 1)*(-b*n*v + b*u + n)/n
res w1 z1 want -1: -(-b*n*u**2*v + b*u**3 + n*u**2 - n)*(b*n**2*u**4*v**2 - b*n**2*u**2 - 2*b*n*u**5*v + b*n*u**3*v + b*n*u*v + b*u**6 - b*u**4 - b*u**2 + b - n**2*u**4*v + n**2*u**2*v + n*u**5 - 2*n*u**3 + n*u)/(2*u*(u - 1)*(u + 1)*(-b*n*v + b*u + n)*(b*n**2*u**3*v**2 - b*n**2*u - 2*b*n*u**4*v + b*n*u**2*v + b*n*v + b*u**5 - b*u**3 - n**2*u**3*v + n**2*u*v + n*u**4 - 2*n*u**2 + n))
res w2 z1 want -1: -(-b*n*u**2*v + b*u**3 + n*u**2 - n)*(b*n**4*u**5*v**4 - b*n**4*u**5*v**2 - b*n**4*u**3*v**2 + b*n**4*u**3 - 4*b*n**3*u**6*v**3 + 2*b*n**3*u**6*v + 2*b*n**3*u**4*v**3 + b*n**3*u**4*v + b*n**3*u**2*v**3 - 2*b*n**3*u**2*v + 6*b*n**2*u**7*v**2 - b*n**2*u**7 - 7*b*n**2*u**5*v**2 + b*n**2*u**3 + b*n**2*u*v**2 - 4*b*n*u**8*v + 8*b*n*u**6*v - 4*b*n*u**4*v + b*u**9 - 3*b*u**7 + 3*b*u**5 - b*u**3 - n**4*u**5*v**3 + n**4*u**5*v + n**4*u**3*v**3 - n**4*u**3*v + 3*n**3*u**6*v**2 - n**3*u**6 - 5*n**3*u**4*v**2 + 2*n**3*u**4 + 2*n**3*u**2*v**2 - n**3*u**2 - 3*n**2*u**7*v + 8*n**2*u**5*v - 7*n**2*u**3*v + 2*
res w2 z2 want +1: (-b**2*n**5*u**7*v**5 + b**2*n**5*u**5*v**5 + b**2*n**5*u**5*v**3 - b**2*n**5*u**3*v**3 + 5*b**2*n**4*u**8*v**4 - 7*b**2*n**4*u**6*v**4 - 3*b**2*n**4*u**6*v**2 + 2*b**2*n**4*u**4*v**4 + 3*b**2*n**4*u**4*v**2 - 10*b**2*n**3*u**9*v**3 + 18*b**2*n**3*u**7*v**3 + 3*b**2*n**3*u**7*v - 9*b**2*n**3*u**5*v**3 - 3*b**2*n**3*u**5*v + b**2*n**3*u**3*v**3 + 10*b**2*n**2*u**10*v**2 - 22*b**2*n**2*u**8*v**2 - b**2*n**2*u**8 + 15*b**2*n**2*u**6*v**2 + b**2*n**2*u**6 - 3*b**2*n**2*u**4*v**2 - 5*b**2*n*u**11*v + 13*b**2*n*u**9*v - 11*b**2*n*u**7*v + 3*b**2*n*u**5*v + b**2*u**12 - 3*b**2*u**10 + 3*b**2*u**8 - b
res w3 z2 want +1: -n**2/(2*(u - 1)*(u + 1))
res w3 z3 want -1: -(2*b*n**2*u**3*v**2 - b*n**2*u - 4*b*n*u**4*v + 2*b*n*u**2*v + b*n*v + 2*b*u**5 - 2*b*u**3 - 2*n**2*u**3*v + 2*n**2*u*v + 2*n*u**4 - 4*n*u**2 + 2*n)/(2*(b*n**2*u**3*v**2 - b*n**2*u - 2*b*n*u**4*v + b*n*u**2*v + b*n*v + b*u**5 - b*u**3 - n**2*u**3*v + n**2*u*v + n*u**4 - 2*n*u**2 + n))
res w4 z3 want +1: b*u/(2*(b*n**2*u**3*v**2 - b*n**2*u - 2*b*n*u**4*v + b*n*u**2*v + b*n*v + b*u**5 - b*u**3 - n**2*u**3*v + n**2*u*v + n*u**4 - 2*n*u*
[... 1044 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:25:33

````
command:
cd /WORK/dl; wc rr/*.md; cat rr/residues.md | head -150
````

### TOOL RESULT  2026-12-25T08:25:33

````
346  19328 155488 rr/RESULTS.md
    86    809   6415 rr/exceptions-nonzero.md
   200   1123   9252 rr/residues.md
   632  21260 171155 total
# The six finite-endpoint residues

Write \(h=\lambda_H=1-\omega_1j_1-\omega_2j_2\), \(d=\lambda_D\),
\(f_0=f^D_0\), and \(f_1=f^D_1\). Assume \(h,d>0\).
The following formulas use \(8M/(3\pi)=1\). For any other mass the axis
residues have the same values, and each horizon residue is multiplied by
\(3\pi/(8M)>0\).

Define
\[
\begin{aligned}
p&=j_2+nj_1,& \Delta&=\omega_1-n\omega_2,& W&=\omega_1-nf_0,\\
B&=f_0+f_1\Delta,& K&=\omega_2(1-\omega_1j_1)-f_0-\omega_1 f_1,\\
A&=(d+n f_1)(1-\omega_2j_2+d)+f_1\omega_1j_2 .
\end{aligned}
\]
For \(q=0,h\), put
\[
G(q)=(q+d)\{1-\omega_1[W+(q+d)\Delta]\}
 -(B+q\omega_2)
 \{K+h\omega_2+\omega_1(2nd+n^2 f_1-\omega_1j_2)+q(n\omega_1-\omega_2)\}.
\]
The residues, arranged in order along the \(z\)-axis, are
\[
\begin{aligned}
r_L^+&=-\frac{h(1-\omega_1j_1)+j_2f_0+f_1(\omega_1p-n)}
                 {2h(h+d)},&
r_H^-&=-\frac{G(h)}{2h(h+d)},\\
r_H^+&=\frac{G(0)}{2hd},&
r_D^-&=\frac{D}{2hd},\\
r_D^+&=-\frac{C+A}{2d(h+d)},&
r_R^-&=\frac{A}{2d(h+d)} .
\end{aligned}
\]
Here \(D\) and \(C\) are the explicit polynomials (28) and (37) of the
2021 paper. Equations (19) and (20) require the six respective signs
\((-, -, +, +, -, +)\).
[2021 paper, §2](../references/lucietti-tomlinson-2021/paper.pdf)

## Transfer across a rod endpoint

At the common endpoint of adjacent rods, continuity of
\(\mathring\Psi_a=X_a M_a\) gives \(M_a=P_a M_{a+1}\) with
\(P_a=X_a(z_a,k)^{-1}X_{a+1}(z_a,k)\). Both matrices are evaluated at
the **same** \(z_a\). These are (98), (100), (104)–(106) of the 2020
paper. Its (119) gives exactly the \(F_a\) products in (10) and (11) of
the 2021 paper. The latter prints the inverses in the opposite positions
in (12) and writes fixed endpoints for the \(z\) in the spectral blocks
of (7) and (8). There is a direct test of the order. If \(v_a\) is the
last row of \(L_a^{-1}\), then \(v_aX_a(z,k)=2(k-z)v_a\).
With the order printed in (12) this factor cancels the adjacent pole in
each endpoint contraction. For instance, at the static solution
\(n=1,t=2\), one gets \(r_D^-=0\), although \(h=d=1\) and (28) gives
\(D=3\). In what follows the transition is the one derived from continuity.
[2020 paper, §3.3](../references/lucietti-tomlinson-2020/paper.pdf)

Translate \(z_1\) to zero and put \(x=2k\). In mass units
\(8M/(3\pi)=1\), the three endpoints in this coordinate are
\(x_1=0,\ x_2=h,\ x_3=h+d\). Equations (23)–(25) give
\(\Omega_i=\omega_i,\ \chi_i(z_2)=j_i,\ b_\mu^a=f_\mu^a\) at the
specified upper endpoints or on the right rod at \(z_3\).
At a common endpoint write \(b_a=(b_{a,0},b_{a,1})\) for the two values
used in its \(X_a\) block, including the twist values on \(I_H\). The
ordered pairs on either side are

| Junction | Left block | Right block |
| --- | --- | --- |
| \(x_1\) | \((\omega_2-f_0,-\omega_2j_1-f_1)\) | \((0,0)\) |
| \(x_2\) | \((j_1,j_2)\) | \((0,0)\) |
| \(x_3\) | \((f_0,f_1)\) | \((nf_0-\omega_1,\omega_1j_2-n(d+nf_1))\) |

Use the basis matrices \(L_a\) in (4). Set \(y=x-x_i\) at junction \(i\),
\(u_a=L_a(b_{a,0},b_{a,1},1+y)^T\), and \(v_a=(0,0,1)L_a^{-1}\).
The diagonal component at issue is \(v_a F_a v_a^T\). On the horizon the
last position is the generator \(\xi\) in the ordering \((m_1,m_2,\xi)\),
which carries the index \(0\) in (14). The two spectral blocks are
\[
X_a=-I+u_a v_a,\qquad yX_a^{-1}=-yI+u_a v_a .
\]
Write \(T_i=y P_i=(-yI+u_a v_a)(-I+u_{a+1}v_{a+1})\) and
\(U_i=y P_i^{-1}=(-yI+u_{a+1}v_{a+1})(-I+u_a v_a)\).
Let \(m=0,1,2,3\) on \(L,H,D,R\) respectively and set
\[
l_a=v_a U_m\cdots U_1,\qquad s_a=v_a T_{m+1}\cdots T_3,\qquad
J=\operatorname{diag}(-1,1,-1).
\]
An empty product is the identity. Equations (10) and (11) give the single
formula, evaluated with polynomial matrices at each finite endpoint,
\[
r_a(x_i)=-\frac{l_a(x_i)\,J\,s_a(x_i)^T}
                  {2\prod_{j\ne i}(x_i-x_j)} .
\]
Indeed each transfer ca
[... 2617 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:25:33

````
command:
cd /WORK/dl; cat rr/exceptions-nonzero.md | head -150; ls brofos/5d*/ brofos/5d*/notes | head -60
````

### TOOL RESULT  2026-12-25T08:25:33

````
# The exceptional fiber for nonzero rod winding

Consider the fiber $1-\omega_1(\omega_1-n f_0^D)=0$ of the unbalanced moduli space defined by (25)–(28). Write $d=\lambda_D$ and $h=\lambda_H$. Every point of the fiber satisfying the rod lengths and axis signs has $C>2d(h+d)$. The upper horizon sign (20) excludes the fiber for $|n|=2$, as it does for [the case $n=1$](n1-horizon-sign.md). For every $|n|\ge3$ the infimum of $C/[d(h+d)]$ on the admissible exceptional fiber is exactly $2$.

## Reconstruction and balance

Fix $n\ne0$. Define $s=n^2$, $w=\omega_1$, $a=w-n f_0^D$, $f=n f_0^D$, $b=n(\omega_2-f_0^D)$, $k=j_2/n$, $U=1+n f_1^D/d$ and $v=D/(sd)$. Define $R=n+j_2(\omega_1-n\omega_2)$ as in (27). Then (27) gives $R/n=v(1-U)$ and $j_1+k=v(w-Ua)$. Equation (25) gives $h=R/n-w(j_1+k)$. By the first equation of (26),
$$
j_1=w(R/n-ak)+dUa,\qquad (1-wa)k=U(vf-da).
$$
The length and lower finite-axis signs give $v>0$ since $D=2hd r_D^-$. On $wa=1$ one has $w\ne0$ and $h=v(1-w^2)>0$. Thus $w(vf-da)=v(w^2-1)-d<0$. This forces $U=0$, or $n f_1^D=-d$.

Put $u=w^2$, $Q=uv$, $B=2(h+d)r_R^-$ and $X=wb$. The right axis numerator in the [residue formulas](residues.md) gives $B=-wk>0$. Since $j_1+k=vw$ and $R/n=1+k(a-b)=v$, the physical parameters obey
$$
j_2=-n B/w,\quad j_1=(Q+B)/w,\quad X=1+(Q-u)/B,\quad
n f_0^D=(u-1)/w,\quad n\omega_2=(u-1+X)/w.
$$
The second equation of (26), multiplied by $nw$, becomes $-sB=1-u+(1-Q-B)X+d$. Using $BX=B+Q-u$ gives
$$d=(Q-1)(1+X)-(s-1)B.\tag{1}$$

The left residue satisfies the identity
$$
-2h(h+d)r_L^+=(1-Q)(h+d+hB/Q).
$$
In fact $1-wj_1=1-Q-B$, $j_2 f_0^D=hB/Q$ and $f_1^D(w(j_2+n j_1)-n)=d(1-Q)$. Hence $Q<1$. Equation (1) and $s\ge1$, $d>0$ imply $X<-1$, or $0<2B<u-Q$. Consequently $0<u,v<1$. Define $e=B/(u-Q)$, so $0<e<1/2$. Conversely, start with $0<w^2<1$, $0<v<1$, $0<e<1/2$ and put
$$
Q=uv,\quad B=eu(1-v),\quad X=1-1/e,\quad
d=(1-Q)(1-2e)/e-(s-1)B,\quad h=v(1-u).
$$
Use the displayed physical parameters and $n f_1^D=-d$. Substitution gives (25)–(28) and $D=sdv$. For $d>0$, the left, lower finite and right axis signs follow directly. Expanding (37) gives
$$
C=d\big[2(h+d)+(1-v)\{1+(s-2)eu\}\big].\tag{2}
$$
The last brace is at least $1-eu>0$. Hence $C>2d(h+d)$, and $r_D^+<0$ follows from $C=-2d(h+d)(r_D^++r_R^-)$. The remaining admissibility tests are precisely $G(0)>0$ and $G(h)>0$ for the horizon numerator in the residue formulas.

## The horizon obstruction at $|n|=2$

Here $s=4$. Put $z=(u-Q)/(1-Q)$. Then $0<z<1$, $u=Q+z(1-Q)$ and $d>0$ gives $z<(1-2e)/(3e^2)$. The following exact coefficient certificate gives $G(0)<0$. Define
$$
P=\frac{-4u^2e^3G(0)}{(1-u)(1-Q)},\qquad m=\frac Q{1-Q}.
$$
After substituting $u=Q+z(1-Q)$, $v=Q/u$, $P$ is polynomial in $Q,z,e$. Expand it as $(1+m)^2P=zP_0+mP_1+m^2P_2$ at $Q=m/(1+m)$. Direct substitution in $G(0)$ gives
$$
\begin{aligned}
P_0&=12e^4z^2+(12e^3-8e^2)z+(1-e)^3,\\
P_1&=(24e^4+4e^3)z^2+(19e^3-14e^2-e)z+(2-e)(1-e)^2,\\
P_2&=(12e^4+4e^3-4e^2)z+7e^3-e^2-3e+1.
\end{aligned}
$$
For each $P_i$ first substitute $z=Z y/(1+y)$, then $e=(l+rc)/(1+c)$. Take the following two intervals with their $Z$.
$$
(l,r,Z)=(0,1/3,1),\qquad (1/3,1/2,(1-2e)/(3e^2)).
$$
They cover the stated domain with $y>0$, $c\ge0$, taking $e=1/3$ in the second interval. Clear $(1+y)^{\deg_z P_i}$ and, in the second interval, $(3e^2)^{\deg_z P_i}$ before the $e$ substitution. Next clear $(1+c)$ to the degree in $e$ of the resulting polynomial. The table gives the constant term and the smallest nonzero coefficient in $(c,y)$ in the resulting six expansions. All coefficients are nonnegative and the constants are positive.

| Range of $e$ | $P_0$ | $P_1$ | $P_2$ |
| --- | --- | --- | --- |
| $(0,1/3)$ | $1,4/27$ | $2,8/27$ | $1,4/27$ |
| $[1/3,1/2)$ | $8/243,4/243$ | $20/243,8/243$ | $4/81,4/81$ |

All cleared factors are positive, so $P_i>0$. Since $z,m>0$, $P>0$. The coefficient of $G(0)$ in $P$ is strictly negative, contradicting (20).

## The limiting family for every $|n|\ge3$

Fix $w=19/20
[... 3822 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:25:38

````
command:
cd /WORK/dl/brofos/5d*/notes; wc -c general-conjecture.md general-index-theorem.md open-rod-regularity.md direct-rod-identities.md general-index-form.md all-rods.md canonical-generator-signs.md residues.md exceptions-nonzero.md elliptic-rod-regularity.md; head -c 5000 open-rod-regularity.md; echo; echo =====; head -c 2500 direct-rod-identities.md; echo ====; head -c 2500 general-index-theorem.md; echo ===; head -c 2000 general-conjecture.md; echo; echo ===; head -c 2500 canonical-generator-signs.md; ls | sed -n '60,400p' | tr '\n' ' '
````

### TOOL RESULT  2026-12-25T08:25:38

````
10881 general-conjecture.md
 6592 general-index-theorem.md
 5637 open-rod-regularity.md
17463 direct-rod-identities.md
14899 general-index-form.md
 5797 all-rods.md
 6608 canonical-generator-signs.md
wc: residues.md: No such file or directory
wc: exceptions-nonzero.md: No such file or directory
 6874 elliptic-rod-regularity.md
74751 total
# The physical Gram on an open axis or horizon

**Hand proof.** Fix an open rod ordinate, a unit-determinant adapted Killing basis, and the actual Weyl coordinates. Put t=ρ². In a neighborhood of that ordinate the raw upper block H and the divided entries q,d are smooth up to the rod, with
\[
 g=\begin{pmatrix}H&tq\\tq^T&td\end{pmatrix},\qquad
 d=-1/\det H+t q^TH^{-1}q .
\]
The second equality holds wherever H is invertible, by the block determinant and det g=−t. In particular d(0,z)=−1/det H(0,z). LT use a separately completed upper block in (20) and (32). Their h or γ agrees with the raw H on the rod; off the rod the two differ by the displayed rank-one term in those equations. [LT (19)–(21), p. 11 and (31)–(33), p. 13](https://arxiv.org/pdf/2008.12761v2#page=11)

**Axis.** Complete the primitive vanishing generator v by an integer complement u. The span of the two surviving fields (T,u) at the axis is timelike, even if the stationary field T alone is null or spacelike there. Chruściel's Theorem 6.1 proves this at points where the orbit rank drops. Its Theorem 3.1 hypotheses hold here by the vacuum null-energy condition, the globally hyperbolic DOC and the standard stationary and rotation action on the asymptotically flat end. The quotient of that exterior end by its two plane rotations is simply connected. Orthogonal integrability follows from the vacuum equations and the regular axes. Thus H is nondegenerate Lorentzian in a neighborhood. Locally quotient first by T and u. The result is a Riemannian three-metric with a rotational fixed curve. In equivariant normal coordinates let R be a signed normal radius and y a coordinate along the curve. The half-turn in the vanishing circle makes the scalar Gram components even in R. Each entry involving v vanishes on R=0 and is divisible by R². The normal-plane rotation has nonzero angular speed, so t=−det g=R²a(R²,y), a>0. Projecting off the rotation yields a smooth positive two-metric on the signed meridian. In normal radial gauge the potentially singular term in its yy entry is the square of an O(R²) term divided by R² times a positive smooth function. [Chruściel, (1.1), Theorems 3.1 and 6.1, pp. 2, 4 and 8](https://arxiv.org/pdf/0812.3424#page=8) · [HY, (32)–(35), pp. 8–10](https://arxiv.org/pdf/0707.2775v2#page=8)

**Horizon.** Take H to be the Gram of the two rotations and use the null generator ξ=T+Ω·m as the last field. At an open horizon orbit the rotations have full rank on a spacelike horizon section, so H is positive definite. Projecting off them leaves a three-dimensional Lorentzian metric with a nondegenerate Killing horizon. The correction to the squared generator norm is quadratic in its two vanishing axial pairings. In stationary Gaussian null coordinates the projected metric is 2 dv dλ−λ C dv²+2λ h dv dy+γ dy², where C(0,y)=2κ>0. Thus t=λ C det H and the full last Gram column is divisible by λ. After removing the generator, the orbit metric is dλ²/(λ C)+2(h/C)dλ dy+(γ+λ h²/C)dy². In the signed radius R=√λ this is a smooth positive two-metric invariant under reflection. This uses a regular future horizon. [HY §2, (3)–(4) and Lemma 7 (59)](https://arxiv.org/pdf/0812.3036v2#page=5) · [Future-horizon calculation](future-horizon-polar-chart.md)

**Weyl coordinates.** In both constructions continue ρ as R√a. It is harmonic on the signed meridian by the reduced equation and reflection. The one-form ±⋆dρ is closed, smooth and invariant under reflection. Its primitive z is even, with nonzero tangential derivative at R=0, because the normal derivative of ρ is nonzero. The map (R²,y)↦(t,z) thus has nonsingular Jacobian. Smooth even scalars in
[... 10718 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:25:39

````
command:
cd /WORK/dl; ls rr/t | head; grep -rliE "whole open rod|open rod|interior sign|interior signature|throughout (the|each) (open )?rod" brofos/5d*/notes rr | head -40; grep -rnE "generic (chart|fiber)|off (the|this) (exceptional )?fiber" brofos/5d*/notes/*.md rr/RESULTS.md | cut -c1-250 | head -20
````

### TOOL RESULT  2026-12-25T08:25:40

````
AGENTS.md
README.md
REPORT-2026-11-28-bubbles.md
REPORT-2026-11-28-general.md
REPORT-2026-11-28-overnight.md
REPORT-2026-11-28-rings.md
REPORT-2026-11-28-split.md
REPORT-2026-11-28-two-spin.md
REPORT-2026-11-28.md
RESULTS.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/sphere-classification.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/ring-target-lattice.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/real-rod-pairing-limit.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/general-conjecture.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/theorem4-analytic-step.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/bz-bounded-node-transport.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/bz-canonical-rotating.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/open-rod-regularity.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/bz-regularity.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/weyl-corner-regularity.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/elliptic-rod-regularity.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/tangherlini-real-transport-instance.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/trust-boundary.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/static-rod-identities.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/bz-global-transport.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/no-frame-rotating-rods.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/direct-rod-identities.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/real-rod-short-segments.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/mp-real-transport-inputs.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/ring-split-all-pressure.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/ring-full-classification.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/real-transport-headlines.md
rr/t/briefs/2026-11-28-joint-balance.md
rr/t/briefs/2026-11-27-overnight.md
rr/t/briefs/2026-11-28-two-spin.md
rr/t/briefs/2026-11-28-split-rings.md
rr/t/RESULTS.md
rr/t/log/2026-11-28.md
rr/t/log/2026-11-27.md
rr/t/REPORT-2026-11-28-general.md
rr/t/lean/BlackLens/RodEndpointSigns.lean
rr/t/lean/BlackLens/FiveRodExtremalOpenSequences.lean
rr/t/lean/BlackLens/FiveRodZeroSignedWitness.lean
rr/t/lean/BlackLens/FiveRodOpenRodCertificates.lean
rr/t/notes/geometric-endpoint-bridge.md
rr/t/notes/ring-three-corner-enclosure-review.md
rr/t/notes/sphere-classification.md
rr/t/notes/five-rod-singly-spinning.md
rr/t/notes/five-rod-positive-winding.md
rr/t/notes/five-rod-corners.md
brofos/5d-vacuum-black-holes-4c665cd4dcad3f48fccb4186841bcd5d05996775/notes/all-rods.md:38:## Polynomial cofactors on the generic chart
rr/RESULTS.md:29:| The n = 1 normalization follows from the original admissibility predicate, and the positive multiplier gives a sum of positive terms and a square on the generic chart. A separate sign proof covers the vanishing chart factor. | [Coo
````

### TOOL CALL Bash  2026-12-25T08:25:45

````
command:
cd /WORK/dl; sed -n '20,200p' brofos/5d*/notes/general-index-theorem.md | cut -c1-1800; sed -n '25,80p' brofos/5d*/notes/all-rods.md | cut -c1-1500; grep -rnE "interior (sign|Lorentz|signature)|whole rod" rr/t/notes rr/t/*.md | cut -c1-300 | head -20
````

### TOOL RESULT  2026-12-25T08:25:45

````
D_+H_+\rho_L\le1,\qquad R_-H_-/\rho_R\le1 .             \tag{2}
\]
The orientations in these two inequalities differ because the horizon is approached from opposite directions. [Native rows, time normalizations and principal minors](general-index-form.md)

2. **The horizon.** Write its doubled endpoints as \(A<B\), set \(t=(y-A)/(B-A)\), and subtract \(tj_i\) times the native horizon row from each angular row. Their two-by-two Gram matrix \(S(y)\) is regular at both endpoints. There \(-S\) is the rank-one outer product of the corresponding perpendicular axial vector, divided by \(D_+H_-\) at A and \(R_-H_+\) at B. The exterior residues of \(S\) have the signs that make it convex on the horizon. Consequently \(-S\) dominates the affine interpolation of these endpoint matrices. Its determinant is at most \(t(1-t)\): divide by \((y-A)(B-y)\), use the leading coefficient at infinity and take the signed inverse-matrix residues at the exterior poles. Taking the determinant of the interpolation yields
\[
                 |\det(v_H^-,v_H^+)|^2\le D_+H_-R_-H_+.             \tag{3}
\]
For linearly independent neighbors, the proof constructs a positive form of determinant one in which each squared norm is at most \(\sqrt{D_+H_-R_-H_+}\). [Endpoint scales, convexity and dual residues](general-horizon-form.md)

Multiplying (2) and applying (3) proves (1). The proof adds positive columns when adding rods to either side, while the triangular determinant records each new ordinary-corner ratio. At balance these factors cancel, leaving an index bound independent of chain length. For a dependent pair the index is zero. A determinant-one form with the requested norm bound is obtained by assigning a small eigenvalue along the common line and its reciprocal in the perpendicular direction. The positive upper bound permits this simultaneous rescaling.

## Relative residue gaps

Let \(p=|\det(v_H^-,v_H^+)|\ge2\), let \(k\ge1\) be the number of finite axes, and let \(g=\max_i|b_{i,i+1}|\). Then
\[
 g\ge\frac{p^{2/k}-1}{p^{2/k}+1}=\tanh(\log(p)/k).                 \tag{4}
\]
Indeed \(b=(U-L)/(U+L)\), so both \(U/L\) and its reciprocal are at most \((1+g)/(1-g)\). There are exactly \(k\) factors in (1). For index two (4) gives \(1/3\) at five rods, approximately 0.2270 at six, and approximately 0.1716 at seven. The bound concerns the normalized residue mismatch on the signed moduli space, including approaches to extremality at fixed rod count. For a reconstructed regular metric, the residue equality follows from the corner and axis regularity conditions. Assigning opening angles away from balance additionally requires geometric information about the conformal factor. The sharpness of (4) over arbitrary diagrams is open. [Conical parameters and regularity, equations (25)–(26)](https://arxiv.org/abs/2008.12761)

The original-matrix experiments include mixed-side six- and seven-rod examples, a signed non-diagonal index-two six-rod example, rotating split data, and Myers–Perry. On the signed static split index-two example the three quantities in (1)–(3) give \(4\le225/16\le400/9\). On rotating two-spin Myers–Perry both bounds are equalities with index one. The winding-zero balanced ring satisfies every surviving corner law and has index zero. The regular-spacetime consequence uses the necessity of the original normalized rod equations under the global assumptions stated in the [conjecture](general-conjecture.md).

## Lean statements

For two finite sets of native exterior pole columns satisfying their physical support, pivot and signed moment equations, and an arbitrary signed horizon partial-fraction expansion with its two native endpoint scales, Lean proves the product bound and the balanced index theorem. The proof also constructs the common determinant-one positive form from the expansion. The explicit finite-count mismatch estimate is available by taking a positive real root of the integer-power inequality. The static three-rod Myers–Perry expansion rea
[... 4875 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:25:45

````
command:
cd /WORK/dl; head -c 9000 brofos/5d*/notes/general-index-form.md
````

### TOOL RESULT  2026-12-25T08:25:45

````
# A common positive form for arbitrary primitive axial lists and a horizon index bound

**Exact matrix argument, independently reviewed.** Consider any asymptotically flat rod diagram with one finite horizon \(H\), any number of finite axes before or after it, primitive rod bases, strictly positive lengths, spectral symmetry and the usual signed upper and lower endpoints. Order the physical axes (including the two exterior axes) as \(A_1,\ldots,A_N\), omitting \(H\), and let the two horizon-adjacent axes be \(A_d,A_{d+1}\). Use the doubled spectral coordinate \(y=2k\). Set
\[
 U_i=-2r_{A_i}^{+}\quad(i<N),\qquad L_i=2r_{A_i}^{-}\quad(i>1),\qquad
 H_-=-2r_H^-,\qquad H_+=2r_H^+.
\]
These are all positive. In the exterior basis \(R=(1,0),L=(0,1)\) put \(v_i=(m_i,n_i)\) and \(I=\det(v_d,v_{d+1})\). The original matrices imply
\[
 \boxed{\quad \mathcal D:=\frac{U_d}{H_-}\prod_{d<i<N}\frac{U_i}{L_{i+1}}
       =\frac{L_{d+1}}{H_+}\prod_{i<d}\frac{L_{i+1}}{U_i},\qquad I^2\le\mathcal D .\quad}       \tag{1}
\]
Products over an empty set equal one. Under joint balance all the corner ratios are one, giving \(I^2\le U_d/H_-=L_{d+1}/H_+\). The right side can exceed four on balanced index-one solutions. This alone excludes indices at least two only in the sector with horizon ratio below four. The two principal determinants in (5) and (6) give the stronger complementary bound \(U_dH_+=L_{d+1}H_-\le1\) at balance. The construction also supplies a common positive quadratic form on the angular lattice for any number of axes. [LT general solution, (106), (119), (143)–(147), (203)–(204)](https://arxiv.org/abs/2008.12761) · [Exact calculations](https://github.com/JamesBrofos/5d-vacuum-black-holes/blob/research-record/scripts/general_index_form.py)

## All the physical rows together

Let \(P_i\) be the forward transition across the physical endpoint \(z_i\) in doubled coordinates. At each axis use its native last adapted row, in canonical coordinates \(s_i=(0,m_i,n_i)\). At L and R include also their unshifted time rows \(s=(1,0,0)\). Order the resulting \(N+2\) rows as \(t_L,A_1,\ldots,A_N,t_R\). For native rows on rods \(i\le j\) their mixed pairing is
\[
 K_{ij}(y)=-s_i(P_1\cdots P_{i-1})^{-1} C_0(P_j\cdots P_{\rm last})^T s_j^T,
 \qquad C_0=\operatorname{diag}(-1,1,-1).
\]
This follows by transporting the second row from its native matrix in (119). The opposite triangle follows by symmetry. The two products have disjoint endpoint sets, so only simple poles occur. At any given endpoint all pairings between rods strictly on its opposite sides are regular. The residue is the direct sum of the signed upper square supported on all earlier rows and the signed lower square supported on all later rows. Each axial column is normalized to native component one. The two horizon columns use the same last-component normalization in the native horizon basis.

Let \(m,n\) denote the lists of axial components, padded by zeros in the two time slots. Let \(e_L,e_R\) denote the exterior **time** unit slots. The coefficient of \(1/y\) of the entire pairing is
\[
 mm^T-nn^T+e_Le_L^T-e_Re_R^T.                                   \tag{2}
\]
For two axial rows, the left factor \(s_i(P_1\cdots P_{i-1})^{-1}\) has leading canonical term \(n_i(0,0,1)\) and next term \((0,-m_i,*)/y\). Indeed the row of its native lower inverse contributes \(s_i/(y-z_{i-1})\). The intervening collected finite inverse transfers tend to the identity, and the final L exterior factor grows linearly in its third column. Similarly the right factor from \(j\) has leading term \(m_j(0,1,0)\) and next term \((0,*,-n_j)/y\). The same statements hold at either exterior with the absent product deleted. This proves the spatial part and shows that mixed exterior time and any axial row on another rod have zero coefficient. For the two native exterior time/axis pairs the mixed first coefficients are likewise zero by the mass-normalized asymptotics. The exterior self time coefficients are \(+1,-1\) and the op
[... 4990 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:27:34

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (working memory)
Prior: disproof of (i) at n=3 is public (Brofos). New must be: (ii) in full, plus corrected form of (i).
## Key idea found 08:4x UTC (symmetric branch, all rods)
y=2k, U1,H-,H+,LD,UD,LR>0 doubled residues. Expect: w1 = -U1/y + G/(y-y2) - V/(y-y3), G=U1(1-H+), V=1/UD=1-U1H+ <1.
Then L rod: U1>G so w1>0. D rod: LD - (z1 weight) = UD+n^2-1 > 0. R rod: brief. H rod: inertia (brief).
Kernel K_ij idea is from Brofos general-index-form.md (cite). Generalizes to any single-horizon rod list by Cauchy-Schwarz.
## Branch split (hand)
B0=uA+nh. s=d/Delta: p=s(A lam - n h T), q=-s d B0, lam=1-uT. (1) <=> a lam = u(h+pA)+(d+nq)T.
lam=0 => (h+d)(u-nsA)=0 => d+nq=0 and h+pA=0. lam!=0 => symmetric (to prove by identity).
Extra branch chart (Brofos): W=u^2, nu, e: B=eW(1-nu), Q=W nu, h=nu(1-W), d=(1-Q)(1-2e)/e-(n^2-1)B, ua=Q+B, nq=-d. L rod: 1-ua-nq>0 OK.
E
PY=/TOOLS/python3; $PY -c "import flint;print(flint.__version__)"; python3 -I -V; $PY -V; sed -n 1,57p scripts/closed.py
````

### TOOL RESULT  2026-12-25T08:27:35

````
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'flint'
Python 3.12.9
Python 3.12.9
# batch evaluation without division. x: (m,7) array in order a,b,u,v,d,p,q. N_i(k)=8 prod(k-z_j) w_i(k), N_2 carries an extra factor 2.
import numpy as np
def build(x,n,k):
    a,b,u,v,d,p,q=x.T; m=len(a); h=1-u*a-v*b; z=[0*h,h,h+d]; o=np.zeros(m); e=np.ones(m)
    M=lambda r:np.array(r).transpose(2,0,1)
    I=M([[e,o,o],[o,e,o],[o,o,e]])
    L=[I,M([[-u,-v,e],[e,o,o],[o,e,o]]),M([[e,o,o],[o,e,o],[o,-n*e,e]]),M([[e,o,o],[o,o,e],[o,e,o]])]
    Li=[I,M([[o,e,o],[o,o,e],[e,u,v]]),M([[e,o,o],[o,e,o],[o,n*e,e]]),L[3]]
    c={(0,0):(2*(v-p),2*(-v*a-q)),(0,1):(o,o),(1,1):(2*a,2*b),(1,2):(o,o),(2,2):(2*p,2*q),(2,3):(2*(-u+n*p),2*(u*b-n*d-n*n*q))}
    def X(i,j): X_,Y=c[(j,i)]; return L[i]@M([[-e,o,X_],[o,-e,Y],[o,o,2*(k-z[j])]])@Li[i]
    def Xi(i,j): X_,Y=c[(j,i)]; s=2*(k-z[j]); return L[i]@M([[-s,o,X_],[o,-s,Y],[o,o,e]])@Li[i]
    P=[Xi(j,j)@X(j+1,j) for j in range(3)]; PI=[Xi(j+1,j)@X(j,j) for j in range(3)]
    return I,Li,P,PI,z
def allN(x,n,k):
    I,Li,P,PI,z=build(x,n,k); C=np.diag([-2.,1,-1]); out=[]
    for i in range(4):
        l=I
        for j in range(i): l=PI[j]@l
        r=I
        for j in range(i,3): r=r@P[j]
        G=-(l@[email redacted](0,2,1)); G=Li[i]@G@Li[i].transpose(0,2,1); out.append(G[:,2,2])
    M=P[0]@P[1]@P[2]; F=-([email redacted](0,2,1)); return np.array(out),F-F.transpose(0,2,1),z
def sym(x,n): return max(np.abs(allN(x,n,t)[1]).max() for t in (.3,-1.7,2.1))
def symb(x,n): return np.max([np.abs(allN(x,n,t)[1]).max(axis=(1,2)) for t in (.3,-1.7,2.1)],axis=0)
def eqsb(x,n):
    a,b,u,v,d,p,q=x.T
    A=b+n*a;B0=n+b*(u-n*v);T=u-n*p
    D=(1-u*a)*(1-a*(u-n*v))-A*p+(2*n*d-u*b+(n*n-1)*q)*B0
    return np.array([a-(u-u*b*(v-p)+(d+n*q)*T), b-(-p+(1-u*a)*(v-p)-q*T), p*D-d*(A-B0*T), q*D+B0*d*d]).T
def newtonb(x,n,it=40,rng=None):
    # least-norm Newton on all 7 unknowns
    x=x.copy()
    for _ in range(it):
        e=eqsb(x,n); J=np.zeros((len(x),4,7))
        for i in range(7):
            s=1e-20; y=x.astype(complex); y[:,i]+=1j*s; J[:,:,i]=eqsb(y,n).imag/s
        G=[email redacted](0,2,1)+1e-28*np.eye(4)
        dx=-(J.transpose(0,2,1)@np.linalg.solve(G,e[:,:,None]))[:,:,0]
        x+=dx*np.minimum(1,1/(1e-300+np.abs(dx).max(1)))[:,None]
    ok=np.isfinite(x).all(1)&(np.abs(eqsb(x,n)).max(1)<1e-11); return x[ok]
def cond(x,n):
    """margin>0 iff all length and residue conditions hold. returns (margin, sign-violation indicator array for 4 rods)"""
    a,b,u,v,d,p,q=x.T; h=1-u*a-v*b; m=len(a); z=[0*h,h,h+d]
    N=lambda i,k: allN(x,n,k)[0][i]
    # residues of w_i at z_j = N_i(z_j)/(8 prod' (z_j-z_l))
    n1,n2,n3=[allN(x,n,z[j])[0] for j in range(3)]
    q1=h*(h+d); q2=-h*d; q3=(h+d)*d
    R=np.array([-n1[0]/q1,-n1[1]/q1,n2[1]/q2,n2[2]/q2,-n3[2]/q3,n3[3]/q3])/8
    mar=np.min(np.vstack([h,d,R]),axis=0)
    # quadratics through three points, then exact sign analysis on each rod
    ks=[-1.,.5,2.]; Y=[allN(x,n,t)[0] for t in ks]
    V=np.linalg.inv(np.array([[1,t,t*t] for t in ks])); co=np.einsum('rs,sim->rim',V,np.array(Y)) # c0,c1,c2
    lo=[-np.inf*np.ones(m),z[0],z[1],z[2]]; hi=[z[0],z[1],z[2],np.inf*np.ones(m)]; cnt=[]
    for i in range(4):
        c0,c1,c2=co[:,i]; disc=c1*c1-4*c0*c2; sq=np.sqrt(np.where(disc>0,disc,np.nan)); t=-(c1+np.where(c1>=0,1,-1)*sq)/2
        r1=t/c2; r2=c0/t; cnt.append(np.nansum([(r>lo[i])&(r<hi[i]) for r in (r1,r2)],axis=0))
    return mar,np.array(cnt),co
````

### TOOL CALL Bash  2026-12-25T08:28:26

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > scripts/sympoly.py <<'E'
import sys,pickle
sys.path.insert(0,'/WORK/scripts')
from ringF import *
C=[[-2*I1,O,O],[O,I1,O],[O,O,-I1]]   # rescaled C^{-1}
M=mm(mm(P[0],P[1]),P[2])            # 8 prod(k-zj) * P1P2P3
F=mm(C,T(M)); F=[[-F[i][j] for j in range(3)] for i in range(3)]   # 8 prod F1 (rescaled)
def coeffs(poly):
    out={}
    for m,c in poly.terms():
        e=m[0]; mm_=(0,)+m[1:]; out.setdefault(e,R(0)); out[e]+=R({mm_:c})
    return out
S={}
for (i,j) in [(0,1),(0,2),(1,2)]:
    for e,c in coeffs(F[i][j]-F[j][i]).items(): S[(i,j,e)]=c
print({kk:len(c.terms()) for kk,c in S.items()})
# asymptotics of (1,3) block
for (i,j) in [(0,0),(0,2),(2,0),(2,2)]:
    c=coeffs(F[i][j]); print(i,j,{e:(c[e] if len(c[e].terms())<12 else len(c[e].terms())) for e in sorted(c,reverse=True)})
A=b+n*a;B0=n+b*(u-n*v);Tt=u-n*p
D=(1-u*a)*(1-a*(u-n*v))-A*p+(2*n*d-u*b+(n*n-1)*q)*B0
E=[a-(u-u*b*(v-p)+(d+n*q)*Tt), b-(-p+(1-u*a)*(v-p)-q*Tt), p*D-d*(A-B0*Tt), q*D+B0*d*d]
print('E1',S[(0,1,2)].quo(E[0]) if not S[(0,1,2)].rem([E[0]]) else 'no','E2',S[(0,2,1)].quo(E[1]) if not S[(0,2,1)].rem([E[1]]) else 'no')
# all residue numerators
def N(i):
    l=ID
    for j in range(i): l=mm(PI[j],l)
    r=ID
    for j in range(i,3): r=mm(r,P[j])
    G=mm(mm(l,C),T(r)); G=mm(mm(Li[i],G),T(Li[i])); return -G[2][2]
NN=[N(i) for i in range(4)]
pickle.dump((S,E,NN,D),open('runs/sympoly.pkl','wb'))
def at(poly,val): return poly.compose(k,val)
print('w1z1',at(NN[0],z[0]).factor_list()); print('w2z2',len(at(NN[1],z[1]).terms()),'w4z3',at(NN[3],z[2]).factor_list())
print('w3z2 == 8*..Delta?', (at(NN[2],z[1])).quo(D), at(NN[2],z[1]).rem([D]))
E
export OMP_NUM_THREADS=1; time timeout 600 /TOOLS/python3 -I scripts/sympoly.py
````

### TOOL RESULT  2026-12-25T08:28:26

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/scripts/sympoly.py", line 3, in <module>
    from ringF import *
  File "/WORK/scripts/ringF.py", line 2, in <module>
    from sympy import ring, QQ
ModuleNotFoundError: No module named 'sympy'

real	0m0.025s
user	0m0.017s
sys	0m0.008s
````

### TOOL CALL Bash  2026-12-25T08:28:29

````
command:
cd /WORK; export OMP_NUM_THREADS=1; which python3; python3 -I -c "import sympy;print(sympy.__file__)"; time timeout 600 python3 -I scripts/sympoly.py 2>&1 | cut -c1-900
````

### TOOL RESULT  2026-12-25T08:28:30

````
/PYTHON/bin/python3
/PYTHON/lib/python3.12/site-packages/sympy/__init__.py
{(0, 1, 2): 8, (0, 1, 1): 32, (0, 1, 0): 55, (0, 2, 1): 7, (0, 2, 0): 21, (1, 2, 1): 13, (1, 2, 0): 41}
0 0 {3: 16, 2: 32*a*u + 32*b*v - 16*d - 16, 1: 16*a**2*u**2 + 32*a*b*u*v - 16*a*u*d - 16*a*u + 16*b**2*v**2 - 16*b*v*d - 16*b*p, 0: 16*a*b*u*v - 16*a*b*u*p + 16*b**2*v**2 - 16*b**2*v*p - 16*b*v*d - 16*b*v + 16*b*d*p + 16*b*p}
0 2 {1: 8*b, 0: 8*a*b*u + 8*b**2*v - 8*b*d - 8*b}
2 0 {1: -8*a*u*v + 8*a*u*p - 8*u*q + 8*v + 8*p*q*n - 16*p, 0: 17}
2 2 {2: -4, 1: -8*a*u - 4*b*v - 4*q*n + 8, 0: -4*a**2*u**2 - 4*a*b*u*v - 4*a*u*q*n + 8*a*u - 4*b*u*q + 4*b*v - 4*b*p + 4*q*n - 4}
E1 -16 E2 8
Traceback (most recent call last):
  File "/WORK/scripts/sympoly.py", line 31, in <module>
    pickle.dump((S,E,NN,D),open('runs/sympoly.pkl','wb'))
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/rings.py", line 285, in __getstate__
    for key in state:
               ^^^^^
RuntimeError: dictionary changed size during iteration

real	0m0.265s
user	0m0.221s
sys	0m0.047s
````

### TOOL CALL Bash  2026-12-25T08:28:47

````
command:
cd /WORK; export OMP_NUM_THREADS=1; 
python3 - <<'E'
s=open('scripts/sympoly.py').read()
s=s.replace("pickle.dump((S,E,NN,D),open('runs/sympoly.pkl','wb'))\n","")
open('scripts/sympoly.py','w').write(s)
E
timeout 600 python3 -I scripts/sympoly.py 2>&1 | tail -4| cut -c1-700
cat scripts/n0.py | head -20
cat > scripts/t1.py <<'E'
import sys; sys.path.insert(0,'scripts')
import numpy as np
from closed import *
rng=np.random.default_rng(1)
for n in (1,2,3,-4,5):
    x=rng.normal(size=(40000,7))*rng.choice([.1,.4,1.],size=(40000,7)); x[:,4]=abs(x[:,4])
    x=newtonb(x,n); m,c,co=cond(x,n); g=m>1e-6; x=x[g]; s=symb(x,n)<1e-9
    x=x[s]; a,b,u,v,d,p,q=x.T; h=1-u*a-v*b; z=[0*h,h,h+d]
    n1,n2,n3=[allN(x,n,z[j])[0]/8 for j in range(3)]; q1=h*(h+d); q2=-h*d; q3=(h+d)*d
    U1=-2*n1[0]/q1; G=2*n2[0]/q2; V=-2*n3[0]/q3; Hp=2*n2[1]/q2/2; UD=-2*n3[2]/q3; LD=2*n2[2]/q2; E=2*n1[2]/q1
    print(n,len(x),[float(abs(t).max()) for t in (U1-G+V-1, G-U1*(1-Hp), G-U1*(1-2*Hp), V*UD-1, LD+E-UD-n*n+1)], V.max(),Hp.max(),c.sum())
E
python3 scripts/t1.py
````

### TOOL RESULT  2026-12-25T08:28:59

````
E1 -16 E2 8
w1z1 (mpq(-4,1), [(a**2*u**2 + a*b*u*v + a*u*q*n - 2*a*u + b*u*q - b*v + b*p - q*n + 1, 1)])
w2z2 27 w4z3 (mpq(4,1), [(b*u*q - b*v*d - b*v*q*n + d**2 + d*q*n + d + q*n, 1)])
w3z2 == 8*..Delta? -4 0
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,closed0 as cl,time; np.seterr(all='ignore'); rng=np.random.default_rng(int(sys.argv[2])); n=int(sys.argv[3]); t0=time.time(); c=[0]*6; mn=[9.]*5; ex=None; D=[]
while time.time()-t0<20:
    x=rng.normal(size=(3000,7))*rng.choice([.3,.6,1]); x[:,4]=np.exp(rng.normal(size=3000)*2)
    try: x=cl.newtonb(x,n,60)
    except Exception: c[5]+=1; continue
    x=x[np.abs(x).max(1)<30]
    if not len(x): continue
    a,b,u,v,d,p,q=x.T; h=1-u*a-v*b; A=b+n*a; L=(h>1e-3)&(d>1e-3); s=cl.symb(x,n)<1e-6
    c[0]+=len(x); c[1]+=L.sum(); c[2]+=(L&~s).sum()
    g=L&~s
    if g.any(): D.append(np.maximum(np.abs(d+n*q),np.abs(h+p*A))[g])
    mar,cnt,co=cl.cond(x,n); ok=(mar>1e-6)&s; c[3]+=ok.sum(); c[4]+=(ok&(cnt.sum(0)>0)).sum()
    if ok.any():
        co=co[:,:,ok]/8; h,d,u,a,q,b,p=[t[ok] for t in (h,d,u,a,q,b,p)]
        N3p=co[1,2]+2*co[2,2]*h; N3q=co[1,2]+2*co[2,2]*(h+d)
        for i,t in enumerate([1-u*a-n*q, 1-u*a-n*q+h, co[1,3]+2*co[2,3]*(h+d), -N3p, d+n*q]): mn[i]=min(mn[i],t.min())
D=np.concatenate(D) if D else np.zeros(0)
print('n',n,'solved,len,len&asym,sym&res,viol,crash',c,'min 1-ua-nq, +h, N4p(z3), -N3p(z2), d+nq',['%.4g'%t for t in mn],'asym max(|d+nq|,|h+pA|)','%.3g'%D.max() if len(D) else None)
/WORK/scripts/closed.py:48: RuntimeWarning: divide by zero encountered in divide
  R=np.array([-n1[0]/q1,-n1[1]/q1,n2[1]/q2,n2[2]/q2,-n3[2]/q3,n3[3]/q3])/8
/WORK/scripts/closed.py:48: RuntimeWarning: overflow encountered in divide
  R=np.array([-n1[0]/q1,-n1[1]/q1,n2[1]/q2,n2[2]/q2,-n3[2]/q3,n3[3]/q3])/8
/WORK/scripts/closed.py:48: RuntimeWarning: invalid value encountered in divide
  R=np.array([-n1[0]/q1,-n1[1]/q1,n2[1]/q2,n2[2]/q2,-n3[2]/q3,n3[3]/q3])/8
/WORK/scripts/closed.py:56: RuntimeWarning: divide by zero encountered in divide
  r1=t/c2; r2=c0/t; cnt.append(np.nansum([(r>lo[i])&(r<hi[i]) for r in (r1,r2)],axis=0))
1 15474 [2.560174294785611e-13, 0.4999975646214654, 4.693902155850083e-09, 1.917246361671232e-09, 1.864464138634503e-11] 0.43644698495300355 0.4999999999226281 45575
2 13113 [3.3673064336881e-13, 0.4999839379717228, 5.525180313270539e-11, 1.04695867531035e-08, 1.0913936421275139e-11] 0.2930814694805256 0.4999999999961749 46756
3 12368 [1.0849654508149342e-11, 0.4999803397794148, 7.793423719704151e-07, 6.10947181733934e-10, 1.2732925824820995e-11] 0.22020042164847764 0.4999999998166574 47015
-4 12146 [2.1116441928370477e-13, 0.49999046957353865, 6.560370024999429e-10, 8.579215116100158e-09, 2.1827872842550278e-11] 0.17472191833210368 0.49999999922692506 46876
5 12096 [1.460387366591931e-12, 0.4999925911854852, 6.3280367612605914e-09, 9.893786334647103e-08, 3.26032534303522e-11] 0.14812129167415297 0.49999999999786987 47018
````

### TOOL CALL Bash  2026-12-25T08:29:18

````
command:
cd /WORK; cat > scripts/t2.py <<'E'
import sys; sys.path.insert(0,'scripts')
from sympy import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import sympoly as sp
s,d,h,u,A,n=symbols('s d h u A n')
B0=u*A+n*h; mu=1-s*n*B0; Lam=1-u**2-s*n**2*h; lam=Lam/mu
p=s*(A*(1-u**2)-n*h*u)/mu; q=-s*d*B0; T=u-n*p
a=cancel((u*(h+p*A)+d*mu*T)/lam); b=cancel(A-n*a)
print('a=',factor(a)); print('b=',factor(b)); 
E2=b**2+b*p+b*q*T-(1-u*a)*(1-h-u*a-b*p)
E4=(1-u*a)*(A-a*B0)-b*A*p+b*(2*n*d-u*b+(n**2-1)*q)*B0-b*d/s
f2=factor(E2); f4=factor(E4)
print('E2:',f2); print('E4:',f4)
v=cancel((1-h-u*a)/b)
import pickle
sub={'a':a,'b':b,'u':u,'v':v,'d':d,'p':p,'q':q,'n':n}
gens=[symbols(x) for x in 'k a b u v d p q n'.split()]
for kk,c in sp.S.items():
    e=c.as_expr(*gens)
    e=e.subs({gens[1]:a,gens[2]:b,gens[4]:v,gens[6]:p,gens[7]:q},simultaneous=True)
    fe=factor(e); print(kk,str(fe)[:700])
E
time timeout 900 python3 scripts/t2.py
````

### TOOL RESULT  2026-12-25T08:30:33

````
a= -(A**2*d*n**2*s**2*u - A**2*s*u**3 + A**2*s*u + A*d*h*n**3*s**2 - A*d*n*s*u**2 - A*d*n*s - 2*A*h*n*s*u**2 - d*h*n**2*s*u + d*u - h**2*n**2*s*u + h*u)/(h*n**2*s + u**2 - 1)
b= (A*n*s*u + h*n**2*s - 1)*(A*d*n**2*s - A*u**2 + A - d*n*u - h*n*u)/(h*n**2*s + u**2 - 1)
E2: (A**4*d**2*n**6*s**4*u**2 - A**4*d**2*n**4*s**4*u**2 - 2*A**4*d*n**4*s**3*u**4 + 2*A**4*d*n**4*s**3*u**2 + 2*A**4*d*n**2*s**3*u**4 - 2*A**4*d*n**2*s**3*u**2 + A**4*n**2*s**2*u**6 - 2*A**4*n**2*s**2*u**4 + A**4*n**2*s**2*u**2 - A**4*s**2*u**6 + 2*A**4*s**2*u**4 - A**4*s**2*u**2 + 2*A**3*d**2*h*n**7*s**4*u - 2*A**3*d**2*h*n**5*s**4*u - 2*A**3*d**2*n**5*s**3*u**3 - 2*A**3*d**2*n**5*s**3*u + 2*A**3*d**2*n**3*s**3*u**3 + 2*A**3*d**2*n**3*s**3*u - 6*A**3*d*h*n**5*s**3*u**3 + 4*A**3*d*h*n**5*s**3*u + 6*A**3*d*h*n**3*s**3*u**3 - 2*A**3*d*h*n**3*s**3*u + 2*A**3*d*n**3*s**2*u**5 + 2*A**3*d*n**3*s**2*u**3 - 4*A**3*d*n**3*s**2*u - 2*A**3*d*n*s**2*u**5 + 2*A**3*d*n*s**2*u + 4*A**3*h*n**3*s**2*u**5 - 6*A**3*h*n**3*s**2*u**3 + 2*A**3*h*n**3*s**2*u - 4*A**3*h*n*s**2*u**5 + 4*A**3*h*n*s**2*u**3 - 2*A**3*n*s*u**5 + 4*A**3*n*s*u**3 - 2*A**3*n*s*u + A**2*d**2*h**2*n**8*s**4 - A**2*d**2*h**2*n**6*s**4 - 4*A**2*d**2*h*n**6*s**3*u**2 - 2*A**2*d**2*h*n**6*s**3 + 4*A**2*d**2*h*n**4*s**3*u**2 + A**2*d**2*h*n**4*s**3 + A**2*d**2*n**4*s**2*u**4 + 4*A**2*d**2*n**4*s**2*u**2 + A**2*d**2*n**4*s**2 - A**2*d**2*n**2*s**2*u**4 - 5*A**2*d**2*n**2*s**2*u**2 - 6*A**2*d*h**2*n**6*s**3*u**2 + 2*A**2*d*h**2*n**6*s**3 + 6*A**2*d*h**2*n**4*s**3*u**2 - A**2*d*h**2*n**4*s**3 - 2*A**2*d*h*n**4*s**3 + 6*A**2*d*h*n**4*s**2*u**4 + 4*A**2*d*h*n**4*s**2*u**2 - 4*A**2*d*h*n**4*s**2 - 6*A**2*d*h*n**2*s**2*u**4 - 5*A**2*d*h*n**2*s**2*u**2 + A**2*d*h*n**2*s**2 - 2*A**2*d*n**2*s**2*u**2 + 2*A**2*d*n**2*s**2 - 4*A**2*d*n**2*s*u**4 + 2*A**2*d*n**2*s*u**2 + 2*A**2*d*n**2*s + 2*A**2*d*s*u**4 - 2*A**2*d*s*u**2 + 6*A**2*h**2*n**4*s**2*u**4 - 6*A**2*h**2*n**4*s**2*u**2 + A**2*h**2*n**4*s**2 - 6*A**2*h**2*n**2*s**2*u**4 + 2*A**2*h**2*n**2*s**2*u**2 + 2*A**2*h*n**2*s**2*u**2 - 2*A**2*h*n**2*s**2 - 6*A**2*h*n**2*s*u**4 + 8*A**2*h*n**2*s*u**2 - 2*A**2*h*n**2*s + 2*A**2*h*s*u**4 - 2*A**2*h*s*u**2 + 2*A**2*s*u**4 - 4*A**2*s*u**2 + 2*A**2*s + A**2*u**4 - 2*A**2*u**2 + A**2 - 2*A*d**2*h**2*n**7*s**3*u + 2*A*d**2*h**2*n**5*s**3*u + 2*A*d**2*h*n**5*s**2*u**3 + 4*A*d**2*h*n**5*s**2*u - 2*A*d**2*h*n**3*s**2*u**3 - 2*A*d**2*h*n**3*s**2*u - 2*A*d**2*n**3*s*u**3 - 2*A*d**2*n**3*s*u + 4*A*d**2*n*s*u**3 - 2*A*d*h**3*n**7*s**3*u + 2*A*d*h**3*n**5*s**3*u + 6*A*d*h**2*n**5*s**2*u**3 + 2*A*d*h**2*n**5*s**2*u - 6*A*d*h**2*n**3*s**2*u**3 - 2*A*d*h**2*n**3*s**2*u + 4*A*d*h*n**3*s**2*u - 8*A*d*h*n**3*s*u**3 + 2*A*d*h*n**3*s*u + 8*A*d*h*n*s*u**3 + 4*A*d*n*s*u**3 - 4*A*d*n*s*u + 2*A*d*n*u**3 - 2*A*d*n*u + 4*A*h**3*n**5*s**2*u**3 - 2*A*h**3*n**5*s**2*u - 4*A*h**3*n**3*s**2*u**3 + 4*A*h**2*n**3*s**2*u - 6*A*h**2*n**3*s*u**3 + 4*A*h**2*n**3*s*u + 4*A*h**2*n*s*u**3 + 4*A*h*n*s*u**3 - 4*A*h*n*s*u + 2*A*h*n*u**3 - 2*A*h*n*u + d**2*h**2*n**6*s**2*u**2 - d**2*h**2*n**4*s**2*u**2 - 2*d**2*h*n**4*s*u**2 + d**2*h*n**2*s*u**2 + d**2*n**2*u**2 - d**2*u**4 + 2*d*h**3*n**6*s**2*u**2 - 2*d*h**3*n**4*s**2*u**2 - 4*d*h**2*n**4*s*u**2 + 3*d*h**2*n**2*s*u**2 - 2*d*h*n**2*s*u**2 + 2*d*h*n**2*u**2 - d*h*u**4 - d*h*u**2 - 2*d*u**4 + 2*d*u**2 + h**4*n**6*s**2*u**2 - h**4*n**4*s**2*u**2 + h**3*n**4*s**2 - 2*h**3*n**4*s*u**2 + 2*h**3*n**2*s*u**2 - h**2*n**4*s**2 - 2*h**2*n**2*s + h**2*n**2*u**2 - h**2*u**2 - 2*h*n**2*s*u**2 + 2*h*n**2*s - h*u**4 + h - u**4 + 2*u**2 - 1)/(h*n**2*s + u**2 - 1)**2
E4: -(A**5*d**2*n**6*s**5*u**4 - A**5*d**2*n**4*s**5*u**4 - 2*A**5*d*n**4*s**4*u**6 + 2*A**5*d*n**4*s**4*u**4 + 2*A**5*d*n**2*s**4*u**6 - 2*A**5*d*n**2*s**4*u**4 + A**5*n**2*s**3*u**8 - 2*A**5*n**2*s**3*u**6 + A**5*n**2*s**3*u**4 - A**5*s**3*u**8 + 2*A**5*s**3*u**6 - A**5*s**3*u**4 + 4*A**4*d**2*h*n**7*s**5*u**3 - 4*A**4*d**2*h*n**5*s**5*u**3 - A**4*d**2*n**5*s**4*u**5 - 3*A**4*d**2*n**5*s**4*u**3 + A**4*d**2*n**3*s**4*u**5 + 3*A**4*d**2*n**3*s**4*u**3 - 9*A**4*d*h*n**5*s**4*u**5 + 7
[... 9379 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:30:48

````
command:
cd /WORK; cat > scripts/t3.py <<'E'
from sympy import *
s,d,h,u,A,n=symbols('s d h u A n')
B0=u*A+n*h; mu=1-s*n*B0; Lam=1-u**2-s*n**2*h; lam=Lam/mu
p=s*(A*(1-u**2)-n*h*u)/mu; q=-s*d*B0; T=u-n*p
a=cancel((u*(h+p*A)+d*mu*T)/lam); b=cancel(A-n*a)
E2=b**2+b*p+b*q*T-(1-u*a)*(1-h-u*a-b*p)
E4=((1-u*a)*(A-a*B0)-b*A*p+b*(2*n*d-u*b+(n**2-1)*q)*B0-b*d/s)
n2=expand(cancel(E2*Lam**2)); n4=expand(cancel(E4*Lam**2))
print(factor(n2.coeff(d,2)),'|',factor(n4.coeff(d,2)))
print('n2(d=0)',factor(n2.coeff(d,0))); print('n4(d=0)',factor(n4.coeff(d,0)))
for c in (u*B0, u**2*A, u*B0-n, u*B0+n*(1-u**2)):
    r=factor(n4+c*n2); print(c,len(str(r)),str(r)[:600])
# resultant-like
al2,al4=n2.coeff(d,2),n4.coeff(d,2); g=gcd(al2,al4)
r=factor(expand(cancel(al4/g)*n2-cancel(al2/g)*n4)); print('elim d^2:',len(str(r)),str(r)[:900])
E
time timeout 300 python3 scripts/t3.py
````

### TOOL RESULT  2026-12-25T08:31:12

````
(A*n*s - u)**2*(A**2*n**4*s**2*u**2 - A**2*n**2*s**2*u**2 + 2*A*h*n**5*s**2*u - 2*A*h*n**3*s**2*u - 2*A*n**3*s*u + 2*A*n*s*u + h**2*n**6*s**2 - h**2*n**4*s**2 - 2*h*n**4*s + h*n**2*s + n**2 - u**2) | -(A*n*s - u)*(A*n*s*u + h*n**2*s - 1)*(A**3*n**4*s**3*u**3 - A**3*n**2*s**3*u**3 + 3*A**2*h*n**5*s**3*u**2 - 3*A**2*h*n**3*s**3*u**2 - 2*A**2*n**3*s**2*u**2 + 2*A**2*n*s**2*u**2 + 3*A*h**2*n**6*s**3*u - 3*A*h**2*n**4*s**3*u - 5*A*h*n**4*s**2*u + 3*A*h*n**2*s**2*u - A*n**2*s*u**3 + 2*A*n**2*s*u - A*s*u**3 + h**3*n**7*s**3 - h**3*n**5*s**3 - 3*h**2*n**5*s**2 + h**2*n**3*s**2 - h*n**3*s*u**2 + 3*h*n**3*s - h*n*s*u**2 + n*u**2 - n)/s
n2(d=0) A**4*n**2*s**2*u**6 - 2*A**4*n**2*s**2*u**4 + A**4*n**2*s**2*u**2 - A**4*s**2*u**6 + 2*A**4*s**2*u**4 - A**4*s**2*u**2 + 4*A**3*h*n**3*s**2*u**5 - 6*A**3*h*n**3*s**2*u**3 + 2*A**3*h*n**3*s**2*u - 4*A**3*h*n*s**2*u**5 + 4*A**3*h*n*s**2*u**3 - 2*A**3*n*s*u**5 + 4*A**3*n*s*u**3 - 2*A**3*n*s*u + 6*A**2*h**2*n**4*s**2*u**4 - 6*A**2*h**2*n**4*s**2*u**2 + A**2*h**2*n**4*s**2 - 6*A**2*h**2*n**2*s**2*u**4 + 2*A**2*h**2*n**2*s**2*u**2 + 2*A**2*h*n**2*s**2*u**2 - 2*A**2*h*n**2*s**2 - 6*A**2*h*n**2*s*u**4 + 8*A**2*h*n**2*s*u**2 - 2*A**2*h*n**2*s + 2*A**2*h*s*u**4 - 2*A**2*h*s*u**2 + 2*A**2*s*u**4 - 4*A**2*s*u**2 + 2*A**2*s + A**2*u**4 - 2*A**2*u**2 + A**2 + 4*A*h**3*n**5*s**2*u**3 - 2*A*h**3*n**5*s**2*u - 4*A*h**3*n**3*s**2*u**3 + 4*A*h**2*n**3*s**2*u - 6*A*h**2*n**3*s*u**3 + 4*A*h**2*n**3*s*u + 4*A*h**2*n*s*u**3 + 4*A*h*n*s*u**3 - 4*A*h*n*s*u + 2*A*h*n*u**3 - 2*A*h*n*u + h**4*n**6*s**2*u**2 - h**4*n**4*s**2*u**2 + h**3*n**4*s**2 - 2*h**3*n**4*s*u**2 + 2*h**3*n**2*s*u**2 - h**2*n**4*s**2 - 2*h**2*n**2*s + h**2*n**2*u**2 - h**2*u**2 - 2*h*n**2*s*u**2 + 2*h*n**2*s - h*u**4 + h - u**4 + 2*u**2 - 1
n4(d=0) -A**5*n**2*s**2*u**8 + 2*A**5*n**2*s**2*u**6 - A**5*n**2*s**2*u**4 + A**5*s**2*u**8 - 2*A**5*s**2*u**6 + A**5*s**2*u**4 - 5*A**4*h*n**3*s**2*u**7 + 8*A**4*h*n**3*s**2*u**5 - 3*A**4*h*n**3*s**2*u**3 + 5*A**4*h*n*s**2*u**7 - 6*A**4*h*n*s**2*u**5 + A**4*h*n*s**2*u**3 + 2*A**4*n*s*u**7 - 4*A**4*n*s*u**5 + 2*A**4*n*s*u**3 - 10*A**3*h**2*n**4*s**2*u**6 + 12*A**3*h**2*n**4*s**2*u**4 - 3*A**3*h**2*n**4*s**2*u**2 + 10*A**3*h**2*n**2*s**2*u**6 - 6*A**3*h**2*n**2*s**2*u**4 - A**3*h*n**2*s**2*u**4 + A**3*h*n**2*s**2 + 8*A**3*h*n**2*s*u**6 - 12*A**3*h*n**2*s*u**4 + 4*A**3*h*n**2*s*u**2 - 2*A**3*h*s*u**6 + 2*A**3*h*s*u**4 - A**3*s*u**6 + A**3*s*u**4 + A**3*s*u**2 - A**3*s - A**3*u**6 + 2*A**3*u**4 - A**3*u**2 - 10*A**2*h**3*n**5*s**2*u**5 + 8*A**2*h**3*n**5*s**2*u**3 - A**2*h**3*n**5*s**2*u + 10*A**2*h**3*n**3*s**2*u**5 - 2*A**2*h**3*n**3*s**2*u**3 - 3*A**2*h**2*n**3*s**2*u**3 - A**2*h**2*n**3*s**2*u + 12*A**2*h**2*n**3*s*u**5 - 12*A**2*h**2*n**3*s*u**3 + 2*A**2*h**2*n**3*s*u - 6*A**2*h**2*n*s*u**5 + 2*A**2*h**2*n*s*u**3 - 3*A**2*h*n*s*u**5 + 2*A**2*h*n*s*u**3 + A**2*h*n*s*u - 3*A**2*h*n*u**5 + 4*A**2*h*n*u**3 - A**2*h*n*u - 5*A*h**4*n**6*s**2*u**4 + 2*A*h**4*n**6*s**2*u**2 + 5*A*h**4*n**4*s**2*u**4 - 3*A*h**3*n**4*s**2*u**2 + 8*A*h**3*n**4*s*u**4 - 4*A*h**3*n**4*s*u**2 - 6*A*h**3*n**2*s*u**4 + A*h**2*n**4*s**2 - 3*A*h**2*n**2*s*u**4 + 5*A*h**2*n**2*s*u**2 - 3*A*h**2*n**2*u**4 + 2*A*h**2*n**2*u**2 + A*h**2*u**4 + 2*A*h*n**2*s*u**2 - 2*A*h*n**2*s + 2*A*h*u**4 - 2*A*h*u**2 + A*u**4 - 2*A*u**2 + A - h**5*n**7*s**2*u**3 + h**5*n**5*s**2*u**3 - h**4*n**5*s**2*u + 2*h**4*n**5*s*u**3 - 2*h**4*n**3*s*u**3 - h**3*n**3*s*u**3 + 2*h**3*n**3*s*u - h**3*n**3*u**3 + h**3*n*u**3 + h**2*n*u**3 - h**2*n*u
u*(A*u + h*n) 2402 -(h*n**2*s + u**2 - 1)*(A**4*d**2*n**5*s**4*u**3 - A**4*d**2*n**3*s**4*u**3 - A**4*d*n**3*s**3*u**5 + A**4*d*n**3*s**3*u**3 + A**4*d*n*s**3*u**5 - A**4*d*n*s**3*u**3 + 3*A**3*d**2*h*n**6*s**4*u**2 - 3*A**3*d**2*h*n**4*s**4*u**2 - A**3*d**2*n**4*s**3*u**4 - 3*A**3*d**2*n**4*s**3*u**2 + A**3*d**2*n**2*s**3*u**4 + 2*A**3*d**2*n**2*s**3*u**2 - 4*A**3*d*h*n**4*s**3*u**4 + 3*A**3*d*h*n**4*s**3*u**2 + 4*A**3*d*h*n**2*s**3*u**4 - 2*A**3*d*h*n**2*s**3*u**2 + A**3*d*n**2*s**3*u**2 - A**3*d*n**2*s**3 + 3*A**3*d*n**2*s**2*u**4 - 3*A*
[... 2908 more characters cut ...]
````

## ASSISTANT  2026-12-25T08:31:34

Symmetric-branch signs are settled: the identities hold numerically and I have a hand proof. Now I'm looking for short symmetry pairings that make the branch split explicit.

### TOOL CALL Bash  2026-12-25T08:31:40

````
command:
cd /WORK; cat > scripts/t4.py <<'E'
import sys; sys.path.insert(0,'scripts')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from sympoly import *
# polynomial rows l_i = s_i * prod PI ; pairing Y=F-F^T numerator 8prod
Y=[[F[i][j]-F[j][i] for j in range(3)] for i in range(3)]
def rowmul(r,M): return [sum((r[l]*M[l][j] for l in range(3)),O) for j in range(3)]
rows={'t':[I1,O,O],'e2':[O,I1,O],'L':[O,O,I1]}
l=ID; f=[2*(k-z[j]) for j in range(3)]
dens={'t':1,'e2':1,'L':1}
for i,nm in ((1,'H'),(2,'D'),(3,'R')):
    l=mm(PI[i-1],l); 
    for lab,s in ((nm,Li[i][2]),(nm+'t',Li[i][0]),(nm+'f',Li[i][1])): 
        rows[lab]=rowmul(s,l); dens[lab]=i
import itertools
def pair(x,y):
    r=rowmul(rows[x],Y); return sum((r[j]*rows[y][j] for j in range(3)),O)
names=['t','e2','L','H','D','R','Ht','Hf','Dt','Df','Rt','Rf']
for x,y in itertools.combinations(names,2):
    e=pair(x,y)
    # divide by linear factors
    c=0
    for j in range(3):
        while e and not e.rem([f[j]]): e=e.quo(f[j]); c+=1
    co=coeffs(e) if e else {}
    print(x,y,'terms',{kk:len(t.terms()) for kk,t in co.items()}, [ (kk,str(t.factor_list())) for kk,t in co.items() if len(t.terms())<16][:2])
E
time timeout 100 python3 scripts/t4.py | cut -c1-600
````

### TOOL RESULT  2026-12-25T08:31:44

````
t e2 terms {2: 8, 1: 32, 0: 55} [(2, '(mpq(-16,1), [(a + b*u*v - b*u*p - u*d - u*q*n - u + d*p*n + p*q*n**2, 1)])')]
t L terms {1: 7, 0: 21} [(1, '(mpq(8,1), [(a*u*v - a*u*p + b + u*q - v - p*q*n + 2*p, 1)])')]
t H terms {2: 15, 1: 54, 0: 100} [(2, '(mpq(16,1), [(a*u*v**2 - a*u*v*p + a*u + b*u**2*v - b*u**2*p + b*v - u**2*d - u**2*q*n - u**2 + u*v*q + u*d*p*n + u*p*q*n**2 - v**2 - v*p*q*n + 2*v*p, 1)])')]
t D terms {3: 15, 2: 56, 1: 137, 0: 185} [(3, '(mpq(32,1), [(a*u*v - a*u*p + a*n + b*u*v*n - b*u*p*n + b - u*d*n - u*q*n**2 + u*q - u*n - v + d*p*n**2 + p*q*n**3 - p*q*n + 2*p, 1)])')]
t R terms {4: 8, 3: 33, 2: 118, 1: 270, 0: 318} [(4, '(mpq(64,1), [(a + b*u*v - b*u*p - u*d - u*q*n - u + d*p*n + p*q*n**2, 1)])')]
t Ht terms {2: 8, 1: 42, 0: 79} [(2, '(mpq(-16,1), [(a + b*u*v - b*u*p - u*d - u*q*n - u + d*p*n + p*q*n**2, 1)])')]
t Hf terms {1: 7, 0: 21} [(1, '(mpq(-8,1), [(a*u*v - a*u*p + b + u*q - v - p*q*n + 2*p, 1)])')]
t Dt terms {2: 15, 1: 62, 0: 100} [(2, '(mpq(32,1), [(a*u*v*p - a*u*p**2 + a*u + b*u**2*v - b*u**2*p + b*p - u**2*d - u**2*q*n - u**2 + u*d*p*n + u*p*q*n**2 + u*p*q - v*p - p**2*q*n + 2*p**2, 1)])')]
t Df terms {3: 8, 2: 37, 1: 99, 0: 100} [(3, '(mpq(-32,1), [(a + b*u*v - b*u*p - u*d - u*q*n - u + d*p*n + p*q*n**2, 1)])')]
t Rt terms {3: 56, 2: 209, 1: 531, 0: 804} []
t Rf terms {5: 7, 4: 31, 3: 123, 2: 286, 1: 613, 0: 867} [(5, '(mpq(-128,1), [(a*u*v - a*u*p + b + u*q - v - p*q*n + 2*p, 1)])')]
e2 L terms {1: 13, 0: 41} [(1, '(mpq(-8,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])')]
e2 H terms {2: 20, 1: 55, 0: 99} []
e2 D terms {3: 13, 2: 53, 1: 119, 0: 174} [(3, '(mpq(-32,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])')]
e2 R terms {3: 8, 2: 79, 1: 222, 0: 294} [(3, '(mpq(-64,1), [(a, 1), (a + b*u*v - b*u*p - u*d - u*q*n - u + d*p*n + p*q*n**2, 1)])')]
e2 Ht terms {1: 24, 0: 71} []
e2 Hf terms {1: 13, 0: 41} [(1, '(mpq(8,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])')]
e2 Dt terms {3: 8, 2: 35, 1: 70, 0: 99} [(3, '(mpq(32,1), [(a + b*u*v - b*u*p - u*d - u*q*n - u + d*p*n + p*q*n**2, 1)])')]
e2 Df terms {2: 21, 1: 82, 0: 99} []
e2 Rt terms {5: 8, 4: 34, 3: 120, 2: 320, 1: 600, 0: 858} [(5, '(mpq(128,1), [(a + b*u*v - b*u*p - u*d - u*q*n - u + d*p*n + p*q*n**2, 1)])')]
e2 Rf terms {5: 13, 4: 55, 3: 148, 2: 317, 1: 561, 0: 846} [(5, '(mpq(128,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])')]
L H terms {1: 17, 0: 55} []
L D terms {2: 13, 1: 56, 0: 102} [(2, '(mpq(-16,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1), (n, 1)])')]
L R terms {3: 13, 2: 52, 1: 122, 0: 177} [(3, '(mpq(-32,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])')]
L Ht terms {1: 13, 0: 41} [(1, '(mpq(8,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])')]
L Hf terms {} []
L Dt terms {2: 7, 1: 31, 0: 55} [(2, '(mpq(-16,1), [(a*u*v - a*u*p + b + u*q - v - p*q*n + 2*p, 1)])')]
L Df terms {2: 13, 1: 45, 0: 55} [(2, '(mpq(16,1), [(a**2*u*v + 2*a*u*q - a*v + a*p - b**2*u*v + 2*b*u*d + 2*b*u*q*n + b*u - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])')]
L Rt terms {4: 7, 3: 30, 2: 123, 1: 303, 0: 503} [(4, '(mpq(-64,1), [(a*u*v - a*u*p + b + u*q - v - p*q*n + 2*p, 1)])')]
L Rf terms {3: 7, 2: 84, 1: 261, 0: 495} [(3, '(mpq(-64,1), [(b, 1), (a*u*v - a*u*p + b + u*q - v - p*q*n + 2*p, 1)])')]
H D terms {1: 37, 0: 91} []
H R terms {2: 20, 1: 87, 0: 149} []
H Ht terms {1: 20, 0: 56} []
H Hf terms {1: 17, 0: 55} []
H Dt terms {1: 15, 0: 51} [(1, '(mpq(-8,1), [(a*u*v**2 - a*u*v*p + a*u + b*u**
[... 4513 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:32:17

````
command:
cd /WORK; cat > scripts/t5.py <<'E'
import sys; sys.path.insert(0,'scripts')
import io,contextlib,itertools
with contextlib.redirect_stdout(io.StringIO()):
    import sympoly as sp
from sympy import ring,QQ
R,s,d,u,b,v,n=ring('s,d,u,b,v,n',QQ)
B0=n+b*(u-n*v); m=1-s*n*B0
k1=m*(1+d*n**2*s)-u*b*n*s     # kappa
anum=m*(u-u*b*v+d*u-d*n*s*b)+u*b*s*(b-u*B0)
# common denominators: a=anum/k1 ; p=s(b+n a-uB0)/m
Anum=b*k1+n*anum
pn=s*(Anum-u*B0*k1)
print('p div by m?', not pn.rem([m]), 'A-uB0:',len(pn.terms()))
q=-s*d*B0
# evaluate polynomial c(a,b,u,v,d,p,q,n) homogenized with den k1 for a, m*k1 for p
def ev(c):
    dg=[0,0]
    ts=list(c.terms()); 
    da=max(e[1] for e,_ in ts); dp=max(e[6] for e,_ in ts); D=max(e[1]+e[6] for e,_ in ts)
    out=R(0)
    pw={}
    def P(x,e,nm):
        if (nm,e) not in pw: pw[(nm,e)]=x**e if e else R(1)
        return pw[(nm,e)]
    for e,co in ts:
        out+=co*P(anum,e[1],'a')*P(pn,e[6],'p')*P(k1,D-e[1]-e[6],'k')*P(m,dp-e[6],'m')*b**e[2]*u**e[3]*v**e[4]*d**e[5]*P(q,e[7],'q')*n**e[8]
    return out
def red(x):
    for f in (m,k1,s,d):
        while x and not x.rem([f]): x=x.quo(f)
    return x
Es=[red(ev(c)) for c in sp.E]
print('E lens',[len(e.terms()) for e in Es])
Ss={kk:red(ev(c)) for kk,c in sp.S.items()}
print('S lens',{kk:len(e.terms()) for kk,e in Ss.items()})
import time
for nm,x in [('E2',Es[1]),('E4',Es[3])]+list(Ss.items()):
    if x and len(x.terms())<4000:
        t=time.time(); fl=x.factor_list()[1]; print(nm,[(len(f.terms()),e,str(f)[:300] if len(f.terms())<25 else '') for f,e in fl],round(time.time()-t,1),flush=True)
E
time timeout 110 python3 scripts/t5.py | cut -c1-1500
````

### TOOL RESULT  2026-12-25T08:32:23

````
p div by m? True A-uB0: 18
E lens [0, 171, 1087, 651]
S lens {(0, 1, 2): 0, (0, 1, 1): 0, (0, 1, 0): 555, (0, 2, 1): 171, (0, 2, 0): 1160, (1, 2, 1): 436, (1, 2, 0): 2189}
E2 [(171, 1, '')] 0.1
E4 [(3, 1, 'u*b - b*v*n + n'), (418, 1, '')] 0.2
(0, 1, 0) [(5, 1, 's*d*u*b*n**2 - s*d*b*v*n**3 + s*d*n**3 - d*n + u*b'), (271, 1, '')] 2.4
(0, 2, 1) [(171, 1, '')] 0.1
(0, 2, 0) [(1160, 1, '')] 0.4
(1, 2, 1) [(436, 1, '')] 0.2
(1, 2, 0) [(2189, 1, '')] 0.7

real	0m5.240s
user	0m5.183s
sys	0m0.055s
````

### TOOL CALL Bash  2026-12-25T08:32:30

````
command:
cd /WORK; cat > scripts/t6.py <<'E'
import sys; sys.path.insert(0,'scripts')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    exec(open('scripts/t5.py').read().split("import time")[0])
E2=Es[1]; E4=[f for f,e in Es[3].factor_list()[1] if len(f.terms())>9][0]; G=[f for f,e in Ss[(0,1,0)].factor_list()[1] if len(f.terms())>9][0]
W=Ss[(1,2,1)]
gens=[s,d,u,b,v,n]; nm='sdubvn'
def lc(x,i):
    D=max(e[i] for e,_ in x.terms()); return D,R({tuple(0 if j==i else t for j,t in enumerate(e)):c for e,c in x.terms() if e[i]==D})
for lab,x in (('E2',E2),('E4',E4),('G',G),('W',W)):
    print(lab,len(x.terms()))
    for i in range(6):
        D,l=lc(x,i); print('  ',nm[i],D,[ (str(f)[:110],e) for f,e in l.factor_list()[1]] )
E
time timeout 110 python3 scripts/t6.py | cut -c1-900
````

### TOOL RESULT  2026-12-25T08:32:35

````
E2 171
   s 4 [('u*n + b*n**2 - b - v*n**2', 1), ('d', 2), ('u*b - b*v*n + n', 2), ('n', 4)]
   d 2 [('n', 1), ('s', 1), ('s*u*b*n - s*b*v*n**2 + s*n**2 - 1', 1), ('s**2*u**2*b*n**3 + s**2*u*b**2*n**4 - s**2*u*b**2*n**2 - 2*s**2*u*b*v*n**4 + s**2*u*n**4 - s**2*b**2*v*n**5 + ', 1)]
   u 6 [('b', 3), ('s*d*n**2 + 1', 1), ('s', 2)]
   b 3 [('s', 2), ('s**2*d**2*u**2*n**6 - s**2*d**2*u**2*n**4 - 2*s**2*d**2*u*v*n**7 + 2*s**2*d**2*u*v*n**5 + s**2*d**2*v**2*n**8 ', 1)]
   v 4 [('u', 2), ('b', 3), ('n', 4), ('s*d*n**2 + 1', 1), ('s', 2)]
   n 8 [('b - v', 1), ('d', 2), ('b*v - 1', 2), ('s', 4)]
E4 418
   s 6 [('n - 1', 1), ('n + 1', 1), ('d', 3), ('u*b - b*v*n + n', 4), ('n', 6)]
   d 3 [('n', 4), ('s*u*b*n - s*u*b - s*b*v*n**2 + s*b*v*n + s*n**2 - s*n - 1', 1), ('s*u*b*n + s*u*b - s*b*v*n**2 - s*b*v*n + s*n**2 + s*n - 1', 1), ('s', 2), ('s*u*b*n - s*b*v*n**2 + s*n**2 - 1', 2)]
   u 8 [('b', 4), ('s', 3)]
   b 4 [('u - v*n', 1), ('s', 3), ('s**3*d**3*u**3*n**8 - s**3*d**3*u**3*n**6 - 3*s**3*d**3*u**2*v*n**9 + 3*s**3*d**3*u**2*v*n**7 + 3*s**3*d**3*u*', 1)]
   v 5 [('u', 3), ('b', 4), ('n', 5), ('s', 3)]
   n 12 [('d', 3), ('b*v - 1', 4), ('s', 6)]
G 271
   s 5 [('u - v*n', 1), ('d', 3), ('u*b - b*v*n + n', 3), ('n', 6)]
   d 3 [('n', 1), ('s', 1), ('s*u*b*n - s*b*v*n**2 + s*n**2 - 1', 1), ('s**3*u**3*b**2*n**4 - 3*s**3*u**2*b**2*v*n**5 + 2*s**3*u**2*b*n**5 + 3*s**3*u*b**2*v**2*n**6 - 4*s**3*u*b*v*n*', 1)]
   u 7 [('d', 1), ('n', 1), ('b', 4), ('s*d*n**2 + 2', 1), ('s', 3)]
   b 4 [('d', 1), ('u**2 - u*v*n - 1', 1), ('u**2 - u*v*n + 1', 1), ('n', 1), ('u - v*n', 2), ('s*d*u*n**2 - s*d*v*n**3 + 2*u - v*n', 1), ('s', 3)]
   v 5 [('d', 1), ('u', 2), ('b', 4), ('n', 6), ('s*d*n**2 + 1', 1), ('s', 3)]
   n 10 [('v', 1), ('d', 3), ('b*v - 1', 3), ('s', 5)]
W 436
   s 6 [('n - 1', 1), ('n + 1', 1), ('d', 4), ('u*b - b*v*n + n', 4), ('n', 7)]
   d 4 [('n', 5), ('s*u*b*n - s*u*b - s*b*v*n**2 + s*b*v*n + s*n**2 - s*n - 1', 1), ('s*u*b*n + s*u*b - s*b*v*n**2 - s*b*v*n + s*n**2 + s*n - 1', 1), ('s', 2), ('s*u*b*n - s*b*v*n**2 + s*n**2 - 1', 2)]
   u 7 [('v', 1), ('b', 4), ('s', 2)]
   b 4 [('s', 2), ('s**4*d**4*u**4*n**9 - s**4*d**4*u**4*n**7 - 4*s**4*d**4*u**3*v*n**10 + 4*s**4*d**4*u**3*v*n**8 + 6*s**4*d**4*u', 1)]
   v 5 [('u', 3), ('b', 4), ('n', 4), ('s', 2)]
   n 13 [('d', 4), ('b*v - 1', 4), ('s', 6)]

real	0m4.243s
user	0m4.204s
sys	0m0.039s
````

### TOOL CALL Bash  2026-12-25T08:33:08

````
command:
cd /WORK; cat >> notes.md <<'E'
## Symmetry defect (09:xx): omega=(y23,-y13,y12) of F1-F1^T. Given (1),(2) and p B0 d=-q(A-B0T) the defect has one free scalar beta=y13 (k^0). y12=+-2(ub-nd-n^2 q)beta.
So E4 must equal beta * (lambda-type factor) mod the others. Fitting the factor numerically in scripts/t7.py.
Correct moment: G=U1(1-2H+) (tt coefficient of 1/k is 1, not 1/2). V*UD=1.
E
cat > scripts/t7.py <<'E'
import sys; sys.path.insert(0,'scripts')
import io,contextlib,itertools
with contextlib.redirect_stdout(io.StringIO()):
    import sympoly as sp
import numpy as np
from mpmath import mp,mpf,findroot,log
import random
mp.dps=40
S=sp.S; E=sp.E
def ev(c,x): return sum(mpf(int(co.numerator))/int(co.denominator)*mp.fprod(xx**e for xx,e in zip(x,ex)) for ex,co in c.terms())
random.seed(3); rows=[];rhs=[]
names='lam m u b n d h B0 v-p 1-ua A sB d+.. T h+pA chat q p h+d'.split()
k=0
while k<40:
    n=random.choice([1,2,3,4,5]); d,b,u,v=[mpf(random.uniform(-1.5,1.5)) for _ in range(4)]
    def f(a,p,q):
        x=[0,a,b,u,v,d,p,q,n]; A=b+n*a;B0=n+b*(u-n*v);T=u-n*p
        return [ev(E[0],x),ev(E[1],x),p*B0*d+q*(A-B0*T)]
    try: a,p,q=findroot(f,[random.uniform(-1,1) for _ in range(3)],tol=1e-50,maxsteps=60)
    except Exception: continue
    x=[0,a,b,u,v,d,p,q,n];h=1-u*a-v*b;A=b+n*a;B0=n+b*(u-n*v);T=u-n*p
    be=ev(S[(0,2,0)],x); e4=ev(E[3],x)
    if abs(be)<1e-15: print('beta 0',abs(e4)<1e-15); continue
    lam=1-u*T; m=1+n*q/d
    facs=[lam,m,u,b,n,d,h,B0,v-p,1-u*a,A,1,1,T,h+p*A,u*b-n*d-n*n*q,q,p,h+d]
    rows.append([float(log(abs(t))) for t in facs]+[1.]); rhs.append(float(log(abs(e4/be)))); k+=1
    if k<4: print(n,'S01_1',float(ev(S[(0,1,1)],x)),'ratio',float(e4/be))
M=np.array(rows); y=np.array(rhs)
# sparse search: up to 4 factors
idx=[i for i in range(19) if i not in (11,12)]
import itertools
for r in range(1,5):
    for c in itertools.combinations(idx,r):
        A_=M[:,list(c)+[19]]; sol,res,rk,_=np.linalg.lstsq(A_,y,rcond=None)
        if np.abs(A_@sol-y).max()<1e-8: print([names[i] for i in c],sol)
E
time timeout 120 python3 scripts/t7.py
````

### TOOL RESULT  2026-12-25T08:33:30

````
2 S01_1 -1.8367099231598242e-40 ratio 0.027253781599664677
2 S01_1 -8.717197486871822e-41 ratio 0.0024063661783935097
5 S01_1 7.346839692639297e-40 ratio 0.22420646677070372
['m', 'b', 'd', 'B0'] [ 1.         -1.          1.          1.         -2.07944154]

real	0m21.842s
user	0m21.766s
sys	0m0.059s
````

### TOOL CALL Bash  2026-12-25T08:33:52

````
command:
cd /WORK; cat >> notes.md <<'E'
KEY (numeric, 40 digits): given (1),(2),E34=pB0d+q(A-B0T)=0:  8 b E4 = +-beta (d+nq) B0. So d+nq!=0 => symmetric. Find exact cofactors (t8.py): a is explicit from (1).
E
cat > scripts/t8.py <<'E'
import sys; sys.path.insert(0,'scripts')
import io,contextlib,time
with contextlib.redirect_stdout(io.StringIO()):
    import sympoly as sp
from sympy import ring,QQ,groebner
from sympy.polys.groebnertools import groebner as gb
from sympy.polys.orderings import grevlex
Rr,b,u,v,d,p,q,n=ring('b,u,v,d,p,q,n',QQ,grevlex)
T=u-n*p; aa=u-u*b*(v-p)+(d+n*q)*T
def sub(c):
    out=Rr(0); pw=[Rr(1)]
    for e,co in c.terms():
        while len(pw)<=e[1]: pw.append(pw[-1]*aa)
        out+=co*pw[e[1]]*b**e[2]*u**e[3]*v**e[4]*d**e[5]*p**e[6]*q**e[7]*n**e[8]
    return out
E=[sub(c) for c in sp.E]; S={k:sub(c) for k,c in sp.S.items()}
A=b+n*aa; B0=n+b*(u-n*v); E34=p*B0*d+q*(A-B0*T)
beta=S[(0,2,0)]
print('lens E',[len(x.terms()) for x in E],'E34',len(E34.terms()),'S',{k:len(x.terms()) for k,x in S.items()})
t=time.time(); G=gb([E[1],E34],Rr); print('GB',len(G),[len(g.terms()) for g in G][:20],time.time()-t,flush=True)
for sg in (1,-1):
    r=(8*b*E[3]+sg*beta*(d+n*q)*B0).rem(G); print(sg,'rem',len(r.terms()))
    r=(8*b*d*E[2]-sg*beta*(d+n*q)*(A-B0*T)).rem(G); print(sg,'rem3',len(r.terms()))
ch=u*b-n*d-n*n*q; h=1-u*aa-v*b
print('S011',len(S[(0,1,1)].rem(G).terms()))
for sg in (1,-1): print('S010',len((S[(0,1,0)]+sg*4*ch*beta).rem(G).terms()),len((S[(0,1,0)]+sg*2*ch*beta).rem(G).terms()))
E
time timeout 60 python3 scripts/t8.py | cut -c1-900
````

### TOOL RESULT  2026-12-25T08:33:53

````
lens E [0, 18, 87, 85] E34 12 S {(0, 1, 2): 0, (0, 1, 1): 12, (0, 1, 0): 96, (0, 2, 1): 18, (0, 2, 0): 98, (1, 2, 1): 56, (1, 2, 0): 253}
GB 4 [31, 22, 12, 18] 0.006116151809692383
1 rem 0
1 rem3 0
-1 rem 89
-1 rem3 130
S011 0
S010 60 60
S010 60 0

real	0m0.472s
user	0m0.426s
sys	0m0.048s
````

### TOOL CALL Bash  2026-12-25T08:34:03

````
command:
cd /WORK; cat > scripts/t9.py <<'E'
exec(open('scripts/t8.py').read().split("print('S011'")[0])
import signal
def tm(f,sec=12):
    def h_(a,b): raise TimeoutError
    signal.signal(signal.SIGALRM,h_); signal.alarm(sec)
    try: return f()
    except TimeoutError: return None
    finally: signal.alarm(0)
print('S011/E34',S[(0,1,1)].quo(E34),S[(0,1,1)].rem([E34]))
h=1-u*aa-v*b; D=E[2]
B1=[E[1],E34,beta]
G1=tm(lambda:gb(B1,Rr)); print('GB+beta',G1 and len(G1))
S1,S0=S[(1,2,1)],S[(1,2,0)]
def test(nm,x,G):
    print(nm,len(x.rem(G).terms()))
mult={'1':Rr(1),'b':b,'d':d,'h':h,'u':u,'n':n,'m':d+n*q,'B0':B0,'v-p':v-p,'q':q,'T':T,'1-ua':1-u*aa,'p':p}
if G1:
    for nm,x in (('S121',S1),('S120',S0),('E3',E[2]),('E4',E[3])):
        print(nm,[k for k,m in mult.items() if not (x*m).rem(G1)], [k+'*'+k2 for (k,m),(k2,m2) in __import__('itertools').combinations(mult.items(),2) if not (x*m*m2).rem(G1)][:12])
G2=tm(lambda:gb(B1+[S1,S0],Rr)); print('GB full',G2 and len(G2))
if G2:
    for nm,x in (('E3',E[2]),('E4',E[3])):
        print(nm,[k for k,m in mult.items() if not (x*m).rem(G2)])
# S's as multiples of beta mod (E2,E34)
G0=G
for nm,x in (('S121',S1),('S120',S0)):
    for k,m in mult.items():
        pass
E
time timeout 60 python3 scripts/t9.py | cut -c1-900
````

### TOOL RESULT  2026-12-25T08:34:27

````
lens E [0, 18, 87, 85] E34 12 S {(0, 1, 2): 0, (0, 1, 1): 12, (0, 1, 0): 96, (0, 2, 1): 18, (0, 2, 0): 98, (1, 2, 1): 56, (1, 2, 0): 253}
GB 4 [31, 22, 12, 18] 0.006282329559326172
1 rem 0
1 rem3 0
-1 rem 89
-1 rem3 130
S011/E34 -16 0
GB+beta None
GB full None

real	0m24.454s
user	0m24.391s
sys	0m0.052s
````

### TOOL CALL Bash  2026-12-25T08:34:55

````
command:
cd /WORK; cat > scripts/t10.py <<'E'
exec(open('scripts/t8.py').read().split("print('S011'")[0].split("t=time.time()")[0])
from sympy import symbols,factor
Q,T_,D_,qq,nn=ring('T,d,q,n',QQ)
def sp1(x,vals):
    o=Q(0)
    for e,c in x.terms():
        t=Q(c)
        for vv,ee in zip(vals,e): t*=vv**ee
        o+=t
    return o
p0=-qq*T_; vals=[Q(0),T_*(1-nn*qq),p0,D_,p0,qq,nn]
print('family b=0,v=p')
for nm,x in [('E2',E[1]),('E3',E[2]),('E4',E[3]),('E34',E34)]+[(str(k),x) for k,x in S.items()]:
    y=sp1(x,vals); print(nm, y.factor_list() if y else 0)
# b=0 in general: beta
Q2,u_,v_,d_,p_,q_,n_=ring('u,v,d,p,q,n',QQ)
def sp2(x):
    o=Q2(0)
    for e,c in x.terms():
        if e[0]==0: o+=Q2({tuple(e[1:]):c})
    return o
print('b=0 general')
for nm,x in [('E2',E[1]),('E3',E[2]),('E4',E[3]),('E34',E34),('beta',beta),('g',S[(1,2,1)])]:
    y=sp2(x); print(nm,str(y.factor_list())[:700] if y else 0)
E
timeout 60 python3 scripts/t10.py
````

### TOOL RESULT  2026-12-25T08:34:57

````
Exit code 1
lens E [0, 18, 87, 85] E34 12 S {(0, 1, 2): 0, (0, 1, 1): 12, (0, 1, 0): 96, (0, 2, 1): 18, (0, 2, 0): 98, (1, 2, 1): 56, (1, 2, 0): 253}
family b=0,v=p
Traceback (most recent call last):
  File "/WORK/scripts/t10.py", line 14, in <module>
    y=sp1(x,vals); print(nm, y.factor_list() if y else 0)
      ^^^^^^^^^^^
  File "/WORK/scripts/t10.py", line 8, in sp1
    for vv,ee in zip(vals,e): t*=vv**ee
                                 ~~^^~~
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/rings.py", line 1228, in __pow__
    raise ValueError("0**0")
ValueError: 0**0
````

### TOOL CALL Bash  2026-12-25T08:34:59

````
command:
cd /WORK; sed -i 's/t\*=vv\*\*ee/t*=(vv**ee if ee else 1)/' scripts/t10.py; timeout 60 python3 scripts/t10.py | tail -n +2 | cut -c1-800
````

### TOOL RESULT  2026-12-25T08:34:59

````
family b=0,v=p
E2 0
E3 (mpq(1,1), [(T, 1), (T**4*d**2*q**2*n - T**4*d**2*q + 2*T**4*d*q**2*n - 2*T**4*d*q + T**4*q**2*n - T**4*q - 2*T**2*d*q**2*n + 2*T**2*d*q - 2*T**2*q**2*n + 2*T**2*q - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])
E4 (mpq(-1,1), [(T**4*d**2*q**2*n - T**4*d**2*q + 2*T**4*d*q**2*n - 2*T**4*d*q + T**4*q**2*n - T**4*q - 2*T**2*d*q**2*n + 2*T**2*d*q - 2*T**2*q**2*n + 2*T**2*q - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])
E34 0
(0, 1, 2) 0
(0, 1, 1) 0
(0, 1, 0) 0
(0, 2, 1) 0
(0, 2, 0) 0
(1, 2, 1) (mpq(-8,1), [(T**4*d**2*q**2*n - T**4*d**2*q + 2*T**4*d*q**2*n - 2*T**4*d*q + T**4*q**2*n - T**4*q - 2*T**2*d*q**2*n + 2*T**2*d*q - 2*T**2*q**2*n + 2*T**2*q - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])
(1, 2, 0) (mpq(8,1), [(T**2*d*q*n - T**2*d + T**2*q*n - T**2 + 1, 1), (T**4*d**2*q**2*n - T**4*d**2*q + 2*T**4*d*q**2*n - 2*T**4*d*q + T**4*q**2*n - T**4*q - 2*T**2*d*q**2*n + 2*T**2*d*q - 2*T**2*q**2*n + 2*T**2*q - d**2*n - 2*d*q*n**2 - q**2*n**3 + q**2*n - q, 1)])
b=0 general
E2 (mpq(1,1), [(u**2*v*d + u**2*v*q*n + u**2*v - u**2*d*p - u**2*p*q*n - u**2*p - u*v*d*p*n - u*v*p*q*n**2 + u*d*p**2*n + u*p**2*q*n**2 + u*q - v - p*q*n + 2*p, 1)])
E3 (mpq(1,1), [(u**4*d**2*p + 2*u**4*d*p*q*n + 2*u**4*d*p + u**4*p*q**2*n**2 + 2*u**4*p*q*n + u**4*p - u**3*v*d**2*p*n - 2*u**3*v*d*p*q*n**2 - 2*u**3*v*d*p*n - u**3*v*p*q**2*n**3 - 2*u**3*v*p*q*n**2 - u**3*v*p*n - 2*u**3*d**2*p**2*n - 4*u**3*d*p**2*q*n**2 - 2*u**3*d*p**2*n - 2*u**3*p**2*q**2*n**3 - 2*u**3*p**2*q*n**2 + 2*u**2*v*d**2*p**2*n**2 + 4*u**2*v*d*p**2*q*n**3 + 2*u**2*v*d*p**2*n**2 + 2*u**2*v*p**2*q**2*n**4 + 2*u**2*v*p**2*q*n**3 + u**2*d**2*p**3*n**2 + 2*u**2*d*p**3*q*n**3 - 2*u**2*d*p + u**2*p**3*q**2*n**4 - 2*u**2*p*q*n - 2*u**2*p - u*v*d**2*p**3*n**3 - 2*u*v*d*p**3*q*n**4 + u*v*d*p*n - u*v*p**3*q**2*n**5 + u*v*p*q*n**2 + u*v*p*n - u*d**2*n + u*d*p**2*n - u*d*q*n**2 + u*p**2*q*n**2 -
E4 (mpq(1,1), [(u**4*d**2*q + 2*u**4*d*q**2*n + 2*u**4*d*q + u**4*q**3*n**2 + 2*u**4*q**2*n + u**4*q - u**3*v*d**2*q*n - 2*u**3*v*d*q**2*n**2 - 2*u**3*v*d*q*n - u**3*v*q**3*n**3 - 2*u**3*v*q**2*n**2 - u**3*v*q*n - 2*u**3*d**2*p*q*n - 4*u**3*d*p*q**2*n**2 - 2*u**3*d*p*q*n - 2*u**3*p*q**3*n**3 - 2*u**3*p*q**2*n**2 + 2*u**2*v*d**2*p*q*n**2 + 4*u**2*v*d*p*q**2*n**3 + 2*u**2*v*d*p*q*n**2 + 2*u**2*v*p*q**3*n**4 + 2*u**2*v*p*q**2*n**3 + u**2*d**2*p**2*q*n**2 + 2*u**2*d*p**2*q**2*n**3 - 2*u**2*d*q + u**2*p**2*q**3*n**4 - 2*u**2*q**2*n - 2*u**2*q - u*v*d**2*p**2*q*n**3 - 2*u*v*d*p**2*q**2*n**4 + u*v*d*q*n - u*v*p**2*q**3*n**5 + u*v*q**2*n**2 + u*v*q*n + u*d*p*q*n + u*p*q**2*n**2 - u*p*q*n - v*d*p*q*n**2
E34 (mpq(1,1), [(d + q*n, 1), (n, 1), (u*q - p*q*n + p, 1)])
beta (mpq(8,1), [(v - p, 1), (u**2*d + u**2*q*n + u**2 - u*d*p*n - u*p*q*n**2 - 1, 1), (u**2*d + u**2*q*n + u**2 - u*d*p*n - u*p*q*n**2 + q*n - 1, 1)])
g (mpq(-8,1), [(u**3*v*d**2 + 2*u**3*v*d*q*n + 2*u**3*v*d + u**3*v*q**2*n**2 + 2*u**3*v*q*n + u**3*v - 2*u**2*v*d**2*p*n - 4*u**2*v*d*p*q*n**2 - 2*u**2*v*d*p*n - 2*u**2*v*p*q**2*n**3 - 2*u**2*v*p*q*n**2 + 2*u**2*d*q + 2*u**2*q**2*n + 2*u**2*q + u*v*d**2*p**2*n**2 + 2*u*v*d*p**2*q*n**3 - u*v*d + u*v*p**2*q**2*n**4 - u*v*q*n - u*v - 2*u*d*p*q*n + u*d*p - 2*u*p*q**2*n**2 + u*p*q*n + u*p + v*d*p*n + v*p*q*n**2 - d**2*n - d*p**2*n - 2*d*q*n**2 - p**2*q*n**2 - q**2*n**3 + q**2*n - q, 1)])
````

### TOOL CALL Bash  2026-12-25T08:35:16

````
command:
cd /WORK; cat > scripts/t11.py <<'E'
exec(open('scripts/t8.py').read().split("print('S011'")[0])
import itertools
P=2**31-1
def parity(e): # e over b,u,v,d,p,q,n ; two sign symmetries (n,a,u,q)->-, (n,b,v,p,q)->-
    b_,u_,v_,d_,p_,q_,n_=e; return ((u_+q_+n_)%2,(b_+v_+p_+q_+n_)%2)
def par(x):
    s={parity(e) for e,_ in x.terms()}; assert len(s)==1,s; return s.pop()
def monos(D):
    vs=[aa,b,u,v,d,p,q,n]; pr=[(1,0),(0,1),(1,0),(0,1),(0,0),(0,1),(1,1),(1,1)]
    for k in range(D+1):
        for c in itertools.combinations_with_replacement(range(8),k):
            yield c,tuple(sum(pr[i][j] for i in c)%2 for j in (0,1)),vs
def solve(target,D,gen):
    tp=par(target); gp=par(gen); need=((tp[0]+gp[0])%2,(tp[1]+gp[1])%2)
    cols=[];labs=[]
    for c,pp,vs in monos(D):
        if pp!=need: continue
        m=Rr(1)
        for i in c: m*=vs[i]
        cols.append((m*gen).rem(G)); labs.append(c)
    tr=target.rem(G)
    # sparse elimination over QQ
    piv=[]  # list of (leadmono, poly, combo)
    def reduce(x,cb):
        for lm,pp,cc in piv:
            co=x.get(lm,0)
            if co:
                x=x-pp*co
                for k,vv in cc.items(): cb[k]=cb.get(k,0)-vv*co
        return x,cb
    for x,l in zip(cols,labs):
        x,cb=reduce(x,{l:QQ(1)})
        if x:
            lm=x.leading_expv(); c0=x[lm]; piv.append((lm,x*(1/c0),{k:vv/c0 for k,vv in cb.items() if vv}))
    x,cb=reduce(tr,{})
    if x: return None
    return {''.join('abuvdpqn'[i] for i in k):-vv for k,vv in cb.items() if vv}
if __name__=='__main__':
    t=time.time()
    for nm,tg in (('b*S121',b*S[(1,2,1)]),('S010',S[(0,1,0)]),('b*S120',b*S[(1,2,0)])):
        for D in (2,3,4):
            r=solve(tg,D,beta); print(nm,D,r,round(time.time()-t,1),flush=True)
            if r: break
E
timeout 60 python3 scripts/t11.py | tail -n +7 | cut -c1-1200
````

### TOOL RESULT  2026-12-25T08:35:24

````
b*S121 2 None 0.1
b*S121 3 {'bu': mpq(1,1), 'dn': mpq(-1,1), 'qnn': mpq(-1,1)} 0.6
S010 2 None 0.7
S010 3 {'bu': mpq(2,1), 'dn': mpq(-2,1), 'qnn': mpq(-2,1)} 1.2
b*S120 2 None 1.3
b*S120 3 None 1.9
b*S120 4 None 8.0
````

### TOOL CALL Bash  2026-12-25T08:35:34

````
command:
cd /WORK; cat > scripts/t12.py <<'E'
from t11 import *
h=1-u*aa-v*b; s1=S[(1,2,1)]; s0=S[(1,2,0)]
r=(8*E[3]-s1+(u+(u-n*v)*(d+n*q))*beta).rem(G); print('8E4 rel:',len(r.terms()))
t=time.time()
for nm,tg in (('S120+h S121',s0+h*s1),('8E3+T S121',8*E[2]+T*s1),('8E3-T S121',8*E[2]-T*s1)):
    for D in (1,2,3,4):
        r=solve(tg,D,beta); print(nm,D,r,round(time.time()-t,1),flush=True)
        if r: break
E
sed -i '1s/.*/import sys; sys.path.insert(0,"scripts"); from t11 import */' scripts/t12.py
timeout 60 python3 scripts/t12.py | grep -v -E "^(lens|GB|1 rem|-1 rem)" | cut -c1-1200; date -u
````

### TOOL RESULT  2026-12-25T08:35:49

````
8E4 rel: 0
S120+h S121 1 None 0.0
S120+h S121 2 None 0.1
S120+h S121 3 None 1.4
S120+h S121 4 {'vdn': mpq(1,1), 'vqnn': mpq(1,1), 'ud': mpq(-1,1), 'u': mpq(-1,1), 'uqn': mpq(-1,1)} 5.5
8E3+T S121 1 {'': mpq(1,1)} 5.5
8E3-T S121 1 None 5.5
8E3-T S121 2 None 5.7
8E3-T S121 3 None 6.2
8E3-T S121 4 None 14.5
Fri Dec 25 08:35:49 UTC 2026
````

### TOOL CALL Bash  2026-12-25T08:36:29

````
command:
cd /WORK; cat >> notes.md <<'E'
## EXACT (08:36 UTC, scripts/t11,t12): beta=S020, gam=S121 (coeffs of 8prod(F1-F1^T), rescaled basis), chat=ub-nd-n^2q, sig=u+(u-nv)(d+nq)
S012=-16E1(sic (0,1,2)), S(0,2,1)=8E2, S(0,1,1)=-16E34 mod E1. Mod I=(E1,E2,E34):
 8E3=beta-T gam ; 8E4=gam-sig beta ; S(0,1,0)=2 chat beta ; S(1,2,0)=-h gam - sig beta ; 8bE4=-(d+nq)B0 beta ; 8bdE3=(d+nq)(A-B0T)beta
=> symmetric => (1)-(4) always. Conversely (1)-(4), Delta!=0,h,d>0 => symmetric, or d+nq=0, uT=1, h+pA=0 (n!=0). n=0,b=0 case: h=1-sig T, fine.
Extra chart: W=u^2, nu=h/(1-W), B=-ub/n>0: A=nu*n*u, B0=n nu, ua=W nu+B, bv=1-nu-B, d=(1-Q)(W(1-nu)/B-2)-(N-1)B. L,D rods done by hand. R,H to do (t13.py).
E
cat > scripts/t13.py <<'E'
import sys; sys.path.insert(0,'scripts')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import sympoly as sp
from sympy import *
W,nu,B,N,u,n,k,d,D=symbols('W nu B N u n k d D')
Q=W*nu; h=nu*(1-W)
dval=(1-Q)*(W*(1-nu)/B-2)-(N-1)*B
b=-n*B/u; a=u*nu+B/u; v=(1-nu-B)/b; p=(u**2-1)/(n*u); q=-d/n
def ev(c):   # substitute keeping d symbol, then reduce u^2=W, n^2=N
    e=c.as_expr(*symbols('k a_ b_ u v_ d p_ q_ n')).subs(dict(zip(symbols('a_ b_ v_ p_ q_'),(a,b,v,p,q))),simultaneous=True)
    e=cancel(together(e.subs({W:u**2})))
    return e
def red(e):
    nn,dd=fraction(together(e)); 
    f=lambda x: x
    e=factor(e.subs(W,u**2))
    return e
def WN(e): # rewrite even powers
    e=cancel(e.subs(W,u**2)); nn,dd=fraction(e)
    def g(x):
        P=Poly(expand(x),u,n); o=0; par=None
        for (i,j),c in P.terms():
            if par is None: par=(i%2,j%2)
            assert (i%2,j%2)==par
            o+=c*W**(i//2)*N**(j//2)
        return o,par
    a1,p1=g(nn); a2,p2=g(dd); return factor(a1/a2)*(u**(p1[0]-p2[0]))*(n**(p1[1]-p2[1]))
print('check d eq2:',simplify((ev(sp.E[1])*1).subs(d,dval.subs({W:u**2,N:n**2}))))
for i in (0,2,3): print('E',i+1,simplify(ev(sp.E[i]).subs(d,dval.subs({W:u**2,N:n**2}))))
z=[0,h,h+d]
for i,lab in ((0,'w1'),(3,'w4'),(1,'w2'),(2,'w3')):
    e=ev(sp.NN[i]); 
    for j in range(3):
        den=Integer(1)
        for l in range(3):
            if l!=j: den*=(z[j]-z[l])
        r=2*e.subs(k,z[j].subs(W,u**2) if j else 0)/(8*(2 if i==1 else 1)*den)
        try: s=WN(cancel(r.subs(W,u**2)))
        except AssertionError: s='odd'
        print(lab,'2res z%d'%(j+1),str(s)[:700],flush=True)
for kk in ((0,2,0),(1,2,1)): 
    print(kk,factor(ev(sp.S[kk]).subs(d,dval.subs({W:u**2,N:n**2}))))
E
timeout 100 python3 scripts/t13.py | cut -c1-900
````

### TOOL RESULT  2026-12-25T08:36:30

````
check d eq2: 0
E 1 0
E 3 0
E 4 0
w1 2res z1 -(W*nu - 1)*(-B*W + B - W**2*nu + W*d + W*nu)/(W*nu*(W - 1)*(-W*nu + d + nu))
w1 2res z2 (B*W - B + W*d*nu - W*d)/(W*d*nu*(W - 1))
w1 2res z3 -B*(W*d - W + 1)/(W*d*(-W*nu + d + nu))
w4 2res z1 (-B*W + B - W**2*nu + W*d + W*nu)/((W - 1)*(-W*nu + d + nu))
w4 2res z2 -1/(W - 1)
w4 2res z3 B/(-W*nu + d + nu)
w2 2res z1 -(-B**3*N*W**3*nu + B**3*N*W**2*nu + B**3*N*W**2 - B**3*N*W + B**3*W**3*nu - B**3*W**2*nu - B**3*W**2 + B**3*W + B**2*N*W**4*nu**2 - B**2*N*W**3*d*nu - 3*B**2*N*W**3*nu**2 + 2*B**2*N*W**2*d*nu + 2*B**2*N*W**2*nu**2 + B**2*N*W**2*nu - B**2*N*W*d - B**2*N*W*nu + B**2*W**4*nu**2 - B**2*W**3*d*nu + B**2*W**3*nu**2 - 3*B**2*W**3*nu + 2*B**2*W**2*d - 2*B**2*W**2*nu**2 + B**2*W**2*nu + B**2*W**2 - B**2*W*d + 2*B**2*W*nu - B**2 + 2*B*W**4*nu**3 - 2*B*W**4*nu**2 - 2*B*W**3*d*nu**2 + 2*B*W**3*d*nu - B*W**3*nu**3 - 2*B*W**3*nu**2 + 3*B*W**3*nu + B*W**2*d**2*nu - B*W**2*d**2 + B*W**2*d*nu - B*W**2*d - B*W**2*nu**3 + 3*B*W**2*nu**2 - B*W**2*nu - B*W**2 + B*W*d*nu - B*W*d + B*W*nu**2 - 2*B*W*nu + B*W + W*
w2 2res z2 (B**3*N*W**2 - B**3*N*W - B**3*W**2 + B**3*W + B**2*N*W**2*d*nu - B**2*N*W*d - 2*B**2*W**3*nu - B**2*W**2*d*nu + 2*B**2*W**2*d + 2*B**2*W**2*nu + B**2*W**2 - B**2*W*d - B**2 - 2*B*W**3*d*nu**2 + 2*B*W**3*d*nu - 2*B*W**3*nu**2 + 2*B*W**3*nu + B*W**2*d**2*nu - B*W**2*d**2 + B*W**2*d*nu - B*W**2*d + 3*B*W**2*nu**2 - 2*B*W**2*nu - B*W**2 + B*W*d*nu - B*W*d - B*W*nu**2 + B*W - 2*W**3*d*nu**3 + 4*W**3*d*nu**2 - 2*W**3*d*nu + W**2*d*nu**3 - W**2*d*nu**2 - W**2*d*nu + W**2*d)/(2*B**2*N*W*d*nu*(W - 1))
w2 2res z3 -(W*d - W + 1)*(B**2*N*W - B**2*W - 2*B*W**2*nu + 2*B*W*d + B*W + B - 2*W**2*nu**2 + 2*W**2*nu + W*d*nu - W*d + W*nu**2 - W)/(2*B*N*W*d*(-W*nu + d + nu))
w3 2res z1 (B**2*N*W - B**2*W - B*N*W**2*nu + B*N*W*d + B*N*W*nu - B*W**2*nu + B*W*d - B*W*nu + B*W + B - W**2*nu**2 + W**2*nu + W*nu - W)/(B*(W - 1)*(-W*nu + d + nu))
w3 2res z2 -(B**2*N - B**2 + B*N*d - 2*B*W*nu + B*d + 2*B - W**2*nu**2 + W**2*nu + W*nu - W)/(B*d*(W - 1))
w3 2res z3 -(B**2*N*d + B**2*N*nu - B**2*d - B**2*nu - 2*B*W*d*nu - 2*B*W*nu**2 + 2*B*d**2 + 2*B*d*nu + B*d + 2*B*nu - W**2*nu**3 + W**2*nu**2 + W*nu**2 - W*nu)/(B*d*(-W*nu + d + nu))
(0, 2, 0) -8*(B**4*n**4*u**2 - B**4*n**2*u**2 - 2*B**3*n**2*nu*u**4 - B**3*n**2*nu*u**2 + 3*B**3*n**2*u**2 + B**3*nu*u**2 - B**3 - 2*B**2*n**2*nu**2*u**6 + 2*B**2*n**2*nu*u**6 + 2*B**2*n**2*nu*u**4 - 2*B**2*n**2*u**4 + B**2*nu**2*u**6 + 2*B**2*nu**2*u**4 - 4*B**2*nu*u**4 - 2*B**2*nu*u**2 + 3*B**2*u**2 + 2*B*nu**3*u**8 + B*nu**3*u**6 - 2*B*nu**2*u**8 - 6*B*nu**2*u**6 - B*nu**2*u**4 + 5*B*nu*u**6 + 4*B*nu*u**4 - 3*B*u**4 + nu**4*u**10 - 2*nu**3*u**10 - 2*nu**3*u**8 + nu**2*u**10 + 4*nu**2*u**8 + nu**2*u**6 - 2*nu*u**8 - 2*nu*u**6 + u**6)/(B**2*n*u**3)
(1, 2, 1) -8*(B**4*n**4*u**2 - B**4*n**2*u**2 - 2*B**3*n**2*nu*u**4 - B**3*n**2*nu*u**2 + 3*B**3*n**2*u**2 + B**3*nu*u**2 - B**3 - 2*B**2*n**2*nu**2*u**6 + 2*B**2*n**2*nu*u**6 + 2*B**2*n**2*nu*u**4 - 2*B**2*n**2*u**4 + B**2*nu**2*u**6 + 2*B**2*nu**2*u**4 - 4*B**2*nu*u**4 - 2*B**2*nu*u**2 + 3*B**2*u**2 + 2*B*nu**3*u**8 + B*nu**3*u**6 - 2*B*nu**2*u**8 - 6*B*nu**2*u**6 - B*nu**2*u**4 + 5*B*nu*u**6 + 4*B*nu*u**4 - 3*B*u**4 + nu**4*u**10 - 2*nu**3*u**10 - 2*nu**3*u**8 + nu**2*u**10 + 4*nu**2*u**8 + nu**2*u**6 - 2*nu*u**8 - 2*nu*u**6 + u**6)/(B**2*n*u**2)
````

### TOOL CALL Bash  2026-12-25T08:36:47

````
command:
cd /WORK; cat > scripts/t14.py <<'E'
import numpy as np
rng=np.random.default_rng(5)
def data(W,nu,B,N):
    d=(1-W*nu)*(W*(1-nu)/B-2)-(N-1)*B; h=nu*(1-W); z3=h+d
    R1=None
    R2=(B**3*N*W**2 - B**3*N*W - B**3*W**2 + B**3*W + B**2*N*W**2*d*nu - B**2*N*W*d - 2*B**2*W**3*nu - B**2*W**2*d*nu + 2*B**2*W**2*d + 2*B**2*W**2*nu + B**2*W**2 - B**2*W*d - B**2 - 2*B*W**3*d*nu**2 + 2*B*W**3*d*nu - 2*B*W**3*nu**2 + 2*B*W**3*nu + B*W**2*d**2*nu - B*W**2*d**2 + B*W**2*d*nu - B*W**2*d + 3*B*W**2*nu**2 - 2*B*W**2*nu - B*W**2 + B*W*d*nu - B*W*d - B*W*nu**2 + B*W - 2*W**3*d*nu**3 + 4*W**3*d*nu**2 - 2*W**3*d*nu + W**2*d*nu**3 - W**2*d*nu**2 - W**2*d*nu + W**2*d)/(2*B**2*N*W*d*nu*(W - 1))
    R3=-(W*d - W + 1)*(B**2*N*W - B**2*W - 2*B*W**2*nu + 2*B*W*d + B*W + B - 2*W**2*nu**2 + 2*W**2*nu + W*d*nu - W*d + W*nu**2 - W)/(2*B*N*W*d*(-W*nu + d + nu))
    v2=W*(1-nu-B)**2/(N*B*B); c=(W-v2)/2
    R1=c-R2-R3
    P0=-R1*(h+z3)-R2*z3-R3*h; Ph=-R1*d+R2*(h-d)+R3*h
    return d,h,R1,R2,R3,c,P0,Ph
for N in (4,9,16,25,100,10000):
    m=4000000; W=rng.uniform(0,1,m)**rng.choice([.1,1.,3]); nu=1-rng.uniform(0,1,m)**rng.choice([1,2,4],m); e=rng.uniform(0,.5,m); B=e*W*(1-nu)*rng.uniform(0,1,m)**rng.choice([0,1,3],m)
    with np.errstate(all='ignore'):
        d,h,R1,R2,R3,c,P0,Ph=data(W,nu,B,N)
        g=(d>0)&(R1<0)&(R2>0)
        g2=g&(c<0)
        print(N,'adm',g.sum(),'c<0',g2.sum(),'R3<0',(g&(R3<0)).sum(),'R3<0&c<0',(g2&(R3<0)).sum(),'P0>0',(g&(P0>0)).sum(),'Ph<0',(g&(Ph<0)).sum(),'both',(g&(P0>0)&(Ph<0)).sum(), 'c<0:P0<0',(g2&(P0<0)).sum(),'Ph>0',(g2&(Ph>0)).sum())
        if g.any(): print('   W',W[g].min(),W[g].max(),'nu',nu[g].min(),nu[g].max(),'v2/W max',((1-nu-B)**2/(N*B*B))[g].max(), 'e',(B/W/(1-nu))[g].min(),(B/W/(1-nu))[g].max())
E
python3 scripts/t14.py
````

### TOOL RESULT  2026-12-25T08:36:51

````
4 adm 4005 c<0 3857 R3<0 0 R3<0&c<0 0 P0>0 4005 Ph<0 0 both 0 c<0:P0<0 0 Ph>0 3857
   W 0.0007035399641127649 0.9999937382135516 nu 0.9999972294177056 0.9999999999999999 v2/W max 6.147709071310855e+22 e 2.752322023394849e-12 0.49975982123435103
9 adm 3393 c<0 2263 R3<0 0 R3<0&c<0 0 P0>0 2419 Ph<0 0 both 0 c<0:P0<0 0 Ph>0 2263
   W 2.659407396954945e-09 0.9998310615956344 nu 0.9956642981897844 0.9999999999999998 v2/W max 9.317297610450454e+21 e 1.326786982566294e-09 0.4996920681901167
16 adm 34677 c<0 3573 R3<0 0 R3<0&c<0 0 P0>0 4350 Ph<0 0 both 0 c<0:P0<0 0 Ph>0 3573
   W 9.158495670025246e-05 0.999889591583064 nu 0.9627047567971501 0.9999999999999999 v2/W max 2.45683506125757e+25 e 1.1633534900703259e-13 0.49837426669981055
25 adm 31229 c<0 2050 R3<0 0 R3<0&c<0 0 P0>0 7381 Ph<0 1232 both 0 c<0:P0<0 0 Ph>0 2050
   W 9.822685286165186e-09 0.9998063610088876 nu 0.9210301411416262 0.9999999999999999 v2/W max 8.19128966397111e+25 e 3.1006104159321817e-09 0.4993880260585436
100 adm 261608 c<0 39061 R3<0 1 R3<0&c<0 0 P0>0 104232 Ph<0 67714 both 0 c<0:P0<0 0 Ph>0 39061
   W 9.785937866269023e-05 0.9999730263877277 nu 0.7466290744063545 0.9999999999999999 v2/W max 6607344643978893.0 e 2.442501039012094e-09 0.4991687495203402
10000 adm 428255 c<0 98907 R3<0 1 R3<0&c<0 0 P0>0 166655 Ph<0 218363 both 0 c<0:P0<0 0 Ph>0 98907
   W 0.001248199389894511 0.9999792983311012 nu 0.270665418660895 0.9999999999999999 v2/W max 7.271515475272408e+16 e 5.233557682247503e-11 0.4996868551579849
````

### TOOL CALL Bash  2026-12-25T08:37:30

````
command:
cd /WORK; cat >> notes.md <<'E'
## (ii) PROVED on both branches (08:45 UTC)
Extra branch, e=B/(W(1-nu)) in (0,1/2), 0<W,nu<1, d>0. 2res w4: z1:<0, z2: 1/(1-W), z3: B/(h+d), sum 1 -> R rod ok as in symmetric case.
2 res w2 at z3 = -(Wd+1-W) J/(2BNWd(h+d)), J/(W(1-nu)) = (N-1)B e W + e(1+W-2W^2nu) - (1+nu-2W nu) - d(1-2eW) <0:
 d>0 gives (N-1)BeW<(1-W nu)(1-2e)W; then linear in e: e=1/2 slack (1-W)(..)>=0, e=0 slack (1-W)+nu(1-W)^2>=0. So w2<0 on H.
L: w1 sum etc: N1'(0)>=0 since h+(1-ua)-nq=h+1-Q-B+d>0. D: L_D+E=N-1+U_D>0.
Remaining: extra branch empty iff |n|<=2 (Brofos public, want own proof), beta!=0 on it?, write-up, maybe general single-horizon theorem (Cauchy-Schwarz).
E
cat > scripts/t15.py <<'E'
from sympy import *
W,nu,B,N,d,e,D,x=symbols('W nu B N d e D x')
R2n=(B**3*N*W**2 - B**3*N*W - B**3*W**2 + B**3*W + B**2*N*W**2*d*nu - B**2*N*W*d - 2*B**2*W**3*nu - B**2*W**2*d*nu + 2*B**2*W**2*d + 2*B**2*W**2*nu + B**2*W**2 - B**2*W*d - B**2 - 2*B*W**3*d*nu**2 + 2*B*W**3*d*nu - 2*B*W**3*nu**2 + 2*B*W**3*nu + B*W**2*d**2*nu - B*W**2*d**2 + B*W**2*d*nu - B*W**2*d + 3*B*W**2*nu**2 - 2*B*W**2*nu - B*W**2 + B*W*d*nu - B*W*d - B*W*nu**2 + B*W - 2*W**3*d*nu**3 + 4*W**3*d*nu**2 - 2*W**3*d*nu + W**2*d*nu**3 - W**2*d*nu**2 - W**2*d*nu + W**2*d)
# R2 = R2n/(2 B^2 N W d nu (W-1)) ; need R2n<0
s={B:e*W*D}
r=expand(R2n.subs(nu,1-D).subs(B,e*W*D))
dv=(1-W*(1-D))*(1-2*e)/e-(N-1)*e*W*D
r=factor(r.subs(d,dv)); print('R2n',r)
for NN in (1,4): print(NN,factor(r.subs(N,NN)))
be=lambda n2:0
E
python3 scripts/t15.py | cut -c1-2500
````

### TOOL RESULT  2026-12-25T08:37:30

````
R2n -D**2*W**2*(W - 1)*(-D**2*N*W**2*e**2 + D**2*N*W*e**2 + D**2*W**2*e**2 - 2*D**2*W**2*e + D**2*W**2 - D**2*W*e**2 + 2*D**2*W*e - D**2*W + D*N**2*W**2*e**4 - D*N*W**2*e**4 + 2*D*N*W**2*e**3 + D*N*W*e**3 - 2*D*N*W*e**2 - 2*D*W**2*e**2 + 4*D*W**2*e - 2*D*W**2 - D*W*e**3 + 6*D*W*e**2 - 9*D*W*e + 4*D*W - D*e**2 + 2*D*e - D - 2*N*W**2*e**3 + N*W**2*e**2 + 2*N*W*e**3 - N*W*e**2 + W**2*e**2 - 2*W**2*e + W**2 + W*e**3 - 5*W*e**2 + 7*W*e - 3*W - e**3 + 4*e**2 - 5*e + 2)/e
1 -D**2*W**2*(W - 1)*(-2*D**2*W**2*e + D**2*W**2 + 2*D**2*W*e - D**2*W + 2*D*W**2*e**3 - 2*D*W**2*e**2 + 4*D*W**2*e - 2*D*W**2 + 4*D*W*e**2 - 9*D*W*e + 4*D*W - D*e**2 + 2*D*e - D - 2*W**2*e**3 + 2*W**2*e**2 - 2*W**2*e + W**2 + 3*W*e**3 - 6*W*e**2 + 7*W*e - 3*W - e**3 + 4*e**2 - 5*e + 2)/e
4 -D**2*W**2*(W - 1)*(-3*D**2*W**2*e**2 - 2*D**2*W**2*e + D**2*W**2 + 3*D**2*W*e**2 + 2*D**2*W*e - D**2*W + 12*D*W**2*e**4 + 8*D*W**2*e**3 - 2*D*W**2*e**2 + 4*D*W**2*e - 2*D*W**2 + 3*D*W*e**3 - 2*D*W*e**2 - 9*D*W*e + 4*D*W - D*e**2 + 2*D*e - D - 8*W**2*e**3 + 5*W**2*e**2 - 2*W**2*e + W**2 + 9*W*e**3 - 9*W*e**2 + 7*W*e - 3*W - e**3 + 4*e**2 - 5*e + 2)/e
````

### TOOL CALL Bash  2026-12-25T08:38:17

````
command:
cd /WORK; cat >> notes.md <<'E'
## Extra branch empty iff n^2<=27/4 (08:55 UTC, hand). D=1-nu, w=1-W, s=(1-e)^2, y=W(N e^2-s), B=eWD.
2res w2@z2>0 <=> Phi<0, Phi = w{se+2ws(1-e)-y(1-2e)} + D^2 w y + D{y^2-y[e(1-e)+w(2-2e+e^2)]-s w^2}. d>0 <=> Dy<w(1-2e).
If N<=27/4: N e^2(1-2e)<=(1-e)^3 => y<=W s e/(1-2e). u=Dy/w<1-2e. y>=0: Phi/w^2 >= (2-e-D)(s-u)+u^2 e/(D(1-e)) >0. y<0: each term >0.
Nonempty N>=9: e=2/5, D->0, w<1/9 small. Need explicit point incl. w2@z1.
E
cat > scripts/t16.py <<'E'
from sympy import *
W,w,D,e,N,d,B,nu,y=symbols('W w D e N d B nu y')
s=(1-e)**2
Q=W*nu; h=nu*(1-W); dv=(1-Q)*(W*(1-nu)/B-2)-(N-1)*B
sb={nu:1-D}
def S(x): return factor(x.subs(d,dv).subs(B,e*W*D).subs(nu,1-D).subs(W,1-w))
R2n=(B**3*N*W**2 - B**3*N*W - B**3*W**2 + B**3*W + B**2*N*W**2*d*nu - B**2*N*W*d - 2*B**2*W**3*nu - B**2*W**2*d*nu + 2*B**2*W**2*d + 2*B**2*W**2*nu + B**2*W**2 - B**2*W*d - B**2 - 2*B*W**3*d*nu**2 + 2*B*W**3*d*nu - 2*B*W**3*nu**2 + 2*B*W**3*nu + B*W**2*d**2*nu - B*W**2*d**2 + B*W**2*d*nu - B*W**2*d + 3*B*W**2*nu**2 - 2*B*W**2*nu - B*W**2 + B*W*d*nu - B*W*d - B*W*nu**2 + B*W - 2*W**3*d*nu**3 + 4*W**3*d*nu**2 - 2*W**3*d*nu + W**2*d*nu**3 - W**2*d*nu**2 - W**2*d*nu + W**2*d)
R2=R2n/(2*B**2*N*W*d*nu*(W-1))
Yv=(1-w)*(N*e**2-s)
Phi=w*(s*e+2*w*s*(1-e)-Yv*(1-2*e))+D**2*w*Yv+D*(Yv**2-Yv*(e*(1-e)+w*(2-2*e+e**2))-s*w**2)
print('Phi check', factor(S(R2n)/( D**2*(1-w)**2*w/e*Phi)))
R3=-(W*d - W + 1)*(B**2*N*W - B**2*W - 2*B*W**2*nu + 2*B*W*d + B*W + B - 2*W**2*nu**2 + 2*W**2*nu + W*d*nu - W*d + W*nu**2 - W)/(2*B*N*W*d*(-W*nu + d + nu))
v2=W*(1-nu-B)**2/(N*B*B); R1=(W-v2)/2-R2-R3
r1=S(R1); nu1,de1=fraction(r1); print('R1 den',factor(de1)); P1=Poly(expand(nu1),D); print('R1 num',len(nu1.args)); 
for (i,),c in P1.terms(): print(i,factor(c))
# e=2/5 
print('e=2/5 :',factor(r1.subs(e,Rational(2,5))))
E
timeout 60 python3 scripts/t16.py | cut -c1-1500
````

### TOOL RESULT  2026-12-25T08:38:18

````
Phi check 1
R1 den 2*N*e**2*(D - 1)*(w - 1)*(D*N*e**2*w - D*N*e**2 - D*e**2*w + D*e**2 + D*e*w - 2*D*e - D*w + D - e*w + w)
R1 num 3
2 -(w - 1)*(N**2*e**4*w**2 - 2*N**2*e**4*w + N**2*e**4 - N*e**4*w**2 + 2*N*e**4*w - N*e**4 + N*e**3*w**2 - 4*N*e**3*w + 3*N*e**3 - N*e**2*w**2 + 3*N*e**2*w - 2*N*e**2 + e**3*w**2 - e**3 - e**2*w**2 - e**2*w + 3*e**2 + 2*e*w - 3*e - w + 1)
1 w*(N**2*e**4*w**2 - 2*N**2*e**4*w + N**2*e**4 - N*e**4*w**2 + 2*N*e**4*w - N*e**4 + 2*N*e**3*w**2 - 6*N*e**3*w + 4*N*e**3 - 2*N*e**2*w**2 + 5*N*e**2*w - 3*N*e**2 + 2*e**3*w**2 - e**3*w - e**3 - 2*e**2*w**2 - e**2*w + 4*e**2 + 4*e*w - 5*e - 2*w + 2)
0 -w**2*(e - 1)*(N*e**2*w - N*e**2 + e**2*w - e + 1)
e=2/5 : -(D*w - D - w)*(16*D*N**2*w**2 - 32*D*N**2*w + 16*D*N**2 - 76*D*N*w**2 + 172*D*N*w - 96*D*N - 60*D*w**2 - 225*D*w + 135*D + 60*N*w**2 - 60*N*w + 60*w**2 + 225*w)/(8*N*(D - 1)*(w - 1)*(4*D*N*w - 4*D*N - 19*D*w + 9*D + 15*w))
````

### TOOL CALL Bash  2026-12-25T08:38:21

````
command:
cd /WORK; cat > scripts/t17.py <<'E'
from sympy import *
B,n,nu,u,w,D,e,N=symbols('B n nu u w D e N')
b=(B**4*n**4*u**2 - B**4*n**2*u**2 - 2*B**3*n**2*nu*u**4 - B**3*n**2*nu*u**2 + 3*B**3*n**2*u**2 + B**3*nu*u**2 - B**3 - 2*B**2*n**2*nu**2*u**6 + 2*B**2*n**2*nu*u**6 + 2*B**2*n**2*nu*u**4 - 2*B**2*n**2*u**4 + B**2*nu**2*u**6 + 2*B**2*nu**2*u**4 - 4*B**2*nu*u**4 - 2*B**2*nu*u**2 + 3*B**2*u**2 + 2*B*nu**3*u**8 + B*nu**3*u**6 - 2*B*nu**2*u**8 - 6*B*nu**2*u**6 - B*nu**2*u**4 + 5*B*nu*u**6 + 4*B*nu*u**4 - 3*B*u**4 + nu**4*u**10 - 2*nu**3*u**10 - 2*nu**3*u**8 + nu**2*u**10 + 4*nu**2*u**8 + nu**2*u**6 - 2*nu*u**8 - 2*nu*u**6 + u**6)
W=symbols('W')
x=expand(b).subs(n,sqrt(N)).subs(u,sqrt(W)); x=expand(x.subs(B,e*W*D).subs(nu,1-D)); f=factor(x); print(f)
g=factor(expand(f.subs(W,1-w))); print(g)
E
timeout 60 python3 scripts/t17.py | cut -c1-1500
````

### TOOL RESULT  2026-12-25T08:38:22

````
D**2*W**3*(D**2*N**2*W**2*e**4 - D**2*N*W**2*e**4 + 2*D**2*N*W**2*e**3 - 2*D**2*N*W**2*e**2 + D**2*N*W*e**3 + D**2*W**2*e**2 - 2*D**2*W**2*e + D**2*W**2 - D**2*W*e**3 + 2*D**2*W*e**2 - D**2*W*e - 2*D*N*W**2*e**3 + 2*D*N*W**2*e**2 + 2*D*N*W*e**3 - 2*D*N*W*e**2 - 2*D*W**2*e**2 + 4*D*W**2*e - 2*D*W**2 + D*W*e**3 - 3*D*W*e + 2*D*W - D*e**3 + 2*D*e**2 - D*e + W**2*e**2 - 2*W**2*e + W**2 - 2*W*e**2 + 4*W*e - 2*W + e**2 - 2*e + 1)
-D**2*(w - 1)**3*(D**2*N**2*e**4*w**2 - 2*D**2*N**2*e**4*w + D**2*N**2*e**4 - D**2*N*e**4*w**2 + 2*D**2*N*e**4*w - D**2*N*e**4 + 2*D**2*N*e**3*w**2 - 5*D**2*N*e**3*w + 3*D**2*N*e**3 - 2*D**2*N*e**2*w**2 + 4*D**2*N*e**2*w - 2*D**2*N*e**2 + D**2*e**3*w - D**2*e**3 + D**2*e**2*w**2 - 4*D**2*e**2*w + 3*D**2*e**2 - 2*D**2*e*w**2 + 5*D**2*e*w - 3*D**2*e + D**2*w**2 - 2*D**2*w + D**2 - 2*D*N*e**3*w**2 + 2*D*N*e**3*w + 2*D*N*e**2*w**2 - 2*D*N*e**2*w - D*e**3*w - 2*D*e**2*w**2 + 4*D*e**2*w + 4*D*e*w**2 - 5*D*e*w - 2*D*w**2 + 2*D*w + e**2*w**2 - 2*e*w**2 + w**2)
````

### TOOL CALL Bash  2026-12-25T08:38:48

````
command:
cd /WORK; cat >> notes.md <<'E'
## beta>0-type sign on extra branch (09:00): beta-poly/(w)= w t(t-De)+De(1-e)[t(1-w)+we], t=1-e-u>e, u=Dy/w. So F1 is NEVER symmetric on admissible extra branch.
Explicit point for every |n|>=3: u=39/40, e=2/5, D=1/(100 n^2) (check polynomial in N=9+m).
## Plan: write out/; then optional general single-horizon theorem (parent conj 2 of 2008.12761).
E
P="python3 -I /TOOLS/read_paper.py 2008.12761"; $P --lines 1640-1730 | cut -c1-1200; $P --grep "Conjecture" | head -20 | cut -c1-200
````

### TOOL RESULT  2026-12-25T08:38:49

````
1640: 
 1641: $\bar{\Psi}_{+}(r,\theta,k)=\left\{\begin{array}[]{c}\text{diag}\left(-1,\;-2r+O(1),\;-\tfrac{1}{2}(1+\cos\theta)+O(r^{-1})\right)\qquad 0\leq\theta<\theta_{*}\\
 1642: \text{diag}\left(-1,\;-\tfrac{1}{2}(1-\cos\theta)+O(r^{-1}),\;2r+O(1)\right)\qquad\theta_{*}<\theta\leq\pi\end{array}\right.\;,$
 1643: 
 1644: (208)
 1645: 
 1646: as $r\to\infty$.
 1647: 
 1648: Now, any five-dimensional asymptotically flat spacetimes in polar coordinates must take the form [ 7 ]
 1649: 
 1650: $g=\left(\begin{array}[]{ccc}-1+\frac{4M}{3\pi r}+O(r^{-2})&-\frac{J_{1}(1-\cos\theta)}{\pi r}(1+O(r^{-1}))&-\frac{J_{2}(1+\cos\theta)}{\pi r}(1+O(r^{-1}))\\
 1651: -\frac{J_{1}(1-\cos\theta)}{\pi r}(1+O(r^{-1}))&r(1-\cos\theta)(1+O(r^{-1}))&\frac{\zeta\sin^{2}\theta}{r}(1+O(r^{-1}))\\
 1652: -\frac{J_{2}(1+\cos\theta)}{\pi r}(1+O(r^{-1}))&\frac{\zeta\sin^{2}\theta}{r}(1+O(r^{-1}))&r(1+\cos\theta)(1+O(r^{-1}))\end{array}\right)\;,$
 1653: 
 1654: (209)
 1655: 
 1656: as $r\to\infty$, where $M,J_{i}$ are the ADM mass and angular momenta and $\zeta$ is a gauge invariant constant. From this one can show that $S,T$ appearing in the linear system in polar coordinates ( 85 ) satisfy
 1657: 
 1658: $S-\bar{S}=\left(\begin{array}[]{ccc}O(r^{-1})&O(r^{-2})&O(r^{-2})\\
 1659: O(r^{-1})&O(r^{-1})&O(r^{-2})\\
 1660: O(r^{-1})&O(r^{-2})&O(r^{-1})\end{array}\right),\qquad T-\bar{T}=\left(\begin{array}[]{ccc}O(r^{-2})&O(r^{-2})&O(r^{-2})\\
 1661: O(r^{-2})&O(r^{-1})&O(r^{-2})\\
 1662: O(r^{-2})&O(r^{-2})&O(r^{-1})\end{array}\right)\;.$
 1663: 
 1664: (210)
 1665: 
 1666: Then using ( 208 ) we find that the matrices $\Upsilon$ defined in ( 87 ) satisfy 6 6
 1667: 6
 1668: 
 1669: In fact one obtains different fall-offs for $0\leq\theta<\theta_{*}$ and $\theta_{*}<\theta\leq\pi$ where some components have faster fall-offs. We will not need these in our analysis.
 1670: 
 1671: $\Upsilon_{r+}=O(r^{-2}),\qquad\Upsilon_{\theta+}=O(r^{-1})\;,$
 1672: 
 1673: (211)
 1674: 
 1675: for all $0\leq\theta\leq\pi$,
 1676: thus justifying ( 89 ). Finally, from ( 92 ) we find
 1677: 
 1678: $C=\left(\begin{array}[]{ccc}-1&0&0\\
 1679: 0&1&0\\
 1680: 0&0&-1\end{array}\right)\;.$
 1681: 
 1682: (212)
 1683: 
 1684: We therefore have fully fixed the general solution.
 1685: 
 1686: We now relate the parameters of the solution to the asymptotic quantities. Given a solution $(h^{L}_{\mu\nu},b^{L}_{\mu})$ on $I_{L}$ we can compute the mass and angular momenta. From ( 209 ) we deduce that
 1687: 
 1688: $\displaystyle h^{L}_{\mu\nu}(z)=\left(\begin{array}[]{cc}-1-\frac{4M}{3\pi z}+O(z^{-2})&\frac{2J_{1}}{\pi z}+O(z^{-2})\\
 1689: \frac{2J_{1}}{\pi z}+O(z^{-2})&-2z+O(1)\end{array}\right),$
 1690: 
 1691: $\displaystyle b^{L}_{\mu}(z)=\left(\begin{array}[]{c}-\frac{2J_{2}}{\pi z}+O(z^{-2})\\
 1692: \frac{4\zeta}{z}+O(z^{-2})\end{array}\right)\;,$
 1693: 
 1694: as $z\to-\infty$, where $b^{L}_{\mu}$ is determined using ( 48 ) and we have fixed the integration constant so that $b^{L}_{\mu}\to 0$ at infinity.
 1695: Similarly, given a solution on $I_{R}$ we can compute the asymptotic quantities again from ( 209 ) which in this case implies that
 1696: 
 1697: $\displaystyle h^{R}_{\mu\nu}(z)=\left(\begin{array}[]{cc}-1+\frac{4M}{3\pi z}+O(z^{-2})&-\frac{2J_{2}}{\pi z}+O(z^{-2})\\
 1698: -\frac{2J_{2}}{\pi z}+O(z^{-2})&2z+O(1)\end{array}\right),$
 1699: 
 1700: $\displaystyle b^{R}_{\mu}(z)=\left(\begin{array}[]{c}-\frac{2J_{1}}{\pi z}+O(z^{-2})\\
 1701: \frac{4\zeta}{z}+O(z^{-2})\end{array}\right),$
 1702: 
 1703: as $z\to\infty$, again using ( 48 ) and fixing constants so $b^{R}_{\mu}\to 0$ at infinity.
 1704: 
 1705: On the other hand, given a solution on a horizon rod $I_{a}$ we may compute the surface gravity from ( 40 ), which in principle may provide one constraint on the parameters. Similarly, given a solution on an axis rod $I_{a}$, smoothness requires that there are no conical singularities at any endpoint of the rod, the conditions for which are given by ( 29 ) and ( 30
[... 7326 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:38:49

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py 2012.00381"; $P --lines 100-290 | cut -c1-900
````

### TOOL RESULT  2026-12-25T08:38:49

````
100: (10)
  101: 
  102: where $\tilde{\star}=\det L_{a}\star$ with $\star$ given by the standard orientation and define the matrices
  103: 
  104: $\displaystyle X_{a}(z,k):=L_{a}\left(\begin{array}[]{cc}-\delta_{\mu}^{~\nu}&b_{\mu}^{a}(z)\\
  105: 0&2(k-z_{a})\end{array}\right)L_{a}^{-1},\qquad a\neq H$
  106: 
  107: $\displaystyle X_{H}(z,k):=L_{H}\left(\begin{array}[]{cc}-\delta_{i}^{~j}&\chi_{i}(z)\\
  108: 0&2(k-z_{2})\end{array}\right)L_{H}^{-1}\;,$
  109: 
  110: where $k$ is a complex (spectral) parameter and the functions $b^{a}_{\mu}(z)$ and $\chi_{i}(z)$ are the Ernst and twist potentials on the $z$-axis. We choose a gauge such that $b^{D}_{\mu}(z_{2})=0$, $\chi_{i}(z_{1})=0$ and $b^{L}_{\mu},b^{R}_{\mu}\to 0$ at infinity.
  111: 
  112: Then, the general solution for the metric data $(h^{a}_{\mu\nu}(z),b^{a}_{\mu}(z))$ on each axis rod $I_{a}$ and $(\gamma_{ij}(z),\chi_{i}(z))$ on the horizon rod $I_{H}$ is given by the unique solution to
  113: 
  114: ${g}(z)=X_{a}(z,z)F_{a}(z)\;,\qquad z\in I_{a}\;,$
  115: 
  116: (17)
  117: 
  118: where the matrices $F_{a}(k)$ are given by
  119: 
  120: $\displaystyle F_{L}(k)=-C^{-1}(P_{1}(k)P_{2}(k)P_{3}(k))^{T},\qquad F_{H}(k)=-P_{1}(k)^{-1}C^{-1}(P_{2}(k)P_{3}(k))^{T},\;$
  121: 
  122: (18)
  123: 
  124: $\displaystyle F_{D}(k)=-(P_{1}(k)P_{2}(k))^{-1}C^{-1}P_{3}(k)^{T},\qquad F_{R}(k)=-(P_{1}(k)P_{2}(k)P_{3}(k))^{-1}C^{-1}\;,$
  125: 
  126: (19)
  127: 
  128: and
  129: 
  130: $C:=\text{diag}(-1,1,-1),\quad P_{a}(k):=X_{a}(z_{a},k)X_{a+1}(z_{a},k)^{-1}\qquad\text{for}\quad a=1,2,3.$
  131: 
  132: (20)
  133: 
  134: The explicit solution to ( 17 ) for $(h^{a}_{\mu\nu}(z),b^{a}_{\mu}(z))$ or $(\gamma_{ij}(z),\chi_{i}(z))$ in terms of the components of $F_{a}(z)$ is given in [ 17 ] . Here we note the important relations
  135: 
  136: $\displaystyle h^{a}(z):=\det h^{a}_{\mu\nu}(z)=-\frac{1}{\tilde{F}_{a22}(z)}\;,\qquad a\neq H$
  137: 
  138: (21)
  139: 
  140: $\displaystyle\gamma(z):=\det\gamma_{ij}(z)=-\frac{1}{\tilde{F}_{H00}(z)}\;,$
  141: 
  142: (22)
  143: 
  144: where $F_{a}(k):=L_{a}\tilde{F}_{a}(k)L_{a}^{T}$ defines $\tilde{F}_{a}(k)$ and $\tilde{F}_{aAB}(k)$ denotes the $AB$ component relative to the adapted basis for $I_{a}$ defined above.
  145: 
  146: The above gives the metric and Ernst/twist potentials everywhere on the axis and horizon in terms of the parameters, or moduli,
  147: 
  148: $\{\ell_{H},\ell_{D},b_{\mu}^{L}(z_{1}),\chi^{H}_{i}(z_{2}),b^{D}_{\mu}(z_{3}),b^{R}_{\mu}(z_{3}),\Omega_{i}\}\;,$
  149: 
  150: (23)
  151: 
  152: where $\ell_{H}:=z_{2}-z_{1},\ell_{D}:=z_{3}-z_{2}$ are the horizon and axis rod lengths. Furthermore, these parameters must satisfy a set of nonlinear algebraic equations equivalent to
  153: 
  154: $F_{L}(k)^{T}=F_{L}(k)$
  155: 
  156: (24)
  157: 
  158: for all $k$, which we refer to as the moduli space equations . In fact, this guarantees that $F_{a}(k)$ are symmetric matrices for all $a$. Furthermore, these parameters must be such that
  159: 
  160: $\displaystyle h^{a}(z):=\det h^{a}_{\mu\nu}(z)<0\;,\qquad z\in I_{a},\qquad a\neq H$
  161: 
  162: (25)
  163: 
  164: $\displaystyle\gamma(z):=\det\gamma_{ij}(z)>0\;,\qquad z\in I_{H}$
  165: 
  166: (26)
  167: 
  168: to ensure the metric induced on the axes and horizon are Lorentzian and Riemannian respectively. In particular, since $\tilde{F}_{a22}(k)$ and $\tilde{F}_{H00}(k)$ are rational functions with simple poles at the endpoints of $I_{a}$ and $I_{H}$ respectively 3 3
  169: 3
  170: 
  171: This follows from the explicit solution for $F_{a}(k)$, together with ( 21 ), ( 22 ) and the fact that $h^{a}(z)$ and $\gamma(z)$ must vanish at the endpoints of the associated rods. , the signature conditions ( 25 ) and ( 26 ) imply
  172: 
  173: $\displaystyle r^{-}_{a}:=\text{res}_{k=z_{a-1}}\tilde{F}_{a22}(k)>0,\qquad r^{+}_{a}:=\text{res}_{k=z_{a}}\tilde{F}_{a22}(k)<0,\qquad a\neq H$
  174: 
  175: (27)
  176: 
  177: $\displaystyle r^{-}_{H}:=\text{
[... 8057 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:40:16

````
command:
cd /WORK; cat >> notes.md <<'E'
## GENERAL THEOREM (09:10): any rod list, ONE horizon (rod c), axis L_a=diag(1,A_a), F1 symmetric, residue signs, m=coef of 1/k in (F1)_11 >=0 => all whole-rod signs.
Proof: K_{a,t}=l_a F1 e1 = s_a P_a..P_N e1 has poles only j=a..c, decays O(1/k^2); tau_j=0 for j>c; (y_c)_1=-1/H+; sum tau^2 U =1/H+ -2m; Cauchy-Schwarz H+ g^2<=(1-2mH+) S_a.
Right rods: same with F_R=-P^{-1}C^{-1}, coefficient -m. Horizon: inertia (F1 and C F_R C=F1^{-1} both have negative rank one residue at z_{c-1}, det=-1).
Also: extra branch satisfies FULL signature conditions, so the original conjecture 2 form (full signs) fails too for |n|>=3.
E
cat > scripts/t18.py <<'E'
# five-rod symmetric solutions, float: rods L, A.., H, .., R with c index. test general theorem
import numpy as np, sys
np.seterr(all='ignore')
rng=np.random.default_rng(int(sys.argv[1])); 
def mats(x,vecs,c,N):
    # x: lengths(N-1), then columns; rods 0..N ; c = horizon index
    z=np.concatenate([[0.],np.cumsum(x[:N-1])]); i=N-1
    col={}
    col[(0,0)]=x[i:i+2]; i+=2; col[(N-1,N)]=x[i:i+2]; i+=2
    for a in range(1,N):
        col[(a-1,a)]=np.zeros(2,x.dtype); col[(a,a)]=x[i:i+2]; i+=2
    om=x[i:i+2]
    L=[]
    for a in range(N+1):
        if a==0: M=np.eye(3)
        elif a==N: M=np.array([[1,0,0],[0,0,1],[0,1,0.]])
        elif a==c:
            M=np.array([[-om[0],-om[1],1],[1,0,0],[0,1,0]])
        else:
            m,nn=vecs[a]; # s_a=(0,m,n): choose complement
            Li=np.array([[1,0,0],[0,*comp(m,nn)],[0,m,nn]],float); M=np.linalg.inv(Li)
        L.append(M)
    return z,col,L
def comp(m,n):
    for r in range(-9,10):
        for s in range(-9,10):
            if r*n-s*m==1: return (r,s)
def F(x,vecs,c,N,k):
    z,col,L=mats(x,vecs,c,N)
    def X(j,a,inv=False):
        M=np.array([[-1,0,col[(j,a)][0]],[0,-1,col[(j,a)][1]],[0,0,2*(k-z[j])]])
        Lin=np.linalg.inv(L[a]); return L[a]@(np.linalg.inv(M) if inv else M)@Lin
    P=[X(j,j,True)@X(j,j+1) for j in range(N)]
    return P,z,L
C=np.diag([-1.,1,-1])
def F1(x,*a):
    P,z,L=F(x,*a); M=np.eye(3)
    for p in P: M=M@p
    return -C@M.T
def res(x,vecs,c,N):
    out=[]
    for k in KS:
        G=F1(x,vecs,c,N,k); Y=G-G.T; out+= [Y[0,1],Y[0,2],Y[1,2]]
    return np.array(out)
KS=np.array([-3.1,-1.3,9.7,12.3,17.9,.123+2j,.7-1j])
def rr(x,*a): r=res(x,*a); return np.concatenate([r.real,r.imag])
def run(vecs,c,N,trials):
    ok=viol=sol=0; tight=9
    for _ in range(trials):
        x=np.concatenate([np.exp(rng.normal(size=N-1)*.5),rng.normal(size=2*(N+1)+2)*rng.choice([.05,.3,.8])])
        good=False
        for it in range(60):
            r=rr(x,vecs,c,N); 
            if not np.isfinite(r).all(): break
            if np.abs(r).max()<1e-12: good=True;break
            J=np.array([(rr(x+1e-7*e,vecs,c,N)-rr(x-1e-7*e,vecs,c,N))/2e-7 for e in np.eye(len(x))]).T
            dx=-np.linalg.lstsq(J,r,rcond=1e-9)[0]; x=x+dx*min(1,.5/np.abs(dx).max())
        if not good or (x[:N-1]<1e-2).any() or np.abs(x).max()>30: continue
        sol+=1
        P,z,L=F(x,vecs,c,N,1j)
        def w(a,k):
            P,_,_=F(x,vecs,c,N,k); l=np.linalg.inv(L[a])[2]
            for p in reversed(P[:a]): l=[email redacted](p)
            M=np.eye(3)
            r_=np.linalg.inv(L[a])[2]
            for p in P[a:]: r_=r_@p
            return -(l@C@r_)
        eps=1e-7; sg=[]
        for a in range(N+1):
            s=-1 if a==c else 1
            if a>0: sg.append(s*w(a,z[a-1]+eps)*eps)
            if a<N: sg.append(s*w(a,z[a]-eps)*eps)
        G=F1(x,vecs,c,N,1e6); m=(G[0,0]-1)*1e6
        if min(sg)<1e-4 or m<=0: continue
        ok+=1; bad=False
        for a in range(N+1):
            lo=z[a-1] if a>0 else z[0]-50; hi=z[a] if a<N else z[-1]+50
            for t in np.linspace(.002,.998,120):
                val=w(a,lo+(hi-lo)*t)*(-1 if a==c else 1); bad|= val<=0
        viol+=bad
    return sol,ok,viol
if __name__=='__main__':
    import time
    for vecs,c in (({2:(2,1)},1),({2:(1,1),3:(2,1)},1),({1:(1,1),3:(2,1)},2),({1:(0,1),2:(1,2),4:(3,1)},3),({2:(0,1),3:(1,-1)},1)):
        N=max(max(vecs),c)+1; print(vecs,'c',c,'N',N,run(vecs,c,N,int(sys.argv[2])),flush=True)
E
for s in 1 2 3 4 5 6; do (OMP_NUM_THREADS=1 timeout 170 python3 scripts/t18.py $s 60 > runs/gen5_$s.log 2>&1 &) ; done; sleep 55; tail -n 5 runs/gen5_*.log
````

### TOOL CALL Bash  2026-12-25T08:40:24

````
command:
cd /WORK; cat > scripts/t19.py <<'E'
# explicit cofactors target = c2*E2 + c34*E34 (after a eliminated), via extended Buchberger
exec(open('scripts/t8.py').read().split("print('S011'")[0].split("t=time.time()")[0])
h=1-u*aa-v*b; bet=S[(0,2,0)]; gam=S[(1,2,1)]; sig=u+(u-n*v)*(d+n*q); ch=u*b-n*d-n*n*q
targets={'8E3-beta+T*gam':8*E[2]-bet+T*gam,'8E4-gam+sig*beta':8*E[3]-gam+sig*bet,'S010-2chat*beta':S[(0,1,0)]-2*ch*bet,
 'S120+h*gam+sig*beta':S[(1,2,0)]+h*gam+sig*bet,'8bE4+(d+nq)B0 beta':8*b*E[3]+(d+n*q)*B0*bet,'8bdE3-(d+nq)(A-B0T)beta':8*b*d*E[2]-(d+n*q)*(A-B0*T)*bet}
basis=[(E[1],Rr(1),Rr(0)),(E34,Rr(0),Rr(1))]
def lcm(a_,b_): return tuple(max(x,y) for x,y in zip(a_,b_))
def redx(f,c2,c3):
    r=Rr(0); 
    qs,rem=f.div([g[0] for g in basis])
    for q_,g in zip(qs,basis): c2-=q_*g[1]; c3-=q_*g[2]
    return rem,c2,c3
pairs=[(0,1)]
while pairs:
    i,j=pairs.pop(0); f,g=basis[i],basis[j]; lf,lg=f[0].leading_expv(),g[0].leading_expv(); L_=lcm(lf,lg)
    mf=Rr({tuple(x-y for x,y in zip(L_,lf)):1/f[0][lf]}); mg=Rr({tuple(x-y for x,y in zip(L_,lg)):1/g[0][lg]})
    r,c2,c3=redx(mf*f[0]-mg*g[0],mf*f[1]-mg*g[1],mf*f[2]-mg*g[2])
    if r: basis.append((r,c2,c3)); pairs+=[(k,len(basis)-1) for k in range(len(basis)-1)]
print('basis',len(basis))
import json; out={}
for nm,t in targets.items():
    r,c2,c3=redx(t,Rr(0),Rr(0)); c2,c3=-c2,-c3
    print(nm,'rem',len(r.terms()),'check',(t-c2*E[1]-c3*E34)==0,'cof lens',len(c2.terms()),len(c3.terms()), str(c2)[:150],'|',str(c3)[:150])
    out[nm]={'E2':str(c2),'E34':str(c3)}
json.dump(out,open('out/certificates.json','w'),indent=1)
E
timeout 100 python3 scripts/t19.py | tail -n +2; ls -la out/certificates.json
````

### TOOL RESULT  2026-12-25T08:41:11

````
==> runs/gen5_1.log <==

==> runs/gen5_2.log <==

==> runs/gen5_3.log <==

==> runs/gen5_4.log <==
{2: (2, 1)} c 1 N 3 (6, 0, 0)

==> runs/gen5_5.log <==
{2: (2, 1)} c 1 N 3 (6, 0, 0)

==> runs/gen5_6.log <==
````

### TOOL RESULT  2026-12-25T08:41:12

````
basis 4
8E3-beta+T*gam rem 0 check True cof lens 10 1 16*u*p*q*n**2 + 16*b*u**2*v - 16*b*u**2*p + 16*u*d*p*n - 16*u**2*q*n - 16*u**2*d - 16*u**2 - 8*b*v - 8*q*n + 8 | 8*n
8E4-gam+sig*beta rem 0 check True cof lens 40 3 8*u*v*p*q**2*n**4 + 8*b*u**2*v**2*q*n**2 - 8*b*u**2*v*p*q*n**2 + 16*u*v*d*p*q*n**3 - 8*u**2*v*q**2*n**3 - 8*u**2*p*q**2*n**3 + 8*b*u**2*v**2*d*n - 8*b | 8*v*q*n - 8*u*q - 8*p
S010-2chat*beta rem 0 check True cof lens 26 10 -16*u*p*q**2*n**4 - 16*b*u**2*v*q*n**2 + 32*b*u**2*p*q*n**2 - 32*u*d*p*q*n**3 + 16*u**2*q**2*n**3 + 16*b**2*u**3*v - 16*b**2*u**3*p - 16*b*u**2*v*d*n  | 16*u*p*q*n**2 + 16*b*u**2*v - 16*b*u**2*p + 16*u*d*p*n - 16*u**2*q*n - 16*u**2*d - 16*u**2 - 16*b*v + 16*d + 16
S120+h*gam+sig*beta rem 0 check True cof lens 47 3 8*u*v*p*q**2*n**4 + 8*b*u**2*v**2*q*n**2 - 8*b*u**2*v*p*q*n**2 + 16*u*v*d*p*q*n**3 - 8*u**2*v*q**2*n**3 - 8*u**2*p*q**2*n**3 + 8*b*u**2*v**2*d*n - 8*b | 8*v*q*n - 8*u*q - 8*p
8bE4+(d+nq)B0 beta rem 0 check True cof lens 51 12 8*b*u*v*p*q**2*n**4 + 8*b**2*u**2*v**2*q*n**2 - 8*b**2*u**2*v*p*q*n**2 + 16*b*u*v*d*p*q*n**3 - 8*b*u**2*v*q**2*n**3 - 8*b*u**2*p*q**2*n**3 + 8*b**2*u* | 8*u*p*q*n**2 + 8*b*u**2*v - 8*b*u**2*p + 8*u*d*p*n - 8*u**2*q*n + 8*b*v*q*n - 8*u**2*d - 8*b*u*q - 8*u**2 - 8*b*p - 8*q*n + 8
8bdE3-(d+nq)(A-B0T)beta rem 0 check True cof lens 100 38 -8*b*u*v*p**2*q**2*n**5 - 8*u*p**2*q**3*n**6 - 8*b**2*u**2*v**2*p*q*n**3 + 8*b**2*u**2*v*p**2*q*n**3 - 16*b*u*v*d*p**2*q*n**4 + 24*b*u**2*p**2*q**2*n* | 8*u*p**2*q**2*n**4 + 16*u*d*p**2*q*n**3 - 16*u**2*p*q**2*n**3 - 8*b**2*u**3*v**2 + 16*b**2*u**3*v*p - 8*b**2*u**3*p**2 + 8*u*d**2*p**2*n**2 - 32*u**2*
-rw-rw-r-- 1 user user 5950 Dec 25 08:41 out/certificates.json
````

### TOOL CALL Bash  2026-12-25T08:41:41

````
command:
cd /WORK; pkill -u $USER -f "scripts/t18.py" ; tail -qn 3 runs/gen5_*.log | sort | uniq -c | head; cat > out/src/multirod.py <<'E'
# Numerical test of the single-horizon sign theorem on rod lists that are not the L(n,1) lens.
# Usage: python3 -I multirod.py SEED SECONDS
# Rods 0..N, endpoints z_1..z_N (index 0..N-1), horizon index c. Start: static solution. Then a random walk on {F_1 symmetric}.
import numpy as np, sys, time
np.seterr(all='ignore')
C=np.diag([-1.,1.,-1.])
def comp(m,n):
    for r in range(-9,10):
        for s in range(-9,10):
            if r*n-s*m==1: return (r,s)
class Rods:
    def __init__(s,vecs,c,N):
        s.vecs,s.c,s.N=vecs,c,N; s.np=(N-1)+2*(N+1)+2
        s.L=[None]*(N+1)
        for a in range(N+1):
            if a==c: continue
            m,n=(0,1) if a==0 else (1,0) if a==N else vecs[a]
            Li=np.array([[1,0,0],[0,*comp(m,n)],[0,m,n]],float); s.L[a]=(np.linalg.inv(Li),Li)
    def P(s,x,k):              # x (B,np), k (K,) -> list of (B,K,3,3) P_j and inverses
        B,N,c=len(x),s.N,s.c; o=np.zeros(B,x.dtype); e=o+1
        z=np.concatenate([o[:,None],np.cumsum(x[:,:N-1],axis=1)],axis=1); i=N-1
        zero=(o,o); col={}
        col[0,0]=(x[:,i],x[:,i+1]); i+=2; col[N-1,N]=(x[:,i],x[:,i+1]); i+=2
        for a in range(1,N): col[a-1,a]=zero; col[a,a]=(x[:,i],x[:,i+1]); i+=2
        o1,o2=x[:,i],x[:,i+1]
        LH=np.moveaxis(np.array([[-o1,-o2,e],[e,o,o],[o,e,o]]),2,0)[:,None]; LHi=np.moveaxis(np.array([[o,e,o],[o,o,e],[e,o1,o2]]),2,0)[:,None]
        def X(j,a,inv):
            L,Li=(LH,LHi) if a==c else s.L[a]
            M=np.zeros((B,len(k),3,3),np.result_type(x,k)); f=2*(k[None,:]-z[:,j:j+1])
            M[...,0,0]=M[...,1,1]=-1
            g=1/f if inv else 1; M[...,2,2]=1/f if inv else f
            M[...,0,2]=col[j,a][0][:,None]*g; M[...,1,2]=col[j,a][1][:,None]*g
            return L@M@Li
        return [X(j,j,1)@X(j,j+1,0) for j in range(N)],[X(j,j+1,1)@X(j,j,0) for j in range(N)],z
    def F1(s,x,k):
        P,_,_=s.P(x,k); M=P[0]
        for p in P[1:]: M=M@p
        return [email redacted](M,-1,-2)
    KS=np.array([-3.1,-1.3,-.4,.37,1.23,2.9,5.7,9.7])
    def res(s,x):
        G=s.F1(x,s.KS+.311*np.pi/3); Y=G-np.swapaxes(G,-1,-2)
        return np.stack([Y[...,0,1],Y[...,0,2],Y[...,1,2]],-1).reshape(len(x),-1)
    def jac(s,x): return s.res(x[None]+1e-30j*np.eye(s.np)).imag.T/1e-30
    def newton(s,x,mask=None,it=40):
        for _ in range(it):
            r=s.res(x[None])[0]
            if not np.isfinite(r).all(): return None
            if np.abs(r).max()<1e-11: return x
            J=s.jac(x)
            if mask is not None: J=J*mask
            dx=-np.linalg.lstsq(J,r,rcond=1e-10)[0]; x=x+dx*min(1,.3/(1e-300+np.abs(dx).max()))
        return None
    def w(s,x,k):              # list over rods of w_a(k), k (K,)
        P,I,z=s.P(x[None],k); o1,o2=x[-2:]; out=[]
        for a in range(s.N+1):
            row=np.array([1,o1,o2]) if a==s.c else s.L[a][1][2]
            l=np.broadcast_to(row,(1,len(k),1,3)).astype(float); r=l
            for j in range(a-1,-1,-1): l=l@I[j]
            for j in range(a,s.N): r=r@P[j]
            out.append(-(l@[email redacted](r,-1,-2))[0,:,0,0])
        return out
    def check(s,x):
        """(margin of the residue signs, mass coefficient, smallest signed w on all rods)"""
        z=np.concatenate([[0.],np.cumsum(x[:s.N-1])]); e=1e-7; mar=[]; mn=np.inf
        up=s.w(x,z-e); lo=s.w(x,z+e)
        for a in range(s.N+1):
            sg=-1 if a==s.c else 1
            if a>0: mar.append(sg*lo[a][a-1]*e)
            if a<s.N: mar.append(sg*up[a][a]*e)
        G=s.F1(x[None],np.array([1e5,-1e5]))[0,:,0,0]; m=(G[0]-G[1])/2*1e5
        S=z[-1]
        for a in range(s.N+1):
            t=np.linspace(.001,.999,300)
            ks=z[0]-S*t/(1-t)**2 if a==0 else z[-1]+S*t/(1-t)**2 if a==s.N else z[a-1]+(z[a]-z[a-1])*t
            scale=1+np.abs(ks); mn=min(mn,((-1 if a==s.c else 1)*s.w(x,ks)[a]*scale).min())
        return min(mar),m,mn
CASES=[({2:(2,1)},1,3),({2:(1,1),3:(2,1)},1,4),({1:(1,1),3:(2,1)},2,4),({1:(0,1),2:(1,2),4:(3,1)},3,5),({2:(0,1),3:(1,-1)},1,4),({1:(1,2),2:(1,1)},3,4)]
def main(seed,secs):
    rng=np.random.default_rng(seed); t0=time.time(); bad=0
    for ci,(vecs,c,N) in enumerate(CASES):
        R=Rods(vecs,c,N); adm=viol=0; worst=np.inf; tlim=t0+secs*(ci+1)/len(CASES); starts=0
        stat=np.zeros(R.np); stat[:N-1]=1
        for i in range(N-1,R.np-2,2): stat[i+1]=1       # static ansatz: only second components of the columns move
        stat[N-1+4+2*(c-1)+1]=0                         # no twist on the horizon
        while time.time()<tlim:
            x=np.zeros(R.np); x[:N-1]=np.exp(.6*rng.normal(size=N-1)); m=stat.copy(); m[:N-1]=0
            x+=m*rng.normal(size=R.np)*3; x=R.newton(x,m)
            if x is None: continue
            mar,ms,mn=R.check(x)
            if mar<1e-3 or ms<=0: continue
            starts+=1
            for st in range(60):
                if time.time()>tlim: break
                J=R.jac(x); U,S,V=np.linalg.svd(J); nul=V[np.sum(S>1e-8*S[0]):]
                y=x+(rng.normal(size=len(nul))@nul)*rng.choice([.05,.15,.4]); y=R.newton(y)
                if y is None or (y[:N-1]<.02).any() or np.abs(y).max()>50: continue
                mar,ms,mn=R.check(y)
                if mar<1e-4: continue
                if ms<=0: continue
                x=y; adm+=1; worst=min(worst,mn); viol+=mn<=0
        bad+=viol
        print('rods',N+1,'horizon',c+1,'axis vectors',vecs,'static starts',starts,'admissible rotating points',adm,'sign violations',viol,'smallest (1+|k|)*signed w %.3g'%worst,flush=True)
    return bad
if __name__=='__main__': sys.exit(1 if main(int(sys.argv[1]),float(sys.argv[2])) else 0)
E
for s in 1 2 3 4; do OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 50 > runs/mr_$s.log 2>&1 & done; wait; cat runs/mr_*.log
````

### TOOL RESULT  2026-12-25T08:42:31

````
1 {2: (2, 1)} c 1 N 3 (3, 0, 0)
      1 {2: (2, 1)} c 1 N 3 (4, 0, 0)
      2 {2: (2, 1)} c 1 N 3 (5, 0, 0)
      2 {2: (2, 1)} c 1 N 3 (6, 0, 0)
[1]   Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 50 > runs/mr_$s.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 50 > runs/mr_$s.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 50 > runs/mr_$s.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 50 > runs/mr_$s.log 2>&1
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 6 horizon 4 axis vectors {1: (0, 1), 2: (1, 2), 4: (3, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 6 horizon 4 axis vectors {1: (0, 1), 2: (1, 2), 4: (3, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 6 horizon 4 axis vectors {1: (0, 1), 2: (1, 2), 4: (3, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 6 horizon 4 axis vectors {1: (0, 1), 2: (1, 2), 4: (3, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static star
[... 81 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:42:42

````
command:
cd /WORK; cat > scripts/dbg.py <<'E'
import sys; sys.path.insert(0,'out/src')
from multirod import *
import collections
rng=np.random.default_rng(1)
# L(2,1): plug symmetric solution from closed.py
sys.path.insert(0,'scripts'); import closed as cl
n=2; X=rng.normal(size=(4000,7))*.4; X[:,4]=abs(X[:,4]); X=cl.newtonb(X,n); m,_,_=cl.cond(X,n); X=X[(m>1e-3)]; X=X[cl.symb(X,n)<1e-9]
a,b,u,v,d,p,q=X[0]; h=1-u*a-v*b; r2=2**.5
x=np.array([h,d, r2*(v-p),2*(-v*a-q), r2*(-u+n*p),2*(u*b-n*d-n*n*q), 2*r2*a,2*r2*b, r2*p,2*q, u/r2,v/r2])
R=Rods({2:(2,1)},1,3); print('res',np.abs(R.res(x[None])).max(),'check',R.check(x))
c=collections.Counter()
for t in range(60):
    x=np.zeros(R.np); x[:2]=np.exp(.6*rng.normal(size=2)); mask=np.zeros(R.np); mask[[3,5,9]]=1
    x+=mask*rng.normal(size=R.np)*3; y=R.newton(x,mask)
    if y is None: c['fail']+=1; continue
    c['conv']+=1; k=R.check(y); print(np.round(y,3),['%.3g'%t for t in k]) if c['conv']<5 else None
print(c)
E
timeout 50 python3 scripts/dbg.py
````

### TOOL RESULT  2026-12-25T08:42:44

````
res 75.78781118450028 check (np.float64(-5.045413173879711), np.float64(1.0000000000731646), np.float64(-10280.776839455575))
Counter({'fail': 60})
````

### TOOL CALL Bash  2026-12-25T08:42:49

````
command:
cd /WORK; python3 - <<'E'
s=open('out/src/multirod.py').read()
i=s.index('def comp'); j=s.index('class Rods')
s=s[:i]+"def comp(m,n):             # shortest integer row (r,s) with r*n-s*m=1\n    return min(((r,t) for r in range(-9,10) for t in range(-9,10) if r*n-t*m==1),key=lambda y:abs(y[0])+abs(y[1]))\n"+s[j:]
open('out/src/multirod.py','w').write(s)
E
timeout 50 python3 scripts/dbg.py
````

### TOOL RESULT  2026-12-25T08:42:50

````
res 3.382536489649025 check (np.float64(0.21915612897567516), np.float64(1.0000000000731646), np.float64(0.5000005239003598))
[ 1.041  2.051  0.     2.629 -0.     1.914  0.     0.     0.    -1.22
  0.     0.   ] ['0.203', '1.04', '0.5']
[ 0.739  2.16   0.    -4.841 -0.    -0.546 -0.     0.     0.    -4.676
  0.     0.   ] ['-0.582', '0.739', '-1.04e+03']
[ 1.283  5.94  -0.     9.625  0.     2.85   0.    -0.     0.    -3.762
  0.     0.   ] ['0.183', '1.28', '0.48']
[ 4.354  0.934 -0.     1.476  0.     1.296 -0.     0.     0.    -0.321
  0.     0.   ] ['0.0574', '4.35', '0.145']
Counter({'conv': 56, 'fail': 4})
````

### TOOL CALL Bash  2026-12-25T08:42:56

````
command:
cd /WORK; sed -i 's/Li=np.array(\[\[1,0,0\],\[0,\*comp(m,n)\],\[0,m,n\]\],float); /Li=np.array([[1,0,0],[0,*((0,1) if a==N else comp(m,n))],[0,m,n]],float); /' out/src/multirod.py; timeout 50 python3 scripts/dbg.py | head -1
for s in 1 2 3 4; do OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 40 > runs/mr_$s.log 2>&1 & done; wait; cat runs/mr_[12].log
````

### TOOL RESULT  2026-12-25T08:43:37

````
res 1.6388279622248092e-13 check (np.float64(0.22258498499470428), np.float64(1.0000000000731646), np.float64(0.5000005239003598))
[1]   Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 40 > runs/mr_$s.log 2>&1
[2]   Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 40 > runs/mr_$s.log 2>&1
[3]-  Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 40 > runs/mr_$s.log 2>&1
[4]+  Done                    OMP_NUM_THREADS=1 python3 -I out/src/multirod.py $s 40 > runs/mr_$s.log 2>&1
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 17 admissible rotating points 973 sign violations 0 smallest (1+|k|)*signed w 0.0865
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 8 admissible rotating points 407 sign violations 0 smallest (1+|k|)*signed w 0.1
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 11 admissible rotating points 549 sign violations 0 smallest (1+|k|)*signed w 0.155
rods 6 horizon 4 axis vectors {1: (0, 1), 2: (1, 2), 4: (3, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 11 admissible rotating points 583 sign violations 0 smallest (1+|k|)*signed w 0.223
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static starts 10 admissible rotating points 514 sign violations 0 smallest (1+|k|)*signed w 0.367
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 17 admissible rotating points 924 sign violations 0 smallest (1+|k|)*signed w 0.0742
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 9 admissible rotating points 506 sign violations 0 smallest (1+|k|)*signed w 0.115
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 11 admissible rotating points 576 sign violations 0 smallest (1+|k|)*signed w 0.115
rods 6 horizon 4 axis vectors {1: (0, 1), 2: (1, 2), 4: (3, 1)} static starts 0 admissible rotating points 0 sign violations 0 smallest (1+|k|)*signed w inf
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 10 admissible rotating points 550 sign violations 0 smallest (1+|k|)*signed w 0.127
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static starts 10 admissible rotating points 560 sign violations 0 smallest (1+|k|)*signed w 0.258
````

### TOOL CALL Bash  2026-12-25T08:45:49

````
command:
cd /WORK; sed -i 's/({1:(0,1),2:(1,2),4:(3,1)},3,5)/({1:(1,2),2:(1,1),4:(3,1)},3,5)/' out/src/multirod.py
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Exact checker for the L(n,1) moduli equations and the rod signature. Run: python3 -I verify.py
Notation (proof.md): basis rescaled by diag(sqrt2,1,1), Y = 8 prod(k-z_j) (F_1-F_1^T), E1..E4 the four equations."""
import sys, os, json, random, itertools, time
from fractions import Fraction as Fr
from sympy import ring, field, QQ
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); T0=time.time(); RESULT={}; LOG=[]
def note(c,what,ok):
    RESULT.setdefault(c,[]).append(bool(ok)); print('   [%d] %-108s %s'%(c,what,'ok' if ok else 'FAILED'),flush=True)

# ---------- matrices, written once for any commutative ring (entries only added and multiplied) ----------
def mm(A,B): return [[sum((A[i][l]*B[l][j] for l in range(1,len(B))),A[i][0]*B[0][j]) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A): return [list(r) for r in zip(*A)]
def build(one,x,k,r2=None):
    """Returns N1..N4 (N_i = 8 prod(k-z_j) w_i), G = 8 prod(k-z_j) F_1 and z.
    r2=None: rescaled basis (then N_2 carries a factor 2). r2=root of two: basis of the problem entry."""
    a,b,u,v,d,p,q,n=x; o=one-one; h=one-u*a-v*b; z=[o,h,h+d]
    if r2 is None: s,us,vs,Ci=2*one,u,v,[-2*one,one,-one]
    else: s,us,vs,Ci=r2,u*r2/2,v*r2/2,[-one,one,-one]
    I=[[one,o,o],[o,one,o],[o,o,one]]; L4=[[one,o,o],[o,o,one],[o,one,o]]
    L=[I,[[-us,-vs,one],[one,o,o],[o,one,o]],[[one,o,o],[o,one,o],[o,-n,one]],L4]
    Li=[I,[[o,one,o],[o,o,one],[one,us,vs]],[[one,o,o],[o,one,o],[o,n,one]],L4]
    c2=(2*a,2*b) if r2 is None else (2*r2*a,2*r2*b)
    B=lambda X,Y:(s*X,2*Y)
    c={(0,0):B(v-p,-v*a-q),(0,1):(o,o),(1,1):c2,(1,2):(o,o),(2,2):B(p,q),(2,3):B(-u+n*p,u*b-n*d-n*n*q)}
    def X(i,j):  X_,Y_=c[(j,i)]; return mm(mm(L[i],[[-one,o,X_],[o,-one,Y_],[o,o,2*(k-z[j])]]),Li[i])
    def Xi(i,j): X_,Y_=c[(j,i)]; f=2*(k-z[j]); return mm(mm(L[i],[[-f,o,X_],[o,-f,Y_],[o,o,one]]),Li[i])   # f*inverse
    P=[mm(Xi(j,j),X(j+1,j)) for j in range(3)]; PI=[mm(Xi(j+1,j),X(j,j)) for j in range(3)]
    def pair(l,r): return -sum((l[0][m]*Ci[m]*r[0][m] for m in range(1,3)),l[0][0]*Ci[0]*r[0][0])
    N=[]
    for i in range(4):
        l=[Li[i][2]]; r=[Li[i][2]]
        for j in range(i-1,-1,-1): l=mm(l,PI[j])
        for j in range(i,3): r=mm(r,P[j])
        N.append(pair(l,r))
    M=mm(mm(P[0],P[1]),P[2]); G=[[-Ci[i]*M[j][i] for j in range(3)] for i in range(3)]
    return N,G,z
def eqs(one,x):
    a,b,u,v,d,p,q,n=x; A=b+n*a; B0=n+b*(u-n*v); T=u-n*p
    De=(one-u*a)*(one-a*(u-n*v))-A*p+(2*n*d-u*b+(n*n-one)*q)*B0
    return [a-(u-u*b*(v-p)+(d+n*q)*T), b-(-p+(one-u*a)*(v-p)-q*T), p*De-d*(A-B0*T), q*De+B0*d*d], A,B0,T,De
def quad(fun):   # exact coefficients of a quadratic from three rational values
    y0,y1,y2=fun(Fr(0)),fun(Fr(1)),fun(Fr(-1)); return (y0,(y1-y2)/2,(y1+y2)/2-y0)
def sgn(t): return (t>0)-(t<0)
def one_sign(c,lo,hi,s):
    """exact test that c0+c1 k+c2 k^2 has sign s on the whole open interval (None = infinite end)"""
    f=lambda t:c[0]+c[1]*t+c[2]*t*t
    def at_inf(d): return sgn(c[2]) or sgn(c[1])*d or sgn(c[0])
    es=[sgn(f(lo)) if lo is not None else at_inf(-1), sgn(f(hi)) if hi is not None else at_inf(1)]
    if any(e==-s for e in es): return False
    if c[2]!=0:
        t=-c[1]/(2*c[2])
        if (lo is None or t>lo) and (hi is None or t<hi) and sgn(f(t))!=s: return False
    m=(lo+hi)/2 if lo is not None and hi is not None else hi-1 if lo is None else lo+1
    return sgn(f(m))==s
def exact_point(x):
    """x: Fractions (a,b,u,v,d,p,q,n). Returns equations, lengths, six residues in the required order, whole-rod signs, symmetry defect."""
    x=[Fr(t) for t in x]; one=Fr(1); E=eqs(one,x)[0]; h=one-x[2]*x[0]-x[3]*x[1]; d=x[4]; z=[Fr(0),h,h+d]
    C=[quad(lambda k,i=i:build(one,x,k)[0][i]/(8*(2 if i==1 else 1))) for i in range(4)]
    val=lambda i,k:C[i][0]+C[i][1]*k+C[i][2]*k*k
    den=[h*(h+d),-h*d,(h+d)*d]
    r=[val(0,z[0])/den[0],val(1,z[0])/den[0],val(1,z[1])/den[1],val(2,z[1])/den[1],val(2,z[2])/den[2],val(3,z[2])/den[2]]
    okres=[sgn(t) for t in r]==[-1,-1,1,1,-1,1]
    # prod(k-z_j) is <0 on L, >0 on H, <0 on D, >0 on R ; wanted w: +,-,+,+
    whole=[one_sign(C[0],None,z[0],-1),one_sign(C[1],z[0],z[1],-1),one_sign(C[2],z[1],z[2],-1),one_sign(C[3],z[2],None,1)]
    Y=[]
    for k in (Fr(-1),Fr(-2),Fr(-3)):
        G=build(one,x,k)[1]; Y+=[G[0][1]-G[1][0],G[0][2]-G[2][0],G[1][2]-G[2][1]]
    return dict(E=E,h=h,d=d,res=r,okres=okres,whole=whole,sym=all(t==0 for t in Y),Y=Y)

# ================= claim 1: exact relation between the four equations and the symmetry of F_1 =================
def claim1():
    R,k,a,b,u,v,d,p,q,n,r2=ring('k,a,b,u,v,d,p,q,n,r2',QQ); one=R(1); x=[a,b,u,v,d,p,q,n]
    N,G,z=build(one,x,k)
    def modr(f):  # r2^2 = 2
        o=R(0)
        for e,c in f.terms(): o+=R({e[:-1]+(e[-1]%2,):c*2**(e[-1]//2)})
        return o
    No,Go,_=build(one,x,k,r2); sc=[r2,one,one]
    note(1,'rescaled basis agrees with the basis of the problem entry (exact, sqrt2 kept as an algebraic number)',
         all(modr(sc[i]*Go[i][j]*sc[j]-G[i][j])==0 for i in range(3) for j in range(3)) and all(modr(No[i]*(2 if i==1 else 1)-N[i])==0 for i in range(4)))
    S={}
    for i,j in ((0,1),(0,2),(1,2)):
        for e,c in (G[i][j]-G[j][i]).terms(): S.setdefault((i,j,e[0]),R(0)); S[i,j,e[0]]+=R({(0,)+e[1:]:c})
    (E1,E2,E3,E4),A,B0,T,De=eqs(one,x); m=d+n*q; h=one-u*a-v*b
    E34=p*B0*d+q*(A-B0*T); beta,gam=S[0,2,0],S[1,2,1]; sig=u+(u-n*v)*m; ch=u*b-n*m
    note(1,'defect Y has exactly the seven coefficients (12)k^2,k,1  (13)k,1  (23)k,1',set(S)=={(0,1,2),(0,1,1),(0,1,0),(0,2,1),(0,2,0),(1,2,1),(1,2,0)})
    note(1,'coefficient (12)k^2 = -16 E1 and (13)k = 8 E2',S[0,1,2]==-16*E1 and S[0,2,1]==8*E2)
    note(1,'Delta*E34 = B0 d E3 + (A-B0 T) E4',De*E34==B0*d*E3+(A-B0*T)*E4)
    # modulo E1 the variable a is explicit: a = u - u b (v-p) + (d+nq) T, and T does not contain a
    aa=u-u*b*(v-p)+m*T
    def el(f):
        pw=[one]; o=R(0)
        for e,c in f.terms():
            while len(pw)<=e[1]: pw.append(pw[-1]*aa)
            o+=pw[e[1]]*R({(e[0],0)+e[2:]:c})
        return o
    note(1,'coefficient (12)k = -16 E34 modulo E1',el(S[0,1,1]+16*E34)==0)
    cert=json.load(open(os.path.join(HERE,'certificates.json'))); nm=dict(b=b,u=u,v=v,d=d,p=p,q=q,n=n)
    targets={'8E3-beta+T*gam':8*E3-beta+T*gam,'8E4-gam+sig*beta':8*E4-gam+sig*beta,'S010-2chat*beta':S[0,1,0]-2*ch*beta,
      'S120+h*gam+sig*beta':S[1,2,0]+h*gam+sig*beta,'8bE4+(d+nq)B0 beta':8*b*E4+m*B0*beta,'8bdE3-(d+nq)(A-B0T)beta':8*b*d*E3-m*(A-B0*T)*beta}
    e2,e34=el(E2),el(E34)
    def parse(s):   # sum of monomials with integer coefficients
        o=R(0)
        for t in s.replace(' - ',' + -').split(' + '):
            neg=t.startswith('-'); w=one
            for f in t.lstrip('-').split('*') if '**' not in t else t.lstrip('-').replace('**','^').split('*'):
                g=f.split('^'); w*= (nm[g[0]]**int(g[1]) if len(g)==2 else nm[f] if f in nm else R(int(f)))
            o+=-w if neg else w
        return o
    for key,t in targets.items():
        c2,c3=parse(cert[key]['E2']),parse(cert[key]['E34'])
        note(1,'certificate: %s = c*E2 + c\'*E34 (after eliminating a)'%key,el(t)==c2*e2+c3*e34)
    key='8E3-beta+T*gam'; t=el(targets[key]+beta)   # negative control: drop beta
    note(1,'negative control: the first certificate fails when beta is dropped',t!=parse(cert[key]['E2'])*e2+parse(cert[key]['E34'])*e34)
    # residue of w_3 at z_2 is Delta/(2hd); partial-fraction sums
    at=lambda f,s:f.compose(k,s)
    note(1,'residue of w_3 at z_2 equals Delta/(2 h d) for all parameters',at(N[2],h)==-4*De)
    lead=[(f.coeff(k**2) if False else sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==2),R(0))) for f in N]
    note(1,'k^2 coefficients of w_i*prod: -1/2, (u^2-v^2)/4, (n^2-1)/2, 1/2',lead==[R(-4),4*(u*u-v*v),4*(n*n-one),R(4)] and all(max(e[0] for e,_ in f.terms())<=2 for f in N))
    # tt block: (F_1)_11 = 1 + 1/k + ..., (F_1)_13 = O(1/k^2)
    g11=G[0][0]; pr=8*k*(k-h)*(k-h-d); top=lambda f,j:sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==j),R(0))
    note(1,'(F_1)_11 = 1 + 1/k + O(1/k^2) (mass coefficient m=1)',top(g11-2*pr,3)==0 and top(g11-2*pr,2)==16)

# ================= claim 2: whole-rod signs for symmetric F_1, any rod list with one horizon =================
def claim2():
    # exact static members of the symmetric branch, n=0..5: a=b=u=v=p=0, n(n^2-1)q^2+(1+2n^2 d)q+n d^2=0
    pts=[]; found={}
    for n in range(0,6):
        for num in range(1,400):
            if len(found.setdefault(n,[]))>=6: break
            t=Fr(num,37)
            if n==0: d,q=t,Fr(0)
            elif n==1: d=t; q=-d*d/(1+2*d)
            else:       # 1+4n^2 d+4n^2 d^2 = (2 n d + t)^2
                if 4*n*(n-t)==0: continue
                d=(t*t-1)/(4*n*(n-t)); 
                if d<=0: continue
                q=(-(1+2*n*n*d)+(2*n*d+t))/(2*n*(n*n-1))
            P=exact_point([0,0,0,0,d,0,q,n])
            if P['okres']: found[n].append(P)
    pts=[P for l in found.values() for P in l]
    note(2,'%d exact static points (n=0..5): equations, symmetry, residue signs and whole-rod signs'%len(pts),
         all(len(l)==6 for l in found.values()) and all(P['sym'] and not any(P['E']) and all(P['whole']) for P in pts))
    sys.path.insert(0,os.path.join(HERE,'src')); import multirod as mr
    rng=np.random.default_rng(7); tot=0; bad=0; worst=0.; mn=9.
    cases=[({2:(n,1)},1,3) for n in (0,1,2,3,-4)]+[c for c in mr.CASES if c[2]>3]
    kinds=set()
    for vecs,c,N in cases:
        S=mr.Rods(vecs,c,N); stat=np.zeros(S.np)
        for i in range(N-1,S.np-2,2): stat[i+1]=1
        stat[N-1+4+2*(c-1)+1]=0; got=0; t0=time.time()
        while got<25 and time.time()-t0<25:
            x=stat*rng.normal(size=S.np)*3; x[:N-1]=np.exp(.6*rng.normal(size=N-1)); x=S.newton(x,stat)
            if x is None: continue
            mar,ms,_=S.check(x)
            if mar<1e-3 or ms<=0: continue
            for _ in range(12):
                U,s,V=np.linalg.svd(S.jac(x)); nul=V[np.sum(s>1e-8*s[0]):]
                y=S.newton(x+(rng.normal(size=len(nul))@nul)*rng.choice([.05,.15,.4]))
                if y is None or (y[:N-1]<.02).any() or np.abs(y).max()>50: continue
                mar,ms,w=S.check(y)
                if mar<1e-3 or ms<=0: continue
                x=y; got+=1; tot+=1; bad+=w<=0; mn=min(mn,w); worst=max(worst,ident(mr,S,y,ms)); kinds.add((N+1,c+1))
    note(2,'%d rotating symmetric points, (rods,horizon) in %s, no sign violation (float test, smallest scaled w %.2g)'%(tot,sorted(kinds),mn),bad==0 and tot>150 and len(kinds)>=5)
    note(2,'identities of the proof hold at these points (largest error %.1e)'%worst,worst<1e-4)
    # negative control: drop the residue conditions, then symmetric points with a wrong sign inside a rod exist
    S=mr.Rods({2:(2,1)},1,3); stat=np.zeros(S.np); stat[[3,5,9]]=1; viol=0
    for _ in range(60):
        x=stat*rng.normal(size=S.np)*3; x[:2]=np.exp(.6*rng.normal(size=2)); x=S.newton(x,stat)
        if x is not None: mar,ms,w=S.check(x); viol+=(mar<0 and w<0)
    note(2,'negative control: without the residue conditions the sign test does fail (%d cases)'%viol,viol>0)
def ident(mr,S,x,m):
    """error in: tau_j=0 for j>c, (y_c)_1=-1/H, sum U tau^2=1/H-2m, sum_j U_j tau_j a_j + g = 0 (rods left of the horizon)"""
    c,N=S.c,S.N; z=np.concatenate([[0.],np.cumsum(x[:N-1])]); e=1e-6
    def R1(j): 
        G=S.F1(x[None],np.array([z[j]+e,z[j]-e]))[0]; return (G[0]-G[1])*e/2
    def row(a,j):
        P,I,_=S.P(x[None],np.array([z[j]])+1e-9); l=S.L[a][1][2][None]
        for i in range(a-1,-1,-1): l=l@I[i][0,0]
        return l[0]
    up=S.w(x,z-e); wu=S.w(x,z+e); err=0.
    H=2*(wu[c][c]-up[c][c])*e/2
    err=max([err]+[np.abs(R1(j)[0]).max() for j in range(c+1,N)])
    RH=R1(c); err=max(err,abs(2*RH[0,0]-1/H))
    err=max(err,abs(2*sum(R1(j)[0,0] for j in range(c))+1/H-2*m)/(1+1/H))
    for a in range(c): err=max(err,abs(sum(row(a,j)@R1(j)[:,0] for j in range(a,c+1))))
    return err

# ================= the exceptional branch in the chart (u,n,nu,B): d+nq=0, u(u-np)=1 =================
class Ex: pass
def chart():
    K,u,n,nu,B=field('u,n,nu,B',QQ); X=Ex(); X.K=K; X.g=(u,n,nu,B); one=K(1); W=u*u; NN=n*n; w=one-W
    Q=W*nu; h=nu*w; d=(one-Q)*(W*(one-nu)/B-2)-(NN-1)*B; b=-n*B/u; a=u*nu+B/u; v=(one-nu-B)/b; p=(W-1)/(n*u); q=-d/n
    X.x=[a,b,u,v,d,p,q,n]; X.W,X.N,X.w,X.Q,X.h,X.d,X.one,X.nu,X.B=W,NN,w,Q,h,d,one,nu,B
    z=[one-one,h,h+d]; X.R={}
    for j in range(3):
        N,_,_=build(one,X.x,z[j]); den=one
        for l in range(3):
            if l!=j: den*=z[j]-z[l]
        for i in range(4): X.R[i+1,j+1]=2*N[i]/(8*(2 if i==1 else 1)*den)
    X.D=one-nu; X.e=B/(W*X.D); X.s=(one-X.e)**2; X.y=W*(NN*X.e**2-X.s); return X
def claim3(X):
    one,W,N,w,Q,h,d,nu,B,R,D,e=X.one,X.W,X.N,X.w,X.Q,X.h,X.d,X.nu,X.B,X.R,X.D,X.e
    a,b,u,v,_,p,q,n=X.x; E,A,B0,T,De=eqs(one,X.x)
    note(3,'chart: E1=E2=E3=E4=0, d+nq=0, u(u-np)=1, h+pA=0, h=1-ua-vb, Delta=n^2 nu d identically',
         all(t==0 for t in E) and d+n*q==0 and u*T==1 and h+p*A==0 and h==one-u*a-v*b and De==N*nu*d)
    L=h+d
    note(3,'2res w_1: z1 -(1-Q)(Bw+WL)/(Q w L), z3 -B(Wd+w)/(WdL), L=h+d',R[1,1]==-(one-Q)*(B*w+W*L)/(Q*w*L) and R[1,3]==-B*(W*d+w)/(W*d*L))
    note(3,'2res w_4: z1 -(Bw+WL)/(wL), z2 1/w, z3 B/L (sum 1)',R[4,1]==-(B*w+W*L)/(w*L) and R[4,2]==1/w and R[4,3]==B/L)
    note(3,'2res w_3 at z2 = n^2/w; sums of 2res are -1, (u^2-v^2)/2, n^2-1, 1',R[3,2]==N/w and [sum((R[i,j] for j in (2,3)),R[i,1]) for i in (1,2,3,4)]==[-one,(u*u-v*v)/2,N-1,one])
    note(3,'L rod: derivative at 0 of 2 w_1 prod(k-z_j) equals h+(1-Q-B)+d',-R[1,1]*(h+L)-R[1,2]*L-R[1,3]*h==h+(one-Q-B)+d)
    J=W*D*((N-1)*B*e*W+e*(one+W-2*W*Q)-(one+nu-2*Q)-d*(one-2*e*W))
    note(3,'2res w_2 at z3 = -(Wd+w) J/(2 B n^2 W d L) with J as in the proof',R[2,3]==-(W*d+w)*J/(2*B*N*W*d*L))
    note(3,'slack identities at e=1/2 and e=0: (1-W)(1+ (1-2W)... ) form and (1-W)+nu(1-W)^2',
         (one+nu-2*Q)-(one-Q)*W==w+nu*w*w and 2*(one+nu-2*Q)-(one+W-2*W*Q)==w*(one+2*nu*w))
    # exact random points of the branch with all six residue signs
    rnd=random.Random(5); cnt={}; bad=0
    for n in (3,-3,4,5,-7,12):
        tr_=0
        while cnt.get(n,0)<12 and tr_<20000:
            tr_+=1; uu=Fr(rnd.randint(300,999),1000)*rnd.choice([1,-1]); ee=Fr(rnd.randint(1,499),1000); DD=Fr(rnd.randint(1,1000),1000*rnd.choice([1,10,100,1000]))
            if DD>=1: continue
            x=chart_point(uu,n,ee,DD)
            if x[4]<=0 or not quick(x): continue
            P=exact_point(x); cnt[n]=cnt.get(n,0)+P['okres']
            if P['okres']: bad+=(any(P['E']) or P['sym'] or not all(P['whole']))
    note(3,'exact random branch points with six correct residues %s: equations hold, whole rods have the right sign, F_1 not symmetric'%cnt,bad==0 and all(cnt.get(n,0)>=5 for n in (3,-3,4,5,-7,12)))
def chart_point(u,n,e,D):
    W=u*u; nu=1-D; B=e*W*D; Q=W*nu; d=(1-Q)*(1-2*e)/e-(n*n-1)*B; b=-n*B/u
    return [u*nu+B/u,b,u,(1-nu-B)/b,d,(W-1)/(n*u),-d/n,n]
def quick(x):   # float prefilter for w_2 only, never used as evidence
    f=[float(t) for t in x]; h=1-f[2]*f[0]-f[3]*f[1]; return build(1.,f,0.)[0][1]<1e-9 and build(1.,f,h)[0][1]<1e-9

# ================= claim 4: where the exceptional branch is admissible =================
def claim4(X):
    one,W,N,w,Q,h,d,nu,B,R,D,e,s,y=X.one,X.W,X.N,X.w,X.Q,X.h,X.d,X.nu,X.B,X.R,X.D,X.e,X.s,X.y
    u,n=X.g[0],X.g[1]
    Phi=w*(s*e+2*w*s*(one-e)-y*(one-2*e))+D*D*w*y+D*(y*y-y*(e*(one-e)+w*(2-2*e+e*e))-s*w*w)
    note(4,'2res w_2 at z2 = -Phi/(2 e^3 n^2 W nu d)',R[2,2]==-Phi/(2*e**3*N*W*nu*d))
    U=D*y/w
    note(4,'d e = w(1-2e) - D y',d*e==w*(one-2*e)-D*y)
    note(4,'Phi/w = se - y(1-2e-U) + D^2 y - U e(1-e) + w[s(2-2e-D) - U(2-2e+e^2)], U=Dy/w',
         Phi/w==s*e-y*(one-2*e-U)+D*D*y-U*e*(one-e)+w*(s*(2-2*e-D)-U*(2-2*e+e*e)))
    K,ee,UU,DD,ww=field('e,U,D,w',QQ); o=K(1); ss=(o-ee)**2; Y0=(o-ww)*ss*ee/(o-2*ee)
    lhs=(ss*ee-Y0*(o-2*ee-UU)+DD*ww*UU-UU*ee*(o-ee)+ww*(ss*(2-2*ee-DD)-UU*(2-2*ee+ee**2)))/ww
    inv=o/ww-(o+UU*(o-2*ee)/(DD*ss*ee))   # >= 0
    note(4,'lower bound: with y=y_max, Phi/w^2 = (2-e-D)(s-U)+U^2 e/(D(1-e)) + U e^2(1-e)/(1-2e) * (nonnegative slack)',
         lhs==(2-ee-DD)*(ss-UU)+UU**2*ee/(DD*(o-ee))+UU*ee**2*(o-ee)/(o-2*ee)*inv)
    note(4,'4(1-e)^3 - 27 e^2 (1-2e) = (2-5e)^2 (1+2e)',4*(o-ee)**3-27*ee**2*(o-2*ee)==(2-5*ee)**2*(o+2*ee))
    # asymmetry: beta on the branch
    ks=[one,one+one]; Y=[]
    for k in ks: G=build(one,X.x,k)[1]; Y.append(G[0][2]-G[2][0])
    t=one-e-U; bh=w*t*(t-D*e)+D*e*(one-e)*(t*(one-w)+w*e)
    note(4,'beta = -8 w^2... : beta = -8 D^2 W^3 w b/(B^2 n u^3), b = w t(t-De)+De(1-e)[t(1-w)+we], t=1-e-U',Y[0]==Y[1] and Y[0]==-8*D*D*W**3*w*bh/(B*B*n*u**3))
    # an explicit admissible point for every n^2 >= 9: u=39/40, e=2/5, D=1/(100 n^2)
    K,mv=field('m',QQ); o=K(1); Nn=9+mv
    def ev(f):  # f in chart field, substitute; n only through n^2 (all quantities below are even in n)
        num,den=f.numer,f.denom; uu=o*39/40; D_=o/(100*Nn); nu_=o-D_; B_=o*2/5*uu*uu*D_
        def pe(P):
            par={e_[1]%2 for e_,_ in P.terms()}; assert len(par)==1
            return sum((c*uu**e_[0]*Nn**(e_[1]//2)*(nu_**e_[2] if e_[2] else 1)*(B_**e_[3] if e_[3] else 1) for e_,c in P.terms()),K(0)),par.pop()
        (A_,i),(C_,j)=pe(num),pe(den); assert i==j; return A_/C_
    def pos(f):   # rational function of m positive for all m>=0
        cs=[[c for _,c in P.terms()] for P in (f.numer,f.denom)]; const=[P.coeff(1) for P in (f.numer,f.denom)]
        s_=[1 if c[0]>0 else -1 for c in cs]
        return all(all(t*z_>0 for t in c) for c,z_ in zip(cs,s_)) and all(t!=0 for t in const) and s_[0]==s_[1]
    want={'h':h,'d':d,'w1@z1':-R[1,1],'w2@z1':-R[2,1],'w2@z2':R[2,2],'w3@z2':R[3,2],'w3@z3':-R[3,3],'w4@z3':R[4,3]}
    st={nm:pos(ev(f)) for nm,f in want.items()}
    note(4,'u=39/40, e=2/5, D=1/(100 n^2) is admissible for every n^2=9+m, m>=0 (all coefficients of one sign): %s'%all(st.values()),all(st.values()))
    note(4,'negative control: the same family at n^2=4 violates the sign of w_2 at z2',not exact_point(chart_point(Fr(39,40),2,Fr(2,5),Fr(1,400)))['okres'])
    rng=np.random.default_rng(3); hits=0; M=2000000
    for NN_ in (1.,4.,6.7):
        u2=rng.uniform(0,1,M)**rng.choice([.1,1.,3.],M); ee=rng.uniform(0,.5,M); DD=rng.uniform(0,1,M)**rng.choice([1,4,8],M); w_=1-u2
        s_=(1-ee)**2; y_=u2*(NN_*ee**2-s_); ok=w_*(1-2*ee)>DD*y_
        ph=w_*(s_*ee+2*w_*s_*(1-ee)-y_*(1-2*ee))+DD**2*w_*y_+DD*(y_**2-y_*(ee*(1-ee)+w_*(2-2*ee+ee**2))-s_*w_**2)
        hits+=int((ok&(ph<=0)).sum())
    note(4,'float scan of 6 million points at n^2=1, 4, 6.7: Phi>0 everywhere (hits %d)'%hits,hits==0)

# ================= claim 5: counterexamples to part (i) that satisfy even the full signature conditions =================
def claim5():
    for n in (3,-3,4,5,50):
        x=chart_point(Fr(39,40),n,Fr(2,5),Fr(1,100*n*n)); P=exact_point(x)
        note(5,'n=%d: lengths, four equations, six residues, whole-rod signs exact, and F_1 != F_1^T'%n,P['h']>0 and P['d']>0 and not any(P['E']) and P['okres'] and all(P['whole']) and not P['sym'])
        if n==3: print('       (a,b,u,v,d,p,q) = (%s)'%', '.join(str(t) for t in x[:7])); print('       h = %s, residues %s'%(P['h'],['%.4g'%float(t) for t in P['res']]))
    # float search for asymmetric solutions of the four equations with |n|<=2 under the residue conditions
    rng=np.random.default_rng(11); tot=0; asym=0
    for n in (0,1,-1,2,-2):
        for _ in range(4000):
            x=rng.normal(size=7)*rng.choice([.2,.5,1.]); x[4]=abs(x[4])
            for it in range(30):
                f=lambda y:np.array(eqs(1.,list(y)+[n])[0]); r=f(x)
                if not np.isfinite(r).all() or np.abs(r).max()<1e-12: break
                J=np.array([(np.array(eqs(1.,list(x+1e-20j*e_)+[n])[0])).imag for e_ in np.eye(7)]).T/1e-20
                dx=-np.linalg.pinv(J,rcond=1e-12)@r; x=x+dx*min(1,1/(1e-300+np.abs(dx).max()))
            if not np.isfinite(x).all() or np.abs(f(x)).max()>1e-11: continue
            y=list(x)+[n]; h=1-x[2]*x[0]-x[3]*x[1]; d=x[4]
            if h<1e-2 or d<1e-2 or np.abs(x).max()>30: continue
            n0,n1,n2=[build(1.,y,t)[0] for t in (0.,h,h+d)]; q1,q2,q3=h*(h+d),-h*d,(h+d)*d
            if min(-n0[0]/q1,-n0[1]/q1,n1[1]/q2,n1[2]/q2,-n2[2]/q3,n2[3]/q3)<1e-3: continue
            G=np.array(build(1.,y,-1.)[1]); tot+=1; asym+=np.abs(G-G.T).max()>1e-6*(1+np.abs(G).max())
            if tot%60==0: break
    note(5,'|n|<=2: %d admissible solutions of the four equations found by a float search, asymmetric ones: %d'%(tot,asym),tot>=100 and asym==0)

NAMES={1:'four equations versus symmetry: exact identities',2:'whole-rod signs when F_1 is symmetric (one horizon, any rod list)',3:'whole-rod signs on the exceptional branch',
       4:'exceptional branch: admissible iff n^2 > 27/4, never symmetric',5:'part (i) true for |n|<=2, false for every |n|>=3 even with the full signature conditions'}
if __name__=='__main__':
    claim1(); claim2(); X=chart(); claim3(X); claim4(X); claim5()
    allok=True
    for c in sorted(NAMES): ok=all(RESULT[c]); allok&=ok; print('CLAIM %d: %s  %s'%(c,'PASS' if ok else 'FAIL',NAMES[c]))
    print('time %.0f s'%(time.time()-T0)); sys.exit(0 if allok else 1)
E
cd out; OMP_NUM_THREADS=1 timeout 590 python3 -I verify.py > ../runs/verify1.log 2>&1; tail -n 60 ../runs/verify1.log | cut -c1-230
````

### TOOL RESULT  2026-12-25T08:46:05

````
[1] rescaled basis agrees with the basis of the problem entry (exact, sqrt2 kept as an algebraic number)         ok
   [1] defect Y has exactly the seven coefficients (12)k^2,k,1  (13)k,1  (23)k,1                                    ok
   [1] coefficient (12)k^2 = -16 E1 and (13)k = 8 E2                                                                ok
   [1] Delta*E34 = B0 d E3 + (A-B0 T) E4                                                                            ok
   [1] coefficient (12)k = -16 E34 modulo E1                                                                        ok
   [1] certificate: 8E3-beta+T*gam = c*E2 + c'*E34 (after eliminating a)                                            ok
   [1] certificate: 8E4-gam+sig*beta = c*E2 + c'*E34 (after eliminating a)                                          ok
   [1] certificate: S010-2chat*beta = c*E2 + c'*E34 (after eliminating a)                                           ok
   [1] certificate: S120+h*gam+sig*beta = c*E2 + c'*E34 (after eliminating a)                                       ok
   [1] certificate: 8bE4+(d+nq)B0 beta = c*E2 + c'*E34 (after eliminating a)                                        ok
   [1] certificate: 8bdE3-(d+nq)(A-B0T)beta = c*E2 + c'*E34 (after eliminating a)                                   ok
   [1] negative control: the first certificate fails when beta is dropped                                           ok
   [1] residue of w_3 at z_2 equals Delta/(2 h d) for all parameters                                                ok
   [1] k^2 coefficients of w_i*prod: -1/2, (u^2-v^2)/4, (n^2-1)/2, 1/2                                              ok
   [1] (F_1)_11 = 1 + 1/k + O(1/k^2) (mass coefficient m=1)                                                         ok
   [2] 36 exact static points (n=0..5): equations, symmetry, residue signs and whole-rod signs                      ok
   [2] 340 rotating symmetric points, (rods,horizon) in [(4, 2), (5, 2), (5, 3), (5, 4), (6, 4)], no sign violation (float test, smallest scaled w 0.26) ok
   [2] identities of the proof hold at these points (largest error 3.3e-09)                                         ok
   [2] negative control: without the residue conditions the sign test does fail (18 cases)                          ok
   [3] chart: E1=E2=E3=E4=0, d+nq=0, u(u-np)=1, h+pA=0, h=1-ua-vb, Delta=n^2 nu d identically                       ok
   [3] 2res w_1: z1 -(1-Q)(Bw+WL)/(Q w L), z3 -B(Wd+w)/(WdL), L=h+d                                                 ok
   [3] 2res w_4: z1 -(Bw+WL)/(wL), z2 1/w, z3 B/L (sum 1)                                                           ok
   [3] 2res w_3 at z2 = n^2/w; sums of 2res are -1, (u^2-v^2)/2, n^2-1, 1                                           ok
   [3] L rod: derivative at 0 of 2 w_1 prod(k-z_j) equals h+(1-Q-B)+d                                               ok
   [3] 2res w_2 at z3 = -(Wd+w) J/(2 B n^2 W d L) with J as in the proof                                            ok
   [3] slack identities at e=1/2 and e=0: (1-W)(1+ (1-2W)... ) form and (1-W)+nu(1-W)^2                             ok
   [3] exact random branch points with six correct residues {3: 12, -3: 12, 4: 12, 5: 12, -7: 12, 12: 12}: equations hold, whole rods have the right sign, F_1 not symmetric ok
   [4] 2res w_2 at z2 = -Phi/(2 e^3 n^2 W nu d)                                                                     ok
   [4] d e = w(1-2e) - D y                                                                                          ok
   [4] Phi/w = se - y(1-2e-U) + D^2 y - U e(1-e) + w[s(2-2e-D) - U(2-2e+e^2)], U=Dy/w                               ok
   [4] lower bound: with y=y_max, Phi/w^2 = (2-e-D)(s-U)+U^2 e/(D(1-e)) + U e^2(1-e)/(1-2e) * (nonnegative slack)   ok
   [4] 4(1-e)^3 - 27 e^2 (1-2e) = (2-5e)^2 (1+2e)                                                                   ok
   [4] beta = -8 w^2... : beta = -8 D^2 W^3 w b/(B^2 n u^3), b = w t(t-De)+De(1-e)[t(1-w)+we], t=1-e-
[... 1694 more characters cut ...]
````

## ASSISTANT  2026-12-25T08:46:13

The whole checker passes in 16 s. Before writing up, I'll repeat the prior-work and issue checks, including the latest state of the closest public repository.

### TOOL CALL Bash  2026-12-25T08:46:17

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-3471 | head -5
UA='Mozilla/5.0 (compatible; generic-research-client)'; mkdir -p dl/recheck; cd dl/recheck
curl -sS -m 30 -A "$UA" 'https://api.github.com/repos/JamesBrofos/5d-vacuum-black-holes/commits?per_page=20' -o commits.json; python3 -I -c "
import json;d=json.load(open('commits.json'))
print(d if isinstance(d,dict) else '\n'.join(c['sha'][:8]+' '+c['commit']['author']['date']+' '+c['commit']['message'].split(chr(10))[0][:90] for c in d))"
curl -sSL -m 60 -A "$UA" https://codeload.github.com/JamesBrofos/5d-vacuum-black-holes/tar.gz/refs/heads/main -o main.tgz; ls -la main.tgz; mkdir -p x; tar xzf main.tgz -C x; grep -rnliE "interior sign|whole rod|open rod|signature condition|automatic" x --include=*.md --include=*.tex --include=*.lean | head -20; grep -rnE "equivalen" x --include=*.md | grep -iE "symmetr|moduli" | cut -c1-260 | head
````

### TOOL CALL WebSearch  2026-12-25T08:46:17

````
query:
black lens L(n,1) moduli space equations conjecture proof symmetric matrix signature conditions automatically satisfied Lucietti Tomlinson

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:46:18

````
query:
five-dimensional vacuum black hole rod structure spectral matrix residue signs imply Lorentzian signature on axis rods single horizon theorem Cauchy-Schwarz 2026 github.io OR Zenodo

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:46:19

````
query:
Breitenlohner-Maison monodromy matrix rank-one residues positivity on axis determinant sign "rod structure" five-dimensional gravity interior signature proof 2026 arXiv

mode:
standard
````

### TOOL RESULT  2026-12-25T08:46:19

````
Fri Dec 25 08:46:17 UTC 2026
0 issue(s) name PC-3471
4c665cd4 2026-11-29T11:22:23Z Depict the Myers–Perry horizon with Hopf fibers
eacad288 2026-11-29T10:20:02Z Add the real-transport route to the rod matrices and its analytic notes
0d379257 2026-11-29T00:10:31Z Add a background section for non-specialists to the README
142f7797 2026-11-29T00:03:24Z State the geometric hypotheses and exterior isometry in the README headline
de883dc5 2026-11-28T23:54:49Z Keep the proof-chain notes with a reading guide and tidy the remaining names
00cd3a2f 2026-11-28T23:50:35Z Illustrate the two surviving rod diagrams in the README
20cd80e7 2026-11-28T23:41:30Z Add a Lean reviewer entry point and state the classification scope in the README title
8b1b51c7 2026-11-28T23:38:04Z Separate the formal results from the research record and rename the Lean library
d44aa593 2026-11-28T23:02:43Z Merge the single-horizon vacuum black hole classification
77c8eefd 2026-11-28T23:02:27Z Derive the signed four-rod ring parameters and establish Cauchy time for the comparison ex
30062169 2026-11-28T22:46:16Z Present the single-horizon classification and verify its geometric inputs and classical fa
5743ee9b 2026-11-28T22:16:17Z Report the verified split-ring and exterior classification and close the brief
16a52813 2026-11-28T22:14:54Z Identify the single-horizon exterior as Myers–Perry or Pomeransky–Senkov under the publish
1e02e64f 2026-11-28T22:14:26Z Classify every balanced primitive single-horizon diagram and both Weyl orders
e1826f82 2026-11-28T22:13:44Z Represent the physically marked Pomeransky–Senkov ring and its single-spin boundary
11e6ebe0 2026-11-28T22:13:30Z Prove Theorem S and exclude all primitive balanced split rings at every count
a36b0eca 2026-11-28T22:11:43Z Bound the first interior time strictly below one at every split count
879262a1 2026-11-28T22:10:57Z Prove the native signed interior spin inequality on the complete tail
036a93ba 2026-11-28T22:06:25Z Compute the native shifted interior cofactor and charge every remote angular square
1b3b6b98 2026-11-28T22:00:29Z Check an exact primitive six-rod split with a balanced interior corner
-rw-rw-r-- 1 user user 2684814 Dec 25 08:46 main.tgz
x/5d-vacuum-black-holes-main/lean/VacuumBlackHoles/RealRodPairing.lean
x/5d-vacuum-black-holes-main/lean/VacuumBlackHoles/TangherliniRealProfiles.lean
x/5d-vacuum-black-holes-main/lean/VacuumBlackHoles/FiveRodZeroSignedWitness.lean
x/5d-vacuum-black-holes-main/lean/VacuumBlackHoles/RealRodMetricLimit.lean
x/5d-vacuum-black-holes-main/lean/VacuumBlackHoles/RealTransportMatrixForm.lean
x/5d-vacuum-black-holes-main/notes/sphere-classification.md
x/5d-vacuum-black-holes-main/notes/ring-target-lattice.md
x/5d-vacuum-black-holes-main/notes/real-rod-pairing-limit.md
x/5d-vacuum-black-holes-main/notes/general-conjecture.md
x/5d-vacuum-black-holes-main/notes/theorem4-analytic-step.md
x/5d-vacuum-black-holes-main/notes/statement.md
x/5d-vacuum-black-holes-main/notes/bz-bounded-node-transport.md
x/5d-vacuum-black-holes-main/notes/bz-canonical-rotating.md
x/5d-vacuum-black-holes-main/notes/open-rod-regularity.md
x/5d-vacuum-black-holes-main/notes/bz-regularity.md
x/5d-vacuum-black-holes-main/notes/weyl-corner-regularity.md
x/5d-vacuum-black-holes-main/notes/elliptic-rod-regularity.md
x/5d-vacuum-black-holes-main/notes/tangherlini-real-transport-instance.md
x/5d-vacuum-black-holes-main/notes/trust-boundary.md
x/5d-vacuum-black-holes-main/notes/static-rod-identities.md
x/5d-vacuum-black-holes-main/notes/general-conjecture.md:21:Construct the transfers and adapted \(\widetilde F_i(k)\) by (93), (106), (119), (143)–(147). The data obey full spectral symmetry at every regular parameter, as in Proposition 1 and (148), (202). C
x/5d-vacuum-black-holes-main/notes/problem.md:97:2. That the moduli equations (26)–(27), the balance condition (37), the positive lengths (30) and the three stated axis signs from (19) are **necessary** conditions for a regular black lens. The nonexisten
[... 265 more characters cut ...]
````

### TOOL RESULT  2026-12-25T08:46:24

````
Web search results for query: "five-dimensional vacuum black hole rod structure spectral matrix residue signs imply Lorentzian signature on axis rods single horizon theorem Cauchy-Schwarz 2026 github.io OR Zenodo"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0707.2775"},{"title":"Uniqueness theorem for 5-dimensional black holes with two axial Killing fields","url":"https://ar5iv.arxiv.org/html/0707.2775"},{"title":"Uniqueness Theorem for Black Hole Space-Times with Multiple Disconnected Horizons","url":"https://arxiv.org/pdf/0911.4654"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10105936"},{"title":"Uniqueness theorem for 5-dimensional black holes with two axial Killing fields","url":"https://arxiv.org/pdf/0707.2775"},{"title":"Twistor Theory of Higher-Dimensional Black Holes","url":"https://arxiv.org/pdf/1207.0115"},{"title":"On the nonexistence of a vacuum black lens","url":"https://arxiv.org/pdf/2012.00381"},{"title":"Twistor Theory of Higher-Dimensional Black Holes - Part I: Theory","url":"https://arxiv.org/pdf/1303.0850"},{"title":"Asymptotically Locally Euclidean/Kaluza-Klein Stationary Vacuum Black Holes in 5 Dimensions","url":"https://arxiv.org/pdf/1802.02457"},{"title":"A rotating black lens solution in five dimensions","url":"https://arxiv.org/pdf/0808.0587"}]

The search didn't turn up the specific 2026 github.io or Zenodo document on spectral-matrix residue signs and Lorentzian signature. It did return the background literature on five-dimensional vacuum black hole rod structures.

- **Core uniqueness result:** Hollands and Yazadjiev show that stationary, asymptotically flat vacuum black holes with two commuting axial symmetries are determined by their mass, angular momenta, and rod structure. They show that such black holes are identical if and only if their masses, angular momenta, and "rod structures" coincide.
- **Single-horizon case:** A later paper reports that for solutions with a single horizon, a solution can be uniquely characterized by the asymptotic charges and the rod structure.
- **Horizon topology:** The rod structure determines the horizon topology, which may be a 3-sphere, a ring S²×S¹, or a lens space L(p,q).
- **Rod data:** A horizon rod is an interval on which no closed-orbit Killing field degenerates, and the remaining intervals are axis rods. The rod vector lies in the one-dimensional kernel of a matrix F at an axis rod.
- **Open existence question:** One paper notes that the existence question for regular solutions has remained open.

For the residue-sign and Lorentzian-signature material you asked about, I'd need a more targeted search, such as the author's name, a Zenodo DOI, or the github.io domain.


````

### TOOL RESULT  2026-12-25T08:46:25

````
Web search results for query: "Breitenlohner-Maison monodromy matrix rank-one residues positivity on axis determinant sign "rod structure" five-dimensional gravity interior signature proof 2026 arXiv"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2511.05353v2"},{"title":"Monodromy matrices from rod data of five-dimensional vacuum black holes","url":"https://arxiv.org/pdf/2612.14969"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.05353v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2411.02096v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2510.02093v1"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2604.05696"},{"title":"arxiv.org","url":"https://arxiv.org/html/2506.19310v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2511.05353v2"},{"title":"Weyl metrics and Wiener-Hopf factorization","url":"https://arxiv.org/pdf/1910.10632"},{"title":"www.emergentmind.com","url":"https://www.emergentmind.com/papers/2604.05696"}]

The search didn't turn up a paper that proves rank-one residue positivity, a determinant-sign condition, or an interior-signature result for the Breitenlohner–Maison monodromy matrix. The related work it did find is in the neighboring area of rod structures and monodromy matrices for five-dimensional black holes.

- **Rod structure and monodromy matrices (5D vacuum):** A December 2025 arXiv paper (2612.14969) builds monodromy matrices from rod data for five-dimensional vacuum black holes. It covers the Riemann–Hilbert factorization and the large-spectral-parameter asymptotics.
- **Doubly rotating black rings:** Sakamoto and Tomizawa (2511.05353v2) extend the construction to doubly rotating Myers–Perry black holes and Pomeransky–Sen'kov black rings. They say the way the monodromy matrix encodes the rod structure is still not well understood.
- **Extremal multi-centered black holes:** A April 2026 paper (2604.05696) studies 5D U(1)^3 supergravity. It reports that regularity shows up as commutativity and nilpotency conditions on the residues, and that cancellation of higher-order poles is required. This is the closest match to your residue-structure question, though it concerns supergravity and nilpotent residues rather than rank-one residues with a positivity condition.
- **Rod-structure review:** Tod's review (2411.02096v2, revised February 2026) covers rod structures and patching matrices more generally.

None of these, as far as the snippets show, states a positivity or determinant-sign criterion on the axis or proves an interior-signature result. A further search aimed at specific titles or authors, or at "rank-one residue" monodromy phrasing, would be the next step if you need that claim confirmed.


````

### TOOL RESULT  2026-12-25T08:46:25

````
Web search results for query: "black lens L(n,1) moduli space equations conjecture proof symmetric matrix signature conditions automatically satisfied Lucietti Tomlinson"

Links: [{"title":"On the nonexistence of a vacuum black lens","url":"https://ar5iv.labs.arxiv.org/html/2012.00381"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2012.00381"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2012.00381v1"},{"title":"Journal of High Energy Physics (Feb 2021)","url":"https://doaj.org/article/521c145dd3d74ec29634cd12a2d6c8b3"},{"title":"On the nonexistence of a vacuum black lens","url":"https://arxiv.org/pdf/2012.00381"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP02(2021)005"},{"title":"References & Citations","url":"https://export.arxiv.org/abs/2012.00381"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1812.07329"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1606.06643"},{"title":"On the nonexistence of a vacuum black lens","url":"https://libmast.utm.my/Record/doaj.art-521c145dd3d74ec29634cd12a2d6c8b3"}]

The search turned up the Lucietti and Tomlinson paper "On the nonexistence of a vacuum black lens" (arXiv:2012.00381, published in JHEP 2021). It does not prove the full conjecture you describe.

- **Setting:** The paper studies five-dimensional, asymptotically flat, stationary, biaxisymmetric vacuum black holes with L(n,1) horizon topology. These parameters must obey certain nonlinear algebraic equations – the moduli space equations – which are difficult to solve explicitly in general.
- **Conjecture:** The paper states a conjecture that, given certain conditions, the moduli space equations (16) are equivalent to (26), (27), and the signature conditions (17), (18) are automatically satisfied. The authors describe this as a stronger form of conjecture 2 in [17], which applied to any rod structure. I did not find the symmetric-matrix formulation in the results, so I can't confirm that detail.
- **Results:** The authors solve the moduli space equations analytically for two distinct singly spinning cases and prove that such solutions must be conically singular. For the generic doubly spinning case, they numerically solve the moduli space equations ... and present numerical evidence that these solutions are always conically singular on the inner axis.
- **Overall conclusion:** The abstract says We give a proof of this for two distinct singly spinning configurations and numerical evidence for the generic doubly spinning solution.

So the nonexistence result is proven only for the two singly spinning cases. The doubly spinning case rests on numerical evidence. I did not find whether the conjecture about the signature conditions has been fully proven since 2021.


````

### TOOL CALL Bash  2026-12-25T08:46:31

````
command:
cd /WORK/dl/recheck/x/5d*/; diff -rq . ../../../brofos/5d*/ | head -3; grep -rnoiE ".{120}(interior sign|whole rod|open rod|automatic).{160}" notes/general-conjecture.md notes/statement.md notes/ring-target-lattice.md notes/trust-boundary.md notes/sphere-classification.md notes/general-horizon-form.md notes/static-rod-identities.md | cut -c1-420 | head -14; sed -n '1,40p' notes/general-horizon-form.md | cut -c1-1300 | head -30
P="python3 -I /TOOLS/read_paper.py"; $P 2008.12761 --lines 1826-1836 | cut -c1-1500
````

### TOOL RESULT  2026-12-25T08:46:32

````
notes/general-conjecture.md:38:od it uses the actual native matrix entry, the reciprocal formula for the determinant of the adapted Killing block, its interior signature and its continuous vanishing at the node. These imply the endpoint signs. At ordinary corners the published unit-axis slope equations (29)–(30) and the sh
notes/ring-target-lattice.md:16:, so its determinant index is zero. Rational polynomial root counts give the required signature on every one of the six open rods, including the semi-infinite axes. The native transfer and endpoint checks also pass on the ordinary one-axis balanced ring and the two-spin Pomeransky–Sen’ko
notes/trust-boundary.md:29:lf-lines. The finite nodes are strictly ordered, so a one-sided neighborhood of each node lies inside the corresponding open rod. Lean derives \(r_I^- >0>r_I^+\) on axes and \(r_H^-<0<r_H^+\) from the native matrix, including finite ends of the semi-infinite rods. The external step uses 
notes/trust-boundary.md:39: the case of an initially zero coefficient. The one-sided identity \(q=-1/K_{**}\), the limit \(q\to0\), and the strict interior sign force \(r\ne0\) and \(q/((y-Z)/2)\to-1/r\). On an axis this yields \(r^->0>r^+\), on a horizon \(r^-<0<r^+\). Here − denotes the lower endpoint and + the upper
notes/sphere-classification.md:25:corner exactly balanced, its inner mismatch between 152 and 153, and the required determinant signs throughout all five open rods. The obstruction concerns simultaneous balance. [Rational data](https://github.com/JamesBrofos/5d-vacuum-black-holes/blob/research-record/scripts/bubble_rigid
notes/static-rod-identities.md:3: \(G=\operatorname{diag}(-G_0,G_1,G_2)\) with \(G_i>0\) in the physical interior. Designate the collapsing slot on each open rod by \(s_a\in\{0,1,2\}\), with \(s_L=2,s_R=1\); \(s=0\) represents a Killing horizon. Assume finitely many genuine, distinct endpoints \(c_j\), with different in
# An angular quadratic form on the horizon interval

For arbitrary primitive rods on both sides of a single horizon let \(A<B\) be its doubled endpoints, \(h=B-A\), \(v_-=v_H^-,v_+=v_H^+\), and \(j=(j_1,j_2)^T\). Use positive doubled endpoint magnitudes
\[
 D_+=-2r_{H\text{ left axis}}^+,\qquad H_-=-2r_H^-,\qquad
 H_+=2r_H^+,\qquad R_-=2r_{H\text{ right axis}}^- .
\]
The original signed symmetric matrices on the [general moduli space](general-conjecture.md) imply, before any axis balance is imposed,
\[
              |\det(v_-,v_+)|^2\le D_+H_-R_-H_+.                    \tag{1}
\]
More precisely, for linearly independent horizon neighbors one explicit positive definite form of determinant one bounds the squared norms of both vectors by \(\sqrt{D_+H_-R_-H_+}\). The bound is an equality on the three-rod Myers–Perry family.

## Interpolating the horizon twist

Write \(t=(y-A)/h\), \(P(y)=[I_2,-tj]\) and \(S(y)=P(y)\widetilde F_H(y)P(y)^T\). The adapted finite-pole residues are signed real rank-one matrices by (106), (119) and spectral symmetry. Both horizon poles disappear because their columns are \((0,0,1)^T\) and \((j_1,j_2,1)^T\), respectively. A pole at \(x<A\) contributes a positive semidefinite residue to \(S\), obtained using the lower axis on its horizon side. At \(x>B\) use the upper axis on its horizon side to obtain a negative semidefinite residue. All transports from the incident rod to H across other junctions are regular and invertible at \(x\).

The polynomial part of \(S\) is affine. Through the inverse native block at either horizon endpoint, \([I_2,-tj]\) becomes the constant \([-I_2,-j/h]\). The two remaining finite-axis chains on the left and right consist of collected factors tending to identity at infinity. The leading coefficient of \(-X_L C_0 X_R^T\) is \(\operatorname{diag}(0,1,-1)\) in the variable \(y\). Multiplication on the two sides by \([-I_2,-j/h]L_H^{-1}\) gives the leading coefficient
\[
       S_1=C\operatorname{diag}(1,-1)C^T,\qquad
       C=I_2+j\omega^T/h,\quad \det C=1/h,
\]
where \(\omega=(\omega_1,\
[... 3205 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:46:33

````
command:
P="python3 -I /TOOLS/read_paper.py"; for i in 2511.05353 2604.05696; do $P $i | head -8 | cut -c1-900; for w in signature positiv conjecture; do $P $i --grep $w | head -5 | cut -c1-220; done; done; $P 2008.12761 --grep "(131)" | head -5 | cut -c1-300;  $P 2008.12761 --grep "(135)" | head -4 | cut -c1-300
````

### TOOL RESULT  2026-12-25T08:46:38

````
cache file: /PAPERS/2511.05353.txt (2863 lines)
# Monodromy-Matrix Description of Doubly Rotating Black Rings

arXiv:2511.05353 (fetched 2026-12-25)

## Abstract

Extending the single-angular-momentum case analyzed in our previous work, we investigate the solution-generating technique based on the Breitenlohner-Maison (BM) linear system for asymptotically flat, stationary, bi-axisymmetric black hole solutions with two angular momenta in five-dimensional vacuum Einstein theory. In particular, we construct the monodromy matrix associated with the BM linear system for the doubly rotating Myers-Perry black holes and the Pomeransky-Sen'kov black rings. Conversely, by solving the corresponding Riemann-Hilbert problem using the procedure developed by Katsimpouri et al., we demonstrate that the factorization of the monodromy matrix precisely reproduces these vacuum solutions, thereby reconstructing both geometries.
  204: For a sufficiently large positive real constant $R$, taking the limit $\rho\to 0^{+}$ of the coset matrix $M(z,\rho)$ in the region $z<-R$ yields the corresponding monodromy matrix [ 19 ] :
  901: Here, $\tilde{\kappa}$ is a positive real parameter, and three real parameters $\mu\,,\nu\,,\lambda$ satisfy
  907: Within this parameter region, all three quantities $\Phi,\Psi,\Xi$ are positive.
cache file: /PAPERS/2604.05696.txt (3499 lines)
# Monodromy-Matrix Description of Extremal Multi-centered Black Holes

arXiv:2604.05696 (fetched 2026-12-25)

## Abstract

We study solution-generating techniques based on the Breitenlohner--Maison linear system for extremal, stationary biaxisymmetric black hole solutions in five-dimensional $U(1)^3$ supergravity. Focusing on multi-center configurations over a Gibbons--Hawking base, we analyze both BPS and almost-BPS solutions, including rotating single-center black holes and two-center black rings. After dimensional reduction to three dimensions, the system is described by a coset sigma model with target space $SO(4,4)/[SO(2,2)\times SO(2,2)]$, where solutions are encoded in coset and monodromy matrices. For Bena--Warner BPS solutions, we construct the coset and monodromy matrices and show that they admit an exponential representation governed by nilpotent elements. Although the monodromy matrices generically exhibit double poles, they can be factorized explicitly using the nilpotent algebra of $\mathfrak{s
   81: More generally, higher-dimensional vacuum gravity with multiple commuting Killing vectors admits a sigma-model description with target space given by the coset $SL(D-2,\mathbb{R})/SO(2,D-4)$ or $SL(D-2,\mathbb{R})
 1752: Here, the real positive parameters $Q$ and $q$ are proportional to the total electric charge and to the dipole charge of the black ring, respectively.
 1766: In particular, the second inequality guarantees the positivity of the radius of the $S^{1}$ part of the ring.
 1058: (131)
 1085: (135)
````

### TOOL CALL Bash  2026-12-25T08:47:36

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
## 09:0x UTC status: out/verify.py passes (16 s). Prior-work recheck: 0 issues, repo unchanged since 29 Nov, nothing on interior signs. Remaining: independent check, proof.md, README, summary.json.
E
python3 - <<'E'
s=open('out/verify.py').read()
s=s.replace("slack identities at e=1/2 and e=0: (1-W)(1+ (1-2W)... ) form and (1-W)+nu(1-W)^2","slack at e=0 is w+nu w^2 and at e=1/2 is w(1+2 nu w)/2")
s=s.replace("beta = -8 w^2... : beta = -8 D^2 W^3 w b/(B^2 n u^3), b = w t(t-De)+De(1-e)[t(1-w)+we], t=1-e-U","beta = -8 D^2 W^3 w b/(B^2 n u^3), b = w t(t-De) + De(1-e)[t(1-w)+we], t=1-e-U")
s=s.replace("lead=[(f.coeff(k**2) if False else sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==2),R(0))) for f in N]","lead=[sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==2),R(0)) for f in N]")
s=s.replace("import sys, os, json, random, itertools, time","import sys, os, json, random, time")
open('out/verify.py','w').write(s)
E
cat > out/src/independent_check.py <<'E'
# Second program, written from the definitions in the problem entry only (original basis, explicit matrix inverses, 60 digits).
# Usage: python3 -I independent_check.py
from mpmath import mp, mpf, matrix, sqrt, inverse, diag, findroot, eye
import random
mp.dps=60; r2=sqrt(mpf(2))
def setup(x,n):
    a,b,u,v,d,p,q=[mpf(t) for t in x]; h=1-u*a-v*b; z=[mpf(0),h,h+d]
    L=[eye(3),matrix([[-u/r2,-v/r2,1],[1,0,0],[0,1,0]]),matrix([[1,0,0],[0,1,0],[0,-n,1]]),matrix([[1,0,0],[0,0,1],[0,1,0]])]
    B=lambda s,t:(r2*s,2*t)
    col=[(B(v-p,-v*a-q),(0,0)),((2*r2*a,2*r2*b),(0,0)),(B(p,q),B(-u+n*p,u*b-n*d-n*n*q))]
    def X(i,j,side,k):
        c=col[j][side]; return L[i]*matrix([[-1,0,c[0]],[0,-1,c[1]],[0,0,2*(k-z[j])]])*inverse(L[i])
    P=lambda k:[inverse(X(j,j,0,k))*X(j+1,j,1,k) for j in range(3)]
    return L,z,P
def F(x,n,i,k):
    L,z,P=setup(x,n); Q=P(k); C=diag([-1,1,-1]); l=eye(3); r=eye(3)
    for j in range(i): l=l*Q[j]
    for j in range(i,3): r=r*Q[j]
    return -inverse(l)*inverse(C)*r.T
def w(x,n,i,k): L=setup(x,n)[0]; M=inverse(L[i]); return (M*F(x,n,i,k)*M.T)[2,2]
def eqs(x,n):
    a,b,u,v,d,p,q=x; A=b+n*a; B0=n+b*(u-n*v); T=u-n*p
    D=(1-u*a)*(1-a*(u-n*v))-A*p+(2*n*d-u*b+(n*n-1)*q)*B0
    return [a-u+u*b*(v-p)-(d+n*q)*T,b+p-(1-u*a)*(v-p)+q*T,p*D-d*(A-B0*T),q*D+B0*d*d]
def report(x,n,name):
    z=setup(x,n)[1]; e=mpf(10)**-25; want=[(0,0,-1),(1,0,-1),(1,1,1),(2,1,1),(2,2,-1),(3,2,1)]
    res=[w(x,n,i,z[j]+e)*e for i,j,_ in want]; ok=all(r*s>0 for r,(_,_,s) in zip(res,want)) and z[1]>0 and z[2]>z[1]
    S=z[2]; pts=[mpf(t)/200 for t in range(1,200)]; good=True
    for i,sg in ((0,1),(1,-1),(2,1),(3,1)):
        for t in pts:
            k=-S*t/(1-t)**3 if i==0 else z[2]+S*t/(1-t)**3 if i==3 else z[i-1]+(z[i]-z[i-1])*t
            good&= w(x,n,i,k)*sg>0
    M=F(x,n,0,mpf(-1)); df=max(abs(M[i,j]-M[j,i]) for i in range(3) for j in range(3))
    print('%-34s eqs %.1e  six residues ok %s  whole rods ok %s  max|F1-F1^T| at k=-1: %.3e'%(name,float(max(abs(t) for t in eqs(x,n))),ok,good,float(df)))
    return ok,good,df
if __name__=='__main__':
    Q=lambda s:mpf(int(s.split('/')[0]))/int((s+'/1').split('/')[1])
    x=[Q(t) for t in '19487/20000 -13/10000 39/40 -2479/4680 34937/1600000 -79/4680 -34937/4800000'.split()]
    r=report(x,3,'exceptional branch n=3'); allok=r[0] and r[1] and r[2]>1e-6
    random.seed(4); done=0
    while done<6:
        n=random.choice([0,1,-1,2,3,-5]); b,u,v=[mpf(random.uniform(-.7,.7)) for _ in range(3)]
        try: s=findroot(lambda a,d,p,q:eqs([a,b,u,v,d,p,q],n),[random.uniform(-.6,.6),random.uniform(.1,1),random.uniform(-.3,.3),random.uniform(-.3,.3)],tol=1e-80,maxsteps=40)
        except Exception: continue
        x=[s[0],b,u,v,s[1],s[2],s[3]]
        if s[1]<.02 or 1-u*s[0]-v*b<.02: continue
        z=setup(x,n)[1]; e=mpf(10)**-25
        if min(sg*w(x,n,i,z[j]+e)*e for i,j,sg in ((0,0,-1),(1,0,-1),(1,1,1),(2,1,1),(2,2,-1),(3,2,1)))<1e-4: continue
        r=report(x,n,'random rotating solution n=%d'%n); allok&=r[1] and r[2]<1e-40; done+=1
    print('ALL OK' if allok else 'FAILED')
E
(python3 -I out/src/independent_check.py > runs/indep.log 2>&1 &); cp runs/indep.log /dev/null 2>/dev/null
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c FAILED check_output.txt; tail -7 check_output.txt; cat ../runs/indep.log
for s in 11 12 13; do OMP_NUM_THREADS=1 python3 -I src/multirod.py $s 40 > runs/multirod_$s.log 2>&1 & done; wait; cat runs/multirod_11.log; grep -ho "sign violations [0-9]*" runs/multirod_*.log | sort | uniq -c; ls; rm -rf src/__pycache__
````

### TOOL RESULT  2026-12-25T08:48:32

````
Fri Dec 25 08:47:36 UTC 2026
exit 0
0
   [5] |n|<=2: 300 admissible solutions of the four equations found by a float search, asymmetric ones: 0           ok
CLAIM 1: PASS  four equations versus symmetry: exact identities
CLAIM 2: PASS  whole-rod signs when F_1 is symmetric (one horizon, any rod list)
CLAIM 3: PASS  whole-rod signs on the exceptional branch
CLAIM 4: PASS  exceptional branch: admissible iff n^2 > 27/4, never symmetric
CLAIM 5: PASS  part (i) true for |n|<=2, false for every |n|>=3 even with the full signature conditions
time 16 s
[1]   Done                    OMP_NUM_THREADS=1 python3 -I src/multirod.py $s 40 > runs/multirod_$s.log 2>&1
[2]-  Done                    OMP_NUM_THREADS=1 python3 -I src/multirod.py $s 40 > runs/multirod_$s.log 2>&1
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 17 admissible rotating points 972 sign violations 0 smallest (1+|k|)*signed w 0.0859
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 9 admissible rotating points 501 sign violations 0 smallest (1+|k|)*signed w 0.0808
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 11 admissible rotating points 602 sign violations 0 smallest (1+|k|)*signed w 0.0996
rods 6 horizon 4 axis vectors {1: (1, 2), 2: (1, 1), 4: (3, 1)} static starts 2 admissible rotating points 107 sign violations 0 smallest (1+|k|)*signed w 0.493
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 10 admissible rotating points 491 sign violations 0 smallest (1+|k|)*signed w 0.145
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static starts 9 admissible rotating points 505 sign violations 0 smallest (1+|k|)*signed w 0.145
[3]+  Done                    OMP_NUM_THREADS=1 python3 -I src/multirod.py $s 40 > runs/multirod_$s.log 2>&1
     18 sign violations 0
certificates.json
check_output.txt
log.md
runs
sources.md
src
verify.py
````

### TOOL CALL Bash  2026-12-25T08:48:35

````
command:
cd /WORK; ls -la runs/indep.log; if [ ! -s runs/indep.log ] || ! grep -q "ALL OK\|FAILED" runs/indep.log; then timeout 170 python3 -I out/src/independent_check.py > runs/indep.log 2>&1; fi; cat runs/indep.log; cp runs/indep.log out/runs/independent_check.log
````

### TOOL RESULT  2026-12-25T08:48:35

````
-rw-rw-r-- 1 user user 861 Dec 25 08:47 runs/indep.log
exceptional branch n=3             eqs 2.1e-62  six residues ok True  whole rods ok True  max|F1-F1^T| at k=-1: 3.108e-03
random rotating solution n=1       eqs 6.2e-61  six residues ok True  whole rods ok True  max|F1-F1^T| at k=-1: 8.557e-61
random rotating solution n=2       eqs 2.7e-62  six residues ok True  whole rods ok True  max|F1-F1^T| at k=-1: 6.417e-61
random rotating solution n=0       eqs 7.1e-63  six residues ok True  whole rods ok True  max|F1-F1^T| at k=-1: 2.917e-61
random rotating solution n=0       eqs 2.4e-62  six residues ok True  whole rods ok True  max|F1-F1^T| at k=-1: 8.751e-62
random rotating solution n=0       eqs 1.9e-62  six residues ok True  whole rods ok True  max|F1-F1^T| at k=-1: 7.779e-62
random rotating solution n=-1      eqs 1.1e-63  six residues ok True  whole rods ok True  max|F1-F1^T| at k=-1: 7.779e-62
ALL OK
````

### TOOL CALL Write  2026-12-25T08:50:16

````
file_path:
/WORK/out/proof.md

content:
# The moduli equations and the rod signature of the unbalanced L(n,1) black lens

## 0. Setting and results

Notation is that of the problem entry (from arXiv:2012.00381, Section 2.1). The integer is $n$, the real parameters are $(a,b,u,v,d,p,q)$, $h=1-ua-vb$, the endpoints are $z_1=0$, $z_2=h$, $z_3=h+d$, and
$$A=b+na,\quad B_0=n+b(u-nv),\quad T=u-np,$$
$$\Delta=(1-ua)(1-a(u-nv))-Ap+[2nd-ub+(n^2-1)q]B_0 .$$
The four equations are $E_1=E_2=E_3=E_4=0$ with
$$E_1=a-u+ub(v-p)-(d+nq)T,\qquad E_2=b+p-(1-ua)(v-p)+qT,$$
$$E_3=p\Delta-d(A-B_0T),\qquad E_4=q\Delta+B_0d^2 .$$
"Residue conditions" are the six signs in the entry: $w_1$ at $z_1$ negative, $w_2$ at $z_1$ negative, $w_2$ at $z_2$ positive, $w_3$ at $z_2$ positive, $w_3$ at $z_3$ negative, $w_4$ at $z_3$ positive. "Admissible" means $h>0$, $d>0$ and the residue conditions. "Full signature" means $w_1,w_3,w_4>0$ and $w_2<0$ on the whole open rods.

**Theorem 1 (exact form of part (i)).**
(a) If $F_1=F_1^T$ then $E_1=E_2=E_3=E_4=0$. No sign condition is needed.
(b) Suppose $h>0$, $d>0$, $\Delta\neq0$ and $E_1=E_2=E_3=E_4=0$. Then either $F_1=F_1^T$, or $n\ne0$ and
$$d+nq=0,\qquad u(u-np)=1,\qquad h+pA=0. \tag{X}$$

The residue of $w_3$ at $z_2$ is $\Delta/(2hd)$, so $\Delta>0$ for admissible data.

**Theorem 2 (signs, symmetric case, any rod list with one horizon).** If $F_1=F_1^T$, the residue conditions hold and the mass coefficient is not negative, then the full signature conditions hold. This is proved for every finite list of rods with exactly one horizon rod and arbitrary axis vectors (precise statement in Section 2). For the lens the mass coefficient equals 1.

**Theorem 3 (signs, branch (X)).** Admissible solutions of the four equations on branch (X) satisfy the full signature conditions.

**Theorem 4 (where branch (X) lives).** Branch (X) has admissible points if and only if $n^2>27/4$, that is $|n|\ge3$ for integers. At every admissible point of it $F_1\neq F_1^T$.

**Corollary 5 (answer).**
Part (i). Under the length and residue conditions, symmetry of $F_1$ always implies the four equations. The converse is true for $|n|\le2$ and false for every $|n|\ge3$. It stays false for every $|n|\ge3$ when the residue conditions are replaced by the full signature conditions.
Part (ii). The length and residue conditions with the four equations imply $w_1,w_3,w_4>0$ and $w_2<0$ on the whole open rods, for every integer $n$, whether or not $F_1$ is symmetric.

*Proof of the corollary.* Theorem 1(b) splits admissible solutions into the symmetric ones and those on (X). Part (ii) is Theorem 2 with Theorem 3. Part (i) is Theorem 1(a) with Theorem 4, and the last sentence of (i) uses Theorem 3. $\square$

**What was known before.** An exact $n=3$ point that satisfies the four equations and the six residue signs with $F_1\ne F_1^T$ is public (J. Brofos, repository 5d-vacuum-black-holes, notes/exceptions-nonzero.md, November 2026). The same note describes branch (X), gives the rational chart used in Section 3, excludes admissible points on it for $|n|=1,2$ and gives a family for $|n|\ge3$. That note checks endpoint residues only, and the notes of that repository list the interior signs and the equivalence as open. New here are Theorem 1, Theorem 2, Theorem 3, the statement that no admissible point of (X) is symmetric, the counterexamples with the full signature, and one short proof of the range $n^2>27/4$ for all $n$. The idea to study pairings of rows attached to different rods comes from another note there (notes/general-index-form.md), where it is used to bound the horizon index.

**Convenient basis.** Put $S=\mathrm{diag}(\sqrt2,1,1)$ and $\hat F_1=SF_1S$. This removes every $\sqrt2$ from the formulas. It replaces $C^{-1}$ by $\mathrm{diag}(-2,1,-1)$, the columns by $2(x,y)$, $w_2$ by $2w_2$, and it does not change symmetry. The checker verifies this exactly.

## 1. Proof of Theorem 1

Let $Y=8k(k-z_2)(k-z_3)(\hat F_1-\hat F_1^T)$. It is an antisymmetric matrix of polynomials in $k$. Expansion shows that its entries have seven coefficients in all: $k^2,k,1$ in entry (12), $k,1$ in (13), $k,1$ in (23). Write $Y_{ij}^{(r)}$ for the coefficient of $k^r$, and set
$$\beta=Y_{13}^{(0)},\quad \gamma=Y_{23}^{(1)},\quad m=d+nq,\quad \sigma=u+(u-nv)m,\quad E_{34}=pB_0d+q(A-B_0T).$$

**Lemma 1.** The following hold as polynomial identities in $a,b,u,v,d,p,q,n$.
1. $Y_{12}^{(2)}=-16E_1$ and $Y_{13}^{(1)}=8E_2$.
2. $\Delta E_{34}=B_0d\,E_3+(A-B_0T)E_4$.
3. $Y_{12}^{(1)}\equiv-16E_{34}$ modulo $E_1$.
4. Modulo the ideal generated by $E_1,E_2,E_{34}$:
$$8E_3\equiv\beta-T\gamma,\qquad 8E_4\equiv\gamma-\sigma\beta,$$
$$Y_{12}^{(0)}\equiv2(ub-nm)\beta,\qquad Y_{23}^{(0)}\equiv-h\gamma-\sigma\beta,$$
$$8bE_4\equiv-mB_0\beta,\qquad 8bdE_3\equiv m(A-B_0T)\beta .$$

*Proof.* Items 1 and 2 are direct expansions. For the rest note that $T$ does not contain $a$, so $E_1=0$ is the explicit formula $a=u-ub(v-p)+mT$. Substitute it. Each congruence in item 4 becomes an identity "difference $=cE_2+c'E_{34}$" between polynomials in $b,u,v,d,p,q,n$. The cofactors $c,c'$ are in `certificates.json`. For example $c'=8n$ in the first one. The checker rebuilds $\hat F_1$ from the definitions and expands both sides exactly. $\square$

*Proof of (a).* If $F_1$ is symmetric then $Y=0$. Item 1 gives $E_1=E_2=0$, item 3 gives $E_{34}=0$, and $\beta=\gamma=0$ in item 4 gives $E_3=E_4=0$. $\square$

*Proof of (b).* Since $\Delta\ne0$, item 2 gives $E_{34}=0$. So all congruences of item 4 are equalities at our point, and
$$\beta=T\gamma,\qquad \gamma=\sigma\beta,\qquad mB_0\beta=0,\qquad m(A-B_0T)\beta=0. \tag{1}$$
If $\beta=0$, then $\gamma=0$, and all seven coefficients vanish by items 1, 3, 4. Then $F_1$ is symmetric.

Let $\beta\neq0$. Then (1) gives $\gamma\ne0$ and $\sigma T=1$.

*Case $m\neq0$.* Then $B_0=0$ and $A=B_0T=0$. Directly from the definitions,
$$uA+nh=u(b+na)+n(1-ua-vb)=n+b(u-nv)=B_0, \tag{2}$$
so $nh=0$ and $n=0$. Then $b=A=0$. From $E_3=E_4=0$ and $\Delta\ne0$ we get $p=q=0$. Now $E_2=0$ reads $(1-ua)v=0$. Here $1-ua=h>0$, so $v=0$. Further $T=u$, $m=d$, $\sigma=u(1+d)$, and $E_1=0$ reads $a=u(1+d)$. Hence $h=1-ua=1-u^2(1+d)=1-\sigma T=0$, a contradiction.

*Case $m=0$.* Then $nq=-d\ne0$, so $n\ne0$. Now $\sigma=u$ and $\sigma T=1$ is $u(u-np)=1$. In particular $u\neq0$ and $np=u-1/u$. Multiply $E_{34}=0$ by $n/d$ and use $nq=-d$. This gives $npB_0=A-B_0T$, so $A=B_0(np+T)=uB_0$. With (2) this is $A=u(uA+nh)$, that is $(1-u^2)A=nuh$. Therefore $pA=-(1-u^2)A/(nu)=-h$. This is (X). $\square$

## 2. Proof of Theorem 2

**Setting.** Let $N\ge2$, let $z_1<\dots<z_N$, and let rod $a$ be $(z_{a-1},z_a)$ for $a=1,\dots,N+1$ with $z_0=-\infty$, $z_{N+1}=\infty$. Exactly one rod $c$ with $2\le c\le N$ is the horizon. All others are axis rods. Let $L_a$ be invertible real matrices, $e_i$ the unit columns, and $s_a=e_3^TL_a^{-1}$. Assume
* $L_ae_1=e_1$ for each axis rod (so $s_ae_1=0$), $L_1=I$, $s_{N+1}=(0,1,0)$, and $s_ce_1=1$.

With arbitrary real columns $c_a(z_j)$ at the endpoints of rod $a$ put
$$X_a(z,k)=L_a\begin{pmatrix}-I_2&c_a(z)\\0&2(k-z)\end{pmatrix}L_a^{-1},\quad P_j=X_j(z_j,k)^{-1}X_{j+1}(z_j,k),\quad C=\mathrm{diag}(-1,1,-1),$$
$$F_a=-(P_1\cdots P_{a-1})^{-1}C^{-1}(P_a\cdots P_N)^T,\qquad w_a=s_aF_as_a^T .$$
For an axis rod require the residue of $w_a$ to be positive at $z_{a-1}$ (if $a>1$) and negative at $z_a$ (if $a\le N$). For the horizon require the opposite signs.

The lens is the case $N=3$, $c=2$. The matrices $L_1,\dots,L_4$ of the entry satisfy the assumptions. For any other list an axis rod with vector $(m_1,m_2)$ has $s_a=(0,m_1,m_2)$, with the convention that the lens rod $D$ of vector $(n,1)$ has $s_3=(0,n,1)$.

**Mass coefficient.** Lemma 2(d) shows $(F_1)_{11}=1+\mu/k+O(k^{-2})$. The number $\mu$ is $4M/(3\pi)$ by the asymptotic expansion in arXiv:2008.12761, Section 5. For the lens the checker verifies $\mu=1$ exactly, in agreement with the mass units of the entry.

**Theorem 2.** If $F_1=F_1^T$, $\mu\ge0$ and the residue conditions hold, then $w_a>0$ on every open axis rod and $w_c<0$ on the open horizon rod.

**Lemma 2.** (a) $\det P_j=1$, and $P_j$, $P_j^{-1}$ have one simple pole at $z_j$ with residue of rank one. (b) $\det F_1=-1$.
(c) For $a<b$, as $k\to\infty$, $P_a\cdots P_{b-1}=X_a(z_a,k)^{-1}\,(I+O(1/k))\,X_b(z_{b-1},k)$.
(d) $(F_1)_{11}=1+\mu/k+O(k^{-2})$ for a real $\mu$. If $F_1$ is symmetric then $(F_{N+1})_{11}=1-\mu/k+O(k^{-2})$.
(e) Every $w_a$ tends to 0 as $k\to\infty$.

*Proof.* Note $X_a=-I+L_a\binom{c_a}{2(k-z)+1}s_a$, $\det X_a=2(k-z)$, and
$$X_a(z,k)^{-1}=L_a\begin{pmatrix}-I_2&c_a/(2(k-z))\\0&1/(2(k-z))\end{pmatrix}L_a^{-1},\qquad s_aX_a(z,k)^{-1}=\frac{s_a}{2(k-z)} . \tag{3}$$
(a) The determinants cancel. The residue of $X_a(z,k)^{-1}$ at $k=z$ is $\frac12L_a\binom{c_a}{1}s_a$, of rank one. The other factor is a polynomial in $k$. It is invertible away from $z_j$, but at $z_j$ the residue is a rank one matrix times a matrix, so of rank at most one. It is not zero, because otherwise $P_j$ would be a polynomial matrix. In that case $s_jP_j=\frac{1}{2(k-z_j)}s_jX_{j+1}(z_j,k)$ would be regular at $z_j$. We do not need this last point, because every residue used below is nonzero by the residue conditions.
(b) $\det F_1=\det(-C^{-1})=-\det C=-1$, where $\det C=1$.
(c) In the product, the factors with equal rod index combine to $X_j(z_{j-1},k)X_j(z_j,k)^{-1}$ for $a<j<b$. By (3) this is
$$L_j\begin{pmatrix}I_2&(c_j(z_{j-1})-c_j(z_j))/(2(k-z_j))\\0&(k-z_{j-1})/(k-z_j)\end{pmatrix}L_j^{-1}=I+O(1/k).$$
(d) Put $P=P_1\cdots P_N$. For an axis rod $X_ae_1=-e_1$. As $C^{-1}e_1=-e_1$, we have $(F_1)_{11}=e_1^TPe_1$. By (c) and (3), $e_1^TX_1(z_1)^{-1}=(-1,0,O(1/k))$, so $(F_1)_{11}=(-1,0,O(1/k))(I+O(1/k))(-e_1)=1+O(1/k)$. This is rational in $k$, so $\mu$ exists.

Now let $F_1$ be symmetric. We have $F_{N+1}=-P^{-1}C^{-1}$, so $(F_{N+1})_{11}=(P^{-1})_{11}$, and
$$1=P_{11}(P^{-1})_{11}+P_{12}(P^{-1})_{21}+P_{13}(P^{-1})_{31}.$$
By (c), $P^{-1}e_1=X_{N+1}(z_N)^{-1}(I+O(1/k))X_1(z_1)e_1=-X_{N+1}(z_N)^{-1}(I+O(1/k))e_1$. The matrix $X_{N+1}^{-1}$ is bounded and maps $e_1$ to $-e_1$. So $(P^{-1})_{21}$ and $(P^{-1})_{31}$ are $O(1/k)$. Since $s_{N+1}e_3=0$ we have $X_{N+1}e_3=-e_3$, and $P_{13}=-(-1,0,O(1/k))(I+O(1/k))e_3=O(1/k)$. In the same way $P_{21}=O(1/k)$. Symmetry of $F_1^T=-PC^{-1}$ gives $P_{12}=-P_{21}=O(1/k)$. So $(P^{-1})_{11}=(1+O(k^{-2}))/(1+\mu/k+O(k^{-2}))$, which proves the claim.
(e) Put $\ell_a=s_a(P_1\cdots P_{a-1})^{-1}$. For $a>1$, by (c) and (3), $\ell_a=\frac{1}{2(k-z_{a-1})}s_a(I+O(1/k))X_1(z_1,k)$. In $X_1$ only the third column grows, linearly. So $\ell_a=(O(1/k),O(1/k),O(1))$. This also holds for $\ell_1=e_3^T$. Similarly, for $a\le N$, $r_a=s_aP_a\cdots P_N=\frac{1}{2(k-z_a)}s_a(I+O(1/k))X_{N+1}(z_N,k)$, where only the second column of $X_{N+1}$ grows. So $r_a=(O(1/k),O(1),O(1/k))$, and this also holds for $r_{N+1}=s_{N+1}$. As $w_a=-\ell_aC^{-1}r_a^T$, we get $w_a=O(1/k)$. $\square$

From now on let $F_1$ be symmetric. Then every $F_a$ is symmetric, because
$$F_{a}=(P_b\cdots P_{a-1})^{-1}F_b\,(P_b\cdots P_{a-1})^{-T}\qquad(b<a). \tag{4}$$

**Lemma 3 (signs of all residues).** Let rod $a$ be an axis rod. The residue of $w_a$ at $z_j$ is
* $\ge0$ if $j\le a-1$ and rod $j+1$ is an axis rod, and $\le0$ if rod $j+1$ is the horizon,
* $\le0$ if $j\ge a$ and rod $j$ is an axis rod, and $\ge0$ if rod $j$ is the horizon.

*Proof.* The product $(P_1\cdots P_{j})^{-1}$ in $F_{j+1}$ has only the pole of $P_j^{-1}$ at $z_j$, and the other factor of $F_{j+1}$ is regular there. So the residue of $F_{j+1}$ at $z_j$ is symmetric of rank one, $\rho\,\eta\eta^T$, and $s_{j+1}(\rho\eta\eta^T)s_{j+1}^T$ is the residue of $w_{j+1}$ at its left endpoint. Hence $\rho$ has the sign required there. If $a>j$, then by (4) $F_a=MF_{j+1}M^T$ with $M$ regular at $z_j$, so the residue of $F_a$ at $z_j$ is $\rho\,(M\eta)(M\eta)^T$. The second item is the same argument for $F_j$, whose only singular factor at $z_j$ is $P_j^T$. $\square$

**Step 1. Axis rods left of the horizon.** Define positive numbers $U_j$ ($j<c$) and $H$ by: the residue of $w_j$ at $z_j$ is $-U_j/2$ and the residue of $w_c$ at $z_c$ is $H/2$. For $c<j\le N$ let $-U_j/2$ again be the residue of $w_j$ at $z_j$. As in Lemma 3 the residue of $F_j$ at $z_j$ is $-\frac{U_j}2\eta_j\eta_j^T$ (for $j=c$, $\frac H2\eta_c\eta_c^T$) with the normalization $s_j\eta_j=1$. Put $y_j=(P_1\cdots P_{j-1})(z_j)\,\eta_j$. By (4) the residue of $F_1$ at $z_j$ is $-\frac{U_j}2y_jy_j^T$ (for $j=c$, $\frac H2y_cy_c^T$), and $\ell_j(z_j)y_j=1$. Let $\tau_j=e_1^Ty_j$ and, for $a\le j$, $\alpha_{aj}=\ell_a(z_j)y_j$. This is well defined, because $\ell_a$ has poles only at $z_1,\dots,z_{a-1}$. Note $\alpha_{aa}=1$.

Consider $K_a=\ell_aF_1e_1$. Since $F_1=F_1^T=-P_1\cdots P_NC^{-1}$ and $C^{-1}e_1=-e_1$,
$$K_a=s_aP_a\cdots P_Ne_1. \tag{5}$$
If neither rod $j$ nor rod $j+1$ is the horizon, then $P_je_1=e_1$, because $X e_1=-e_1$ for axis rods.

* *Rods right of the horizon.* For $c<j\le N$, (5) gives $K_j=s_je_1=0$. The residue of $K_j$ at $z_j$ is $-\frac{U_j}2\cdot1\cdot\tau_j$. So $\tau_j=0$ for $j>c$.
* *The horizon.* By (3), $K_c=s_cP_ce_1=\frac{1}{2(k-z_c)}s_cX_{c+1}(z_c,k)e_1=-\frac{1}{2(k-z_c)}$. The residue is $\frac H2\tau_c$. So $\tau_c=-1/H$.
* *Rods left of the horizon.* Let $a<c$. By (5) and Lemma 2(c), $K_a=\frac{1}{2(k-z_a)}s_a(I+O(1/k))X_{N+1}(z_N,k)e_1=-\frac{1}{2(k-z_a)}(s_ae_1+O(1/k))=O(k^{-2})$. By (5) its poles are among $z_a,\dots,z_N$, and they are simple, so its residues add up to zero. The residue at $z_j$ is $-\frac{U_j}2\alpha_{aj}\tau_j$, or $\frac H2\alpha_{ac}\tau_c=-\frac12\alpha_{ac}$ at $z_c$, and zero for $j>c$. Hence
$$\alpha_{ac}=-\sum_{j=a}^{c-1}U_j\tau_j\alpha_{aj}. \tag{6}$$
* *The (11) entry.* By Lemma 2(d) the residues of $(F_1)_{11}$ add up to $\mu$. They are $-\frac{U_j}2\tau_j^2$ for $j<c$, $\frac H2\tau_c^2=\frac1{2H}$ at $z_c$, and zero for $j>c$. Hence
$$\sum_{j<c}U_j\tau_j^2=\frac1H-2\mu . \tag{7}$$

Let $S_a=\sum_{j=a}^{c-1}U_j\alpha_{aj}^2$. Then $S_a\ge U_a>0$. By (6), the Cauchy–Schwarz inequality and (7),
$$H\alpha_{ac}^2\le H\Big(\frac1H-2\mu\Big)S_a=(1-2\mu H)S_a\le S_a. \tag{8}$$
By Lemma 2(e) and since all poles are simple, $w_a$ is the sum of its polar parts. Here $w_a=\ell_aF_1\ell_a^T$ has the residue $-\frac{U_j}2\alpha_{aj}^2$ at $z_j$ for $a\le j<c$ and $\frac H2\alpha_{ac}^2$ at $z_c$. Take $k$ in the open rod $a$. By Lemma 3 the poles $z_j$ with $j<a$ contribute terms $\ge0$, because rods $j+1\le a$ are axis rods and $k>z_j$. The poles $z_j$ with $j>c$ also contribute terms $\ge0$, because rod $j$ is an axis rod and $k<z_j$. Therefore
$$2w_a(k)\ \ge\ \sum_{j=a}^{c-1}\frac{U_j\alpha_{aj}^2}{z_j-k}-\frac{H\alpha_{ac}^2}{z_c-k}\ >\ \frac{S_a-H\alpha_{ac}^2}{z_c-k}\ \ge\ 0 .$$
The strict inequality holds because $0<z_j-k<z_c-k$ and $S_a>0$.

**Step 2. Axis rods right of the horizon.** The argument is the same, read from the right end. Let $G=F_{N+1}=-(P_1\cdots P_N)^{-1}C^{-1}$, $r_a=s_aP_a\cdots P_N$ (so $r_{N+1}=s_{N+1}$). Then $w_a=r_aGr_a^T$. For $j\neq c-1$ let $V_j/2>0$ be the residue of $w_{j+1}$ at $z_j$, and let $-H_-/2<0$ be the residue of $w_c$ at $z_{c-1}$. As before the residue of $G$ at $z_j$ is $\frac{V_j}2y'_jy_j'^T$, or $-\frac{H_-}2y'_{c-1}y_{c-1}'^T$, with $r_{j+1}(z_j)y'_j=1$. Let $\tau'_j=e_1^Ty'_j$ and $\alpha'_{aj}=r_a(z_j)y'_j$ for $j\le a-1$. By symmetry of $G$,
$$K'_a:=r_aGe_1=-s_a(P_1\cdots P_{a-1})^{-1}C^{-1}e_1=s_a(P_1\cdots P_{a-1})^{-1}e_1 .$$
* For $j+1<c$: $K'_{j+1}=s_{j+1}e_1=0$, so $\tau'_j=0$.
* For the horizon: $K'_c=s_cP_{c-1}^{-1}e_1=s_cX_c(z_{c-1})^{-1}X_{c-1}(z_{c-1})e_1=-\frac1{2(k-z_{c-1})}$, so $\tau'_{c-1}=1/H_-$.
* For $a>c$: Lemma 2(c) and (3) give $K'_a=\frac1{2(k-z_{a-1})}s_a(I+O(1/k))X_1(z_1,k)e_1=O(k^{-2})$. So the residues add up to zero: $\alpha'_{a,c-1}=\sum_{j=c}^{a-1}V_j\tau'_j\alpha'_{aj}$.
* The residues of $G_{11}$ add up to $-\mu$ by Lemma 2(d): $\sum_{j\ge c}V_j\tau_j'^2=\frac1{H_-}-2\mu$.

So $H_-\alpha_{a,c-1}'^2\le S'_a:=\sum_{j=c}^{a-1}V_j\alpha_{aj}'^2$, and $S'_a\ge V_{a-1}>0$. For $k$ in the open rod $a>c$ the poles $z_j$ with $j\ge a$ and those with $j<c-1$ contribute terms $\ge0$ by Lemma 3. For $c\le j\le a-1$ we have $0<k-z_j<k-z_{c-1}$. Hence
$$2w_a(k)\ge\sum_{j=c}^{a-1}\frac{V_j\alpha_{aj}'^2}{k-z_j}-\frac{H_-\alpha_{a,c-1}'^2}{k-z_{c-1}}>\frac{S'_a-H_-\alpha_{a,c-1}'^2}{k-z_{c-1}}\ge0 .$$

**Step 3. The horizon rod.** On $(z_{c-1},z_c)$ the matrix $F_1$ has no pole and determinant $-1$. So its signature is constant there. The residue of $F_1$ at $z_{c-1}$ is $-\frac{U_{c-1}}2y_{c-1}y_{c-1}^T$, of rank one and negative. So for $k\downarrow z_{c-1}$ one eigenvalue of $F_1$ tends to $-\infty$.

From $F_1=-P_1\cdots P_NC^{-1}$ we get $F_1^{-1}=-C(P_1\cdots P_N)^{-1}=CF_{N+1}C$. The residue of $F_{N+1}$ at $z_{c-1}$ is $-\frac{H_-}2y'y'^T$ with $y'\ne0$, of rank one and negative. So one eigenvalue of $F_1^{-1}$ also tends to $-\infty$, which means that an eigenvalue of $F_1$ tends to 0 from below. This is a second negative eigenvalue. As $\det F_1=-1<0$, the third eigenvalue is negative too. So $F_1$ is negative definite on the whole open rod. There $w_c=\ell_cF_1\ell_c^T$ with $\ell_c=s_c(P_1\cdots P_{c-1})^{-1}$ finite and nonzero, so $w_c<0$. $\square$

## 3. Proof of Theorem 3

**The chart.** Let an admissible solution on (X) be given. The residue formulas used below are rational identities on (X) and are verified exactly by the checker. Put
$$W=u^2,\quad w=1-W,\quad \nu=\frac hw,\quad B=-\frac{ub}n,\quad Q=W\nu,\quad L=h+d .$$
First, $w\ne0$ because $(1-u^2)A=nuh\neq0$ was shown in Section 1. So $A=nu\nu$, and $B_0=A/u=n\nu$. Then
$$a=\frac{A-b}n=u\nu+\frac Bu,\quad ua=Q+B,\quad vb=1-h-ua=1-\nu-B,\quad p=\frac{W-1}{nu},\quad q=-\frac dn .$$
The residues in this chart are
$$2\,\mathrm{res}_{z_2}w_3=\frac{n^2}w,\qquad 2\,\mathrm{res}_{z_3}w_4=\frac BL,\qquad 2\,\mathrm{res}_{z_1}w_1=-\frac{(1-Q)(Bw+WL)}{QwL}. \tag{9}$$
The first condition gives $0<W<1$. Then $\nu>0$ and $Q>0$. The second gives $B>0$, so $b\neq0$ and $v=(1-\nu-B)/b$. The third gives $Q<1$. Solving $E_2=0$ for $d$ (use $T=1/u$) gives
$$d=(1-Q)\Big(\frac{W(1-\nu)}B-2\Big)-(n^2-1)B. \tag{10}$$
Conversely, with (10) all of $E_1,\dots,E_4$ vanish identically and $\Delta=n^2\nu d$. As $d>0$, $B>0$, $Q<1$ and $n^2\geq1$, (10) forces $W(1-\nu)/B>2$. So $0<\nu<1$, and with
$$D=1-\nu\in(0,1),\qquad e=\frac B{WD}\in(0,\tfrac12)$$
we can write $d=(1-Q)(1-2e)/e-(n^2-1)eWD$.

The sums of the doubled residues of $w_1,\dots,w_4$ are $-1$, $(u^2-v^2)/2$, $n^2-1$, $1$. These are the leading coefficients of the numerators, and they hold for all parameters. Each $w_i$ is the sum of its three polar parts.

**Rod L.** Let $g(k)=2w_1(k)\,k(k-z_2)(k-z_3)$. This is a quadratic with leading coefficient $-1$. It has $g(0)=2\,\mathrm{res}_{z_1}w_1\cdot z_2z_3<0$. Its derivative at 0 is
$$g'(0)=h+(1-Q-B)+d>0,$$
because $B<\frac12W(1-\nu)<1-W\nu=1-Q$. So for $k<0$, $g(k)=-k^2+g'(0)k+g(0)<0$. The product $k(k-z_2)(k-z_3)$ is negative there, so $w_1>0$.

**Rod D.** Write $2w_3=\frac{\lambda}{k-z_2}+\frac{\epsilon}{k-z_1}+\frac{U}{z_3-k}$. The residue conditions give $\lambda,U>0$, and $\lambda+\epsilon-U=n^2-1\ge0$. So $\lambda+\epsilon>0$. For $k\in(z_2,z_3)$: if $\epsilon\ge0$ all terms are nonnegative and two are positive. If $\epsilon<0$ then $\frac{\epsilon}{k-z_1}>\frac{\epsilon}{k-z_2}$, so $2w_3>\frac{\lambda+\epsilon}{k-z_2}>0$.

**Rod R.** The doubled residues of $w_4$ at $z_1,z_2,z_3$ are $-\kappa=-\frac{Bw+WL}{wL}<0$, $\frac1w>0$, $\frac BL>0$, with sum 1. Let $k>z_3$. If $\kappa\le\frac1w$ then $\frac1{w(k-z_2)}>\frac{\kappa}{k-z_1}$ and $w_4>0$. If $\kappa>\frac1w$ then
$$2w_4>\frac{B/L}{k-z_3}+\frac{1/w-\kappa}{k-z_2}\ge\frac{B/L+1/w-\kappa}{k-z_3}=\frac1{k-z_3}>0 .$$

**Rod H.** Let the doubled residues of $w_2$ be $-R_1,R_2,R_3$ at $z_1,z_2,z_3$. The residue conditions give $R_1,R_2>0$. On $(z_1,z_2)$
$$2w_2=-\frac{R_1}{k-z_1}-\frac{R_2}{z_2-k}-\frac{R_3}{z_3-k},$$
so it is enough to show $R_3>0$. The exact formula is
$$R_3=-\frac{(Wd+w)J}{2Bn^2WdL},$$
$$\frac J{WD}=(n^2-1)BeW+e(1+W-2WQ)-(1+\nu-2Q)-d(1-2eW).$$
By $d>0$ and (10), $(n^2-1)Be<(1-Q)(1-2e)$. Also $d(1-2eW)>0$. So $J/(WD)<-\Lambda(e)$ with
$$\Lambda(e)=(1+\nu-2Q)-e(1+W-2WQ)-(1-Q)(1-2e)W .$$
$\Lambda$ is affine in $e$, with $\Lambda(0)=w+\nu w^2>0$ and $\Lambda(\frac12)=\frac12w(1+2\nu w)>0$. So $\Lambda>0$ on $[0,\frac12]$, $J<0$ and $R_3>0$. $\square$

## 4. Proof of Theorem 4

We use the chart of Section 3 and set $s=(1-e)^2$, $X=n^2e^2$, $y=W(X-s)$, $U=Dy/w$. In these variables $d\,e=w(1-2e)-Dy$, so $d>0$ is equivalent to
$$U<1-2e. \tag{11}$$
The remaining exact formula is $2\,\mathrm{res}_{z_2}w_2=-\Phi/(2e^3n^2W\nu d)$, where
$$\frac{\Phi}w=se-y(1-2e-U)+D^2y-Ue(1-e)+w\big[s(2-2e-D)-U(2-2e+e^2)\big]. \tag{12}$$
So the residue condition on $w_2$ at $z_2$ is $\Phi<0$.

**No admissible points for $n^2\le27/4$.** We show $\Phi>0$ when (11) holds and $n\neq0$, $n^2\le\frac{27}4$. (For $n=0$ there is no branch (X).) From
$$4(1-e)^3-27e^2(1-2e)=(2-5e)^2(1+2e)\ge0$$
we get $X(1-2e)\le(1-e)^3$, that is
$$y\le y_{\max}:=\frac{(1-w)se}{1-2e}. \tag{13}$$

*Case $y<0$.* Then $U<0$. In (12) the terms $se$, $-y(1-2e-U)$ (here $1-2e-U>0$), $-Ue(1-e)$ and $ws(2-2e-D)$ are positive, where $2-2e>1>D$. The two terms left are $D^2y-wU(2-2e+e^2)=D|y|(2-2e+e^2-D)>0$, because $2-2e+e^2=1+(1-e)^2>1>D$. So $\Phi>0$.

*Case $y\ge0$.* Then $0\le U<1-2e$. In (12) use $D^2y=DwU$, and replace $y$ in the term $-y(1-2e-U)$ by $y_{\max}$. This does not increase the right side. With
$$se-y_{\max}(1-2e-U)=wse+\frac{(1-w)seU}{1-2e},\qquad \frac{se}{1-2e}-e(1-e)=\frac{e^2(1-e)}{1-2e}$$
we obtain after division by $w$
$$\frac{\Phi}{w^2}\ge s(2-e-D)+DU-U\Big(2-2e+e^2+\frac{se}{1-2e}\Big)+\frac Uw\cdot\frac{e^2(1-e)}{1-2e}.$$
By (13), $U=Dy/w\le D\big(\frac1w-1\big)\frac{se}{1-2e}$, so $\frac1w\ge1+\frac{U(1-2e)}{Dse}$. Insert this in the last term. Since $\frac{se-e^2(1-e)}{1-2e}=e(1-e)$, we get
$$\frac{\Phi}{w^2}\ \ge\ (2-e-D)(s-U)+\frac{U^2e}{D(1-e)}\ >\ 0,$$
because $D<1<2-e$ and $U<1-2e<(1-e)^2=s$. So $\Phi>0$ in both cases, and no admissible point exists.

**Admissible points for every $n^2>27/4$.** Integers with this property have $n^2\ge9$. Take
$$u=\tfrac{39}{40},\qquad e=\tfrac25,\qquad D=\tfrac1{100n^2}. \tag{14}$$
All parameters are then rational numbers. With $n^2=9+m$, the quantities $h$, $d$ and the six residues (with the required sign) are quotients of two polynomials in $m$ with all coefficients of one sign and nonzero constant terms. The checker expands them exactly. So all of them are positive for all $m\ge0$. For $n=3$ the point is
$$(a,b,u,v,d,p,q)=\Big(\tfrac{19487}{20000},-\tfrac{13}{10000},\tfrac{39}{40},-\tfrac{2479}{4680},\tfrac{34937}{1600000},-\tfrac{79}{4680},-\tfrac{34937}{4800000}\Big),\quad h=\tfrac{71021}{1440000}.$$
(For real $n$ with $n^2>27/4$ the same conclusion holds near $D=0$, $e=\frac25$, $w\to0$. There (12) tends to $e[s-\frac{1-2e}e(X-s)]$, which is a positive multiple of $(1-e)^3-X(1-2e)<0$, while $d\to w(1-2e)/e>0$, and the remaining sign, that of $w_2$ at $z_1$, is covered by the remark below. This is not needed for integers.)

**$F_1$ is never symmetric there.** On the chart the coefficient $\beta$ of Section 1 is
$$\beta=-\frac{8D^2W^3w}{B^2nu^3}\,\theta,\qquad \theta=wt(t-De)+De(1-e)\,[\,t(1-w)+we\,],\qquad t=1-e-U .$$
By (11), $t>e>De>0$. So $\theta>0$, $\beta\ne0$, and $F_1\neq F_1^T$ at every admissible point of (X). $\square$

## 5. Remarks

1. Theorem 1(b) needs only $h>0$, $d>0$ and $\Delta\ne0$. So the exact replacement of the conjectured equivalence is: for admissible data, $F_1=F_1^T$ if and only if the four equations hold and $u(u-np)\neq1$. Indeed (X) contains $u(u-np)=1$. Conversely, let a symmetric admissible solution have $uT=1$. Subtract $T$ times $E_2=0$ from nothing else is needed here, see Section 6.
2. Points on (X) are not vacuum black holes, because the integrability condition $F_1=F_1^T$ fails. They are counterexamples to the algebraic statement.
3. Conical balance is not used anywhere.

````

### TOOL RESULT  2026-12-25T08:50:16

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

## ASSISTANT  2026-12-25T08:52:04

The independent check passes. Before I rely on the draft proof, I'll test the formulas I wrote from memory: the residue sums, the `b=0` edge case and the rod matrices.

### TOOL CALL Bash  2026-12-25T08:52:05

````
command:
cd /WORK; date -u; wc -l out/verify.py; grep -n "^def \|b == 0\|b=0" out/verify.py | head -40; python3 -I - <<'E'
import json
p=json.load(open('input/problem.json'))
for k,v in p.items():
    s=v if isinstance(v,str) else json.dumps(v)
    if 'L_2' in s or 'E1' in s: print(k,len(s)); print(s[:5200]); break
E
````

### TOOL RESULT  2026-12-25T08:52:05

````
Fri Dec 25 08:52:05 UTC 2026
312 out/verify.py
9:def note(c,what,ok):
13:def mm(A,B): return [[sum((A[i][l]*B[l][j] for l in range(1,len(B))),A[i][0]*B[0][j]) for j in range(len(B[0]))] for i in range(len(A))]
14:def tr(A): return [list(r) for r in zip(*A)]
15:def build(one,x,k,r2=None):
39:def eqs(one,x):
43:def quad(fun):   # exact coefficients of a quadratic from three rational values
45:def sgn(t): return (t>0)-(t<0)
46:def one_sign(c,lo,hi,s):
57:def exact_point(x):
73:def claim1():
127:def claim2():
174:def ident(mr,S,x,m):
193:def chart():
204:def claim3(X):
230:def chart_point(u,n,e,D):
233:def quick(x):   # float prefilter for w_2 only, never used as evidence
237:def claim4(X):
282:def claim5():
````

### TOOL CALL Bash  2026-12-25T08:52:06

````
command:
cd /WORK; grep -n "" out/verify.py | sed -n '1,110p' | cut -c1-170
````

### TOOL RESULT  2026-12-25T08:52:06

````
1:#!/usr/bin/env python3
2:"""Exact checker for the L(n,1) moduli equations and the rod signature. Run: python3 -I verify.py
3:Notation (proof.md): basis rescaled by diag(sqrt2,1,1), Y = 8 prod(k-z_j) (F_1-F_1^T), E1..E4 the four equations."""
4:import sys, os, json, random, time
5:from fractions import Fraction as Fr
6:from sympy import ring, field, QQ
7:import numpy as np
8:HERE=os.path.dirname(os.path.abspath(__file__)); T0=time.time(); RESULT={}; LOG=[]
9:def note(c,what,ok):
10:    RESULT.setdefault(c,[]).append(bool(ok)); print('   [%d] %-108s %s'%(c,what,'ok' if ok else 'FAILED'),flush=True)
11:
12:# ---------- matrices, written once for any commutative ring (entries only added and multiplied) ----------
13:def mm(A,B): return [[sum((A[i][l]*B[l][j] for l in range(1,len(B))),A[i][0]*B[0][j]) for j in range(len(B[0]))] for i in range(len(A))]
14:def tr(A): return [list(r) for r in zip(*A)]
15:def build(one,x,k,r2=None):
16:    """Returns N1..N4 (N_i = 8 prod(k-z_j) w_i), G = 8 prod(k-z_j) F_1 and z.
17:    r2=None: rescaled basis (then N_2 carries a factor 2). r2=root of two: basis of the problem entry."""
18:    a,b,u,v,d,p,q,n=x; o=one-one; h=one-u*a-v*b; z=[o,h,h+d]
19:    if r2 is None: s,us,vs,Ci=2*one,u,v,[-2*one,one,-one]
20:    else: s,us,vs,Ci=r2,u*r2/2,v*r2/2,[-one,one,-one]
21:    I=[[one,o,o],[o,one,o],[o,o,one]]; L4=[[one,o,o],[o,o,one],[o,one,o]]
22:    L=[I,[[-us,-vs,one],[one,o,o],[o,one,o]],[[one,o,o],[o,one,o],[o,-n,one]],L4]
23:    Li=[I,[[o,one,o],[o,o,one],[one,us,vs]],[[one,o,o],[o,one,o],[o,n,one]],L4]
24:    c2=(2*a,2*b) if r2 is None else (2*r2*a,2*r2*b)
25:    B=lambda X,Y:(s*X,2*Y)
26:    c={(0,0):B(v-p,-v*a-q),(0,1):(o,o),(1,1):c2,(1,2):(o,o),(2,2):B(p,q),(2,3):B(-u+n*p,u*b-n*d-n*n*q)}
27:    def X(i,j):  X_,Y_=c[(j,i)]; return mm(mm(L[i],[[-one,o,X_],[o,-one,Y_],[o,o,2*(k-z[j])]]),Li[i])
28:    def Xi(i,j): X_,Y_=c[(j,i)]; f=2*(k-z[j]); return mm(mm(L[i],[[-f,o,X_],[o,-f,Y_],[o,o,one]]),Li[i])   # f*inverse
29:    P=[mm(Xi(j,j),X(j+1,j)) for j in range(3)]; PI=[mm(Xi(j+1,j),X(j,j)) for j in range(3)]
30:    def pair(l,r): return -sum((l[0][m]*Ci[m]*r[0][m] for m in range(1,3)),l[0][0]*Ci[0]*r[0][0])
31:    N=[]
32:    for i in range(4):
33:        l=[Li[i][2]]; r=[Li[i][2]]
34:        for j in range(i-1,-1,-1): l=mm(l,PI[j])
35:        for j in range(i,3): r=mm(r,P[j])
36:        N.append(pair(l,r))
37:    M=mm(mm(P[0],P[1]),P[2]); G=[[-Ci[i]*M[j][i] for j in range(3)] for i in range(3)]
38:    return N,G,z
39:def eqs(one,x):
40:    a,b,u,v,d,p,q,n=x; A=b+n*a; B0=n+b*(u-n*v); T=u-n*p
41:    De=(one-u*a)*(one-a*(u-n*v))-A*p+(2*n*d-u*b+(n*n-one)*q)*B0
42:    return [a-(u-u*b*(v-p)+(d+n*q)*T), b-(-p+(one-u*a)*(v-p)-q*T), p*De-d*(A-B0*T), q*De+B0*d*d], A,B0,T,De
43:def quad(fun):   # exact coefficients of a quadratic from three rational values
44:    y0,y1,y2=fun(Fr(0)),fun(Fr(1)),fun(Fr(-1)); return (y0,(y1-y2)/2,(y1+y2)/2-y0)
45:def sgn(t): return (t>0)-(t<0)
46:def one_sign(c,lo,hi,s):
47:    """exact test that c0+c1 k+c2 k^2 has sign s on the whole open interval (None = infinite end)"""
48:    f=lambda t:c[0]+c[1]*t+c[2]*t*t
49:    def at_inf(d): return sgn(c[2]) or sgn(c[1])*d or sgn(c[0])
50:    es=[sgn(f(lo)) if lo is not None else at_inf(-1), sgn(f(hi)) if hi is not None else at_inf(1)]
51:    if any(e==-s for e in es): return False
52:    if c[2]!=0:
53:        t=-c[1]/(2*c[2])
54:        if (lo is None or t>lo) and (hi is None or t<hi) and sgn(f(t))!=s: return False
55:    m=(lo+hi)/2 if lo is not None and hi is not None else hi-1 if lo is None else lo+1
56:    return sgn(f(m))==s
57:def exact_point(x):
58:    """x: Fractions (a,b,u,v,d,p,q,n). Returns equations, lengths, six residues in the required order, whole-rod signs, symmetry defect."""
59:    x=[Fr(t) for t in x]; one=Fr(1); E=eqs(one,x)[0]; h=one-x[2]*x[0]-x[3]*x[1]; d=x[4]; z=[Fr(0),h,h+d]
60:    C=[quad(lambda k,i=i:build(one,x,k)[0][i]/(8*(2 if i==1 else 1))) for i in range(4)]
61:    val=lambda i,k:C[i][0]+C[i][1]*k+C[i][2]
[... 3300 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:52:16

````
command:
cd /WORK; sed -n '127,281p' out/verify.py | cut -c1-210
cat > scripts/t30.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import importlib.util
sp=importlib.util.spec_from_file_location('v',sys.argv[1]+'/verify.py'); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
from sympy import ring,field,QQ,factor
R,k,a,b,u,v,d,p,q,n=ring('k,a,b,u,v,d,p,q,n',QQ); x=[a,b,u,v,d,p,q,n]
N,G,z=V.build(R(1),x,k)
def co(f,r):
    o=R(0)
    for e,c in f.terms():
        if e[0]==r:o+=R({(0,)+e[1:]:c})
    return o
for i in range(4): print('lead of N%d /4 ='%(i+1),(co(N[i],2)/4).as_expr(),' deg>2:',[r for r in (3,4,5) if co(N[i],r)!=0])
h=1-u*a-v*b
# general residues numerators
r43=N[3].compose(k,h+d); r11=N[0].compose(k,R(0)); r32=N[2].compose(k,h)
for nm,f in (('w4@z3',r43),('w1@z1',r11),('w3@z2',r32)): print(nm,factor(f.as_expr()) if len(f)<400 else len(f))
# b=0 on X: u(u-np)=1, h=1-ua, A=na, (1-u^2)na=nuh -> a=u, h=1-u^2; q=-d/n
F,U,nn,dd,vv=field('u,n,d,v',QQ)
xx=[U,F(0),U,vv,dd,(U**2-1)/(nn*U),-dd/nn,nn]; hh=1-U**2
print('b=0 E:',[factor(e.as_expr()) for e in V.eqs(F(1),xx)[0]])
print('b=0 w4@z3:',V.build(F(1),xx,hh+dd)[0][3])
E
python3 -I scripts/t30.py $PWD/out 2>&1 | cut -c1-600
````

### TOOL RESULT  2026-12-25T08:52:16

````
def claim2():
    # exact static members of the symmetric branch, n=0..5: a=b=u=v=p=0, n(n^2-1)q^2+(1+2n^2 d)q+n d^2=0
    pts=[]; found={}
    for n in range(0,6):
        for num in range(1,400):
            if len(found.setdefault(n,[]))>=6: break
            t=Fr(num,37)
            if n==0: d,q=t,Fr(0)
            elif n==1: d=t; q=-d*d/(1+2*d)
            else:       # 1+4n^2 d+4n^2 d^2 = (2 n d + t)^2
                if 4*n*(n-t)==0: continue
                d=(t*t-1)/(4*n*(n-t)); 
                if d<=0: continue
                q=(-(1+2*n*n*d)+(2*n*d+t))/(2*n*(n*n-1))
            P=exact_point([0,0,0,0,d,0,q,n])
            if P['okres']: found[n].append(P)
    pts=[P for l in found.values() for P in l]
    note(2,'%d exact static points (n=0..5): equations, symmetry, residue signs and whole-rod signs'%len(pts),
         all(len(l)==6 for l in found.values()) and all(P['sym'] and not any(P['E']) and all(P['whole']) for P in pts))
    sys.path.insert(0,os.path.join(HERE,'src')); import multirod as mr
    rng=np.random.default_rng(7); tot=0; bad=0; worst=0.; mn=9.
    cases=[({2:(n,1)},1,3) for n in (0,1,2,3,-4)]+[c for c in mr.CASES if c[2]>3]
    kinds=set()
    for vecs,c,N in cases:
        S=mr.Rods(vecs,c,N); stat=np.zeros(S.np)
        for i in range(N-1,S.np-2,2): stat[i+1]=1
        stat[N-1+4+2*(c-1)+1]=0; got=0; t0=time.time()
        while got<25 and time.time()-t0<25:
            x=stat*rng.normal(size=S.np)*3; x[:N-1]=np.exp(.6*rng.normal(size=N-1)); x=S.newton(x,stat)
            if x is None: continue
            mar,ms,_=S.check(x)
            if mar<1e-3 or ms<=0: continue
            for _ in range(12):
                U,s,V=np.linalg.svd(S.jac(x)); nul=V[np.sum(s>1e-8*s[0]):]
                y=S.newton(x+(rng.normal(size=len(nul))@nul)*rng.choice([.05,.15,.4]))
                if y is None or (y[:N-1]<.02).any() or np.abs(y).max()>50: continue
                mar,ms,w=S.check(y)
                if mar<1e-3 or ms<=0: continue
                x=y; got+=1; tot+=1; bad+=w<=0; mn=min(mn,w); worst=max(worst,ident(mr,S,y,ms)); kinds.add((N+1,c+1))
    note(2,'%d rotating symmetric points, (rods,horizon) in %s, no sign violation (float test, smallest scaled w %.2g)'%(tot,sorted(kinds),mn),bad==0 and tot>150 and len(kinds)>=5)
    note(2,'identities of the proof hold at these points (largest error %.1e)'%worst,worst<1e-4)
    # negative control: drop the residue conditions, then symmetric points with a wrong sign inside a rod exist
    S=mr.Rods({2:(2,1)},1,3); stat=np.zeros(S.np); stat[[3,5,9]]=1; viol=0
    for _ in range(60):
        x=stat*rng.normal(size=S.np)*3; x[:2]=np.exp(.6*rng.normal(size=2)); x=S.newton(x,stat)
        if x is not None: mar,ms,w=S.check(x); viol+=(mar<0 and w<0)
    note(2,'negative control: without the residue conditions the sign test does fail (%d cases)'%viol,viol>0)
def ident(mr,S,x,m):
    """error in: tau_j=0 for j>c, (y_c)_1=-1/H, sum U tau^2=1/H-2m, sum_j U_j tau_j a_j + g = 0 (rods left of the horizon)"""
    c,N=S.c,S.N; z=np.concatenate([[0.],np.cumsum(x[:N-1])]); e=1e-6
    def R1(j): 
        G=S.F1(x[None],np.array([z[j]+e,z[j]-e]))[0]; return (G[0]-G[1])*e/2
    def row(a,j):
        P,I,_=S.P(x[None],np.array([z[j]])+1e-9); l=S.L[a][1][2][None]
        for i in range(a-1,-1,-1): l=l@I[i][0,0]
        return l[0]
    up=S.w(x,z-e); wu=S.w(x,z+e); err=0.
    H=2*(wu[c][c]-up[c][c])*e/2
    err=max([err]+[np.abs(R1(j)[0]).max() for j in range(c+1,N)])
    RH=R1(c); err=max(err,abs(2*RH[0,0]-1/H))
    err=max(err,abs(2*sum(R1(j)[0,0] for j in range(c))+1/H-2*m)/(1+1/H))
    for a in range(c): err=max(err,abs(sum(row(a,j)@R1(j)[:,0] for j in range(a,c+1))))
    return err

# ================= the exceptional branch in the chart (u,n,nu,B): d+nq=0, u(u-np)=1 =================
class Ex: pass
def chart():
    K,u,n,nu,B=field('u,n,nu,B',QQ); X=Ex(); X.K=K; X.g=(u,n,nu,B); one=K(1); W=u*u; NN=n*n; w=one-W
    Q=W*nu; h=nu*w; d=(one-Q)*(W*(one-nu)/B-2)-(NN-1)*B; b=-n*B/u; a
[... 7143 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:52:27

````
command:
cd /WORK; grep -n "mass\|1/k\|11)" out/verify.py | cut -c1-200 | head; P=/TOOLS/read_paper.py
python3 -I $P 2008.12761 --grep "mass" 2>&1 | cut -c1-260 | head -30; echo ----; python3 -I $P 2012.00381 --grep "mass" 2>&1 | cut -c1-260 | head -14
python3 -I - <<'E'
import json,re
p=json.load(open('input/problem.json')); s=json.dumps(p)
for m in list(re.finditer('mass|units|M ?=',s))[:8]: print('..',s[max(0,m.start()-120):m.end()+120])
E
````

### TOOL RESULT  2026-12-25T08:52:27

````
122:    # tt block: (F_1)_11 = 1 + 1/k + ..., (F_1)_13 = O(1/k^2)
124:    note(1,'(F_1)_11 = 1 + 1/k + O(1/k^2) (mass coefficient m=1)',top(g11-2*pr,3)==0 and top(g11-2*pr,2)==16)
288:    rng=np.random.default_rng(11); tot=0; asym=0
   31: The classification of equilibrium black hole solutions is a fundamental problem in General Relativity (GR). In four spacetime dimensions this is essentially answered by the celebrated black hole uniqueness theorem, which roughly states that the only asy
   39: In higher dimensional spacetimes, it has been known for some time that there can be no such simple uniqueness theorem. This was revealed by the striking discovery of the black ring, a five-dimensional, asymptotically flat black hole solution with horizo
 1370: as $r\to\infty$, where $M,J$ are the ADM mass and angular momentum. It follows that the corresponding matrices $S,T$ in the linear system ( 85 ) are now given by
 1409: Given a solution $(h(z),b(z))$ on $I_{L}$ or $I_{R}$ we can compute the mass and angular momentum. Comparing to ( 163 ) we find as $|z|\to\infty$
 1465: Observe that expressions for the angular momenta are the well-known relations ( 13 ). The expressions for the mass ( 182 ) together with ( 41 ) imply the Smarr relation (for multi-black holes).
 1501: First, let us consider $z<z_{1}$. It is convenient to use the alternate form of the solution $(h(z),b(z))$ on $I_{L}$ where $F_{L}(k)$ is replaced with $F_{L}(k)^{T}=Q_{1}(k)$ in ( 128 ). We then compute the mass and angular momentum by comparing to the
 1546: and hence positivity of the horizon rod length $\ell_{H}>0$ and of the mass $M>0$ implies
 1656: as $r\to\infty$, where $M,J_{i}$ are the ADM mass and angular momenta and $\zeta$ is a gauge invariant constant. From this one can show that $S,T$ appearing in the linear system in polar coordinates ( 85 ) satisfy
 1686: We now relate the parameters of the solution to the asymptotic quantities. Given a solution $(h^{L}_{\mu\nu},b^{L}_{\mu})$ on $I_{L}$ we can compute the mass and angular momenta. From ( 209 ) we deduce that
 1761: Note that again we reproduce the well-known relations between angular momenta and the change in twist potential across a horizon rod ( 13 ). Combining these with the above formulae for the mass, together with ( 41 ), gives the Smarr relation. Notice tha
 1781: The $O(z^{-1})$ term, and hence $J_{2}$, requires a higher order calculation than the one given by ( 154 ). On the other hand, the asymptotics of $h^{L}_{\mu\nu}(z)$ give the mass ( 240 ), the angular momentum $J_{1}$ ( 241 ) and the Ernst potential $b_
 1798: In the case of a single black hole the above formulas simplify. In particular, if say $I_{H}=(z_{1},z_{2})$, the mass and angular momenta become
 2016: From the asymptotics for the solution on $I_{L}$ and $I_{R}$ given in ( 5.1 ) and ( 5.1 ) we find the mass $M$ and angular momenta $J_{i}$ are given by ( 250 ) and ( 251 ), the Ernst potentials are 7 7
 2102: From the asymptotics for the solution on $I_{L}$ and $I_{R}$ given in ( 5.1 ) and ( 5.1 ) we find the mass $M$ and angular momenta $J_{i}$ are given by ( 250 ) and ( 251 ) and the Ernst potentials are
 2530: where in the first equality we used ( 347 ) and ( 13 ) and in the final equality the standard Smarr relation for the Komar mass of the horizon $M=\frac{1}{8\pi}\int_{H}\star\text{d}\xi$. This implies the identity ( 185 ).
----
  183: From the solution $(h^{L}_{\mu\nu},b^{L}_{\mu})$ on $I_{L}$ we can compute the mass $M$ and angular momenta $J_{i}$ using
  274: To summarise, we have shown that the solution is parameterised by the mass $M>0$ and the seven dimensionless parameters $\lambda_{D},f_{\mu}^{D},j_{i},\omega_{i}$ subject to the four algebraic equations ( 34 ), ( 35 ) and the inequalities arising from p
  769: We now study the general moduli space equations for the black lens ( 24 ) together with the balance condition ( 45 ). On general grounds one would expect the moduli space of regular solutions to fill out a $
[... 789 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:52:29

````
command:
cd /WORK; cat out/log.md | cut -c1-220 | tail -25; echo; cut -c1-220 out/sources.md | tail -40; grep -n "notes_plan.md\|notes_statement.md\|notes_literature.md\|notes.md\|list_issues.py\|[setup file]\|notes_review.md" -r out --include=* | head; ls -R out | head -40; sed -n 282,312p out/verify.py | cut -c1-200
````

### TOOL RESULT  2026-12-25T08:52:29

````
- Thu Dec 24 22:19:06 UTC 2026 Read the problem entry and arXiv:2012.00381 Sections 2.1, 2.2, 4, 5. Started symbolic setup.
- Thu Dec 24 22:29:42 UTC 2026 Naive sympy matrix setup was too slow (10 minutes, stopped, no output). Switched to a rescaled basis without square roots and polynomial ring arithmetic.
- Thu Dec 24 22:31:18 UTC 2026 Sampled 482509 solutions of the four equations, 60906 meet the length and residue conditions. In 60-digit arithmetic one of them (n=4) has F1 not symmetric (max difference 0.0385). Three ap
- Thu Dec 24 22:33:24 UTC 2026 Fitted relations on asymmetric solutions (n=1..4): A(d+nq)=0 and h+pA=0. With h>0 this gives q=-d/n, p=(u^2-1)/(nu), a=u-ub(v-p), d=nu(b+p-(1-ua)(v-p)), a rational family in (u,b,v). Next: 
- Thu Dec 24 22:35:58 UTC 2026 Dense scan of the extra branch (30 s per run, 4 runs per n): valid points for n=3, 4, 10, none for n=1, 2. No sign violation on either branch. Converse (symmetry implies the four equations)
- Thu Dec 24 22:37:22 UTC 2026 Exact identities: leading coefficients of N_1..N_4 (w_i = N_i/prod(k-z_j)) are -1/2, (u^2-v^2)/4, (n^2-1)/2, 1/2. This proves w_3>0 on the D rod for |n|>=1. Exact counterexample to the equi
- Thu Dec 24 22:39:22 UTC 2026 Derived a proof for the horizon rod on the symmetric branch (inertia argument, checked on 124521 samples). Right rod on the symmetric branch follows from the residue signs. Groebner members
- Thu Dec 24 22:42:01 UTC 2026 n=0 rerun: about 233000 valid symmetric samples, no sign violation. The few asymmetric n=0 points were badly converged points near b=0, h=0.001. The n=3 and n=4 counterexamples were confirm
- Thu Dec 24 22:42:01 UTC 2026 Prior-work search (three web queries, four papers opened): nothing settles the conjecture. Plan written, decision is to attempt.
- Fri Dec 25 08:14:44 UTC 2026 Prior-work search. The disproof of the equivalence is already public: a repository by J. Brofos (27 November 2026) has the same extra branch and an exact n=3 point. Checked that point exact

# Sources opened (all on 2026-12-24)
- https://arxiv.org/abs/2012.00381 (Sections 2.1, 2.2, 4, 5). Rod structure, matrices F_a, the four equations, residue conditions, and the conjecture with the statement that it is unproved.
- https://arxiv.org/abs/2008.12761 (Conjectures 1 and 2 and the text around them). Parent conjectures for general rod structure. One direction for finite rods follows from its Proposition 3.
- https://arxiv.org/abs/2510.02093 (abstract, headings, discussion lines found by search). Singly rotating black lens by Riemann-Hilbert factorization. Doubly rotating case left as future work.
- https://arxiv.org/abs/2612.14969 (abstract, Sections V.3 and V.4, discussion). Monodromy matrix from rod data. Does not address the equivalence or the automatic signs.

# Sources opened on 2026-12-25 (prior-work search)
- https://github.com/JamesBrofos/5d-vacuum-black-holes (commit 043074b of 2026-11-27, commit 4c665cd, tag research-record). Files notes/exceptions-nonzero.md, notes/residues.md, notes/n1-exceptional.md, notes/problem.md,
- https://github.com/Medrov/PC-3473 (README.md, physical-bridge.md, proof.md). Four equations from symmetry at n=1. Pointer to the repository above.
- https://irsi.ai/notes/physics-black-lens/proof.html and source.html. Nonexistence of the balanced lens for n >= 2. Does not use or prove the equivalence.
- https://arxiv.org/abs/2612.22142 (Section S7.1 and the discussion). Vacuum lens obstruction. Pointer to the irsi.ai note.
- https://era.ed.ac.uk/server/api/core/bitstreams/[id]/content (Tomlinson, Edinburgh thesis, Conjectures 1 and 2). Forward implication not shown for ring and lens.
- https://arxiv.org/abs/2008.12761 (Conjecture 1 and the remarks around it, read again). Converse direction for finite rods.
- https://arxiv.org/abs/2411.02096 (abstract, headings, keyword search). Nothing on the question.
out:
__pycache__
certificates.json
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py

out/__pycache
[... 2612 more characters cut ...]
````

## ASSISTANT  2026-12-25T08:52:34

Both are settled. μ=1 is checked exactly for all parameters, and I'll drop the general mass formula because the proof doesn't need it. Now I'll replace the loose passages in the proof draft.

### TOOL CALL Bash  2026-12-25T08:52:51

````
command:
cd /WORK; cat > scripts/fixproof.py <<'E'
import sys
f=sys.argv[1]; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
rep("Branch (X) has admissible points if and only if $n^2>27/4$, that is $|n|\\ge3$ for integers. At every","Branch (X) has no admissible point when $n^2\\le27/4$, and it has admissible points for every integer $n$ with $n^2>27/4$. For integers the condition is $|n|\\ge3$. At every")
cut("**Mass coefficient.**","**Theorem 2.** If",r"""**Mass coefficient.** Lemma 2(d) shows $(F_1)_{11}=1+\mu/k+O(k^{-2})$ for a real number $\mu$, which we call the mass coefficient. For the lens the checker verifies $\mu=1$ as an exact identity for all parameters. This is the mass normalization $M=3\pi/4$ of the entry. So the hypothesis $\mu\ge0$ below holds automatically for the lens.

""")
cut("(a) The determinants cancel.","(b) $\\det F_1=",r"""(a) Both determinants in $P_j$ are $2(k-z_j)$, so they cancel. By (3), $X_a(z,k)^{-1}$ has a simple pole at $k=z$ with residue $\frac12L_a\binom{c_a}{1}s_a$, which has rank one. The other factor of $P_j$, and of $P_j^{-1}$, is a polynomial in $k$. So the residue is a product of a rank one matrix and another matrix, and it has rank at most one.
""")
rep("have one simple pole at $z_j$ with residue of rank one. (b)","have no pole except a simple one at $z_j$, with residue of rank at most one. (b)")
rep("So the residue of $F_{j+1}$ at $z_j$ is symmetric of rank one, $\\rho\\,\\eta\\eta^T$, and","So the residue of $F_{j+1}$ at $z_j$ is symmetric of rank at most one. It has the form $\\rho\\,\\eta\\eta^T$, and")
rep("Hence $\\rho$ has the sign required there.","The residue conditions say that it is not zero and fix its sign. So $\\rho\\neq0$ has that sign.")
cut("The residues in this chart are\n","The sums of the doubled residues",r"""This division by $u$ and $n$ is allowed. Next we need $b\neq0$. For all parameters the checker gives the numerator of $w_4$ at $z_3$, and with $d+nq=0$ it reduces to
$$2\,\mathrm{res}_{z_3}w_4=\frac{bqu}{dL}=-\frac{ub}{nL}=\frac BL . \tag{9a}$$
The residue condition gives $B>0$. So $b\ne0$ and $v=(1-\nu-B)/b$. All data are now rational functions of $(u,n,\nu,B)$ and $d$. Solving $E_2=0$ for $d$ (with $T=1/u$ and $q=-d/n$) gives
$$d=(1-Q)\Big(\frac{W(1-\nu)}B-2\Big)-(n^2-1)B. \tag{10}$$
Conversely, with (10) all of $E_1,\dots,E_4$ vanish identically and $\Delta=n^2\nu d$. The remaining residues used here are
$$2\,\mathrm{res}_{z_2}w_3=\frac{n^2}w,\qquad 2\,\mathrm{res}_{z_1}w_1=-\frac{(1-Q)(Bw+WL)}{QwL}. \tag{9b}$$
The first one gives $w>0$, so $0<W<1$. Then $\nu=h/w>0$ and $Q>0$. The second one gives $Q<1$. As $d>0$, $B>0$, $Q<1$ and $n^2\geq1$, (10) forces $W(1-\nu)/B>2$. So $0<\nu<1$, and with
$$D=1-\nu\in(0,1),\qquad e=\frac B{WD}\in(0,\tfrac12)$$
we can write $d=(1-Q)(1-2e)/e-(n^2-1)eWD$.

""")
rep("These are the leading coefficients of the numerators, and they hold for all parameters. Each $w_i$ is the sum of its three polar parts.","These are twice the leading coefficients of the numerators, and they hold for all parameters. By Lemma 2(e), whose proof does not use symmetry, each $w_i$ is the sum of its three polar parts.")
rep("(e) Every $w_a$ tends to 0 as $k\\to\\infty$.","(e) Every $w_a$ tends to 0 as $k\\to\\infty$. Symmetry of $F_1$ is not needed for this.")
cut("(For real $n$ with","**$F_1$ is never symmetric there.**","\n")
rep("that is $(1-u^2)A=nuh$. Therefore","that is $(1-u^2)A=nuh$. The right side is not zero, so $u^2\\neq1$. Therefore")
rep("With $n^2=9+m$, the quantities","Write $n^2=9+r$. The quantities")
rep("quotients of two polynomials in $m$","quotients of two polynomials in $r$"); rep("positive for all $m\\ge0$","positive for all $r\\ge0$")
i=s.index("1. Theorem 1(b) needs only")
s=s[:i]+r"""1. The exact replacement of the conjectured equivalence is this. For admissible data, $F_1=F_1^T$ if and only if the four equations hold and (X) fails. This combines Theorem 1 with the last part of Theorem 4.
2. Points on (X) are not black hole solutions, because the integrability condition $F_1=F_1^T$ fails there. They are counterexamples to the algebraic statement. The four equations alone therefore do not guarantee a vacuum solution for $|n|\ge3$, and symmetry of $F_1$ has to be imposed separately.
3. The full signature version of the conjecture is not true either for $|n|\ge3$, by Theorem 3 and Theorem 4.
4. Conical balance is not used anywhere, and nothing is claimed about it. Several horizons are not covered by Theorem 2. The place where the proof uses a single horizon is the use of (6) and (7), where only one residue of positive sign occurs.
"""
open(f,'w').write(s)
E
python3 -I scripts/fixproof.py out/proof.md && grep -n ";" out/proof.md | head; grep -n "(9)\|Section 6\|need this last" out/proof.md; sed -n '/^## 3/,/^\*\*Rod L/p' out/proof.md | head -60; rm -r out/__pycache__; sed -n 95,126p out/verify.py | cut -c1-160
````

### TOOL RESULT  2026-12-25T08:52:52

````
## 3. Proof of Theorem 3

**The chart.** Let an admissible solution on (X) be given. The residue formulas used below are rational identities on (X) and are verified exactly by the checker. Put
$$W=u^2,\quad w=1-W,\quad \nu=\frac hw,\quad B=-\frac{ub}n,\quad Q=W\nu,\quad L=h+d .$$
First, $w\ne0$ because $(1-u^2)A=nuh\neq0$ was shown in Section 1. So $A=nu\nu$, and $B_0=A/u=n\nu$. Then
$$a=\frac{A-b}n=u\nu+\frac Bu,\quad ua=Q+B,\quad vb=1-h-ua=1-\nu-B,\quad p=\frac{W-1}{nu},\quad q=-\frac dn .$$
This division by $u$ and $n$ is allowed. Next we need $b\neq0$. For all parameters the checker gives the numerator of $w_4$ at $z_3$, and with $d+nq=0$ it reduces to
$$2\,\mathrm{res}_{z_3}w_4=\frac{bqu}{dL}=-\frac{ub}{nL}=\frac BL . \tag{9a}$$
The residue condition gives $B>0$. So $b\ne0$ and $v=(1-\nu-B)/b$. All data are now rational functions of $(u,n,\nu,B)$ and $d$. Solving $E_2=0$ for $d$ (with $T=1/u$ and $q=-d/n$) gives
$$d=(1-Q)\Big(\frac{W(1-\nu)}B-2\Big)-(n^2-1)B. \tag{10}$$
Conversely, with (10) all of $E_1,\dots,E_4$ vanish identically and $\Delta=n^2\nu d$. The remaining residues used here are
$$2\,\mathrm{res}_{z_2}w_3=\frac{n^2}w,\qquad 2\,\mathrm{res}_{z_1}w_1=-\frac{(1-Q)(Bw+WL)}{QwL}. \tag{9b}$$
The first one gives $w>0$, so $0<W<1$. Then $\nu=h/w>0$ and $Q>0$. The second one gives $Q<1$. As $d>0$, $B>0$, $Q<1$ and $n^2\geq1$, (10) forces $W(1-\nu)/B>2$. So $0<\nu<1$, and with
$$D=1-\nu\in(0,1),\qquad e=\frac B{WD}\in(0,\tfrac12)$$
we can write $d=(1-Q)(1-2e)/e-(n^2-1)eWD$.

The sums of the doubled residues of $w_1,\dots,w_4$ are $-1$, $(u^2-v^2)/2$, $n^2-1$, $1$. These are twice the leading coefficients of the numerators, and they hold for all parameters. By Lemma 2(e), whose proof does not use symmetry, each $w_i$ is the sum of its three polar parts.

**Rod L.** Let $g(k)=2w_1(k)\,k(k-z_2)(k-z_3)$. This is a quadratic with leading coefficient $-1$. It has $g(0)=2\,\mathrm{res}_{z_1}w_1\cdot z_2z_3<0$. Its derivative at 0 is
        for e,c in f.terms():
            while len(pw)<=e[1]: pw.append(pw[-1]*aa)
            o+=pw[e[1]]*R({(e[0],0)+e[2:]:c})
        return o
    note(1,'coefficient (12)k = -16 E34 modulo E1',el(S[0,1,1]+16*E34)==0)
    cert=json.load(open(os.path.join(HERE,'certificates.json'))); nm=dict(b=b,u=u,v=v,d=d,p=p,q=q,n=n)
    targets={'8E3-beta+T*gam':8*E3-beta+T*gam,'8E4-gam+sig*beta':8*E4-gam+sig*beta,'S010-2chat*beta':S[0,1,0]-2*ch*beta,
      'S120+h*gam+sig*beta':S[1,2,0]+h*gam+sig*beta,'8bE4+(d+nq)B0 beta':8*b*E4+m*B0*beta,'8bdE3-(d+nq)(A-B0T)beta':8*b*d*E3-m*(A-B0*T)*beta}
    e2,e34=el(E2),el(E34)
    def parse(s):   # sum of monomials with integer coefficients
        o=R(0)
        for t in s.replace(' - ',' + -').split(' + '):
            neg=t.startswith('-'); w=one
            for f in t.lstrip('-').split('*') if '**' not in t else t.lstrip('-').replace('**','^').split('*'):
                g=f.split('^'); w*= (nm[g[0]]**int(g[1]) if len(g)==2 else nm[f] if f in nm else R(int(f)))
            o+=-w if neg else w
        return o
    for key,t in targets.items():
        c2,c3=parse(cert[key]['E2']),parse(cert[key]['E34'])
        note(1,'certificate: %s = c*E2 + c\'*E34 (after eliminating a)'%key,el(t)==c2*e2+c3*e34)
    key='8E3-beta+T*gam'; t=el(targets[key]+beta)   # negative control: drop beta
    note(1,'negative control: the first certificate fails when beta is dropped',t!=parse(cert[key]['E2'])*e2+parse(cert[key]['E34'])*e34)
    # residue of w_3 at z_2 is Delta/(2hd); partial-fraction sums
    at=lambda f,s:f.compose(k,s)
    note(1,'residue of w_3 at z_2 equals Delta/(2 h d) for all parameters',at(N[2],h)==-4*De)
    lead=[sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==2),R(0)) for f in N]
    note(1,'k^2 coefficients of w_i*prod: -1/2, (u^2-v^2)/4, (n^2-1)/2, 1/2',lead==[R(-4),4*(u*u-v*v),4*(n*n-one),R(4)] and all(max(e[0] for e,_ in f.terms())<=
    # tt block: (F_1)_11 = 1 + 1/k + ..., (F_1)_13 = O(1/k^2)
    g11=G[0][0]; pr=8*k*(k-h)*(k-h-d); top=lambda f,j:sum((R(
[... 372 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T08:52:52

````
query:
black lens L(n,1) moduli space equations equivalent F_1 = F_1^T symmetry conjecture Lucietti Tomlinson counterexample proof github.io OR Zenodo

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:52:53

````
query:
rational symmetric matrix residue signs definiteness rod structure stationary biaxisymmetric vacuum black holes "rod" Gram matrix positivity theorem single horizon integrability inverse scattering 2026

mode:
standard
````

### TOOL CALL Bash  2026-12-25T08:52:54

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-3471 2>&1 | head -20; python3 -c "import mpmath;print('mpmath',mpmath.__version__)"
````

### TOOL RESULT  2026-12-25T08:52:58

````
Web search results for query: "black lens L(n,1) moduli space equations equivalent F_1 = F_1^T symmetry conjecture Lucietti Tomlinson counterexample proof github.io OR Zenodo"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2012.00381"},{"title":"On the nonexistence of a vacuum black lens","url":"https://ar5iv.labs.arxiv.org/html/2012.00381"},{"title":"On the nonexistence of a vacuum black lens","url":"https://arxiv.org/pdf/2012.00381"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/JHEP02(2021)005"},{"title":"On Quantum Modularity for Geometric 3-Manifolds","url":"https://arxiv.org/pdf/2512.10768"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2108.06199v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2012.00381v1"},{"title":"3d-3d Correspondence Revisited","url":"https://arxiv.org/pdf/1405.3663"},{"title":"Approximating $\\mathrm{SU}(2)$ Chern-Simons theory by finite group gauge theories","url":"https://arxiv.org/pdf/2512.11704"},{"title":"A 3d-3d appetizer","url":"https://arxiv.org/pdf/1503.04809"}]

The search turned up the main paper on this topic, but not the GitHub Pages or Zenodo material you mentioned, and nothing that uses the "F_1 = F_1^T" symmetry-conjecture label.

- **The paper:** Lucietti and Tomlinson, "On the nonexistence of a vacuum black lens" (JHEP 2021). It argues that five-dimensional, asymptotically flat, stationary, biaxisymmetric vacuum black holes with L(n,1) topology and the simplest rod structure do not exist. They solve the moduli space equations analytically for two distinct singly spinning cases and prove that such solutions must be conically singular. For the generic doubly spinning black lens, they numerically solve the moduli space equations and present evidence that these solutions are always conically singular on the inner axis.
- **Symmetries:** The arXiv version lists discrete symmetries of the moduli space equations and balance condition for the doubly spinning case. The authors were unable to solve these equations analytically in general. Their plots suggest the moduli space for unbalanced L(n,1) black lenses is a bounded region in the (j1, j2) plane, somewhat akin to that of the Myers-Perry solution.
- **Sources:** arXiv:2012.00381 (the paper itself), the Springer JHEP record (doi 10.1007/JHEP02(2021)005), and the earlier moduli-space paper by Lucietti and Tomlinson (arXiv:2008.12761), which the search surfaced only as a reference.

I did not find a github.io page, a Zenodo record, or a source that states an F_1 = F_1^T conjecture. If you need those, a follow-up search on the conjecture's name or on the Zenodo/GitHub code release would be the next step.


````

### TOOL RESULT  2026-12-25T08:52:59

````
Web search results for query: "rational symmetric matrix residue signs definiteness rod structure stationary biaxisymmetric vacuum black holes "rod" Gram matrix positivity theorem single horizon integrability inverse scattering 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2411.02096v2"},{"title":"The Geometry and Topology of Stationary Multi-Axisymmetric Vacuum Black Holes in Higher Dimensions","url":"https://arxiv.org/pdf/2203.08325"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2008.12761v2"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10440871"},{"title":"Asymptotically Locally Euclidean/Kaluza-Klein Stationary Vacuum Black Holes in 5 Dimensions","url":"https://arxiv.org/pdf/1802.02457"},{"title":"par.nsf.gov","url":"https://par.nsf.gov//servlets/purl/10105936"},{"title":"Stationary Vacuum Black Holes in 5 Dimensions","url":"https://arxiv.org/pdf/1711.05229"},{"title":"Stationary Vacuum Black Holes in 5 Dimensions","url":"https://ar5iv.labs.arxiv.org/html/1711.05229"},{"title":"On the Structure of Stationary and Axisymmetric Metrics","url":"https://arxiv.org/pdf/hep-th/0508208"},{"title":"Rod-structure classification of gravitational instantons with U(1)xU(1) isometry","url":"https://arxiv.org/pdf/1004.2750"}]

The search didn't turn up a 2026 paper on the specific claim in your query (residue signs, definiteness, or a Gram-matrix positivity theorem for single-horizon rod structures). The results cover the surrounding framework, though.

- **Rod structure basics:** A rod structure is a pair of coprime integers attached to each axis rod, and the Killing field combination it defines vanishes along that rod. A horizon rod has rod structure (0,0). Horizon rods are assigned the rod structure (0,0). The rod structure is not unique in terms of the information that it encodes, although this type of uniqueness is valid when the rod structure is viewed as an element of RP^1.
- **Matrix link:** In the bi-axisymmetric 5D case, the rod structure can be read as a vector lying in the kernel of a matrix F at an axis rod. The rod structure may be interpreted as a vector (m_l, n_l)^t lying in the (1-dimensional) kernel of the matrix F at an axis rod Γ_l. This is probably the closest result to the symmetric-matrix and definiteness angle in your query.
- **Integrability and harmonic maps:** The stationary bi-axisymmetric vacuum Einstein equations reduce to solving harmonic map equations, with target space SL(3,R)/SO(3) in 5D.
- **Uniqueness/moduli work:** Lucietti and Tomlinson study the classification of asymptotically flat, stationary, vacuum black hole spacetimes via integrability, and their moduli-space paper is a good place to look for the single-horizon case.
- **Recent work:** Tod's review of twistor constructions for stationary axisymmetric vacuum metrics was revised on 19 Feb 2026. It is a review, not a new theorem.

I'd check arXiv directly for 2025–2026 preprints on "rod structure" with "Gram matrix" or "residue" terms, since the search index didn't surface them.


````

### TOOL RESULT  2026-12-25T08:53:00

````
Fri Dec 25 08:52:59 UTC 2026
0 issue(s) name PC-3471
mpmath 1.4.1
````

## ASSISTANT  2026-12-25T08:53:09

The searches found nothing new and no issue names the problem. I'll add the `b=0`-safe residue identity to the checker, rename one label to match the proof, and rerun. The write-up files come next.

### TOOL CALL Bash  2026-12-25T08:53:14

````
command:
cd /WORK; cat > scripts/fixver.py <<'E'
import sys
f=sys.argv[1]; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
rep("""at(N[2],h)==-4*De)
""","""at(N[2],h)==-4*De)
    note(1,'numerator of w_4 at z_3 minus 4bqu is divisible by d+nq (used on the exceptional branch, any b)',at(N[3],h+d)==4*b*q*u+4*(d+n*q)*(d+one-b*v))
""")
rep("beta = -8 D^2 W^3 w b/(B^2 n u^3), b = w t(t-De)","beta = -8 D^2 W^3 w th/(B^2 n u^3), th = w t(t-De)")
rep("exceptional branch: admissible iff n^2 > 27/4, never symmetric","exceptional branch: admissible points iff |n| >= 3, never symmetric")
open(f,'w').write(s)
E
python3 -I scripts/fixver.py out/verify.py
sed -n '1,200p' out/src/multirod.py | grep -n "CASES\|argv" | head
(cd out && time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c FAILED check_output.txt; grep "CLAIM\|time\|w_4 at z_3\|rotating\|solutions of" check_output.txt | cut -c1-200)
# large independent run of part (ii) test from the problem definitions is in runs
tail -7 out/runs/multirod_11.log | cut -c1-200; ls out
sed -n '1,30p' dl/recheck/commits.json 2>/dev/null | cut -c1-200 | head -5; ls dl/recheck | head
````

### TOOL RESULT  2026-12-25T08:53:30

````
75:CASES=[({2:(2,1)},1,3),({2:(1,1),3:(2,1)},1,4),({1:(1,1),3:(2,1)},2,4),({1:(1,2),2:(1,1),4:(3,1)},3,5),({2:(0,1),3:(1,-1)},1,4),({1:(1,2),2:(1,1)},3,4)]
78:    for ci,(vecs,c,N) in enumerate(CASES):
79:        R=Rods(vecs,c,N); adm=viol=0; worst=np.inf; tlim=t0+secs*(ci+1)/len(CASES); starts=0
102:if __name__=='__main__': sys.exit(1 if main(int(sys.argv[1]),float(sys.argv[2])) else 0)

real	0m16.031s
user	0m15.920s
sys	0m0.096s
exit 0
0
   [1] numerator of w_4 at z_3 minus 4bqu is divisible by d+nq (used on the exceptional branch, any b)              ok
   [2] 340 rotating symmetric points, (rods,horizon) in [(4, 2), (5, 2), (5, 3), (5, 4), (6, 4)], no sign violation (float test, smallest scaled w 0.26) ok
   [5] |n|<=2: 300 admissible solutions of the four equations found by a float search, asymmetric ones: 0           ok
CLAIM 1: PASS  four equations versus symmetry: exact identities
CLAIM 2: PASS  whole-rod signs when F_1 is symmetric (one horizon, any rod list)
CLAIM 3: PASS  whole-rod signs on the exceptional branch
CLAIM 4: PASS  exceptional branch: admissible points iff |n| >= 3, never symmetric
CLAIM 5: PASS  part (i) true for |n|<=2, false for every |n|>=3 even with the full signature conditions
time 16 s
rods 4 horizon 2 axis vectors {2: (2, 1)} static starts 17 admissible rotating points 972 sign violations 0 smallest (1+|k|)*signed w 0.0859
rods 5 horizon 2 axis vectors {2: (1, 1), 3: (2, 1)} static starts 9 admissible rotating points 501 sign violations 0 smallest (1+|k|)*signed w 0.0808
rods 5 horizon 3 axis vectors {1: (1, 1), 3: (2, 1)} static starts 11 admissible rotating points 602 sign violations 0 smallest (1+|k|)*signed w 0.0996
rods 6 horizon 4 axis vectors {1: (1, 2), 2: (1, 1), 4: (3, 1)} static starts 2 admissible rotating points 107 sign violations 0 smallest (1+|k|)*signed w 0.493
rods 5 horizon 2 axis vectors {2: (0, 1), 3: (1, -1)} static starts 10 admissible rotating points 491 sign violations 0 smallest (1+|k|)*signed w 0.145
rods 5 horizon 4 axis vectors {1: (1, 2), 2: (1, 1)} static starts 9 admissible rotating points 505 sign violations 0 smallest (1+|k|)*signed w 0.145
certificates.json
check_output.txt
log.md
proof.md
runs
sources.md
src
verify.py
[{"sha":"4c665cd4dcad3f48fccb4186841bcd5d05996775","node_id":"C_kwDOV-SsXdoAKDRjNjY1Y2Q0ZGNhZDNmNDhmY2NiNDE4Njg0MWJjZDVkMDU5OTY3NzU","commit":{"author":{"name":"James Brofos","email":"james.a.brofos.1
commits.json
main.tgz
x
````

## ASSISTANT  2026-12-25T08:53:34

Checker passes: exit 0, 0 failed lines, 16 s. Now the README, `summary.json`, log and sources.

### TOOL CALL Bash  2026-12-25T08:54:07

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 2012.00381 --grep "unable to prove" | cut -c1-900
cat > out/README.md <<'E'
# PC-3471: the L(n,1) black lens moduli equations and the rod signature

## Result

The setting is the unbalanced $L(n,1)$ black lens of arXiv:2012.00381, Section 2.1, with positive rod lengths and the six residue sign conditions.

* **Part (i), equivalence.** Symmetry of $F_1$ always implies the four equations. The converse is true for $|n|\le 2$ and false for every $|n|\ge 3$. The failure set is exactly one explicit branch, $d+nq=0$, $u(u-np)=1$, $h+pA=0$. No admissible point of this branch has symmetric $F_1$. The converse stays false for every $|n|\ge3$ under the full signature conditions on whole rods.
* **Part (ii), signs.** The length and residue conditions with the four equations imply $w_1,w_3,w_4>0$ and $w_2<0$ on the whole open rods. This holds for every integer $n$, on both branches.

So the conjecture is false as stated because of (i), its sign half (ii) is a theorem, and the exact repair of (i) is known: add the requirement that the point is not on the branch above.

## Claims

1. Exact relation between the four equations and symmetry. Symmetry implies the equations. If $h,d>0$ and $\Delta\ne0$, the equations imply symmetry or the exceptional branch. (`proof.md` Section 1, exact identities in `verify.py`.)
2. If $F_1$ is symmetric, the residue signs imply all signs on the whole rods. This is proved for every finite rod list with exactly one horizon and mass coefficient $\ge0$. (`proof.md` Section 2. The proof is by hand. The program tests it on 36 exact static points and 340 rotating points with 4 to 6 rods in floating point.)
3. On the exceptional branch the residue signs also imply all signs on the whole rods. (`proof.md` Section 3, exact identities in `verify.py`.)
4. The exceptional branch has admissible points if and only if $|n|\ge3$, and $F_1$ is never symmetric at them. (`proof.md` Section 4, exact identities in `verify.py`.)
5. Exact rational counterexamples to the converse of (i) with the full signature, for $n=3,-3,4,5,50$. For $|n|\le2$ a float search finds 300 admissible solutions and all are symmetric.

Example for $n=3$: $(a,b,u,v,d,p,q)=(19487/20000,\,-13/10000,\,39/40,\,-2479/4680,\,34937/1600000,\,-79/4680,\,-34937/4800000)$.

## How to reproduce

`cd out && python3 -I verify.py` (about 20 seconds, one core, Python 3 with sympy and numpy). The output of a run is in `check_output.txt`. The file `certificates.json` holds the cofactors for claim 1.

Two more programs are optional. `python3 -I src/multirod.py SEED SECONDS` is a longer float test of claim 2 (logs in `runs/`). `python3 -I src/independent_check.py` evaluates the formulas of the problem entry with 60 digits and shares no code with `verify.py`.

## Closest earlier result and what is new

J. Brofos (github.com/JamesBrofos/5d-vacuum-black-holes, notes/exceptions-nonzero.md, November 2026) already published an exact $n=3$ point with the four equations, the six residue signs and $F_1\neq F_1^T$. That note also has the exceptional branch, the chart used here, the absence of admissible points for $|n|=1,2$ and an admissible family for $|n|\ge3$. So the bare failure of (i) is not new. That repository lists the interior signs and the equivalence as open. The direction from symmetry to the equations for finite rods was stated in arXiv:2008.12761.

New here:
* the exact theorem behind (i), namely that nothing except this branch breaks the equivalence, and that no admissible point on it is symmetric,
* the complete proof of (ii), on both branches,
* a sign theorem for every rod list with one horizon,
* counterexamples to (i) that satisfy the full signature conditions, for every $|n|\ge3$.

The idea to pair rows that belong to different rods comes from notes/general-index-form.md in the same repository, where it serves another purpose.

## What stays open

Nothing in the stated question. Outside it: rod lists with several horizons, and the analogue of claim 1 for other rod lists. Conical balance is not discussed.
E
cat > scripts/mkres.py <<'E'
import json,sys
r=dict(
[setup field],claim="full solution",
title="L(n,1) lens: signs always follow from residues, but four equations force symmetry only for |n|<=2",
open_part="Both parts of the question: (i) whether symmetry of F_1 is equivalent to the four moduli equations under the length and residue conditions, and (ii) whether these conditions fix the signs of w_1,...,w_4 on the whole open rods.",
builds_on="None",
result="Part (ii) is true for every integer $n$: positive rod lengths, the six residue signs and the four equations imply $w_1,w_3,w_4>0$ and $w_2<0$ on the whole open rods. Part (i) is true for $|n|\\le 2$ and false for every $|n|\\ge 3$. Symmetry of $F_1$ always implies the four equations. Conversely, a solution of the four equations with $h,d>0$ and $\\Delta\\ne 0$ has symmetric $F_1$ unless it lies on the single branch $d+nq=0$, $u(u-np)=1$, $h+pA=0$. This branch has admissible points exactly for $|n|\\ge 3$, and $F_1$ is not symmetric at any of them. They satisfy even the full signature conditions, so the equivalence also fails in that stronger form. The sign statement for symmetric $F_1$ is proved for every finite rod list with exactly one horizon and nonnegative mass coefficient. The bare failure of (i) at $n=3$ was already public (J. Brofos, November 2026), and the new parts are the exact description of the failure set, the whole-rod signs on both branches, and the counterexamples with full signature for all $|n|\\ge 3$.",
checker_note="verify.py checks the polynomial identities, the certificates and the counterexamples in exact rational arithmetic, with negative controls, in about 20 seconds. The sign theorem for symmetric F_1 is proved by hand in proof.md, and the program tests it on exact static points and on floating point rotating points with 4 to 6 rods.",
sources=[
"J. Lucietti, F. Tomlinson, arXiv:2012.00381, https://arxiv.org/abs/2012.00381, Section 2.1: matrices, four equations, residue conditions, the conjecture and the statement that it is unproved",
"J. Lucietti, F. Tomlinson, arXiv:2008.12761, https://arxiv.org/abs/2008.12761, Conjectures 1 and 2, the remarks around them and the signature conditions: general setting and the direction from symmetry to the equations for finite rods",
"J. Brofos, 5d-vacuum-black-holes, https://github.com/JamesBrofos/5d-vacuum-black-holes, notes/exceptions-nonzero.md, notes/residues.md, notes/general-index-form.md, notes/general-horizon-form.md: exceptional branch, its chart, the n=3 point, list of open points, pairing of rows",
"F. Tomlinson, PhD thesis, University of Edinburgh, https://era.ed.ac.uk/server/api/core/bitstreams/[id]/content, Conjectures 1 and 2: the equivalence is not shown for the lens",
"arXiv:2510.02093, https://arxiv.org/abs/2510.02093, abstract and discussion: singly rotating black lens, does not address the question",
"arXiv:2612.14969, https://arxiv.org/abs/2612.14969, Sections V.3 and V.4: monodromy matrix from rod data, does not address the question"],
software="Python 3.12.9, sympy 1.14.0, numpy 2.3.4, mpmath 1.4.1",
notes=[
"Method: linear relations between the seven coefficients of F_1-F_1^T modulo the four equations, then rank one residues, sum rules at infinity and the Cauchy-Schwarz inequality for the signs, and an inertia argument for the horizon rod",
"Hypotheses: h>0, d>0 and the six residue signs of the entry. The sign theorem for general rod lists needs exactly one horizon, symmetric F_1 and a nonnegative mass coefficient (it equals 1 for the lens)",
"Closest earlier result: J. Brofos, notes/exceptions-nonzero.md (November 2026), has the exceptional branch, its chart, an exact n=3 point with the six endpoint signs, no admissible points for |n|=1,2 and a family for |n|>=3",
"New beyond it: proof that this branch is the only failure of the equivalence and is never symmetric at admissible points, part (ii) on both branches, the sign theorem for any rod list with one horizon, counterexamples with the full signature",
"Outside the question and open: several horizons, and the exact equivalence for other rod lists. Conical balance is not discussed"],
[setup field])
assert len(r['title'])<=110,len(r['title'])
t=json.dumps(r); assert ';' not in t and '\\\\,' not in t
json.dump(r,open(sys.argv[1],'w'),indent=1); print(len(r['title']))
E
python3 -I scripts/mkres.py out/summary.json
N=$(date -u); cat >> out/log.md <<E
- Session of Fri Dec 25 2026, started 08:24:52 UTC, entries below written at $N. Exact relations between the seven coefficients of the defect found by a 40-digit fit and then proved with polynomial cofactors. Adding the coefficient beta to a Groebner basis blew up and was dropped.
- Same session. First guess for the sum rule on the symmetric branch was wrong (factor 1-H). The correct factor is 1-2H, because the 1/k coefficient of (F_1)_11 is 1. With it the signs on all axis rods follow from the Cauchy-Schwarz inequality.
- Same session. Extended the sign theorem to any rod list with one horizon. The first sampler for five and six rods found no admissible point and was stopped. The second one starts from static points and walks along the solution set. No sign violation in 18 runs.
- Same session. Exceptional branch: signs on all four rods proved, no admissible point for n^2 <= 27/4, explicit family for every |n| >= 3, asymmetry at every admissible point.
- Same session. Public issue search at 08:46:17 and 08:52:59 UTC: no issue names this problem. The Brofos repository is unchanged since 29 November 2026. Five web searches found no other result on the question.
- $N Independent 60-digit check from the formulas of the entry passed. Added the residue identity for w_4 at z_3 that covers b=0. Final checker run: all five claims pass in 16 s. Wrote the proof, the report files and the result file.
E
cat >> out/sources.md <<'E'

# Sources opened on 2026-12-25 (main session)
- https://github.com/JamesBrofos/5d-vacuum-black-holes (main branch downloaded again, last commit 4c665cd4). Files notes/exceptions-nonzero.md (exceptional branch, chart, n=3 point), notes/residues.md (interior signs and equivalence listed as open), notes/general-index-form.md (pairing of rows of different rods), notes/general-horizon-form.md (another horizon form, not used).
- https://arxiv.org/abs/2012.00381 (Section 2.1 read again). Definitions, conjecture, statement that it is unproved.
- https://arxiv.org/abs/2008.12761 (general rod structures, signature conditions, conjectures and remarks). Setting of the sign theorem.
- https://arxiv.org/abs/2511.05353 (abstract and keyword search). Nothing on the question.
- https://arxiv.org/abs/2604.05696 (abstract and keyword search). Nothing on the question.
- Web searches (five, the last two at the end of the session, also for personal pages, github.io and Zenodo). No other result on the equivalence or on interior signs.
E
rm -rf out/src/__pycache__; grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json | cut -c1-160 | head; grep -rn "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes\.md\|list_issues\.py\|[setup file]\|notes_review\.md\|read_paper\.py" out | head; grep -rn "user" out | head -5; ls -R out; du -sh out
````

### TOOL RESULT  2026-12-25T08:54:07

````
283: Given a solution to ( 17 ) with $F_{a}$ replaced with $F_{a}^{T}$ for all $a\neq R$ and the inequalities ( 38 ), ( 27 ) and ( 28 ), then (i) the moduli space equations ( 24 ) are equivalent to ( 34 ), ( 35 ) (with the rest of the moduli fixed by ( 31 ), ( 33 )), and (ii) the signature conditions ( 2
97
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
independent_check.log
multirod_11.log
multirod_12.log
multirod_13.log

out/src:
independent_check.py
multirod.py
132K	out
````

### TOOL CALL Bash  2026-12-25T08:54:15

````
command:
cd /WORK; sed -n '/^\*\*Lemma 2/,/^(d) Put/p' out/proof.md | cut -c1-500; echo ======; sed -n '/^\*\*Admissible points for every/,$p' out/proof.md; tail -7 out/log.md | cut -c1-130; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(len(d),d['setup field'],d['claim'])"; ls wait.json job.done 2>&1 | head -3; pgrep -u $USER -f "multirod.py|independent_check.py|verify.py" | wc -l
echo "- write-up complete, all deliverables in out/, verdict [setup value]" >> notes.md
````

### TOOL RESULT  2026-12-25T08:54:15

````
**Lemma 2.** (a) $\det P_j=1$, and $P_j$, $P_j^{-1}$ have no pole except a simple one at $z_j$, with residue of rank at most one. (b) $\det F_1=-1$.
(c) For $a<b$, as $k\to\infty$, $P_a\cdots P_{b-1}=X_a(z_a,k)^{-1}\,(I+O(1/k))\,X_b(z_{b-1},k)$.
(d) $(F_1)_{11}=1+\mu/k+O(k^{-2})$ for a real $\mu$. If $F_1$ is symmetric then $(F_{N+1})_{11}=1-\mu/k+O(k^{-2})$.
(e) Every $w_a$ tends to 0 as $k\to\infty$. Symmetry of $F_1$ is not needed for this.

*Proof.* Note $X_a=-I+L_a\binom{c_a}{2(k-z)+1}s_a$, $\det X_a=2(k-z)$, and
$$X_a(z,k)^{-1}=L_a\begin{pmatrix}-I_2&c_a/(2(k-z))\\0&1/(2(k-z))\end{pmatrix}L_a^{-1},\qquad s_aX_a(z,k)^{-1}=\frac{s_a}{2(k-z)} . \tag{3}$$
(a) Both determinants in $P_j$ are $2(k-z_j)$, so they cancel. By (3), $X_a(z,k)^{-1}$ has a simple pole at $k=z$ with residue $\frac12L_a\binom{c_a}{1}s_a$, which has rank one. The other factor of $P_j$, and of $P_j^{-1}$, is a polynomial in $k$. So the residue is a product of a rank one matrix and another matrix, and it has rank at most one.
(b) $\det F_1=\det(-C^{-1})=-\det C=-1$, where $\det C=1$.
(c) In the product, the factors with equal rod index combine to $X_j(z_{j-1},k)X_j(z_j,k)^{-1}$ for $a<j<b$. By (3) this is
$$L_j\begin{pmatrix}I_2&(c_j(z_{j-1})-c_j(z_j))/(2(k-z_j))\\0&(k-z_{j-1})/(k-z_j)\end{pmatrix}L_j^{-1}=I+O(1/k).$$
(d) Put $P=P_1\cdots P_N$. For an axis rod $X_ae_1=-e_1$. As $C^{-1}e_1=-e_1$, we have $(F_1)_{11}=e_1^TPe_1$. By (c) and (3), $e_1^TX_1(z_1)^{-1}=(-1,0,O(1/k))$, so $(F_1)_{11}=(-1,0,O(1/k))(I+O(1/k))(-e_1)=1+O(1/k)$. This is rational in $k$, so $\mu$ exists.
======
**Admissible points for every $n^2>27/4$.** Integers with this property have $n^2\ge9$. Take
$$u=\tfrac{39}{40},\qquad e=\tfrac25,\qquad D=\tfrac1{100n^2}. \tag{14}$$
All parameters are then rational numbers. Write $n^2=9+r$. The quantities $h$, $d$ and the six residues (with the required sign) are quotients of two polynomials in $r$ with all coefficients of one sign and nonzero constant terms. The checker expands them exactly. So all of them are positive for all $r\ge0$. For $n=3$ the point is
$$(a,b,u,v,d,p,q)=\Big(\tfrac{19487}{20000},-\tfrac{13}{10000},\tfrac{39}{40},-\tfrac{2479}{4680},\tfrac{34937}{1600000},-\tfrac{79}{4680},-\tfrac{34937}{4800000}\Big),\quad h=\tfrac{71021}{1440000}.$$

**$F_1$ is never symmetric there.** On the chart the coefficient $\beta$ of Section 1 is
$$\beta=-\frac{8D^2W^3w}{B^2nu^3}\,\theta,\qquad \theta=wt(t-De)+De(1-e)\,[\,t(1-w)+we\,],\qquad t=1-e-U .$$
By (11), $t>e>De>0$. So $\theta>0$, $\beta\ne0$, and $F_1\neq F_1^T$ at every admissible point of (X). $\square$

## 5. Remarks

1. The exact replacement of the conjectured equivalence is this. For admissible data, $F_1=F_1^T$ if and only if the four equations hold and (X) fails. This combines Theorem 1 with the last part of Theorem 4.
2. Points on (X) are not black hole solutions, because the integrability condition $F_1=F_1^T$ fails there. They are counterexamples to the algebraic statement. The four equations alone therefore do not guarantee a vacuum solution for $|n|\ge3$, and symmetry of $F_1$ has to be imposed separately.
3. The full signature version of the conjecture is not true either for $|n|\ge3$, by Theorem 3 and Theorem 4.
4. Conical balance is not used anywhere, and nothing is claimed about it. Several horizons are not covered by Theorem 2. The place where the proof uses a single horizon is the use of (6) and (7), where only one residue of positive sign occurs.
- Fri Dec 25 08:14:44 UTC 2026 Prior-work search. The disproof of the equivalence is already public: a repository by J. Brofos (27
- Session of Fri Dec 25 2026, started 08:24:52 UTC, entries below written at Fri Dec 25 08:54:07 UTC 2026. Exact relations between
- Same session. First guess for the sum rule on the symmetric branch was wrong (factor 1-H). The correct factor is 1-2H, because t
- Same session. Extended the sign theorem to any rod list with one horizon. The first sampler for five and six rods found no admis
- Same 
[... 527 more characters cut ...]
````

## ASSISTANT  2026-12-25T08:54:18

Done.

## USER  2026-12-25T12:21:00

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T12:21:03

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md | head -150; ls -la --time-sort=yes . out 2>/dev/null | head -40 || ls -lat . out | head -40
````

### TOOL RESULT  2026-12-25T12:21:03

````
Fri Dec 25 12:21:03 UTC 2026
  63 1729 9837 notes_review.md
[setup line removed]
Closest earlier result: J. Brofos, github.com/JamesBrofos/5d-vacuum-black-holes, tag research-record, notes/exceptions-nonzero.md (November 2026): exceptional fiber, exact n=3 point with the four equations and six residue signs and F_1 not symmetric, no admissible fiber points for |n|=1,2, a family for |n|>=3. The same repository lists the equivalence and the interior signs as open (notes/residues.md, lines 142 to 143).
[setup line removed]

# Review report, PC-3471

## Does it settle the whole question?

The question in the problem entry has two parts.

1. "Under these length and residue assumptions, prove or disprove that the rational identity F_1 = F_1^T is equivalent to the four equations."
   Settled. Theorem 1(a): symmetry implies the four equations, with no sign condition. Theorem 1(b) with Theorem 4: the four equations imply symmetry when |n| <= 2, and fail to imply it for every |n| >= 3. So the equivalence is disproved as stated, and the exact failure set is given (branch (X): d+nq=0, u(u-np)=1, h+pA=0).
2. "Also determine whether the length and residue conditions together with these four equations imply w_i > 0 throughout each open axis rod and w_2 < 0 throughout the open horizon rod."
   Settled, answer yes. Theorem 2 covers solutions with symmetric F_1, Theorem 3 covers branch (X), and Theorem 1(b) shows there is nothing else.

Narrowing check. The integer n is arbitrary (n = 0 is included: branch (X) is empty there). The parameters are real, only h > 0, d > 0 and the six residue signs are assumed. The extra hypothesis "Delta != 0" in Theorem 1(b) is not a narrowing. I checked by hand that Delta = 0 with the four equations and d > 0 forces B_0 = A = 0, then nh = B_0 - uA = 0, so n = 0, and then Delta = h^2 > 0, a contradiction. The basis is the one of the entry (the rescaled basis is shown to be equivalent, and my own code works in the original basis with sqrt 2). Conical balance is left aside, as the entry allows. "Full solution" is the right claim type.

## What I checked and how

All my code is in `ref/` and shares nothing with the submission. `ref/lens.py` builds F_1..F_4 and w_1..w_4 literally from the problem entry, in the original basis, with exact arithmetic in Q(sqrt 2).

1. Statement. Same matrices, same residue conventions, same four equations as the entry. I compared the entry with arXiv:2012.00381, end of Section 2.1. The conjecture there has the same two parts and the authors say they could not prove it.

2. Proof, read line by line.
   - Theorem 1. Case analysis rechecked by hand (identity uA + nh = B_0, both cases m != 0 and m = 0). Lemma 1 tested with my evaluator: at 25 random rational points the top coefficient of Y_12 equals -16 E_1, the top coefficient of Y_13 equals 8 E_2, and Y has only the seven stated coefficients. Items 2 and 3 hold at 15 points with E_1 = 0. The six certificates of item 4 hold exactly at 12 points each, with my own Y and my own parser for the cofactor strings.
   - Theorem 2. Every step of Lemma 2, Lemma 3 and Steps 1 to 3 rechecked by hand: the asymptotics of the products, the rank one residues and their signs under transport, the values tau_j = 0 right of the horizon and tau_c = -1/H, the sum rules (6) and (7), the Cauchy-Schwarz step (8), the mirrored argument, and the inertia argument for the horizon rod. I found no gap. The mass coefficient mu = 1 for the lens is confirmed exactly at 25 random points. Identity (7) predicts 2 res(w_2 at z_2) <= 1/2 for symmetric admissible data. My samples confirm it (the largest value is 0.500000 to six places in the main run and 1/2 - 2.4e-11 in a second, shorter run).
   - Theorem 3. Hand steps rechecked (g'(0) > 0, the three partial fraction arguments, Lambda(0) and Lambda(1
[... 5890 more characters cut ...]
````

## ASSISTANT  2026-12-25T12:21:42

All six points are reasonable. First I'll look at the public note the reviewer says I missed, and at what changed in `proof.md`.

### TOOL CALL Bash  2026-12-25T12:21:44

````
command:
cd /WORK; ls -la --time-style=full-iso out | cut -c30-120; ls ref 2>/dev/null; F=$(find dl -name "inverse-symmetry-lower-gauges.md"); echo "$F"; f=$(echo "$F"|head -1); wc "$f"; cut -c1-900 "$f" | head -120; D=$(dirname $(dirname "$f")); grep -rn "inverse-symmetry-lower" "$D" --include=*.md | cut -c1-400 | head
````

### TOOL RESULT  2026-12-25T12:21:44

````
096 2026-12-25 08:54:07.176571272 +0000 .
096 2026-12-25 12:20:59.918347114 +0000 ..
964 2026-12-25 08:54:07.152571008 +0000 README.md
950 2026-12-25 08:41:12.012033728 +0000 certificates.json
822 2026-12-25 08:53:30.584169107 +0000 check_output.txt
473 2026-12-25 08:54:07.184571361 +0000 log.md
589 2026-12-25 08:52:52.051745565 +0000 proof.md
234 2026-12-25 08:54:07.176571272 +0000 summary.json
096 2026-12-25 08:48:35.856927734 +0000 runs
206 2026-12-25 08:54:07.184571361 +0000 sources.md
096 2026-12-25 08:54:07.196571492 +0000 src
358 2026-12-25 08:53:14.591993331 +0000 verify.py
dl/rr/t/notes/inverse-symmetry-lower-gauges.md
  28  625 4423 dl/rr/t/notes/inverse-symmetry-lower-gauges.md
# Recovering spectral symmetry from the finite lower gauges

**Hand argument for review.** In the mass-normalized LT transfer system let all finite rod lengths be positive, let each finite rod have zero lower potential, and impose the normalized exterior potentials from (207), (212)–(214). Rods can lie on either side of the single horizon. No balance or signature condition is needed for this lemma. In doubled spectral coordinate \(y\), the following conditions are equivalent.

* The unadapted product \(C Q(y)\) is symmetric at every non-node.
* The residue of the native matrix at the lower end of every finite rod has zero entries in its last row against its first two columns. These are the two undivided lower-gauge equations per finite rod, including the horizon.

Here \(C=\mathrm{diag}(-1,1,-1)\), \(Q=\prod_{i=0}^{k-1} P_i\) and \(P_i=X_i^{-1} X_{i+1}\) is the transition at the node \(z_i\). Translate \(z_0=0\), denote \(z_{k-1}=Z\). All statements refer to the original matrices in LT (106), (119), (143)–(147). [Transfer normalization and collected factors](general-corner-products.md)

**Transfer to the lower native frame.** Put \(N=Q^{-1}C\), the inverse of \(CQ\). At the node \(z_i\) write \(Q=U P_i V\), so \(U,V\) and their inverses are analytic and invertible there. Let \(S=L_{i+1}^{-1}\) take the unadapted rows to the lower rod's own frame. The entire native rational matrix of that rod is
\[
           F_{i+1}=-S V N V^T S^T .
\]
Indeed \(VQ^{-1}=P_i^{-1}U^{-1}\), giving the native expression on the right of the junction. Thus its lower residue is symmetric exactly when the residue of \(N\) there is symmetric. At the pole of \(X_{i+1}^{-1}\) the image, in its native frame, is spanned by \((f_0^{i+1,-},f_1^{i+1,-},1)^T\). At a *finite* rod its lower potential is zero, so this residue has only its last row possibly nonzero. Its symmetry is precisely vanishing of the two unevaluated lower equations. This also proves necessity directly and permits a zero residue.

**The right semi-infinite rod.** The preceding test covers every pole except \(Z\). To recover the final pole, let \(D=\sum_j B_j\) over finite rods with \(B_j\) as in the collected-transfer formula. Put \(b=f_0^L=D_{02},\ c=f_1^L=D_{12},\ a=f_0^R=-D_{01},\ e=f_1^R=-D_{21}\). The exterior expansion is
\[
 N=\begin{pmatrix}-1&a/(y-Z)&0\\0&1/(y-Z)&0\\0&e/(y-Z)&-1\end{pmatrix}
    \left[I-D/y+O(y^{-2})\right]
    \begin{pmatrix}1&0&-b\\0&-1&-c\\0&0&-y\end{pmatrix}.
\]
The center factor is the reverse product of \(I-B_j/(y-x_j)\) at the lower nodes \(x_j\). The only growing entry is diagonal. The constant off-diagonal part vanishes because \(b=D_{02}\). The coefficients of \(y^{-1}\) in \(N_{01},N_{10},N_{12},N_{21}\) are respectively \(-D_{01}-a,0,D_{12}-c,-D_{21}-e\), all zero. The coefficient in the 02 skew entry can be nonzero off shell. All poles are simple by distinctness of the junctions.

Suppose the finite lower gauges vanish. The skew matrix \(N-N^T\) therefore has zero polynomial part and at most one simple pole. Its 01 and 12 entries have zero coefficient at infinity and thus vanish identically. The last residue has image contained in the line spanned by \((a,1,e)^T\) in the unadapted exterior basis, since the final leftmost factor is \(X_R^{-1}\). Write it as \((a,1,e)^T u
[... 5058 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:45

````
command:
cd /WORK; sed -n 1,75p out/proof.md
````

### TOOL RESULT  2026-12-25T12:21:45

````
# The moduli equations and the rod signature of the unbalanced L(n,1) black lens

## 0. Setting and results

Notation is that of the problem entry (from arXiv:2012.00381, Section 2.1). The integer is $n$, the real parameters are $(a,b,u,v,d,p,q)$, $h=1-ua-vb$, the endpoints are $z_1=0$, $z_2=h$, $z_3=h+d$, and
$$A=b+na,\quad B_0=n+b(u-nv),\quad T=u-np,$$
$$\Delta=(1-ua)(1-a(u-nv))-Ap+[2nd-ub+(n^2-1)q]B_0 .$$
The four equations are $E_1=E_2=E_3=E_4=0$ with
$$E_1=a-u+ub(v-p)-(d+nq)T,\qquad E_2=b+p-(1-ua)(v-p)+qT,$$
$$E_3=p\Delta-d(A-B_0T),\qquad E_4=q\Delta+B_0d^2 .$$
"Residue conditions" are the six signs in the entry: $w_1$ at $z_1$ negative, $w_2$ at $z_1$ negative, $w_2$ at $z_2$ positive, $w_3$ at $z_2$ positive, $w_3$ at $z_3$ negative, $w_4$ at $z_3$ positive. "Admissible" means $h>0$, $d>0$ and the residue conditions. "Full signature" means $w_1,w_3,w_4>0$ and $w_2<0$ on the whole open rods.

**Theorem 1 (exact form of part (i)).**
(a) If $F_1=F_1^T$ then $E_1=E_2=E_3=E_4=0$. No sign condition is needed.
(b) Suppose $h>0$, $d>0$, $\Delta\neq0$ and $E_1=E_2=E_3=E_4=0$. Then either $F_1=F_1^T$, or $n\ne0$ and
$$d+nq=0,\qquad u(u-np)=1,\qquad h+pA=0. \tag{X}$$

The residue of $w_3$ at $z_2$ is $\Delta/(2hd)$, so $\Delta>0$ for admissible data.

**Theorem 2 (signs, symmetric case, any rod list with one horizon).** If $F_1=F_1^T$, the residue conditions hold and the mass coefficient is not negative, then the full signature conditions hold. This is proved for every finite list of rods with exactly one horizon rod and arbitrary axis vectors (precise statement in Section 2). For the lens the mass coefficient equals 1.

**Theorem 3 (signs, branch (X)).** Admissible solutions of the four equations on branch (X) satisfy the full signature conditions.

**Theorem 4 (where branch (X) lives).** Branch (X) has no admissible point when $n^2\le27/4$, and it has admissible points for every integer $n$ with $n^2>27/4$. For integers the condition is $|n|\ge3$. At every admissible point of it $F_1\neq F_1^T$.

**Corollary 5 (answer).**
Part (i). Under the length and residue conditions, symmetry of $F_1$ always implies the four equations. The converse is true for $|n|\le2$ and false for every $|n|\ge3$. It stays false for every $|n|\ge3$ when the residue conditions are replaced by the full signature conditions.
Part (ii). The length and residue conditions with the four equations imply $w_1,w_3,w_4>0$ and $w_2<0$ on the whole open rods, for every integer $n$, whether or not $F_1$ is symmetric.

*Proof of the corollary.* Theorem 1(b) splits admissible solutions into the symmetric ones and those on (X). Part (ii) is Theorem 2 with Theorem 3. Part (i) is Theorem 1(a) with Theorem 4, and the last sentence of (i) uses Theorem 3. $\square$

**What was known before.** An exact $n=3$ point that satisfies the four equations and the six residue signs with $F_1\ne F_1^T$ is public (J. Brofos, repository 5d-vacuum-black-holes, notes/exceptions-nonzero.md, November 2026). The same note describes branch (X), gives the rational chart used in Section 3, excludes admissible points on it for $|n|=1,2$ and gives a family for $|n|\ge3$. That note checks endpoint residues only, and the notes of that repository list the interior signs and the equivalence as open. New here are Theorem 1, Theorem 2, Theorem 3, the statement that no admissible point of (X) is symmetric, the counterexamples with the full signature, and one short proof of the range $n^2>27/4$ for all $n$. The idea to study pairings of rows attached to different rods comes from another note there (notes/general-index-form.md), where it is used to bound the horizon index.

**Convenient basis.** Put $S=\mathrm{diag}(\sqrt2,1,1)$ and $\hat F_1=SF_1S$. This removes every $\sqrt2$ from the formulas. It replaces $C^{-1}$ by $\mathrm{diag}(-2,1,-1)$, the columns by $2(x,y)$, $w_2$ by $2w_2$, and it does not change symmetry. The checker verifies this exactly.

## 1. Proof of Theorem 1

Let $Y=8k(k-z_2)(k-z_3)(\ha
[... 3548 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:45

````
command:
cd /WORK; sed -n 76,175p out/proof.md; tail -12 out/log.md | cut -c1-200
````

### TOOL RESULT  2026-12-25T12:21:45

````
The lens is the case $N=3$, $c=2$. The matrices $L_1,\dots,L_4$ of the entry satisfy the assumptions. For any other list an axis rod with vector $(m_1,m_2)$ has $s_a=(0,m_1,m_2)$, with the convention that the lens rod $D$ of vector $(n,1)$ has $s_3=(0,n,1)$.

**Mass coefficient.** Lemma 2(d) shows $(F_1)_{11}=1+\mu/k+O(k^{-2})$ for a real number $\mu$, which we call the mass coefficient. For the lens the checker verifies $\mu=1$ as an exact identity for all parameters. This is the mass normalization $M=3\pi/4$ of the entry. So the hypothesis $\mu\ge0$ below holds automatically for the lens.

**Theorem 2.** If $F_1=F_1^T$, $\mu\ge0$ and the residue conditions hold, then $w_a>0$ on every open axis rod and $w_c<0$ on the open horizon rod.

**Lemma 2.** (a) $\det P_j=1$, and $P_j$, $P_j^{-1}$ have no pole except a simple one at $z_j$, with residue of rank at most one. (b) $\det F_1=-1$.
(c) For $a<b$, as $k\to\infty$, $P_a\cdots P_{b-1}=X_a(z_a,k)^{-1}\,(I+O(1/k))\,X_b(z_{b-1},k)$.
(d) $(F_1)_{11}=1+\mu/k+O(k^{-2})$ for a real $\mu$. If $F_1$ is symmetric then $(F_{N+1})_{11}=1-\mu/k+O(k^{-2})$.
(e) Every $w_a$ tends to 0 as $k\to\infty$. Symmetry of $F_1$ is not needed for this.

*Proof.* Note $X_a=-I+L_a\binom{c_a}{2(k-z)+1}s_a$, $\det X_a=2(k-z)$, and
$$X_a(z,k)^{-1}=L_a\begin{pmatrix}-I_2&c_a/(2(k-z))\\0&1/(2(k-z))\end{pmatrix}L_a^{-1},\qquad s_aX_a(z,k)^{-1}=\frac{s_a}{2(k-z)} . \tag{3}$$
(a) Both determinants in $P_j$ are $2(k-z_j)$, so they cancel. By (3), $X_a(z,k)^{-1}$ has a simple pole at $k=z$ with residue $\frac12L_a\binom{c_a}{1}s_a$, which has rank one. The other factor of $P_j$, and of $P_j^{-1}$, is a polynomial in $k$. So the residue is a product of a rank one matrix and another matrix, and it has rank at most one.
(b) $\det F_1=\det(-C^{-1})=-\det C=-1$, where $\det C=1$.
(c) In the product, the factors with equal rod index combine to $X_j(z_{j-1},k)X_j(z_j,k)^{-1}$ for $a<j<b$. By (3) this is
$$L_j\begin{pmatrix}I_2&(c_j(z_{j-1})-c_j(z_j))/(2(k-z_j))\\0&(k-z_{j-1})/(k-z_j)\end{pmatrix}L_j^{-1}=I+O(1/k).$$
(d) Put $P=P_1\cdots P_N$. For an axis rod $X_ae_1=-e_1$. As $C^{-1}e_1=-e_1$, we have $(F_1)_{11}=e_1^TPe_1$. By (c) and (3), $e_1^TX_1(z_1)^{-1}=(-1,0,O(1/k))$, so $(F_1)_{11}=(-1,0,O(1/k))(I+O(1/k))(-e_1)=1+O(1/k)$. This is rational in $k$, so $\mu$ exists.

Now let $F_1$ be symmetric. We have $F_{N+1}=-P^{-1}C^{-1}$, so $(F_{N+1})_{11}=(P^{-1})_{11}$, and
$$1=P_{11}(P^{-1})_{11}+P_{12}(P^{-1})_{21}+P_{13}(P^{-1})_{31}.$$
By (c), $P^{-1}e_1=X_{N+1}(z_N)^{-1}(I+O(1/k))X_1(z_1)e_1=-X_{N+1}(z_N)^{-1}(I+O(1/k))e_1$. The matrix $X_{N+1}^{-1}$ is bounded and maps $e_1$ to $-e_1$. So $(P^{-1})_{21}$ and $(P^{-1})_{31}$ are $O(1/k)$. Since $s_{N+1}e_3=0$ we have $X_{N+1}e_3=-e_3$, and $P_{13}=-(-1,0,O(1/k))(I+O(1/k))e_3=O(1/k)$. In the same way $P_{21}=O(1/k)$. Symmetry of $F_1^T=-PC^{-1}$ gives $P_{12}=-P_{21}=O(1/k)$. So $(P^{-1})_{11}=(1+O(k^{-2}))/(1+\mu/k+O(k^{-2}))$, which proves the claim.
(e) Put $\ell_a=s_a(P_1\cdots P_{a-1})^{-1}$. For $a>1$, by (c) and (3), $\ell_a=\frac{1}{2(k-z_{a-1})}s_a(I+O(1/k))X_1(z_1,k)$. In $X_1$ only the third column grows, linearly. So $\ell_a=(O(1/k),O(1/k),O(1))$. This also holds for $\ell_1=e_3^T$. Similarly, for $a\le N$, $r_a=s_aP_a\cdots P_N=\frac{1}{2(k-z_a)}s_a(I+O(1/k))X_{N+1}(z_N,k)$, where only the second column of $X_{N+1}$ grows. So $r_a=(O(1/k),O(1),O(1/k))$, and this also holds for $r_{N+1}=s_{N+1}$. As $w_a=-\ell_aC^{-1}r_a^T$, we get $w_a=O(1/k)$. $\square$

From now on let $F_1$ be symmetric. Then every $F_a$ is symmetric, because
$$F_{a}=(P_b\cdots P_{a-1})^{-1}F_b\,(P_b\cdots P_{a-1})^{-T}\qquad(b<a). \tag{4}$$

**Lemma 3 (signs of all residues).** Let rod $a$ be an axis rod. The residue of $w_a$ at $z_j$ is
* $\ge0$ if $j\le a-1$ and rod $j+1$ is an axis rod, and $\le0$ if rod $j+1$ is the horizon,
* $\le0$ if $j\ge a$ and rod $j$ is an axis rod, and $\ge0$ if rod $j$ is the horizon.

*Proof.* The product $(P_1\cdots P_{j})^{-1}$ in $F_{j+1}$ has only the p
[... 11620 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:22:07

````
command:
cd /WORK; cat > scripts/t40.py <<'E'
import sys,importlib.util
sp=importlib.util.spec_from_file_location('v',sys.argv[1]+'/verify.py'); V=importlib.util.module_from_spec(sp); sp.loader.exec_module(V)
from fractions import Fraction as Fr
from sympy import ring,QQ,factor
one=Fr(1)
# native residues, generic ring version, with pieces copied from the definitions (rescaled basis)
def pieces(one,x):
    a,b,u,v,d,p,q,n=x; o=one-one; h=one-u*a-v*b; z=[o,h,h+d]; mm=V.mm
    I=[[one,o,o],[o,one,o],[o,o,one]]; L4=[[one,o,o],[o,o,one],[o,one,o]]; us,vs=u,v
    L=[I,[[-us,-vs,one],[one,o,o],[o,one,o]],[[one,o,o],[o,one,o],[o,-n,one]],L4]
    Li=[I,[[o,one,o],[o,o,one],[one,us,vs]],[[one,o,o],[o,one,o],[o,n,one]],L4]
    B=lambda X,Y:(2*X,2*Y)
    c={(0,0):B(v-p,-v*a-q),(0,1):(o,o),(1,1):B(a,b),(1,2):(o,o),(2,2):B(p,q),(2,3):B(-u+n*p,u*b-n*d-n*n*q)}
    X=lambda i,j,k:mm(mm(L[i],[[-one,o,c[j,i][0]],[o,-one,c[j,i][1]],[o,o,2*(k-z[j])]]),Li[i])
    Xi=lambda i,j,k:mm(mm(L[i],[[-2*(k-z[j]),o,c[j,i][0]],[o,-2*(k-z[j]),c[j,i][1]],[o,o,one]]),Li[i])  # times 2(k-z_j)
    P=lambda j,k:mm(Xi(j,j,k),X(j+1,j,k)); PI=lambda j,k:mm(Xi(j+1,j,k),X(j,j,k))
    return L,Li,z,P,PI,mm,h
def F(i,x,one,k):  # numerator of F_{i+1}: factor prod 2(k-z_j)
    L,Li,z,P,PI,mm,h=pieces(one,x); o=one-one
    M=[[one,o,o],[o,one,o],[o,o,one]]
    for j in range(i-1,-1,-1): M=mm(M,PI(j,k))
    R=[[one,o,o],[o,one,o],[o,o,one]]
    for j in range(i,3): R=mm(R,P(j,k))
    Ci=[-2*one,one,-one]
    return [[-sum((M[r][m]*Ci[m]*R[s][m] for m in range(1,3)),M[r][0]*Ci[0]*R[s][0]) for s in range(3)] for r in range(3)]
def native(i,x,one,k):
    L,Li,z,P,PI,mm,h=pieces(one,x); return mm(mm(Li[i],F(i,x,one,k)),V.tr(Li[i]))
R,a,b,u,v,d,p,q,n=ring('a,b,u,v,d,p,q,n',QQ); x=[a,b,u,v,d,p,q,n]; o=R(1)
z=pieces(o,x)[2]
H=native(1,x,o,z[0]); D=native(2,x,o,z[1])
E,A,B0,T,De=V.eqs(o,x)
g=[H[2][0],H[2][1],D[2][0],D[2][1]]
print('col residues upper part H,D zero:',[H[i][j]==0 for i in (0,1) for j in range(3)],[D[i][j]==0 for i in (0,1) for j in range(3)])
for nm,t in zip(('H1','H2','D1','D2'),g): print(nm,len(t),[t.div(e)[1]==0 for e in E], [ (t+c*e)==0 for e in E for c in (8,-8,4,-4)].index(True) if any((t+c*e)==0 for e in E for c in (8,-8,4,-4)) else None)
X3=V.chart_point(Fr(39,40),3,Fr(2,5),Fr(1,900))
def ev(t,y): return sum((Fr(c.numerator,c.denominator)*__import__('math').prod([yy**e for yy,e in zip(y,m)]) for m,c in t.terms()),Fr(0))
print('at n=3 point:',[float(ev(t,X3)) for t in g])
E
python3 -I scripts/t40.py $PWD/out; f=dl/rr/t; ls $f | head -20; sed -n 184,188p $f/RESULTS.md | cut -c1-700; grep -n "210\|asympt" -i $f/notes/problem.md $f/notes/residues.md | cut -c1-250 | head; sed -n 138,146p $f/notes/residues.md | cut -c1-600
````

### TOOL RESULT  2026-12-25T12:22:08

````
col residues upper part H,D zero: [True, True, True, True, True, True] [True, True, True, True, True, True]
H1 56 [False, False, False, False] None
H2 55 [False, False, False, False] None
D1 24 [False, False, True, False] 8
D2 22 [False, False, False, True] 12
at n=3 point: [0.0005864543134693167, -3.482689983385194e-05, 0.0, 0.0]
AGENTS.md
README.md
REPORT-2026-11-28-bubbles.md
REPORT-2026-11-28-general.md
REPORT-2026-11-28-overnight.md
REPORT-2026-11-28-rings.md
REPORT-2026-11-28-split.md
REPORT-2026-11-28-two-spin.md
REPORT-2026-11-28.md
RESULTS.md
STATE.md
briefs
check.sh
classification-summary.pdf
classification-summary.tex
data
lake-manifest.json
lakefile.toml
lean
lean-toolchain
| The exterior determinant plus all opposite angular pole weights is at most one; for an empty left list equality holds. On an admissible split diagram it satisfies T+1/q<1 for the terminal upper residue magnitude q. | [Native exterior estimate](lean/BlackLens/RingExteriorNative.lean), [terminal theorem](lean/BlackLens/RingExteriorTerminal.lean), [ring saturation and controls](notes/ring-interior-split.md) | Lean, provisional: awaiting user review; reviewed proof, exact family and multi-axis checks |
| On arbitrary native frames an admissible signed index-zero diagram with one finite axis on each side cannot be fully balanced. A primitive signed native witness realizes both nonzero balance sums at positive lengths. | [General-system theorem](lean/BlackLens/SplitRingNative.lean), [witness](lean/BlackLens/SplitRingNativeWitness.lean), [frame and residue argument](notes/split-native-bridge.md) | Lean, provisional: awaiting user review; independently reviewed and checked exactly on changes of complement and generator signs |
| With the canonical finite lower gauges, distinct nodes and the four normalized exterior jumps, imposing only the finite lower-potential equations suffices for symmetry of the full spectral product at every non-node, for arbitrary rod lists. | [Inverse residue proof](notes/inverse-symmetry-lower-gauges.md), [native checks](scripts/ring_inverse_gauge_check.py) | Independently reviewed hand proof, exact on- and off-shell controls |
| The distance-weighted sum of the two exterior time measures is \(1-h\). Two balanced smooth exterior corners on opposite sides imply \(h<1/20\) and \(d+e<(1-h)/(2\sqrt h)\) at arbitrary index and interior balance. Consequently every fully balanced admissible ring with at least two finite axes has \(h<1/16\). | [Proof and control cases](notes/ring-time-budget.md), [exact identities](scripts/ring_time_budget.py) | Reviewed hand proof and exact native arithmetic; full Lean horizon-bound proof in progress |
| The multiscale survey of the surviving one-sided six- and seven-rod patterns monitored 76,084 evaluations. Four separated roots of the square gauge equations on fixed slices certify full spectral symmetry, the required open-rod signatures and nonzero ordinary gaps. | [Coverage, native solver and Arb interval proofs](notes/ring-multiscale-search.md), [gauge implication](notes/inverse-symmetry-lower-gauges.md) | Numerical survey; interval-certified unbalanced roots, independent replays |
dl/rr/t/notes/problem.md:7:Consider five-dimensional, asymptotically flat, stationary vacuum spacetimes with a nondegenerate horizon and two commuting axial Killing fields. Their orbit space is a half-plane whose boundary splits into intervals called
dl/rr/t/notes/residues.md:136:before (24) gives the same asymptotic and endpoint equations. Positive
(19)–(20). In particular \(D=2hd\,r_D^->0\), so clearing the denominator
in (27) preserves that equation. Equations (31)–(36) give \(C=0\) as a
necessary consequence of smoothness on the axis and at its corner.
These implications suffice to use the algebraic system as an obstruction.
Equivalence of (26)–(27) to full symmetry, and sufficiency of the sign
conditions for the interior signature, remain the conjectures following
(30).

## Exact checks against §3
````

### TOOL CALL Bash  2026-12-25T12:22:52

````
command:
cd /WORK; cat > scripts/t41.py <<'E'
import sys,importlib.util,time
sys.argv=[sys.argv[0],sys.argv[1]]
src=open('scripts/t40.py').read().split("R,a,b,u,v")[0]; exec(src)
t0=time.time()
R,k,a,b,u,v,d,p,q,n=ring('k,a,b,u,v,d,p,q,n',QQ); x=[a,b,u,v,d,p,q,n]; o=R(1)
N,G,z=V.build(o,x,k); L,Li,_,P,PI,mm,h=pieces(o,x); G4=F(3,x,o,k); LL=h+d
at=lambda f,s:f.compose(k,s) if f else f
deg=lambda f:max([e[0] for e,_ in f.terms()],default=-1)
co=lambda f,j:sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==j),R(0))
zs=[R(0),h,h+d]
for nm,M in (('F1',G),('F4',G4)):
    for j in range(3):
        Z=[[at(f,zs[j]) for f in r] for r in M]
        ok=all(Z[r][s]*Z[r2][s2]==Z[r][s2]*Z[r2][s] for r in range(3) for r2 in range(r) for s in range(3) for s2 in range(s))
        print(nm,'rank one at z',j+1,ok,round(time.time()-t0,1),flush=True)
print('G11(z3)=0',at(G[0][0],zs[2])==0,'G13(z3)=0',at(G[0][2],zs[2])==0,'deg G13,G31',deg(G[0][2]),deg(G[2][0]))
print('F4: deg 21,12',deg(G4[1][0]),deg(G4[0][1]),'w4=F4_22',G4[1][1]==N[3])
Y=[[G[i][j]-G[j][i] for j in range(3)] for i in range(3)]; Y4=[[G4[i][j]-G4[j][i] for j in range(3)] for i in range(3)]
l=mm([Li[1][2]],PI(0,k))[0]; r=mm(mm([Li[1][2]],P(1,k)),P(2,k))[0]
D1=sum((at(l[i],h)*at(Y[i][0],h) for i in range(3)),R(0)); D2=sum((at(r[i],R(0))*at(Y4[i][0],R(0)) for i in range(3)),R(0))
lhs=at(N[1],h)*at(G[0][0],h)-64*h**2*d**2; print('horizon right',lhs==4*d*D1,lhs==-4*d*D1)
lhs=at(N[1],R(0))*at(G4[0][0],R(0))-64*h**2*LL**2; print('horizon left',lhs==2*D2,lhs==-2*D2)
pr=8*k*(k-h)*(k-h-d); t=G4[0][0]-2*pr
print('F4_11 k^3',co(t,3)==0,'k^2',co(t,2).as_expr() if len(co(t,2))<40 else len(co(t,2)))
E1=V.eqs(o,x)[0][0]; dd=co(t,2)+16; print('multiple of E1:',dd.div(E1)[1]==0,dd.div(E1)[0].as_expr() if dd.div(E1)[1]==0 else '', time.time()-t0)
E
timeout 110 python3 -I scripts/t41.py $PWD/out
grep -n "frac\|/" dl/rr/t/notes/exceptions-nonzero.md | grep -n "19\|a=\|(a,b" | cut -c1-500 | head -12
````

### TOOL RESULT  2026-12-25T12:22:52

````
F1 rank one at z 1 True 0.0
F1 rank one at z 2 True 0.0
F1 rank one at z 3 True 0.0
F4 rank one at z 1 True 0.0
F4 rank one at z 2 True 0.0
F4 rank one at z 3 True 0.0
G11(z3)=0 True G13(z3)=0 True deg G13,G31 1 1
F4: deg 21,12 1 1 w4=F4_22 True
horizon right True False
horizon left True False
F4_11 k^3 True k^2 -16
multiple of E1: True 0 0.03751373291015625
2:7:Fix $n\ne0$. Define $s=n^2$, $w=\omega_1$, $a=w-n f_0^D$, $f=n f_0^D$, $b=n(\omega_2-f_0^D)$, $k=j_2/n$, $U=1+n f_1^D/d$ and $v=D/(sd)$. Define $R=n+j_2(\omega_1-n\omega_2)$ as in (27). Then (27) gives $R/n=v(1-U)$ and $j_1+k=v(w-Ua)$. Equation (25) gives $h=R/n-w(j_1+k)$. By the first equation of (26),
19:65:Fix $w=19/20$, $e=2/5$ and take $v\to1^-$ at fixed $n$. At $v=1$ the rod lengths are $h=39/400$ and $d=39/800$. The two horizon numerators there are
21:68:G(h)=\frac{177957(19s-81)}{2432000000s}.
24:73:$$\left(\frac{1940253}{40000000},-\frac{13}{380},-\frac{646751}{40000000},
25:74:\frac{949943}{1000000},-\frac{57}{500000},\frac{19}{20},-\frac{213}{380}\right).$$
````

### TOOL CALL Bash  2026-12-25T12:22:54

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-3471 2>&1 | head; mkdir -p dl/recheck2; curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://api.github.com/repos/JamesBrofos/5d-vacuum-black-holes/commits?per_page=3" -o dl/recheck2/commits.json; python3 -I -c "
import json,sys
for c in json.load(open(sys.argv[1])): print(c['sha'][:8],c['commit']['committer']['date'],c['commit']['message'][:80])" dl/recheck2/commits.json; grep -n -i "signature\|interior\|open rod" dl/rr/t/notes/exceptions-nonzero.md | cut -c1-300 | head; ls ref | head; python3 -I -c "
import json;print(json.load(open('input/problem.json')).get('community_issue'),json.load(open('input/problem.json')).get('proposal_issue'))"
````

### TOOL RESULT  2026-12-25T12:22:56

````
Fri Dec 25 12:22:54 UTC 2026
0 issue(s) name PC-3471
4c665cd4 2026-11-29T11:22:23Z Depict the Myers–Perry horizon with Hopf fibers
eacad288 2026-11-29T10:20:02Z Add the real-transport route to the rod matrices and its analytic notes

Lean no
0d379257 2026-11-29T00:10:31Z Add a background section for non-specialists to the README

Co-Authored-By: Clau
ls: cannot access 'ref': No such file or directory
None None
````

### TOOL CALL Bash  2026-12-25T12:23:05

````
command:
cd /WORK; cat > scripts/t42.py <<'E'
import sys
src=open('scripts/t41.py').read().split("print('G11(z3)")[0]; exec(src)
print('terms at z2:',[[len(at(f,h)) for f in r] for r in G],'G4:',[[len(at(f,h)) for f in r] for r in G4])
Z=[[at(f,R(1)) for f in r] for r in G]; bad=sum(Z[r][s]*Z[r2][s2]!=Z[r][s2]*Z[r2][s] for r in range(3) for r2 in range(r) for s in range(3) for s2 in range(s)); print('minors nonzero at k=1:',bad,'of 9')
Z=[[at(f,h) for f in r] for r in G]; print('zero minors factors',sum(Z[r][s]*Z[r2][s2]==0 for r in range(3) for r2 in range(r) for s in range(3) for s2 in range(s)))
F_=Fr
# order in the note: (p,q?...) test which assignment solves the equations
import itertools
vals=[F_(1940253,40000000),F_(-13,380),F_(-646751,40000000),F_(949943,1000000),F_(-57,500000),F_(19,20),F_(-213,380)]
for perm in itertools.permutations(range(7)):
    y=[vals[i] for i in perm]+[F_(3)]
    if y[4]>0 and not any(V.eqs(F_(1),y)[0]):
        P=V.exact_point(y); print('perm',perm,P['okres'],P['whole'],P['sym'],float(P['h']),float(P['d']),[round(float(t),6) for t in P['res']]); print([str(t) for t in y])
E
sed -n 66,82p dl/rr/t/notes/exceptions-nonzero.md | cut -c1-500
timeout 110 python3 -I scripts/t42.py $PWD/out
````

### TOOL RESULT  2026-12-25T12:23:06

````
$$
G(0)=\frac{1521(1444s-12555)}{462080000s},\qquad
G(h)=\frac{177957(19s-81)}{2432000000s}.
$$
Both are strictly positive for $s\ge9$. Continuity gives an interval of $v<1$ on which both remain positive, $d>0$ and $h>0$. The reconstruction gives the four axis signs throughout this interval, with $r_R^-$ tending to zero. Equation (2) gives the limiting ratio $2$ and the strict lower bound throughout the exceptional fiber. In particular $|n|(|n|+2)/(|n|+1)$ is too large to bound the ratio on the entire admissible set at any $|n|\ge3$.

For $n=3$ and $v=9999/10000$, the physical parameters $(d,f_0^D,f_1^D,j_1,j_2,\omega_1,\omega_2)$ are
$$\left(\frac{1940253}{40000000},-\frac{13}{380},-\frac{646751}{40000000},
\frac{949943}{1000000},-\frac{57}{500000},\frac{19}{20},-\frac{213}{380}\right).$$
The exact ratio is $11693834/5839863$. All six endpoint signs hold.

The [endpoint sampling check](../scripts/check_exceptions_nonzero.py) evaluates the original four moduli equations, both rod lengths, and all six residues at two smaller distances from $v=1$. It uses rational arithmetic and prints the ratio excess to 60 digits. Each sample is admissible. The entries give $C/[d(h+d)]-2$ rounded to nine significant figures.

| $n$ | $1-v=10^{-8}$ | $1-v=10^{-24}$ |
| --- | --- | --- |
| 3 | $2.41162435\times10^{-7}$ | $2.41162393\times10^{-23}$ |
| 10 | $2.48739063\times10^{-6}$ | $2.48738462\times10^{-22}$ |
F1 rank one at z 1 True 0.0
F1 rank one at z 2 True 0.0
F1 rank one at z 3 True 0.0
F4 rank one at z 1 True 0.0
F4 rank one at z 2 True 0.0
F4 rank one at z 3 True 0.0
terms at z2: [[3, 3, 1], [36, 36, 12], [9, 9, 3]] G4: [[6, 9, 29], [2, 3, 10], [8, 12, 40]]
minors nonzero at k=1: 9 of 9
zero minors factors 0
perm (3, 4, 5, 6, 0, 1, 2) True [True, True, True, True] False 0.09749025 0.048506325 [-0.500526, -0.012841, 0.007948, 46.153846, -1.001332, 0.000124]
['949943/1000000', '-57/500000', '19/20', '-213/380', '1940253/40000000', '-13/380', '-646751/40000000', '3']
````

## ASSISTANT  2026-12-25T12:23:12

The identities are real: at the poles no term is zero, and at a non-pole all nine minors are nonzero. The public n=3 point is confirmed to have the full signature. Now I'll update the checker.

### TOOL CALL Bash  2026-12-25T12:23:36

````
command:
cd /WORK; cp out/verify.py scripts/verify_before_review.py; cat > scripts/fixver2.py <<'E'
import sys
f=sys.argv[1]; s=open(f).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
rep("def build(one,x,k,r2=None):","def build(one,x,k,r2=None,extra=None):")
rep("    r2=None: rescaled basis","    extra: a dict that receives L^{-1}, P_j and P_j^{-1} (times 2(k-z_j)) for the additional checks.\n    r2=None: rescaled basis")
rep("    return N,G,z\n","""    if extra is not None: extra.update(Li=Li,P=P,PI=PI,Ci=Ci)
    return N,G,z
def prod(Ms):
    M=Ms[0]
    for A in Ms[1:]: M=mm(M,A)
    return M
def f4(ex):       # 8 prod(k-z_j) F_4, F_4 = -(P_1P_2P_3)^{-1} C^{-1}
    M=prod([ex['PI'][2],ex['PI'][1],ex['PI'][0]]); return [[-M[i][j]*ex['Ci'][j] for j in range(3)] for i in range(3)]
def gauges(one,x):
    \"\"\"last row, first two columns of the residue of the native matrix L^{-1} F L^{-T} at the lower end of rods H and D\"\"\"
    h=one-x[2]*x[0]-x[3]*x[1]; o=one-one; out=[]
    for i,z in ((1,o),(2,h)):
        ex={}; build(one,x,z,None,ex); left=[ex['Li'][i]]+[ex['PI'][j] for j in range(i-1,-1,-1)]; right=[ex['Li'][i]]+[ex['P'][j] for j in range(i,3)]
        l,r=prod(left),prod(right); out+=[-sum((l[2][m]*ex['Ci'][m]*r[c][m] for m in range(1,3)),l[2][0]*ex['Ci'][0]*r[c][0]) for c in (0,1)]
    return out
""")
# claim 1
rep("""(mass coefficient m=1)',top(g11-2*pr,3)==0 and top(g11-2*pr,2)==16)
""","""(mass coefficient m=1)',top(g11-2*pr,3)==0 and top(g11-2*pr,2)==16)
    note(1,'Delta at n=0, b=0 equals (1-ua)^2 (Delta=0 is impossible, proof of Theorem 1(b))',De.compose([(n,R(0)),(b,R(0))])==(one-u*a)**2)
    g=gauges(one,x)
    note(1,'comparison: the two lower-gauge equations of rod D are -8E3=0 and -8E4=0, those of rod H are not multiples of any E_i',
         g[2]==-8*E3 and g[3]==-8*E4 and all(t.div(e)[1]!=0 for t in g[:2] for e in (E1,E2,E3,E4)))
""")
# claim 2
rep("def ident(mr,S,x,m):","""def sumrules(pts):
    \"\"\"exact form of the sum rules in the proof of Theorem 2 for the lens, as polynomial identities in all parameters.
    Every correction term is linear in F_1-F_1^T or F_4-F_4^T, so it vanishes when F_1 is symmetric.\"\"\"
    R,k,a,b,u,v,d,p,q,n=ring('k,a,b,u,v,d,p,q,n',QQ); one=R(1); o=R(0); x=[a,b,u,v,d,p,q,n]; ex={}
    N,G,z=build(one,x,k,None,ex); G4=f4(ex); h=z[1]; L=z[2]; r3=range(3)
    at=lambda f,s:f.compose(k,s) if f else f
    minors=lambda Z:[Z[r][s]*Z[r2][s2]-Z[r][s2]*Z[r2][s] for r in r3 for r2 in range(r) for s in r3 for s2 in range(s)]
    ev=lambda M,s:[[at(t,s) for t in r] for r in M]; deg=lambda f:max(e[0] for e,_ in f.terms())
    co=lambda f,j:sum((R({(0,)+e[1:]:c}) for e,c in f.terms() if e[0]==j),o)
    note(2,'lens, all parameters: the residues of F_1 and F_4 at the three endpoints have rank one (54 minors vanish)',all(t==0 for M in (G,G4) for s in z for t in minors(ev(M,s))))
    note(2,'negative control: at k=1, which is not an endpoint, none of the 9 minors of F_1 vanishes',all(t!=0 for t in minors(ev(G,one))))
    note(2,'lens: (F_1)_11 and (F_1)_13 have no pole at z_3, and (F_1)_13, (F_1)_31, (F_4)_12, (F_4)_21 are O(1/k^2) (rule (6) and its mirror)',
         at(G[0][0],z[2])==0 and at(G[0][2],z[2])==0 and all(deg(t)<=1 for t in (G[0][2],G[2][0],G4[0][1],G4[1][0])))
    pr=8*k*(k-h)*(k-L)
    note(2,'lens: (F_4)_11 = 1 - 1/k + O(1/k^2), so with claim 1 the mass terms in rule (7) and its mirror are exact',co(G4[0][0]-2*pr,3)==0 and co(G4[0][0]-2*pr,2)==-16)
    Li2=[ex['Li'][1][2]]; l=mm(Li2,ex['PI'][0])[0]; r=mm(mm(Li2,ex['P'][1]),ex['P'][2])[0]
    c1=sum((at(l[i],h)*at(G[i][0]-G[0][i],h) for i in r3),o); c4=sum((at(r[i],o)*at(G4[i][0]-G4[0][i],o) for i in r3),o)
    note(2,'lens: res w_2 * res (F_1)_11 at z_2 equals 1/4 plus a term linear in F_1-F_1^T (tau_c = -1/H)',at(N[1],h)*at(G[0][0],h)==64*h**2*d**2+4*d*c1 and c1!=0)
    note(2,'lens: res w_2 * res (F_4)_11 at z_1 equals 1/4 plus a term linear in F_4-F_4^T (mirror)',at(N[1],o)*at(G4[0][0],o)==64*h**2*L**2+2*c4 and c4!=0)
    H=[2*P['res'][2] for P in pts]; Hm=[-2*P['res'][1] for P in pts]
    note(2,'exact static points: H = 2res w_2 at z_2 and H_- = -2res w_2 at z_1 lie in (0,1/2], as rule (7) requires (max %s, %s)'%(max(H),max(Hm)),all(0<t<=Fr(1,2) for t in H+Hm))
def ident(mr,S,x,m):""")
rep("    sys.path.insert(0,os.path.join(HERE,'src')); import multirod as mr","    sumrules(pts)\n    sys.dont_write_bytecode=True; sys.path.insert(0,os.path.join(HERE,'src')); import multirod as mr")
# claim 5
rep("""    # float search for asymmetric""","""        if n==3: g=gauges(Fr(1),x); note(5,'comparison: at this point E1=...=E4=0, but the two lower-gauge equations of the horizon rod fail',g[0]!=0 and g[1]!=0 and g[2]==g[3]==0)
    x=[Fr(949943,1000000),Fr(-57,500000),Fr(19,20),Fr(-213,380),Fr(1940253,40000000),Fr(-13,380),Fr(-646751,40000000),3]; P=exact_point(x)
    note(5,'the public n=3 point of J. Brofos: equations, six residues, F_1 != F_1^T, and it also has the full signature',not any(P['E']) and P['okres'] and not P['sym'] and all(P['whole']))
    # float search for asymmetric""")
rep("rng=np.random.default_rng(11); tot=0; asym=0","rng=np.random.default_rng(11); tot=0; asym=0; Hmax=0.")
rep("            G=np.array(build(1.,y,-1.)[1]); tot+=1;","            Hmax=max(Hmax,n1[1]/q2/8,-n0[1]/q1/8)   # doubled residue of w_2 (N_2 = 16 prod w_2)\n            G=np.array(build(1.,y,-1.)[1]); tot+=1;")
i=s.index("NAMES={1:"); s=s[:i].rstrip('\n')+"\n    note(5,'the same solutions: largest |2res w_2| at z_1 and z_2 is %.9f, at most 1/2 as rule (7) requires (float test)'%Hmax,Hmax<=.5+1e-9)\n\n"+s[i:]
open(f,'w').write(s)
E
python3 -I scripts/fixver2.py out/verify.py
(cd out && (time python3 -I verify.py) > check_output.txt 2> ../runs/ver_time.log; echo exit $?; grep -c FAILED check_output.txt; grep -n "lens\|comparison\|negative\|public\|same solutions\|static\|Delta at\|CLAIM\|time" check_output.txt | cut -c1-210); cat runs/ver_time.log | tail -12; ls out out/src
````

### TOOL RESULT  2026-12-25T12:23:52

````
exit 0
0
12:   [1] negative control: the first certificate fails when beta is dropped                                           ok
17:   [1] Delta at n=0, b=0 equals (1-ua)^2 (Delta=0 is impossible, proof of Theorem 1(b))                             ok
18:   [1] comparison: the two lower-gauge equations of rod D are -8E3=0 and -8E4=0, those of rod H are not multiples of any E_i ok
19:   [2] 36 exact static points (n=0..5): equations, symmetry, residue signs and whole-rod signs                      ok
20:   [2] lens, all parameters: the residues of F_1 and F_4 at the three endpoints have rank one (54 minors vanish)    ok
21:   [2] negative control: at k=1, which is not an endpoint, none of the 9 minors of F_1 vanishes                     ok
22:   [2] lens: (F_1)_11 and (F_1)_13 have no pole at z_3, and (F_1)_13, (F_1)_31, (F_4)_12, (F_4)_21 are O(1/k^2) (rule (6) and its mirror) ok
23:   [2] lens: (F_4)_11 = 1 - 1/k + O(1/k^2), so with claim 1 the mass terms in rule (7) and its mirror are exact     ok
24:   [2] lens: res w_2 * res (F_1)_11 at z_2 equals 1/4 plus a term linear in F_1-F_1^T (tau_c = -1/H)                ok
25:   [2] lens: res w_2 * res (F_4)_11 at z_1 equals 1/4 plus a term linear in F_4-F_4^T (mirror)                      ok
26:   [2] exact static points: H = 2res w_2 at z_2 and H_- = -2res w_2 at z_1 lie in (0,1/2], as rule (7) requires (max 1/2, 1/2) ok
29:   [2] negative control: without the residue conditions the sign test does fail (18 cases)                          ok
41:   [4] lower bound: with y=y_max, Phi/w^2 = (2-e-D)(s-U)+U^2 e/(D(1-e)) + U e^2(1-e)/(1-2e) * (nonnegative slack)   ok
45:   [4] negative control: the same family at n^2=4 violates the sign of w_2 at z2                                    ok
50:   [5] comparison: at this point E1=...=E4=0, but the two lower-gauge equations of the horizon rod fail             ok
55:   [5] the public n=3 point of J. Brofos: equations, six residues, F_1 != F_1^T, and it also has the full signature ok
57:   [5] the same solutions: largest |2res w_2| at z_1 and z_2 is 0.499999916, at most 1/2 as rule (7) requires (float test) ok
58:CLAIM 1: PASS  four equations versus symmetry: exact identities
59:CLAIM 2: PASS  whole-rod signs when F_1 is symmetric (one horizon, any rod list)
60:CLAIM 3: PASS  whole-rod signs on the exceptional branch
61:CLAIM 4: PASS  exceptional branch: admissible points iff |n| >= 3, never symmetric
62:CLAIM 5: PASS  part (i) true for |n|<=2, false for every |n|>=3 even with the full signature conditions
63:time 16 s

real	0m16.116s
user	0m15.992s
sys	0m0.112s
out:
README.md
__pycache__
certificates.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/src:
independent_check.py
multirod.py
````

## ASSISTANT  2026-12-25T12:24:04

Checker passes in 16 s with nine new checks. Now the text fixes in `proof.md`, README, `summary.json`, sources and log.

### TOOL CALL Bash  2026-12-25T12:24:53

````
command:
cd /WORK; rm -r out/__pycache__; cp out/proof.md scripts/proof_before_review.md; cat > scripts/fixtext.py <<'E'
import sys
def edit(f,reps,cuts=()):
    s=open(f).read()
    for a,b in reps:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    for a,b,new in cuts:
        assert s.count(a)==1,(f,s.count(a),a[:70]); i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
    open(f,'w').write(s)
edit('out/proof.md',[
("(b) Suppose $h>0$, $d>0$, $\\Delta\\neq0$ and $E_1=E_2=E_3=E_4=0$.","(b) Suppose $h>0$, $d>0$ and $E_1=E_2=E_3=E_4=0$. No sign condition is needed."),
("The residue of $w_3$ at $z_2$ is $\\Delta/(2hd)$, so $\\Delta>0$ for admissible data.","The proof shows that $\\Delta\\ne0$ follows from the hypotheses of (b). For admissible data even $\\Delta>0$, because the residue of $w_3$ at $z_2$ is $\\Delta/(2hd)$."),
("*Proof of (b).* Since $\\Delta\\ne0$, item 2 gives",r"""*Proof of (b).* First, $\Delta\neq0$. Suppose $\Delta=0$. Then $E_4=0$ reads $B_0d^2=0$, so $B_0=0$, and $E_3=0$ reads $d(A-B_0T)=0$, so $A=0$. Directly from the definitions,
$$uA+nh=u(b+na)+n(1-ua-vb)=n+b(u-nv)=B_0. \tag{2}$$
So $nh=0$, hence $n=0$, and then $b=A-na=0$. With $n=b=0$ we have $B_0=A=0$ and $h=1-ua$, so $\Delta=(1-ua)^2=h^2>0$, a contradiction.

Since $\Delta\ne0$, item 2 gives"""),
("Then $B_0=0$ and $A=B_0T=0$. Directly from the definitions,\n$$uA+nh=u(b+na)+n(1-ua-vb)=n+b(u-nv)=B_0, \\tag{2}$$\nso $nh=0$ and $n=0$.","Then $B_0=0$ and $A=B_0T=0$. By (2), $nh=0$ and $n=0$."),
("with $r_{j+1}(z_j)y'_j=1$. Let $\\tau'_j=e_1^Ty'_j$ and $\\alpha'_{aj}=r_a(z_j)y'_j$ for $j\\le a-1$. By symmetry of $G$,","with $r_{j+1}(z_j)y'_j=1$. Let $\\tau'_j=e_1^Ty'_j$ and $\\alpha'_{aj}=r_a(z_j)y'_j$ for $j\\le a-1$. Directly from the definition of $G$,"),
("The residue of $F_1$ at $z_{c-1}$ is $-\\frac{U_{c-1}}2y_{c-1}y_{c-1}^T$, of rank one and negative.","By Lemma 3 with $a=1$, the residue of $F_1$ at $z_{c-1}$ is $-\\frac{U_{c-1}}2y_{c-1}y_{c-1}^T$, of rank one and negative."),
("The residue of $F_{N+1}$ at $z_{c-1}$ is $-\\frac{H_-}2y'y'^T$ with $y'\\ne0$, of rank one and negative.","By Lemma 3 with $a=N+1$, the residue of $F_{N+1}$ at $z_{c-1}$ is $-\\frac{H_-}2y'y'^T$ with $y'=y'_{c-1}\\ne0$, of rank one and negative."),
("As in Lemma 3 the residue of $F_j$","By Lemma 3 the residue of $F_j$"),
("By Lemma 3 the poles $z_j$ with $j<a$ contribute","By (4a) the poles $z_j$ with $j<a$ contribute"),
("contribute terms $\\ge0$ by Lemma 3. For $c\\le j","contribute terms $\\ge0$ by (4a). For $c\\le j"),
("3. The full signature version of the conjecture is not true either for $|n|\\ge3$, by Theorem 3 and Theorem 4.\n",r"""3. The full signature version of the conjecture is not true either for $|n|\ge3$, by Theorem 3 and Theorem 4. The public $n=3$ point of J. Brofos also has the full signature. That note states the endpoint signs only. The checker verifies the whole-rod signs of this point exactly.
4. *Comparison with the public lower-gauge criterion.* The same repository (notes/inverse-symmetry-lower-gauges.md) proves another exact criterion for symmetry, for arbitrary rod lists with normalized exterior potentials and zero potentials at the lower ends of the finite rods. There, symmetry holds if and only if on every finite rod, the horizon included, two entries of the residue of $L_a^{-1}F_aL_a^{-T}$ at the lower end vanish, namely the entries (3,1) and (3,2). For the lens these are four equations, two for rod $D$ and two for rod $H$. The checker shows that, after clearing denominators, the two for rod $D$ are exactly $-8E_3=0$ and $-8E_4=0$. The two for rod $H$ are different from $E_1=0$ and $E_2=0$. By Lemma 1 the latter are the conditions that the leading coefficients of $Y$ at large $k$ vanish. At the $n=3$ point of Section 4 all four $E_i$ vanish, while both horizon equations fail. So the public criterion repairs the equivalence by replacing two of the four equations. Theorem 1 keeps the four equations of the problem and says exactly when they are not enough. Neither statement contains the other.
"""),
("4. Conical balance is not","5. Conical balance is not"),
],[
("**Lemma 3 (signs of all residues).**","**Step 1. Axis rods left",r"""**Lemma 3 (residues of all $F_a$).** Let $1\le a\le N+1$ and $1\le j\le N$. The rod $a$ may be an axis rod or the horizon. The residue of $F_a$ at $z_j$ is $\rho\,\zeta\zeta^T$ with a real column $\zeta\ne0$ and a real number $\rho\neq0$ of the following sign.
* If $j\le a-1$, then $\rho>0$ when rod $j+1$ is an axis rod, and $\rho<0$ when rod $j+1$ is the horizon.
* If $j\ge a$, then $\rho<0$ when rod $j$ is an axis rod, and $\rho>0$ when rod $j$ is the horizon.

Consequently, for every rod $a$,
$$\mathrm{res}_{z_j}w_a=\rho\,(s_a\zeta)^2\ \text{ is zero or has the sign of }\rho. \tag{4a}$$

*Proof.* Let $j\le a-1$. The product $(P_1\cdots P_{j})^{-1}$ in $F_{j+1}$ has at $z_j$ only the pole of $P_j^{-1}$, and the other factor of $F_{j+1}$ is regular there. So the residue of $F_{j+1}$ at $z_j$ is symmetric of rank at most one. It has the form $\rho\,\eta\eta^T$, and $s_{j+1}(\rho\eta\eta^T)s_{j+1}^T$ is the residue of $w_{j+1}$ at its left endpoint. The residue conditions say that it is not zero and fix its sign. So $\eta\ne0$, and $\rho\neq0$ has that sign. By (4), $F_a=MF_{j+1}M^T$ with $M=(P_{j+1}\cdots P_{a-1})^{-1}$. This $M$ is regular at $z_j$ and has determinant 1. So the residue of $F_a$ at $z_j$ is $\rho\,(M\eta)(M\eta)^T$ with $M\eta\neq0$. For $j\ge a$ the same argument applies to $F_j$, whose only singular factor at $z_j$ is $P_j^T$, with $M=P_a\cdots P_{j-1}$. Finally $w_a=s_aF_as_a^T$ gives (4a). $\square$

"""),
("## 3. Proof of Theorem 3","## 3. Proof of Theorem 3",r"""**Exact check of the sum rules for the lens.** The proof above is by hand. For the lens ($N=3$, $c=2$) its central ingredients are also polynomial identities in all parameters, without any assumption, and the checker expands them exactly.
* The residues of $F_1$ and $F_4$ at $z_1,z_2,z_3$ have rank at most one.
* $(F_1)_{11}$ and $(F_1)_{13}$ have no pole at $z_3$, and $(F_1)_{13}$, $(F_1)_{31}$, $(F_4)_{12}$, $(F_4)_{21}$ are $O(k^{-2})$. This is rule (6) for $a=1$ and its mirror for $a=4$.
* $(F_1)_{11}=1+1/k+O(k^{-2})$ and $(F_4)_{11}=1-1/k+O(k^{-2})$. This is the mass term in rule (7) and its mirror.
* $\mathrm{res}_{z_2}w_2\cdot\mathrm{res}_{z_2}(F_1)_{11}=\frac14+R$ and $\mathrm{res}_{z_1}w_2\cdot\mathrm{res}_{z_1}(F_4)_{11}=\frac14+R'$, where $R$ is linear in the entries of $F_1-F_1^T$ and $R'$ is linear in those of $F_4-F_4^T$. If $F_1$ is symmetric then $R=R'=0$, which is $\tau_c=-1/H$ and its mirror.

For symmetric admissible lens data (7) gives $U_1\tau_1^2=1/H-2$, so $2\,\mathrm{res}_{z_2}w_2=H\le\frac12$, and in the same way $H_-\le\frac12$. The checker confirms both bounds exactly at 36 static points, where equality holds in some cases, and in floating point at 300 further solutions.

"""),
("**What was known before.**","**Convenient basis.**",r"""**What was known before.** All of the following is in the public repository 5d-vacuum-black-holes of J. Brofos (November 2026).
* The note notes/exceptions-nonzero.md has an exact $n=3$ point that satisfies the four equations and the six residue signs with $F_1\ne F_1^T$. So the bare failure of (i) is known. It also has branch (X), the rational chart used in Section 3, and the range: no admissible points on (X) for $|n|=1,2$ and a family for every $|n|\ge3$. It states endpoint signs only. In fact its $n=3$ point also has the full signature (Remark 3).
* The note notes/inverse-symmetry-lower-gauges.md proves a different exact criterion for symmetry, for arbitrary rod lists. It replaces two of the four equations by two horizon equations. Remark 4 compares it with Theorem 1.
* The note notes/residues.md lists the equivalence of the four equations with symmetry and the interior signs as open.

New here are Theorem 1, Theorem 2, Theorem 3, and the statement that no admissible point of (X) is symmetric. Also new is the proof that every admissible point of (X) has the full signature, so that (i) fails in the full signature form for every $|n|\ge3$. The range in Theorem 4 is not new. The proof given here is a single argument for $0<n^2\le27/4$. The idea to study pairings of rows attached to different rods comes from another note there (notes/general-index-form.md), where it is used to bound the horizon index.

"""),
])
edit('out/README.md',[
("So the conjecture is false as stated because of (i), its sign half (ii) is a theorem, and the exact repair of (i) is known: add the requirement that the point is not on the branch above.","So the conjecture is false as stated because of (i), and its sign half (ii) is a theorem. Part (i) becomes true for all $n$ if one adds the requirement that the point is not on the branch above. A different exact repair was already public (see below)."),
("If $h,d>0$ and $\\Delta\\ne0$, the equations imply","If $h,d>0$, the equations imply"),
("The proof is by hand. The program tests it on 36 exact static points and 340 rotating points with 4 to 6 rods in floating point.)","The proof is by hand. For the lens, `verify.py` checks its rank one statements and its sum rules as exact polynomial identities in all parameters. For general rod lists the program only tests the theorem, on 36 exact static lens points and on 340 rotating points with 4 to 6 rods in floating point.)"),
("4. The exceptional branch has admissible points if and only if $|n|\\ge3$, and $F_1$ is never symmetric at them. (","4. The exceptional branch has admissible points if and only if $|n|\\ge3$, and $F_1$ is never symmetric at them. The range is already public (J. Brofos, see below) and is proved again here by one argument. The asymmetry at every admissible point is new. ("),
("For $|n|\\le2$ a float search","The public $n=3$ point has the full signature too, which is checked exactly. For $|n|\\le2$ a float search"),
],[
("J. Brofos (github.com","## What stays open",r"""All of this is in J. Brofos, github.com/JamesBrofos/5d-vacuum-black-holes (November 2026).

* `notes/exceptions-nonzero.md`: an exact $n=3$ point with the four equations, the six residue signs and $F_1\neq F_1^T$. So the bare failure of (i) is not new. The note also has the exceptional branch, the chart used here, the absence of admissible points for $|n|=1,2$ and an admissible family for every $|n|\ge3$. So the range in claim 4 is not new either. The note states endpoint signs only, but its $n=3$ point does have the full signature.
* `notes/inverse-symmetry-lower-gauges.md`: a different exact equivalence, for arbitrary rod lists. $F_1$ is symmetric if and only if two lower-gauge equations hold on every finite rod, the horizon included. For the lens the two equations of rod $D$ are $E_3=0$ and $E_4=0$. The two horizon equations stand in place of $E_1=0$ and $E_2=0$ and are not equivalent to them. At the $n=3$ example above the four $E_i$ vanish and both horizon equations fail. So that note changes two of the four equations, while claim 1 keeps the four equations of the problem and determines exactly when they fail to give symmetry.
* `notes/residues.md` lists the equivalence for the four equations and the interior signs as open.

The direction from symmetry to the equations for finite rods was stated in arXiv:2008.12761.

New here:
* the theorem that nothing except this branch breaks the equivalence of the four equations with symmetry, and that no admissible point on the branch is symmetric,
* the complete proof of (ii), on both branches,
* a sign theorem for every rod list with one horizon,
* the proof that every admissible point of the branch has the full signature, so that (i) fails in the full signature form for every $|n|\ge3$.

The idea to pair rows that belong to different rods comes from `notes/general-index-form.md` in the same repository, where it serves another purpose.

"""),
])
E
python3 -I scripts/fixtext.py
cat > scripts/fixres.py <<'E'
import json,sys
f=sys.argv[1]; r=json.load(open(f))
r['result']="Part (ii) is true for every integer $n$: positive rod lengths, the six residue signs and the four equations imply $w_1,w_3,w_4>0$ and $w_2<0$ on the whole open rods. Part (i) is true for $|n|\\le 2$ and false for every $|n|\\ge 3$. Symmetry of $F_1$ always implies the four equations, and conversely a solution with $h,d>0$ has symmetric $F_1$ unless it lies on the single branch $d+nq=0$, $u(u-np)=1$, $h+pA=0$. This branch has admissible points exactly for $|n|\\ge 3$. At all of them $F_1$ is not symmetric and the full signature conditions hold, so the equivalence also fails in that stronger form. The sign statement for symmetric $F_1$ is proved for every finite rod list with exactly one horizon and nonnegative mass coefficient. The failure of (i) at $n=3$, the branch and its range in $n$ were already public (J. Brofos, November 2026), as was a different exact criterion that replaces two of the four equations by horizon equations. New are the proof that this branch is the only failure and is never symmetric at admissible points, the whole-rod signs on both branches, and the sign theorem for one-horizon rod lists."
r['checker_note']="verify.py checks the polynomial identities, the certificates and the counterexamples in exact rational arithmetic, with negative controls, in about 20 seconds. The sign theorem for symmetric F_1 is proved by hand: its sum rules are checked as exact identities for the lens, and for 4 to 6 rods the theorem is tested in floating point."
r['sources']=[s.replace("notes/residues.md, notes/general-index-form.md","notes/residues.md, notes/inverse-symmetry-lower-gauges.md, notes/general-index-form.md").replace("list of open points, pairing","list of open points, lower-gauge criterion for symmetry, pairing") for s in r['sources']]
assert any('inverse-symmetry' in s for s in r['sources'])
r['notes'][2]="Closest earlier result: J. Brofos (November 2026). notes/exceptions-nonzero.md has the exceptional branch, its chart, an exact n=3 point with the six endpoint signs (it also has the full signature, checked here), no admissible points for |n|=1,2 and a family for |n|>=3"
r['notes'][3]="New beyond it: proof that this branch is the only failure of the equivalence and is never symmetric at admissible points, part (ii) on both branches, the sign theorem for any rod list with one horizon, and the full signature at every admissible point of the branch"
r['notes'].insert(4,"Also public there: notes/inverse-symmetry-lower-gauges.md, symmetry is equivalent to two lower-gauge equations on every finite rod. For the lens the two on rod D are E3=0 and E4=0, the two on the horizon replace E1=0 and E2=0 and fail at the n=3 counterexample. The result here is about the four equations of the problem")
t=json.dumps(r); assert ';' not in t; json.dump(r,open(f,'w'),indent=1)
E
python3 -I scripts/fixres.py out/summary.json
N=$(date -u); cat >> out/log.md <<E
- $N Revision after a review report with six minor points. (1) Added the comparison with the public lower-gauge criterion. Computed exactly that its two equations on rod D are -8E3=0 and -8E4=0, and that its two horizon equations fail at the n=3 counterexample. (2) Stated that the public n=3 point already has the full signature, checked exactly. (3) Removed the hypothesis Delta != 0 from Theorem 1(b) and added the short proof that it follows.
- $N Same revision. (4) Added exact checks of the rank one statements and the sum rules of Theorem 2 for the lens as polynomial identities, and of the bound 2res w_2 <= 1/2. (5) Restated Lemma 3 for every rod and corrected the wording in Step 2. (6) Said in the README that the range in claim 4 is public. No claim changed.
- $N Public issue search at 12:22:54 UTC: no issue names this problem. The Brofos repository still ends at commit 4c665cd4 of 29 November 2026. Checker rerun: all five claims pass in 16 s, exit code 0.
E
cat >> out/sources.md <<'E'

# Sources opened on 2026-12-25 (revision)
- https://github.com/JamesBrofos/5d-vacuum-black-holes, notes/inverse-symmetry-lower-gauges.md and RESULTS.md (line 186). Exact criterion for symmetry by lower-gauge equations on every finite rod, compared in proof.md, Remark 4. Also notes/exceptions-nonzero.md again, for the coordinates of the public n=3 point.
E
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json | head; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|(^|[^/])\bnotes\.md|list_issues\.py|[setup file]|notes_review\.md|user|ref/" out | cut -c1-160 | head
grep -n "Delta\\\\n" out/README.md out/proof.md | cut -c1-140; grep -n "tag{" out/proof.md | grep -o "tag{[^}]*}" | tr '\n' ' '; python3 -I -c "
import json,re;r=json.load(open('out/summary.json'));print(len(r),len(r['title']),len(re.findall(r'\.(?: |$)',r['result'])))"
````

### TOOL RESULT  2026-12-25T12:24:54

````
out/proof.md:18:The proof shows that $\Delta\ne0$ follows from the hypotheses of (b). For admissible data even $\Delta>0$, because the resid
out/proof.md:59:*Proof of (b).* First, $\Delta\neq0$. Suppose $\Delta=0$. Then $E_4=0$ reads $B_0d^2=0$, so $B_0=0$, and $E_3=0$ reads $d(A-
out/proof.md:63:Since $\Delta\ne0$, item 2 gives $E_{34}=0$. So all congruences of item 4 are equalities at our point, and
out/proof.md:69:*Case $m\neq0$.* Then $B_0=0$ and $A=B_0T=0$. By (2), $nh=0$ and $n=0$. Then $b=A=0$. From $E_3=E_4=0$ and $\Delta\ne0$ we g
tag{X} tag{2} tag{1} tag{3} tag{4} tag{4a} tag{5} tag{6} tag{7} tag{8} tag{9a} tag{10} tag{9b} tag{11} tag{12} tag{13} tag{14} 11 97 9
[This command modified 1 file you've previously read: out/proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2026-12-25T12:24:55

````
command:
cd /WORK/out; (python3 -I verify.py > ../runs/ver_final.log 2>&1; echo verify exit $?) & (python3 -I src/independent_check.py > ../runs/indep2.log 2>&1; echo indep exit $?; tail -1 ../runs/indep2.log) & (python3 -I src/multirod.py 14 40 > ../runs/mr14.log 2>&1; echo multirod exit $?; grep -c "sign violations 0 " ../runs/mr14.log) & wait; diff <(grep -v "^time" check_output.txt) <(grep -v "^time" ../runs/ver_final.log) && echo same; ls . src
````

### TOOL RESULT  2026-12-25T12:25:35

````
verify exit 0
[1]   Done                    ( python3 -I verify.py > ../runs/ver_final.log 2>&1; echo verify exit $? )
indep exit 0
ALL OK
[2]-  Done                    ( python3 -I src/independent_check.py > ../runs/indep2.log 2>&1; echo indep exit $?; tail -1 ../runs/indep2.log )
multirod exit 0
6
[3]+  Done                    ( python3 -I src/multirod.py 14 40 > ../runs/mr14.log 2>&1; echo multirod exit $?; grep -c "sign violations 0 " ../runs/mr14.log )
same
.:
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

src:
independent_check.py
multirod.py
````

## ASSISTANT  2026-12-25T12:25:41

Everything reproduces. The result text is now 9 sentences and the limit is 8, so I'll merge two and do a last consistency check.

### TOOL CALL Bash  2026-12-25T12:25:44

````
command:
cd /WORK; python3 -I - out/summary.json <<'E'
import json,re,sys
f=sys.argv[1]; r=json.load(open(f)); a="exactly for $|n|\\ge 3$. At all of them $F_1$ is not symmetric"
assert r['result'].count(a)==1
r['result']=r['result'].replace(a,"exactly for $|n|\\ge 3$, and at all of them $F_1$ is not symmetric")
json.dump(r,open(f,'w'),indent=1)
print(len(re.findall(r'\.(?: |$)',r['result'])),r['setup field'],r['claim'],len(r['title']),'\\\\' in r['result'],'\\,' in r['result'],r['setup field']=='')
E
sed -n '/^\*\*What was known/,/^\*\*Convenient/p' out/proof.md | head -12 | cut -c1-220; tail -4 out/log.md | cut -c1-140; echo "- revision after review report done, all six points fixed" >> notes.md; ls out/__pycache__ out/src/__pycache__ 2>&1 | head -2
````

### TOOL RESULT  2026-12-25T12:25:44

````
8 [setup value] full solution 97 False False True
**What was known before.** All of the following is in the public repository 5d-vacuum-black-holes of J. Brofos (November 2026).
* The note notes/exceptions-nonzero.md has an exact $n=3$ point that satisfies the four equations and the six residue signs with $F_1\ne F_1^T$. So the bare failure of (i) is known. It also has branch (X), the rational c
* The note notes/inverse-symmetry-lower-gauges.md proves a different exact criterion for symmetry, for arbitrary rod lists. It replaces two of the four equations by two horizon equations. Remark 4 compares it with Theore
* The note notes/residues.md lists the equivalence of the four equations with symmetry and the interior signs as open.

New here are Theorem 1, Theorem 2, Theorem 3, and the statement that no admissible point of (X) is symmetric. Also new is the proof that every admissible point of (X) has the full signature, so that (i) fails in the full

**Convenient basis.** Put $S=\mathrm{diag}(\sqrt2,1,1)$ and $\hat F_1=SF_1S$. This removes every $\sqrt2$ from the formulas. It replaces $C^{-1}$ by $\mathrm{diag}(-2,1,-1)$, the columns by $2(x,y)$, $w_2$ by $2w_2$, and
- Fri Dec 25 08:54:07 UTC 2026 Independent 60-digit check from the formulas of the entry passed. Added the residue identity for w_4 at z_3 t
- Fri Dec 25 12:24:53 UTC 2026 Revision after a review report with six minor points. (1) Added the comparison with the public lower-gauge c
- Fri Dec 25 12:24:53 UTC 2026 Same revision. (4) Added exact checks of the rank one statements and the sum rules of Theorem 2 for the lens 
- Fri Dec 25 12:24:53 UTC 2026 Public issue search at 12:22:54 UTC: no issue names this problem. The Brofos repository still ends at commit 
ls: cannot access 'out/__pycache__': No such file or directory
ls: cannot access 'out/src/__pycache__': No such file or directory
````

## ASSISTANT  2026-12-25T12:25:46

Done.
