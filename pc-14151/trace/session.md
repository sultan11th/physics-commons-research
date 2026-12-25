# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-14151. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T02:21:00 to 2026-12-25T03:08:03.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T02:21:00

[Instruction text removed. It starts the work on PC-14151 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T02:21:02

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc *.md; cat notes_plan.md; python3 -I /TOOLS/list_issues.py PC-14151 | head -40

description:
List folder, show plan, check public issues
````

### TOOL RESULT  2026-12-25T02:21:03

````
Fri Dec 25 02:21:03 UTC 2026
.:
total 104
drwxrwxr-x   7 user user  4096 Dec 25 02:21 .
drwxrwxr-x 483 user user 20480 Dec 25 02:20 ..
-rw-rw-r--   1 user user  7457 Dec 24 22:35 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 24 23:44 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 22:33 out
-rw-rw-r--   1 user user  5645 Dec 24 22:35 notes_plan.md
-rw-rw-r--   1 user user  9602 Dec 24 23:44 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 23:42 runs
drwxrwxr-x   2 user user  4096 Dec 24 22:31 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 02:21 ..
-rw-rw-r-- 1 user user    2 Dec 24 22:18 accepted_results.json
-rw-rw-r-- 1 user user 2443 Dec 24 22:18 problem.json
-rw-rw-r-- 1 user user  102 Dec 24 22:18 related_index.md
-rw-rw-r-- 1 user user    2 Dec 24 22:18 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 22:33 .
drwxrwxr-x 7 user user 4096 Dec 25 02:21 ..
-rw-rw-r-- 1 user user 2385 Dec 24 23:44 log.md
-rw-rw-r-- 1 user user 2952 Dec 24 23:44 sources.md
   77  1319  7457 notes_statement.md
   71   959  5645 notes_plan.md
  102  1539  9602 notes_literature.md
  390  5833 34933 total
[setup line removed]

## Main target
Theorem. Let |psi> be a pure fermionic Gaussian state on 2n modes, grouped into n sites of four Majorana operators. If its projection onto
D_j = +1 at every site is nonzero and proportional to a graph state |G>, then G is a circle graph.
With the known converse (every circle graph state arises, arXiv:2510.05557) this gives: the graph states reached are exactly the circle graph states.
The answer to the question would be NO.

## What counts as settled
An exact proof that none of the three graph states W5, BW3, W7 is a projected Gaussian state, plus the reduction to these three.
Numerical non-existence is not enough. The finite algebra needs an exact certificate (over Q or Q(i)) and a short independent checker.

## Routes
### Route A (preferred): forbidden vertex-minors plus rigidity
1. The family of projected Gaussian states is closed under single-qubit Cliffords and Pauli measurements. Routine. A single-qubit rotation
   lifts to exp(theta c_a c_4) and a Pauli projector lifts to (1 +- i c_a c_b)/2. Both are Gaussian and commute with every D_j.
2. So the set of graphs reached is closed under vertex-minors. Known correspondence between vertex-minors and these operations.
3. A non-circle graph has W5, BW3 or W7 as a vertex-minor. Known (Bouchet, quoted as Theorem 15 in arXiv:1703.05960).
4. |G> is reached if and only if a complex antisymmetric 2n x 2n matrix A has Pf(A[S]) = (-1)^{e(G[S])} for every set S of sites.
   Routine (Thouless form, since all Z-basis amplitudes of |G> are nonzero). Checked in Fock space for n = 3.
5. W5 is infeasible. Nearly done. It needs an exact, complete list of the fan solutions (see Probe). The final gluing is finite.
6. W7 is infeasible. Open but the same method applies: its rim C7 has a hub, and K1+P5 is rigid.
7. BW3 is infeasible. Open but with a clear method: delete one vertex to get a rigid 6-vertex graph with a hub, list its
   finitely many solutions, then show that the deleted vertex cannot be added back.

### Route B: representability away from characteristic 2
1. Show that A gives a complex matrix that represents the isotropic 3-matroid Z_3(G). Open, no
[... 3458 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:04

````
command:
cd /WORK; cat notes_statement.md; echo ------; cat notes_literature.md; ls [agent-state path redacted]

description:
Show brief and prior-work notes
````

### TOOL RESULT  2026-12-25T02:21:04

````
# Brief: which graph states are projected Gaussian states (PC-14151)

## Exact statement (from `input/problem.json`)
4n Majorana operators, Hermitian, {c_a,c_b} = 2 delta_ab, in n sites of four. D_j = -c_{j,1}c_{j,2}c_{j,3}c_{j,4}. The +1 sector of D_j encodes one
qubit with X, Y, Z = -i c_{j,1}c_{j,4}, -i c_{j,2}c_{j,4}, -i c_{j,3}c_{j,4}. Start with a pure fermionic Gaussian state on the 2n modes. Project onto
D_j = +1 at every site and normalize if nonzero. Question: "Can the resulting n-qubit state be a graph state whose graph is outside the circle class?"
Graph state: controlled-Z along the edges of G applied to |+> on every vertex. Circle graph: intersection graph of chords of a circle.
Success: an exact proof of NO, or one exact example for YES. All evidence so far says NO. There is no tolerance in the question. Approximate
states do not count.

## The bar
- arXiv:2510.05557 (posing paper), Theorem 5.12 and Theorem 5.13: every circle graph state arises from a matching state. No converse.
  Section 3 only says that states with circle-graph-forbidden vertex-minors "might necessarily contain non-Gaussianity".
- arXiv:1703.05960, Theorem 6 (cache lines 83 to 97): circle graph if and only if Z_3(G) is representable over some field of characteristic not 2.
- Closest earlier result to name: the forward direction in arXiv:2510.05557.

## Reduction (write it out in full)
1. Rotations exp(theta c_a c_4) and projectors (1 +- i c_a c_b)/2 at one site are Gaussian and commute with all D. So the family is closed under
   local Cliffords and Pauli measurements. A measured site is left in a pure site state, so the rest is again a projected Gaussian state.
   Hence the set of graphs is closed under vertex-minors.
2. Bouchet: a graph is not a circle graph if and only if it has W5, BW3 or W7 as a vertex-minor (Theorem 15 in arXiv:1703.05960, line 278).
   Edges used here: Wk = cycle 0..k-1 plus hub k. BW3 = 6-cycle 0..5 plus vertex 6 joined to 0, 2, 4.
3. Modes: (c1,c2) and (c3,c4) at each site. Z = +1 is the empty site, Z = -1 the doubly occupied site. All Z-basis amplitudes of |G> are nonzero, so the
   Gaussian state is exp(1/2 sum A_ab a_a^dag a_b^dag)|0> with A complex antisymmetric 2n x 2n. The amplitude on the set S is Pf(A[S]), with both
   modes of each site of S. Condition: Pf(A[S]) = (-1)^{e(G[S])} for all S. The single sites give A_{j,j'} = 1.
   Any complex A is allowed, so this is an exact equivalence.

## Algebra in the hub gauge
- Write the 2x2 blocks as A_ij = q_ij J with J = [[0,1],[-1,0]]. Then q_ii = 1 and q_ji = adj(q_ij). Pf(A[S]) is a Moore determinant.
  Gauge: q_ij -> g_i q_ij g_j^{-1} with g in SL(2,C). Pairs: det q_ij = 2 on edges and 0 on non-edges.
- If vertex 0 is joined to all others, set q_0j = sqrt(2) 1. The triples (0,j,k) give tr q_jk = 2, so q_jk = 1 + a_jk.sigma with a_jk in C^3,
  a_kj = -a_jk, a_jk^2 = -1 on rim edges and +1 on rim non-edges. The gauge left is one global SO(3,C).
- Eliminating the hub shows that the rim conditions must hold for both {a_jk} and {-a_jk}. So each condition splits into an even part and an odd part.
- Rim triple with e edges, a = a_ij, b = a_jk, c = a_ki, x = a.b, y = b.c, z = c.a, T = (-1)^e - 1 + 2e:
  x + y + z = T/2 - 1 and det(a,b,c) = 0. With the Gram determinant this factors:
  e = 3: (1-x)(1-y)(1-z) = 0. e = 0: (1+x)(1+y)(1+z) = 0. e = 1 or 2: (p+r)(1-pr) = 0, where p and r are the two products that contain the odd-one-out
  vector (the edge for e = 1, the non-edge for e = 2). An earlier version had pr = -1 for e = 1. That was wrong. The form above
  holds exactly on all 57 fan solutions (`scripts/check57.py`).
- Rim quadruple, even part: 1 - sum N + sum T + sum N N' - sum over the three 4-cycles of C = (-1)^e, with N = 2 on edges, N N' over the three disjoint
  pairs, and C = 2[1 + ab+ac+ad+bc+bd+cd + (ab)(cd) - (ac)(bd) + (ad)(bc)] for the cycle vectors a,b,c,d.
  Odd part: the sum over the three cycles of det(abc)+det(abd)+det(acd)+det(bcd) is 0.
- Every pair o
[... 13065 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:24:07

````
command:
cd /WORK; cat out/log.md | tail -15; cat out/sources.md | head -20; ls scripts runs dl dl/*| head -60; for p in python3 /OTHER_ENV/bin/python3; do $p -I -c "
import sys,numpy;print(sys.version,numpy.__version__)
import sympy,mpmath;print(sympy.__version__)
try:
  import flint;print('flint')
except Exception as e:print(e)
try:
  import gmpy2;print('gmpy2')
except Exception as e:print(e)"; done; which Singular sage M2 magma gp maxima
cat > notes.md <<'E'
# notes (PC-14151)
Start 2026-12-25 02:21 UTC. Deadline for exploring 05:35 UTC.
## Plan of proof (new, simpler than the hub gauge)
- C5 is locally equivalent to the fan. For C5: gauge q12=q23=q34=q45=sqrt2, q51=sqrt2 h. Non-edges are rank one, P3 triples give
  tr(q_ij q_jk q_ki)=4, edge+isolated triples give trace 0. So few branches. Get exact complete list L5.
- Extension by one site with rows x,y: W = x y^T - y x^T, A' = A - W, conditions for all S are LINEAR in W, plus W^W=0 (rank 2).
  So solve by linear algebra (linearize the Pluecker quadrics on the affine solution space).
- W5 = C5+hub. BW3 = C5-class +2 sites. W7 = C5-class +3 sites. Choose LC representatives H with H-{v..}=C5.
E

description:
Inspect existing files and tools, start notes
````

### TOOL RESULT  2026-12-25T02:24:07

````
- 2026-12-24 22:21. Checked the Pfaffian lift in the full Fock space for three sites (deviation 2.4e-16). Fixed a hub gauge.
  The fan K1+P4 has no freedom left modulo gauge.
- 2026-12-24 22:22 to 22:26. Dead end: Groebner bases on Gram minors with too many quartic generators did not finish.
- 2026-12-24 22:27. Enumerated the fan solutions from 8446 converged starts: 57 Gram matrices, all with Gaussian-integer entries.
- 2026-12-24 22:28. Glued five copies around the rim of W5. Ten candidates of rank at most 3 remain. All ten break the
  amplitude on the five rim vertices, so W5 is excluded if the list of 57 is complete.
- 2026-12-24 22:29. BW3 has no locally equivalent form with a dominating vertex. All 14 local classes of its one-vertex deletions
  that have such a form are rigid. Two newer papers on circle graph states do not address the question.
- 2026-12-24 22:30. Found a sign error in the branch formula for triples with one edge. The first Groebner runs in null coordinates used it
  and are void. The enumeration and the gluing did not use the formula.
- 2026-12-24 22:31. Reran with the corrected sign, modulo 32003. 149 of 160 branches finished, each empty or zero-dimensional.
- 2026-12-24 22:35. Three more branches finished, all zero-dimensional (152 of 160). Stopped the last 8 after about 3 minutes without a result.

- 2026-12-24 23:43. Prior-work search. No public source found for the converse. The forward direction and the matching-state case are known (arXiv:2510.05557). The three papers listed as citing it do not address the converse. The public issue search returned no issue.
- 2026-12-24 23:44. Found an open question in arXiv:2603.08847, Section 1.2.2 (SLOCC closure of circle graph states) that the converse would likely answer. A Zenodo note on LOCC preparation from circle graph states (record 24800726) appears in a search index but was removed from Zenodo on 2026-12-18. Its text was not read.
# Sources opened

- arXiv:2510.05557, https://arxiv.org/abs/2510.05557 (Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources).
  Read: abstract, Section 3 (Discussion), Section 5.1 (Kitaev mapping, Definition 5.1, Claim 5.2), start of Section 5.2, the statements of Theorems 5.12 and 5.13, Section 7.1 and the statement of Theorem 7.2.
  Taken: every circle graph state is a projected Gaussian state, the exact conventions, and the remark that states with forbidden vertex-minors might need non-Gaussianity.
- arXiv:1703.05960, https://arxiv.org/abs/1703.05960 (A Characterization of Circle Graphs in Terms of Multimatroid Representations).
  Read: abstract, Theorem 6, start of Section 3 (Theorem 15, Proposition 16 and the start of its proof).
  Taken: statement of Bouchet's obstruction theorem (W5, BW3, W7 as vertex-minors) and the characterization by representability away from characteristic 2.
- arXiv:2603.08847, https://arxiv.org/abs/2603.08847 (The Structure of Circle Graph States).
  Read: abstract and the lines that mention fermions. Taken: it does not address which projected Gaussian states are graph states.
- arXiv:2608.21526, https://arxiv.org/abs/2608.21526 (Asymptotic entanglement in circle stabilizer states and states forbidding arbitrary vertex-minors).
  Read: abstract and the lines that mention fermions. Taken: it does not address the converse either.
- arXiv:2505.02683, https://arxiv.org/abs/2505.02683 (Partons from stabilizer codes). Read: abstract and Section III.2. Taken: projected Majorana stabilizer codes with the same site constraint. The part read does not treat circle graphs.
- arXiv:2608.18168, https://arxiv.org/abs/2608.18168. Read: abstract. Taken: paired spinless Gaussian states embed into projected BCS states. No obstruction is given.
- arXiv:2612.24724, https://arxiv.org/abs/2612.24724. Read: abstract, headings and part of Section III.3. Taken: general results on projected spin-1/2 Gaussian states. A word search found no mention of graph states
[... 1853 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:24:28

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > scripts/c5.py <<'E'
import sympy as sp, itertools, sys, time
from multiprocessing import Pool
s=sp.sqrt(2)
a,b,c,d,x,y,z,X,Y,Z=sp.symbols('a b c d x y z X Y Z')
h=sp.symbols('h11 h12 h21 h22')
M=lambda *e: sp.Matrix(2,2,e)
adj=lambda q: M(q[1,1],-q[0,1],-q[1,0],q[0,0])
E5={(0,1),(1,2),(2,3),(3,4),(0,4)}
def pf(A,idx):
    if not idx: return sp.Integer(1)
    i=idx[0]; r=0; sg=1
    for k in range(1,len(idx)):
        v=A[i][idx[k]]
        if v!=0:
            r+=sg*v*pf(A,idx[1:k]+idx[k+1:])
        sg=-sg
    return sp.expand(r)
# to avoid sqrt2: H=s*h, edges: conj alternate not needed: cycles of 4-vertices contain even number of s once H used
def system(t1,t2):
    q41=M(a,b,0,0) if t1[0]=='A' else M(a,0,b,0)
    q52=M(c,d,0,0) if t2[0]=='A' else M(c,0,d,0)
    eq=[]
    def Pi(t,u,v,x,y,z):
        if t=='A1': return M(0,y,0,1),[]
        if t=='B1': return M(0,0,z,1),[]
        P=M(x,y,z,1-x)
        if t=='A2': return P,[u*x+v*z,u*y+v*(1-x),x*(1-x)-y*z]
        if t=='B2': return P,[u*x+v*y,u*z+v*(1-x),x*(1-x)-y*z]
    P13,e=Pi(t1,a,b,x,y,z); eq+=e
    P35,e=Pi(t2,c,d,X,Y,Z); eq+=e
    # t2 relation: tr(q52 q35)=0 same form
    I=sp.eye(2); H=M(*h)
    q={}
    q[0,1]=s*I;q[1,2]=s*I;q[2,3]=s*I;q[3,4]=s*I;q[4,0]=H
    q[0,2]=2*P13;q[2,4]=2*P35;q[1,3]=2*M(0,0,0,1);q[3,0]=q41;q[4,1]=q52
    for (i,j) in list(q): q[j,i]=adj(q[i,j])
    J=M(0,1,-1,0)
    A=[[0]*10 for _ in range(10)]
    for i in range(5):
        for j in range(5):
            B=J if i==j else q[i,j]*J
            for p in range(2):
                for r in range(2): A[2*i+p][2*j+r]=sp.expand(B[p,r])
    for k in range(2,6):
        for S in itertools.combinations(range(5),k):
            e=sum((i,j) in E5 for i,j in itertools.combinations(S,2))
            f=pf(A,tuple(m for i in S for m in (2*i,2*i+1)))-(-1)**e
            f=sp.expand(f)
            if f!=0: eq.append(f)
    return eq
def job(t):
    t0=time.time()
    eq=system(*t)
    V=sorted(set().union(*[f.free_symbols for f in eq]),key=str)
    # sqrt2 as field elt
    try: G=sp.groebner(eq,*V,order='grevlex',extension=[s]) if any(f.has(s) for f in eq) else sp.groebner(eq,*V,order='grevlex')
    except Exception as ex: return t,V,repr(ex),0
    return t,V,[str(g) for g in G.exprs],time.time()-t0
if __name__=='__main__':
    T=['A1','A2','B1','B2']
    with Pool(16) as p:
        for r in p.imap_unordered(job,list(itertools.product(T,T))):
            print(r[0],r[1],round(r[3],1),len(r[2]));print('   ',r[2][:40] if isinstance(r[2],list) else r[2],flush=True)
E
timeout 900 python3 -I scripts/c5.py > runs/c5.log 2>&1; wc runs/c5.log; cut -c1-1500 runs/c5.log | head -40

description:
Solve the C5 branch systems with Groebner bases

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:34:28

````
Command did not complete within its 600s timeout and was moved to the background (ID: btk73ufvo). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
````

### TOOL CALL Bash  2026-12-25T02:34:31

````
command:
cd /WORK; date -u; wc runs/c5.log; cut -c1-900 runs/c5.log | head -40

description:
Look at finished branches
````

### TOOL RESULT  2026-12-25T02:34:31

````
Fri Dec 25 02:34:31 UTC 2026
   30  4166 26453 runs/c5.log
('A1', 'A1') [Y, a, b, c, d, h11, h12, h21, h22, y] 0.1 9
    ['h21*y + 2', 'Y', 'a - 2*sqrt(2)', 'b + sqrt(2)*y', 'c - 2*sqrt(2)', 'd + sqrt(2)*y', 'h11 - 2', 'h12 + y', 'h22 - 2']
('B1', 'B1') [Z, a, b, c, d, h11, h12, h21, h22, z] 0.1 9
    ['h12*h21 - 2', 'Z + h21', 'a - 2*sqrt(2)', 'b - sqrt(2)*h21', 'c - 2*sqrt(2)', 'd - sqrt(2)*h21', 'h11 - 2', 'h22 - 2', 'z']
('A2', 'A1') [Y, a, b, c, d, h11, h12, h21, h22, x, y, z] 0.3 23
    ['h21**2*z + 4*z**3', 'sqrt(2)*d/8 + h12/4 + y**2*z + y/2', '-h21*z/4 + x*z**2 - z**2/2', 'y*z**2 - z/2', 'd**2 - 5*sqrt(2)*d*y/2 - 5*h12*y - 12*y**2', 'd*h12 + 11*d*y/2 + 3*sqrt(2)*h12*y/2 + 2*sqrt(2)*y**2', '-5*sqrt(2)*d*y/4 + h12**2 + 11*h12*y/2 + 10*y**2', 'd*h21 - 2*sqrt(2)', 'h12*h21 + 8*x - 2', 'd*x - d/4 + sqrt(2)*h12/4', '-sqrt(2)*d/8 + h12*x + h12/4 + 4*y', 'h21*x - h21 + 2*x*z', 'x**2 - x + y*z', 'h21*y - 2*x + 2*y*z', '-sqrt(2)*d/16 - 3*h12/8 + x*y - 2*y', 'd*z + 2*sqrt(2)*x + 2*sqrt(2)*y*z - 2*sqrt(2)', 'h12*z - 2*x + 2*y*z + 2', 'Y + sqrt(2)*d/8 - h12/4', 'a + 2*sqrt(2)*x - 2*sqrt(2)', 'b - d/2 - sqrt(2)*h12/2', 'c - 2*sqrt(2)', 'h11 + 4*x - 2', 'h22 - 2']
('B1', 'B2') [X, Y, Z, a, b, c, d, h11, h12, h21, h22, z] 0.4 22
    ['Y**3 + Y*h12**2/4', '8*Y**2 - 4*Y*h12 + h11*h12**2 + 2*h12**2', 'Y**2*h21 + 3*Y - h11*h12/4 - h12/2', 'Y*Z + Y*h21/2 + h11/4 + 1/2', 'Z**2 + 2*Z*z + h21*z/2 - z**2/2', 'Y*h11 - 2*Y + h11*h12/2 + h12', 'Z*h11 + 6*Z + 2*h21 - 2*z', '-8*Y*h21 + h11**2 - 4*h11 - 12', '-Y*h21 + Z*h12 - 2', 'Z*h21 - 4*Z*z - z**2', '-16*Z + h11*h21 - 2*h21 - 4*z', '-2*h11 + h12*h21 + 2', '2*Z*z + h21**2 - 5*h21*z + 8*z**2', 'Y*z + h11/4 + 1/2', '-4*Z + h11*z - 2*z', '-h11/2 + h12*z + 1', 'X + h11/4 - 1/2', 'a - 2*sqrt(2)', 'b - sqrt(2)*h21 + 4*sqrt(2)*z', 'c - sqrt(2)*h11/2 - sqrt(2)', 'd - sqrt(2)*h21 + 2*sqrt(2)*z', 'h22 - 2']
('A1', 'B1') [Z, a, b, c, d, h11, h12, h21, h22, y] 0.5 33
    ['b**3 - 2*sqrt(2)*b**2*h12 + 3*b*h12**2 - sqrt(2)*h12**3', 'Z*d**2 - sqrt(2)*Z*d*h21 + Z*h21**2', 'd**3 - 2*sqrt(2)*d**2*h21 + 3*d*h21**2 - sqrt(2)*h21**3', '2*b**2 - 3*sqrt(2)*b*h12 + h12**2*h22 + 2*h12**2', '-sqrt(2)*Z*d + Z*h21*h22', '2*d**2 - 3*sqrt(2)*d*h21 + h21**2*h22 + 2*h21**2', 'Z*h22**2 - 2*Z*h22 + 2*Z', '-sqrt(2)*b + h12*h22**2 - h12*h22 + 2*h12', '-sqrt(2)*d + h21*h22**2 - h21*h22 + 2*h21', 'h22**3 - 2*h22**2 + 2*h22', 'b**2*y + 2*sqrt(2)*b*y**2 + 4*y**3', '2*Z*h22 - 4*Z + d**2*y + sqrt(2)*d - 2*h21', '2*sqrt(2)*Z*h22 - 2*sqrt(2)*Z + d*h21*y + d + sqrt(2)*h21*h22/2 - sqrt(2)*h21', '2*Z*h22 + h21**2*y + h21*h22', '-sqrt(2)*d*y + h21*h22*y', 'h22**2*y - 2*h22*y + 2*y', 'd*y**2 + sqrt(2)*h22*y - sqrt(2)*y', 'h21*y**2 + h22*y', 'sqrt(2)*b*y/2 + h22*y**2', 'Z**2 + Z*h21/2', 'Z*b + d*y + sqrt(2)*h22**2/2', 'b*d - 2*h22 + 4', 'Z*h12 + h21*y + h22', 'd*h12 - 2*sqrt(2)*h22 + 2*s
('A1', 'A2') [X, Y, Z, a, b, c, d, h11, h12, h21, h22, y] 0.5 28
    ['h12**2*y + 2*h12*y**2 + 2*y**3', 'X**2 - 3*X/2 + sqrt(2)*c/8 + 1/2', 'X*Y - y/2', 'Y**2 + h12*y/2 + y**2/2', 'X*Z + sqrt(2)*c*h21/8', 'X/2 + Y*Z - sqrt(2)*c/8 - 1/2', 'Z**2 + Z*h21/2', 'X*c - sqrt(2)*X - c/2 + sqrt(2)', 'Y*c - sqrt(2)*y', 'Z*c + c*h21/2', '-4*X + c**2 - sqrt(2)*c + 4', 'X*h12 - 2*Y - h12 + y', 'Y*h12 - h12*y - y**2', '-X + Z*h12 + sqrt(2)*c/4 + 1', 'c*h12 + 2*sqrt(2)*y', 'X*h21 - 2*Z - sqrt(2)*c*h21/4 - h21', '-X + Y*h21 + sqrt(2)*c/4 + 1', 'h12*h21 - 2', 'X*y + Y - y', 'Y*y + h12*y/2', 'Z*y - sqrt(2)*c/4', '2*sqrt(2)*Y + c*y - 2*sqrt(2)*y', 'sqrt(2)*c/2 + h21*y', 'a - 2*sqrt(2)', 'b - sqrt(2)*h12', 'd + sqrt(2)*h12 + 2*sqrt(2)*y', 'h11 - 2', 'h22 - 2']
('B2', 'B1') [Z, a, b, c, d, h11, h12, h21, h22, x, y, z] 0.7 27
    ['a**2 - sqrt(2)*a - 4*x + 4', 'a*b - sqrt(2)*b - 2*h21 - 8*z', 'b**2 - 2*h21**2 + 16*z**2', 'a*h12 + 4*sqrt(2)*x*y', '-2*a + b*h12 + 2*sqrt(2)', 'a*h21 - b - sqrt(2)*h21', 'b*h21 + 2*b*z + sqrt(2)*h21**2 - 4*sqrt(2)*z**2', 'h12*h21 - 2', 'a*x - a/2 - sqrt(2)*x + sqrt(2)', 'b*x - b/2 + sqrt(2)*h21/2', 'h12*x - h12 + 2*x*y - 2*y', '-sqrt(2)*b/4 + h21*x - 3*h2
[... 8123 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:34:55

````
command:
cd /WORK; cat > scripts/c5b.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import sympy as sp, itertools, time, pickle
from multiprocessing import Pool
import c5
from c5 import *
OFF=dict(A=['b','d'])  # placeholder
def offvars(t):
    # (variable) off-diagonal entries present, any order
    v=['b','d']
    v+= {'A1':['y'],'B1':['z'],'A2':['y','z'],'B2':['y','z']}[t[0]]
    v+= {'A1':['Y'],'B1':['Z'],'A2':['Y','Z'],'B2':['Y','Z']}[t[1]]
    return v+['h12','h21']
def job(arg):
    t,k=arg; t0=time.time()
    eq=system(*t)
    sub={a:s*a,b:s*b,c:s*c,d:s*d}
    eq=[sp.expand(f.subs(sub,simultaneous=True)) for f in eq]
    eq=[sp.expand(f*s) if sp.expand(f).has(s) else f for f in eq]
    assert not any(f.has(s) for f in eq)
    off=[sp.Symbol(v) for v in offvars(t)]
    fix={v:0 for v in off[:k]}
    if k<len(off): fix[off[k]]=1
    eq=[sp.expand(f.subs(fix)) for f in eq]; eq=[f for f in eq if f!=0]
    V=sorted(set().union(*[f.free_symbols for f in eq]),key=str)
    if any(f.is_number for f in eq): return t,k,fix,V,'EMPTY',0
    G=sp.groebner(eq,*V,order='grevlex')
    if G.exprs==[1]: return t,k,fix,V,'EMPTY',time.time()-t0
    if not G.is_zero_dimensional: return t,k,fix,V,'POSDIM',time.time()-t0
    L=G.fglm('lex')
    sols=sp.solve(L.exprs,V,dict=True)
    return t,k,fix,V,sols,time.time()-t0
if __name__=='__main__':
    T=['A1','A2','B1','B2']; jobs=[]
    for t in itertools.product(T,T):
        jobs+=[(t,k) for k in range(len(offvars(t))+1)]
    out=[]
    with Pool(30) as p:
        for r in p.imap_unordered(job,jobs):
            out.append(r); print(r[0],r[1],round(r[5],1),r[4] if isinstance(r[4],str) else (len(r[4]),r[4][:3]),flush=True)
    pickle.dump(out,open(sys.argv[2],'wb'))
E
export OMP_NUM_THREADS=1; pkill -P $$ ; timeout 110 python3 -I scripts/c5b.py scripts runs/c5b.pkl > runs/c5b.log 2>&1; wc -l runs/c5b.log; grep -c EMPTY runs/c5b.log; grep -c POSDIM runs/c5b.log; grep -v EMPTY runs/c5b.log | cut -c1-330 | head -40

description:
Solve all C5 branches with torus gauge fixed
````

### TOOL RESULT  2026-12-25T02:36:45

````
127 runs/c5b.log
112
0
('A1', 'A1') 0 0.1 (1, [{Y: 0, a: 2, c: 2, d: 1, h11: 2, h12: 1, h21: 2, h22: 2, y: -1}])
('A1', 'A2') 0 0.3 (3, [{X: 1, Y: 0, Z: 0, a: 2, c: 0, d: -1, h11: 2, h12: 1, h21: 2, h22: 2, y: 0}, {X: 1/2 - I/2, Y: -1/2, Z: -1, a: 2, c: 1 - I, d: -I, h11: 2, h12: 1, h21: 2, h22: 2, y: -1/2 + I/2}, {X: 1/2 + I/2, Y: -1/2, Z: -1, a: 2, c: 1 + I, d: I, h11: 2, h12: 1, h21: 2, h22: 2, y: -1/2 - I/2}])
('A1', 'B1') 0 0.3 (5, [{Z: 0, a: 2, c: 2, d: -2, h11: 4, h12: 1, h21: -2, h22: 0, y: 0}, {Z: 0, a: 2, c: 2, d: -1 - I, h11: 3 + I, h12: 1 + I, h21: -2*I, h22: 1 - I, y: -1/2 - I/2}, {Z: 0, a: 2, c: 2, d: -1 + I, h11: 3 - I, h12: 1 - I, h21: 2*I, h22: 1 + I, y: -1/2 + I/2}])
('A2', 'A1') 0 0.2 (3, [{Y: 1, a: 0, c: 2, d: -1, h11: -2, h12: 3, h21: -2, h22: 2, x: 1, y: -1, z: 0}, {Y: 1/2 - I/2, a: 1 - I, c: 2, d: I, h11: -2*I, h12: 2 - I, h21: -2*I, h22: 2, x: 1/2 + I/2, y: -1/2, z: -1}, {Y: 1/2 + I/2, a: 1 + I, c: 2, d: -I, h11: 2*I, h12: 2 + I, h21: 2*I, h22: 2, x: 1/2 - I/2, y: -1/2, z: -1}])
('B1', 'B1') 0 0.0 (1, [{Z: -1, a: 2, c: 2, d: 1, h11: 2, h12: 2, h21: 1, h22: 2, z: 0}])
('B1', 'B2') 0 0.2 (3, [{X: 1, Y: 0, Z: 1, a: 2, c: 0, d: -1, h11: -2, h12: 2, h21: -3, h22: 2, z: -1}, {X: 1/2 - I/2, Y: I, Z: -I/2, a: 2, c: 1 + I, d: I, h11: 2*I, h12: 2, h21: -1 + 2*I, h22: 2, z: -1/2 + I/2}, {X: 1/2 + I/2, Y: -I, Z: I/2, a: 2, c: 1 - I, d: -I, h11: -2*I, h12: 2, h21: -1 - 2*I, h22: 2, z: -1/2 - I/2}])
('B1', 'A1') 0 0.3 (5, [{Y: 1, a: 2, c: 2, d: -1 - I, h11: 1 - 3*I, h12: 2*I, h21: -1 - I, h22: 1 + I, z: -1}, {Y: 1, a: 2, c: 2, d: -1 + I, h11: 1 + 3*I, h12: -2*I, h21: -1 + I, h22: 1 - I, z: -1}, {Y: 2, a: 2, c: 2, d: -2, h11: 4, h12: -2, h21: 1, h22: 0, z: -1}])
('A2', 'B1') 0 0.5 (7, [{Z: 1, a: 0, c: 2, d: -1 - I, h11: 1 - I, h12: 1 + I, h21: -2, h22: 1 - I, x: 1, y: 0, z: 0}, {Z: 1, a: 0, c: 2, d: -1 + I, h11: 1 + I, h12: 1 - I, h21: -2, h22: 1 + I, x: 1, y: 0, z: 0}, {Z: 2, a: 0, c: 2, d: -2, h11: 0, h12: 1, h21: -2, h22: 0, x: 1, y: 0, z: 0}])
('B2', 'B1') 0 0.4 (3, [{Z: 0, a: 0, c: 2, d: -1, h11: 2, h12: -2, h21: -1, h22: 2, x: 1, y: 0, z: 0}, {Z: -1/2 - I/2, a: 1 - I, c: 2, d: I, h11: 2, h12: -2*I, h21: I, h22: 2, x: 1/2 - I/2, y: I, z: -I/2}, {Z: -1/2 + I/2, a: 1 + I, c: 2, d: -I, h11: 2, h12: 2*I, h21: -I, h22: 2, x: 1/2 + I/2, y: -I, z: I/2}])
('A1', 'B2') 0 0.8 (7, [{X: 1, Y: 0, Z: 0, a: 2, c: 0, d: -2, h11: 0, h12: 1, h21: -2, h22: 0, y: -1}, {X: 1, Y: 0, Z: 0, a: 2, c: 0, d: -1 - I, h11: 1 - I, h12: 1 - I, h21: -2*I, h22: 1 - I, y: -1/2 + I/2}, {X: 1, Y: 0, Z: 0, a: 2, c: 0, d: -1 + I, h11: 1 + I, h12: 1 + I, h21: 2*I, h22: 1 + I, y: -1/2 - I/2}])
('B2', 'A1') 0 1.7 (7, [{Y: 0, a: 0, c: 2, d: -2, h11: 4, h12: -2, h21: 1, h22: 0, x: 1, y: 0, z: 1}, {Y: 0, a: 0, c: 2, d: -1 - I, h11: 3 - I, h12: -2, h21: -1 - I, h22: 1 + I, x: 1, y: 0, z: 1/2 - I/2}, {Y: 0, a: 0, c: 2, d: -1 + I, h11: 3 + I, h12: -2, h21: -1 + I, h22: 1 - I, x: 1, y: 0, z: 1/2 + I/2}])
('A2', 'A2') 0 2.6 (9, [{X: 1, Y: 1, Z: 0, a: 0, c: 0, d: 1, h11: 2, h12: -1, h21: -2, h22: 2, x: 1, y: 0, z: 0}, {X: 1, Y: 1/2 - I/2, Z: 0, a: 1 - I, c: 0, d: -I, h11: 2, h12: I, h21: -2*I, h22: 2, x: 1/2 + I/2, y: -1/2, z: -1}, {X: 1, Y: 1/2 + I/2, Z: 0, a: 1 + I, c: 0, d: I, h11: 2, h12: -I, h21: 2*I, h22: 2, x: 1/2 - I/2, y:
('B2', 'B2') 0 3.4 (9, [{X: 1, Y: 0, Z: 0, a: 0, c: 0, d: 1, h11: 2, h12: -2, h21: -1, h22: 2, x: 1, y: 0, z: 1}, {X: 1, Y: 0, Z: 1/2 - I/2, a: 1 + I, c: 0, d: I, h11: -2*I, h12: 2*I, h21: -2 + I, h22: 2, x: 1/2 + I/2, y: -I, z: I/2}, {X: 1, Y: 0, Z: 1/2 + I/2, a: 1 - I, c: 0, d: -I, h11: 2*I, h12: -2*I, h21: -2 - I, h22: 2, x: 
('B1', 'A2') 0 3.7 (7, [{X: 1, Y: -2, Z: 0, a: 2, c: 0, d: -2, h11: 4, h12: -2, h21: 1, h22: 0, z: 0}, {X: 1, Y: -1, Z: 0, a: 2, c: 0, d: -1 - I, h11: 3 - I, h12: 2*I, h21: 1 - I, h22: 1 + I, z: 0}, {X: 1, Y: -1, Z: 0, a: 2, c: 0, d: -1 + I, h11: 3 + I, h12: -2*I, h21: 1 + I, h22: 1 - I, z: 0}])
('A2', 'B2') 0 4.3 (14, [{X: 1/2, Y: 1/2, Z: 1/2, a: 1, c: 1, d: -1, h11: 1, h12: 1, h21: -1, h22: 1, x: 1/2, y: -1/2
[... 213 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:37:13

````
command:
cd /WORK; cat >> notes.md <<'E'
- 02:45 UTC. L5 DONE except branch (B2,A2) (slow, still to run): scripts/c5b.py, runs/c5b.log. 16 branches (types of q13,q41 / q52,q35), torus fixed.
  All other branches: b=0 empty, b=1 finite, all solutions Gaussian rational after q41,q52 -> sqrt2*(..), H=q51 rational.
  To Q(i): conjugate sites 2,4 by D=diag(zeta^-1,zeta).
E
cat > scripts/c5c.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import c5b,time
from multiprocessing import Pool
def j(k): return c5b.job((('B2','A2'),k))
if __name__=='__main__':
    n=len(c5b.offvars(('B2','A2')))
    with Pool(11) as p:
        for r in p.imap_unordered(j,range(n+1)):
            print(r[1],round(r[5],1),r[4] if isinstance(r[4],str) else (len(r[4]),r[4]),flush=True)
E
(timeout 900 python3 -I scripts/c5c.py scripts > runs/c5c.log 2>&1 &) 
cat > scripts/ext.py <<'E'
# exact one-site extension over Q(i)
import itertools
from fractions import Fraction as F
try:
    from gmpy2 import mpq as F
except ImportError: pass
class G:
    __slots__=('r','i')
    def __init__(s,r=0,i=0): s.r=F(r); s.i=F(i)
    def __add__(s,o): o=g(o); return G(s.r+o.r,s.i+o.i)
    __radd__=__add__
    def __neg__(s): return G(-s.r,-s.i)
    def __sub__(s,o): o=g(o); return G(s.r-o.r,s.i-o.i)
    def __rsub__(s,o): return g(o)-s
    def __mul__(s,o): o=g(o); return G(s.r*o.r-s.i*o.i,s.r*o.i+s.i*o.r)
    __rmul__=__mul__
    def inv(s): n=s.r*s.r+s.i*s.i; return G(s.r/n,-s.i/n)
    def __truediv__(s,o): return s*g(o).inv()
    def __bool__(s): return s.r!=0 or s.i!=0
    def __eq__(s,o): o=g(o); return s.r==o.r and s.i==o.i
    def __hash__(s): return hash((s.r,s.i))
    def __repr__(s): return f'{s.r}' if s.i==0 else f'({s.r}{"+" if s.i>0 else ""}{s.i}i)'
def g(o): return o if isinstance(o,G) else G(o)
def rref(rows):
    """rows: list of dict col->G. returns pivots dict col->row (reduced), exact"""
    piv={}
    for row in rows:
        row=dict(row)
        for c in [c for c in row if c in piv]:
            if c not in row: continue
            f=row[c]
            for k,v in piv[c].items():
                w=row.get(k,0)-f*v
                w=g(w)
                if w: row[k]=w
                else: row.pop(k,None)
        if not row: continue
        c=max(row); iv=row[c].inv()
        row={k:v*iv for k,v in row.items()}
        for p,r in piv.items():
            f=r.get(c)
            if f is not None:
                for k,v in row.items():
                    w=g(r.get(k,0)-f*v)
                    if w: r[k]=w
                    else: r.pop(k,None)
        piv[c]=row
        # new pivot row reduced wrt old pivots already
    return piv
def pfall(A,n):
    """Pf(A[S]) for all mode subsets (bitmask) via memo"""
    memo={0:G(1)}
    def pf(m):
        if m in memo: return memo[m]
        i=(m&-m).bit_length()-1; rest=m^(1<<i); r=G(0); sg=1; t=rest
        while t:
            k=(t&-t).bit_length()-1; t&=t-1
            v=A[i][k]
            if v:
                x=pf(rest^(1<<k))
                if x: r=r+v*x if sg>0 else r-v*x
            sg=-sg
        memo[m]=r; return r
    return pf
def modes(S): return sum(3<<(2*i) for i in S)
def check(A,E,n):
    pf=pfall(A,n)
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            e=sum(1 for i,j in itertools.combinations(S,2) if frozenset((i,j)) in E)
            if not pf(modes(S))==(-1)**e: return False
    return True
def extend_linear(A,E,n,nb):
    """linear equations on W_ab (a<b): cols (a,b) ; const col is () (smallest). f_S(W)=Pf(A[S])-sgn"""
    pf=pfall(A,n); rows=[]
    for k in range(1,n+1):
        for S in itertools.combinations(range(n),k):
            m=modes(S); ms=[x for i in S for x in (2*i,2*i+1)]
            e=sum(1 for i,j in itertools.combinations(S,2) if frozenset((i,j)) in E)
            row={}
            for p in range(len(ms)):
                for q in range(p+1,len(ms)):
                    v=pf(m^(1<<ms[p])^(1<<ms[q]))
                    if v: row[(ms[p],ms[q])]=v if (q-p)%2 else -v
            c=G((-1)**(e+sum(1 for i in S if i in nb)))-(-1)**e
            # sum row*W = Pf(A[S]) - sgn_new  -> row*W + c=0
            if c: row[()]=c
            rows.append(row)
    return rref(rows)
def padd(p,q,f=1):
    r=dict(p)
    for k,v in q.items():
        w=g(r.get(k,0)+v*f)
        if w: r[k]=w
        else: r.pop(k,None)
    return r
def pmul(p,q):
    r={}
    for a,u in p.items():
        for b,v in q.items():
            k=tuple(sorted(a+b)); r[k]=g(r.get(k,0))+u*v
    return {k:v for k,v in r.items() if v}
def quadrics(A,E,n,nb):
    piv=extend_linear(A,E,n,nb)
    if () in piv: return None,None,None
    N=2*n; free=[(a,b) for a in range(N) for b in range(a+1,N) if (a,b) not in piv]
    fi={f:i for i,f in enumerate(free)}
    W={}
    for a in range(N):
        for b in range(a+1,N):
            if (a,b) in fi: W[a,b]={(fi[a,b],):G(1)}
            else: W[a,b]={(() if k==() else (fi[k],)):-v for k,v in piv[a,b].items() if k!=(a,b)}
    qs=[]
    for a,b,c,d in itertools.combinations(range(N),4):
        q=padd(padd(pmul(W[a,b],W[c,d]),pmul(W[a,c],W[b,d]),-1),pmul(W[a,d],W[b,c]))
        if q: qs.append(q)
    return free,W,qs
def key(k): return (len(k),k)
def rrefp(qs):
    r=rref([{key(k):v for k,v in q.items()} for q in qs])
    return [{k[1]:v for k,v in q.items()} for q in r.values()]
E
sleep 45; cat runs/c5c.log | cut -c1-300

description:
Run missing branch in background, write exact extension module
````

### TOOL RESULT  2026-12-25T02:37:58

````
3 0.2 EMPTY
4 0.2 EMPTY
6 0.2 EMPTY
8 0.2 EMPTY
7 0.2 EMPTY
5 0.2 EMPTY
1 0.2 EMPTY
2 0.2 EMPTY
````

### TOOL CALL Bash  2026-12-25T02:38:15

````
command:
cd /WORK; cat > scripts/l5.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import re,pickle,sympy as sp
from sympy import I,sympify
import ext; from ext import G,F
def cg(v):
    v=sp.expand(sympify(v)); a,b=v.as_real_imag(); assert a.is_Rational and b.is_Rational,v
    return G(F(int(a.p),int(a.q)),F(int(b.p),int(b.q)))
def build(t,sol):
    v={str(k):cg(x) for k,x in sol.items()}; v['b']=G(1)
    o,z=G(1),G(0); M=lambda *e:[[g for g in e[:2]],[g for g in e[2:]]]
    mul=lambda A,B:[[A[i][0]*B[0][j]+A[i][1]*B[1][j] for j in(0,1)] for i in (0,1)]
    q41=M(v['a'],v['b'],z,z) if t[0][0]=='A' else M(v['a'],z,v['b'],z)
    q52=M(v['c'],v['d'],z,z) if t[1][0]=='A' else M(v['c'],z,v['d'],z)
    def Pi(tt,n):
        if tt=='A1': return M(z,v[n[1]],z,o)
        if tt=='B1': return M(z,z,v[n[2]],o)
        x=v[n[0]]; return M(x,v[n[1]],v[n[2]],o-x)
    P13=Pi(t[0],'xyz');P35=Pi(t[1],'XYZ'); sc=lambda f,A:[[f*x for x in r] for r in A]
    p,m=G(1,1),G(1,-1); dp=M(p,z,z,m); dm=M(m,z,z,p)
    q={(0,1):dp,(1,2):dm,(2,3):dp,(3,4):dm,(4,0):M(v['h11'],v['h12'],v['h21'],v['h22']),(0,2):sc(2,P13),(2,4):sc(2,P35),(1,3):M(z,z,z,G(2)),(3,0):mul(dm,q41),(4,1):mul(q52,dp)}
    for (i,j) in list(q):
        a=q[i,j]; q[j,i]=[[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]]
    A=[[G(0)]*10 for _ in range(10)]
    for i in range(5):
        A[2*i][2*i+1]=G(1);A[2*i+1][2*i]=G(-1)
        for j in range(5):
            if i!=j:
                a=q[i,j]
                for r in (0,1): A[2*i+r][2*j]=-a[r][1]; A[2*i+r][2*j+1]=a[r][0]
    assert all(A[i][j]==-A[j][i] for i in range(10) for j in range(10))
    return A
C5={frozenset((i,(i+1)%5)) for i in range(5)}
if __name__=='__main__':
    out=pickle.load(open(sys.argv[2],'rb')) if len(sys.argv)>2 else None
E
cat > scripts/w5test.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import re,time
from l5 import *
from multiprocessing import Pool
def load(files):
    L=[]
    for fn in files:
        for line in open(fn):
            m=re.match(r"\('(..)', '(..)'\) (\d+) \S+ \((\d+), (.*)",line)
            if m: L.append(((m[1],m[2]),int(m[4])))
    return L
def job(A):
    t0=time.time(); free,W,qs=quadr(A)
    if free is None: return 'LININF'
    r=ext.rrefp(qs); return len(free),len(qs),len(r),any(set(q)=={()} for q in r),round(time.time()-t0,1),min(len(q) for q in r)
def quadr(A): return ext.quadrics(A,C5,5,{0,1,2,3,4})
def recompute(t):
    import c5b
    r=c5b.job((t,0)); return t,r[4]
if __name__=='__main__':
    T=['A1','A2','B1','B2']; import itertools
    ts=[t for t in itertools.product(T,T) if t!=('B2','A2')]
    L=[]
    with Pool(30) as p:
        for t,s in p.imap(recompute,ts): L+=[build(t,x) for x in s]
        print(len(L),all(p.starmap(ext.check,[(A,C5,5) for A in L])),flush=True)
        pickle.dump([[[(str(x.r),str(x.i)) for x in r] for r in A] for A in L],open(sys.argv[2],'wb'))
        from collections import Counter
        print(Counter((r[:4]+r[5:]) if r!='LININF' else r for r in p.map(job,L,chunksize=1)))
E
time timeout 170 python3 -I scripts/w5test.py scripts runs/L5a.pkl; cut -c1-300 runs/c5c.log | tail -4

description:
Build exact C5 solutions and test W5 extension

timeout:
200000
````

### TOOL RESULT  2026-12-25T02:38:20

````
84 True
Counter({'LININF': 84})

real	0m5.047s
user	0m20.295s
sys	0m0.968s
7 0.2 EMPTY
5 0.2 EMPTY
1 0.2 EMPTY
2 0.2 EMPTY
````

### TOOL CALL Bash  2026-12-25T02:38:37

````
command:
cd /WORK; cat > scripts/ext1.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pickle,time
from l5 import *
from multiprocessing import Pool
from collections import Counter
def loadL(fn): return [[[G(F(a),F(b)) for a,b in r] for r in A] for A in pickle.load(open(fn,'rb'))]
def job(a):
    A,nb=a; t0=time.time(); free,W,qs=ext.quadrics(A,C5,5,nb)
    if free is None: return nb,'LININF',0
    r=ext.rrefp(qs); 
    lin=sum(1 for q in r if max(map(len,q))<=1); inc=any(set(q)=={()} for q in r)
    return nb,(len(free),len(qs),len(r),lin,inc),time.time()-t0
if __name__=='__main__':
    L=loadL(sys.argv[2]); L=L[::7]
    nbs=[(0,),(0,1),(0,2),(0,1,2),(0,1,3),(0,1,2,3),(0,1,2,3,4)]
    with Pool(30) as p:
        R=p.map(job,[(A,set(nb)) for nb in nbs for A in L],chunksize=1)
    C=Counter((tuple(sorted(r[0])),r[1]) for r in R)
    for k,v in sorted(C.items(),key=str): print(k,v)
    print(max(r[2] for r in R))
E
time timeout 170 python3 -I scripts/ext1.py scripts runs/L5a.pkl
cat > scripts/lcchain.py <<'E'
import itertools
def lc(adj,v):
    a=list(adj)
    N=a[v]
    n=len(a)
    for i in range(n):
        if N>>i&1: a[i]^=N&~(1<<i)
    return tuple(a)
def cls(adj):
    seen={adj};st=[adj]
    while st:
        x=st.pop()
        for v in range(len(x)):
            y=lc(x,v)
            if y not in seen: seen.add(y);st.append(y)
    return seen
def mk(n,E):
    a=[0]*n
    for i,j in E:a[i]|=1<<j;a[j]|=1<<i
    return tuple(a)
gr={'W5':mk(6,[(i,(i+1)%5) for i in range(5)]+[(5,i) for i in range(5)]),'BW3':mk(7,[(i,(i+1)%6) for i in range(6)]+[(6,0),(6,2),(6,4)]),'W7':mk(8,[(i,(i+1)%7) for i in range(7)]+[(7,i) for i in range(7)])}
from collections import Counter
for nm,a in gr.items():
    C=cls(a); n=len(a); print(nm,len(C)); res=Counter()
    for x in C:
        for p in itertools.permutations(range(n),5):
            if p[0]!=min(p) or p[1]>p[4]: continue
            if all((x[p[i]]>>p[j]&1)==(1 if (j-i)%5 in(1,4) else 0) for i in range(5) for j in range(i+1,5)):
                rest=[v for v in range(n) if v not in p]
                nb=[tuple(i for i in range(5) if x[v]>>p[i]&1) for v in rest]
                ed=tuple((i,j) for i,j in itertools.combinations(range(len(rest)),2) if x[rest[i]]>>rest[j]&1)
                # canonical under dihedral+perm
                best=None
                for s in (1,-1):
                    for r in range(5):
                        nb2=[tuple(sorted((s*i+r)%5 for i in t)) for t in nb]
                        for q in itertools.permutations(range(len(rest))):
                            c=(tuple(nb2[i] for i in q),tuple(sorted(tuple(sorted((q.index(i),q.index(j)))) for i,j in ed)))
                            if best is None or c<best: best=c
                res[best]+=1
    print(len(res))
    for c in sorted(res)[:60]: print('  ',c)
E
time timeout 170 python3 -I scripts/lcchain.py > runs/lcchain.log; grep -v '^  ' runs/lcchain.log; grep -A22 BW3 runs/lcchain.log; cut -c1-300 runs/c5c.log | tail -2

description:
Test one-site extensions and enumerate chains containing C5

timeout:
360000
````

### TOOL RESULT  2026-12-25T02:38:43

````
((0, 1), 'LININF') 4
((0, 1), (15, 210, 109, 14, False)) 7
((0, 1), (15, 210, 110, 15, False)) 1
((0, 1, 2), (15, 209, 106, 11, False)) 1
((0, 1, 2), (15, 210, 106, 11, False)) 10
((0, 1, 2), (15, 210, 107, 12, False)) 1
((0, 1, 2, 3), 'LININF') 4
((0, 1, 2, 3), (15, 210, 109, 14, False)) 7
((0, 1, 2, 3), (15, 210, 110, 15, False)) 1
((0, 1, 2, 3, 4), 'LININF') 12
((0, 1, 3), 'LININF') 3
((0, 1, 3), (15, 209, 109, 14, False)) 1
((0, 1, 3), (15, 210, 109, 14, False)) 7
((0, 1, 3), (15, 210, 110, 15, False)) 1
((0, 2), (15, 209, 106, 11, False)) 1
((0, 2), (15, 209, 107, 12, False)) 2
((0, 2), (15, 210, 106, 11, False)) 5
((0, 2), (15, 210, 107, 12, False)) 4
((0,), (15, 209, 106, 11, False)) 4
((0,), (15, 210, 106, 11, False)) 5
((0,), (15, 210, 107, 12, False)) 3
0.08517742156982422

real	0m0.507s
user	0m3.864s
sys	0m0.863s

real	0m5.709s
user	0m5.698s
sys	0m0.008s
W5 132
1
BW3 532
3
W7 3156
16
BW3 532
3
   (((0, 1), (0, 1, 2, 4)), ((0, 1),))
   (((0, 1), (0, 1, 3)), ())
   (((0, 1, 2, 3), (1, 2, 4)), ())
W7 3156
16
   (((0,), (0, 1), (0, 2, 3, 4)), ((0, 1), (0, 2)))
   (((0,), (0, 1, 2), (0, 3, 4)), ((0, 1), (0, 2), (1, 2)))
   (((0,), (0, 1, 3), (0, 2, 4)), ((0, 1), (0, 2), (1, 2)))
   (((0,), (1,), (2, 3, 4)), ((0, 1), (0, 2), (1, 2)))
   (((0,), (1, 2), (3, 4)), ((0, 1), (0, 2)))
   (((0,), (1, 3), (2, 4)), ((0, 1), (0, 2)))
   (((0, 1), (0, 1, 2), (0, 1, 3, 4)), ((0, 2),))
   (((0, 1), (0, 2, 3), (0, 4)), ((0, 1), (1, 2)))
   (((0, 1), (0, 2, 3), (0, 4)), ((0, 2),))
   (((0, 1), (0, 2, 4), (0, 3)), ((0, 2),))
   (((0, 1, 2), (0, 1, 2, 3), (0, 1, 2, 4)), ((1, 2),))
   (((0, 1, 2), (0, 2, 3), (0, 2, 4)), ((0, 1), (0, 2), (1, 2)))
   (((0, 1, 2), (1, 3), (1, 4)), ((1, 2),))
   (((0, 1, 2, 3), (0, 1, 3), (0, 1, 3, 4)), ((0, 1), (1, 2)))
   (((0, 1, 2, 3), (0, 1, 3), (0, 1, 3, 4)), ((0, 2),))
   (((0, 1, 2, 3), (0, 2), (0, 2, 4)), ((0, 2), (1, 2)))
1 0.2 EMPTY
2 0.2 EMPTY
````

### TOOL CALL Bash  2026-12-25T02:39:06

````
command:
cd /WORK; cat > scripts/chain.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pickle,time,math
from l5 import *
from ext import padd,pmul,g,key
from ext1 import loadL
from multiprocessing import Pool
from collections import Counter
def rsq(x):
    x=F(x)
    if x<0: return None
    a,b=int(x.numerator),int(x.denominator); p,q=math.isqrt(a),math.isqrt(b)
    return F(p,q) if p*p==a and q*q==b else None
def gsqrt(z):
    n=rsq(z.r*z.r+z.i*z.i)
    if n is None: return None
    for s in (1,-1):
        r=rsq((n+z.r)/2) 
        if r is None: continue
        t=rsq((n-z.r)/2)
        if t is None: continue
        w=G(r,t if z.i>=0 else -t)
        if w*w==z: return w
    return None
def subst(p,v,e):
    """replace var v by poly e in p"""
    r={}
    for k,c in p.items():
        t={():c}
        for x in k: t=pmul(t,e if x==v else {(x,):G(1)})
        r=padd(r,t)
    return r
def rr(ps,deg=2):
    r=ext.rref([{key(k):v for k,v in q.items()} for q in ps if q])
    return [{k[1]:v for k,v in q.items()} for q in r.values()]
def solve(ps,vs):
    """all common zeros; returns list of dict var->poly (triangular), or raises"""
    ps=rr(ps)
    if any(set(p)=={()} for p in ps): return []
    vs=set(vs)
    if not ps:
        if vs: raise ValueError(('POSDIM',len(vs)))
        return [{}]
    lin=[p for p in ps if max(map(len,p))==1]
    if lin:
        subs=[]
        q=ps
        for p in lin:   # reduced: leading vars distinct and not in the others
            v=max((k for k in p if k))[0]; c=p[(v,)]
            e={k:-x/c for k,x in p.items() if k!=(v,)}
            subs.append((v,e))
        q=[p for p in ps if max(map(len,p))>1]
        for v,e in subs: q=[subst(p,v,e) for p in q]
        out=[]
        for s in solve(q,vs-{v for v,_ in subs}):
            s=dict(s)
            for v,e in subs:
                val=G(0)
                for k,x in e.items(): val=val+(x*s[k[0]] if k else x)
                s[v]=val
            out.append(s)
        return out
    for p in ps:
        sv={x for k in p for x in k}
        if len(sv)==1 and max(map(len,p))==2:
            v=sv.pop(); a=p[(v,v)];b=g(p.get((v,),0));c=g(p.get((),0))
            d=gsqrt(b*b-4*a*c)
            if d is None: raise ValueError(('IRRED',repr(p)))
            roots={(-b+d)/(2*a),(-b-d)/(2*a)}
            out=[]
            for r in roots:
                for s in solve([subst(q,v,{():r}) for q in ps],vs-{v}): s=dict(s); s[v]=r; out.append(s)
            return out
    # product of two linear forms c*(x)(y)+...: try p reducible with monomial xy only
    for p in ps:
        ks=[k for k in p if len(k)==2]
        if len(ks)==1 and ks[0][0]!=ks[0][1]:
            x,y=ks[0]; c=p[ks[0]]; al=g(p.get((y,),0))/c; be=g(p.get((x,),0))/c
            rest=[k for k in p if len(k)==1 and k[0] not in (x,y)]
            if not rest and g(p.get((),0))/c==al*be:
                out=[]
                for v,r in ((x,-al),(y,-be)):
                    for s in solve([subst(q,v,{():r}) for q in ps],vs-{v}): s=dict(s); s[v]=r; out.append(s)
                return [dict(t) for t in {tuple(sorted(s.items(),key=lambda z:z[0])) for s in out}]
    raise ValueError(('HARD',len(vs),len(ps),[ {k:repr(v) for k,v in p.items()} for p in ps[:3]]))
def extend(A,E,n,nb):
    """all rank-two W, as extended matrices on n+1 sites (new site last); [] if none"""
    free,W,qs=ext.quadrics(A,E,n,nb)
    if free is None: return 'LININF',[]
    sols=solve(qs,range(len(free))); N=2*n; out=[]
    for s in sols:
        w=[[G(0)]*N for _ in range(N)]
        for (a,b),p in W.items():
            v=G(0)
            for k,x in p.items(): v=v+(x*s[k[0]] if k else x)
            w[a][b]=v; w[b][a]=-v
        # W = x y^T - y x^T : pick a,b with w_ab!=0: x=row? x_c = w_{c b}/w_ab , y_c = w_{a c}
        a,b=next((a,b) for a in range(N) for b in range(N) if w[a][b])
        x=[w[c][b]/w[a][b] for c in range(N)]; y=[w[a][c] for c in range(N)]
        assert all(w[c][d]==x[c]*y[d]-y[c]*x[d] for c in range(N) for d in range(N))
        B=[r[:]+[G(0),G(0)] for r in A]+[[G(0)]*(N+2) for _ in range(2)]
        B[N][N+1]=G(1);B[N+1][N]=G(-1)
        for c in range(N):
            B[N][c]=x[c];B[c][N]=-x[c];B[N+1][c]=y[c];B[c][N+1]=-y[c]
        out.append(B)
    return 'OK',out
def job(a):
    A,E,n,nb=a; t0=time.time()
    try: st,o=extend(A,E,n,nb)
    except ValueError as ex: return str(ex.args[0]),[],time.time()-t0
    E2=E|{frozenset((i,n)) for i in nb}
    for B in o:
        if not ext.check(B,E2,n+1):
            # sign of (x,y) orientation
            return 'BADSIGN',[],0
    return (st,len(o)),o,time.time()-t0
def tojson(L): return [[[(str(x.r),str(x.i)) for x in r] for r in A] for A in L]
def run(name,L,steps,p):
    E=set(C5); n=5
    for nb in steps:
        R=p.map(job,[(A,E,n,set(nb)) for A in L],chunksize=1)
        L=[B for r in R for B in r[1]]
        print(name,n,'->',n+1,nb,dict(Counter(r[0] for r in R)),'total',len(L),'maxt',round(max([r[2] for r in R]+[0]),1),flush=True)
        E|={frozenset((i,n)) for i in nb}; n+=1
        if not L: break
    return L
if __name__=='__main__':
    L=loadL(sys.argv[2])
    with Pool(30) as p:
        run('BW3a',L,[(0,1),(0,1,3)],p)
        run('BW3b',L,[(0,1,3),(0,1)],p)
        run('W7',L,[(0,),(1,2,5),(3,4,5)],p)
E
time timeout 170 python3 -I scripts/chain.py scripts runs/L5a.pkl | cut -c1-900

description:
Run exact extension chains for BW3 and W7

timeout:
200000
````

### TOOL RESULT  2026-12-25T02:39:08

````
BW3a 5 -> 6 (0, 1) {('OK', 2): 57, ('LININF', 0): 26, ('OK', 1): 1} total 115 maxt 0.1
BW3a 6 -> 7 (0, 1, 3) {('LININF', 0): 115} total 0 maxt 0.0
BW3b 5 -> 6 (0, 1, 3) {('LININF', 0): 29, ('OK', 2): 54, ('OK', 1): 1} total 109 maxt 0.1
BW3b 6 -> 7 (0, 1) {('LININF', 0): 109} total 0 maxt 0.0
W7 5 -> 6 (0,) {"('HARD', 4, 5, [{(0, 8): '(0-1i)', (1, 1): '1', (1,): '(-2-2i)'}, {(1, 4): '1', (0, 1): '-2', (0, 8): '-1', (1,): '(-2+2i)'}, {(0, 1): '(0+1i)', (0, 0): '-2', (0,): '(4-4i)', (0, 4): '1', (4,): '(-2+2i)', (1,): '(-2-2i)'}])": 1, "('HARD', 4, 5, [{(0, 7): '(0-1i)', (1, 1): '1', (1,): '(-2-2i)'}, {(1, 2): '1', (0, 1): '(-1-1i)'}, {(0, 0): '(-1-1i)', (0, 2): '1', (0,): '4', (2,): '(-2+2i)'}])": 1, "('HARD', 3, 1, [{(0, 8): '(0-1i)', (1, 1): '1', (1,): '(-2-2i)'}])": 18, "('HARD', 4, 5, [{(0, 7): '(0-1i)', (1, 1): '1', (1,): '(-2-2i)'}, {(0, 1): '(0+1i)', (0, 3): '1', (0, 0): '-2'}, {(0, 1): '-2', (0,): '(4+4i)', (0, 7): '-1', (1, 3): '1', (3,): '(-2-2i)'}])": 3, "('HARD', 4, 5, [{(0, 8): '(0-1i)', (1, 1): '1', (1,): '(-2-2i)'}, {(0, 1): '(-1-1i)', (0, 8): '(0-1i)', (0,): '(0+4i)', (1, 2): '1', (2,): '(-2-2i)'}, {(0, 1): '-1', (0, 2): '1', (0, 0): '(-1-1i)'}])": 1, "('HARD',

real	0m1.337s
user	0m21.383s
sys	0m1.362s
````

## ASSISTANT  2026-12-25T02:39:12

BW3 is excluded too: the second added vertex is always inconsistent, at the linear level. W7 needs an extension order where every step is rigid, so I'm trying those orders.

### TOOL CALL Bash  2026-12-25T02:39:20

````
command:
cd /WORK; cat >> notes.md <<'E'
- 02:55 UTC. scripts/ext.py, chain.py: exact extension works. W5=C5+(0,1,2,3,4): linear system inconsistent for all 84 (of the 15 branches). BW3 = C5+(0,1)+(0,1,3): 115 six-site solutions, then linear inconsistent for all.
  W7 needs rigid order (pendant step is not rigid). Branch (B2,A2) of L5 still to be solved.
E
cat > scripts/w7.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import ast
from chain import *
import itertools
if __name__=='__main__':
    L=loadL(sys.argv[2]); cfg=[]; on=False
    for l in open(sys.argv[3]):
        if l.startswith('W7'): on=True
        elif on and l.startswith('  '): cfg.append(ast.literal_eval(l.strip()))
    with Pool(30) as p:
        for c,ed in cfg:
            for o in itertools.permutations(range(3)):
                if len(c[o[0]])==1 or (len(c[o[0]])==3 and sorted((b-a)%5 for a,b in zip(c[o[0]],c[o[0]][1:]+c[o[0]][:1]))==[1,1,3]) or (len(c[o[0]])==2 and (c[o[0]][1]-c[o[0]][0])%5 in (2,3)): continue
                e=lambda i,j:(min(i,j),max(i,j)) in ed
                st=[c[o[0]], c[o[1]]+((5,) if e(o[0],o[1]) else ()), c[o[2]]+((5,) if e(o[0],o[2]) else ())+((6,) if e(o[1],o[2]) else ())]
                try:
                    E=set(C5);n=5;X=L;msg=[]
                    for nb in st:
                        R=p.map(job,[(A,E,n,set(nb)) for A in X],chunksize=1)
                        bad=[r[0] for r in R if isinstance(r[0],str)]
                        X=[B for r in R for B in r[1]]
                        msg.append((len(X),len(bad),bad[0][:60] if bad else ''))
                        if bad: break
                        E|={frozenset((i,n)) for i in nb}; n+=1
                    print(st,msg,flush=True)
                except Exception as ex: print(st,'EXC',repr(ex)[:100],flush=True)
E
time timeout 170 python3 -I scripts/w7.py scripts runs/L5a.pkl runs/lcchain.log > runs/w7.log 2>&1; grep -c . runs/w7.log; grep "), (0, 0, '')\]" runs/w7.log | head -20; grep -v "), (0, 0, '')\]" runs/w7.log | cut -c1-200| head -12;  cut -c1-300 runs/c5c.log | tail -2

description:
Search for a rigid extension chain for W7

timeout:
200000
````

### TOOL RESULT  2026-12-25T02:40:03

````
real	0m42.465s
user	15m8.289s
sys	0m3.862s
56
[(0, 1), (0, 5), (0, 2, 3, 4, 6)] [(115, 0, ''), (61, 0, ''), (0, 0, '')]
[(0, 1), (0, 2, 3, 4), (0, 5, 6)] [(115, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 2, 3, 4), (0, 5), (0, 1, 6)] [(111, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 2, 3, 4), (0, 1), (0, 5, 6)] [(111, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 1, 3), (0, 5), (0, 2, 4, 5, 6)] [(109, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 1, 3), (0, 2, 4, 5), (0, 5, 6)] [(109, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 2, 4), (0, 5), (0, 1, 3, 5, 6)] [(113, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 2, 4), (0, 1, 3, 5), (0, 5, 6)] [(113, 0, ''), (57, 0, ''), (0, 0, '')]
[(1, 2), (0, 5), (3, 4, 6)] [(111, 0, ''), (57, 0, ''), (0, 0, '')]
[(1, 2), (3, 4), (0, 5, 6)] [(111, 0, ''), (61, 0, ''), (0, 0, '')]
[(3, 4), (0, 5), (1, 2, 6)] [(115, 0, ''), (57, 0, ''), (0, 0, '')]
[(3, 4), (1, 2), (0, 5, 6)] [(115, 0, ''), (61, 0, ''), (0, 0, '')]
[(0, 1), (0, 1, 2), (0, 1, 3, 4, 5)] [(115, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 1), (0, 1, 3, 4, 5), (0, 1, 2)] [(115, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 1, 3, 4), (0, 1, 5), (0, 1, 2)] [(111, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 1, 3, 4), (0, 1, 2), (0, 1, 5)] [(111, 0, ''), (61, 0, ''), (0, 0, '')]
[(0, 1), (0, 2, 3, 5), (0, 4, 6)] [(115, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 1), (0, 4), (0, 2, 3, 5, 6)] [(115, 0, ''), (61, 0, ''), (0, 0, '')]
[(0, 2, 3), (0, 1, 5), (0, 4, 5)] [(109, 0, ''), (57, 0, ''), (0, 0, '')]
[(0, 2, 3), (0, 4, 5), (0, 1, 5)] [(109, 0, ''), (49, 0, ''), (0, 0, '')]
1 0.2 EMPTY
2 0.2 EMPTY
````

### TOOL CALL Bash  2026-12-25T02:42:20

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
- 03:00 UTC. ALL THREE EXCLUDED modulo branch (B2,A2) of L5. Chains (nb lists, new sites 5,6,7): W5 [(0,1,2,3,4)]; BW3 [(0,1),(0,1,3)]; W7 [(0,1),(0,1,2),(0,1,3,4,5)]. Final step always LINEAR inconsistent. runs/w7.log.
- Hand reduction of L5 (sites 1..5, q24=2diag(0,1), q41=s[[a,b],[0,0]] (A) or s[[a,0],[b,0]] (B), q13=2P, P=[[x,y],[z,1-x]]).
  Quad 1234 gives: A: a/2+x=1. B: a/2+x+by=1. Families b=1: A1 x=z=0,a=2,y free. A2a x=1,a=0,z=0,y free. A2b y=-1/2,z=-2x(1-x),a=2(1-x).
  B1 x=y=0,a=2,z free. B2a x=1,a=0,y=0,z free. B2b x=(1-t)/2,a=1+1/t,y=(t-1/t)/2,z=-t/2. b=0: a=2,x=0,yz=0.
  Right half (q52=s M(c,d), q35=2P') = transpose of left with A<->B. Then H=q51 enters linearly.
- Corollary: SLOCC closure of circle graph states (open question in arXiv:2603.08847 Sec 1.2.2).
TODO: out/verify.py (stdlib exact), proof.md, independent check, sanity of Bouchet list for n<=7.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Exact checker: graph states that are projected fermionic Gaussian states.
Standard library only. Every step that belongs to the proof uses exact arithmetic in Q(i).
Run: python3 -I verify.py [--save DIR]
"""
import itertools, sys, time, random, json, os, cmath
from fractions import Fraction as F
from multiprocessing import Pool

# ---------------------------------------------------------------- Gaussian rationals
class G:
    __slots__ = ('r', 'i')
    def __init__(s, r=0, i=0): s.r = F(r); s.i = F(i)
    def __add__(s, o): o = g(o); return G(s.r + o.r, s.i + o.i)
    __radd__ = __add__
    def __neg__(s): return G(-s.r, -s.i)
    def __sub__(s, o): o = g(o); return G(s.r - o.r, s.i - o.i)
    def __rsub__(s, o): return g(o) - s
    def __mul__(s, o): o = g(o); return G(s.r*o.r - s.i*o.i, s.r*o.i + s.i*o.r)
    __rmul__ = __mul__
    def inv(s): n = s.r*s.r + s.i*s.i; return G(s.r/n, -s.i/n)
    def __truediv__(s, o): return s*g(o).inv()
    def __bool__(s): return s.r != 0 or s.i != 0
    def __eq__(s, o): o = g(o); return s.r == o.r and s.i == o.i
    def __hash__(s): return hash((s.r, s.i))
    def __repr__(s): return str(s.r) if s.i == 0 else '(%s%+gi)' % (s.r, float(s.i))
def g(o): return o if isinstance(o, G) else G(o)
ONE, ZERO = G(1), G(0)

# ---------------------------------------------------------------- sparse polynomials: {sorted tuple of variables: G}
def con(c): c = g(c); return {(): c} if c else {}
def var(v): return {(v,): ONE}
def padd(p, q, f=ONE):
    r = dict(p)
    for k, v in q.items():
        w = r.get(k, ZERO) + v*f
        if w: r[k] = w
        else: r.pop(k, None)
    return r
def pmul(p, q):
    r = {}
    for a, u in p.items():
        for b, v in q.items():
            k = tuple(sorted(a + b)); r[k] = r.get(k, ZERO) + u*v
    return {k: v for k, v in r.items() if v}
def scal(c, p): c = g(c); return {k: c*v for k, v in p.items()} if c else {}
def subst(p, v, e):
    r = {}
    for k, c in p.items():
        t = {tuple(x for x in k if x != v): c}
        for _ in range(k.count(v)): t = pmul(t, e)
        r = padd(r, t)
    return r
def mkey(k): return (len(k), k)

# ---------------------------------------------------------------- exact elimination
def rref(rows):
    """Reduced echelon form. rows: dicts column -> G. The pivot of a row is its largest column."""
    piv = {}
    for row in rows:
        row = dict(row)
        for c in [c for c in row if c in piv]: row = padd(row, piv[c], -row[c])
        if not row: continue
        c = max(row); row = scal(row[c].inv(), row)
        for p in piv:
            if c in piv[p]: piv[p] = padd(piv[p], row, -piv[p][c])
        piv[c] = row
    return piv
def reduce_polys(ps):
    return [{k[1]: v for k, v in q.items()}
            for q in rref([{mkey(k): v for k, v in p.items()} for p in ps if p]).values()]

# ---------------------------------------------------------------- univariate polynomials over Q(i) (coefficient lists, low first)
def utrim(p):
    while p and not p[-1]: p = p[:-1]
    return p
def udiv(p, q):
    p = list(p); out = [ZERO]*max(len(p) - len(q) + 1, 0)
    for k in range(len(p) - len(q), -1, -1):
        f = p[k + len(q) - 1]/q[-1]; out[k] = f
        for j, c in enumerate(q): p[k + j] = p[k + j] - f*c
    return out, utrim(p)
def ugcd(p, q):
    while q: p, q = q, udiv(p, q)[1]
    return p
def uroots(p):
    """All roots of p, which must split into linear factors over Q(i). Otherwise None. The result is certified by division."""
    p = utrim(list(p)); d = utrim([c*k for k, c in enumerate(p)][1:])
    p = udiv(p, ugcd(p, d))[0] if d else p            # squarefree part
    roots = []
    z = [cmath.rect(1 + max(abs(complex(c.r, c.i)/complex(p[-1].r, p[-1].i)) for c in p)*0.5, 0.4 + 2*cmath.pi*k/(len(p) - 1))
         for k in range(len(p) - 1)]
    cf = [complex(float(c.r), float(c.i)) for c in p]
    for _ in range(300):                               # Durand-Kerner, only used to guess
        for a in range(len(z)):
            v = 0
            for c in reversed(cf): v = v*z[a] + c
            w = cf[-1]
            for b in range(len(z)):
                if b != a: w *= z[a] - z[b]
            z[a] -= v/w if w else 1e-3
    for x in z:
        r = G(F(x.real).limit_denominator(1000), F(x.imag).limit_denominator(1000))
        q, rem = udiv(p, [-r, ONE])
        if rem: return None
        roots.append(r); p = q
    return roots if len(p) == 1 else None

# ---------------------------------------------------------------- complete solver for small zero-dimensional systems
class Unsolved(Exception): pass
def univariate_member(ps, vs, D):
    lead = {mkey(max(p, key=mkey)): {mkey(k): v for k, v in p.items()} for p in ps}
    for v in vs:
        rows = []
        for k in range(D + 1):
            col = mkey((v,)*k)
            nf = {col: ONE}
            if col in lead: nf = padd(nf, lead[col], -ONE)
            rows.append({**{(1, c): x for c, x in nf.items()}, (0, k): ONE})   # (0,k) tracks the power
        for row in rref(rows).values():
            if all(c[0] == 0 for c in row):
                return v, [row.get((0, k), ZERO) for k in range(D + 1)]
    return None
def solve(ps, vs, maxdeg=7):
    """All common zeros in C^vs of the polynomials ps, as dicts. Every zero is returned, because each step only replaces
    the system by members of the same ideal, by a linear substitution, or by the full list of roots of a univariate member."""
    vs = frozenset(vs); ps = reduce_polys(ps); D = max([len(k) for p in ps for k in p] + [1])
    while True:
        if any(set(p) == {()} for p in ps): return []
        if not vs: return [{}]
        if not ps: raise Unsolved('free variables %s' % sorted(vs))
        lin = next((p for p in ps if max(map(len, p)) == 1), None)
        if lin is not None:
            v = max(k for k in lin if k)[0]; c = lin[(v,)]
            e = {k: -x/c for k, x in lin.items() if k != (v,)}
            out = []
            for s in solve([subst(p, v, e) for p in ps if p is not lin], vs - {v}, maxdeg):
                val = ZERO
                for k, x in e.items(): val = val + (x*s[k[0]] if k else x)
                out.append({**s, v: val})
            return out
        u = univariate_member(ps, sorted(vs), D)
        if u is not None:
            v, co = u; roots = uroots(co)
            if roots is None: raise Unsolved('roots outside Q(i)')
            return [{**s, v: r} for r in roots for s in solve([subst(p, v, con(r)) for p in ps], vs - {v}, maxdeg)]
        new = reduce_polys(ps + [pmul(p, var(v)) for p in ps for v in vs if max(map(len, p)) < D])
        if len(new) == len(ps):
            D += 1
            if D > maxdeg: raise Unsolved('degree bound')
        ps = new

# ---------------------------------------------------------------- Pfaffians
def pfaffians(A, add, mul, one, zero):
    """memoised map: bitmask of modes -> Pfaffian of the principal submatrix"""
    memo = {0: one}
    def pf(m):
        if m in memo: return memo[m]
        i = (m & -m).bit_length() - 1; rest = m ^ (1 << i); r = zero; sg = 1; t = rest
        while t:
            k = (t & -t).bit_length() - 1; t &= t - 1
            if A[i][k]:
                x = pf(rest ^ (1 << k))
                if x: r = add(r, mul(A[i][k], x), sg)
            sg = -sg
        memo[m] = r; return r
    return pf
def pf_num(A): return pfaffians(A, lambda r, x, s: r + x if s > 0 else r - x, lambda a, b: a*b, ONE, ZERO)
def pf_pol(A): return pfaffians(A, lambda r, x, s: padd(r, x, g(s)), pmul, con(1), {})
def mask(S): return sum(3 << (2*i) for i in S)
def subsets(n, lo=1): return [S for k in range(lo, n + 1) for S in itertools.combinations(range(n), k)]
def ecount(S, E): return sum(1 for p in itertools.combinations(S, 2) if p in E)
def is_solution(A, E, n):
    pf = pf_num(A)
    return (all(A[i][j] == -A[j][i] for i in range(2*n) for j in range(2*n))
            and all(pf(mask(S)) == (-1)**ecount(S, E) for S in subsets(n)))
def cyc(n): return {(i, i + 1) for i in range(n - 1)} | {(0, n - 1)}
C5 = cyc(5)

# ---------------------------------------------------------------- Lemma 5: all solutions for the 5-cycle (sites 0..4)
def mat(a, b, c, d): return [[a, b], [c, d]]
def tr2(M): return [[M[0][0], M[1][0]], [M[0][1], M[1][1]]]
def left_families(p, q):
    """(name, a, b, x, y, z, extra) with b = 1, parameter p (q = 1/p in B2b). M(a,b) is [[a,b],[0,0]] (A) or [[a,0],[b,0]] (B)."""
    P, Q = var(p), var(q); o, z0 = con(1), {}
    half = F(1, 2)
    return [('A1', con(2), o, z0, P, z0, []),
            ('A2a', z0, o, o, P, z0, []),
            ('A2b', scal(2, padd(o, P, -ONE)), o, P, con(-half), scal(-2, padd(P, pmul(P, P), -ONE)), []),
            ('B1', con(2), o, z0, z0, P, []),
            ('B2a', z0, o, o, z0, P, []),
            ('B2b', padd(o, Q), o, scal(half, padd(o, P, -ONE)), scal(half, padd(P, Q, -ONE)), scal(-half, P),
             [padd(pmul(P, Q), con(-1))])]
def zero_families(p):
    P = var(p); z0 = {}
    return [('Z1', con(2), z0, z0, P, z0, []), ('Z2', con(2), z0, z0, z0, P, [])]
def half_mats(f):
    n, a, b, x, y, z, ex = f
    M = mat(a, b, {}, {}) if n[0] in 'AZ' else mat(a, {}, b, {})
    return M, mat(x, y, z, padd(con(1), x, -ONE)), ex
def c5_matrix(M41, P13, M52, P35):
    """polynomial 10 x 10 matrix, sites 1..5 of the text are 0..4. H = q_51 has entries h0..h3."""
    p, m = con(G(1, 1)), con(G(1, -1)); z0 = {}
    dp, dm = mat(p, z0, z0, m), mat(m, z0, z0, p)
    mul = lambda X, Y: [[padd(pmul(X[i][0], Y[0][j]), pmul(X[i][1], Y[1][j])) for j in (0, 1)] for i in (0, 1)]
    two = lambda X: [[scal(2, e) for e in r] for r in X]
    q = {(0, 1): dp, (1, 2): dm, (2, 3): dp, (3, 4): dm, (4, 0): mat(var('h0'), var('h1'), var('h2'), var('h3')),
         (0, 2): two(P13), (2, 4): two(P35), (1, 3): mat(z0, z0, z0, con(2)), (3, 0): mul(dm, M41), (4, 1): mul(M52, dp)}
    A = [[{} for _ in range(10)] for _ in range(10)]
    for i in range(5): A[2*i][2*i + 1] = con(1); A[2*i + 1][2*i] = con(-1)
    for (i, j), a in q.items():                       # block A_ij = q_ij J, J = [[0,1],[-1,0]]
        for r in (0, 1):
            for c, e in ((0, scal(-1, a[r][1])), (1, a[r][0])):
                A[2*i + r][2*j + c] = e; A[2*j + c][2*i + r] = scal(-1, e)
    return A
def c5_cases():
    L, L0 = left_families('p', 'pp'), zero_families('p')
    R, R0 = left_families('r', 'rr'), zero_families('r')
    d, e = var('d'), var('dd')
    out = []
    for l in L + L0:
        for r in R + R0:
            M, P, ex = half_mats(l); N, Q, ey = half_mats(r); N, Q = tr2(N), tr2(Q)   # right half: transpose
            eq = ex + ey
            if l in L and r in R:                       # torus gauge used on the left, free scale d on the right
                N = mat(N[0][0], pmul(N[0][1], d), pmul(N[1][0], e), N[1][1])
                Q = mat(Q[0][0], pmul(Q[0][1], d), pmul(Q[1][0], e), Q[1][1])
                eq = eq + [padd(pmul(d, e), con(-1))]
            out.append((l[0] + '/' + r[0], M, P, N, Q, eq))
    return out
def c5_solve(case):
    name, M, P, N, Q, eq = case
    A = c5_matrix(M, P, N, Q); pf = pf_pol(A)
    eq = eq + [padd(pf(mask(S)), con(-(-1)**ecount(S, C5))) for S in subsets(5)]
    eq = [e for e in eq if e]
    vs = {v for e in eq for k in e for v in k} | {v for r in A for e in r for k in e for v in k}
    sols = []
    for s in solve(eq, vs):
        B = [[sum((c*prod(s[v] for v in k) for k, c in e.items()), ZERO) for e in r] for r in A]
        sols.append(B)
    return name, sols
def prod(it):
    r = ONE
    for x in it: r = r*x
    return r

# ---------------------------------------------------------------- Lemma 6: adding one site
def linear_system(A, E, n, nb):
    """Rows of the linear equations for W_ab (a<b). Column () is the constant."""
    pf = pf_num(A); rows = []
    for S in subsets(n):
        m = mask(S); ms = [x for i in S for x in (2*i, 2*i + 1)]; row = {}
        for p, q in itertools.combinations(range(len(ms)), 2):
            v = pf(m ^ (1 << ms[p]) ^ (1 << ms[q]))
            if v: row[(ms[p], ms[q])] = v if (q - p) % 2 else -v
        e = (-1)**ecount(S, E); c = e*(-1)**sum(1 for i in S if i in nb) - e
        if c: row[()] = G(c)
        rows.append(row)
    return rows
def extend(args):
    A, E, n, nb = args; N = 2*n
    piv = rref(linear_system(A, E, n, nb))
    if () in piv: return 'linear', []
    free = {}
    pairs = list(itertools.combinations(range(N), 2))
    for c in pairs:
        if c not in piv: free[c] = len(free)
    W = {c: ({(free[c],): ONE} if c in free else {(() if k == () else (free[k],)): -v for k, v in piv[c].items() if k != c}) for c in pairs}
    qs = []
    for a, b, c, d in itertools.combinations(range(N), 4):
        q = padd(padd(pmul(W[a, b], W[c, d]), pmul(W[a, c], W[b, d]), -ONE), pmul(W[a, d], W[b, c]))
        if q: qs.append(q)
    out = []
    for s in solve(qs, range(len(free))):
        w = [[ZERO]*N for _ in range(N)]
        for (a, b), p in W.items():
            v = sum((c*prod(s[x] for x in k) for k, c in p.items()), ZERO); w[a][b] = v; w[b][a] = -v
        a, b = next((a, b) for a in range(N) for b in range(N) if w[a][b])
        x = [w[c][b]/w[a][b] for c in range(N)]; y = [w[a][c] for c in range(N)]
        B = [r[:] + [-x[c], -y[c]] for c, r in enumerate(A)] + [x + [ZERO, ONE], y + [-ONE, ZERO]]
        out.append(B)
    return ('none' if not out else 'extended'), out
E
python3 - <<'E'
src=open('/WORK/out/verify.py').read()
open('/WORK/scripts/vlib.py','w').write(src)
E
cat > scripts/tv.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import vlib,time
from vlib import *
def j(c):
    t=time.time()
    try: n,s=c5_solve(c); return n,s,time.time()-t
    except Unsolved as e: return c[0],str(e),time.time()-t
if __name__=='__main__':
    with Pool(30) as p:
        L=[]
        for n,s,t in p.imap_unordered(j,c5_cases()):
            print(n,len(s) if isinstance(s,list) else s,round(t,1),flush=True)
            if isinstance(s,list): L+=s
        U={tuple(x for r in A for x in r) for A in L}
        print('TOTAL',len(L),len(U),all(p.starmap(is_solution,[(A,C5,5) for A in L])))
E
time timeout 170 python3 -I scripts/tv.py scripts > runs/tv.log 2>&1; tail -1 runs/tv.log; wc -l runs/tv.log; grep -v " 0 " runs/tv.log | head -40|paste -sd' '; cut -c1-300 runs/c5c.log | tail -2

description:
Write exact checker core and test C5 case solver

timeout:
200000
````

### TOOL RESULT  2026-12-25T02:42:25

````
Fri Dec 25 02:42:20 UTC 2026

real	0m5.796s
user	0m10.262s
sys	0m0.304s
TOTAL 97 97 True
65 runs/tv.log
A1/B1 1 0.0 A1/B2a 1 0.0 A2a/B2a 1 0.0 A2a/B1 1 0.0 B1/A1 1 0.0 B1/A2a 1 0.0 B2a/A1 1 0.0 B2a/A2a 1 0.0 A1/A2b 2 0.0 A2a/A2b 2 0.0 A2b/B2a 2 0.0 B1/A2b 2 0.0 A2b/A2a 2 0.0 A2b/B1 2 0.0 B2a/A2b 2 0.0 A2b/A1 2 0.0 A1/B2b 2 0.0 A2a/B2b 2 0.0 A2a/A1 5 0.1 A1/A2a 5 0.1 A2a/A2a 5 0.1 A1/A1 5 0.1 B2b/A2a 2 0.1 B2b/A1 2 0.1 B2a/B2a 5 0.1 A2b/B2b 4 0.1 B1/B2a 5 0.1 B2a/B1 5 0.1 B1/B1 5 0.2 B2b/A2b 4 0.3 B2b/B2a 2 0.3 B2a/B2b 2 0.4 B1/B2b 2 0.5 B2b/B1 2 0.5 A2b/A2b 5 0.6 B2b/B2b 4 5.7 TOTAL 97 97 True
1 0.2 EMPTY
2 0.2 EMPTY
````

### TOOL CALL Bash  2026-12-25T02:43:03

````
command:
cd /WORK; date -u; ps -eo pid,etime,args | grep c5c.py | grep -v grep | head -3
P="python3 -I /TOOLS/read_paper.py"
$P 2603.08847 --lines 148-164 | cut -c1-1500
echo; $P 1703.05960 --lines 272-300 | cut -c1-900
$P 2510.05557 --grep "Theorem 5.1[23]" | cut -c1-700 | head -20
cat > scripts/seq.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import itertools
from lcchain import lc,gr
def mk(st):
    E=[(i,(i+1)%5) for i in range(5)]; n=5
    for nb in st: E+=[(i,n) for i in nb]; n+=1
    a=[0]*n
    for i,j in E:a[i]|=1<<j;a[j]|=1<<i
    return tuple(a)
def bfs(H,T):
    n=len(H); tgt={}
    for p in itertools.permutations(range(n)):
        t=[0]*n
        for i in range(n):
            for j in range(n):
                if T[i]>>j&1:t[p[i]]|=1<<p[j]
        tgt.setdefault(tuple(t),p)
    seen={H:()};q=[H]
    while q:
        nq=[]
        for x in q:
            if x in tgt: return seen[x],tgt[x]
            for v in range(n):
                y=lc(x,v)
                if y not in seen: seen[y]=seen[x]+(v,);nq.append(y)
        q=nq
print('W5',bfs(mk([(0,1,2,3,4)]),gr['W5']))
print('BW3',bfs(mk([(0,1),(0,1,3)]),gr['BW3']))
print('W7',bfs(mk([(0,1),(0,1,2),(0,1,3,4,5)]),gr['W7']))
E
python3 -I scripts/seq.py scripts | grep -v "^  "

description:
Check source statements and find local complementation sequences
````

### TOOL RESULT  2026-12-25T02:43:09

````
Fri Dec 25 02:43:03 UTC 2026
1679800       05:50 timeout 900 python3 -I scripts/c5c.py scripts
1679802       05:50 python3 -I scripts/c5c.py scripts
1679804       05:50 python3 -I scripts/c5c.py scripts
  148: We leave the characterization of (bipartite) graph states corresponding to general surface codes for future work.
  149: Such a characterization may lead to new insights into the classical simulability of graph states beyond circle graphs, by relating them to higher-genus surface-code states, for which MBQC simulation costs scale polynomially in the system size but (in general) exponentially in the genus [ 31 ] .
  150: 
  151: #### 1.2.2 Closure of circle graph states under SLOCC
  152: 
  153: As circle graph states are known to be closed under taking vertex-minors, if a graph state is obtained from a circle graph state by local Clifford operations, local Pauli measurements and classical communication (LC+LPM+CC), then it is a circle graph state itself [ 6 , 23 ] .
  154: In this work, we do prove that if a graph state is obtained from a circle graph state by any reversible local unitary transformation, then it is a circle graph state.
  155: However, it remains unknown whether any graph state obtained from a circle graph state through the more general stochastic local operations and classical communication (SLOCC) will necessarily be a circle graph state.
  156: A result like this would be an even stronger statement about the universality, or lack thereof, of circle graphs.
  157: 
  158: More precisely, MBQC on circle graph states being efficiently classically simulable implies that, under the assumption that $\mathsf{BQP}\neq\mathsf{BPP}$ (i.e. quantum computers are more powerful than classical probabilistic computers), circle graph states are not efficiently universal. Informally, a family of quantum states is efficiently universal if any quantum state that can be created efficiently with a quantum circuit, can be created efficiently by LOCC from a state in the family with polynomial overhead in the number of qubits [ 69 ] . Alternatively, a family is efficiently universal if any grid graph state can be prepared efficiently by LOCC from a state in the family with a polynomial overhead in the number of qubits.
  159: 
  160: As is, MBQC on circle graph states being efficiently classically simulable does not rule out that circle graph states are universal, in the sense of classical-quantum (CQ) universality [ 69 ] . A family of quantum states is universal, or CQ-universal, if any quantum state can be obtained by LOCC from a state in the family (without the concern of efficiency).
  161: We leave open the question of whether circle graph states are (CQ) universal.
  162: However, we remark that the opposite would be directly implied by circle graph states being closed under SLOCC (and thus LOCC).
  163: 
  164: #### 1.2.3 Unifying the proofs of efficient simulation

  272: ## 3 Bouchet’s obstructions
  273: 
  274: In this section we prove the implication $3\Rightarrow 1$ of Theorem 6 : if $\mathcal{Z}_{3}(G)$ is $\mathbb{F}$-representable over some field with $\textrm{char}(\mathbb{F})\neq 2$, then $G$ is a circle graph. The crucial ingredient of the proof is the following well-known result.
  275: 
  276: ###### Theorem 15 .
  277: 
  278: (Bouchet’s circle graph obstructions theorem [ 3 ] ) A simple graph is not a circle graph if and only if it has one of the graphs pictured in Figure 1 as a vertex-minor.
  279: 
  280: Bouchet’s theorem is useful in proving Theorem 6 because of the following result. This result is closely related to a statement given (without proof) in [ 16 , page 36] in the context of delta-matroids.
  281: 
  282: ###### Proposition 16 .
  283: 
  284: If $\mathbb{F}$ is a field with $\textrm{char}(\mathbb{F})\neq 2$ and $G\in\{W_{5},BW_{3},W_{7}\}$, then $\mathcal{Z}_{2}(G)$ is not representable over $\mathbb{F}$.
  285: 
  286: ###### Proof.
  287: 
  288: There is a transversal $T$ of $W(BW_{
[... 1107 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:43:16

````
command:
cd /WORK; cat > out/src/sanity_obstructions.py 2>/dev/null <<'E'
"""Sanity check of the three obstruction graphs, independent of the proof (numpy).
All labelled graphs on 7 vertices: mark the circle graphs (from all chord diagrams), then check that a graph is not a circle
graph exactly when some vertex-minor on 6 or 7 vertices is W5 or BW3. Also checks that BW3 and W7 are not circle graphs and that
all their vertex-deleted local equivalents are circle graphs."""
import itertools, sys
import numpy as np
def pairs(n): return list(itertools.combinations(range(n), 2))
def circle_table(n):
    """boolean table over edge bitmasks of labelled circle graphs"""
    P = pairs(n); ix = {p: i for i, p in enumerate(P)}; T = np.zeros(1 << len(P), bool); seeds = set()
    def rec(free, ch):
        if not free:
            m = 0
            for (i, (a, b)), (j, (c, d)) in itertools.combinations(enumerate(ch), 2):
                if a < c < b < d or c < a < d < b: m |= 1 << ix[i, j]
            seeds.add(m); return
        a = free[0]
        for k in range(1, len(free)): rec(free[1:k] + free[k+1:], ch + [(a, free[k])])
    rec(list(range(2*n)), [])
    T[list(seeds)] = True
    front = np.array(sorted(seeds), dtype=np.int64)
    perms = []
    for t in range(n - 1):
        s = list(range(n)); s[t], s[t+1] = s[t+1], s[t]
        perms.append([ix[tuple(sorted((s[a], s[b])))] for a, b in P])
    while len(front):
        new = []
        for pm in perms:
            y = np.zeros_like(front)
            for i, j in enumerate(pm): y |= ((front >> i) & 1) << j
            y = np.unique(y); y = y[~T[y]]; T[y] = True; new.append(y)
        front = np.concatenate(new)
    return T, P, ix
def lc_all(n, P, ix, m):
    """yield local complements (vectorised) of edge masks m at each vertex"""
    for v in range(n):
        y = m.copy()
        for a, b in P:
            if v in (a, b): continue
            y ^= (((m >> ix[tuple(sorted((v, a)))]) & (m >> ix[tuple(sorted((v, b)))])) & 1) << ix[a, b]
        yield y
def closure(n, P, ix, T):
    """close a table under local complementation"""
    front = np.nonzero(T)[0].astype(np.int64)
    while len(front):
        new = []
        for y in lc_all(n, P, ix, front):
            y = np.unique(y); y = y[~T[y]]; T[y] = True; new.append(y)
        front = np.concatenate(new)
    return T
def orbit_table(n, P, ix, edges):
    T = np.zeros(1 << len(P), bool)
    for p in itertools.permutations(range(n)):
        T[sum(1 << ix[tuple(sorted((p[a], p[b])))] for a, b in edges)] = True
    return closure(n, P, ix, T)
def delete(n, P, ix, small_ix, m, v):
    y = np.zeros_like(m)
    r = [i - (i > v) for i in range(n)]
    for a, b in P:
        if v not in (a, b): y |= ((m >> ix[a, b]) & 1) << small_ix[r[a], r[b]]
    return y
W = lambda k: [(i, (i+1) % k) for i in range(k)] + [(i, k) for i in range(k)]
BW3 = [(i, (i+1) % 6) for i in range(6)] + [(0, 6), (2, 6), (4, 6)]
C6, P6, i6 = circle_table(6); C7, P7, i7 = circle_table(7)
C5t, _, _ = circle_table(5); print('n=5 all circle:', bool(C5t.all()))
print('circle graphs closed under local complementation:', all(bool(C7[y].all()) for y in lc_all(7, P7, i7, np.nonzero(C7)[0].astype(np.int64))))
w5 = orbit_table(6, P6, i6, W(5)); print('n=6: non-circle graphs are the class of W5:', bool((~C6 == w5).all()), int(w5.sum()))
allm = np.arange(1 << 21, dtype=np.int64)
has = np.zeros(1 << 21, bool)
for v in range(7): has |= w5[delete(7, P7, i7, i6, allm, v)]
has = closure(7, P7, i7, has)          # some local equivalent has a deletion in the class of W5
b = orbit_table(7, P7, i7, BW3)
print('n=7: BW3 class minimal (no W5 minor):', not bool((b & has).any()), ' non-circle = W5-minor or BW3:', bool((~C7 == (b | has)).all()), int(b.sum()), int((~C7).sum()))
E
time python3 -I out/src/sanity_obstructions.py

description:
Independently confirm the obstruction graphs for up to seven vertices
````

### TOOL RESULT  2026-12-25T02:43:19

````
n=5 all circle: True
circle graphs closed under local complementation: True
n=6: non-circle graphs are the class of W5: True 132
n=7: BW3 class minimal (no W5 minor): True  non-circle = W5-minor or BW3: True 15960 143052

real	0m3.370s
user	0m2.995s
sys	0m0.371s
````

### TOOL CALL Bash  2026-12-25T02:44:11

````
command:
cd /WORK; for p in 1679804 1679802 1679800; do kill $p 2>/dev/null; done
sed -i 's/^- 02:45 UTC/- 02:38 UTC/;s/^- 02:55 UTC/- 02:40 UTC/;s/^- 03:00 UTC/- 02:42 UTC/' notes.md
cat >> notes.md <<'E'
- 02:43 UTC. L5 complete: 64 hand cases, 97 solutions, all Q(i) (scripts/tv.py, out/verify.py c5_solve). 97 = 17+2*40, 57 = 17+40 Gram classes (to cross-check).
  LC sequences: BW3 chain graph: LC at 5. W7 chain graph: LC at 4,5,6. out/src/sanity_obstructions.py confirms W5/BW3 list for n<=7.
E
cat >> out/verify.py <<'E'

def farkas(rows):
    """lambda with sum lambda_k (linear part of row k) = 0 and sum lambda_k (constant of row k) = 1, checked explicitly"""
    tr = [{**{(1,) + c if c else (0,): v for c, v in r.items()}, (-1, k): ONE} for k, r in enumerate(rows)]
    for c, row in rref(tr).items():
        if c == (0,):
            lam = {k[1]: v for k, v in row.items()if k[0] == -1}
            tot = {}
            for k, v in lam.items(): tot = padd(tot, rows[k], v)
            if tot == {(): ONE}: return lam
    return None

# ---------------------------------------------------------------- graphs
def graph(steps):
    E = set(C5); n = 5
    for nb in steps: E |= {(i, n) for i in nb}; n += 1
    return n, E
def local_complement(E, v, n):
    N = [u for u in range(n) if (min(u, v), max(u, v)) in E]
    return E ^ {p for p in itertools.combinations(N, 2)}
def wheel(k): return {(i, i + 1) for i in range(k - 1)} | {(0, k - 1)} | {(i, k) for i in range(k)}
OBSTRUCTIONS = {
    'W5': ([(0, 1, 2, 3, 4)], (), (0, 1, 2, 3, 4, 5), wheel(5)),
    'BW3': ([(0, 1), (0, 1, 3)], (5,), (0, 4, 3, 2, 1, 5, 6), cyc(6) | {(0, 6), (2, 6), (4, 6)}),
    'W7': ([(0, 1), (0, 1, 2), (0, 1, 3, 4, 5)], (4, 5, 6), (1, 5, 7, 4, 3, 2, 6, 0), wheel(7))}

# ---------------------------------------------------------------- the dictionary, exactly in Fock space
def fock_check(n, rng):
    N = 2*n
    def cre(k, s): return {m | 1 << k: v*(-1)**bin(m & ((1 << k) - 1)).count('1') for m, v in s.items() if not m >> k & 1}
    def ann(k, s): return {m ^ 1 << k: v*(-1)**bin(m & ((1 << k) - 1)).count('1') for m, v in s.items() if m >> k & 1}
    I_ = G(0, 1)
    def c(j, a, s):                                     # a = 1..4, a-mode 2j, b-mode 2j+1
        k = 2*j + (a > 2); p, q = cre(k, s), ann(k, s)
        return padd(q, p) if a in (1, 3) else padd(scal(-I_, q), scal(I_, p))
    ok = True
    # Majorana relations on every basis state
    ops = [(j, a) for j in range(n) for a in (1, 2, 3, 4)]
    for m in range(1 << N):
        e = {m: ONE}
        for u, v in itertools.combinations_with_replacement(ops, 2):
            ok &= padd(c(*u, c(*v, e)), c(*v, c(*u, e))) == ({m: G(2)} if u == v else {})
    A = [[ZERO]*N for _ in range(N)]
    for i, j in itertools.combinations(range(N), 2):
        A[i][j] = G(rng.randint(-3, 3), rng.randint(-3, 3)); A[j][i] = -A[i][j]
    def B(s):
        r = {}
        for i, j in itertools.combinations(range(N), 2): r = padd(r, cre(i, cre(j, s)), A[i][j])
        return r
    psi = {0: ONE}; t = {0: ONE}
    for k in range(1, n + 1): t = scal(F(1, k), B(t)); psi = padd(psi, t)
    for j in range(n):                                  # project on D_j = -c1 c2 c3 c4 = +1
        D = scal(-1, c(j, 1, c(j, 2, c(j, 3, c(j, 4, psi))))); psi = scal(F(1, 2), padd(psi, D))
    pf = pf_num(A)
    def basis(S):
        s = {0: ONE}
        for j in reversed(S): s = cre(2*j, cre(2*j + 1, s))
        return s
    tot = {}
    for S in subsets(n, 0):
        s = basis(S); tot = padd(tot, s, pf(mask(S)))
        for j in range(n):
            T = tuple(sorted(set(S) ^ {j})); z = -1 if j in S else 1
            ok &= scal(-I_, c(j, 1, c(j, 4, s))) == basis(T)                       # X
            ok &= scal(-I_, c(j, 2, c(j, 4, s))) == scal(I_*z, basis(T))           # Y
            ok &= scal(-I_, c(j, 3, c(j, 4, s))) == scal(z, s)                     # Z
    return ok and tot == psi

# ---------------------------------------------------------------- one-qubit operators on a projected Gaussian state
def upper(A, v, beta):
    """matrix A' = (1 - A K)^(-1) A of (1 + beta |0><1|)_v applied to the state, and the scalar 1 + beta A_vv"""
    N = len(A); a, b = 2*v, 2*v + 1
    rows = [{**{(0, j): A[i][j] for j in range(N) if A[i][j]}} for i in range(N)]
    for i in range(N):
        left = {(1, i): ONE}
        left = padd(left, {(1, b): A[i][a]*beta} if A[i][a] else {}, -ONE)
        left = padd(left, {(1, a): -A[i][b]*beta} if A[i][b] else {}, -ONE)
        rows[i].update(left)
    piv = rref(rows)
    return [[piv[(1, i)].get((0, j), ZERO) for j in range(N)] for i in range(N)], 1 + beta*A[a][b]
def kraus_check(n, rng):
    N = 2*n; r = lambda: G(rng.randint(-3, 3), rng.randint(-3, 3))
    A = [[ZERO]*N for _ in range(N)]
    for i, j in itertools.combinations(range(N), 2): A[i][j] = r(); A[j][i] = -A[i][j]
    v = rng.randrange(n); beta = r()
    if not 1 + beta*A[2*v][2*v + 1]: return True
    A2, c = upper(A, v, beta); p, p2 = pf_num(A), pf_num(A2)
    return all(c*p2(mask(S)) == p(mask(S)) + (beta*p(mask(tuple(sorted(S + (v,))))) if v not in S else 0) for S in subsets(n, 0))

# ---------------------------------------------------------------- main
def dump(A): return [[str(x.r) + ',' + str(x.i) for x in r] for r in A]
def main():
    t0 = time.time(); ok = {}; notes = {}; rng = random.Random(20261225)
    save = sys.argv[sys.argv.index('--save') + 1] if '--save' in sys.argv else None
    # 1 dictionary, one-site operators, graph identifications
    a = all(fock_check(n, rng) for n in (1, 2, 3)); b = all(kraus_check(n, rng) for n in (2, 3, 4) for _ in range(5))
    c = True
    for name, (steps, lcs, iso, T) in OBSTRUCTIONS.items():
        n, E = graph(steps)
        for v in lcs: E = local_complement(E, v, n)
        c &= E == {tuple(sorted((iso[i], iso[j]))) for i, j in T} and sorted(iso) == list(range(n))
    ok[1] = a and b and c
    notes[1] = 'Fock space dictionary %s, one-qubit operators %s, local equivalence to W5, BW3, W7 %s' % (a, b, c)
    # 2 five-cycle
    cases = c5_cases(); L = []
    for k in cases:
        _, s = c5_solve(k); L += s                       # raises Unsolved if a case is not completely solved
    L = [list(map(list, A)) for A in {tuple(map(tuple, A)) for A in L}]; L.sort(key=repr)
    ok[2] = len(cases) == 64 and len(L) == 97 and all(is_solution(A, C5, 5) for A in L)
    notes[2] = '%d cases solved completely, %d solutions, all over Q(i), all verified' % (len(cases), len(L))
    # 3-5 obstructions
    cache = {(): L}; data = {'C5': [dump(A) for A in L]}
    for num, name in ((3, 'W5'), (4, 'BW3'), (5, 'W7')):
        steps = OBSTRUCTIONS[name][0]; good = True; msg = []
        for k in range(len(steps) - 1):
            key = tuple(steps[:k + 1])
            if key not in cache:
                n, E = graph(steps[:k]); n2, E2 = graph(key); out = []
                for A in cache[tuple(steps[:k])]:
                    st, B = extend((A, E, n, set(steps[k]))); out += B
                good &= all(is_solution(B, E2, n2) for B in out)
                cache[key] = out; data['C5+' + '+'.join(map(str, key))] = [dump(B) for B in out]
            msg.append('%d solutions on %d sites' % (len(cache[key]), 5 + k + 1))
        n, E = graph(steps[:-1]); cert = []
        for A in cache[tuple(steps[:-1])]:
            lam = farkas(linear_system(A, E, n, set(steps[-1]))); good &= lam is not None
            cert.append(None if lam is None else {str(k): str(v.r) + ',' + str(v.i) for k, v in lam.items()})
        good &= len(cert) > 0
        msg.append('last site: linear system inconsistent in %d of %d cases' % (sum(x is not None for x in cert), len(cert)))
        data['certificate ' + name] = cert; ok[num] = good; notes[num] = name + ' excluded. ' + ', '.join(msg)
    # controls
    A = [r[:] for r in L[0]]; A[0][3] = A[0][3] + 1; A[3][0] = A[3][0] - 1
    neg1 = not is_solution(A, C5, 5)
    neg2 = not is_solution(L[0], C5 ^ {(0, 2)}, 5)
    pos = all(farkas(linear_system(A, C5, 5, {0, 1, 2})) is None for A in L[:20])
    for k in sorted(ok): print('CLAIM %d: %s  %s' % (k, 'PASS' if ok[k] else 'FAIL', notes[k]))
    print('CONTROL negative (changed entry, changed edge must fail): %s' % ('PASS' if neg1 and neg2 else 'FAIL'))
    print('CONTROL positive (C5 plus a site joined to 0,1,2 is a circle graph, linear system must be consistent): %s' % ('PASS' if pos else 'FAIL'))
    if save:
        with open(os.path.join(save, 'certificates.json'), 'w') as f: json.dump(data, f, separators=(',', ':'))
    print('time %.0f s' % (time.time() - t0), file=sys.stderr)
    sys.exit(0 if all(ok.values()) and neg1 and neg2 and pos else 1)
if __name__ == '__main__': main()
E
sed -i '/^from multiprocessing import Pool$/d' out/verify.py
cd out; time timeout 300 python3 -I verify.py --save runs > check_output.txt; echo exit $?; cat check_output.txt; ls -la runs

description:
Finish the checker and run it

timeout:
320000
````

### TOOL RESULT  2026-12-25T02:45:41

````
time 90 s

real	1m30.122s
user	1m30.016s
sys	0m0.024s
exit 0
CLAIM 1: PASS  Fock space dictionary True, one-qubit operators True, local equivalence to W5, BW3, W7 True
CLAIM 2: PASS  64 cases solved completely, 97 solutions, all over Q(i), all verified
CLAIM 3: PASS  W5 excluded. last site: linear system inconsistent in 97 of 97 cases
CLAIM 4: PASS  BW3 excluded. 129 solutions on 6 sites, last site: linear system inconsistent in 129 of 129 cases
CLAIM 5: PASS  W7 excluded. 129 solutions on 6 sites, 65 solutions on 7 sites, last site: linear system inconsistent in 65 of 65 cases
CONTROL negative (changed entry, changed edge must fail): PASS
CONTROL positive (C5 plus a site joined to 0,1,2 is a circle graph, linear system must be consistent): PASS
total 340
drwxrwxr-x 2 user user   4096 Dec 25 02:45 .
drwxrwxr-x 4 user user   4096 Dec 25 02:44 ..
-rw-rw-r-- 1 user user 337580 Dec 25 02:45 certificates.json
````

### TOOL CALL Bash  2026-12-25T02:46:24

````
command:
cd /WORK; cat >> notes.md <<'E'
- 02:47 UTC. out/verify.py complete, 90 s one core, all 5 claims PASS. Certificates in out/runs/certificates.json. Next: out/src/cross_check.py, proof.md, README, summary.json.
E
python3 -I - <<'E'
import pickle
d=pickle.load(open('/WORK/runs/fan.pkl','rb')); print(type(d),len(d)); k=list(d)[0]; print(k, d[k] if isinstance(d,dict) else '')
E
cat > out/src/cross_check.py <<'E'
"""Cross-check of runs/certificates.json with code that shares nothing with verify.py (numpy, arithmetic modulo a 61-bit prime).
Usage: python3 -I cross_check.py ../runs/certificates.json [fan_gram.json]
1. Every listed matrix satisfies all amplitude conditions (Pfaffians by skew elimination modulo p).
2. Every certificate lambda: sum over nonempty S of lambda_S ((-1)^e(S+v) - Pf(B[S+v])) = 1 for random last rows x, y.
3. The 97 five-cycle solutions, moved to the fan K1+P4 by two local complementations (floating point), give the same set of Gram matrices
   as a separate numerical enumeration (random starts, least squares)."""
import sys, json, itertools, random, collections
import numpy as np
p = 2305843009213693921                                   # prime, 1 mod 4 (checked below)
def is_prime(n):
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x*x % n
            if x == n - 1: break
        else: return False
    return True
assert is_prime(p) and p % 4 == 1
im = next(pow(a, (p - 1)//4, p) for a in range(2, 100) if pow(a, (p - 1)//2, p) == p - 1); assert im*im % p == p - 1
def frac(s):
    a, _, b = s.partition('/'); return int(a)*pow(int(b or 1), -1, p) % p
def md(s): r, i = s.split(','); return (frac(r) + im*frac(i)) % p
def fl(s):
    r, i = s.split(','); f = lambda t: int(t.split('/')[0])/int((t + '/1').split('/')[1]); return complex(f(r), f(i))
def pf(M):
    M = [r[:] for r in M]; n = len(M); res = 1
    for k in range(0, n, 2):
        j = next((j for j in range(k + 1, n) if M[k][j]), None)
        if j is None: return 0
        if j != k + 1:
            M[j], M[k + 1] = M[k + 1], M[j]
            for r in M: r[j], r[k + 1] = r[k + 1], r[j]
            res = -res
        a = M[k][k + 1]; res = res*a % p; ia = pow(a, -1, p)
        for i in range(k + 2, n):
            for l in range(k + 2, n):
                M[i][l] = (M[i][l] + (M[i][k]*M[k + 1][l] - M[i][k + 1]*M[k][l])*ia) % p
    return res % p
def sub(M, S): ix = [m for s in S for m in (2*s, 2*s + 1)]; return [[M[a][b] for b in ix] for a in ix]
C5 = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
def graph(steps):
    E = set(C5); n = 5
    for nb in steps: E |= {(i, n) for i in nb}; n += 1
    return n, E
sgn = lambda S, E: (-1)**sum(q in E for q in itertools.combinations(S, 2))
def subs(n): return [S for k in range(1, n + 1) for S in itertools.combinations(range(n), k)]
data = json.load(open(sys.argv[1])); rng = random.Random(7)
sols = {'C5': []}; ok = True
steps_of = {'C5': [], 'C5+(0, 1)': [(0, 1)], 'C5+(0, 1)+(0, 1, 2)': [(0, 1), (0, 1, 2)]}
for name, st in steps_of.items():
    n, E = graph(st); Ms = [[[md(x) for x in r] for r in A] for A in data[name]]; sols[name] = Ms
    good = all((pf(sub(A, S)) - sgn(S, E)) % p == 0 for A in Ms for S in subs(n)); ok &= good
    print('solutions', name, len(Ms), 'all conditions hold:', good)
for name, base, last in (('W5', 'C5', (0, 1, 2, 3, 4)), ('BW3', 'C5+(0, 1)', (0, 1, 3)), ('W7', 'C5+(0, 1)+(0, 1, 2)', (0, 1, 3, 4, 5))):
    n, E = graph(steps_of[base] + [last]); SS = subs(n - 1); good = len(data['certificate ' + name]) == len(sols[base]) > 0
    for A, lam in zip(sols[base], data['certificate ' + name]):
        N = 2*n - 2; x = [rng.randrange(p) for _ in range(N)]; y = [rng.randrange(p) for _ in range(N)]
        B = [r + [-x[i] % p, -y[i] % p] for i, r in enumerate(A)] + [x + [0, 1], y + [p - 1, 0]]
        t = sum(md(v)*(sgn(SS[int(k)] + (n - 1,), E) - pf(sub(B, SS[int(k)] + (n - 1,)))) for k, v in lam.items()) % p
        good &= t == 1
    ok &= good; print('certificate', name, len(sols[base]), 'cases, sum identity equals 1:', good,
                      ' support sizes', dict(collections.Counter(len(l) for l in data['certificate ' + name])))
if len(sys.argv) > 2:
    J = np.array([[0, 1], [-1, 0]], complex)
    def lc(A, v, nb):
        n = len(A)//2; A = A.copy(); s = np.ones(2*n, complex)
        for w in nb: s[2*w:2*w + 2] = np.exp(-1j*np.pi/4)
        A = s[:, None]*A*s[None, :]
        K = np.zeros_like(A); K[2*v:2*v + 2, 2*v:2*v + 2] = -1j*J
        A = np.linalg.solve(np.eye(2*n) - A@K, A)
        s = np.ones(2*n); s[2*v:2*v + 2] = 2**.5; A = s[:, None]*A*s[None, :]
        A[2*v:2*v + 2, 2*v:2*v + 2] += -1j*J
        return A
    grams = set(); err = 0
    for D in data['C5']:
        A = np.array([[fl(x) for x in r] for r in D]); A = lc(A, 0, (1, 4)); A = lc(A, 1, (0, 2, 4))
        q = lambda i, j: -A[2*i:2*i + 2, 2*j:2*j + 2]@J
        hub, rim = 2, (0, 1, 4, 3); a = {}
        gg = {j: q(hub, j)/2**.5 for j in rim}
        for s, t in itertools.combinations(range(4), 2):
            i, j = rim[s], rim[t]; a[s, t] = gg[i]@q(i, j)@np.linalg.inv(gg[j]) - np.eye(2); err = max(err, abs(np.trace(a[s, t])))
        ks = list(itertools.combinations(range(4), 2)); gr = [np.trace(a[k]@a[l])/2 for k in ks for l in ks]
        err = max(err, max(abs(z - complex(round(z.real), round(z.imag))) for z in gr))
        grams.add(tuple((round(z.real), round(z.imag)) for z in gr))
    ref = {tuple(tuple(z) for z in m) for m in json.load(open(sys.argv[2]))}
    good = grams == ref; ok &= good
    print('fan Gram matrices from the 97 solutions:', len(grams), ' numerical enumeration:', len(ref), ' equal sets:', good, ' rounding error %.1e' % err)
print('ALL', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
E
python3 -I -c "
from sympy import prevprime
p=2**61
while True:
    p=prevprime(p)
    if p%4==1: print(p);break"

description:
Write independent cross-check and inspect earlier fan data
````

### TOOL RESULT  2026-12-25T02:46:24

````
<class 'list'> 57
((-1, 0), (-1, 0), (0, -1), (1, 0), (0, -1), (-1, 0), (-1, 0), (1, 0), (1, 0), (1, 0), (2, -1), (0, -1), (0, -1), (1, 0), (1, 0), (0, 1), (1, 0), (0, -1), (1, 0), (1, 0), (0, 1), (-1, 0), (0, 1), (1, 0), (0, -1), (2, -1), (1, 0), (0, 1), (1, 0), (0, -1), (-1, 0), (0, -1), (0, -1), (1, 0), (0, -1), (-1, 0)) 
2305843009213693921
````

### TOOL CALL Bash  2026-12-25T02:46:29

````
command:
cd /WORK; python3 -I -c "
import pickle,json
d=pickle.load(open('runs/fan.pkl','rb')); json.dump([[list(map(int,z)) for z in m] for m in d],open('out/runs/fan_gram_numerical.json','w'),separators=(',',':'))"
cp scripts/enum_fan.py out/src/enumerate_fan_numerical.py; head -20 scripts/enum_fan.py; grep -n "import\|plan\|brief\|/lvm" scripts/enum_fan.py | head
time timeout 170 python3 -I out/src/cross_check.py out/runs/certificates.json out/runs/fan_gram_numerical.json

description:
Run the independent cross-check

timeout:
175000
````

### TOOL RESULT  2026-12-25T02:46:30

````
# enumerate isolated hub-gauge solutions for K1+P4 (many starts), snap to Gaussian integers, glue 5 rotations into W5
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, itertools, lm, multiprocessing as mp
from collections import Counter
n=5; E=[(1,2),(2,3),(3,4)]+[(0,j) for j in range(1,5)]; subs,var=lm.setup(n,E); Ji=np.linalg.inv(np.array([[0,1],[-1,0.]]))
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]; P=list(itertools.combinations(range(4),2))
def run(seed):
    rng=np.random.default_rng(seed); out=[]; t0=time.time()
    while time.time()-t0<25:
        x=(rng.normal(size=len(var))+1j*rng.normal(size=len(var)))*rng.choice([.4,.7,1.2]); mu=1.; F,Jm=lm.fj(x,n,subs,var); c=np.vdot(F,F).real
        for i in range(300):
            H=Jm.conj().T@Jm; y=x-np.linalg.solve(H+mu*np.eye(len(x)),Jm.conj().T@F); F2,J2=lm.fj(y,n,subs,var); c2=np.vdot(F2,F2).real
            if c2<c: x,F,Jm,c=y,F2,J2,c2; mu=max(mu/3,1e-13)
            else: mu*=4
            if c<1e-25 or mu>1e12: break
        if c>1e-20: out.append(None); continue
        sv=np.linalg.svd(Jm,compute_uv=0); dim=len(var)-(sv>1e-6*sv[0]).sum()-3*n
        A=np.zeros((10,10),complex)
        for (a,b),v in zip(var,x): A[a,b]=v;A[b,a]=-v
        q=lambda i,j:A[2*i:2*i+2,2*j:2*j+2]@Ji
2:import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
3:import numpy as np, itertools, lm, multiprocessing as mp
4:from collections import Counter
30:    import pickle; pickle.dump(list(C),open('runs/fan.pkl','wb'))
solutions C5 97 all conditions hold: True
solutions C5+(0, 1) 129 all conditions hold: True
solutions C5+(0, 1)+(0, 1, 2) 65 all conditions hold: True
certificate W5 97 cases, sum identity equals 1: True  support sizes {19: 50, 20: 30, 12: 10, 11: 6, 31: 1}
certificate BW3 129 cases, sum identity equals 1: True  support sizes {18: 12, 15: 10, 41: 2, 17: 4, 40: 2, 14: 4, 19: 6, 13: 48, 29: 2, 7: 9, 33: 2, 39: 2, 43: 2, 12: 12, 16: 4, 11: 4, 22: 2, 20: 2}
certificate W7 65 cases, sum identity equals 1: True  support sizes {7: 7, 4: 32, 36: 2, 3: 16, 13: 8}
fan Gram matrices from the 97 solutions: 57  numerical enumeration: 57  equal sets: True  rounding error 6.9e-15
ALL PASS

real	0m0.587s
user	0m0.558s
sys	0m0.028s
````

### TOOL CALL Bash  2026-12-25T02:46:32

````
command:
cd /WORK; cat > scripts/cmp84.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import pickle,json
d=pickle.load(open(sys.argv[2],'rb')); D=json.load(open(sys.argv[3]))['C5']
from fractions import Fraction as F
a={tuple((F(x[0]),F(x[1])) for r in A for x in r) for A in d}
b={tuple(tuple(F(t) for t in x.split(',')) for r in A for x in r) for A in D}
print(len(d),len(a),len(b),a<=b,len(b-a))
E
python3 -I scripts/cmp84.py scripts runs/L5a.pkl out/runs/certificates.json; sed -n 1,30p input/problem.json | cut -c1-1500
P="python3 -I /TOOLS/read_paper.py"; $P 2510.05557 --grep "circle graph state" | cut -c1-420 | head -30; $P 2510.05557 --lines 180-182 | cut -c1-1600

description:
Compare with Groebner branches and reread problem and source
````

### TOOL RESULT  2026-12-25T02:46:32

````
84 84 97 True 13
{
 "id": "PC-014151",
 "no": 14151,
 "title": "Can local parity projections of free fermions give a non-circle graph state?",
 "summary": "Can noninteracting fermions, after a parity check at each site, produce entangled qubit states outside a family described by circle chords?",
 "statement": "Group 4n Majorana operators, which are Hermitian and obey {c_a,c_b} = 2δ_{ab}, into n sites of four operators. At site j, let D_j = −c_{j,1}c_{j,2}c_{j,3}c_{j,4}. Its +1 sector encodes one qubit, with Pauli operators X, Y and Z represented by −ic_{j,1}c_{j,4}, −ic_{j,2}c_{j,4} and −ic_{j,3}c_{j,4}, respectively. Start with a pure fermionic Gaussian state on these 2n fermion modes, such as the unique ground state of a quadratic Hamiltonian with hopping and pairing. Project onto D_j = +1 at every site and normalize if the projection is nonzero. Can the resulting n-qubit state be a graph state whose graph is outside the circle class? The graph state is obtained by applying controlled-Z gates along the edges of a graph G to |+⟩ on every vertex. A circle graph is an intersection graph of chords of a circle.",
 "field": "quantum_information",
 "sub": "entanglement-theory",
 "also": [
  "mathematical_physics",
  "condensed_matter"
 ],
 "tags": [
  "fermionic Gaussian states",
  "Kitaev mapping",
  "graph states",
  "vertex-minors",
  "stabilizer states"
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
   "title": "Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources",
   "year": 2026,
    1: # Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources
    7: Measurement-based quantum computation (MBQC) is a strong contender for realizing quantum computers. A critical question for MBQC is the identification of resource graph states that can enable universal quantum computation. Any such universal family must have unbounded entanglement width, which is eq
   11: # Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources
   32: Measurement-based quantum computation (MBQC) is a strong contender for realizing quantum computers. A critical question for MBQC is the identification of resource graph states that can enable universal quantum computation. Any such universal family must have unbounded entanglement width, which is eq
   40: Circle graphs constitute a family of graphs that is particularly relevant to this topic. A circle graph is defined by a chord diagram on a circle: each chord represents a vertex, and two vertices are adjacent if and only if their corresponding chords intersect. Circle graph states (CGSs) appear natu
   42: Circle graphs are also interesting because they are a simple class of vertex-minor-closed graphs with unbounded rank width [ 50 ] . This in turn implies that circle graph states have unbounded entanglement width [ 77 ] . Unbounded entanglement width is known to be a necessary condition for MBQC univ
   52: Circle graph states are not universal for MBQC, unless $\mathsf{BQP}=\mathsf{BPP}$.
   56: ### 1.1 Importance of circle graph states
   64: Our work settles a natural question: is the family of circle graph states itself a universal resource?
  150: ### 2.3 Extracting circle graph states from the fermion space
  163: Having established this fermionic structure, we can prove our main result in Section 7 : Arbitrary single-qubit measurements on a circle graph state $|G\rangle$ can be efficiently simulated. We accomplish this using the algorithm of [ 12 ] which only relies on two assumptions: (1) that we can sample
  177: Through our connection between circle graph states and fermionic Gaussian states, we have shown that MBQC with circle graph resource states can be efficiently simulated on classical computers. Beyond
[... 2068 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T02:46:33

````
query:
projected fermionic Gaussian states graph states only circle graphs converse proof Majorana parton projection circle graph states SLOCC closed

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T02:46:34

````
query:
circle graph states closed under SLOCC non-Gaussianity vertex-minor obstruction W5 BW3 W7 fermionic Gaussian Pfaffian 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T02:46:34

````
query:
github.io OR zenodo note "circle graph states" SLOCC closure free fermion Gutzwiller projection graph states characterization

mode:
standard
````

### TOOL RESULT  2026-12-25T02:46:38

````
Web search results for query: "projected fermionic Gaussian states graph states only circle graphs converse proof Majorana parton projection circle graph states SLOCC closed"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2510.05557"},{"title":"Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources","url":"https://arxiv.org/pdf/2510.05557"},{"title":"Gauging a superposition of fermionic Gaussian projected entangled pair states to get lattice gauge theory eigenstates","url":"https://arxiv.org/pdf/2412.01737"},{"title":"Projected entangled-pair states can describe chiral topological states","url":"https://arxiv.org/pdf/1308.0316"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.08847"},{"title":"Low-weight fermion-to-qubit encoding","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12020119"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.08847v2"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.08847v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2411.18517"},{"title":"Compatibility of Pauli Observables","url":"https://arxiv.org/pdf/2611.06592"}]

The search turned up two relevant papers, but neither directly confirms the specific converse you asked about: that projected fermionic Gaussian states yield only circle graph states via a Majorana parton projection.

- **Circle graph states and fermionic Gaussian states:** A 2025 paper (arXiv 2510.05557) establishes a graph-theoretic correspondence between circle graph states and a subset of fermionic Gaussian states, and uses it to show circle graph states are not efficiently universal for MBQC. It shows circle graph states are not efficiently universal for MBQC, assuming BQP ≠ BPP. The proof rests on the correspondence between circle graph states and a certain subset of fermionic Gaussian states.

- **Closure under local operations:** A 2026 paper (arXiv 2603.08847) addresses the closure property. It states that the only graph states that are LU-equivalent to circle graph states are circle graph states themselves, because circle graphs are closed under r-local complementation. It also notes that the above result on MBQC simulability was already known through a connection with fermionic Gaussian states.

- **Gap:** I did not find a source giving the projected-Gaussian or Majorana parton projection argument, nor an explicit SLOCC-closure statement. The 2026 paper's closure result is stated for LU-equivalence, which is related to but not identical to SLOCC closure. A follow-up search on the 2025 paper's full text (its proof section) would be the most direct way to check the converse.


````

### TOOL RESULT  2026-12-25T02:46:39

````
Web search results for query: "circle graph states closed under SLOCC non-Gaussianity vertex-minor obstruction W5 BW3 W7 fermionic Gaussian Pfaffian 2026"

Links: [{"title":"The Structure of Circle Graph States","url":"https://arxiv.org/html/2603.08847"},{"title":"Fermionic Insights into Measurement-Based Quantum","url":"https://arxiv.org/pdf/2510.05557"},{"title":"Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources","url":"https://arxiv.org/html/2510.05557"},{"title":"Preparing graph states forbidding a vertex-minor","url":"https://arxiv.org/html/2504.00291v1"},{"title":"Asymptotic entanglement in circle stabilizer states and states forbidding arbitrary vertex-minors","url":"https://arxiv.org/pdf/2608.21526"},{"title":"The Structure of Circle Graph States","url":"https://www.alphaxiv.org/abs/2603.08847"},{"title":"Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources","url":"https://arxiv.org/html/2510.05557v1"},{"title":"How to transform graph states using single-qubit operations: computational complexity and algorithms - IOPscience","url":"https://iopscience.iop.org/article/10.1088/2058-9565/aba763"},{"title":"Preparing graph states forbidding a vertex-minor","url":"https://arxiv.org/pdf/2504.00291"}]

The search turned up the core background, but nothing on the specific W5, BW3, or W7 examples or the Pfaffian computation in your query.

- **SLOCC closure:** Two graph states are interconvertible by local Clifford operations, single-qubit Pauli measurements, and classical communication exactly when one is a vertex-minor of the other. Circle graphs are a canonical example of a graph family closed under vertex minors, so circle graph states stay circle graph states under these operations. This is the "closed under SLOCC" part of your query, as the [2603.08847 paper](https://arxiv.org/html/2603.08847) states it.
- **Obstruction:** A graph is a circle graph if and only if none of its vertex-minors is isomorphic to a graph in Figure 2, left. That forbidden-vertex-minor list is the obstruction set you asked about.
- **Non-Gaussianity:** The [2510.05557 paper, "Circle Graph States Are Not Universal Resources"](https://arxiv.org/html/2510.05557) argues that such graph states might necessarily contain non-Gaussianity in the fermionic representation, which may be quantified by Gaussian rank or extent. This is the direct link between circle graph states and your non-Gaussianity framing.
- **Complexity:** A separate paper on the [star vertex-minor problem](https://iopscience.iop.org/article/10.1088/2058-9565/aba763) shows the problem is FPT for circle graphs, in terms of the size of the considered star graph.

I did not find sources on the W5, BW3, or W7 states, their relation to the forbidden graphs, or a Pfaffian-based Gaussianity test. A follow-up search on those specific terms, or on the 2510.05557 paper's appendix, would be the next step.


````

### TOOL RESULT  2026-12-25T02:46:40

````
Web search results for query: "github.io OR zenodo note "circle graph states" SLOCC closure free fermion Gutzwiller projection graph states characterization"

Links: [{"title":"Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources","url":"https://arxiv.org/pdf/2510.05557"},{"title":"A very brief introduction to quantum computing and quantum information theory for mathematicians","url":"https://arxiv.org/pdf/1801.05893"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.08847"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.08847"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2308.09377"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.08847v1"},{"title":"License: CC BY 4.0","url":"https://arxiv.org/html/2603.08847v2"},{"title":"Graph states as ground states of two-body frustration-free Hamiltonians","url":"https://arxiv.org/pdf/1403.2402"},{"title":"Testing equivalence of pure quantum states and graph states under SLOCC","url":"https://arxiv.org/pdf/0911.4517"},{"title":"close this message","url":"https://arxiv.org/abs/2603.08847v1"}]

I ran one search, slightly reworded to drop the "github.io OR zenodo" operators, so no GitHub Pages or Zenodo pages came up. The results are mostly arXiv papers.

- **Circle graph states are LU-equivalent only to themselves.** A 2026 paper by Hahn, McCarty, Poulsen Nautrup and Claudet shows that LU-equivalence and LC-equivalence coincide for circle graph states, so the family is closed under r-local complementation. The paper is arXiv:2603.08847, submitted 9 Mar 2026.
- **Link to planar code states.** The same paper reports that every planar code state is LC-equivalent to a bipartite circle graph state, and conversely.
- **Free-fermion route to MBQC simulability.** A separate 2025 paper (arXiv:2510.05557) connects circle graph states to fermionic Gaussian states and uses this to argue that MBQC with circle graph resource states can be efficiently simulated classically. The 2026 paper notes that this result was already known through that fermionic connection.
- **SLOCC.** Standard SLOCC is defined via invertible local operators, so it is a weaker equivalence than LU. A 2014 paper on frustration-free Hamiltonians notes that two N-particle states are SLOCC equivalent if there exists a collection of N invertible local operators mapping one to the other. I did not find a result that characterizes circle graph states under SLOCC closure specifically.
- **Gutzwiller projection.** The only hit was a 2023 PEPS paper that mentions the Gutzwiller projection as a possible route from free-fermion tensor networks to interacting states. I found nothing linking it to circle graph states.

Not covered: the search did not return any github.io or Zenodo material, and I found no source on a free-fermion or Gutzwiller characterization of SLOCC-closed graph-state classes. A follow-up search on the Zenodo or GitHub Pages side, or on the 2510.05557 paper's free-fermion construction, would be the next step.


````

### TOOL CALL Bash  2026-12-25T02:47:47

````
command:
cd /WORK; date -u
python3 -I - <<'E'
p='/WORK/out/verify.py'
s=open(p).read()
s=s.replace('''def farkas(rows):''','''def trace_identities():
    """Pf of 2, 3 and 4 generic sites as polynomials in the entries of q_ij (formulas (T2), (T3), (T4) of the proof)"""
    n = 4; q = {}
    for i, j in itertools.combinations(range(n), 2):
        q[i, j] = [[var((i, j, r, c)) for c in (0, 1)] for r in (0, 1)]; a = q[i, j]
        q[j, i] = [[a[1][1], scal(-1, a[0][1])], [scal(-1, a[1][0]), a[0][0]]]
    A = [[{} for _ in range(2*n)] for _ in range(2*n)]
    for i in range(n):
        A[2*i][2*i + 1] = con(1); A[2*i + 1][2*i] = con(-1)
        for j in range(n):
            if i != j:
                for r in (0, 1): A[2*i + r][2*j] = scal(-1, q[i, j][r][1]); A[2*i + r][2*j + 1] = q[i, j][r][0]
    def tr(*c):
        M = None
        for i, j in zip(c, c[1:] + c[:1]):
            M = q[i, j] if M is None else [[padd(pmul(M[r][0], q[i, j][0][k]), pmul(M[r][1], q[i, j][1][k])) for k in (0, 1)] for r in (0, 1)]
        return padd(M[0][0], M[1][1])
    det = lambda i, j: padd(pmul(q[i, j][0][0], q[i, j][1][1]), pmul(q[i, j][0][1], q[i, j][1][0]), -ONE)
    pf = pf_pol(A); ok = all(A[i][j] == scal(-1, A[j][i]) for i in range(2*n) for j in range(2*n))
    for S in subsets(n, 2):
        t = con(1)
        for i, j in itertools.combinations(S, 2): t = padd(t, det(i, j), -ONE)
        for T in itertools.combinations(S, 3): t = padd(t, tr(*T))
        if len(S) == 4:
            for (a, b), (c, d) in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))): t = padd(t, pmul(det(a, b), det(c, d)))
            for c in ((0, 1, 2, 3), (0, 1, 3, 2), (0, 2, 1, 3)): t = padd(t, tr(*c), -ONE)
        ok &= t == pf(mask(S))
    return ok

def farkas(rows):''')
s=s.replace("ok[2] = len(cases) == 64","tid = trace_identities()\n    ok[2] = tid and len(cases) == 64")
s=s.replace("notes[2] = '%d cases solved completely, %d solutions, all over Q(i), all verified' % (len(cases), len(L))","notes[2] = 'C5: trace identities %s, %d cases solved completely, %d solutions, all over Q(i), all verified' % (tid, len(cases), len(L))")
s=s.replace("row.items()if k","row.items() if k")
open(p,'w').write(s)
p='/WORK/out/src/sanity_obstructions.py'
s=open(p).read()
s=s.replace("graph exactly when some vertex-minor on 6 or 7 vertices is W5 or BW3. Also checks that BW3 and W7 are not circle graphs and that\nall their vertex-deleted local equivalents are circle graphs.","graph exactly when some vertex-minor on 6 or 7 vertices is W5 or BW3. For W7 only minimality is checked here: every one-vertex\ndeletion of every local equivalent of W7 is a circle graph.")
s+='''P8 = pairs(8); i8 = {q: i for i, q in enumerate(P8)}
seen = {sum(1 << i8[tuple(sorted(e))] for e in W(7))}; front = np.array(sorted(seen), dtype=np.int64)
while len(front):
    new = {int(x) for y in lc_all(8, P8, i8, front) for x in y} - seen
    seen |= new; front = np.array(sorted(new), dtype=np.int64)
m = np.array(sorted(seen), dtype=np.int64)
print('n=8: labelled local class of W7 has', len(seen), 'graphs, all one-vertex deletions are circle graphs:',
      all(bool(C7[delete(8, P8, i8, i7, m, v)].all()) for v in range(8)))
'''
open(p,'w').write(s)
E
python3 -I out/src/sanity_obstructions.py | tee out/runs/sanity_obstructions.txt
python3 -I out/src/cross_check.py out/runs/certificates.json out/runs/fan_gram_numerical.json > out/runs/cross_check.txt; tail -2 out/runs/cross_check.txt
head -30 scripts/lm.py | cut -c1-160; tail -2 runs/lm_W5_1.log runs/lm_BW3_1.log runs/lm_W7_1.log | cut -c1-200
(cd out && timeout 400 python3 -I verify.py --save runs > check_output.txt; echo exit $?; cat check_output.txt; grep -c ';' check_output.txt)

description:
Add trace identities, rerun checker and sanity checks

timeout:
420000
````

### TOOL RESULT  2026-12-25T02:49:21

````
Exit code 1
Fri Dec 25 02:47:47 UTC 2026
n=5 all circle: True
circle graphs closed under local complementation: True
n=6: non-circle graphs are the class of W5: True 132
n=7: BW3 class minimal (no W5 minor): True  non-circle = W5-minor or BW3: True 15960 143052
n=8: labelled local class of W7 has 3156 graphs, all one-vertex deletions are circle graphs: True
fan Gram matrices from the 97 solutions: 57  numerical enumeration: 57  equal sets: True  rounding error 6.9e-15
ALL PASS
# Fit principal Pfaffians Pf(A[S]) = (-1)^{e(G[S])}, A antisymmetric complex 2n x 2n, A_{j,j'}=1.
import numpy as np, sys, itertools
def pf(M):  # batched Pfaffian with pivoting
    M=M.copy(); b,m,_=M.shape; r=np.ones(b,complex); I=np.arange(b)
    for k in range(0,m,2):
        p=k+1+np.argmax(abs(M[:,k,k+1:]),axis=1)
        sw=p!=k+1
        t=M[I,p].copy(); M[I,p]=M[I,k+1]; M[I,k+1]=t
        t=M[I,:,p].copy(); M[I,:,p]=M[I,:,k+1]; M[I,:,k+1]=t
        r*=np.where(sw,-1,1); d=M[:,k,k+1]; r=r*d
        d=np.where(d==0,1e-300,d)
        if k+2<m:
            u=M[:,k,k+2:]/d[:,None]; v=M[:,k+1,k+2:]
            M[:,k+2:,k+2:]-=np.einsum('bi,bj->bij',u,v)-np.einsum('bi,bj->bij',v,u)
    return r
def setup(n,E):
    E={frozenset(e) for e in E}; subs=[]
    for k in range(2,n+1):
        S=list(itertools.combinations(range(n),k))
        t=np.array([(-1.0)**sum(frozenset(p) in E for p in itertools.combinations(s,2)) for s in S])
        subs.append((np.array([[2*j+e for j in s for e in(0,1)] for s in S]),t))
    var=[(a,b) for a in range(2*n) for b in range(a+1,2*n) if a//2!=b//2]
    return subs,var
def fj(x,n,subs,var):
    A=np.zeros((2*n,2*n),complex); va=np.array(var)
    A[va[:,0],va[:,1]]=x; A[va[:,1],va[:,0]]=-x
    for j in range(n): A[2*j,2*j+1]=1; A[2*j+1,2*j]=-1
    F=[];J=[]
    for ix,t in subs:
        M=A[ix[:,:,None],ix[:,None,:]]; p=pf(M); 
tail: option used in invalid context -- 2
time 90 s
exit 0
CLAIM 1: PASS  Fock space dictionary True, one-qubit operators True, local equivalence to W5, BW3, W7 True
CLAIM 2: PASS  C5: trace identities True, 64 cases solved completely, 97 solutions, all over Q(i), all verified
CLAIM 3: PASS  W5 excluded. last site: linear system inconsistent in 97 of 97 cases
CLAIM 4: PASS  BW3 excluded. 129 solutions on 6 sites, last site: linear system inconsistent in 129 of 129 cases
CLAIM 5: PASS  W7 excluded. 129 solutions on 6 sites, 65 solutions on 7 sites, last site: linear system inconsistent in 65 of 65 cases
CONTROL negative (changed entry, changed edge must fail): PASS
CONTROL positive (C5 plus a site joined to 0,1,2 is a circle graph, linear system must be consistent): PASS
0
````

## ASSISTANT  2026-12-25T02:49:28

Checker and sanity runs all pass. Now I'm writing the deliverables.

### TOOL CALL Bash  2026-12-25T02:50:34

````
command:
cd /WORK; cat > out/proof.md <<'E'
# Projected fermionic Gaussian graph states are exactly the circle graph states

## 0. Setting and result

There are n sites with four Majorana operators each, {c_a, c_b} = 2 delta_ab. At site j, D_j = -c_{j,1}c_{j,2}c_{j,3}c_{j,4}. On D_j = +1 the qubit
operators are X = -i c_{j,1}c_{j,4}, Y = -i c_{j,2}c_{j,4}, Z = -i c_{j,3}c_{j,4}. P denotes the projector on D_j = +1 for all j. For a simple graph G on the
sites, |G> is the graph state, whose amplitude on the basis string with ones exactly on S is 2^{-n/2} (-1)^{e(S)}, where e(S) = e(G[S]) is the number of edges inside S.

**Main theorem.** Let psi be a pure fermionic Gaussian state on the 2n modes with P psi nonzero. If P psi is proportional to a graph state |G>, then G is a circle graph.

With the known converse (arXiv:2510.05557, Theorems 5.12 and 5.13: every circle graph state arises in this way, even from a matching state), a graph state is a projected
Gaussian state if and only if its graph is a circle graph. The answer to the question is NO.

**Corollary (SLOCC closure).** Let G be a circle graph and let M_v be a complex 2 x 2 matrix for each vertex v. If the product of all M_v applied to |G> is c|G'> with c nonzero
and G' a graph, then G' is a circle graph. This settles the question left open in arXiv:2603.08847, Section 1.2.2.

The proof uses one deep known theorem, Bouchet's obstruction theorem (quoted as Theorem 15 in arXiv:1703.05960): a graph is not a circle graph if and only if it has W5, BW3
or W7 as a vertex-minor. Here Wk is the cycle 0..k-1 with a hub k joined to all of it, and BW3 is the 6-cycle 0..5 with a vertex 6 joined to 0, 2, 4.
A vertex-minor is obtained by local complementations and vertex deletions. The proof is computer-assisted. The computer part is exact linear algebra and exact root finding
over Q(i), done by `verify.py`. Sections 1 to 5 say exactly what is computed and why it is enough.

## 1. The dictionary

**Modes.** At each site a = (c_1 + i c_2)/2 and b = (c_3 + i c_4)/2. Then 1 - 2a^dag a = -i c_1c_2 and 1 - 2b^dag b = -i c_3c_4, so
D = (1 - 2a^dag a)(1 - 2b^dag b). So D = +1 is spanned by the empty state |0> and by |1> = a^dag b^dag |0>. On these two vectors
Z = 1 - 2b^dag b has values +1 and -1. From c_4 = -i(b - b^dag) one gets X|0> = -i c_1 c_4|0> = a^dag b^dag|0> = |1>, and X^2 = 1.
Also XY = -c_1c_4c_2c_4 = c_1c_2, and c_1c_2 = c_3c_4 on D = +1, so XY = iZ. Products over sites are unambiguous because a^dag b^dag is even.

**Gaussian vectors.** Call a nonzero vector psi of the Fock space Gaussian if the space L(psi) of all linear combinations u of the c_a with u psi = 0 has dimension 2n (the maximum,
since u^2 = 0 and anticommutators vanish on L). Every pure fermionic Gaussian state is Gaussian in this sense, because it is annihilated by its 2n quasi-particle annihilators.

**Lemma 1.** (a) If psi is Gaussian and <vac|psi> is nonzero, then psi = c exp((1/2) sum A_kl a_k^dag a_l^dag)|vac> for a complex antisymmetric 2n x 2n matrix A and c nonzero, where a_k runs over all 2n modes.
(b) If Q is a complex quadratic form in the Majorana operators, then exp(Q) maps Gaussian vectors to Gaussian vectors.

*Proof.* (b) exp(Q) c_a exp(-Q) is a linear combination of the c_b, and this linear map is invertible. So L(exp(Q)psi) is the image of L(psi).
(a) Suppose L(psi) contains a nonzero u = sum u_k a_k^dag. Choose w = sum w_k a_k with {w, u} = 1. Then psi = (uw + wu)psi = u w psi, and <vac|u = 0, so <vac|psi> = 0, a contradiction.
So the projection of L(psi) to the span of the a_k is injective, hence bijective, and L(psi) has a basis d_k = a_k - sum_l A_kl a_l^dag. From {d_k, d_l} = 0 follows A_lk = -A_kl.
Put T = exp((1/2) sum A_kl a_k^dag a_l^dag). Since T a_k T^{-1} = d_k, the vector T^{-1}psi is annihilated by all a_k, so it is a multiple of |vac>. QED

Order the modes a_1, b_1, a_2, b_2, and so on. For a set S of sites, A[S] is the principal submatrix on both modes of every site of S, and Pf is the Pfaffian with Pf(empty) = 1.
Expanding the exponential, the amplitude of the vector in (a) on the basis string S is c Pf(A[S]).

**Proposition 2.** P psi is proportional to |G> for some Gaussian psi if and only if there is a complex antisymmetric A with

  (1)  Pf(A[S]) = (-1)^{e(S)} for every set S of sites.

*Proof.* If P psi is proportional to |G>, then <vac|psi> is nonzero, because the amplitude of |G> on the empty string is nonzero. Lemma 1(a) gives A, and comparing amplitudes gives (1).
Conversely exp((1/2) sum A_kl a_k^dag a_l^dag)|vac> is Gaussian by Lemma 1(b). QED

Call A a *solution for G* if (1) holds. Claim 1 of the checker tests this dictionary exactly in the Fock space for 1, 2 and 3 sites (Majorana relations, qubit operators, Pfaffian amplitudes).

## 2. Reduction to three graphs

**Proposition 3.** The set of graphs that have a solution is closed under vertex-minors and isomorphism.

*Proof.* Isomorphism is clear. Deletion of v: restrict A to the other sites. Condition (1) for the sets S without v is condition (1) for G - v.
Local complementation at v: let N be the neighbourhood of v and U = exp(-i(pi/4) X_v) prod_{w in N} exp(i(pi/4) Z_w). The state |G> is fixed by all K_u = X_u Z_{N(u)}, and these determine it up to a scalar.
First, exp(i(pi/4)Z) X exp(-i(pi/4)Z) = -iXZ and exp(-i(pi/4)X) Z exp(i(pi/4)X) = -iXZ. So U K_v U^dag = K_v, and U K_u U^dag = K_u when u is neither v nor in N.
For w in N, U K_w U^dag = (-iX_wZ_w)(-iX_vZ_v) Z_{N(w) minus v} = -X_wZ_w X_vZ_v Z_{N(w) minus v}. Multiply on the right by K_v = X_v Z_N and use X_vZ_vX_v = -Z_v. The result is
X_w Z_v Z_T, where T is the symmetric difference of N(w) minus v and N minus w. This is the operator K_w of the graph G*v obtained by complementing the edges inside N. So U|G> is proportional to |G*v>.
Now exp(i t X_v), exp(i t Z_w) are the restrictions of exp(t c_{v,1}c_{v,4}), exp(t c_{w,3}c_{w,4}). These commute with every D_j, hence with P, and by Lemma 1(b) they preserve Gaussian vectors.
So if P psi is proportional to |G>, there is a Gaussian psi' with P psi' proportional to |G*v>. Proposition 2 gives a solution for G*v. QED

By Bouchet's theorem it remains to show that W5, BW3 and W7 have no solution. By Proposition 3 each of them may be replaced by a locally equivalent graph. Let C5 be the cycle 0,1,2,3,4 and let
C5 + N_5 + N_6 + ... be the graph where site 5 is added with neighbourhood N_5 among the earlier sites, then site 6 with neighbourhood N_6, and so on.

- W5 = C5 + {0,1,2,3,4}.
- F7 = C5 + {0,1} + {0,1,3} becomes BW3 after local complementation at 5.
- F8 = C5 + {0,1} + {0,1,2} + {0,1,3,4,5} becomes W7 after local complementations at 4, 5, 6 in this order.

Claim 1 of the checker verifies these identifications with explicit isomorphisms.

## 3. All solutions for the five-cycle

In this section the sites are 1,...,5 (they are 0,...,4 in the program) with edges 12, 23, 34, 45, 51. Put J = [[0,1],[-1,0]] and write the 2 x 2 blocks as A_ij = q_ij J. Condition (1) for one site says A_ii = J, so q_ii = 1.
Antisymmetry means q_ji = adj(q_ij), where adj(q) = J q^T J^{-1} is the adjugate.

**Gauge.** For g_i in SL(2,C) the replacement q_ij -> g_i q_ij g_j^{-1} multiplies A on both sides by a block-diagonal matrix and its transpose, with blocks of determinant 1. So all Pf(A[S]) stay the same.

**Trace formulas.** For generic blocks,

- (T2) Pf(A[ij]) = 1 - det q_ij.
- (T3) Pf(A[ijk]) = 1 - (sum of the 3 determinants) + tr(q_ij q_jk q_ki).
- (T4) Pf(A[ijkl]) = 1 - (sum of the 6 determinants) + (sum over the 4 triples of the traces in (T3)) + (sum over the 3 perfect matchings of the product of the two determinants)
  - (sum over the 3 four-cycles of tr(q q q q) along the cycle).

These are identities of polynomials with integer coefficients. The checker expands both sides for four generic sites (claim 2).

**Consequences for a solution of the five-cycle.** (T2) gives det q_ij = 2 on edges and 0 on non-edges. (T3) gives tr(q_ij q_jk q_ki) = 4 if the triple contains two edges, and 0 if it contains one edge.
Every triple of the five-cycle is of one of these two kinds.

*Gauge choice.* Take g_1 = 1 and then g_2, g_3, g_4, g_5 one after the other such that q_12 = q_23 = q_34 = q_45 = sqrt(2) 1. This is possible because these blocks have determinant 2. Put H = q_51.
What is left is a common g in SL(2,C), acting by conjugation on all blocks. Triples 123, 234, 345 give tr q_31 = tr q_42 = tr q_53 = 2. So q_13 = 2P, q_24 = 2R, q_35 = 2P' with
matrices P, R, P' of trace 1 and determinant 0. Conjugate R to diag(0,1). What is left are the diagonal matrices diag(s, 1/s), which multiply every (1,2) entry by s^2 and every (2,1) entry by s^{-2}.

*Triples with one edge.* 124: tr(R q_41) = 0, so (q_41)_22 = 0, and det q_41 = 0 gives (q_41)_12 (q_41)_21 = 0. So q_41 = sqrt(2) M with M = [[a,b],[0,0]] (type A) or M = [[a,0],[b,0]] (type B).
245: tr(R q_52) = 0, so in the same way q_52 = sqrt(2) N with N = [[c,d],[0,0]] or [[c,0],[d,0]]. 134: tr(PM) = 0. 235: tr(P'N) = 0.

*Left half.* Write P = [[x,y],[z,1-x]] with x(1-x) = yz. Apply (T4) to the path 1,2,3,4. The determinants sum to 6, the triples to 4 + 4 + 0 + 0, the matchings to 4, and the value must be -1. So the three four-cycle traces sum to 8. They are
tr(q_12q_23q_34q_41) = 4 tr M = 4a, tr(q_12q_24q_43q_31) = 8 tr(R(1-P)) = 8x, and tr(q_13q_32q_24q_41) = 8 tr(PRM), which is 0 for type A and 8yb for type B. So

- type A: a/2 + x = 1, xa + zb = 0, x(1-x) = yz.
- type B: a/2 + x + yb = 1, xa + yb = 0, x(1-x) = yz.

If b is nonzero, scale it to b = 1 with diag(s,1/s).

- Type A, b = 1. Then a = 2(1-x), z = -2x(1-x), and x(1-x)(1+2y) = 0. So one of these holds. **A1**: x = z = 0, a = 2, y free. **A2a**: x = 1, a = z = 0, y free. **A2b**: y = -1/2, x free, a = 2(1-x), z = -2x(1-x).
- Type B, b = 1. Then y = -ax, a(1/2 - x) = 1 - x and x(1-x) = -axz. If x = 0 then a = 2, y = 0 and z is free (**B1**). If x is nonzero then 1 - x = -az, so a(1/2 - x + z) = 0.
  If a = 0 then x = 1, y = 0 and z is free (**B2a**). Otherwise z = x - 1/2. With t = 1 - 2x the middle equation is a t = 1 + t, so t is nonzero and a = 1 + 1/t, x = (1-t)/2, y = (t - 1/t)/2, z = -t/2 (**B2b**).
- b = 0. Then M = [[a,0],[0,0]] for both types, and a/2 + x = 1, xa = 0, x(1-x) = yz. If a = 0 then q_41 = 0, which contradicts tr(q_45q_51q_14) = 4 (triple 451). So a = 2, x = 0 and yz = 0. **Z1**: z = 0, y free. **Z2**: y = 0, z free.

*Right half.* Apply (T4) to the path 2,3,4,5. The four-cycle traces are 4 tr N, 8 tr(P'(1-R)) = 8 P'_11 and 8 tr(R P' N) = 8 tr(N^T P'^T R). Also tr(P'N) = tr(P'^T N^T). So the pair (M, P) = (N^T, P'^T) satisfies exactly the equations of the left half.
So (N^T, P'^T) is in one of the same eight families, up to the scaling by a diagonal matrix. If the scaling was already used on the left, the right half carries a free nonzero scale d in place of the normalization b = 1.

*Finite systems.* This gives 8 x 8 = 64 cases. In each case the unknowns are at most one parameter on each side, the scale d if both halves have b nonzero, the inverses of t and d where they occur, and the four entries of H. The conditions are all 31 equations (1).
To stay in Q(i), conjugate sites 2 and 4 by diag(zeta^{-1}, zeta) with zeta = exp(i pi/4). This is a gauge transformation. It turns sqrt(2) 1 into diag(1+i, 1-i) or diag(1-i, 1+i), and all coefficients are then in Q(i).

**Lemma 4 (claim 2).** Every solution for the five-cycle is gauge equivalent to one of 97 explicit matrices with entries in Q(i).

*Proof.* By the case analysis above and the complete solution of the 64 systems by the procedure `solve`, described now. QED

**Why `solve` is complete.** It takes polynomials over Q(i) and returns all their common complex zeros. It uses only these steps.
1. Replace the list by its reduced row echelon form, or enlarge it by products of its members with variables. The new list has the same common zeros.
2. If the list contains a nonzero constant, there are no zeros.
3. If it contains a polynomial of degree one, solve it for a variable and substitute.
4. If linear algebra finds a nonzero polynomial in one variable v in the span of the list, find all its roots and branch over them. The roots are guessed numerically and then certified: exact division must split the squarefree part completely into linear factors over Q(i).
5. If no step applies up to the degree bound, or if a variable stays free, it raises an error and the check fails.

No error occurs in any call. So all systems are zero-dimensional or empty, and the returned lists are complete.

## 4. Adding one site

Let A be a solution for a graph G on n sites, and let G+ be G with one more site v with nonempty neighbourhood N(v). A solution for G+ that restricts to A has the form B = [[A, C], [-C^T, J]] with C = (-x^T, -y^T). Here x, y in C^{2n} are the two new rows. Put W = x^T y - y^T x, that is W_pq = x_p y_q - y_p x_q.

**Lemma 5.** Pf(B[S+v]) = Pf(A[S] - W[S]) = Pf(A[S]) - sum over p < q in S of s_pq Pf(A[S] without p, q) W_pq, where s_pq = (-1)^{q-p+1} with p, q counted inside S (modes).

*Proof.* A congruence by a unitriangular matrix turns B[S+v] into the direct sum of A[S] + C J^{-1} C^T and J. Since J^{-1} = -J, C J^{-1} C^T = -C J C^T = -W, and Pf J = 1. This is the first equality.
The expansion Pf(A' + W') = sum over T of signs times Pf(A'[T]) Pf(W'[complement of T]) and Pf(W'[T']) = 0 for |T'| >= 4 (W has rank at most 2) give the second one. QED

So the conditions (1) for the sets S+v are *linear* equations in the entries W_pq:

  (2)  sum over p < q in S of s_pq Pf(A[S] without p, q) W_pq + (-1)^{e(S+v)} - (-1)^{e(S)} = 0 for every nonempty S.

Besides (2), W must satisfy the Pluecker relations W_pq W_rs - W_pr W_qs + W_ps W_qr = 0, which say that W has the form x^T y - y^T x. W is not zero because N(v) is not empty. A nonzero W of this form determines (x, y) up to SL(2,C),
which is the gauge group of the site v. So the solutions for G+ over A, up to gauge at v, are the W that satisfy (2) and the Pluecker relations. A gauge transformation of A carries solutions over A to solutions over the transformed matrix, so one representative A per gauge class is enough.

**Certificates.** The system (2) has no solution if and only if there are numbers lambda_S with sum lambda_S (linear part of (2) for S) = 0 and sum lambda_S (constant of (2) for S) = 1. By Lemma 5 such numbers give the identity

  (3)  sum over nonempty S of lambda_S ((-1)^{e(S+v)} - Pf(B[S+v])) = 1 for all rows x, y.

For a solution B every bracket is 0, so (3) shows at once that A has no extension to G+.

## 5. The three obstructions

**W5 (claim 3).** For each of the 97 matrices of Lemma 4 and N(v) = {0,1,2,3,4}, the checker finds lambda with (3). So W5 has no solution.

**BW3 (claim 4).** For N(5) = {0,1}, the procedure `solve` applied to (2) and the Pluecker relations over the 97 matrices gives exactly 129 solutions for C5 + {0,1} up to gauge, all over Q(i).
(Some of the 97 have no extension.) For each of the 129 and N(6) = {0,1,3} there is a lambda with (3). So F7 has no solution, hence BW3 has none.

**W7 (claim 5).** Over the same 129 matrices, N(6) = {0,1,2} gives exactly 65 solutions for C5 + {0,1} + {0,1,2}. For each of them and N(7) = {0,1,3,4,5} there is a lambda with (3). So F8 has no solution, hence W7 has none.

All matrices and all lambda are stored in `runs/certificates.json`. The program `src/cross_check.py` checks them with separate code.

## 6. Proof of the main theorem

Suppose P psi is proportional to |G> and G is not a circle graph. By Proposition 2, G has a solution. By Bouchet's theorem G has W5, BW3 or W7 as a vertex-minor, so by Proposition 3 one of these graphs has a solution. This contradicts Section 5. QED

The proof never uses that psi is normalized or has a physical covariance matrix. It holds for every complex antisymmetric A.

## 7. Proof of the corollary

*One invertible matrix.* Every invertible 2 x 2 matrix is a scalar times a product of matrices exp(t X), exp(t Z) with complex t, because iX and iZ generate the Lie algebra sl(2,C) and SL(2,C) is connected. As in Proposition 3 these are restrictions of
exponentials of complex quadratic forms that commute with P. So by Lemma 1(b) the set of vectors P psi with psi Gaussian is closed under invertible matrices at single sites.
(Claim 1 of the checker also tests an explicit form: 1 + beta |0><1| at site v turns A into (1 - AK)^{-1}A, where K is beta J on the block of v and zero elsewhere, whenever 1 + beta A_{av,bv} is nonzero.)

*General case.* Let G be a circle graph and let M = prod M_v with M|G> = c|G'>, c nonzero. No M_v is zero. Let R be the set of v for which M_v has rank one, M_v = |alpha_v><beta_v|. Then |G'> is a product of the |alpha_v>, v in R, and a state on the other vertices.
A vertex of a graph state is in a pure state only if it is isolated, so all vertices of R are isolated in G', and the rest of the state is proportional to |G''> with G'' = G' - R. Choose invertible matrices T_v with <beta_v| = <0|T_v for v in R, and put T_v = M_v for the other v.
By the forward direction (arXiv:2510.05557) |G> is proportional to some P psi. By the first part prod T_v |G> is proportional to P phi with phi Gaussian. Its component with all sites of R in the state |0> is proportional to |G''> on the other sites, so it is not zero.
The amplitude of |G''> on the empty string is nonzero, so <vac|phi> is nonzero and Lemma 1(a) gives a matrix A for phi. Restrict A to the sites outside R. The amplitudes of the component are Pf(A[S]) with S disjoint from R, up to a common factor.
So G'' has a solution, and it is a circle graph by the main theorem. Adding isolated vertices keeps a graph a circle graph (add chords that cross nothing). So G' is a circle graph. QED

In a stochastic protocol of local operations and classical communication with one qubit per party, each branch acts as such a product of matrices. So a circle graph state is never converted, with any nonzero probability, into a graph state of a non-circle graph on the same parties.
Outputs on a subset of the parties are covered too: replace each matrix C^2 -> C at a discarded site by |+> times that row vector.

## 8. What is known and what is new

- Known: the forward direction, and the matching-state case (arXiv:2510.05557, Section 2.3 and Theorems 5.12, 5.13). That paper says in Section 3 that graph states with circle-graph-forbidden vertex-minors "might necessarily contain non-Gaussianity in the fermionic representation". It proves no converse.
- Known: Bouchet's theorem, and that W5, BW3, W7 have no matrix representation of the associated multimatroid away from characteristic 2 (arXiv:1703.05960, Proposition 16). That statement is about ordinary matrices with one column per element, not about block Pfaffians.
- Known: closure of circle graph states under local Clifford operations with Pauli measurements, and under local unitaries (arXiv:2603.08847).
- New: the converse for arbitrary pure Gaussian states, the finite list for the five-cycle, the linear one-site extension with its certificates, and SLOCC closure.

## 9. What stays open

- A proof without a computer.
- Approximation. The theorem is about exact graph states. It gives no lower bound on the distance between a non-circle graph state and the set of projected Gaussian states.
- The least number of Gaussian terms (Gaussian rank) needed for W5, BW3 and W7.
E
python3 - <<'E'
import re
s=open('/WORK/out/proof.md').read(); print(s.count(';'), [l for l in s.split('\n') if ';' in l][:5])
E
sed -n 24,60p scripts/enum_fan.py; sed -n 30,80p scripts/lm.py; ls runs/lm_*; tail -n 2 runs/lm_W7_1.log | cut -c1-200

description:
Write the proof and look at numerical scripts to publish
````

### TOOL RESULT  2026-12-25T02:50:34

````
0 []
    return out
if __name__=='__main__':
    with mp.Pool(14) as p: r=sum(p.map(run,range(14)),[])
    ok=[t for t in r if t]; print('runs',len(r),'converged',len(ok),'dims',Counter(t[0] for t in ok),'Gaussian-integer',Counter(t[1] for t in ok))
    C=Counter(t[2] for t in ok if t[1] and t[0]==0); print('distinct Gram',len(C),'multiplicities min/max',min(C.values()),max(C.values()),'seen once',sum(v==1 for v in C.values()))
    print('entry values',sorted({z for g in C for z in g}))
    import pickle; pickle.dump(list(C),open('runs/fan.pkl','wb'))
        M=A[ix[:,:,None],ix[:,None,:]]; p=pf(M); 
        inv=np.linalg.inv(M+1e-14*np.eye(M.shape[1])); G=np.zeros((len(t),2*n,2*n),complex)
        b=np.arange(len(t))[:,None,None]
        G[b,ix[:,:,None],ix[:,None,:]]=-(p[:,None,None]*inv)
        F.append(p-t); J.append(G[:,va[:,0],va[:,1]])
    return np.concatenate(F),np.concatenate(J)
def lm(n,E,rng,it=600):
    subs,var=setup(n,E); x=(rng.normal(size=len(var))+1j*rng.normal(size=len(var)))*rng.choice([.4,.7,1.])
    mu=1.; F,J=fj(x,n,subs,var); c=np.vdot(F,F).real
    for i in range(it):
        H=J.conj().T@J; g=J.conj().T@F
        y=x-np.linalg.solve(H+mu*np.eye(len(x)),g); F2,J2=fj(y,n,subs,var); c2=np.vdot(F2,F2).real
        if c2<c: x,F,J,c=y,F2,J2,c2; mu=max(mu/3,1e-13)
        else: mu=min(mu*4,1e12)
        if c<1e-22: break
    return c,abs(x).max()
W=lambda k:[(i,(i+1)%k) for i in range(k)]+[(k,i) for i in range(k)]
G={'P4':(4,[(0,1),(1,2),(2,3)]),'C5':(5,W(5)[:5]),'W4':(5,W(4)),'C6':(6,W(6)[:6]),'prism':(6,[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]),
'W5':(6,W(5)),'BW3':(7,[(i,(i+1)%6) for i in range(6)]+[(6,0),(6,2),(6,4)]),'C7':(7,W(7)[:7]),'W7':(8,W(7))}
if __name__=='__main__':
    name,T,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rng=np.random.default_rng(seed); n,E=G[name]
    r=[]
    for _ in range(T):
        try: r.append(lm(n,E,rng))
        except Exception as e: pass
    r.sort(); print(name,'n',n,'runs',len(r),'solved',sum(a<1e-18 for a,_ in r),'best (cost,max|x|):',[('%.2e'%a,'%.1e'%b) for a,b in r[:5]])
runs/lm_BW3_1.log
runs/lm_BW3_11.log
runs/lm_BW3_12.log
runs/lm_BW3_13.log
runs/lm_BW3_14.log
runs/lm_BW3_2.log
runs/lm_BW3_3.log
runs/lm_C5_1.log
runs/lm_C5_2.log
runs/lm_C5_3.log
runs/lm_C6_1.log
runs/lm_C6_2.log
runs/lm_C6_3.log
runs/lm_C7_1.log
runs/lm_C7_2.log
runs/lm_C7_3.log
runs/lm_P4_1.log
runs/lm_P4_2.log
runs/lm_P4_3.log
runs/lm_W4_1.log
runs/lm_W4_2.log
runs/lm_W4_3.log
runs/lm_W5_1.log
runs/lm_W5_2.log
runs/lm_W5_3.log
runs/lm_W7_1.log
runs/lm_W7_11.log
runs/lm_W7_12.log
runs/lm_W7_13.log
runs/lm_W7_14.log
runs/lm_W7_15.log
runs/lm_W7_16.log
runs/lm_W7_17.log
runs/lm_W7_18.log
runs/lm_W7_2.log
runs/lm_W7_3.log
runs/lm_prism_1.log
runs/lm_prism_2.log
runs/lm_prism_3.log
W7 n 8 runs 4 solved 0 best (cost,max|x|): [('1.03e+02', '9.8e+00'), ('1.04e+02', '4.4e+00'), ('1.05e+02', '3.2e+00'), ('1.08e+02', '4.3e+00')]
````

### TOOL CALL Bash  2026-12-25T02:50:49

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2510.05557 --grep "Theorem 5\.1\|every circle graph\|any circle graph\|Theorem 5.1" | cut -c1-500 | head -12; $P 2510.05557 --lines 740-772 | cut -c1-500 | head -40
mkdir -p dl/thesis; cd dl/thesis; curl -sL -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o page.html 'https://digitalcommons.dartmouth.edu/dissertations/580/'; grep -o 'https://[^"]*viewcontent[^"]*' page.html | head -2; U=$(grep -o 'https://[^"]*viewcontent[^"]*' page.html | head -1 | sed 's/&amp;/\&/g'); [ -n "$U" ] && curl -sL -m 90 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o t.pdf "$U"; ls -la; file t.pdf; which pdftotext

description:
Check forward theorem statement and fetch the related thesis
````

### TOOL CALL WebSearch  2026-12-25T02:50:50

````
query:
"graph state" "Gaussian" "Kitaev" mapping four Majoranas "circle graph" "if and only if" projected fermionic Gaussian state stabilizer state characterization arXiv December 2026

mode:
extended
````

### TOOL RESULT  2026-12-25T02:50:50

````
Exit code 1
  740: 
  741: (36)
  742: 
  743: where $a=1,2$ and we abuse notation slightly by writing “$(h_{u}^{\alpha},h_{w}^{\beta})\in C_{v}^{a}$” to mean the directed edges (not transitions) appearing in the cycle $C_{v}^{a}$ and $\mathcal{E}(\cdot{},\cdot{})$ to mean the stabilizer associated with edge $(h_{u}^{\alpha},h_{w}^{\beta})$. Because each $\mathcal{E}(h_{u}^{\alpha},h_{w}^{\beta})$ stabilizes $\Psi$, so too does any arbitrary product. However, the cycle stabilizers $\tilde{S}_{v}^{a}$ are insufficient to generate t
  744: 
  745: We can now derive the CGS stabilizers from the matching state $\Psi$. Recall that graph state stabilizers take the form
  746: 
  747: $S_{v}=X_{v}\prod_{w\in\mathcal{N}_{G}(v)}Z_{w}.$
  748: 
  749: (37)
  750: 
  751: In the following theorem, we show that $\tilde{S}_{v}^{1}$ and $\tilde{S}_{v}^{2}$ are equal up to a sign within the joint eigenspaces of all $D_{1},\ldots,D_{n}$, and furthermore they act as $\pm S_{v}$. In particular, our choice of convention is such that we get $S_{v}$ in the joint $+1$-eigenspace.
  752: 
  753: ###### Theorem 5.12 .
  754: 
  755: Let $F$ be a connected $4$-regular multigraph, $T$ an Eulerian tour on $F$, and $G$ the corresponding circle graph. Let $\tilde{S}_{v}^{a}$ be the cycle stabilizers as defined in Eq. 36 . Let $\mathcal{H}(s_{1},\ldots,s_{n})$ be the $2^{n}$-dimensional subspace wherein $D_{v}$ acts as $s_{v}\mathbb{I}$. Then for all $v\in[n]$, $\tilde{S}_{v}^{1}\cong\pm\tilde{S}_{v}^{2}$ inside $\mathcal{H}(s_{1},\ldots,s_{n})$, and we can label the cycles such that $\tilde{S}_{v}^{2}\cong S_{v}$ within t
  756: 
  757: ###### Proof.
  758: 
  759: Let us define $C_{v}^{2}$ as the cycle taking the transition $h_{v}^{3}\rightarrow h_{v}^{2}$ for all $v$. The edge operators commute and by Claim 5.9 the product of the edge operators is equal to the product of the gauges $\prod_{i}D_{i}$. Hence within any fixed subspace of $\prod_{i}D_{i}$ we have that $\tilde{S}_{v}^{1}=\pm\tilde{S}_{v}^{2}$. In the space $\mathcal{H}(1,\ldots,1)$ we have that $\tilde{S}_{v}^{1}=\tilde{S}_{v}^{2}$ and we can demonstrate $\tilde{S}_{v}^{1}=\tilde{S}_{v}
  760: 
  761: $\begin{split}\tilde{S}_{v}^{2}&=(-ic_{v}^{2}c_{q_{1}}^{j_{1}})(-ic_{q_{1}}^{j_{1}+1}c_{q_{2}}^{j_{2}})(-ic_{q_{2}}^{j_{2}+1}c_{q_{3}}^{j_{3}})\cdots(-ic_{q_{k-1}}^{j_{k-1}+1}c_{q_{k}}^{j_{k}})(-ic_{q_{k}}^{j_{k}+1}c_{v}^{3})\\
  762: &=-ic_{v}^{2}\prod_{\ell=1}^{k}(-ic_{q_{\ell}}^{j_{\ell}}c_{q_{\ell}}^{j_{\ell}+1})c_{v}^{3}\\
  763: &=(-ic_{v}^{2}c_{v}^{3})\prod_{\ell=1}^{k}(-ic_{q_{\ell}}^{j_{\ell}}c_{q_{\ell}}^{j_{\ell}+1}),\end{split}$
  764: 
  765: (38)
  766: 
  767: where in the final line we used the fact that $C_{v}^{2}$ visits $v$ exactly once so the transitions $h_{q_{\ell}}^{j_{\ell}}\rightarrow h_{q_{\ell}+1}^{j_{\ell}+1}$ all occur on different vertices and hence $c_{v}^{3}$ commutes with all $-ic_{q_{\ell}}^{j_{\ell}}c_{q_{\ell}}^{j_{\ell}+1}$. Again by our labeling convention, $-ic_{q_{\ell}}^{j_{\ell}}c_{q_{\ell}}^{j_{\ell}+1}$ will always either be $-ic_{q_{\ell}}^{1}c_{q_{\ell}}^{2}$ or $-ic_{q_{\ell}}^{3}c_{q_{\ell}}^{4}$ (allowing for t
  768: 
  769: By Lemma 5.11 , if $w$ is adjacent to $v$ in the circle graph, then either $-ic_{w}^{1}c_{w}^{2}$ or $-ic_{w}^{3}c_{w}^{4}$ appear, but not both. This equates to a $\tilde{Z}_{w}$ operator. Also by Lemma 5.11 , if $w$ is not adjacent to $v$, then $C_{v}^{2}$ picks up either zero or two instances of $w$. Hence either no operators from $w$ show up (equating to $\mathbb{I}$) or $-ic_{w}^{1}c_{w}^{2}$ and $-ic_{w}^{3}c_{w}^{4}$ both appear (equating to $D_{w}$). Note that $(-ic_{v}^{2}c_{v}^{
  770: ∎
  771: 
  772: ### 5.4 Explicit representation of encoded circle graph states
https://digitalcommons.dartmouth.edu/cgi/viewcontent.cgi?article=1597&amp;context=dissertations
https://digitalcommons.dartmouth.edu/cgi/viewcontent.cgi?article=1597&amp;context=dissertations'>Unifying Frameworks for Fermionic Quantum Simulation</a></h1>
t
[... 300 more characters cut ...]
````

### TOOL RESULT  2026-12-25T02:50:56

````
Web search results for query: ""graph state" "Gaussian" "Kitaev" mapping four Majoranas "circle graph" "if and only if" projected fermionic Gaussian state stabilizer state characterization arXiv December 2026"

Links: [{"title":"Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources","url":"https://arxiv.org/html/2510.05557"},{"title":"Fermionic Insights into Measurement-Based Quantum","url":"https://arxiv.org/pdf/2510.05557"},{"title":"Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources","url":"https://arxiv.org/html/2510.05557v1"},{"title":"The Structure of Circle Graph States","url":"https://www.alphaxiv.org/audio/2603.08847"},{"title":"Supplementary Material Qing-Rui Wang1 and Zheng-Cheng Gu1 1Department of","url":"https://journals.aps.org/prx/supplemental/10.1103/PhysRevX.8.011055/supple.pdf"},{"title":"Robustness of quantum memories based on Majorana zero modes","url":"https://arxiv.org/pdf/1212.4778"},{"title":"Fermionic Insights into Measurement-Based Quantum Computation:","url":"https://tqc-conference.org/2026/extended_abstracts/132_ext_abst.pdf"},{"title":"Non-Local Magic Resources for Fermionic Gaussian States","url":"https://arxiv.org/pdf/2604.27049"},{"title":"Projected entangled-pair states can describe chiral topological states","url":"https://arxiv.org/pdf/1308.0316"}]

The search didn't turn up a December 2026 arXiv paper. The closest match is arXiv 2510.05557, "Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources," which appears to be from late 2025. The results don't show an explicit "if and only if" theorem in the form your query describes.

- **The mapping:** The paper uses a fermion-to-qubit encoding originally developed for the Kitaev honeycomb model, which packs one qubit into four Majorana fermions. It encodes a qubit into four Majorana fermions.
- **The graph class:** The authors report that the graph states obtained this way form exactly the family of circle graphs. Using techniques from graph theory and isotropic systems, they find that this family of graph states is precisely that of circle graphs.
- **The construction:** A circle graph comes from a chord diagram, and the paper connects it to a 4-regular multigraph through its Eulerian tour. Projecting Gaussian states from the fermionic side yields circle graph states. One source describes this as the graph state of a circle graph.
- **Follow-up work:** A later paper, "The Structure of Circle Graph States," gives an alternative route to the same classical-simulability result. It provides an alternative proof to previous work that established this via connections to fermionic Gaussian states.

For the exact "if and only if" statement, I'd check the full text of 2510.05557 directly.


````

## ASSISTANT  2026-12-25T02:51:00

A TQC 2026 extended abstract by the same authors seems to describe the circle graph class as exact, so I'm reading it before claiming novelty.

### TOOL CALL Bash  2026-12-25T02:51:04

````
command:
cd /WORK; mkdir -p dl/tqc; curl -sL -m 60 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/tqc/a.pdf https://tqc-conference.org/2026/extended_abstracts/132_ext_abst.pdf; file dl/tqc/a.pdf; which pdftotext mutool; python3 -I -c "
import sys
try:
  import fitz; d=fitz.open(sys.argv[1]); print('\n'.join(p.get_text() for p in d))
except Exception as e:
  try:
    import pypdf; print('\n'.join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages))
  except Exception as f: print('ERR',e,f)" dl/tqc/a.pdf > dl/tqc/a.txt; wc dl/tqc/a.txt; grep -n -i "precisely\|exactly\|converse\|only if\|non-Gauss\|necessar\|open question\|future" dl/tqc/a.txt | cut -c1-400 | head -30
P="python3 -I /TOOLS/read_paper.py"; $P 2510.05557 --grep "precisely\|converse\|exactly the" | cut -c1-600 | head -14; $P 2510.05557 --lines 772-800 | cut -c1-400; $P 2510.05557 --lines 150-160 | cut -c1-900

description:
Read the authors' extended abstract and exact-family wording
````

### TOOL RESULT  2026-12-25T02:51:05

````
dl/tqc/a.pdf: PDF document, version 1.5
 1  9 51 dl/tqc/a.txt
  772: ### 5.4 Explicit representation of encoded circle graph states
  773: 
  774: In Section 5.3 we showed that the stabilizers of the CGS are encoded into the matching state. The following theorem elucidates this encoding at the level of matching state itself, which will inform us how to use $\Psi$ to directly compute properties of $|G\rangle$.
  775: 
  776: ###### Theorem 5.13 .
  777: 
  778: Let $G$ be a circle graph on $n$ vertices and $\Psi=|\Psi\rangle\!\langle\Psi|$ be the matching state defined via Definition 5.5 . Then,
  779: 
  780: $|\Psi\rangle=\frac{1}{\sqrt{2^{n-1}}}\sum_{\begin{subarray}{c}s_{1},\ldots,s_{n}\in\{\pm 1\}\\
  781: \prod_{j\in[n]}s_{j}=1\end{subarray}}|\psi(s_{1},\ldots,s_{n})\rangle,$
  782: 
  783: (39)
  784: 
  785: where each $|\psi(s_{1},\ldots,s_{n})\rangle$ is an eigenstate of all local gauge operators $D_{j}$ with eigenvalue $s_{j}$. In particular, we can choose $|\psi(1,\ldots,1)\rangle\cong|G\rangle$ under the fermion-to-qubit mapping of Claim 5.2 .
  786: 
  787: ###### Proof.
  788: 
  789: Fix a subspace $\mathcal{H}(s_{1},\ldots s_{n})$. Let $\tilde{S}_{j}^{a}$ be the cycle stabilizers of $|\Psi\rangle$ defined in Eq. 36 . By Theorem 5.12 , $\tilde{S}_{j}^{1}\cong\pm\tilde{S}_{j}^{2}$ within the subspace, leaving us with only $n$ independent generators. Since the dimension of this subspace is $2^{n}$, there is exactly one stabilizer state per subspace, which we write as $|\p
  790: 
  791: To see that all states have equal amplitudes in $|\Psi\rangle$ (the phases can be absorbed into the definition of $|\psi(s_{1},\ldots,s_{n})\rangle$), first note that because $D_{1}\cdots D_{n}|\Psi\rangle=|\Psi\rangle$, it lies within the union of subspaces for which the product of gauges is $+1$. There are only $2^{n-1}$ such subspaces, and we can write
  792: 
  793: $|\Psi\rangle=\sum_{\begin{subarray}{c}s_{1},\ldots,s_{n}\in\{\pm 1\}\\
  794: \prod_{j\in[n]}s_{j}=1\end{subarray}}\langle\psi(s_{1},\ldots,s_{n})|\Psi\rangle|\psi(s_{1},\ldots,s_{n})\rangle.$
  795: 
  796: (40)
  797: 
  798: Because of the global parity constraint, it suffices to apply only $n-1$ of the local projectors to extract one of the subspaces:
  799: 
  800: $\prod_{j=1}^{n-1}\mathopen{}\left(\frac{\mathbb{I}+s_{j}D_{j}}{2}\right)\mathclose{}|\Psi\rangle=\langle\psi(s_{1},\ldots,s_{n})|\Psi\rangle|\psi(s_{1},\ldots,s_{n})\rangle.$
  150: ### 2.3 Extracting circle graph states from the fermion space
  151: 
  152: Next we classify the stabilizer states encoded into the matching state. We show that the $n$-qubit projection is precisely the graph state of a circle graph. This follows from a classic result: any circle graph can be constructed from the Eulerian tour of some $4$-regular multigraph [ 9 ] . 2 2
  153: 2
  154: 
  155: More precisely, any connected circle graph can be obtained from a $4$-edge connected $4$-regular multigraph. Note that an Eulerian tour is a (non-simple) cycle through a graph such that every edge is traversed exactly once. This fact enables us to take any $2n$-mode matching state and identify an encoded $n$-qubit CGS. Moreover, we can also efficiently move in the reverse direction: constructing the perfect matching from the circle graph (see Proposition 4.29 ).
  156: 
  157: We review how this correspondence works at the level of graph theory in Section 4.2 . To demonstrate the equivalence between the two classes of quantum states, we go a step further and exhibit a concrete representation of the circle graph stabilizers. Recall that the stabilizers of a graph state $|G\rangle$ are generated by the $n$ Pauli operators $S_{j}=X_{j}\prod_{k\in\mathcal{N}_{G}(j)}Z_{k}$. We can recover these from an Eulerian tour on the $4$-regular multigraph, wherein at each node $j$ we split the tour into two cycles $C_{j}^{1},C_{j}^{2}$. To each cycle $C_{j}^{a}$ we define the operators $\tilde{S}_{j}^{a}$ as the product of Majorana operators (ha
[... 609 more characters cut ...]
````

### TOOL CALL Read  2026-12-25T02:51:08

````
file_path:
/WORK/dl/tqc/a.pdf
````

### TOOL RESULT  2026-12-25T02:51:08

````
PDF file read: /WORK/dl/tqc/a.pdf (288.9KB)
[document]
````

## ASSISTANT  2026-12-25T02:51:12

The extended abstract treats only matching states and proves no converse, so the result stays new. Finishing the write-up now.

### TOOL CALL Bash  2026-12-25T02:51:47

````
command:
cd /WORK; 
python3 -I - <<'E'
p='/WORK/out/proof.md'
s=open(p).read()
s=s.replace("satisfies exactly the equations of the left half.\n","satisfies exactly the equations of the left half.\nIn the case d = 0 the triple 512 replaces the triple 451, since tr(q_51q_12q_25) = 4 rules out q_52 = 0.\n")
s=s.replace("With the known converse (arXiv:2510.05557, Theorems 5.12 and 5.13: every circle graph state arises in this way, even from a matching state),","With the known converse (arXiv:2510.05557, Theorems 5.12 and 5.13: the state of every connected circle graph arises in this way, even from a matching state, and tensor products over components give the disconnected case),")
open(p,'w').write(s)
E
cp scripts/lm.py out/src/lm.py
sed -i "s#pickle.dump(list(C),open('runs/fan.pkl','wb'))#pickle.dump(list(C),open(sys.argv[1],'wb'))#; 1s/.*/# numerical enumeration of the fan K1+P4 in the hub gauge (random starts). Usage: python3 enumerate_fan_numerical.py OUT.pkl/" out/src/enumerate_fan_numerical.py
for g in C5 C6 C7 W4 prism W5 BW3 W7; do cat runs/lm_${g}_*.log | grep "^$g" ; done > out/runs/least_squares_summary.txt
python3 -I - <<'E'
import re,collections
r=collections.OrderedDict()
for l in open('/WORK/out/runs/least_squares_summary.txt'):
    m=re.match(r"(\w+) n \d+ runs (\d+) solved (\d+) .*?\('([^']+)'",l)
    if m:
        a=r.setdefault(m[1],[0,0,1e9]); a[0]+=int(m[2]);a[1]+=int(m[3]);a[2]=min(a[2],float(m[4]))
print(r)
E
cat > out/README.md <<'E'
# Projected free-fermion graph states are exactly the circle graph states (PC-14151)

**Answer: NO.** If a pure fermionic Gaussian state on 2n modes, projected onto D_j = +1 at every site, is a graph state |G>, then G is a circle graph.
Together with the known forward direction (arXiv:2510.05557, Theorems 5.12 and 5.13), a graph state is a projected Gaussian state if and only if its graph is a circle graph.

**Consequence.** Circle graph states are closed under stochastic local operations and classical communication among graph states. arXiv:2603.08847, Section 1.2.2, states this as unknown.

## Claims

1. Dictionary and reduction. |G> is a projected Gaussian state if and only if a complex antisymmetric 2n x 2n matrix A exists with Pf(A[S]) = (-1)^{e(G[S])} for every set S of sites. The set of such graphs is closed under vertex-minors. (Proved in `proof.md`, Sections 1 and 2. The checker tests the dictionary exactly on up to 3 sites and verifies the local equivalences used.)
2. For the five-cycle every such A is gauge equivalent to one of 97 explicit matrices over Q(i). (Complete exact solution of 64 small systems.)
3. The wheel W5 has no such A.
4. BW3 has no such A.
5. The wheel W7 has no such A.
6. Main theorem and SLOCC closure. (Proved in `proof.md`, Sections 6 and 7, from claims 1 to 5 and Bouchet's obstruction theorem.)

## How to reproduce

`python3 -I verify.py` (standard library only, about 90 seconds on one core, exact arithmetic over Q(i)). It prints one line for each of the claims 1 to 5 and two controls, and exits with 0 only if everything passes. The saved output is `check_output.txt`.
Option `--save DIR` writes `certificates.json`.

Further checks, not needed for the proof:
- `python3 -I src/cross_check.py runs/certificates.json runs/fan_gram_numerical.json` (numpy, under a second). It checks all matrices and all infeasibility certificates with separate code modulo a 61-bit prime. It also shows that the 97 solutions give exactly the 57 Gram matrices found by a separate numerical enumeration with random starts for the locally equivalent fan K1+P4.
- `python3 -I src/sanity_obstructions.py` (numpy, a few seconds). It confirms Bouchet's list for all graphs on at most 7 vertices, including the edge list used for BW3.
- `src/lm.py` fits the conditions by least squares. Circle graphs are solved from many starts. W5, BW3, W7 and the prism are never solved (`runs/least_squares_summary.txt`).

## Method

In a gauge adapted to the five-cycle all non-edges are rank-one 2 x 2 blocks, and the solution set is finite. If one more site is added, all new conditions are linear in the rank-two matrix W = x^T y - y^T x built from the two new rows.
W5, BW3 and W7 are, up to local complementation, the five-cycle plus 1, 2 and 3 sites. In each case the linear system for the last site is inconsistent for every solution of the previous step.

## Closest earlier results

- arXiv:2510.05557 proves that circle graph states arise from matching states (a special class of Gaussian states) and only suggests that other graph states "might necessarily contain non-Gaussianity". New here: the converse for all pure Gaussian states.
- arXiv:1703.05960, Proposition 16, excludes the same three graphs for ordinary matrix representations away from characteristic 2. It does not treat 2 x 2 blocks or Pfaffians.

## What stays open

A proof without a computer. A lower bound on the distance from a non-circle graph state to the projected Gaussian states. The Gaussian rank of W5, BW3 and W7.
Bouchet's theorem is used as a known result.
E
cat >> out/sources.md <<'E'
- arXiv:2510.05557, further reading: Section 2.3, Theorem 5.12, Theorem 5.13 with the start of its proof, one paragraph of Section 3. Taken: the forward direction for connected circle graphs, and the exact quote "might necessarily contain non-Gaussianity in the fermionic representation".
- arXiv:2603.08847, Section 1.2.2 read again. Taken: the exact statement of the SLOCC closure question.
- arXiv:1703.05960, start of Section 3 read again. Taken: Theorem 15 (Bouchet) and Proposition 16 with the Fano remark for BW3.
- Harrison, Iyer, Parekh, Thompson, Zhao, extended abstract for TQC 2026, https://tqc-conference.org/2026/extended_abstracts/132_ext_abst.pdf. Read in full (4 pages). Taken: it treats matching states only and proves no converse.
- B. Harrison, Dartmouth dissertation 580: the full text could not be opened (the site returned a web page in place of the PDF).
- Four fresh web searches on 2026-12-25 for the converse, for SLOCC closure of circle graph states, and for github.io or Zenodo notes. No source with the result was found.
E
cat >> out/log.md <<'E'
- 2026-12-25 02:21. Public issue search: no issue on this problem. Session start.
- 2026-12-25 02:23 to 02:34. New gauge for the five-cycle (locally equivalent to the fan). Non-edges are rank-one blocks, so few branches remain. Groebner bases over Q finished for 15 of 16 branches (84 solutions, all over Q(i)). One branch was slow and was stopped later.
- 2026-12-25 02:38 to 02:40. One-site extension is linear in the rank-two matrix of the new rows. W5 and BW3 are excluded for the 84 solutions.
- 2026-12-25 02:41. A pendant or twin site leaves free parameters, so those orders cannot be used for W7. Several rigid orders exclude W7.
- 2026-12-25 02:42. Hand reduction of the five-cycle to 64 small systems. All are solved in seconds and give 97 solutions, including the slow branch. The 84 earlier solutions are among them.
- 2026-12-25 02:43. Bouchet's list confirmed for all graphs on at most 7 vertices by an exhaustive table.
- 2026-12-25 02:45. First full run of verify.py: all claims pass.
- 2026-12-25 02:47. Separate cross-check passes. The 97 solutions reproduce exactly the 57 numerical Gram matrices of the fan. Trace identities added to the checker and full rerun: all claims pass.
- 2026-12-25 02:50. Fresh search for prior work, including a TQC 2026 extended abstract. No converse found.
E
python3 - <<'E'
import json,sys
B='/WORK/'
src=["Harrison, Iyer, Parekh, Thompson, Zhao, arXiv:2510.05557, https://arxiv.org/abs/2510.05557, conventions, forward direction (Theorems 5.12 and 5.13), hint of the converse in Section 3",
"Traldi et al. style reference: arXiv:1703.05960"]
P=lambda i,t,u:f"{t}, arXiv:{i}, https://arxiv.org/abs/{i}, {u}"
src=[P("2510.05557","Harrison, Iyer, Parekh, Thompson, Zhao, Fermionic Insights into Measurement-Based Quantum Computation: Circle Graph States Are Not Universal Resources","conventions, forward direction (Theorems 5.12 and 5.13), remark on non-Gaussianity in Section 3"),
P("1703.05960","A Characterization of Circle Graphs in Terms of Multimatroid Representations","Bouchet's obstruction theorem (Theorem 15), Proposition 16"),
P("2603.08847","The Structure of Circle Graph States","open question on SLOCC closure in Section 1.2.2"),
P("2608.21526","Asymptotic entanglement in circle stabilizer states and states forbidding arbitrary vertex-minors","abstract, checked that the converse is not treated"),
"Harrison, Iyer, Parekh, Thompson, Zhao, extended abstract for TQC 2026, https://tqc-conference.org/2026/extended_abstracts/132_ext_abst.pdf, checked that only matching states are treated"]
r=dict([setup field],claim="full solution",
title="No. A projected fermionic Gaussian state that is a graph state always has a circle graph",
open_part="The whole question: whether the projection of an arbitrary pure Gaussian state on D_j = +1 can be a graph state of a non-circle graph. Only the forward direction (every circle graph state arises) was known.",
builds_on="None",
result="The answer is no. If a pure fermionic Gaussian state on $2n$ modes, projected onto $D_j=+1$ at every site, is a graph state of a graph $G$, then $G$ is a circle graph. With the known forward direction (arXiv:2510.05557), a graph state is a projected Gaussian state if and only if its graph is a circle graph. The proof turns the question into the equations $Pf(A[S])=(-1)^{e(G[S])}$ for all sets $S$ of sites, with $A$ complex antisymmetric, and shows that solvable graphs are closed under vertex-minors. By Bouchet's theorem only $W_5$, $BW_3$ and $W_7$ remain. For the five-cycle all solutions are found exactly: 97 matrices over $Q(i)$ up to gauge. Adding a site gives equations that are linear in a rank-two matrix, and for all three graphs the linear system of the last site is inconsistent in every case (97, 129 and 65 cases). As a corollary, circle graph states are closed under stochastic local operations and classical communication among graph states, which arXiv:2603.08847 states as unknown.",
checker_note="verify.py solves all cases in exact arithmetic over Q(i) with the standard library in about 90 seconds and includes negative and positive controls. A separate program checks every solution and every infeasibility certificate with different code, and the 97 solutions reproduce the 57 Gram matrices of an earlier numerical enumeration of a locally equivalent graph.",
sources=src,software="Python "+sys.version.split()[0]+" (standard library for verify.py), numpy 2.3.4 for the additional checks, sympy 1.14.0 for exploration",
notes=["Method: Pfaffian dictionary, vertex-minor reduction, exact finite list for the five-cycle, linear one-site extension with certificates",
"Hypotheses: any pure Gaussian state with nonzero projection. The proof works for every complex antisymmetric A",
"Uses Bouchet's obstruction theorem as a known result. The proof is computer-assisted with exact arithmetic",
"Open: a proof without a computer, a distance bound for approximate graph states, the Gaussian rank of the three obstructions",
"Closest earlier result: arXiv:2510.05557, Theorems 5.12 and 5.13 (circle graph states arise from matching states). New: the converse for all pure Gaussian states, and SLOCC closure"],
[setup field])
json.dump(r,open(B+'out/summary.json','w'),indent=1)
print(len(r['title']))
import glob
for f in ['README.md','proof.md','log.md','sources.md','summary.json']:
    t=open(B+'out/'+f).read(); print(f,'semicolons',t.count(';'),[w for w in ('notes_plan.md','notes_statement.md','notes_literature.md','[setup file]','list_issues.py','notes_review.md') if w in t])
E
python3 -I /TOOLS/list_issues.py PC-14151 | head -5
grep -rn "user\|brief\|notes_plan\.md" out | cut -c1-160 | head; ls -laR out | grep -v "^d" | head -30; date -u

description:
Write remaining deliverables and run final checks on them
````

### TOOL RESULT  2026-12-25T02:51:48

````
OrderedDict({'C5': [45, 37, 3.48e-29], 'C6': [45, 39, 1.85e-29], 'C7': [45, 39, 7.11e-29], 'W4': [45, 44, 1.49e-29], 'prism': [45, 0, 9.39], 'W5': [45, 0, 9.4], 'BW3': [145, 0, 16.0], 'W7': [36, 0, 102.0]})
88
README.md semicolons 0 []
proof.md semicolons 0 []
log.md semicolons 0 []
sources.md semicolons 0 []
summary.json semicolons 0 []
0 issue(s) name PC-14151
out:
total 80
-rw-rw-r-- 1 user user  3569 Dec 25 02:51 README.md
-rw-rw-r-- 1 user user   722 Dec 25 02:49 check_output.txt
-rw-rw-r-- 1 user user  3692 Dec 25 02:51 log.md
-rw-rw-r-- 1 user user 19587 Dec 25 02:51 proof.md
-rw-rw-r-- 1 user user  3722 Dec 25 02:51 summary.json
-rw-rw-r-- 1 user user  4003 Dec 25 02:51 sources.md
-rw-rw-r-- 1 user user 23271 Dec 25 02:47 verify.py

out/runs:
total 372
-rw-rw-r-- 1 user user 337580 Dec 25 02:49 certificates.json
-rw-rw-r-- 1 user user    683 Dec 25 02:47 cross_check.txt
-rw-rw-r-- 1 user user  13280 Dec 25 02:46 fan_gram_numerical.json
-rw-rw-r-- 1 user user   5662 Dec 25 02:51 least_squares_summary.txt
-rw-rw-r-- 1 user user    319 Dec 25 02:47 sanity_obstructions.txt

out/src:
total 32
-rw-rw-r-- 1 user user 5494 Dec 25 02:46 cross_check.py
-rw-rw-r-- 1 user user 2156 Dec 25 02:51 enumerate_fan_numerical.py
-rw-rw-r-- 1 user user 2868 Dec 25 02:51 lm.py
-rw-rw-r-- 1 user user 4238 Dec 25 02:47 sanity_obstructions.py
Fri Dec 25 02:51:48 UTC 2026
````

### TOOL CALL Bash  2026-12-25T02:51:58

````
command:
cd /WORK; echo "- 02:52 UTC. ALL DELIVERABLES WRITTEN. Verdict [setup value], full solution." >> notes.md
python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['sources']))"
M=[agent-state path redacted]
cat > $M/pc-14151-status.md <<'E'
---
name: pc-14151-status
description: PC-14151 (projected Gaussian graph states) was settled on 2026-12-25, verdict [setup value] full solution
metadata:
  type: project
---

PC-14151 was answered NO with a full computer-assisted exact proof on 2026-12-25. Deliverables are in `out/`, working notes in `notes.md`.
**Why:** the stalled Groebner route on the fan was avoided by using the locally equivalent five-cycle gauge and a one-site extension that is linear.
**How to apply:** do not restart the search. Before release only repeat the prior-work search and the public issue check.
E
echo "- [PC-14151 status](pc-14151-status.md) — settled 2026-12-25, [setup value], do not restart" >> $M/MEMORY.md; ps -u $USER -o pid,args | grep -E "c5c|c5\.py|verify" | grep -v grep | head

description:
Record final status and confirm nothing is left running
````

### TOOL RESULT  2026-12-25T02:51:58

````
[setup value] full solution 5
````

## ASSISTANT  2026-12-25T02:52:00

Done.

## USER  2026-12-25T03:03:57

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T03:04:02

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; cat notes_review.md; python3 -I /TOOLS/list_issues.py PC-14151 | head -5

description:
Read the review and check public issues
````

### TOOL RESULT  2026-12-25T03:04:02

````
Fri Dec 25 03:04:02 UTC 2026
.:
total 120
drwxrwxr-x   7 user user  4096 Dec 25 03:03 .
drwxrwxr-x 521 user user 20480 Dec 25 03:01 ..
-rw-rw-r--   1 user user  7457 Dec 24 22:35 notes_statement.md
drwxrwxr-x   6 user user  4096 Dec 25 02:51 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
-rw-rw-r--   1 user user  2767 Dec 25 02:51 notes.md
drwxrwxr-x   4 user user  4096 Dec 25 02:51 out
-rw-rw-r--   1 user user  5645 Dec 24 22:35 notes_plan.md
-rw-rw-r--   1 user user  9602 Dec 24 23:44 notes_literature.md
-rw-rw-r--   1 user user  8037 Dec 25 03:03 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 25 02:42 runs
drwxrwxr-x   3 user user  4096 Dec 25 02:46 scripts

out:
total 80
drwxrwxr-x 4 user user  4096 Dec 25 02:51 .
drwxrwxr-x 7 user user  4096 Dec 25 03:03 ..
-rw-rw-r-- 1 user user  3569 Dec 25 02:51 README.md
-rw-rw-r-- 1 user user   722 Dec 25 02:49 check_output.txt
-rw-rw-r-- 1 user user  3692 Dec 25 02:51 log.md
-rw-rw-r-- 1 user user 19587 Dec 25 02:51 proof.md
-rw-rw-r-- 1 user user  3722 Dec 25 02:51 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 02:51 runs
-rw-rw-r-- 1 user user  4003 Dec 25 02:51 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 02:51 src
-rw-rw-r-- 1 user user 23271 Dec 25 02:47 verify.py
  61 1381 8037 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2510.05557, Section 2.3 and Theorems 5.12 and 5.13 (every circle graph state is the projection of a matching state. The converse appears only as the remark in Section 3 that other graph states "might necessarily contain non-Gaussianity")
[setup line removed]

# Review report for PC-14151

## Does it settle the whole question?

The question has one part: "Can the resulting n-qubit state be a graph state whose graph is outside the circle class?"

- Settled. Main theorem of proof.md: if P psi is proportional to |G> for a pure Gaussian psi, then G is a circle graph. The answer is NO.
- Nothing was narrowed. The theorem holds for every n, for every pure Gaussian state with nonzero projection (the proof works for every complex antisymmetric matrix A), for the stated operators D_j, X, Y, Z, and for exact graph states up to a scalar.
- The conventions agree with arXiv:2510.05557, Section 2.1 (I compared the operator table).
- "Full solution" is the right claim type. The proof depends on a computer calculation in exact arithmetic and on Bouchet's theorem. Both are stated openly.

## What I checked and how

### Proof, line by line
- Lemma 1 and Proposition 2 (dictionary). Correct. My own Fock-space code (ref/fock.py, Jordan-Wigner, 1 to 3 sites, random complex A) gives the amplitude Pf(A[S]) on the string S with error below 1e-14, Z and D with the right signs, XY = iZ on D = +1.
- Proposition 3 (vertex-minor closure). Correct. I tested the operator U on a random 5-vertex graph for every vertex. The overlap with |G*v> is 1 up to 2e-16.
- Formulas (T2), (T3), (T4). My numerical test on random blocks gives errors below 1e-14.
- Section 3 (five-cycle). I redid the gauge choice, the triples, the quadruple count (the three cycle traces sum to 8) and the eight families A1, A2a, A2b, B1, B2a, B2b, Z1, Z2 by hand. Al
[... 6014 more characters cut ...]
````

## ASSISTANT  2026-12-25T03:04:09

The review finds no fatal problem and lists six fixable points. I'll start with Bouchet's original paper, since it needs opening, and count the fibres behind 97 versus 57 at the same time.

### TOOL CALL Bash  2026-12-25T03:04:12

````
command:
cd /WORK; mkdir -p dl/bouchet; cd dl/bouchet; UA='Mozilla/5.0 (compatible; generic-research-client)'
i=0; for u in 'https://doi.org/10.1006/jctb.1994.1008' 'https://www.sciencedirect.com/science/article/pii/S0095895684710084' 'https://www.sciencedirect.com/science/article/pii/S0095895684710084/pdf' 'https://api.crossref.org/works/10.1006/jctb.1994.1008' 'https://core.ac.uk/search?q=%22Circle%20graph%20obstructions%22'; do i=$((i+1)); curl -sL -m 25 -A "$UA" -o f$i -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" "$u" & done; wait; file f*; grep -o '"title":\["[^]]*\]\|"page":"[^"]*"\|"volume":"[^"]*"' f4 | head

description:
Try to open Bouchet's original paper
````

### TOOL CALL WebSearch  2026-12-25T03:04:13

````
query:
Bouchet "Circle graph obstructions" Journal of Combinatorial Theory Series B 60 1994 107-144 pdf W5 W7 BW3 vertex-minor

mode:
standard
````

### TOOL RESULT  2026-12-25T03:04:14

````
403 text/html; charset=UTF-8 1209260 https://www.sciencedirect.com/science/article/pii/S0095895684710084/pdf
403 text/html; charset=UTF-8 1209243 https://www.sciencedirect.com/science/article/pii/S0095895684710084
403 text/html; charset=UTF-8 5240 https://core.ac.uk/search?q=%22Circle%20graph%20obstructions%22
200 application/json 2378 https://api.crossref.org/works/10.1006/jctb.1994.1008
200 text/html;charset=UTF-8 2640 https://linkinghub.elsevier.com/retrieve/pii/S0095895684710082
[1]   Done                    curl -sL -m 25 -A "$UA" -o f$i -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" "$u"
[2]   Done                    curl -sL -m 25 -A "$UA" -o f$i -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" "$u"
[3]   Done                    curl -sL -m 25 -A "$UA" -o f$i -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" "$u"
[4]-  Done                    curl -sL -m 25 -A "$UA" -o f$i -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" "$u"
[5]+  Done                    curl -sL -m 25 -A "$UA" -o f$i -w "%{http_code} %{content_type} %{size_download} %{url_effective}\n" "$u"
f1: HTML document, ASCII text
f2: HTML document, ASCII text, with very long lines (64840)
f3: HTML document, ASCII text, with very long lines (64840)
f4: JSON data
f5: HTML document, ASCII text, with very long lines (5240), with no line terminators
"page":"107-144"
"title":["Circle Graph Obstructions"]
"volume":"60"
````

### TOOL CALL WebSearch  2026-12-25T03:04:14

````
query:
circle graph obstructions Bouchet theorem W_5, W_7, BW_3 "BW_3" bipartite wheel definition cube minus a vertex Fano fundamental graph vertex-minor arXiv

mode:
standard
````

### TOOL CALL Bash  2026-12-25T03:04:16

````
command:
cd /WORK; sed -n '/ok\[2\] = /p;/^def dump/p;/os.path.join(save/p' out/verify.py; grep -n "grams" out/src/cross_check.py; P="python3 -I /TOOLS/read_paper.py"; $P 1703.05960 --grep "BW_{3}\|Figure 1\|Fano" | cut -c1-500 | head -14; $P 1703.05960 --grep "Circle graph obstructions\|Bouchet, A\|A. Bouchet" | cut -c1-300 | head

description:
Locate code to edit and BW3 text in the citing paper
````

### TOOL RESULT  2026-12-25T03:04:19

````
Web search results for query: "Bouchet "Circle graph obstructions" Journal of Combinatorial Theory Series B 60 1994 107-144 pdf W5 W7 BW3 vertex-minor"

Links: [{"title":"Circle Graph Obstructions","url":"https://uwspace.uwaterloo.ca/handle/10012/12309"},{"title":"www.birs.ca","url":"https://www.birs.ca/workshops/2017/17w5154/files/Oum.pdf"},{"title":"kaist.ac.kr","url":"https://mathsci.kaist.ac.kr/~sangil/pdf/2007circle.pdf"},{"title":"plg.uwaterloo.ca","url":"https://plg.uwaterloo.ca/~e45lee/publication/thesis/thesis.pdf"},{"title":"documentserver.uhasselt.be","url":"https://documentserver.uhasselt.be/bitstream/1942/22736/1/1504.04299v4.pdf"},{"title":"Circle Graph Obstructions","url":"https://libuwspaceprd02.uwaterloo.ca/handle/10012/12309"},{"title":"Circle Graph Obstructions","url":"https://plg.uwaterloo.ca/~e45lee/publication/thesis/"},{"title":"A Characterization of Circle Graphs in Terms of Multimatroid Representations","url":"https://arxiv.org/pdf/1703.05960"},{"title":"Isotropic matroids II: Circle graphs","url":"https://ar5iv.arxiv.org/html/1504.04299"},{"title":"Isotropic matroids II: Circle graphs","url":"https://arxiv.org/pdf/1504.04299"}]

I didn't find the 1994 JCTB paper itself, but several results describe the theorem and its excluded graphs.

- **Theorem:** Geelen and Oum's paper on pivot-minors states Bouchet's result as a characterization of circle graphs by excluded vertex-minors, and the Brijder–Traldi paper gives the same statement in its own words (Theorem 1.1 (Bouchet). A graph is a circle graph if and only it has no vertex-minor that is isomorphic to W5, W7, or BW3.).
- **Discrepancy:** A second version of Geelen and Oum's paper lists the third excluded graph as F7 instead of BW3 (A graph is a circle graph if and only it has no vertex-minor that is isomorphic to W5, F7, or W7.). Brijder and Traldi's paper also uses BW3, so BW3 is the more common naming.
- **Original publication date:** Lee's master's thesis says Bouchet's proof was first published in 1991, which doesn't match the 1994 JCTB citation. The 1994 volume may be a later publication of the same result, so check the citation before relying on it.
- **Accessible sources:** Lee's 2017 Waterloo thesis gives a self-contained proof of the theorem using signed graphs. Geelen and Oum's paper is a freely available PDF that derives a corollary about pivot-minors.


````

### TOOL RESULT  2026-12-25T03:04:20

````
Web search results for query: "circle graph obstructions Bouchet theorem W_5, W_7, BW_3 "BW_3" bipartite wheel definition cube minus a vertex Fano fundamental graph vertex-minor arXiv"

Links: [{"title":"kaist.ac.kr","url":"https://mathsci.kaist.ac.kr/~sangil/pdf/2007circle.pdf"},{"title":"www.birs.ca","url":"https://www.birs.ca/workshops/2017/17w5154/files/Oum.pdf"},{"title":"plg.uwaterloo.ca","url":"https://plg.uwaterloo.ca/~e45lee/publication/thesis/thesis.pdf"},{"title":"A Characterization of Circle Graphs in Terms of Multimatroid Representations","url":"https://arxiv.org/pdf/1703.05960"},{"title":"Isotropic matroids II: Circle graphs","url":"https://ar5iv.arxiv.org/html/1504.04299"},{"title":"documentserver.uhasselt.be","url":"https://documentserver.uhasselt.be/bitstream/1942/22736/1/1504.04299v4.pdf"},{"title":"mathsci.kaist.ac.kr","url":"https://mathsci.kaist.ac.kr/~sangil/pdf/2009princeton.pdf"},{"title":"Isotropic matroids III: Connectivity","url":"https://arxiv.org/pdf/1602.03899"},{"title":"Isotropic matroids II: Circle graphs","url":"https://arxiv.org/pdf/1504.04299"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2512.23492v1"}]

The search confirms Bouchet's circle graph theorem, but the sources disagree on one of the three obstructions, and none of them gives a "cube minus a vertex" definition of BW_3.

- **The theorem:** A graph is a circle graph if and only if it has no vertex-minor isomorphic to W_5, W_7, or BW_3. Oum's slides and the Isotropic matroids II paper state this version, with BW_3 as the third obstruction (A graph is a circle graph if and only it has no vertex-minor that is isomorphic to W5, W7, or BW3.; Bouchet's circle graph obstructions: W5, BW3 and W7.).
- **The Fano discrepancy:** The Geelen–Oum paper on pivot-minors gives the third obstruction as F_7, the Fano graph, not BW_3 (A graph is a circle graph if and only it has no vertex-minor that is isomorphic to W5, F7, or W7.). Their 2009 talk slides list W_5, W_7 and BW_3 as well. Since the search results don't settle which version is standard, check the original Bouchet paper or the published Geelen–Oum version before relying on either.
- **BW_3 and the Fano matroid:** In the multimatroid paper, the Fano matroid appears in the proof that BW_3 cannot be sheltered by an F-representable matroid. Its restriction of a transversal of the isotropic system of BW_3 gives the Fano matroid F_7. This ties BW_3 to F_7 in the proof, but it does not define BW_3.
- **Structure of BW_3:** The sources only note that BW_3 has vertices of degree 2, and that it is not locally equivalent to a graph with either a vertex of degree ≤ 1 or adjacent vertices of degree 2. The results do not describe it as a cube minus a vertex, so that description is unverified here.


````

### TOOL RESULT  2026-12-25T03:04:21

````
def dump(A): return [[str(x.r) + ',' + str(x.i) for x in r] for r in A]
    ok[2] = tid and len(cases) == 64 and len(L) == 97 and all(is_solution(A, C5, 5) for A in L)
        with open(os.path.join(save, 'certificates.json'), 'w') as f: json.dump(data, f, separators=(',', ':'))
77:    grams = set(); err = 0
87:        grams.add(tuple((round(z.real), round(z.imag)) for z in gr))
89:    good = grams == ref; ok &= good
90:    print('fan Gram matrices from the 97 solutions:', len(grams), ' numerical enumeration:', len(ref), ' equal sets:', good, ' rounding error %.1e' % err)
````

### TOOL CALL Bash  2026-12-25T03:04:29

````
command:
cd /WORK; mkdir -p dl/lee dl/oum; UA='Mozilla/5.0 (compatible; generic-research-client)'
curl -sL -m 60 -A "$UA" -o dl/lee/a.pdf https://plg.uwaterloo.ca/~e45lee/publication/thesis/thesis.pdf & curl -sL -m 60 -A "$UA" -o dl/oum/a.pdf https://mathsci.kaist.ac.kr/~sangil/pdf/2007circle.pdf & wait
file dl/lee/a.pdf dl/oum/a.pdf; which pdftotext gs qpdf; cat > scripts/pdftext.py <<'E'
# crude text extraction: inflate streams, decode TJ/Tj strings
import re,sys,zlib
d=open(sys.argv[1],'rb').read(); n=0
for m in re.finditer(rb'stream\r?\n',d):
    e=d.find(b'endstream',m.end())
    try: s=zlib.decompress(d[m.end():e])
    except Exception:
        try: s=zlib.decompressobj().decompress(d[m.end():e])
        except Exception: continue
    if b'TJ' not in s and b'Tj' not in s: continue
    n+=1; out=[]
    for l in re.finditer(rb'\[((?:[^\[\]\\]|\\.)*)\]\s*TJ|(T[dD\*])',s):
        if l.group(2): out.append(' '); continue
        t=''
        for p in re.finditer(rb'\(((?:[^()\\]|\\.)*)\)|(-?\d+\.?\d*)',l.group(1)):
            if p.group(1) is not None: t+=p.group(1).decode('latin1')
            elif float(p.group(2))<-200: t+=' '
        out.append(t)
    print('=== stream',n); print(re.sub(' +',' ',''.join(out)))
E
for k in lee oum; do python3 -I scripts/pdftext.py dl/$k/a.pdf > dl/$k/a.txt; wc dl/$k/a.txt; grep -n -o -i ".\{120\}\(BW\|obstruction\|excluded vertex\).\{160\}" dl/$k/a.txt | head -14; done

description:
Download two open sources and search them for BW3
````

### TOOL CALL Bash  2026-12-25T03:04:30

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 1504.04299 --grep "BW" | cut -c1-600 | head -24; $P 1703.05960 --grep "BW\|Bouchet" | cut -c1-300 | head -14

description:
Search Isotropic matroids II for the BW3 structure
````

### TOOL RESULT  2026-12-25T03:04:32

````
[1]-  Done                    curl -sL -m 60 -A "$UA" -o dl/lee/a.pdf https://plg.uwaterloo.ca/~e45lee/publication/thesis/thesis.pdf
[2]+  Done                    curl -sL -m 60 -A "$UA" -o dl/oum/a.pdf https://mathsci.kaist.ac.kr/~sangil/pdf/2007circle.pdf
dl/lee/a.pdf: HTML document, ASCII text
dl/oum/a.pdf: PDF document, version 1.4, 6 pages
/usr/bin/gs
0 0 0 dl/lee/a.txt
   28  4768 22824 dl/oum/a.txt
2: class of circle graphs is closed under pivot- minors. We determine the pivot-minor-minimal non-circle-graphs; there 15 obstructions. These obstructions are found, by computer search, as a corollary to Bouchet's characterization of circle graphs under local complementation. Our characteriza
2:cle graph if and only it has no vertex-minor that is isomorphic to W 5 , F 7 , or W 7 . Figure 1. W 5 , W 7 , and F 7 : Excluded vertex-minors for circle graphs. As a corollary to Bouchet's theorem we prove the following result. Theorem 1.2. A graph is a circle graph if and only it has no pivot
4:luded pivot-minors for circle graphs Theorem 1.3. Let G be a class of simple graphs closed under vertex- minors. If the excluded vertex-minors for G each have at most k ver- tices, then the excluded pivot-minors for G each have at most 2 k \000 1 vertices. The bounds in Theorem 1.3 are not tigh
4:enough to be of practical use in proving Theorem 1.2. We show that the excluded pivot-minors can be determined from the excluded vertex-minors by a simple in- ductive search. Before we discuss this method further, we will brie\015y discuss the motivation. graphs of planar graphs. It is then str
````

### TOOL RESULT  2026-12-25T03:04:34

````
98: Figure 2: Bouchet’s circle graph obstructions: $W_{5}$, $BW_{3}$ and $W_{7}$.
  190: only if, the isotropic matroids of $W_{5}$, $BW_{3}$ and $W_{7}$ are not
  195: isotropic matroids of $W_{5}$, $BW_{3}$ and $W_{7}$. Formulating and verifying
  293: obstructions of Bouchet’s theorem: condition 1 excludes $BW_{3}$, condition 2
  301: Figure 3: $BW_{3}$ and $BW_{4}$.
 1230: that no isotropic minor of $M[IAS(G)]$ is isomorphic to $M[IAS(BW_{3})]$,
 1283: any transverse circuit of size $\leq 3$. $BW_{3}$ does have transverse
 1288: 3-circuits of $BW_{3}$, though, and clearly their union is a transversal.
 1523: As discussed in the introduction, we deduce circle graph characterizations from Bouchet’s theorem and the observations of Sections 5 and 6 by combining conditions that exclude $W_{5}$, $BW_{3}$ and $W_{7}$ as vertex-minors, and do not exclude any circle graph. For instance, Corollary 41 and Theorem 
 1527: Properties of $BW_{3}$: It has some non-cographic transverse matroids, and it is not locally equivalent to a graph with either a vertex of degree $\leq 1$ or adjacent vertices of degree 2.
 1688: It is important to realize that although $BW_{3}$ is the only one of Bouchet’s circle graph obstructions with non-cographic transverse matroids, condition 3 of Theorem 50 does not imply that a bipartite non-circle graph must have $BW_{3}$ as a vertex-minor. For instance, a computer search using Sage
 1690: Figure 14: $BW_{4}$ and $K_{3,3}$.
 1696: Let $G$ be a bipartite simple graph. Then $G$ is a circle graph if and only if neither $BW_{3}$ nor $BW_{4}$ is a vertex-minor.
 1700: Of course, if $BW_{3}$ or $BW_{4}$ is a vertex-minor then $G$ is not a circle graph.
 1715: $BW_{3}$ or $BW_{4}$ as a vertex-minor. $BW_{3}$ is a fundamental graph of
 1716: $F_{7}$, and $BW_{4}$ is a fundamental graph of $M(K_{3,3})$. For $K_{5}$,
 1719: $\phi_{8}$, $\phi_{9}$, $\phi_{10}\}$ and $M(K_{5})$.) Clearly $BW_{3}$ is a
 1732: $G-v\,$, so applying the inductive hypothesis to $G-v$ implies that $BW_{3}$
 1733: or $BW_{4}$ is a vertex-minor of $G$. If $m=\chi_{G}(v)\in\chi_{G}(V_{2})$ is
 1740: matroid of $G^{vw}-v$, the inductive hypothesis implies that $BW_{3}$ or
 1741: $BW_{4}$ is a vertex-minor of $G^{vw}$, and hence of $G$.
