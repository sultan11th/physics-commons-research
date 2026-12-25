# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-13817. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-24T23:40:23 to 2026-12-25T00:12:38.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-24T23:40:23

[Instruction text removed. It starts the work on PC-13817 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-24T23:40:25

````
command:
cd /WORK; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-13817 | head -30
````

### TOOL CALL Bash  2026-12-24T23:40:26

````
command:
cd /WORK; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-24T23:40:26

````
Thu Dec 24 23:40:26 UTC 2026
.:
total 100
drwxrwxr-x   7 user user  4096 Dec 24 23:40 .
drwxrwxr-x 480 user user 20480 Dec 24 23:38 ..
-rw-rw-r--   1 user user  5490 Dec 24 22:38 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 24 23:39 code
drwxrwxr-x   5 user user  4096 Dec 24 23:39 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 22:38 out
-rw-rw-r--   1 user user  5913 Dec 24 22:38 notes_plan.md
-rw-rw-r--   1 user user  6546 Dec 24 23:40 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 22:36 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 24 23:40 ..
-rw-rw-r-- 1 user user    2 Dec 24 22:18 accepted_results.json
-rw-rw-r-- 1 user user 2984 Dec 24 22:18 problem.json
-rw-rw-r-- 1 user user  102 Dec 24 22:18 related_index.md
-rw-rw-r-- 1 user user    2 Dec 24 22:18 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 22:38 .
drwxrwxr-x 7 user user 4096 Dec 24 23:40 ..
-rw-rw-r-- 1 user user 1127 Dec 24 23:40 log.md
-rw-rw-r-- 1 user user 1641 Dec 24 23:40 sources.md
   71  1071  5913 notes_plan.md
   70   990  5490 notes_statement.md
   86  1088  6546 notes_literature.md
  227  3149 17949 total
0 issue(s) name PC-13817
````

### TOOL RESULT  2026-12-24T23:40:26

````
[setup line removed]

## Main target
Theorem. Let Φ be any real AME(4,6) tensor in any of the twenty classes (local unitaries and party permutations applied to a real AME
tensor with exact support E ∪ P or E ∪ P'). Then there is r > 0 such that every real AME tensor within distance r of Φ equals
(O1⊗O2⊗O3⊗O4)Φ with O_j in O(6). The answer to the question is YES.

Stronger by-product: up to O(6)^4 each class representative has only finitely many real forms (at most 16 for classes 1 to 8, at most 48 for 9 to 20).

## What counts as settled
A proof covering every real Φ in all twenty classes, with the finite computation done exactly (not in floating point) by one fast script.

## Routes
Route A (chosen, no open step found).
1. Real points and symmetric stabilizers. If Φ = Uv is real with v real, then S = U^T U = ⊗S_j fixes v and each S_j is symmetric unitary.
   Conversely each such S gives the real tensor S^(1/2)v, and U is fixed by S up to O(6)^4. Routine, short proof.
2. The product states of overlap 1/6 with v are exactly the 12 classical basis words. Proof sketched by hand below. Routine.
3. So every stabilizer element is monomial on labels {0,3,4,5} and a 2x2 unitary on {1,2}. The 2x2 part maps Paulis to Paulis, so it
   is one of 24 Cliffords up to phase. Phases solve an integer linear system mod 2π (Smith form). Finite enumeration. Routine.
4. At each real point S^(1/2)v show isolation as in the source paper, Proposition 3: rank J = 1236, or rank 1234 and an independent
   second-order obstruction. The argument is known. The ranks were computed here in floating point only. Exact version is routine.
5. Party permutations are orthogonal on the tensor space and preserve isolation. Trivial.
Route B. Work at v with the antilinear involution w -> conj(Sw) on the deformation space. Isolation means it has no fixed direction that
   integrates. Good as a cross-check. Step for the six 14-dimensional classes needs second order as well. Routine.
Route C. Numerical orbit search with interval certification. Not needed.

Proof of step 2. Put T = v/√2, so all three reshapings are unitary. Let unit a,b,c,d have |T(a,b,c,d)| = 1. Cauchy-Schwarz is then an
equality in all three cuts, so T^T(a⊗b) is a phase times conj(c⊗d), and the same for the other cuts.
- 1x1 blocks: for each classical word, |a b| = |c d|, |a c| = |b d|, |a d| = |b c| for its four label entries. So either at most one of
  the four is nonzero, or all four are nonzero with equal moduli.
- Enumeration of the 2^16 label supports leaves 118: all 16 labels present, one full word alone (12), or no full word (105). In the last
  case each party has at most one label, or only one party has labels.
- Each pair of parties carries the four Paulis I, X, iY, Z exactly once, on four label pairs disjoint from the 12 classical label pairs.
  So the {1,2} parts c', d' have Bell components of modulus |a_l b_m| for those four label pairs.
- All 16 present: all moduli are equal, so c'⊗d' has four equal nonzero Bell components. Then the Bloch vectors satisfy n_i m_i = 0 for
  i = x,y,z. This holds for all six pairs of parties. Four nonzero vectors in R^3 cannot have pairwise disjoint coordinate supports.
- Otherwise at most one Bell component is nonzero. A nonzero product vector is not a multiple of a Bell vector, so c'⊗d' = 0 for every
  pair. At least three parties then have no {1,2} part. Two of them have one label of modulus 1 each. That label pair cannot be an
  entangled pair (its Bell component would be nonzero), so it is a classical pair, and the word is full. Its moduli are all 1.

## Probe
- Stabilizer enumeration: order 16 (classes 1 to 8), 64 (9 to 11 and 13 to 20), 192 (class 12). Symmetric elements: 16 or 48.
- All real points (128 + 576 = 704 with the symmetric elements counted one by one) are isolated by rank or by second order. rank J = 1236
  with orbit rank 60, or rank 1234 with two extra kernel vectors whose quadratic obstruction
[... 1874 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:40:27

````
command:
cd /WORK; head -150 notes_statement.md; echo ------; head -100 notes_literature.md
````

### TOOL RESULT  2026-12-24T23:40:27

````
# Brief: isolation of all real tensors in the twenty sparse AME(4,6) classes (answer: YES, proof nearly complete)

## Exact statement
AME(4,6): normalized tensor in (C^6)^⊗4 with every two-party reduced matrix I_36/36. Take all real AME tensors with exact support E ∪ P or
E ∪ P'. Take their twenty classes under four complex local unitaries and party permutations. Question: for every real Φ in any class, is
there r > 0 such that every real AME tensor within Euclidean distance r of Φ is (O1⊗O2⊗O3⊗O4)Φ with O_j real orthogonal? Φ and the
nearby states may have any support. Word lists are in `input/problem.json` and in `code/common.py`.
Success: a proof for every Φ, with the finite part exact and rerunnable by one fast script.

## The bar
- arXiv 2610.16673 (paper cache lines 722 to 764), Proposition 3: YES for Φ with exact support E ∪ P or E ∪ P'.
- Same paper, lines 768 to 773: the stabilizer in PU(6)^4 is finite for every state of the classes. Not computed there.
- Open sentence, lines 812 to 814: "whether every real state of the 20 classes is isolated modulo O(6)^{×4} is open."

## Data
- `code/common.py`: signs of ψ from Table 1, E, P, PP (= P'), `rep(c)` for class c = 1..20 (Table 2 flips) scaled by √72. Entries are
  ±1 on E and ±√2 on the classical words. `ame_err` gives 0 for all twenty.
- Classes 1 to 8 live on P, 9 to 20 on P'.

## Proof chain
1. Φ = Uv real, v real. conj(U)v = Uv gives Sv = v with S = U^T U, S_j = U_j^T U_j symmetric unitary. Conversely, for such S take the
   symmetric square root R_j = S_j^(1/2) (a polynomial in S_j). Then conj(R) = R^-1 and Rv = R^-1 v = conj(Rv), so Rv is real.
   If U^T U = S then U_j R_j^-1 is real orthogonal. Scalars λ_j with product 1 only change Φ by a sign, and -1 is in O(6).
   So real points modulo O(6)^4 are indexed by symmetric elements of the finite stabilizer. Both signs matter: each S_j must be symmetric.
   An S that is symmetric only as a tensor product (two antisymmetric factors) does not count.
2. Product states with overlap 1/6 are exactly the 12 classical words. Full hand proof is in `notes_plan.md`, "Proof of step 2". Facts used, checked
   in `runs/facts.log` and by `code/supp.py`: the 118 supports, one Pauli of each kind for each pair of parties, and the split of the 16
   label pairs into 12 classical and 4 entangled.
3. The stabilizer permutes the 12 words, so S_j is monomial on {0,3,4,5} and unitary on span{1,2}. The E part is 24 terms
   (label pair) ⊗ (Pauli on the other two {1,2} spaces). So V_j σ V_k^T is a phase times a Pauli for all four σ, and V_j is Clifford.
   V_A and the label permutation fix V_B, V_C, V_D projectively. There are 12 label permutations preserving the words. Phases: 36
   equations in 20 unknowns, rank 17, three gauge scalars, non-unit Smith pivots 2, 2, 4.
4. Isolation at each real point. F(w) = upper triangles of WW^T for three reshapings (1998 entries), J its derivative, T the 60 orbit
   vectors. If rank J = 1236 the point is isolated. If rank J = 1234 with extra kernel w1, w2, show the quadratic form
   c -> [F(c1 w1 + c2 w2)] in coker J has no nonzero real zero, then use the curve selection lemma exactly as in Proposition 3.
5. Party permutations preserve everything.

## Results so far (all floating point)
| classes | stabilizer order | symmetric elements | rank 1236 | rank 1234 with obstruction |
|---|---|---|---|---|
| 1, 3 to 8 | 16 | 16 | 16 | 0 |
| 2 | 16 | 16 | 0 | 16 |
| 9, 10 | 64 | 48 | 16 | 32 |
| 11 | 64 | 48 | 0 | 48 |
| 12 | 192 | 48 | 0 | 48 |
| 13 to 20 | 64 | 48 | 48 | 0 |

At rank 1234 the obstruction has quadratic rank 2 and minimum squared norm 0.125 on the unit circle.
Real points with support exactly E plus the classical words: 16 of 16 for classes 1 to 8, 32 of 48 for classes 9 to 20.
The other 16 have 60 nonzero entries on another support and need step 4 in full.

## What remains
- Exact enumeration of the stabilizer (phases as integers mod 8 or a finer root of unity, Cliffords over Z[i, √2]).
- Exact ranks: 
[... 7993 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:40:29

````
command:
cd /WORK; python3 -c "
import json;print(json.dumps(json.load(open('input/problem.json')),indent=0))"; cat out/log.md out/sources.md; ls -la code dl/* runs | head -80; cat code/common.py
````

### TOOL RESULT  2026-12-24T23:40:29

````
{
"id": "PC-013817",
"no": 13817,
"title": "Isolation of all real representatives of the twenty sparse AME(4,6) classes",
"summary": "Are certain highly entangled real four-party quantum states isolated, so that nearby real states differ only by local changes of basis?",
"statement": "An AME(4,6) state is a normalized tensor on four six-level systems with reduced density matrix I\u2083\u2086/36 on each pair. Collect all real AME tensors with exact support E \u222a P or E \u222a P\u2032 in the product basis below. Take their twenty equivalence classes under products of four complex local unitaries and permutations of the parties. For every real tensor \u03a6 in any of these classes, is there a radius r > 0 such that every real AME tensor within Euclidean distance r of \u03a6 can be obtained from \u03a6 by four real orthogonal basis transformations? Both \u03a6 and its nearby states are allowed to have a different support from the sparse tensors used to define the classes.\nUse basis labels 0 through 5 on each party. Each four-digit string below is the tuple of its four labels.\nE = {0012, 0021, 0102, 0120, 0201, 0210, 1001, 1010, 1100, 1154, 1235, 1243, 1315, 1332, 1423, 1441, 1524, 1552, 2002, 2020, 2135, 2143, 2200, 2254, 2325, 2331, 2413, 2442, 2514, 2551, 3123, 3141, 3213, 3242, 3411, 3422, 4115, 4132, 4225, 4231, 4311, 4322, 5114, 5151, 5224, 5252, 5512, 5521}.\nP = {0344, 0455, 0533, 3034, 3350, 3505, 4053, 4404, 4540, 5045, 5303, 5430}.\nP\u2032 = {0353, 0434, 0545, 3055, 3304, 3530, 4044, 4450, 4503, 5033, 5340, 5405}.",
"field": "quantum_information",
"sub": "entanglement-theory",
"also": [
"mathematical_physics"
],
"tags": [
"perfect tensors",
"local unitary equivalence",
"local deformation",
"real orthogonal orbits"
],
"type": "conjecture",
"status": "partially_resolved",
"recently_solved": false,
"year": 2026,
"evidence": "E1",
"tier": "open_problem",
"checked": "2026-12-06",
"sources": [
{
"title": "Euler's thirty-six officers need not all be entangled: real AME(4,6), families and classification",
"venue": "arXiv preprint",
"year": 2026,
"url": "https://arxiv.org/abs/2610.16673",
"role": "posed"
},
{
"title": "Euler's thirty-six officers need not all be entangled: real AME(4,6), families and classification",
"venue": "arXiv preprint",
"year": 2026,
"url": "https://arxiv.org/abs/2610.16673",
"role": "progress"
}
],
"verification": "expert",
"still_open": "For every real tensor \u03a6 in any of these classes, is there a radius r > 0 such that every real AME tensor within Euclidean distance r of \u03a6 can be obtained from \u03a6 by four real orthogonal basis transformations?",
"difficulty": 1,
"importance": 1,
"entry_point": "Determine all real points in the local unitary orbit of one representative and compute the tangent space rank at each.",
"importance_why": "It would complete the local classification of real highly entangled four-party states within the known sparse six-level families."
}
# Log (UTC)
- 2026-12-24 22:29. Read the problem entry and the source paper. No earlier solution was listed in the inputs.
- 2026-12-24 22:31 to 22:34 (approximate). Reduced real points of an orbit to symmetric stabilizer elements. First enumeration returned an empty group because
  of negative Smith pivots. Fixed. Orders are 16, 64 and 192.
- 2026-12-24 22:35. Ranks and second-order obstructions in floating point: every real point found is isolated. Dead end: covariant maps on
  three copies do not force the block form of the stabilizer. Replaced by a hand proof on product states of maximal overlap.
- 2026-12-24 22:37. Independent random search for real points never exceeds the enumerated counts.
- 2026-12-24 22:38. Preparation written. Exact arithmetic is still to be done.
- 2026-12-24 23:40. Prior-work search finished. The question is still stated as open in arXiv 2610.16673v2 and in its companion repository. No answer was
  found in papers, web pages, Zenodo, GitHub or the public issue search. The principle behind the reduction 
[... 7461 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:40:30

````
command:
cd /WORK; wc -l code/*.py; cat code/stab.py code/real_points.py
````

### TOOL RESULT  2026-12-24T23:40:30

````
24 code/case.py
   33 code/common.py
   42 code/cov.py
   22 code/facts.py
   26 code/indep.py
    8 code/prior_body.py
    4 code/prior_iss.py
   17 code/prior_show.py
   17 code/prod.py
   52 code/real_points.py
  101 code/stab.py
   11 code/supp.py
  357 total
import sys; sys.path.insert(0,sys.argv[1])
from common import *
from collections import Counter
L=[0,3,4,5]
# 24 projective Cliffords
H=np.array([[1,1],[1,-1]])/2**.5; Sg=np.diag([1,1j])
def canon(M):
  M=M/np.sqrt(np.linalg.det(M)+0j); f=M.ravel(); k=np.flatnonzero(abs(f)>1e-9)[0]; return M*(abs(f[k])/f[k])
G=[np.eye(2,dtype=complex)]
i=0
while i<len(G):
  for g in (H,Sg):
    N=canon(g@G[i])
    if not any(abs(N-M).max()<1e-9 for M in G): G.append(N)
  i+=1
assert len(G)==24
def snf(A):
  A=[list(map(int,r)) for r in A]; m,n=len(A),len(A[0])
  U=[[int(i==j) for j in range(m)] for i in range(m)]; W=[[int(i==j) for j in range(n)] for i in range(n)]
  t=0
  while t<min(m,n):
    piv=[(abs(A[i][j]),i,j) for i in range(t,m) for j in range(t,n) if A[i][j]]
    if not piv: break
    _,i,j=min(piv); A[t],A[i]=A[i],A[t]; U[t],U[i]=U[i],U[t]
    for M in (A,W):
      for r in M: r[t],r[j]=r[j],r[t]
    done=True
    for i in range(t+1,m):
      q=A[i][t]//A[t][t]
      if q:
        A[i]=[x-q*y for x,y in zip(A[i],A[t])]; U[i]=[x-q*y for x,y in zip(U[i],U[t])]
      if A[i][t]: done=False
    for j in range(t+1,n):
      q=A[t][j]//A[t][t]
      if q:
        for M in (A,W):
          for r in M: r[j]-=q*r[t]
      if A[t][j]: done=False
    if done: t+=1
  return np.array(U),np.array(W),[A[k][k] for k in range(t)]
def analyse(c):
  v,Q,sg=rep(c); Qs=set(Q)
  # equations: classical words, then 24 blocks
  blocks={}
  for x in E:
    f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
    blocks.setdefault((g,f,x[g[0]],x[g[1]]),np.zeros((2,2)))[x[f[0]]-1,x[f[1]]-1]=E[x]
  bl=list(blocks); assert len(bl)==24
  A=np.zeros((36,20),int); ix=lambda j,l:5*j+L.index(l)
  for r,x in enumerate(Q):
    for j in range(4): A[r,ix(j,x[j])]+=1
  for r,(g,f,l,m) in enumerate(bl):
    A[12+r,ix(g[0],l)]+=1;A[12+r,ix(g[1],m)]+=1;A[12+r,5*f[0]+4]+=1;A[12+r,5*f[1]+4]+=1
  U,W,d=snf(A); rk=len(d)
  # label perms
  perms=[]
  S4=[dict(zip(L,p)) for p in itertools.permutations(L)]
  for a in S4:
    for b in S4:
      cc={};dd={};ok=True;m={(x[0],x[1]):x for x in Q}
      for x in Q:
        y=m.get((a[x[0]],b[x[1]]))
        if y is None or cc.setdefault(x[2],y[2])!=y[2] or dd.setdefault(x[3],y[3])!=y[3]: ok=False;break
      if ok and len(set(cc.values()))==4==len(set(dd.values())): perms.append((a,b,cc,dd))
  tot=0;sym=[]
  for pi in perms:
    tg=[]
    for (g,f,l,m) in bl: tg.append(blocks.get((g,f,pi[g[0]][l],pi[g[1]][m])))
    if any(t is None for t in tg): continue
    for VA in G:
      V=[VA,None,None,None]
      for r,(g,f,l,m) in enumerate(bl):
        if f[0]==0 and V[f[1]] is None:
          B=blocks[bl[r]]; V[f[1]]=canon((np.linalg.inv(VA@B)@tg[r]).T)
      b=np.zeros(36);ok=True
      for r,x in enumerate(Q):
        y=tuple(pi[j][x[j]] for j in range(4)); b[r]=np.angle(sg[y]*sg[x]+0j)/(2*np.pi)
      for r,(g,f,l,m) in enumerate(bl):
        M=V[f[0]]@blocks[bl[r]]@V[f[1]].T; z=np.vdot(M,tg[r])/2
        if abs(abs(z)-1)>1e-9: ok=False;break
        b[12+r]=np.angle(z)/(2*np.pi)
      if not ok: continue
      ub=U@b
      if abs(ub[rk:]-np.round(ub[rk:])).max()>1e-7: continue
      for ks in itertools.product(*[range(abs(x)) for x in d]):
        y=np.zeros(20); y[:rk]=(ub[:rk]+np.array(ks))/np.array(d); th=W@y
        S=[]
        for j in range(4):
          M=np.zeros((6,6),complex); ph=np.exp(2j*np.pi*th[5*j:5*j+5])
          for q,l in enumerate(L): M[pi[j][l],l]=ph[q]
          M[1:3,1:3]=ph[4]*V[j]; S.append(M)
        assert abs(act(S,v)-v).max()<1e-8
        tot+=1
        if all(abs(M-M.T).max()<1e-8 for M in S):
          cyc=sum(tuple(pi[j][x[j]] for j in range(4))!=x for x in Q)//2
          sym.append((cyc,S))
  return len(perms)
[... 2723 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:40:30

````
command:
python3 -I /TOOLS/read_paper.py 2610.16673 --lines 690-845
````

### TOOL RESULT  2026-12-24T23:40:30

````
690: $168$
  691: 
  692: 18
  693: $\mathcal{F}_{60}^{\prime}$
  694: $5033$
  695: $96$
  696: no
  697: $11$
  698: $1020$
  699: $152$
  700: 
  701: 19
  702: $\mathcal{F}_{60}^{\prime}$
  703: $5340$
  704: $96$
  705: no
  706: $11$
  707: $1012$
  708: $152$
  709: 
  710: 20
  711: $\mathcal{F}_{60}^{\prime}$
  712: $5405$
  713: $96$
  714: no
  715: $11$
  716: $1030$
  717: $152$
  718: 
  719: Simpler invariants do not separate the classes: the power traces $\mathrm{Tr}(J^{T}J)^{k}$, $k\leq 8$, are equal on
  720: classes $3$–$8$ (numerical).
  721: 
  722: ###### Proposition 3 .
  723: 
  724: Every real AME$(4,6)$ state $\lvert\Phi\rangle$ with support $E\cup P$ or $E\cup P^{\prime}$ is isolated among real AME states modulo
  725: local orthogonal transformations: every real AME state close enough to $\lvert\Phi\rangle$ is $(O_{1}\otimes O_{2}\otimes O_{3}\otimes O_{4})\lvert\Phi\rangle$ for some $O_{j}\in O(6)$.
  726: 
  727: ###### Proof.
  728: 
  729: Reduction to $512$ states. The count of $4096$ real states is up to diagonal local unitaries, which may be
  730: complex. Here only real orthogonal maps are allowed, so we count the real states again. On each face the
  731: sign patterns of the real states form an affine space of dimension $32$ over $\mathbb{F}_{2}$, and two of them are related
  732: by a diagonal local unitary if and only if they differ by an element of a $21$-dimensional subspace. The sign changes
  733: of single basis states of single parties, the real diagonal local unitaries, span only an $18$-dimensional part of it on
  734: $\mathcal{F}_{60}$ and a $17$-dimensional part on $\mathcal{F}_{60}^{\prime}$, so each of the $2048$ points of a face splits into
  735: $2^{3}=8$, respectively $2^{4}=16$, classes under local sign changes. We take one sign pattern from each of the $16$ and $24$
  736: orbits of the support symmetry group of order $192$ and add the $8$, respectively $16$, coset representatives. This
  737: gives $16\cdot 8+24\cdot 16=512$ real states, and every real state on either face is mapped to one of them by local sign
  738: changes, permutations of the basis states of each party and permutations of the parties [ 23 ] . These maps are
  739: orthogonal, so it suffices to prove the claim for the $512$ states.
  740: 
  741: Linearization. Let $v=\sqrt{72}\,\lvert\Phi\rangle\in\mathbb{R}^{1296}$, so that $v=a+\sqrt{2}\,b$ with integer vectors $a$
  742: and $b$ supported on $E$ and on the classical officers. Let $F(v)$ collect the upper triangles of $VV^{T}$ for the three
  743: reshapings $V$ of $v$, $1998$ entries in all; then $\lvert\Phi\rangle$ is AME if and only if $F(v)=F_{0}$, with $F_{0}$ the upper
  744: triangles of $2\,\mathbb{I}_{36}$. Since $F$ is quadratic, $F(v+h)=F(v)+Jh+F(h)$ exactly, with $J$ the derivative of
  745: $F$ at $v$, a $1998\times 1296$ matrix with entries in $\mathbb{Z}[\sqrt{2}]$. The generators of $O(6)^{\times 4}$ give $60$
  746: vectors $T$ with $JT=0$, as identities in $\mathbb{Z}[\sqrt{2}]$. To obtain ranks we reduce modulo the primes
  747: $p=2^{31}-1$ and $p=2^{31}-105$, both $\equiv 7\pmod{8}$, so that $2$ is a square modulo $p$ and $\mathbb{Z}[\sqrt{2}]$ maps
  748: to $\mathbb{F}_{p}$. A rank modulo $p$ is a lower bound for the rank over $\mathbb{Q}(\sqrt{2})$, and exact kernel vectors give
  749: upper bounds. This shows that $T$ has rank $60$ at all $512$ states. At $400$ of them ($112$ on $\mathcal{F}_{60}$, $288$
  750: on $\mathcal{F}_{60}^{\prime}$), $J$ has rank $1236=1296-60$, so $\ker J$ is spanned by $T$. At the other $112$ ($16$ and $96$),
  751: $J$ has rank $1234$, and $\ker J$ is spanned by $T$ and two integer vectors $w_{1},w_{2}$ supported on the $12$ states of
  752: $P^{\prime}$, respectively $P$, that $\lvert\Phi\rangle$ does not use. For these we also verify that $F(w_{1}+w_{2})=F(w_{1})+F(w_{2})$ and that
  753: $[J\,|\,F(w_{1})\,|\,F(w_{2})]$ has rank $1236$, so the classes of $F(w_{1})$ and $F(w_{2})$ in the 
[... 8393 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:42:02

````
command:
cd /WORK; PY=/TOOLS/python3; python3 -c "import numpy,sys;print(sys.version,numpy.__version__)"; cat runs/stab.log | cut -c1-200 | head -22; cat runs/facts.log | head; cat runs/real_11.log | cut -c1-300 | head -8
cat > notes.md <<'E'
# Notes (session start 2026-12-24 23:40 UTC)
Plan: work at v (rep), complex linearization L = J (sym, real part) + J^- (antisym, imag part). Real points Phi=Rv <-> symmetric S=R^2 in Stab.
tau_S(w)=S^-1 conj(w). ker L/orbit = phases of 12 words (dim 11), tau_S=-1 on it when S fixes every word => isolated.
Extra classes: extra kernel on unused words, need second order uniformly for all S.
Reps: use orbit reps of all sign patterns (self-contained), not only Table 2.
Bonus idea: S permuting words with S v_th = conj(v_th) in the complex family would give a real continuum.
E
cat > code/lin.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from common import *
P1=2**31-1  # 2 is a square: 2=(2^16)^2
R2=2**16
def modrep(v):
  s=np.rint(v.real).astype(int); big=abs(v.real)>1.2
  return np.where(big,np.sign(s)*R2,s)%P1
PM=((0,1,2,3),(0,2,1,3),(0,3,1,2))
idx=[np.arange(1296).reshape((6,)*4).transpose(p).reshape(36,36) for p in PM]
def rows(f,sgn):
  # sgn=+1: V h^T + h V^T ; -1: h V^T - V h^T
  R=[]
  f=f.ravel()
  for I in idx:
    for a in range(36):
      for b in range(a if sgn>0 else a+1,36):
        r={}
        for k in range(36):
          x=int(f[I[b,k]]); y=int(f[I[a,k]])
          if x: r[I[a,k]]=(r.get(I[a,k],0)+x)%P1
          if y: r[I[b,k]]=(r.get(I[b,k],0)+sgn*y)%P1
        r={k:v for k,v in r.items() if v}
        if r: R.append(r)
  return R
def rank(R,p=P1):
  piv={}
  for r in R:
    r=dict(r)
    while r:
      k=min(r)
      if k in piv:
        c=r[k]; 
        for j,x in piv[k].items():
          y=(r.get(j,0)-c*x)%p
          if y: r[j]=y
          else: r.pop(j,None)
      else:
        i=pow(r[k],-1,p); piv[k]={j:x*i%p for j,x in r.items()}; break
  return len(piv)
if __name__=="__main__":
  import time
  for c in range(1,21):
    v,Q,sg=rep(c); f=modrep(v); t=time.time()
    a=rank(rows(f,1)); b=rank(rows(f,-1))
    O=PP if c<=8 else P
    print(c,"kerJ",1296-a,"kerJ-",1296-b,"defdim",1296*2-a-b-141,round(time.time()-t,1),flush=True)
E
python3 -I code/lin.py $PWD/code
````

### TOOL RESULT  2026-12-24T23:42:06

````
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4
1 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
2 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
3 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
4 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
5 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
6 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
7 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
8 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 16 sym 16 by#2cycles {0: 16}
9 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
10 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
11 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
12 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 192 sym 48 by#2cycles {0: 48}
13 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
14 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
15 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
16 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
17 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
18 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
19 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
20 ame 0.0 labelperms 12 rank 17 d>1 [2, 2, 4] |G| 64 sym 48 by#2cycles {0: 48}
P each party pair carries I,X,iY,Z once, and classical/entangled label pairs partition the 16: True
P' each party pair carries I,X,iY,Z once, and classical/entangled label pairs partition the 16: True
1 real points 16 with support exactly E+classical: 16
2 real points 16 with support exactly E+classical: 16
3 real points 16 with support exactly E+classical: 16
4 real points 16 with support exactly E+classical: 16
5 real points 16 with support exactly E+classical: 16
6 real points 16 with support exactly E+classical: 16
7 real points 16 with support exactly E+classical: 16
8 real points 16 with support exactly E+classical: 16
class 11 |G| 64 sym 48
    32 (1234, np.int64(60), np.int64(2), 'min|Q|^2=1.25e-01 quadrank=2', 'nnz60', '{(-1+0j): 8, (1+0j): 4}')
    16 (1234, np.int64(60), np.int64(2), 'min|Q|^2=1.25e-01 quadrank=2', 'nnz60', '{(1+0j): 12}')
1 kerJ 60 kerJ- 95 defdim 14 0.2
2 kerJ 62 kerJ- 93 defdim 14 0.2
3 kerJ 60 kerJ- 92 defdim 11 0.2
4 kerJ 60 kerJ- 92 defdim 11 0.2
5 kerJ 60 kerJ- 92 defdim 11 0.2
6 kerJ 60 kerJ- 92 defdim 11 0.2
7 kerJ 60 kerJ- 92 defdim 11 0.2
8 kerJ 60 kerJ- 92 defdim 11 0.2
9 kerJ 60 kerJ- 95 defdim 14 0.1
10 kerJ 62 kerJ- 93 defdim 14 0.1
11 kerJ 62 kerJ- 93 defdim 14 0.1
12 kerJ 62 kerJ- 93 defdim 14 0.1
13 kerJ 60 kerJ- 92 defdim 11 0.1
14 kerJ 60 kerJ- 92 defdim 11 0.1
15 kerJ 60 kerJ- 92 defdim 11 0.1
16 kerJ 60 kerJ- 92 defdim 11 0.1
17 kerJ 60 kerJ- 92 defdim 11 0.1
18 kerJ 60 kerJ- 92 defdim 11 0.1
19 kerJ 60 kerJ- 92 defdim 11 0.1
20 kerJ 60 kerJ- 92 defdim 11 0.1
````

### TOOL CALL Bash  2026-12-24T23:42:49

````
command:
cd /WORK
cat >> notes.md <<'E'
[00:00] KEY: code/lin.py exact kernel dims: defdim 11 (14 classes) or 14 (1,2,9,10,11,12) = 11 phases + 3 extras on unused words.
Uniform proof: need (a) ker L at v, (b) lambda in left kernel of L with lambda.F definite on extras, (c) no symmetric S permutes words.
Generalization: H_E={S: S psi_E=psi_E, words->words}. Real points of the WHOLE complex family v_th (12 word phases) <-> symmetric S in H_E
with chi_x e^{i th_x}=e^{-i th_{pi x}}. pi trivial => finite set of th, isolated; pi nontrivial => real continuum.
E
cat > code/he.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from common import *; from stab import snf,G,canon,L
from collections import Counter
blocks={}
for x in E:
  f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
  blocks.setdefault((g,f,x[g[0]],x[g[1]]),np.zeros((2,2)))[x[f[0]]-1,x[f[1]]-1]=E[x]
bl=list(blocks); ix=lambda j,l:5*j+L.index(l)
A=np.zeros((24,20),int)
for r,(g,f,l,m) in enumerate(bl):
  for q in (ix(g[0],l),ix(g[1],m),5*f[0]+4,5*f[1]+4): A[r,q]+=1
for nm,Q in (("P",P),("P'",PP)):
  Qs=set(Q); S4=[dict(zip(L,p)) for p in itertools.permutations(L)]; perms=[]
  m={(x[0],x[1]):x for x in Q}
  for a in S4:
    for b in S4:
      cc={};dd={};ok=True
      for x in Q:
        y=m.get((a[x[0]],b[x[1]]))
        if y is None or cc.setdefault(x[2],y[2])!=y[2] or dd.setdefault(x[3],y[3])!=y[3]: ok=False;break
      if ok and len(set(cc.values()))==4==len(set(dd.values())): perms.append((a,b,cc,dd))
  res=Counter()
  for pi in perms:
    inv=all(pi[j][pi[j][l]]==l for j in range(4) for l in L); triv=all(pi[j][l]==l for j in range(4) for l in L)
    tg=[blocks.get((g,f,pi[g[0]][l],pi[g[1]][m_])) for (g,f,l,m_) in bl]
    if any(t is None for t in tg): res[("noblock",)]+=1; continue
    for VA in G:
      V=[VA,None,None,None]
      for r,(g,f,l,m_) in enumerate(bl):
        if f[0]==0 and V[f[1]] is None: V[f[1]]=canon((np.linalg.inv(VA@blocks[bl[r]])@tg[r]).T)
      b=[];ok=True
      for r,(g,f,l,m_) in enumerate(bl):
        M=V[f[0]]@blocks[bl[r]]@V[f[1]].T; z=np.vdot(M,tg[r])/2
        if abs(abs(z)-1)>1e-9: ok=False;break
        b.append(np.angle(z)/(2*np.pi))
      if not ok: continue
      sym=all(abs(X-X.T).max()<1e-9 for X in V); asym=[abs(X+X.T).max()<1e-9 for X in V]
      U,W,d=snf(A); ub=[email redacted](b); rk=len(d); full=abs(ub[rk:]-np.round(ub[rk:])).max()<1e-7
      symok=None
      if inv and sym:
        ex=[]
        for j in range(4):
          for l in L:
            if pi[j][l]>l: r=[0]*20; r[ix(j,l)]=1; r[ix(j,pi[j][l])]=-1; ex.append(r)
        A2=np.array(list(A)+ex); U2,W2,d2=snf(A2); u2=[email redacted](b+[0]*len(ex)); r2=len(d2)
        symok=(bool(abs(u2[r2:]-np.round(u2[r2:])).max()<1e-7),r2,int(np.prod(np.abs(d2))))
      res[("triv" if triv else "invol" if inv else "order3+", "solv" if full else "unsolv", "Vsym" if sym else "V antisym%d"%sum(asym), rk, int(np.prod(np.abs(d))), symok)]+=1
  print(nm,len(perms)); 
  for k,x in res.items(): print("  ",x,k)
E
python3 -I code/he.py $PWD/code
````

### TOOL RESULT  2026-12-24T23:42:49

````
P 12
   3 ('triv', 'solv', 'Vsym', 16, 8, (True, 16, 8))
   1 ('triv', 'solv', 'V antisym4', 16, 8, None)
   32 ('order3+', 'solv', 'V antisym0', 16, 8, None)
   12 ('invol', 'solv', 'V antisym1', 16, 8, None)
P' 12
   3 ('triv', 'solv', 'Vsym', 16, 8, (True, 16, 8))
   1 ('triv', 'solv', 'V antisym4', 16, 8, None)
   32 ('order3+', 'solv', 'V antisym0', 16, 8, None)
   12 ('invol', 'solv', 'V antisym1', 16, 8, None)
````

### TOOL CALL Bash  2026-12-24T23:43:17

````
command:
cd /WORK
cat >> notes.md <<'E'
code/he.py: H_E for both faces: every nontrivial pi (12 perms: 1 triv, 3 involutions, 8 order 3) solvable for 4 V's, but for the 3 involutions
exactly one V_j is antisymmetric => no symmetric S with pi!=1. pi=1: V in 4 Paulis types, 3 symmetric. So NO real continuum; all real points
of the whole complex families have S fixing all words. Next: are the th's of real points always real sign patterns up to gauge?
E
cat > code/he2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from common import *; from stab import snf,L
from fractions import Fraction as Fr
from collections import Counter
blocks={}
for x in E:
  f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
  blocks.setdefault((g,f,x[g[0]],x[g[1]]),np.zeros((2,2),int))[x[f[0]]-1,x[f[1]]-1]=E[x]
bl=list(blocks); ix=lambda j,l:5*j+L.index(l)
A=np.zeros((24,20),int)
for r,(g,f,l,m) in enumerate(bl):
  for q in (ix(g[0],l),ix(g[1],m),5*f[0]+4,5*f[1]+4): A[r,q]+=1
U,W,d=snf(A); rk=len(d); print("d",d)
Pa=dict(I=np.eye(2,dtype=int),X=np.array([[0,1],[1,0]]),Y=np.array([[0,1],[-1,0]]),Z=np.diag([1,-1]))
def w12(Q):
  M=np.zeros((12,20),int)
  for r,x in enumerate(Q):
    for j in range(4): M[r,ix(j,x[j])]+=1
  return M
for nm,Q in (("P",P),("P'",PP)):
  M=w12(Q); N=(M@W)[:,rk:]; print(nm,"continuous word charges",[tuple(map(int,N[:,k])) for k in range(20-rk)])
  for a in Pa:
    Vn=[a,None,None,None]
    for r,(g,f,l,m) in enumerate(bl):
      if f[0]==0 and Vn[f[1]] is None:
        for q in Pa:
          T=Pa[a]@blocks[bl[r]]@Pa[q].T
          if (abs(T)==abs(blocks[bl[r]])).all() and abs((T*blocks[bl[r]]).sum())==2: Vn[f[1]]=q
    b=[]
    for r,(g,f,l,m) in enumerate(bl):
      T=Pa[Vn[f[0]]]@blocks[bl[r]]@Pa[Vn[f[1]]].T; z=(T*blocks[bl[r]]).sum(); assert abs(z)==2; b.append(Fr(0) if z>0 else Fr(1,2))
    ub=[sum(int(U[i][j])*b[j] for j in range(24)) for i in range(24)]
    assert all(u.denominator==1 for u in ub[rk:])
    S=[]
    for ks in itertools.product(*[range(abs(x)) for x in d]):
      y=[(ub[i]+ks[i])/d[i] for i in range(rk)]
      th=[sum(int(W[q][i])*y[i] for i in range(rk)) for q in range(20)]
      S.append([sum(int(M[r][q])*th[q] for q in range(20))%1 for r in range(12)])
    print(a,Vn); 
    for s in S: print("    ",[str(z) for z in s])
E
python3 -I code/he2.py $PWD/code
````

### TOOL RESULT  2026-12-24T23:43:18

````
d [1, -1, -1, 1, 1, 1, 1, -1, 1, 1, 1, 1, 1, 2, 2, -2]
P continuous word charges [(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2), (-2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2)]
I ['I', 'I', 'I', 'I']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
X ['X', 'X', 'X', 'X']
     ['1/2', '0', '1/2', '0', '1/2', '1/2', '1/2', '1/2', '0', '1/2', '0', '1/2']
     ['0', '1/2', '0', '1/2', '0', '0', '0', '0', '1/2', '0', '1/2', '0']
     ['1/2', '0', '1/2', '0', '1/2', '1/2', '1/2', '1/2', '0', '1/2', '0', '1/2']
     ['0', '1/2', '0', '1/2', '0', '0', '0', '0', '1/2', '0', '1/2', '0']
     ['0', '1/2', '0', '1/2', '0', '0', '0', '0', '1/2', '0', '1/2', '0']
     ['1/2', '0', '1/2', '0', '1/2', '1/2', '1/2', '1/2', '0', '1/2', '0', '1/2']
     ['0', '1/2', '0', '1/2', '0', '0', '0', '0', '1/2', '0', '1/2', '0']
     ['1/2', '0', '1/2', '0', '1/2', '1/2', '1/2', '1/2', '0', '1/2', '0', '1/2']
Y ['Y', 'Y', 'Y', 'Y']
     ['1/2', '0', '0', '0', '0', '1/2', '1/2', '0', '0', '0', '0', '1/2']
     ['0', '1/2', '1/2', '1/2', '1/2', '0', '0', '1/2', '1/2', '1/2', '1/2', '0']
     ['1/2', '0', '0', '0', '0', '1/2', '1/2', '0', '0', '0', '0', '1/2']
     ['0', '1/2', '1/2', '1/2', '1/2', '0', '0', '1/2', '1/2', '1/2', '1/2', '0']
     ['0', '1/2', '1/2', '1/2', '1/2', '0', '0', '1/2', '1/2', '1/2', '1/2', '0']
     ['1/2', '0', '0', '0', '0', '1/2', '1/2', '0', '0', '0', '0', '1/2']
     ['0', '1/2', '1/2', '1/2', '1/2', '0', '0', '1/2', '1/2', '1/2', '1/2', '0']
     ['1/2', '0', '0', '0', '0', '1/2', '1/2', '0', '0', '0', '0', '1/2']
Z ['Z', 'Z', 'Z', 'Z']
     ['1/2', '1/2', '0', '1/2', '0', '1/2', '1/2', '0', '1/2', '0', '1/2', '1/2']
     ['0', '0', '1/2', '0', '1/2', '0', '0', '1/2', '0', '1/2', '0', '0']
     ['1/2', '1/2', '0', '1/2', '0', '1/2', '1/2', '0', '1/2', '0', '1/2', '1/2']
     ['0', '0', '1/2', '0', '1/2', '0', '0', '1/2', '0', '1/2', '0', '0']
     ['0', '0', '1/2', '0', '1/2', '0', '0', '1/2', '0', '1/2', '0', '0']
     ['1/2', '1/2', '0', '1/2', '0', '1/2', '1/2', '0', '1/2', '0', '1/2', '1/2']
     ['0', '0', '1/2', '0', '1/2', '0', '0', '1/2', '0', '1/2', '0', '0']
     ['1/2', '1/2', '0', '1/2', '0', '1/2', '1/2', '0', '1/2', '0', '1/2', '1/2']
P' continuous word charges [(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), (2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2), (-2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2, -2)]
I ['I', 'I', 'I', 'I']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
X ['X', 'X', 'X', 'X']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2']
     ['0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0', '0']
     ['1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2', '1/2',
[... 1613 more characters cut ...]
````

## ASSISTANT  2026-12-24T23:43:38

The main question is nearly closed by a uniform argument, and the same setup may show more. On the first family there may be real AME states that lie outside the twenty classes. I'm testing that now.

### TOOL CALL Bash  2026-12-24T23:43:53

````
command:
cd /WORK
cat >> notes.md <<'E'
code/he2.py: exact word characters chi of pi=1 part of H_E: uniform phases x {1,s_X,s_Y,s_Z}; on P' the s's are trivial, on P they are real sign
patterns (8:4 or 6:6 split). Real forms of v_th on P with V=X,Z need th_x in {0,pi} on some words, {+-pi/2} on the others. POSSIBLY NEW real
classes outside the twenty. Testing with code/orb.py (group action on phases incl. party perms).
E
cat > code/orb.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from common import *; from stab import snf,G,canon,L
blocks={}
for x in E:
  f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
  blocks.setdefault((g,f,x[g[0]],x[g[1]]),np.zeros((2,2)))[x[f[0]]-1,x[f[1]]-1]=E[x]
bl=list(blocks); ix=lambda j,l:5*j+L.index(l)
A=np.zeros((24,20),int)
for r,(g,f,l,m) in enumerate(bl):
  for q in (ix(g[0],l),ix(g[1],m),5*f[0]+4,5*f[1]+4): A[r,q]+=1
U,W,d=snf(A); rk=len(d)
def group(Q):
  # maps: party j -> party s[j]; S_j : label l at party j -> pi_j[l] at party s[j]
  out={}; Qi={x:i for i,x in enumerate(Q)}
  S4=[dict(zip(L,p)) for p in itertools.permutations(L)]
  M=np.zeros((12,20),int)
  for r,x in enumerate(Q):
    for j in range(4): M[r,ix(j,x[j])]+=1
  for s in itertools.permutations(range(4)):
    key={(y[s[0]],y[s[1]]):y for y in Q}
    for a in S4:
      for b in S4:
        c={};e={};ok=True
        for x in Q:
          y=key.get((a[x[0]],b[x[1]]))
          if y is None or c.setdefault(x[2],y[s[2]])!=y[s[2]] or e.setdefault(x[3],y[s[3]])!=y[s[3]]: ok=False;break
        if not ok: continue
        pi=(a,b,c,e)
        def img(x): 
          y=[0]*4
          for j in range(4): y[s[j]]=pi[j][x[j]]
          return tuple(y)
        rho=[Qi[img(x)] for x in Q]
        tg=[]
        for (g,f,l,m) in bl:
          t={s[g[0]]:pi[g[0]][l],s[g[1]]:pi[g[1]][m]}; g2=tuple(sorted(t)); f2=tuple(k for k in range(4) if k not in t)
          B=blocks.get((g2,f2,t[g2[0]],t[g2[1]]))
          if B is None: tg=None;break
          tg.append(B if s[f[0]]<s[f[1]] else B.T)
        if tg is None: continue
        for VA in G:
          V=[VA,None,None,None]
          for r,(g,f,l,m) in enumerate(bl):
            if f[0]==0 and V[f[1]] is None: V[f[1]]=canon((np.linalg.inv(VA@blocks[bl[r]])@tg[r]).T)
          bb=[];ok=True
          for r,(g,f,l,m) in enumerate(bl):
            T=V[f[0]]@blocks[bl[r]]@V[f[1]].T; z=np.vdot(T,tg[r])/2
            if abs(abs(z)-1)>1e-9: ok=False;break
            bb.append(np.angle(z)/(2*np.pi))
          if not ok: continue
          ub=[email redacted](bb)
          if abs(ub[rk:]-np.round(ub[rk:])).max()>1e-7: continue
          for ks in itertools.product(*[range(abs(x)) for x in d]):
            y=np.zeros(20); y[:rk]=(ub[:rk]+np.array(ks))/np.array(d); ch=(M@W@y)
            ch=ch-ch[0]; q=np.round(ch*48)%48; assert abs(((ch*48-np.round(ch*48)))).max()<1e-6
            out[(tuple(rho),tuple(q.astype(int)))]=(s,triv:=all(pi[j][l]==l for j in range(4) for l in L))
  return out
if __name__=="__main__":
  for nm,Q in (("P",P),("P'",PP)):
    g=group(Q); print(nm,"group on phases mod uniform:",len(g),"party perms",len({x[0] for x in g.values()}),"denoms",{48//np.gcd.reduce(list(k[1])+[48]) for k in g})
    els=list(g)
    def act12(e,t):
      rho,ch=e; o=[0]*12
      for i in range(12): o[rho[i]]=(t[i]+ch[i])%48
      return tuple((x-o[0])%48 for x in o)
    def orbits(pts):
      left=set(pts); res=[]
      while left:
        p=min(left); o={act12(e,p) for e in els}; res.append((p,o)); left-=o
      return res
    # E signs of rep: word signs of psi
    pm=[(0,)+t for t in itertools.product((0,24),repeat=11)]
    O=orbits(pm); print("  sign patterns: orbits",len(O),"sizes",[len(o) for _,o in O],"inside pm:",[len(o&set(pm)) for _,o in O])
    allpm=set().union(*[o for _,o in O])
    pats={k[1] for k,x in g.items() if k[0]==tuple(range(12))}
    print("  trivial-rho characters",pats)
    for pt in pats:
      if set(pt)=={0}: continue
      q=[(-(x//2))%48 for x in pt]
      cand=[tuple((q[i]+t[i]-q[0]-t[0])%48 for i in range(12)) for t in pm]
      new=[c for c in cand if c not in allpm]; O2=orbits(new)
      print("  pattern",pt,"cand",len(set(cand)),"not equivalent to signs",len(set(new)),"orbits",len(O2),[len(o) for _,o in O2])
E
python3 -I code/orb.py $PWD/code
````

### TOOL RESULT  2026-12-24T23:43:55

````
P group on phases mod uniform: 1152 party perms 24 denoms {np.int64(1), np.int64(2), np.int64(4)}
  sign patterns: orbits 8 sizes [384, 384, 384, 384, 1152, 1152, 1152, 1152] inside pm: [128, 128, 128, 128, 384, 384, 384, 384]
  trivial-rho characters {(np.int64(0), np.int64(24), np.int64(24), np.int64(24), np.int64(24), np.int64(0), np.int64(0), np.int64(24), np.int64(24), np.int64(24), np.int64(24), np.int64(0)), (np.int64(0), np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0), np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0), np.int64(0)), (np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0)), (np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))}
  pattern (np.int64(0), np.int64(24), np.int64(24), np.int64(24), np.int64(24), np.int64(0), np.int64(0), np.int64(24), np.int64(24), np.int64(24), np.int64(24), np.int64(0)) cand 2048 not equivalent to signs 2048 orbits 4 [128, 384, 1152, 384]
  pattern (np.int64(0), np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0), np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0), np.int64(0)) cand 2048 not equivalent to signs 0 orbits 0 []
  pattern (np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(24), np.int64(0), np.int64(24), np.int64(0)) cand 2048 not equivalent to signs 0 orbits 0 []
P' group on phases mod uniform: 288 party perms 24 denoms {np.int64(1), np.int64(2)}
  sign patterns: orbits 12 sizes [288, 96, 96, 96, 288, 288, 288, 96, 32, 288, 96, 96] inside pm: [288, 96, 96, 96, 288, 288, 288, 96, 32, 288, 96, 96]
  trivial-rho characters {(np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0), np.int64(0))}
````

### TOOL CALL Bash  2026-12-24T23:44:37

````
command:
cd /WORK
cat >> notes.md <<'E'
code/orb.py RESULT: symmetry group acts on word phases mod uniform: sign patterns have exactly 8 (P) and 12 (P') orbits = the twenty classes.
Real forms with V=X,Z half-patterns: all equivalent to sign patterns. V=Y pattern (P): 4 orbits, self-conjugate but NOT real (S antisymmetric).
=> THEOREM B: member v_th of either complex family is LU+perm equivalent to a real tensor iff it is in one of the twenty classes.
THEOREM A: every real tensor LU+perm equivalent to any v_th is isolated. Write-up: self-contained incl. moduli/sign lemma (no Table 2 needed as input).
Remaining: lambda certificate for classes 1,2,9-12; generators certificate; exact verify.py.
E
cat > code/lam.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from common import *; from lin import idx
iu=np.triu_indices(36)
def ops(v):
  f=v.real.ravel(); J=np.zeros((3,36,36,1296)); K=np.zeros((3,36,36,1296))
  for k,I in enumerate(idx):
    for a in range(36):
      for b in range(36):
        # (h V^T + V h^T)[a,b], (h V^T - V h^T)[a,b]
        J[k,a,b,I[a]]+=f[I[b]]; J[k,a,b,I[b]]+=f[I[a]]
        K[k,a,b,I[a]]+=f[I[b]]; K[k,a,b,I[b]]-=f[I[a]]
  sel=lambda M,q:np.concatenate([M[k][q] for k in range(3)])
  return sel(J,iu),sel(K,np.triu_indices(36,1)),J
for c in (1,2,9,10,11,12):
  v,Q,sg=rep(c); O=PP if c<=8 else P; oi=[int(np.ravel_multi_index(x,(6,)*4)) for x in O]
  J,K,Jf=ops(v)
  print("class",c,"O",["%d%d%d%d"%x for x in O])
  for nm,M in (("real",J),("imag",K)):
    s=np.linalg.svd(M[:,oi]); N=s[2][(s[1]>1e-9).sum():]
    if len(N):
      # rref
      N=N.copy(); r=0
      for col in range(12):
        p=r+np.argmax(abs(N[r:,col])) if r<len(N) else None
        if p is None or abs(N[p,col])<1e-9: continue
        N[[r,p]]=N[[p,r]]; N[r]/=N[r,col]
        for q in range(len(N)):
          if q!=r: N[q]-=N[q,col]*N[r]
        r+=1
    print("  ker on O",nm,len(N)); print(np.round(N,4))
  # lambda: x in R^1998 with x J=0 and x F(e_x)=1 for each O word
  G=np.zeros((1998,12)); pos={}
  r=0
  for k in range(3):
    for a,b in zip(*iu): pos[(k,a,b)]=r; r+=1
  for j,o in enumerate(oi):
    for k,I in enumerate(idx):
      a=int(np.argwhere(I==o)[0][0]); G[pos[(k,a,a)],j]=1
  B=np.vstack([J.T,G.T]); rhs=np.r_[np.zeros(1296),np.ones(12)]
  x,res,rk,_=np.linalg.lstsq(B,rhs,rcond=None); print("  all-ones lambda residual",abs(B@x-rhs).max(), "support",(abs(x)>1e-9).sum(),"vals",sorted(set(np.round(abs(x),4)))[:12])
E
OMP_NUM_THREADS=8 python3 -I code/lam.py $PWD/code
````

### TOOL RESULT  2026-12-24T23:44:40

````
class 1 O ['0353', '0434', '0545', '3055', '3304', '3530', '4044', '4450', '4503', '5033', '5340', '5405']
  ker on O real 0
[]
  ker on O imag 3
[[ 1.  0.  0.  0. -0.  1.  1. -0. -0.  0. -0.  1.]
 [ 0.  1.  0.  1. -0.  0. -0. -0.  1. -0.  1.  0.]
 [-0. -0.  1. -0.  1. -0.  0.  1. -0.  1. -0.  0.]]
  all-ones lambda residual 0.8888888888888892 support 36 vals [np.float64(0.0), np.float64(0.037)]
class 2 O ['0353', '0434', '0545', '3055', '3304', '3530', '4044', '4450', '4503', '5033', '5340', '5405']
  ker on O real 2
[[ 1.  0. -0.  0. -0. -1.  1. -0.  0. -0. -0. -1.]
 [-0.  1. -0. -1. -0.  0. -0.  0. -1.  0.  1. -0.]]
  ker on O imag 1
[[ 0. -0.  1.  0.  1.  0.  0.  1. -0.  1.  0. -0.]]
  all-ones lambda residual 0.88888888888889 support 36 vals [np.float64(0.0), np.float64(0.037)]
class 9 O ['0344', '0455', '0533', '3034', '3350', '3505', '4053', '4404', '4540', '5045', '5303', '5430']
  ker on O real 0
[]
  ker on O imag 3
[[ 1.  0.  0.  0. -0.  1.  1. -0. -0.  0. -0.  1.]
 [ 0.  1.  0.  1. -0.  0. -0. -0.  1. -0.  1.  0.]
 [-0. -0.  1. -0.  1. -0.  0.  1. -0.  1. -0.  0.]]
  all-ones lambda residual 0.8888888888888892 support 36 vals [np.float64(0.0), np.float64(0.037)]
class 10 O ['0344', '0455', '0533', '3034', '3350', '3505', '4053', '4404', '4540', '5045', '5303', '5430']
  ker on O real 2
[[ 1.  0.  0. -0. -0. -1. -1.  0. -0.  0. -0.  1.]
 [-0. -0.  1. -0. -1.  0. -0.  1.  0. -1. -0.  0.]]
  ker on O imag 1
[[-0.  1.  0.  1.  0.  0. -0.  0.  1. -0.  1.  0.]]
  all-ones lambda residual 0.8888888888888896 support 36 vals [np.float64(0.0), np.float64(0.037)]
class 11 O ['0344', '0455', '0533', '3034', '3350', '3505', '4053', '4404', '4540', '5045', '5303', '5430']
  ker on O real 2
[[ 0.  1.  0.  1.  0. -0.  0. -0. -1.  0. -1. -0.]
 [ 0. -0.  1. -0. -1. -0. -0.  1.  0. -1.  0.  0.]]
  ker on O imag 1
[[ 1.  0. -0. -0.  0.  1.  1. -0.  0.  0.  0.  1.]]
  all-ones lambda residual 0.8888888888888893 support 36 vals [np.float64(0.0), np.float64(0.037)]
class 12 O ['0344', '0455', '0533', '3034', '3350', '3505', '4053', '4404', '4540', '5045', '5303', '5430']
  ker on O real 2
[[ 0.  1.  0. -1. -0. -0.  0.  0. -1.  0.  1. -0.]
 [ 0. -0.  1.  0.  1. -0. -0. -1.  0. -1. -0.  0.]]
  ker on O imag 1
[[ 1.  0. -0.  0. -0.  1.  1.  0.  0.  0. -0.  1.]]
  all-ones lambda residual 0.8888888888888895 support 36 vals [np.float64(0.0), np.float64(0.037)]
````

### TOOL CALL Bash  2026-12-24T23:44:58

````
command:
cd /WORK
cat > code/obs.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
from common import *; from lin import idx; from lam import ops,iu; import stab
from collections import Counter
for c in (1,2,9,10,11,12):
  v,Q,sg=rep(c); O=PP if c<=8 else P; oi=[int(np.ravel_multi_index(x,(6,)*4)) for x in O]
  J,K,_=ops(v); W=[]
  for nm,M in (("r",J),("i",K)):
    s=np.linalg.svd(M[:,oi]); N=s[2][(s[1]>1e-9).sum():]
    Pj=N.T@N
    for b in range(12):
      w=Pj[b]
      if abs(w).max()>1e-9 and not any(np.linalg.matrix_rank(np.array([w,z]),1e-9)<2 for _,z in W): W.append((nm,w/abs(w).max()))
  D=[]
  for nm,w in W:
    h=np.zeros(1296); h[oi]=w; D.append(np.concatenate([(h[I]@h[I].T)[iu] for I in idx]))
  r0=np.linalg.matrix_rank(J,1e-8); f=lambda *q:np.linalg.matrix_rank(np.column_stack([J]+[D[i] for i in q]),1e-8)-r0
  print("class",c,[nm for nm,_ in W],"rank J",r0,"[Di] ranks",f(0),f(1),f(2),"pairs",f(0,1),f(0,2),f(1,2),"all",f(0,1,2),"sum",np.linalg.matrix_rank(np.column_stack([J,sum(D)]),1e-8)-r0)
  _,_,tot,sym=stab.analyse(c); C=Counter()
  for cyc,S in sym:
    ph=np.array([np.prod([S[j][x[j],x[j]] for j in range(4)]) for x in O]); offd=all(abs(S[j][1,1])>.5 for j in range(4))
    fx=[]
    for nm,w in W:
      z=ph[abs(w)>1e-9]; assert abs(z-z[0]).max()<1e-9; u=(1 if nm=="r" else -1)*np.conj(z[0])
      fx.append(complex(np.round(u,6)))
    C[(offd,tuple(fx))]+=1
  for k,n in C.items(): print("    ",n,"V diag" if k[0] else "V=X",k[1])
E
sed -i 's/^for c in (1,2,9,10,11,12):$/for c in ((1,2,9,10,11,12) if __name__=="__main__" else ()):/' code/lam.py
OMP_NUM_THREADS=8 python3 -I code/obs.py $PWD/code
````

### TOOL RESULT  2026-12-24T23:45:16

````
class 1 ['i', 'i', 'i'] rank J 1236 [Di] ranks 1 1 1 pairs 2 2 2 all 2 sum 0
     16 V diag ((-1+0j), (-1+0j), (-1+0j))
class 2 ['r', 'r', 'i'] rank J 1234 [Di] ranks 1 1 1 pairs 2 2 2 all 2 sum 0
     16 V diag ((1+0j), (1+0j), (-1+0j))
class 9 ['i', 'i', 'i'] rank J 1236 [Di] ranks 1 1 1 pairs 2 2 2 all 2 sum 0
     16 V diag ((-1+0j), (-1+0j), (-1+0j))
     16 V diag ((1+0j), (1-0j), (-1+0j))
     16 V=X ((1+0j), (-1+0j), (1+0j))
class 10 ['r', 'r', 'i'] rank J 1234 [Di] ranks 1 1 1 pairs 2 2 2 all 2 sum 0
     16 V diag ((1+0j), (1+0j), (-1+0j))
     16 V diag ((-1-0j), (1+0j), (1-0j))
     16 V=X ((-1-0j), (-1-0j), (-1+0j))
class 11 ['r', 'r', 'i'] rank J 1234 [Di] ranks 1 1 1 pairs 2 2 2 all 2 sum 0
     16 V diag ((1+0j), (1+0j), (-1+0j))
     16 V diag ((-1+0j), (1+0j), (1+0j))
     16 V=X ((1-0j), (-1-0j), (1+0j))
class 12 ['r', 'r', 'i'] rank J 1234 [Di] ranks 1 1 1 pairs 2 2 2 all 2 sum 0
     16 V diag ((1+0j), (1+0j), (-1+0j))
     16 V diag ((-1+0j), (1+0j), (1+0j))
     16 V=X ((1-0j), (-1-0j), (1+0j))
````

### TOOL CALL Bash  2026-12-24T23:46:47

````
command:
cd /WORK; mkdir -p out/src out/runs
cat >> notes.md <<'E'
code/obs.py: extras = 3 lines c_k w_k (4 unused words each, w_k real or i*real). [D1]+[D2]+[D3]=0 in coker J, pairs independent. Under tau_S at least one
line has sign -1 for every symmetric S => fixed extras are <=2 lines => pairwise independence closes the second order. PROOF COMPLETE in outline.
verify.py plan: C1 structure+support lemma, C2 H_E enumeration, C3 generators certificate/orbits, C4 kernels mod p, C5 second order, C6 count+example.
certificate from out/src/make_certificate.py. uniform word phase = diag(e^{ia} on 0345, e^{-ia} on 12).
E
cat > out/src/make_certificate.py <<'E'
"""Search for the symmetry generators and the extra kernel lines, and write ../certificate.json.
Floating point is used here. Everything written is checked in exact arithmetic by ../verify.py.
Usage: python3 -I make_certificate.py OUTPUT.json"""
import sys, json, itertools, random
import numpy as np
T={0:["-12+21","-02+20","-01+10","*44","*55","*33"],1:["-01-10","+00+54","+35+43","-15-32","-23+41","-24+52"],
2:["+02+20","-35+43","+00-54","-25+31","-13+42","+14+51"],3:["*34","-23-41","+13+42","*50","-11+22","*05"],
4:["*53","+15-32","+25+31","+11+22","*04","*40"],5:["*45","-14+51","+24+52","*03","*30","+12+21"]}
E={};P=[]
for a in T:
  for b,s in enumerate(T[a]):
    if s[0]=='*': P.append((a,b,int(s[1]),int(s[2])))
    else:
      for k in (0,3): E[(a,b,int(s[k+1]),int(s[k+2]))]=1 if s[k]=='+' else -1
words=lambda s:[tuple(map(int,x)) for x in s.split()]
PP=words("0353 0434 0545 3055 3304 3530 4044 4450 4503 5033 5340 5405")
F1=["","0344 3505","5303","5430","5045","0533","0455","0344"]
F2=["","0434 3055","0434 5340","0353 4044","0353","0434","0545","3055","0434 5405","5033","5340","5405"]
P=sorted(P); L=[0,3,4,5]; ix=lambda j,l:5*j+L.index(l)
# Cliffords as matrices with entries in {0,1,i,-1,-i}, first nonzero entry 1
def canon(M):
  f=[z for z in M.ravel() if abs(z)>1e-9][0]; return np.round(M/f)
G=[np.eye(2,dtype=complex)]
for M in G:
  for g in (np.array([[1,1],[1,-1]]),np.diag([1,1j])):
    N=canon(g@M)
    if not any((N==X).all() for X in G): G.append(N)
assert len(G)==24
unit=lambda M:M/np.sqrt((abs(M)**2).sum()/2)
blocks={}
for x in E:
  f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
  blocks.setdefault((g,f,x[g[0]],x[g[1]]),np.zeros((2,2)))[x[f[0]]-1,x[f[1]]-1]=E[x]
bl=list(blocks); A=np.zeros((24,20),int)
for r,(g,f,l,m) in enumerate(bl):
  for q in (ix(g[0],l),ix(g[1],m),5*f[0]+4,5*f[1]+4): A[r,q]+=1
def snf(A):
  A=[list(map(int,r)) for r in A]; m,n=len(A),len(A[0])
  U=[[int(i==j) for j in range(m)] for i in range(m)]; W=[[int(i==j) for j in range(n)] for i in range(n)]; t=0
  while t<min(m,n):
    pv=[(abs(A[i][j]),i,j) for i in range(t,m) for j in range(t,n) if A[i][j]]
    if not pv: break
    _,i,j=min(pv); A[t],A[i]=A[i],A[t]; U[t],U[i]=U[i],U[t]
    for M in (A,W):
      for r in M: r[t],r[j]=r[j],r[t]
    for i in range(t+1,m):
      q=A[i][t]//A[t][t]
      if q: A[i]=[x-q*y for x,y in zip(A[i],A[t])]; U[i]=[x-q*y for x,y in zip(U[i],U[t])]
    for j in range(t+1,n):
      q=A[t][j]//A[t][t]
      if q:
        for M in (A,W):
          for r in M: r[j]-=q*r[t]
    if not any(A[i][t] for i in range(t+1,m)) and not any(A[t][j] for j in range(t+1,n)): t+=1
  return np.array(U),np.array(W),[A[k][k] for k in range(t)]
U,W,d=snf(A); rk=len(d); N=32
def group(Q):
  Qi={x:i for i,x in enumerate(Q)}; S4=[dict(zip(L,p)) for p in itertools.permutations(L)]
  for s in itertools.permutations(range(4)):
    key={(y[s[0]],y[s[1]]):y for y in Q}
    for a,b in itertools.product(S4,S4):
      c={};e={};ok=True
      for x in Q:
        y=key.get((a[x[0]],b[x[1]]))
        if y is None or c.setdefault(x[2],y[s[2]])!=y[s[2]] or e.setdefault(x[3],y[s[3]])!=y[s[3]]: ok=False;break
      if not ok: continue
      pi=(a,b,c,e); rho=[]
      for x in Q:
        y=[0]*4
        for j in range(4): y[s[j]]=pi[j][x[j]]
        rho.append(Qi[tuple(y)])
      tg=[]
      for (g,f,l,m) in bl:
        t={s[g[0]]:pi[g[0]][l],s[g[1]]:pi[g[1]][m]}; g2=tuple(sorted(t)); f2=tuple(k for k in range(4) if k not in t)
        B=blocks.get((g2,f2,t[g2[0]],t[g2[1]]))
        if B is None: break
        tg.append(B if s[f[0]]<s[f[1]] else B.T)
      if len(tg)<24: continue
      for VA in G:
        V=[VA,None,None,None]
        for r,(g,f,l,m) in enumerate(bl):
          if f[0]==0 and V[f[1]] is None: V[f[1]]=canon((np.linalg.inv(VA@blocks[bl[r]])@tg[r]).T)
        bb=[]
        for r,(g,f,l,m) in enumerate(bl):
          z=np.vdot(unit(V[f[0]])@blocks[bl[r]]@unit(V[f[1]]).T,tg[r])/2
          if abs(abs(z)-1)>1e-9: break
          bb.append(np.angle(z)/(2*np.pi))
        if len(bb)<24: continue
        ub=[email redacted](bb)
        if abs(ub[rk:]-np.round(ub[rk:])).max()>1e-7: continue
        y=np.zeros(20); y[:rk]=ub[:rk]/np.array(d); th=W@y*N
        ti=np.round(th).astype(int)%N
        if abs(th-np.round(th)).max()>1e-6: continue
        chi=[int(sum(ti[ix(j,x[j])] for j in range(4)))%N for x in Q]
        yield dict(party=list(s),label=[[pi[j][l] for l in L] for j in range(4)],
          V=[[[[int(z.real),int(z.imag)] for z in row] for row in M] for M in V],phase=[int(z) for z in ti],rho=rho,chi=chi)
def step(g,t):
  o=[0]*12
  for i in range(12): o[g['rho'][i]]=(t[i]+g['chi'][i])%N
  return tuple((x-o[0])%N for x in o)
def orbits(gens):
  left=set((0,)+t for t in itertools.product((0,N//2),repeat=11)); reps=[]
  while left:
    p=min(left); reps.append(p); left.discard(p); st=[p]
    while st:
      q=st.pop()
      for g in gens:
        z=step(g,q)
        if z in left: left.discard(z); st.append(z)
  return len(reps)
out=dict(phase_unit="1/32 turn",generators={},half={})
random.seed(1)
SG=None
for nm,Q,goal in (("P",P,8),("P2",PP,12)):
  g=list(group(Q)); print(nm,"maps",len(g))
  sg=[x for x in g if all((c-x['chi'][0])%16==0 for c in x['chi'])]; random.shuffle(sg)
  gens=[];cur=2048
  for x in sg:
    n=orbits(gens+[x])
    if n<cur: gens.append(x);cur=n
    if cur==goal: break
  for x in list(gens):
    rest=[y for y in gens if y is not x]
    if rest and orbits(rest)==goal: gens=rest
  print(nm,"generators",len(gens),"orbits",cur); out["generators"][nm]=gens
  if nm=="P":
    # maps that send sign patterns to the half patterns of the X and Z characters
    for x in g:
      q=[(c-x['chi'][0])%N for c in x['chi']]
      if any(c%16 for c in q) and all(c%8 for c in q)==False and all(c%8==0 for c in q):
        key="".join(str((c//8)%2) for c in q)
        out["half"].setdefault(key,x)
    print("half patterns",list(out["half"]))
# extra kernel lines
PM=((0,1,2,3),(0,2,1,3),(0,3,1,2)); idx=[np.arange(1296).reshape((6,)*4).transpose(p).reshape(36,36) for p in PM]
out["lines"]={}
for c in (1,2,9,10,11,12):
  Q,fl,O=(P,F1[c-1],PP) if c<=8 else (PP,F2[c-9],P); v=np.zeros((6,)*4)
  for x,s in E.items(): v[x]=s
  for x in Q: v[x]=2**.5*(-1 if x in words(fl) else 1)
  v=v.ravel(); oi=[int(np.ravel_multi_index(x,(6,)*4)) for x in O]; res=[]
  for kind,sg in (("real",1),("imag",-1)):
    C=[]
    for o in oi:
      col=[]
      for I in idx:
        h=np.zeros(1296); h[o]=1; X=h[I]@v[I].T; col.append((X+sg*X.T).ravel())
      C.append(np.concatenate(col))
    _,s,Vt=np.linalg.svd(np.array(C).T); K=Vt[(s>1e-9).sum():]; Pj=K.T@K; seen=set()
    for b in range(12):
      w=Pj[b]
      if abs(w).max()<1e-9: continue
      w=np.round(w/w[np.argmax(abs(w)>1e-9)]).astype(int); assert (abs(w).sum())==4
      seen.add(tuple(int(z) for z in w))
    res+=[dict(kind=kind,vec=list(w)) for w in sorted(seen,reverse=True)]
  out["lines"][str(c)]=res; print(c,[r["kind"] for r in res])
json.dump(out,open(sys.argv[1],"w"))
E
cd out/src && time python3 -I make_certificate.py ../certificate.json; ls -la ..
````

### TOOL RESULT  2026-12-24T23:46:52

````
P maps 1152
P generators 3 orbits 8
half patterns ['001010010100', '010100001010']
P2 maps 1152
P2 generators 3 orbits 12
1 ['imag', 'imag', 'imag']
2 ['real', 'real', 'imag']
9 ['imag', 'imag', 'imag']
10 ['real', 'real', 'imag']
11 ['real', 'real', 'imag']
12 ['real', 'real', 'imag']

real	0m4.794s
user	0m4.060s
sys	0m0.728s
total 32
drwxrwxr-x 4 user user 4096 Dec 24 23:46 .
drwxrwxr-x 7 user user 4096 Dec 24 23:42 ..
-rw-rw-r-- 1 user user 4762 Dec 24 23:46 certificate.json
-rw-rw-r-- 1 user user 1127 Dec 24 23:40 log.md
drwxrwxr-x 2 user user 4096 Dec 24 23:46 runs
-rw-rw-r-- 1 user user 1641 Dec 24 23:40 sources.md
drwxrwxr-x 2 user user 4096 Dec 24 23:46 src
````

### TOOL CALL Bash  2026-12-24T23:48:32

````
command:
cd /WORK/out
cat > verify.py <<'E'
"""Checker for the isolation theorem (real forms of the sparse AME(4,6) families).
Run: python3 -I verify.py   (from this folder, reads certificate.json)
Exact arithmetic: integers, fractions, Gaussian integers, Z[sqrt2], ranks modulo a prime (lower bounds for ranks in characteristic 0).
Floating point is used only for the sanity line of claim 6 that the constructed tensors are real."""
import json, itertools, sys, time
from fractions import Fraction as Fr
import numpy as np
t0=time.time(); FAILED=[]
def claim(n,ok,text):
  print("CLAIM %d: %s  %s  [%.0fs]"%(n,"PASS" if ok else "FAIL",text,time.time()-t0),flush=True)
  if not ok: FAILED.append(n)
W4=lambda s:[tuple(map(int,x)) for x in s.split()]
# ---------- data: words from the problem statement, signs of the source state on E ----------
ES="""0012 0021 0102 0120 0201 0210 1001 1010 1100 1154 1235 1243 1315 1332 1423 1441 1524 1552 2002 2020 2135 2143 2200 2254
2325 2331 2413 2442 2514 2551 3123 3141 3213 3242 3411 3422 4115 4132 4225 4231 4311 4322 5114 5151 5224 5252 5512 5521"""
NEG=set(W4("0012 0102 0201 1001 1010 1315 1332 1423 1524 2135 2254 2325 2413 3123 3141 3411 4132 5114"))
E={x:(-1 if x in NEG else 1) for x in W4(ES)}
P=W4("0344 0455 0533 3034 3350 3505 4053 4404 4540 5045 5303 5430")
PP=W4("0353 0434 0545 3055 3304 3530 4044 4450 4503 5033 5340 5405")
FLIP=["","0344 3505","5303","5430","5045","0533","0455","0344",
 "","0434 3055","0434 5340","0353 4044","0353","0434","0545","3055","0434 5405","5033","5340","5405"]
FACE=lambda c:(P,PP) if c<=8 else (PP,P)      # (used words, unused words) of class c
def signs(c): return [-1 if x in W4(FLIP[c-1]) else 1 for x in FACE(c)[0]]
CERT=json.load(open("certificate.json")); N=32
L=[0,3,4,5]; PAIRS=list(itertools.combinations(range(4),2))
FL=(((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)))
ix=lambda j,l:5*j+L.index(l)                   # phase unknowns: 4 labels and one block phase (index 5j+4) per party
# ---------- Smith form and integer linear algebra ----------
def snf(A):
  A=[list(map(int,r)) for r in A]; m,n=len(A),len(A[0]); A0=[r[:] for r in A]
  U=[[int(i==j) for j in range(m)] for i in range(m)]; W=[[int(i==j) for j in range(n)] for i in range(n)]; t=0
  while t<min(m,n):
    pv=[(abs(A[i][j]),i,j) for i in range(t,m) for j in range(t,n) if A[i][j]]
    if not pv: break
    _,i,j=min(pv); A[t],A[i]=A[i],A[t]; U[t],U[i]=U[i],U[t]
    for M in (A,W):
      for r in M: r[t],r[j]=r[j],r[t]
    for i in range(t+1,m):
      q=A[i][t]//A[t][t]
      if q: A[i]=[x-q*y for x,y in zip(A[i],A[t])]; U[i]=[x-q*y for x,y in zip(U[i],U[t])]
    for j in range(t+1,n):
      q=A[t][j]//A[t][t]
      if q:
        for M in (A,W):
          for r in M: r[j]-=q*r[t]
    if not any(A[i][t] for i in range(t+1,m)) and not any(A[t][j] for j in range(t+1,n)): t+=1
  d=[A[k][k] for k in range(t)]
  X=np.array(U,object)@np.array(A0,object)@np.array(W,object)
  assert all(X[i][j]==(d[i] if i==j and i<t else 0) for i in range(m) for j in range(n))
  return U,W,d
def solve1(F,b):
  """One solution y of A y = b mod 1 (Fractions), or None. F = snf(A)."""
  U,W,d=F; n=len(W); ub=[sum(u*x for u,x in zip(r,b) if u) for r in U]
  if any(Fr(x).denominator!=1 for x in ub[len(d):]): return None
  z=[Fr(ub[i])/d[i] for i in range(len(d))]
  return [sum(W[q][i]*z[i] for i in range(len(d))) for q in range(n)]
def in_rowspan(F,row):
  U,W,d=F; z=[sum(row[q]*W[q][i] for q in range(len(W))) for i in range(len(W))]
  return all(z[i]%d[i]==0 for i in range(len(d))) and not any(z[len(d):])
# ---------- Gaussian integer 2x2 matrices, entries (re,im) ----------
gm=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]); ga=lambda a,b:(a[0]+b[0],a[1]+b[1])
def mm(A,B): return tuple(tuple(ga(gm(A[i][0],B[0][j]),gm(A[i][1],B[1][j])) for j in (0,1)) for i in (0,1))
tr=lambda A:tuple(zip(*A)); dag=lambda A:tuple(tuple((z[0],-z[1]) for z in r) for r in tr(A))
toG=lambda B:tuple(tuple((int(z),0) for z in r) for r in B)
def canon(M):
  f=next(z for r in M for z in r if z!=(0,0)); n=f[0]**2+f[1]**2; out=[]
  for r in M:
    row=[]
    for z in r:
      w=gm(z,(f[0],-f[1])); assert w[0]%n==0 and w[1]%n==0; row.append((w[0]//n,w[1]//n))
    out.append(tuple(row))
  return tuple(out)
ANG={(1,0):0,(1,1):1,(0,1):2,(-1,1):3,(-1,0):4,(-1,-1):5,(0,-1):6,(1,-1):7}
def ratio(M,B):
  """If M = c B with c Gaussian and B a signed permutation matrix: (angle of c in 1/8 turns, |c|^2), otherwise None."""
  c=None
  for i in (0,1):
    for j in (0,1):
      if B[i][j]==(0,0):
        if M[i][j]!=(0,0): return None
      else:
        z=gm(M[i][j],B[i][j])
        if c is None: c=z
        if z!=c: return None
  if c==(0,0): return None
  s=max(abs(c[0]),abs(c[1])); u=(c[0]//s,c[1]//s)
  if (u[0]*s,u[1]*s)!=c or u not in ANG: return None
  return ANG[u],c[0]**2+c[1]**2
nrm=lambda M:sum(z[0]**2+z[1]**2 for z in M[0])          # V V^dagger = nrm * 1 for the matrices used
I2=toG([[1,0],[0,1]]);X2=toG([[0,1],[1,0]]);Y2=toG([[0,1],[-1,0]]);Z2=toG([[1,0],[0,-1]]); PAULI=dict(I=I2,X=X2,Y=Y2,Z=Z2)
CLIFF=[I2]
for M in CLIFF:
  for g in (toG([[1,1],[1,-1]]),(((1,0),(0,0)),((0,0),(0,1)))):
    K=canon(mm(g,M))
    if K not in CLIFF: CLIFF.append(K)
# ---------- blocks of E ----------
def make_blocks(Esg):
  bl={}
  for x,s in Esg.items():
    f=tuple(j for j in range(4) if x[j] in (1,2)); g=tuple(j for j in range(4) if j not in f)
    if len(f)!=2: return None
    bl.setdefault((g,f,x[g[0]],x[g[1]]),[[0,0],[0,0]])[x[f[0]]-1][x[f[1]]-1]=s
  return {k:toG(B) for k,B in bl.items()}
BL=make_blocks(E); BK=list(BL)
A=[[0]*20 for _ in BK]
for r,(g,f,l,m) in enumerate(BK):
  for q in (ix(g[0],l),ix(g[1],m),5*f[0]+4,5*f[1]+4): A[r][q]+=1
wrow=lambda x:[int(any(q==ix(j,x[j]) for j in range(4))) for q in range(20)]
FA=snf(A)
def flat_ok(sg,words):
  """AME test for psi_E + sqrt2 sum(phase_x e_x), any phases: words alone in their rows and columns, integer Gram matrix of E."""
  for r,c in FL:
    M=np.zeros((36,36),int); D=np.zeros((36,36),int)
    for x,s in sg.items(): M[6*x[r[0]]+x[r[1]],6*x[c[0]]+x[c[1]]]=s
    for x in words: D[6*x[r[0]]+x[r[1]],6*x[c[0]]+x[c[1]]]=1
    S=abs(M)+D
    for i,j in zip(*np.nonzero(D)):
      if S[i].sum()!=1 or S[:,j].sum()!=1: return False
    if (M@M.T+2*D@D.T!=2*np.eye(36,dtype=int)).any(): return False
  return True

# ================= CLAIM 1: structure, supports, reduction of real tensors with the exact support =================
ok=flat_ok(E,P) and flat_ok(E,PP) and len(E)==48 and len(BK)==24
bad=dict(E); bad[(0,0,1,2)]*=-1
neg1=not flat_ok(bad,P)
for f in PAIRS:                                  # each pair f carries the four Paulis once, on label pairs disjoint from the words
  g=tuple(j for j in range(4) if j not in f)
  kinds=[next(k for k in PAULI if ratio(BL[b],PAULI[k])) for b in BK if b[1]==f]; lab={(b[2],b[3]) for b in BK if b[1]==f}
  ok&=sorted(kinds)==["I","X","Y","Z"]
  for Q in (P,PP): ok&={(x[g[0]],x[g[1]]) for x in Q}|lab==set(itertools.product(L,L)) and len(lab)==4
nsup=[]
for Q in (P,PP):
  s=np.arange(65536); bit=lambda j,l:(s>>(4*j+L.index(l)))&1
  wt=[sum(bit(j,x[j]) for j in range(4)) for x in Q]
  good=np.all([(w<=1)|(w==4) for w in wt],0); full=sum((w==4).astype(int) for w in wt)
  num=[sum(bit(j,l) for l in L) for j in range(4)]
  one=np.all([n<=1 for n in num],0); lone=sum((n>0).astype(int) for n in num)<=1
  a16=good&(s==65535); a1=good&(full==1)&np.all([n==1 for n in num],0); a0=good&(full==0)&(one|lone)
  ok&=int(good.sum())==int(a16.sum()+a1.sum()+a0.sum()) and int(a1.sum())==12; nsup.append(int(good.sum()))
  # connectivity: moduli equal inside a full word, so all 16 moduli are equal when all labels are present
  comp={(j,l):(j,l) for j in range(4) for l in L}
  def root(a):
    while comp[a]!=a: a=comp[a]
    return a
  for x in Q:
    for j in range(1,4): comp[root((j,x[j]))]=root((0,x[0]))
  ok&=len({root(a) for a in comp})==1
# real tensors with exact support: |entries| on E are forced, signs are ours up to a diagonal unitary
el=list(E); ei={x:i for i,x in enumerate(el)}; norm_rows=[]; eqs=[]
for r,c in FL:
  for u,w in ((r,c),(c,r)):
    rows={}
    for x in el: rows.setdefault((x[u[0]],x[u[1]]),{})[(x[w[0]],x[w[1]])]=ei[x]
    norm_rows+=[[int(i in d.values()) for i in range(48)] for d in rows.values()]
    for a,b in itertools.combinations(rows,2):
      sh=set(rows[a])&set(rows[b]); ok&=len(sh) in (0,2)
      if sh: eqs.append(sorted(q for k in sh for q in (rows[a][k],rows[b][k])))
def rank_p(R,p=2**31-1):
  piv={}
  for r in R:
    r={k:x%p for k,x in r.items() if x%p}
    while r:
      k=min(r)
      if k not in piv:
        i=pow(r[k],-1,p); piv[k]={j:x*i%p for j,x in r.items()}; break
      c=r[k]
      for j,x in piv[k].items():
        y=(r.get(j,0)-c*x)%p
        if y: r[j]=y
        else: r.pop(j,None)
  return len(piv)
ok&=rank_p([dict(enumerate(r)) for r in norm_rows])==48
ok&=all(np.prod([E[el[q]] for q in e])==-1 for e in eqs)
basis={}                                        # kernel over F2 of the homogeneous sign system
for e in eqs:
  r=0
  for q in e: r^=1<<q
  for b in sorted(basis,reverse=True):
    if r>>b&1: r^=basis[b]
  if r: basis[r.bit_length()-1]=r
for b in sorted(basis):                          # reduce completely
  for c in basis:
    if c!=b and basis[c]>>b&1: basis[c]^=basis[b]
free=[q for q in range(48) if q not in basis]; ker=[]
for q in free: ker.append({q}|{b for b in basis if basis[b]>>q&1})
FD=snf([[int(q in [6*j+x[j] for j in range(4)]) for q in range(24)] for x in el])
ok&=len(free)==20 and all(sum(q in k for q in e)%2==0 for k in ker for e in eqs)
ok&=all(solve1(FD,[Fr(int(i in k),2) for i in range(48)]) is not None for k in ker)
claim(1,ok and neg1,"AME for all word phases, Pauli blocks, %s label supports of the stated kinds, exact-support real tensors reduce to E signs (F2 dim %d). Control: flipped sign rejected"%(nsup,len(free)))

# ================= CLAIM 2: local maps S with S psi_E = psi_E that permute the words =================
def label_maps(Q):
  key={(x[0],x[1]):x for x in Q}; S4=[dict(zip(L,p)) for p in itertools.permutations(L)]; out=[]
  for a,b in itertools.product(S4,S4):
    c={};e={}
    for x in Q:
      y=key.get((a[x[0]],b[x[1]]))
      if y is None or c.setdefault(x[2],y[2])!=y[2] or e.setdefault(x[3],y[3])!=y[3]: break
    else:
      if len(set(c.values()))==4==len(set(e.values())): out.append((a,b,c,e))
  return out
def block_solutions(pi):
  """All projective (V_A..V_D) in the Clifford group mapping blocks to phases times blocks, with the phases in 1/8 turns."""
  tg=[BL.get((g,f,pi[g[0]][l],pi[g[1]][m])) for (g,f,l,m) in BK]
  if None in tg: return []
  out=[]
  for VA in CLIFF:
    V=[VA,None,None,None]
    for r,(g,f,l,m) in enumerate(BK):
      if f[0]==0 and V[f[1]] is None: V[f[1]]=canon(tr(mm(dag(mm(VA,BL[BK[r]])),tg[r])))
    ph=[]
    for r,(g,f,l,m) in enumerate(BK):
      q=ratio(mm(mm(V[f[0]],BL[BK[r]]),tr(V[f[1]])),tg[r])
      if q is None or q[1]!=nrm(V[f[0]])*nrm(V[f[1]]): break
      ph.append(Fr(-q[0],8))
    else: out.append((V,ph))
  return out
is_sym=lambda M:M==tr(M); is_anti=lambda M:all(ga(M[i][j],M[j][i])==(0,0) for i in (0,1) for j in (0,1))
ok=len(CLIFF)==24; info=[]; PAT={}; PART={}
for nm,Q in (("P",P),("P2",PP)):
  LM=label_maps(Q); ok&=len(LM)==12; cnt={}
  for pi in LM:
    triv=all(pi[j][l]==l for j in range(4) for l in L); inv=all(pi[j][pi[j][l]]==l for j in range(4) for l in L)
    for V,ph in block_solutions(pi):
      na=sum(map(is_anti,V)); ns=sum(map(is_sym,V)); kind="id" if triv else "involution" if inv else "order>2"
      cnt[kind]=cnt.get(kind,0)+1
      if kind=="involution": ok&=(na==1 and ns==3)           # never four symmetric factors
      if triv:
        s=next(k for k in PAULI if PAULI[k]==V[0]); ok&=all(M==V[0] for M in V)
        y=solve1(FA,ph); ok&=y is not None
        chi=[sum(y[ix(j,x[j])] for j in range(4))%1 for x in Q]; PART[(nm,s)]=(y,ph)
        PAT[(nm,s)]=[(c-chi[0])%1 for c in chi]
  ok&=cnt.get("id")==4 and cnt.get("involution")==12; info.append(cnt)
R0=wrow(P[0]); ok&=all(in_rowspan(FA,[a-b for a,b in zip(wrow(x),R0)]) for x in P+PP)
half=Fr(1,2); ok&=all(c in (0,half) for k in PAT for c in PAT[k])
ok&=all(not any(PAT[("P2",s)]) for s in PAULI) and not any(PAT[("P","I")]) and all(any(PAT[("P",s)]) for s in "XYZ")
neg2=is_anti(Y2) and not is_sym(Y2) and not in_rowspan(FA,R0)
claim(2,ok and neg2,"solutions per face %s, involutions always have exactly one antisymmetric factor, word characters are signs times a uniform phase"%info)

# ================= CLAIM 3: symmetry certificate, twenty representatives cover everything =================
def check_map(g,Q):
  s=g["party"]; pi=[dict(zip(L,p)) for p in g["label"]]; V=[tuple(tuple(tuple(z) for z in r) for r in M) for M in g["V"]]; th=g["phase"]
  if sorted(s)!=[0,1,2,3] or any(sorted(p)!=L for p in g["label"]) or any(M not in CLIFF for M in V): return None
  hit=set()
  for (gg,f,l,m) in BK:
    t={s[gg[0]]:pi[gg[0]][l],s[gg[1]]:pi[gg[1]][m]}; g2=tuple(sorted(t)); f2=tuple(k for k in range(4) if k not in t); k2=(g2,f2,t[g2[0]],t[g2[1]])
    if k2 not in BL: return None
    B=BL[k2] if s[f[0]]<s[f[1]] else tr(BL[k2])
    q=ratio(mm(mm(V[f[0]],BL[(gg,f,l,m)]),tr(V[f[1]])),B)
    if q is None or q[1]!=nrm(V[f[0]])*nrm(V[f[1]]): return None
    if (Fr(q[0],8)+Fr(th[ix(gg[0],l)]+th[ix(gg[1],m)]+th[5*f[0]+4]+th[5*f[1]+4],N)).denominator!=1: return None
    hit.add(k2)
  if len(hit)!=24: return None
  rho=[];chi=[]
  for x in Q:
    y=[0]*4
    for j in range(4): y[s[j]]=pi[j][x[j]]
    if tuple(y) not in Q: return None
    rho.append(Q.index(tuple(y))); chi.append(sum(th[ix(j,x[j])] for j in range(4))%N)
  return rho,chi
def step(m,t):
  o=[0]*12
  for i in range(12): o[m[0][i]]=(t[i]+m[1][i])%N
  return tuple((x-o[0])%N for x in o)
ok=True; info=[]
ALL=[(0,)+t for t in itertools.product((0,N//2),repeat=11)]
for nm,Q,cl in (("P",P,range(1,9)),("P2",PP,range(9,21))):
  mp=[check_map(g,Q) for g in CERT["generators"][nm]]; ok&=None not in mp
  comp={}
  for p in ALL:
    if p in comp: continue
    comp[p]=p; st=[p]
    while st:
      q=st.pop()
      for m in mp:
        z=step(m,q); ok&=all(c in (0,N//2) for c in z)
        if z not in comp: comp[z]=p; st.append(z)
  # a finite set mapped injectively into itself: forward orbits are full orbits
  rp=[]
  for c in cl:
    t=[0 if s>0 else N//2 for s in signs(c)]; rp.append(comp[tuple((x-t[0])%N for x in t)])
  ok&=len(set(rp))==len(rp)==len(set(comp.values())) and len(comp)==2048; info.append(len(rp))
hm={k:check_map(g,P) for k,g in CERT["half"].items()}; ok&=None not in hm.values(); done=0
for s in "XZ":                                   # phases = half of the character pattern, modulo signs and a uniform phase
  want=[int(c*N/2)%(N//2) for c in PAT[("P",s)]]
  done+=any(all((c-m[1][0]-w+want[m[0][0]])%(N//2)==0 for c,w in zip(m[1],[want[r] for r in m[0]])) for m in hm.values())
ok&=done==2
badg=json.loads(json.dumps(CERT["generators"]["P"][0])); badg["phase"][4]=(badg["phase"][4]+1)%N
neg3=check_map(badg,P) is None
claim(3,ok and neg3,"certified maps give %s orbits of 2048 sign patterns per face, one representative in each, and carry both half patterns to signs. Control: altered phase rejected"%info)

# ================= CLAIM 4: kernel of the complex linearization at the twenty representatives =================
IDX=[np.arange(1296).reshape((6,)*4).transpose(r+c).reshape(36,36) for r,c in FL]; fx=lambda x:216*x[0]+36*x[1]+6*x[2]+x[3]
def lin_rows(f,sg,p,extra=()):
  """Rows of h -> h V^T + sg V h^T (upper triangle). extra: diagonal columns appended, given as dicts x->coefficient of D."""
  out=[]
  for k,I in enumerate(IDX):
    nz=[{int(I[a,c]):(c,f[I[a,c]]) for c in range(36) if f[I[a,c]]} for a in range(36)]
    for a in range(36):
      for b in range(a if sg>0 else a+1,36):
        r={}
        for (c,x) in nz[b].values(): q=int(I[a,c]); r[q]=(r.get(q,0)+x)%p
        for (c,x) in nz[a].values(): q=int(I[b,c]); r[q]=(r.get(q,0)+sg*x)%p
        if a==b:
          for e,D in enumerate(extra):
            if D[k][a]: r[1296+e]=D[k][a]
        if r: out.append(r)
  return out
p1=2**31-1; S2=2**16; assert S2*S2%p1==2
def vec(c):
  a=[0]*1296;b=[0]*1296
  for x,s in E.items(): a[fx(x)]=s
  for x,s in zip(FACE(c)[0],signs(c)): b[fx(x)]=s
  return a,b
def orbit_rows(f,sg):
  R=[]; F=np.array(f,object).reshape((6,)*4)
  for j in range(4):
    G=np.moveaxis(F,j,0)
    for a in range(6):
      for b in range(a+1 if sg>0 else a):
        H=np.zeros_like(G); H[a]=H[a]+G[b]
        if a!=b: H[b]=H[b]+sg*G[a]
        h=np.moveaxis(H,0,j).ravel(); R.append({q:int(h[q]) for q in np.flatnonzero(h)})
  return R
ok=True; info={}; LINES={}
for c in range(1,21):
  a,b=vec(c); f=[(x+S2*y)%p1 for x,y in zip(a,b)]; Q,O=FACE(c); ln=CERT["lines"].get(str(c),[]); LINES[c]=ln
  nr=sum(l["kind"]=="real" for l in ln); ni=len(ln)-nr
  for l in ln:                                    # exact: L w = 0 over Z[sqrt2], separately on the two integer parts
    h=np.zeros(1296,int); h[[fx(x) for x in O]]=l["vec"]; sg=1 if l["kind"]=="real" else -1
    for part in (a,b):
      u=np.array(part)
      for I in IDX: M=h[I]@u[I].T; ok&=not (M+sg*M.T).any()
  rJ=rank_p(lin_rows(f,1,p1)); rK=rank_p(lin_rows(f,-1,p1))
  wr=[{fx(x):z for x,z in zip(O,l["vec"]) if z} for l in ln if l["kind"]=="real"]; wi=[{fx(x):z for x,z in zip(O,l["vec"]) if z} for l in ln if l["kind"]=="imag"]
  kr=rank_p(orbit_rows(f,-1)+wr); sy=orbit_rows(f,1); s81=rank_p(sy); ki=rank_p(sy+[{fx(x):1} for x in Q]+wi)
  ok&=kr==60+nr and s81==81 and ki==92+ni and rJ==1296-kr and rK==1296-ki
  info[c]=(1296-rJ,1296-rK)
ok&=sorted(c for c in LINES if LINES[c])==[1,2,9,10,11,12] and all(len(LINES[c])==3 for c in (1,2,9,10,11,12))
claim(4,ok,"ker L = orbit (60+81) + word phases (11) + 3 extra lines in classes 1,2,9,10,11,12. (real,imag) kernel dimensions %s"%sorted(set(info.values())))

# ================= CLAIM 5: second-order obstruction for every symmetric stabilizer element =================
ok=True; neg5=True; FIXED={}
for c in (1,2,9,10,11,12):
  a,b=vec(c); f=[(x+S2*y)%p1 for x,y in zip(a,b)]; Q,O=FACE(c); ln=LINES[c]; D=[]
  for l in ln:
    h=np.zeros(1296,int); h[[fx(x) for x in O]]=l["vec"]; G=[h[I]@h[I].T for I in IDX]
    ok&=all((g==np.diag(np.diag(g))).all() for g in G); D.append([[int(z) for z in np.diag(g)] for g in G])
  sup=[{i for i in range(12) if l["vec"][i]} for l in ln]; ok&=not (sup[0]&sup[1] or sup[0]&sup[2] or sup[1]&sup[2])
  for I in IDX:                                   # different unused words never share a row, so cross terms are off-diagonal, and never a column
    pos=[tuple(int(z[0]) for z in np.nonzero(I==fx(x))) for x in O]; ok&=len({q[0] for q in pos})==12==len({q[1] for q in pos})
  r0=1296-info[c][0]
  for i,j in ((0,1),(0,2),(1,2)): ok&=rank_p(lin_rows(f,1,p1,(D[i],D[j])))==r0+2
  neg5&=rank_p(lin_rows(f,1,p1,D))==r0+2          # all three together are dependent modulo this prime: the test can fail
  nm="P" if c<=8 else "P2"; FIXED[c]={}
  for s in (("I",) if c<=8 else ("I","X","Z")):
    y=PART[(nm,s)][0]; base=sum(y[ix(j,Q[0][j])] for j in range(4)); sg=[]
    for l,su in zip(ln,sup):
      ph={(sum(y[ix(j,O[i][j])] for j in range(4))-base)%1 for i in su}; ok&=len(ph)==1 and ph<={Fr(0),half}
      sg.append((1 if ph=={Fr(0)} else -1)*(1 if l["kind"]=="real" else -1))
    ok&=-1 in sg; FIXED[c][s]=sg
claim(5,ok and neg5,"obstructions pairwise independent, and every symmetric stabilizer element reverses at least one of the three lines. Control: three lines together are not independent")

# ================= CLAIM 6: direct rank at every real form, without the kernel analysis of claims 4 and 5 =================
p2=next(q for q in range(2**31-63,0,-64) if all(q%d for d in range(3,46342,2))) ; assert p2%64==1
z64=next(w for w in (pow(g,(p2-1)//64,p2) for g in range(2,99)) if pow(w,32,p2)==p2-1); inv2=pow(2,-1,p2)
tab={}; good=True; nforms={}; offs={}
c64=np.exp(2j*np.pi*np.arange(64)/64)
def realform(c,y,s,exact):
  """R v for S_j = diag(e(y_l)) + e(y_block) sigma_s, R_j the symmetric square root. y in units of 1/32 turn."""
  z=(lambda k:pow(z64,k%64,p2)) if exact else (lambda k:c64[k%64]); q=p2 if exact else None
  rt2=(z(8)+z(-8))%p2 if exact else 2**.5; hf=inv2 if exact else .5; out={}
  F=[]
  for j in range(4):
    M={l:{l:z(y[ix(j,l)])} for l in L}; w=y[5*j+4]
    if s=="I": M[1]={1:z(w)};M[2]={2:z(w)}
    if s=="Z": M[1]={1:z(w)};M[2]={2:z(w+16)}
    if s=="X": u=z(w)*(1+z(16))*hf; M[1]={1:u,2:u*z(-16)}; M[2]={2:u,1:u*z(-16)}
    F.append(M)
  src=[(x,v) for x,v in E.items()]+[(x,v*rt2) for x,v in zip(FACE(c)[0],signs(c))]
  for x,v in src:
    for a,b,e,g in itertools.product(*[F[j][x[j]].items() for j in range(4)]):
      k=fx((a[0],b[0],e[0],g[0])); t=v*a[1]
      if exact: t%=p2; t=t*b[1]%p2*e[1]%p2*g[1]%p2; out[k]=(out.get(k,0)+t)%p2
      else: out[k]=out.get(k,0)+t*b[1]*e[1]*g[1]
  return out
for c in range(1,21):
  Q,O=FACE(c); nm="P" if c<=8 else "P2"; FB=snf(A+[wrow(x) for x in Q]); d=[abs(x) for x in FB[2]]; good&=len(d)==17 and int(np.prod(d))==16
  tab[c]={}; nforms[c]=0
  for s in (("I",) if c<=8 else ("I","X","Z")):
    y0=solve1(FB,PART[(nm,s)][1]+[Fr(0)]*12); good&=y0 is not None
    for ks in itertools.product(*[range(x) for x in d]):
      y=[y0[q]+sum(Fr(FB[1][q][i]*ks[i],d[i]) for i in range(17) if ks[i]) for q in range(20)]
      yi=[int(t*32)%64 for t in y]; good&=all((t*32).denominator==1 for t in y)
      # yi is taken modulo 2 turns: a consistent choice of the square root of each scalar
      fl=realform(c,yi,s,False); good&=max(abs(t.imag) for t in fl.values())<1e-9; nz={k for k,t in fl.items() if abs(t)>1e-9}
      fe=realform(c,yi,s,True); f=[fe.get(k,0) for k in range(1296)]; good&={k for k in range(1296) if f[k]}==nz
      kd=1296-rank_p(lin_rows(f,1,p2),p2)
      pred=60+(sum(t>0 for t in FIXED[c][s]) if c in FIXED else 0); good&=kd==pred
      std=set(map(fx,E)); offs[std<=nz]=offs.get(std<=nz,0)+1
      tab[c][kd]=tab[c].get(kd,0)+1; nforms[c]+=1
good&=set(nforms[c] for c in range(1,9))=={16} and set(nforms[c] for c in range(9,21))=={48}
claim(6,good,"16 or 48 symmetric stabilizer elements per class, all %d real forms are real, direct kernel dimension as predicted (%s), %d forms leave the support E"%(sum(nforms.values()),{c:tab[c] for c in (1,2,9,12,13)},offs.get(False,0)))
print("time %.0f s"%(time.time()-t0)); sys.exit(1 if FAILED else 0)
E
(time python3 -I verify.py) 2>&1 | cut -c1-500
````

### TOOL RESULT  2026-12-24T23:49:11

````
CLAIM 1: PASS  AME for all word phases, Pauli blocks, [118, 118] label supports of the stated kinds, exact-support real tensors reduce to E signs (F2 dim 20). Control: flipped sign rejected  [0s]
CLAIM 2: PASS  solutions per face [{'id': 4, 'order>2': 32, 'involution': 12}, {'id': 4, 'order>2': 32, 'involution': 12}], involutions always have exactly one antisymmetric factor, word characters are signs times a uniform phase  [0s]
CLAIM 3: PASS  certified maps give [8, 12] orbits of 2048 sign patterns per face, one representative in each, and carry both half patterns to signs. Control: altered phase rejected  [0s]
CLAIM 4: PASS  ker L = orbit (60+81) + word phases (11) + 3 extra lines in classes 1,2,9,10,11,12. (real,imag) kernel dimensions [(60, 92), (60, 95), (62, 93)]  [3s]
CLAIM 5: PASS  obstructions pairwise independent, and every symmetric stabilizer element reverses at least one of the three lines. Control: three lines together are not independent  [4s]
CLAIM 6: PASS  16 or 48 symmetric stabilizer elements per class, all 704 real forms are real, direct kernel dimension as predicted ({1: {60: 16}, 2: {62: 16}, 9: {60: 16, 62: 32}, 12: {62: 48}, 13: {60: 48}}), 192 forms leave the support E  [38s]
time 38 s

real	0m38.295s
user	0m38.241s
sys	0m0.020s
````

### TOOL CALL Bash  2026-12-24T23:50:05

````
command:
cd /WORK/out
cat >> ../notes.md <<'E'
out/verify.py written, all 6 claims PASS in 38 s (one core). Proof uses an elementary estimate instead of curve selection (e + m split, PF(e)>=c|e|^2).
Next: out/src/independent_test.py (random search for real forms, perturb+project), then proof.md etc.
E
cat > src/independent_test.py <<'E'
"""Independent floating-point test. Shares no code and no lemma with verify.py. Usage: python3 -I independent_test.py CLASS SECONDS
1. Random starts U in U(6)^4, Levenberg-Marquardt on Im(U v) = 0. Each solution is a real AME tensor Phi in the class.
2. S_j = U_j^T U_j is compared with the theorem: S_j diagonal on labels 0,3,4,5, and I, X or Z type on labels 1,2.
3. Phi + noise is projected back to the real AME set (LM), then fitted by (O1,O2,O3,O4) Phi with O_j orthogonal. The misfit is reported."""
import sys, time, numpy as np
c=int(sys.argv[1]); T1=time.time()+float(sys.argv[2]); rng=np.random.default_rng(1000+c)
tab="""-12+21 -02+20 -01+10 *44 *55 *33|-01-10 +00+54 +35+43 -15-32 -23+41 -24+52|+02+20 -35+43 +00-54 -25+31 -13+42 +14+51|*34 -23-41 +13+42 *50 -11+22 *05|*53 +15-32 +25+31 +11+22 *04 *40|*45 -14+51 +24+52 *03 *30 +12+21"""
v=np.zeros((6,)*4); wd=[]
for a,row in enumerate(tab.split("|")):
  for b,s in enumerate(row.split()):
    if s[0]=="*": wd.append((a,b,int(s[1]),int(s[2])))
    else:
      for q in (s[:3],s[3:]): v[a,b,int(q[1]),int(q[2])]=1 if q[0]=="+" else -1
if c>8: wd=[tuple(map(int,x)) for x in "0353 0434 0545 3055 3304 3530 4044 4450 4503 5033 5340 5405".split()]
fl=["","0344 3505","5303","5430","5045","0533","0455","0344","","0434 3055","0434 5340","0353 4044","0353","0434","0545","3055","0434 5405","5033","5340","5405"][c-1].split()
for x in wd: v[x]=2**.5*(-1 if "%d%d%d%d"%x in fl else 1)
v/=2**.5                                             # flattenings are orthogonal matrices
app=lambda M,t,j:np.moveaxis(np.tensordot(M,t,(1,j)),0,j)
def allapp(U,t):
  for j in range(4): t=app(U[j],t,j)
  return t
HB=[]                                                # basis of i*Hermitian
for a in range(6):
  for b in range(a+1):
    M=np.zeros((6,6),complex); M[a,b]=M[b,a]=1j; HB.append(M)
    if a!=b: M=np.zeros((6,6),complex); M[a,b]=1; M[b,a]=-1; HB.append(M)
AB=[M.real for M in HB if abs(M.real).max()>0]
def ex(X):
  w,Q=np.linalg.eigh(-1j*X); return (Q*np.exp(1j*w))@Q.conj().T
def ortho(X): 
  u,_,w=np.linalg.svd(X); return u@w
def real_search():
  U=[np.linalg.qr(rng.normal(size=(6,6))+1j*rng.normal(size=(6,6)))[0] for _ in range(4)]; mu=1.; t=allapp(U,v); r=t.imag.ravel(); f=r@r
  for it in range(250):
    J=np.array([app(B,t,j).imag.ravel() for j in range(4) for B in HB]); H=J@J.T; g=J@r
    for _ in range(12):
      d=-np.linalg.solve(H+mu*np.eye(144),g); U2=[ex(sum(x*B for x,B in zip(d[36*j:36*j+36],HB)))@U[j] for j in range(4)]
      t2=allapp(U2,v); r2=t2.imag.ravel(); f2=r2@r2
      if f2<f: mu=max(mu/4,1e-12); break
      mu*=4
    else: return None
    U,t,r=U2,t2,r2; done=f-f2<1e-7*f and f>1e-3; f=f2
    if f<1e-24: return U,t.real
    if done: return None
  return None
PM=((0,1,2,3),(0,2,1,3),(0,3,1,2)); ID=[np.arange(1296).reshape((6,)*4).transpose(p).reshape(36,36) for p in PM]; iu=np.triu_indices(36)
def F(h): return np.concatenate([(h[I]@h[I].T-np.eye(36))[iu] for I in ID])
def project(h):
  h=h.copy(); r=F(h); mu=1e-3; f=r@r; n=len(iu[0])
  for it in range(60):
    JT=np.zeros((1296,3*n))
    for k,I in enumerate(ID):
      M=h[I]; q=np.arange(n)+k*n
      for s in range(36):
        np.add.at(JT,(I[iu[0],s],q),M[iu[1],s]); np.add.at(JT,(I[iu[1],s],q),M[iu[0],s])
    H=JT@JT.T; g=JT@r; H[np.diag_indices(1296)]+=mu*1.
    h2=h-np.linalg.solve(H,g); r2=F(h2); f2=r2@r2
    if f2<f: h,r,f=h2,r2,f2; mu=max(mu*.1,1e-10)
    else: mu*=10
    if f<1e-22 or mu>1e6: break
  return h,f
def fit(Phi,w):
  O=[np.eye(6)]*4; last=9
  for it in range(4000):
    for j in range(4):
      t=Phi
      for k in range(4):
        if k!=j: t=app(O[k],t,k)
      O[j]=ortho(np.moveaxis(w,j,0).reshape(6,-1)@np.moveaxis(t,j,0).reshape(6,-1).T)
    e=np.linalg.norm(app(O[j],t,j)-w)
    if abs(last-e)<1e-13: break
    last=e
  return e
tries=found=0; types={}; bad=0; tests=[]
while time.time()<T1:
  tries+=1; q=real_search()
  if q is None: continue
  found+=1; U,Phi=q; ty=[]
  for M in U:
    S=M.T@M; Q=[0,3,4,5]; X=S[np.ix_(Q,Q)]; Y=S[1:3,1:3]; Y=Y/np.exp(1j*np.angle(Y.ravel()[np.argmax(abs(Y).ravel()>.5)]))
    off=max(abs(X-np.diag(np.diag(X))).max(),abs(S[np.ix_(Q,[1,2])]).max()); k=[n for n,Z in (("I",np.eye(2)),("X",np.eye(2)[::-1]),("Z",np.diag([1,-1]))) if abs(Y-Z).max()<1e-5]
    ty.append(k[0] if k and off<1e-5 else "BAD")
  ty="".join(ty); types[ty]=types.get(ty,0)+1; bad+=len(set(ty))!=1 or "B" in ty
  if len(tests)<6 and time.time()<T1-15:
    noise=rng.normal(size=1296); noise*=.02*6/np.linalg.norm(noise); w,f=project(Phi.ravel()+noise); tests.append((f**.5,np.linalg.norm(w-Phi.ravel())/6,fit(Phi,w.reshape((6,)*4))/6))
print("class",c,"starts",tries,"real forms found",found,"types",types,"outside theorem",bad)
for t in tests: print("   residual %.1e  moved %.1e  misfit to O(6)^4 orbit %.1e"%t)
E
cd src; export OMP_NUM_THREADS=1; for c in $(seq 1 20); do timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1 & done; wait; head -qn 1 ../runs/independent_*.log; tail -qn 1 ../runs/independent_*.log | sort | uniq -c | sort -k9 | tail -22

timeout:
200000
````

### TOOL CALL Bash  2026-12-24T23:50:06

````
command:
python3 -I /TOOLS/list_issues.py PC-13817 | head -5; python3 -I /TOOLS/read_paper.py 2610.16673 --grep "family" | cut -c1-220 | head -40
````

### TOOL RESULT  2026-12-24T23:51:26

````
[1]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[2]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[3]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[4]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[6]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[7]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[9]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[11]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[12]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[13]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[14]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[15]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[16]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[18]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[19]-  Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[20]+  Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[5]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[8]   Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[17]+  Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
[10]+  Done                    timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1
class 1 starts 170 real forms found 7 types {'IIII': 7} outside theorem 0
class 10 starts 264 real forms found 20 types {'ZZZZ': 6, 'XXXX': 9, 'IIII': 5} outside theorem 0
class 11 starts 213 real forms found 15 types {'XXXX': 6, 'ZZZZ': 5, 'IIII': 4} outside theorem 0
class 12 starts 165 real forms found 8 types {'ZZZZ': 4, 'IIII': 3, 'XXXX': 1} outside theorem 0
class 13 starts 224 real forms found 18 types {'ZZZZ': 6, 'IIII': 8, 'XXXX': 4} outside theorem 0
class 14 starts 257 real forms found 20 types {'IIII': 9, 'XXXX': 7, 'ZZZZ': 4} outside theorem 0
class 15 starts 225 real forms found 21 types {'ZZZZ': 7, 'XXXX': 5, 'IIII': 9} outside theorem 0
class 16 starts 243 real forms found 20 types {'ZZZZ': 8, 'XXXX': 3, 'IIII': 9} outside theorem 0
class 17 starts 350 real forms found 33 types {'XXXX': 11, 'ZZZZ': 14, 'IIII': 8} outside theorem 0
class 18 starts 217 real forms found 29 types {'IIII': 9, 'XXXX': 13, 'ZZZZ': 7} outside theorem 0
class 19 starts 212 real forms found 18 types {'ZZZZ': 7, 'XXXX': 4, 'IIII': 7} outside theorem 0
class 2 starts 150 real forms found 4 types {'IIII': 4} outside theorem 0
class 20 starts 252 real forms found 19 types {'XXXX': 4, 'ZZZZ': 9, 'IIII': 6} outside theorem 0
class 3 starts 166 real forms found 6 types {'IIII': 6} outside theorem 0
class 4 starts 168 real forms found 4 types {'IIII': 4} outside theorem 0
class 5 starts 169 real forms found 4 types {'IIII': 4} outside theorem 0
class 6 starts 169 real forms found 5 types {'IIII': 5} outside theorem 0
class 7 starts 164 real forms found 4 types {'IIII': 4} outside theorem 0
class 8 starts 167 real forms found 6 types {'IIII': 6} outside theorem 0
class 9 starts 198 real forms found 14 types {'IIII': 7, 
[... 1539 more characters cut ...]
````

### TOOL RESULT  2026-12-24T23:51:26

````
0 issue(s) name PC-13817
    7: Absolutely maximally entangled states of four six-level systems, AME$(4,6)$, are the quantum solutions of Euler's problem of the thirty-six officers. Until recently all reported solutions were complex, and it was 
   27: eigenspace of an order-$4$ local symmetry, and on their support the AME conditions become linear. We derive two closed-form families of AME$(4,6)$ states that meet at one of these states: a $10$-parameter family t
   28: is supported on $72$ basis states, and an $11$-parameter family on $60$ basis states. At each of its two ends the first family loses $12$ coefficients, and the AME states on the remaining $60$ basis states
   29: form an $11$-parameter family: the second family at one end, and an analogous family at the other. These two $60$-term families contain $4096$ real AME states up to diagonal local unitaries, $1024$ of which are li
   64: In Sec. IV two continuous families of AME$(4,6)$ states are presented in closed form, with supports on $72$ and $60$ basis states. The two families meet at the real state. In Sec. V we show that the families allow
  209: is an upper bound on the number of parameters, modulo local unitaries, of any family of AME states through $\lvert\Phi\rangle$,
  419: local unitary that maps a state of the family to another must fix the coefficients on $E$, and on $P\cup P^{\prime}$ it then acts
  799: class $7$, and the one-parameter phase family of Ref. [ 22 ] is a curve in $\mathcal{F}_{60}$. The 96-term real
  820: outside the families: about one in eight search hits lies on a $3$-parameter family of complex AME states with $348$
  822: (numerical). Whether it is related to the Hadamard family of Ref. [ 13 ] or to the real state of
  958: bound on the number of parameters, modulo local unitaries, of any family of
````

### TOOL CALL Bash  2026-12-24T23:51:31

````
command:
cd /WORK/out/runs; cat independent_*.log | grep misfit | awk '{print $NF}' | sort -g | tail -1; cat independent_*.log | grep -c misfit; cat independent_*.log | awk '/starts/{s+=$4;f+=$8}END{print s,f}'
python3 -I /TOOLS/read_paper.py 2610.16673 --lines 330-480 | cut -c1-420
````

### TOOL RESULT  2026-12-24T23:51:31

````
1.0e-06
101
4143 275
  330: $\displaystyle P_{2}$
  331: $\displaystyle=\{0455,3034,4540,5303\},$
  332: 
  333: $\displaystyle P_{3}$
  334: $\displaystyle=\{0533,3350,4404,5045\},$
  335: 
  336: $\displaystyle P^{\prime}_{1}$
  337: $\displaystyle=\{0353,3530,4044,5405\},$
  338: 
  339: $\displaystyle P^{\prime}_{2}$
  340: $\displaystyle=\{0434,3055,4503,5340\},$
  341: 
  342: $\displaystyle P^{\prime}_{3}$
  343: $\displaystyle=\{0545,3304,4450,5033\}.$
  344: 
  345: The mixed blocks join the quartets in a regular way: for all $k$ and $l$, exactly two of them contain states of $P_{k}$
  346: and $P^{\prime}_{l}$, and their pairs split $P_{k}$ into two pairs $p,\bar{p}$ and $P^{\prime}_{l}$ into two pairs $q,\bar{q}$, where partner
  347: pairs have the same first indices [ 23 ] . With $\alpha(p)$ the sum of $\alpha$ over $p$, Eq. ( 5 )
  348: for these two blocks reads
  349: 
  350: $\alpha(p)\equiv\beta(q)+\pi,\qquad\alpha(\bar{p})\equiv\beta(\bar{q})+\pi.$
  351: 
  352: (7)
  353: 
  354: We call the AME states with support exactly $E\cup P$ or $E\cup P^{\prime}$ the two faces ,
  355: $\mathcal{F}_{60}$ and $\mathcal{F}_{60}^{\prime}$. Eq. ( 3 ) covers both faces at $\delta=\pm 1$, but a face is more
  356: than the set of limits of the states with $|\delta|<1$: by Proposition 2 (c), the AME states with
  357: support $E\cup P\cup P^{\prime}$ reach each face only along a $9$-dimensional subtorus.
  358: 
  359: Figure 2: The three reshapings of $\sqrt{72}\,\lvert\Psi_{0}(0,\pi/2)\rangle$, a uniform-amplitude state of $\mathcal{F}_{72}^{+}$, for the
  360: bipartitions $12|34$, $13|24$ and $14|23$. Top: natural order. Bottom: rows and columns permuted into $18$ blocks
  361: of size $2\times 2$: six with the entries $+1$ of $P$ on the diagonal and $+i$ of $P^{\prime}$ off it, then the $12$ blocks
  362: of $E$, ordered as in Fig. 1 . As $\delta\to 1$ the $P^{\prime}$ entries vanish, the $P$ entries grow to
  363: $\sqrt{2}$, and the picture becomes Fig. 1 .
  364: 
  365: $\delta$ $1$ $0$ $-1$ $\mathcal{F}_{60}^{\prime}$ $\mathcal{C}^{\prime}$ $\mathcal{F}_{72}^{-}$ $\mathcal{F}_{72}^{+}$ four imaginary $\mathcal{F}_{60}$ $\mathcal{C}$ $\lvert\psi\rangle$ $9$ $9$ $10$ $9$ $\lvert\psi_{-}\rangle$
  366: Figure 3: The families of Proposition 2 , with $\delta$ running vertically. The faces $\mathcal{F}_{60}$
  367: ($\delta=1$) and $\mathcal{F}_{60}^{\prime}$ ($\delta=-1$) are $11$-dimensional phase tori. The components $\mathcal{F}_{72}^{+}$
  368: (front) and $\mathcal{F}_{72}^{-}$ (back) are $10$-dimensional and complex conjugate to each other. Both join the
  369: $9$-torus $\mathcal{C}\subset\mathcal{F}_{60}$, on which the sums of $\alpha$ over $P_{1}$, $P_{2}$ and $P_{3}$ agree, to the
  370: corresponding $9$-torus $\mathcal{C}^{\prime}\subset\mathcal{F}_{60}^{\prime}$. The eight branches through $\lvert\psi\rangle$, four in each
  371: component, cross the slice $\delta=0$ of uniform amplitudes (dashed). Up to diagonal local unitaries they end at four
  372: real states, each reached by one branch from each component: $\lvert\psi_{-}\rangle$ and the states obtained from it by negating
  373: the coefficients on $P^{\prime}_{1}$, $P^{\prime}_{2}$ or $P^{\prime}_{3}$ (numbers: their classes, Theorem 1 ). Dotted: a path in
  374: $\mathcal{F}_{72}^{+}$ from a uniform state with four imaginary coefficients to $\lvert\psi\rangle$.
  375: 
  376: ###### Proposition 2 .
  377: 
  378: (a) Up to diagonal local unitaries, the AME states with support exactly $E\cup P\cup P^{\prime}$ are the states
  379: $\lvert\Psi_{\delta}(\alpha,\beta)\rangle$ with $|\delta|<1$ that satisfy Eq. ( 5 ). They form two components
  380: $\mathcal{F}_{72}^{\pm}\ni\lvert\Psi_{\delta}(0,\pm\pi/2)\rangle$, exchanged by complex conjugation, with $10$ parameters each.
  381: (b) Up to diagonal local unitaries, the AME states with support exactly $E\cup P$ are the states
  382: $\lvert\Psi_{1}(\alpha)\rangle$, with $11$ parameters, and those wi
[... 9666 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-24T23:51:32

````
query:
real AME(4,6) states isolated modulo local orthogonal transformations every real state of the twenty classes stabilizer 2-unitary order 36

mode:
extended
````

### TOOL CALL WebSearch  2026-12-24T23:51:33

````
query:
github.io OR Zenodo "AME(4,6)" real states "isolated" local orthogonal equivalence real forms 36 officers 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-24T23:51:34

````
query:
real points of a complex local unitary orbit symmetric unitary U^T U stabilizer real orthogonal orbits finitely many tensors real forms isolated

mode:
standard
````

### TOOL RESULT  2026-12-24T23:51:39

````
Web search results for query: "github.io OR Zenodo "AME(4,6)" real states "isolated" local orthogonal equivalence real forms 36 officers 2026"

Links: [{"title":"Euler's thirty-six officers need not all be entangled: real AME(4,6), families and classification","url":"https://arxiv.org/pdf/2610.16673"},{"title":"Absolutely maximally entangled states in composite dimensions beyond product constructions","url":"https://arxiv.org/pdf/2612.00509"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2411.04096"},{"title":"Geomagic Square Representation of a Real AME$(4, 6)$ State","url":"https://arxiv.org/pdf/2610.16882"},{"title":"arxiv.org","url":"https://arxiv.org/html/2411.04096v1"},{"title":"Identifying local unitary equivalence based on reduction of quantum states","url":"https://arxiv.org/pdf/2607.20266"},{"title":"Classification of four-qubit pure codes and five-qubit absolutely maximally entangled states","url":"https://arxiv.org/html/2507.02185v3"},{"title":"Classification of four-qubit pure codes and five-qubit absolutely maximally entangled states","url":"https://arxiv.org/html/2507.02185v2"},{"title":"Absolutely maximally entangled state equivalence and the construction of infinite quantum solutions to the problem of 36 officers of Euler","url":"https://arxiv.org/pdf/2212.06737"},{"title":"Absolutely Maximally Entangled states, combinatorial designs and multi-unitary matrices","url":"https://arxiv.org/pdf/1506.08857"}]

I ran one search. I dropped the "github.io OR Zenodo" operators and the "36 officers" and "2026" terms from the query, so no github.io or Zenodo pages came up. The results were mostly arXiv papers.

- **Main match (arXiv 2610.16673):** This paper, titled "Euler's thirty-six officers need not all be entangled: real AME(4,6), families and classification," classifies real AME(4,6) states. Its Theorem 1 says the 4096 real AME(4,6) states with support $E \cup P$ or $E \cup P'$ fall into exactly 20 classes under local unitaries and permutations of the parties: 8 on $\mathcal{F}_{60}$ and 12 on $\mathcal{F}'_{60}$. Its Proposition 3 states that every real AME(4,6) state with support $E \cup P$ or $E \cup P'$ is isolated among real AME states modulo local orthogonal transformations. This is the isolation result you asked about.
- **Related construction (arXiv 2610.16882, Bruzda):** This paper builds a real AME(4,6) state from a table of signed Pauli matrices. It notes that all previously known AME(4,6) representatives have complex entries. Its local unitary equivalence is left out of scope.
- **Context (arXiv 2612.00509):** This paper says that for four six-level parties infinitely many inequivalent AME states are known, including real ones. It also refers to first-order deformation tests for AME(4,6) states.

I did not verify the Theorem 1 class counts or Proposition 3 against the full papers. These are excerpts from search snippets. If you need Zenodo or github.io sources, those would need a separate search.


````

### TOOL RESULT  2026-12-24T23:51:40

````
Web search results for query: "real AME(4,6) states isolated modulo local orthogonal transformations every real state of the twenty classes stabilizer 2-unitary order 36"

Links: [{"title":"Geomagic Square Representation of a Real AME$(4, 6)$ State","url":"https://www.alphaxiv.org/abs/2610.16882"},{"title":"Geomagic Square Representation of a Real AME(4, 6) State","url":"https://arxiv.org/pdf/2610.16882"},{"title":"Geomagic Square Representation of a Real AME(4,6) State","url":"https://arxiv.org/html/2610.16882"},{"title":"Euler’s thirty-six officers need not all be entangled:real AME(4,6), families and classification","url":"https://arxiv.org/html/2610.16673"},{"title":"Fractional and quantum Latin squares: real solutions of quantum 36 officers problem","url":"https://arxiv.org/pdf/2610.17170"},{"title":"Euler's thirty-six officers need not all be entangled: real AME(4,6), families and classification","url":"https://arxiv.org/pdf/2610.16673"},{"title":"Fractional and quantum Latin squares:real solutions of quantum 36 officers problem","url":"https://arxiv.org/html/2610.17170v1"},{"title":"GitHub - palashpandya/real-ame46: Real AME(4,6) state: families, symmetry, and classification of real points (companion code) · GitHub","url":"https://github.com/palashpandya/real-ame46"},{"title":"Absolutely maximally entangled states in composite dimensions beyond product constructions","url":"https://arxiv.org/pdf/2612.00509"},{"title":"Fractional and quantum Latin squares: real solutions of quantum 36 officers problem","url":"https://www.alphaxiv.org/abs/2610.17170"}]

The search turned up a 2026 arXiv paper (2610.16673, "Euler's thirty-six officers need not all be entangled") that matches your query closely.

- **Construction:** The paper gives a real AME(4,6) state with 60 nonzero coefficients, all in {±1, √2}/√72. The reshaped matrix U(ij),(kl) = 6ψijkl is a real orthogonal 2-unitary matrix of order 36.
- **Classification:** Among real states with the two 60-term supports, the paper counts 4096 states, which fall into exactly 20 classes under local unitaries and permutations of the parties: 8 on F60 and 12 on F′60.
- **Isolation:** Every real AME(4, 6) state with support E∪P or E∪P′ is isolated among real AME states modulo local orthogonal transformations. The companion GitHub repository describes the same result and says the 20 classes are pairwise inequivalent, with a rigorous interval-arithmetic proof.
- **Real-orthogonal count:** When only real orthogonal maps are allowed, the paper reduces the count to 512 states, mapped by local sign changes, basis permutations and party permutations.
- **Pictorial version:** A separate arXiv paper (2610.16882) applies local Hadamard-based orthogonal maps to the same kind of state, producing a representative with 152 nonzero entries, and uses it to build a hexagon-based "geomagic square" with 36 pairwise non-congruent pieces. Every two-party reduction is I36/36, which implies the state is AME(4, 6).
- **Sparse version:** A third paper (2610.17170) reports a sparse representative with 96 nonzero amplitudes, obtained by a local orthogonal change of basis from a cyclic-shift construction.

I did not check the 2026 preprints against peer-reviewed publications, and the sparse-representative counts (152 versus 96) come from different local bases rather than conflicting results.


````

### TOOL RESULT  2026-12-24T23:51:40

````
Web search results for query: "real points of a complex local unitary orbit symmetric unitary U^T U stabilizer real orthogonal orbits finitely many tensors real forms isolated"

Links: [{"title":"Classification of real and complex 3-qutrit states","url":"https://arxiv.org/pdf/2305.01270"},{"title":"Semialgebraic Dimension and Truncated Toeplitz Models for Complex Symmetric Matrices","url":"https://arxiv.org/pdf/2607.14019"},{"title":"Symmetric states: local unitary equivalence via stabilizers","url":"https://arxiv.org/pdf/1007.3920"},{"title":"Orbits of real semisimple Lie groups","url":"https://ar5iv.arxiv.org/html/1704.06097"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1703.05288v1"},{"title":"Local Deterministic Transformations of Three-Qubit Pure States","url":"https://arxiv.org/pdf/quant-ph/0110179"},{"title":"The stabilizers for the action of orthogonal similarity on symmetric matrices and orthogonal $*$-conjugacy on Hermitian matrices","url":"https://arxiv.org/pdf/2006.15235"},{"title":"Asymmetric quantum cloning on orthogonal orbits and four-mode fermionic states","url":"https://arxiv.org/pdf/2609.22047"},{"title":"Dimensions of generic local orbits of multipartite quantum systems","url":"https://arxiv.org/pdf/quant-ph/0608124"},{"title":"Unitary Groups as Stabilizers of Orbits","url":"https://arxiv.org/pdf/1703.05288"}]

The search didn't turn up a source that directly addresses your exact question (finitely many real forms, isolated points), but a few results touch on the underlying mechanism.

- **Galois cohomology counts real orbits.** In a classification of real and complex 3-qutrit states, the authors determine which complex orbits have real points by computing the first Galois cohomology H^1 of the relevant (component) group. By Criterion 5.6 have H^1Z = 1, so each complex orbit of a_1u_1 + a_2u_2 with a_i real corresponds to exactly one real orbit. A trivial H^1 for the stabilizer means each complex orbit with real points contains a single real orbit, so the real forms are controlled by H^1 of the stabilizer.

- **Unitary-to-orthogonal reduction.** A paper on symmetric unitary equivalence shows that every complex symmetric representative in the unitary orbit of M lies in the real orthogonal orbit {R^T M R : R ∈ O(n, ℝ)}. This is the step that links the unitary and real orthogonal actions in your query. The argument uses a symmetric unitary square root W of Q = VV^T that commutes with M.

- **Real loci of orbits (general theory).** Cupit-Foutou's work on real semisimple groups acting on real loci of complex symmetric spaces describes orbits on real points via Galois cohomology, and it is a patch to Borel and Ji's classification. This is the general framework, but I did not confirm from these results that it gives finiteness or isolation in your setting.

For a direct answer on finiteness of real forms, the 3-qutrit paper's Galois-cohomology approach is the most relevant lead. I'd suggest checking its treatment of stabilizers with nontrivial H^1, since that is where extra real forms would appear.


````

### TOOL CALL Bash  2026-12-24T23:51:55

````
command:
cd /WORK/out
python3 -I - <<'E'
s=open('verify.py').read()
s=s.replace('Run: python3 -I verify.py   (from this folder, reads certificate.json)','Run: python3 -I verify.py [JOBS]   (from this folder, reads certificate.json. JOBS > 1 only splits claim 6 over processes)')
a=s.index("for c in range(1,21):\n  Q,O=FACE(c); nm=\"P\" if c<=8 else \"P2\"; FB="); b=s.index("good&=set(nforms[c] for c in range(1,9))")
body=s[a:b].split("\n")
new=["def direct(c):","  good=True; tab={}; count=0; offs=0"]
for l in body[1:]:
  if not l: continue
  l=l.replace("tab[c]={}; nforms[c]=0","pass").replace("std=set(map(fx,E)); offs[std<=nz]=offs.get(std<=nz,0)+1","offs+=not set(map(fx,E))<=nz").replace("tab[c][kd]=tab[c].get(kd,0)+1; nforms[c]+=1","tab[kd]=tab.get(kd,0)+1; count+=1")
  new.append(l)
new+=["  return good,tab,count,offs",
"JOBS=int(sys.argv[1]) if len(sys.argv)>1 else 1",
"if JOBS>1:","  import multiprocessing as mp","  with mp.get_context('fork').Pool(JOBS) as pool: RES=pool.map(direct,range(1,21),chunksize=1)",
"else: RES=[direct(c) for c in range(1,21)]",
"for c,(g,t,n,o) in enumerate(RES,1): good&=g; tab[c]=t; nforms[c]=n; offs[False]=offs.get(False,0)+o",""]
s=s[:a]+"\n".join(new)+s[b:]
open('verify.py','w').write(s)
E
time python3 -I verify.py 20 | tail -2 | cut -c1-400; (python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; cut -c1-60 check_output.txt)
# negative end-to-end: tampered data must fail
mkdir -p /tmp/neg13817 && cd /tmp/neg13817 && cp /WORK/out/certificate.json . && sed 's/"0344 0455 0533 3034/"0345 0455 0533 3034/' /WORK/out/verify.py > v1.py && sed 's/"","0344 3505","5303"/"0344","0344 3505","5303"/' /WORK/out/verify.py > v2.py; for v in v1 v2; do timeout 100 python3 -I $v.py 20 2>&1 | cut -c1-90 | tail -4; done

timeout:
200000
````

### TOOL RESULT  2026-12-24T23:52:45

````
CLAIM 6: PASS  16 or 48 symmetric stabilizer elements per class, all 704 real forms are real, direct kernel dimension as predicted ({1: {60: 16}, 2: {62: 16}, 9: {60: 16, 62: 32}, 12: {62: 48}, 13: {60: 48}}), 192 forms leave the support E  [6s]
time 6 s

real	0m6.019s
user	0m38.794s
sys	0m0.348s
exit 0
CLAIM 1: PASS  AME for all word phases, Pauli blocks, [118, 
CLAIM 2: PASS  solutions per face [{'id': 4, 'order>2': 32, 
CLAIM 3: PASS  certified maps give [8, 12] orbits of 2048 si
CLAIM 4: PASS  ker L = orbit (60+81) + word phases (11) + 3 
CLAIM 5: PASS  obstructions pairwise independent, and every 
CLAIM 6: PASS  16 or 48 symmetric stabilizer elements per cl
time 38 s
  File "/tmp/neg13817/v1.py", line 263, in step
    for i in range(12): o[m[0][i]]=(t[i]+m[1][i])%N
                                         ~^^^
TypeError: 'NoneType' object is not subscriptable
CLAIM 4: FAIL  ker L = orbit (60+81) + word phases (11) + 3 extra lines in classes 1,2,9,1
CLAIM 5: PASS  obstructions pairwise independent, and every symmetric stabilizer element r
CLAIM 6: PASS  16 or 48 symmetric stabilizer elements per class, all 704 real forms are re
time 6 s
Shell cwd was reset to /WORK
````

## ASSISTANT  2026-12-24T23:53:15

Tampered data makes the checker fail, as it should. Now I'm writing the deliverables.

### TOOL CALL Bash  2026-12-24T23:54:27

````
command:
cd /WORK/out
cat > proof.md <<'E'
# Every real AME(4,6) tensor in the twenty sparse classes is isolated modulo O(6)^4

## 1. Setting and results

Labels run over 0,...,5 on each of four parties. Write Q for one of the two word sets P, P', and O for the other one. Tensors are scaled by
6√2, so an AME tensor w has three reshapings W_1, W_2, W_3 (36 by 36, for the splits 12|34, 13|24, 14|23) with W_k W_k^† = 2·1.
The scaling is a common factor and does not affect the question.

Let ψ_E be the vector with the entries ±1 on E of the source state (arXiv 2610.16673, Table 1. The signs are listed in `verify.py`).
For θ in R^Q put

  v_θ = ψ_E + √2 Σ_{x in Q} e^{iθ_x} e_x.

These are the two complex families (faces) of the source. If all e^{iθ_x} are ±1, then v_θ is real, and we call θ a sign pattern.
LU means a product of four unitaries of size 6. "Equivalent" means equivalent under LU maps and permutations of the parties.

**Theorem A.** Let Φ be a real tensor that is equivalent to v_θ for some θ in R^Q, Q = P or P'. Then there is r > 0 such that every real AME
tensor within distance r of Φ equals (O_1⊗O_2⊗O_3⊗O_4)Φ with O_j in O(6).

**Theorem B.** A member v_θ of either family is equivalent to a real tensor if and only if it is equivalent to one of the twenty real
representatives of the source (its Table 2).

**Corollary (answer to the question: yes).** Every real tensor in any of the twenty classes is isolated modulo O(6)^4, whatever its support.

Proof of the corollary. By Lemma 1 below, every real AME tensor with exact support E ∪ Q is LU equivalent to some v_θ. So every tensor in one of
the twenty classes is equivalent to some v_θ, and Theorem A applies. ∎

What was known: arXiv 2610.16673, Proposition 3, proves isolation when Φ itself has support exactly E ∪ P or E ∪ P'. Its Section VI says: "A
complex local unitary can map a real state to another real state without being orthogonal, so whether every real state of the 20 classes is
isolated modulo O(6)^{×4} is open."

"Checked in claim n" refers to exact computations in `verify.py`. They use integers, fractions, Gaussian integers and Z[√2]. Ranks are
bounded from below modulo the prime 2^31−1 (where √2 is 2^16) and from above by explicit kernel vectors.

## 2. Structure of the support (claim 1)

Checked facts, for Q = P and Q = P'.

- (F1) Every v_θ is AME. Each word of Q is alone in its row and column in each reshaping. The entries on E give an integer Gram matrix.
- (F2) Every word of E has exactly two entries in {1,2}. For a pair f of parties and the other pair g, there are exactly four label pairs (l,m)
  in {0,3,4,5}^2 on g for which E has words. For each of them the 2 by 2 block of signs on f is ± one of I, X, Y = [[0,1],[−1,0]], Z, and the four
  blocks are of the four different kinds. The label pairs of Q on g are the other twelve. We call the four pairs entangled, the twelve classical.
- (F3) Let A be a set of (party, label) pairs, with labels in {0,3,4,5}, such that every word of Q has at most one or all four of its pairs in A.
  There are 118 such sets. Either A is everything, or A consists of the four pairs of one word (12 sets), or A contains no
  full word and (each party has at most one label in A, or only one party has labels in A).
- (F4) The graph that joins the four pairs of each word is connected on all 16 pairs.

**Lemma 1.** A real AME tensor w (scaled as above) with exact support E ∪ Q is Dv_θ for a diagonal local unitary D and some θ.

This is contained in Proposition 2(b) of the source. We include a proof. A word of Q is alone in its row, so |w_x| = √2. All rows and columns
that meet E have squared norm 2. This linear system for the 48 numbers w_x^2 has rank 48 and the solution 1, so w_x = ±1 on E. Two different rows
(or columns) that meet E share 0 or 2 columns (rows), so orthogonality says that certain products of four signs equal −1. The sign patterns
that satisfy this form an affine space over F_2 of dimension 20 through ψ_E. For each of 20 basis vectors b of its direction space, the
system "the phases of a diagonal local unitary add up to b_x/2 modulo 1 on every x in E" is solvable. Products of such unitaries give every sign
pattern. So a diagonal local unitary D satisfies Dψ_E = w on E. Then D^{-1}w = v_θ for some θ. ∎

## 3. Product vectors of maximal overlap

**Lemma 2.** Let a, b, c, d be unit vectors in C^6. Then |v_θ(a,b,c,d)| ≤ √2, with equality if and only if a⊗b⊗c⊗d is a phase times e_x for a word x in Q.
(In normalized form the maximal overlap is 1/6.)

Proof. Let T = v_θ/√2. Its reshapings are unitary, so |T(a,b,c,d)| ≤ 1. Each e_x with x in Q gives 1. Assume equality. By Cauchy-Schwarz,
T^T(a⊗b) = ω·conj(c⊗d) with |ω| = 1, hence a⊗b = ω·conj(T)·conj(c⊗d), and the same for each of the other splits and for exchanged roles.

(i) Let x = (p,q,r,s) be a word of Q. It is alone in its row and column with an entry of modulus 1. So |a_p b_q| = |c_r d_s|, |a_p c_r| = |b_q d_s|,
|a_p d_s| = |b_q c_r|. If one of the four numbers is zero, these equations force at least two more to be zero, so at most one is nonzero. If all are nonzero,
multiplying two of the equations and dividing by the third shows that all four have equal modulus. So the set A of pairs (party, label) with a nonzero
coefficient is one of the sets of (F3).

(ii) Write a', b', c', d' for the parts in span{e_1,e_2}. Take parties C, D (every pair of parties is treated alike). For an entangled label
pair (l,m) on A, B, the row (l,m) of T is ±1/√2 times a block σ from (F2). So |a_l b_m| = |c'^T σ d'|/√2. The four vectors σ/√2 form an orthonormal
basis (Bell basis) of C^2⊗C^2.

(iii) Suppose A is everything. By (i) and (F4) all 16 coefficients have the same modulus, and it is not zero. So for every pair of parties the
four numbers |c'^T σ d'| are equal and nonzero. For Bloch vectors n of conj(c') and m of d', |c'^T σ d'|^2 = |c'|^2|d'|^2 (1 + n·R_σ m)/2, where R_σ is
diag(1,1,1), diag(1,−1,−1), diag(−1,1,−1), diag(−1,−1,1) for σ = I, X, Y, Z. Equality of the four numbers gives n_1m_1 = n_2m_2 = n_3m_3 = 0. Complex conjugation
only changes the sign of one coordinate. So the four Bloch vectors of a', b', c', d' are unit vectors in R^3 with pairwise disjoint coordinate
supports. This is impossible, since there are only three coordinates.

(iv) Suppose A is one of the other sets. Then for every pair of parties at most one label pair has a_l b_m ≠ 0. In the case of one full word this pair is
classical. So by (ii) at most one Bell component of c'⊗d' is nonzero. A nonzero product vector has rank 1 and a Bell vector has rank 2, so c'⊗d' = 0. This holds
for every pair of parties, so at least three parties have no part in span{e_1,e_2}, and all products a_l b_m over entangled pairs vanish.
Those three parties have labels in A, so "only one party has labels" is excluded, and each of the three has exactly one label, with modulus 1.
Take two of them. Their label pair has product of modulus 1, so it is not entangled. So it is classical, and the word of Q through it has two pairs in A, hence
all four. So A is the set of one word, all four moduli are equal to 1 by (i), and a⊗b⊗c⊗d is a phase times e_x. ∎

## 4. Local maps between v_θ and its conjugate (claim 2)

**Lemma 3.** Let S = S_1⊗S_2⊗S_3⊗S_4 be a local unitary with S v_θ = conj(v_θ) or S v_θ = v_θ. Then

(a) S_j e_l = (phase)·e_{π_j(l)} for l in {0,3,4,5}, where the bijections π_j map words of Q to words of Q, and S_j acts on span{e_1,e_2} as a
phase times a matrix V_j of the Clifford group (24 matrices up to phase). Moreover Sψ_E = ψ_E.
(b) If S_1,...,S_4 are all symmetric matrices, then all π_j are the identity, and there is σ in {I, X, Z} with V_j proportional to σ for all j. So
S e_x = χ_x e_x for every x in Q.
(c) If all π_j are the identity, then χ_x = c·(−1)^{s_σ(x)} for a phase c and a fixed pattern s_σ in {0,1}^Q that depends only on σ in {I,X,Y,Z}. For Q = P', all
four patterns are zero. For Q = P, s_I = 0 and s_X, s_Y, s_Z are not constant.
(d) If all π_j are the identity and S e_x = e_x for all x in Q, then for y in O the number S e_y = χ_y e_y depends only on σ.
It is 1 for σ = I.

Proof. (a) S maps the product vectors of maximal overlap of v_θ to those of its image. (S v)(a,b,c,d) = v(S^T a, ...), so the bijection is between the sets
of Lemma 2, up to conjugation, which does not change them. Both sets are the words of Q up to phases. Every label in {0,3,4,5} occurs at every party in some
word of Q. So S_j permutes the four lines of these labels, words go to words, and S_j preserves the orthogonal complement span{e_1,e_2}. The part of v_θ outside Q
is the real vector ψ_E, so Sψ_E = ψ_E. Compare blocks: for a pair f = (j,k), S sends the block σ of each entangled label pair to V_j σ V_k^T times a phase, and
this is again a block of ψ_E. By (F2), V_j σ V_k^T is proportional to a Pauli matrix for all four σ. With one fixed σ_0 this expresses V_k^T through V_j^{-1}, and it follows that
V_j τ V_j^{-1} is proportional to a Pauli matrix for all Pauli matrices τ. So V_j is in the Clifford group up to a phase. The same argument holds for every j.

For the rest there are finitely many cases. There are 12 tuples (π_1,...,π_4) of bijections of {0,3,4,5} that map words to words, and V_1 is one of 24. Then V_2, V_3, V_4 are
determined up to phase by the blocks. Claim 2 runs through all 12·24 cases in Gaussian integers. For each face the block conditions are solvable up to phases
in 4 cases with trivial π, 12 cases with π of order 2, and 32 cases with π of order 3.

(b) If S_j is symmetric, π_j is an involution or trivial, and V_j is symmetric. In each of the 12 cases with π of order 2, exactly one of V_1,...,V_4 is antisymmetric
and three are symmetric. An antisymmetric V_j ≠ 0 is not symmetric, so these cases are excluded. In the four cases with trivial π one finds
V_1 = V_2 = V_3 = V_4 = σ with σ in {I, X, Y, Z}, up to phases. Y is antisymmetric, so σ is I, X or Z.

(c) Let y be the vector of the 20 phases of S (four labels and one block phase for each party), in units of a full turn. The 24 block conditions read My = b
modulo 1, with an integer matrix M and b depending only on σ. Two solutions for the same σ differ by a solution of My = 0 modulo 1. The phase of a word x is N_x·y with
an integer row N_x. For all x, x' in P ∪ P', N_x − N_{x'} is an integer combination of the rows of M (checked with the Smith form). So the difference of two
solutions gives all words in P ∪ P' the same phase. One exact solution for each σ gives the stated patterns.

(d) By the last argument, the phase of y in O relative to that of a word of Q depends only on σ. For σ = I take the identity. ∎

Remark. The local unitary with e^{iα} on e_0,e_3,e_4,e_5 and e^{−iα} on e_1,e_2 at each party fixes ψ_E and multiplies every word of P ∪ P' by e^{4iα}. So θ can be shifted by a
common constant within a class.

## 5. Real forms

**Lemma 4.** Let v be a tensor and U a local unitary such that Φ = Uv is real. Put S_j = U_j^T U_j. Then S_j is a symmetric unitary and Sv = conj(v). If v is real, so that Sv = v,
let R_j be a symmetric unitary square root of S_j that is a polynomial in S_j. Then Rv is real, and Φ = (O_1⊗...⊗O_4)Rv with O_j in O(6).

Proof. Φ = conj(Φ) gives Uv = conj(U)conj(v), and conj(U_j)^{-1} = U_j^T, so Sv = conj(v). R_j exists by the spectral theorem and interpolation, and it is symmetric because S_j is.
So conj(R_j) = (R_j^T)^† = R_j^{-1}. Then conj(Rv) = R^{-1}v = R^{-1}Sv = Rv. The matrix O_j = U_j R_j^{-1} is unitary, and
O_j^T O_j = R_j^{-1} S_j R_j^{-1} = 1. So conj(O_j) = O_j and O_j is real orthogonal. ∎

(This is the standard description of real points in a complex orbit through the cohomology of the stabilizer. See arXiv 2201.11777, Theorem 4.1.)

**Proof of Theorem B.** The representatives are members of the families and real, so one direction is clear. For the other direction, let v_θ be equivalent to a real tensor. Permutations of the
parties keep a tensor real, so we may assume that Φ = Uv_θ is real with U local. By Lemma 4, S_j = U_j^T U_j are symmetric and Sv_θ = conj(v_θ). By Lemma 3(b,c),
S e_x = c(−1)^{s_σ(x)} e_x on Q with σ in {I,X,Z}. Comparing coefficients, c(−1)^{s_σ(x)} e^{iθ_x} = e^{−iθ_x}. So θ_x = γ + (π/2)s_σ(x) + πn_x with a constant γ and
integers n_x. By the remark after Lemma 3 we may take γ = 0. If s_σ = 0, then θ is a sign pattern. This covers Q = P' and also σ = I. For Q = P and σ in {X, Z}, claim 3 checks one explicit local map with a party
permutation (stored in `certificate.json`) that fixes ψ_E, permutes the words of P up to phases, and sends every sign pattern to a pattern (π/2)s_σ + π(integers), up to a common constant. It induces an injective map between two sets of 2^11
patterns (taken modulo a common constant), so it is a bijection. So v_θ is equivalent to a sign pattern.

It remains to show that every sign pattern is equivalent to a representative. Modulo a common sign there are 2^11 patterns on each face. The certificate contains three maps for each face that
fix ψ_E and act on these patterns. Claim 3 checks each map exactly, computes the orbits, and finds 8 orbits for P and 12 for P'. Each orbit contains exactly one of the 20 representatives. ∎

## 6. The linearization at the representatives (claim 4)

Let v be one of the twenty representatives and V_k its reshapings. For w = v + u, the AME equations are L(u) + G(u) = 0 with

  L(u) = (V_k U_k^† + U_k V_k^†)_k,  G(u) = (U_k U_k^†)_k,

where U_k are the reshapings of u. L is linear over R. Since v is real, for u = a + ib with real a and b

  L(u) = J(a) + iK(b),  J(a) = (V_k A_k^T + A_k V_k^T)_k (real symmetric),  K(b) = (B_k V_k^T − V_k B_k^T)_k (real antisymmetric).

Here A_k and B_k are the reshapings of a and b.

**Lemma 5.** ker L = u(6)^{⊕4}v + { i Σ_{x in Q} t_x v_x e_x : t real } + Ex. Here Ex = 0 for the classes 3 to 8 and 13 to 20. For the classes 1, 2, 9, 10, 11, 12, Ex is spanned over R by three
vectors w_1, w_2, w_3. Each w_k is either real or i times real, has entries ±1 (or ±i) on four words of O, and is zero elsewhere. The three sets of four words partition O. (All three are imaginary in the classes 1
and 9. Two are real and one is imaginary in the classes 2, 10, 11, 12.)

Proof. The right side lies in ker L. For the first two terms this holds because LU maps and changes of the word phases keep the AME equations, and for w_k it is an exact integer check. The real parts of the right side contain the 60 vectors from so(6)^{⊕4}
and the real w_k. Let ρ be the number of real w_k. The rank of these vectors is at least 60 + ρ. The imaginary parts contain Yv with Y in the real symmetric local generators, the word phases and the imaginary w_k. Their rank is at least 92 + ι, where ι
is the number of imaginary w_k. On the other side rank J ≥ 1296 − 60 − ρ and rank K ≥ 1296 − 92 − ι. All four lower bounds are ranks modulo a prime. So equality holds everywhere. ∎

The dimension of ker L modulo the orbit directions is 11 or 14, as reported in the source. The three extra directions at class 1 are also described there.

**Lemma 6 (claim 5).** Let v be a representative of class 1, 2, 9, 10, 11 or 12, and let D_k = G(w_k). (a) For real c_k, G(Σ c_k w_k) = Σ c_k^2 D_k, and D_k is real diagonal. (b) For any two different indices k and l, D_k and D_l are linearly
independent modulo the image of J. (c) Let S be a local unitary with symmetric factors and Sv = v. On the four words of w_k it acts as a common sign s_k. Put ε_k = s_k if w_k is real and ε_k = −s_k if w_k is imaginary.
Then ε_k = −1 for at least one k.

Proof. (a) Different words of O never share a row or a column in a reshaping, so all cross terms vanish and only diagonal entries of modulus 1 occur. (b) The rank of [J | D_k | D_l] modulo the prime is rank J + 2. (c) By
Lemma 3, S is of type σ in {I, X, Z}, and S e_x = e_x on Q, because v_x ≠ 0. For Q = P this requires σ = I by Lemma 3(c). By Lemma 3(d) the action on O depends only on σ. Claim 5 evaluates it for each class and each allowed σ and finds the
statement. ∎

(The sum D_1 + D_2 + D_3 lies in the image of J according to the control computation. So (c) is really needed for this argument. In the source the three directions come from curves of complex AME states.)

## 7. Proof of Theorem A

Permutations of the parties are orthogonal maps of the tensor space. They preserve reality, the AME property and the set of O(6)^4 orbits. By Theorem B we may therefore assume that Φ = Uv with v one of the twenty
representatives and U local. By Lemma 4, Φ = O·Rv with O in O(6)^4, S = R^2, Sv = v and S_j symmetric. Since O preserves everything, assume Φ = Rv.

*Real tensors in the frame of v.* A tensor h is real if and only if u = R^{-1}h satisfies conj(u) = Su, because conj(R) = R^{-1}. Let τ(u) = S^{-1}conj(u) and let F = {u : τ(u) = u} = R^{-1}(R^{1296}), a real vector space. Since conj(S) = S^{-1}, τ is an involution. The tensor Φ + h is AME if and only if
v + u is AME, that is L(u) + G(u) = 0.

*First order.* Claim: ker L ∩ F = R^{-1}so(6)^{⊕4}Φ + Ex_τ, with Ex_τ = {e in Ex : τ(e) = e}. Let u be in ker L ∩ F. By Lemma 5, u = Xv + iθv + e, where X is in u(6)^{⊕4}, iθv stands for i Σ_{x in Q} t_x v_x e_x, and e is in Ex. By Lemma 3(b), S fixes
each line of a word of Q, and S e_x = e_x since Sv = v. So τ(iθv) = −iθv. By Lemma 6(c), τ(w_k) = ε_k w_k, so τ preserves Ex. And τ(Xv) = S^{-1}conj(X)Sv. Taking the mean of u and τ(u) = u gives

  u = X'v + e',  X' = (X + S^{-1}conj(X)S)/2,  e' = (e + τ(e))/2 in Ex_τ.

Put X'' = RX'R^{-1}. From conj(R) = R^{-1} and conj(X') = SX'S^{-1} we get conj(X'') = R^{-1}SX'S^{-1}R = X''. So X'' is a real element of u(6)^{⊕4}, that is X'' is in so(6)^{⊕4}, and X'v = R^{-1}X''Φ. The reverse inclusion is clear. This proves the claim. By
Lemma 6(c), Ex_τ is spanned by at most two of the lines w_k.

*Slice.* Let T = R^{-1}so(6)^{⊕4}Φ. Choose a subspace M of F such that T ∩ (Ex_τ + M) = 0, F = T ⊕ N with N = Ex_τ ⊕ M, and M ∩ ker L = 0. This is possible: by the claim ker L ∩ F = T + Ex_τ, and T ∩ Ex_τ = 0 by the ranks in the proof of Lemma 5, so M can be any complement
of ker L ∩ F in F. The map (g,n) → g(Φ + Rn) from O(6)^4 × N to the real tensors has a surjective derivative at (1,0). So every real tensor close enough to Φ is g(Φ + Rn) with g near 1 and n in N near 0. If it is AME, then L(n) + G(n) = 0. It
remains to show that n = 0 is the only small solution in N.

*Second order.* Write n = e + m with e in Ex_τ and m in M. L is injective on M, so |m| ≤ C|L(m)| = C|G(n)| ≤ C'(|e| + |m|)^2 ≤ 2C'|e|^2 + 2C'|m|^2. For 2C'|m| ≤ 1/2 this gives |m| ≤ 4C'|e|^2. If Ex_τ = 0, then m = 0 and we are done. Otherwise let p be the
linear map that takes a triple of Hermitian matrices to its real part modulo the image of J. By the formula for L, p(L(m)) = 0. So p(G(e + m)) = 0. The difference G(e + m) − G(e) is bounded by a constant times |e||m| + |m|^2, that is by C''|e|^3 for small e. On the other hand e = c_k w_k + c_l w_l for two different
indices (one coefficient may be 0), and p(G(e)) = c_k^2 p(D_k) + c_l^2 p(D_l) by Lemma 6(a). By Lemma 6(b) its norm is at least δ(c_k^2 + c_l^2) ≥ δ'|e|^2 with δ' > 0. So δ'|e|^2 ≤ C'''|e|^3, and e = 0 for small e. Then m = 0. ∎

## 8. Remarks

1. *Number of real forms.* Claim 6 lists all symmetric S with Sv = v, up to scalars λ_j with product 1. There are 16 for each of the classes 1 to 8 and 48 for each of the classes 9 to 20. By Lemma 4, the LU orbit of a representative contains at most 16, respectively 48, real tensors modulo O(6)^4. (Such a rescaling changes Rv at
   most by a sign, and −1 is in O(6).)
2. *New cases.* For σ = X, 16 of the 48 forms Rv in each of the classes 9 to 20 do not have all of E in their support. The published proposition does not apply to these forms directly.
3. *A direct check.* Claim 6 builds all 704 real forms Rv and computes dim ker of the real linearization at Rv modulo a second prime, without Lemmas 5 and 6. It equals 60 plus the number of k with ε_k = 1 in all cases, that is 60 or 62.
4. *Self-conjugate members that are not real.* Let Q = P and θ_x = (π/2)s_Y(x). Then v_θ is LU equivalent to its complex conjugate, by a map of type σ = Y combined with the remark after Lemma 3. But v_θ is not equivalent to any real tensor. A real form would give, by Lemma 3(b,c), a relation 2θ = constant + πs_σ modulo 2π with σ in {I,X,Z}. Then s_Y + s_σ
   would be constant modulo 2. Type Y composed with type σ is of type I, Z or X with the same product rule for the patterns, so s_{Yσ} would be constant with Yσ ≠ I. This contradicts Lemma 3(c).
5. *What is not covered.* Real AME(4,6) tensors that are not equivalent to a member of the two families. The complex families with support E ∪ P ∪ P' of the source are not treated either.
6. *Use of the source.* The proof uses the source only for the state, the word sets and the list of representatives. All facts about them that are needed are checked again.
E
grep -n ';' proof.md | head
````

### TOOL RESULT  2026-12-24T23:54:27

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-24T23:55:06

````
command:
cd /WORK/out
python3 -I - <<'E'
s=open('proof.md').read()
a="(The sum D_1 + D_2 + D_3 lies in the image of J according to the control computation. So (c) is really needed for this argument. In the source the three directions come from curves of complex AME states.)"
assert a in s
s=s.replace(a,"(The three D_k together are dependent modulo the image of J in the control computation modulo the prime. So (c) is needed for this argument. This fits the source, where the three directions come from curves of complex AME states.)")
open('proof.md','w').write(s)
import json
open('README.md','w').write("""# All real AME(4,6) tensors in the twenty sparse classes are isolated modulo O(6)^4

**Answer to the question: yes.** Let Φ be any real tensor in any of the twenty classes (complex local unitaries and party permutations applied to
a real AME tensor with exact support E ∪ P or E ∪ P'). Then there is r > 0 such that every real AME tensor within distance r of Φ is
(O_1⊗O_2⊗O_3⊗O_4)Φ with O_j in O(6). Φ and the nearby tensors may have any support.

The proof gives more. It covers every real tensor equivalent to any member of the two complex phase families with support E ∪ P or E ∪ P' (12 free word
phases each). It also shows that a member of these families is equivalent to a real tensor only if it lies in one of the twenty classes.

## Claims (proof in `proof.md`, exact checks in `verify.py`)

1. Structure. The product vectors of maximal overlap 1/6 with any member of the two families are exactly its 12 classical words. Real AME
   tensors with exact support E ∪ P or E ∪ P' are members up to a diagonal local unitary.
2. Local maps from a member to its complex conjugate are monomial on the labels 0,3,4,5 and Clifford on the labels 1,2. If all four factors are symmetric
   matrices, every classical word is fixed.
3. A member of either family is equivalent to a real tensor if and only if it lies in one of the twenty classes.
4. At each of the twenty representatives the kernel of the complex linearization is known exactly: orbit directions, word phases (11 dimensions), and three
   extra lines for the classes 1, 2, 9, 10, 11, 12.
5. At every real form at most two of the extra lines are real directions, and their second-order obstructions are independent. With claims 1 to 4 this gives the
   isolation theorem.
6. The orbit of a representative contains at most 16 (classes 1 to 8) or 48 (classes 9 to 20) real tensors modulo O(6)^4. The direct rank at all 704 listed real
   forms agrees with claims 4 and 5. 192 of these forms do not contain E in their support.

## Reproduce

`python3 -I verify.py` (about 40 seconds on one core, needs numpy, reads `certificate.json`). `python3 -I verify.py 20` splits claim 6 over 20 processes.
Expected output: `check_output.txt`. The checker includes negative controls (a flipped sign, an altered phase, a dependent triple).

`src/make_certificate.py` found the symmetry maps and extra lines stored in `certificate.json`. `src/independent_test.py` is a separate floating-point test with no shared
code. From 4143 random starts it found 275 real forms in the twenty classes, all of the type the proof predicts. In 101 trials a real form was perturbed and projected back
to the real AME set. The result was always on the O(6)^4 orbit, with misfit at most 1.1e-6 (logs in `runs/`).

## Closest earlier result

arXiv 2610.16673 (Pandya), Proposition 3, proves isolation for real states whose own support is exactly E ∪ P or E ∪ P'. Section VI of that paper states the question for all real
states of the twenty classes as open. New here: the control of all real forms (claims 1 to 3), the isolation of all of them, including those with other supports, and the statement about the full
complex families. The second-order method at a point is close to the one in that paper. The description of real forms by symmetric stabilizer elements is standard.

## What stays open

Nothing of the stated question. Not covered: real AME(4,6) tensors that are not equivalent to a member of the two families. No explicit radius r is given.
""")
r=dict([setup field],claim="full solution",
title="Yes: every real AME(4,6) tensor in the twenty sparse classes is isolated modulo O(6)^4",
open_part="The whole question: isolation modulo O(6)^4 of every real tensor in the twenty classes, with any support. Section VI of arXiv 2610.16673 states exactly this as open.",
builds_on="None",
result="The answer is yes. For every real tensor $\\Phi$ in any of the twenty classes there is $r>0$ such that every real AME tensor within distance $r$ of $\\Phi$ is $(O_1\\otimes O_2\\otimes O_3\\otimes O_4)\\Phi$ with $O_j\\in O(6)$, and no assumption on supports is needed. The proof shows that the product vectors of maximal overlap 1/6 are exactly the 12 classical words, so every local unitary between a family member and its complex conjugate permutes these words. Real forms correspond to such maps with four symmetric factors, and an exact finite enumeration shows that these fix every word. This reverses all 11 word-phase directions, so no real deformation is left at first order in 14 classes. In classes 1, 2, 9, 10, 11 and 12 there are three extra directions. At most two of them are real at any real form, and their second-order obstructions are independent. The theorem holds for every real tensor equivalent to any member of the two complex phase families on $E\\cup P$ and $E\\cup P'$, and such a member has a real form only if it lies in one of the twenty classes. Each class representative has at most 16 (classes 1 to 8) or 48 (classes 9 to 20) real forms in its local unitary orbit modulo $O(6)^4$.",
checker_note="verify.py redoes the finite part in exact arithmetic in about 40 seconds and checks a stored symmetry certificate without the search. It also computes the rank directly at all 704 listed real forms, and a separate random numerical test agrees.",
sources=["P. Pandya, Euler's thirty-six officers need not all be entangled: real AME(4,6), families and classification, arXiv 2610.16673, https://arxiv.org/abs/2610.16673 (state, word sets, twenty representatives, Propositions 2 and 3, open question in Section VI)",
"arXiv 2201.11777, Section 4, Theorem 4.1, https://arxiv.org/abs/2201.11777 (real orbits in a complex orbit and Galois cohomology)",
"arXiv 2607.14019, Lemma 3.2, https://arxiv.org/abs/2607.14019 (symmetric unitary square root argument for matrices)",
"Companion repository of arXiv 2610.16673, README, https://github.com/palashpandya/real-ame46 (question listed as open)"],
software="Python 3.12.9, numpy 2.3.4",
notes=["Method: maximal product overlaps, finite Clifford and phase enumeration, antiunitary involution on the exact kernel, second-order obstruction.",
"Hypotheses: the tensor is real and equivalent under local unitaries and party permutations to a member of one of the two phase families. This contains all twenty classes.",
"Open: real AME(4,6) tensors outside the two families, and an explicit radius.",
"Closest earlier result: arXiv 2610.16673, Proposition 3, isolation when the state itself has support exactly E with P or P'. New: all other real forms, among them 16 listed forms in each of the classes 9 to 20 whose support does not contain E, and the statement for the full complex families.",
"The second-order method at a point is close to the published one, and the reduction to symmetric stabilizer elements is standard."],
[setup field])
assert len(r["title"])<=110
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
D=$(date -u '+%Y-%m-%d %H:%M')
cat >> log.md <<E
- 2026-12-24 23:41 to 23:55 (approximate). New route: work at the representative with the antiunitary involution. Exact kernels: 11 word-phase directions, and 3 extra lines in six
  classes. Symmetric maps never permute the words. The group action on word phases reproduces 8 and 12 classes. Result extended to the full complex families.
- $D (written). Exact checker finished, all six claims pass in 38 s. Tampered input fails. Independent random test: 4143 starts, 275 real forms, none outside the
  theorem, 101 perturbation trials all return to the orthogonal orbit. Second-order step rewritten with an elementary estimate instead of the curve selection lemma.
- $D. Repeated the search for prior work (three web searches, public issue search with 0 issues). The source paper still lists the question as open. Deliverables written.
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/2610.16673 (opened again: Section IV with Proposition 2, Proposition 3, Section VI). Taken: Proposition 2(b) on exact supports, the 11 plus 3 deformation
  directions, and the exact wording of the open question.
E
echo "Deliverables written $D. Remaining: final read-through only." >> ../notes.md
sed -i 's/, and by `code[^.]*//' log.md; grep -nE "notes_plan\.md|brief|notes_literature\.md|notes\.md|[setup file]|list_issues\.py|Preparation" *.md summary.json src/*.py; grep -n ';' README.md log.md sources.md | head; python3 -I verify.py 20 | cut -c1-15; ls -R . | head -50; python3 -I /TOOLS/list_issues.py PC-13817; rm -r /tmp/neg13817
````

### TOOL RESULT  2026-12-24T23:55:13

````
log.md:8:- 2026-12-24 22:38. Preparation written. Exact arithmetic is still to be done.
CLAIM 1: PASS  
CLAIM 2: PASS  
CLAIM 3: PASS  
CLAIM 4: PASS  
CLAIM 5: PASS  
CLAIM 6: PASS  
time 6 s
.:
README.md
certificate.json
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
independent_1.log
independent_10.log
independent_11.log
independent_12.log
independent_13.log
independent_14.log
independent_15.log
independent_16.log
independent_17.log
independent_18.log
independent_19.log
independent_2.log
independent_20.log
independent_3.log
independent_4.log
independent_5.log
independent_6.log
independent_7.log
independent_8.log
independent_9.log

./src:
independent_test.py
make_certificate.py
0 issue(s) name PC-13817
````

### TOOL CALL Bash  2026-12-24T23:55:18

````
command:
cd /WORK/out; sed -i 's/Preparation written/First assessment written/' log.md; grep -c ';' summary.json; tail -5 log.md; python3 -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['title']),r['title'])"; ls ../wait.json ../job.done 2>&1 | head -2; date -u
````

### TOOL RESULT  2026-12-24T23:55:19

````
0
- 2026-12-24 23:41 to 23:55 (approximate). New route: work at the representative with the antiunitary involution. Exact kernels: 11 word-phase directions, and 3 extra lines in six
  classes. Symmetric maps never permute the words. The group action on word phases reproduces 8 and 12 classes. Result extended to the full complex families.
- 2026-12-24 23:55 (written). Exact checker finished, all six claims pass in 38 s. Tampered input fails. Independent random test: 4143 starts, 275 real forms, none outside the
  theorem, 101 perturbation trials all return to the orthogonal orbit. Second-order step rewritten with an elementary estimate instead of the curve selection lemma.
- 2026-12-24 23:55. Repeated the search for prior work (three web searches, public issue search with 0 issues). The source paper still lists the question as open. Deliverables written.
[setup value] full solution 86 Yes: every real AME(4,6) tensor in the twenty sparse classes is isolated modulo O(6)^4
ls: cannot access '../wait.json': No such file or directory
ls: cannot access '../job.done': No such file or directory
Thu Dec 24 23:55:19 UTC 2026
````

## ASSISTANT  2026-12-24T23:55:21

Done.

## USER  2026-12-25T00:09:46

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T00:09:50

````
command:
cd /WORK; date -u; ls -la . out | head -40; wc notes_review.md; head -c 14000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-13817 | head -5
````

### TOOL RESULT  2026-12-25T00:09:51

````
Fri Dec 25 00:09:50 UTC 2026
.:
total 120
drwxrwxr-x   7 user user  4096 Dec 25 00:09 .
drwxrwxr-x 483 user user 20480 Dec 25 00:08 ..
-rw-rw-r--   1 user user  5490 Dec 24 22:38 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 24 23:44 code
drwxrwxr-x   5 user user  4096 Dec 24 23:39 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
-rw-rw-r--   1 user user  3435 Dec 24 23:55 notes.md
drwxrwxr-x   4 user user  4096 Dec 24 23:55 out
-rw-rw-r--   1 user user  5913 Dec 24 22:38 notes_plan.md
-rw-rw-r--   1 user user  6546 Dec 24 23:40 notes_literature.md
-rw-rw-r--   1 user user  9304 Dec 25 00:09 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 24 22:36 runs

out:
total 92
drwxrwxr-x 4 user user  4096 Dec 24 23:55 .
drwxrwxr-x 7 user user  4096 Dec 25 00:09 ..
-rw-rw-r-- 1 user user  3506 Dec 24 23:55 README.md
-rw-rw-r-- 1 user user  4762 Dec 24 23:46 certificate.json
-rw-rw-r-- 1 user user  1229 Dec 24 23:52 check_output.txt
-rw-rw-r-- 1 user user  2001 Dec 24 23:55 log.md
-rw-rw-r-- 1 user user 21360 Dec 24 23:55 proof.md
-rw-rw-r-- 1 user user  3433 Dec 24 23:55 summary.json
drwxrwxr-x 2 user user  4096 Dec 24 23:50 runs
-rw-rw-r-- 1 user user  1877 Dec 24 23:55 sources.md
drwxrwxr-x 2 user user  4096 Dec 24 23:50 src
-rw-rw-r-- 1 user user 22765 Dec 24 23:51 verify.py
  67 1658 9304 notes_review.md
[setup line removed]
Closest earlier result: arXiv 2610.16673 (Pandya), Proposition 3: isolation modulo O(6)^4 only for real states whose own support is exactly E ∪ P or E ∪ P'. Its Section VI states the question for all real states of the twenty classes as open.
[setup line removed]

# Review report on PC-13817

## Does it settle the whole question?

The question in the problem entry has one part.

- "For every real tensor Φ in any of these classes, is there a radius r > 0 such that every real AME tensor within Euclidean distance r of Φ can be obtained from Φ by four real orthogonal basis transformations?" Settled, answer yes. Settling claim: the Corollary in Section 1 of the proof, which follows from Theorem A and Lemma 1.
- "Both Φ and its nearby states are allowed to have a different support." Settled. Theorem A makes no assumption on the support of Φ or of the nearby tensors.
- "twenty equivalence classes under products of four complex local unitaries and permutations of the parties". Settled. Party permutations are handled in the first lines of the proofs of Theorems A and B.

No word was narrowed. "For every real Φ" stays "for every real Φ". The model (real AME tensors, Euclidean distance, O(6)^4) is the one in the problem entry. The scaling by 6√2 does not change the question. The result is in fact wider than the question: it covers every real tensor equivalent to any member of the two complex phase families. The claim type "full solution" is right.

## What I checked and how

1. Statement. Compared the theorem with the problem entry and with the source (Proposition 3, lines on the stabilizer, and the open sentence in Section VI of arXiv 2610.16673). They match. I checked the 18 negative signs and the 12 classical words of the checker against Table 1, and the flipped words of the twenty representatives against Table 2. All agree.

2. Proof. Read every line of the proof text. I rederived by hand:
   - Lemma 2 (product vectors
[... 7294 more characters cut ...]
````

## ASSISTANT  2026-12-25T00:10:03

The reviewer found nothing fatal and listed nine minor points. I'll fix the text and the checker output first. Point 5 needs an extra digit in the logs, so I'm also rerunning the independent test.

### TOOL CALL Bash  2026-12-25T00:10:05

````
command:
cd /WORK; cat out/log.md out/sources.md; ls -l --time-sort=yes --time-style='+%H:%M:%S' code runs out/src out/runs 2>/dev/null | awk '{print $6,$7}' | sort | uniq | head -90 | paste -sd' ' ; grep -n "Remark\|composed\|by the ranks in\|Let u be in ker\|Taking the mean\|Y = \[\[" out/proof.md | cut -c1-160
````

### TOOL RESULT  2026-12-25T00:10:05

````
# Log (UTC)
- 2026-12-24 22:29. Read the problem entry and the source paper. No earlier solution was listed in the inputs.
- 2026-12-24 22:31 to 22:34 (approximate). Reduced real points of an orbit to symmetric stabilizer elements. First enumeration returned an empty group because
  of negative Smith pivots. Fixed. Orders are 16, 64 and 192.
- 2026-12-24 22:35. Ranks and second-order obstructions in floating point: every real point found is isolated. Dead end: covariant maps on
  three copies do not force the block form of the stabilizer. Replaced by a hand proof on product states of maximal overlap.
- 2026-12-24 22:37. Independent random search for real points never exceeds the enumerated counts.
- 2026-12-24 22:38. First assessment written. Exact arithmetic is still to be done.
- 2026-12-24 23:40. Prior-work search finished. The question is still stated as open in arXiv 2610.16673v2 and in its companion repository. No answer was
  found in papers, web pages, Zenodo, GitHub or the public issue search. The principle behind the reduction to symmetric stabilizer elements is
  standard Galois cohomology and will be cited.
- 2026-12-24 23:41 to 23:55 (approximate). New route: work at the representative with the antiunitary involution. Exact kernels: 11 word-phase directions, and 3 extra lines in six
  classes. Symmetric maps never permute the words. The group action on word phases reproduces 8 and 12 classes. Result extended to the full complex families.
- 2026-12-24 23:55 (written). Exact checker finished, all six claims pass in 38 s. Tampered input fails. Independent random test: 4143 starts, 275 real forms, none outside the
  theorem, 101 perturbation trials all return to the orthogonal orbit. Second-order step rewritten with an elementary estimate instead of the curve selection lemma.
- 2026-12-24 23:55. Repeated the search for prior work (three web searches, public issue search with 0 issues). The source paper still lists the question as open. Deliverables written.
# Sources opened
- https://arxiv.org/abs/2610.16673 (Sections II to VI). Taken: the real state (Table 1), the twenty representatives (Table 2), Lemma 1,
  Propositions 2 and 3, the finiteness of the stabilizer, and the sentence in Section VI that states the question as open.
- https://arxiv.org/abs/2612.00509 (abstract and keyword lines). Taken: it cites the paper above and treats other AME states.
- https://github.com/palashpandya/real-ame46 (README, v1.1). Taken: the question "remains open", and finite stabilizer orders are not asserted.
- https://github.com/palashpandya/palashpandya.github.io (research/ame/real-ame46.md). Taken: no newer result on this question.
- https://arxiv.org/abs/2201.11777 (Section 4, Theorem 4.1). Taken: real orbits in a complex orbit correspond to a kernel in Galois cohomology.
- https://arxiv.org/abs/2305.01270 (keyword lines of Section 5). Taken: the same tool is used for 3-qutrit states.
- https://arxiv.org/abs/math/0303322 (Section 2). Taken: twisted action on elements with τ(k) = k^-1 for compact groups.
- https://arxiv.org/abs/2607.14019 (Lemma 3.2). Taken: the symmetric unitary square root argument for matrices.
- https://arxiv.org/abs/2610.16882, https://arxiv.org/abs/2610.17170, https://arxiv.org/abs/2212.06737, https://arxiv.org/abs/2204.06800
  (keyword search only). Taken: no statement on isolation of real AME(4,6) states.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/2924 and https://github.com/OpenRSI-Foundation/physics-commons/issues/5514
  (selected lines). Taken: LU orbit tests and normal forms for AME(4,d), with no claim on isolation of real points.
- https://arxiv.org/abs/2610.16673 (opened again: Section IV with Proposition 2, Proposition 3, Section VI). Taken: Proposition 2(b) on exact supports, the 11 plus 3 deformation
  directions, and the exact wording of the open question.

41:  in {0,3,4,5}^2 on g for which E has words. For each of them the 2 by 2 block of signs on f is ± one of I, X, Y = [[0,
[... 808 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:10:07

````
command:
cd /WORK/out; sed -i 's/residual %.1e  moved %.1e  misfit to O(6)^4 orbit %.1e/residual %.2e  moved %.2e  misfit to O(6)^4 orbit %.3e/' src/independent_test.py; grep -c '%.3e' src/independent_test.py; date -u; cd src; export OMP_NUM_THREADS=1; pids=; for c in $(seq 1 20); do timeout 170 python3 -I independent_test.py $c 80 > ../runs/independent_$c.log 2>&1 & pids="$pids $!"; done; wait $pids 2>/dev/null; date -u; cat ../runs/independent_*.log | awk '/starts/{n++;s+=$4;f+=$8;b+=$NF}/misfit/{t++;if($NF+0>m)m=$NF+0}END{printf "logs %d starts %d forms %d outside %d trials %d max %.4e\n",n,s,f,b,t,m}'; grep -l Traceback ../runs/*.log

timeout:
200000
````

### TOOL RESULT  2026-12-25T00:11:28

````
1
Fri Dec 25 00:10:08 UTC 2026
Fri Dec 25 00:11:28 UTC 2026
logs 20 starts 4147 forms 276 outside 0 trials 102 max 1.0440e-06
````

### TOOL CALL Bash  2026-12-25T00:11:32

````
command:
cd /WORK; stat -c '%y %n' code/*.py runs/*.log out/certificate.json out/check_output.txt out/proof.md out/src/* | cut -c6-19,36- | sort | awk '{k=$3; print}' | head -70; sed -n 200,212p out/proof.md; sed -n 194,197p out/proof.md; grep -n '"P":\|CLAIM\|claim(6' out/verify.py | tail -3 | cut -c1-260
````

### TOOL RESULT  2026-12-25T00:11:32

````
12-24 22:31:02 code/common.py
12-24 22:31:09 code/stab.py
12-24 22:31:10 runs/stab.log
12-24 22:33:50 code/cov.py
12-24 22:33:50 code/prod.py
12-24 22:33:50 code/real_points.py
12-24 22:33:50 runs/prod.log
12-24 22:33:50 runs/real.log
12-24 22:33:50 runs/real_serial_partial.log
12-24 22:33:53 runs/prod_10.log
12-24 22:33:53 runs/prod_11.log
12-24 22:33:53 runs/prod_12.log
12-24 22:33:53 runs/prod_13.log
12-24 22:33:53 runs/prod_14.log
12-24 22:33:53 runs/prod_15.log
12-24 22:33:53 runs/prod_16.log
12-24 22:33:53 runs/prod_17.log
12-24 22:33:53 runs/prod_18.log
12-24 22:33:53 runs/prod_19.log
12-24 22:33:53 runs/prod_20.log
12-24 22:33:53 runs/prod_4.log
12-24 22:33:53 runs/prod_5.log
12-24 22:33:53 runs/prod_6.log
12-24 22:33:53 runs/prod_7.log
12-24 22:33:53 runs/prod_8.log
12-24 22:33:53 runs/prod_9.log
12-24 22:34:14 runs/real_13.log
12-24 22:34:14 runs/real_14.log
12-24 22:34:14 runs/real_15.log
12-24 22:34:14 runs/real_16.log
12-24 22:34:14 runs/real_17.log
12-24 22:34:14 runs/real_18.log
12-24 22:34:14 runs/real_19.log
12-24 22:34:14 runs/real_20.log
12-24 22:34:45 runs/cov_12.log
12-24 22:34:45 runs/cov_9.log
12-24 22:34:46 runs/cov_1.log
12-24 22:35:01 runs/real_11.log
12-24 22:35:01 runs/real_12.log
12-24 22:35:29 code/case.py
12-24 22:35:29 code/supp.py
12-24 22:36:14 code/facts.py
12-24 22:36:15 runs/facts.log
12-24 22:36:37 code/indep.py
12-24 22:37:22 runs/indep_1.log
12-24 22:37:22 runs/indep_10.log
12-24 22:37:22 runs/indep_11.log
12-24 22:37:22 runs/indep_12.log
12-24 22:37:22 runs/indep_13.log
12-24 22:37:22 runs/indep_14.log
12-24 22:37:22 runs/indep_15.log
12-24 22:37:22 runs/indep_16.log
12-24 22:37:22 runs/indep_17.log
12-24 22:37:22 runs/indep_18.log
12-24 22:37:22 runs/indep_19.log
12-24 22:37:22 runs/indep_2.log
12-24 22:37:22 runs/indep_20.log
12-24 22:37:22 runs/indep_3.log
12-24 22:37:22 runs/indep_4.log
12-24 22:37:22 runs/indep_5.log
12-24 22:37:22 runs/indep_6.log
12-24 22:37:22 runs/indep_7.log
12-24 22:37:22 runs/indep_8.log
12-24 22:37:22 runs/indep_9.log
12-24 23:38:10 code/prior_show.py
12-24 23:39:05 code/prior_iss.py
12-24 23:39:19 code/prior_body.py
12-24 23:42:02 code/lin.py
12-24 23:42:49 code/he.py
12-24 23:43:17 code/he2.py
indices (one coefficient may be 0), and p(G(e)) = c_k^2 p(D_k) + c_l^2 p(D_l) by Lemma 6(a). By Lemma 6(b) its norm is at least δ(c_k^2 + c_l^2) ≥ δ'|e|^2 with δ' > 0. So δ'|e|^2 ≤ C'''|e|^3, and e = 0 for small e. Then m = 0. ∎

## 8. Remarks

1. *Number of real forms.* Claim 6 lists all symmetric S with Sv = v, up to scalars λ_j with product 1. There are 16 for each of the classes 1 to 8 and 48 for each of the classes 9 to 20. By Lemma 4, the LU orbit of a representative contains at most 16, respectively 48, real tensors modulo O(6)^4. (Such a rescaling changes Rv at
   most by a sign, and −1 is in O(6).)
2. *New cases.* For σ = X, 16 of the 48 forms Rv in each of the classes 9 to 20 do not have all of E in their support. The published proposition does not apply to these forms directly.
3. *A direct check.* Claim 6 builds all 704 real forms Rv and computes dim ker of the real linearization at Rv modulo a second prime, without Lemmas 5 and 6. It equals 60 plus the number of k with ε_k = 1 in all cases, that is 60 or 62.
4. *Self-conjugate members that are not real.* Let Q = P and θ_x = (π/2)s_Y(x). Then v_θ is LU equivalent to its complex conjugate, by a map of type σ = Y combined with the remark after Lemma 3. But v_θ is not equivalent to any real tensor. A real form would give, by Lemma 3(b,c), a relation 2θ = constant + πs_σ modulo 2π with σ in {I,X,Z}. Then s_Y + s_σ
   would be constant modulo 2. Type Y composed with type σ is of type I, Z or X with the same product rule for the patterns, so s_{Yσ} would be constant with Yσ ≠ I. This contradicts Lemma 3(c).
5. *What is not covered.* Real AME(4,6) tensors that are not equivalent to a member of the two families. The complex families with support E ∪ P ∪ P' of the source are not treated either.
6. *Use of the sou
[... 1221 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T00:11:44

````
command:
cd /WORK; stat -c '%y %n' code/{orb,lam,obs}.py out/certificate.json out/check_output.txt out/README.md out/src/*.py | cut -c6-19,36-
python3 -I - <<'E'
import re
def sub(p,prs):
  s=open(p).read()
  for a,b in prs:
    assert s.count(a)==1,(p,a[:50],s.count(a)); s=s.replace(a,b)
  open(p,'w').write(s)
sub('out/proof.md',[
("is of type I, Z or X with the same product rule","is of type Y, Z or X (for σ = I, X, Z) with the same product rule"),
("this holds because","this holds because"),
("blocks are of the four different kinds.","blocks are of the four different kinds. (Here Y is i times the usual Pauli matrix σ_y. We use this real version and call it a Pauli matrix too. Only its class up to a phase matters.)"),
("So equality holds everywhere. ∎","So equality holds everywhere.\nCount dimensions: dim ker L = (60 + ρ) + (92 + ι) = 152 + 3 = 155 for the six classes with extra lines. The first two terms of the right side have dimensions 60 + 81 = 141 and 12, and they share the common phase\ndirection of the remark after Lemma 3. So their sum has dimension at most 152. Since Ex has dimension at most 3, it has dimension 3 and it meets the sum of the first two terms only in 0. ∎"),
("and T ∩ Ex_τ = 0 by the ranks in the proof of Lemma 5,","and T ∩ Ex_τ = 0 because T lies in u(6)^{⊕4}v and Ex meets this space only in 0 (last step of the proof of Lemma 5),"),
("and e is in Ex. By Lemma 3(b), S fixes","and e is in Ex. This decomposition need not be unique (the common phase direction lies in both of the first two terms). The averaging below does not use uniqueness, it works for any fixed choice of X, t and e. By Lemma 3(b), S fixes"),
])
sub('out/verify.py',[("{c:tab[c] for c in (1,2,9,12,13)}","{c:tab[c] for c in range(1,21)}")])
sub('out/README.md',[
("From 4143 random starts it found 275 real forms","From 4147 random starts it found 276 real forms"),("In 101 trials","In 102 trials"),
("with misfit at most 1.1e-6 (logs in `runs/`)","with misfit at most 1.05e-6 (the largest logged value is 1.044e-06, logs in `runs/`)"),
("Expected output: `check_output.txt`.","Expected output: `check_output.txt`. The line of claim 6 lists, for all twenty classes, how many real forms have each kernel dimension."),
])
s=open('out/sources.md').read().split('\n'); i=next(k for k,l in enumerate(s) if 'physics-commons/issues' in l); del s[i:i+2]; open('out/sources.md','w').write('\n'.join(s))
E
grep -n "issues" out/sources.md out/summary.json; cd out; (python3 -I verify.py > check_output.txt 2>&1; echo "exit $?") ; date -u; cut -c1-15 check_output.txt; grep "CLAIM 6" check_output.txt
````

### TOOL RESULT  2026-12-25T00:12:22

````
12-24 23:43:53 code/orb.py
12-24 23:44:58 code/lam.py
12-24 23:44:58 code/obs.py
12-24 23:46:52 out/certificate.json
12-24 23:52:39 out/check_output.txt
12-24 23:55:06 out/README.md
12-25 00:10:08 out/src/independent_test.py
12-24 23:46:47 out/src/make_certificate.py
exit 0
Fri Dec 25 00:12:22 UTC 2026
CLAIM 1: PASS  
CLAIM 2: PASS  
CLAIM 3: PASS  
CLAIM 4: PASS  
CLAIM 5: PASS  
CLAIM 6: PASS  
time 38 s
CLAIM 6: PASS  16 or 48 symmetric stabilizer elements per class, all 704 real forms are real, direct kernel dimension as predicted ({1: {60: 16}, 2: {62: 16}, 3: {60: 16}, 4: {60: 16}, 5: {60: 16}, 6: {60: 16}, 7: {60: 16}, 8: {60: 16}, 9: {60: 16, 62: 32}, 10: {62: 32, 60: 16}, 11: {62: 48}, 12: {62: 48}, 13: {60: 48}, 14: {60: 48}, 15: {60: 48}, 16: {60: 48}, 17: {60: 48}, 18: {60: 48}, 19: {60: 48}, 20: {60: 48}}), 192 forms leave the support E  [38s]
````

### TOOL CALL Bash  2026-12-25T00:12:33

````
command:
cd /WORK/out
python3 -I - <<'E'
import json,subprocess
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
s=open('log.md').read()
for a,b in [("# Log (UTC)\n","# Log (UTC)\nTimes come from the system clock or from the modification times of the files written in that step.\n"),
("2026-12-24 22:31 to 22:34 (approximate).","2026-12-24 22:31."),
("2026-12-24 23:41 to 23:55 (approximate).","2026-12-24 23:42 to 23:46 (file times of the first kernel computation and of `certificate.json`)."),
("2026-12-24 23:55 (written). Exact checker finished","2026-12-24 23:52 (file time of the stored checker output). Exact checker finished")]:
  assert s.count(a)==1,a; s=s.replace(a,b)
s=s.rstrip('\n')+f"""
- 2026-12-25 00:10 to 00:11. Revision after a review report that found no fatal problem. The independent random test now prints more digits and was run again. It is limited by time,
  so the counts changed slightly: 4147 starts, 276 real forms, none outside the theorem, 102 perturbation trials, largest misfit 1.044e-06.
- 2026-12-25 00:12. The checker now prints the kernel dimensions of the real forms for all twenty classes. Run again: all six claims pass in 38 s.
- {now}. Proof text corrected: a type in Remark 4 of Section 8, the dimension count behind the slice, a sentence on non-unique decompositions, and a note on the real matrix Y. No claim changed.
  Two public issues that were only screened for overlap were removed from the source list. Public issue search: 0 issues on this problem.
"""
open('log.md','w').write(s)
r=json.load(open('summary.json'))
r["checker_note"]="verify.py redoes the finite part in exact arithmetic in about 40 seconds, checks a stored symmetry certificate without the search, and computes the rank directly at all 704 listed real forms of all twenty classes. A separate random numerical test (276 real forms found, 102 perturbation trials) agrees."
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
E
cat log.md | cut -c1-150; grep -n 'approximate' *.md; grep -c ';' proof.md README.md log.md sources.md summary.json; grep -nE "4143|275|101 " README.md summary.json; grep -nE "notes_plan\.md|brief\.|notes_literature\.md|notes_review\.md|[setup file]|list_issues\.py" -r . ; sed -n '/Proof. The right side lies/,/∎/p' proof.md; echo "Revision done (review points 1-8), see out/log.md" >> ../notes.md; ls ../wait.json 2>&1
````

### TOOL RESULT  2026-12-25T00:12:33

````
Exit code 2
# Log (UTC)
Times come from the system clock or from the modification times of the files written in that step.
- 2026-12-24 22:29. Read the problem entry and the source paper. No earlier solution was listed in the inputs.
- 2026-12-24 22:31. Reduced real points of an orbit to symmetric stabilizer elements. First enumeration returned an empty group because
  of negative Smith pivots. Fixed. Orders are 16, 64 and 192.
- 2026-12-24 22:35. Ranks and second-order obstructions in floating point: every real point found is isolated. Dead end: covariant maps on
  three copies do not force the block form of the stabilizer. Replaced by a hand proof on product states of maximal overlap.
- 2026-12-24 22:37. Independent random search for real points never exceeds the enumerated counts.
- 2026-12-24 22:38. First assessment written. Exact arithmetic is still to be done.
- 2026-12-24 23:40. Prior-work search finished. The question is still stated as open in arXiv 2610.16673v2 and in its companion repository. No answer 
  found in papers, web pages, Zenodo, GitHub or the public issue search. The principle behind the reduction to symmetric stabilizer elements is
  standard Galois cohomology and will be cited.
- 2026-12-24 23:42 to 23:46 (file times of the first kernel computation and of `certificate.json`). New route: work at the representative with the ant
  classes. Symmetric maps never permute the words. The group action on word phases reproduces 8 and 12 classes. Result extended to the full complex fa
- 2026-12-24 23:52 (file time of the stored checker output). Exact checker finished, all six claims pass in 38 s. Tampered input fails. Independent ra
  theorem, 101 perturbation trials all return to the orthogonal orbit. Second-order step rewritten with an elementary estimate instead of the curve se
- 2026-12-24 23:55. Repeated the search for prior work (three web searches, public issue search with 0 issues). The source paper still lists the quest
- 2026-12-25 00:10 to 00:11. Revision after a review report that found no fatal problem. The independent random test now prints more digits and was r
  so the counts changed slightly: 4147 starts, 276 real forms, none outside the theorem, 102 perturbation trials, largest misfit 1.044e-06.
- 2026-12-25 00:12. The checker now prints the kernel dimensions of the real forms for all twenty classes. Run again: all six claims pass in 38 s.
- 2026-12-25 00:12. Proof text corrected: a type in Remark 4 of Section 8, the dimension count behind the slice, a sentence on non-unique decompositio
  Two public issues that were only screened for overlap were removed from the source list. Public issue search: 0 issues on this problem.
proof.md:0
README.md:0
log.md:0
sources.md:0
summary.json:0
Proof. The right side lies in ker L. For the first two terms this holds because LU maps and changes of the word phases keep the AME equations, and for w_k it is an exact integer check. The real parts of the right side contain the 60 vectors from so(6)^{⊕4}
and the real w_k. Let ρ be the number of real w_k. The rank of these vectors is at least 60 + ρ. The imaginary parts contain Yv with Y in the real symmetric local generators, the word phases and the imaginary w_k. Their rank is at least 92 + ι, where ι
is the number of imaginary w_k. On the other side rank J ≥ 1296 − 60 − ρ and rank K ≥ 1296 − 92 − ι. All four lower bounds are ranks modulo a prime. So equality holds everywhere.
Count dimensions: dim ker L = (60 + ρ) + (92 + ι) = 152 + 3 = 155 for the six classes with extra lines. The first two terms of the right side have dimensions 60 + 81 = 141 and 12, and they share the common phase
direction of the remark after Lemma 3. So their sum has dimension at most 152. Since Ex has dimension at most 3, it has dimension 3 and it meets the sum of the first two terms only in 0. ∎
ls: cannot access '../wait.json': No such file or directory
````

## ASSISTANT  2026-12-25T00:12:36

Done.
