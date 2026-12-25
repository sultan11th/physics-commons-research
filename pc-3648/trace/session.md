# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-3648. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T02:21:00 to 2026-12-25T03:05:55.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T02:21:00

[Instruction text removed. It starts the work on PC-3648 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T02:21:02

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-3648 | head -30; cat notes_plan.md | head -150

description:
List folder, check issues and read the plan
````

### TOOL RESULT  2026-12-25T02:21:03

````
Fri Dec 25 02:21:03 UTC 2026
.:
total 100
drwxrwxr-x   7 user user  4096 Dec 25 02:21 .
drwxrwxr-x 483 user user 20480 Dec 25 02:20 ..
-rw-rw-r--   1 user user  7195 Dec 24 22:29 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 24 23:41 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 22:29 out
-rw-rw-r--   1 user user  4423 Dec 24 22:29 notes_plan.md
-rw-rw-r--   1 user user  7375 Dec 24 23:43 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 24 22:29 runs
drwxrwxr-x   2 user user  4096 Dec 24 22:28 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 25 02:21 ..
-rw-rw-r-- 1 user user    2 Dec 24 22:18 accepted_results.json
-rw-rw-r-- 1 user user 3242 Dec 24 22:18 problem.json
-rw-rw-r-- 1 user user  101 Dec 24 22:18 related_index.md
-rw-rw-r-- 1 user user    2 Dec 24 22:18 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 22:29 .
drwxrwxr-x 7 user user 4096 Dec 25 02:21 ..
-rw-rw-r-- 1 user user 1346 Dec 24 23:43 log.md
-rw-rw-r-- 1 user user 1855 Dec 24 23:43 sources.md
   58   771  4423 notes_plan.md
   74  1397  7195 notes_statement.md
   87  1168  7375 notes_literature.md
  219  3336 18993 total
0 issue(s) name PC-3648
[setup line removed]

## Main target
Theorem. For every t >= 1, the commutant in End((C^2)^{2t}) of the total magnetizations M_a and the symmetrized sums
M_{ab,iota} + R M_{ab,iota} R (a, b in {1,2,3}, iota in {0,1}) is span{R^n Pi^{2 tau} : n = 0,1 and tau = 0,...,t-1}.
Its dimension is exactly 2t, with no exceptional sizes. With Lemma 3 of arXiv:2012.12254 this gives lim_{L to infinity} K_T(t,L) = 2t for all t,
when J and J' are nonzero (Corollary 2 there). The answer to the question as stated is yes.

## What counts as settled
A complete written proof for all t, plus a fast independent check at small t. Both halves of the question are covered: the form of the
commutant and the dimension 2t.

## Routes
Route A (preferred, a full proof sketch exists, see the brief).
1. D_t acts simply transitively on the 2t sites, so the one-magnon space V1 is its regular representation. Routine.
2. An A in the commutant acts on V1 as a combination of the 2t group elements. Known (the commutant of the right regular action is the left action).
3. Subtract that combination. The rest A' vanishes on V1, so it vanishes on K V1, where K is the generated algebra. Routine.
4. Cyclicity: K V1 is the whole space. This was the hard step. The probe found an argument for all t by induction on the arc length.
   It is written out in the brief. It still needs a careful write-up and an independent review.
5. The 2t elements are linearly independent, because they are already independent on V1. Routine.
Route B. Follow the proof of Theorem 3.1 in arXiv:2012.12254 (irreducible and inequivalent momentum blocks). The momentum 0 and pi blocks
split under R. Open in the source, and longer than Route A.
Route C. Deduce it from the self-dual kicked Ising theorem (arXiv:1805.00931). This fails, because that theorem is proved for odd ring length only
and its commutant has extra operators at even length. Our ring has even length 2t.

## Probe
- `scripts/cyclic.py` (log `runs/cyclic.log`): the commutant dimension from the full linear system is 2 at t = 1 and 4 at t = 2. K V1 has full rank
  in every magnetization sector for t = 1 to 5 (computed modulo a prime, and full rank mo
[... 2207 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:03

````
command:
cd /WORK; head -c 9000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md; cat notes.md 2>/dev/null | head -50

description:
Read the brief and prior-work search
````

### TOOL RESULT  2026-12-25T02:21:03

````
# Brief: commutant for time-reversal-symmetric dual-unitary circuits

## Exact statement
Ring of 2t qubits, sites 0,...,2t-1 (the source labels them by half-integers tau). Pi is the one-site shift. R maps site j to 2t-1-j.
Bonds of type iota are {j, j+1} with j = iota mod 2. Each type is a perfect matching of the ring.
- M_a = sum over all sites of sigma_a. M_{ab,iota} = sum over type-iota bonds (j, j+1) of sigma_a(j) sigma_b(j+1) (Eq. 61).
- R keeps the bond type and swaps the ends of a bond, so M_{ab,iota} + R M_{ab,iota} R = M_{ab,iota} + M_{ba,iota}.
- Generators (Eq. 77): M_a, and M_{ab,iota} + R M_{ab,iota} R, for a, b in {1,2,3} and iota in {0,1}. K is the algebra they generate.
- Claim (Conjecture 1, Eq. 79): K' = span{R^n Pi^{2 tau}}, of dimension 2t. Success is a proof for every t >= 1.
- Consequence (Corollary 2, Eq. 81): lim_{L to infinity} K_T(t,L) = 2t for J, J' nonzero, gates
  U = (u1 x u2) S exp(iJ s3 x s3) (u1^T x u2^T), W of the same form, and disorder u_x, w_x = u_x^T with densities in L^1 (Eqs. 68, 69, 80).

## Operators available in K
Take occupied = spin up and n = (1 + sigma_3)/2. The diagonal and raising combinations give, for each iota:
- S+ and S- (total raising and lowering). The global spin flip exp(i pi M_1/2), up to a phase.
- Q_iota = sum over bonds of (n_i s+_j + s+_i n_j). It fills the empty type-iota partner of each occupied site.
  It equals (S+)/2 plus half of the symmetrized (3,+) sum, because type iota is a perfect matching.
- H_iota = sum over bonds of (s+_i s-_j + h.c.). It moves a particle to its empty type-iota partner.
- N_iota = number of fully occupied type-iota bonds. Spectral projections of N_iota are in K.

## Proof (found in the probe, write it out carefully)
Let G = D_t. It has 2t elements and acts simply transitively on the 2t sites. V1 is the one-particle space, W = K V1. |X> is the state with occupied set X.

Reduction. Let A commute with K. A commutes with M_3, so it keeps V1. On V1, H_iota is the hop across type iota, which is right multiplication by one
of the two generating reflections of G. So A on V1 is in the commutant of the right regular action, which is the span of the 2t elements of G. Subtract
that combination and call the rest A'. A' commutes with K and kills V1, so it kills W. If W is the whole space, A' = 0. The same restriction to V1
shows that the 2t elements are independent.

Claim: W contains every |X>. The vacuum is S- V1. The sectors with 2t-1 and 2t particles follow by the spin flip. t = 1 is immediate. Let t >= 2.
Notation: |s>_i is the string s placed on sites i, i+1, .... Induct on the arc length l. The strings are |1 z 1>_i with z of length r = l-2.
"Mod shorter" means modulo strings of smaller length, already in W.

1. Even l. The arc of length l-1 is odd, so its left and right outer bonds have different types. Let iota be the right outer type. If z ends with 1, Q_iota on
   the string without its last site gives the target mod shorter. If z ends with 0, H_iota on the string 1 z_1...z_{r-1} 1 gives the target mod shorter.
2. Odd l, relation. The arc of length l-1 has the same outer type iota on both sides. Write z = y c. Q_iota (if c = 1) or H_iota (if c = 0) on |1 y 1>_i
   gives |1 y c 1>_i + |1 c y 1>_{i-1} in W, mod shorter. So (i, z) is linked to (i-1, rotated z). If one state of a linked orbit is in W, all are.
   Let iota' be the other type.
3. r >= 3, z contains 00 cyclically and also a 1. Rotate to c = 0 and y_1 != y_last. The N_iota' values of the two terms differ by
   (1-c)(y_1 - y_last), which is nonzero. Project. The orbit is in W.
4. r >= 3, z contains a 0 but no 00 cyclically. Since r is odd, the cyclic string contains 1 0 1 1. Use the relation with c = 1, y_1 = 0, y_2 = 1, y_last = 1
   and apply H_iota'. The hops inside y give relations again, so subtract them. The rest is |1 0 1 y_2 ... y_last 1>_{i-1}, plus two strings of length l+1
   where an end particle moved outward, mod shorter. The N_iota value of the first exceeds that 
[... 10551 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:07

````
command:
cd /WORK; cat input/problem.json; cat out/log.md out/sources.md; ls -la scripts runs dl; tail -20 runs/*.log; P=/PAPERS/2012.12254.txt; grep -n "Lemma 3\|Lemma 4\|Corollary 2\|Conjecture 1\|Theorem 3\|Lemma 2\|^.*4\.5\|(53)\|(61)" $P | cut -c1-160 | head -60

description:
Read problem file, logs, and locate source statements
````

### TOOL RESULT  2026-12-25T02:21:07

````
{
 "id": "PC-003648",
 "no": 3648,
 "title": "Circular orthogonal ensemble spectral ramp in time-reversal-symmetric dual-unitary circuits",
 "summary": "Do the only matrices commuting with a given set of spin operators come from shifts and reflections, giving random matrix statistics?",
 "statement": "Take a periodic qubit chain with a two-layer Floquet circuit $U_L$ on $2L$ sites. The two-qubit gates are dual-unitary, meaning they stay unitary after reshuffling their legs to exchange space and time. Consider the spinless time-reversal-symmetric ensemble with antiunitary time reversal squaring to $+1$. The fixed two-site gates are symmetric in the chosen basis, and smooth on-site rotations are drawn independently across space and paired with their transposes in the other layer. The disorder is held fixed across periods. At integer period count $t$, average $|\\operatorname{tr}U_L^t|^2$ over disorder and take $L\\to\\infty$ first. For the mixing gates admitting the space-transfer reduction, this quantity equals the dimension of a commutant on a ring of $2t$ temporal qubits. Its generators are the total Pauli magnetizations and the nearest-neighbor Pauli-product sums on the two sublattices after adding each pair sum to its temporally reflected image. Are all matrices commuting with these generators linear combinations of two-site cyclic shifts and their products with reflection? That would give the dimension $2t$ and the circular orthogonal ensemble ramp in the generic case.",
 "field": "quantum_physics",
 "sub": "quantum-dynamics-and-chaos",
 "also": [
  "mathematical_physics",
  "quantum_information",
  "statistical"
 ],
 "tags": [
  "dual-unitary circuits",
  "Floquet circuits",
  "random matrix theory",
  "spectral form factor",
  "transfer matrices"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2020,
 "evidence": "E3",
 "tier": "research_frontier",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits",
   "venue": "Commun. Math. Phys. 387, 597-620 (2021)",
   "year": 2021,
   "url": "https://arxiv.org/abs/2012.12254",
   "role": "posed"
  },
  {
   "venue": "SciPost Phys. Lect. Notes 124 (2026)",
   "year": 2026,
   "url": "https://arxiv.org/abs/2601.22375",
   "role": "restated as open"
  },
  {
   "title": "Exactly solvable quantum many-body dynamics from space-time duality",
   "venue": "Reviews of Modern Physics",
   "year": 2026,
   "url": "https://doi.org/10.1103/yx73-dk86",
   "role": "restated as open"
  }
 ],
 "verification": "expert",
 "still_open": "Are all matrices commuting with these generators linear combinations of two-site cyclic shifts and their products with reflection?",
 "still_open_source": {
  "url": "https://arxiv.org/abs/2601.22375",
  "locator": "Lecture 3, Sec. 3.2.1, final remark 1 after Eq. (3.48)"
 },
 "difficulty": 2,
 "importance": 2,
 "entry_point": "Compute the commutant dimension exactly for small temporal rings and list exceptional sizes where extra commuting matrices appear.",
 "importance_why": "It would complete a proof of random matrix spectral statistics for a broad class of time-reversal-symmetric many-body circuits."
}# Log
- 2026-12-24 22:29 UTC: Read the problem entry. The public issue search shows no earlier result.
- 2026-12-24 22:29 UTC: Read the posing paper, the lecture notes, the review passage and the kicked Ising papers. The time-reversal commutant is stated as open.
- 2026-12-24 22:29 UTC: Computed the commutant dimension directly (2 at t = 1, 4 at t = 2) and the cyclic span of the one-magnon space (full for t = 1 to 5).
- 2026-12-24 22:29 UTC: Found a proof sketch for all t by induction on arc length. A replay of each deduction passes for t = 2 to 6.
- 2026-12-24 22:29 UTC: Solved the transfer-matrix conditions directly at t = 1, 2. There are 2t solutions, all with phase 0.
- 2026-12-24 22:29 UTC: Dead end: the kicked Ising theorem does not imply the
[... 11314 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:08

````
command:
cd /WORK; cat scripts/proofcheck.py

description:
Read the probe's replay script
````

### TOOL RESULT  2026-12-25T02:21:08

````
# Replays the proof that K.V1 = whole space. "known" = basis configurations already shown to lie in W=K.V1.
# Every deduction applies generators to known vectors, projects on N eigenvalues, subtracts known vectors.
import sys
from collections import defaultdict
def run(t):
    n=2*t
    part=lambda i,ty: (i+1)%n if i%2==ty else (i-1)%n     # bond type ty: (j,j+1), j%2==ty
    def app(f,v):
        o=defaultdict(int)
        for X,c in v.items():
            for Y in f(X): o[Y]+=c
        return {k:c for k,c in o.items() if c}
    Q=lambda ty:(lambda X:[X|{part(i,ty)} for i in X if part(i,ty) not in X])
    H=lambda ty:(lambda X:[(X-{i})|{part(i,ty)} for i in X if part(i,ty) not in X])
    Sp=lambda X:[X|{j} for j in range(n) if j not in X]
    Sm=lambda X:[X-{j} for j in X]
    Nn=lambda ty,X:sum(1 for i in X if part(i,ty) in X)//2
    known=set()
    def red(v): return {k:c for k,c in v.items() if k not in known}
    def split(v,ty):
        o=defaultdict(dict)
        for X,c in v.items(): o[Nn(ty,X)][X]=c
        return o.values()
    arc=lambda i,s: frozenset((i+k)%n for k,b in enumerate(s) if b)
    def learn(v,why,target):
        v=red(v)
        assert set(v)<= {target}, (t,why,target,v)
        assert target in known or v, (t,why,'empty')
        known.add(target); 
    for i in range(n): known.add(frozenset([i]))
    known.add(frozenset())
    full=frozenset(range(n)); known.add(full)
    for i in range(n): known.add(full-{i})               # global spin flip lies in K
    bits=lambda x,r:tuple((x>>k)&1 for k in range(r))
    for l in range(2,n+1):
        r=l-2
        if l%2==0:
            for i in range(n):
                for x in range(1<<r):
                    z=bits(x,r); s=(1,)+z+(1,); T=arc(i,s); e=(i+l-2)%n
                    ty=0 if part(e,0)==(i+l-1)%n else 1
                    if s[-2]: src=arc(i,s[:-1]); learn(app(Q(ty),{src:1}),'evenQ',T)
                    else: src=arc(i,s[:-2]+(1,)); learn(app(H(ty),{src:1}),'evenH',T)
                    assert src in known
            continue
        rel={}
        for i in range(n):
            for x in range(1<<r):
                z=bits(x,r); y,c=z[:-1],z[-1]
                A=arc(i,(1,)+z+(1,)); B=arc(i-1,(1,c)+y+(1,)); io=0 if part(i,0)==(i-1)%n else 1
                Y=arc(i,(1,)+y+(1,)); assert Y in known
                v=red(app(Q(io) if c else H(io),{Y:1}))
                want=red({A:1,B:1}) if A!=B else red({A:2})
                assert v==want,(t,l,i,z,v)
                rel[i,z]=(A,B,io,{A:1,B:1})
        def propagate():
            ch=True
            while ch:
                ch=False
                for A,B,_,_ in rel.values():
                    if (A in known)!=(B in known): known.update((A,B)); ch=True
        if l==3:
            if l<n-1:
                v=defaultdict(int)
                for i in range(n):
                    for j in range(n):
                        if j!=i: v[frozenset((i,j))]+=(-1)**i
                v={k:c for k,c in v.items() if c}; ok=0
                for a in (0,1):
                    w=app(Q(a),v); w={X:c for X,c in w.items() if Nn(1-a,X)}
                    # W contains w = combination of T_i; with T_i+T_{i-1} in W get T_i iff alternating sum nonzero
                    Ts={arc(i,(1,1,1)):(-1)**i for i in range(n)}
                    assert set(w)<=set(Ts); ok|=sum(Ts[X]*c for X,c in w.items())!=0
                assert ok
                known.update(Ts)
            for i in range(n):
                learn(app(Sm,{arc(i,(1,1,1)):1}),'E3',arc(i,(1,0,1)))
            continue
        for (i,z),(A,B,io,R) in rel.items():             # step N: c=0, y1 != ylast
            y,c=z[:-1],z[-1]
            if c==0 and y[0]!=y[-1]: assert Nn(1-io,A)!=Nn(1-io,B); known.update((A,B))
        propagate()
        for (i,z),(A,B,io,R) in rel.items():             # step H: c=1, y1=0,y2=1,ylast=1
            y,c=z[:-1],z[-1]
            if not(c==1 and y[0]==0 and y[1]==1 and y[-1]==1): continue
            w=app(H(1-io
[... 1225 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:29

````
command:
cd /PAPERS; P=2012.12254.txt; sed -n '5880,6192p' $P | grep -v 'pgf\|^$\|lxSVG' | cut -c1-900

description:
Read the source's main results section
````

### TOOL RESULT  2026-12-25T02:22:29

````
(iii)
For any unimodular eigenvalue $\lambda$ , $|\lambda|=1$ , its algebraic and geometric multiplicities coincide (i.e. its Jordan blocks are trivial).
In essence, (i) and (iii) mean that $\mathbb{T}$ is a linear non-expansive mapping over $\mathcal{H}_{2t}\otimes\mathcal{H}_{2t}$, while (ii) suggests that computation of invariant subspaces can be reduced to simpler algebraic problems. Indeed, it ensures that for dual-unitary circuits
$\mathcal{N}(\phi):=\frac{1}{L}\sum_{\ell=1}^{L}e^{-i\phi\ell}K(t,\ell)$
(50)
approaches a finite value when $L\to\infty$ which is given by the number of linearly independent solutions $\ket{A}$ of the system of equations ( 49 ). The number of solutions for $\phi=0$ give the SFF averaged over the system size, while showing that $\phi=0$ is the only phase for which there are nontrivial solutions gives the thermodynamic limit $\lim_{L\to\infty}K(t,L)$.
In order to further simplify the conditions ( 49 ) we introduce a vector-operator isomorphism $\mathcal{H}\otimes\mathcal{H}\overset{vo}{\longleftrightarrow}{\rm End}(\mathcal{H})$. Specifically, we define in the canonical basis ( 5 ):
$\ket{j}\otimes\ket{j^{\prime}}\overset{vo}{\longleftrightarrow}\ket{j}\bra{j^{\prime}}\,.$
(51)
This implies that the problem of finding all linearly independent states $\ket{A}$ solving ( 49 ) is mapped to the one of finding all linearly
independent operators $A$ satisfying, for all $a\in\{1,2,\ldots,d^{2}-1\}$ and $\iota\in\{0,1\}$:
$\tilde{\mathbb{U}}\tilde{\mathbb{W}}A\tilde{\mathbb{W}}^{\dagger}\tilde{\mathbb{U}}^{\dagger}=e^{i\phi}A,\quad[M_{a,\iota},A]=0,\quad[\tilde{\mathbb{W}}^{\dagger}M_{a,\iota}\tilde{\mathbb{W}},A]=0\,.$
(52)
The above conditions can be simplified further by making use of an explicit parametrisation of a dual-unitary matrices. Specifically, we parametrise the matrix $D\in{\rm End}(\mathbb{C}^{d}\otimes\mathbb{C}^{d})$ fulfilling $DD^{\dagger}=D^{\dagger}D=\mathbbm{1}$ and $\tilde{D}\tilde{D}^{\dagger}=\tilde{D}^{\dagger}\tilde{D}=\mathbbm{1}$ as follows
$D=(u_{1}\otimes u_{2})Se^{iJs_{3}\otimes s_{3}}(u_{3}\otimes u_{4}),\qquad\qquad J\in[0,\pi],$
(53)
where $u_{j}\in{\rm U}(d)$ are arbitrary unitary matrices (‘local gates’) and $S\in{\rm End}(\mathbb{C}^{d}\otimes\mathbb{C}^{d})$ is the SWAP operator defined as
$S\ket{j_{1}}\otimes\ket{j_{2}}=\ket{j_{2}}\otimes\ket{j_{1}}\qquad\forall j_{1},j_{2}\in\{0,1,\ldots d-1\}\,.$
(54)
Finally, here and in the following $s_{1},s_{2},s_{3}$ designate the ‘spin matrices’ carrying $d-$dimensional irreducible representation of $SU(2)$ over $\mathcal{H}_{1}$, satisfying
$[s_{a},s_{b}]=i\sum_{c=1}^{3}\epsilon_{abc}s_{c},$
(55)
where $\epsilon_{abc}$ is the three-dimensional Levi-Civita tensor,
and we choose $s_{3}$ to be diagonal in the canonical basis
( 5 )
$s_{3}={\rm diag}\left(-\frac{d-1}{2},-\frac{d-3}{2},\ldots,\frac{d-1}{2}\right)\,.$
(56)
Local embeddings into ${\rm End}(\mathcal{H}_{2t})$ are, like in ( 39 ), defined as
$s_{a,\tau}:=\Pi^{2\tau}_{2t}(s_{a}\otimes\mathbbm{1}_{2t-1})\Pi^{-2\tau}_{2t}\,.$
(57)
Note that for $d=2$ the parametrisation ( 53 ) exhausts all dual-unitary circuits [ 31 ] while for $d>2$ it characterises a physically interesting sub-class [ 33 ] .
Plugging ( 53 ) in the definitions ( 35 )–( 36 ) we find
$\displaystyle\tilde{\mathbb{U}}=e^{i\theta}e^{i\boldsymbol{\alpha}_{0}\cdot\boldsymbol{M}_{0}}e^{i\boldsymbol{\alpha}_{1}\cdot\boldsymbol{M}_{1}}\,\tilde{\mathbb{V}}\,e^{i\boldsymbol{\beta}_{0}\cdot\boldsymbol{M}_{0}}e^{i\boldsymbol{\beta}_{1}\cdot\boldsymbol{M}_{1}},$
$\displaystyle\tilde{\mathbb{W}}=e^{i\theta^{\prime}}e^{i\boldsymbol{\gamma}_{0}\cdot\boldsymbol{M}_{0}}e^{i\boldsymbol{\gamma}_{1}\cdot\boldsymbol{M}_{1}}\,\tilde{\mathbb{V}}^{\prime}\,e^{i\boldsymbol{\delta}_{0}\cdot\boldsymbol{M}_{0}}e^{i\boldsymbol{\delta}_{1}\cdot\boldsymbol{M}_{1}},$
(58)
where $\boldsymbol{\alpha}_{\iota},\boldsymbol{\beta}_{\iota},\boldsymbol{\gamma}_{\iota},\boldsymbol{\delta}_{\iota}\in\mathbb{R}^{d^{2}-1}$, $\theta,\theta^{\prime
[... 12998 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:30

````
command:
cd /PAPERS; P=2012.12254.txt; grep -n '^#' $P | tail -25; sed -n '6194,6332p' $P | grep -v 'pgf\|^$\|lxSVG' | cut -c1-900

description:
Read the proof of the reduction lemma
````

### TOOL RESULT  2026-12-25T02:22:30

````
6017:### 3.2 Results on SFF at large $L$ for T-symmetric dual-unitary circuits
6075:###### Lemma 3
6103:###### Conjecture 1
6113:###### Lemma 4
6119:###### Corollary 2
6137:## 4 Proofs
6139:### 4.1 Proof of Lemma 1
6194:### 4.2 Proof of Lemma 2
6333:### 4.3 Proof of Theorem 3.1
6337:###### Lemma 5
6360:### 4.4 Proof of Lemma 5
6595:### 4.5 Proof of Lemma 3
6724:### 4.6 Proof of Lemma 4
6752:## 5 Discussion of the results and their possible extensions
6756:### 5.1 Spatially inhomogeneous interactions
6809:###### Theorem 5.1
6835:#### 5.1.1 Proof of Theorem 5.1
6851:###### Lemma 6
6879:###### Lemma 7
6887:#### 5.1.2 Proof of Lemma 6
6920:#### 5.1.3 Proof of Lemma 7
6951:### 5.2 Fluctuations of the spectral form factor
7039:### 5.3 Singular on-site disorder distributions
7111:###### Acknowledgements.
7115:## References
### 4.2 Proof of Lemma 2
Plugging ( 58 ) into the first condition ( 52 ) and using the second condition to commute $\boldsymbol{\alpha}\cdot\boldsymbol{M}_{\iota}$ around $A$ we bring the conditions ( 52 ) to the following form
$\displaystyle\tilde{\mathbb{V}}\,\tilde{\mathbb{V}}^{\prime}A\tilde{\mathbb{V}}^{\prime{\dagger}}\tilde{\mathbb{V}}^{\dagger}$
$\displaystyle\!\!=e^{i\phi}A,$
$\displaystyle[M_{a,\iota},A]$
$\displaystyle\!=\!0,$
$\displaystyle[\tilde{\mathbb{V}}^{\prime{\dagger}}M_{a,\iota}\tilde{\mathbb{V}}^{\prime},A]$
$\displaystyle=0,$
(87)
where $a\in\{1,2,3\}$, $\iota\in\{0,1\}$.
Let us now consider more closely the operator in the last relation. Considering for example $\iota=0$
sublattice and a combination of generators which yields
the first spin matrix
$s_{1}=\boldsymbol{\alpha}\cdot\boldsymbol{\sigma}$,
$\displaystyle\tilde{\mathbb{V}}^{\prime{\dagger}}(\boldsymbol{\alpha}\!\cdot\!\boldsymbol{M}_{0})\tilde{\mathbb{V}}^{\prime}$
$\displaystyle=\sum_{\tau\in\mathbb{Z}_{t}}\exp\left[-iJ^{\prime}s_{3,\tau-\frac{1}{2}}s_{3,\tau}\right]s_{1,\tau-\frac{1}{2}}\exp\left[iJ^{\prime}s_{3,\tau-\frac{1}{2}}s_{3,\tau}\right]\,,$
(88)
where we used $S^{\dagger}(\mathbbm{1}\otimes s_{a})S=s_{a}\otimes\mathbbm{1}$. Resolving the identity in an eigenbasis of $s_{3}$ we find
$\displaystyle\tilde{\mathbb{V}}^{\prime{\dagger}}(\boldsymbol{\alpha}\!\cdot\!\boldsymbol{M}_{0})\tilde{\mathbb{V}}^{\prime}$
$\displaystyle=\sum_{\tau\in\mathbb{Z}_{t}}s_{1,\tau-\frac{1}{2}}\cos(J^{\prime}s_{3,\tau})+s_{2,\tau\!-\!\frac{1}{2}}\sin(J^{\prime}s_{3,\tau}).$
(89)
Next, we consider
$\displaystyle\tilde{\mathbb{V}}^{\prime{\dagger}}(\boldsymbol{\alpha}\!\cdot\!\boldsymbol{M}_{0})\tilde{\mathbb{V}}^{\prime}-e^{i\frac{\pi}{2}\boldsymbol{\alpha}\cdot\boldsymbol{M}_{0}}\tilde{\mathbb{V}}^{\prime{\dagger}}(\boldsymbol{\alpha}\!\cdot\!\boldsymbol{M}_{0})\tilde{\mathbb{V}}^{\prime}e^{-i\frac{\pi}{2}\boldsymbol{\alpha}\cdot\boldsymbol{M}_{0}}=$
$\displaystyle=2\!\sum_{\tau\in\mathbb{Z}_{t}}\!s_{2,\tau-\frac{1}{2}}\sin(J^{\prime}s_{3,\tau}).$
(90)
Since $\sin(J^{\prime}s_{3})$ is Hermitian and traceless it can be expanded in terms of the generators $\{\sigma_{a}\}$, i.e.
$\sin(J^{\prime}s_{3})=\boldsymbol{c}(J^{\prime})\cdot\boldsymbol{\sigma}\,,\quad\textrm{where}\quad\boldsymbol{c}(J^{\prime})\neq\boldsymbol{0}\;\;\textrm{for}\;\;J^{\prime}\neq 0\,.$
(91)
Furthermore, since the adjoint representation of
${\rm SU}(d)$ is irreducible, we can for any non-vanishing vector
$\boldsymbol{\beta}\in\mathbb{R}^{d^{2}-1}$, and
$b\in\{1,\ldots,d^{2}-1\}$
find a vector $\boldsymbol{\gamma}\in\mathbb{R}^{d^{2}-1}$, such that
$e^{i\boldsymbol{\gamma}\cdot\boldsymbol{M}_{\iota}}(\boldsymbol{\beta}\cdot\boldsymbol{\sigma}_{\tau+\frac{1}{2}\iota})e^{-i\boldsymbol{\gamma}\cdot\boldsymbol{M}_{\iota}}=\sigma_{b,\tau+\frac{1}{2}\iota},\quad\tau\in\mathbb{Z}_{t}\,.$
(92)
This means that, conjugating the operators on r.h.s.
of ( 90 ) with appropriate
$\boldsymbol{\gamma}\cdot\boldsymbol{M}_{\iota}$
on
integer ($\iota=0$) and half-odd integer ($\iota=1$) spin sub-lattices independently, we can produce any operator of the form $M_{ab,1}$ (cf. ( 61 )). Since $A$ c
[... 3324 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:33

````
command:
cd /PAPERS; P=2012.12254.txt; sed -n '6595,6752p' $P | grep -v 'pgf\|^$\|lxSVG' | cut -c1-900; grep -n "(35)\|(36)\|(9a)\|(9b)\|(11)\|(39)\|(47)\|(48)\|(49)\|(40)\|(41)\|^(2)\|^(14)\|^(27)" $P

description:
Read Lemma 3 proof and find definitions
````

### TOOL RESULT  2026-12-25T02:22:33

````
### 4.5 Proof of Lemma 3
We consider $d=2$, where $s_{a}=\frac{1}{2}\sigma_{a}$, $a\in\{1,2,3\}$, and begin by writing the analogue of ( 87 ). To this aim we plug the form ( 53 ) in the definitions ( 35 , 36 ) and use the constraints ( 67 , 68 ) to find
$\displaystyle\tilde{\mathbb{U}}=e^{i\theta}e^{i\boldsymbol{\alpha}\cdot\boldsymbol{M}}\,\tilde{\mathbb{V}}\,e^{i\boldsymbol{\beta}\cdot\boldsymbol{M}},$
$\displaystyle\tilde{\mathbb{W}}=e^{i\theta^{\prime}}e^{i\boldsymbol{\gamma}\cdot\boldsymbol{M}}\,\tilde{\mathbb{V}}^{\prime}\,e^{i\boldsymbol{\delta}\cdot\boldsymbol{M}}\!,$
(139)
where $\boldsymbol{\alpha},\boldsymbol{\beta},\boldsymbol{\gamma},\boldsymbol{\delta}\in\mathbb{R}^{3}$, $\theta,\theta^{\prime}\in\mathbb{R}$,
$\boldsymbol{M}=(M_{1},M_{2},M_{3})$, while
$\tilde{\mathbb{V}}$ and $\tilde{\mathbb{V}}^{\prime}$ are defined in ( 59 ).
Substituting now ( 139 ) into the first condition ( 74 ) and using the second condition to commute $\boldsymbol{\alpha}\cdot\boldsymbol{M}$ around $A$ we find the desired analogue of ( 87 )
$\displaystyle\tilde{\mathbb{V}}\,\tilde{\mathbb{V}}^{\prime}A\tilde{\mathbb{V}}^{\prime{\dagger}}\tilde{\mathbb{V}}^{\dagger}$
$\displaystyle\!\!=e^{i\phi}A,$
$\displaystyle[M_{a},A]$
$\displaystyle\!=\!0,$
$\displaystyle[\tilde{\mathbb{V}}^{\prime{\dagger}}M_{a}\tilde{\mathbb{V}}^{\prime},A]$
$\displaystyle=0,$
$\displaystyle a$
$\displaystyle\in\{1,2,3\}\,.$
(140)
Next we consider
$\displaystyle\tilde{\mathbb{V}}^{\prime{\dagger}}M_{1}\tilde{\mathbb{V}}^{\prime}$
$\displaystyle=\tilde{\mathbb{V}}^{\prime{\dagger}}M_{1,1}\tilde{\mathbb{V}}^{\prime}+\tilde{\mathbb{V}}^{\prime{\dagger}}M_{1,0}\tilde{\mathbb{V}}^{\prime}$
$\displaystyle=\sin(2J^{\prime})(M_{32,1}+M_{23,1})+\cos(2J^{\prime})M_{1},$
(141)
$\displaystyle\tilde{\mathbb{V}}M_{1}\tilde{\mathbb{V}}^{\dagger}$
$\displaystyle=\tilde{\mathbb{V}}M_{1,1}\tilde{\mathbb{V}}^{\dagger}+\tilde{\mathbb{V}}M_{1,0}\tilde{\mathbb{V}}^{\dagger}$
$\displaystyle=-\sin(2J)(M_{32,0}+M_{23,0})+\cos(2J)M_{1}\,.$
(142)
where we used ( 89 ) and ( 95 ) specialised to the case $d=2$.
From these relations we see that, for $J,J^{\prime}\neq 0$, $A$ commutes with $\{M_{32,\iota}+M_{23,\iota}\}_{\iota=0,1}$. Using the second of ( 140 ) to make generic ${\rm SU}(2)$ rotations we find that actually $A$ commutes with the following 10 operators
$\displaystyle\{M_{12,\iota}+M_{21,\iota},$
$\displaystyle M_{13,\iota}+M_{31,\iota},$
$\displaystyle M_{23,\iota}+M_{32,\iota},M_{11,\iota}-M_{22,\iota},M_{11,\iota}-M_{33,\iota}\}_{\iota=0,1}.$
(143)
In fact, $A$ commutes also with $\{M_{aa,\iota}\}$. To show that we consider the following objects
$\displaystyle P_{\bar{\iota}}(P_{\iota}P_{\bar{\iota}})^{\frac{t}{2}-1}(M_{11,\iota}-M_{33,\iota})({P_{\iota}P_{\bar{\iota}}})^{1-\frac{t}{2}}P^{-1}_{\bar{\iota}}$
$\displaystyle=-S_{3}M_{11,\iota}-M_{33,\iota},\qquad\qquad\qquad\quad t\,\,\text{even}$
(144)
$\displaystyle(P_{\iota}P_{\bar{\iota}})^{\frac{t-1}{2}}(M_{11,\iota}-M_{33,\iota})(P_{\iota}P_{\bar{\iota}})^{-\frac{t-1}{2}}$
$\displaystyle=-S_{3}M_{11,\bar{\iota}}+M_{33,\bar{\iota}},\qquad\qquad\qquad\quad t\,\,\text{odd}$
(145)
for $\iota\in\{0,1\}$, $\bar{\iota}:=1-\iota$, and we defined
$S_{a}=\sigma^{\otimes 2t}_{a}=i^{2t}e^{i\frac{\pi}{2}M_{a}},\qquad\qquad P_{\iota}=e^{i\frac{\pi}{4}(M_{11,\iota}-M_{22,\iota})}\,.$
(146)
The left hand sides of ( 144 ) and ( 145 ) commute with $A$ by construction, therefore we find
$\displaystyle[A,S_{3}M_{11,\iota}+M_{33,\iota}]=0,$
$\displaystyle t\,\,\text{even}$
(147)
$\displaystyle[A,S_{3}M_{11,\iota}-M_{33,\iota}]=0,$
$\displaystyle t\,\,\text{odd}.$
(148)
Using that $A$ commutes with $\{S_{a}\}_{a=1,2,3}$ and with the operators ( 143 ) we then have
$\displaystyle[A,(S_{a}+\mathbbm{1}_{t})M_{bb,\iota}]=(S_{a}+\mathbbm{1}_{t})[A,M_{bb,\iota}]=0,$
$\displaystyle t\,\,\text{even}$
(149)
$\displaystyle[A,(S_{a}-\mathbbm{1}_{t})M_{bb,\iota}]=(S_{a}-\mathbbm{1}_{t})[A,M_{bb,\iota}]=0,$
$\displaystyle t\,\,\text{odd}\,.$
(150)
At this point we
[... 2973 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:22:34

````
command:
cd /WORK; cat scripts/reduction.py scripts/cyclic.py; cat runs/*.log; ls /TOOLS/python3; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__)"

description:
Read probe scripts and check library versions
````

### TOOL RESULT  2026-12-25T02:22:35

````
# dimension of solutions A of [M_a,A]=0, [V'^+ M_a V',A]=0, V V' A (V V')^+ = e^{i phi} A, summed over phi (Lemma 3 input, eq 74/140)
import numpy as np, scipy.linalg as la
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
S=np.eye(4)[[0,2,1,3]]
def comm(gs):
    N=gs[0].shape[0];I=np.eye(N); M=0
    for g in gs:
        for h in (g,g.conj().T):
            K=np.kron(h,I)-np.kron(I,h.T); M=M+K.conj().T@K
    w,v=np.linalg.eigh(M); return v[:,w<1e-7]
for t in (1,2):
  n=2*t;N=2**n
  site=lambda a,i:np.kron(np.kron(np.eye(2**i),s[a]),np.eye(2**(n-i-1)))
  Pi=np.zeros((N,N))
  for x in range(N): Pi[((x<<1)|(x>>(n-1)))&(N-1),x]=1
  Ma=[sum(site(a,i) for i in range(n)) for a in range(3)]
  for J,Jp in ((1.0,.7),(np.pi,np.pi),(np.pi,.3),(.2,2.9)):
    g=lambda j:[email redacted](1j*j/4*np.kron(s[2],s[2]))
    pw=lambda m:m if t==1 else np.kron(m,m)
    V=pw(g(J));Vp=Pi@pw(g(Jp))@Pi.T
    B=comm(Ma+[Vp.conj().T@m@Vp for m in Ma])
    F=V@Vp; T=np.kron(F,F.conj()); 
    # unimodular invariant part of compression of T to B, peeled to invariant subspace
    X=B
    while True:
        R=T@X-X@(X.conj().T@T@X); u,sv,vh=np.linalg.svd(R,full_matrices=True)
        k=int((sv>1e-8).sum())
        if k==0: break
        X=[email redacted]().T[:,k:]
    print(t,J,Jp,'dim before',B.shape[1],'invariant',X.shape[1],'phases',np.round(np.angle(np.linalg.eigvals(X.conj().T@T@X)),6))
# (1) rank of K.V1 by magnetization sector (mod p), (2) direct commutant dimension for small t
import numpy as np, sys
from math import comb
import scipy.sparse as sp
p=2147483629 if False else 1000003
def ops(t):
    n=2*t; N=1<<n; idx=np.arange(N)
    bit=lambda i:(idx>>i)&1
    def mk(fs):
        M=sp.csr_matrix((N,N),dtype=np.int64)
        for (mask,cond) in fs:
            s=idx[cond]; M=M+sp.csr_matrix((np.ones(len(s),dtype=np.int64),(s^mask,s)),shape=(N,N))
        return M.tocsr()
    G={}
    G['S+']=mk([(1<<i,bit(i)==0) for i in range(n)])
    for io in (0,1):
        B=[(i,(i+1)%n) for i in range(io,n,2)]
        G['Q%d'%io]=mk([(1<<j,(bit(i)==1)&(bit(j)==0)) for a in B for (i,j) in (a,a[::-1])])  # n_i s+_j + n_j s+_i
        G['P%d'%io]=mk([((1<<i)^(1<<j),(bit(i)==0)&(bit(j)==0)) for i,j in B]) if n>2 or True else None
        G['H%d'%io]=mk([((1<<i)^(1<<j),bit(i)!=bit(j)) for i,j in B])
        G['N%d'%io]=mk([(0,(bit(i)==1)&(bit(j)==1)) for i,j in B])
    for k in ['S+','Q0','Q1','P0','P1']: G[k+'^T']=G[k].T.tocsr()
    return G
class Ech:
    def __init__(s,N): s.R=np.zeros((0,N),dtype=np.int64); s.piv=[]
    def add(s,V):
        V=V%p
        if len(s.piv): V=(V-matmod(V[:,s.piv],s.R))%p
        new=[]
        r=0
        for c in range(V.shape[1]):
            if r==V.shape[0]: break
            nz=np.nonzero(V[r:,c])[0]
            if len(nz)==0: continue
            q=r+nz[0]
            if q!=r: V[[r,q]]=V[[q,r]]
            V[r]=V[r]*pow(int(V[r,c]),p-2,p)%p
            o=np.nonzero(V[:,c])[0]; o=o[o!=r]
            V[o]=(V[o]-np.outer(V[o,c],V[r]))%p
            new.append(c); r+=1
        V=V[:r]
        if r:
            if len(s.piv): s.R=(s.R-matmod(s.R[:,new],V))%p
            s.R=np.vstack([s.R,V]); s.piv+=new
        return V
def matmod(A,B):
    # split to stay below 2^53
    A1=A>>10; A0=A&1023
    f=lambda X:np.rint(X.astype(float)@B.astype(float)).astype(np.int64)%p
    return (f(A1)*1024+f(A0))%p
def cyc(t,skip=()):
    n=2*t;N=1<<n;G=ops(t)
    G={k:v for k,v in G.items() if not any(k.startswith(s) for s in skip)}
    pc=np.array([bin(x).count('1') for x in range(N)])
    sec=[np.nonzero(pc==m)[0] for m in range(n+1)]
    E=[Ech(len(s)) for s in sec]
    V=np.zeros((n,N),dtype=np.int64)
    for i in range(n): V[i,1<<i]=1
    todo=[(1,E[1].add(V[:,sec[1]]))]
    d={'S+':1,'Q0':1,'Q1':1,'P0':2,'P1':2,'H0':0,'H1':0,'N0':0,'N1':0}
    blk={}
    while todo:
        m,W=todo.pop(0)
        if W.shape[0]==0: continue
        for k,g in G.items():
            dm=-d[k[:-2]] if k.endswith('^T') e
[... 1894 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:24:16

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > scripts/lemma3test.py <<'E'
# dims of commutants of the reduced (traceless) generator set, and solutions of the source conditions (74), t=1..4
import numpy as np, sys
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1]).astype(complex)]
def run(t,Js):
    n=2*t;N=2**n
    site=lambda a,i:np.kron(np.kron(np.eye(2**i),s[a]),np.eye(2**(n-i-1)))
    M=[sum(site(a,i) for i in range(n)) for a in range(3)]
    Sz=np.real(np.diag(M[2])).round().astype(int)
    Sm=(M[0]-1j*M[1])/2; Sp=Sm.conj().T
    # basis of End(H)^{SU2}: highest weight vectors by total spin
    fams=[]
    for m in range(0,n+1,2):   # Sz = m  -> spin m/2
        idx=np.nonzero(Sz==m)[0]
        A=np.real(Sp[:,idx]); 
        if m<n:
            u,sv,vh=np.linalg.svd(A); r=(sv>1e-9).sum(); hw=vh[r:].T
        else: hw=np.ones((1,1))
        V=np.zeros((N,hw.shape[1])); V[idx]=hw; f=[V]
        for k in range(m):
            V=np.real(Sm)@V; V=V/np.linalg.norm(V[:,0]) if V.shape[1] else V; f.append(V)
        fams.append(f)
    # X = sum_S sum_ab x^S_ab sum_M |S M a><S M b|
    B=[(f,a,b) for f in fams for a in range(f[0].shape[1]) for b in range(f[0].shape[1])]
    D=len(B)
    def mat(f,a,b): return sum(np.outer(V[:,a],V[:,b]) for V in f)
    zz=[np.zeros((N,N)),np.zeros((N,N))];cas=[0,0]
    for i in range(n):
        j=(i+1)%n
        for a in range(3):
            K=np.real(site(a,i)@site(a,j)); cas[i%2]=cas[i%2]+K
            if a==2: zz[i%2]=zz[i%2]+K
    E=[3*zz[k]-cas[k] for k in (0,1)]
    def nulldim(ops,ret=False):
        G=0
        for op in ops:
            C=np.empty((D,N*N),dtype=op.dtype)
            for k,(f,a,b) in enumerate(B):
                C[k]=sum(np.outer(op@V[:,a],V[:,b])-np.outer(V[:,a],V[:,b]@op) for V in f).ravel()
            G=G+C.conj()@C.T
        w,v=np.linalg.eigh(G)
        return int((w<1e-8).sum()),w[(w>=1e-8)][0], v[:,w<1e-8]
    d0,g0,_=nulldim(E); d1,g1,_=nulldim(E+cas)
    print('t',t,'reduced set (traceless) dim',d0,'gap',g0,' full set dim',d1,'gap',g1,flush=True)
    if t>3: return
    S=np.eye(4)[[0,2,1,3]]
    Pi=np.zeros((N,N))
    for x in range(N): Pi[((x<<1)|(x>>(n-1)))&(N-1),x]=1
    def layer(J):
        g=[email redacted](np.exp(1j*J/4*np.array([1,-1,-1,1]))); m=np.eye(1)
        for _ in range(t): m=np.kron(m,g)
        return m
    for J,Jp in Js:
        V=layer(J);Vp=Pi@layer(Jp)@Pi.T; F=V@Vp
        H=[Vp.conj().T@m@Vp for m in M]
        dim,g,v=nulldim(H)
        X=[sum(v.conj()[k,c]*mat(*B[k]) for k in range(D)) for c in range(dim)]
        X=np.array([x.ravel() for x in X]).T; q,_=np.linalg.qr(X); 
        while True:
            Tq=np.array([(F@q[:,c].reshape(N,N)@F.conj().T).ravel() for c in range(q.shape[1])]).T
            R=Tq-q@(q.conj().T@Tq); u,sv,vh=np.linalg.svd(R,full_matrices=False)
            _,sv,vh=np.linalg.svd(R.conj().T@R); k=int((sv>1e-10).sum())
            if k==0: break
            q=np.linalg.qr([email redacted]().T[:,k:])[0]
        print('  J',J,Jp,'before',dim,'invariant',q.shape[1],'phases',np.angle(np.linalg.eigvals(q.conj().T@Tq)).round(6),flush=True)
for t in range(1,int(sys.argv[1])+1): run(t,[(1.0,.7),(np.pi,np.pi),(np.pi,.3)])
E
export OMP_NUM_THREADS=16; time timeout 1500 /TOOLS/python3 -I scripts/lemma3test.py 3 2>&1 | tail -20

description:
Test the reduction lemma directly at t = 3, the first nontrivial odd case

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:24:16

````
Traceback (most recent call last):
  File "/WORK/scripts/lemma3test.py", line 65, in <module>
    for t in range(1,int(sys.argv[1])+1): run(t,[(1.0,.7),(np.pi,np.pi),(np.pi,.3)])
                                          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/scripts/lemma3test.py", line 42, in run
    d0,g0,_=nulldim(E); d1,g1,_=nulldim(E+cas)
            ^^^^^^^^^^
  File "/WORK/scripts/lemma3test.py", line 41, in nulldim
    return int((w<1e-8).sum()),w[(w>=1e-8)][0], v[:,w<1e-8]
                               ~~~~~~~~~~~~^^^
IndexError: index 0 is out of bounds for axis 0 with size 0

real	0m0.074s
user	0m0.743s
sys	0m0.011s
````

### TOOL CALL Bash  2026-12-25T02:24:19

````
command:
cd /WORK; sed -i 's/w\[(w>=1e-8)\]\[0\]/(list(w[w>=1e-8])+[0])[0]/' scripts/lemma3test.py
export OMP_NUM_THREADS=16; time timeout 1500 /TOOLS/python3 -I scripts/lemma3test.py 3 > runs/lemma3.log 2>&1; tail -20 runs/lemma3.log

description:
Rerun the reduction test for t up to 3

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:24:20

````
real	0m0.839s
user	0m11.148s
sys	0m0.183s
t 1 reduced set (traceless) dim 2 gap 0  full set dim 2 gap 0
  J 1.0 0.7 before 2 invariant 2 phases [0. 0.]
  J 3.141592653589793 3.141592653589793 before 2 invariant 2 phases [0. 0.]
  J 3.141592653589793 0.3 before 2 invariant 2 phases [0. 0.]
t 2 reduced set (traceless) dim 4 gap 43.33595804593312  full set dim 4 gap 96.00000000000001
  J 1.0 0.7 before 7 invariant 4 phases [ 0. -0. -0. -0.]
  J 3.141592653589793 3.141592653589793 before 7 invariant 4 phases [ 0. -0.  0. -0.]
  J 3.141592653589793 0.3 before 7 invariant 4 phases [ 0. -0. -0.  0.]
t 3 reduced set (traceless) dim 7 gap 23.99999999999997  full set dim 6 gap 47.99999999999995
  J 1.0 0.7 before 36 invariant 6 phases [-0.  0. -0.  0. -0.  0.]
  J 3.141592653589793 3.141592653589793 before 36 invariant 7 phases [ 0.  0. -0.  0.  0. -0.  0.]
  J 3.141592653589793 0.3 before 36 invariant 6 phases [ 0. -0.  0.  0.  0.  0.]
````

### TOOL CALL Bash  2026-12-25T02:25:33

````
command:
cd /WORK; cat >> notes.md <<'E'
# Notes PC-3648
- 02:40 Checked steps 1-7 of the commutant proof by hand: OK for all t. One fix: step 4 target z contains 1011 cyclically (z=(0,1,1,..,1)), relation uses y=(0,z3..zr), c=1.
- KEY: source Lemma 3 is FALSE at t=3, J=J'=pi (7 solutions). scripts/lemma3test.py, runs/lemma3.log.
  Let K0 = alg(M_a, traceless symmetric pair sums G0_{ab,iota}). tau_iota=sum(XX+YY+ZZ) on bonds. Paper's step (145),(148) wrong for odd t.
  E_iota := H_iota-4N_iota (mod functions of M_3) in K0. B_iota=(-1)^{N_iota}U(pi_iota) in K0. Conjugating E by alternating word of length t-1 gives
  (-1)^{m-1}H-4N, so A in K0' commutes with tau_iota on m even, all sectors except total singlets when t odd.
  Claim: K0' = D_t span + End(Z), Z={singlets killed by E_0,E_1}, dim 2t+z^2. z=0 for t even. z_3=1.
  V=exp(iJ..)S.. acts on Z via exp(i(J+pi) j), j=(#triplet bonds)/3. So extra solution only at J=J'=pi (for z=1).
  TODO: z_5, z_7, z_9 numerically, prove z_t=0 for odd t>=7.
E
P=/PAPERS/1805.00931.txt; grep -v 'pgf\|lxSVG' $P | grep -n -i "even\b" | cut -c1-500 | head -30; sed -n '1680,1705p' $P | grep -v pgf | cut -c1-1500

description:
Save notes and look up the kicked Ising paper on even times
````

### TOOL RESULT  2026-12-25T02:25:33

````
7:The most general and versatile defining feature of quantum chaotic systems is that they possess an energy spectrum with correlations universally described by random matrix theory (RMT). This feature can be exhibited by systems with a well defined classical limit as well as by systems with no classical correspondence, such as locally interacting spins or fermions. Despite great phenomenological success, a general mechanism explaining the emergence of RMT without reference to semiclassical conce
21:The most general and versatile defining feature of quantum chaotic systems is that they possess an energy spectrum with correlations universally described by random matrix theory (RMT). This feature can be exhibited by systems with a well defined classical limit as well as by systems with no classical correspondence, such as locally interacting spins or fermions. Despite great phenomenological success, a general mechanism explaining the emergence of RMT without reference to semiclassical conc
26:The situation is even less clear for non-integrable many-body systems with simple, say clean and local , interactions, where evidence of RMT spectral correlations is abundant [ 17 , 18 , 19 , 20 ] but theoretical explanations are scarce. While for many-body systems of bosons with a large number of quanta per mode, or other models with small effective Planck’s constant, a semiclassical reasoning may still be used
141:$\sigma$. The left panel shows $\Delta(\sigma)$ for $\bar{h}=0$ and different values of $t$: we observe a clear even-odd effect in the data but in both cases the gap approaches a finite limiting curve for large $t$. The right panel shows $\Delta(\sigma)$ for $t=13$ and different values of $\bar{h}$.
147:(i) the eigenvalues of $\mathbb{T}$ have at most unit magnitude; (ii) even if $\mathbb{T}$ is generically not guaranteed to be diagonalisable, the algebraic and geometric multiplicites of any eigenvalue of magnitude $1$ coincide.
235:For even $t$ the situation is more complicated. In this case, we identify an additional independent operator besides ${\cal G}_{t}$ spanning the commutant of ${\cal M}$. This operator can be written as a projector $\ket{\psi}\!\!\bra{\psi}$, where we introduced a $t-$spin singlet state
243:$t$ $\lim_{L\rightarrow\infty}\bar{K}(t)=2t+1\,,\quad t>11\,,\quad\text{$ $ even}\,.$
479:Section III contains some results for even $t$;
503:even if $\mathbb{T}$ is generically not guaranteed to be diagonalisable, the algebraic and geometric multiplicites of any eigenvalue of magnitude $1$ coincide;
630:For $\phi=\pi$ the equation is solved for $t$ even by $\rm r=\rm r^{\prime}$ and $N_{n,m}=t/2$. There is, however, no solution for $\phi=\pi$ and $t$ odd.
678:To prove this statement it is useful to distinguish the cases of $t$ even and $t$ odd. For odd $t$, all $\{Y^{\phantom{\prime}}_{k},Y^{\prime}_{k}\}_{k\neq 0}$ are linearly independent. This is seen by writing these operators in the basis of momentum eigenstates and noting that each operator is non-zero only within a block of states with a given total momentum. Distinct operators are non zero on distinct, non-overlapping, blocks: this proves their linear independence. Noting that all $\{Y^{\
684:while they are independent for $t\geq 6$. In the case of even $t$ there is an additional special pair of operators, $Y_{t/2}$ and $Y_{t/2}^{\prime}$, acting on the same momentum block (where all other $Y_{k}$ and $Y^{\prime}_{k}$ are zero). In Lemma 3 of Section III we prove that $\{Y^{\phantom{\prime}}_{t/2},Y^{\prime}_{t/2}\}$ are linearly independent for all even $t\geq 4$, while for $t=2$, $Y^{\phantom{\prime}}_{t/2}+Y^{\prime}_{t/2}=0$. Putting all together we found that the set $\{Y^{\
868:projectors to even/odd reflection subspaces.
1301:So the only non zero coefficient is found for even $m$ and $s=m/2$; the associated strings have the form ${\circ\!\bullet\!\circ\dots\bullet\!\circ\bullet}$ or ${\bullet\!\circ\!\bullet\dots\circ\!\bullet\circ}$. Using ( 107 ) w
[... 4013 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:25:41

````
command:
cd /WORK; cat > scripts/zdim.py <<'E'
# dim Z_t: singlets on ring 2t killed by E_0,E_1 (E=H-4N+const, const fixed by zero trace part). mod-p free: sparse SVD small, else iterative
import numpy as np, sys, itertools
import scipy.sparse as sp, scipy.sparse.linalg as sl
for t in map(int,sys.argv[1:]):
    n=2*t
    idx=np.array([sum(1<<i for i in c) for c in itertools.combinations(range(n),t)]) if t<8 else np.array([x for x in range(1<<n) if bin(x).count('1')==t])
    idx.sort(); D=len(idx); pos={int(x):k for k,x in enumerate(idx)}
    M=0
    lookup=np.full(1<<n,-1); lookup[idx]=np.arange(D)
    ops=[]
    for io in (0,1):
        diag=np.zeros(D); O=sp.csr_matrix((D,D))
        for i in range(io,n,2):
            j=(i+1)%n; bi=(idx>>i)&1; bj=(idx>>j)&1
            diag+=2*np.where(bi==bj,1,-1)               # 2ZZ-XX-YY
            k=np.nonzero(bi!=bj)[0]
            O=O-2*sp.csr_matrix((np.ones(len(k)),(lookup[idx[k]^(1<<i)^(1<<j)],k)),shape=(D,D))
        ops.append(O+sp.diags(diag))
    up=np.array([x for x in range(1<<n) if bin(x).count('1')==t+1]); lu=np.full(1<<n,-1); lu[up]=np.arange(len(up))
    r=[];c=[]
    for i in range(n):
        k=np.nonzero(((idx>>i)&1)==0)[0]; r.append(lu[idx[k]|(1<<i)]); c.append(k)
    Sp=sp.csr_matrix((np.ones(sum(map(len,r))),(np.concatenate(r),np.concatenate(c))),shape=(len(up),D))
    G=(sum(o.T@o for o in ops)+Sp.T@Sp).tocsc()
    if D<4000: w=np.linalg.eigvalsh(G.toarray())[:5]
    else: w=np.sort(sl.eigsh(G,k=4,which='SA',return_eigenvectors=False,tol=1e-6,maxiter=100000))
    print(t,D,'lowest',w.round(6),flush=True)
E
/TOOLS/python3 -I scripts/zdim.py 1 2 3 4 5 6 7 8 9 > runs/zdim.log 2>&1; cat runs/zdim.log

description:
Compute the dimension of the exceptional singlet space for small t

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:25:48

````
1 2 lowest [ 0. 34.]
2 6 lowest [10.409878 34.       34.       34.       48.      ]
3 20 lowest [-0.       10.       10.       18.270073 18.698057]
4 70 lowest [2.       6.       6.228689 6.228689 8.496094]
5 252 lowest [4.533929 4.533929 6.271404 7.872237 7.872237]
6 924 lowest [4.1677   5.470334 7.929483 7.929483 9.032376]
7 3432 lowest [4.385915 6.413643 6.73196  6.73196  6.858272]
8 12870 lowest [6.690893 6.740076 6.968811 7.264913]
9 48620 lowest [6.727208 7.34276  7.608442 7.743004]
````

### TOOL CALL Bash  2026-12-25T02:27:58

````
command:
cd /WORK; cat >> notes.md <<'E'
- 03:00 numerics runs/zdim.log: z_3=1, z_t=0 for t=2,4..9 (t=1: singlet is in V1, no extra).
## Full theorem (target of write-up)
 A: K'=span D_t, dim 2t, all t. B: K0'=span D_t for t!=3, dim 7 for t=3 (extra |psi><psi|). C: lim K_T=2t for all t, J,J' in (0,pi], except (3,pi,pi) -> 7.
 So source Lemma 3 and Corollary 2 fail exactly at that point (their eqs (145),(148) for odd t wrong).
## Proof of B
 (i) B_iota:=(-1)^{N_iota}U(pi_iota) in K0 (up to fn of M_3): from exp(i pi/4 (M11-M22)_iota)*F. Conj of H_i-4N_i by alternating word length t-1 -> (-1)^{m-1}H-4N of
   bond type i (t even) or other (t odd). So C=[A,tau_iota]=0 on m even. C commutes with SU(2). t even: every multiplet has m=t. t odd: every S>=1 multiplet has m=t-1. So C lives on singlets for t odd only.
 (ii) t odd>=3: subtract D_t part on V1. ker A' is K0-inv, and N,H-inv in sectors m!=t. Arc proof in sectors m<=t-1 (t>=5 ok. t=3: E_i from S+ v directly, l=5 {i,i+4}=E_{i+4}).
   Then A' lives on singlets, image in Z={singlets killed by all G0}.
 (iii) Z=0 for odd t>=5: on psi in Z: H_iota psi=(4N_iota-t)psi. Conj by words of B: for every odd r mod 2t, pairing e<->r-e: H~_r psi=(4N_r-t)psi with hop sign
   (-1)^{occupied strictly between} (JW fermions, m=t odd so periodic). Sum over r: t(a^+b+b^+a)psi=-(N_e-N_o)^2 psi, a,b zero modes on even/odd sites.
   => psi in n_a+n_b=1, delta=N'_e-N'_o even, (delta^2-1)^2=t^2 => t+1=delta^2. Singlet: distribution of N_e-N_o is nonincreasing in |.| so +-1 in support => |delta|=2 => t=3.
   t=3: z<=1 by F symmetry (F psi=(-1)^t psi), explicit psi.
 (iv) V,V' on Z: phase*exp(i(J+pi)N_iota). psi eigenvector of VV' iff exp(i(th' N_1+th N_0)) const on supp psi iff J=J'=pi.
E
P=/PAPERS/2012.12254.txt; grep -v 'pgf\|lxSVG\|^$' $P | sed -n '20,110p' | cut -c1-600

description:
Save the full theorem to notes and read the circuit definition
````

### TOOL RESULT  2026-12-25T02:27:58

````
###### Keywords:
Quantum chaos Spectral form factor Random matrix theory Floquet quantum circuits Dual unitarity
## 1 Introduction: Quantum chaos conjecture and many-body systems
The ubiquitousness of random matrix theory (RMT) [ 1 , 2 , 3 ] descriptions for a diverse range of phenomena in Nature and Society is the example par excellence of effectiveness of mathematics. In quantum dynamical systems, the fact that the fluctuations in the spectra of unitary evolution operators can be described in terms of structureless ensembles of RMT, characterised solely by unitary and anti-unitary symmetries, has been identified as a defining property of quantum chaos . The presence of RMT spectral correlations has been related to Hamiltonian chaos of the corresponding limiting class
1
Sometimes referred to also as Bohigas-Giannoni-Schmit conjecture. (QCC) [ 4 , 5 , 6 ] , while the absence thereof is linked to integrability or regularity of the corresponding classical motion via the Berry-Tabor conjecture [ 7 , 8 ] . A heuristic proof of QCC in terms of
semiclassical periodic orbit theory has been a decades long tour de force [ 9 , 10 , 11 ] , while a rigorous proof has so far been possible only in a rather restricted setting of completely connected quantum graphs [ 12 ] .
In systems which lack a small parameter (e.g. an effective Planck’s constant), such as extended (many-body) systems of locally interacting quantum spins or fermions, the mechanisms for the validity of QCC have remained obscure despite a plethora of empirical evidence, see e.g. Refs. [ 13 , 14 , 15 , 16 , 17 ] . For such systems, lacking any meaningful limiting classical chaotic dynamics, the agreement of spectral fluctuations with RMT can be considered as the most versatile definition of quantum chaos and as a robust empirical method for detection of quantum (non)integrability.
Recently we proposed a rigorous methodology which lead to the first proof of the emergence of RMT spectral 2-point correlation functions in the thermodynamic limit, for a particular locally interacting chain of quantum spins ${1/2}$ [ 18 ] . In this paper, we present a generalisation of such methodology and show that it can be extended to a much broader class of systems. In particular, we reformulate our approach in the general language of local quantum circuits — which are the standard minimal model of quantum many-body (extended) systems with local interactions [ 19 , 20 , 21 ] — and sho
The rest of the paper is laid out as follows. In Sec. 2 we introduce the basic concepts and provide their definitions. In Sec. 3 we state and interpret our main results, while in Sec. 4 we elaborate the proofs. In Sec. 5 we discuss some straightforward extensions and generalisations of our results.
While the treatment of spatially inhomogeneous dual-unitary interactions in Sec. 5.1 is rigorous, the extensions of the techniques to study fluctuations ( 5.2 ) and singular disorder distributions ( 5.3 ) are speculative at this point.
## 2 Basic concepts
### 2.1 Floquet quantum circuits
In this work we consider a class of quantum many-body systems known as Floquet local quantum circuits . They consist of a set of $2L$, $L\in\mathbb{N}$, quantum variables with $d$ internal states (“qudits”), that can be thought of as
arranged on a 1-dimensional periodic lattice $\Lambda_{L}=\frac{1}{2}\mathbb{Z}_{2L}$. The Hilbert space of the system is
$\mathcal{H}_{2L}=(\mathcal{H}_{1})^{\otimes 2L}=\mathbb{C}^{\mathcal{N}},$
(1)
where the “local Hilbert space” $\mathcal{H}_{1}=\mathbb{C}^{d}$ is the Hilbert space of a single qudit and $\mathcal{N}=d^{2L}$ is the dimension of $\mathcal{H}_{2L}$.
In these systems the time evolution is discrete and generated by integer powers of the unitary operator
$\mathbb{U}_{L}:=\prod_{x\in\mathbb{Z}_{L}}\eta_{x,L}(U_{x,1})\prod_{x\in\mathbb{Z}_{L}+\frac{1}{2}}\!\!\eta_{x,L}(U_{x,\frac{1}{2}})\,,$
(2)
conventionally called the “Floquet operator”. In writing Eq. ( 2 ) we introduced the following defi
[... 2615 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:28:01

````
command:
cd /WORK; P=/PAPERS/2012.12254.txt; for r in 900,1000 1330,1420 5740,5878; do echo "== $r"; sed -n "${r}p" $P | grep -v 'pgf\|lxSVG\|^$\|^}' | cut -c1-600 | head -45; done; grep -n "7 \|t=3\|J=J\|exception" $P | grep -v pgf | cut -c1-200 | head; grep -n "sum_{\\\\tau.*2t\|numeric" $P | grep -v pgf | cut -c1-250 | head

description:
Read gate, time-reversal and dual gate definitions in the source
````

### TOOL RESULT  2026-12-25T02:28:01

````
== 900,1000
{}{}
{}{}
{}{}
(9a)
{}{{}}{}
{}{}
{}{}
{}{}
(9b)
where $U,W\in{\rm U}(d^{2})$ act non-trivially on a pair of neighbouring qudits and $u_{x},w_{x}\in{\rm U}(d)$ on a single one (we hence represented them graphically as balls acting on a single wire).
Therefore we have
\cmdNW@text@fontsize
\cmdNW@text@fontsize
\cmdNW@text@fontsize
\cmdNW@text@fontsize
\cmdNW@text@fontsize
\cmdNW@text@fontsize
\cmdNW@text@fontsize
\cmdNW@text@fontsize
\cmdNW@text@fontsize
{}{{}}{}
{}{{}}{}
{}{{}}{}
{}{{}}{}
{}{{}}{}
{}{{}}{}
== 1330,1420
{}{{}}{}
{}{}
{}{{}}{}
{}{}
{}{{}}{}
{}{}
{}{{}}{}
{}{}
{}{{}}{}
{}{}
{}{{}}{}
{}{}
(10)
In particular, it is immediate to see that, choosing local gates ( 9a )–( 9b ) with
$U=U^{T},\qquad W=W^{T},\qquad w_{x}^{\phantom{T}}=u^{T}_{x},\qquad\forall\,\,x\in\Lambda_{L},$
(11)
the condition ( 8 ) is fulfilled with
$\mathbb{K}=\prod_{x\in\mathbb{Z}_{L}+\frac{1}{2}}\eta_{x,L}(W)=\mathbb{K}^{T}\,.$
(12)
Namely, the dynamics generated by ( 10 ) are time-reversal invariant. Here we consider both the time-reversal-invariant and the non-time-reversal-invariant cases.
We remark that in ( 9a )–( 9b ) we assumed the 2-site gates $U,W$ to be the same for all $x$. In physical terms this means that we consider interactions that are homogeneous in space, while we allow for some position-dependent ‘external fields’ (encoded in the single-site gates $u_{x},w_{x}$). The extension of our results to fully inhomogeneous systems is discussed in Sec. 5.1 .
### 2.3 Spectral form factor
The objective of this paper is the study of spectral statistics of the Floquet operator. Namely, we consider the distribution of the elements of the spectrum of the unitary Floquet matrix
${\rm spect}[\mathbb{U}_{L}]=\{e^{i\varphi_{j}};\,j=1,2\ldots,{\cal N}\}\,,$
(13)
where $\varphi_{j}$ — conventionally referred to as quasienergies — can be taken to be in $[0,2\pi)$. Considering ${\rm spect}[\mathbb{U}_{L}]$ as a one-dimensional gas on the circle ${\cal S}^{1}$,
we analyse its 2-point correlation functions, specifically, the spectral form factor (SFF) defined as
$K(t,L):=\mathbb{E}\!\left[\,|{\rm tr}\,\mathbb{U}_{L}^{t}|^{2}\,\right]=\mathbb{E}\left[\sum_{j,j^{\prime}=1}^{\mathcal{N}}e^{i(\varphi_{j}-\varphi_{j^{\prime}})t}\right],\qquad t,L\in\mathbb{N}\,.$
(14)
Here $\mathbb{E}[\cdot]$ is an average over an ensemble of similar systems. The average is necessary to smear out the fluctuations of
$|{\rm tr}\,\mathbb{U}_{L}^{t}|^{2}$, which do not die out even in the limit of large $L$, and extract the universal behaviour. We shall see later that very mild forms of averaging are sufficient (we remind the reader that the results are most interesting in the limit of clean systems),
specifically we will consider cases where $u_{x}$ and $w_{x}$ are i.i.d. for $x\in\Lambda_{L}$ densely covering an arbitrary small ball around the identity in ${\rm SU}(d)$.
The SFF is directly connected to the Fourier transform of the quasi-energy 2-point function. Indeed, introducing the $n$-point function as
$\rho_{n}(\vartheta_{1},\ldots,\vartheta_{n}):=\mathbb{E}\left[\sum_{j_{1}\neq\ldots\neq j_{n}=1}^{\mathcal{N}}\prod_{k=1}^{n}\!\delta(\vartheta_{k}-\varphi_{j_{k}})\!\right],$
(15)
the SFF can be expressed as
$K(t,L)=\int\limits_{[0,2\pi]^{2}}\!\!{\rm d}\vartheta_{1}{\rm d}\vartheta_{2}\,\,e^{i(\vartheta_{1}-\vartheta_{2})t}\rho_{2}(\vartheta_{1},\vartheta_{2})+\mathcal{N}.$
(16)
Since this quantity measures correlations between quasienergy levels at arbitrary distance, it is very convenient to analyse extended systems for large volume $L$ where neighbouring quasienergy levels become exponentially close in $L$ and one has to look at correlations on larger scales.
### 2.4 Spectral form factor for random unitary matrices
Before moving to the analysis of ( 14 ) for local quantum circuits let us briefly recall our point of reference: the SFF of random unitary matrices. In this case the average $\mathbb{E}\left[\cdot\right]$ in ( 14 ) is replaced by the integration ove
[... 6615 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:28:23

````
command:
cd /WORK; cat > out/src/simulate_circuit.py <<'E'
# End-to-end check: Monte Carlo of the time-reversal-symmetric circuit against tr T^L of the space transfer matrix.
# Circuit: F = calU D calW D^T, D = tensor product of independent Haar u_x, gates S exp(i J ZZ/4). usage: simulate_circuit.py SAMPLES
import numpy as np, sys
from math import pi
def gate(J): return np.eye(4)[[0,2,1,3]]@np.diag(np.exp(1j*J/4*np.array([1,-1,-1,1])))
def shift(n):
    N=2**n; P=np.zeros((N,N))
    for x in range(N): P[((x<<1)|(x>>(n-1)))&(N-1),x]=1
    return P
def layer(J,k):
    m=np.eye(1)
    for _ in range(k): m=np.kron(m,gate(J))
    return m
def transfer(t,J,Jp):
    # T restricted to operators commuting with SU(2) (range of the Haar average)
    n=2*t;N=2**n
    Sz=np.array([n-2*bin(x).count('1') for x in range(N)])
    Sm=np.zeros((N,N))
    for x in range(N):
        for i in range(n):
            if not (x>>i)&1: Sm[x|(1<<i),x]=1
    B=[]
    for m in range(0,n+1,2):
        idx=np.nonzero(Sz==m)[0]
        u,s,vh=np.linalg.svd(Sm.T[:,idx]); r=(s>1e-9).sum(); hw=vh[r:].T
        V=np.zeros((N,hw.shape[1])); V[idx]=hw; f=[V]
        for _ in range(m):
            V=Sm@V; V=V/np.linalg.norm(V[:,0]); f.append(V)
        for a in range(hw.shape[1]):
            for b in range(hw.shape[1]): B.append(sum(np.outer(V[:,a],V[:,b]) for V in f).ravel()/np.sqrt(m+1))
    B=np.array(B).T; P=shift(n); V=layer(J,t); Vp=P@layer(Jp,t)@P.T
    ad=lambda F:np.array([([email redacted](N,N)@F.conj().T).ravel() for b in B.T]).T
    return (B.T@ad(V))@(B.T@ad(Vp))
def mc(L,ts,J,Jp,samples,rng):
    n=2*L; P=shift(n); U=layer(J,L); W=P@layer(Jp,L)@P.T; out={t:[] for t in ts}
    for _ in range(samples):
        D=np.eye(1)
        for _ in range(n):
            q=rng.normal(size=4); q/=np.linalg.norm(q)
            D=np.kron(D,np.array([[q[0]+1j*q[3],q[2]+1j*q[1]],[-q[2]+1j*q[1],q[0]-1j*q[3]]]))
        e=np.linalg.eigvals(U@D@W@D.T)
        for t in ts: out[t].append(abs((e**t).sum())**2)
    return {t:(np.mean(v),np.std(v)/len(v)**.5) for t,v in out.items()}
if __name__=='__main__':
    rng=np.random.default_rng(1)
    for J,Jp in ((pi,pi),(1.9,1.1),(pi,1.1)):
        ev={}
        for t in (1,2,3,4):
            if t<4 : ev[t]=np.linalg.eigvals(transfer(t,J,Jp))
        for t in ev:
            w=np.sort(abs(ev[t]))[::-1]; print(f'J={J:.3f} Jp={Jp:.3f} t={t} eigenvalues of modulus 1: {(w>1-1e-9).sum()} next modulus {w[(w<1-1e-9)][0] if (w<1-1e-9).any() else 0:.4f}  trT^L, L=30: {(ev[t]**30).sum().real:.4f}')
        for L in (1,2,3,4):
            r=mc(L,(1,2,3),J,Jp,int(sys.argv[1])//(4 if L==4 else 1),rng)
            print('  L',L,'  '.join(f't={t}: MC {r[t][0]:.3f}+-{r[t][1]:.3f} trT^L {(ev[t]**L).sum().real:.3f}' for t in ev),flush=True)
E
export OMP_NUM_THREADS=4; time /TOOLS/python3 -I out/src/simulate_circuit.py 40000 > out/runs/simulate_circuit.txt 2>&1; cat out/runs/simulate_circuit.txt

description:
Compare circuit Monte Carlo with transfer-matrix traces

timeout:
600000
````

### TOOL RESULT  2026-12-25T02:38:23

````
Command did not complete within its 600s timeout and was moved to the background (ID: b086xgvj2). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-25T02:38:30

````
command:
cd /WORK; cat out/runs/simulate_circuit.txt; date -u; pgrep -af simulate_circuit | head

description:
Show simulation results so far
````

### TOOL RESULT  2026-12-25T02:38:30

````
J=3.142 Jp=3.142 t=1 eigenvalues of modulus 1: 2 next modulus 0.0000  trT^L, L=30: 2.0000
J=3.142 Jp=3.142 t=2 eigenvalues of modulus 1: 4 next modulus 0.3333  trT^L, L=30: 4.0000
J=3.142 Jp=3.142 t=3 eigenvalues of modulus 1: 7 next modulus 0.4061  trT^L, L=30: 7.0000
  L 1 t=1: MC 1.992+-0.010 trT^L 2.000  t=2: MC 2.698+-0.014 trT^L 2.693  t=3: MC 3.790+-0.017 trT^L 3.813
  L 2 t=1: MC 2.007+-0.009 trT^L 2.000  t=2: MC 4.506+-0.028 trT^L 4.533  t=3: MC 6.066+-0.044 trT^L 6.092
  L 3 t=1: MC 2.008+-0.009 trT^L 2.000  t=2: MC 3.906+-0.023 trT^L 3.848  t=3: MC 7.781+-0.061 trT^L 7.769
Fri Dec 25 02:38:30 UTC 2026
[a process line showing the harness shell wrapper was removed]
1678489 /TOOLS/python3 -I out/src/simulate_circuit.py 40000
````

### TOOL CALL Bash  2026-12-25T02:38:44

````
command:
cd /WORK; kill 1678489; cat > /tmp/edit_pc3648.py <<'E'
p='out/src/simulate_circuit.py'; s=open(p).read()
i=s.index('def mc('); s=s[:i]+'''def mc(job):
    J,Jp,L,samples,seed=job; rng=np.random.default_rng(seed)
    n=2*L; P=shift(n); U=layer(J,L); W=P@layer(Jp,L)@P.T; r=np.empty((samples,3))
    for k in range(samples):
        D=np.eye(1)
        for _ in range(n):
            q=rng.normal(size=4); q/=np.linalg.norm(q)
            D=np.kron(D,np.array([[q[0]+1j*q[3],q[2]+1j*q[1]],[-q[2]+1j*q[1],q[0]-1j*q[3]]]))
        F=U@D@W@D.T; F2=F@F
        r[k]=abs(np.array([np.trace(F),np.trace(F2),(F*F2.T).sum()]))**2
    return r
if __name__=='__main__':
    from multiprocessing import Pool
    S=int(sys.argv[1]); par=((pi,pi),(1.9,1.1),(pi,1.1)); C=8
    jobs=[(J,Jp,L,S//C,100000*a+1000*L+c) for a,(J,Jp) in enumerate(par) for L in (4,3,2,1) for c in range(C)]
    with Pool(24) as pool: res=dict(zip(jobs,pool.map(mc,jobs,chunksize=1)))
    for J,Jp in par:
        ev={t:np.linalg.eigvals(transfer(t,J,Jp)) for t in (1,2,3)}
        for t,e in ev.items():
            w=np.sort(abs(e))[::-1]; print(f'J={J:.3f} Jp={Jp:.3f} t={t}: eigenvalues of modulus 1: {(w>1-1e-9).sum()}, next modulus {max(w[w<1-1e-9],default=0):.4f}, tr T^30 = {(e**30).sum().real:.4f}')
        for L in (1,2,3,4):
            r=np.concatenate([v for k,v in res.items() if k[:3]==(J,Jp,L)]); m=r.mean(0); d=r.std(0)/len(r)**.5
            print(f'  L={L} samples {len(r)}: ','  '.join(f't={t}: circuit {m[t-1]:.3f}+-{d[t-1]:.3f}, tr T^L {(ev[t]**L).sum().real:.3f}' for t in ev),flush=True)
'''
open(p,'w').write(s)
E
python3 -I /tmp/edit_pc3648.py; export OMP_NUM_THREADS=1; time timeout 300 /TOOLS/python3 -I out/src/simulate_circuit.py 40000 > out/runs/simulate_circuit.txt 2>&1; cat out/runs/simulate_circuit.txt

description:
Stop my slow run and rerun the simulation in parallel

timeout:
320000
````

### TOOL CALL Bash  2026-12-25T02:38:52

````
command:
cd /WORK; export OMP_NUM_THREADS=8; sed -i 's/if t>3: return/if t>3: return/' scripts/lemma3test.py; cat > scripts/words.py <<'E'
# test the word/JW lemma: conj of E_i=H_i-4N_i by B words, exact integers. m general, and psi_3.
import itertools, sys
import numpy as np
def test(t):
    n=2*t; bad=0; cnt=0
    p=lambda ty,i:(i+1)%n if i%2==ty else (i-1)%n
    def H(pair,X,sg):   # signed hops
        return {(X-{i})|{pair[i]}:sg(i,pair[i],X) for i in X if pair[i] not in X}
    def B(ty,X):        # (-1)^{N} U
        N=sum(1 for i in X if p(ty,i) in X)//2
        return frozenset(p(ty,i) for i in X),(-1)**N
    for m in range(1,n):
      for X in map(frozenset,itertools.combinations(range(n),m)):
        for i0 in (0,1):
          for k in range(0,t):
            # w = B_{last}..B_{first}, first letter type 1-i0, alternate; conj of H_{i0}
            letters=[(1-i0) if q%2==0 else i0 for q in range(k)]
            Y=X; s=1
            for ty in reversed(letters):    # w^{-1}: B_ty^2=1, apply last letter first
                Y,a=B(ty,Y); s*=a
            out={}
            for Z,c in H({i:p(i0,i) for i in range(n)},Y,lambda *a:1).items():
                a=s*c; 
                for ty in letters: Z,b=B(ty,Z); a*=b
                out[Z]=out.get(Z,0)+a
            # prediction: pairs {i-k, i+1+k}, i=i0 mod 2, string over the 2k interior sites
            pair={}; ins={}
            for i in range(i0,n,2):
                a_,b_=(i-k)%n,(i+1+k)%n; pair[a_]=b_;pair[b_]=a_; ins[a_]=ins[b_]={(i-k+q)%n for q in range(1,2*k+1)}
            pred=H(pair,X,lambda i,j,X:(-1)**len(ins[i]&X))
            cnt+=1; bad+=out!=pred
    return cnt,bad
for t in (1,2,3,4): print(t,test(t))
E
python3 -I scripts/words.py; timeout 300 /TOOLS/python3 -I - <<'E'
# commutant dim of reduced set at t=4 and 5 from generic element: use sectors m=t, m=t-1 (SU2 inv. basis small) skipped here
print('skip')
E

description:
Test the signed conjugation lemma exactly for t up to 4

timeout:
300000
````

### TOOL RESULT  2026-12-25T02:39:50

````
real	1m6.051s
user	24m16.278s
sys	1m10.665s
J=3.142 Jp=3.142 t=1: eigenvalues of modulus 1: 2, next modulus 0.0000, tr T^30 = 2.0000
J=3.142 Jp=3.142 t=2: eigenvalues of modulus 1: 4, next modulus 0.3333, tr T^30 = 4.0000
J=3.142 Jp=3.142 t=3: eigenvalues of modulus 1: 7, next modulus 0.4061, tr T^30 = 7.0000
  L=1 samples 40000:  t=1: circuit 2.012+-0.010, tr T^L 2.000  t=2: circuit 2.687+-0.014, tr T^L 2.693  t=3: circuit 3.808+-0.017, tr T^L 3.813
  L=2 samples 40000:  t=1: circuit 2.005+-0.009, tr T^L 2.000  t=2: circuit 4.562+-0.029, tr T^L 4.533  t=3: circuit 6.108+-0.044, tr T^L 6.092
  L=3 samples 40000:  t=1: circuit 1.998+-0.009, tr T^L 2.000  t=2: circuit 3.861+-0.023, tr T^L 3.848  t=3: circuit 7.822+-0.059, tr T^L 7.769
  L=4 samples 40000:  t=1: circuit 2.013+-0.009, tr T^L 2.000  t=2: circuit 4.047+-0.023, tr T^L 4.051  t=3: circuit 6.832+-0.039, tr T^L 6.922
J=1.900 Jp=1.100 t=1: eigenvalues of modulus 1: 2, next modulus 0.0000, tr T^30 = 2.0000
J=1.900 Jp=1.100 t=2: eigenvalues of modulus 1: 4, next modulus 0.8701, tr T^30 = 3.9845
J=1.900 Jp=1.100 t=3: eigenvalues of modulus 1: 6, next modulus 0.8270, tr T^30 = 6.0032
  L=1 samples 40000:  t=1: circuit 1.982+-0.010, tr T^L 2.000  t=2: circuit 3.829+-0.015, tr T^L 3.824  t=3: circuit 3.028+-0.014, tr T^L 3.030
  L=2 samples 40000:  t=1: circuit 2.001+-0.008, tr T^L 2.000  t=2: circuit 6.398+-0.047, tr T^L 6.419  t=3: circuit 4.230+-0.019, tr T^L 4.237
  L=3 samples 40000:  t=1: circuit 2.002+-0.008, tr T^L 2.000  t=2: circuit 3.772+-0.020, tr T^L 3.794  t=3: circuit 17.464+-0.165, tr T^L 17.268
  L=4 samples 40000:  t=1: circuit 1.994+-0.008, tr T^L 2.000  t=2: circuit 4.543+-0.031, tr T^L 4.553  t=3: circuit 7.034+-0.034, tr T^L 7.017
J=3.142 Jp=1.100 t=1: eigenvalues of modulus 1: 2, next modulus 0.0000, tr T^30 = 2.0000
J=3.142 Jp=1.100 t=2: eigenvalues of modulus 1: 4, next modulus 0.8701, tr T^30 = 3.9842
J=3.142 Jp=1.100 t=3: eigenvalues of modulus 1: 6, next modulus 0.7194, tr T^30 = 6.0001
  L=1 samples 40000:  t=1: circuit 1.987+-0.010, tr T^L 2.000  t=2: circuit 2.361+-0.011, tr T^L 2.383  t=3: circuit 2.490+-0.011, tr T^L 2.495
  L=2 samples 40000:  t=1: circuit 2.004+-0.009, tr T^L 2.000  t=2: circuit 6.257+-0.065, tr T^L 6.178  t=3: circuit 4.966+-0.023, tr T^L 5.023
  L=3 samples 40000:  t=1: circuit 2.011+-0.009, tr T^L 2.000  t=2: circuit 3.655+-0.017, tr T^L 3.664  t=3: circuit 8.567+-0.080, tr T^L 8.678
  L=4 samples 40000:  t=1: circuit 2.020+-0.009, tr T^L 2.000  t=2: circuit 4.550+-0.033, tr T^L 4.524  t=3: circuit 5.953+-0.032, tr T^L 5.954
````

### TOOL RESULT  2026-12-25T02:39:50

````
1 (4, 0)
2 (56, 0)
3 (372, 0)
4 (2032, 0)
skip
````

### TOOL CALL Bash  2026-12-25T02:41:46

````
command:
cd /WORK; cat >> notes.md <<'E'
- 03:25 circuit MC = tr T^L confirmed (out/src/simulate_circuit.py, out/runs/simulate_circuit.txt). words.py: conj lemma exact t<=4.
- Proof finalised: arc Prop with M=t (for K) or M=t-1 (K0, t odd): need M>=3 or t<=3; for t<=3 get E_i from S+ v directly. No flip needed inside arc proof.
- pairings from iota=0 words k=0..t-1: even site e <-> e+d, d=(-1)^k(2k+1), all odd residues once for t odd.
- t=3 psi: psi(024)=1, two evens+one odd: +1 for blocks {i,i+1,i+2}, -1 otherwise; psi(complement)=-psi. V'psi vs V^dag psi: supp X={0,1,3}: N0=1,N1=0 -> J=pi; {1,2,4} -> J'=pi.
- NEXT: write out/proof.md, out/verify.py, README, summary.json, log, sources; final searches.
E
P=/PAPERS/1805.00931.txt; sed -n '228,250p;1707,1760p;1785,1815p' $P | grep -v 'pgf\|^$\|lxSVG' | cut -c1-900
P=/PAPERS/2012.12254.txt; sed -n '7039,7110p' $P | grep -v 'pgf\|^$\|lxSVG' | cut -c1-900

description:
Save notes and read the related passages on extra solutions
````

### TOOL RESULT  2026-12-25T02:41:46

````
See [ 36 ] for a proof. As the number of such linearly independent $A$ is the multiplicity of eigenvalue $1$ of $\mathbb{T}$, and since there is a finite gap between unit circle and the rest of the spectrum, we have
$t$ $\lim_{L\rightarrow\infty}\bar{K}(t)=\begin{cases}2t-1\,,&t\leq 5\\
2t\,,&t\geq 7\end{cases}\,,\quad\text{$ $ odd}\,.$
(24)
For even $t$ the situation is more complicated. In this case, we identify an additional independent operator besides ${\cal G}_{t}$ spanning the commutant of ${\cal M}$. This operator can be written as a projector $\ket{\psi}\!\!\bra{\psi}$, where we introduced a $t-$spin singlet state
$\ket{\psi}=\frac{1}{2^{t}}\prod_{\tau=1}^{t/2}\left(1-P_{\tau,\tau+t/2}\right)\ket{\underbrace{\downarrow,\ldots,\downarrow}_{t/2},\underbrace{\uparrow,\ldots,\uparrow}_{t/2}}\,,$
(25)
satisfying ${U\ket{\psi}=-\ket{\psi}}$, ${M_{x,y,z}\ket{\psi}=0}$, $\Pi\ket{\psi}=-\ket{\psi}$, $R\ket{\psi}=(-1)^{t/2}\ket{\psi}$. Moreover, for $t\in\{8,10\}$ we identify the second additional operator commuting with the set $\cal M$ [ 36 ] . Finally, for $t\in\{6,10\}$ we construct two operators satisfying ( 19 ) with eigenphase $\phi=\pi$ [ 36 ] . All these additional operators, except ( 25 ), appear to be a short-time fluke and are observed only for $t$ smaller than 11. We are then lead to conjecture
$t$ $\lim_{L\rightarrow\infty}\bar{K}(t)=2t+1\,,\quad t>11\,,\quad\text{$ $ even}\,.$
(26)
This conjecture, together with the exact result ( 24 ), is in agreement with exact diagonalization of $\mathbb{T}$ on chains of length $t\leq 17$, see Tab. 1 .
$t$
2
Let us now state a few observations concerning eigenvectors of $\mathbb{T}$ of eigenvalues $\pm 1$ for even $t$.
#### III.0.1 Additional eigenvectors with eigenvalue 1
We start by enumerating eigenvectors of eigenvalue $1$, or equivalently, linearly independent operators $A$ simultaneously commuting with $\{M_{x},M_{y},M_{z},U\}$.
Besides to the set of $2t$ operators $\{Y_{k},Y_{k}^{\prime};k=0,1,\ldots,t-1\}$, all having ranks which grow exponentially with $t$ (typically as
$\sim\frac{1}{2t}2^{t}$) we generally have an additional rank one operator
$Z=\ket{\psi}\bra{\psi}$
(167)
such that $Z^{2}=Z$. Here the normalized state $\ket{\psi}$, is a particular scrambled fermi sea
$\ket{\psi}=\frac{1}{2^{t}}\prod_{\tau=1}^{t/2}\left(1-P_{\tau,\tau+t/2}\right)\ket{\underbrace{\downarrow,\ldots,\downarrow}_{t/2},\underbrace{\uparrow,\ldots,\uparrow}_{t/2}}\,.$
(168)
It is straightforward to chek that this state is a spin singlet $M_{\alpha}\ket{\psi}=0$. Moreover, it is an eigenvector of $U,\Pi,R$
satisfying ${U\ket{\psi}=-\ket{\psi}}$, $\Pi\ket{\psi}=-\ket{\psi}$, $R\ket{\psi}=(-1)^{t/2}\ket{\psi}$. Thus, $Z$ satisfies Property 2 with $\phi=0$, i.e. it commutes with $\{U,M_{x},M_{y},M_{z}\}$, and is orthogonal to (hence linearly independent from) all other general solutions
$ZY_{k}=Y_{k}Z=ZY^{\prime}_{k}=Y^{\prime}_{k}Z=0,\quad\forall k.$
(169)
The states $Z$, for all even $t$, have momentum $k=t/2$ and are odd under reflection in the sense, $Z\Pi=\Pi Z=-Z$, $ZR=RZ=-Z$. This operator is generically the only additional operator that we identify. For $t=8$ and $t=10$, however, we find a further additional solution in the zero momentum sector.
For $t=8$, the additional solution is a rank-3 projector
$Z^{\prime}=\sum_{\beta=-1}^{1}\ket{\psi_{\beta}}\bra{\psi_{\beta}},$
(170)
where $\{\psi_{\beta}\}$ is a triplet of states
$\displaystyle\ket{\psi_{1}}$
$\displaystyle=$
$\displaystyle\sqrt{2}Y_{0}\left(\ket{\uparrow\uparrow\downarrow\uparrow\downarrow\downarrow\downarrow\downarrow}-\ket{\uparrow\uparrow\downarrow\downarrow\uparrow\downarrow\downarrow\downarrow}+\ket{\uparrow\uparrow\downarrow\downarrow\downarrow\uparrow\downarrow\downarrow}-\ket{\uparrow\uparrow\downarrow\downarrow\downarrow\downarrow\uparrow\downarrow}\right),$
$\displaystyle\ket{\psi_{0}}$
$\displaystyle=$
$\displaystyle 2Y_{0}\left(\ket{\uparrow\uparrow\downarrow\uparrow\downarrow\uparrow\downarrow\downarrow}-\ket{\u
[... 7770 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:41:48

````
command:
cd /PAPERS; grep -n -i "still missing in\|time-reversal" 2505.11489.txt | cut -c1-900 | tail -5; sed -n '16025,16050p' 2601.22375.txt | grep -v 'pgf\|^$' | cut -c1-1200; cd ..; python3 -I ..//TOOLS/list_issues.py PC-3648 | head -5

description:
Get exact open-problem quotes and recheck issues
````

### TOOL RESULT  2026-12-25T02:41:49

````
12797:for classically chaotic systems with ($\beta=2$) and without ($\beta=1$) time-reversal symmetry. This exactly matches the leading order result of RMT. The complete RMT expansion of the SFF to all orders has been derived from semiclassics two decades later by [ 216 ] . Importantly, the linear ramp of the SFF has to terminate by the so-called Heisenberg time $t_{\rm H}=\mathcal{N}$ after which the SFF saturates $K(t>t_{\rm H})\simeq\mathcal{N}$ as all energy levels are individually resolved for larger times. On the other hand, for integrable systems the Berry-Tabor conjecture yields a drastically different behavior of the SFF, namely saturation at essentially all time scales $K(t)\simeq\mathcal{N}$, except possibly at very short times when the SFF is dictated by the shortest periodic orbits. Analogous results extend to many-body semiclassical systems such as highly excited bosonic ch
18932:[ 32 ] also made a similar statement for dual-unitary circuits with time-reversal symmetry. In this case one can prove the analogue of Lemmas Lemma and Lemma to claim that the thermodynamic limit of the SFF is equal to the dimension of the commutant of the set $\mathcal{M}_{\rm T}$ generated by $\{M_{a,\iota}+R_{2t}M_{a,\iota}R_{2t}\}$ and $\{M_{ab,\iota}+R_{2t}M_{ab,\iota}R_{2t}\}$, where $R_{2t}$ implements a reflection of the temporal lattice around its centre. It is immediate to see that $\mathcal{M}_{\rm T}$ is invariant under reflections and translations of the temporal lattice, therefore ${\rm dim}\,\mathcal{M}^{\prime}_{\rm T}\geq 2t$. The proof that ${\rm dim}\,\mathcal{M}^{\prime}_{\rm T}=2t$, however, is still missing in generic dual-unitary circuits. Such a statement has only been proven (by [ 28 ] ) for the self-dual kicked Ising model.
18940:for which the RMT prediction in the non-time-reversal-symmetric case reads
$M_{ab,\iota}=\sum_{\tau=0}^{t-1}\!\sigma^{a}_{\tau+\frac{\iota}{2}}\sigma^{b}_{\tau+\frac{\iota+1}{2}}\,.$
(3.47)
In doing so one also shows that Eq. ( 3.45 ) has solutions only for $\alpha=0$.
Third. Show that $\{M_{a,\iota},M_{ab,\iota}\}$ generate the full algebra of $2$-site shit invariant operators on the temporal lattice. Therefore, the only operators commuting with them are the powers of $\Pi^{2}$, i.e.
$\Pi^{2n},\qquad n=0,\ldots,t-1.$
(3.48)
This shows that we indeed have $t$ eigenvalues.
Let me conclude with two final remarks:
1.
One can repeat the first two steps for a T-symmetric circuit, showing that $M_{a,\iota}$ and $M_{ab,\iota}$ are replaced by $M_{a,\iota}+RM_{a,\iota}R$ and $M_{ab,\iota}+RM_{ab,\iota}R$, where $R$ is the operator implementing a reflection of the temporal lattice about its centre. The third step, however, is still open.
2.
A similar approach can be used to compute the higher moments of the SFF, i.e.
$K_{n}(t)=\mathbb{E}\!\left[\,|{\rm tr}\,\mathbb{U}^{t}|^{2n}\,\right].$
0 issue(s) name PC-3648
Shell cwd was reset to /WORK
````

### TOOL CALL WebSearch  2026-12-25T02:41:49

````
query:
dual-unitary circuits time-reversal spectral form factor commutant dihedral group proof exceptional t=3 J=π extra eigenvector transfer matrix 2t+1

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T02:41:49

````
query:
erratum "Random matrix spectral form factor of dual-unitary quantum circuits" Lemma time-reversal commutant proof 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T02:41:50

````
query:
commutant collective spin operators sublattice nearest-neighbour ZZ sums ring qubits equals dihedral group algebra theorem all sizes github.io OR zenodo 2026

mode:
standard
````

### TOOL RESULT  2026-12-25T02:41:54

````
Web search results for query: "erratum "Random matrix spectral form factor of dual-unitary quantum circuits" Lemma time-reversal commutant proof 2026"

Links: [{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://arxiv.org/pdf/2012.12254"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2407.19929v2"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2407.19929"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2012.12254"},{"title":"quantum-journal.org","url":"https://quantum-journal.org/papers/q-2025-04-17-1709/pdf/"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10424862"},{"title":"Eigenstate Correlations in Dual-Unitary Quantum Circuits: Partial Spectral Form Factor","url":"https://quantum-journal.org/?p=15384"},{"title":"Eigenstate Correlations in Dual-Unitary Quantum Circuits: Partial Spectral Form Factor","url":"https://arxiv.org/pdf/2407.19929"},{"title":"Structural Stability Hypothesis of Dual Unitary Quantum Chaos","url":"https://arxiv.org/pdf/2402.19096"},{"title":"Non-Equilibrium Quantum Many-Body Physics with Quantum Circuits","url":"https://arxiv.org/pdf/2601.22375"}]

I found no erratum or 2026 correction for this paper, and no results that contain a time-reversal commutant lemma proof.

The original paper is Bertini, Kos and Prosen, published in Commun. Math. Phys. 387, 597–620 (2021). Its abstract says the authors provide an explicit construction of the commutant and prove that spectral form factor exactly matches the prediction of circular unitary ensemble for qubit and higher-dimensional dual-unitary circuits. The same abstract says they discuss and partly prove possible extensions to circuits with time-reversal symmetry, so the time-reversal material is at least partly unproven there.

Two other sources touch related ground. A 2024 follow-up on the partial spectral form factor in dual-unitary circuits (Fritzsch, Kieler, Bäcker) was later accepted in Quantum in 2025. A 2024 paper by Riddell, von Keyserlingk, Prosen and Bertini studies the spectral form factor beyond dual-unitary circuits.

The search didn't surface the journal's errata page or the Quantum version, so checking the Springer article page and the arXiv listing for 2012.12254 directly would be the next step to confirm whether a correction exists.


````

### TOOL RESULT  2026-12-25T02:41:55

````
Web search results for query: "dual-unitary circuits time-reversal spectral form factor commutant dihedral group proof exceptional t=3 J=π extra eigenvector transfer matrix 2t+1"

Links: [{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://arxiv.org/html/2012.12254v3"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://www.researchgate.net/publication/347624458_Random_Matrix_Spectral_Form_Factor_of_Dual-Unitary_Quantum_Circuits"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://link.springer.com/article/10.1007/s00220-021-04139-2"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits - University of Birmingham","url":"https://research.birmingham.ac.uk/en/publications/random-matrix-spectral-form-factor-of-dual-unitary-quantum-circui/"},{"title":"[2012.12254] Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://arxiv.org/abs/2012.12254"},{"title":"(PDF) Discrete holography in dual-unitary circuits","url":"https://www.researchgate.net/publication/366984287_Discrete_holography_in_dual-unitary_circuits"},{"title":"Eigenstate Correlations in Dual-Unitary Quantum Circuits: Partial Spectral Form Factor","url":"https://arxiv.org/pdf/2407.19929"},{"title":"arXiv:2012.12254v3 [math-ph] 16 Jul 2021 Noname manuscript No. (will be","url":"https://arxiv.org/pdf/2012.12254v3"},{"title":"Entanglement Barriers in Dual-Unitary Circuits","url":"https://arxiv.org/pdf/2103.12794"},{"title":"Non-Equilibrium Quantum Many-Body Physics with Quantum Circuits","url":"https://arxiv.org/pdf/2601.22375"}]

The search turned up the main paper on this topic, but nothing that addresses the specific t=3, J=π exception or the extra eigenvector.

- **Main result:** Bertini, Kos and Prosen (arXiv:2012.12254, published in *Communications in Mathematical Physics*) construct the commutant for generic dual-unitary qubit circuits and their qudit extensions. They identify the long-chain spectral form factor at time t as the dimension of a commutant on a ring of t qudits, and report that it matches the circular unitary ensemble for all t, provided the two-qubit gate is not a SWAP ([arXiv abstract](https://arxiv.org/abs/2012.12254); [Springer](https://link.springer.com/article/10.1007/s00220-021-04139-2)).
- **Commutant structure:** In the time-reversal-symmetric case, the commutant is described as the span of the representation of the dihedral group D_t acting on a periodic chain of 2t spins, rather than the cyclic group C_t used in the general case ([arXiv PDF](https://arxiv.org/html/2012.12254v3)). This is the piece most relevant to your query.
- **Time-reversal setting:** A later survey notes that for a T-symmetric example (the self-dual kicked Ising model), the form factor behaves as t → 2t, in agreement with the orthogonal ensemble result rather than the unitary one ([arXiv 2601.22375](https://arxiv.org/pdf/2601.22375)).
- **Not found:** None of the results discuss the t=3, J=π case, an extra eigenvector, or a transfer matrix of dimension 2t+1. The arXiv PDF's section 3.2 on T-symmetric circuits (with lemmas on the matrix T and on states satisfying given conditions) is the most likely place for that analysis. A direct check of that section, or a targeted search on the t=3 exception, would be needed to confirm it.


````

### TOOL RESULT  2026-12-25T02:41:55

````
Web search results for query: "commutant collective spin operators sublattice nearest-neighbour ZZ sums ring qubits equals dihedral group algebra theorem all sizes github.io OR zenodo 2026"

Links: [{"title":"$W$- and Dicke-state engineering using optimal global control in nearest-neighbor coupled ring-shaped qubit arrays","url":"https://arxiv.org/pdf/2512.19545"},{"title":"Exact Many-body Quantum Dynamics in One-Dimensional Baths via “Superspins”","url":"https://arxiv.org/html/2505.00588v1"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2508.02468"},{"title":"Robust quantum computing","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12530610"},{"title":"Multi-body interaction in galvanically coupled qubits","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12206404"},{"title":"Quantum approximate optimization","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11120357"},{"title":"Methods and systems for high-fidelity ZZ-rotation of qubits","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12614097"},{"title":"Application of algebraic combinatorics to finite spin systems with dihedral symmetry","url":"https://arxiv.org/pdf/cond-mat/0212476"},{"title":"All microwave ZZ control","url":"https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11223347"},{"title":"Spin chains, defects, and quantum wires for the quantum-double edge","url":"https://arxiv.org/pdf/2111.12096"}]

The search did not turn up the specific theorem you described (a commutant of collective spin operators equal to the dihedral group algebra for all sizes), and nothing from github.io or zenodo 2026 appeared.

The closest match is arXiv 2512.19545, which studies nearest-neighbour coupled ring-shaped qubit arrays. It states that the Hamiltonian and its target states share a symmetry it relies on, the dihedral group D_N, the symmetry group of a polygon with N vertices. The paper uses that dihedral symmetry to reduce the matrices to a symmetric subspace, but the snippet does not show a commutant theorem. A related paper, arXiv cond-mat/0212476, notes that the symmetry group of finite spin systems (magnetic rings, some planar macromolecules) is isomorphic to the dihedral group, but it is a group-theoretic study and does not address the commutant result.

For the exact theorem, try searching the arXiv listing for the paper or a Zenodo record with the specific statement, or check the authors' GitHub Pages site if you have a name in mind.


````

### TOOL CALL Bash  2026-12-25T02:43:35

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the dihedral commutant theorem and its form factor corollary.  Run: python3 -I verify.py   (numpy only)

Exact integer arithmetic or ranks modulo the prime P.  A rank modulo P never exceeds the rank over Q, so
 * full rank modulo P proves full rank over Q,
 * a nullity modulo P is an upper bound for the true nullity (lower bounds come from explicit elements).
Sites 0..2t-1.  A configuration is a bit mask X of occupied sites (spin up).  Bonds of type c: {j,j+1}, j = c mod 2.
S+-: raise/lower.  H_c: hop to the empty partner.  N_c: number of full bonds.  Q_c: fill the empty partner.
E_c = H_c - 4 N_c stands for the traceless pair sum 2ZZ-XX-YY (up to a function of the particle number)."""
import sys, itertools, time
import numpy as np
P = 1000000009          # prime, = 1 mod 4
rng = np.random.default_rng(20261225)
FAIL = []
def report(k, ok, text):
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)
    if not ok: FAIL.append(k)

# ---------- basic combinatorics ----------
def part(n, c, i): return (i+1) % n if i % 2 == c else (i-1) % n
def pc(x): return bin(x).count('1')
def perm(n, f, X): return sum(1 << f(i) for i in range(n) if X >> i & 1)
def Nfull(n, c, X): return sum(1 for i in range(c, n, 2) if X >> i & 1 and X >> ((i+1) % n) & 1)
def act(n, op, X):
    """list of (Y, coefficient) for op|X>"""
    k, c = op[0], (int(op[1:]) if op[1:] else 0)
    occ = [i for i in range(n) if X >> i & 1]
    if k == '+': return [(X | 1 << j, 1) for j in range(n) if not X >> j & 1]
    if k == '-': return [(X ^ 1 << j, 1) for j in occ]
    if k == 'N': return [(X, Nfull(n, c, X))]
    free = [(i, part(n, c, i)) for i in occ if not X >> part(n, c, i) & 1]
    if k == 'Q': return [(X | 1 << j, 1) for i, j in free]
    h = [(X ^ 1 << i ^ 1 << j, 1) for i, j in free]
    if k == 'H': return h
    if k == 'E': return h + [(X, -4*Nfull(n, c, X))]
    raise ValueError(op)
def sectors(n):
    S = [[] for _ in range(n+1)]
    for x in range(1 << n): S[pc(x)].append(x)
    return S, [{x: k for k, x in enumerate(s)} for s in S]
def matrix(n, op, m, S, I):
    """matrix of op from sector m, returned as (target sector, integer matrix)"""
    d = {'+': 1, 'Q': 1, '-': -1}.get(op[0], 0)
    if not 0 <= m+d <= n: return m+d, None
    M = np.zeros((len(S[m+d]), len(S[m])), dtype=np.int64)
    for a, X in enumerate(S[m]):
        for Y, c in act(n, op, X): M[I[m+d][Y], a] += c
    return m+d, M

# ---------- linear algebra modulo P ----------
def mulmod(A, B):
    A = A % P; B = B % P; r = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
    for s in (20, 10, 0):
        d = (A >> s) & 1023
        r = (r*1024 + np.rint(d.astype(float) @ B.astype(float)).astype(np.int64) % P) % P
    return r                # every float product sum is below 1024*P*size < 2^53 for size < 8000
class Span:
    """row space modulo P in reduced echelon form"""
    def __init__(s, n): s.n = n; s.B = np.zeros((0, n), dtype=np.int64); s.piv = []
    def add(s, V):
        V = V % P; out = []
        if s.piv: V = (V - mulmod(V[:, s.piv], s.B)) % P
        r = 0
        for c in range(s.n):
            if r == len(V): break
            nz = np.nonzero(V[r:, c])[0]
            if not len(nz): continue
            q = r + nz[0]; V[[r, q]] = V[[q, r]]
            V[r] = V[r]*pow(int(V[r, c]), P-2, P) % P
            o = np.nonzero(V[:, c])[0]; o = o[o != r]
            V[o] = (V[o] - V[o, c][:, None]*V[r][None, :]) % P
            out.append(c); r += 1
        V = V[:r]
        if r:
            if s.piv: s.B = (s.B - mulmod(s.B[:, out], V)) % P
            s.B = np.vstack([s.B, V]); s.piv += out
        return V
def rank(M): return len(Span(M.shape[1]).add(M))

def cyclic_defect(t, ops):
    """codimension of span(words in ops applied to one-particle states), per sector"""
    n = 2*t; S, I = sectors(n); sp = [Span(len(s)) for s in S]
    todo = [(1, sp[1].add(np.eye(n, dtype=np.int64)))]; cache = {}
    while todo:
        m, V = todo.pop(0)
        if not len(V): continue
        for op in ops:
            if (op, m) not in cache: cache[op, m] = matrix(n, op, m, S, I)
            k, M = cache[op, m]
            if M is None or len(sp[k].piv) == len(S[k]): continue
            todo.append((k, sp[k].add(mulmod(V, M.T))))
    return [len(S[m]) - len(sp[m].piv) for m in range(n+1)], sp, S

def commutant_nullity(t, ops, extra=None):
    """dim {A : [A, op] = 0 for all ops, A preserves particle number} modulo P.  extra: list of (L,R) sector maps with L A = A R."""
    n = 2*t; S, I = sectors(n); off = [0]
    for s in S: off.append(off[-1] + len(s)**2)
    sp = Span(off[-1])
    def eqs(k, m, L, R, tw=None):       # L A_m - A_k R = 0, L,R : sector m -> k
        a, b = len(S[k]), len(S[m])
        E = np.zeros((a*b, off[-1]), dtype=np.int64)
        for x in range(a):
            for y in range(b):
                E[x*b+y, off[m] + np.arange(b)*b + y] += L[x]
                E[x*b+y, off[k] + x*a + np.arange(a)] -= R[:, y]
        sp.add(E)
    for op in ops:
        for m in range(n+1):
            k, M = matrix(n, op, m, S, I)
            if M is not None: eqs(k, m, M, M)
    for f in (extra or []):
        for m in range(n+1):
            k, M = f(m, S, I)
            if M is not None: eqs(k, m, M, M)
    return off[-1] - len(sp.piv)

def dihedral(t):
    n = 2*t
    return [lambda j, s=s: (j+2*s) % n for s in range(t)] + [lambda j, s=s: (-1-j-2*s) % n for s in range(t)]
def dihedral_ok(t, ops):
    """the 2t permutations are simply transitive on sites and commute with every generator"""
    n = 2*t; G = dihedral(t); ok = sorted(g(0) for g in G) == list(range(n))
    for g in G:
        for op in ops:
            for X in range(1 << n):
                a = sorted((perm(n, g, Y), c) for Y, c in act(n, op, X)); b = sorted(act(n, op, perm(n, g, X)))
                ok &= a == b
    return ok

FULL = ['+', '-', 'H0', 'H1', 'N0', 'N1']          # generators of K  (all symmetrized pair sums)
RED = ['+', '-', 'E0', 'E1']                       # generators of K0 (traceless pair sums only)

# ---------- claim 1 ----------
def claim1():
    t0 = time.time(); ok = True; info = []
    for t in range(1, 7):
        d, _, _ = cyclic_defect(t, FULL); ok &= sum(d) == 0
        if t <= 4: ok &= dihedral_ok(t, FULL)
    nul = [commutant_nullity(t, FULL) for t in (1, 2, 3)]; ok &= nul == [2, 4, 6]
    ctrl = commutant_nullity(2, ['+', '-', 'H0', 'N0'])          # one bond type removed: larger commutant
    ok &= ctrl > 4
    report(1, ok, f"commutant of the symmetrized pair sums = span D_t, dimension 2t. K V1 is everything for t=1..6, direct nullity t=1..3: {nul}. "
           f"Control: without type-1 bonds the nullity at t=2 is {ctrl} > 4. [{time.time()-t0:.0f}s]")

# ---------- claim 2: replay of the arc induction with the operators the proof allows ----------
def replay(t, M):
    """returns True if the listed deductions reach every configuration with 1 <= particles <= M"""
    n = 2*t; known = {1 << i for i in range(n)}
    string = lambda i, s: sum(1 << ((i+k) % n) for k, b in enumerate(s) if b)
    def app(op, v):
        o = {}
        for X, c in v.items():
            for Y, d in act(n, op, X): o[Y] = o.get(Y, 0) + c*d
        return {X: c for X, c in o.items() if c}
    red = lambda v: {X: c for X, c in v.items() if X not in known}
    def split(v, c): 
        o = {}
        for X, a in v.items(): o.setdefault(Nfull(n, c, X), {})[X] = a
        return o
    def one(v, T):
        v = red(v)
        if T in known: return
        assert set(v) == {T}, (t, bin(T), v); known.add(T)
    for l in range(2, n+1):
        Z = [z for z in itertools.product((0, 1), repeat=l-2) if sum(z)+2 <= M]
        if l % 2 == 0:
            for i in range(n):
                for z in Z:                                              # step 1
                    s = (1,)+z+(1,); c = (i+l-2) % 2
                    src = string(i, s[:-1]) if s[-2] else string(i, s[:-2]+(1,))
                    assert src in known; one(app(('Q' if s[-2] else 'H')+str(c), {src: 1}), string(i, s))
            continue
        r = l-2; rel = {}
        for i in range(n):                                               # step 2
            for z in Z:
                y, c = z[:-1], z[-1]; A, B = string(i, (1,)+z+(1,)), string(i-1, (1, c)+y+(1,)); b = (i-1) % 2
                src = string(i, (1,)+y+(1,)); assert src in known and A != B
                assert red(app(('Q' if c else 'H')+str(b), {src: 1})) == red({A: 1, B: 1}); rel[i, z] = (A, B, b)
        def spread():
            go = True
            while go:
                go = False
                for A, B, _ in rel.values():
                    if (A in known) != (B in known): known.update((A, B)); go = True
        if r == 1:                                                       # step 7
            if t <= 3:
                v = {}
                for i in range(n):
                    for Y, _ in act(n, '+', 1 << i): v[Y] = v.get(Y, 0) + (-1)**i
                v = {X: c for X, c in v.items() if c}; E = {string(i, (1, 0, 1)): (-1)**i for i in range(n)}
                assert set(v) == set(E) and all(v[X] == 2*E[X] for X in E); known.update(E)
            if M >= 3:
                v = {}
                for i in range(n):
                    for Y, _ in act(n, '+', 1 << i): v[Y] = v.get(Y, 0) + (-1)**i
                w = split(app('Q0', {X: c for X, c in v.items() if c}), 1)[1]
                T = {string(i, (1, 1, 1)): (-1)**i for i in range(n)}; q = w[string(0, (1, 1, 1))]
                assert len(T) == n and w == {X: q*c for X, c in T.items()}; known.update(T)
                for i in range(n): one(app('-', {string(i, (1, 1, 1)): 1}), string(i, (1, 0, 1)))
            continue
        for (i, z), (A, B, b) in rel.items():                            # step 3
            if z[-1] == 0 and z[0] != z[-2]:
                assert Nfull(n, 1-b, A) != Nfull(n, 1-b, B); known.update((A, B))
        spread()
        for (i, z), (A, B, b) in rel.items():                            # step 4
            if not (z[-1] == 1 and z[0] == 0 and z[1] == 1 and z[-2] == 1): continue
            y = z[:-1]; w = app('H'+str(1-b), {A: 1, B: 1})
            for k in range(1, r-2, 2):
                if y[k] != y[k+1]:
                    A2, B2, _ = rel[i, y[:k]+(y[k+1], y[k])+y[k+2:]+(1,)]
                    for X in (A2, B2): w[X] = w.get(X, 0) - 1
            if l == n-1:
                for X in (A, B): w[X] = w.get(X, 0) - 1
            w = red({X: c for X, c in w.items() if c}); T = string(i-1, (1, 0, 1)+y[1:]+(1,))
            if T in known: continue
            comp = split(w, b)[Nfull(n, b, T)]; assert set(comp) == {T}; known.add(T)
        spread()
        for i in range(n):                                               # steps 5, 6
            if M >= 3: one(app('-', {string(i, (1, 1)+(0,)*(r-1)+(1,)): 1}), string(i, (1,)+(0,)*r+(1,)))
            if l <= M:
                X, T = string(i, (1, 0)+(1,)*r), string(i, (1,)*l); assert X in known
                w = split(app('Q'+str(i % 2), {X: 1}), 1-i % 2); assert w[Nfull(n, 1-i % 2, T)] == {T: 1}; known.add(T)
    return all(X in known for X in range(1, 1 << n) if pc(X) <= M)
def claim2():
    t0 = time.time(); ok = all(replay(t, t) for t in range(1, 7)) and all(replay(t, t-1) for t in (3, 5, 7))
    report(2, ok, f"every deduction of the arc induction replays on explicit vectors: sectors up to t for t=1..6, sectors up to t-1 for t=3,5,7. [{time.time()-t0:.0f}s]")

# ---------- claim 3: reduced algebra K0 and the exceptional state ----------
def psi3():
    """two sites of one parity and one of the other, or three of one parity"""
    v = {}
    for X in itertools.combinations(range(6), 3):
        odd = sum(i % 2 for i in X); block = any(set(X) == {c, (c+1) % 6, (c+2) % 6} for c in range(6))
        a = 1 if odd == 0 else (1 if block else -1) if odd == 1 else (-1 if block else 1) if odd == 2 else -1
        v[sum(1 << i for i in X)] = a
    return v
def kills(v, n, op, shift):
    o = {}
    for X, a in v.items():
        for Y, c in act(n, op, X): o[Y] = o.get(Y, 0) + a*c
        o[X] = o.get(X, 0) + shift*a
    return not any(o.values())
def is_exceptional(v, t):   # S+- v = 0 and (H_c - 4N_c + t) v = 0
    return all(kills(v, 2*t, op, s) for op, s in (('+', 0), ('-', 0), ('E0', t), ('E1', t)))
def claim3():
    t0 = time.time(); ok = True; D = {}
    for t in range(1, 7):
        D[t] = cyclic_defect(t, RED)[0]
    ok &= all(sum(D[t]) == 0 for t in (1, 2, 4, 5, 6)) and D[3] == [0, 0, 0, 1, 0, 0, 0]
    v = psi3(); ok &= len(v) == 20 and is_exceptional(v, 3)
    nul = [commutant_nullity(t, RED) for t in (1, 2, 3)]; ok &= nul == [2, 4, 7]
    zd = {}
    for t in (3, 5, 7):       # dim Z_t directly: singlets with E_c = -t
        n = 2*t; S, I = sectors(n) if t < 7 else (None, None)
        if t < 7:
            sp = Span(len(S[t]))
            for op in RED:
                _, M = matrix(n, op, t, S, I); sp.add(M + (t*np.eye(len(S[t]), dtype=np.int64) if op[0] == 'E' else 0))
            zd[t] = len(S[t]) - len(sp.piv)
    ok &= zd == {3: 1, 5: 0}
    w = dict(v); w[0b000111] *= -1; bad = is_exceptional(w, 3); ok &= not bad
    report(3, ok, f"traceless pair sums alone: commutant is span D_t for t=1,2,4,5,6, and has dimension 7 at t=3 (direct nullity {nul}) with one extra singlet "
           f"(amplitudes +-1 on 20 configurations). Control: one flipped sign is rejected: {not bad}. [{time.time()-t0:.0f}s]")

# ---------- claim 4: conjugation lemma, fermion identity, exclusion of odd t >= 5 ----------
def claim4():
    t0 = time.time(); ok = True
    for t in range(1, 6):
        n = 2*t
        for X in range(1, 1 << n):
            m = pc(X)
            if t == 5 and m != t: continue
            for c in (0, 1):
                for k in range(t):
                    Y, s = X, 1; letters = [(1-c) if q % 2 == 0 else c for q in range(k)]
                    for b in reversed(letters): s *= (-1)**Nfull(n, b, Y); Y = perm(n, lambda i: part(n, b, i), Y)
                    out = {}
                    for Z, a in act(n, 'E'+str(c), Y):
                        a *= s
                        for b in letters: a *= (-1)**Nfull(n, b, Z); Z = perm(n, lambda i: part(n, b, i), Z)
                        out[Z] = out.get(Z, 0) + a
                    pred = {}
                    for i in range(c, n, 2):
                        a, b = (i-k) % n, (i+1+k) % n; ins = sum(X >> ((i-k+q) % n) & 1 for q in range(1, 2*k+1)); x, y = X >> a & 1, X >> b & 1
                        if x and y: pred[X] = pred.get(X, 0) - 4
                        if x != y: Z = X ^ 1 << a ^ 1 << b; pred[Z] = pred.get(Z, 0) + (-1)**ins
                    ok &= {Z: a for Z, a in out.items() if a} == {Z: a for Z, a in pred.items() if a}
    for t in (1, 3, 5, 7, 9, 11): ok &= sorted(((-1)**k*(2*k+1)) % (2*t) for k in range(t)) == list(range(1, 2*t, 2))
    for t in (3, 5):          # sum over all pairings = fermion hopping between the two sublattice zero modes, in the sector m = t
        n = 2*t; EV = [i for i in range(n) if i % 2 == 0]
        def cdc(b, a, X):     # c_b^+ c_a with Jordan-Wigner signs from site 0
            if not X >> a & 1: return None
            s = (-1)**pc(X & ((1 << a)-1)); X ^= 1 << a
            if X >> b & 1: return None
            return X | 1 << b, s*(-1)**pc(X & ((1 << b)-1))
        for X in range(1 << n):
            if pc(X) != t: continue
            L, R = {}, {}
            for k in range(t):
                for i in range(0, n, 2):
                    a, b = (i-k) % n, (i+1+k) % n
                    if (X >> a & 1) != (X >> b & 1):
                        ins = sum(X >> ((i-k+q) % n) & 1 for q in range(1, 2*k+1)); Z = X ^ 1 << a ^ 1 << b; L[Z] = L.get(Z, 0) + (-1)**ins
            for e in EV:
                for o in range(1, n, 2):
                    for z in (cdc(e, o, X), cdc(o, e, X)):
                        if z: R[z[0]] = R.get(z[0], 0) + z[1]
            ok &= L == R
    # arithmetic of the exclusion: (d^2-1)^2 = t^2 with d even, and the value 1 in {|d-1|, |d+1|}
    sol = [t for t in range(3, 100000, 2) if any((d*d-1)**2 == t*t and 1 in (abs(d-1), abs(d+1)) for d in range(0, 400, 2))]
    ok &= sol == [3]
    report(4, ok, f"signed conjugation lemma (all configurations t<=4, sector m=t at t=5), fermion identity (t=3,5), and t=3 is the only odd t>=3 passing the exclusion. [{time.time()-t0:.0f}s]")

# ---------- claim 5: the conditions for unimodular eigenvalues, exactly modulo P ----------
def gate(c, w):
    """V_c|X> = w^(2N_c - m)|pi_c X>, w = exp(iJ/2), overall phase dropped"""
    def f(m, S, I, inv=False):
        n = len(S)-1; M = np.zeros((len(S[m]),)*2, dtype=np.int64)
        for a, X in enumerate(S[m]):
            M[I[m][perm(n, lambda i: part(n, c, i), X)], a] = pow(w, ((2*Nfull(n, c, X)-m)*(-1 if inv else 1)) % (P-1), P)
        return M
    return f
def solutions(t, w, wp):
    """dimension of {A: [S+-,A]=0, [V'^-1 S+- V',A]=0, [V V',A]=0} modulo P"""
    V, Vp = gate(0, w), gate(1, wp)
    def conj(op):
        def f(m, S, I):
            k, M = matrix(2*t, op, m, S, I)
            return (k, None) if M is None else (k, mulmod(Vp(k, S, I, True), mulmod(M, Vp(m, S, I))))
        return f
    return commutant_nullity(t, ['+', '-'], [conj('+'), conj('-'), lambda m, S, I: (m, mulmod(V(m, S, I), Vp(m, S, I)))])
def claim5():
    t0 = time.time(); ok = True
    im = next(pow(g, (P-1)//4, P) for g in range(2, 50) if pow(g, (P-1)//2, P) == P-1); assert im*im % P == P-1
    r = [int(x) for x in rng.integers(10**6, P-10**6, 4)]; res = {}
    for t in (1, 2, 3): res[t] = [solutions(t, a, b) for a, b in ((r[0], r[1]), (im, r[2]), (r[3], im), (im, im))]
    ok &= res == {1: [2]*4, 2: [4]*4, 3: [6, 6, 6, 7]}
    # exact reason: phases exp(i(J-pi)N_1), exp(i(J'-pi)N_0) on the support of psi
    v = psi3(); a, b = 0b001011, 0b010110
    ok &= v[a] != 0 and v[b] != 0 and (Nfull(6, 0, a), Nfull(6, 1, a)) == (1, 0) and (Nfull(6, 0, b), Nfull(6, 1, b)) == (0, 1) and Nfull(6, 0, 21) == Nfull(6, 1, 21) == 0
    for c in (0, 1): ok &= len({(-1)**Nfull(6, c, X)*v[perm(6, lambda i: part(6, c, i), X)]*s for X, s in v.items()}) == 1    # psi is an eigenvector of both gate layers at J=pi
    ctrl = solutions(2, 1, r[0]); ok &= ctrl > 4          # J = 0
    report(5, ok, f"solution dimensions for (J,J') generic, (pi,generic), (generic,pi), (pi,pi): {res}. Limit 2t except 7 at (t,J,J')=(3,pi,pi). Control: J=0 at t=2 gives {ctrl} > 4. [{time.time()-t0:.0f}s]")

# ---------- claim 6: the printed identity (145) of arXiv:2012.12254 for odd t ----------
def claim6():
    t0 = time.time(); X = np.array([[0, 1], [1, 0]]); Zm = np.diag([1, -1]); iY = np.array([[0, 1], [-1, 0]])
    res = {}
    for t in (1, 3):
        n = 2*t; N = 1 << n
        def two(A, i, j):
            M = np.eye(1, dtype=np.int64)
            for k in range(n): M = np.kron(M, A if k in (i, j) else np.eye(2, dtype=np.int64))
            return M
        XX = [sum(two(X, i, (i+1) % n) for i in range(c, n, 2)) for c in (0, 1)]; ZZ = [sum(two(Zm, i, (i+1) % n) for i in range(c, n, 2)) for c in (0, 1)]
        YY = [-sum(two(iY, i, (i+1) % n) for i in range(c, n, 2)) for c in (0, 1)]
        def Pg(c):                 # exp(i pi/4 (XX-YY)): i times flip on equal pairs, identity on unequal pairs
            M = np.zeros((N, N), dtype=complex)
            for x in range(N):
                y, ph = x, 1
                for i in range(c, n, 2):
                    a, b = 1 << (n-1-i), 1 << (n-1-(i+1) % n)
                    if bool(x & a) == bool(x & b): y ^= a | b; ph *= 1j
                M[y, x] = ph
            return M
        S3 = np.diag([(-1)**pc(x) for x in range(N)]); W = np.eye(N)
        for _ in range((t-1)//2): W = W @ Pg(0) @ Pg(1)
        cj = lambda A: W @ A @ W.conj().T
        printed = np.array_equal(cj(XX[0]-ZZ[0]), -S3 @ XX[1] + ZZ[1])
        right = np.array_equal(cj(2*ZZ[0]-XX[0]-YY[0]), 2*ZZ[1] + S3 @ (XX[1]+YY[1]))
        res[t] = (printed, right)
    ok = all(v == (False, True) for v in res.values())
    report(6, ok, f"Eq. (145) of arXiv:2012.12254 fails as printed at t=1,3, and the corrected identity used here holds (printed, corrected): {res}. [{time.time()-t0:.0f}s]")

if __name__ == '__main__':
    for f in (claim1, claim2, claim3, claim4, claim5, claim6):
        try: f()
        except AssertionError as e: report(int(f.__name__[-1]), False, 'assertion ' + repr(e)[:200])
    print('ALL CLAIMS PASS' if not FAIL else f'FAILED: {FAIL}'); sys.exit(1 if FAIL else 0)
E
cd out; export OMP_NUM_THREADS=1; for k in 1 2 3 4 5 6; do (timeout 400 /TOOLS/python3 -I -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > /tmp/pc3648_c$k.txt 2>&1; echo "exit $?" >> /tmp/pc3648_c$k.txt) & done; wait; tail -n 6 /tmp/pc3648_c?.txt

description:
Write the checker and run its six claims in parallel

timeout:
420000
````

### TOOL RESULT  2026-12-25T02:44:01

````
[1]   Done                    ( timeout 400 /TOOLS/python3 -I -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > /tmp/pc3648_c$k.txt 2>&1; echo "exit $?" >> /tmp/pc3648_c$k.txt )
[2]   Done                    ( timeout 400 /TOOLS/python3 -I -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > /tmp/pc3648_c$k.txt 2>&1; echo "exit $?" >> /tmp/pc3648_c$k.txt )
[3]   Done                    ( timeout 400 /TOOLS/python3 -I -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > /tmp/pc3648_c$k.txt 2>&1; echo "exit $?" >> /tmp/pc3648_c$k.txt )
[4]   Done                    ( timeout 400 /TOOLS/python3 -I -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > /tmp/pc3648_c$k.txt 2>&1; echo "exit $?" >> /tmp/pc3648_c$k.txt )
[5]-  Done                    ( timeout 400 /TOOLS/python3 -I -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > /tmp/pc3648_c$k.txt 2>&1; echo "exit $?" >> /tmp/pc3648_c$k.txt )
[6]+  Done                    ( timeout 400 /TOOLS/python3 -I -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > /tmp/pc3648_c$k.txt 2>&1; echo "exit $?" >> /tmp/pc3648_c$k.txt )
==> /tmp/pc3648_c1.txt <==
CLAIM 1: PASS  commutant of the symmetrized pair sums = span D_t, dimension 2t. K V1 is everything for t=1..6, direct nullity t=1..3: [2, 4, 6]. Control: without type-1 bonds the nullity at t=2 is 7 > 4. [25s]
exit 0

==> /tmp/pc3648_c2.txt <==
CLAIM 2: PASS  every deduction of the arc induction replays on explicit vectors: sectors up to t for t=1..6, sectors up to t-1 for t=3,5,7. [0s]
exit 0

==> /tmp/pc3648_c3.txt <==
CLAIM 3: PASS  traceless pair sums alone: commutant is span D_t for t=1,2,4,5,6, and has dimension 7 at t=3 (direct nullity [2, 4, 7]) with one extra singlet (amplitudes +-1 on 20 configurations). Control: one flipped sign is rejected: True. [18s]
exit 0

==> /tmp/pc3648_c4.txt <==
CLAIM 4: PASS  signed conjugation lemma (all configurations t<=4, sector m=t at t=5), fermion identity (t=3,5), and t=3 is the only odd t>=3 passing the exclusion. [1s]
exit 0

==> /tmp/pc3648_c5.txt <==
CLAIM 5: PASS  solution dimensions for (J,J') generic, (pi,generic), (generic,pi), (pi,pi): {1: [2, 2, 2, 2], 2: [4, 4, 4, 4], 3: [6, 6, 6, 7]}. Limit 2t except 7 at (t,J,J')=(3,pi,pi). Control: J=0 at t=2 gives 5 > 4. [4s]
exit 0

==> /tmp/pc3648_c6.txt <==
CLAIM 6: PASS  Eq. (145) of arXiv:2012.12254 fails as printed at t=1,3, and the corrected identity used here holds (printed, corrected): {1: (False, True), 3: (False, True)}. [0s]
exit 0
````

## ASSISTANT  2026-12-25T02:44:12

All six claims pass on the first full run, controls included. Now the full proof write-up.

### TOOL CALL Bash  2026-12-25T02:45:58

````
command:
cd /WORK; echo "- 03:50 verify.py passes all 6 claims. Writing out/proof.md, then README, summary.json, sources, log." >> notes.md
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
a=s.index("    for t in (3, 5, 7):       # dim Z_t"); b=s.index("    ok &= zd == {3: 1, 5: 0}")
s=s[:a]+'''    for t in (3, 5):          # dim Z_t directly: singlets with E_c = -t
        S, I = sectors(2*t); sp = Span(len(S[t]))
        for op in RED:
            _, M = matrix(2*t, op, t, S, I); sp.add(M + (t*np.eye(len(S[t]), dtype=np.int64) if op[0] == 'E' else 0))
        zd[t] = len(S[t]) - len(sp.piv)
'''+s[b:]
open(p,'w').write(s)
E
cat > out/proof.md <<'E'
# The commutant of time-reversal-symmetric dual-unitary circuits is the dihedral group algebra

## 0. Setting and results

**Ring.** Let t >= 1 and n = 2t. The sites are 0, ..., n-1, read modulo n. Each site carries a qubit with Pauli matrices sigma_1, sigma_2, sigma_3.
The bonds of type c (c = 0, 1) are {j, j+1} with j = c mod 2. Each type is a perfect matching. For n = 2 both types consist of the pair {0, 1}.
Pi is the one-site shift and R maps site j to n-1-j. Put

- M_a = sum over all sites of sigma_a,
- G_{ab,c} = sum over the type-c bonds {j, j+1} of sigma_a(j) sigma_b(j+1) + sigma_b(j) sigma_a(j+1).

R keeps the type of a bond and exchanges its ends. So G_{ab,c} = M_{ab,c} + R M_{ab,c} R in the notation of arXiv:2012.12254, Eqs. (61), (77).
Let K be the unital algebra generated by all M_a and all G_{ab,c}. A prime denotes the commutant in End((C^2)^{tensor 2t}).
Let D_t be the set of the 2t operators R^s Pi^{2k} with s = 0, 1 and k = 0, ..., t-1.

**Theorem A.** For every t >= 1, K' = span D_t, and its dimension is exactly 2t.

This is Conjecture 1 of arXiv:2012.12254. There is no exceptional size.

Let K_0 be the smaller unital algebra generated by the M_a and by the traceless combinations G_{ab,c} (a not equal to b) and G_{aa,c} - G_{bb,c}.

**Theorem B.** For every t other than 3, K_0' = span D_t. For t = 3, K_0' = span D_3 + C |psi><psi| with the singlet psi of Section 6, and its dimension is 7.

**Circuit.** Take 2L qubits and F = 𝒰 D 𝒲 D^T. Here 𝒰 is the product of a gate U over one set of alternate bonds, 𝒲 is the product of a gate W over the other set, and
D is the tensor product of on-site rotations u_x = exp(i theta_x . sigma). The theta_x are independent, with a probability density g_0 on one sublattice and g_1 on the other (both in L^1(R^3)). The gates are

U = (u_1 x u_2) S exp(i J s_3 x s_3) (u_1^T x u_2^T), W = (u_1' x u_2') S exp(i J' s_3 x s_3) (u_1'^T x u_2'^T), s_3 = sigma_3/2, S the swap,

with J, J' in [0, pi]. This is Eq. (80) of the source. Let K_T(t, L) = E |tr F^t|^2.

**Theorem C.** Let J, J' be in (0, pi]. For every t >= 1, lim_{L to infinity} K_T(t, L) = 2t, with one exception: for t = 3 and J = J' = pi the limit is 7.

So Corollary 2 of the source holds at every point of its parameter range except this one. Its Lemma 3 fails at the same point (Section 7).

**What is used from the literature.** Only the space-transfer formula K_T(t, L) = tr T^L (source, Eqs. (70)-(72) and (139)) is used without proof.
Everything else is proved here. The formula was also compared with a direct simulation of the circuit (`src/simulate_circuit.py`).

## 1. Operators in the occupation basis

A configuration X is the set of occupied sites (spin up), |X> the basis vector, m = |X| the particle number. H_m is the span of the |X> with |X| = m.
M_3 = 2m - 2t on H_m, so every function of m is in K_0. Write p_c(i) for the partner of site i in its type-c bond.

- S+ |X> = sum over j not in X of |X + j>, and S- |X> = sum over j in X of |X - j>. They are (M_1 +- i M_2)/2.
- N_c |X> = N_c(X) |X>, where N_c(X) is the number of type-c bonds with both ends occupied.
- H_c |X> = sum over i in X with p_c(i) not in X of |X - i + p_c(i)>.
- Q_c |X> = sum over i in X with p_c(i) not in X of |X + p_c(i)>.
- F = product of all sigma_1. F |X> = |complement of X>. Since exp(i pi M_1/2) = i^{2t} F = (-1)^t F, F is in K_0.

**Lemma 1.** (a) Q_c is in K_0. (b) E_c := H_c - 4 N_c is in K_0. (c) H_c and N_c are in K, and K is generated by K_0, H_0, H_1.

*Proof.* On one bond with ends i, j let n = (1 + sigma_3)/2. The bond term of Q_c is n_i s+_j + s+_i n_j, which is (s+_i + s+_j)/2 + (sigma_3(i) s+_j + s+_i sigma_3(j))/2.
Each site is in exactly one type-c bond, so Q_c = S+/2 + (G_{31,c} + i G_{32,c})/4. This proves (a).
The bond sum of sigma_1 sigma_1 + sigma_2 sigma_2 is 2 H_c. The bond sum of sigma_3 sigma_3 is 4 N_c - 2m + t, because sigma_3 sigma_3 = 4 n_i n_j - 2(n_i + n_j) + 1 and there are t bonds. Put

Delta_c = sum over type-c bonds of (2 sigma_3 sigma_3 - sigma_1 sigma_1 - sigma_2 sigma_2) = 8 N_c - 4m + 2t - 2 H_c. (1)

Delta_c is traceless in the sense above, so it is in K_0, and E_c = -Delta_c/2 - 2m + t. This proves (b). Next, H_c = (G_{11,c} + G_{22,c})/4 is in K, hence so is N_c. Put

tau_c = sum over type-c bonds of (sigma_1 sigma_1 + sigma_2 sigma_2 + sigma_3 sigma_3) = 4 N_c - 2m + t + 2 H_c. (2)

K is generated by K_0, tau_0, tau_1, because G_{aa,c} = (2/3) tau_c plus a traceless combination. By (b) and (2) one can replace tau_c by H_c. QED

**Lemma 2.** The operators in D_t commute with K. On the one-particle space H_1 they act simply transitively on the basis |0>, ..., |n-1>. Hence they are linearly independent, also after restriction to H_1.
If an operator A on H_1 commutes with the restrictions of H_0 and H_1 to H_1, then A is the restriction of a unique element of span D_t.

*Proof.* Pi^2 keeps the bond types and the orientation. R keeps the types and reverses the orientation, and G_{ab,c} is symmetric under this. So D_t commutes with K.
Pi^{2k} maps site 0 to 2k and R Pi^{2k} maps it to -1-2k. These are the 2t different sites. So the vectors g|0> are the basis vectors, each once, and the g are independent.
On H_1 the operator H_c maps |i> to |p_c(i)>. Going around the ring, a product w of these two maps sends 0 to any given site i. So A|i> = A w|0> = w A|0>, and A is fixed by A|0>.
Therefore the space of such A has dimension at most 2t. It contains the 2t independent restrictions of D_t. QED

## 2. The arc proposition

For a string s of zeros and ones let |s>_i be the configuration with s placed on sites i, i+1, ..., and all other sites empty. Every configuration with at least two particles
is of the form |1 z 1>_i with length l = |z| + 2 between 2 and n.

**Proposition 3.** Let t >= 1 and 1 <= M <= t, with M >= 3 or t <= 3. Let W be a subspace that is a direct sum of its parts W_m in H_m. Assume

1. W contains H_1,
2. W is invariant under S+, S-, Q_0, Q_1,
3. for 2 <= m <= M, W_m is invariant under H_0, H_1, N_0, N_1.

Then W_m = H_m for all 1 <= m <= M.

*Proof.* If M = 1 there is nothing to prove. Let M >= 2, so t >= 2. By assumption 3, if v is in W_m with 2 <= m <= M, then each part of v with a fixed value of N_c is in W_m. We call this "projecting".
We prove by induction on l = 2, ..., n: every |1 z 1>_i of length l with at most M particles is in W. Strings of length 1 are in H_1. "Shorter" means a string of
length less than l with at least one and at most M particles. Such strings are in W. The congruence sign == is modulo W. Let r = l - 2 = |z|.

**Step 1, l even.** The window i, ..., i+l-1 is tiled by bonds of one type c, the type of {i, i+1}. The last bond is {e, e+1} with e = i+l-2.

- If l = 2 or z ends with 1, let Y be the target without its last site. Y has length l-1, so it is in W. In Q_c|Y> the site e gives the target. Every other term fills a site of the window
  other than e+1 and is shorter. So the target is in W.
- If l >= 4 and z ends with 0, let Y be the target with its last particle moved from e+1 to e. Y is shorter. In H_c|Y> the particle at e gives the target.
  Every other term moves a particle inside the window without its last bond, keeps the particle at e, and is shorter. So the target is in W.

**Step 2, l odd, the relations.** Now 3 <= l <= n-1. Let y be a string of length r-1, let c' be 0 or 1, and z = y c'. The window i, ..., i+l-2 of |1 y 1>_i has even length.
Let b be the type of the bond {i-1, i}. Then {i+l-2, i+l-1} also has type b, and the interior sites i+1, ..., i+l-3 are tiled by type-b bonds. Because l <= n-1, the sites i-1 and i+l-1 are different and lie outside the window.
The configuration |1 y 1>_i is shorter. Apply Q_b if c' = 1 and H_b if c' = 0. The two end particles give two terms, and all interior terms are shorter. So

A + B == 0, A = |1 y c' 1>_i, B = |1 c' y 1>_{i-1}. (3)

Both have l sites in the window and the same particle number. We say that (i, z) is linked to (i-1, z^), where z^ = c' y is the rotated string. If one state of a chain of links is in W, then all are.
In particular, if |1 z 1>_i is in W for all i, the same holds for all rotations of z.

Let a be the other type, a = 1 - b. The type-a bonds are {i, i+1}, {i+2, i+3}, ..., {i+l-3, i+l-2}. The next ones are {i+l-1, i+l} and {i-2, i-1}. For l = n-1 these two coincide. Counting full bonds gives, for r >= 3,

N_a(A) = y_1 + s + y_{r-1} c', N_a(B) = c' y_1 + s + y_{r-1}, N_a(A) - N_a(B) = (1 - c')(y_1 - y_{r-1}), (4)

with s = y_2 y_3 + y_4 y_5 + ... + y_{r-3} y_{r-2} (s = 0 for r = 3). The end site i+l-1 of A and the end site i-1 of B are in no full type-a bond, because their partners are empty.

**Step 3, r >= 3 odd, z has a 1 and has two cyclically adjacent zeros.** A run of at least two zeros in the cyclic string z ends in front of a 1. Rotate z so that the last zero of this run is the last letter c'.
Then c' = 0, y_{r-1} = 0 and y_1 = 1. By (4) the two terms of (3) have different N_a. Projecting gives A in W, for every i. Hence all rotations of z are done.

**Step 4, r >= 3 odd, z has a 0 but no two cyclically adjacent zeros.** Not every run of ones has length 1, since then r would be even. So some run of ones has length at least 2. The letter before it is a 0, and the letter before this 0 is a 1.
Rotate so that this 0 is the first letter. Then z = (0, 1, z_3, ..., z_r) with z_3 = 1 and z_r = 1 (for r = 3 these are the same letter). Put y = (0, z_3, ..., z_r) and c' = 1. So y_1 = 0, y_2 = 1, y_{r-1} = 1.
Take v = A + B from (3), which is in W, with A = |1 y 1 1>_i and B = |1 1 y 1>_{i-1}. We list the terms of H_a v, using the type-a bonds above.

- A, bond {i, i+1} = (1, 0): the left end moves in, and the result is shorter.
- A, bond {i+l-3, i+l-2} = (y_{r-1}, 1) = (1, 1): no hop. B, bond {i+l-3, i+l-2} = (y_{r-1}, 1) = (1, 1): no hop.
- B, bond {i, i+1} = (1, 0): the result is C = |1 0 1 y_2 ... y_{r-1} 1>_{i-1} = |1 z 1>_{i-1}. This is the target.
- Bonds {i+2k, i+2k+1} with 1 <= k <= (r-3)/2 carry (y_{2k}, y_{2k+1}) in A and in B. If the two letters differ, let y' be y with them exchanged. The two hops give |1 y' 1 1>_i + |1 1 y' 1>_{i-1}, which is in W by (3).
- A, bond {i+l-1, i+l}: the right end moves out. Call the result D_1. B, bond {i-2, i-1}: the left end moves out. Call the result D_2.

So C + D_1 + D_2 is in W. If l = n-1, then i+l = i-1 and i-2 = i+l-1. In this case D_1 = B and D_2 = A, so D_1 + D_2 = v is in W and C is in W.
If l <= n-3, project on the value of N_b. The type-b bonds are {i-1, i}, {i+1, i+2}, ..., {i+l-2, i+l-1}, and further out {i+l, i+l+1} and {i-3, i-2}. Let s' = y_3 y_4 + ... + y_{r-2} y_{r-1}. Then

- C has site i empty, (i+1, i+2) = (1, y_2) = (1, 1) and site i+l-1 empty, so N_b(C) = 1 + s'.
- D_1 occupies i, ..., i+l with sites i+1 and i+l-1 empty. Site i+l+1 is outside its window of length l+1 <= n-2. So N_b(D_1) = s'.
- D_2 has its left end at i-2, and its sites i-1 and i+1 are empty. Its window i-2, ..., i+l-2 of length l+1 <= n-2 contains neither i-3 nor i+l-1. So N_b(D_2) = s'.

Hence C is in W, for every i. All rotations of z are done.

**Step 5, r >= 3 odd, z = 0...0.** If M >= 3, the state |1 1 0^{r-1} 1>_i has 3 particles and is in W by Step 3. S- maps it to |1 0^r 1>_i plus two shorter strings. So the target is in W.
If M = 2, then t <= 3, so l = r+2 >= 5 and l <= n-1 <= 5 give t = 3 and l = 5. The target is the pair {i, i+4} = {i+4, i+6}, a string of length 3, which is in W by induction.

**Step 6, r >= 3 odd, z = 1...1.** Then l <= M <= t, so l <= n-3 (as t >= 5). X = |1 0 1^r>_i has length l, one particle less than the target, and is in W by Step 4. Let a be the type of {i, i+1} and b the other type.
The type-a bonds in the window are full except the first one, which is (1, 0). The last site i+l-1 has its type-a partner i+l outside. So Q_a|X> = |1^l>_i + |X + (i+l)>.
The type-b bonds are {i+1, i+2}, ..., {i+l-2, i+l-1}, then {i+l, i+l+1} and {i-1, i}. Sites i+l+1 and i-1 are not in X + (i+l), since l+2 <= n-1. So N_b is (l-1)/2 on the first term and (l-3)/2 on the second. Projecting gives the target.

**Step 7, l = 3.** Put T_i = |1 1 1>_i and P_i = |1 0 1>_i. By (3), P_i + P_{i-1} is in W, and T_i + T_{i-1} is in W if M >= 3. The vector v = sum over i of (-1)^i |i> is in H_1 (n is even), and

S+ v = sum over pairs {j, k} of ((-1)^j + (-1)^k) |{j, k}>,

so only pairs with j - k even remain, with coefficient 2(-1)^j.

*Case t <= 3.* For n = 4 and n = 6 every such pair is some P_i. So S+ v is a nonzero multiple of the sum of (-1)^i P_i over all i. Modulo W we have P_i == (-1)^i P_0. So the sum is == n P_0, and P_0 and all P_i are in W.

*Case M >= 3, all T_i.* Here t >= 3. Apply Q_0 to S+ v and keep the part with N_1 = 1. For a pair {j, k} of equal parity, the type-0 partners are j+s and k+s with the same sign s, and both are empty.
In {j, k, j+s} the type-1 partner of j+s is j+2s, the partner of j is j-s and that of k is k-s. So the only possible full type-1 bond is {j+s, k} with k = j+2s. The same holds with j and k exchanged.
So the kept part contains only sets {u-1, u, u+1}. Such a set contains exactly one pair of equal parity, {u-1, u+1}, and exactly one of these two sites has u as its type-0 partner. (For t = 3 the pairs {u-1, u+1} are still different for different u.)
So the kept part is the sum over u of 2(-1)^{u-1} |{u-1, u, u+1}> = 2 sum over i of (-1)^i T_i. As before this is == 2n T_0. So all T_i are in W.

*Case M >= 3, all P_i.* S- T_i = P_i plus two strings of length 2. So P_i is in W.

If M = 2 then t <= 3 and only the first case is needed. The induction is complete. QED

## 3. Proof of Theorem A

By Lemma 2, span D_t is in K' and has dimension 2t. Let A be in K'. A commutes with M_3, so it maps H_1 to H_1, and there it commutes with H_0 and H_1. By Lemma 2 there is D in span D_t that agrees with A on H_1.
Put A' = A - D and W = ker A'. W is invariant under K because A' is in K'. So W satisfies the assumptions of Proposition 3 with M = t (M >= 3 or t <= 3 holds). Hence W contains H_1, ..., H_t.
It contains H_0 = S- H_1. Since F is in K and maps H_m to H_{2t-m}, W is the whole space. So A = D. QED

## 4. The reduced algebra: what the traceless sums miss

**Lemma 4.** Define B_c |X> = (-1)^{N_c(X)} |p_c(X)>. Then B_c is in K_0 and B_c^2 = 1.

*Proof.* On one bond, sigma_1 sigma_1 - sigma_2 sigma_2 is twice the exchange of |00> and |11>, and it is 0 on |01> and |10>. So exp(i pi/4 (G_{11,c} - G_{22,c})/2) multiplies |X> by i^e and flips the
e = e(X) type-c bonds with equal occupation. Following it by F gives i^{e(X)} |p_c(X)>, because the unequal bonds are flipped by F alone. The number of unequal bonds is m - 2 N_c, so e = t - m + 2 N_c and i^e = i^{t-m} (-1)^{N_c}.
The factor i^{t-m} is a function of m. So B_c is in K_0. As N_c(p_c(X)) = N_c(X), B_c^2 = 1. QED

For 0 <= k <= t-1 and i = c mod 2 pair the site i-k with the site i+1+k, with interior I = {i-k+1, ..., i+k} of 2k sites. For fixed c and k these t pairs form a perfect matching of the ring. Let N_c^(k)(X) be the number of full pairs and

H_c^(k) |X> = sum over ordered pairs (u, v) of partners with u in X, v not in X, of (-1)^{|X n I|} |X - u + v>, E_c^(k) = H_c^(k) - 4 N_c^(k).

**Lemma 5.** Let C_k = B_{(k)} ... B_{(1)} be the product of k factors with alternating types, B_{(1)} = B_{1-c}. Then C_k E_c C_k^{-1} = E_c^(k) for 0 <= k <= t-1.

*Proof.* k = 0 is the definition. Assume the statement for some k <= t-2 and let b be the type of B_{(k+1)}. Then b = 1-c for k even and b = c for k odd, so b = i-k-1 mod 2 for i = c mod 2. Thus {i-k-1, i-k} and {i+1+k, i+2+k} are type-b bonds,
and the interior I is a union of type-b bonds. Let u = i-k, v = i+1+k, u' = i-k-1, v' = i+2+k. These four sites are different because 2k+4 <= n. Let p = p_b and conjugate with B_b.
For the diagonal part, p maps the pair {u', v'} to {u, v}, so N_c^(k)(p(X)) = N_c^(k+1)(X). For the hopping part, start from |X> with u' in X and v' not in X. Then B_b|X> = (-1)^{N_b(X)} |p(X)>, with u in p(X) and v not in p(X).
The hop from u to v has the sign (-1)^{|p(X) n I|} = (-1)^{|X n I|} and gives Y = p(X) - u + v. The last B_b gives (-1)^{N_b(Y)} |p(Y)> with p(Y) = X - u' + v'.
Compared with p(X), the configuration Y loses the full bond {u', u} if u' is in p(X), that is, if u is in X. It gains the full bond {v, v'} if v' is in p(X), that is, if v is in X.
So the total sign is (-1) to the power |X n I| + [u in X] + [v in X], which is the number of occupied sites in the new interior I + {u, v}. The hop in the other direction is the same with the roles exchanged. This is the statement for k+1. QED

**Lemma 6.** Let A be in K_0' and C = [A, tau_c]. Then C vanishes on all H_m with m even. If t is even, C = 0. If t is odd, C vanishes on the orthogonal complement of the space 𝒮 of total singlets.

*Proof.* For k = t-1 the pairs are {i-t+1, i+t}. Since i+t = i-t mod n, they are the bonds of type c+t mod 2, and the interior consists of all other sites. In a hop these contain m-1 particles. So Lemma 5 gives that

(-1)^{m-1} H_{c'} - 4 N_{c'} with c' = c+t mod 2 is in K_0.

So is E_{c'} = H_{c'} - 4 N_{c'}. For m even the difference is 2 H_{c'}. The projector on even m is a function of m. So H_{c'} and N_{c'} times this projector are in K_0, for c' = 0, 1. By (2) the same holds for tau_{c'}. As A commutes with K_0 and preserves m, C vanishes on H_m with m even.
A and tau_c commute with all M_a, so C does. The ring has an even number of spins 1/2, so all total spins are integers. An SU(2) multiplet of spin at least 1 has states with m = t and m = t-1, one of which is even. A singlet has m = t. C commutes with S+ and S-, so if C vanishes on one
state of a multiplet, it vanishes on the whole multiplet. For t even every multiplet has a state with m = t even. For t odd every multiplet of spin at least 1 has a state with m = t-1 even. QED

**Proposition 7.** Let Z be the space of all psi in 𝒮 with G psi = 0 for every traceless generator G of K_0.
For t even and for t = 1, K_0' = span D_t. For t odd, t >= 3, K_0' = span D_t + {X : X = P_Z X P_Z}, a direct sum, of dimension 2t + (dim Z)^2.

*Proof.* If t is even and A is in K_0', then A commutes with tau_0, tau_1 by Lemma 6, so A is in K' and Theorem A applies. For t odd let A be in K_0'. On H_1 we have N_c = 0, so E_c = H_c there, and Lemma 2 gives D in span D_t with A = D on H_1. Let A' = A - D, which is in K_0', and W = ker A'.
W is invariant under K_0, so under S+, S-, Q_c, F, E_c. If t = 1, W contains H_1, S+ H_1 = H_2 and S- H_1 = H_0, so A' = 0.

Let t >= 3 be odd. D commutes with tau_c, so [A', tau_c] = [A, tau_c]. Let m not equal t. Then H_m is orthogonal to 𝒮. For v in W_m Lemma 6 gives A' tau_c v = tau_c A' v = 0. So W_m is invariant under tau_c and E_c, hence by (2) and E_c = H_c - 4 N_c under H_c and N_c.
Proposition 3 applies with M = t-1 (for t = 3, M = 2 and t <= 3. For t >= 5, M >= 4). So W contains H_1, ..., H_{t-1}, then H_0, and by F all H_m with m not equal t. A vector of H_t that is orthogonal to 𝒮 is a sum of states of multiplets of spin at least 1, so it is in S+ H_{t-1}, and it is in W.
So A' vanishes on the complement of 𝒮. A' commutes with the total spin, so it maps 𝒮 to 𝒮. A traceless generator G is a component of a spin-2 tensor operator, so it maps a singlet psi to a vector of spin 2, which is in W. Hence G A' psi = A' G psi = 0, and A' psi is in Z.
The adjoint of A' is also in K_0' (the generators are Hermitian) and also vanishes on the complement of 𝒮, so its image is in Z too. So A' = P_Z A' P_Z.
Conversely, let X = P_Z X P_Z. Every generator of K_0 vanishes on Z and, being Hermitian, has its image in the complement of Z. So X commutes with K_0. The sum is direct, because X vanishes on H_1 and a nonzero element of span D_t does not. QED

## 5. Z = 0 for all odd t >= 5

**Lemma 8.** Let t >= 3 be odd and Z not 0. Then t = 3.

*Proof.* Let psi in Z, psi not 0. It lies in H_t. Delta_c psi = 0, so by E_c = -Delta_c/2 - 2m + t with m = t,

E_c psi = -t psi. (5)

M_a and the traceless generators vanish on psi, so K_0 acts on psi by scalars. By Lemma 4, B_c psi = +psi or -psi. By Lemma 5, E_0^(k) psi = -t psi for all 0 <= k <= t-1.

*Sum over k.* In E_0^(k) an even site e is paired with e + d, where d = 2k+1 for k even (then i-k is even) and d = -(2k+1) for k odd (then i+1+k is even). These t numbers are 1, -3, 5, -7, .... They are the numbers 1+4u for t consecutive integers u.
Since t is odd, they are different modulo 2t, so they represent each odd residue once. So each pair (e, o) of an even and an odd site occurs for exactly one k. Let N_e and N_o be the numbers of particles on even and odd sites. Then the N_0^(k)(X) add up to N_e N_o, and

(sum over k of H_0^(k)) psi = (4 N_e N_o - t^2) psi = -(N_e - N_o)^2 psi, (6)

because N_e + N_o = t.

*Fermions.* Let c_j |X> = (-1)^{number of occupied sites below j} |X - j> for j in X, and 0 otherwise. The c_j and their adjoints satisfy the canonical anticommutation relations. For u in X and v not in X, c_v^+ c_u |X> = (-1)^q |X - u + v>, where q is the number of occupied sites strictly between u and v in the order 0, ..., n-1.
In Lemma 5 the sign counts the occupied sites of one of the two arcs between u and v. Both arcs together contain m - 1 = t - 1 particles besides the hopping one, an even number. So both arcs give the same sign, and the sum of the H_0^(k) on H_t is the sum over all even e and odd o of c_e^+ c_o + c_o^+ c_e.
Let a = t^{-1/2} sum over even e of c_e, and b = t^{-1/2} sum over odd o of c_o. With T = a^+ b + b^+ a and 𝒟 = N_e - N_o, equation (6) reads

𝒟^2 psi = -t T psi. (7)

*Solution.* Complete a to an orthonormal set of t modes on the even sites and b to one on the odd sites. N_e and N_o are the sums of the mode numbers. So nu = a^+ a + b^+ b and delta = 𝒟 - (a^+ a - b^+ b) commute with T and 𝒟, and (7) can be solved for fixed nu and delta. 𝒟 is odd on H_t, since N_e + N_o = t is odd. So 𝒟^2 >= 1.
For nu = 0 or 2, T = 0, and (7) gives 𝒟^2 psi = 0, so this part of psi vanishes. For nu = 1 write the part as a^+ x + b^+ x', where x and x' contain neither mode. 𝒟 is delta + 1 on the first term and delta - 1 on the second, so delta is even. T exchanges the two modes: T(a^+ x + b^+ x') = a^+ x' + b^+ x. So

(delta + 1)^2 x = -t x', (delta - 1)^2 x' = -t x, hence (delta^2 - 1)^2 = t^2. (8)

As t >= 3 and delta^2 >= 0, delta^2 = t + 1. So psi is supported on configurations with |𝒟| = |delta| - 1 or |delta| + 1, where |delta| = sqrt(t+1) >= 2 is an even integer.

*Singlet property.* psi is a total singlet. Decompose it by the total spin S_e of the even sites and the total spin S_o of the odd sites. A singlet has S_e = S_o = S in each component, and for each S all 2S+1 values of the third component mu of the even spins have the same weight.
So the weight of mu in psi is the sum over S >= |mu| of w_S/(2S+1) with w_S >= 0. It does not increase with |mu|. The even sites carry t spins 1/2 with t odd, so mu is a half-integer, and mu = N_e - t/2 = 𝒟/2. As psi is not 0, the weight of mu = 1/2 is not 0. So 𝒟 = 1 occurs in psi.
Hence |delta| - 1 = 1 or |delta| + 1 = 1. Since |delta| >= 2, |delta| = 2 and t = 3. QED

## 6. The case t = 3

Define psi on the 20 configurations with three particles on six sites. psi(X) = 1 for X = {0, 2, 4}. If X has two even sites and one odd site, psi(X) = 1 if X is a block {u, u+1, u+2} and psi(X) = -1 otherwise.
For the other X, psi(X) = -psi(complement of X).

**Lemma 9.** For t = 3, Z = C psi.

*Proof.* psi is in Z: S+ psi = S- psi = 0 and E_0 psi = E_1 psi = -3 psi are finite integer identities, which `verify.py` checks exactly (claim 3). By (1), E_c psi = -3 psi means Delta_c psi = 0. As psi is a singlet and the SU(2) rotations of Delta_c span all traceless generators of type c, they all vanish on psi.
For dim Z <= 1 use the proof of Lemma 8 with t = 3. There delta = 2 or -2, and each solution has one particle in the modes a, b. The other two particles are both on even sites if delta = 2, and both on odd sites if delta = -2. There are only two even modes besides a, so x is fixed up to a factor, and x' = -3x by (8).
So the space of solutions of (7) has dimension at most 2, and a solution is fixed by its values at {0, 2, 4} (delta = 2, 𝒟 = 3) and {1, 3, 5} (delta = -2, 𝒟 = -3). On a singlet exp(i pi M_1/2) = 1, so F = (-1)^t = -1. Hence psi(135) = -psi(024), and dim Z <= 1. QED

Theorem B follows from Proposition 7, Lemma 8 and Lemma 9.

## 7. Proof of Theorem C

**Transfer matrix.** By the source, Eqs. (70)-(72), K_T(t, L) = tr T^L, where T acts on End((C^2)^{tensor 2t}) as T = Ad(U~) O_1^+ Ad(W~) O_0. Here Ad(X)(A) = X A X^+, and O_j(A) is the integral over theta of g_j(theta) exp(i theta . M) A exp(-i theta . M). By Eq. (139),
U~ = (phase) exp(i alpha . M) V exp(i beta . M) and W~ = (phase) exp(i gamma . M) V' exp(i delta . M), where V is the product of S exp(i J s_3 x s_3) over the bonds of one type and V' is the product of S exp(i J' s_3 x s_3) over the other. We call these types 0 and 1. (The source writes the two layers in Eq. (59). The choice of labels does not matter below.)

**Unimodular eigenvalues.** With the Hilbert-Schmidt norm, T is a contraction. So its eigenvalues of modulus 1 have no Jordan blocks, and

tr T^L = sum over |lambda| = 1 of (dim of the eigenspace) lambda^L + o(1). (9)

If |O_0 A| = |A|, then exp(i theta . M) A exp(-i theta . M) is equal to one fixed operator for almost all theta with g_0(theta) > 0, by the equality case of the Cauchy-Schwarz inequality. This set has positive measure and the expression is real-analytic in theta. So it is constant on R^3, and [M_a, A] = 0 for all a. The same holds for O_1^+.
So T A = lambda A with |lambda| = 1 holds if and only if [M_a, A] = 0, [M_a, W~ A W~^+] = 0 and U~ W~ A (U~ W~)^+ = lambda A. The exponentials of M drop out one after the other, and the conditions become

(a) [M_a, A] = 0, (b) [M_a, V' A V'^+] = 0, (c) V V' A (V V')^+ = lambda A.

**Reduction to K_0.** A direct computation on one bond gives, with s_3 = sigma_3/2,

V'^+ M_1 V' = cos(J'/2) M_1 + sin(J'/2) G_{23,1}, V M_1 V^+ = cos(J/2) M_1 - sin(J/2) G_{23,0}.

Here sin(J/2) and sin(J'/2) are not 0. By (a) and (b), A commutes with G_{23,1}. By (b) and (c), V V' A V'^+ V^+ = lambda A commutes with V M_1 V^+, so A commutes with G_{23,0}. By (a), A commutes with all SU(2) rotations of these operators, which span all traceless generators. So A is in K_0'.

**t not 3.** By Theorem B, A is in span D_t. V and V' are products of symmetric functions of the bonds, so they commute with D_t. So (c) gives lambda = 1. Conversely each element of span D_t satisfies (a), (b), (c) with lambda = 1. The eigenspace has dimension 2t, and (9) gives the limit 2t.

**t = 3.** Now A = D + q |psi><psi| with D in span D_3. The swap is S = (1 + sigma.sigma)/2 = (phase) exp(i pi/4 sigma.sigma), and sigma_3 sigma_3 = (sigma.sigma)/3 + (2 sigma_3 sigma_3 - sigma_1 sigma_1 - sigma_2 sigma_2)/3. So

V = (phase) exp(i (pi/4 + J/12) tau_0) exp(i J Delta_0/12),

where the factors commute, and the same holds for V' with J', tau_1, Delta_1. On psi, Delta_c = 0 and H_c = 4 N_c - 3, so tau_c psi = (12 N_c - 9) psi by (2). Every power of tau_c maps the kernel of Delta_c to itself. On this kernel, in the sector m = 3, H_c = 4 N_c - 3 holds again, so tau_c acts as 12 N_c - 9. Hence, up to phases,

V' psi ~ psi' with psi'(X) = exp(i (3 pi + J') N_1(X)) psi(X), V^+ psi ~ psi'' with psi''(X) = exp(-i (3 pi + J) N_0(X)) psi(X).

Condition (c) is V' A V'^+ = lambda V^+ A V, that is, D + q |psi'><psi'| = lambda (D + q |psi''><psi''|). On H_1 this is D = lambda D. So lambda = 1 or D = 0, and if D = 0 the trace gives lambda = 1. So lambda = 1 always.
If q is not 0, psi' is a multiple of psi''. At X = {0, 2, 4}, N_0 = N_1 = 0 and psi = 1, so the factor is 1. At X = {0, 1, 3}, N_0 = 1, N_1 = 0 and psi is not 0, so exp(i (3 pi + J)) = 1 and J = pi. At X = {1, 2, 4}, N_0 = 0, N_1 = 1 and psi is not 0, so J' = pi.
So for (J, J') not equal to (pi, pi) the solutions are exactly span D_3, and the limit is 6. For J = J' = pi, psi' = psi'' = psi. Then A = |psi><psi| satisfies (a) because psi is a singlet, and (b), (c) because V' psi and V psi are multiples of psi. The eigenspace has dimension 7. QED

**Where the source's reduction goes wrong.** The proof of Lemma 3 in arXiv:2012.12254 uses Eq. (145) for odd t. This identity is false as printed. `verify.py` checks this for t = 1 and t = 3 (claim 6). In Lemma 6 the sign for odd t is the same as for even t: A commutes with tau_c on even particle numbers only.
The sum S_1 + S_2 + S_3 + 3 used there (S_a the product of all sigma_a) is invertible for even t. For odd t it has a kernel, which contains the singlets. Lemma 8 closes this gap for t >= 5, and t = 3 is a true exception at J = J' = pi.

## 8. Remarks

1. K is generated by M_1, M_2 and the two sums of sigma_3 sigma_3 over the bonds of each type, because M_3 is a commutator and the rotations of Delta_c and tau_c come from the rotated sums. So these four operators already have the commutant span D_t.
   By the double commutant theorem K is the algebra of all operators that commute with D_t.
2. The exclusion of J = 0 or J' = 0 is needed. Then the layers do not couple all temporal sites (`verify.py`, control in claim 5).
3. Open: qudits (d > 2) with time reversal, higher moments of the form factor, singular disorder distributions, and the rate of convergence in L.
E
grep -n ";" out/proof.md | head; export OMP_NUM_THREADS=1; cd out; time timeout 500 /TOOLS/python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-120 check_output.txt

description:
Write the full proof and run the complete checker

timeout:
520000
````

### TOOL RESULT  2026-12-25T02:46:44

````
real	0m45.141s
user	0m43.567s
sys	0m1.527s
exit 0
CLAIM 1: PASS  commutant of the symmetrized pair sums = span D_t, dimension 2t. K V1 is everything for t=1..6, direct nu
CLAIM 2: PASS  every deduction of the arc induction replays on explicit vectors: sectors up to t for t=1..6, sectors up 
CLAIM 3: PASS  traceless pair sums alone: commutant is span D_t for t=1,2,4,5,6, and has dimension 7 at t=3 (direct null
CLAIM 4: PASS  signed conjugation lemma (all configurations t<=4, sector m=t at t=5), fermion identity (t=3,5), and t=3 
CLAIM 5: PASS  solution dimensions for (J,J') generic, (pi,generic), (generic,pi), (pi,pi): {1: [2, 2, 2, 2], 2: [4, 4, 
CLAIM 6: PASS  Eq. (145) of arXiv:2012.12254 fails as printed at t=1,3, and the corrected identity used here holds (prin
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-25T02:47:10

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a=s.index("The sum S_1 + S_2 + S_3 + 3 used there"); b=s.index("## 8. Remarks")
s=s[:a]+'''The source then uses the operators S_a, the product of all sigma_a for a = 1, 2, 3. For odd t it multiplies the commutators by S_a - 1, whose sum over a is invertible. With the correct sign the factor is S_a + 1 for every t.
The sum of the S_a + 1 over a is invertible for even t. For odd t it vanishes on all states with S_1 = S_2 = S_3 = -1, and these include the singlets. Lemma 8 closes this gap for odd t >= 5, and t = 3 is a true exception at J = J' = pi.

'''+s[b:]
open(p,'w').write(s)
E
mkdir -p dl/thesis; for u in "https://repozitorij.uni-lj.si/Iskanje.php?type=napredno&lang=eng&stl0=Avtor&niz0=Pavel+Kos" "https://export.arxiv.org/" ; do case $u in *arxiv*) ;; *) curl -s -m 30 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/thesis/list.html -w "%{http_code} %{size_download}\n" "$u";; esac; done
grep -v 'pgf\|lxSVG' /PAPERS/2012.12254.txt | grep -n "Thesis\|thesis" | head -3; python3 -c "import numpy;print(numpy.__version__)"; gcc --version | head -1

description:
Fix the wording and retry the thesis repository
````

### TOOL RESULT  2026-12-25T02:47:11

````
403 745
2.3.4
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL WebSearch  2026-12-25T02:47:11

````
query:
Pavel Kos doctoral thesis 2021 Ljubljana "Exact solutions of many-body quantum chaotic systems" spectral form factor dual-unitary time-reversal commutant dihedral

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T02:47:12

````
query:
2026 arXiv dual-unitary circuits spectral form factor "time-reversal" orthogonal ensemble proof "2t" commutant completed Bertini Kos Prosen conjecture solved

mode:
extended
````

### TOOL RESULT  2026-12-25T02:47:16

````
Web search results for query: "Pavel Kos doctoral thesis 2021 Ljubljana "Exact solutions of many-body quantum chaotic systems" spectral form factor dual-unitary time-reversal commutant dihedral"

Links: [{"title":"RUL - Exact solutions of many-body quantum chaotic systems","url":"https://repozitorij.uni-lj.si/IzpisGradiva.php?id=127701&lang=eng"},{"title":"RUL - iskanje","url":"https://repozitorij.uni-lj.si/Iskanje.php?type=napredno&lang=eng&stl0=Avtor&niz0=Pavel+Kos"},{"title":"Dr. Pavel Kos","url":"https://chaos.fmf.uni-lj.si/members/pavel-kos/"},{"title":"Pavel Kos on alphaXiv","url":"https://www.alphaxiv.org/@pavel-kos"},{"title":"Statistical Physics @ Trieste","url":"https://www.statphys.sissa.it/wordpress/?page_id=4482"},{"title":"Circuits of space and time quantum channels","url":"https://quantum-journal.org/papers/q-2023-05-24-1020/"},{"title":"Many-body quantum chaos in mixtures of multiple species","url":"https://arxiv.org/pdf/2310.06811"},{"title":"Toma%C5%BE Prosen","url":"https://en.wikipedia.org/wiki/Toma%C5%BE_Prosen"},{"title":"[2206.12155] Circuits of space and time quantum channels","url":"https://arxiv.org/abs/2206.12155"}]

The thesis exists and is in the University of Ljubljana repository, but the search results don't confirm the specific terms you listed (time-reversal, commutant, dihedral).

- **The thesis:** Pavel Kos's 2021 doctoral dissertation, *Exact solutions of many-body quantum chaotic systems*, was supervised by Tomaž Prosen. The repository lists it with keywords including spectral form factor, kicked Ising spin chains, Floquet systems and quantum circuits. It presents exact solutions for chaotic many-body quantum systems, focusing on kicked Ising spin chains and quantum circuits with the additional property of dual-unitarity.
- **Content as described in the abstract:** The work computes correlation functions in dual-unitary systems and classifies them by degree of ergodicity. It also characterises the dynamical complexity of these systems using local operator entanglement entropy. It computes correlation functions in dual-unitary systems and classifies them according to different degrees of ergodicity. It further characterises these chaotic systems by examining their dynamical complexity, captured by the local operator entanglement entropy.
- **Related papers:** Kos's thesis-period work includes the exact spectral form factor paper with Bertini and Prosen (PRL 2018), which provides an example of a quantum many-body system with no semiclassical limit where the emergence of RMT spectral correlations is proven exactly.
- **Not confirmed:** None of the results mention time-reversal symmetry, the commutant, or dihedral symmetry in connection with this thesis. If those details matter, the full text (about 3.95 MB) is linked from the repository record, and I'd need another search to check them.


````

### TOOL RESULT  2026-12-25T02:47:19

````
Web search results for query: "2026 arXiv dual-unitary circuits spectral form factor "time-reversal" orthogonal ensemble proof "2t" commutant completed Bertini Kos Prosen conjecture solved"

Links: [{"title":"arXiv:2012.12254v3 [math-ph] 16 Jul 2021 Noname manuscript No.","url":"https://arxiv.org/pdf/2012.12254"},{"title":"arXiv:2012.12254v3 [math-ph] 16 Jul 2021 Noname manuscript No. (will be","url":"https://arxiv.org/pdf/2012.12254v3"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://arxiv.org/html/2012.12254"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://www.researchgate.net/publication/347624458_Random_Matrix_Spectral_Form_Factor_of_Dual-Unitary_Quantum_Circuits"},{"title":"Eigenstate Correlations in Dual-Unitary Quantum","url":"https://quantum-journal.org/papers/q-2025-04-17-1709/pdf/"},{"title":"Eigenstate Correlations in Dual-Unitary Quantum Circuits: Partial Spectral Form Factor","url":"https://inspirehep.net/files/11b3255fa1a9312ec21e445584016001"},{"title":"[2012.12254] Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://arxiv.org/abs/2012.12254"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://link.springer.com/article/10.1007/s00220-021-04139-2"},{"title":"Exact Entanglement Dynamics Beyond Nearest-Neighbor Dual-Unitary Floquet Systems","url":"https://arxiv.org/pdf/2606.11311"}]

I found no 2026 arXiv paper that proves the time-reversal (orthogonal ensemble) case for dual-unitary circuits, and nothing confirming that the Bertini–Kos–Prosen conjecture has been solved. The search mostly returned the 2021 foundational work.

- **The 2021 result (arXiv:2012.12254, Commun. Math. Phys.):** It gives an explicit construction of the commutant for general dual-unitary qubit circuits and proves the spectral form factor matches the circular unitary ensemble prediction for all t, provided the local gates are not SWAP. The proof of Conjecture 1 follows the same ideas as that of Theorem 1 but is technically more involved and will be presented elsewhere. I did not find that follow-up in the results.
- **Time reversal:** The paper discusses time-reversal-invariant dynamics and the orthogonal-ensemble case, but I could not confirm that it proves the orthogonal case for dual-unitary circuits. A similar proof, for the special case of the time-reversal symmetric self-dual kicked Ising model, has been presented in the supplemental material of Ref. a related paper.
- **Recent 2026 work:** The results include a 2026 arXiv paper on entanglement dynamics beyond nearest-neighbor dual-unitary Floquet systems (arXiv:2606.11311). It is not about the orthogonal-ensemble SFF proof.

To pin down the 2026 status, search arXiv directly for the author names or for "dual-unitary orthogonal ensemble spectral form factor."


````

## ASSISTANT  2026-12-25T02:47:22

The repository still returns 403, so I won't push further. The deliverables will say plainly that the thesis wasn't read. Writing the remaining files now.

### TOOL CALL Bash  2026-12-25T02:47:52

````
command:
cd /WORK; NOW=$(date -u '+%Y-%m-%d %H:%M'); cat > out/README.md <<'E'
# The time-reversal commutant of dual-unitary circuits is the dihedral group algebra

**Answer to the question: yes.** On a ring of 2t temporal qubits, every matrix that commutes with the total Pauli magnetizations and the reflected-and-added
nearest-neighbour Pauli pair sums on both sublattices is a linear combination of the two-site shifts and their products with the reflection. The dimension is exactly 2t for every t >= 1.
This proves Conjecture 1 of Bertini, Kos and Prosen (arXiv:2012.12254, Eq. (79)).

**The form factor needs one correction.** The published reduction from the circuit to this commutant (Lemma 3 there) uses an identity for odd t, Eq. (145), that is false.
With a repaired proof, for all gate parameters J, J' in (0, pi] and all t >= 1, the limit of the averaged form factor is 2t, except at t = 3 with J = J' = pi, where it is 7.
So the circular orthogonal ensemble ramp holds in the generic case at all times, and Corollary 2 of the source fails at exactly one point.

## Claims

1. For every t >= 1 the commutant is the span of the 2t operators R^s Pi^{2k}, and its dimension is 2t (Theorem A).
2. The one-magnon space generates the whole Hilbert space under the algebra. The proof is an induction on arc length (Proposition 3).
3. If only the traceless pair sums are used, which is what the circuit conditions give directly, the commutant is the same for every t other than 3. At t = 3 it has dimension 7, with one extra projector on an explicit singlet (Theorem B).
4. The exclusion of further exceptions for odd t >= 5 follows from a sum over all pairings of the ring, which is a two-mode free-fermion equation. It forces t + 1 = 4 (Lemmas 5 and 8).
5. The large-L form factor limit is 2t for all t and all J, J' in (0, pi], except the value 7 at (t, J, J') = (3, pi, pi) (Theorem C).
6. Eq. (145) of arXiv:2012.12254 fails as printed at t = 1 and t = 3, and the corrected identity holds there.

## Files and reproduction

- `proof.md`: complete proof of all statements.
- `verify.py`: run `python3 -I verify.py` (numpy only, about 1 minute on one core). It prints one line per claim and exits 0 only if all pass. It works with integers or modulo a prime and has negative controls in claims 1, 3 and 5. Saved output: `check_output.txt`.
  The checks are for small t (up to 6 or 7). The statements for all t rest on the proof.
- `src/simulate_circuit.py`: Monte Carlo of the real circuit on 2L = 2 to 8 qubits against tr T^L. Output in `runs/simulate_circuit.txt`. This is numerical evidence, not part of the proof.

## Closest earlier results

- arXiv:2012.12254: Theorem 3.1 (no time reversal, dimension t), Lemma 3 (reduction with time reversal), Lemma 4 (independence, so dimension at least 2t), Conjecture 1 (stated without proof).
- arXiv:1805.00931: dihedral commutant for the self-dual kicked Ising model at odd times.
- New here: the proof of Conjecture 1 for all t, the repaired reduction, and the exceptional point with the value 7.

## What stays open

Time-reversal-symmetric qudit circuits (d > 2), higher moments, singular disorder distributions, and the speed of convergence in L.
The space-transfer formula K_T(t, L) = tr T^L is taken from the source. It agrees with the circuit simulation.

The authors announced a proof of the conjecture in 2020. None was found. The 2021 doctoral thesis of P. Kos could not be opened (the repository returned error 403), so it was not checked.
E
cat >> out/sources.md <<'E'

## Opened again for the final proof
- https://arxiv.org/abs/2012.12254: Eqs. (2)-(15), (34)-(44), (51)-(81), the proofs of Lemmas 1 to 4 (Secs. 4.1, 4.2, 4.5, 4.6) and Sec. 5.3. Used: the space-transfer formula, Eqs. (70)-(72) and (139). Eq. (145) was found to be false as printed.
- https://arxiv.org/abs/1805.00931: main text around Eqs. (24)-(26) and supplement Sec. III. Odd-time theorem, extra singlet projector at even times for the kicked Ising model.
- https://arxiv.org/abs/2505.11489: "The proof that dim M'_T = 2t, however, is still missing in generic dual-unitary circuits." (formula transcribed)
- https://arxiv.org/abs/2601.22375: Sec. 3.2.1, remark 1 after Eq. (3.48): "The third step, however, is still open."
- Not opened: P. Kos, doctoral thesis, University of Ljubljana 2021, https://repozitorij.uni-lj.si/IzpisGradiva.php?id=127701&lang=eng (seen in search results only, the repository returned error 403).
E
cat >> out/log.md <<E
- 2026-12-25 02:21 UTC: Public issue search: 0 issues on this problem. Checked the proof sketch for all t by hand. One slip corrected (which cyclic pattern the hopping step reaches).
- 2026-12-25 02:30 UTC: Solved the circuit conditions directly at t = 3. Found 7 solutions, not 6, at J = J' = pi. The published reduction (Lemma 3 of arXiv:2012.12254) fails there. The cause is Eq. (145) for odd t.
- 2026-12-25 02:33 UTC: Computed the space of exceptional singlets for t = 1 to 9. Apart from t = 1, where the singlet is already covered by the dihedral span, it is nonzero only at t = 3.
- 2026-12-25 02:38 UTC: Dead end: the arc induction in the half-filled sector with the traceless sums only becomes circular. Replaced by the fermion argument, which excludes all odd t >= 5.
- 2026-12-25 02:45 UTC: Monte Carlo of the circuit agrees with the transfer matrix for t = 1 to 3 and L = 1 to 4 at three parameter points.
- $NOW UTC: Checker passes all six claims. Proof written in full and reread step by step. Repeated the web search (papers, personal pages, Zenodo). No proof of the conjecture and no correction of the paper was found. The thesis repository still returns error 403.
E
python3 -I - <<'E'
import json
d=dict([setup field],claim="full solution",
title="Yes: commutant is the dihedral span, dimension 2t for all t. Form factor 2t except 7 at t=3, J=J'=pi",
open_part="The open third step for time-reversal-symmetric dual-unitary circuits: whether every matrix commuting with the total magnetizations and the reflected pair sums is a combination of two-site shifts and their products with the reflection (Conjecture 1 of arXiv:2012.12254).",
builds_on="None",
result="For every $t \\ge 1$, the commutant of the total Pauli magnetizations and the reflection-symmetrized nearest-neighbour Pauli sums on the ring of $2t$ qubits is exactly the span of the two-site shifts and their products with the reflection. Its dimension is $2t$, with no exceptional size. This proves Conjecture 1 of Bertini, Kos and Prosen (2012.12254). The published reduction from the circuit to this commutant (Lemma 3 there) uses Eq. (145) for odd $t$, which is false as printed. A repaired reduction is proved. For all gate parameters $J, J'$ in $(0, \\pi]$ and all $t \\ge 1$ the averaged form factor tends to $2t$ as $L \\to \\infty$, with exactly one exception: at $t = 3$ and $J = J' = \\pi$ the limit is 7. The extra solution there is the projector on an explicit six-spin singlet with amplitudes $\\pm 1$ on 20 configurations. So the circular orthogonal ensemble ramp holds in the generic case at all times, and Corollary 2 of the source needs this one correction.",
checker_note="verify.py checks six claims exactly (integers or ranks modulo a prime) for small t: commutant dimensions, a replay of the induction, the conjugation and fermion identities, the exceptional singlet and the solution counts for J and J'. The statements for all t rest on the written proof, and a separate Monte Carlo of the circuit agrees with the transfer matrix for t up to 3.",
sources=[
"B. Bertini, P. Kos, T. Prosen, Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits, arXiv:2012.12254, https://arxiv.org/abs/2012.12254, definitions, space-transfer formula, Lemmas 1 to 4, Conjecture 1, Corollary 2, Eq. (145)",
"B. Bertini, P. Kos, T. Prosen, arXiv:1805.00931, https://arxiv.org/abs/1805.00931, kicked Ising commutant at odd times and extra operators at even times",
"B. Bertini, lecture notes, arXiv:2601.22375, https://arxiv.org/abs/2601.22375, Sec. 3.2.1, remark that the third step is still open",
"B. Bertini, P. W. Claeys, T. Prosen, review, arXiv:2505.11489, https://arxiv.org/abs/2505.11489, statement that the proof of dimension 2t is still missing",
"arXiv:2508.19075, https://arxiv.org/abs/2508.19075, global control of the open qubit chain, graph version only conjectured",
"arXiv:2604.18699, https://arxiv.org/abs/2604.18699, counterexamples to that graph conjecture"],
software="Python 3.12.9, numpy 2.3.4",
notes=[
"Method: restrict to one magnon, then show by induction on arc length that the one-magnon space generates everything. For the traceless sums, a sum over all pairings of the ring gives a two-mode fermion equation that forces t = 3.",
"Hypotheses for the form factor: qubits, gates of the form of Eq. (80) with J, J' in (0, pi], on-site rotations with L^1 densities, and L to infinity first.",
"The space-transfer formula K_T = tr T^L is taken from the source. The rest of the reduction is proved again.",
"Closest earlier result: 2012.12254 proves the case without time reversal and states this one without proof. 1805.00931 proves the kicked Ising case at odd times.",
"New: the proof for all t, the repaired reduction, the exceptional point with the value 7.",
"Open: qudits with d > 2, higher moments, singular disorder, convergence rate in L.",
"Not checked: the 2021 doctoral thesis of P. Kos (Ljubljana), because the repository returned error 403."],
[setup field])
assert len(d['title'])<=110, len(d['title'])
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
grep -n "Claeys\|^Authors\|author" /PAPERS/2505.11489.txt | head -3 | cut -c1-200
grep -n ";" out/README.md out/proof.md out/log.md out/sources.md out/summary.json out/check_output.txt | head; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|notes\.md" out | head; ls -laR out | tail -20; rm -rf out/__pycache__
python3 -I ../..//TOOLS/list_issues.py PC-3648; sed -n '215,232p' out/proof.md | cut -c1-300

description:
Write README, sources, log and summary.json, then lint the folder and recheck issues
````

### TOOL RESULT  2026-12-25T02:47:53

````
17:Pieter W. Claeys
6732:The presence of a set of local conserved charges scaling super-extensively has led some authors to refer to nonergodic dual-unitary circuits as superintegrable , see, e.g., [ 115 , 116 ] . Import
21930:The authors deeply acknowledge collaborations and fruitful discussions on the topics of the review with many colleagues, where special mention and thanks go to Pavel Kos, Austen Lamacraft, and L
grep: out/__pycache__/verify.cpython-312.pyc: binary file matches
drwxrwxr-x 2 user user  4096 Dec 25 02:28 src
-rw-rw-r-- 1 user user 20524 Dec 25 02:45 verify.py

out/__pycache__:
total 56
drwxrwxr-x 2 user user  4096 Dec 25 02:43 .
drwxrwxr-x 5 user user  4096 Dec 25 02:47 ..
-rw-rw-r-- 1 user user 46171 Dec 25 02:43 verify.cpython-312.pyc

out/runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 25 02:28 .
drwxrwxr-x 5 user user 4096 Dec 25 02:47 ..
-rw-rw-r-- 1 user user 2531 Dec 25 02:39 simulate_circuit.txt

out/src:
total 12
drwxrwxr-x 2 user user 4096 Dec 25 02:28 .
drwxrwxr-x 5 user user 4096 Dec 25 02:47 ..
-rw-rw-r-- 1 user user 2935 Dec 25 02:38 simulate_circuit.py
0 issue(s) name PC-3648
*Sum over k.* In E_0^(k) an even site e is paired with e + d, where d = 2k+1 for k even (then i-k is even) and d = -(2k+1) for k odd (then i+1+k is even). These t numbers are 1, -3, 5, -7, .... They are the numbers 1+4u for t consecutive integers u.
Since t is odd, they are different modulo 2t, so they represent each odd residue once. So each pair (e, o) of an even and an odd site occurs for exactly one k. Let N_e and N_o be the numbers of particles on even and odd sites. Then the N_0^(k)(X) add up to N_e N_o, and

(sum over k of H_0^(k)) psi = (4 N_e N_o - t^2) psi = -(N_e - N_o)^2 psi, (6)

because N_e + N_o = t.

*Fermions.* Let c_j |X> = (-1)^{number of occupied sites below j} |X - j> for j in X, and 0 otherwise. The c_j and their adjoints satisfy the canonical anticommutation relations. For u in X and v not in X, c_v^+ c_u |X> = (-1)^q |X - u + v>, where q is the number of occupied sites strictly between u
In Lemma 5 the sign counts the occupied sites of one of the two arcs between u and v. Both arcs together contain m - 1 = t - 1 particles besides the hopping one, an even number. So both arcs give the same sign, and the sum of the H_0^(k) on H_t is the sum over all even e and odd o of c_e^+ c_o + c_o
Let a = t^{-1/2} sum over even e of c_e, and b = t^{-1/2} sum over odd o of c_o. With T = a^+ b + b^+ a and 𝒟 = N_e - N_o, equation (6) reads

𝒟^2 psi = -t T psi. (7)

*Solution.* Complete a to an orthonormal set of t modes on the even sites and b to one on the odd sites. N_e and N_o are the sums of the mode numbers. So nu = a^+ a + b^+ b and delta = 𝒟 - (a^+ a - b^+ b) commute with T and 𝒟, and (7) can be solved for fixed nu and delta. 𝒟 is odd on H_t, s
For nu = 0 or 2, T = 0, and (7) gives 𝒟^2 psi = 0, so this part of psi vanishes. For nu = 1 write the part as a^+ x + b^+ x', where x and x' contain neither mode. 𝒟 is delta + 1 on the first term and delta - 1 on the second, so delta is even. T exchanges the two modes: T(a^+ x + b^+ x') = a^+ 

(delta + 1)^2 x = -t x', (delta - 1)^2 x' = -t x, hence (delta^2 - 1)^2 = t^2. (8)
````

## ASSISTANT  2026-12-25T02:48:01

Two housekeeping points: some log times were my estimates, so I'm replacing them with the real file timestamps. I'm also adding the script behind the t ≤ 9 singlet scan, since the log cites it.

### TOOL CALL Bash  2026-12-25T02:48:08

````
command:
cd /WORK; for f in runs/lemma3.log runs/zdim.log notes.md out/runs/simulate_circuit.txt out/check_output.txt out/proof.md; do date -u -r $f "+%Y-%m-%d %H:%M $f"; done
cp scripts/zdim.py out/src/singlet_scan.py; cp runs/zdim.log out/runs/singlet_scan.txt; cp scripts/lemma3test.py out/src/direct_conditions.py; cp runs/lemma3.log out/runs/direct_conditions.txt
sed -i '1s/.*/# Lowest eigenvalues of the positive operator whose kernel is the space of exceptional singlets, on the ring of 2t sites (floating point). usage: singlet_scan.py t1 t2 .../' out/src/singlet_scan.py
L=$(date -u -r runs/lemma3.log '+%H:%M'); Z=$(date -u -r runs/zdim.log '+%H:%M'); S=$(date -u -r out/runs/simulate_circuit.txt '+%H:%M')
sed -i "s/12-25 02:30 UTC: Solved/12-25 $L UTC: Solved/; s/12-25 02:33 UTC: Computed/12-25 $Z UTC: Computed/; s/12-25 02:45 UTC: Monte/12-25 $S UTC: Monte/; s/12-25 02:38 UTC: Dead end/12-25 $Z UTC: Dead end/" out/log.md
python3 -I - <<'E'
p='out/README.md'; s=open(p).read()
s=s.replace("This is numerical evidence, not part of the proof.\n","This is numerical evidence, not part of the proof.\n- `src/direct_conditions.py` and `src/singlet_scan.py`: floating-point exploration (solutions of the circuit conditions for t = 1 to 3, exceptional singlets for t = 1 to 9). Outputs in `runs/`. Also evidence only.\n")
open(p,'w').write(s)
E
tail -8 out/log.md | cut -c1-140
export OMP_NUM_THREADS=1; mkdir -p /tmp/pc3648_final && cp out/verify.py /tmp/pc3648_final/ && cd /tmp/pc3648_final && /TOOLS/python3 -I verify.py > o.txt; echo "exit $?"; cp o.txt /WORK/out/check_output.txt; tail -1 o.txt
cd /WORK; python3 -I -c "import json;d=json.load(open('out/summary.json'));print(d['setup field'],len(d['title']))"; ls out out/src out/runs; echo "- DONE: all deliverables written" >> notes.md; date -u

description:
Correct log times, add exploration scripts, and run the final check from a clean copy

timeout:
200000
````

### TOOL RESULT  2026-12-25T02:48:54

````
2026-12-25 02:24 runs/lemma3.log
2026-12-25 02:25 runs/zdim.log
2026-12-25 02:45 notes.md
2026-12-25 02:39 out/runs/simulate_circuit.txt
2026-12-25 02:46 out/check_output.txt
2026-12-25 02:47 out/proof.md
- 2026-12-24 23:43 UTC: Checked the global-control literature. The open chain is proved in arXiv:2508.19075. The graph version is a conjectu
- 2026-12-24 23:43 UTC: Dead end: the 2021 dissertation of Pavel Kos is listed in the Ljubljana repository, which returned error 403. It was
- 2026-12-25 02:21 UTC: Public issue search: 0 issues on this problem. Checked the proof sketch for all t by hand. One slip corrected (which
- 2026-12-25 02:24 UTC: Solved the circuit conditions directly at t = 3. Found 7 solutions, not 6, at J = J' = pi. The published reduction (
- 2026-12-25 02:25 UTC: Computed the space of exceptional singlets for t = 1 to 9. Apart from t = 1, where the singlet is already covered by
- 2026-12-25 02:25 UTC: Dead end: the arc induction in the half-filled sector with the traceless sums only becomes circular. Replaced by the
- 2026-12-25 02:39 UTC: Monte Carlo of the circuit agrees with the transfer matrix for t = 1 to 3 and L = 1 to 4 at three parameter points.
- 2026-12-25 02:47 UTC: Checker passes all six claims. Proof written in full and reread step by step. Repeated the web search (papers, perso
exit 0
ALL CLAIMS PASS
[setup value] 100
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
direct_conditions.txt
simulate_circuit.txt
singlet_scan.txt

out/src:
direct_conditions.py
simulate_circuit.py
singlet_scan.py
Fri Dec 25 02:48:54 UTC 2026
````

## ASSISTANT  2026-12-25T02:48:55

Done.

## USER  2026-12-25T03:01:51

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T03:01:55

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 16000 notes_review.md

description:
Read the reviewer's report
````

### TOOL RESULT  2026-12-25T03:01:56

````
Fri Dec 25 03:01:56 UTC 2026
.:
total 120
drwxrwxr-x   7 user user  4096 Dec 25 03:01 .
drwxrwxr-x 521 user user 20480 Dec 25 03:01 ..
-rw-rw-r--   1 user user  7195 Dec 24 22:29 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 25 02:47 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
-rw-rw-r--   1 user user  3467 Dec 25 02:48 notes.md
drwxrwxr-x   4 user user  4096 Dec 25 02:48 out
-rw-rw-r--   1 user user  4423 Dec 24 22:29 notes_plan.md
-rw-rw-r--   1 user user  7375 Dec 24 23:43 notes_literature.md
-rw-rw-r--   1 user user  8903 Dec 25 03:01 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 25 02:25 runs
drwxrwxr-x   2 user user  4096 Dec 25 02:39 scripts

out:
total 92
drwxrwxr-x 4 user user  4096 Dec 25 02:48 .
drwxrwxr-x 7 user user  4096 Dec 25 03:01 ..
-rw-rw-r-- 1 user user  3643 Dec 25 02:48 README.md
-rw-rw-r-- 1 user user  1192 Dec 25 02:48 check_output.txt
-rw-rw-r-- 1 user user  2540 Dec 25 02:48 log.md
-rw-rw-r-- 1 user user 29755 Dec 25 02:47 proof.md
-rw-rw-r-- 1 user user  3863 Dec 25 02:47 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 02:48 runs
-rw-rw-r-- 1 user user  2783 Dec 25 02:47 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 02:48 src
-rw-rw-r-- 1 user user 20524 Dec 25 02:45 verify.py
  68 1637 8903 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2012.12254 (Bertini, Kos, Prosen), Sec. 3.2: Conjecture 1 stated "without proof", with Lemma 4 giving dimension at least 2t. The nearest proved result is the dihedral commutant for the self-dual kicked Ising model at odd t (arXiv:1805.00931, supplement).
[setup line removed]

# Review report on the submission for PC-3648

## Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Are all matrices commuting with these generators linear combinations of two-site cyclic shifts and their products with reflection?" | settled, yes, for every t >= 1 | Theorem A (proof Secs. 1 to 3) |
| "That would give the dimension 2t" | settled, exactly 2t, no exceptional size | Theorem A with Lemma 2 (independence on the one-particle space) |
| "and the circular orthogonal ensemble ramp in the generic case" | settled, and sharpened | Theorem C: limit 2t for all J, J' in (0, pi] and all t, except the single point (t, J, J') = (3, pi, pi), where the limit is 7 |

Nothing was narrowed. The generators are those of Eq. (77) of arXiv:2012.12254, with all a, b in {1,2,3} and both sublattices. The range is all t >= 1, not large t. No hypothesis was added to the commutant statement.
The form factor statement uses the space-transfer formula of the source, Eqs. (70) to (72), without proof. The problem statement takes this reduction as given, so this is not a narrowing. The submission says so openly.
The exceptional point J = J' = pi is not generic, so the ramp "in the generic case" holds as asked. "Full solution" is the right claim type.

## What I checked and how

All numbers below come from my own code in `ref/` (raw Pauli matrices, floating point, written from the stated formulas), not from the submission's checker.

1. Statement. I read Sec. 3.2 of arXiv:2012.12254 in the paper cache (Lemma 3, Eq. (77), Conjecture 1, Lemma 4, Corollary 2, and J in [0, pi] at Eq. (53)). The submission proves the conje
[... 6855 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T03:01:57

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-3648 | head; tail -30 notes.md | cut -c1-300

description:
Recheck public issues and my notes
````

### TOOL RESULT  2026-12-25T03:01:57

````
0 issue(s) name PC-3648
# Notes PC-3648
- 02:40 Checked steps 1-7 of the commutant proof by hand: OK for all t. One fix: step 4 target z contains 1011 cyclically (z=(0,1,1,..,1)), relation uses y=(0,z3..zr), c=1.
- KEY: source Lemma 3 is FALSE at t=3, J=J'=pi (7 solutions). scripts/lemma3test.py, runs/lemma3.log.
  Let K0 = alg(M_a, traceless symmetric pair sums G0_{ab,iota}). tau_iota=sum(XX+YY+ZZ) on bonds. Paper's step (145),(148) wrong for odd t.
  E_iota := H_iota-4N_iota (mod functions of M_3) in K0. B_iota=(-1)^{N_iota}U(pi_iota) in K0. Conjugating E by alternating word of length t-1 gives
  (-1)^{m-1}H-4N, so A in K0' commutes with tau_iota on m even, all sectors except total singlets when t odd.
  Claim: K0' = D_t span + End(Z), Z={singlets killed by E_0,E_1}, dim 2t+z^2. z=0 for t even. z_3=1.
  V=exp(iJ..)S.. acts on Z via exp(i(J+pi) j), j=(#triplet bonds)/3. So extra solution only at J=J'=pi (for z=1).
  TODO: z_5, z_7, z_9 numerically, prove z_t=0 for odd t>=7.
- 03:00 numerics runs/zdim.log: z_3=1, z_t=0 for t=2,4..9 (t=1: singlet is in V1, no extra).
## Full theorem (target of write-up)
 A: K'=span D_t, dim 2t, all t. B: K0'=span D_t for t!=3, dim 7 for t=3 (extra |psi><psi|). C: lim K_T=2t for all t, J,J' in (0,pi], except (3,pi,pi) -> 7.
 So source Lemma 3 and Corollary 2 fail exactly at that point (their eqs (145),(148) for odd t wrong).
## Proof of B
 (i) B_iota:=(-1)^{N_iota}U(pi_iota) in K0 (up to fn of M_3): from exp(i pi/4 (M11-M22)_iota)*F. Conj of H_i-4N_i by alternating word length t-1 -> (-1)^{m-1}H-4N of
   bond type i (t even) or other (t odd). So C=[A,tau_iota]=0 on m even. C commutes with SU(2). t even: every multiplet has m=t. t odd: every S>=1 multiplet has m=t-1. So C lives on singlets for t odd only.
 (ii) t odd>=3: subtract D_t part on V1. ker A' is K0-inv, and N,H-inv in sectors m!=t. Arc proof in sectors m<=t-1 (t>=5 ok. t=3: E_i from S+ v directly, l=5 {i,i+4}=E_{i+4}).
   Then A' lives on singlets, image in Z={singlets killed by all G0}.
 (iii) Z=0 for odd t>=5: on psi in Z: H_iota psi=(4N_iota-t)psi. Conj by words of B: for every odd r mod 2t, pairing e<->r-e: H~_r psi=(4N_r-t)psi with hop sign
   (-1)^{occupied strictly between} (JW fermions, m=t odd so periodic). Sum over r: t(a^+b+b^+a)psi=-(N_e-N_o)^2 psi, a,b zero modes on even/odd sites.
   => psi in n_a+n_b=1, delta=N'_e-N'_o even, (delta^2-1)^2=t^2 => t+1=delta^2. Singlet: distribution of N_e-N_o is nonincreasing in |.| so +-1 in support => |delta|=2 => t=3.
   t=3: z<=1 by F symmetry (F psi=(-1)^t psi), explicit psi.
 (iv) V,V' on Z: phase*exp(i(J+pi)N_iota). psi eigenvector of VV' iff exp(i(th' N_1+th N_0)) const on supp psi iff J=J'=pi.
- 03:25 circuit MC = tr T^L confirmed (out/src/simulate_circuit.py, out/runs/simulate_circuit.txt). words.py: conj lemma exact t<=4.
- Proof finalised: arc Prop with M=t (for K) or M=t-1 (K0, t odd): need M>=3 or t<=3; for t<=3 get E_i from S+ v directly. No flip needed inside arc proof.
- pairings from iota=0 words k=0..t-1: even site e <-> e+d, d=(-1)^k(2k+1), all odd residues once for t odd.
- t=3 psi: psi(024)=1, two evens+one odd: +1 for blocks {i,i+1,i+2}, -1 otherwise; psi(complement)=-psi. V'psi vs V^dag psi: supp X={0,1,3}: N0=1,N1=0 -> J=pi; {1,2,4} -> J'=pi.
- NEXT: write out/proof.md, out/verify.py, README, summary.json, log, sources; final searches.
- 03:50 verify.py passes all 6 claims. Writing out/proof.md, then README, summary.json, sources, log.
- DONE: all deliverables written
````

### TOOL CALL Bash  2026-12-25T03:02:39

````
command:
cd /WORK; python3 -I ../..//TOOLS/read_paper.py 2012.12254 | head -25 | cut -c1-600; grep -n -i "comment\|extended version\|journal version\|v3" /PAPERS/2012.12254.txt | grep -v pgf | head | cut -c1-300; grep -n -i "published\|the source\b" out/README.md out/summary.json out/log.md out/sources.md out/proof.md | cut -c1-170

description:
Look for version comments and list affected wording
````

### TOOL RESULT  2026-12-25T03:02:39

````
cache file: /PAPERS/2012.12254.txt (7252 lines)
# Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits

arXiv:2012.12254 (fetched 2026-12-24)

## Abstract

We investigate a class of brickwork-like quantum circuits on chains of $d-$level systems (qudits) that share the so-called `dual unitarity' property. Namely, these systems generate unitary dynamics not only when propagating in the time direction, but also when propagating in the space direction. We consider space-time homogeneous (Floquet) circuits and perturb them with a quenched single-site disorder, i.e. by applying independent single site random unitaries drawn from arbitrary non-singular distribution over ${\rm SU}(d)$, e.g. one concentrated around the identity, after each layer of the ci

Full text source: arxiv html

section headings:
   13: # Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits
   35: ###### Abstract
   39: ###### Keywords:
   42: ## 1 Introduction: Quantum chaos conjecture and many-body systems
   57: ## 2 Basic concepts
   59: ### 2.1 Floquet quantum circuits
  890: ### 2.2 Our Setting
 1385: ### 2.3 Spectral form factor
 1417: ### 2.4 Spectral form factor for random unitary matrices
 1447: ### 2.5 Spectral form factor of Floquet quantum circuits
 4662: ### 2.6 Local disorder averaging
 4678: ### 2.7 Space-time duality
 5817: ### 2.8 Relevant limits
out/README.md:7:**The form factor needs one correction.** The published reduction from the circuit to this commutant (Lemma 3 there) uses an identity for odd t, Eq. (145)
out/README.md:9:So the circular orthogonal ensemble ramp holds in the generic case at all times, and Corollary 2 of the source fails at exactly one point.
out/README.md:37:The space-transfer formula K_T(t, L) = tr T^L is taken from the source. It agrees with the circuit simulation.
out/summary.json:7: "result": "For every $t \\ge 1$, the commutant of the total Pauli magnetizations and the reflection-symmetrized nearest-neighbour Pauli sums on the rin
out/summary.json:21:  "The space-transfer formula K_T = tr T^L is taken from the source. The rest of the reduction is proved again.",
out/log.md:12:- 2026-12-25 02:24 UTC: Solved the circuit conditions directly at t = 3. Found 7 solutions, not 6, at J = J' = pi. The published reduction (Lemma 3 of arXiv
out/proof.md:29:with J, J' in [0, pi]. This is Eq. (80) of the source. Let K_T(t, L) = E |tr F^t|^2.
out/proof.md:33:So Corollary 2 of the source holds at every point of its parameter range except this one. Its Lemma 3 fails at the same point (Section 7).
out/proof.md:254:**Transfer matrix.** By the source, Eqs. (70)-(72), K_T(t, L) = tr T^L, where T acts on End((C^2)^{tensor 2t}) as T = Ad(U~) O_1^+ Ad(W~) O_0. Here Ad(X)
out/proof.md:255:U~ = (phase) exp(i alpha . M) V exp(i beta . M) and W~ = (phase) exp(i gamma . M) V' exp(i delta . M), where V is the product of S exp(i J s_3 x s_3) ove
out/proof.md:286:**Where the source's reduction goes wrong.** The proof of Lemma 3 in arXiv:2012.12254 uses Eq. (145) for odd t. This identity is false as printed. `verif
out/proof.md:287:The source then uses the operators S_a, the product of all sigma_a for a = 1, 2, 3. For odd t it multiplies the commutators by S_a - 1, whose sum over a
````

### TOOL CALL WebFetch  2026-12-25T03:02:40

````
url:
https://link.springer.com/article/10.1007/s00220-021-04139-2

prompt:
Does the journal article contain a section on time-reversal symmetric circuits, a Lemma 3, a Corollary 2, a Conjecture 1 and a formula lim K_T(t,L)=2t? List section headings, numbered lemmas, corollaries, conjectures, and quote any sentence on time reversal. Is there an erratum or correction?
````

### TOOL RESULT  2026-12-25T03:02:41

````
The server returned HTTP 503 Service Unavailable.
Retry-After: 0

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL WebSearch  2026-12-25T03:02:41

````
query:
arXiv 2012.12254 comments "extended version" conjectures not in journal version "Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits" v3

mode:
extended
````

### TOOL CALL WebFetch  2026-12-25T03:02:42

````
url:
https://repozitorij.uni-lj.si/IzpisGradiva.php?id=127701&lang=eng

prompt:
Return the abstract, keywords and any table of contents of this doctoral thesis. Does it mention time-reversal symmetric dual-unitary circuits or the commutant?
````

### TOOL RESULT  2026-12-25T03:02:43

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL RESULT  2026-12-25T03:02:47

````
Web search results for query: "arXiv 2012.12254 comments "extended version" conjectures not in journal version "Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits" v3"

Links: [{"title":"[2012.12254] Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://arxiv.org/abs/2012.12254"},{"title":"arXiv:2012.12254v3 [math-ph] 16 Jul 2021 Noname manuscript No. (will be","url":"https://arxiv.org/pdf/2012.12254v3"},{"title":"arXiv:2012.12254v3 [math-ph] 16 Jul 2021 Noname manuscript No.","url":"https://arxiv.org/pdf/2012.12254"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://arxiv.org/html/2012.12254"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits","url":"https://www.researchgate.net/publication/347624458_Random_Matrix_Spectral_Form_Factor_of_Dual-Unitary_Quantum_Circuits"},{"title":"Dr. Pavel Kos","url":"https://chaos.fmf.uni-lj.si/members/pavel-kos/"},{"title":"Entanglement Barriers in Dual-Unitary Circuits","url":"https://arxiv.org/pdf/2103.12794"},{"title":"Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits - INSPIRE","url":"https://inspirehep.net/literature/1837817"},{"title":"Spectral form factor in chaotic, localized, and integrable open quantum many-body systems","url":"https://arxiv.org/pdf/2405.01641"},{"title":"Exact Entanglement Dynamics Beyond Nearest-Neighbor Dual-Unitary Floquet Systems","url":"https://arxiv.org/pdf/2606.11311"}]

The search confirmed the paper and its versions, but it did not turn up any comment that says which conjectures appear only in the extended version.

- **Identity:** arXiv:2012.12254 is "Random Matrix Spectral Form Factor of Dual-Unitary Quantum Circuits" by Bertini, Kos, and Prosen, listed under math-ph. The v3 record is dated 16 Jul 2021. The abstract page cites the version as arXiv:2012.12254v3.
- **Journal version:** INSPIRE lists the journal DOI as 10.1007/s00220-021-04139-2. A later paper's reference list gives the publication as Commun. Math. Phys. 387, 597–620 (2021). That reference gives the Commun. Math. Phys. citation with the arXiv number 2012.12254.
- **Content:** The abstract says the work proves the spectral form factor matches the circular unitary ensemble prediction for all t, for qubit dual-unitary circuits and some higher-d extensions. It also says the authors discuss and partly prove possible extensions to weaker forms of disorder averaging, to time-reversal-symmetric circuits, and to higher moments of the spectral form factor. Those partly proved extensions are the likeliest place for conjectures to sit, but I could not confirm that from the results.
- **Gap:** The v3 PDF text in the results shows section headings and lemmas, but no changelog, author comment, or statement distinguishing the arXiv extended version from the journal version. To answer your specific question, you would need to read the v3 PDF's first page or the journal version directly and compare the conjecture statements.


````

### TOOL CALL Bash  2026-12-25T03:03:29

````
command:
cd /WORK; cat >> notes.md <<'E'
- 03:05 REVISION for the review: (1) attribute errors to arXiv v3 only (journal page 503) (3) t=5 in claim 6 (4) raw Pauli test in claim 1 (5,6) say what is evidence, add weight-argument check in claim 4
  (7) prove K_T=tr T^L as Lemma 10 (column weight u_{p,q} on every time segment), exact check in claim 5.
E
python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
def sub(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a); s=s.replace(a,b)
# ---- claim 1: raw Pauli sums
sub("# ---------- claim 1 ----------\n",'''# ---------- claim 1 ----------
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]    # occupied = up
def raw_sums(t):
    """M_a and G_{ab,c} as matrices with exact Gaussian integer entries.  Basis index: site 0 is the leading tensor factor, up = 0."""
    n = 2*t
    def prod(ops):
        M = np.eye(1, dtype=complex)
        for k in range(n):
            f = np.eye(2, dtype=complex)
            for i, a in ops:
                if i == k: f = f @ SIG[a]
            M = np.kron(M, f)
        return M
    Ma = [sum(prod([(i, a)]) for i in range(n)) for a in range(3)]
    G = {(a, b, c): sum(prod([(i, a), ((i+1) % n, b)]) + prod([(i, b), ((i+1) % n, a)]) for i in range(c, n, 2))
         for a in range(3) for b in range(a, 3) for c in (0, 1)}
    return Ma, G
def raw_check(t):
    """identities of Lemma 1 between the raw Pauli sums and S+-, Q_c, H_c, N_c, entry by entry"""
    n = 2*t; N = 1 << n; Ma, G = raw_sums(t)
    idx = lambda X: sum((0 if X >> i & 1 else 1) << (n-1-i) for i in range(n))
    def mat(op):
        M = np.zeros((N, N), dtype=complex)
        for X in range(N):
            for Y, c in act(n, op, X): M[idx(Y), idx(X)] += c
        return M
    m = np.zeros((N, N), dtype=complex); one = np.eye(N)
    for X in range(N): m[idx(X), idx(X)] = pc(X)
    eq = np.array_equal
    ok = eq(Ma[0] + 1j*Ma[1], 2*mat('+')) and eq(Ma[0] - 1j*Ma[1], 2*mat('-')) and eq(Ma[2], 2*m - 2*t*one)
    for c in (0, 1):
        H, Nc = mat(f'H{c}'), mat(f'N{c}'); g = lambda a, b: G[min(a, b), max(a, b), c]
        ok &= eq(g(0, 0) + g(1, 1), 4*H) and eq(g(2, 2), 2*(4*Nc - 2*m + t*one)) and eq(4*mat(f'Q{c}'), 2*mat('+') + g(2, 0) + 1j*g(2, 1))
        ok &= eq(2*g(2, 2) - g(0, 0) - g(1, 1), 2*(8*Nc - 4*m + 2*t*one - 2*H))
    return ok
def raw_nullity(t):
    """dim of the commutant of the raw Pauli sums in all 4^(2t) matrix entries, i mapped to a square root of -1 modulo P"""
    Ma, G = raw_sums(t); N = 4**t; im = root_minus_one(); sp = Span(N*N); one = np.eye(N, dtype=np.int64)
    for g in Ma + list(G.values()):
        g = (g.real.astype(np.int64) + g.imag.astype(np.int64)*im) % P
        sp.add(np.kron(g, one) - np.kron(one, g.T))
    return N*N - len(sp.piv)
def root_minus_one():
    im = next(pow(g, (P-1)//4, P) for g in range(2, 50) if pow(g, (P-1)//2, P) == P-1); assert im*im % P == P-1
    return im
''')
sub("    ctrl = commutant_nullity(2, ['+', '-', 'H0', 'N0'])","    raw = all(raw_check(t) for t in (1, 2, 3)); rn = [raw_nullity(t) for t in (1, 2)]; ok &= raw and rn == [2, 4]\n    ctrl = commutant_nullity(2, ['+', '-', 'H0', 'N0'])")
sub('''direct nullity t=1..3: {nul}. "''','''direct nullity t=1..3: {nul}. "
           f"Raw Pauli sums: identities of Lemma 1 hold for t=1..3: {raw}, nullity t=1,2: {rn}. "''')
# ---- claim 4: weight argument
sub("    # arithmetic of the exclusion",'''    # singlet weight argument: no nonzero singlet vanishes on all configurations with N_e - N_o = +-1  (full column rank)
    wt = {}
    for t in (3, 5, 7):
        n = 2*t; even = sum(1 << i for i in range(0, n, 2))
        cols = [X for X in range(1 << n) if pc(X) == t and abs(2*pc(X & even) - t) != 1]; rows = {}; ent = []
        for a, X in enumerate(cols):
            for Y, _ in act(n, '+', X): ent.append((a, rows.setdefault(Y, len(rows))))
        M = np.zeros((len(cols), len(rows)), dtype=np.int64)
        for a, b in ent: M[a, b] += 1
        wt[t] = (rank(M), len(cols)); ok &= wt[t][0] == wt[t][1]
    # arithmetic of the exclusion''')
sub("fermion identity (t=3,5), and t=3 is the only odd t>=3 passing the exclusion.","fermion identity (t=3,5), singlet weight argument (t=3,5,7, rank of columns {wt}), and t=3 is the only odd t>=3 passing the exclusion.")
# ---- claim 5
sub("    im = next(pow(g, (P-1)//4, P) for g in range(2, 50) if pow(g, (P-1)//2, P) == P-1); assert im*im % P == P-1\n    r = [","    im = root_minus_one(); r = [")
sub("def claim5():",'''def transfer_identity(L, t, wrong=False):
    """Lemma 10 for one random choice of all matrices modulo P: tr F^t = tr of the product of the column operators"""
    rnd = lambda: rng.integers(1, P, (2, 2)); inv = lambda z: pow(int(z), P-2, P)
    def bond(n, g, i, j):                        # g[(k,l),(a,b)] on sites i (left), j (right)
        M = np.zeros((1 << n, 1 << n), dtype=np.int64)
        for X in range(1 << n):
            a, b = X >> i & 1, X >> j & 1
            for k in (0, 1):
                for l in (0, 1): M[(X & ~(1 << i) & ~(1 << j)) | k << i | l << j, X] = g[2*k+l, 2*a+b]
        return M
    def loc(n, us):                              # tensor product, site i carries us[i]
        M = np.eye(1, dtype=np.int64)
        for u in us: M = np.kron(u, M) % P
        return M
    def mul(*A):
        M = A[0]
        for B in A[1:]: M = mulmod(M, B)
        return M
    def sgate(z): return np.array([[z, 0, 0, 0], [0, 0, inv(z), 0], [0, inv(z), 0, 0], [0, 0, 0, z]], dtype=np.int64)
    n, T = 2*L, 2*t; g = [sgate(int(rng.integers(2, P))) for _ in range(2)]; a = [(rnd(), rnd()) for _ in range(2)]
    G = [mul(np.kron(x, y) % P, h, np.kron(x.T, y.T) % P) for (x, y), h in zip(a, g)]; u = [rnd() for _ in range(n)]
    layer = [mul(*[bond(n, G[c], j, (j+1) % n) for j in range(c, n, 2)]) for c in (0, 1)]
    D = loc(n, u); F = mul(layer[0], D, layer[1], D.T); Ft = mul(*[F]*t)
    col = [mul(loc(T, [x]*T), *[bond(T, h, j, (j+1) % T) for j in range(c, T, 2)], loc(T, [y.T]*T)) for c, ((x, y), h) in enumerate(zip(a, g))]
    R = np.eye(1 << T, dtype=np.int64)
    for x in range(L):
        v = u[(2*x+2) % n]
        R = mul(R, col[0], loc(T, [u[2*x+1]]*T), col[1], loc(T, [v if wrong else v.T]*T))
    return int(np.trace(Ft) % P) == int(np.trace(R) % P)
def claim5():''')
sub("    ctrl = solutions(2, 1, r[0]); ok &= ctrl > 4          # J = 0",'''    tid = all(transfer_identity(L, t) for L in (1, 2, 3) for t in (1, 2, 3)); bad = transfer_identity(2, 2, True); ok &= tid and not bad
    ctrl = solutions(2, 1, r[0]); ok &= ctrl > 4          # J = 0''')
sub("solution dimensions for (J,J') generic, (pi,generic), (generic,pi), (pi,pi): {res}.","space-transfer identity holds exactly for L,t=1..3: {tid} (control without the transpose rejected: {not bad}). Solution dimensions for (J,J') = (random,random), (pi,random), (random,pi), (pi,pi): {res}. Random means one random residue for exp(iJ/2), so this is evidence for generic J, and all J are covered by the proof.")
# ---- claim 6
sub("    for t in (1, 3):\n        n = 2*t; N = 1 << n\n        def two","    for t in (1, 3, 5):\n        n = 2*t; N = 1 << n\n        def two")
sub("fails as printed at t=1,3,","fails as printed at t=1,3,5,"); sub("the printed identity (145) of arXiv:2012.12254 for odd t","the printed identity (145) of arXiv:2012.12254v3 for odd t")
sub("Eq. (145) of arXiv:2012.12254 fails","Eq. (145) of arXiv:2012.12254v3 fails")
open(p,'w').write(s)
E
grep -n "np.kron(M, A if k" out/verify.py | head; rm -rf /tmp/pc3648_r; mkdir /tmp/pc3648_r; cp out/verify.py /tmp/pc3648_r/; cd /tmp/pc3648_r; export OMP_NUM_THREADS=1
for k in 1 2 3 4 5 6; do (/usr/bin/time -f "%es" timeout 280 /TOOLS/python3 -I -B -c "
import importlib.util as u,sys
s=u.spec_from_file_location('v',sys.argv[1]);v=u.module_from_spec(s);s.loader.exec_module(v);v.claim$k()" $PWD/verify.py > c$k.txt 2>&1) & done; wait 2>/dev/null; tail -n 5 c?.txt

description:
Extend the checker for the review points and test the six claims in parallel

timeout:
300000
````

### TOOL RESULT  2026-12-25T03:03:56

````
436:            for k in range(n): M = np.kron(M, A if k in (i, j) else np.eye(2, dtype=np.int64))
==> c1.txt <==
CLAIM 1: PASS  commutant of the symmetrized pair sums = span D_t, dimension 2t. K V1 is everything for t=1..6, direct nullity t=1..3: [2, 4, 6]. Raw Pauli sums: identities of Lemma 1 hold for t=1..3: True, nullity t=1,2: [2, 4]. Control: without type-1 bonds the nullity at t=2 is 7 > 4. [26s]
26.40s

==> c2.txt <==
CLAIM 2: PASS  every deduction of the arc induction replays on explicit vectors: sectors up to t for t=1..6, sectors up to t-1 for t=3,5,7. [0s]
0.40s

==> c3.txt <==
CLAIM 3: PASS  traceless pair sums alone: commutant is span D_t for t=1,2,4,5,6, and has dimension 7 at t=3 (direct nullity [2, 4, 7]) with one extra singlet (amplitudes +-1 on 20 configurations). Control: one flipped sign is rejected: True. [18s]
17.91s

==> c4.txt <==
CLAIM 4: PASS  signed conjugation lemma (all configurations t<=4, sector m=t at t=5), fermion identity (t=3,5), singlet weight argument (t=3,5,7, rank of columns {3: (2, 2), 5: (52, 52), 7: (982, 982)}), and t=3 is the only odd t>=3 passing the exclusion. [2s]
1.73s

==> c5.txt <==
CLAIM 5: PASS  space-transfer identity holds exactly for L,t=1..3: True (control without the transpose rejected: True). Solution dimensions for (J,J') = (random,random), (pi,random), (random,pi), (pi,pi): {1: [2, 2, 2, 2], 2: [4, 4, 4, 4], 3: [6, 6, 6, 7]}. Random means one random residue for exp(iJ/2), so this is evidence for generic J, and all J are covered by the proof. Limit 2t except 7 at (t,J,J')=(3,pi,pi). Control: J=0 at t=2 gives 5 > 4. [5s]
4.61s

==> c6.txt <==
CLAIM 6: PASS  Eq. (145) of arXiv:2012.12254v3 fails as printed at t=1,3,5, and the corrected identity used here holds (printed, corrected): {1: (False, True), 3: (False, True), 5: (False, True)}. [11s]
11.08s
Shell cwd was reset to /WORK
````

### TOOL CALL Bash  2026-12-25T03:04:42

````
command:
cd /WORK; python3 -I - <<'E'
import json,subprocess
p='out/proof.md'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
sub("**Ring.** Let t >= 1","**Source.** \"The source\" is B. Bertini, P. Kos, T. Prosen, arXiv:2012.12254, version 3. All its equation, lemma and corollary numbers refer to this arXiv version. The journal article (Commun. Math. Phys. 387, 597) could not be opened, so nothing is said here about which of these statements it contains.\n\n**Ring.** Let t >= 1")
sub("**Circuit.** Take 2L qubits and F = 𝒰 D 𝒲 D^T. Here 𝒰 is the product of a gate U over one set of alternate bonds, 𝒲 is the product of a gate W over the other set, and\nD is",
"**Circuit.** Take 2L qubits on a ring, x = 0, ..., 2L-1, and F = 𝒰 D 𝒲 D^T. Here 𝒰 is the product of a gate U over the bonds (2x, 2x+1), 𝒲 is the product of a gate W over the bonds (2x+1, 2x+2), and\nD is")
sub('''**What is used from the literature.** Only the space-transfer formula K_T(t, L) = tr T^L (source, Eqs. (70)-(72) and (139)) is used without proof.
Everything else is proved here. The formula was also compared with a direct simulation of the circuit (`src/simulate_circuit.py`).''',
'''**What is used from the literature.** Nothing is used without proof. The space-transfer formula K_T(t, L) = tr T^L is known (source, Eqs. (70)-(72) and (139)). Lemma 10 proves it for the circuit above.
It was also compared with a direct simulation of the circuit (`src/simulate_circuit.py`).''')
a=s.index("**Transfer matrix.** By the source"); b=s.index("**Unimodular eigenvalues.**")
s=s[:a]+'''Notation: Ad(X)(A) = X A X^+ for A in End((C^2)^{tensor 2t}), and u^{(x)} is the tensor product of 2t copies of a 2 x 2 matrix u. Let V be the product of S exp(i J s_3 x s_3) over the type-0 bonds of the ring of 2t sites, and V' the product of S exp(i J' s_3 x s_3) over the type-1 bonds.

**Lemma 10.** Put U~ = u_1^{(x)} V (u_2^T)^{(x)} and W~ = u_1'^{(x)} V' (u_2'^T)^{(x)}. For all L, t >= 1 and all on-site matrices u_0, ..., u_{2L-1},

tr F^t = tr of the ordered product over x = 0, ..., L-1 of U~ u_{2x+1}^{(x)} W~ (u_{2x+2}^{(x)})^T, with u_{2L} = u_0.

Hence K_T(t, L) = tr T^L with T = Ad(U~) O_1 Ad(W~) O_0, where O_1(A) is the average of Ad(u^{(x)})(A) over the disorder of the odd sites and O_0(A) is the average of Ad((u^T)^{(x)})(A) over the disorder of the even sites.

*Proof.* Expand tr F^t as a sum over basis indices. In time order one period applies D^T, 𝒲, D, 𝒰. So each site x has 2t time segments, tau = 0, ..., 2t-1 modulo 2t. For even tau the segment runs from a gate W to a gate U and carries D. For odd tau it runs from a gate U to a gate W and carries D^T.
Let p_tau(x) be the index at the end of the segment next to the gate U and q_tau(x) the index at the end next to the gate W. For even tau the weight of the segment is the entry of u_x with row p_tau (output) and column q_tau (input). For odd tau it is the entry of u_x^T with row q_tau and column p_tau. Both are equal to (u_x)_{p_tau, q_tau}.
So all segments of site x together have the weight of the entry (p, q) of u_x^{(x)}, with p = (p_0, ..., p_{2t-1}) and q likewise.

A gate U on the sites (2x, 2x+1) connects the segments tau and tau+1 with tau even. Let i, k be the p-indices of the left site at tau and tau+1, and j, l those of the right site. The gate S exp(i J s_3 x s_3) has the entry delta(k', j') delta(l', i') exp(i J s(i') s(j')) for inputs i', j' and outputs k', l', where s is the eigenvalue of s_3. So

U_{(k,l),(i,j)} = sum over i', j', k', l' of (u_1)_{k k'} (u_2)_{l l'} delta(k', j') delta(l', i') exp(i J s(i') s(j')) (u_1)_{i i'} (u_2)_{j j'}.

Read this as a matrix with row (i, k) and column (j, l). The factors (u_1)_{i i'} (u_1)_{k k'} form u_1 x u_1, and (u_2)_{j j'} (u_2)_{l l'} form u_2^T x u_2^T with row (j', l'). In between stands delta(i', l') delta(k', j') exp(i J s(l') s(j')), which is the entry of S exp(i J s_3 x s_3) with row (i', k') and column (j', l').
The product over the t even values of tau is U~, with the p-indices of site 2x as row and those of site 2x+1 as column. In the same way the gates W on the sites (2x+1, 2x+2) connect tau and tau+1 with tau odd, and their product is W~, with the q-indices of site 2x+1 as row and those of site 2x+2 as column.

Now sum over all indices from left to right. Site 2x+1 has the p-index on its left and the q-index on its right, and contributes u_{2x+1}^{(x)}. Site 2x+2 has the q-index on its left and the p-index on its right, and contributes the transpose of u_{2x+2}^{(x)}. The ring closes to a trace. This proves the first formula.
For a matrix X, |tr X|^2 = tr Ad(X), and Ad(XY) = Ad(X) Ad(Y). The on-site rotations are independent, so the average of the product is the product of the averages, and the second formula follows. QED

`verify.py` tests the first formula exactly, modulo a prime, for L, t = 1, 2, 3 and random matrices (claim 5).

Each unitary 2 x 2 matrix is a phase times exp(i alpha . sigma). So, up to phases, U~ = exp(i alpha . M) V exp(i beta . M) and W~ = exp(i gamma . M) V' exp(i delta . M) with real vectors. Since sigma_1, sigma_3 are symmetric and sigma_2 is antisymmetric, u^T = exp(i theta' . sigma) with theta' = (theta_1, -theta_2, theta_3), which again has a density.
So O_j(A) is the integral over theta of g_j(theta) Ad(exp(i theta . M))(A), with probability densities g_0, g_1 on R^3.

'''+s[b:]
sub("If |O_0 A| = |A|, then exp(i theta . M) A exp(-i theta . M) is equal to one fixed operator for almost all theta with g_0(theta) > 0, by the equality case of the Cauchy-Schwarz inequality. This set has positive measure and the expression is real-analytic in theta. So it is constant on R^3, and [M_a, A] = 0 for all a. The same holds for O_1^+.",
"If |O_0(A)| = |A|, then exp(i theta . M) A exp(-i theta . M) is equal to one fixed operator for almost all theta with g_0(theta) > 0, by the equality case of the Cauchy-Schwarz inequality. This set has positive measure and the expression is real-analytic in theta. So it is constant on R^3, and [M_a, A] = 0 for all a. The same holds for O_1.\nIf T A = lambda A with |lambda| = 1, no factor of T may reduce the norm. So O_0 leaves A fixed and O_1 leaves W~ A W~^+ fixed.")
a=s.index("**Where the source's reduction goes wrong.**"); b=s.index("The source then uses the operators S_a")
s=s[:a]+'''**Where the reduction in arXiv:2012.12254v3 goes wrong.** The proof of Lemma 3 there uses Eq. (145) for odd t. This identity is false as printed. `verify.py` checks this for t = 1, 3 and 5 (claim 6). The cases t = 3 and t = 5 are the meaningful ones, because both bond types coincide at t = 1. In Lemma 6 the sign for odd t is the same as for even t: A commutes with tau_c on even particle numbers only.
'''+s[b:]
sub("1. K is generated by M_1, M_2","1. The equation (8) alone does not exclude a singlet when t + 1 is an even square. The first such case after t = 3 is t = 15. These cases are excluded by the singlet weight argument at the end of the proof of Lemma 8. `verify.py` tests that argument for t = 3, 5, 7 (claim 4): no nonzero singlet vanishes on all configurations with 𝒟 = 1 or -1.\n2. K is generated by M_1, M_2")
sub("2. The exclusion of J = 0","3. The exclusion of J = 0"); sub("3. Open: qudits","4. Open: qudits")
open(p,'w').write(s)

p='out/README.md'; s=open(p).read()
sub("The published reduction from the circuit to this commutant (Lemma 3 there) uses an identity for odd t, Eq. (145), that is false.",
"The reduction from the circuit to this commutant in arXiv:2012.12254v3 (Lemma 3 there) uses an identity for odd t, Eq. (145), that is false.")
sub("and Corollary 2 of the source fails at exactly one point.","and Corollary 2 of arXiv:2012.12254v3 fails at exactly one point.\nAll numbers of equations and lemmas refer to version 3 on arXiv. The journal article could not be opened (error 503), so no statement is made about its content.")
sub("6. Eq. (145) of arXiv:2012.12254 fails as printed at t = 1 and t = 3, and the corrected identity holds there.","6. Eq. (145) of arXiv:2012.12254v3 fails as printed at t = 1, 3 and 5, and the corrected identity holds there. (At t = 1 the two bond types coincide, so t = 3 and 5 are the meaningful cases.)")
sub('''  The checks are for small t (up to 6 or 7). The statements for all t rest on the proof.''','''
## What the checker covers and what rests on the proof

- The statements for all t rest on the written proof. The machine checks cover t up to 6 or 7.
- Claim 1 mostly works with the operators S+, S-, H_c, N_c. By Lemma 1 they generate the same algebra as the raw Pauli sums. The checker confirms the identities of Lemma 1 entry by entry for t = 1, 2, 3 and also computes the commutant of the raw sums for t = 1, 2.
- Claim 5 represents a generic J by a random residue modulo a prime. This is evidence for generic J only. The statement for every pair (J, J') other than (pi, pi) rests on Section 7 of the proof.
- If t + 1 is an even square (first t = 15 after t = 3), the fermion equation alone does not exclude an extra singlet. The singlet weight argument in Lemma 8 does. The checker tests that argument for t = 3, 5, 7.
- The space-transfer formula K_T(t, L) = tr T^L is proved in Lemma 10 and tested exactly for L, t = 1, 2, 3.

## Exploration programs
''')
sub("The space-transfer formula K_T(t, L) = tr T^L is taken from the source. It agrees with the circuit simulation.\n","")
sub("the repaired reduction, and the exceptional point with the value 7.","the repaired reduction, and the exceptional point with the value 7. The space-transfer formula is known, and Lemma 10 only makes the text self-contained.")
sub("so it was not checked.","so it was not checked. A review from 2025 and lecture notes from 2026 by authors of the conjecture still call this step open.")
open(p,'w').write(s)

d=json.load(open('out/summary.json'))
d['result']=d['result'].replace("The published reduction from the circuit to this commutant (Lemma 3 there) uses Eq. (145) for odd $t$, which is false as printed. A repaired reduction is proved.","The reduction from the circuit to this commutant in version 3 of that arXiv paper (Lemma 3) uses Eq. (145) for odd $t$, which is false as printed. A repaired reduction is proved.").replace("Corollary 2 of the source needs","Corollary 2 of the arXiv version needs")
assert "version 3 of that" in d['result'] and "arXiv version needs" in d['result']
d['checker_note']="verify.py checks six claims exactly (integers or ranks modulo a prime) for t up to 6 or 7: commutant dimensions with a test on the raw Pauli sums, a replay of the induction, the fermion and weight arguments, the exceptional singlet, the space-transfer identity, and solution counts at (pi, pi) and at random gate parameters. The statements for all t and all J, J' rest on the written proof, and a Monte Carlo of the circuit agrees with the transfer matrix for t up to 3."
n=d['notes']; i=[k for k,x in enumerate(n) if x.startswith("The space-transfer")][0]
n[i]="The space-transfer formula K_T = tr T^L is known from arXiv:2012.12254. It is proved again here (Lemma 10), so no step of the proof is taken from the literature."
n[-1]="Not opened: the 2021 doctoral thesis of P. Kos (Ljubljana, error 403) and the journal version of arXiv:2012.12254 (error 503). Equation and lemma numbers refer to arXiv version 3."
json.dump(d,open('out/summary.json','w'),indent=1,ensure_ascii=False)
p='out/sources.md'; s=open(p).read()
s=s.replace("Eq. (145) was found to be false as printed.","Version 3 on arXiv. The space-transfer formula is also proved in Lemma 10. Eq. (145) was found to be false as printed.")
s+="- Not opened: the journal version of arXiv:2012.12254, https://link.springer.com/article/10.1007/s00220-021-04139-2 (error 503). Nothing is claimed about its content.\n"
open(p,'w').write(s)
p='out/log.md'; s=open(p).read()
sub("The published reduction (Lemma 3 of arXiv:2012.12254) fails there.","The reduction in Lemma 3 of arXiv:2012.12254v3 fails there.")
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
s=s.rstrip('\n')+f'''
- {now} UTC: Revision after a report. The errors are now attributed to version 3 on arXiv only, since the journal page (error 503) could not be opened. The thesis repository again returned error 403.
- {now} UTC: Added a proof of the space-transfer formula (Lemma 10), so Theorem C no longer takes it from the source. Added an exact test of it for L, t = 1, 2, 3 with a negative control.
- {now} UTC: Checker extended: raw Pauli sums in claim 1, singlet weight argument in claim 4, t = 5 in claim 6. The README now lists what the checker covers and what rests on the proof.
'''
open(p,'w').write(s)
E
sed -n '/^## Files/,/^## Closest/p' out/README.md | cut -c1-160

description:
Add the transfer-formula proof and update README, result, sources and log
````

### TOOL RESULT  2026-12-25T03:04:42

````
## Files and reproduction

- `proof.md`: complete proof of all statements.
- `verify.py`: run `python3 -I verify.py` (numpy only, about 1 minute on one core). It prints one line per claim and exits 0 only if all pass. It works with int

## What the checker covers and what rests on the proof

- The statements for all t rest on the written proof. The machine checks cover t up to 6 or 7.
- Claim 1 mostly works with the operators S+, S-, H_c, N_c. By Lemma 1 they generate the same algebra as the raw Pauli sums. The checker confirms the identities
- Claim 5 represents a generic J by a random residue modulo a prime. This is evidence for generic J only. The statement for every pair (J, J') other than (pi, p
- If t + 1 is an even square (first t = 15 after t = 3), the fermion equation alone does not exclude an extra singlet. The singlet weight argument in Lemma 8 do
- The space-transfer formula K_T(t, L) = tr T^L is proved in Lemma 10 and tested exactly for L, t = 1, 2, 3.

## Exploration programs

- `src/simulate_circuit.py`: Monte Carlo of the real circuit on 2L = 2 to 8 qubits against tr T^L. Output in `runs/simulate_circuit.txt`. This is numerical evid
- `src/direct_conditions.py` and `src/singlet_scan.py`: floating-point exploration (solutions of the circuit conditions for t = 1 to 3, exceptional singlets for

## Closest earlier results
````

### TOOL CALL Bash  2026-12-25T03:04:44

````
command:
cd /tmp/pc3648_r && cp /WORK/out/verify.py . && export OMP_NUM_THREADS=1 && time timeout 300 /TOOLS/python3 -I -B verify.py > full.txt; echo "exit $?"; cp full.txt /WORK/out/check_output.txt; cut -c1-70 full.txt

description:
Run the complete checker from a clean copy and save its output

timeout:
320000
````

### TOOL RESULT  2026-12-25T03:05:38

````
real	0m54.031s
user	0m51.084s
sys	0m2.901s
exit 0
CLAIM 1: PASS  commutant of the symmetrized pair sums = span D_t, dime
CLAIM 2: PASS  every deduction of the arc induction replays on explici
CLAIM 3: PASS  traceless pair sums alone: commutant is span D_t for t=
CLAIM 4: PASS  signed conjugation lemma (all configurations t<=4, sect
CLAIM 5: PASS  space-transfer identity holds exactly for L,t=1..3: Tru
CLAIM 6: PASS  Eq. (145) of arXiv:2012.12254v3 fails as printed at t=1
ALL CLAIMS PASS
Shell cwd was reset to /WORK
````

### TOOL CALL Bash  2026-12-25T03:05:45

````
command:
cd /WORK; grep -n ";" out/*.md out/summary.json out/check_output.txt | head; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|notes\.md" out | head; grep -n -i "published" out/*.md out/summary.json | cut -c1-140; grep -n "Lemma 10\|O_1^+\|139" out/proof.md | cut -c1-130; python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']));print(d['result'])"; tail -4 out/log.md | cut -c1-150; ls -R out; python3 -I ../..//TOOLS/list_issues.py PC-3648; echo "- REVISION done, all review points handled" >> notes.md

description:
Lint the deliverables and recheck issues one last time
````

### TOOL RESULT  2026-12-25T03:05:45

````
37:**What is used from the literature.** Nothing is used without proof. The space-transfer formula K_T(t, L) = tr T^L is known (so
258:**Lemma 10.** Put U~ = u_1^{(x)} V (u_2^T)^{(x)} and W~ = u_1'^{(x)} V' (u_2'^T)^{(x)}. For all L, t >= 1 and all on-site matr
[setup value] full solution 100
For every $t \ge 1$, the commutant of the total Pauli magnetizations and the reflection-symmetrized nearest-neighbour Pauli sums on the ring of $2t$ qubits is exactly the span of the two-site shifts and their products with the reflection. Its dimension is $2t$, with no exceptional size. This proves Conjecture 1 of Bertini, Kos and Prosen (2012.12254). The reduction from the circuit to this commutant in version 3 of that arXiv paper (Lemma 3) uses Eq. (145) for odd $t$, which is false as printed. A repaired reduction is proved. For all gate parameters $J, J'$ in $(0, \pi]$ and all $t \ge 1$ the averaged form factor tends to $2t$ as $L \to \infty$, with exactly one exception: at $t = 3$ and $J = J' = \pi$ the limit is 7. The extra solution there is the projector on an explicit six-spin singlet with amplitudes $\pm 1$ on 20 configurations. So the circular orthogonal ensemble ramp holds in the generic case at all times, and Corollary 2 of the arXiv version needs this one correction.
- 2026-12-25 02:47 UTC: Checker passes all six claims. Proof written in full and reread step by step. Repeated the web search (papers, personal pages,
- 2026-12-25 03:04 UTC: Revision after a report. The errors are now attributed to version 3 on arXiv only, since the journal page (error 503) could no
- 2026-12-25 03:04 UTC: Added a proof of the space-transfer formula (Lemma 10), so Theorem C no longer takes it from the source. Added an exact test o
- 2026-12-25 03:04 UTC: Checker extended: raw Pauli sums in claim 1, singlet weight argument in claim 4, t = 5 in claim 6. The README now lists what t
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
direct_conditions.txt
simulate_circuit.txt
singlet_scan.txt

out/src:
direct_conditions.py
simulate_circuit.py
singlet_scan.py
0 issue(s) name PC-3648
````

## ASSISTANT  2026-12-25T03:05:53

All seven review points are handled, and the result itself is unchanged. The full checker was rerun from a clean copy: all six claims pass, exit code 0, in 54 seconds. There are still no public issues on this problem.

1. **"Published" wording:** the errors are now attributed only to version 3 on arXiv. The journal page returned error 503 again, so the files say that its content was not checked.
2. **Kos thesis:** the repository still returns error 403. It remains an unread source, and the README, sources, log and `summary.json` all say so.
3. **Claim 6:** the checker now also tests t = 5, and Eq. (145) fails there too. The text notes that t = 1 is a degenerate case.
4. **Claim 1:** the checker now tests the raw Pauli sums directly. The Lemma 1 identities hold for t = 1 to 3, and the commutant of the raw sums has dimension 2 and 4 at t = 1 and 2.
5. **Claim 5:** the README, `summary.json` and the checker output now say that random gate parameters are only evidence for generic J. The statement for every J and J' rests on the proof.
6. **All t:** the README lists what the machine checks cover and what rests on the proof. I also added a test of the singlet weight argument at t = 3, 5 and 7. That argument is what rules out sizes such as t = 15.
7. **Space-transfer formula:** it is now proved in `proof.md` as Lemma 10, so no step is taken from the literature without proof. The checker confirms it exactly for L and t from 1 to 3, with a control that fails as it should.

`README.md`, `proof.md`, `summary.json`, `sources.md`, `log.md` and `check_output.txt` are all updated.

Done.