````

### TOOL CALL Bash  2026-12-25T03:04:40

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 1504.04299 | head -8 | cut -c1-300; $P 1504.04299 --lines 84-98 | cut -c1-900; $P 1504.04299 --lines 296-316 | cut -c1-900; $P 1504.04299 --lines 1713-1719 | cut -c1-600
gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=png16m -r80 -dFirstPage=2 -dLastPage=2 -sOutputFile=dl/oum/p2.png dl/oum/a.pdf; head -c 300 dl/lee/a.pdf; for u in 'https://uwspace.uwaterloo.ca/handle/10012/12309'; do curl -sL -m 30 -A 'Mozilla/5.0 (compatible; generic-research-client)' "$u" -o dl/lee/h.html -w "\n%{http_code} %{size_download}\n"; grep -o 'href="[^"]*bitstream[^"]*"' dl/lee/h.html | head -3; done

description:
Read BW3 definitions and render the figure page
````

### TOOL RESULT  2026-12-25T03:04:42

````
cache file: /PAPERS/1504.04299.txt (2069 lines)
# Isotropic matroids II: Circle graphs

arXiv:1504.04299 (fetched 2026-12-25)

## Abstract

We present several characterizations of circle graphs, which follow from Bouchet's circle graph obstructions theorem.
   84: $U_{2,4}$ is not a minor, a binary matroid is regular iff neither $F_{7}$ nor
   85: $F_{7}^{\ast}$ is a minor, and a regular matroid is graphic iff neither
   86: $M^{\ast}(K_{5})$ nor $M^{\ast}(K_{3,3})$ is a minor. But Bouchet’s theorem
   87: involves induced subgraphs rather than matroid minors, and including local
   88: equivalence makes Bouchet’s theorem seem more complicated than the classic
   89: matroid results. The present paper was initially motivated by a couple of
   90: questions suggested by this resemblance: Can Bouchet’s theorem be rephrased to
   91: characterize circle graphs using matroids? If so, is it possible to state such a characterization
   92: without mentioning local equivalence? It turns out that both answers are
   93: “yes”; we present several such
   94: characterizations below. In the process of explaining them we also obtain
   95: other circle graph characterizations, some of which involve local equivalence
   96: and do not explicitly mention matroids.
   97: 
   98: Figure 2: Bouchet’s circle graph obstructions: $W_{5}$, $BW_{3}$ and $W_{7}$.
  296: it is not hard to see that an isotropic matroid has a transverse circuit of
  297: size $\leq 3$ if and only if it has a loop or a pair of intersecting
  298: 3-circuits. Details of the argument appear in the proof of Corollary
  299: 41 .
  300: 
  301: Figure 3: $BW_{3}$ and $BW_{4}$.
  302: 
  303: Condition 1 is of particular interest for several reasons. One reason is
  304: simply that the cographic property is more familiar than the small-circuit
  305: properties mentioned in conditions 2 and 3. Another reason is that it is
  306: possible to explicitly construct the graphs whose cocycle matroids are the
  307: transverse matroids of a circle graph; see Section 4 for details. Yet another
  308: reason is that, as we show in Section 8 , condition 1 suffices to characterize a special type of circle graph.
  309: 
  310: ###### Theorem 11 .
  311: 
  312: Let $G$ be a simple graph that is locally equivalent to a
  313: bipartite graph. Then any one of the following properties implies the others.
  314: 
  315: 1.
  316: 
 1713: so they are certainly locally equivalent; hence it suffices to verify that one
 1714: fundamental graph of each of $F_{7}$, $M(K_{3,3})$, and $M(K_{5})$ has
 1715: $BW_{3}$ or $BW_{4}$ as a vertex-minor. $BW_{3}$ is a fundamental graph of
 1716: $F_{7}$, and $BW_{4}$ is a fundamental graph of $M(K_{3,3})$. For $K_{5}$,
 1717: consider the fundamental graph pictured on the left in Figure 15 .
 1718: (The labels indicate an isomorphism between the transverse matroid $\{\phi_{1}$, $\chi_{2}$, $\chi_{3}$, $\chi_{4}$, $\chi_{5}$, $\chi_{6}$, $\chi_{7}$,
 1719: $\phi_{8}$, $\phi_{9}$, $\phi_{10}\}$ and $M(K_{5})$.) Clearly $BW_{3}$ is a
