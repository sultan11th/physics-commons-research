# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4416. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-24T23:56:03 to 2026-12-25T00:18:07.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-24T23:56:03

[Instruction text removed. It starts the work on PC-4416 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-24T23:56:05

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-4416 | head -40

description:
List folder contents and check public issues
````

### TOOL RESULT  2026-12-24T23:56:06

````
Thu Dec 24 23:56:06 UTC 2026
.:
total 128
drwxrwxr-x   6 user user  4096 Dec 24 23:56 .
drwxrwxr-x 482 user user 20480 Dec 24 23:56 ..
-rw-rw-r--   1 user user  6480 Dec 24 23:15 notes_statement.md
-rw-rw-r--   1 user user  3520 Dec 24 23:13 chain.py
drwxrwxr-x   3 user user  4096 Dec 24 23:42 dl
-rw-rw-r--   1 user user  3277 Dec 24 23:14 exc.py
-rw-rw-r--   1 user user  3518 Dec 24 23:13 extra.py
-rw-rw-r--   1 user user   641 Dec 24 23:43 g2check.py
-rw-rw-r--   1 user user  1178 Dec 24 23:45 g2check2.py
-rw-rw-r--   1 user user  3687 Dec 24 23:13 generic.py
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 23:15 out
-rw-rw-r--   1 user user  4625 Dec 24 23:15 notes_plan.md
-rw-rw-r--   1 user user  6800 Dec 24 23:45 notes_literature.md
-rw-rw-r--   1 user user  4639 Dec 24 23:12 probe1.py
drwxrwxr-x   2 user user  4096 Dec 24 23:14 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 6 user user 4096 Dec 24 23:56 ..
-rw-rw-r-- 1 user user    2 Dec 24 22:18 accepted_results.json
-rw-rw-r-- 1 user user 2252 Dec 24 22:18 problem.json
-rw-rw-r-- 1 user user  101 Dec 24 22:18 related_index.md
-rw-rw-r-- 1 user user    2 Dec 24 22:18 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 23:15 .
drwxrwxr-x 6 user user 4096 Dec 24 23:56 ..
-rw-rw-r-- 1 user user 1223 Dec 24 23:45 log.md
-rw-rw-r-- 1 user user 1506 Dec 24 23:45 sources.md
   61   891  4625 notes_plan.md
   71  1191  6480 notes_statement.md
   69  1196  6800 notes_literature.md
  201  3278 17905 total
0 issue(s) name PC-4416
````

### TOOL CALL Bash  2026-12-24T23:56:06

````
command:
cd /WORK; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-24T23:56:06

````
[setup line removed]

## Main target
The answer to the question is NO. Theorem to prove, with g = pi/(k+2):
- For every k >= 8 and every sufficiently large even L, the nonzero couplings (complex or real) with [Q_2,Q_3]=0 are exactly two points of
  the projective plane: Temperley-Lieb [1:1:1] and Fateev-Zamolodchikov (fused XXZ)
  [cot g : cot g + cot 2g : cot g + cot 2g + cot 3g].
- For k = 7 there are exactly three: these two and [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1].
So "exactly three for each k >= 7" fails at k = 8 and at every larger k. It holds only at k = 7.

## What counts as settled
A proof that the solution set at one level k >= 8 does not have three points already settles the question. The target is the full
classification for all k >= 7, with an exact program for the algebra and a written proof of the reduction to a local condition.

## Routes
Route A (preferred).
1. [h_i,h_{i+2}]=0 on path space. The range-4 terms of [Q_2,Q_3] cancel by Jacobi. What remains is the sum over i of
   C_i = [h_i+h_{i+1},[h_i,h_{i+1}]]. Routine.
2. If this sum is zero on the periodic chain for large even L, then C = A x 1 - 1 x A with A in the span of P_1,P_2,P_3. Proof sketch is in
   the brief (matrix elements, a closed-walk argument, then projection with the weights d_a d_c). Routine, but it must be written out.
3. Work in the blocks J = 1/2,...,9/2 of End(V^3). Eliminate A. This leaves 5 cubics for k >= 8 and 4 cubics for k = 7. Done in exact
   arithmetic over Q(t), t = 2cos(g), for k >= 8 (one uniform family). The J = 9/2 block is 1x1 and gives nothing.
4. The cubics times linear forms span 13 of the 15 quartic monomials. Distinct common zeros give independent functionals, so there are at
   most 2 points. Done over Q(t). The only exceptional levels k >= 8 are k = 8 and k = 10, and both are closed by an exact rank modulo a prime.
5. Both points are solutions. TL is known. FZ is known from fusion and is easy to check by substitution over Q(t). Routine.
6. k = 7: the quartic rank is 12, so at most 3 points, and three are known. Exact rank modulo a prime done.
Route B. Settle k = 8 alone in the exact number field, with the finite chains L = 6 and 8 as a direct check. All steps routine.
Route C. Use Bytsko's classification of R-matrices (Prop. 6, generic q). Two gaps: q is a root of unity here, and the question asks about
the commutator and not about an R-matrix. Good as support, not as the proof.

## Probe
- probe1.py (60 digits, local condition): 3 points at k = 7. 2 points at k = 8, 9, 10, 11, 20, 50, complex points included. Control: the
  undeformed limit gives the 4 known SU(2) points.
- chain.py (direct periodic chain, no local reduction): the space of cubic conditions has rank 4 at k = 7 (L = 4,6,8) and rank 5 at k = 8
  (L = 4,6,8), k = 9 (L = 4,6) and k = 12 (L = 6). It contains the local cubics to 1e-15 and has the same rank.
- generic.py: exact elimination over Q(t), rank 13 of 15. exc.py: exact ranks modulo primes, 13 for every k from 8 to 60, 12 at k = 7.
- extra.py: the paper's k = 7 triples (107) and (108) fail as printed and hold after swapping alpha and gamma. Its second test, with a free
  3-site term in Q_3, is void: the choice q_i = -[h_i,h_{i+1}] makes Q_3 = 0. Ignore that part.

## The bar
- arXiv:2605.28946, Sec. 6.6: three points at k = 7, and a footnote that reports three numerically at k = 8 and 9. No proof.
- Bytsko, arXiv:math/0412482, Prop. 6: for generic q and s = 3/2 there are exactly two regular U_q(sl2)-invariant R-matrices, types (19) and
  (20). This is the closest earlier result and it agrees with the two points found here.

## Open statement
arXiv:2605.28946, Sec. 6.6: "We expect three isolated integrable points to be the general situation for spin-3/2 chains of arbitrary k, since
the su(2)_6 case had extra symmetry."

## Risks
- The result contradicts the numerical footnote at k = 8 and 9. The origin of the third point there is unkno
[... 624 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:56:07

````
command:
cd /WORK; head -c 14000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-24T23:56:07

````
# Brief: spin-3/2 SU(2)_k anyonic chains, count of boost solutions (answer: NO)

## Exact statement (from the problem entry)
k >= 7, periodic spin-3/2 chain in unitary SU(2)_k, even L, basis of cyclic fusion paths for fusion with 3/2. P_{j,i} projects the two
external anyons at bond i onto channel j in {0,1,2,3}. h_i = alpha P_{1,i} + beta P_{2,i} + gamma P_{3,i}, Q_2 = sum_i h_i,
Q_3 = sum_i ([h_i,h_{i+1}] + [h_i,h_{i+2}]), periodic indices, zero extra local term. Question: do the nonzero real triples with [Q_2,Q_3]=0
for all sufficiently large even L consist of exactly three isolated points in RP^2 for each k >= 7? TL direction is [1:1:1].

## Result to prove (g = pi/(k+2))
- k >= 8: exactly two points, even over C. TL [1:1:1] and FZ [cot g : cot g+cot 2g : cot g+cot 2g+cot 3g].
- k = 7: exactly three. TL, FZ and [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1] = [1 : 0.80928 : 0.09240].
- FZ values after scaling gamma = 1: k=7 (0.60831, 0.87217), k=8 (0.59408, 0.85976), k=9 (0.58434, 0.85133).

## Reduction to a local condition
1. h_i changes only x_i and reads x_{i-1}, x_{i+1}. So [h_i,h_{i+2}]=0. By Jacobi [h_i,[h_{i+1},h_{i+2}]] + [h_{i+2},[h_i,h_{i+1}]] = 0. Hence
   [Q_2,Q_3] = sum_i C_i, C_i = [h_i+h_{i+1},[h_i,h_{i+1}]], a 3-anyon operator on heights (a,b,c,d) with a and d fixed.
2. Claim: sum_i C_i = 0 for large even L if and only if C = A x 1 - 1 x A, A in span(P_1,P_2,P_3). "If" is telescoping. "Only if":
   - Matrix elements that change two neighbouring heights come from one C_i only, so they vanish.
   - Elements that change one height x_i come from C_i and C_{i-1}. Their sum is zero for all outer heights, so C(a,b->b',c,d) = G(a,b->b',c) for
     all d and C(z,a,b->b',c) = -G(a,b->b',c) for all z.
   - Diagonal part f(a,b,c,d) sums to zero on all long closed walks of even length. The closed-walk (coboundary) lemma gives
     f = u(a,b,c) - u(b,c,d). Check that all needed cycles are reached (use walks of two lengths and strong connectivity).
   - So C = M x 1 - 1 x M for a height operator M. Project M to End(V x V) with the inner product tau(X) = sum_{a,c} d_a d_c tr X_{ac}. From
     sum_d N_{cd} d_d = d_V d_c, the projection commutes with both embeddings M x 1 and 1 x M. C is already in End(V^3), so A = E(M) works.

## Algebra in End(V^3)
- Blocks J (doubled) with channels: 1:{1,2}, 3:{0,1,2,3}, 5:{1,2,3}, 7:{2,3}, 9:{3}. At k = 7 the block 7 is {2} and 9 is absent. At k = 8 the
  block 9 is absent. 1x1 blocks give no condition. So k >= 8 is one uniform family in t = 2cos g.
- h_i = D = diag(couplings), h_{i+1} = F D F, F = F^{3/2,3/2,3/2}_J (real, symmetric, F^2 = 1, from the quantum 6j symbol).
- A rational gauge (entries in Q(t)) is in generic.py: multiply column f by [2f+1] Delta^2 Delta^2.
- Conditions: [D+FDF,[D,FDF]] = D_A - F D_A F. Eliminate the three entries of A. Rank of the A part is 3.
- Cubics left: 5 for k >= 8, 4 for k = 7. Cubics times {alpha,beta,gamma} inside the 15 quartic monomials: rank 13 for k >= 8, rank 12 for
  k = 7. Evaluation functionals at distinct projective points are independent in degree 4 for up to 5 points, so at most 2 and 3 points.

## What was computed (scripts in this folder, logs in runs/)
- probe1.py K ... : 60-digit local condition, Hilbert function and all points. k = 7: 3 points. k = 8,9,10,11,20,50: 2 points. K = 0 is the
  undeformed limit and gives 4 points ([1:1:1], [6/11:9/11:1], [1:0:1], [-1/2:1:-1/2]), as known for SU(2). k = 6 has a line, as in the paper.
- chain.py FOLDER k,L ... : direct periodic chain in floating point on random vectors. Rank of cubic conditions 4 at k = 7 (L = 4,6,8), 5 at
  k = 8 (L = 4,6,8), k = 9 (L = 4,6), k = 12 (L = 6). Same row space as the local cubics to 1e-15. TL and FZ residuals about 1e-15. The
  third k = 7 point has residual about 4e-2 to 9e-2 at the other levels.
- generic.py: exact over Q(t). F^2 = 1 checked. Rank 13. It lists all pivot and denominator factors with their roots in (1.9,2]. Only
  k+2 = 10 and k+2 = 12 are in
[... 2479 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:56:07

````
command:
cd /WORK; head -c 12000 notes_literature.md

description:
Read prior-work search
````

### TOOL RESULT  2026-12-24T23:56:08

````
[setup line removed]
Closest earlier result: Bytsko, arXiv:math/0412482, Prop. 6 (Sec. 3.3): for generic q and spin 3/2 the regular U_q(sl2)-invariant R-matrices are exactly two types (the TL one and the fused XXZ one).

# Verdict in short
- The answer NO, with the count two for every k >= 8, was not found in any source. The only public statement on this count says the opposite
  (arXiv:2605.28946, Sec. 6.6 and its footnote: three points expected for all k, three found numerically at k = 8 and 9). v2 (7 July 2026) still says it. No v3.
- The number two is public for generic q, for R-matrices. Roots of unity, path space, the commutator condition and k = 7 are not covered there.
- The main target is still worth the work. Say in the first lines that it extends Bytsko's list. Do not present "two" as a surprise.
- New finding: the extra k = 7 point is the known G2 R-matrix in disguise. It must be cited. It also explains why k = 7 is special (below).

# Target 1 (main): exactly two solutions for every k >= 8
**Abstract statement.** V is the 4-channel simple object of spin 3/2 in the Temperley-Lieb-Jones category at q = exp(i pi/(k+2)), k >= 8. The
h in End(V x V), modulo 1, with [h_1+h_2,[h_1,h_2]] = A x 1 - 1 x A form exactly two points of the projective plane.

**Found.**
1. math/0412482, Prop. 6 (lines 1168-1217). Generic q means q is not a root of unity (lines 234-235). The proof uses the Yang-Baxter equation, not the
   commutator condition. Sec. 2.4 gives necessary conditions on the first derivatives xi_a that also contain third derivatives of R.
2. arXiv:2607.29660, Theorem 1 (Sec. "Simple criterion for Yang-Baxter integrability"). Reshetikhin condition implies a regular R-matrix, for an ordinary
   tensor-product chain with H diagonalizable for all large L. The text has no treatment of anyon chains or constrained spaces (word search).
3. cond-mat/9406072 (abstract) and arXiv:2504.14315 (abstract, list at lines 568-600): su(2)-invariant case, q = 1. Not the q-deformed case.
4. arXiv:2612.02611 (abstract, headings, word search): fused TL models on fusion categories. It covers existence of the FZ point. No classification found.
5. INSPIRE lists 4 papers that cite 2605.28946: 2612.02611, 2612.07029, 2611.07012, 2612.20911. Abstracts and word searches show no spin-3/2 count.

**How close is it to a corollary?** Items 1 and 2 together suggest the count two for generic q. A reviewer may add "so it holds for all but finitely many k".
That is not a proof as it stands. Item 2 needs H diagonalizable, which is clear for real symmetric h (real q) but not for complex couplings. Without
complex points one cannot pass from generic q to roots of unity. The step to path space is also missing. Even if repaired, it would leave an
unspecified finite set of levels open, and k = 8 and 9 (the levels in the footnote) could be in it.

**Still new.** The count at every root of unity k >= 8, with no exceptions. The commutator condition instead of the Yang-Baxter equation. The
reduction from the periodic path space to the local condition. The correction of a published numerical claim at k = 8 and 9.

# Target 2: exactly three solutions at k = 7
**Abstract statement.** The same with k = 7, where the fifth block shrinks.

**Found.** The three couplings are public: 2605.28946, Sec. 6.6, eqs. (107) and (108) (lines 1079-1108). The paper gives no proof that the list is complete.

**The third point is the G2 R-matrix.**
- arXiv:hep-th/9502039, eq. (1) and the display after it (lines 84-110), gives the U_q(G2) R-matrix on 7 x 7 = 1 + 7 + 14 + 27 with factors [1 +- u], [4 +- u], [6 +- u].
  Up to sign, scale and a constant its Hamiltonian is h_27 = 0, h_14 = cot a, h_7 = cot 4a, h_1 = cot a + cot 6a (my derivation, q = exp(i a)).
- With a = pi/18 and spin 1, 2, 3 <-> 27, 7, 14 it equals [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1] to 7e-40 (g2check2.py). So a closed form is
  [cot a + cot 6a : cot a + cot 6a - cot 4a : cot 6a]. The dimension of V and the braid eigenvalues ag
[... 2799 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:56:11

````
command:
cd /WORK; cat input/problem.json; echo; cat generic.py; cat exc.py; cat out/log.md out/sources.md; ls runs dl dl/*; which python3; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,sympy.__version__,mpmath.__version__)"

description:
Read problem and algebra scripts
````

### TOOL RESULT  2026-12-24T23:56:12

````
{
 "id": "PC-004416",
 "no": 4416,
 "title": "Three difference-form boost solutions for spin-3/2 SU(2)ₖ anyonic chains",
 "summary": "Are there exactly three special interaction choices that satisfy a certain exact-solvability test in a family of chains of exotic particles?",
 "statement": "For an integer $k\\ge7$, form the periodic spin-$3/2$ anyon chain in the unitary $\\mathrm{SU}(2)_k$ category, with even length $L$. Its basis consists of cyclic fusion paths for fusion with $3/2$. Let $P_{j,i}$ project the adjacent external anyons at bond $i$ onto the channel $j\\in\\{0,1,2,3\\}$. Modulo an additive constant take the translated densities $h_i=\\alpha P_{1,i}+\\beta P_{2,i}+\\gamma P_{3,i}$ and $Q_2=\\sum_i h_i$. On the constrained fusion space take the difference-form boost charge $Q_3=\\sum_i\\big([h_i,h_{i+1}]+[h_i,h_{i+2}]\\big)$, with periodic indices and zero extra local term. Do the nonzero real coupling triples satisfying $[Q_2,Q_3]=0$ for all sufficiently large even $L$ consist of exactly three isolated points in $\\mathbb{RP}^2$ for each $k\\ge7$? The Temperley–Lieb direction is $[1:1:1]$. Sec. 6.6 reports two additional directions at $k=7$ and numerical evidence for the same count at $k=8,9$.",
 "field": "mathematical_physics",
 "sub": "quantum-many-body-systems",
 "also": [
  "condensed_matter",
  "statistical"
 ],
 "tags": [
  "anyonic chains",
  "su(2)_k fusion categories",
  "Yang-Baxter integrability",
  "constrained boost operator",
  "Temperley-Lieb algebra"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2026,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Constrained integrability and anyonic chains",
   "venue": "Int. J. Mod. Phys. A",
   "year": 2026,
   "url": "https://arxiv.org/abs/2605.28946",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 1,
 "importance": 1,
 "entry_point": "Solve the polynomial commutator conditions for several further values of k and fit the couplings to closed trigonometric expressions.",
 "importance_why": "It would complete a classification of integrable spin-3/2 anyonic chains of this type and could reveal a new family of exactly solvable models."
}
# uniform k>=8 family over Q(t), t=[2]=2cos(pi/(k+2)): blocks J=1/2..7/2 (J=9/2 is 1x1). degree-4 Macaulay rank and exceptional t
import itertools, sympy as sy, sys, time
from sympy import QQ, Poly, symbols
from sympy.polys.matrices import DomainMatrix
t=symbols('t'); K=QQ.frac_field(t); T=K(t)
q=[K(0),K(1)]
for i in range(2,13): q.append(T*q[-1]-q[-2])
def fac(m):
    r=K(1)
    for i in range(1,m+1): r*=q[i]
    return r
D2=lambda a,b,c: fac((a+b-c)//2)*fac((a-b+c)//2)*fac((-a+b+c)//2)/fac((a+b+c)//2+1)
adm=lambda a,b,c:(a+b+c)%2==0 and abs(a-b)<=c<=a+b
def six(a,b,e,c,d,f):
    s=K(0)
    for z in range(max(a+b+e,a+d+f,c+b+f,c+d+e)//2,min(a+b+c+d,a+e+c+f,b+e+d+f)//2+1):
        s+=K((-1)**z)*fac(z+1)/(fac(z-(a+b+e)//2)*fac(z-(a+d+f)//2)*fac(z-(c+b+f)//2)*fac(z-(c+d+e)//2)*fac((a+b+c+d)//2-z)*fac((a+e+c+f)//2-z)*fac((b+e+d+f)//2-z))
    return s
mons=lambda d:[(i,j,d-i-j) for i in range(d,-1,-1) for j in range(d-i,-1,-1)]
M3=mons(3); eqs=[]
for J in(1,3,5,7):
    ch=[j for j in(0,2,4,6) if adm(j,3,J)];N=len(ch);R=range(N)
    F=[[K((-1)**((9+J)//2))*six(3,3,e,3,J,f)*q[f+1]*D2(3,3,f)*D2(f,3,J) for f in ch] for e in ch]
    mul=lambda A,B:[[sum((A[i][m]*B[m][l] for m in R),K(0)) for l in R] for i in R]
    F2=mul(F,F); assert all(F2[i][l]==(1 if i==l else 0) for i in R for l in R),J
    E=[[[K(1) if i==l and ch[i]==2*m else K(0) for l in R] for i in R] for m in(1,2,3)]
    G=[mul(F,mul(e,F)) for e in E]
    cub={m:[[K(0)]*N for _ in R] for m in M3}
    com=lambda A,B:[[x-y for x,y in zip(r,s)] for r,s in zip(mul(A,B),mul(B,A))]
    for b,c in itertools.product(range(3),repeat=2):
        X=com(E[b],G[c])
        for a in range(3):
            Y=com([[x+y for x,y in zip(r,s)] for r,s in zip(E[a],G[a])],X)
            e=[0,
[... 8377 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:56:12

````
command:
cd /WORK; cat probe1.py; cat chain.py; tail -n 30 runs/generic*; tail -n 15 runs/exc* | cut -c1-300

description:
Read probe and chain scripts with logs
````

### TOOL RESULT  2026-12-24T23:56:12

````
# local condition [h1+h2,[h1,h2]] = A1-A2 in End(V^3), V=spin 3/2, SU(2)_k. eliminates A, Macaulay ranks, real roots
import sys, itertools, numpy as np
import mpmath as mp
mp.mp.dps=60
def setup(k):
    g=mp.pi/(k+2) if k else None
    n=(lambda m: mp.sin(m*g)/mp.sin(g)) if k else (lambda m: mp.mpf(m))
    def fac(m):
        r=mp.mpf(1)
        for i in range(1,m+1): r*=n(i)
        return r
    # spins doubled
    def adm(a,b,c): return (a+b+c)%2==0 and abs(a-b)<=c<=a+b and (not k or a+b+c<=2*k)
    def D(a,b,c): return mp.sqrt(fac((a+b-c)//2)*fac((a-b+c)//2)*fac((-a+b+c)//2)/fac((a+b+c)//2+1))
    def six(a,b,e,c,d,f):
        s=mp.mpf(0)
        lo=max(a+b+e,a+d+f,c+b+f,c+d+e)//2; hi=min(a+b+c+d,a+e+c+f,b+e+d+f)//2
        for z in range(lo,hi+1):
            s+=(-1)**z*fac(z+1)/(fac(z-(a+b+e)//2)*fac(z-(a+d+f)//2)*fac(z-(c+b+f)//2)*fac(z-(c+d+e)//2)*fac((a+b+c+d)//2-z)*fac((a+e+c+f)//2-z)*fac((b+e+d+f)//2-z))
        return D(a,b,e)*D(a,d,f)*D(c,b,f)*D(c,d,e)*s
    bl=[]
    for J in (1,3,5,7,9):
        ch=[j for j in (0,2,4,6) if adm(3,3,j) and adm(j,3,J)]
        if not ch: continue
        N=len(ch)
        F=mp.matrix(N,N)
        for i,e in enumerate(ch):
            for l,f in enumerate(ch):
                F[i,l]=(-1)**((9+J)//2)*mp.sqrt(n(e+1)*n(f+1))*six(3,3,e,3,J,f)
        err=mp.norm(F*F-mp.eye(N))
        assert err<mp.mpf(10)**-40,(k,J,err)
        bl.append((J,[c//2 for c in ch],F))
    return bl
mons=lambda d:[(i,j,d-i-j) for i in range(d,-1,-1) for j in range(d-i,-1,-1)]
def rref(rows,tol=mp.mpf(10)**-30):
    rows=[list(r) for r in rows]; piv=[];r=0
    if not rows: return [],[]
    nc=len(rows[0])
    for c in range(nc):
        if r==len(rows):break
        p=max(range(r,len(rows)),key=lambda i:abs(rows[i][c]))
        if abs(rows[p][c])<tol: 
            for i in range(r,len(rows)): rows[i][c]=mp.mpf(0)
            continue
        rows[r],rows[p]=rows[p],rows[r]; v=rows[r][c]; rows[r]=[x/v for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]!=0:
                v=rows[i][c]; rows[i]=[x-v*y for x,y in zip(rows[i],rows[r])]
        piv.append(c); r+=1
    return rows[:r],piv
def cubics(k):
    M3=mons(3); eqs=[]
    for J,ch,F in setup(k):
        N=len(ch)
        # h1=sum t_m E_m (m=1..3), h2=F h1 F ; cubic tensors
        E=[mp.matrix(N,N) for _ in range(3)]
        for i,c in enumerate(ch):
            if c: E[c-1][i,i]=1
        G=[F*e*F for e in E]
        cub={m:mp.matrix(N,N) for m in M3}
        for a,b,c in itertools.product(range(3),repeat=3):
            X=E[b]*G[c]-G[c]*E[b]; S=E[a]+G[a]; Y=S*X-X*S
            e=[0,0,0]
            for z in(a,b,c): e[z]+=1
            cub[tuple(e)]+=Y
        for i in range(N):
            for l in range(i,N):
                eqs.append([ (E[m]-G[m])[i,l] for m in range(3)]+[cub[m][i,l] for m in M3])
    R,p=rref(eqs)
    return [r[3:] for r,c in zip(R,p) if c>=3], sum(c<3 for c in p)
def mac(cub,d):
    M3=mons(3);Md=mons(d);ix={m:i for i,m in enumerate(Md)};rows=[]
    for c in cub:
        for s in mons(d-3):
            r=[mp.mpf(0)]*len(Md)
            for m,v in zip(M3,c): r[ix[tuple(x+y for x,y in zip(m,s))]]+=v
            rows.append(r)
    R,p=rref(rows); return R,p,Md
if __name__=="__main__":
    for k in list(map(int,sys.argv[1:])):
        cub,ra=cubics(k)
        hf=[len(mons(d))-len(mac(cub,d)[1]) for d in range(3,9)]
        # kernel at degree d gives evaluation functionals; get points by multiplication matrices
        d=7;R,p,Md=mac(cub,d); free=[i for i in range(len(Md)) if i not in p]
        K=mp.matrix(len(Md),len(free))
        for j,f in enumerate(free):
            K[f,j]=1
            for r,c in zip(R,p): K[c,j]=-r[f]
        ix={m:i for i,m in enumerate(Md)}; L=mons(d-1)
        def sub(v): 
            A=mp.matrix(len(L),len(free))
            for i,m in enumerate(L):
                for j in range(len(free)): A[i,j]=K[ix[tuple(x+y for x,y in zip(m,v))],j]
            return A
        a,b,c=[s
[... 6457 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:56:13

````
command:
python3 -I /TOOLS/read_paper.py 2605.28946 --lines 1034-1112 | cut -c1-1800; python3 -I /TOOLS/read_paper.py 2605.28946 --lines 637-741 | cut -c1-900

description:
Read the relevant paper sections
````

### TOOL RESULT  2026-12-24T23:56:13

````
1034: ### 6.5 $\mathfrak{su}(2)_{6}$
 1035: 
 1036: The case $k=6$ contains seven objects $\boldsymbol{0},\boldsymbol{\frac{1}{2}},\boldsymbol{1},\boldsymbol{\frac{3}{2}},\boldsymbol{2},\boldsymbol{\frac{5}{2}},\boldsymbol{6}$, whose quantum dimensions are given by
 1037: 
 1038: $(d_{\boldsymbol{0}},d_{\boldsymbol{1/2}},d_{\boldsymbol{1}},d_{\boldsymbol{3/2}},d_{\boldsymbol{2}},d_{\boldsymbol{5/2}},d_{\boldsymbol{6}})=\left(1,1+\sqrt{2},\sqrt{2+\sqrt{2}},\sqrt{4+2\sqrt{2}},\sqrt{2+\sqrt{2}},1+\sqrt{2},1\right).$
 1039: 
 1040: (99)
 1041: 
 1042: There are three inequivalent non-trivial choices of external object to define an anyonic chain in this case. The choice $a=\boldsymbol{\frac{1}{2}}$ (equivalently $a=\boldsymbol{\frac{5}{2}}$) leads to a spin-$\frac{1}{2}$ chain whose properties are described in section 6.3 . The choice $a=\boldsymbol{1}$ (equivalently $a=\boldsymbol{2}$) leads to a spin-1 chain whose properties are described in section 6.4 . We note that this case is special in the spin-1 case since the objects in the projection channel $\boldsymbol{1}$ and $\boldsymbol{2}$ are mapped into each other under ( 86 ). This leads, for example, to the spectrum of the operator corresponding to ( 97 ) being invariant under $\theta\rightarrow\frac{3\pi}{2}-\theta$. Furthermore, the integrable points $\theta_{\text{IK}}=-\arctan\sqrt{2}$ and $\theta_{\text{FZ}}=-\arctan\frac{1}{\sqrt{2}}$ are symmetrically distributed around $\theta_{\text{TL}}$. We note that the physics of this model can be extracted by studying the integer sector $\mathfrak{psu}(2)_{6}$, which is isomorphic to the Haagerup–Izumi ring HI$(\mathbb{Z}_{2})$.
 1043: 
 1044: The choice of external object which leads to a previously unstudied model is $a=\boldsymbol{\frac{3}{2}}$. This model is particularly interesting in this case since it is a fixed point under the automorphism ( 86 ). Therefore, similarly to the case $a=\boldsymbol{1}$ for $\mathfrak{su}(2)_{4},$ we expect an enhancement of symmetry. The adjacency graph for this choice of external object is shown in figure 14 . We note that the states ${\left|x_{1},x_{2},\dots,x_{L}\right\rangle}$ consist of alternating integer/half-integer spin objects, and so can only be formed on the periodic chain for even $L$. In this case the dimension scales $\text{dim }V^{\boldsymbol{3/2}}_{\mathfrak{su}(2)_{6}}\sim 2d_{\boldsymbol{3/2}}^{L}$. Due to the fusion rule $\boldsymbol{\frac{3}{2}}\otimes\boldsymbol{\frac{3}{2}}=\boldsymbol{0}\oplus\boldsymbol{1}\oplus\boldsymbol{2}\oplus\boldsymbol{3}$, the general anyonic chain is a linear combination of three independent projectors
 1045: 
 1046: $H^{\boldsymbol{3/2}}_{\mathfrak{su}(2)_{6}}=\alpha\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{1}}+\beta\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{2}}+\gamma\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{3}}.$
 1047: 
 1048: (100)
 1049: 
 1050: Applying the constrained boost operator formalism to this Hamiltonian, we find a host of integrable models. The first solution corresponds to all parameters being equal
 1051: 
 1052: $\alpha=\beta=\gamma,$
 1053: 
 1054: (101)
 1055: 
 1056: which is the Temperley-Lieb Hamiltonian since $\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{1}}+\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{2}}+\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{3}}=-\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{0}}$. Since the TL parameter is $\delta=d_{\boldsymbol{3/2}}>2$ this model is not critical. Furthermore, there are two isolated integrable points which are reminiscent of the spin-1 case:
 1057: 
 1058: $(\alpha,\beta)=(4-\sqrt{2},5-3\sqrt{2})\frac{\gamma}{7},\qquad(\alpha,\beta)=(2+3\sqrt{2},3+\sqrt{2})\frac{\gamma}{7},$
 1059: 
 1060: (102)
 1061: 
 1062: which are single points after scaling $\gamma\rightarrow 1$. Another solution is simply
 1063: 
 1064: $\alpha=\beta=0,$
 1065: 
 1066: (103)
 1067: 
 1068: which is expected because the $\mathrm{P}^{\boldsymbol{3/2}}_{\boldsymbol{3}}$ is equivalent to the TL projector $\math
[... 9966 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:57:46

````
command:
cd /WORK; mkdir -p out/src out/runs work
cat > notes.md <<'E'
# Notes PC-4416 (session start 2026-12-24 23:56 UTC)
Plan: Route A but with hand-friendly algebra. Block J=1/2 gives a1-a2, block 7/2 gives a2-a3, block 5/2 gives 2 binary cubics in x=alpha-beta, y=beta-gamma,
block 3/2 gives 3 cubics in alpha given x,y. So univariate gcds suffice.
Reduction: projection E onto algebra A_3 generated by P_{j,1},P_{j,2}. Partial trace lemma + reversal symmetry.
E
cat > work/alg.py <<'E'
import sympy as sy, itertools, sys
from sympy import QQ
from sympy.polys.rings import ring
from sympy.polys.fields import field
t=sy.symbols('t'); K=QQ.frac_field(t); T=K(t)
q=[K(0),K(1)]
for i in range(2,13): q.append(T*q[-1]-q[-2])
def fac(m):
    r=K(1)
    for i in range(1,m+1): r*=q[i]
    return r
D2=lambda a,b,c: fac((a+b-c)//2)*fac((a-b+c)//2)*fac((-a+b+c)//2)/fac((a+b+c)//2+1)
adm=lambda a,b,c:(a+b+c)%2==0 and abs(a-b)<=c<=a+b
def six(a,b,e,c,d,f):
    s=K(0)
    for z in range(max(a+b+e,a+d+f,c+b+f,c+d+e)//2,min(a+b+c+d,a+e+c+f,b+e+d+f)//2+1):
        s+=K((-1)**z)*fac(z+1)/(fac(z-(a+b+e)//2)*fac(z-(a+d+f)//2)*fac(z-(c+b+f)//2)*fac(z-(c+d+e)//2)*fac((a+b+c+d)//2-z)*fac((a+e+c+f)//2-z)*fac((b+e+d+f)//2-z))
    return s
def Fm(J):
    ch=[j for j in(0,2,4,6) if adm(j,3,J)]
    return ch,[[K((-1)**((9+J)//2))*six(3,3,e,3,J,f)*q[f+1]*D2(3,3,f)*D2(f,3,J) for f in ch] for e in ch]
R,al,x,y=ring('al,x,y',K)   # alpha, x=alpha-beta, y=beta-gamma
coup={0:R(0),2:al,4:al-x,6:al-x-y}
def show(e): return sy.factor(e.as_expr()) if hasattr(e,'as_expr') else e
def block(J):
    ch,F=Fm(J);N=range(len(ch)); F=[[R(v) for v in r] for r in F]
    mul=lambda A,B:[[sum((A[i][m]*B[m][l] for m in N),R(0)) for l in N] for i in N]
    D=[[coup[ch[i]] if i==l else R(0) for l in N] for i in N]
    G=mul(F,mul(D,F)); com=lambda A,B:[[u-v for u,v in zip(r,s)] for r,s in zip(mul(A,B),mul(B,A))]
    S=[[u+v for u,v in zip(r,s)] for r,s in zip(D,G)]
    C=com(S,com(D,G))
    E=[[[F[i][m]*F[m][l]*(-1)+(1 if i==l==m else 0) for l in N] for i in N] for m in N] # P_m - F P_m F
    return ch,C,E,F
if __name__=="__main__":
    ch,C,E,F=block(1); a12=C[0][0]/1  # C=(a1)E0+(a2)E1, E1=-E0
    A12=C[0][0]*R(1/ E[0][0][0].coeff(1)); print('a1-a2=',show(A12)); 
    ch,C,E,F=block(7); A23=C[0][0]*R(1/E[0][0][0].coeff(1)); print('a2-a3=',show(A23))
    ch,C,E,F=block(5)
    N=range(3); B5=[]
    for i in N:
        for l in N:
            r=C[i][l]-A12*E[0][i][l]+A23*E[2][i][l]; 
            if r!=0: B5.append(r)
    for r in B5[:3]: print('5/2:',show(r))
    print(len(B5))
    ch,C,E,F=block(3); N=range(4)
    # A = a0 P0 + a1P1+..., gauge a1=0: a2=-A12, a3=-A12-A23, a0=u unknown
    rows=[(E[0][i][l].coeff(1) if E[0][i][l]!=0 else K(0),C[i][l]+A12*E[2][i][l]+(A12+A23)*E[3][i][l]) for i in N for l in N]
    p=next(r for r in rows if r[0]!=0); u=p[1]*R(1/p[0])
    B3=[r[1]-u*R(r[0]) for r in rows]; B3=[b for b in B3 if b!=0]
    import pickle; pickle.dump([str(r.as_expr()) for r in B5]+['|']+[str(r.as_expr()) for r in B3],open(sys.argv[1],'wb'))
    print('3/2 eqs',len(B3)); 
    for b in B3[:4]: print(str(show(b))[:900])
E
time python3 -I work/alg.py work/eqs.pkl > work/alg.log 2>&1; cut -c1-1500 work/alg.log | head -40

description:
Derive block equations exactly over Q(t)
````

### TOOL RESULT  2026-12-24T23:58:00

````
real	0m13.677s
user	0m13.616s
sys	0m0.048s
a1-a2= -2*x**3/(t**2 - 2)**2
a2-a3= -2*y**3/(t**2*(t**2 - 3)**2)
5/2: 2*(t**4 - 4*t**2 + 2)*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)*(t**4*x - t**4*y - 3*t**2*x + 3*t**2*y - 2*y)*(t**12*x**2 + t**12*x*y - 11*t**10*x**2 - 11*t**10*x*y - t**10*y**2 + 47*t**8*x**2 + 46*t**8*x*y + 9*t**8*y**2 - 96*t**6*x**2 - 91*t**6*x*y - 30*t**6*y**2 + 90*t**4*x**2 + 85*t**4*x*y + 45*t**4*y**2 - 27*t**2*x**2 - 30*t**2*x*y - 28*t**2*y**2 + 4*y**2)/(t**2*(t**2 - 3)**3*(t**2 - 2)**3*(t**2 - t - 1)**4*(t**2 + t - 1)**4)
5/2: (t**4 - 4*t**2 + 2)*(t**4*x - t**4*y - 3*t**2*x + 3*t**2*y - 2*y)*(-t**16*x*y + 15*t**14*x*y - 91*t**12*x*y + 285*t**10*x*y - 2*t**10*y**2 + 2*t**8*x**2 - 485*t**8*x*y + 18*t**8*y**2 - 14*t**6*x**2 + 425*t**6*x*y - 60*t**6*y**2 + 30*t**4*x**2 - 150*t**4*x*y + 90*t**4*y**2 - 18*t**2*x**2 - 56*t**2*y**2 + 8*y**2)/(t**2*(t - 1)*(t + 1)*(t**2 - 3)**4*(t**2 - 2)**3*(t**2 - t - 1)**3*(t**2 + t - 1)**3)
5/2: -(t**4*x - t**4*y - 3*t**2*x + 3*t**2*y - 2*y)*(t**16*x*y - 14*t**14*x*y + 2*t**12*x**2 + 79*t**12*x*y - 22*t**10*x**2 - 231*t**10*x*y + 90*t**8*x**2 + 377*t**8*x*y + 2*t**8*y**2 - 166*t**6*x**2 - 349*t**6*x*y - 14*t**6*y**2 + 132*t**4*x**2 + 180*t**4*x*y + 32*t**4*y**2 - 36*t**2*x**2 - 45*t**2*x*y - 26*t**2*y**2 + 4*y**2)/(t**2*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4)
9
3/2 eqs 15
(-al**2*t**24*y - al**2*t**22*x + 20*al**2*t**22*y + 21*al**2*t**20*x - 173*al**2*t**20*y - 192*al**2*t**18*x + 839*al**2*t**18*y + 1000*al**2*t**16*x - 2451*al**2*t**16*y - 3258*al**2*t**14*x + 4190*al**2*t**14*y + 6858*al**2*t**12*x - 3193*al**2*t**12*y - 9289*al**2*t**10*x - 1912*al**2*t**10*y + 7785*al**2*t**8*x + 6781*al**2*t**8*y - 3672*al**2*t**6*x - 6433*al**2*t**6*y + 754*al**2*t**4*x + 2883*al**2*t**4*y + 12*al**2*t**2*x - 610*al**2*t**2*y - 18*al**2*x + 48*al**2*y - al*t**24*y**2 - al*t**22*x**2 - 2*al*t**22*x*y + 22*al*t**22*y**2 + 13*al*t**20*x**2 + 38*al*t**20*x*y - 213*al*t**20*y**2 - 50*al*t**18*x**2 - 304*al*t**18*x*y + 1195*al*t**18*y**2 - 74*al*t**16*x**2 + 1322*al*t**16*x*y - 4305*al*t**16*y**2 + 1246*al*t**14*x**2 - 3340*al*t**14*x*y + 10426*al*t**14*y**2 - 4552*al*t**12*x**2 + 4740*al*t**12*x*y - 17265*al*t**12*y**2 + 8537*al*t**10*x**2 - 2938*al*t**10*x*y + 19472*a
(al**2*t**26*x - 22*al**2*t**24*x - 5*al**2*t**24*y + 214*al**2*t**22*x + 103*al**2*t**22*y - 1206*al**2*t**20*x - 934*al**2*t**20*y + 4325*al**2*t**18*x + 4891*al**2*t**18*y - 10164*al**2*t**16*x - 16296*al**2*t**16*y + 15379*al**2*t**14*x + 35842*al**2*t**14*y - 13624*al**2*t**12*x - 52169*al**2*t**12*y + 4414*al**2*t**10*x + 48865*al**2*t**10*y + 3480*al**2*t**8*x - 27484*al**2*t**8*y - 4135*al**2*t**6*x + 7939*al**2*t**6*y + 1536*al**2*t**4*x - 648*al**2*t**4*y - 198*al**2*t**2*x - 152*al**2*t**2*y + 24*al**2*y - al*t**26*x**2 + 2*al*t**26*x*y + 22*al*t**24*x**2 - 42*al*t**24*x*y - al*t**24*y**2 - 220*al*t**22*x**2 + 384*al*t**22*x*y + 23*al*t**22*y**2 + 1314*al*t**20*x**2 - 1990*al*t**20*x*y - 230*al*t**20*y**2 - 5157*al*t**18*x**2 + 6356*al*t**18*x*y + 1321*al*t**18*y**2 + 13742*al*t**16*x**2 - 12648*al*t**16*x*y - 4842*al*t**16*y**2 - 24779*al*t**14*x**2 + 14746*al*t**14*x*y + 118
(al**2*t**22*x + al**2*t**22*y - 17*al**2*t**20*x - 22*al**2*t**20*y + 121*al**2*t**18*x + 204*al**2*t**18*y - 459*al**2*t**16*x - 1046*al**2*t**16*y + 954*al**2*t**14*x + 3248*al**2*t**14*y - 882*al**2*t**12*x - 6246*al**2*t**12*y - 341*al**2*t**10*x + 7231*al**2*t**10*y + 1615*al**2*t**8*x - 4552*al**2*t**8*y - 1463*al**2*t**6*x + 1110*al**2*t**6*y + 543*al**2*t**4*x + 142*al**2*t**4*y - 72*al**2*t**2*x - 106*al**2*t**2*y + 12*al**2*y - al*t**22*x**2 + 2*al*t**22*x*y + al*t**22*y**2 + 19*al*t**20*x**2 - 32*al*t**20*x*y - 20*al*t**20*y**2 - 155*al*t**18*x**2 + 210*al*t**18*x*y + 174*al*t**18*y**2 + 699*al*t**16*x**2 - 714*al*t**16*x*y - 862*al*t**16*y**2 - 1862*al*t**14*x**2 + 1280*al*t**14*x*y + 2678*al*t**14*y**2 + 2864*al*t**12*x**2 - 988*al*t**12*x*y - 5426*al*t**12*y**2 - 2167*al*t**10*x**2 - 118*al*t**10*x*y
[... 975 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:58:12

````
command:
cd /WORK
cat > work/an.py <<'E'
import sympy as sy, pickle, sys
t,al,x,y,s=sy.symbols('t al x y s')
E=pickle.load(open(sys.argv[1],'rb')); i=E.index('|')
P=lambda v: sy.Poly(sy.numer(sy.together(sy.sympify(v,locals=dict(t=t,al=al,x=x,y=y)))),al,x,y,t)
B5=[P(v) for v in E[:i]]; B3=[P(v) for v in E[i+1:]]
def strip(p): # remove content in t
    q=sy.Poly(p.as_expr(),al,x,y); g=0
    for c in q.coeffs(): g=sy.gcd(g,c)
    return sy.Poly(sy.cancel(q.as_expr()/g),al,x,y),sy.factor(g)
lin=sy.Poly((t**4-3*t**2)*(x-y)-2*y,al,x,y)
Q=[]
seen=set()
for p in B5:
    q,g=strip(p); 
    if q.as_expr() in seen or (-q.as_expr()).expand() in seen: continue
    seen.add(q.as_expr()); qq=sy.cancel(q.as_expr()/lin.as_expr()); Q.append(sy.Poly(qq,x,y)); print('content',g); print('  quad',{m:sy.factor(c) for m,c in Q[-1].terms()})
bez=[]
for a in range(len(Q)):
  for b in range(a):
    r=sy.factor(sy.resultant(Q[a].as_expr().subs(y,1),Q[b].as_expr().subs(y,1),x)); print('res',a,b,r); bez.append(r)
sub={y:t**2*(t**2-3),x:t**2*(t**2-3)+2}
U=[];seen=set()
for p in B3:
    q=sy.Poly(sy.expand(p.as_expr().subs(sub)),al)
    if q.is_zero: print('zero'); continue
    g=0
    for c in q.coeffs(): g=sy.gcd(g,c)
    q=sy.Poly(sy.cancel(q.as_expr()/g),al)
    if q.LC().subs(t,3)<0:q=-q
    if q.as_expr() in seen: continue
    seen.add(q.as_expr());U.append(q);print('U content',sy.factor(g));print('   ',sy.factor(q.as_expr()))
print('gcd',sy.factor(sy.gcd_list([u.as_expr() for u in U])))
E
time python3 -I work/an.py work/eqs.pkl > work/an.log 2>&1; cut -c1-700 work/an.log | head -90

description:
Factor quadratics, resultants and remaining equations
````

### TOOL RESULT  2026-12-24T23:59:06

````
real	0m53.296s
user	0m53.138s
sys	0m0.104s
content 2*(t**2 - 3)**3*(t**2 - 2)**3*(t**2 - t - 1)**12*(t**2 + t - 1)**12*(t**4 - 4*t**2 + 2)*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)
  quad {(2, 0): t**2*(t**2 - 3)**2*(t**6 - 5*t**4 + 8*t**2 - 3), (1, 1): t**2*(t - 1)*(t + 1)*(t**2 - 3)*(t**2 - 2)*(t**4 - 5*t**2 + 5), (0, 2): -(t**2 - 2)**2*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)}
content (t - 1)*(t + 1)*(t**2 - 3)**6*(t**2 - 2)**3*(t**2 - t - 1)**9*(t**2 + t - 1)**9*(t**4 - 4*t**2 + 2)
  quad {(2, 0): 2*t**2*(t - 1)*(t + 1)*(t**2 - 3)**2, (1, 1): -t**4*(t**2 - 3)*(t**2 - 2)*(t**4 - 5*t**2 + 5)**2, (0, 2): -2*(t**2 - 2)**2*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)}
content (t**2 - 3)**6*(t**2 - 2)**3*(t**2 - t - 1)**12*(t**2 + t - 1)**12
  quad {(2, 0): -2*t**2*(t - 1)*(t + 1)*(t**2 - 3)**2*(t**4 - 4*t**2 + 2), (1, 1): -t**2*(t**2 - 3)*(t**4 - 5*t**2 + 5)*(t**8 - 6*t**6 + 11*t**4 - 8*t**2 + 3), (0, 2): -2*(t**2 - 2)*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)}
content 2*(t**2 - 3)**6*(t**2 - 2)**3*(t**2 - t - 1)**9*(t**2 + t - 1)**9*(t**4 - 4*t**2 + 2)*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)
  quad {(2, 0): -t**2*(t**2 - 3)**2, (1, 1): -t**2*(t**2 - 3)*(t**2 - 2)*(t**4 - 5*t**2 + 5), (0, 2): -(t**2 - 2)**2}
content (t - 1)*(t + 1)*(t**2 - 3)**6*(t**2 - 2)**3*(t**2 - t - 1)**12*(t**2 + t - 1)**12*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)
  quad {(2, 0): 2*t**2*(t**2 - 3)**2*(t**4 - 4*t**2 + 2), (1, 1): t**2*(t - 1)*(t + 1)*(t**2 - 3)*(t**4 - 5*t**2 + 5)**2, (0, 2): -2*(t**2 - 2)}
content 2*(t**2 - 3)**6*(t**2 - 2)*(t**2 - t - 1)**12*(t**2 + t - 1)**12*(t**4 - 4*t**2 + 2)*(t**3 - t**2 - 2*t + 1)*(t**3 + t**2 - 2*t - 1)
  quad {(2, 0): -t**2*(t**2 - 3)**2*(t**4 - 4*t**2 + 2), (1, 1): t**2*(t**2 - 3)*(t**4 - 5*t**2 + 5), (0, 2): (t**2 - 2)*(t**6 - 6*t**4 + 10*t**2 - 2)}
res 1 0 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**6*(t**2 - t - 1)**4*(t**2 + t - 1)**4*(t**3 - t**2 - 2*t + 1)**2*(t**3 + t**2 - 2*t - 1)**2
res 2 0 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**6*(t**2 + t - 1)**6*(t**3 - t**2 - 2*t + 1)**2*(t**3 + t**2 - 2*t - 1)**2
res 2 1 -4*t**4*(t - 2)*(t - 1)**2*(t + 1)**2*(t + 2)*(t**2 - 3)**6*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4*(t**3 - t**2 - 2*t + 1)**2*(t**3 + t**2 - 2*t - 1)**2
res 3 0 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**6*(t**2 - t - 1)**4*(t**2 + t - 1)**4
res 3 1 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**6*(t**2 - t - 1)**4*(t**2 + t - 1)**4
res 3 2 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4*(t**4 - 5*t**2 + 5)**2
res 4 0 -t**4*(t - 2)*(t - 1)**2*(t + 1)**2*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4*(t**6 - 7*t**4 + 14*t**2 - 7)**2
res 4 1 -4*t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**6*(t**2 + t - 1)**6*(t**4 - 5*t**2 + 5)**2
res 4 2 -4*t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**4*(t**2 - t - 1)**4*(t**2 + t - 1)**4*(t**4 - 4*t**2 + 2)**2
res 4 3 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**6*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4
res 5 0 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**6*(t**2 + t - 1)**6
res 5 1 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4*(t**8 - 8*t**6 + 20*t**4 - 16*t**2 + 2)**2
res 5 2 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**4*(t**2 - 2)**2*(t**2 - t - 1)**6*(t**2 + t - 1)**6*(t**4 - 4*t**2 + 2)**2
res 5 3 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**6*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4
res 5 4 -t**4*(t - 2)*(t + 2)*(t**2 - 3)**6*(t**2 - 2)**2*(t**2 - t - 1)**4*(t**2 + t - 1)**4*(t**4 - 4*t**2 + 2)**2
U content (t - 1)**4*(t + 1)**4*(t**2 - 3)**3*(t**2 - 2)**30*(t**2 - t - 1)**28*(t**2 + t - 1)**28
    -(al + t**4 - t**2)*(-al*t**10 + 5*al*t**8 - al*t**6 - 23*al*t**4 + 24*al*t**2 + 2*al + 2*t**12 - 20*t**10 + 80*t**8 - 154*t**6 + 134*t**4 - 38*t**2)
U content t**2*(t - 1)**19*(t + 1)**19*(t**2 - 3)**16*(t**2 - 2)**30*(t**2 - t - 1)**20*(t**2 + t - 1
[... 1791 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:00:11

````
command:
cd /WORK
cat >> notes.md <<'E'
RESULT (work/alg.py, work/an.py): a1-a2=-2x^3/(t^2-2)^2, a2-a3=-2y^3/(t^2(t^2-3)^2). Block 5/2 entries all = lin * quadratic, lin = t^2(t^2-3)(x-y)-2y (FZ ratio).
 Quadratics #0,#3 have resultant -t^4(t^2-4)(t^2-3)^4(t^2-2)^6(t^4-3t^2+1)^4, no zero for n=k+2>=10. So x=y=0 (TL) or FZ ratio. Then alpha: all eqs have factor al+t^4-t^2, cofactors linear.
 At t=2 quad #3 = -4(x+y)^2: explains the extra SU(2) points.
Single even L >= L0(k) suffices (edge cycles of length 2 in the walk digraph).
Independent projector construction for chain check: X=(p3 p3) e_3 (p3 p3) on spin-1/2 paths, spectral projectors.
E
cat > work/alpha.py <<'E'
import re,sympy as sy
t,al=sy.symbols('t al')
L=[l.strip() for l in open('/WORK/work/an.log')]
U=[]
for i,l in enumerate(L):
    if l.startswith('U content'):
        e=sy.sympify(L[i+1],locals=dict(t=t,al=al)); U.append(sy.Poly(sy.cancel(e/(al+t**4-t**2)),al))
for i in range(len(U)):
    for j in range(i):
        a,b=U[i],U[j]; d=sy.factor(sy.expand(a.nth(1)*b.nth(0)-a.nth(0)*b.nth(1))); print(j,i,str(d)[:260])
E
cat > work/k7.py <<'E'
import sympy as sy, sys, itertools
from sympy import QQ, Poly
from sympy.polys.rings import ring
z=sy.symbols('t'); K=QQ.alg_field_from_poly(Poly(z**3-3*z-1,z),alias='t'); T=K.from_sympy(K.ext.as_expr()) if 0 else K([QQ(1),QQ(0)])
q=[K(0),K(1)]
for i in range(2,13): q.append(T*q[-1]-q[-2])
print('[9]=',q[9])
def fac(m):
    r=K(1)
    for i in range(1,m+1): r*=q[i]
    return r
D2=lambda a,b,c: fac((a+b-c)//2)*fac((a-b+c)//2)*fac((-a+b+c)//2)/fac((a+b+c)//2+1)
adm=lambda a,b,c:(a+b+c)%2==0 and abs(a-b)<=c<=a+b and a+b+c<=14
def six(a,b,e,c,d,f):
    s=K(0)
    for y in range(max(a+b+e,a+d+f,c+b+f,c+d+e)//2,min(a+b+c+d,a+e+c+f,b+e+d+f)//2+1):
        s+=K((-1)**y)*fac(y+1)/(fac(y-(a+b+e)//2)*fac(y-(a+d+f)//2)*fac(y-(c+b+f)//2)*fac(y-(c+d+e)//2)*fac((a+b+c+d)//2-y)*fac((a+e+c+f)//2-y)*fac((b+e+d+f)//2-y))
    return s
R,al,x,y=ring('al,x,y',K); coup={0:R(0),2:al,4:al-x,6:al-x-y}
def block(J):
    ch=[j for j in(0,2,4,6) if adm(3,3,j) and adm(j,3,J)];N=range(len(ch))
    F=[[K((-1)**((9+J)//2))*six(3,3,e,3,J,f)*q[f+1]*D2(3,3,f)*D2(f,3,J) for f in ch] for e in ch]
    assert all(sum((F[i][m]*F[m][l] for m in N),K(0))==K(int(i==l)) for i in N for l in N)
    mul=lambda A,B:[[sum((A[i][m]*B[m][l] for m in N),R(0)) for l in N] for i in N]
    D=[[coup[ch[i]] if i==l else R(0) for l in N] for i in N]; f=[[R(v) for v in r] for r in F]
    G=mul(f,mul(D,f)); com=lambda A,B:[[u-v for u,v in zip(r,s)] for r,s in zip(mul(A,B),mul(B,A))]
    C=com([[u+v for u,v in zip(r,s)] for r,s in zip(D,G)],com(D,G))
    E={ch[m]//2:[[K(int(i==l==m))-F[i][m]*F[m][l] for l in N] for i in N] for m in N}
    return ch,C,E
def elim(rows): # rows: ([K..unknown coefs], poly)
    rows=[(list(a),b) for a,b in rows]; out=[]
    n=len(rows[0][0]); 
    for c in range(n):
        p=next((i for i,r in enumerate(rows) if r[0][c]!=K(0)),None)
        if p is None: print('unknown',c,'free');continue
        a,b=rows.pop(p); 
        rows=[([u-r[0][c]/a[c]*v for u,v in zip(r[0],a)],r[1]-b*R(r[0][c]/a[c])) for r in rows]
    return [b for a,b in rows if b!=0]
# unknown a0,a1,a2,a3 with a1=0. A12 from block1
print({J:[c//2 for c in block(J)[0]] for J in (1,3,5,7)})
ch,C,E=block(1); A12=C[0][0]*R(K(1)/E[1][0][0])
ch,C,E=block(5); N=range(3)
r5=[([E[3][i][l]],C[i][l]+A12*E[2][i][l]) for i in N for l in N]  # a2=-A12, unknown a3
e5=elim(r5)
ch,C,E=block(3); N=range(4)
# combined system with a0,a3 unknown
rows=[([E[0][i][l],E[3][i][l]],C[i][l]+A12*E[2][i][l]) for i in N for l in N]+[([K(0),a[0]],b) for a,b in r5]
eq=elim(rows)
M=sorted({m for e in eq for m in e},reverse=True)
def rref(v):
    v=[list(r) for r in v]; r=0
    for c in range(len(M)):
        p=next((i for i in range(r,len(v)) if v[i][c]!=K(0)),None)
        if p is None: continue
        v[r],v[p]=v[p],v[r]; iv=K(1)/v[r][c]; v[r]=[u*iv for u in v[r]]
        for i in range(len(v)):
            if i!=r and v[i][c]!=K(0): w=v[i][c]; v[i]=[a-w*b for a,b in zip(v[i],v[r])]
        r+=1
    return v[:r]
rr=rref([[e.get(m,K(0)) for m in M] for e in eq]); print('independent cubics',len(rr))
for r in rr: print({m:str(K.to_sympy(c)) for m,c in zip(M,r) if c!=K(0)})
e=e5[0]; c0=e.get((0,3,0)); e=e*R(K(1)/c0); print('5/2 cubic',{m:K.to_sympy(c) for m,c in e.items()})
qf,rem=divmod(e, (T**2*(T**2-K(3))+K(0))*(x-y)-K(2)*y); print('rem',rem,'quad',{m:str(K.to_sympy(c)) for m,c in qf.items()})
E
(timeout 100 python3 -I work/alpha.py > work/alpha.log 2>&1 &) ; timeout 100 python3 -I work/k7.py 2>&1 | cut -c1-900; sleep 2; awk '{print length($0), $0}' work/alpha.log | sort -n | head -12 | cut -c1-300

description:
Pick alpha certificate pairs and compute k=7 exactly
````

### TOOL CALL Bash  2026-12-25T00:00:12

````
command:
python3 -I /TOOLS/read_paper.py math/0412482 --lines 1160-1225 | cut -c1-700; python3 -I /TOOLS/read_paper.py hep-th/9502039 --lines 84-112 | cut -c1-600

description:
Read Bytsko Proposition 6 and the G2 R-matrix
````

### TOOL RESULT  2026-12-25T00:00:13

````
[9]= ANP([], [mpq(1,1), mpq(0,1), mpq(-3,1), mpq(-1,1)], QQ)
{1: [1, 2], 3: [0, 1, 2, 3], 5: [1, 2, 3], 7: [2]}
independent cubics 4
{(2, 1, 0): '1', (1, 1, 1): '-22*t/19 + 6/19 + 20*t**2/19', (1, 0, 2): '-28*t/57 - 1/57 + 41*t**2/57', (0, 2, 1): '-566*t**2/57 + 328/57 + 748*t/57', (0, 1, 2): '-457*t**2/57 + 317/57 + 725*t/57', (0, 0, 3): '-44*t**2/19 + 21/19 + 37*t/19'}
{(2, 0, 1): '1', (1, 1, 1): '-226*t**2/57 + 164/57 + 374*t/57', (1, 0, 2): '-50*t**2/19 + 61/19 + 74*t/19', (0, 2, 1): '-844*t/57 - 364/57 + 560*t**2/57', (0, 1, 2): '-1214*t/57 - 536/57 + 772*t**2/57', (0, 0, 3): '-140*t/19 - 62/19 + 72*t**2/19'}
{(1, 2, 0): '1', (1, 1, 1): '-2*t**2/3 - 2*t/3 + 4/3', (1, 0, 2): '-5/3 - 2*t/3 + t**2/3', (0, 2, 1): '-2*t**2 + 1 + t', (0, 1, 2): '-t**2 + 2 + 2*t', (0, 0, 3): '1 + t'}
{(0, 3, 0): '1', (0, 2, 1): '13/2 - 5*t**2/2', (0, 1, 2): '-5*t**2/2 + t + 15/2'}
5/2 cubic {(0, 3, 0): 1, (0, 2, 1): 13/2 - 5*t**2/2, (0, 1, 2): -5*t**2/2 + t + 15/2}
rem ANP([], [mpq(1,1), mpq(0,1), mpq(-3,1), mpq(-1,1)], QQ) quad {(0, 2, 0): '-3 + t**2', (0, 1, 1): '-9/2 - t/2 + 3*t**2/2'}
62 2 8 (t - 1)**2*(t + 1)**2*(t**2 - 2)**2*(4*t**4 - 13*t**2 - 2)
76 7 8 (t - 1)**2*(t + 1)**2*(t**2 - 3)*(t**2 - 2)*(t**6 - 6*t**4 + 8*t**2 + 8)
80 6 8 -(t - 1)**2*(t + 1)**2*(t**2 - 3)*(t**2 - 2)**2*(t**6 - 3*t**4 - 3*t**2 + 4)
81 2 5 (t - 1)*(t + 1)*(t**2 - 2)*(t**10 - 10*t**8 + 31*t**6 - 27*t**4 - 5*t**2 - 6)
81 2 6 (t - 1)**2*(t + 1)**2*(t**2 - 2)**3*(2*t**2 - 7)*(t**6 - 3*t**4 - 2*t**2 + 1)
81 5 8 2*t**2*(t - 1)*(t + 1)*(t**2 - 3)**2*(t**2 - 2)*(t**2 - t - 1)*(t**2 + t - 1)
85 4 8 -(t - 1)*(t + 1)*(t**2 - 3)*(t**2 - 2)**2*(2*t**8 - 9*t**6 + 9*t**4 - 2*t**2 - 4)
87 2 4 2*(t - 1)*(t + 1)*(t**2 - 2)**3*(2*t**10 - 14*t**8 + 26*t**6 - 4*t**4 - 5*t**2 + 3)
88 2 3 -(t - 1)*(t + 1)*(t**2 - 2)**3*(2*t**10 - 17*t**8 + 40*t**6 - 15*t**4 - 11*t**2 + 3)
91 2 7 2*(t - 1)**2*(t + 1)**2*(t**2 - 2)*(t**10 - 11*t**8 + 40*t**6 - 54*t**4 + 23*t**2 - 10)
92 3 8 (t - 1)*(t + 1)*(t**2 - 2)**2*(t**2 - t - 1)*(t**2 + t - 1)*(t**6 - 3*t**4 - 3*t**2 + 4)
93 0 8 -(t - 1)*(t + 1)*(t**2 - 2)*(t**12 - 7*t**10 + 11*t**8 + 15*t**6 - 42*t**4 + 24*t**2 - 8)
````

### TOOL RESULT  2026-12-25T00:00:13

````
1160: $\displaystyle A^{(s,3)}_{12}=A^{(s,3)}_{21}=\frac{[2s{-}2]_{q}}{[4s{-}2]_{q}}\bigl([6s{-}2]_{q}-[2]_{q}[2s{-}1]_{q}\bigr)\sqrt{\frac{[2s{-}1]_{q}[6s{-}3]_{q}}{[4s{-}4]_{q}[4s{-}3]_{q}[4s{-}1]_{q}[4s]_{q}}},\hphantom{XXX}$
 1161: 
 1162: (98)
 1163: 
 1164: $\displaystyle A^{(s,3)}_{22}=\frac{[2s{-}2]_{q}-[2]_{q}[6s{-}3]_{q}}{\{2s{-}2\}_{q}\{2s{-}1\}_{q}[4s{-}1]_{q}}\,.$
 1165: 
 1166: (99)
 1167: 
 1168: ###### Proposition 6
 1169: 
 1170: For a generic $q$ and spin $s=\frac{3}{2}$,
 1171: inequivalent regular $U_{q}(sl_{2})$–invariant solutions
 1172: of the YB equation ( 10 ) satisfying the
 1173: condition ( 6 ) are exhausted by the
 1174: two types given by ( 19 ) and ( 20 ).
 1175: 
 1176: Proof. Let us analyse the spectral decomposition of possible
 1177: spin $\frac{3}{2}$ solutions to the reduced YB equations for
 1178: $n=1,2,3$. The first possibility is
 1179: $r_{2}(\lambda)=r_{1}(\lambda)=1$, in which case $r_{0}(\lambda)$
 1180: is determined by Proposition 3 ; the corresponding
 1181: R–matrix is given by ( 20 ). Next, the case
 1182: $r_{2}(\lambda)=1$, $r_{1}(\lambda)\neq 1$
 1183: is covered by the same proposition for $n=2$ and
 1184: $r_{1}(\lambda)$ is given by ( 89 ).
 1185: However, this case is ruled out, because ( 89 )
 1186: for $s=1$ is incompatible with the statement of
 1187: Proposition 4 which requires $b=q^{2}$.
 1188: In the remaining case, $r_{2}(\lambda)\neq 1$,
 1189: without loss of generality we can choose $\gamma=1$ in
 1190: ( 1 ), which yields
 1191: $r_{2}(\lambda)=\frac{[3{+}\lambda]_{q}}{[3{-}\lambda]_{q}}$,
 1192: and, according to the analysis carried out in the
 1193: previous subsection, $r_{1}(\lambda)$ is given by
 1194: one of the expressions in ( 93 ). However, the second
 1195: form in ( 93 ) is ruled out again as incompatible
 1196: with Proposition 4 . Thus, we are left with
 1197: 
 1198: $\displaystyle r_{2}(\lambda)=\frac{[3{+}\lambda]_{q}}{[3{-}\lambda]_{q}}\frac{[2{+}\lambda]_{q}}{[2{-}\lambda]_{q}}\,,\hskip 20.00003pt\xi_{0}=0\,,\hskip 20.00003pt\xi_{1}=\varkappa_{q}\,\frac{\{3\}_{q}}{[3]_{q}}\,,\hskip 20.00003pt\xi_{2}=2\varkappa_{q}\,\frac{[5]_{q}}{[2]_{q}[3]_{q}}\,.$
 1199: 
 1200: (100)
 1201: 
 1202: Substituting these values into ( 75 ) for $n=3$
 1203: and $s=\frac{3}{2}$, we obtain a system of three quadratic
 1204: equations on $\xi_{3}$. A direct computation using
 1205: ( 110 )–( 111 ) and ( 97 )–( 99 )
 1206: shows that these equations have only one common root
 1207: given by
 1208: 
 1209: $\displaystyle\xi_{3}=\varkappa_{q}\,\frac{\{2\}_{q}(5+3\{2\}_{q})}{[2]_{q}[3]_{q}}\,,$
 1210: 
 1211: (101)
 1212: 
 1213: which is the value corresponding to ( 19 ) for
 1214: $s=\frac{3}{2}$. By Lemma 3 ,
 1215: an R–matrix determined by ( 100 ) and ( 101 )
 1216: is unique and therefore it is the one given by ( 19 ).
 1217: $\square$
 1218: 
 1219: The proven proposition shows that, unlike the case of spin
 1220: $s=1$, only two out of four $sl_{2}$–invariant R–matrices
 1221: ( 12 )–( 15 ) have
 1222: $U_{q}(sl_{2})$–counterparts for spin $s=\frac{3}{2}$.
 1223: Actually, analysing the $n=3$ reduced YB equations, we
 1224: can extend this observation to higher spins as well.
 1225: 
   84: 
   85: ## 2 The $G^{(1)}_{2}$ $R$-matrix and related $K$-matrices
   86: 
   87: The $G^{(1)}_{2}$ $R$-matrix $R(u)$ acts in the tensor product of the
   88: (seven-dimensional) representation $V_{\Lambda_{2}}$ of $U_{q}(G_{2})$ with
   89: itself. In terms of the projectors ${\cal P}_{\Lambda}$ onto the irreducible
   90: representations $V_{\Lambda}$ occurring in the $U_{q}(G_{2})$-module decomposition
   91: $V_{\Lambda_{2}}\otimes V_{\Lambda_{2}}=V_{0}\oplus V_{\Lambda_{1}}\oplus V_{\Lambda_{2}}\oplus V_{2\Lambda_{2}}$,
   92: we have the expression [ 13 ]
   93: 
   94: $\check{R}(u)=\sum_{\Lambda=2\Lambda_{2},\Lambda_{1},\Lambda_{2},0}\rho_{\Lambda}(u){\cal P}_{\Lambda}$
   95: 
   96: (1)
   97: 
   98: for $\check{R}(u)=PR(u)$,
   99: with $P$ being the permutati
[... 768 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:02:33

````
command:
cd /WORK
cat >> notes.md <<'E'
k=7: field Q(t), t^3-3t-1=0. 4 cubics. Block 5/2 cubic = x * (lin x) * (lin FZ). third cubic is linear in alpha -> unique alpha. x=0 excluded. FZ=[t^2(t^2-1):2(t^2-1)^2:(t^2-2)(3t^2-1)], G2 point=[2t^2+2t:2t+5:1].
Alpha step k>=8: cofactors U5,U8 with det 2t^2(t^2-1)(t^2-3)^2(t^2-2)(t^4-3t^2+1). L0=2k+9 suffices (single even L).
Next: out/verify.py, then proof.md etc.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for: boost solutions of spin-3/2 SU(2)_k anyonic chains. Run: python3 -I verify.py  (add --long for L = 8 chains).

Notation. g = pi/(k+2), n = k+2, t = 2cos(g). Spins are stored doubled. h = al P1 + be P2 + ga P3, x = al-be, y = be-ga.
Local condition: C = [h1+h2,[h1,h2]] = A1 - A2 in End(V^3), A = a0 P0 + a1 P1 + a2 P2 + a3 P3.
Block J of End(V^3): h1 = D (diagonal), h2 = F D F, with F the quantum 6j matrix.
Claims 1 to 4 use exact arithmetic (sympy domains). Claims 5 and 6 are numerical tests of the reduction, independent of the 6j symbols."""
import sys, itertools, time
import numpy as np, scipy.sparse as sp
import sympy as sy
from sympy import QQ, Poly, Rational
from sympy.polys.rings import ring
t = sy.symbols('t'); T0 = time.time(); OK = {}; NOTE = {}
def check(n, cond, what):
    OK[n] = OK.get(n, True) and bool(cond); NOTE.setdefault(n, []).append(what)
    print('   [%s] claim %d: %s  (%.0fs)' % ('ok' if cond else 'FAILED', n, what, time.time() - T0), flush=True)

# ---------------------------------------------------------------- exact part
class Blocks:
    """Blocks of End(V^3) over a field K with an element T = 2cos(pi/n). n = None: the uniform family n >= 10."""
    def __init__(s, K, T, n=None):
        s.K, s.T, s.n = K, T, n; s.q = [K(0), K(1)]
        for _ in range(9): s.q.append(T * s.q[-1] - s.q[-2])
        s.R, s.al, s.x, s.y = ring('al,x,y', K)
        s.coup = {0: s.R(0), 2: s.al, 4: s.al - s.x, 6: s.al - s.x - s.y}
    def adm(s, a, b, c): return (a+b+c) % 2 == 0 and abs(a-b) <= c <= a+b and (s.n is None or a+b+c <= 2*(s.n-2))
    def fac(s, m):
        r = s.K(1)
        for i in range(1, m+1): r *= s.q[i]
        return r
    def D2(s, a, b, c): return s.fac((a+b-c)//2)*s.fac((a-b+c)//2)*s.fac((-a+b+c)//2)/s.fac((a+b+c)//2+1)
    def six(s, a, b, e, c, d, f):
        r = s.K(0); w = s.fac
        for z in range(max(a+b+e, a+d+f, c+b+f, c+d+e)//2, min(a+b+c+d, a+e+c+f, b+e+d+f)//2+1):
            r += s.K((-1)**z)*w(z+1)/(w(z-(a+b+e)//2)*w(z-(a+d+f)//2)*w(z-(c+b+f)//2)*w(z-(c+d+e)//2)
                 * w((a+b+c+d)//2-z)*w((a+e+c+f)//2-z)*w((b+e+d+f)//2-z))
        return r
    def block(s, J):
        """channels, C, and E[j] = P_j - F P_j F, with F in a rational gauge (diagonal conjugation of the symmetric F)"""
        K, R = s.K, s.R; ch = [j for j in (0, 2, 4, 6) if s.adm(3, 3, j) and s.adm(j, 3, J)]; N = range(len(ch))
        F = [[K((-1)**((9+J)//2))*s.six(3, 3, e, 3, J, f)*s.q[f+1]*s.D2(3, 3, f)*s.D2(f, 3, J) for f in ch] for e in ch]
        assert all(sum((F[i][m]*F[m][l] for m in N), K(0)) == K(int(i == l)) for i in N for l in N), 'F^2 = 1 fails'
        mul = lambda A, B: [[sum((A[i][m]*B[m][l] for m in N), R(0)) for l in N] for i in N]
        com = lambda A, B: [[u-v for u, v in zip(r, w)] for r, w in zip(mul(A, B), mul(B, A))]
        f = [[R(v) for v in r] for r in F]; D = [[s.coup[ch[i]] if i == l else R(0) for l in N] for i in N]
        G = mul(f, mul(D, f)); C = com([[u+v for u, v in zip(r, w)] for r, w in zip(D, G)], com(D, G))
        E = {ch[m]//2: [[K(int(i == l == m)) - F[i][m]*F[m][l] for l in N] for i in N] for m in N}
        return N, C, E

def exact_generic():
    K = QQ.frac_field(t); T = K(t); B = Blocks(K, T); R, al, x, y = B.R, B.al, B.x, B.y
    T2 = T*T; bad = set()
    def note(c):      # collect every irreducible factor of a field element that must not vanish
        for p in (c.numer, c.denom):
            for f, _ in sy.factor_list(p.as_expr(), t)[1]: bad.add(f)
    for m in range(1, 10): note(B.q[m])
    # blocks 1/2 and 7/2 are 2x2 and fix a1-a2 and a2-a3
    N, C, E = B.block(1); note(E[1][0][0]); A12 = C[0][0]*R(1/E[1][0][0])
    check(1, all(C[i][l] == A12*R(E[1][i][l]) for i in N for l in N) and A12 == x**3*R(-2/(T2-2)**2), 'block 1/2: a1-a2 = -2x^3/(t^2-2)^2')
    N, C, E = B.block(7); note(E[2][0][0]); A23 = C[0][0]*R(1/E[2][0][0])
    check(1, all(C[i][l] == A23*R(E[2][i][l]) for i in N for l in N) and A23 == y**3*R(-2/(T2*(T2-3)**2)), 'block 7/2: a2-a3 = -2y^3/(t^2(t^2-3)^2)')
    note(T2-2); note(T2*(T2-3))
    # block 5/2: every entry = lin * quadratic
    N, C, E = B.block(5); e5 = [C[i][l] - A12*R(E[1][i][l]) + A23*R(E[3][i][l]) for i in N for l in N]
    w = T2*(T2-3); lin = R(w)*(x-y) - 2*y
    qA = x**2*R(w*(T2-3)) + x*y*R(w*(T2-2)*(T2**2-5*T2+5)) + y**2*R((T2-2)**2)
    qB = x**2*R(w*(T2-3)*(T2**3-5*T2**2+8*T2-3)) + x*y*R(w*(T2-1)*(T2-2)*(T2**2-5*T2+5)) - y**2*R((T2-2)**2*(T2**3-5*T2**2+6*T2-1))
    check(1, all(divmod(e, lin)[1] == 0 for e in e5), 'block 5/2: all 9 entries are divisible by l = t^2(t^2-3)(x-y) - 2y')
    def multiple(e, p):          # e = c * p with c in K, c != 0 ?
        qu, re = divmod(e, p); return qu.coeff(1) if re == 0 and qu.is_ground and qu != 0 else None
    for nm, p in (('qA', qA), ('qB', qB)):
        c = [c for c in (multiple(e, lin*p) for e in e5 if e != 0) if c is not None]
        check(1, c, 'block 5/2: some entry equals c(t) * l * %s' % nm); note(c[0])
    cA = [qA.coeff(m) for m in (x**2, x*y, y**2)]; cB = [qB.coeff(m) for m in (x**2, x*y, y**2)]
    res = (cA[0]*cB[2]-cA[2]*cB[0])**2 - (cA[0]*cB[1]-cA[1]*cB[0])*(cA[1]*cB[2]-cA[2]*cB[1])
    target = -T2**2*(T2-4)*(T2-3)**4*(T2-2)**6*(T2**2-3*T2+1)**4
    check(1, res == target, 'resultant(qA,qB) = -t^4 (t^2-4)(t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4'); note(res)
    # block 3/2: unknown a0-a1. gauge a1 = 0, a2 = -A12, a3 = -A12-A23
    N, C, E = B.block(3)
    rows = [(E[0][i][l], C[i][l] + A12*R(E[2][i][l]) + (A12+A23)*R(E[3][i][l])) for i in N for l in N]
    p = next(r for r in rows if r[0] != 0); note(p[0]); u = p[1]*R(1/p[0]); e3 = [r[1]-u*R(r[0]) for r in rows]
    tl = lambda e: all(m[1] or m[2] for m in e)      # no pure al^3 term: vanishes at x = y = 0
    check(2, all(tl(e) for e in e3+e5) and tl(A12) and tl(A23), 'x = y = 0 (Temperley-Lieb) solves all blocks')
    al0 = -T2*(T2-1); X0, Y0 = w+2, w
    at = lambda e: e.compose([(x, R(X0)), (y, R(Y0))])
    s3 = [at(e) for e in e3]; fz = al - R(al0)
    check(2, all(divmod(e, fz)[1] == 0 for e in s3) and lin.compose([(x, R(X0)), (y, R(Y0))]) == 0,
          'FZ = [t^2(t^2-1) : 2(t^2-1)^2 : (t^2-2)(3t^2-1)] solves all blocks')
    c2 = (T2-2)/T2; c3 = (T2-3)/(3*T2-4+0)*1 if False else (T2-3)/(3*T2-4)*1    # placeholder, replaced below
    cot2 = (T2-2)/T2; cot3 = (T2-3)/(3*T2-4+0) if False else (T2-3)/(3*T2-3)    # cot(2g)/cot(g), cot(3g)/cot(g)
    v = (T2*(T2-1), 2*(T2-1)**2, (T2-2)*(3*T2-1)); h = (K(1), 1+cot2, 1+cot2+cot3)
    check(2, v[0]*h[1] == v[1]*h[0] and v[0]*h[2] == v[2]*h[0] and v[0]-v[1] == -X0 and v[1]-v[2] == -Y0,
          'FZ = [cot g : cot g+cot 2g : cot g+cot 2g+cot 3g]')
    U1 = al*R(T2**4-8*T2**3+19*T2**2-9*T2-9) + R(T2**5-8*T2**4+19*T2**3-5*T2**2-23*T2+12)
    U2 = al*R(-T2**2+T2+6) + R(T2**3-7*T2**2+18*T2-8)
    for nm, U in (('U1', U1), ('U2', U2)):
        c = [c for c in (multiple(e, fz*U) for e in s3 if e != 0) if c is not None]
        check(1, c, 'block 3/2 on the line l = 0: some entry equals c(t) * (al + t^4 - t^2) * %s' % nm); note(c[0])
    det = U1.coeff(al)*U2.coeff(1) - U1.coeff(1)*U2.coeff(al)
    check(1, det == 2*T2*(T2-1)*(T2-3)**2*(T2-2)*(T2**2-3*T2+1), 'det(U1,U2) = 2t^2(t^2-1)(t^2-3)^2(t^2-2)(t^4-3t^2+1)'); note(det); note(w)
    worst = max(max([0.0]+[float(r) for r in map(sy.re, Poly(f, t).nroots(n=20)) if r < Rational(199, 100)]) for f in bad)
    print('   %d irreducible factors must not vanish, largest root below 2 is about %.4f, 2cos(pi/10) = 1.9021' % (len(bad), worst))
    ok = all(Poly(f, t).count_roots(Rational(19, 10), 2) == (1 if sy.expand(f-(t-2)) == 0 or sy.expand(f+t-2) == 0 else 0) for f in bad)
    check(1, ok and Rational(19, 10)**2 < Rational(361, 100)+Rational(1, 10**9) and 5 > Rational(222, 100)**2,
          'Sturm counts: no factor vanishes for 19/10 <= t < 2, and 2cos(pi/10)^2 = (5+sqrt 5)/2 > (19/10)^2')
    # negative controls: a wrong direction and the undeformed value t = 2
    bad3 = [e.compose([(al, R(al0+1))]) for e in s3]
    check(2, any(e != 0 for e in bad3), 'negative control: FZ with a shifted al fails')
    ev = lambda c, a: Rational(str(c.numer.as_expr().subs(t, a)))/Rational(str(c.denom.as_expr().subs(t, a)))
    check(1, ev(res, 2) == 0 and [ev(c, 2) for c in cA] == [4, 8, 4], 'negative control: at t = 2 (SU(2)) the exclusion fails, qA = 4(x+y)^2')

def exact_seven():
    K = QQ.alg_field_from_poly(Poly(t**3-3*t-1, t), alias='t'); T = K([QQ(1), QQ(0)]); B = Blocks(K, T, 9)
    R, al, x, y = B.R, B.al, B.x, B.y; T2 = T*T
    check(3, B.q[9] == K(0) and all(B.q[m] != K(0) for m in range(1, 9)), 'k = 7: t^3 = 3t+1 gives [9] = 0 and [m] != 0 for m < 9')
    check(3, len(B.block(7)[0]) == 1, 'k = 7: block 7/2 is 1x1 and gives no condition')
    N, C, E = B.block(1); A12 = C[0][0]*R(K(1)/E[1][0][0])
    N, C, E = B.block(5); rows = [([K(0), E[3][i][l]], C[i][l]+A12*R(E[2][i][l])) for i in N for l in N]
    def elim(rows):
        rows = list(rows)
        for c in range(2):
            p = next((i for i, r in enumerate(rows) if r[0][c] != K(0)), None)
            if p is None: continue
            a, b = rows.pop(p)
            rows = [([u-r[0][c]/a[c]*v for u, v in zip(r[0], a)], r[1]-b*R(r[0][c]/a[c])) for r in rows]
        return [b for _, b in rows if b != 0]
    e5 = elim(rows)
    N, C, E = B.block(3); rows += [([E[0][i][l], E[3][i][l]], C[i][l]+A12*R(E[2][i][l])) for i in N for l in N]
    eq = elim(rows)
    lF = R(T2*(T2-3))*(x-y) - 2*y; g2 = (2*T2+2*T, 2*T+5, K(1)); X2, Y2 = g2[0]-g2[1], g2[1]-g2[2]; lG = x*R(Y2)-y*R(X2)
    q, r = divmod(e5[0], x*lF*lG)
    check(3, r == 0 and q.is_ground and q != 0, 'k = 7, block 5/2: one cubic, a multiple of x * l_FZ * l_G2')
    # linear span of the cubics, and an element of it that is linear in al
    M = sorted({m for e in eq for m in e}, reverse=True); v = [[e.get(m, K(0)) for m in M] for e in eq]; rk = 0
    for c in range(len(M)):
        p = next((i for i in range(rk, len(v)) if v[i][c] != K(0)), None)
        if p is None: continue
        v[rk], v[p] = v[p], v[rk]; iv = K(1)/v[rk][c]; v[rk] = [u*iv for u in v[rk]]
        for i in range(len(v)):
            if i != rk and v[i][c] != K(0): f = v[i][c]; v[i] = [a-f*b for a, b in zip(v[i], v[rk])]
        rk += 1
    cub = [sum((R({m: c}) for m, c in zip(M, r) if c != K(0)), R(0)) for r in v[:rk]]
    linal = [e for e in cub if max(m[0] for m in e) == 1]
    check(3, rk == 4 and len(linal) == 1, 'k = 7: four independent cubics, exactly one of them has degree 1 in al')
    sub = lambda e, X, Y: e.compose([(x, R(X)), (y, R(Y))]); L = linal[0]
    pts = {'FZ': (T2*(T2-1), 2*(T2-1)**2, (T2-2)*(3*T2-1)), 'G2': g2, 'TL': (K(1), K(1), K(1))}
    for nm, (a, b, c) in pts.items():
        check(3, all(e.compose([(al, R(a)), (x, R(a-b)), (y, R(b-c))]) == 0 for e in cub), 'k = 7: %s solves all cubics' % nm)
        if nm != 'TL': check(3, sub(L, a-b, b-c).coeff(al) != K(0) and b != c, 'k = 7: al is unique on the line of %s' % nm)
    s = sub(L, K(0), K(1)); check(3, s.coeff(al) != K(0), 'k = 7: al is unique on the line x = 0')
    a0 = -s.coeff(1)/s.coeff(al)
    check(3, any(e.compose([(al, R(a0)), (x, R(0)), (y, R(1))]) != 0 for e in cub), 'k = 7: the line x = 0 carries no solution')
    d = lambda p, q: any(p[i]*q[j] != p[j]*q[i] for i in range(3) for j in range(3))
    check(3, d(pts['FZ'], g2) and d(pts['TL'], g2) and d(pts['TL'], pts['FZ']), 'k = 7: the three points are distinct')
    # G2 form, in Q(w), w = exp(i pi/9): cot(m pi/18) = i (w^m+1)/(w^m-1), t = w + 1/w
    w = sy.symbols('w'); phi = Poly(w**6-w**3+1, w); num = lambda e: Poly(sy.numer(sy.together(e)), w).rem(phi).is_zero
    c = lambda m: (w**m+1)/(w**m-1); tt = w+1/w; a, b, d6 = c(1)+c(6), c(1)+c(6)-c(4), c(6)
    check(3, num(a-(2*tt**2+2*tt)*d6) and num(b-(2*tt+5)*d6) and not num(a-(2*tt**2+2*tt+1)*d6),
          'k = 7: third point = [cot a+cot 6a : cot a+cot 6a-cot 4a : cot 6a], a = pi/18 (control: a wrong value fails)')

# ---------------------------------------------------------------- numerical part, no 6j symbols
def projectors(k):
    """P_j on two-step paths, from Jones-Wenzl projectors on spin-1/2 paths. Returns nb and P[j][(a,c)] = (middles, matrix)."""
    g = np.pi/(k+2); S = [np.sin((a+1)*g)/np.sin(g) for a in range(k+1)]; n = lambda m: np.sin(m*g)/np.sin(g)
    def paths(a, L):
        ps = [(a,)]
        for _ in range(L): ps = [p+(b,) for p in ps for b in (p[-1]-1, p[-1]+1) if 0 <= b <= k]
        return ps
    def tl(ps, i):        # Temperley-Lieb generator that changes height number i of a path
        ix = {p: m for m, p in enumerate(ps)}; M = np.zeros((len(ps),)*2)
        for p, m in ix.items():
            if p[i-1] == p[i+1]:
                for b in (p[i-1]-1, p[i-1]+1):
                    if 0 <= b <= k: M[ix[p[:i]+(b,)+p[i+1:]], m] = np.sqrt(S[p[i]]*S[b])/S[p[i-1]]
        return M
    vec = {}
    for a in range(k+1):
        ps = paths(a, 3); e1, e2 = tl(ps, 1), tl(ps, 2); p3 = np.eye(len(ps))-n(2)/n(3)*(e1+e2)+(e1@e2+e2@e1)/n(3)
        for b in {p[-1] for p in ps}:
            I = [m for m, p in enumerate(ps) if p[-1] == b]; w, V = np.linalg.eigh(p3[np.ix_(I, I)])
            assert np.all((abs(w) < 1e-9) | (abs(w-1) < 1e-9)) and (w > .5).sum() <= 1
            if w[-1] > .5: vec[a, b] = {ps[m]: V[r, -1] for r, m in enumerate(I)}
    nb = {a: [b for b in range(k+1) if (a, b) in vec] for a in range(k+1)}; X = {}
    for a in range(k+1):
        ps = paths(a, 6); ix = {p: m for m, p in enumerate(ps)}; e3 = tl(ps, 3)
        for c in range(k+1):
            mid = [b for b in nb[a] if c in nb[b]]
            if not mid: continue
            V = np.zeros((len(ps), len(mid)))
            for r, b in enumerate(mid):
                for p, u in vec[a, b].items():
                    for q, v in vec[b, c].items(): V[ix[p+q[1:]], r] = u*v
            X[a, c] = (mid, V.T@e3@V)
    lam = [X[0, 2*j][1][0, 0] for j in range(4)]       # eigenvalue of X in channel j
    assert min(abs(lam[i]-lam[j]) for i in range(4) for j in range(i)) > 1e-3
    P = []
    for j in range(4):
        P.append({})
        for ac, (mid, M) in X.items():
            Y = np.eye(len(mid))
            for i in range(4):
                if i != j: Y = Y@(M-lam[i]*np.eye(len(mid)))/(lam[j]-lam[i])
            P[j][ac] = (mid, Y)
    return nb, P, S

M3 = [(i, j, 3-i-j) for i in range(3, -1, -1) for j in range(3-i, -1, -1)]
M4 = [(i, j, 4-i-j) for i in range(4, -1, -1) for j in range(4-i, -1, -1)]
def fzpt(k): c = np.cumsum([1/np.tan(l*np.pi/(k+2)) for l in (1, 2, 3)]); return c/c[-1]
C9 = np.cos(np.pi/9); G2PT = np.array([4*(1+C9+np.cos(2*np.pi/9)), 5+4*C9, 1])/(4*(1+C9+np.cos(2*np.pi/9)))

def chain(k, L, nv=16):
    nb, P, _ = projectors(k); ps = [(a,) for a in range(k+1)]
    for _ in range(L-1): ps = [p+(b,) for p in ps for b in nb[p[-1]]]
    ps = [p for p in ps if p[0] in nb[p[-1]]]; ix = {p: m for m, p in enumerate(ps)}; N = len(ps); h = []
    for j in (1, 2, 3):
        row = []
        for i in range(L):
            r, c, v = [], [], []
            for p, m in ix.items():
                mid, Y = P[j][p[i-1], p[(i+1) % L]]; s = mid.index(p[i])
                for l, b in enumerate(mid): r.append(ix[p[:i]+(b,)+p[i+1:]]); c.append(m); v.append(Y[l, s])
            row.append(sp.csr_matrix((v, (r, c)), shape=(N, N)))
        h.append(row)
    H = [sum(r) for r in h]; W = np.random.default_rng(k*100+L).standard_normal((N, nv)); com = lambda A, B: A@B-B@A; Tm = dict.fromkeys(M3, 0)
    for b, c in itertools.product(range(3), repeat=2):
        Q = sum(com(h[b][i], h[c][(i+1) % L]+h[c][(i+2) % L]) for i in range(L))
        QW = Q@W
        for a in range(3):
            m = tuple((a, b, c).count(z) for z in range(3)); Tm[m] = Tm[m] + H[a]@QW - Q@(H[a]@W)
    A = np.array([Tm[m].ravel() for m in M3]).T; s = np.linalg.svd(A, compute_uv=False); rk = int((s > 1e-9*s[0]).sum())
    V = np.linalg.svd(A, full_matrices=False)[2][:rk]
    rows = []
    for v in V:
        for z in range(3):
            r = np.zeros(15)
            for m, c in zip(M3, v): e = list(m); e[z] += 1; r[M4.index(tuple(e))] = c
            rows.append(r)
    s4 = np.linalg.svd(np.array(rows), compute_uv=False); rk4 = int((s4 > 1e-9).sum())
    ev = lambda p: np.linalg.norm([email redacted]([p[0]**m[0]*p[1]**m[1]*p[2]**m[2] for m in M3]))/np.linalg.norm(A)
    R = dict(TL=ev((1, 1, 1)), FZ=ev(fzpt(k)), G2=ev(G2PT))
    print('   chain k=%d L=%d dim=%d: cubic conditions %d, quartic rank %d of 15 (smallest kept %.1e, next %.1e), residuals TL %.0e FZ %.0e G2 %.0e'
          % (k, L, N, rk, rk4, s4[rk4-1], s4[rk4] if rk4 < len(s4) else 0, R['TL'], R['FZ'], R['G2']), flush=True)
    return rk, rk4, R

def averaging(k):
    """Projection lemma: E3(M x 1 - 1 x M') = E2(M) x 1 - 1 x E2(M') for arbitrary height operators M, M'."""
    nb, P, S = projectors(k); rng = np.random.default_rng(k)
    p3 = [(a, b, c, d) for a in range(k+1) for b in nb[a] for c in nb[b] for d in nb[c]]; ix = {p: m for m, p in enumerate(p3)}; N = len(p3)
    keys = list(P[0]); wt = np.array([np.sqrt(S[p[0]]*S[p[3]]) for p in p3])
    def lift(M, side):
        X = np.zeros((N, N))
        for (a, b, c, d), m in ix.items():
            mid, Y = M[(a, c) if side == 1 else (b, d)]; s = mid.index(b if side == 1 else c)
            for l, z in enumerate(mid): X[ix[(a, z, c, d) if side == 1 else (a, b, z, d)], m] = Y[l, s]
        return X
    G = [lift(P[j], s) for j in range(4) for s in (1, 2)]; dim = 33 if k == 8 else 34; bas = []
    vecs = lambda X: (X*wt[None, :]).ravel()       # tau(X^T Y) = <vecs X, vecs Y>, since X keeps the outer heights
    words = [np.eye(N)]
    for w in words:
        v = vecs(w).copy()
        for _ in range(2):
            for b in bas: v -= (b@v)*b
        nr = np.linalg.norm(v)
        if nr > 1e-6*np.linalg.norm(vecs(w)): bas.append(v/nr); words.extend(w@g for g in G)
        if len(bas) == dim: break
    E3 = lambda X: sum((b@vecs(X))*b for b in bas)
    def E2(M):
        co = [sum(S[a]*S[c]*np.sum(P[j][a, c][1]*M[a, c][1]) for a, c in keys)/sum(S[a]*S[c]*np.trace(P[j][a, c][1]) for a, c in keys) for j in range(4)]
        return {ac: (P[0][ac][0], sum(co[j]*P[j][ac][1] for j in range(4))) for ac in keys}
    rnd = lambda: {ac: (P[0][ac][0], rng.standard_normal(P[0][ac][1].shape)) for ac in keys}
    A, B = rnd(), rnd(); X = lift(A, 1)-lift(B, 2)
    d = np.linalg.norm(E3(X)-vecs(lift(E2(A), 1)-lift(E2(B), 2)))/np.linalg.norm(vecs(X))
    d0 = np.linalg.norm(vecs(X)-vecs(lift(E2(A), 1)-lift(E2(B), 2)))/np.linalg.norm(vecs(X))
    return len(bas), d, d0

if __name__ == '__main__':
    exact_generic(); exact_seven()
    check(4, OK[1] and OK[2] and OK[3], 'claims 1 to 3 give 2 points for every k >= 8 and 3 points for k = 7')
    for k in (7, 8, 9):
        r = averaging(k); check(5, r[1] < 1e-9 and r[2] > 1e-2, 'projection lemma k=%d: algebra dim %d, error %.0e (without projection %.2f)' % (k, *r))
    for k, L in ((7, 4), (8, 4), (9, 4), (7, 6), (8, 6), (9, 6)) + (((7, 8), (8, 8)) if '--long' in sys.argv else ()):
        rk, rk4, R = chain(k, L); w = (4, 12) if k == 7 else (5, 13)
        check(6, (rk, rk4) == w and max(R['TL'], R['FZ']) < 1e-11, 'k=%d L=%d: at most %d common zeros, TL and FZ are zeros' % (k, L, 15-rk4))
        check(6, (R['G2'] < 1e-11) == (k == 7), 'k=%d L=%d: the third k = 7 point %s' % (k, L, 'is a zero' if k == 7 else 'fails (negative control)'))
    T = {1: 'for every k >= 8 there are at most two solutions: TL, and one point on the line l = 0', 2: 'TL and FZ solve the local condition for every k >= 8',
         3: 'for k = 7 the solutions are exactly TL, FZ and the G2 point', 4: 'the count "three for each k >= 7" is false, it holds only at k = 7',
         5: 'projection lemma of the reduction, numerical test', 6: 'periodic chains k = 7, 8, 9 give the same counts, numerical test'}
    for n in range(1, 7): print('CLAIM %d: %s  %s' % (n, 'PASS' if OK.get(n) else 'FAIL', T[n]))
    print('time %.0fs' % (time.time()-T0)); sys.exit(0 if all(OK.get(n) for n in range(1, 7)) else 1)
E
python3 - <<'E'
import re
p='out/verify.py';s=open(p).read()
i=s.index("    c2 = (T2-2)/T2; c3 =");j=s.index("    v = (T2*(T2-1), 2*(T2-1)**2")
s=s[:i]+"    cot2 = (T2-2)/T2; cot3 = COT3     # cot(2g)/cot(g), cot(3g)/cot(g)\n"+s[j:]
# cot3/cot = (1-3u)/(3-u), u=tan^2=(4-t^2)/t^2 -> (4t^2-12)/(4t^2-4)
s=s.replace("COT3","(T2-3)/(T2-1)")
open(p,'w').write(s)
E
cd out; time timeout 110 python3 -I verify.py > /tmp/pc4416.txt 2>&1; tail -65 /tmp/pc4416.txt | cut -c1-260

description:
Write the checker and run it
````

### TOOL RESULT  2026-12-25T00:02:35

````
real	0m2.710s
user	0m2.450s
sys	0m0.259s
   [ok] claim 1: block 1/2: a1-a2 = -2x^3/(t^2-2)^2  (0s)
   [ok] claim 1: block 7/2: a2-a3 = -2y^3/(t^2(t^2-3)^2)  (0s)
   [ok] claim 1: block 5/2: all 9 entries are divisible by l = t^2(t^2-3)(x-y) - 2y  (0s)
   [ok] claim 1: block 5/2: some entry equals c(t) * l * qA  (0s)
   [ok] claim 1: block 5/2: some entry equals c(t) * l * qB  (0s)
   [ok] claim 1: resultant(qA,qB) = -t^4 (t^2-4)(t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4  (0s)
   [ok] claim 2: x = y = 0 (Temperley-Lieb) solves all blocks  (1s)
   [ok] claim 2: FZ = [t^2(t^2-1) : 2(t^2-1)^2 : (t^2-2)(3t^2-1)] solves all blocks  (1s)
   [ok] claim 2: FZ = [cot g : cot g+cot 2g : cot g+cot 2g+cot 3g]  (1s)
   [ok] claim 1: block 3/2 on the line l = 0: some entry equals c(t) * (al + t^4 - t^2) * U1  (1s)
   [ok] claim 1: block 3/2 on the line l = 0: some entry equals c(t) * (al + t^4 - t^2) * U2  (1s)
   [ok] claim 1: det(U1,U2) = 2t^2(t^2-1)(t^2-3)^2(t^2-2)(t^4-3t^2+1)  (1s)
   14 irreducible factors must not vanish, largest root below 2 is about 1.8794, 2cos(pi/10) = 1.9021
   [ok] claim 1: Sturm counts: no factor vanishes for 19/10 <= t < 2, and 2cos(pi/10)^2 = (5+sqrt 5)/2 > (19/10)^2  (1s)
   [ok] claim 2: negative control: FZ with a shifted al fails  (1s)
   [ok] claim 1: negative control: at t = 2 (SU(2)) the exclusion fails, qA = 4(x+y)^2  (1s)
   [ok] claim 3: k = 7: t^3 = 3t+1 gives [9] = 0 and [m] != 0 for m < 9  (1s)
   [ok] claim 3: k = 7: block 7/2 is 1x1 and gives no condition  (1s)
   [ok] claim 3: k = 7, block 5/2: one cubic, a multiple of x * l_FZ * l_G2  (1s)
   [ok] claim 3: k = 7: four independent cubics, exactly one of them has degree 1 in al  (1s)
   [ok] claim 3: k = 7: FZ solves all cubics  (1s)
   [ok] claim 3: k = 7: al is unique on the line of FZ  (1s)
   [ok] claim 3: k = 7: G2 solves all cubics  (1s)
   [ok] claim 3: k = 7: al is unique on the line of G2  (1s)
   [ok] claim 3: k = 7: TL solves all cubics  (1s)
   [ok] claim 3: k = 7: al is unique on the line x = 0  (1s)
   [ok] claim 3: k = 7: the line x = 0 carries no solution  (1s)
   [ok] claim 3: k = 7: the three points are distinct  (1s)
   [ok] claim 3: k = 7: third point = [cot a+cot 6a : cot a+cot 6a-cot 4a : cot 6a], a = pi/18 (control: a wrong value fails)  (1s)
   [ok] claim 4: claims 1 to 3 give 2 points for every k >= 8 and 3 points for k = 7  (1s)
   [FAILED] claim 5: projection lemma k=7: algebra dim 34, error 2e-01 (without projection 0.98)  (1s)
   [FAILED] claim 5: projection lemma k=8: algebra dim 33, error 2e-01 (without projection 1.00)  (1s)
   [FAILED] claim 5: projection lemma k=9: algebra dim 34, error 2e-01 (without projection 0.99)  (2s)
   chain k=7 L=4 dim=140: cubic conditions 4, quartic rank 12 of 15 (smallest kept 3.6e-03, next 0.0e+00), residuals TL 5e-16 FZ 3e-16 G2 6e-16
   [ok] claim 6: k=7 L=4: at most 3 common zeros, TL and FZ are zeros  (2s)
   [ok] claim 6: k=7 L=4: the third k = 7 point is a zero  (2s)
   chain k=8 L=4 dim=184: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 1.5e-16), residuals TL 6e-16 FZ 3e-16 G2 4e-02
   [ok] claim 6: k=8 L=4: at most 2 common zeros, TL and FZ are zeros  (2s)
   [ok] claim 6: k=8 L=4: the third k = 7 point fails (negative control)  (2s)
   chain k=9 L=4 dim=228: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 2.8e-16), residuals TL 6e-16 FZ 4e-16 G2 6e-02
   [ok] claim 6: k=9 L=4: at most 2 common zeros, TL and FZ are zeros  (2s)
   [ok] claim 6: k=9 L=4: the third k = 7 point fails (negative control)  (2s)
   chain k=7 L=6 dim=1142: cubic conditions 4, quartic rank 12 of 15 (smallest kept 3.6e-03, next 0.0e+00), residuals TL 8e-16 FZ 4e-16 G2 6e-16
   [ok] claim 6: k=7 L=6: at most 3 common zeros, TL and FZ are zeros  (2s)
   [ok] claim 6: k=7 L=6: the third k = 7 point is a zero  (2s)
   chain k=8 L=6 dim=1704: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 9.7e-17), residuals TL 8e-16 FZ 5e-16 G2 4e-02
   [ok] c
[... 924 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:02:49

````
command:
cd /WORK/out
python3 - <<'E'
p='verify.py';s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("dim = 33 if k == 8 else 34; bas = []","bas = []")
r("        v = vecs(w).copy()\n","        v = vecs(w).copy(); n0 = np.linalg.norm(v)\n        if n0 < 1e-9: continue                      # a zero product such as P_1 P_2\n        v /= n0; w = w/n0\n")
r("        if nr > 1e-6*np.linalg.norm(vecs(w)): bas","        if nr > 1e-7: bas")
r("        if len(bas) == dim: break\n","        assert len(bas) <= 34\n")
r("check(5, r[1] < 1e-9 and r[2] > 1e-2,","check(5, r[0] == {7: 30, 8: 33}.get(k, 34) and r[1] < 1e-8 and r[2] > 1e-2,")
open(p,'w').write(s)
E
time timeout 110 python3 -I verify.py > /tmp/pc4416.txt 2>&1; grep -E "claim 5|CLAIM|FAILED|time|Error" /tmp/pc4416.txt | cut -c1-200
(time timeout 900 python3 -I verify.py --long > runs/verify_long.txt 2>&1) 2>&1 | grep real &
wait; grep -E "L=8|CLAIM" runs/verify_long.txt | cut -c1-260

description:
Fix the projection test and rerun, including length-8 chains

timeout:
600000
````

### TOOL CALL Bash  2026-12-25T00:02:51

````
command:
python3 -I /TOOLS/list_issues.py PC-4416 | head -5; python3 -I /TOOLS/read_paper.py 2605.28946 --grep "boost" | cut -c1-260 | head -20; python3 -I /TOOLS/read_paper.py 2605.28946 --grep "6j\|F-symbol\|F-matrix\|F-move" | cut -c1-300 | head; python3 -I /TOOLS/read_paper.py 2607.29660 --grep "Theorem 1" | cut -c1-700 | head -6; python3 -I /TOOLS/read_paper.py math/0412482 --grep "root of unity" | cut -c1-300 | head -5

description:
Recheck public issues and look up source passages
````

### TOOL CALL WebSearch  2026-12-25T00:02:52

````
query:
spin-3/2 SU(2)_k anyonic chain integrable points classification Temperley-Lieb Fateev-Zamolodchikov exactly two boost operator root of unity

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T00:02:53

````
query:
classification of Baxterizations Hamiltonian spin 3/2 fusion category SU(2)_k Reshetikhin condition anyon chain github.io OR Zenodo 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T00:02:54

````
query:
Reshetikhin condition anyonic chains fusion category classification nearest-neighbour integrable Hamiltonians theorem quantum group invariant R-matrix four channels G2 level 2 SU(2)_7

mode:
standard
````

### TOOL RESULT  2026-12-25T00:02:58

````
real	0m3.498s
user	0m3.243s
sys	0m0.252s
   [ok] claim 5: projection lemma k=7: algebra dim 30, error 1e-15 (without projection 0.98)  (1s)
   [ok] claim 5: projection lemma k=8: algebra dim 33, error 7e-16 (without projection 1.00)  (2s)
   [ok] claim 5: projection lemma k=9: algebra dim 34, error 4e-16 (without projection 0.99)  (3s)
CLAIM 1: PASS  for every k >= 8 there are at most two solutions: TL, and one point on the line l = 0
CLAIM 2: PASS  TL and FZ solve the local condition for every k >= 8
CLAIM 3: PASS  for k = 7 the solutions are exactly TL, FZ and the G2 point
CLAIM 4: PASS  the count "three for each k >= 7" is false, it holds only at k = 7
CLAIM 5: PASS  projection lemma of the reduction, numerical test
CLAIM 6: PASS  periodic chains k = 7, 8, 9 give the same counts, numerical test
time 3s
real	0m5.474s
[1]+  Done                    ( time timeout 900 python3 -I verify.py --long > runs/verify_long.txt 2>&1 ) 2>&1 | grep real
   chain k=7 L=8 dim=9452: cubic conditions 4, quartic rank 12 of 15 (smallest kept 3.6e-03, next 0.0e+00), residuals TL 1e-15 FZ 6e-16 G2 7e-16
   [ok] claim 6: k=7 L=8: at most 3 common zeros, TL and FZ are zeros  (4s)
   [ok] claim 6: k=7 L=8: the third k = 7 point is a zero  (4s)
   chain k=8 L=8 dim=16104: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 1.7e-16), residuals TL 1e-15 FZ 7e-16 G2 4e-02
   [ok] claim 6: k=8 L=8: at most 2 common zeros, TL and FZ are zeros  (5s)
   [ok] claim 6: k=8 L=8: the third k = 7 point fails (negative control)  (5s)
CLAIM 1: PASS  for every k >= 8 there are at most two solutions: TL, and one point on the line l = 0
CLAIM 2: PASS  TL and FZ solve the local condition for every k >= 8
CLAIM 3: PASS  for k = 7 the solutions are exactly TL, FZ and the G2 point
CLAIM 4: PASS  the count "three for each k >= 7" is false, it holds only at k = 7
CLAIM 5: PASS  projection lemma of the reduction, numerical test
CLAIM 6: PASS  periodic chains k = 7, 8, 9 give the same counts, numerical test
````

### TOOL RESULT  2026-12-25T00:02:59

````
0 issue(s) name PC-4416
    7: We review the notion of Yang-Baxter integrability for spin chains that have Hilbert spaces with constraints, such as a Rydberg blockade. We focus on anyonic chains, whose constraints arise from the fusion rules of the fusion categories on which they are
   30: anyonic chains exhibit them. We then give an overview of known results for integrable anyonic chains and extend them to several fusion categories up to rank $7$. Using a modification of the boost operator formalism, we find several new integrable anyoni
   38: Integrable spin chains are special one-dimensional models with distinctive features. They possess a large amount of symmetry, which often leads to exact solutions in various dynamical scenarios. Integrability is generally associated with models on facto
   42: In this paper we discuss several aspects of integrability in constrained systems, with a focus on anyonic chains. We review known results in the anyonic chain literature systematically, and compare everything in a uniform setting. Using the constrained 
  444: where $Y$ is the second Pauli matrix. $Q_{3}$ can be obtained from $Q_{2}$ using a higher-range analog of the so-called boost operator [ 56 ] :
  579: how the boost-operator method [ 36 ] for classifying integrable models can be straightforwardly adapted to the constrained Hilbert space, and enumerate the range-3 and range-4 models in the case of Rydberg atoms. We will apply this method in later secti
  781: As an example of this method, we consider a local Hilbert space $\mathbb{C}^{2}$ with the Rydberg blockade constraint. We then classify all space- and time-reflection invariant integrable Hamiltonians of range $3$ and $4$. In [ 27 ] a partial classifica
  830: The exact form of the operator coefficients $q_{i}$ are unimportant for the physics of the model. There are two critical points at $z=\phi^{-1/2}$ and $z=\phi^{3/2}$, although a detailed study of the nature of these points was not carried out. The abili
  834: In previous sections we introduced anyonic chains and demonstrated their construction in the simplest case of the Fibonacci fusion category. We proceeded to review medium-range integrability in the context of constrained Hilbert spaces and how the boost
  992: This anyonic chains ( 95 ) have a large amount of symmetry, for one because the projectors $\mathrm{P}^{\boldsymbol{1}}_{\boldsymbol{1}}$ and $\mathrm{P}^{\boldsymbol{1}}_{\boldsymbol{2}}$ are mapped into each other under ( 86 ). Using the constrained b
 1015: where we picked a conventional normalization and parametrization. In order to identify the integrable points of the model, one can apply the constrained boost operator formalism described in section 5.3 . We find three integrable points in the range $\t
 1050: Applying the constrained boost operator formalism to this Hamiltonian, we find a host of integrable models. The first solution corresponds to all parameters being equal
 1093: Applying the constrained boost operator formalism to this operator leads to three integrable Hamiltonians. There is the Temperley-Lieb solution $\alpha=\beta=\gamma$, as well as two further integrable points
 1190: Integrable $\mathcal{H}_{3}$ chains.  Applying the constrained boost operator formalism, discussed in section 5.3 , to the Hamiltonian ( 115 ) leads to the result that the only integrable anyonic chain compatible with Haagerup symmetry is the TL proje
 1210: In terms of these operators, two integrable reduced Hamiltonians of note, found using the boost operator formalism, are [ 29 ]
 1262: For $3\leq n\leq 5$ we apply the constrained boost operator formalism to classify integrable combinations of projectors. For each $n$ the case $\beta_{1}=\beta_{2}=\cdots=\beta_{n-1}\equiv\beta$ corresponds to the integrable TL projector $-\beta\mathrm{
 1278: For $n=5$ the equations arising from the boost operator formalism are more involved, and we didn’t attempt a full classification of integrable chains. We point out
[... 898 more characters cut ...]
````

### TOOL RESULT  2026-12-25T00:03:04

````
Web search results for query: "classification of Baxterizations Hamiltonian spin 3/2 fusion category SU(2)_k Reshetikhin condition anyon chain github.io OR Zenodo 2026"

Links: [{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2605.28946v1"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2605.21327"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1912.13505"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1608.03762v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2405.20075"},{"title":"Anyonic Chains -- $\\alpha$-Induction -- CFT -- Defects -- Subfactors","url":"https://arxiv.org/pdf/2205.15243"},{"title":"Dualities between 2+1d fusion surface models from braided fusion categories","url":"https://arxiv.org/pdf/2501.14722"},{"title":"Typical entanglement in anyon chains: Page curves beyond Lie group symmetries","url":"https://arxiv.org/pdf/2603.25789"},{"title":"Fusion Surface Models: 2+1d Lattice Models from Fusion 2-Categories","url":"https://arxiv.org/pdf/2305.05774"},{"title":"Temperley-Lieb and Fusion","url":"https://arxiv.org/pdf/2612.02611"}]

The one search didn't turn up a dedicated classification of Baxterizations for spin-3/2 chains, and no GitHub Pages or Zenodo sources came back.

The closest hit is a 2026 arXiv review (2605.28946). It covers spin-3/2 models for SU(2)_k fusion categories, alongside Tambara-Yamagami and product-category chains. It also notes that for k≥6 it is possible to form spin-3/2 anyonic chains. The review says it extrapolates from k=2 to k=7 and verifies old results for integrable chains up to spin-1. So the spin-3/2 integrable classification is at least plausibly in scope, but I couldn't confirm that the review classifies Baxterizations or applies the Reshetikhin condition.

Background that may help: a general framework for integrable constrained models in both Rydberg-blockaded and anyonic chains is referenced in the same review, and it cites a systematic classification of such models. I did not see the Reshetikhin condition named in any result.

For the specific Baxterization classification, I'd suggest searching the arXiv listing of the review directly for its references, or searching for the Reshetikhin condition with "anyonic chain" and "Baxterization" as separate terms.


````

### TOOL RESULT  2026-12-25T00:03:05

````
Web search results for query: "Reshetikhin condition anyonic chains fusion category classification nearest-neighbour integrable Hamiltonians theorem quantum group invariant R-matrix four channels G2 level 2 SU(2)_7"

Links: [{"title":"Constrained integrability and anyonic chains","url":"https://arxiv.org/pdf/2605.28946"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2605.28946v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2504.17773v6"},{"title":"arxiv.org","url":"https://arxiv.org/html/2306.10423v3"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2504.17773v7"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"},{"title":"Dichotomy theorem separating complete integrability and non-integrability of isotropic spin chains","url":"https://arxiv.org/pdf/2504.14315"},{"title":"Integrable spin chains and cellular automata with medium range interaction","url":"https://arxiv.org/pdf/2108.02053"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2605.28946"},{"title":"Bootstrapping the RR-matrix","url":"https://arxiv.org/html/2504.17773v7"}]

The search turned up the general framework, but nothing on the specific G2 level-2 or four-channel case you named.

- **Reshetikhin condition:** It is the requirement that the first two nontrivial charges commute, and a 2026 paper on constrained integrability and anyonic chains calls it the standard route to a list of candidate integrable Hamiltonians, which are then checked by building an R-matrix (Blakeney, Corcoran and de Leeuw's arXiv:2605.28946 introduces the commutator condition [Q2, Q3] = 0 and cites a surge of classification results from it). Another source describes the condition as conjectured to be sufficient for integrability, with its sufficiency reportedly established in a recent proof, though whether it implies integrability in the Yang–Baxter sense remains unclear (arXiv:2504.17773v7).
- **Anyonic chains:** The same 2026 paper classifies integrable anyonic chains using the constrained boost operator method, covering fusion categories up to rank 7 (arXiv:2605.28946 HTML version). It also treats su(2)_k categories, extrapolating from k=2 to k=7 (arXiv:2605.28946 HTML version). The abstract highlights spin-3/2 models for su(2)_k categories (arXiv:2605.28946 abstract).
- **Gaps:** I found no source on a theorem classifying G2 level-2 or four-channel anyonic chains, nor on SU(2)_7 specifically beyond the k=7 extrapolation above. A search on the G2 level-2 case or the four-channel classification would be the next step.


````

### TOOL RESULT  2026-12-25T00:03:05

````
Web search results for query: "spin-3/2 SU(2)_k anyonic chain integrable points classification Temperley-Lieb Fateev-Zamolodchikov exactly two boost operator root of unity"

Links: [{"title":"Constrained integrability and anyonic chains","url":"https://arxiv.org/pdf/2605.28946"},{"title":"Elaborating the phase diagram of spin-1 anyonic chains","url":"https://ar5iv.arxiv.org/html/1611.02236"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.2.1.004/pdf"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2605.28946v1"},{"title":"$G_2$ Integrable Point Characterization via Isotropic Spin-3 Chains","url":"https://arxiv.org/pdf/2305.03072"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1110.0719"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1608.04927v2"},{"title":"Elaborating the phase diagram of spin-1 anyonic chains","url":"https://libmast.utm.my/Record/doaj.art-fb705a84850a48efa991a2e66845d4a9"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1110.0719v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/abs/2305.03072"}]

The search turned up a recent paper that classifies spin-3/2 integrable points for SU(2)_k anyonic chains, though nothing on the boost operator or root-of-unity angle in your query.

- **Generic k:** The paper reports that k≥7 is generic and we find three isolated integrable points, which we also verify numerically for k=8,9. The authors expect that three isolated integrable points to be the general situation for spin-3/2 chains of arbitrary k, since the su(2)_6 case had extra symmetry.
- **k=6 (likely your "exactly two"):** Here the chain has an extra symmetry and so we find a large number of integrable spin-3/2 chains in this case. Among these, the paper lists two isolated integrable points which are reminiscent of the spin-1 case, and says these results for integrable spin-3/2 anyonic chains are new.
- **Named points:** For k=6 the paper locates integrable points at θ_IK = -arctan√2 and θ_FZ = -arctan(1/√2), placed symmetrically around the Temperley-Lieb point θ_TL. The Temperley-Lieb and Fateev-Zamolodchikov labels match your query's terminology.
- **Context:** The spin-1 case was studied earlier, where the simplest Temperley-Lieb points were examined in detail, and the spin-1 phase diagram was revisited in a separate paper.

Caveats: the results don't mention "boost operator" or "root of unity," so if those terms matter to your question, a follow-up search would be needed. The k=6 "exactly two" count comes from the paper's isolated points, which sit alongside other integrable chains at that level. I'm relying on search snippets, not the full paper, so check the arXiv paper (2605.28946) for the complete classification.


````

### TOOL CALL Bash  2026-12-25T00:03:36

````
command:
cd /WORK/out
sed -i 's/((7, 4), (8, 4), (9, 4), (7, 6), (8, 6), (9, 6))/((7, 4), (8, 4), (9, 4), (10, 4), (12, 4), (20, 4), (7, 6), (8, 6), (9, 6), (10, 6))/; s/periodic chains k = 7, 8, 9 give the same counts, numerical test/periodic chains at k = 7, 8, 9, 10, 12, 20 give the same counts, numerical test/' verify.py
timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -E "chain k|CLAIM|FAILED|time" check_output.txt | cut -c1-230
timeout 600 python3 -I verify.py --long > runs/verify_long.txt 2>&1; echo exit $?; rmdir src; python3 -I /TOOLS/read_paper.py math/0412482 --grep "6.*symbol\|Racah" | cut -c1-240 | head; python3 -I /TOOLS/read_paper.py 2607.29660 --lines 172-200 | cut -c1-600
python3 -c "import scipy,sympy;print(scipy.__version__)"

description:
Rerun checker with more levels and check formula sources
````

### TOOL RESULT  2026-12-25T00:03:46

````
exit 0
   chain k=7 L=4 dim=140: cubic conditions 4, quartic rank 12 of 15 (smallest kept 3.6e-03, next 0.0e+00), residuals TL 5e-16 FZ 3e-16 G2 6e-16
   chain k=8 L=4 dim=184: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 1.5e-16), residuals TL 6e-16 FZ 3e-16 G2 4e-02
   chain k=9 L=4 dim=228: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 2.8e-16), residuals TL 6e-16 FZ 4e-16 G2 6e-02
   chain k=10 L=4 dim=272: cubic conditions 5, quartic rank 13 of 15 (smallest kept 1.8e-01, next 1.1e-16), residuals TL 7e-16 FZ 4e-16 G2 7e-02
   chain k=12 L=4 dim=360: cubic conditions 5, quartic rank 13 of 15 (smallest kept 1.6e-01, next 1.5e-16), residuals TL 8e-16 FZ 4e-16 G2 9e-02
   chain k=20 L=4 dim=712: cubic conditions 5, quartic rank 13 of 15 (smallest kept 1.3e-01, next 3.1e-16), residuals TL 9e-16 FZ 5e-16 G2 1e-01
   chain k=7 L=6 dim=1142: cubic conditions 4, quartic rank 12 of 15 (smallest kept 3.6e-03, next 0.0e+00), residuals TL 8e-16 FZ 4e-16 G2 6e-16
   chain k=8 L=6 dim=1704: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 9.7e-17), residuals TL 8e-16 FZ 5e-16 G2 4e-02
   chain k=9 L=6 dim=2284: cubic conditions 5, quartic rank 13 of 15 (smallest kept 2.0e-01, next 6.1e-17), residuals TL 9e-16 FZ 5e-16 G2 6e-02
   chain k=10 L=6 dim=2864: cubic conditions 5, quartic rank 13 of 15 (smallest kept 1.8e-01, next 1.8e-16), residuals TL 1e-15 FZ 6e-16 G2 7e-02
CLAIM 1: PASS  for every k >= 8 there are at most two solutions: TL, and one point on the line l = 0
CLAIM 2: PASS  TL and FZ solve the local condition for every k >= 8
CLAIM 3: PASS  for k = 7 the solutions are exactly TL, FZ and the G2 point
CLAIM 4: PASS  the count "three for each k >= 7" is false, it holds only at k = 7
CLAIM 5: PASS  projection lemma of the reduction, numerical test
CLAIM 6: PASS  periodic chains at k = 7, 8, 9, 10, 12, 20 give the same counts, numerical test
time 3s
exit 0
  172: Nevertheless, this hypothesis has remained unresolved for more than four decades.
  173: 
  174: We turn this empirical coincidence into a theorem:
  175: 
  176: ###### Theorem 1 .
  177: 
  178: Consider a one-dimensional, translation-invariant spin chain with nearest-neighbour interactions, whose local Hilbert space is finite-dimensional.
  179: Suppose that a two-site Hamiltonian density $h$ satisfies the Reshetikhin condition ( 4 ) and that $H=\sum_{i=1}^{L}h_{i,i+1}$ is diagonalizable for all sufficiently large $L$.
  180: Then there exists a regular $R$-matrix, analytic for all $u\in\mathbb{C}$, satisfying the Yang–Baxter equation ( 1 ) whose corresponding transfer matrix reproduces $H$ as its logarithmic derivative.
  181: 
  182: Thus the Reshetikhin condition is not merely a low-order necessary test; in this setting it is a complete Hamiltonian-level criterion for Yang–Baxter integrability.
  183: Instead of first finding a suitable $R$-matrix, one can verify integrability by checking the nested-commutator identity ( 4 ) directly.
  184: Note that the diagonalizability assumption is automatically satisfied when $h$ is Hermitian, while the theorem applies more generally to non-Hermitian systems satisfying this assumption.
  185: 
  186: Figure 2: Energy-current conservation as an experimental certificate of Yang–Baxter integrability.
  187: The total energy current provides an experimentally accessible probe of exact solvability in an interacting quantum spin chain.
  188: Our theorem identifies conservation of the total energy current $J_{E}=i\sum_{j}[h_{j-1,j},h_{j,j+1}](=-iQ_{3}^{B})$ with regular difference-form Yang–Baxter integrability.
  189: Thus, energy-current conservation holds if and only if the Hamiltonian belongs to this Yang–Baxter-integrable class.
  190: For cold-atom and related quantum-simulation realizations of one-dimensional spin chains, observing energy-current conservation provides a direct criterion for determining whether the implemented Hamiltonian lies on an integra
[... 988 more characters cut ...]
````

### TOOL CALL Write  2026-12-25T00:04:33

````
file_path:
/WORK/out/proof.md

content:
# Boost solutions of spin-3/2 SU(2)_k anyonic chains: two for every k >= 8, three only at k = 7

## 1. Statement

Let k >= 7, n = k+2, g = pi/n, t = 2cos g. Let V be the spin-3/2 object of the unitary SU(2)_k category.
Put h_i = al P_{1,i} + be P_{2,i} + ga P_{3,i}, Q_2 = sum_i h_i and Q_3 = sum_i ([h_i,h_{i+1}] + [h_i,h_{i+2}]) on the periodic chain of even
length L, as in the question. The couplings may be complex.

**Theorem.** Let (al, be, ga) be nonzero.
1. If [Q_2,Q_3] = 0 for one even L >= 2k+9, then [Q_2,Q_3] = 0 for every even L >= 4.
2. For every k >= 8 the solutions form exactly two points of the projective plane, both real:
   - TL = [1 : 1 : 1],
   - FZ = [cot g : cot g + cot 2g : cot g + cot 2g + cot 3g] = [t^2(t^2-1) : 2(t^2-1)^2 : (t^2-2)(3t^2-1)].
3. For k = 7 they form exactly three points, all real: TL, FZ and
   [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1] = [2t^2+2t : 2t+5 : 1].

So the answer to the question is NO. "Exactly three points for each k >= 7" is true at k = 7 and false at every k >= 8.

The part of the theorem that uses computer algebra consists of the polynomial identities displayed in Sections 5 and 6. `verify.py` checks them
exactly. Everything else is proved below.

## 2. Setting

Spins are written doubled, so heights are a = 0, 1, ..., k and V is the height 3. Write a ~ b if b occurs in a x V, that is, if a+b is odd,
|a-b| <= 3 <= a+b and a+b+3 <= 2k. All multiplicities are 0 or 1. Let Gamma be the graph with these edges. It is bipartite (even and odd heights).
Let [m] = sin(mg)/sin(g), d_a = [a+1] > 0, and d_V = [4]. Then sum_{b ~ a} d_b = d_V d_a.

**Paths.** Hom(c, a x V^m) has the orthonormal basis of paths a = x_0 ~ x_1 ~ ... ~ x_m = c. Let B_m be the algebra of all operators on paths of length m
that preserve both end heights. So B_m is the direct sum over (a,c) of full matrix algebras. The map X -> id_a x X (all a) embeds End(V^m) in B_m.
It is faithful already on a = 0, where the block (0,c) is End(Hom(c,V^m)).

**Projectors.** On B_2 the projector P_j (j = 0,1,2,3, doubled channel 2j) has, in the block (a,c), the entries
P_j(b',b) = F[b',j] F[b,j], where F[b,j] = (-1)^{(a+c+6)/2} ([b+1][2j+1])^{1/2} {a 3 b, 3 c 2j}_q. The last factor is the Racah-Wigner q-6j symbol,

{a b e, c d f}_q = D(a,b,e) D(a,d,f) D(c,b,f) D(c,d,e) * sum_z (-1)^z [z+1]! / ( [z-(a+b+e)/2]! [z-(a+d+f)/2]! [z-(c+b+f)/2]! [z-(c+d+e)/2]!
[(a+b+c+d)/2-z]! [(a+e+c+f)/2-z]! [(b+e+d+f)/2-z]! ),

D(a,b,c)^2 = [(a+b-c)/2]! [(a-b+c)/2]! [(-a+b+c)/2]! / [(a+b+c)/2+1]!.

Another normalization of the fusion vertices conjugates all operators by one diagonal matrix, which does not affect the question.
The formula is symmetric under a <-> c, because this exchange permutes the four triads and the last two quadrilateral sums. Hence

(R) P_j has the same matrix in the block (a,c) as in the block (c,a).

For X in B_2 let X_1 and X_2 in B_3 be its actions on the heights (x_0,x_1,x_2) and (x_1,x_2,x_3) of a path (x_0,x_1,x_2,x_3).

## 3. From the chain to three sites

h_i changes only the height x_i and reads x_{i-1} and x_{i+1}. So h_i and h_l commute unless l = i-1, i, i+1 (cyclically). In particular
[h_i,h_{i+2}] = 0 and Q_3 = sum_i [h_i,h_{i+1}].

**Lemma 1.** For even L >= 4, [Q_2,Q_3] = sum_i C_i with C_i = [h_i+h_{i+1}, [h_i,h_{i+1}]].

*Proof.* Only h_{i-1}, h_i, h_{i+1}, h_{i+2} can fail to commute with [h_i,h_{i+1}]. The outer terms give, after a shift of the index in the first one,
sum_i ( [h_i,[h_{i+1},h_{i+2}]] + [h_{i+2},[h_i,h_{i+1}]] ). By the Jacobi identity each summand equals -[h_{i+1},[h_{i+2},h_i]] = 0. QED

C_i is the operator C = [h_1+h_2,[h_1,h_2]] in End(V^3), contained in B_3, acting on the heights (x_{i-1},x_i,x_{i+1},x_{i+2}).

**Lemma 2.** Let C be any element of B_3 and L >= 2k+9 even. If sum_i C_i = 0 on the periodic chain of length L, then C = M_1 - M_2 for some M in B_2.

*Proof.* Write C(a,b,c,d -> a,b',c',d) for the entries.

(i) Entries with b' != b and c' != c. Extend a,b,c,d to a closed walk of length L in Gamma: go back along c,b,a and then back and forth on one edge. The matrix element
of sum_i C_i that changes exactly these two neighbouring heights in this way comes from one C_i only. So the entry is zero.

(ii) Entries that change one height. Take z ~ a ~ b ~ c ~ d with b' != b and a ~ b' ~ c. Extend z,a,b,c,d to a closed walk of length L >= 8 in the same way.
The matrix element that changes only b to b' gets one contribution where b is the first inner height and one where it is the second. So
C(a,b,c,d -> a,b',c,d) + C(z,a,b,c -> z,a,b',c) = 0 for all such z and d. The first term does not depend on z and the second does not depend on d. So there is
G with C(a,b,c,d -> a,b',c,d) = G(a,b -> b',c) for all d ~ c, and C(z,a,b,c -> z,a,b',c) = -G(a,b -> b',c) for all z ~ a.

(iii) Diagonal entries f(a,b,c,d). Let W be the directed graph whose vertices are the walks (a,b,c) of length 2 in Gamma, with an arrow (a,b,c) -> (b,c,d) of
weight f(a,b,c,d). Closed walks of length m in W are closed walks of length m in Gamma, so m is even. Let S be the total weight of a walk in W. We know
S(w) = 0 for every closed w of length L.
- The two-cycle e = ((b,c,b),(c,b,c)) repeated L/2 times gives (L/2) S(e) = 0. So S(e) = 0.
- Let w be a closed walk at (a,b,c) of length m <= L-4. The closed walk p: (a,b,c),(b,c,b),(c,b,a),(b,a,b),(a,b,c) has length 4 and passes (b,c,b). So w p with
  (L-m-4)/2 copies of e inserted has length L, and p with (L-4)/2 copies of e inserted has length L. Hence S(w)+S(p) = 0 and S(p) = 0. So S(w) = 0.
- Diameter. For 1 <= a <= k-2 we have a ~ a+1. Also 0 ~ 3 and k ~ k-3. So for k >= 7 any two vertices of Gamma have distance at most k. A shortest walk in Gamma
  from c to a', continued by b', c', shows that W is strongly connected with directed distances at most D = k+2.
- Fix v0 in W and for each v a walk p_v from v0 to v of length at most D, and let u(v) = S(p_v). For an arrow v -> v' of weight f let r be a walk from v' to v0
  of length at most D. The closed walks p_v (v->v') r and p_{v'} r have length at most 2D+1 = 2k+5 <= L-4. So both have weight zero, and
  u(v) + f = u(v'). With m(a,b,c) = -u(a,b,c) this reads f(a,b,c,d) = m(a,b,c) - m(b,c,d).

Let M in B_2 have the entries G(a,b -> b',c) off the diagonal and m(a,b,c) on it. By (i), (ii), (iii), C = M_1 - M_2. QED

## 4. The operator M can be taken in End(V x V)

**Lemma 3.** If C in the algebra generated by all P_{j,1}, P_{j,2} has the form M_1 - M_2 with M in B_2, then C = A_1 - A_2 with A in span(P_0,P_1,P_2,P_3).

*Proof.* Let A_2 = span(P_0,...,P_3) = End(V x V) inside B_2, and let A_3 in B_3 be the algebra generated by the P_{j,1} and P_{j,2}. It lies in End(V^3).
Both are closed under the adjoint. On B_m use the positive trace tau_m(X) = sum_{a,c} d_a d_c tr(X_{ac}) and the inner product tau_m(X^* Y). Let E_m be the
orthogonal projection of B_m onto A_m (m = 2, 3).

*Partial trace.* For Y in End(V^3) let Phi(Y) in End(V^2) be the closure of the last strand. Its entries in path space are

Phi(Y)(a,b,c -> a,b',c) = sum_{d ~ c} (d_d/d_c) Y(a,b,c,d -> a,b',c,d).

Indeed id_a x Y is a combination of maps that factor through one height d, with path (a,b,c,d) in and path (a,b',c',d) out. Closing the last strand leaves the
two paths of length 2 and, between them, the closure of c x V -> d -> c' x V. This is a morphism c -> c' of simple objects, so it is zero for c != c'. For c = c' it
is a number times id_c, and taking the full trace gives the number d_d/d_c.

*First embedding.* Let M in B_2 and Y in A_3. M_1 keeps c and d, so
tau_3(Y^* M_1) = sum_{a,c} d_a d_c sum_{b,b'} conj( sum_d (d_d/d_c) Y(a,b,c,d -> a,b',c,d) ) M(a,b,c -> a,b',c) = tau_2(Phi(Y)^* M).
Since Phi(Y) is in End(V x V) = A_2, we may replace M by E_2(M). So tau_3(Y^* M_1) = tau_3(Y^* E_2(M)_1) for all Y in A_3. As E_2(M)_1 is in A_3, this says
E_3(M_1) = E_2(M)_1.

*Second embedding.* Let r_m be the conjugation of B_m by the reversal of paths. It preserves tau_m. By (R), r_2 fixes every P_j, and r_3 exchanges P_{j,1} and P_{j,2}.
So r_3 maps A_3 onto itself and commutes with E_3, and E_2 r_2 = E_2. Also M_2 = r_3( r_2(M)_1 ). Hence
E_3(M_2) = r_3( E_2(r_2 M)_1 ) = r_3( E_2(M)_1 ) = E_2(M)_2.

Now C is in A_3, so C = E_3(C) = E_2(M)_1 - E_2(M)_2. Take A = E_2(M). QED

**Corollary 4.** If [Q_2,Q_3] = 0 for one even L >= 2k+9, then

(*) [h_1+h_2,[h_1,h_2]] = A_1 - A_2 for some A = a0 P_0 + a1 P_1 + a2 P_2 + a3 P_3.

Conversely, (*) implies [Q_2,Q_3] = 0 for every even L >= 4, because the sum over i telescopes. This proves part 1 of the theorem.

**Blocks.** By faithfulness on a = 0, (*) is an identity in End(Hom(J,V^3)) for each J. The paths are 0 ~ 3 ~ 2j ~ J, labelled by the channel j. In the block J the
operator h_1 is the diagonal matrix D of the couplings (0, al, be, ga) of the channels present, and h_2 = F D F with F = F_J the symmetric 6j matrix above for
a = 3, c = J. It satisfies F^2 = 1. With D_A = diag(a_j) condition (*) reads

(*_J) [D + FDF, [D, FDF]] = D_A - F D_A F.

The channels are J=1: {1,2}, J=3: {0,1,2,3}, J=5: {1,2,3}, J=7: {2,3}, J=9: {3}. For k = 8 the block J=9 is absent. For k = 7 the block J=9 is absent and the block J=7
is {2}. A 1x1 block gives no condition. So for all k >= 8 the conditions are the same four blocks J = 1, 3, 5, 7 with entries that are rational functions of t.
(A diagonal conjugation makes the entries of F rational in t. It commutes with D and D_A and changes nothing else.)

All denominators in F are products of [m] with 1 <= m <= 9. These are nonzero for n >= 10, so identities in Q(t) may be evaluated at t = 2cos(pi/n).

## 5. All levels k >= 8

Let x = al - be and y = be - ga. Adding a multiple of 1 to D or to D_A does not change (*_J), so blocks without channel 0 depend on x and y only.

**Range of t.** For n >= 10, 2 > t >= 2cos(pi/10) = ((5+5^{1/2})/2)^{1/2} > 19/10. Call a rational function of t *safe* if it has no zero and no pole in [19/10, 2).
Every function called safe below is the product of a rational constant and powers of irreducible polynomials. `verify.py` lists all of them (14 in total)
and shows by exact root counting that none has a root in [19/10, 2). The largest root below 2 is 2cos(pi/9) = 1.8794 (from [9]).

**Blocks J=1 and J=7.** They are 2x2. Direct expansion gives that (*_J) is equivalent to

a1 - a2 = -2 x^3 / (t^2-2)^2,  a2 - a3 = -2 y^3 / (t^2 (t^2-3)^2).

(Reason: if D = m + (x/2) s with s = diag(1,-1) and s' = F s F, both s and s' are reflections, and [s+s',[s,s']] is a multiple of s - s'.)

**Block J=5.** Insert these two values. The nine entries of the difference of the two sides of (*_5) are all divisible by the linear form

l = t^2(t^2-3)(x-y) - 2y.

One entry is a safe multiple of l qA and one is a safe multiple of l qB, where

qA = t^2(t^2-3)^2 x^2 + t^2(t^2-3)(t^2-2)(t^4-5t^2+5) xy + (t^2-2)^2 y^2,

qB = t^2(t^2-3)^2(t^6-5t^4+8t^2-3) x^2 + t^2(t^2-3)(t^2-1)(t^2-2)(t^4-5t^2+5) xy - (t^2-2)^2(t^6-5t^4+6t^2-1) y^2.

Their resultant as binary forms is

Res(qA,qB) = -t^4 (t^2-4) (t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4,

which is safe. So qA and qB have no common zero (x,y) != (0,0). Hence every solution has x = y = 0 or l(x,y) = 0.

**Case x = y = 0.** This is al = be = ga, the point TL.

**Case l = 0, (x,y) != (0,0).** Then y is not 0, since y = 0 would give t^2(t^2-3)x = 0. The condition is homogeneous, so scale to
x = t^2(t^2-3)+2, y = t^2(t^2-3). Now al is the only unknown coupling and a0 - a1 is the only unknown in A. Eliminate a0 - a1 from the 16 entries of (*_3) with one of
them (the pivot is safe). One of the remaining entries is a safe multiple of (al + t^4 - t^2) U1 and one is a safe multiple of (al + t^4 - t^2) U2, where

U1 = al (t^8-8t^6+19t^4-9t^2-9) + (t^10-8t^8+19t^6-5t^4-23t^2+12),

U2 = al (-t^4+t^2+6) + (t^6-7t^4+18t^2-8).

The determinant of the two linear forms is 2 t^2 (t^2-1) (t^2-3)^2 (t^2-2) (t^4-3t^2+1), which is safe. So U1 and U2 have no common zero, and al = -t^2(t^2-1).
Then be = al - x = -2(t^2-1)^2 and ga = be - y = -(t^2-2)(3t^2-1). This is at most one point.

**Both points are solutions.** For TL and for this point the differences of the two sides vanish identically in t in all four blocks (exact substitution). For J=9 there is
nothing to check. The cotangent form follows from cot(2g)/cot(g) = (t^2-2)/t^2 and cot(3g)/cot(g) = (t^2-3)/(t^2-1). The two points differ, because y is not 0
at the second one. This proves part 2.

**Remark (SU(2) limit).** At t = 2 the resultant vanishes and qA = 4(x+y)^2. The line x + y = 0 then carries the two further SU(2)-invariant points
[1:0:1] and [-1/2 : 1 : -1/2]. The factor t^2-4 is what removes them at every finite k >= 8.

## 6. The level k = 7

Now n = 9 and t = 2cos(pi/9), with t^3 = 3t+1. All arithmetic is exact in the cubic field Q(t). Here [9] = 0 and [m] != 0 for m < 9. The numbers that occur in
denominators are nonzero. The block J=7 is 1x1, so a2 - a3 is a further unknown.

Block J=1 fixes a1 - a2 as before. Eliminating a2 - a3 from (*_5) leaves one cubic, a nonzero multiple of x l l', where l is as in Section 5 and l' is the linear form that
vanishes on the direction (x,y) of [2t^2+2t : 2t+5 : 1]. Eliminating a0 - a1 and a2 - a3 from (*_3) and (*_5) leaves a space of cubics of dimension 4. In the reduced
echelon basis (al first) exactly one of them has degree 1 in al. It has the form

al ( x^2 + (4-2t-2t^2)/3 xy + (t^2-2t-5)/3 y^2 ) + (1+t-2t^2) x^2 y + (2+2t-t^2) x y^2 + (1+t) y^3.

So al is determined by (x,y) whenever the bracket is nonzero. A solution with (x,y) != (0,0) lies on one of the three lines x = 0, l = 0, l' = 0. The bracket is nonzero on each of
them (exact evaluation).
- On x = 0 (scaled to y = 1) the resulting al violates another of the four cubics. There is no solution.
- On l = 0 the only candidate is FZ, and on l' = 0 it is [2t^2+2t : 2t+5 : 1]. Both satisfy all four cubics.

With TL (x = y = 0) this gives exactly three points, and they are distinct. Finally 2t^2+2t = 4(1+cos(pi/9)+cos(2pi/9)) and 2t+5 = 5+4cos(pi/9). This proves part 3. QED

**Remark (G2).** With a = pi/18 the third point equals [cot a + cot 6a : cot a + cot 6a - cot 4a : cot 6a] (checked exactly in the field of 18th roots of unity). These are, up to a
constant and a scale, the logarithmic derivatives at u = 0 of the functions in the spectral decomposition of the U_q(G2) R-matrix (hep-th/9502039, eq. (1)), with
spins 1, 2, 3 matched to the representations of dimension 27, 7, 14. At k = 9 and a = 2pi/11 the matching 14, 27, 7 gives a point that equals FZ, because
cot 6a = cot(pi/11) and cot 4a = -cot(3pi/11). So it adds no third point there.

## 7. Relation to earlier work

- arXiv:2605.28946, Sec. 6.6, gives the three points at k = 7 and expects three for arbitrary k. A footnote reports three found numerically at levels 8 and 9.
  No couplings are printed for those levels, and the origin of a third point there is not known to us. The theorem excludes it. Direct periodic chains, built without 6j symbols, also
  give a count of two at k = 8 and 9 (claim 6). In the printed k = 7 triples (107) and (108) al and ga are exchanged relative to the labels P_1 and P_3.
- Bytsko, arXiv:math/0412482, Prop. 6, is the closest earlier result: for q not a root of unity there are exactly two regular U_q(sl2)-invariant R-matrices of spin 3/2. It concerns
  the Yang-Baxter equation. New here are the roots of unity (every k >= 7 with no exceptional level), the commutator condition on the constrained periodic
  chain, and completeness of the list at k = 7. The points themselves are not new.

````

### TOOL RESULT  2026-12-25T00:04:33

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-25T00:05:13

````
command:
cd /WORK/out
python3 - <<'E'
import json,re
p='proof.md';s=open(p).read()
i=s.index('*Proof.* Let A_2 = span');j=s.index('**Corollary 4.**');b=s[i:j]
b=b.replace('Let A_2 = span(P_0,...,P_3) = End(V x V) inside B_2, and let A_3 in B_3 be','Let R_2 = span(P_0,...,P_3) = End(V x V) inside B_2, and let R_3 in B_3 be').replace('onto A_m','onto R_m')
b=b.replace('A_3','R_3').replace('End(V x V) = A_2','End(V x V) = R_2')
s=s[:i]+b+s[j:]
s=s.replace("The last factor is the Racah-Wigner q-6j symbol,","The last factor is the standard Racah-Wigner q-6j symbol\n(claim 6 of the program tests the final counts with projectors built from Jones-Wenzl projectors, without this formula),")
open(p,'w').write(s); print(re.findall(r'A_[23]\b',b))
p='verify.py';s=open(p).read()
a="    sub = lambda e, X, Y:"; assert s.count(a)==1
s=s.replace(a,"""    third = QQ(1, 3); shown = (al*(x**2 + x*y*R((K(4)-2*T-2*T2)*K(third)) + y**2*R((T2-2*T-5)*K(third))) + x**2*y*R(1+T-2*T2)
             + x*y**2*R(2+2*T-T2) + y**3*R(1+T))
    check(3, linal[0] == shown, 'k = 7: the cubic of degree 1 in al is the one displayed in the proof')
"""+a)
open(p,'w').write(s)
open('README.md','w').write("""# PC-4416: the boost count for spin-3/2 SU(2)_k anyonic chains is two for every k >= 8

**Answer: NO.** With g = pi/(k+2) and h = al P_1 + be P_2 + ga P_3, the nonzero couplings (real or complex) with [Q_2,Q_3] = 0 for all large even L are

- for every k >= 8 exactly two points: TL = [1:1:1] and FZ = [cot g : cot g+cot 2g : cot g+cot 2g+cot 3g],
- for k = 7 exactly three points: these two and [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1].

So "exactly three isolated points for each k >= 7" holds at k = 7 only. Commutation at one even length L >= 2k+9 already implies it at all even L >= 4.

## Claims

1. For every k >= 8 there are at most two solutions, TL and one further point. (Proof, with exact identities over Q(t), t = 2cos g, and exact root counts.)
2. TL and FZ are solutions for every k >= 8. (Exact substitution over Q(t).)
3. For k = 7 the solutions are exactly TL, FZ and the third point, which has the couplings of the U_q(G2) R-matrix at q = exp(i pi/18). (Exact, cubic field.)
4. The statement in the question is false, first at k = 8. (Follows from claims 1 to 3 and the reduction.)
5. Projection lemma of the reduction. (Proved in `proof.md`, Section 4. The program tests it numerically at k = 7, 8, 9.)
6. Periodic chains give the same counts at k = 7, 8, 9, 10, 12, 20. (Numerical test with projectors built from Jones-Wenzl projectors, no 6j symbols.)

The reduction from the chain to three sites is proved in `proof.md`, Sections 3 and 4.

## Reproduce

`python3 -I verify.py` (a few seconds, output in `check_output.txt`). `python3 -I verify.py --long` adds L = 8 at k = 7, 8 (output in `runs/verify_long.txt`).

## Closest earlier result and what stays open

Bytsko, arXiv:math/0412482, Prop. 6: exactly two regular U_q(sl2)-invariant R-matrices of spin 3/2 when q is not a root of unity. New here are all roots of unity
k >= 7 without exceptions, the commutator condition on the constrained periodic chain, and completeness at k = 7. The solutions themselves were known.

arXiv:2605.28946 reports three points found numerically at levels 8 and 9, without couplings. The theorem excludes a third point. We do not know where the reported one came from.
Nothing in the question as stated stays open. Q_3 with an extra local term is not treated.
""")
json.dump({
[setup field],"claim":"negative result",
"title":"No: exactly two boost solutions for every k >= 8 (TL and Fateev-Zamolodchikov), three only at k = 7",
"open_part":"The whole question: whether [Q_2,Q_3]=0 has exactly three projective solutions for each k >= 7. The answer is no, and the full solution set is determined for every k >= 7.",
"builds_on":"None",
"result":"The count of three is false for every $k \\ge 8$. Let $g=\\pi/(k+2)$. For every $k \\ge 8$ the nonzero couplings, real or complex, with $[Q_2,Q_3]=0$ for all large even $L$ are exactly two projective points: Temperley-Lieb $[1:1:1]$ and Fateev-Zamolodchikov $[\\cot g : \\cot g+\\cot 2g : \\cot g+\\cot 2g+\\cot 3g]$. For $k=7$ there are exactly three: these two and $[4(1+\\cos(\\pi/9)+\\cos(2\\pi/9)) : 5+4\\cos(\\pi/9) : 1]$, which has the couplings of the $U_q(G_2)$ R-matrix at $q=e^{i\\pi/18}$. The proof first shows that commutation at a single even length $L \\ge 2k+9$ is equivalent to a three-site identity. In the blocks of three spins this identity becomes a few binary forms in $\\alpha-\\beta$ and $\\beta-\\gamma$ with coefficients in $\\mathbb{Q}(t)$, $t=2\\cos g$. Their resultant factors completely and has no zero at any level $k \\ge 8$. This contradicts the numerical remark in the source paper about three points at levels 8 and 9, and direct periodic chains at these levels also give two.",
"checker_note":"All polynomial identities and root counts are checked in exact arithmetic over Q(t) and over the cubic field of 2cos(pi/9). Separate floating-point periodic chains at k = 7, 8, 9, 10, 12, 20, built without 6j symbols, give the same counts, with negative controls.",
"sources":[
"Constrained integrability and anyonic chains, arXiv:2605.28946, https://arxiv.org/abs/2605.28946, Secs. 5.2, 6.5 and 6.6: the question, the k = 7 couplings and the footnote on levels 8 and 9",
"A. Bytsko, arXiv:math/0412482, https://arxiv.org/abs/math/0412482, Prop. 6: two regular R-matrices of spin 3/2 for q not a root of unity",
"arXiv:hep-th/9502039, https://arxiv.org/abs/hep-th/9502039, eq. (1): spectral decomposition of the U_q(G2) R-matrix",
"arXiv:2607.29660, https://arxiv.org/abs/2607.29660, Theorem 1: sufficiency of the Reshetikhin condition for ordinary tensor-product chains (context only)"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0",
"notes":[
"Method: closed-walk lemma and trace-preserving projection reduce the chain to a three-site identity, then resultants block by block.",
"Hypotheses: k >= 7, periodic chain, Q_3 with zero extra local term as in the question, complex couplings allowed.",
"Closest earlier result: arXiv:math/0412482, Prop. 6 (Yang-Baxter equation, q not a root of unity, two solutions). New: every root of unity k >= 7 without exceptions, the commutator condition on the constrained chain, completeness at k = 7.",
"The solutions themselves were known. The three k = 7 points are in arXiv:2605.28946, where the printed triples have alpha and gamma exchanged relative to P_1 and P_3.",
"Open: the origin of the third point reported numerically at levels 8 and 9, and Q_3 with an extra local term."],
[setup field]},open('summary.json','w'),indent=1)
r=json.load(open('summary.json'));print(len(r['title']))
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/2605.28946 : Secs. 5.2, 6.5 and 6.6 read again for the definition of Q_3, eqs. (107), (108) and the footnote.
- https://arxiv.org/abs/math/0412482 : Prop. 6 with its proof read again. q is not a root of unity there.
- https://arxiv.org/abs/hep-th/9502039 : eq. (1) read again for the G2 comparison.
- https://arxiv.org/abs/2607.29660 : Theorem 1 read again. Ordinary spin chains only.
- Three fresh web searches (spin-3/2 anyonic chain counts, personal pages and Zenodo, general classification theorems). No earlier count at roots of unity found.
E
D=$(date -u "+%Y-%m-%d %H:%M"); cat >> log.md <<E
- 2026-12-24 23:56. Main session started. Public issue search: no solution posted.
- 2026-12-25, before $D. Block-by-block elimination over Q(t). All forms factor, so resultants settle every k >= 8 without exceptional levels.
- 2026-12-25, before $D. k = 7 settled in the cubic field Q(2cos(pi/9)).
- 2026-12-25, before $D. First run of the projection-lemma test failed (dimension 34 instead of 30 at k = 7). Cause: rounding noise of zero products entered the basis. Fixed in the test, error now about 1e-15.
- $D. Reduction proved in full. Periodic chains with independent projectors agree (up to L = 8). Deliverables written.
E
timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; timeout 300 python3 -I verify.py --long > runs/verify_long.txt 2>&1; echo exit $?
grep -c "\[ok\]" check_output.txt; grep -E "FAILED|displayed|CLAIM" check_output.txt
grep -n ";" README.md proof.md log.md sources.md summary.json | cut -c1-120; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]" -r . | head; sed -n '/Lemma 3/,/Corollary 4/p' proof.md | head -50 | cut -c1-200
python3 -I /TOOLS/list_issues.py PC-4416 | head -3; date -u; ls -R . | head -20; grep -n "user\|/lvm" -r . | head -3

description:
Finalize deliverables, rerun checks, scan prose and issues
````

### TOOL RESULT  2026-12-25T00:05:23

````
[]
99
exit 0
exit 0
53
   [ok] claim 3: k = 7: the cubic of degree 1 in al is the one displayed in the proof  (1s)
CLAIM 1: PASS  for every k >= 8 there are at most two solutions: TL, and one point on the line l = 0
CLAIM 2: PASS  TL and FZ solve the local condition for every k >= 8
CLAIM 3: PASS  for k = 7 the solutions are exactly TL, FZ and the G2 point
CLAIM 4: PASS  the count "three for each k >= 7" is false, it holds only at k = 7
CLAIM 5: PASS  projection lemma of the reduction, numerical test
CLAIM 6: PASS  periodic chains at k = 7, 8, 9, 10, 12, 20 give the same counts, numerical test
**Lemma 3.** If C in the algebra generated by all P_{j,1}, P_{j,2} has the form M_1 - M_2 with M in B_2, then C = A_1 - A_2 with A in span(P_0,P_1,P_2,P_3).

*Proof.* Let R_2 = span(P_0,...,P_3) = End(V x V) inside B_2, and let R_3 in B_3 be the algebra generated by the P_{j,1} and P_{j,2}. It lies in End(V^3).
Both are closed under the adjoint. On B_m use the positive trace tau_m(X) = sum_{a,c} d_a d_c tr(X_{ac}) and the inner product tau_m(X^* Y). Let E_m be the
orthogonal projection of B_m onto R_m (m = 2, 3).

*Partial trace.* For Y in End(V^3) let Phi(Y) in End(V^2) be the closure of the last strand. Its entries in path space are

Phi(Y)(a,b,c -> a,b',c) = sum_{d ~ c} (d_d/d_c) Y(a,b,c,d -> a,b',c,d).

Indeed id_a x Y is a combination of maps that factor through one height d, with path (a,b,c,d) in and path (a,b',c',d) out. Closing the last strand leaves the
two paths of length 2 and, between them, the closure of c x V -> d -> c' x V. This is a morphism c -> c' of simple objects, so it is zero for c != c'. For c = c' it
is a number times id_c, and taking the full trace gives the number d_d/d_c.

*First embedding.* Let M in B_2 and Y in R_3. M_1 keeps c and d, so
tau_3(Y^* M_1) = sum_{a,c} d_a d_c sum_{b,b'} conj( sum_d (d_d/d_c) Y(a,b,c,d -> a,b',c,d) ) M(a,b,c -> a,b',c) = tau_2(Phi(Y)^* M).
Since Phi(Y) is in End(V x V) = R_2, we may replace M by E_2(M). So tau_3(Y^* M_1) = tau_3(Y^* E_2(M)_1) for all Y in R_3. As E_2(M)_1 is in R_3, this says
E_3(M_1) = E_2(M)_1.

*Second embedding.* Let r_m be the conjugation of B_m by the reversal of paths. It preserves tau_m. By (R), r_2 fixes every P_j, and r_3 exchanges P_{j,1} and P_{j,2}.
So r_3 maps R_3 onto itself and commutes with E_3, and E_2 r_2 = E_2. Also M_2 = r_3( r_2(M)_1 ). Hence
E_3(M_2) = r_3( E_2(r_2 M)_1 ) = r_3( E_2(M)_1 ) = E_2(M)_2.

Now C is in R_3, so C = E_3(C) = E_2(M)_1 - E_2(M)_2. Take A = E_2(M). QED

**Corollary 4.** If [Q_2,Q_3] = 0 for one even L >= 2k+9, then
0 issue(s) name PC-4416
Fri Dec 25 00:05:23 UTC 2026
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
verify.py

./runs:
verify_long.txt
./log.md:13:- 2026-12-25, before 2026-12-25 00:05. Block-by-block elimination over Q(t). All forms factor, so resultants settle every k >= 8 without exceptional levels.
./summary.json:7: "result": "The count of three is false for every $k \\ge 8$. Let $g=\\pi/(k+2)$. For every $k \\ge 8$ the nonzero couplings, real or complex, with $[Q_2,Q_3]=0$ for all large even $L$ are exactly two projective points: Temperley-Lieb $[1:1:1]$ and Fateev-Zamolodchikov $[\\cot g : \\cot g+\\cot 2g : \\cot g+\\cot 2g+\\cot 3g]$. For $k=7$ there are exactly three: these two and $[4(1+\\cos(\\pi/9)+\\cos(2\\pi/9)) : 5+4\\cos(\\pi/9) : 1]$, which has the couplings of the $U_q(G_2)$ R-matrix at $q=e^{i\\pi/18}$. The proof first shows that commutation at a single even length $L \\ge 2k+9$ is equivalent to a three-site identity. In the blocks of three spins this identity becomes a few binary forms in $\\alpha-\\beta$ and $\\beta-\\gamma$ with coefficients in $\\mathbb{Q}(t)$, $t=2\\cos g$. Their resultant factors completely and has no zero at any level $k \\ge 8$. This contradicts the numerical remark in the source paper about three points at levels 8 and 9, and direct periodic chains at these levels also give two.",
./summary.json:17:  "Method: closed-walk lemma and trace-
[... 98 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:05:27

````
command:
cd /WORK; sed -i 's/^- 2026-12-25, before 2026-12-25 00:05\./- 2026-12-25, by 00:05./' out/log.md; tail -5 out/log.md | cut -c1-120; python3 -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; echo "DONE: all deliverables written 2026-12-25 00:06 UTC, verdict [setup value]" >> notes.md

description:
Tidy log and confirm the verdict
````

### TOOL RESULT  2026-12-25T00:05:27

````
- 2026-12-24 23:56. Main session started. Public issue search: no solution posted.
- 2026-12-25, by 00:05. Block-by-block elimination over Q(t). All forms factor, so resultants settle every k >= 8 withou
- 2026-12-25, by 00:05. k = 7 settled in the cubic field Q(2cos(pi/9)).
- 2026-12-25, by 00:05. First run of the projection-lemma test failed (dimension 34 instead of 30 at k = 7). Cause: roun
- 2026-12-25 00:05. Reduction proved in full. Periodic chains with independent projectors agree (up to L = 8). Deliverab
[setup value]
````

## ASSISTANT  2026-12-25T00:05:29

Done.

## USER  2026-12-25T00:16:23

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T00:16:28

````
command:
cd /WORK; date -u; ls -la --time-order=x . out 2>/dev/null | head -5; ls -la notes_review.md out; wc notes_review.md; head -c 15000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-4416 | head -5

description:
Read the review and recheck public issues
````

### TOOL RESULT  2026-12-25T00:16:29

````
Fri Dec 25 00:16:28 UTC 2026
-rw-rw-r-- 1 user user 8192 Dec 25 00:16 notes_review.md

out:
total 72
drwxrwxr-x 3 user user  4096 Dec 25 00:05 .
drwxrwxr-x 7 user user  4096 Dec 25 00:16 ..
-rw-rw-r-- 1 user user  2274 Dec 25 00:05 README.md
-rw-rw-r-- 1 user user  6188 Dec 25 00:05 check_output.txt
-rw-rw-r-- 1 user user  1862 Dec 25 00:05 log.md
-rw-rw-r-- 1 user user 15700 Dec 25 00:05 proof.md
-rw-rw-r-- 1 user user  3227 Dec 25 00:05 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 00:02 runs
-rw-rw-r-- 1 user user  2077 Dec 25 00:05 sources.md
-rw-rw-r-- 1 user user 20343 Dec 25 00:05 verify.py
  66 1518 8192 notes_review.md
[setup line removed]
Closest earlier result: Bytsko, arXiv:math/0412482, Prop. 6: for q not a root of unity, exactly two regular U_q(sl2)-invariant solutions of the Yang-Baxter equation at spin 3/2. It does not cover roots of unity, the path space or the commutator condition.
[setup line removed]

# Review report on the result for PC-4416

## 1. Does it settle the whole question?

The question, part by part.

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Integer k >= 7, unitary SU(2)_k, periodic spin-3/2 chain, even L, cyclic fusion paths | settled, same model | Proof Section 2. All k >= 7 are treated. k = 7 in a cubic field, k >= 8 as one family in t = 2cos(pi/(k+2)). |
| h_i = alpha P_1 + beta P_2 + gamma P_3 modulo a constant, Q_2 = sum h_i | settled, same quantity | Proof Section 1. |
| Q_3 = sum ([h_i,h_{i+1}] + [h_i,h_{i+2}]), periodic, zero extra local term | settled, same quantity | Section 3. The term [h_i,h_{i+2}] is zero on path space. I confirmed this on my own chains (maximum entry 0). |
| [Q_2,Q_3] = 0 for all sufficiently large even L | settled | Theorem part 1. One even L >= 2k+9 is equivalent to the local condition, which gives every even L >= 4. |
| Nonzero real triples, exactly three isolated points in RP^2 for each k >= 7? | settled, answer NO | Three points at k = 7. Exactly two (TL and FZ) at every k >= 8. Proved for complex triples, which is stronger than asked. |

No word of the question is narrowed. "For all k" stays "for all k". The claim "full solution" is right.

## 2. What I checked, with my own numbers

All of my code is in `ref/` and was written from the textbook Racah formula for the q-6j symbol. It shares no code with the submission.

1. **Projectors.** F matrices are orthogonal to 1.3e-15 for k = 6, 7, 8, 9, 12. P_0 equals the Temperley-Lieb form with sign (-1)^((b-b')/2) to 7e-16. The sign is a diagonal change of basis.
2. **Periodic chain, direct (no reduction).** I fitted the cubic conditions of [Q_2,Q_3] = 0 and counted common zeros by the Hilbert function in degrees 4 to 7.
   - k = 7: 4 cubics, corank 3 in every degree, for L = 4 (dimension 140) and L = 6 (dimension 1142).
   - k = 8: 5 cubics, corank 2 in every degree, for L = 4 (184) and L = 6 (1704). Smallest kept singular value 0.19, next 2e-15.
   - k = 9: 5 cubics, corank 2 in every degree, for L = 4 (228) and L = 6 (2284).
   - Residuals at L = 6: TL 4e-15, FZ 3e-15 at all three levels. The third k = 7 point: 5e-15 at k = 7, 0.80 at k = 8, 0.87 at k = 9.
   The count includes complex points and multiplicities. So at k = 8 and 9 there are exactly two points, both simple.
3. **Local condition, own code, k = 6 to 120.** Corank 3 at k = 7 and corank 2 at every k from 8 to 120 in degrees 4, 5, 6. TL and FZ residuals are below 1e-10 at every level (at most 5e-16 at the 13 levels I printed). No exceptional level.
4. **Displayed identities of Section 5**, at k = 8, 11, 30 with my F matrices. a1-a2 = -2x^3/(t^2-2)^2 and a2-a3 = -2y^3/(t^2(t^2-3)^2) agree to 12 digits. All entries of block 5/2 lie in span(l qA, l qB) to 1e-14 and both occur. On the line l = 0 the only common root of block 3/2 is al = -t^2(t^2-1) (for example -9.47213595 at k = 8). sympy'
[... 4885 more characters cut ...]
````

## ASSISTANT  2026-12-25T00:16:39

I'm checking each point against the paper and my own code before editing. That includes the k = 6 label slips, and file timestamps for the log times.

### TOOL CALL Bash  2026-12-25T00:16:46

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py 2605.28946"
$P --grep "verify numerically\|generic and we find" | cut -c1-900; $P --grep "psu}(2)_{8\|psu}(2)_{k\|automorphism" | cut -c1-500 | head -8
cat > work/k6.py <<'E'
import sys, numpy as np, itertools
src=open(sys.argv[1]).read(); ns={'__name__':'v'}; exec(compile(src,'v','exec'),ns)
# residual function from the same chain code, evaluated at k=6
src2=src.replace("    R = dict(TL=","    global EV; EV = ev\n    R = dict(TL="); ns={'__name__':'v'}; exec(compile(src2,'v','exec'),ns)
for L in (4,6):
    ns['chain'](6,L); ev=ns['EV']; r=2**.5
    for nm,p in {'line a=b+g':(1.7,.7,1),'line a+b=g (printed 104)':(.3,.7,1),'102a printed':((4-r)/7,(5-3*r)/7,1),'102a swapped ab':((5-3*r)/7,(4-r)/7,1),
      '102b printed':((2+3*r)/7,(3+r)/7,1),'102b swapped ab':((3+r)/7,(2+3*r)/7,1),'103':(0,0,1)}.items(): print(L,nm,'%.1e'%ev(p))
ns['chain'](7,6); ev=ns['EV']; c,d=np.cos(np.pi/9),np.cos(2*np.pi/9)
for nm,p in {'107':(3+3*c+2*d,3+2*c+2*d,2+c+2*d),'108':(1,5+4*c,4*(1+c+d))}.items():
    p=np.array(p)/max(p); print(nm,'printed %.1e reversed %.1e'%(ev(p),ev(p[::-1])))
E
python3 -I work/k6.py out/verify.py
grep -n "between\|, by" out/log.md | cut -c1-200
ls -l --time-style=+%H:%M:%S runs work out dl | awk '{print $6,$7}' | sort | tr '\n' ' '
grep -n "Rational(361" -B2 -A2 out/verify.py | cut -c1-200; tail -n 12 out/README.md; cat out/log.md | wc -l

description:
Verify the reviewer's points with sources and own chain code
````

### TOOL RESULT  2026-12-25T00:16:46

````
chain k=6 L=4 dim=96: cubic conditions 2, quartic rank 6 of 15 (smallest kept 2.1e-01, next 0.0e+00), residuals TL 6e-16 FZ 4e-16 G2 2e-02
4 line a=b+g 2.1e-15
4 line a+b=g (printed 104) 1.0e-02
4 102a printed 8.6e-02
4 102a swapped ab 1.2e-16
4 102b printed 8.6e-02
4 102b swapped ab 3.6e-16
4 103 1.8e-16
   chain k=6 L=6 dim=640: cubic conditions 2, quartic rank 6 of 15 (smallest kept 2.1e-01, next 0.0e+00), residuals TL 9e-16 FZ 5e-16 G2 2e-02
6 line a=b+g 2.5e-15
6 line a+b=g (printed 104) 1.1e-02
6 102a printed 8.7e-02
6 102a swapped ab 1.2e-16
6 102b printed 8.7e-02
6 102b swapped ab 4.5e-16
6 103 1.9e-16
   chain k=7 L=6 dim=1142: cubic conditions 4, quartic rank 12 of 15 (smallest kept 3.6e-03, next 0.0e+00), residuals TL 8e-16 FZ 4e-16 G2 6e-16
107 printed 3.2e-02 reversed 4.5e-16
108 printed 8.3e-02 reversed 5.8e-16
3:- 2026-12-24, between 23:10 and 23:13. Local commutator condition at 60 digits: 3 solutions at k = 7, only 2 at k = 8, 9, 10, 11, 20, 50.
13:- 2026-12-25, by 00:05. Block-by-block elimination over Q(t). All forms factor, so resultants settle every k >= 8 without exceptional levels.
14:- 2026-12-25, by 00:05. k = 7 settled in the cubic field Q(2cos(pi/9)).
15:- 2026-12-25, by 00:05. First run of the projection-lemma test failed (dimension 34 instead of 30 at k = 7). Cause: rounding noise of zero products entered the basis. Fixed in the test, error now a
                      00:00:11 alpha.log 00:00:11 alpha.py 00:00:11 k7.py 00:02:52 runs 00:05:13 README.md 00:05:13 proof.md 00:05:13 summary.json 00:05:13 sources.md 00:05:13 verify.py 00:05:17 check_output.txt 00:05:27 log.md 00:16:46 k6.py 23:12:03 probe1.log 23:12:07 p1_0.log 23:12:07 p1_10.log 23:12:07 p1_11.log 23:12:07 p1_20.log 23:12:07 p1_50.log 23:12:07 p1_6.log 23:12:07 p1_7.log 23:12:07 p1_8.log 23:12:07 p1_9.log 23:12:55 ch_7,4.log 23:12:55 ch_7,6.log 23:12:55 ch_8,4.log 23:12:55 ch_9,4.log 23:12:56 ch_8,6.log 23:12:57 ch_9,6.log 23:12:59 ch_12,6.log 23:13:05 ch_7,8.log 23:13:14 ch_8,8.log 23:13:18 generic.log 23:14:00 ex_7.log 23:14:00 ex_8.log 23:14:01 ex_9.log 23:14:33 exc.log 23:43:03 ver 23:57:47 alg.py 23:57:49 eqs.pkl 23:58:00 alg.log 23:58:12 an.py 23:59:05 an.log 101-    print('   %d irreducible factors must not vanish, largest root below 2 is about %.4f, 2cos(pi/10) = 1.9021' % (len(bad), worst))
102-    ok = all(Poly(f, t).count_roots(Rational(19, 10), 2) == (1 if sy.expand(f-(t-2)) == 0 or sy.expand(f+t-2) == 0 else 0) for f in bad)
103:    check(1, ok and Rational(19, 10)**2 < Rational(361, 100)+Rational(1, 10**9) and 5 > Rational(222, 100)**2,
104-          'Sturm counts: no factor vanishes for 19/10 <= t < 2, and 2cos(pi/10)^2 = (5+sqrt 5)/2 > (19/10)^2')
105-    # negative controls: a wrong direction and the undeformed value t = 2

## Reproduce

`python3 -I verify.py` (a few seconds, output in `check_output.txt`). `python3 -I verify.py --long` adds L = 8 at k = 7, 8 (output in `runs/verify_long.txt`).

## Closest earlier result and what stays open

Bytsko, arXiv:math/0412482, Prop. 6: exactly two regular U_q(sl2)-invariant R-matrices of spin 3/2 when q is not a root of unity. New here are all roots of unity
k >= 7 without exceptions, the commutator condition on the constrained periodic chain, and completeness at k = 7. The solutions themselves were known.

arXiv:2605.28946 reports three points found numerically at levels 8 and 9, without couplings. The theorem excludes a third point. We do not know where the reported one came from.
Nothing in the question as stated stays open. Q_3 with an extra local term is not treated.
16
````

## ASSISTANT  2026-12-25T00:16:51

The reviewer is right about k = 6: (104) and (102) hold in my chain only with the labels changed. The introduction quote hasn't turned up yet, so I'll find the exact wording before quoting it.

### TOOL CALL Bash  2026-12-25T00:16:53

````
command:
P="python3 -I /TOOLS/read_paper.py 2605.28946"
$P --lines 28-60 | grep -n -i "numerical\|generic\|isolated" | grep -o -i ".\{260\}isolated.\{160\}\|.\{200\}generic.\{200\}" | head; echo ---; $P --grep "generic" | cut -c1-120; echo ---; $P --grep "86" | cut -c1-420 | head -6; echo ---; $P --grep "psu" | cut -c1-330 | head -8

description:
Find the paper's exact wording on levels 8 and 9
````

### TOOL RESULT  2026-12-25T00:16:54

````
ains up to spin-1 [ 126 ] . For $k\geq 6$ it is possible to form spin-$\frac{3}{2}$ anyonic chains. The case $k=6$ has an extra symmetry and so we find a large number of integrable spin-$\frac{3}{2}$ chains in this case. $k\geq 7$ is generic and we find three isolated integrable points, which we also verify numerically for $k=8,9$. Finally, in section 7 we consider several further fusion categories, where we review and exten
---
   44: In section 6 we review $\mathfrak{su}(2)_{k}$ anyonic chains, a large family of models which generalize the golde
  765: Form the operators $Q_{2}^{(\Pi)}$ and $Q_{3}^{(\Pi)}$ using ( 76 ). One should choose a spin chain of high enoug
---
  149: This may be stated more precisely as follows: it was shown in [ 77 ] that while the excitations in the bulk of a Levin-Wen model [ 82 ] (which are realizations of a Turaev-Viro TQFT [ 71 ] ) are associated with objects in the monoidal center of a unitary tensor category $\mathcal{C}$ (which necessar
  876: (86)
  880: The $F$-symbols of all $\mathfrak{su}(2)_{k}$ fusion categories are known, and can be expressed in terms of $q$-deformed factorials [ 75 ] . In this section for numerical calculations we use the $F$-symbols of Anyonica [ 124 ] . Anyonic chains based on $\mathfrak{su}(2)_{k}$ up to spin-$1$ were anal
  929: This case contains no new physics beyond the Fibonacci fusion category discussed in section 4 . Indeed, the only non-trivial choices of external object are $a=\boldsymbol{\frac{1}{2}}$ and $a=\boldsymbol{1}$, see table 1 . The adjacency diagrams for the corresponding constrained Hilbert spaces are s
  931: The choice $a=\boldsymbol{1}$ leads to a Hilbert space which decomposes into two independent Rydberg atom Hilbert spaces $V^{\boldsymbol{1}}=V_{\text{Rydberg}}^{(0,1)}\oplus V_{\text{Rydberg}}^{(1/2,3/2)}$, and so has dimension $\sim 2\varphi^{L}$. On this Hilbert space the projector $\mathrm{P}^{\b
  956: In this case there are two independent non-trivial anyonic chains to consider, one from considering a spin-1/2 external object $a=\boldsymbol{\frac{1}{2}}$, and one from considering the spin-1 external object $a=\boldsymbol{1}$. We note that the choice $a=\boldsymbol{\frac{3}{2}}$ leads to equivalen
---
  852: We see that in this example, and indeed for all $k$, the integer sector $\mathfrak{psu}(2)_{k}$ is closed. Furthermore the $\{\boldsymbol{0},\boldsymbol{\frac{1}{2}}\}\simeq\mathbb{Z}_{2}$ sector is closed. In fact, for all odd $k$ the fusion algebra decomposes as
  854: $\mathfrak{su}(2)_{2k+1}=\mathfrak{psu}(2)_{2k+1}\times\mathbb{Z}_{2},\qquad k=1,2,\dots,$
  858: and so all non-trivial dynamical information is contained in $\mathfrak{psu}(2)_{2k+1}$. For example, in table 1 we see that the integer sector is equivalent to the fusion algebra of the Fibonacci fusion category, and so we have $\mathfrak{psu}(2)_{3}\simeq\text{Fib}$. There is a subtle even/odd eff
  870: Table 2: Fusion rules for $\mathfrak{psu}(2)_{4}$ (left) and $\mathfrak{psu}(2)_{5}$ (right).
  971: $a=\boldsymbol{1}$ .  This choice of external object leads to a constrained Hilbert space described by the adjacency graph in figure 12 . We note that there are two connected components, and so the Hilbert space decomposes $V^{\boldsymbol{1}}_{\mathfrak{su}(2)_{4}}=V_{\text{int}}\oplus V_{\text{half
  990: where the operators $H^{\text{int}}$ and $H^{\text{half-int}}$ can be considered independently. We have the isomorphism $\mathfrak{psu}(2)_{4}\simeq\text{Rep}(D_{3})$, the algebra describing fusion of the irreps of the dihedral group $D_{3}$. Therefore we can identify $H_{\text{int}}$ with the $D_{3
  999: ### 6.4 $\mathfrak{su}(2)_{5}=\mathbb{Z}_{2}\times\mathfrak{psu}(2)_{5}$
 1001: Due to the decomposition $\mathfrak{su}(2)_{5}=\mathbb{Z}_{2}\times\mathfrak{psu}(2)_{5}$, it suffices to consider the integer sector $\mathfrak{psu}(2)_{5}=\{\boldsymbol{0},\boldsymbol{1},\boldsymbol{2}\}$, whose fusion rules are shown in table 2 . In this case there is a single un
[... 17 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:17:38

````
command:
cd /WORK/out
cat > ../work/fix.py <<'E'
import json,sys
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('verify.py',[
("ok and Rational(19, 10)**2 < Rational(361, 100)+Rational(1, 10**9) and 5 > Rational(222, 100)**2,",
 "ok and 2*Rational(19, 10)**2 - 5 == Rational(222, 100) and Rational(222, 100)**2 < 5,"),
("# ---------------------------------------------------------------- numerical part, no 6j symbols",
"""def exact_g2_at_nine():
    # k = 9, n = 11: cot(m pi/11) = i (w^m+1)/(w^m-1) with w = exp(2 pi i/11). G2 point at a = 2 pi/11, so cot(m a) = c(2m)
    w = sy.symbols('w'); phi = Poly(sum(w**i for i in range(11)), w); c = lambda m: (w**m+1)/(w**m-1)
    zero = lambda e: Poly(sy.numer(sy.together(e)), w).rem(phi).is_zero
    fz = (c(1), c(1)+c(2), c(1)+c(2)+c(3)); s27, s7, s14 = c(2)+c(12), c(2)+c(12)-c(8), c(12)
    check(2, all(zero(u-v) for u, v in zip((s14, s27, s7), fz)) and not zero(s27*fz[1]-s7*fz[0]),
          'k = 9: the G2 point at a = 2pi/11 with spins 1, 2, 3 <-> 14, 27, 7 equals FZ (control: the matching 27, 7, 14 differs)')

# ---------------------------------------------------------------- numerical part, no 6j symbols"""),
("    H = [sum(r) for r in h]; W =","    H = [sum(r) for r in h]; sym = max(abs(X-X.T).max() for X in H); anti = 0.0; W ="),
("        QW = Q@W\n","        QW = Q@W; Z = Q if b == c else Q + sum(com(h[c][i], h[b][(i+1) % L]+h[b][(i+2) % L]) for i in range(L))\n        anti = max(anti, abs(Z+Z.T).max())\n"),
("    return rk, rk4, R\n","    R.update(ev=lambda p: ev(np.array(p)/max(map(abs, p))), parity=max(sym, anti))\n    return rk, rk4, R\n"),
("    exact_generic(); exact_seven()\n","    exact_generic(); exact_seven(); exact_g2_at_nine()\n"),
("        check(6, (R['G2'] < 1e-11) == (k == 7),",
"""        check(6, R['parity'] < 1e-11, 'k=%d L=%d: Q2 is symmetric and Q3 is antisymmetric' % (k, L))
        if k == 7 and L == 6:
            c, d = np.cos(np.pi/9), np.cos(2*np.pi/9); q = [(3+3*c+2*d, 3+2*c+2*d, 2+c+2*d), (1, 5+4*c, 4*(1+c+d))]
            check(6, all(R['ev'](p[::-1]) < 1e-11 and R['ev'](p) > 1e-3 for p in q), 'labels in arXiv:2605.28946: (107), (108) hold after al <-> ga, not as printed')
        check(6, (R['G2'] < 1e-11) == (k == 7),"""),
("    T = {1: 'for every","""    R = chain(6, 6)[2]['ev']; r = 2**.5; p = [((4-r)/7, (5-3*r)/7, 1), ((2+3*r)/7, (3+r)/7, 1)]
    check(6, all(R((b, a, c)) < 1e-11 and R((a, b, c)) > 1e-3 for a, b, c in p) and R((0, 0, 1)) < 1e-11,
          'labels in arXiv:2605.28946, k = 6: (102) holds after al <-> be, not as printed, (103) holds as printed')
    check(6, all(R((1+b, b, 1)) < 1e-11 and R((1-b, b, 1)) > 1e-3 for b in (.7, -.4, 2.3)), 'labels, k = 6: the line is al = be + ga, the printed (104) fails')
    T = {1: 'for every"""),
])
ed('proof.md',[
("Extend a,b,c,d to a closed walk of length L in Gamma: go back along c,b,a","Extend a,b,c,d to a closed walk of length L >= 6 in Gamma: go back along c,b,a"),
("So the answer to the question is NO.","""Here Q_3 has zero extra local term, as in the question. Proposition 5 in Section 7 shows that an extra two-site term in span(P_1,P_2,P_3) adds no solution.

So the answer to the question is NO."""),
("So it adds no third point there.","So it adds no third point there (checked exactly in the field of 11th roots of unity)."),
("""- arXiv:2605.28946, Sec. 6.6, gives the three points at k = 7 and expects three for arbitrary k. A footnote reports three found numerically at levels 8 and 9.
  No couplings are printed for those levels, and the origin of a third point there is not known to us. The theorem excludes it. Direct periodic chains, built without 6j symbols, also
  give a count of two at k = 8 and 9 (claim 6). In the printed k = 7 triples (107) and (108) al and ga are exchanged relative to the labels P_1 and P_3.
""","""**The conflict with the posing paper.** arXiv:2605.28946 says in its introduction: "k >= 7 is generic and we find three isolated integrable points, which we also verify
numerically for k=8,9." Sec. 6.6 says: "We expect three isolated integrable points to be the general situation for spin-3/2 chains of arbitrary k, since the su(2)_6 case had
extra symmetry." (The mathematical notation of the quotes is written in plain text.) The theorem contradicts both sentences for k >= 8. The paper prints no couplings at k = 8, 9, so
the reported third point cannot be tested and its origin is not known to us. Three facts bear on it.
- Direct periodic chains, built without 6j symbols and without the reduction, also give two at k = 8 and 9, complex points included (claim 6).
- Q_3 in the paper may contain an extra local term. A term in the span of the projectors does not help:

  **Proposition 5.** Let q_i be any (complex) combination of P_{1,i}, P_{2,i}, P_{3,i}, the same for all i. If [Q_2, Q_3 + sum_i q_i] = 0, then [Q_2,Q_3] = 0.

  *Proof.* In the path basis all P_{j,i} are real symmetric matrices. So Q_2 and q = sum_i q_i are symmetric under transposition, and Q_3, a sum of commutators of symmetric matrices, is
  antisymmetric. Then [Q_2,Q_3] is symmetric and [Q_2,q] is antisymmetric. Their sum is zero, so both vanish. QED

- The footnote in Sec. 6.6 names psu(2)_8 and psu(2)_9. For even k the integer sector psu(2)_k has no object equivalent to spin 3/2, because the
  identification j <-> k/2-j sends 3/2 to 5/2 at k = 8. So the setting of the footnote at level 8 is unclear.

**Labels in the posing paper.** With P_j the projector onto channel j, some printed couplings hold only after a relabelling (tested on periodic chains with L = 6).
- k = 7: (107) and (108) hold after al <-> ga and fail as printed. The decimals of d_1 and d_3 in (105) are exchanged as well.
- k = 6: the points (102) hold after al <-> be and fail as printed. The line of solutions is al = be + ga, while (104) prints al + be = ga. (103) holds as printed.

**Closest earlier result.**
"""),
])
ed('README.md',[
("So \"exactly three isolated","Scope: Q_3 has zero extra local term, as the question states. An extra two-site term in the span of P_1, P_2, P_3 adds no solution (`proof.md`, Proposition 5).\nOther extra terms are not treated.\n\nSo \"exactly three isolated"),
("Periodic chains give the same counts at k = 7, 8, 9, 10, 12, 20. (Numerical","Periodic chains give the same counts for L = 4 at k = 7, 8, 9, 10, 12, 20 and for L = 6 at k = 7, 8, 9, 10. (Numerical"),
("""arXiv:2605.28946 reports three points found numerically at levels 8 and 9, without couplings. The theorem excludes a third point. We do not know where the reported one came from.
Nothing in the question as stated stays open. Q_3 with an extra local term is not treated.""",
"""arXiv:2605.28946 says: "k >= 7 is generic and we find three isolated integrable points, which we also verify numerically for k=8,9." It prints no couplings for these levels.
The theorem excludes a third point there, and direct periodic chains give two. We do not know where the reported third point came from. An extra local term in the span of the projectors
cannot produce it. The footnote of the paper names psu(2)_8, which has no object equivalent to spin 3/2, so its setting is unclear. Details, and label slips in the printed couplings
at k = 6 and 7, are in `proof.md`, Section 7. Nothing in the question as stated stays open."""),
])
r=json.load(open('summary.json'))
def sub(k,a,b): assert r[k].count(a)==1,a; r[k]=r[k].replace(a,b)
sub('result','for all large even $L$ are exactly two','for all large even $L$ (zero extra local term, as in the question) are exactly two')
sub('result','This contradicts the numerical remark in the source paper about three points at levels 8 and 9, and direct periodic chains at these levels also give two.',
 'The source paper states three points for $k=8,9$ from numerics, without couplings. The theorem excludes a third point there, direct periodic chains also give two, and an extra local term in the span of the projectors cannot add one.')
sub('checker_note','Separate floating-point periodic chains at k = 7, 8, 9, 10, 12, 20, built','Separate floating-point periodic chains (L = 4 at k = 7, 8, 9, 10, 12, 20 and L = 6 at k = 7 to 10), built')
n=r['notes']; n[1]="Hypotheses: k >= 7, periodic chain, zero extra local term in Q_3 as in the question, complex couplings allowed. An extra two-site term in span(P_1,P_2,P_3) adds no solution (transposition argument)."
n[3]="The solutions themselves were known. In arXiv:2605.28946 the k = 7 triples (107), (108) have alpha and gamma exchanged, and at k = 6 (102) holds only after exchanging alpha and beta and the line is alpha = beta + gamma, not (104)."
n[4]="Open: the origin of the third point reported numerically at levels 8 and 9 (the footnote names psu(2)_8, which has no spin-3/2 object), and Q_3 with extra local terms outside the span of the projectors."
r['sources'][0]=r['sources'][0].replace("Secs. 5.2, 6.5 and 6.6: the question, the k = 7 couplings and the footnote on levels 8 and 9","Secs. 1, 5.2, 6.5 and 6.6: the question, the statements on levels 8 and 9, the k = 6 and k = 7 couplings")
json.dump(r,open('summary.json','w'),indent=1)
L=open('log.md').read().split('\n'); out=[]
for l in L:
    if 'between 23:10 and 23:13.' in l: l=l.replace('2026-12-24, between 23:10 and 23:13.','2026-12-24 23:12.')
    if ', by 00:05. Block-by-block' in l: l=l.replace('2026-12-25, by 00:05.','2026-12-24 23:59.')
    if ', by 00:05. k = 7 settled' in l: l=l.replace('2026-12-25, by 00:05.','2026-12-25 00:00.')
    if ', by 00:05. First run' in l: l='- 2026-12-25 00:02. Checker passes, L = 8 chains included. Its first run had failed in the projection-lemma test (dimension 34 instead of 30 at k = 7). Cause: rounding noise of zero products entered the basis. The test was corrected and its error is now about 1e-15.'
    out.append(l)
open('log.md','w').write('\n'.join(out))
E
python3 -I ../work/fix.py && { (timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo short $?) & (timeout 300 python3 -I verify.py --long > runs/verify_long.txt 2>&1; echo long $?) & wait; }
grep -E "FAILED|Error|CLAIM|time|labels|k = 9|Sturm" check_output.txt | cut -c1-190; grep -c "\[ok\]" check_output.txt; grep "antisym" check_output.txt | wc -l; grep -c "L=8.*ok\|\[ok\].*L=8" runs/verify_long.txt

description:
Apply all review fixes and rerun both checker modes
````

### TOOL RESULT  2026-12-25T00:17:45

````
short 0
[1]-  Done                    ( timeout 300 python3 -I verify.py > check_output.txt 2>&1; echo short $? )
long 0
[2]+  Done                    ( timeout 300 python3 -I verify.py --long > runs/verify_long.txt 2>&1; echo long $? )
   [ok] claim 1: Sturm counts: no factor vanishes for 19/10 <= t < 2, and 2cos(pi/10)^2 = (5+sqrt 5)/2 > (19/10)^2  (1s)
   [ok] claim 2: k = 9: the G2 point at a = 2pi/11 with spins 1, 2, 3 <-> 14, 27, 7 equals FZ (control: the matching 27, 7, 14 differs)  (1s)
   [ok] claim 6: labels in arXiv:2605.28946: (107), (108) hold after al <-> ga, not as printed  (3s)
   [ok] claim 6: labels in arXiv:2605.28946, k = 6: (102) holds after al <-> be, not as printed, (103) holds as printed  (4s)
   [ok] claim 6: labels, k = 6: the line is al = be + ga, the printed (104) fails  (4s)
CLAIM 1: PASS  for every k >= 8 there are at most two solutions: TL, and one point on the line l = 0
CLAIM 2: PASS  TL and FZ solve the local condition for every k >= 8
CLAIM 3: PASS  for k = 7 the solutions are exactly TL, FZ and the G2 point
CLAIM 4: PASS  the count "three for each k >= 7" is false, it holds only at k = 7
CLAIM 5: PASS  projection lemma of the reduction, numerical test
CLAIM 6: PASS  periodic chains at k = 7, 8, 9, 10, 12, 20 give the same counts, numerical test
time 4s
67
10
6
````

## ASSISTANT  2026-12-25T00:17:48

Both checker modes pass. Next come the log and sources entries and a last consistency scan.

### TOOL CALL Bash  2026-12-25T00:17:54

````
command:
cd /WORK/out
echo "- https://arxiv.org/abs/2605.28946 : Sec. 1 (statement on k >= 7 and k = 8, 9), Sec. 6.1 (integer sectors psu(2)_k) and eqs. (102) to (104), read for the comparison of labels." >> sources.md
python3 -I /TOOLS/read_paper.py 2605.28946 | grep -n "6\.[0-9]\|^.*## 6" | head -8
D=$(date -u "+%Y-%m-%d %H:%M"); cat >> log.md <<E

- $D. Revision after a review report. Public issue search repeated: no solution posted. All points were checked against the source paper and our own chains, then fixed:
  quotes and discussion of the conflict at k = 8, 9, Proposition 5 on an extra local term, label slips at k = 6 and 7, the arithmetic test in the root-count line, chain lengths,
  the exact G2 check at k = 9, the scope sentence. Times of three log entries that had ranges were set from file time stamps. No claim changed. Checker rerun in both modes, all pass.
E
sed -i '/^$/d' log.md; cat log.md | cut -c1-110; sed -n 1,14p README.md
grep -n ";" *.md summary.json | cut -c1-100; grep -nE "notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|user" -r . | cut -c1-120
python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),len(r['notes']));print(r['result'])"; sed -n '/## 7/,$p' proof.md | cut -c1-140
echo "Revision after review report done $D, verdict [setup value]" >> ../notes.md

description:
Finish log and sources, scan the deliverables
````

### TOOL RESULT  2026-12-25T00:17:54

````
31:  832: ## 6 Beyond Fibonacci $-$ $\mathfrak{su}(2)_{k}$
32:  882: ### 6.1 $\mathfrak{su}(2)_{2}=\text{Ising}$
33:  927: ### 6.2 $\mathfrak{su}(2)_{3}=\mathbb{Z}_{2}\times\text{Fib}$
34:  939: ### 6.3 $\mathfrak{su}(2)_{4}$
35:  999: ### 6.4 $\mathfrak{su}(2)_{5}=\mathbb{Z}_{2}\times\mathfrak{psu}(2)_{5}$
36: 1034: ### 6.5 $\mathfrak{su}(2)_{6}$
37: 1079: ### 6.6 $\mathfrak{su}(2)_{7}=\mathbb{Z}_{2}\times\mathfrak{psu}(2)_{7}$
# Log (UTC)
- 2026-12-24 23:10. Read the problem entry. No earlier solution is listed. Opened the source paper.
- 2026-12-24 23:12. Local commutator condition at 60 digits: 3 solutions at k = 7, only 2 at k = 8, 9, 10, 11,
- 2026-12-24 23:13. Direct periodic chains (k = 7, 8 with L = 4, 6, 8, k = 9 with L = 4, 6, k = 12 with L = 6)
- 2026-12-24 23:13. Exact elimination over Q(t), t = 2cos(pi/(k+2)): at most 2 solutions for k >= 8 except pos
- 2026-12-24 23:14. Dead end: a free 3-site term in Q_3 makes the test empty, since it can cancel Q_3.
- 2026-12-24 23:14. The printed k = 7 couplings hold only after exchanging alpha and gamma.
- 2026-12-24 23:14. Exact ranks modulo primes close k = 8 and k = 10. Closest earlier result found: math/04124
- 2026-12-24 23:15. Preparation finished. Decision: attempt a full negative answer.
- 2026-12-24 23:45. Prior-work search finished. No source gives the count two at roots of unity. Closest is ma
- 2026-12-24 23:45. The extra k = 7 point equals the U_q(G2) R-matrix Hamiltonian at a = pi/18 (40-digit check
- 2026-12-24 23:56. Main session started. Public issue search: no solution posted.
- 2026-12-24 23:59. Block-by-block elimination over Q(t). All forms factor, so resultants settle every k >= 8 
- 2026-12-25 00:00. k = 7 settled in the cubic field Q(2cos(pi/9)).
- 2026-12-25 00:02. Checker passes, L = 8 chains included. Its first run had failed in the projection-lemma te
- 2026-12-25 00:05. Reduction proved in full. Periodic chains with independent projectors agree (up to L = 8).
- 2026-12-25 00:17. Revision after a review report. Public issue search repeated: no solution posted. All poi
  quotes and discussion of the conflict at k = 8, 9, Proposition 5 on an extra local term, label slips at k = 
  the exact G2 check at k = 9, the scope sentence. Times of three log entries that had ranges were set from fi
# PC-4416: the boost count for spin-3/2 SU(2)_k anyonic chains is two for every k >= 8

**Answer: NO.** With g = pi/(k+2) and h = al P_1 + be P_2 + ga P_3, the nonzero couplings (real or complex) with [Q_2,Q_3] = 0 for all large even L are

- for every k >= 8 exactly two points: TL = [1:1:1] and FZ = [cot g : cot g+cot 2g : cot g+cot 2g+cot 3g],
- for k = 7 exactly three points: these two and [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1].

Scope: Q_3 has zero extra local term, as the question states. An extra two-site term in the span of P_1, P_2, P_3 adds no solution (`proof.md`, Proposition 5).
Other extra terms are not treated.

So "exactly three isolated points for each k >= 7" holds at k = 7 only. Commutation at one even length L >= 2k+9 already implies it at all even L >= 4.

## Claims

./log.md:13:- 2026-12-24 23:59. Block-by-block elimination over Q(t). All forms factor, so resultants settle every k >= 
./summary.json:7: "result": "The count of three is false for every $k \\ge 8$. Let $g=\\pi/(k+2)$. For every $k \\ge 8$ t
./summary.json:17:  "Method: closed-walk lemma and trace-preserving projection reduce the chain to a three-site identity,
./check_output.txt:6:   [ok] claim 1: resultant(qA,qB) = -t^4 (t^2-4)(t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4  (0s)
./runs/verify_long.txt:6:   [ok] claim 1: resultant(qA,qB) = -t^4 (t^2-4)(t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4  (0s)
./verify.py:77:    check(1, res == target, 'resultant(qA,qB) = -t^4 (t^2-4)(t^2-3)^4 (t^2-2)^6 (t^4-3t^2+1)^4'); note(re
./proof.md:157:Their resultant as binary forms is
./proof.md:180:**Remark (SU(2) limit).** At t = 2 the resultant vanishes and qA = 4(x+y)^2. The line x + y = 0 then carr
[setup value] nega
[... 3382 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:17:58

````
command:
cd /WORK/out; sed -i 's/Sec\. 6\.1 (integer sectors psu(2)_k)/the opening of Sec. 6 (integer sectors psu(2)_k)/' sources.md; tail -1 sources.md; tail -8 check_output.txt | cut -c1-60; python3 -I /TOOLS/list_issues.py PC-4416 | head -2

description:
Correct a section reference and do the last issue check
````

### TOOL RESULT  2026-12-25T00:17:59

````
- https://arxiv.org/abs/2605.28946 : Sec. 1 (statement on k >= 7 and k = 8, 9), the opening of Sec. 6 (integer sectors psu(2)_k) and eqs. (102) to (104), read for the comparison of labels.
   [ok] claim 6: labels, k = 6: the line is al = be + ga, th
CLAIM 1: PASS  for every k >= 8 there are at most two soluti
CLAIM 2: PASS  TL and FZ solve the local condition for every
CLAIM 3: PASS  for k = 7 the solutions are exactly TL, FZ an
CLAIM 4: PASS  the count "three for each k >= 7" is false, i
CLAIM 5: PASS  projection lemma of the reduction, numerical 
CLAIM 6: PASS  periodic chains at k = 7, 8, 9, 10, 12, 20 gi
time 4s
0 issue(s) name PC-4416
````

## ASSISTANT  2026-12-25T00:18:04

All seven points in the review are fixed, and none of them changed a claim. The checker passes in both modes, and no solution has been posted publicly.

1. **Conflict with the paper's numerics:** `proof.md` Section 7 now quotes both of the paper's sentences. It also proves that an extra two-site term in the span of the projectors adds no solution, which holds for complex couplings too. It notes that psu(2)_8 has no spin-3/2 object. Where the reported third point came from is still unknown, and the text says so.
2. **Label slips at k = 6:** I confirmed these on my own chains. Eq. (102) holds only after swapping alpha and beta, the line is alpha = beta + gamma rather than the printed (104), and (103) holds as printed. The checker now tests this, along with the k = 7 slips.
3. **Empty test in the root-count line:** it is replaced by an exact comparison that does test the inequality.
4. **Chain lengths:** the README and `summary.json` now list them.
5. **Log times:** each entry now has a single time. I took three of them from file timestamps, and the log says so.
6. **G2 remark at k = 9:** this is now checked exactly, with a wrong matching as a control.
7. **Scope:** the sentence on the zero extra local term now stands directly under the answer.

`summary.json` still says "negative result", while the review calls it a "full solution". I kept it because the folder rules use that label when the stated count is disproved. The full solution set is still given for every k ≥ 7.

Done.