<!DOCTYPE HTML PUBLIC "-//IETF//DTD HTML 2.0//EN">
<html><head>
<title>404 Not Found</title>
</head><body>
<h1>Not Found</h1>
<p>The requested URL was not found on this server.</p>
</body></html>

200 7626
````

### TOOL CALL Read  2026-12-25T03:04:44

````
file_path:
/WORK/dl/oum/p2.png
````

### TOOL RESULT  2026-12-25T03:04:44

````
[image]
````

### TOOL CALL Bash  2026-12-25T03:04:48

````
command:
cd /WORK; python3 -I scripts/pdftext.py dl/oum/a.pdf | grep -n -o -i ".\{0,200\}\(Fano\|Bouchet \[\|local complement\).\{0,250\}" | head -8; grep -o '"DOI":"[^"]*"\|"issued":{[^}]*}\|"container-title":\[[^]]*\]' dl/bouchet/f4 | head -5; mkdir -p dl/fig; curl -sL -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/fig/iso2.pdf 'https://documentserver.uhasselt.be/bitstream/1942/22736/1/1504.04299v4.pdf' -w '%{http_code}\n'; file dl/fig/iso2.pdf; gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=png16m -r70 -dFirstPage=2 -dLastPage=5 -sOutputFile=dl/fig/p%d.png dl/fig/iso2.pdf; for i in 1 2 3 4; do gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -dFirstPage=$((i+1)) -dLastPage=$((i+1)) -sOutputFile=- dl/fig/iso2.pdf | grep -n "Figure [123]" | sed "s/^/page $((i+1)): /"; done

description:
Extract the definitions and render figures showing BW3
````

### TOOL RESULT  2026-12-25T03:04:50

````
2:s. We determine the pivot-minor-minimal non-circle-graphs; there 15 obstructions. These obstructions are found, by computer search, as a corollary to Bouchet's characterization of circle graphs under local complementation. Our characterization generalizes Kuratowski's Theorem. 1. Introduction The class of circle graphs is closed with respect to vertex-minors and hence also pivot-minors. \050De\014nitions are postponed until Section 2.\051 graphs W 5 , F 7 , and 
12:ere a uv = 1 when uv 2 E , a uv = \000 1 when vu 2 E , and a uv = 0 oth- erwise. A simple graph G is PU-orientable if it admits an orientation whose signed adjacency matrix is principally unimodular. Local complementation and vertex-minors. Let v be a vertex of a simple graph G . The graph G \003 v is the simple graph obtained from G by applying local complementation at v ; that is, if u and w are distinct neighbours of v in G , then uw is an edge in exactly one
12: of G and G \003 v . If G 0 can be obtained by a sequence of local complementations from G , then we say that G and G 0 are locally equivalent . A vertex-minor of G is an induced subgraph of any graph that is locally equivalent to G . \050An induced subgraph is one that is obtained by vertex deletion.\051 Pivot-minors. Let uv
18:1, but eulerian delta-matroids arise more naturally in relation matroids is minor-closed. The class of eulerian delta-matroids is also minor-closed, because the class of circle graphs is closed under local complementation. If v 2 X , then it is straightforward to prove that DM\050 A \050 G;X \051\051\001 f v g = DM\050 A \050 G \003 v;X \001 N G \050 v \051\051 : Similarly, if uv 2 E and u;v 62 X , then DM\050 A \050 G;X \051\051\001 f u;v g = DM\050 A \050 G \0
"DOI":"10.1006\/jctb.1994.1008"
"container-title":["Journal of Combinatorial Theory, Series B"]
"issued":{"date-parts":[[1994,1]]}
503
dl/fig/iso2.pdf: HTML document, ASCII text
Error: /syntaxerror in /----nostringval----
Operand stack:

Execution stack:
   %interp_exit   .runexec2   --nostringval--   --nostringval--   --nostringval--   2   %stopped_push   --nostringval--   --nostringval--   --nostringval--   false   1   %stopped_push   1990   1   3   %oparray_pop   1989   1   3   %oparray_pop   1977   1   3   %oparray_pop   1833   1   3   %oparray_pop   --nostringval--   %errorexec_pop   .runexec2   --nostringval--   --nostringval--   --nostringval--   2   %stopped_push
Dictionary stack:
   --dict:767/1123(ro)(G)--   --dict:0/20(G)--   --dict:75/200(L)--
Current allocation mode is local
GPL Ghostscript 9.55.0: Unrecoverable error, exit code 1
GPL Ghostscript 9.55.0: Unrecoverable error, exit code 1
GPL Ghostscript 9.55.0: Unrecoverable error, exit code 1
GPL Ghostscript 9.55.0: Unrecoverable error, exit code 1
GPL Ghostscript 9.55.0: Unrecoverable error, exit code 1
````

### TOOL CALL Bash  2026-12-25T03:04:54

````
command:
cd /WORK; gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=png16m -r80 -dFirstPage=1 -dLastPage=1 -sOutputFile=dl/oum/p1.png dl/oum/a.pdf; ls -la dl/oum

description:
Render the page with the obstruction figure
````

### TOOL RESULT  2026-12-25T03:04:54

````
total 280
drwxrwxr-x  2 user user   4096 Dec 25 03:04 .
drwxrwxr-x 10 user user   4096 Dec 25 03:04 ..
-rw-rw-r--  1 user user 199143 Dec 25 03:04 a.pdf
-rw-rw-r--  1 user user  22824 Dec 25 03:04 a.txt
-rw-rw-r--  1 user user  21798 Dec 25 03:04 p1.png
-rw-rw-r--  1 user user  27490 Dec 25 03:04 p2.png
````

### TOOL CALL Read  2026-12-25T03:04:55

````
file_path:
/WORK/dl/oum/p1.png
````

### TOOL RESULT  2026-12-25T03:04:55

````
[image]
````

### TOOL CALL Bash  2026-12-25T03:05:32

````
command:
cd /WORK; cat >> notes.md <<'E'
## Revision (notes_review.md, 2026-12-25 03:04 UTC)
- Bouchet 1994 itself is behind a bot check (403). Opened Geelen-Oum 2007 PDF: Theorem 1.1 and Figure 1 show BW3 (called F7 there) = hexagon + centre joined to alternate vertices. Also 1504.04299 line 1715: BW3 is a fundamental graph of the Fano matroid.
- Doing: makedirs, gauge invariants (exact) in claim 2, 4, 5, numerical extension enumeration in out/src, text fixes.
E
cp out/verify.py scripts/verify_before_revision.py
python3 -I - <<'E'
p='/WORK/out/verify.py'
s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
rep('''# ---------------------------------------------------------------- the dictionary, exactly''','''def gauge_invariants(A):
    """exact traces of q_ij q_jk ... along all 4-cycles and 5-cycles of sites. They do not change under q_ij -> g_i q_ij g_j^(-1)."""
    n = len(A)//2
    q = {(i, j): [[A[2*i + r][2*j + 1], -A[2*i + r][2*j]] for r in (0, 1)] for i in range(n) for j in range(n) if i != j}
    mul = lambda X, Y: [[X[r][0]*Y[0][c] + X[r][1]*Y[1][c] for c in (0, 1)] for r in (0, 1)]
    out = []
    for k in (4, 5):
        for T in itertools.combinations(range(n), k):
            for p in itertools.permutations(T[1:]):
                if p[0] > p[-1]: continue
                c = (T[0],) + p; M = q[c[0], c[1]]
                for a, b in zip(c[1:], c[2:] + c[:1]): M = mul(M, q[a, b])
                out.append(M[0][0] + M[1][1])
    return tuple(out)
def inequivalent(L): return len({gauge_invariants(A) for A in L}) == len(L)

# ---------------------------------------------------------------- the dictionary, exactly''')
rep("    ok[2] = tid and","    ineq = inequivalent(L)\n    ok[2] = tid and ineq and")
rep("%d solutions, all over Q(i), all verified' % (tid, len(cases), len(L))","%d solutions, all over Q(i), all verified, pairwise gauge-inequivalent %s' % (tid, len(cases), len(L), ineq)")
rep("good &= all(is_solution(B, E2, n2) for B in out)","good &= all(is_solution(B, E2, n2) for B in out) and inequivalent(out)")
rep("msg.append('%d solutions on %d sites'","msg.append('%d pairwise gauge-inequivalent solutions on %d sites'")
rep("    if save:\n","    if save:\n        os.makedirs(save, exist_ok=True)\n")
rep("Run: python3 -I verify.py [--save DIR]","Run: python3 -I verify.py [--save DIR]    (DIR is created if it does not exist)")
open(p,'w').write(s)
p='/WORK/out/src/cross_check.py'
s=open(p).read()
rep("grams = set(); err = 0","grams = collections.Counter(); err = 0")
rep("grams.add(tuple((round(z.real), round(z.imag)) for z in gr))","grams[tuple((round(z.real), round(z.imag)) for z in gr)] += 1")
rep("good = grams == ref","good = set(grams) == ref")
rep("' rounding error %.1e' % err)","' rounding error %.1e' % err)\n    print('number of solutions per Gram matrix (value: how often):', dict(collections.Counter(grams.values())))")
rep('"""Cross-check of runs','"""This program checks solutions and certificates. It does not check that the lists of solutions are complete.\nCross-check of runs')
open(p,'w').write(s)
E
cat > out/src/enumerate_extensions_numerical.py <<'E'
"""Numerical evidence (not part of the proof) that the lists of 129 and 65 extensions are complete.
For each stored parent matrix A, random starts for the two new rows x, y and Levenberg-Marquardt steps solve all conditions
Pf(B[S+v]) = (-1)^e(S+v). Converged runs are sorted by the gauge-invariant matrix W = x^T y - y^T x and compared with the stored list.
Usage: python3 -I enumerate_extensions_numerical.py ../runs/certificates.json STARTS PROCESSES"""
import sys, json, itertools
import numpy as np
from multiprocessing import Pool
C5 = {(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)}
def val(s):
    r, i = s.split(','); f = lambda t: float(t.split('/')[0])/float((t + '/1').split('/')[1]); return complex(f(r), f(i))
def pf(M):
    n = len(M)
    if n == 0: return 1
    M = M.copy(); r = 1
    for k in range(0, n, 2):
        j = k + 1 + int(np.argmax(abs(M[k, k + 1:])))
        if abs(M[k, j]) < 1e-12: return 0
        if j != k + 1: M[[j, k + 1]] = M[[k + 1, j]]; M[:, [j, k + 1]] = M[:, [k + 1, j]]; r = -r
        r *= M[k, k + 1]; u, v = M[k, k + 2:]/M[k, k + 1], M[k + 1, k + 2:]
        M[k + 2:, k + 2:] -= np.outer(u, v) - np.outer(v, u)
    return r
def task(a):
    A, E, nb, starts, seed = a; N = len(A); n = N//2; pr = list(itertools.combinations(range(N), 2)); ix = {p: i for i, p in enumerate(pr)}
    I, J = np.array(pr).T; R, c = [], []
    for k in range(1, n + 1):
        for S in itertools.combinations(range(n), k):
            ms = [m for s in S for m in (2*s, 2*s + 1)]; row = np.zeros(len(pr), complex)
            for p, q in itertools.combinations(range(len(ms)), 2):
                rest = [m for t, m in enumerate(ms) if t not in (p, q)]; row[ix[ms[p], ms[q]]] = (-1)**(q - p + 1)*pf(A[np.ix_(rest, rest)])
            e = (-1)**sum(t in E for t in itertools.combinations(S, 2)); R.append(row); c.append(e*(-1)**len(set(S) & set(nb)) - e)
    R, c = np.array(R), np.array(c, complex); rng = np.random.default_rng(seed); found = []; conv = 0
    def res(x, y): return R@(x[I]*y[J] - y[I]*x[J]) + c
    for _ in range(starts):
        x, y = (rng.normal(size=(2, N)) + 1j*rng.normal(size=(2, N)))*rng.choice([.4, .7, 1.2]); mu = 1.; f = res(x, y); cost = np.vdot(f, f).real
        for _ in range(400):
            D = np.zeros((len(pr), 2*N), complex); t = np.arange(len(pr))
            D[t, I] += y[J]; D[t, N + J] += x[I]; D[t, N + I] -= x[J]; D[t, J] -= y[I]
            K = R@D; d = np.linalg.solve(K.conj().T@K + mu*np.eye(2*N), K.conj().T@f); x2, y2 = x - d[:N], y - d[N:]; f2 = res(x2, y2); c2 = np.vdot(f2, f2).real
            if c2 < cost: x, y, f, cost = x2, y2, f2, c2; mu = max(mu/3, 1e-13)
            else: mu *= 4
            if cost < 1e-24 or mu > 1e10: break
        if cost < 1e-20:
            conv += 1; W = x[I]*y[J] - y[I]*x[J]
            if not any(abs(W - V).max() < 1e-5 for V in found): found.append(W)
    return conv, found
if __name__ == '__main__':
    data = json.load(open(sys.argv[1])); starts, procs = int(sys.argv[2]), int(sys.argv[3]); ok = True
    M = lambda k: [np.array([[val(x) for x in r] for r in A]) for A in data[k]]
    P5, P6, P7 = M('C5'), M('C5+(0, 1)'), M('C5+(0, 1)+(0, 1, 2)'); E6 = C5 | {(0, 5), (1, 5)}
    with Pool(procs) as pool:
        for name, par, ch, E, nb in (('six sites', P5, P6, C5, (0, 1)), ('seven sites', P6, P7, E6, (0, 1, 2))):
            out = pool.map(task, [(A, E, nb, starts, 1000 + i) for i, A in enumerate(par)], chunksize=1)
            N = len(par[0]); I, J = np.array(list(itertools.combinations(range(N), 2))).T; same = True; tot = 0
            for A, (cv, found) in zip(par, out):
                ref = [B[N][I]*B[N + 1][J] - B[N + 1][I]*B[N][J] for B in ch if abs(B[:N, :N] - A).max() < 1e-12]; tot += len(ref)
                near = lambda V, L: any(abs(V - W).max() < 1e-5 for W in L)
                same &= len(ref) == len(found) and all(near(V, ref) for V in found) and all(near(V, found) for V in ref)
            ok &= same and tot == len(ch)
            print(name, ':', len(par), 'parents,', starts*len(par), 'runs,', sum(o[0] for o in out), 'converged,', sum(len(o[1]) for o in out),
                  'different W found, stored list has', len(ch), ', equal sets for every parent:', same, flush=True)
    sys.exit(0 if ok else 1)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
rm -rf /tmp/pc14151_save
(cd out && python3 -I verify.py --save /tmp/pc14151_save/new > ../runs/verify_new.txt 2> ../runs/verify_new.err; echo "verify exit $?" >> ../runs/verify_new.err) &
(python3 -I out/src/cross_check.py out/runs/certificates.json out/runs/fan_gram_numerical.json > out/runs/cross_check.txt; echo cross $?) &
(timeout 150 python3 -I out/src/enumerate_extensions_numerical.py out/runs/certificates.json 60 25 > out/runs/enumerate_extensions.txt 2>&1; echo enum $?) &
wait; cat runs/verify_new.txt runs/verify_new.err; tail -3 out/runs/cross_check.txt; tail -5 out/runs/enumerate_extensions.txt; cmp /tmp/pc14151_save/new/certificates.json out/runs/certificates.json && echo same certificates

description:
Revise checker, add numerical extension test, rerun all checks in parallel

timeout:
300000
````

### TOOL RESULT  2026-12-25T03:07:07

````
cross 0
enum 0
[1]   Done                    ( cd out && python3 -I verify.py --save /tmp/pc14151_save/new > ../runs/verify_new.txt 2> ../runs/verify_new.err; echo "verify exit $?" >> ../runs/verify_new.err )
[2]-  Done                    ( python3 -I out/src/cross_check.py out/runs/certificates.json out/runs/fan_gram_numerical.json > out/runs/cross_check.txt; echo cross $? )
[3]+  Done                    ( timeout 150 python3 -I out/src/enumerate_extensions_numerical.py out/runs/certificates.json 60 25 > out/runs/enumerate_extensions.txt 2>&1; echo enum $? )
CLAIM 1: PASS  Fock space dictionary True, one-qubit operators True, local equivalence to W5, BW3, W7 True
CLAIM 2: PASS  C5: trace identities True, 64 cases solved completely, 97 solutions, all over Q(i), all verified, pairwise gauge-inequivalent True
CLAIM 3: PASS  W5 excluded. last site: linear system inconsistent in 97 of 97 cases
CLAIM 4: PASS  BW3 excluded. 129 pairwise gauge-inequivalent solutions on 6 sites, last site: linear system inconsistent in 129 of 129 cases
CLAIM 5: PASS  W7 excluded. 129 pairwise gauge-inequivalent solutions on 6 sites, 65 pairwise gauge-inequivalent solutions on 7 sites, last site: linear system inconsistent in 65 of 65 cases
CONTROL negative (changed entry, changed edge must fail): PASS
CONTROL positive (C5 plus a site joined to 0,1,2 is a circle graph, linear system must be consistent): PASS
time 95 s
verify exit 0
fan Gram matrices from the 97 solutions: 57  numerical enumeration: 57  equal sets: True  rounding error 6.9e-15
number of solutions per Gram matrix (value: how often): {2: 40, 1: 17}
ALL PASS
six sites : 97 parents, 5820 runs, 3635 converged, 129 different W found, stored list has 129 , equal sets for every parent: True
seven sites : 129 parents, 7740 runs, 1980 converged, 65 different W found, stored list has 65 , equal sets for every parent: True
same certificates
````

### TOOL CALL Bash  2026-12-25T03:07:49

````
command:
cd /WORK; cp runs/verify_new.txt out/check_output.txt
python3 -I - <<'E'
import json
B='/WORK/out/'
def edit(f,reps):
    s=open(B+f).read()
    for a,b in reps:
        assert s.count(a)>=1,(f,a[:70]); s=s.replace(a,b)
    open(B+f,'w').write(s)
edit('proof.md',[
("The proof uses one deep known theorem, Bouchet's obstruction theorem (quoted as Theorem 15 in arXiv:1703.05960): a graph is not a circle graph if and only if it has W5, BW3\nor W7 as a vertex-minor.",
 "The proof uses one deep known theorem, Bouchet's obstruction theorem (A. Bouchet, Circle graph obstructions, J. Combin. Theory Ser. B 60 (1994) 107-144): a graph is not a circle graph if and only if it has W5, BW3\nor W7 as a vertex-minor."),
("A vertex-minor is obtained by local complementations and vertex deletions.",
 """The original paper could not be opened (publisher access check), so the statement was taken from two papers that quote it: J. Geelen and S. Oum, Circle graph obstructions under pivoting, Theorem 1.1, and arXiv:1703.05960, Theorem 15.
Figure 1 of Geelen and Oum draws the three graphs. The third one, called F7 there, is a 6-cycle with a centre joined to every other vertex, which is the edge list above.
This agrees with arXiv:1504.04299, Section 8, which says that BW3 is a fundamental graph of the Fano matroid. Indeed, for a basis e1, e2, e3 of the Fano plane the other four points are e1+e2, e2+e3, e1+e3 and e1+e2+e3. The first three with the basis form a 6-cycle, and the last one is joined to all of e1, e2, e3.
A brute-force check over all graphs on at most 7 vertices (`src/sanity_obstructions.py`) confirms the list up to that size.
A vertex-minor is obtained by local complementations and vertex deletions."""),
("because it is annihilated by its 2n quasi-particle annihilators.",
 """because it is annihilated by its 2n quasi-particle annihilators.
Conversely, every Gaussian vector in this sense is, after normalization, a physical pure Gaussian state. For u, w in L(psi) we have {u, w} = 0, which says that u^dag and w are orthogonal as coefficient vectors.
In particular u and u^dag cannot both lie in L(psi) for u nonzero, since {u, u^dag} is a positive multiple of the squared norm of u. So C^{4n} is the orthogonal sum of L(psi) and its adjoint. An orthonormal basis of L(psi), suitably scaled, gives operators d_1, ..., d_2n with {d_k, d_l} = 0 and {d_k, d_l^dag} = delta_kl.
Then psi is the vacuum of these 2n modes, which is the unique ground state of the quadratic Hamiltonian sum_k d_k^dag d_k. So the two notions agree."""),
("is Gaussian by Lemma 1(b). QED\n\nCall A","is Gaussian by Lemma 1(b), and after normalization it is a physical pure Gaussian state by the remark above. QED\n\nCall A"),
("F7 = C5","B7 = C5"),("F8 = C5","B8 = C5"),("So F7 has no","So B7 has no"),("So F8 has no","So B8 has no"),
("*Proof.* By the case analysis above and the complete solution of the 64 systems by the procedure `solve`, described now. QED",
 "*Proof.* By the case analysis above and the complete solution of the 64 systems by the procedure `solve`, described now. QED\n\nThe 97 matrices are pairwise gauge-inequivalent. The traces of q_ij q_jk ... along the 4-cycles and 5-cycles of sites do not change under a gauge transformation, and the checker finds 97 different exact vectors of these traces. This fact is not needed for the exclusion."),
("gives exactly 129 solutions for C5 + {0,1} up to gauge, all over Q(i).","gives exactly 129 solutions for C5 + {0,1} up to gauge, all over Q(i), and pairwise gauge-inequivalent."),
("The program `src/cross_check.py` checks them with separate code.",
 """The program `src/cross_check.py` checks them with separate code.

**What rests on what.** The completeness of the three lists (97, 129, 65) is established only by the case analysis of Section 3 and the procedure `solve` in `verify.py`. The program `src/cross_check.py` checks that the listed matrices are solutions and that the certificates are valid. It does not check completeness.
There is numerical evidence for completeness, which is not part of the proof. For the five-cycle, a random-start enumeration on the locally equivalent fan K1+P4 gave exactly the Gram matrices of the 97 solutions. For the two extension steps, `src/enumerate_extensions_numerical.py` found exactly the stored 129 and 65 solutions, for every parent matrix."""),
("Outputs on a subset of the parties are covered too:","This is a statement about graph states as outputs. That circle graph states cannot prepare every state is not presented as a new result here (see Section 8).\nOutputs on a subset of the parties are covered too:"),
("- New: the converse for arbitrary","- Not claimed as new: non-universality of circle graph states. arXiv:2603.08847 notes that it would follow from SLOCC closure. According to search summaries, a Zenodo note (record 24800726, removed on 2026-12-18, text not read) claimed non-universality under local operations and classical communication by another argument, and treated closure among graph states as a separate question.\n- New: the converse for arbitrary"),
])
edit('README.md',[
("1. Dictionary and reduction. |G> is a projected Gaussian state if and only if","1. Dictionary and reduction. |G> is the normalized projection of a physical pure Gaussian state if and only if"),
("one of 97 explicit matrices over Q(i). (Complete exact solution of 64 small systems.)","one of 97 explicit matrices over Q(i), and these are pairwise gauge-inequivalent. (Complete exact solution of 64 small systems, and exact gauge invariants.)"),
("Option `--save DIR` writes `certificates.json`.","Option `--save DIR` writes `certificates.json` into DIR and creates the folder if needed.\n\n**What rests on what.** The completeness of the three solution lists (97, 129 and 65) is established only by the case analysis in `proof.md` and the exact procedure `solve` in `verify.py`. The programs below check solutions and certificates, or give numerical evidence. None of them is a second proof of completeness."),
("It also shows that the 97 solutions give exactly the 57 Gram matrices found by a separate numerical enumeration with random starts for the locally equivalent fan K1+P4.",
 "It does not check completeness. It also compares with a separate random-start enumeration for the locally equivalent fan K1+P4, which was done with Gram matrices. The 97 inequivalent solutions give 57 different Gram matrices, because a Gram matrix does not see an overall sign of the vectors: 40 Gram matrices belong to two solutions each and 17 to one (2 x 40 + 17 = 97). The 57 are exactly those found numerically.\n- `python3 -I src/enumerate_extensions_numerical.py runs/certificates.json 60 25` (numpy, 25 processes, about a minute). Random starts for the two new rows over every parent matrix find exactly the stored 129 and 65 extensions (`runs/enumerate_extensions.txt`). This is evidence, not proof."),
("Bouchet's theorem is used as a known result.","\nBouchet's theorem (J. Combin. Theory Ser. B 60 (1994) 107-144) is used as a known result. The original paper could not be opened. The statement and the drawings of the three graphs were taken from Geelen and Oum, Circle graph obstructions under pivoting (Theorem 1.1 and Figure 1), and arXiv:1703.05960 (Theorem 15).\n\nNovelty limits. The full text of the Dartmouth dissertation 580 of B. Harrison and a removed Zenodo note (record 24800726) on non-universality of circle graph states could not be read. Neither is known to contain the converse. Non-universality of circle graph states is not claimed as a new result here."),
])
edit('sources.md',[("- arXiv:1703.05960, https://arxiv.org/abs/1703.05960 (A Characterization","- arXiv:1703.05960, https://arxiv.org/abs/1703.05960 (L. Traldi and coauthors as listed there, A Characterization")] if False else [])
open(B+'sources.md','a').write("""- J. Geelen, S. Oum, Circle graph obstructions under pivoting (dated April 11, 2007), https://mathsci.kaist.ac.kr/~sangil/pdf/2007circle.pdf. Read: pages 1 and 2. Taken: Theorem 1.1 (Bouchet's theorem) and Figure 1, which draws W5, W7 and the 6-cycle with a centre joined to alternate vertices (called F7 there, BW3 here).
- arXiv:1504.04299, https://arxiv.org/abs/1504.04299 (Isotropic matroids II: Circle graphs). Read: introduction lines around Figures 2 and 3, and the lines on BW3 in Section 8. Taken: BW3 is a fundamental graph of the Fano matroid.
- A. Bouchet, Circle graph obstructions, J. Combin. Theory Ser. B 60 (1994) 107-144, https://doi.org/10.1006/jctb.1994.1008. NOT opened: the publisher page returned an access check. Only the Crossref record (https://api.crossref.org/works/10.1006/jctb.1994.1008) was read, for title, volume, pages and year. The theorem is quoted from the two papers above and arXiv:1703.05960.
- E. Lee, Circle Graph Obstructions, thesis, University of Waterloo, 2017. NOT opened (the link to the PDF returned 404). It appears in search results as a self-contained proof of Bouchet's theorem.
- Zenodo record 24800726 on non-universality of circle graph states. NOT read (removed by Zenodo on 2026-12-18). Known only from search summaries.
""")
open(B+'log.md','a').write("""- 2026-12-25 03:04 to 03:10. Revision after a review report, which found no fatal problem.
  Changes: `--save DIR` now creates the folder. Bouchet's paper is cited directly with a note that it could not be opened, and the three graphs are now backed by Figure 1 of Geelen and Oum and by the Fano remark in arXiv:1504.04299. The proof now shows that a Gaussian vector is always a physical Gaussian state.
  README and proof say that completeness of the lists rests on the exact solver only. New exact test: the 97, 129 and 65 solutions are pairwise gauge-inequivalent. The relation of 97 solutions to 57 Gram matrices is explained (2 x 40 + 17) and printed by the cross-check.
  New numerical evidence: random starts over every parent matrix find exactly the stored 129 and 65 extensions. Non-universality is explicitly not claimed as new.
- 2026-12-25 03:08. Full rerun of verify.py: exit code 0, all claims and controls pass, 95 seconds, and the certificates are identical to the stored file. The cross-check passes too.
""")
r=json.load(open(B+'summary.json'))
r['result']=r['result'].replace("For the five-cycle all solutions are found exactly: 97 matrices over $Q(i)$ up to gauge.","For the five-cycle all solutions are found exactly: 97 pairwise inequivalent matrices over $Q(i)$ up to gauge.")
r['checker_note']="verify.py solves all cases in exact arithmetic over Q(i) with the standard library in about 95 seconds and includes negative and positive controls. Completeness of the solution lists rests on this exact solver and the case analysis in proof.md, while separate programs check every solution and certificate and find the same lists numerically from random starts."
r['sources'][1:2]=["A. Bouchet, Circle graph obstructions, J. Combin. Theory Ser. B 60 (1994) 107-144, https://doi.org/10.1006/jctb.1994.1008, the obstruction theorem (original not accessible, statement taken from the next two sources)",
"J. Geelen, S. Oum, Circle graph obstructions under pivoting, https://mathsci.kaist.ac.kr/~sangil/pdf/2007circle.pdf, Theorem 1.1 (Bouchet's theorem) and Figure 1 with the three graphs",
"A Characterization of Circle Graphs in Terms of Multimatroid Representations, arXiv:1703.05960, https://arxiv.org/abs/1703.05960, Theorem 15 (Bouchet's theorem), Proposition 16",
"Isotropic matroids II: Circle graphs, arXiv:1504.04299, https://arxiv.org/abs/1504.04299, BW3 is a fundamental graph of the Fano matroid"]
r['notes']+=["Completeness of the lists of 97, 129 and 65 solutions is proved only by the exact solver in verify.py. The other programs check solutions and certificates or give numerical evidence",
"Not claimed as new: non-universality of circle graph states. A removed Zenodo note (record 24800726) and the full text of Dartmouth dissertation 580 could not be read"]
json.dump(r,open(B+'summary.json','w'),indent=1)
bad=('notes_plan.md','notes_statement.md','notes_literature.md','[setup file]','list_issues.py','notes_review.md','user')
import os
for d,_,fs in os.walk(B):
    for f in fs:
        t=open(os.path.join(d,f)).read(); h=[w for w in bad if w in t]
        if h: print('LEAK',f,h)
        if f.endswith('.md') or f in('summary.json','check_output.txt'): print(f,'semicolons',t.count(';'))
print(r['result'].count('. ')+1,'sentences'); print([s[:60] for s in r['sources']])
E
grep -n "F7\|F8" out/proof.md | cut -c1-140; grep -n "mathsci" out/sources.md | cut -c1-80; sed -n '/^What stays/,$p;/## What stays/,$p' out/README.md | head -12
cd out && python3 -I -c "import ast;ast.parse(open('verify.py').read());import json;r=json.load(open('summary.json'));print(r['setup field'],len(r['title']))"; python3 -I /TOOLS/list_issues.py PC-14151 | head -3; date -u

description:
Apply all text fixes to the deliverables and check them
````

### TOOL RESULT  2026-12-25T03:07:50

````
log.md semicolons 0
summary.json semicolons 0
check_output.txt semicolons 0
sources.md semicolons 0
proof.md semicolons 0
README.md semicolons 0
8 sentences
['Harrison, Iyer, Parekh, Thompson, Zhao, Fermionic Insights i', 'A. Bouchet, Circle graph obstructions, J. Combin. Theory Ser', 'J. Geelen, S. Oum, Circle graph obstructions under pivoting,', 'A Characterization of Circle Graphs in Terms of Multimatroid', 'Isotropic matroids II: Circle graphs, arXiv:1504.04299, http', 'The Structure of Circle Graph States, arXiv:2603.08847, http', 'Asymptotic entanglement in circle stabilizer states and stat', 'Harrison, Iyer, Parekh, Thompson, Zhao, extended abstract fo']
20:Figure 1 of Geelen and Oum draws the three graphs. The third one, called F7 there, is a 6-cycle with a centre joined to every other verte
27:- J. Geelen, S. Oum, Circle graph obstructions under pivoting (dated April 11
## What stays open

A proof without a computer. A lower bound on the distance from a non-circle graph state to the projected Gaussian states. The Gaussian rank of W5, BW3 and W7.

Bouchet's theorem (J. Combin. Theory Ser. B 60 (1994) 107-144) is used as a known result. The original paper could not be opened. The statement and the drawings of the three graphs were taken from Geelen and Oum, Circle graph obstructions under pivoting (Theorem 1.1 and Figure 1), and arXiv:1703.05960 (Theorem 15).

Novelty limits. The full text of the Dartmouth dissertation 580 of B. Harrison and a removed Zenodo note (record 24800726) on non-universality of circle graph states could not be read. Neither is known to contain the converse. Non-universality of circle graph states is not claimed as a new result here.
[setup value] 88
0 issue(s) name PC-14151
Fri Dec 25 03:07:50 UTC 2026
````

## ASSISTANT  2026-12-25T03:07:54

The log times I wrote don't match the clock, and the source list in `summary.json` should hold only sources I opened. Fixing both.

### TOOL CALL Bash  2026-12-25T03:07:59

````
command:
cd /WORK; T=$(date -u -r runs/verify_new.txt +%H:%M); N=$(date -u +%H:%M); 
sed -i "s/2026-12-25 03:04 to 03:10\. Revision/2026-12-25 03:04 to $N. Revision/; s/2026-12-25 03:08\. Full rerun/2026-12-25 $T. Full rerun/" out/log.md
python3 -I - <<'E'
import json
f='/WORK/out/summary.json'
r=json.load(open(f)); assert r['sources'][1].startswith('A. Bouchet'); r['sources'].pop(1)
r['sources'][1]=r['sources'][1].replace("Theorem 1.1 (Bouchet's theorem)","Theorem 1.1 (the obstruction theorem of A. Bouchet, J. Combin. Theory Ser. B 60 (1994) 107-144)")
r['notes'].append("Bouchet's original paper (https://doi.org/10.1006/jctb.1994.1008) could not be opened. The theorem is quoted from Geelen and Oum and from arXiv:1703.05960")
json.dump(r,open(f,'w'),indent=1); print(len(r['sources']),r['setup field'],r['claim'])
E
tail -7 out/log.md | cut -c1-200; cmp runs/verify_new.txt out/check_output.txt && echo output current; [ out/verify.py -ot out/check_output.txt ] && echo checker unchanged since run
echo "- $N UTC. All six review points fixed, checker rerun, verdict [setup value]." >> notes.md; rm -r /tmp/pc14151_save; ls out out/src out/runs

description:
Correct log times and source list, confirm final state
````

### TOOL RESULT  2026-12-25T03:07:59

````
7 [setup value] full solution
- 2026-12-25 02:47. Separate cross-check passes. The 97 solutions reproduce exactly the 57 numerical Gram matrices of the fan. Trace identities added to the checker and full rerun: all claims pass.
- 2026-12-25 02:50. Fresh search for prior work, including a TQC 2026 extended abstract. No converse found.
- 2026-12-25 03:04 to 03:07. Revision after a review report, which found no fatal problem.
  Changes: `--save DIR` now creates the folder. Bouchet's paper is cited directly with a note that it could not be opened, and the three graphs are now backed by Figure 1 of Geelen and Oum and by the 
  README and proof say that completeness of the lists rests on the exact solver only. New exact test: the 97, 129 and 65 solutions are pairwise gauge-inequivalent. The relation of 97 solutions to 57 G
  New numerical evidence: random starts over every parent matrix find exactly the stored 129 and 65 extensions. Non-universality is explicitly not claimed as new.
- 2026-12-25 03:07. Full rerun of verify.py: exit code 0, all claims and controls pass, 95 seconds, and the certificates are identical to the stored file. The cross-check passes too.
output current
checker unchanged since run
out:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/runs:
certificates.json
cross_check.txt
enumerate_extensions.txt
fan_gram_numerical.json
least_squares_summary.txt
sanity_obstructions.txt

out/src:
cross_check.py
enumerate_extensions_numerical.py
enumerate_fan_numerical.py
lm.py
sanity_obstructions.py
````

## ASSISTANT  2026-12-25T03:08:00

Done.
