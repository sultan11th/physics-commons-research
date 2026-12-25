# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-11819. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T12:21:00 to 2026-12-25T12:47:26.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T12:21:00

[Instruction text removed. It starts the work on PC-11819 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T12:21:03

````
command:
date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-11819 | head -30
````

### TOOL CALL Bash  2026-12-25T12:21:03

````
command:
cat notes_plan.md | head -120
````

### TOOL CALL Bash  2026-12-25T12:21:03

````
command:
head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md
````

### TOOL RESULT  2026-12-25T12:21:03

````
Fri Dec 25 12:21:03 UTC 2026
.:
total 104
drwxrwxr-x   7 user user  4096 Dec 25 12:21 .
drwxrwxr-x 541 user user 24576 Dec 25 12:21 ..
-rw-rw-r--   1 user user  6548 Dec 25 03:15 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 25 08:56 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 03:15 out
-rw-rw-r--   1 user user  5517 Dec 25 03:15 notes_plan.md
-rw-rw-r--   1 user user  7895 Dec 25 09:00 notes_literature.md
drwxrwxr-x   2 user user  4096 Dec 25 09:00 runs
drwxrwxr-x   3 user user  4096 Dec 25 08:59 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Dec 25 12:21 ..
-rw-rw-r-- 1 user user    2 Dec 25 02:57 accepted_results.json
-rw-rw-r-- 1 user user 3550 Dec 25 02:57 problem.json
-rw-rw-r-- 1 user user  102 Dec 25 02:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 02:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 03:15 .
drwxrwxr-x 7 user user 4096 Dec 25 12:21 ..
-rw-rw-r-- 1 user user 1460 Dec 25 09:00 log.md
-rw-rw-r-- 1 user user 1446 Dec 25 09:00 sources.md
   83   942  5517 notes_plan.md
   95  1144  6548 notes_statement.md
  107  1333  7895 notes_literature.md
  285  3419 19960 total
0 issue(s) name PC-11819
````

### TOOL RESULT  2026-12-25T12:21:03

````
[setup line removed]

## Main target

Theorem. Family 2 (biases b_k = (-1)^k b) contains triples that are pairwise jointly measurable, not triplewise jointly
measurable, and that violate a bipartite Bell inequality. One such member is b = 9/20, eta = 1093/2000, with a two-qubit
pure state and four measurements of Bob. So the answer to the question is yes, and the alternative (all correlations in
this regime are local) is false.

Second target, to make the answer complete for both families: family 1 (common bias) appears to be local in the whole
regime. This is numerical so far. It is not needed for the question as stated, but it answers the paper's wording for each family.

## What counts as settled

The question is a yes/no question about existence. It is settled by one exact certificate with these parts:
1. An explicit joint POVM for each of the three pairs, positive in exact arithmetic.
2. A Bell functional with local maximum 0, checked over all deterministic strategies.
3. A state and measurements of Bob with exact positive value of the functional.
4. Triplewise incompatibility. It follows from 3, because jointly measurable triples never violate a Bell inequality.

## Routes

Route A, counterexample in family 2 (chosen).
- One-sided locality conditions for three binary settings of Alice: known (arXiv:2612.17107, Sec. VII, Eqs. 34 to 36).
- Find a point where the linear program in q is infeasible: done numerically.
- Turn the dual into an explicit Bell inequality: done. Its validity needs only a finite enumeration.
- Exact certificate in Q(sqrt 3): done at three points.
- Clean write-up, simpler numbers, a standalone verifier: routine.

Route B, locality of family 1 up to the pair boundary eta = sqrt(3-2b^2)-1.
- Reduction to that boundary, since lower eta is a mixture with a biased coin: routine.
- Reduction to pure two-qubit states labelled by Alice's Bloch vector r: known (arXiv:2612.17107, Sec. VII).
- A formula for q(r, b) that meets all conditions: open. The product formula fails (see Probe).
- Fallback: a certified cover of the (b, r) domain with interval arithmetic. Hard near the states where the slack is zero.

Route C, exact map of the violating window of family 2: numerical map done, closed form open and optional.

## Probe

- For each (b, eta) and each r, the largest common slack of the conditions was computed by a linear program. Negative slack means nonlocal.
- Family 1 at the pair boundary: worst slack is 0 to numerical accuracy, for 48 values of b in [0, 1/3] on a grid of the disc of r.
  No violation was seen. The zero is reached at isolated states.
- Family 2 at the pair boundary: slack 0 up to b = 0.427, negative from about b = 0.428 to b = 0.467. No violation was seen at b = 0.47 or above.
  At b = 0.45 violation starts at eta = 0.545915 and the pair boundary is 0.546724. The window is thin, about 0.001 in eta.
- Exact certificates (value of the functional, local bound 0, state normalised):
  - b = 9/20, eta = 1093/2000: 9.09e-4
  - b = 23/50, eta = 539/1000: 1.544e-3
  - b = 58/125, eta = 5359/10000: 1.666e-3
- One failed point, reported for honesty: b = 23/50, eta = 269/500 gives a negative value. It lies just below the threshold 0.538009.
- Independent check: the raw correlations were rebuilt with Kronecker products and tested against the full local polytope.
  All three are nonlocal, with critical white-noise visibility 0.999002, 0.998294 and 0.998154. Four binary settings of
  Bob are enough. The first three settings alone give local correlations.
- Product formula for q in family 1: fails already at b = 0 (pair slack -0.067).

## The bar

- arXiv:2008.10100 (PRA 110, L060201), Supplement Sec. III, Examples 1 and 2: no violation of I3322 in the regime, numerically, for both families.
- arXiv:1705.10069 (NJP 2018): b = 0, eta = 0.67 is local for all states and all measurements of Bob.
- arXiv:2612.17107 (Dec 2026): three noisy Pauli measurements a
[... 1516 more characters cut ...]
````

### TOOL RESULT  2026-12-25T12:21:03

````
# Brief: PC-11819, biased trine families

## Exact statement
Alice has three binary qubit measurements. Positive effect E_k(+) = [(1+b_k) I + eta n_k.sigma]/2, negative effect is the complement.
n_k are coplanar at 120 degrees. In the source, n_k = cos(2k pi/3) e_x + sin(2k pi/3) e_z, k = 1, 2, 3.
- Family 1: b_k = b. Family 2: b_k = (-1)^k b. Domain: eta >= 0, |b| + eta <= 1.
- Regime: every pair jointly measurable, full triple not jointly measurable.
- Question: "Can a member of either family generate a bipartite Bell violation for some shared state and Bob's choice of local
  measurements, or do all correlations in this regime admit a model with shared classical randomness?"
- Success: an exact violating member (answer yes), or a proof of locality for both families.

## Status after preparation
The answer is yes, through family 2. Exact certificates exist. What remains is a clean proof text, a standalone verifier,
the comparison with known inequalities, and if time allows a proof that family 1 is local.

## The Bell inequality
Outcomes of Alice are + and -. Bob has effects N1, N2, N3 (one from each of three binary settings) and a ternary POVM (P1, P2, P3).
p(a, N | k) is the joint probability of outcome a of Alice's setting k and Bob's effect N.

B = [p(-,N1|1) + p(-,N1|2) - p(N1)]
  + [p(-,N2|1) + p(+,N2|3) - p(N2)]
  + [p(-,N3|1) + p(+,N3|2) + p(-,N3|3) - 2 p(N3)]
  - [p(-,P1|1) + p(-,P2|2) + p(+,P3|3)]
  - p(-|1)  <= 0 for every local model.

Hand proof. Let q be the distribution of Alice's deterministic triples.
- Bracket 1 <= q(-,-,any). Bracket 2 <= q(-,any,+). Bracket 3 <= q(-,+,-). Bracket 4 (without its sign) >= q(-,-,+).
- q(-,-,any) + q(-,any,+) + q(-,+,-) - q(-,-,+) = q(-,any,any) = p(-|1).
The enumeration of deterministic strategies also gives maximum 0.
In the b = 9/20 certificate P1 is almost 0. The correlations stay nonlocal when P1 is merged into P2 (linear program, not exact arithmetic).
So four binary settings suffice. A version with P1 = 0 exactly would be simpler and should be made exact.

## Certificates
`runs/cert_a.json`, `runs/cert_b.json`, `runs/cert_c.json`. Fields: b, eta, joint (G for pairs 12, 13, 23), psi (unnormalised 2x2
real amplitudes, row Alice, column Bob), N, P (Bob effects), B (exact value u + v sqrt 3 as [u, v], not normalised).
Matrices are real symmetric, stored as [m00, m01, m11]. sigma_x is off-diagonal, sigma_z is diagonal.
A pair (E_i, E_j) is jointly measurable when G >= 0, E_i - G >= 0, E_j - G >= 0, I - E_i - E_j + G >= 0.

| file | b | eta | pair boundary | value (normalised) |
|---|---|---|---|---|
| cert_c | 9/20 | 1093/2000 | 0.546724 | 9.09e-4 |
| cert_b | 23/50 | 539/1000 | 0.539071 | 1.544e-3 |
| cert_a | 58/125 | 5359/10000 | 0.535977 | 1.666e-3 |

## Formulas
- Pair boundary, family 1: eta = sqrt(3-2b^2) - 1 for |b| <= 1/3, else 1-|b| (arXiv:2008.10100, Eq. 36).
- Pair boundary, family 2: eta = sqrt(2) sqrt(2 + b^2 - sqrt(3(1+2b^2))) for |b| <= 2 sqrt 3 - 3, else 1-|b| (Eq. 42, pairs 12 and 23).
  Pair 13 has the family 1 boundary (Eq. 41).
- Triple threshold, family 1: 2/3 for |b| <= 1/3, else 1-|b| (Eq. 38, a conjecture there, reported as formally proved on the web page in the problem entry).
- Locality conditions for a pure state with Alice's reduced state rho (arXiv:2612.17107, Eqs. 34 to 36 and 45 to 47). Some q must have the right marginals and
  - q(a, a') >= Tr[(sqrt rho (M_a + M_a' - I) sqrt rho)_+] for each pair,
  - q(a1,a2,a3) >= Tr[(sqrt rho (M1 + M2 + M3 - 2I) sqrt rho)_+],
  - q(a1,a2,a3) <= min over ternary POVMs of sum_x Tr[sqrt rho M_x sqrt rho N_x].
- Critical state of family 2: Alice's Bloch vector r is parallel to n_2 with |r| about 0.65.
- The sign of b does not matter. Swap the outcomes and rotate by 180 degrees in the plane.
- Lower eta at fixed b is a mixture with a biased coin, so locality at the pair boundary implies locality below it.

## What was computed
- `scripts/probe1.py`: slack linear program for both families at the pair boundary. Log `
[... 10451 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:07

````
command:
cat input/problem.json; ls -la scripts runs dl dl/*; cat out/log.md out/sources.md; nproc; python3 -V; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-25T12:21:07

````
{
 "id": "PC-011819",
 "no": 11819,
 "title": "Bipartite Bell locality of the two biased trine qubit families",
 "summary": "Can certain slightly biased sets of three qubit measurements, compatible in pairs but not all together, ever violate a two-party Bell test?",
 "statement": "Let Alice have three binary measurements on a qubit. For k = 1, 2, 3 the positive effect is [(1+bₖ)I + η nₖ·σ]/2 and the negative effect is its complement. Here σ is the vector of Pauli matrices and the unit vectors nₖ are coplanar and separated by 120°. Use either bₖ = b for all k or bₖ = (−1)ᵏb, with η ≥ 0 and |b|+η ≤ 1. Restrict each family to parameters where every pair has a joint measurement reproducing its two marginals and the full triple has no such joint measurement. Can a member of either family generate a bipartite Bell violation for some shared state and Bob’s choice of local measurements, or do all correlations in this regime admit a model with shared classical randomness?",
 "field": "quantum_information",
 "sub": "bell-nonlocality",
 "also": [
  "quantum_physics"
 ],
 "tags": [
  "Bell inequalities",
  "binary qubit POVMs",
  "joint measurability",
  "local hidden variable models"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2023,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-12-13",
 "sources": [
  {
   "year": 2023,
   "url": "https://arxiv.org:443/pdf/%32%30%30%38.10100v2",
   "role": "posed"
  },
  {
   "title": "Measurement incompatibility does not give rise to Bell violation in general",
   "venue": "New Journal of Physics",
   "year": 2018,
   "url": "https://doi.org/10.1088/1367-2630/aa9ca3",
   "role": "progress"
  },
  {
   "title": "All Incompatible Measurements on Qubits Lead to Multiparticle Bell Nonlocality",
   "venue": "Physical Review Letters",
   "year": 2025,
   "url": "https://doi.org/10.1103/physrevlett.134.200201",
   "role": "progress"
  },
  {
   "title": "Qualitative equivalence between incompatibility and Bell nonlocality",
   "venue": "Physical Review A",
   "year": 2024,
   "url": "https://doi.org/10.1103/physreva.110.l060201",
   "role": "restated as open"
  }
 ],
 "verification": "expert",
 "still_open": "Can a member of either family generate a bipartite Bell violation for some shared state and Bob’s choice of local measurements, or do all correlations in this regime admit a model with shared classical randomness?",
 "still_open_source": {
  "url": "https://doi.org/10.1103/physreva.110.l060201",
  "locator": "Discussion, penultimate open question. Supplemental Examples 1–2, Eqs. (33a)–(33c)"
 },
 "settled": [
  {
   "text": "Reduces the number of required Bob settings and determines a threshold for a different three-measurement geometry.",
   "url": "https://arxiv.org/abs/2612.17107",
   "locator": ""
  },
  {
   "text": "Formalizes the exact triplewise compatibility threshold for the common-bias case. The Bell question is explicitly outside its theorem.",
   "url": "https://the-omega-institute.github.io/trureturing-mdbook/Problems/yadavalli-andrejic-kunjwal-2024-biased-trine-joint-measurability.html",
   "locator": ""
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Extend numerical local models with polytope approximations of the Bloch sphere to biased parameters just above the visibility already covered.",
 "importance_why": "It would clarify whether a set of measurements that cannot be performed together always enables a two-party Bell violation."
}dl:
total 16
drwxrwxr-x 4 user user 4096 Dec 25 08:56 .
drwxrwxr-x 7 user user 4096 Dec 25 12:21 ..
drwxrwxr-x 2 user user 4096 Dec 25 08:59 prior
drwxrwxr-x 2 user user 4096 Dec 25 08:57 zenodo

dl/prior:
total 144
drwxrwxr-x 2 user user  4096 Dec 25 08:59 .
drwxrwxr-x 4 user user  4096 Dec 25 08:56 ..
-rw-rw-r-- 1 user user  5396 Dec 25 08:58 README.md
-rw-rw-r-- 1 user user 84948 Dec 25 08:59 c_1406.6976.json
-rw-rw-r-- 1 user user 17026 De
[... 5934 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:07

````
command:
sed -n 1,140p scripts/certify.py; echo ======; sed -n 1,110p scripts/probe1.py
````

### TOOL RESULT  2026-12-25T12:21:07

````
# Exact certificate in Q(sqrt3): family (33b), args b eta outfile (fractions). Numerics only propose rational data, all checks are exact.
import numpy as np, itertools, json, sys
from fractions import Fraction as Fr
from scipy.optimize import minimize
b,eta=Fr(sys.argv[1]),Fr(sys.argv[2])
class Q3:
    def __init__(s,a,c=0): s.a,s.c=Fr(a),Fr(c)
    def __add__(s,o): o=q(o); return Q3(s.a+o.a,s.c+o.c)
    __radd__=__add__
    def __neg__(s): return Q3(-s.a,-s.c)
    def __sub__(s,o): return s+(-q(o))
    def __rsub__(s,o): return q(o)-s
    def __mul__(s,o): o=q(o); return Q3(s.a*o.a+3*s.c*o.c,s.a*o.c+s.c*o.a)
    __rmul__=__mul__
    def sign(s):
        if s.a>=0 and s.c>=0: return int(s.a>0 or s.c>0)
        if s.a<=0 and s.c<=0: return -1
        d=s.a**2-3*s.c**2
        return (1 if d>0 else -1)*(1 if s.a>0 else -1)
    def __float__(s): return float(s.a)+float(s.c)*3**.5
def q(x): return x if isinstance(x,Q3) else Q3(x)
# n_k = cos(2k pi/3) e_x + sin(2k pi/3) e_z ; real symmetric matrices (m00,m01,m11)
c=[Fr(-1,2),Fr(-1,2),Fr(1)]; s=[Q3(0,Fr(1,2)),Q3(0,Fr(-1,2)),Q3(0)]; sg=[-1,1,-1]   # (-1)^k, k=1,2,3
def E(k,x):
    t=1+x*sg[k]*b
    return [Fr(1,2)*(t+x*eta*s[k]), q(Fr(1,2)*x*eta*c[k]), Fr(1,2)*(t-x*eta*s[k])]
I=[q(1),q(0),q(1)]
add=lambda A,B:[u+v for u,v in zip(A,B)]; sub=lambda A,B:[u-v for u,v in zip(A,B)]
def psd(A): return A[0].sign()>=0 and A[2].sign()>=0 and (A[0]*A[2]-A[1]*A[1]).sign()>=0
F=lambda A:np.array([[float(A[0]),float(A[1])],[float(A[1]),float(A[2])]])
R=lambda x,d=10**7: Fr(round(x*d),d)
# 1. pairwise joint measurability
jm={}
for i,j in ((0,1),(0,2),(1,2)):
    A,B=F(E(i,1)),F(E(j,1)); 
    g=lambda v:-min(np.linalg.eigvalsh(M)[0] for G in [np.array([[v[0],v[1]],[v[1],v[2]]])] for M in (G,A-G,B-G,np.eye(2)-A-B+G))
    best=min((minimize(g,x0,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-13,maxiter=9000)) for x0 in ([.3,0,.3],[.2,.1,.2],[.2,-.1,.2],[.1,.05,.3],[.3,.05,.1])),key=lambda r:r.fun)
    G=[q(R(x)) for x in best.x]
    ok=all(map(psd,(G,sub(E(i,1),G),sub(E(j,1),G),add(sub(sub(I,E(i,1)),E(j,1)),G))))
    jm[f'{i+1}{j+1}']=[str(x.a) for x in G]; print('pair',i+1,j+1,'margin',-best.fun,'exact joint POVM ok:',ok); assert ok
# 2. Bell functional: B = [p(-,N1|1)+p(-,N1|2)-p(N1)] + [p(-,N2|1)+p(+,N2|3)-p(N2)]
#  + [p(-,N3|1)+p(+,N3|2)+p(-,N3|3)-2p(N3)] - [p(-,P1|1)+p(-,P2|2)+p(+,P3|3)] - p(-|1) <= 0
def local_max():   # Alice deterministic l, Bob deterministic n1,n2,n3 in {0,1}, P outcome in {0,1,2}
    m=-9
    for l in itertools.product((1,-1),repeat=3):
        d=lambda k,x:int(l[k]==x)
        for n1,n2,n3 in itertools.product((0,1),repeat=3):
            for o in range(3):
                m=max(m,n1*(d(0,-1)+d(1,-1)-1)+n2*(d(0,-1)+d(2,1)-1)+n3*(d(0,-1)+d(1,1)+d(2,-1)-2)-[d(0,-1),d(1,-1),d(2,1)][o]-d(0,-1))
    return m
print('exact local maximum of B:',local_max()); assert local_max()==0
G1=sub(add(E(0,-1),E(1,-1)),I); G2=sub(add(E(0,-1),E(2,1)),I)
G3=sub(sub(add(add(E(0,-1),E(1,1)),E(2,-1)),I),I); U=[E(0,-1),E(1,-1),E(2,1)]
def cond(psi,A):  # Tr_A[(A x 1)|psi><psi|], psi[a][b] real, A symmetric; returns symmetric (m00,m01,m11)
    a=[[A[0],A[1]],[A[1],A[2]]]
    m=lambda u,v:sum((a[x][y]*psi[x][u]*psi[y][v] for x in(0,1) for y in(0,1)),q(0))
    return [m(0,0),Fr(1,2)*(m(0,1)+m(1,0)),m(1,1)]
tr=lambda A,B:A[0]*B[0]+2*(A[1]*B[1])+A[2]*B[2]
f1,f2,f3=F(G1),F(G2),F(G3); fu=[F(x) for x in U]; f0=F(E(0,-1))
def sq(M): w,V=np.linalg.eigh(M); return [email redacted](np.sqrt(np.clip(w,0,None)))@V.T
def povm(v):
    v=v.reshape(3,2); S=np.linalg.inv(sq(v.T@v+1e-15*np.eye(2))); w=v@S; return [np.outer(x,x) for x in w]
def val(p):
    r=np.array([p[0],p[1]]); n=np.hypot(*r); r=r/max(1,n/.9999)
    rho=np.array([[1+r[1],r[0]],[r[0],1-r[1]]])/2; S=sq(rho)
    pos=lambda M:np.clip(np.linalg.eigvalsh(S@M@S),0,None).sum()
    return -(pos(f1)+pos(f2)+pos(f3)-sum(np.trace(P@S@M@S) for P,M in zip(povm(p[2:]),fu))-np.trace(rho@f0))
rng=np.random.default_rng(1); best=None
for t in range(12):
    x=np
[... 5748 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:57

````
command:
mkdir -p out/src out/runs work; nproc; taskset -p $$; sed -n 1,40p runs/probe1.log | cut -c1-110 | head -16
cat > scripts/f1a.py <<'E'
# family 1, pair boundary: q pair marginals from the joint POVMs, t=q(+++) free. slack in t.
import sys; sys.path.insert(0,'scripts')
import numpy as np
from probe1 import posT,sqrtrho,sandwich,enc,N,strat
def bounds(b,eta,r):
    s=sqrtrho(r); det=(1-r@r)/4
    M=lambda x,a:((1+a*b)/2,a*eta*N[x]/2)
    L={};U={}
    for l in strat:
        ms=[M(x,l[x]) for x in range(3)]
        g=(sum(m[0] for m in ms)-2,sum(m[1] for m in ms))
        L[l]=posT(g[0]+g[1]@r,det*(g[0]**2-g[1]@g[1])); U[l]=enc([sandwich(s,m) for m in ms])
    return L,U
def tint(b,eta,r):
    L,U=bounds(b,eta,r); x=N@r; T=.75*eta-.5
    lo=[];hi=[]
    for l in strat:
        S=sum(l)
        if S==3: c,sg=0,1
        elif S==-3: c,sg=T,-1
        elif S==1: k=l.index(-1); c,sg=(eta+2*b)*(1-x[k])/4,-1
        else: k=l.index(1); c,sg=(eta-2*b)*(1+x[k])/4-T,1
        # L<=c+sg t<=U
        if sg==1: lo.append((L[l]-c,'L',l)); hi.append((U[l]-c,'U',l))
        else: lo.append((c-U[l],'U',l)); hi.append((c-L[l],'L',l))
    return max(lo),min(hi)
if __name__=='__main__':
    for b in np.linspace(0,1/3,9):
        eta=np.sqrt(3-2*b*b)-1; w=None; act={}
        for R in np.linspace(0,.9999,40):
            for ph in np.linspace(0,2*np.pi/3,49):
                r=R*np.array([np.cos(ph),np.sin(ph),0]); lo,hi=tint(b,eta,r); g=hi[0]-lo[0]
                act[(lo[1:],hi[1:])]=min(act.get((lo[1:],hi[1:]),9),g)
                if w is None or g<w[0]: w=(g,R,np.degrees(ph),lo,hi)
        print(round(b,4),w)
        if b in(0,): 
            for k,v in sorted(act.items(),key=lambda z:z[1])[:8]: print('   ',k,v)
E
time OMP_NUM_THREADS=1 python3 scripts/f1a.py
````

### TOOL RESULT  2026-12-25T12:22:18

````
1
pid 1875345's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
sanity b=0 eta=.7321 r=0 -0.0
sanity eta=.6  0.04411542731880108  eta=.75 -0.006129763209582251
fam1 b=0.0000 eta=0.732051 gridmin=-0.000e+00 min=-0.000e+00 |r|=0.0000 phi=0.00
fam1 b=0.0256 eta=0.731671 gridmin=+1.775e-08 min=-0.000e+00 |r|=0.0404 phi=60.00
fam1 b=0.0513 eta=0.730532 gridmin=+6.086e-08 min=-0.000e+00 |r|=0.0808 phi=300.00
fam1 b=0.0769 eta=0.728631 gridmin=+1.026e-07 min=-0.000e+00 |r|=0.1210 phi=180.00
fam1 b=0.1026 eta=0.725967 gridmin=+1.113e-07 min=-0.000e+00 |r|=0.1610 phi=180.00
fam1 b=0.1282 eta=0.722535 gridmin=+7.010e-08 min=-0.000e+00 |r|=0.2007 phi=60.00
fam1 b=0.1538 eta=0.718331 gridmin=+8.256e-09 min=-0.000e+00 |r|=0.2401 phi=60.00
fam1 b=0.1795 eta=0.713350 gridmin=+4.531e-08 min=-0.000e+00 |r|=0.2790 phi=60.00
fam1 b=0.2051 eta=0.707585 gridmin=+4.536e-07 min=-0.000e+00 |r|=0.3174 phi=180.00
fam1 b=0.2308 eta=0.701026 gridmin=+1.745e-06 min=-0.000e+00 |r|=0.3553 phi=180.00
fam1 b=0.2564 eta=0.693667 gridmin=+4.793e-06 min=-0.000e+00 |r|=0.3926 phi=180.00
fam1 b=0.2821 eta=0.685495 gridmin=+1.100e-05 min=-0.000e+00 |r|=0.4291 phi=180.00
fam1 b=0.3077 eta=0.676500 gridmin=+2.255e-05 min=-0.000e+00 |r|=0.4650 phi=60.00
fam1 b=0.3333 eta=0.666667 gridmin=-0.000e+00 min=-0.000e+00 |r|=0.0000 phi=0.00
0.0 (np.float64(6.486798572308966e-06), np.float64(0.9999), np.float64(29.999999999999996), (np.float64(0.024515809439042812), 'L', (-1, 1, -1)), (np.float64(0.02452229623761512), 'L', (1, 1, -1)))
    (('L', (-1, 1, -1)), ('L', (1, 1, -1))) 6.486798572308966e-06
    (('L', (-1, 1, -1)), ('L', (-1, 1, 1))) 6.486798572367947e-06
    (('L', (-1, 1, -1)), ('L', (-1, -1, -1))) 6.698729810752924e-06
    (('L', (1, 1, 1)), ('L', (1, 1, -1))) 6.698729810756271e-06
    (('L', (1, 1, 1)), ('L', (-1, 1, 1))) 6.698729810756271e-06
    (('U', (-1, 1, 1)), ('U', (1, -1, -1))) 0.049038105676657756
    (('U', (-1, 1, 1)), ('L', (-1, -1, -1))) 0.049038105676657784
    (('L', (1, 1, 1)), ('U', (-1, -1, 1))) 0.04903810567665784
0.0417 (np.float64(5.682129004515313e-06), np.float64(0.9999), np.float64(59.99999999999999), (np.float64(0.04828044773605735), 'L', (-1, 1, -1)), (np.float64(0.048286129865061866), 'L', (-1, -1, -1)))
0.0833 (np.float64(4.71574718052814e-06), np.float64(0.9999), np.float64(59.99999999999999), (np.float64(0.04602286883580209), 'L', (-1, 1, -1)), (np.float64(0.04602758458298262), 'L', (-1, -1, -1)))
0.125 (np.float64(3.799847649713084e-06), np.float64(0.9999), np.float64(59.99999999999999), (np.float64(0.042250770660808554), 'L', (-1, 1, -1)), (np.float64(0.04225457050845827), 'L', (-1, -1, -1)))
0.1667 (np.float64(2.934874412580113e-06), np.float64(0.9999), np.float64(59.99999999999999), (np.float64(0.03695083274896252), 'L', (-1, 1, -1)), (np.float64(0.0369537676233751), 'L', (-1, -1, -1)))
0.2083 (np.float64(2.1214601077408635e-06), np.float64(0.9999), np.float64(59.99999999999999), (np.float64(0.030104075306394872), 'L', (-1, 1, -1)), (np.float64(0.030106196766502613), 'L', (-1, -1, -1)))
0.25 (np.float64(1.3604376054611456e-06), np.float64(0.9999), np.float64(59.99999999999999), (np.float64(0.02168551139838226), 'L', (-1, 1, -1)), (np.float64(0.02168687183598772), 'L', (-1, -1, -1)))
0.2917 (np.float64(6.528557538101193e-07), np.float64(0.9999), np.float64(59.99999999999999), (np.float64(0.01166367453089299), 'L', (-1, 1, -1)), (np.float64(0.0116643273866468), 'L', (-1, -1, -1)))
0.3333 (np.float64(-2.0821191992759225e-13), np.float64(0.9999), np.float64(0.0), (np.float64(2.0821191992759225e-13), 'U', (-1, -1, -1)), (np.float64(0.0), 'L', (-1, -1, -1)))

real	0m20.334s
user	0m20.269s
sys	0m0.053s
````

### TOOL CALL Bash  2026-12-25T12:25:21

````
command:
cat > notes.md <<'E'
# Notes PC-11819 (session start 12:21 UTC)
FAMILY 1 LOCAL (proof found): boundary eta=sqrt(3-2b^2)-1, |b|<1/3. x_k=n_k.r. T=3eta/4-1/2.
 q_ij(++)=(eta+2b)(1-x_k)/4, q_ij(--)=(eta-2b)(1+x_k)/4 (from unique pair POVMs), q(+++)=t, q(---)=T-t, t free (depends on r).
 Upper conditions: K=(1+-b-eta)/2 I for +++/---, K=G_ij for the others. Lower: A_k+B_j>=T.
  j=k: sqrt(..)<=eta+cx, needs 5eta/4<=1-b/2. j!=k: tangent lemma tr(sqrt rho X sqrt rho)_+ <= e(1-w.r)/(2C), X=-(c+a.s), e=|a|^2-c^2, C=c+a.w, |w|=1
  final: e/C+f/C' <= (2-eta)/2.
 Sufficiency of the conditions: secondary fan of the 3-cube (22 rays, 74 triangulations), exact enumeration.
FAMILY 2 VIOLATES: clicks c1=E1(+),c2=E2(-),c3=E3(+), axes u1=n1,u2=-n2,u3=n3 at -60,0,60. I^2_3422:
 N1(c2-c1)+N2(c3-c1)+N3(1-c1-c2-c3)-P c2-(1-P)c3-1+c1<=0. State r=rho*u2:
 V=eta(sqrt(4-3rho^2)+sqrt(3(1-rho^2)))/4+[tau-eta rho+sqrt((tau-eta rho)^2+(1-rho^2)(eta^2-tau^2))]/2-1, tau=(3b-1)/2
 pair boundary eta_P=sqrt3-sqrt(1+2b^2), corner b0=2sqrt3-3, eta0=4-2sqrt3. V>0 at corner, rho=-0.65.
E
cat > scripts/num.py <<'E'
import numpy as np
from scipy.optimize import minimize_scalar,brentq
s3=3**.5
def V(b,e,p):
    t=(3*b-1)/2; T=t-e*p
    return e*(np.sqrt(4-3*p*p)+np.sqrt(3*(1-p*p)))/4+(T+np.sqrt(T*T+(1-p*p)*(e*e-t*t)))/2-1
def mx(b,e):
    p=np.linspace(-.999,.999,2001); v=V(b,e,p); i=v.argmax()
    r=minimize_scalar(lambda x:-V(b,e,x),bounds=(p[max(i-1,0)],p[min(i+1,2000)]),method='bounded',options=dict(xatol=1e-12)); return -r.fun,r.x
b0=2*s3-3; P=lambda b:s3-np.sqrt(1+2*b*b) if b<=b0 else 1-b
for b in(.427,.428,.43,.44,.45,.46,b0,.465,.466,.467,.468): print(round(b,5),P(b),mx(b,P(b)))
print('left',brentq(lambda b:mx(b,P(b))[0],.42,.44),'right',brentq(lambda b:mx(b,P(b))[0],b0,.48))
print([ (x,V(b0,1-b0,x)) for x in(-.6,-.65,-2/3,-.64)])
# family1
from fractions import Fraction
for b in np.linspace(0,1/3,8):
    e=np.sqrt(3-2*b*b)-1;c=(1-b)/2;d=(1+b)/2
    C=c+e*(3*e+2*b)/(4-2*e);Cp=d+e*(3*e-2*b)/(4-2*e)
    print(b,'final slack',(2-e)/2-(e*e-c*c)/C-(e*e-d*d)/Cp)
E
OMP_NUM_THREADS=1 python3 scripts/num.py
````

### TOOL RESULT  2026-12-25T12:25:22

````
0.427 0.5638650346714327 (np.float64(-4.1997710114038966e-05), np.float64(-0.6244568797475104))
0.428 0.5631333596710371 (np.float64(2.7281119646449525e-05), np.float64(-0.6254263187509478))
0.43 0.5616662553810077 (np.float64(0.00016239277377261274), np.float64(-0.6273658606342318))
0.44 0.5542562584220407 (np.float64(0.0007704017462086821), np.float64(-0.6370770582905683))
0.45 0.5467238484559074 (np.float64(0.001269716208082361), np.float64(-0.6468106750529088))
0.46 0.5390713442083381 (np.float64(0.0016656759456468162), np.float64(-0.6565661683026917))
0.4641 0.5358983848622454 (np.float64(0.0017994431531085375), np.float64(-0.6605736276442841))
0.465 0.5349999999999999 (np.float64(0.001512303069711951), np.float64(-0.6614923777763942))
0.466 0.534 (np.float64(0.0011935925228732103), np.float64(-0.6625157175373253))
0.467 0.5329999999999999 (np.float64(0.0008758404738991032), np.float64(-0.6635397236601709))
0.468 0.532 (np.float64(0.0005590493494669335), np.float64(-0.6645644066484936))
left 0.4276042230140439 right 0.46977220026800587
[(-0.6, np.float64(0.00021718247883573127)), (-0.65, np.float64(0.001748958094955455)), (-0.6666666666666666, np.float64(0.001782399108998911)), (-0.64, np.float64(0.0016101406972737209))]
0.0 final slack 0.12973334457486263
0.047619047619047616 final slack 0.13360634803679572
0.09523809523809523 final slack 0.145300050399012
0.14285714285714285 final slack 0.1650361783103568
0.19047619047619047 final slack 0.19317584789788736
0.23809523809523808 final slack 0.230204817914243
0.2857142857142857 final slack 0.2767086125584071
0.3333333333333333 final slack 0.33333333333333315
````

### TOOL CALL Bash  2026-12-25T12:25:23

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 2612.17107 --grep "facet\|extremal\|Theorem\|Lemma\|five\|other sets" 2>&1 | cut -c1-220 | head -30; python3 -I $P 2008.10100 --lines 172-186 | cut -c1-900; python3 -I $P 2403.10564 --lines 132-143 | cut -c1-900
````

### TOOL RESULT  2026-12-25T12:25:23

````
172: Given a non-trivial joint measurability structure, which quantum realizations of it are Bell-violating and which ones are not?
  173: 
  174: Although we do not have a complete answer to this question for any given joint measurability structure, we studied it in the simplest case of interest, namely, the $3$-Specker scenario. We refer to the Supplemental Material (Section III) for further details and simply note here that our study led us to a new family of qubit POVMs that constitute Bell-violating quantum realizations of the 3-Specker scenario, substantially generalizing a planar family of POVMs proposed in Ref. [ 9 ] .
  175: 
  176: Discussion.— We have demonstrated a qualitative equivalence between incompatibility and Bell nonlocality, i.e. , a non-trivial joint measurability structure is not only necessary but also sufficient for Bell nonlocality. This sheds new light on the conceptual relationship between these two nonclassical features of quantum theory and raises interesting questions for future work. We already know that the mere fact of incompatibility of a set of measurements is not enough to imply a Bell inequality violation [ 1 , 12 ] . However, given the joint measurability structure of an incompatible set of measurements that cannot violate a Bell inequality, our result shows that we can always find another set of measurements with the same structure that do violate a Bell inequality. That is, there are no non-trivial joint measurability structures that are “useless” for a Bell inequality vi
  177: 
  178: A fundamental question this raises is the following: given a quantum realization of a non-trivial joint measurability structure, which features of this realization are responsible for a Bell inequality violation? A characterization of this type would help us obtain a finer handle on the relationship between incompatibility and Bell nonlocality by allowing us to target, when required, those measurements that are useful for Bell inequality violations. While the general characterization problem may be difficult to solve for arbitrary joint measurability structures, a lot of insight can be gained by studying Bell-violating vs. Bell non-violating realizations of the simplest joint measurability structure beyond a pair of incompatible measurements, i.e. , Specker’s scenario with three binary outcome measurements.
  179: 
  180: Although we have carried out some numerical investigations of the $3$-Specker scenario (see Supplemental Material), further analytical investigations will be essential for a deeper understanding of the interplay between Bell nonlocality and measurement incompatibility. For example, the family of qubit POVMs that constitute Bell-violating quantum realizations of the $3$-Specker scenario identified in the Supplemental Material generalizes the planar family of POVMs proposed in Ref. [ 9 ] . Can we generalize this further, perhaps to non-planar measurements? Similarly, do the two families of qubit POVMs that do not show $I_{3322}$ violations (see Supplemental Materail) also fail to show Bell nonlocality more generally, going beyond known examples [ 1 , 12 ] ? Finally, do the realizations of non-trivial joint measurability structures with qubit POVMs (including $N$-Specker scenarios fo
  181: 
  182: ### Acknowledgement
  183: 
  184: We would like to thank Máté Farkas, Tobias Fritz, Tomáš Gonda, and Paul Skrzypczyk for discussions and comments. This work received support from the French government under the France 2030 investment plan, as part of the Initiative d’Excellence d’Aix-Marseille Université-A*MIDEX, AMX-22-CEI-01. Part of this work was supported by the Chargé de Recherche fellowship of the Fonds de la Recherche Scientifique (F.R.S.-FNRS), Belgium and the Program of Concerted Research Actions (ARC) of the Université libre de Bruxelles. We also acknowledge support from the Perimeter Institute for Theoretical Physics through their Undergraduate Summer Research Program which led to th
[... 3968 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:27:57

````
command:
cat >> notes.md <<'E'
CLEAN HAND PROOFS: with h=2-eta, C>=1 and C'>=1 iff 6(1-b^2)(1-9b^2)>=0. Then e+f=2eta^2-(1+b^2)/2<=h/2 (7.5-3.5sqrt3<1.5). 5eta/4<=1-|b|/2 iff 6(3|b|-1)^2>=0.
 Corner, rho=-2/3: V=[(2-sqrt3)(2sqrt6+sqrt15)+5sqrt3-11]/6=1.782e-3, V>0 iff 2sqrt6+sqrt15>7+sqrt3 iff 1859^2>30*336^2.
 Curve: b in [0.43,0.469], eta*=min(sqrt3-sqrt(1+2b^2),1-b), rho=-(21+97b)/100. V>0 (interval check). zero of V at b=0.4276 and 0.4698.
 2403.10564 threshold 0.8694 is for both parties measuring the noisy trine, not Alice only.
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the two biased trine families (bipartite Bell locality).  Run: python3 -I verify.py
Exact parts use fractions, the field Q(sqrt3), sympy identities and outward rounded intervals.
Floating point is used only in the tests marked 'numerical test'."""
import itertools, math, random, sys
from fractions import Fraction as Fr
import numpy as np, sympy as sp
from scipy.optimize import linprog

RESULT = {}
def claim(n, ok, text):
    RESULT[n] = RESULT.get(n, True) and bool(ok)
    print(f"  [{'ok' if ok else 'BAD'}] {text}", flush=True)
def done(n, text): print(f"CLAIM {n}: {'PASS' if RESULT[n] else 'FAIL'}  {text}\n", flush=True)

# ---------------------------------------------------------------- Q(sqrt3)
class Q3:
    def __init__(s, a, c=0): s.a, s.c = Fr(a), Fr(c)
    def __add__(s, o): o = q3(o); return Q3(s.a+o.a, s.c+o.c)
    __radd__ = __add__
    def __neg__(s): return Q3(-s.a, -s.c)
    def __sub__(s, o): return s+(-q3(o))
    def __rsub__(s, o): return q3(o)-s
    def __mul__(s, o): o = q3(o); return Q3(s.a*o.a+3*s.c*o.c, s.a*o.c+s.c*o.a)
    __rmul__ = __mul__
    def sign(s):
        sa, sc = (s.a > 0)-(s.a < 0), (s.c > 0)-(s.c < 0)
        if sa*sc >= 0: return sa or sc
        d = s.a**2-3*s.c**2
        return sa if d > 0 else sc
    def __float__(s): return float(s.a)+float(s.c)*math.sqrt(3)
def q3(x): return x if isinstance(x, Q3) else Q3(x)
R3 = Q3(0, 1)
# real symmetric 2x2 matrices as (m00, m01, m11); t + x sigma_x + z sigma_z = (t+z, x, t-z)
def mat(t, x, z): return (q3(t)+z, q3(x), q3(t)-z)
def add(*A): return tuple(sum((m[i] for m in A), q3(0)) for i in range(3))
def scal(c, A): return tuple(q3(c)*x for x in A)
def sub(A, B): return add(A, scal(-1, B))
def psd(A): return A[0].sign() >= 0 and A[2].sign() >= 0 and (A[0]*A[2]-A[1]*A[1]).sign() >= 0
def ev(A, B, psi):
    """<psi| A (x) B |psi> from the full 4x4 Kronecker product, psi[i][j] real, exact."""
    a = ((A[0], A[1]), (A[1], A[2])); b = ((B[0], B[1]), (B[1], B[2]))
    return sum((a[i][k]*b[j][l]*(psi[i][j]*psi[k][l]) for i in (0, 1) for j in (0, 1) for k in (0, 1)
                for l in (0, 1) if psi[i][j] and psi[k][l]), q3(0))

# ---------------------------------------------------------------- Claim 1: the finite list of conditions
def primitive(v):
    g = 0; L = 1
    for x in v: L = L*x.denominator//math.gcd(L, x.denominator)
    w = [int(x*L) for x in v]
    for x in w: g = math.gcd(g, x)
    return tuple(x//g for x in w) if g else tuple(w)
CUBE = list(itertools.product((0, 1), repeat=3))
def solve(M, y):
    n = len(M); A = [list(map(Fr, r))+[Fr(t)] for r, t in zip(M, y)]
    for i in range(n):
        p = next((r for r in range(i, n) if A[r][i] != 0), None)
        if p is None: return None
        A[i], A[p] = A[p], A[i]; A[i] = [x/A[i][i] for x in A[i]]
        for r in range(n):
            if r != i and A[r][i] != 0: A[r] = [x-A[r][i]*z for x, z in zip(A[r], A[i])]
    return [r[n] for r in A]
FREE = [(1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]   # g is normalised to 0 at 000, 100, 010, 001
def full(g4): d = dict(zip(FREE, g4)); return [Fr(d.get(v, 0)) for v in CUBE]
def reduce4(g):       # subtract the affine function that agrees with g at 000, 100, 010, 001
    d = dict(zip(CUBE, g)); c = d[0, 0, 0]; s = [d[1, 0, 0]-c, d[0, 1, 0]-c, d[0, 0, 1]-c]
    return tuple(Fr(d[v]-c-sum(a*b for a, b in zip(s, v))) for v in FREE)
def rank(rows):
    A = [list(map(Fr, r)) for r in rows]; rk = 0
    for c in range(len(A[0]) if A else 0):
        p = next((r for r in range(rk, len(A)) if A[r][c] != 0), None)
        if p is None: continue
        A[rk], A[p] = A[p], A[rk]
        for r in range(rk+1, len(A)):
            f = A[r][c]/A[rk][c]; A[r] = [x-f*y for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk
TET = {}
for S in itertools.combinations(range(8), 4):
    M = [[1]+list(CUBE[i]) for i in S]
    if solve(M, [0]*4) is None: continue
    # rows of the 8 linear forms g(v) - f_S(g)(v) in the four free coordinates
    forms = [[Fr(0)]*4 for _ in range(8)]
    for j in range(4):
        g = full([int(j == t) for t in range(4)]); f = solve(M, [g[i] for i in S])
        for v in range(8): forms[v][j] = g[v]-f[0]-sum(a*b for a, b in zip(f[1:], CUBE[v]))
    TET[S] = forms
def tri(g4):          # simplices of the regular subdivision, None if g is not generic
    T = []
    for S, F in TET.items():
        val = [sum(a*b for a, b in zip(F[v], g4)) for v in range(8) if v not in S]
        if min(val) > 0: T.append(S)
        elif min(val) == 0: return None
    return tuple(T)
def cone(T):
    I = sorted({primitive(TET[S][v]) for S in T for v in range(8) if v not in S})
    rays = set()
    for tr in itertools.combinations(I, 3):
        a, b, c = tr         # generalised cross product in dimension 4
        n = []
        for k in range(4):
            i = [t for t in range(4) if t != k]
            d = (a[i[0]]*(b[i[1]]*c[i[2]]-b[i[2]]*c[i[1]])-a[i[1]]*(b[i[0]]*c[i[2]]-b[i[2]]*c[i[0]])
                 +a[i[2]]*(b[i[0]]*c[i[1]]-b[i[1]]*c[i[0]]))
            n.append((-1)**k*d)
        if not any(n): continue
        for s in (1, -1):
            r = [s*x for x in n]
            if all(sum(p*q for p, q in zip(h, r)) >= 0 for h in I): rays.add(primitive([Fr(x) for x in r]))
    fac = []
    for h in I:
        t = [r for r in rays if sum(p*q for p, q in zip(h, r)) == 0]
        if t and rank(t) == 3: fac.append((h, t))
    return rays, fac
def claim1():
    AFF = {}     # the 22 functions and their affine pieces (constant, coefficients)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        e = lambda **k: None
        def aff(c, ci, cj, i=i, j=j): v = [0, 0, 0]; v[i], v[j] = ci, cj; return (c, *v)
        AFF['pair', i, j, 1, 1] = [aff(0, 0, 0), aff(-1, 1, 1)]
        AFF['pair', i, j, 1, 0] = [aff(0, 0, 0), aff(0, 1, -1)]
    for v in CUBE:
        lit = [((0,)+tuple(int(t == k) for t in range(3))) if v[k] else ((1,)+tuple(-int(t == k) for t in range(3))) for k in range(3)]
        AFF[('low',)+v] = [(0, 0, 0, 0), tuple(sum(l[t] for l in lit)-(2 if t == 0 else 0) for t in range(4))]
        AFF[('up',)+v] = [tuple(-x for x in l) for l in lit]
    at = lambda f, v: f[0]+sum(a*b for a, b in zip(f[1:], v))
    G = {k: [max(at(f, v) for f in P) for v in CUBE] for k, P in AFF.items()}
    ind = all(G[('low',)+v] == [int(u == v) for u in CUBE] and G[('up',)+v] == [-int(u == v) for u in CUBE] for v in CUBE)
    claim(1, ind and len(AFF) == 22, "22 functions: 6 pair products, 8 vertex indicators, 8 negated vertex indicators, each is the max of its pieces")
    ray = {primitive(reduce4(g)): k for k, g in G.items()}
    claim(1, len(ray) == 22, "they are 22 different rays modulo affine functions")
    start = (Fr(101, 37), Fr(-57, 41), Fr(29, 53), Fr(17, 97)); T0 = tri(start)
    todo = [T0]; seen = {T0}; used = set(); ok = True; cross = 0
    while todo:
        T = todo.pop(); rays, fac = cone(T)
        ok &= rank(list(rays)) == 4 and all(r in ray for r in rays); used |= rays
        for r in rays:       # on each simplex the interpolant of a ray is one of its pieces
            if r not in ray: continue
            k = ray[r]; g = G[k]
            for S in T:
                f = tuple(solve([[1]+list(CUBE[i]) for i in S], [g[i] for i in S])); ok &= f in [tuple(map(Fr, p)) for p in AFF[k]]
        inner = [sum(Fr(r[t]) for r in rays) for t in range(4)]
        for h, tight in fac:
            w = [Fr(1)+Fr(1, 7+3*i) for i in range(len(tight))]
            mid = [sum(c*r[t] for c, r in zip(w, tight)) for t in range(4)]; eps = Fr(1, 16); good = False
            for _ in range(60):
                T2 = tri([m-eps*x for m, x in zip(mid, inner)])
                if T2 is not None and all(sum(a*b for a, b in zip(TET[S][v], r)) >= 0 for S in T2 for v in range(8) for r in tight): good = True; break
                eps /= 2
            ok &= good and T2 != T; cross += 1
            if T2 not in seen: seen.add(T2); todo.append(T2)
    claim(1, ok, f"every cone of the secondary fan of the 3-cube is spanned by these rays ({len(seen)} cones, {cross} wall crossings, closed under crossing)")
    claim(1, len(seen) == 74 and used == set(ray), "74 cones (the known number of triangulations of the 3-cube), all 22 rays occur")
    done(1, "the 22 one-sided conditions suffice for a local model with a given q")

# ---------------------------------------------------------------- Claim 2: family 1
def claim2():
    b, e, y, x1, x2, a1, a2, aw = sp.symbols('b eta y x1 x2 a1 a2 aw', real=True)
    con = e**2+2*e+2*b**2-2                       # zero on the pair boundary
    z0 = lambda ex: sp.rem(sp.expand(ex), con, e) == 0
    # pair POVM: |n_i+n_j|=1, |n_i-n_j|=sqrt3, orthogonal
    claim(2, z0((2-e)**2-4*b**2-3*e**2), "pair POVM: (2-eta)^2 = 4b^2 + 3 eta^2 on the boundary, so all four elements have rank one")
    # tangent lemma, w = third axis, r=(x1,x2,y), a=(a1,a2,aw), C=c+aw
    c = sp.symbols('c', real=True); C = c+aw; E = a1**2+a2**2+aw**2-c**2; P = c+a1*x1+a2*x2+aw*y
    l = E*(1-y)/(2*C); lhs = l*(l+P)-E*(1-x1**2-x2**2-y**2)/4
    rhs = E/4*((x1+(1-y)*a1/C)**2+(x2+(1-y)*a2/C)**2)
    claim(2, sp.simplify(sp.together(lhs-rhs)) == 0, "tangent lemma: the difference is a sum of two squares (identity)")
    h = 2-e; e1 = e**2-((1-b)/2)**2; f1 = e**2-((1+b)/2)**2
    C1 = (1-b)/2+e*(3*e+2*b)/(4-2*e); C2 = (1+b)/2+e*(3*e-2*b)/(4-2*e)
    claim(2, z0(sp.cancel((C1-1)*2*h)-((5-3*b)*h-6+4*b-6*b**2)) and z0(sp.cancel((C2-1)*2*h)-((5+3*b)*h-6-4*b-6*b**2)), "C-1 and C'-1 reduce to linear expressions in eta")
    claim(2, sp.expand((9+5*b-6*b**2)**2-(3-2*b**2)*(5+3*b)**2-6*(1-b**2)*(1-9*b**2)) == 0, "C' >= 1 (and C >= 1 by b -> -b): 6(1-b^2)(1-9b^2) >= 0")
    claim(2, sp.expand(e1+f1-(2*e**2-(1+b**2)/2)) == 0 and (Q3(Fr(15, 2), Fr(-7, 2))-Fr(3, 2)).sign() < 0, "e+f <= (2-eta)/2 from 15/2 - 7 sqrt3/2 < 3/2")
    claim(2, sp.expand((9-2*b)**2-25*(3-2*b**2)-6*(3*b-1)**2) == 0, "5 eta/4 <= 1-|b|/2: 6(3|b|-1)^2 >= 0")
    claim(2, sp.expand(4*(3-2*b**2)-(3+b)**2-3*(1+b)*(1-3*b)) == 0 and sp.expand((2-b)**2-(3-2*b**2)-(1-b)*(1-3*b)) == 0, "eta >= (1+|b|)/2 and eta <= 1-|b|")
    # numerical tests
    rng = np.random.default_rng(5); X = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]
    ds = lambda v: sum(t*s for t, s in zip(v, X)); I2 = np.eye(2)
    n = np.array([[math.cos(2*k*math.pi/3), 0, math.sin(2*k*math.pi/3)] for k in (1, 2, 3)]); L8 = list(itertools.product((1, -1), repeat=3))
    pos = lambda A: np.clip(np.linalg.eigvalsh(A), 0, None).sum()
    def root(A): w, V = np.linalg.eigh(A); return [email redacted](np.sqrt(np.clip(w, 0, None)))@V.conj().T
    def proj(A): w, V = np.linalg.eigh(A); return V[:, w > 0]@V[:, w > 0].conj().T
    def model(bb, eta, r):
        x = n@r; T = .75*eta-.5; c, d = (1-bb)/2, (1+bb)/2; D = (1-r@r)
        L = [(-(c+eta*t)+math.sqrt(max(0, (c+eta*t)**2+D*(eta**2-c*c))))/2 for t in x]; M = [(-(d-eta*t)+math.sqrt(max(0, (d-eta*t)**2+D*(eta**2-d*d))))/2 for t in x]
        A = [(eta+2*bb)*(1-t)/4-u for t, u in zip(x, L)]; B = [(eta-2*bb)*(1+t)/4-u for t, u in zip(x, M)]
        t = max(0, T-min(B)); q = {}
        for l in L8:
            s = sum(l)
            q[l] = t if s == 3 else T-t if s == -3 else (eta+2*bb)*(1-x[l.index(-1)])/4-t if s == 1 else (eta-2*bb)*(1+x[l.index(1)])/4-(T-t)
        return q, min(A)-t, min(q.values())
    def response(q, MA, S, POV):     # can the distribution q be completed for this measurement of Bob
        m = len(POV); Ae = []; be = []
        for j, l in enumerate(L8): row = np.zeros(8*m); row[[j*m+o for o in range(m)]] = 1; Ae.append(row); be.append(q[l])
        for o in range(m):
            row = np.zeros(8*m); row[[j*m+o for j in range(8)]] = 1; Ae.append(row); be.append(np.trace(S@S@POV[o]).real if False else np.trace(S@POV[o]@S).real)
            for k in range(3):
                row = np.zeros(8*m); row[[j*m+o for j, l in enumerate(L8) if l[k] == 1]] = 1; Ae.append(row); be.append(np.trace(S@MA[k]@S@POV[o]).real)
        return linprog(np.zeros(8*m), A_eq=np.array(Ae), b_eq=be, bounds=(0, None), method='highs').status == 0
    worst = 1; feas = tot = 0
    for t in range(40000):
        bb = rng.uniform(-1/3, 1/3); eta = math.sqrt(3-2*bb*bb)-1; v = rng.normal(size=3); v[1] *= rng.integers(0, 2)
        r = v/np.linalg.norm(v)*rng.uniform(0, 1)**rng.choice([.05, .3, 1]); q, gap, mn = model(bb, eta, r); worst = min(worst, gap, mn)
    claim(2, worst > -1e-9, f"numerical test: 40000 random (b, r), smallest margin of the constructed q {worst:.1e}")
    for t in range(150):
        bb = rng.uniform(-1/3, 1/3)*.999; eta = math.sqrt(3-2*bb*bb)-1; v = rng.normal(size=3); r = v/np.linalg.norm(v)*rng.uniform(0, .98); q, _, _ = model(bb, eta, r)
        S = root((I2+ds(r))/2); MA = [((1+bb)*I2+eta*ds(u))/2 for u in n]; PV = []
        for m in (2, 3, 4, 5):
            g = [root(np.eye(2)*0+(lambda z: [email redacted]().T)(rng.normal(size=(2, 1))+1j*rng.normal(size=(2, 1)))) for _ in range(m)]
            W = np.linalg.inv(root(sum([email redacted]().T for x in g))); PV.append([W@[email redacted]().T@W for x in g])
        for i, j in ((0, 1), (0, 2), (1, 2)):
            for s in (1, -1): p = proj(S@(MA[i]-I2/2+s*(MA[j]-I2/2))@S); PV.append([p, I2-p])
        for l in L8: p = proj(S@(sum(MA[k] if l[k] > 0 else I2-MA[k] for k in range(3))-2*I2)@S); PV.append([p, I2-p])
        for pv in PV: tot += 1; feas += response({k: v for k, v in q.items()}, MA, S, pv)
    claim(2, feas == tot, f"numerical test: Bob's responses exist in {feas} of {tot} linear programs (random and optimal measurements)")
    bb, eta = 0., .9; r = np.zeros(3); S = root(I2/2); MA = [(I2+eta*ds(u))/2 for u in n]; p = proj(S@(MA[0]+MA[1]-I2)@S)
    q = {l: 1/8 for l in L8}
    claim(2, not response(q, MA, S, [p, I2-p]), "negative control: a product q at b = 0, eta = 0.9 is rejected by the same linear program")
    done(2, "family 1 is local on the whole pairwise compatible range")

# ---------------------------------------------------------------- family 2: common tools
# axes u1, u2, u3 at -60, 0, 60 degrees from e_z, n1 = u1, n2 = -u2, n3 = u3
UX = [Q3(0, Fr(-1, 2)), q3(0), Q3(0, Fr(1, 2))]; UZ = [q3(Fr(1, 2)), q3(1), q3(Fr(1, 2))]
ID = mat(1, 0, 0)
def effects(b, eta, flip=True):        # positive effects of family 2, from the definition b_k = (-1)^k b
    E = []
    for k in (1, 2, 3):
        s = 1 if k != 2 else -1; bk = (-1)**k*q3(b); nx, nz = s*UX[k-1], s*UZ[k-1]
        E.append(mat(Fr(1, 2)*(1+bk), Fr(1, 2)*q3(eta)*nx, Fr(1, 2)*q3(eta)*nz))
    return E
def bell(c, n1, n2, n3, p): return n1*(c[1]-c[0])+n2*(c[2]-c[0])+n3*(1-c[0]-c[1]-c[2])-p*c[1]-(1-p)*c[2]-1+c[0]
def local_max(bias=0): return max(bell(c, *d)+bias for c in itertools.product((0, 1), repeat=3) for d in itertools.product((0, 1), repeat=4))
def pairs_ok(b, eta):
    """explicit joint POVMs of the pairs, exact. Returns True when all elements are positive and marginals agree."""
    b, eta = q3(b), q3(eta); E = effects(b, eta); F = [E[0], sub(ID, E[1]), E[2]]; ok = True
    for i, j in ((0, 1), (1, 2), (0, 2)):
        zero = mat(0, 0, 0); cand = [zero]
        if (i, j) != (0, 2):        # G(click, click) = (sqrt3 eta - 2b)(1 + m.sigma)/4, m along u_i + u_j
            g = Fr(1, 4)*(R3*eta-2*b); th = Fr(1, 3)*R3; cand.append(mat(g, g*th*(UX[i]+UX[j]), g*th*(UZ[i]+UZ[j])))
        ok &= any(psd(G) and psd(sub(F[i], G)) and psd(sub(F[j], G)) and psd(add(ID, scal(-1, F[i]), scal(-1, F[j]), G)) for G in cand)
    return ok
def ratproj(M):      # rational projector close to the positive eigenprojector of a float matrix
    w, V = np.linalg.eigh(M); v = V[:, 1]
    if abs(v[0]) < 1e-9: return mat(Fr(1, 2), 0, Fr(-1, 2))
    t = Fr(float(v[1]/v[0])).limit_denominator(10**4); d = 1+t*t; return (q3(1/d), q3(t/d), q3(t*t/d))
def violation(b, eta, psi):
    E = effects(b, eta); F = [E[0], sub(ID, E[1]), E[2]]; p = np.diag([float(psi[0][0]), float(psi[1][1])])
    X = [sub(F[1], F[0]), sub(F[2], F[0]), sub(sub(sub(ID, F[0]), F[1]), F[2]), sub(F[2], F[1])]
    N = [ratproj([email redacted]([[float(x[0]), float(x[1])], [float(x[1]), float(x[2])]])@p) for x in X]
    assert all(psd(m) and psd(sub(ID, m)) for m in N)
    # Bell value from the joint probabilities p(click_k, outcome 1 | k, y)
    J = lambda k, y: ev(F[k], N[y], psi); m = lambda y: ev(ID, N[y], psi); a = lambda k: ev(F[k], ID, psi); nn = ev(ID, ID, psi)
    B = J(1, 0)-J(0, 0)+J(2, 1)-J(0, 1)+m(2)-J(0, 2)-J(1, 2)-J(2, 2)-J(1, 3)-a(2)+J(2, 3)-nn+a(0)
    return B, B*(1/nn.a), N

def claim3():
    b0, e0 = Q3(-3, 2), Q3(4, -2)
    claim(3, local_max() == 0, "the Bell functional has local maximum 0 (128 deterministic strategies)")
    claim(3, (b0+e0-1).sign() == 0, "b = 2 sqrt3 - 3 and eta = 4 - 2 sqrt3 satisfy b + eta = 1")
    claim(3, pairs_ok(b0, e0), "all three pairs have explicit joint POVMs (exact)")
    claim(3, not pairs_ok(b0-Fr(1, 100), e0+Fr(1, 100)), "negative control: the same joint POVMs fail at eta + 1/100")
    B, v, N = violation(b0, e0, [[Fr(72), Fr(0)], [Fr(0), Fr(161)]])
    claim(3, B.sign() > 0 and (v-Fr(178, 100000)).sign() > 0, f"state proportional to 72|00> + 161|11>, rational projectors, exact value > 0.00178 (about {float(v):.7f})")
    B2, v2, _ = violation(b0+Fr(1, 100), e0-Fr(1, 100), [[Fr(72), Fr(0)], [Fr(0), Fr(161)]])
    claim(3, B2.sign() < 0, "negative control: at eta - 1/100 on the edge the same recipe gives a negative value")
    # closed form
    s = lambda x: sp.sqrt(x); V = ((2-s(3))*(2*s(6)+s(15))+5*s(3)-11)/6; rho = sp.Rational(-2, 3); eta = 4-2*s(3); tau = (3*(2*s(3)-3)-1)/2
    claim(3, sp.simplify(sp.expand((tau-eta*rho)**2+(1-rho**2)*(eta**2-tau**2))-sp.Rational(4, 9)) == 0, "the square root in the closed form equals 2/3")
    W = eta*(s(4-3*rho**2)+s(3*(1-rho**2)))/4+((tau-eta*rho)+sp.Rational(2, 3))/2-1
    claim(3, sp.simplify(sp.expand(W-V)) == 0 and 1859**2 > 30*336**2, f"closed form [(2-sqrt3)(2 sqrt6+sqrt15)+5 sqrt3-11]/6 = {float(V):.7f} > 0, from 1859^2 > 30*336^2")
    done(3, "family 2 contains an exact violating member at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3")

def claim4():
    for b, eta, a, c in ((Fr(9, 20), Fr(1093, 2000), 72, 157), (Fr(23, 50), Fr(539, 1000), 72, 160)):
        B, v, N = violation(b, eta, [[Fr(a), Fr(0)], [Fr(0), Fr(c)]])
        claim(4, b+eta < 1 and pairs_ok(b, eta), f"b = {b}, eta = {eta}: interior point, all pairs jointly measurable (exact)")
        claim(4, B.sign() > 0, f"b = {b}, eta = {eta}: exact Bell value positive (about {float(v):.6f})")
    claim(4, not pairs_ok(Fr(9, 20), Fr(547, 1000)), "negative control: the pair construction fails above the pair boundary")
    done(4, "rational violating members with |b| + eta < 1")

# ---------------------------------------------------------------- Claim 5: a whole curve, outward rounded intervals
SC = 10**24
class Iv:             # [lo, hi]/SC with integers
    def __init__(s, lo, hi): s.lo, s.hi = lo, hi
    @staticmethod
    def of(x, y=None): y = x if y is None else y; return Iv(math.floor(Fr(x)*SC), math.ceil(Fr(y)*SC))
    def __add__(s, o): o = iv(o); return Iv(s.lo+o.lo, s.hi+o.hi)
    __radd__ = __add__
    def __neg__(s): return Iv(-s.hi, -s.lo)
    def __sub__(s, o): return s+(-iv(o))
    def __rsub__(s, o): return iv(o)-s
    def __mul__(s, o):
        o = iv(o); p = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]; return Iv(min(p)//SC, -((-max(p))//SC))
    __rmul__ = __mul__
    def sqrt(s):
        assert s.lo >= 0; r = math.isqrt(s.hi*SC); return Iv(math.isqrt(s.lo*SC), r+(r*r < s.hi*SC))
def iv(x): return x if isinstance(x, Iv) else Iv.of(x)
S3 = iv(3).sqrt(); HALF = Fr(1, 2)
def etaP(b): return S3-(1+2*b*b).sqrt()
def Vfun(b, eta, rho):
    tau = HALF*(3*b-1); T = tau-eta*rho; d = 1-rho*rho
    return Fr(1, 4)*eta*((4-3*rho*rho).sqrt()+S3*d.sqrt())+HALF*(T+(T*T+d*(eta*eta-tau*tau)).sqrt())-1
def claim5():
    import mpmath as mp
    mp.mp.dps = 50; random.seed(3); ok = True
    for _ in range(3000):
        b = Fr(random.randint(0, 10**6), 2*10**6); r = Fr(random.randint(-10**6, 10**6), 10**6); e = Fr(random.randint(0, 10**6), 10**6)
        m = lambda x: mp.mpf(x.numerator)/x.denominator
        B, R, E = m(b), m(r), m(e); tau = (3*B-1)/2; T = tau-E*R; rad = T*T+(1-R*R)*(E*E-tau*tau)
        p = etaP(iv(b)); ok &= p.lo <= (mp.sqrt(3)-mp.sqrt(1+2*B*B))*SC <= p.hi
        if rad > 1e-9:
            v = Vfun(iv(b), iv(e), iv(r)); w = E*(mp.sqrt(4-3*R*R)+mp.sqrt(3*(1-R*R)))/4+(T+mp.sqrt(rad))/2-1; ok &= v.lo <= w*SC <= v.hi
    for z in (Fr(0), Fr(1, 10**24), Fr(10**12)): u = iv(z).sqrt(); ok &= u.lo <= mp.sqrt(mp.mpf(z.numerator)/z.denominator)*SC <= u.hi
    claim(5, ok, "enclosures contain the 50 digit values at 3000 random points and at extreme arguments")
    lo, hi, n = Fr(43, 100), Fr(469, 1000), 12000; mn = None; good = True; pos = True
    for i in range(n):
        x, y = lo+(hi-lo)*i/n, lo+(hi-lo)*(i+1)/n; b = Iv.of(x, y); rho = Fr(-1, 100)*(21+97*b)
        # eta* = min(sqrt3 - sqrt(1+2b^2), 1-b), both branches where the cell meets the corner b0 = 2 sqrt3 - 3
        br = ([etaP(b)] if (Q3(-3, 2)-x).sign() >= 0 else [])+([1-b] if (Q3(-3, 2)-y).sign() <= 0 else [])
        for eta in br:
            v = Vfun(b, eta, rho); good &= v.lo > 0; mn = v.lo if mn is None else min(mn, v.lo)
            pos &= (eta-b).lo > 0 and (2*b-eta).lo > 0
    claim(5, good, f"V(b, eta*(b), -(21+97b)/100) > 0 on [0.43, 0.469], {n} cells, smallest lower bound {mn/SC:.2e}")
    claim(5, pos, "b < eta* < 2b on the interval (used for the pair 1, 3)")
    b, e = sp.symbols('b eta'); r3 = sp.sqrt(3)
    claim(5, sp.expand(((2-r3*e)**2-4*b**2-e**2)-2*((e-r3)**2-1-2*b**2)) == 0, "pair 1, 2: the POVM is tight exactly at eta = sqrt3 - sqrt(1+2b^2)")
    claim(5, Vfun(iv(Fr(42, 100)), etaP(iv(Fr(42, 100))), iv(Fr(-617, 1000))).hi < 0, "negative control: the value is negative at b = 0.42")
    # the closed form agrees with the operator expression (numerical test)
    rng = np.random.default_rng(1); err = 0
    for _ in range(300):
        bb, ee, rr = rng.uniform(.3, .5), rng.uniform(.5, .55), rng.uniform(-.95, .95)
        S = np.diag(np.sqrt([(1+rr)/2, (1-rr)/2])); f = lambda M: np.array([[float(M[0]), float(M[1])], [float(M[1]), float(M[2])]])
        E = effects(Fr(bb), Fr(ee)); F = [f(E[0]), np.eye(2)-f(E[1]), f(E[2])]; L = lambda M: np.clip(np.linalg.eigvalsh(S@M@S), 0, None).sum()
        w = L(F[1]-F[0])+L(F[2]-F[0])+L(np.eye(2)-sum(F))+L(F[2]-F[1])-np.trace(S@F[2]@S)-1+np.trace(S@F[0]@S)
        t = (3*bb-1)/2; T = t-ee*rr; V = ee*(math.sqrt(4-3*rr*rr)+math.sqrt(3-3*rr*rr))/4+(T+math.sqrt(T*T+(1-rr*rr)*(ee*ee-t*t)))/2-1; err = max(err, abs(w-V))
    claim(5, err < 1e-10, f"numerical test: closed form against eigenvalues, largest difference {err:.1e}")
    done(5, "for every b in [0.43, 0.469] family 2 has violating members in the regime")

if __name__ == '__main__':
    for f in (claim1, claim2, claim3, claim4, claim5): f()
    ok = all(RESULT.values()) and len(RESULT) == 5
    print('ALL CLAIMS PASS' if ok else 'SOME CLAIM FAILED'); sys.exit(0 if ok else 1)
E
cd out; export OMP_NUM_THREADS=1; time python3 -I verify.py > check_output.txt 2>&1; tail -60 check_output.txt | cut -c1-230
````

### TOOL RESULT  2026-12-25T12:28:05

````
real	0m7.465s
user	0m7.984s
sys	0m0.215s
  [ok] 22 functions: 6 pair products, 8 vertex indicators, 8 negated vertex indicators, each is the max of its pieces
  [ok] they are 22 different rays modulo affine functions
  [ok] every cone of the secondary fan of the 3-cube is spanned by these rays (74 cones, 304 wall crossings, closed under crossing)
  [ok] 74 cones (the known number of triangulations of the 3-cube), all 22 rays occur
CLAIM 1: PASS  the 22 one-sided conditions suffice for a local model with a given q

  [ok] pair POVM: (2-eta)^2 = 4b^2 + 3 eta^2 on the boundary, so all four elements have rank one
  [ok] tangent lemma: the difference is a sum of two squares (identity)
  [ok] C-1 and C'-1 reduce to linear expressions in eta
  [ok] C' >= 1 (and C >= 1 by b -> -b): 6(1-b^2)(1-9b^2) >= 0
  [ok] e+f <= (2-eta)/2 from 15/2 - 7 sqrt3/2 < 3/2
  [ok] 5 eta/4 <= 1-|b|/2: 6(3|b|-1)^2 >= 0
  [ok] eta >= (1+|b|)/2 and eta <= 1-|b|
  [ok] numerical test: 40000 random (b, r), smallest margin of the constructed q 0.0e+00
  [ok] numerical test: Bob's responses exist in 2700 of 2700 linear programs (random and optimal measurements)
  [ok] negative control: a product q at b = 0, eta = 0.9 is rejected by the same linear program
CLAIM 2: PASS  family 1 is local on the whole pairwise compatible range

  [ok] the Bell functional has local maximum 0 (128 deterministic strategies)
  [ok] b = 2 sqrt3 - 3 and eta = 4 - 2 sqrt3 satisfy b + eta = 1
  [ok] all three pairs have explicit joint POVMs (exact)
  [ok] negative control: the same joint POVMs fail at eta + 1/100
  [ok] state proportional to 72|00> + 161|11>, rational projectors, exact value > 0.00178 (about 0.0017823)
  [ok] negative control: at eta - 1/100 on the edge the same recipe gives a negative value
  [ok] the square root in the closed form equals 2/3
  [ok] closed form [(2-sqrt3)(2 sqrt6+sqrt15)+5 sqrt3-11]/6 = 0.0017824 > 0, from 1859^2 > 30*336^2
CLAIM 3: PASS  family 2 contains an exact violating member at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3

  [ok] b = 9/20, eta = 1093/2000: interior point, all pairs jointly measurable (exact)
  [ok] b = 9/20, eta = 1093/2000: exact Bell value positive (about 0.000905)
  [ok] b = 23/50, eta = 539/1000: interior point, all pairs jointly measurable (exact)
  [ok] b = 23/50, eta = 539/1000: exact Bell value positive (about 0.001534)
  [ok] negative control: the pair construction fails above the pair boundary
CLAIM 4: PASS  rational violating members with |b| + eta < 1

  [ok] enclosures contain the 50 digit values at 3000 random points and at extreme arguments
  [ok] V(b, eta*(b), -(21+97b)/100) > 0 on [0.43, 0.469], 12000 cells, smallest lower bound 1.57e-04
  [ok] b < eta* < 2b on the interval (used for the pair 1, 3)
  [ok] pair 1, 2: the POVM is tight exactly at eta = sqrt3 - sqrt(1+2b^2)
  [ok] negative control: the value is negative at b = 0.42
  [ok] numerical test: closed form against eigenvalues, largest difference 3.6e-16
CLAIM 5: PASS  for every b in [0.43, 0.469] family 2 has violating members in the regime

ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-25T12:28:19

````
command:
cd /WORK; date -u
sed -i 's/np.trace(S@S@POV\[o\]).real if False else np.trace(S@POV\[o\]@S).real/np.trace(S@POV[o]@S).real/' out/verify.py
echo "13:xx both families settled, out/verify.py passes 5 claims. Optional: exact window of family 2 (scripts/f2win.py), then write up." >> notes.md
cat > scripts/f2win.py <<'E'
# is max_rho V the exact threshold of family 2? LP slack over the disc just below / above the V threshold
import sys; sys.path.insert(0,'scripts')
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from num import mx,brentq
from probe1 import slack,biases
def job(a):
    b,kind=a; bv=biases(2,b); s3=3**.5
    top=min(s3-np.sqrt(1+2*b*b),1-b,np.sqrt(3-2*b*b)-1)
    if mx(b,top)[0]>0: th=brentq(lambda e:mx(b,e)[0],top-.02,top); e=th-2e-5 if kind else th+2e-5
    else: th=None; e=top
    out=[]
    for R in np.linspace(0,.995,17):
        for ph in np.linspace(-90,90,25): # reflection symmetry about n2
            t=np.radians(240+ph) if True else 0
            for s in (1,-1): out.append((slack(bv,e,s*R*np.array([np.cos(t),np.sin(t),0])),s*R,t))
    out.sort(); best=(9,)
    for s,R,t in out[:3]:
        m=minimize(lambda v:slack(bv,e,min(max(v[0],-.9999),.9999)*np.array([np.cos(v[1]),np.sin(v[1]),0])),[R,t],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-12,maxfev=250))
        best=min(best,(m.fun,m.x[0],np.degrees(m.x[1])))
    return b,th,top,kind,out[0][0],best
if __name__=='__main__':
    jobs=[(b,k) for b in(.05,.15,.25,.35,.40,.42,.4275,.475,.5,.6,.8) for k in(1,)]+[(b,k) for b in(.43,.44,.45,.46,.4641,.466,.468) for k in(1,0)]
    with Pool(26) as p:
        for x in p.imap(job,jobs): print(x[0],x[1] and round(x[1],6),round(x[2],6),'below' if x[3] else 'above','%.2e'%x[4],'%.2e r=%.3f ang=%.1f'%x[5],flush=True)
E
time OMP_NUM_THREADS=1 timeout 280 python3 scripts/f2win.py 2>&1 | grep -v sanity | tail -26
````

### TOOL CALL WebSearch  2026-12-25T12:28:20

````
query:
biased trine qubit measurements pairwise jointly measurable triplewise incompatible bipartite Bell nonlocality local model I3422 violation 2026

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T12:28:20

````
query:
github.io OR Zenodo "biased trine" Bell locality exact Specker scenario qubit POVMs I3322 not violated nonlocal answer open question Yadavalli Andrejic Kunjwal

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T12:28:21

````
query:
one-sided Bell polytope three binary measurements necessary and sufficient conditions all Bob measurements qubit local hidden variable Steffinlongo secondary polytope cube

mode:
standard
````

### TOOL RESULT  2026-12-25T12:28:22

````
Fri Dec 25 12:28:19 UTC 2026
0.3333333333333333 final slack 0.33333333333333315
0.05 None 0.729554 below 6.11e-06 -0.00e+00 r=0.136 ang=210.0
0.15 None 0.709798 below 1.48e-05 -0.00e+00 r=0.389 ang=210.0
0.25 None 0.671391 below 5.03e-05 -0.00e+00 r=0.597 ang=210.0
0.35 None 0.616255 below 2.48e-06 -0.00e+00 r=0.751 ang=210.0
0.4 None 0.583138 below 2.02e-08 -0.00e+00 r=0.808 ang=210.0
0.42 None 0.568951 below 7.31e-05 -0.00e+00 r=0.828 ang=210.0
0.4275 None 0.563499 below 2.26e-06 -0.00e+00 r=0.835 ang=210.0
0.475 None 0.525 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.5 None 0.5 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.6 None 0.4 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.8 None 0.2 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.43 0.561563 0.561666 below 8.91e-06 6.28e-06 r=0.627 ang=240.0
0.43 0.561563 0.561666 above -4.57e-06 -7.85e-06 r=0.627 ang=240.0
0.44 0.553765 0.554256 below 2.66e-05 6.28e-06 r=0.637 ang=240.0
0.44 0.553765 0.554256 above 1.40e-05 -7.85e-06 r=0.637 ang=240.0
0.45 0.545914 0.546724 below 6.12e-05 6.27e-06 r=0.647 ang=240.0
0.45 0.545914 0.546724 above 4.86e-05 -7.84e-06 r=0.647 ang=240.0
0.46 0.538008 0.539071 below 7.56e-05 6.26e-06 r=0.657 ang=240.0
0.46 0.538008 0.539071 above 6.31e-05 -7.83e-06 r=0.657 ang=240.0
0.4641 0.53475 0.5359 below 5.67e-05 6.26e-06 r=0.661 ang=240.0
0.4641 0.53475 0.5359 above 4.42e-05 -7.83e-06 r=0.661 ang=240.0
0.466 0.533237 0.534 below 4.90e-05 6.26e-06 r=0.663 ang=240.0
0.466 0.533237 0.534 above 3.65e-05 -7.83e-06 r=0.663 ang=240.0
0.468 0.531643 0.532 below 4.15e-05 6.26e-06 r=0.665 ang=240.0
0.468 0.531643 0.532 above 2.90e-05 -7.82e-06 r=0.665 ang=240.0

real	0m3.255s
user	1m20.561s
sys	0m2.980s
````

### TOOL CALL Bash  2026-12-25T12:28:23

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 2612.17107 2>&1 | cut -c1-160 | head -60; python3 -I $P 2008.10100 --grep "Eq. 3[3-9]\|S3\|36\|42\|family of POVMs\|do not find\|numerical" 2>&1 | cut -c1-260 | head -24
````

### TOOL RESULT  2026-12-25T12:28:28

````
Web search results for query: "biased trine qubit measurements pairwise jointly measurable triplewise incompatible bipartite Bell nonlocality local model I3422 violation 2026"

Links: [{"title":"All Incompatible Measurements on Qubits Lead to Multiparticle Bell Nonlocality","url":"https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.134.200201"},{"title":"All incompatible measurements on qubits lead to multiparticle Bell nonlocality","url":"https://arxiv.org/pdf/2403.10564"},{"title":"All incompatible measurements on qubits lead to multiparticle Bell nonlocality","url":"https://arxiv.org/html/2403.10564v4"},{"title":"Generalising the Horodecki criterion to nonprojective qubit measurements","url":"https://arxiv.org/pdf/2109.09890"},{"title":"All Incompatible Measurements on Qubits Lead to Multiparticle Bell Nonlocality","url":"https://dx.doi.org/10.1103/PhysRevLett.134.200201"},{"title":"Limitations on sharing Bell nonlocality between sequential pairs of observers","url":"https://arxiv.org/pdf/2102.11574"},{"title":"The Simplest Demonstrations of Quantum Nonlocality","url":"https://arxiv.org/pdf/1103.0306"},{"title":"(PDF) Bell inequalities with three ternary-outcome measurements - from theory to experiments","url":"https://www.researchgate.net/publication/284219709_Bell_inequalities_with_three_ternary-outcome_measurements_-_from_theory_to_experiments"},{"title":"Bipartite Bell inequalities with three ternary-outcome measurements—from theory to experiments - IOPscience","url":"https://iopscience.iop.org/article/10.1088/1367-2630/18/3/035001"}]

The search turned up the key background on trine measurements, but nothing specific to I3422 or 2026 work.

- **Core result:** A PRL paper and its arXiv version, "All incompatible measurements on qubits lead to multiparticle Bell nonlocality," argue that any set of incompatible measurements on qubits leads to a violation of a suitable Bell inequality in a multiparticle scenario. The bipartite case is different: the paper notes that incompatible measurements exist that are useless for Bell nonlocality in bipartite scenarios.
- **Trine measurements:** The paper treats the trine family as a test case. It reports that the CHSH operator's maximal eigenvalue exceeds 2 only when η is above about 0.8694, where η is the sharpness parameter. Its bipartite Bell-local threshold is about 0.8409. Per Reference [31], the trine set is incompatible but Bell local for all and all sets of POVMs.
- **Three-party case:** For three parties, the paper gives a numerical bound, noting that for η=0.8007, the behaviour is Bell nonlocal, hence the three-party threshold is below 0.8007. It also says it is likely that the bipartite Bell nonlocality of the trine is 1, and more parties are needed to superactivate it.
- **Biased measurements:** A separate paper reports that biased measurements may outperform unbiased ones for a fixed set of measurement strengths, including cases where CHSH is violated via biased measurements but not via unbiased ones.

I found no source on the I3422 inequality or on a 2026 result about biased trine measurements, so I can't confirm whether that specific combination has been studied. A narrower search on "I3422 Bell inequality" or "triplewise incompatible qubit measurements 2026" might find it.


````

### TOOL RESULT  2026-12-25T12:28:28

````
Web search results for query: "one-sided Bell polytope three binary measurements necessary and sufficient conditions all Bob measurements qubit local hidden variable Steffinlongo secondary polytope cube"

Links: [{"title":"An alternative approach to nonlocality: The one-sided Bell polytope","url":"https://arxiv.org/pdf/2612.17107"},{"title":"Incompatibility of quantum measurements","url":"https://en.wikipedia.org/wiki/Incompatibility_of_quantum_measurements"},{"title":"All tight multipartite Bell correlation inequalities for three dichotomic observables per observer","url":"https://ar5iv.labs.arxiv.org/html/quant-ph/0611086"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1312.6470.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1510.06722"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2005.08687"},{"title":"Complete list of Bell inequalities with four binary settings","url":"https://arxiv.org/pdf/1811.11820"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1402.6914"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2005.08687"},{"title":"All CHSH polytopes","url":"https://ar5iv.arxiv.org/html/1402.6914"}]

I ran one search. It didn't surface anything on Steffinlongo's secondary polytope or a cube-based characterization, so those parts of your query remain unverified.

- **Most relevant paper:** An arXiv preprint, "An alternative approach to nonlocality: The one-sided Bell polytope" (arXiv 2612.17107), fixes a distribution over Alice's deterministic strategies and asks which correlations Bob can reproduce locally. A behaviour is local if and only if there exists a distribution q that reproduces Alice's marginals, such that the correlations of every setting of Bob lie in this one-sided Bell polytope. The paper states that the one-sided Bell polytope is a zonotope whenever Bob has binary outcomes. It also says it derives the locality linear program for binary measurements of Bob. This is the closest match to your query.

- **Incompatibility background:** Wikipedia's entry on incompatibility of quantum measurements says that for three two-outcome qubit POVMs, it was proved that they are compatible if and only if a set of conditions holds. The conditions themselves were stripped from the extracted text, so I can't report them. The entry cites Yu (2013) as the source.

- **Related local-model result:** Quintino et al. (arXiv 1510.06722) construct a local hidden variable model for an incompatible set of qubit measurements. That is a different setting from a full Bell-polytope characterization, but it bears on the question of whether incompatible qubit measurements can admit local models.

- **Gaps:** Nothing retrieved addresses the Steffinlongo secondary polytope or a cube-based description. A follow-up search on "Steffinlongo" with "secondary polytope Bell" or the 2612.17107 paper's section on binary Bob measurements would be the next step.


````

### TOOL RESULT  2026-12-25T12:28:28

````
Web search results for query: "github.io OR Zenodo "biased trine" Bell locality exact Specker scenario qubit POVMs I3322 not violated nonlocal answer open question Yadavalli Andrejic Kunjwal"

Links: [{"title":"Qualitative equivalence between incompatibility and Bell nonlocality","url":"https://arxiv.org/html/2008.10100v3"},{"title":"Joint measurability structures realizable with qubit measurements: incompatibility via marginal surgery","url":"https://arxiv.org/pdf/2003.00785"},{"title":"Local perception operators and classicality: new tools for old tests","url":"https://arxiv.org/pdf/2511.00314"},{"title":"The I3322 quantum value is attained spatially but not in finite dimension","url":"https://arxiv.org/pdf/2609.05555"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1806.09232"},{"title":"Measurement incompatibility does not give rise to Bell violation in general","url":"https://ar5iv.labs.arxiv.org/html/1705.10069"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2008.10100"},{"title":"Joint Measurability, Einstein-Podolsky-Rosen Steering, and Bell Nonlocality","url":"https://arxiv.org/pdf/1406.6976"},{"title":"Hidden Steering Nonlocality in Quantum Networks","url":"https://arxiv.org/pdf/2303.11902"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1010.1273v4"}]

The search didn't turn up the specific paper or Zenodo/github.io record you're after, and I didn't use the OR operators or the author names, so those results are general.

- **Trine POVMs in a Specker scenario:** One source gives the trine case explicitly. Three equatorial qubit POVMs are pairwise jointly measurable up to η = √3 − 1, but all three are jointly measurable only up to η = 2/3, so Specker's scenario holds for η between those values. Consider three POVMs in an equatorial plane of the Bloch ball equiangularly separated. These are the so-called trine spin POVMs. Specker's scenario is realized for η in the interval (2/3, √3 − 1].
- **Bell violation by a planar hollow triangle:** A 2014 paper (arXiv:1406.6976) reports that a simple hollow triangle, featuring only co-planar POVM elements, can violate the Bell inequality I3322, with a critical η of about 0.9375 for n = 3. This directly conflicts with the premise of your query that I3322 is not violated.
- **Open question on Bell nonlocality from incompatibility:** A 2020 paper (arXiv:2008.10100) states that Specker's scenario admits a set of POVMs that do not violate any Bell inequality, yet it also admits sets of POVMs that do violate a Bell inequality. The same paper frames the broader question of whether all incompatibility leads to Bell nonlocality.
- **Status of I3322:** A 2026 preprint (arXiv:2609.05555) says a 2026 work co-authored by Vértesi still treats the I3322 infinite-dimensional optimum as unresolved.

I found nothing on the "biased trine" construction, the Yadavalli/Andrejic/Kunjwal work, or a Zenodo or github.io record. A follow-up search with those specific terms would be needed to check whether that exact result exists.


````

### TOOL RESULT  2026-12-25T12:28:28

````
cache file: /PAPERS/2612.17107.txt (1804 lines)
# An alternative approach to nonlocality: The one-sided Bell polytope

arXiv:2612.17107 (fetched 2026-12-25)

## Abstract

Local correlations are usually described by the local polytope, the set of correlations that admit a local hidden-variable model. Its facets are the tight Bell 

Full text source: arxiv html

section headings:
   11: # An alternative approach to nonlocality: The one-sided Bell polytope
   23: ###### Abstract
   27: ## I Introduction
   41: ## II Preliminaries
   80: ## III Two outcomes for Bob
  143: #### (3,2,2) Example.
  227: #### (3,2,2) Example.
  256: ## IV Two explicit examples
  258: ### IV.1 A local example
  435: ### IV.2 A nonlocal example
  570: ## V Arbitrary number of outcomes for Bob
  612: ## VI Fixed quantum measurements of Alice
  646: ## VII Three noisy Pauli measurements
  703: ###### Result 1 .
  709: ## VIII Discussion
  719: ## Code and data availability
  723: ## Acknowledgment
  728: ## AI use disclosure
  732: ## References
 1309: ## Appendix A Enumeration of the facet normals
 1313: #### Cone of normals.
 1331: #### Extreme rays and facets.
 1345: #### $(3,2,k_{B})$ Example.
 1365: ## Appendix B Facet normals of the (3,2,2) and (3,2,3) scenarios
 1635: ## Appendix C Proof of Result 1
 1674: #### Pair conditions.
 1697: #### Triple conditions.
 1757: #### Upper bounds.
````

### TOOL CALL Bash  2026-12-25T12:28:39

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 2008.10100 --lines 611-780 | grep -v '^ *[0-9]*: *$' | cut -c1-420 | head -75; echo; sed -n 1,45p scripts/prior_equiv.py; cat runs/prior_equiv.log
````

### TOOL RESULT  2026-12-25T12:28:39

````
611: ## III Bell violations in the $3$-Specker scenario
  613: We investigate the ability of three qubit POVMs with coplanar Bloch vectors to violate the $I_{3322}$ Bell inequality [ 3 ] in the $3$-Specker scenario. In Ref. [ 1 ] it was shown that following set of trine spin POVMs form a $3$-Specker scenario but never violate a Bell inequality (thus showing that incompatibility does not imply Bell nonlocality):
  615: $\displaystyle\forall k\in\{1,2,3\},\hskip 5.0pt$
  616: $\displaystyle x_{k}\in\{-1,+1\}:$
  618: $\displaystyle E_{k}(x_{k})$
  619: $\displaystyle=\frac{1}{2}\left(I+0.67x_{k}\vec{n}_{k}\cdot\vec{\sigma}\right),$
  621: $\displaystyle\textrm{where }\vec{n}_{k}$
  622: $\displaystyle=\cos\frac{2k\pi}{3}\vec{e}_{x}+\sin\frac{2k\pi}{3}\vec{e}_{z},$
  624: $\displaystyle\textrm{and }\vec{e}_{x}$
  625: $\displaystyle=(1,0,0),\vec{e}_{z}=(0,0,1),\vec{\sigma}=(\sigma_{x},\sigma_{y},\sigma_{z}).$
  627: (32)
  629: This inspires us to look at two families of POVMs to which the set in Eq. ( 32 ) belongs, i.e. , to two generalizations of Eq. ( 32 ). In both of these generalizations we keep the trine directions but we introduce a global purity parameter $\eta\in[0,1]$ and a bias $b\in[-1,1]$ such that $|b|\leq 1-\eta$. Since bias introduces a preferred orientation along the Bloch line there are two ways to assign biases pro
  631: $\displaystyle E_{k}(x_{k})$
  632: $\displaystyle=\frac{1}{2}\left((1+x_{k}b)I+\eta x_{k}\vec{n}_{k}\cdot\vec{\sigma}\right),$
  634: (33a)
  636: $\displaystyle E_{k}(x_{k})$
  637: $\displaystyle=\frac{1}{2}\left((1+(-1)^{k}x_{k}b)I+\eta x_{k}\vec{n}_{k}\cdot\vec{\sigma}\right),$
  639: (33b)
  641: where
  642: $\displaystyle\vec{n}_{k}=\cos\frac{2k\pi}{3}\vec{e}_{x}+\sin\frac{2k\pi}{3}\vec{e}_{z},$
  644: $\displaystyle k\in\{1,2,3\},\hskip 5.0ptx_{k}\in\{-1,+1\}.$
  646: (33c)
  648: In contrast to the trine example used in Ref. [ 1 ] (namely, Eq. ( 32 )), Ref. [ 9 ] provides an example of POVMs with trine spin directions that does form a $3$-Specker scenario and violates Bell’s inequalities. Generalizing the construction of Ref. [ 9 ] , we define another family of POVMs as
  650: $\displaystyle E_{1}(+1)$
  651: $\displaystyle=\frac{1}{2}\alpha\left(I+\vec{n}_{1}\cdot\vec{\sigma}\right),$
  653: (34a)
  655: $\displaystyle E_{2}(+1)$
  656: $\displaystyle=\frac{1}{2}\alpha\left(I+\vec{n}_{2}\cdot\vec{\sigma}\right),$
  658: (34b)
  660: $\displaystyle E_{3}(+1)$
  661: $\displaystyle=\frac{1}{2}\beta\left(I-\vec{n}_{3}\cdot\vec{\sigma}\right),$
  663: (34c)
  665: which recovers the example from [ 9 ] when $\beta=3\alpha/5$, where $\alpha,\beta\in[0,1]$.
  667: For the three families of trine POVMs we have defined (Eqs. ( 33a ), ( 33b ), ( 34 )), we will investigate the dependence of the joint measurability structure they realize and their ability to violate the $I_{3322}$ Bell inequality on the parameters we have introduced in each case. For each family, the pairwise joint measurability is determined analytically [ 10 ] , while the triplewise joint measurability con
  669: ###### Example 1 .
  671: We consider the family in Eq. ( 33a ), i.e. ,
  673: $\displaystyle E_{k}(x_{k})$
  674: $\displaystyle=\frac{1}{2}\left((1+x_{k}b)I+\eta x_{k}\vec{n}_{k}\cdot\vec{\sigma}\right),$
  676: where
  677: $\displaystyle\vec{n}_{k}=\cos\frac{2k\pi}{3}\vec{e}_{x}+\sin\frac{2k\pi}{3}\vec{e}_{z},k\in\{1,2,3\}.$
  679: (35)
  681: This set is pairwise jointly measurable if and only if (blue line in Fig. 3 ) [ 10 ]
  683: $\eta\leq\begin{cases}1+b,\quad-1\leq b<-\frac{1}{3},\\
  684: \sqrt{3-2b^{2}}-1,\quad b\in\left[-\frac{1}{3},\frac{1}{3}\right],\\
  685: 1-b,\quad\frac{1}{3}<b\leq 1.\end{cases}$
  687: (36)
  689: To determine triplewise joint measurability, we solve an SDP that maximizes $\eta$ for each $b$ picked from a discretization of the interval $[-1,1]$, subject to the existence of a triplewise joint POVM. We obtain numerically a plot for $\eta_{1}^{(3)}(b)$ such that the set is triplewise
[... 4052 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:28:40

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 2612.17107 --lines 612-717 | grep -v '^ *[0-9]*: *$' | cut -c1-700 | head -45; echo ----; python3 -I $P 2612.17107 --lines 1309-1400 | grep -v '^ *[0-9]*: *$' | cut -c1-450 | head -30; echo; python3 -I $P quant-ph/0306129 --lines 1068-1112 | grep -v '^ *[0-9]*: *$' | cut -c1-400 | head -30
````

### TOOL RESULT  2026-12-25T12:28:40

````
612: ## VI Fixed quantum measurements of Alice
  614: Up to here, we have only used the fact that the correlations are no-signalling, so that Eq. ( 13 ) and ( 26 ) hold for all no-signalling correlations. We now consider the scenario that motivates this work: Alice and Bob share a fixed state $\rho$ on $\mathcal{H}_{A}\otimes\mathcal{H}_{B}$, where Alice’s system has dimension $d_{A}$, $\mathcal{H}_{A}=\mathbb{C}^{d_{A}}$, and similar for Bob. Alice performs fixed quantum measurements, described by positive operator-valued measures (POVMs) $\{M_{a|x}\}_{a}$ on $\mathcal{H}_{A}$, with $M_{a|x}\geq 0$ and $\sum_{a}M_{a|x}=\mathds{1}$, and each setting $y$ of Bob corresponds to a POVM $\{N_{b|y}\}_{b}$ on $\mathcal{H}_{B}$, so that $p(a,b
  616: To express the left-hand side of Eq. ( 26 ) through $\rho_{a|x}$ and $\rho_{B}$, we collect them in the vector $\mathbf{S}$, ordered like the entries of $\mathbf{v}_{b}^{(y)}$, so that $\mathbf{v}_{b}^{(y)}=\mathrm{Tr}[N_{b|y}\mathbf{S}]$, with the trace taken entry by entry. For each component $\mathbf{z}_{b}$ of a facet normal $\boldsymbol{\zeta}\in\mathcal{Z}_{k_{B}}$, linearity of the trace then gives
  618: $\mathbf{z}_{b}\cdot\mathbf{v}_{b}^{(y)}=\mathbf{z}_{b}\cdot\mathrm{Tr}[N_{b|y}\mathbf{S}]=\mathrm{Tr}[N_{b|y}X_{b}],\qquad X_{b}:=\mathbf{z}_{b}\cdot\mathbf{S},\qquad\mathbf{S}:=\begin{pmatrix}\rho_{B}\\
  619: \hline\cr\rho_{1|1}\\
  620: \vdots\\
  621: \rho_{k_{1}-1|1}\\
  622: \hline\cr\vdots\\
  623: \hline\cr\rho_{1|m_{A}}\\
  624: \vdots\\
  625: \rho_{k_{m_{A}}-1|m_{A}}\end{pmatrix}.$
  627: (27)
  629: Summing Eq. ( 27 ) over $b<k_{B}$ and letting Bob’s settings run over all POVMs, we obtain
  631: $\sup_{y}\sum_{b=1}^{k_{B}-1}\mathbf{z}_{b}\cdot\mathbf{v}_{b}^{(y)}=\max\Big\{\sum_{b=1}^{k_{B}-1}\mathrm{Tr}[N_{b}X_{b}]:N_{b}\geq 0,\ \sum_{b=1}^{k_{B}}N_{b}=\mathds{1}\Big\}=:\Omega(\boldsymbol{\zeta}).$
  633: (28)
  635: For each normal $\boldsymbol{\zeta}$, $\Omega(\boldsymbol{\zeta})$ is thus how far Bob can push his point in the direction $\boldsymbol{\zeta}$ by choosing his measurement, for the given state and measurements of Alice. Locality requires $P(q)$ to reach at least as far in every direction $\boldsymbol{\zeta}\in\mathcal{Z}_{k_{B}}$, and since $\Omega(\boldsymbol{\zeta})$ does not depend on $q$, it is computed once for each normal, before solving the linear program in $q$.
  636: For binary measurements, $k_{B}=2$, the semidefinite program in Eq. ( 28 ) has a closed-form solution. Indeed, in this case, a facet normal $\boldsymbol{\zeta}$ reduces to the single vector $\mathbf{z}\in\mathcal{Z}$, and $X_{1}=\mathbf{z}\cdot\mathbf{S}$. Every POVM element $N_{1}$ then satisfies $\mathrm{Tr}[N_{1}X_{1}]\leq\mathrm{Tr}[N_{1}(X_{1})_{+}]\leq\mathrm{Tr}[(X_{1})_{+}]$, where $X_{+}$ denotes the positive part of $X$, obtained by setting its negative eigenvalues to zero. Both inequalities become equalities when $N_{1}$ is the projector onto the positive eigenspace of $X_{1}$, hence $\Omega(\boldsymbol{\zeta})=\mathrm{Tr}[(X_{1})_{+}]$.
  638: So far, we left the number $k_{B}$ of Bob’s outcomes as a free parameter. For a pure state, Bob’s measurements effectively act on a space of dimension at most $d_{A}$, on which every POVM is a convex combination of POVMs with at most $d_{A}^{2}$ outcomes [ 14 ] , so that it suffices to consider $k_{B}\leq d_{A}^{2}$. Thus, if we consider a fixed pure state $\rho$ and Alice’s measurements $\{M_{a|x}\}$, the resulting correlations are Bell-local for all measurements of Bob if and only if there exists a probability distribution $q$ with $\sum_{\lambda}q_{\lambda}\mathbf{d}_{\lambda}=\mathbf{p}_{A}$ such that
  640: $\Omega(\boldsymbol{\zeta})\leq\sum_{\lambda\in\Lambda}q_{\lambda}\max\{0,\mathbf{z}_{1}\cdot\mathbf{d}_{\lambda},\ldots,\mathbf{z}_{d_{A}^{2}-1}\cdot\mathbf{d}_{\lambda}\}\quad\text{for all }\boldsymbol{\zeta}=(\mathbf{z}_{1},\ldots,\mathbf{z}_{d_{A}^{2}-1})\in\mathcal{Z}_{d_{A}^{2}}.$
  642: (29)
  644: Eq. ( 29 ) also s
[... 13003 more characters cut ...]
````

## ASSISTANT  2026-12-25T12:28:52

The source equations match. Next I'm checking two possible priority risks: papers citing the source paper, and arXiv:2511.00314, which turned up in the search.

### TOOL CALL Bash  2026-12-25T12:28:56

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 2511.00314 --grep "trine\|Specker\|biased\|3422\|jointly measurable" 2>&1 | cut -c1-330 | head -20; python3 -I $P 2511.00314 | sed -n 2,12p | cut -c1-900
mkdir -p dl/fresh; UA="Mozilla/5.0 (compatible; generic-research-client)"
for i in 2008.10100 2612.17107; do for t in 1 2 3; do curl -s -m 25 -A "$UA" "https://api.semanticscholar.org/graph/v1/paper/arXiv:$i/citations?fields=title,year,externalIds&limit=100" -o dl/fresh/c_$i.json; grep -q '"data"' dl/fresh/c_$i.json && break; sleep 6; done; done
python3 -I - dl/fresh/c_2008.10100.json dl/fresh/c_2612.17107.json <<'E'
import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f)); print(f,len(d.get('data',[])),str(d)[:120] if 'data' not in d else '')
    for x in d.get('data',[]): p=x['citingPaper']; print('  ',p['year'],p['title'][:110],(p.get('externalIds') or {}).get('ArXiv'))
E
````

### TOOL CALL WebSearch  2026-12-25T12:28:57

````
query:
December 2026 arXiv Bell nonlocality three incompatible qubit measurements pairwise compatible local for all states biased trine one-sided Bell polytope application

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T12:28:57

````
query:
Zenodo record Bell locality biased trine qubit POVM family violation I_3422 pairwise jointly measurable exact certificate

mode:
standard
````

### TOOL CALL WebFetch  2026-12-25T12:28:59

````
url:
https://the-omega-institute.github.io/trureturing-mdbook/Problems/yadavalli-andrejic-kunjwal-2024-biased-trine-joint-measurability.html

prompt:
Does this page state or prove any result about Bell locality or Bell violation of family 1 or family 2 (biased trine)? What exactly is proved, and what is listed as open? Give the date of last change if shown.
````

### TOOL RESULT  2026-12-25T12:29:05

````
# Local perception operators and classicality: new tools for old tests

arXiv:2511.00314 (fetched 2026-12-25)

## Abstract

Quantum nonlocality is often judged by violations of Bell-type inequalities for a given state. The computation of such violations is a global task, requiring evaluation of global correlations and subsequent testing against a Bell functional. We ask instead: when is a given state local (classical)? We formalize this question via local perception operators (LPOs) that compress global observables into locally accessible statistics, and we derive two complementary witnesses -- one implementable by a single party with classical side information, one intrinsically two-sided. These tools revisit familiar Bell scenarios from a new operational angle. We show how the witness leads to state-aware constraints that depend on local marginals and measurement geometry, with natural specializations to canonical scenarios. The resulting criteria are built from first moments and standard projective measure

Full text source: arxiv html

section headings:
dl/fresh/c_2008.10100.json 4 
   2026 A Common Probability Completion for Quantum Correlations, Steering, and Multipartite States 2612.28187
   2026 Optimal strategies for shadow tomography with limited resources 2608.08429
   2026 All star-incompatible measurements can certify steering-based randomness 2603.12024
   2022 A Fisher Information-Based Incompatibility Criterion for Quantum Channels 2204.09963
dl/fresh/c_2612.17107.json 1 
   2026 Schmidt rank and the attainment of maximal Bell violations 2612.25533
````

### TOOL RESULT  2026-12-25T12:29:10

````
Web search results for query: "Zenodo record Bell locality biased trine qubit POVM family violation I_3422 pairwise jointly measurable exact certificate"

Links: [{"title":"All incompatible measurements on qubits lead to multiparticle Bell nonlocality","url":"https://arxiv.org/pdf/2403.10564"},{"title":"All incompatible measurements on qubits lead to multiparticle Bell nonlocality","url":"https://arxiv.org/html/2403.10564v3"},{"title":"Measurement incompatibility does not give rise to Bell violation in general","url":"https://ar5iv.labs.arxiv.org/html/1705.10069"},{"title":"Measurement incompatibility does not give rise to Bell violation in general","url":"https://arxiv.org/pdf/1705.10069"},{"title":"Joint Measurability, Einstein-Podolsky-Rosen Steering, and Bell Nonlocality","url":"https://arxiv.org/pdf/1406.6976"},{"title":"Incompatibility of quantum measurements","url":"https://en.wikipedia.org/wiki/Incompatibility_of_quantum_measurements"},{"title":"Experimental realisation of generalised qubit measurements based on quantum walks","url":"https://arxiv.org/pdf/1501.05096"},{"title":"Bell inequality for quNits with binary measurements","url":"https://arxiv.org/pdf/quant-ph/0204122"},{"title":"Self-testing non-projective quantum measurements in prepare-and-measure experiments","url":"https://arxiv.org/pdf/1811.12712"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2403.10564"}]

The search did not turn up a Zenodo record matching this query. It returned related papers on biased trine POVMs and Bell nonlocality, but none with the exact certificate you described.

- **Trine POVMs and Bell locality:** A 2017 paper (arXiv:1705.10069) studies three dichotomic qubit trine measurements and argues that measurement incompatibility does not always produce Bell violation. It builds a local hidden-variable model for noisy trines, which is the kind of "biased trine" result you're looking for. The shrunk Bloch vectors η₂a_x with η₂ = √3 − 1 define the noisy trine measurements, which lie within the square, so they are simulable with two Pauli measurements.
- **Pairwise versus global compatibility:** The same paper notes that a set of N measurements for any N > 2 that is (N−1)-wise compatible can still give rise to Bell violation.
- **I₃₄₂₂ values:** A 2014 paper (arXiv:1406.6976) reports critical η thresholds for violating I₃₄₂₂ with a family of incompatible POVMs. Its table lists 0.9616 for one variant, 0.8999 for another, and 0.9382 for a third. Those are the closest matches I found to your inequality. The authors determine the smallest value of η such that the set becomes incompatible (JM) and achieves Bell violation.
- **Multipartite nonlocality:** A 2024 paper (arXiv:2403.10564) shows that for qubits any set of incompatible POVMs leads to Bell nonlocality and violates some multipartite Bell inequality where all parties perform the same set of measurements.

For the Zenodo record itself, a search using the record's title or DOI, or the authors' names, would be the next step.


````

### TOOL RESULT  2026-12-25T12:29:12

````
**No.** The page does not state or prove any result about Bell locality or Bell violation for family 1 or family 2. Its formal result concerns only triplewise joint measurability for family 1, the biased trine family.

**What is proved:** The Lean theorem `result` establishes that, for the family 1 parameters, the three measurements are triplewise jointly measurable if and only if η ≤ trineThreshold(b), the piecewise function from the source's conjecture.

**What is open or unproved:**
- **Family 2:** Its triplewise boundary is numerical only, and the page says it "remain[s] open in this settlement."
- **Family 3:** It has a different conjecture, also listed as open.
- **Bell-value claim for family 1:** The source's claim about the absence of I₃₃₂₂ violation for the 3-Specker region is "a separate numerical statement in line 163." The page says a compatibility boundary alone gives no Bell-value bound, and it does not settle that claim.
- **Bell-violating constructions:** The page only describes the source's main-text constructions, which use N-Specker scenarios and direct sums. It says this settlement changes neither those constructions nor the distinction between existence of a Bell-violating realization and violation by a specified realization.
- **Generalizations:** Unequal biases and other trine directions are noted as open.

**Last change:** The page shows "Last changed 2026-10-27" by the bot account fkst-loning-s-chrono-macbook-pro[bot], in commit 458aaee (merge of PR #22719).
````

### TOOL RESULT  2026-12-25T12:29:12

````
Web search results for query: "December 2026 arXiv Bell nonlocality three incompatible qubit measurements pairwise compatible local for all states biased trine one-sided Bell polytope application"

Links: [{"title":"All incompatible measurements on qubits lead to multiparticle Bell nonlocality","url":"https://arxiv.org/html/2403.10564v4"},{"title":"All incompatible measurements on qubits lead to multiparticle Bell nonlocality","url":"https://arxiv.org/pdf/2403.10564"},{"title":"Measurement incompatibility does not give rise to Bell violation in general","url":"https://arxiv.org/pdf/1705.10069"},{"title":"Measurement incompatibility does not give rise to Bell violation in general","url":"https://arxiv.org/html/1705.10069v2"},{"title":"arXiv:2312.15705v2 [quant-ph] 29 Jan 2025 Measurement incompatibility at all","url":"https://arxiv.org/pdf/2312.15705"},{"title":"Several foundational and information theoretic implications of Bell's theorem","url":"https://arxiv.org/pdf/1408.0526"},{"title":"Measurement compatibility in Bell nonlocality tests","url":"https://arxiv.org/html/1806.09232v2"},{"title":"Measurement compatibility in Bell nonlocality tests Tassius Temistocles","url":"https://arxiv.org/pdf/1806.09232"},{"title":"Joint measurability, Einstein-Podolsky-Rosen steering, and Bell nonlocality","url":"https://arxiv.org/pdf/1406.6976"},{"title":"Joint measurability, Einstein-Podolsky-Rosen steering, and Bell nonlocality","url":"https://arxiv.org/html/1406.6976"}]

I ran one search and did not find a December 2026 arXiv paper matching your exact description. The results are earlier work on the same question, which is the closest match:

- **Trine measurements are Bell local (Tavakoli-style construction, arXiv 1705.10069):** The authors give three dichotomic qubit trine POVMs that, when one party uses them, cannot violate any Bell inequality for any state or any measurements by the other party. They build a local hidden variable model for the noisy version, which is the basis for the "measurement incompatibility does not imply nonlocality" claim. The paper's title and abstract are the best entry point. [arxiv.org/pdf/1705.10069](https://arxiv.org/pdf/1705.10069)
- **Pairwise versus triple-wise compatibility of trines (arXiv 1406.6976 and related):** Trine measurements are pairwise jointly measurable for noise up to about 0.732 but triple-wise jointly measurable only up to 2/3. A "hollow triangle" of three pairwise-compatible POVMs is conjectured to be Bell local. [arxiv.org/pdf/1406.6976](https://arxiv.org/pdf/1406.6976)
- **Counterpoint, all qubit incompatibility yields multipartite nonlocality (arXiv 2403.10564):** With three or more parties, any set of incompatible qubit POVMs can produce Bell nonlocality. Its appendices treat the trine measurement for three parties specifically, so it bears directly on your "three-party" angle. [arxiv.org/html/2403.10564v4](https://arxiv.org/html/2403.10564v4)
- **Two-outcome pairs (arXiv 1705.10069 and 2312.15705):** For two-outcome measurements, a pair that is incompatible can violate CHSH. For two-input, two-output scenarios with projective measurements, incompatible measurements at both sides suffice for nonlocality, but this is not the case with one-sided incompatibility. [arxiv.org/pdf/2312.15705](https://arxiv.org/pdf/2312.15705)

I did not find results on the "biased trine" or the one-sided Bell polytope application. Searching arXiv directly for the author names or for "hollow triangle Bell local" in 2026 would be the next step if you need the December 2026 paper.


````

### TOOL CALL Bash  2026-12-25T12:30:29

````
command:
P=/TOOLS/read_paper.py; python3 -I $P 2612.28187 --grep "trine\|3422\|one-sided" 2>&1 | cut -c1-200 | head -5
python3 - <<'E'
s=open('out/verify.py').read()
a='''    # numerical tests
    rng = np.random.default_rng(5)'''
assert a in s
s=s.replace(a,'''    # operator bounds behind the upper conditions, eigenvalues of (p + q n.sigma)/4 are (p +- q)/4
    ok = True
    for i in range(-333, 334):
        B = i/1000; H = math.sqrt(3-2*B*B)-1; ok &= H >= 2/3-1e-12 and H <= 1-abs(B)+1e-12 and .75*H-.5 <= (1-abs(B)-H)/2+1e-12
        ok &= 2-4*B-H >= abs(H-2*B)-1e-12 and 2+4*B-H >= abs(H+2*B)-1e-12
    claim(2, ok, "numerical test: the operator bounds K <= M used for the upper conditions, on a grid of b")
    # numerical tests
    rng = np.random.default_rng(5)''')
a='''    b0, e0 = Q3(-3, 2), Q3(4, -2)
'''
assert a in s
s=s.replace(a,a+'''    # comparison with the published table of I^2_3422 (Collins and Gisin, Eq. 46), local maximum 1
    al, tab = (0, 1, -1), ((-1, -1, 1, 1), (0, 0, -1, 1), (-1, 1, 0, 1), (1, -1, -1, 0))
    pub = lambda A, N: sum(x*y for x, y in zip(al, A))+sum(n*(t[0]+sum(x*y for x, y in zip(t[1:], A))) for n, t in zip(N, tab))-1
    A8 = list(itertools.product((0, 1), repeat=3)); N16 = list(itertools.product((0, 1), repeat=4)); hit = None
    mine = [bell(c, *d) for c in A8 for d in N16]
    for pa in itertools.permutations(range(3)):
        for fa in A8:
            for pb in itertools.permutations(range(4)):
                for fb in N16:
                    if hit is None and all(pub([c[i] ^ f for i, f in zip(pa, fa)], [d[i] ^ f for i, f in zip(pb, fb)]) == mine[16*x+y] for x, c in enumerate(A8) for y, d in enumerate(N16)): hit = (pa, fa, pb, fb)
    claim(3, hit is not None, f"the functional equals I^2_3422 - 1 after a relabelling: {hit}")
''')
open('out/verify.py','w').write(s)
E
cat > out/src/window_scan.py <<'E'
#!/usr/bin/env python3
"""Numerical scan (not a proof). Family 2: is the locality threshold in eta given by max_rho V(b, eta, rho) = 0 ?
For each b the linear program for q (all one-sided conditions of a pure state with in-plane Bloch vector r) is solved on a
grid of r, then refined. Slack < 0 means nonlocal. Usage: python3 -I window_scan.py [processes]"""
import sys, itertools
import numpy as np
from multiprocessing import Pool
from scipy.optimize import linprog, minimize, minimize_scalar, brentq
E
python3 - <<'E'
import re
p=open('scripts/probe1.py').read(); f=open('scripts/f2win.py').read(); n=open('scripts/num.py').read()
core=p[p.index('ang=['):p.index('def job(a)')]
core=re.sub(r'def eta_pair.*?return e\n','',core,flags=re.S)
v=n[n.index('s3=3**.5'):n.index('b0=2*s3-3')]
j=f[f.index('def job(a)'):].replace("Pool(26)","Pool(int(sys.argv[1]) if len(sys.argv)>1 else 8)").replace("np.radians(240+ph) if True else 0","np.radians(240+ph)")
j=j.replace("if __name__=='__main__':\n","if __name__=='__main__':\n    print('b, V threshold in eta (None if V<=0 up to the pair boundary), pair boundary, eta tested relative to threshold (offset 2e-5), grid slack, refined slack and state')\n")
open('out/src/window_scan.py','a').write(core+v+j)
E
export OMP_NUM_THREADS=1; (cd out && python3 -I src/window_scan.py 26 > runs/window_scan.log 2>&1; tail -4 runs/window_scan.log) & (cd out && time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c '\[ok\]' check_output.txt; grep 'BAD\|CLAIM\|Error\|relabelling' check_output.txt); wait
````

### TOOL RESULT  2026-12-25T12:30:38

````
0.466 0.533237 0.534 below 4.90e-05 6.26e-06 r=0.663 ang=240.0
0.466 0.533237 0.534 above 3.65e-05 -7.83e-06 r=0.663 ang=240.0
0.468 0.531643 0.532 below 4.15e-05 6.26e-06 r=0.665 ang=240.0
0.468 0.531643 0.532 above 2.90e-05 -7.82e-06 r=0.665 ang=240.0

real	0m7.608s
user	0m7.997s
sys	0m0.352s
exit 0
35
CLAIM 1: PASS  the 22 one-sided conditions suffice for a local model with a given q
CLAIM 2: PASS  family 1 is local on the whole pairwise compatible range
  [ok] the functional equals I^2_3422 - 1 after a relabelling: ((0, 1, 2), (0, 1, 1), (2, 3, 1, 0), (0, 1, 1, 0))
CLAIM 3: PASS  family 2 contains an exact violating member at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3
CLAIM 4: PASS  rational violating members with |b| + eta < 1
CLAIM 5: PASS  for every b in [0.43, 0.469] family 2 has violating members in the regime
ALL CLAIMS PASS
[1]+  Done                    ( cd out && python3 -I src/window_scan.py 26 > runs/window_scan.log 2>&1; tail -4 runs/window_scan.log )
````

## ASSISTANT  2026-12-25T12:30:41

Everything passes. Now writing the proof and the other deliverables.

### TOOL CALL Bash  2026-12-25T12:32:09

````
command:
cat > out/proof.md <<'E'
# Bipartite Bell locality of the two biased trine families

## 0. Setting and results

Alice has three binary qubit measurements. The positive effects are M_k = [(1+b_k) I + eta n_k.s]/2, k = 1, 2, 3. Here s is the vector of Pauli
matrices and n_1, n_2, n_3 are coplanar unit vectors at 120 degrees. The negative effects are I - M_k. The domain is eta >= 0, |b| + eta <= 1.

- Family 1: b_k = b.
- Family 2: b_k = (-1)^k b.

"Local" means that for every state shared with Bob (any dimension), and for every collection of POVMs of Bob (any number of settings and
outcomes), the correlations have a model with shared classical randomness. The regime of the question is: every pair of Alice's measurements is
jointly measurable and the triple is not.

**Theorem A.** If all pairs of a member of family 1 are jointly measurable, the member is local. So family 1 never gives a bipartite Bell violation in
the regime.

**Theorem B.** Family 2 has members in the regime that violate a bipartite Bell inequality with a two-qubit pure state and four binary measurements
of Bob. One member is b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3. The inequality I^2_3422 of Collins and Gisin, written with local bound 0, reaches at least
[(2 - sqrt3)(2 sqrt6 + sqrt15) + 5 sqrt3 - 11]/6 > 0.00178. There are such members for every b in [0.43, 0.469], and they contain an open set of (b, eta).

So the answer to the question is yes, through family 2, and only through family 2.

The method for Theorem A (conditions on one distribution q over Alice's deterministic strategies) is that of arXiv:2612.17107. Section 1 gives a
self-contained derivation for three binary settings. The inequality in Theorem B is from quant-ph/0306129, Appendix A, Eq. 46.

### Reduction to pure states and to qubit POVMs of Bob

A mixed state is a mixture of pure states, and mixtures of local correlations are local. So let the state be pure, with reduced state r on Alice's side,
written r = (I + v.s)/2 with |v| <= 1. Write the state in Schmidt form as sum_i sqrt(l_i) |i>|f_i> with i = 1, 2 and orthonormal f_1, f_2
(if Bob's space has dimension 1, enlarge it and extend his POVMs in any way). For a POVM (N_o) of Bob put (N'_o)_{ji} = <f_i|N_o|f_j>.
This is a POVM on C^2. For every effect M of Alice

  p(M, o) = sum_{ij} sqrt(l_i l_j) M_ij <f_i|N_o|f_j> = tr( r^{1/2} M r^{1/2} N'_o ).

Below we write X~ = r^{1/2} X r^{1/2} and drop the prime. For a Hermitian matrix Y let Y_+ be its positive part. Then tr Y_+ = max tr(Y N) over 0 <= N <= I.
We use twice:

(0.1) If G >= 0 and G >= X, then tr (X~)_+ <= tr(r G). Indeed tr(X~ N) <= tr(G~ N) <= tr G~ = tr(r G) for 0 <= N <= I.

## 1. Conditions that suffice for locality

Write a in {0,1}^3 for a deterministic strategy of Alice, a_k = 1 meaning the positive outcome. Put M_k^1 = M_k and M_k^0 = I - M_k.

**Lemma 1.** Let q be a probability distribution on {0,1}^3 with q(a_k = 1) = tr(r M_k) for each k. Suppose

- (P) q(a_i = x, a_j = y) >= tr( (M_i^x + M_j^y - I)~ )_+ for i < j and (x, y) in {(1,1), (1,0)},
- (L) q(a) >= tr( (M_1^{a_1} + M_2^{a_2} + M_3^{a_3} - 2I)~ )_+ for each a,
- (U) q(a) <= sum_k tr( (M_k^{a_k})~ N_k ) for each a and each POVM (N_1, N_2, N_3).

Then the correlations are local for all POVMs of Bob.

*Proof.* The model draws a from q, Alice answers a_k, and Bob answers o to his setting with a probability s(o|a). Bob's settings can be treated one by one, because
q is fixed. So fix one POVM (N_o). We need z(o,a) = q(a) s(o|a) >= 0 with sum_o z(o,a) = q(a), sum_a z(o,a) = tr(r N_o) and
sum_{a: a_k = 1} z(o,a) = tr(M_k~ N_o). By Farkas' lemma this fails only if there are affine functions f_o on R^3 and a function g on {0,1}^3 with
g(a) >= f_o(a) for all o, a, and

(1.1) sum_o tr( f_o(M)~ N_o ) > sum_a q(a) g(a).

Here, for f(x) = c_0 + sum_k c_k x_k, f(M) means c_0 I + sum_k c_k M_k. We show that (1.1) is impossible.

*Step 1, triangulations.* For a set S of four affinely independent vertices of the cube let g_S be the affine function that equals g on S. For a triangulation T of the
cube (without new vertices) let K_T be the closed cone of all g with g_S <= g on {0,1}^3 for every S in T. Every g lies in some K_T (Step 4).
Take such a T. Let f be affine with f <= g on {0,1}^3. On each simplex S of T we have f <= g_S, since this holds at its vertices. So f <= max_S g_S on the cube.
By the minimax theorem (cube and weight simplex are compact and convex, the function is bi-affine) there are weights w_S >= 0 with sum 1 and
h = sum_S w_S g_S - f >= 0 on the cube. An affine h that is nonnegative on the cube equals its minimum m >= 0 plus a sum of terms |c_k| x_k or |c_k| (1 - x_k).
So h(M) = m I + sum_k |c_k| M_k^{1 or 0} >= 0.

*Step 2.* Apply this to each f_o, with weights w^o_S. Then N'_S = sum_o w^o_S N_o is a POVM and

(1.2) sum_o tr( f_o(M)~ N_o ) <= sum_{S in T} tr( g_S(M)~ N'_S ).

*Step 3, rays.* Consider 22 functions on {0,1}^3:
the six functions max(0, x_i + x_j - 1) and max(0, x_i - x_j) with i < j, the eight indicators 1_a, and the eight functions -1_a. With the literals l_k = x_k if a_k = 1 and l_k = 1 - x_k if a_k = 0
we have 1_a = max(0, l_1 + l_2 + l_3 - 2) and -1_a = max(-l_1, -l_2, -l_3) on the vertices. The affine functions inside each maximum are called its pieces.
Claim (exact enumeration, CLAIM 1 of `verify.py`): modulo affine functions, every cone K_T that occurs in Step 4 is generated by some of these 22 functions, and for a generator g_i of K_T and S in T
the function (g_i)_S is one of the pieces of g_i.
So g = f + sum_i c_i g_i with f affine and c_i >= 0. Since g -> g_S is linear, the right side of (1.2) is

  tr( f(M)~ ) + sum_i c_i sum_S tr( (g_i)_S(M)~ N'_S ).

The first term equals sum_a q(a) f(a), because q has the right marginals. In the inner sum collect the S with the same piece. This gives the value of the pieces of g_i on a coarser POVM. For the
pair functions and for 1_a one piece is 0, and the value is at most the right side of (P) or (L), so at most sum_a q(a) g_i(a).
For -1_a the value is -sum_k tr( (M_k^{a_k})~ N''_k ) <= -q(a) by (U). Altogether the right side of (1.2) is at most sum_a q(a) g(a). This contradicts (1.1).

*Step 4, completeness.* Functions on {0,1}^3 modulo affine functions form R^4. Call g generic if g_S(a) differs from g(a) for every S and every vertex a outside S. For generic g
let T(g) be the set of all S with g_S < g outside S. For a point x of the cube, a basic optimal solution of the linear program "minimise sum_a m_a g(a) with m >= 0, sum m_a = 1, sum m_a a = x"
has a basis S with g_S <= g on the vertices, so S is in T(g) and contains x. Hence T(g) covers the cube, which is all that Step 1 uses, and g lies in the interior of K_{T(g)}.
The program starts from one generic g and computes K_{T(g)} exactly: its extreme rays and its three-dimensional facets. For each facet it finds a generic point just beyond it whose cone contains the whole facet, and it repeats
this until no new cone appears. The result is 74 cones and 304 crossings. The union U of these cones is all of R^4. To see this, let p be outside the closed set U and let c be an interior point of a found cone.
The faces of dimension at most 2 of the found cones, joined with p, lie in finitely many sets of dimension at most 3. So c can be chosen such that the segment from c to p avoids these faces (they do not contain p). The last point of the segment
in the component of U that starts at c lies on the boundary of a found cone, so in the relative interior of one of its facets. Near such a point the found cone and the found neighbour across the facet cover a full neighbourhood. This is a
contradiction. QED

Remark. Lemma 1 with these three kinds of conditions is Eqs. 34 to 36 of arXiv:2612.17107, obtained there by an enumeration with other software. We do not claim it as new.

## 2. The tangent lemma

**Lemma 2.** Let X = -(c I + a.s) with c real, a in R^3 and E = |a|^2 - c^2 >= 0. Let w be a unit vector with C = c + a.w > 0. Then for every r = (I + v.s)/2, |v| <= 1,

  tr (X~)_+ <= E (1 - v.w) / (2C).

*Proof.* Put P = c + a.v = -tr(r X) and D = det r = (1 - |v|^2)/4. Then tr X~ = -P and det X~ = -E D <= 0. So X~ has one eigenvalue >= 0 and one <= 0, and L = tr (X~)_+ is the largest root
of x^2 + P x - E D. This polynomial has roots of opposite sign or a root 0, so a number l >= 0 with l^2 + P l >= E D satisfies l >= L.
Take l = E(1 - v.w)/(2C) >= 0. Split v = y w + z and a = a_w w + a_0 with z and a_0 orthogonal to w. Put t = 1 - y. Then P = C - a_w t + a_0.z and 1 - |v|^2 = 2t - t^2 - |z|^2, and

  l(l + P) - E D = (E/4) [ E t^2/C^2 + 2t - 2 a_w t^2/C + 2t a_0.z/C - 2t + t^2 + |z|^2 ]
         = (E/4) [ |z + t a_0/C|^2 + (t^2/C^2)(E - 2 a_w C + C^2 - |a_0|^2) ].

The last bracket is E - 2 a_w c - 2 a_w^2 + c^2 + 2 c a_w + a_w^2 - |a_0|^2 = E + c^2 - |a|^2 = 0. So l(l+P) - ED = (E/4)|z + t a_0/C|^2 >= 0. QED

(The bound is the tangent plane at the pure state v = w, where the left side vanishes.)

## 3. Family 1

### 3.1 Which members have pairwise joint measurability

The sign of b is irrelevant: swapping all outcomes changes (b, n_k) to (-b, -n_k), and a rotation by 180 degrees in the plane restores n_k.

*Case |b| >= 1/3.* By symmetry let b >= 1/3. Then the sum of the three negative effects is [3(1-b)/2] I <= I (the n_k add up to 0). The POVM with these three effects and the rest I - sum
is a joint measurement of the whole triple. So the member is outside the regime. It is local, since the joint outcome can be used as the shared variable.

*Case |b| < 1/3.* Put eta_1(b) = sqrt(3 - 2b^2) - 1, the solution of

(3.1) (2 - eta)^2 = 4 b^2 + 3 eta^2.

**Lemma 3.** If a pair is jointly measurable then eta <= eta_1(b) (this is part of Eq. 36 of arXiv:2008.10100).
*Proof.* Let i, j be the pair, k the third index. Then n_i + n_j = -n_k, and d = n_i - n_j is orthogonal to n_k with |d| = sqrt3. Put m = -n_k.
Any joint POVM has G(1,1) = [(1 + z + 2b) I + (u + eta m).s]/4 for some real z and some u in R^3. The marginals then give G(0,0) = [(1 + z - 2b) I + (u - eta m).s]/4 and
G(1,0), G(0,1) = [(1 - z) I + (-u +- eta d).s]/4. With p = u.m, positivity of the first two gives 1 + z + 2b >= |p + eta| and 1 + z - 2b >= |p - eta|, so 1 + z >= eta + |p - 2b|.
Positivity of the last two gives (1 - z)^2 >= |u|^2 + 3 eta^2 >= p^2 + 3 eta^2 (average the squares) and 1 - z >= 0. So
2 - eta >= |p - 2b| + sqrt(p^2 + 3 eta^2) >= sqrt(4b^2 + 3 eta^2), because p -> sqrt(p^2 + 3 eta^2) is 1-Lipschitz. This is eta^2 + 2 eta + 2 b^2 - 2 <= 0, that is, eta <= eta_1(b). QED

*Reduction to the boundary.* For eta < eta_1 = eta_1(b), the effect with parameter eta is (eta/eta_1) times the effect with eta_1 plus (1 - eta/eta_1) times (1+b)/2 I. So Alice can produce the statistics by using the boundary member
or a coin with bias (1+b)/2, chosen at random. Mixtures of local correlations are local. So it suffices to prove Theorem A for eta = eta_1(b), |b| < 1/3.

From now on eta = eta_1(b). We use the following facts. Each is one line.

- (F1) 2/3 <= eta <= 1 - |b|, and so eta >= 2|b|. (sqrt(3 - 2b^2) >= 5/3 since b^2 <= 1/9. And (2-|b|)^2 - (3 - 2b^2) = (1-|b|)(1-3|b|) >= 0.)
- (F2) eta >= (1+|b|)/2. (4(3 - 2b^2) - (3+|b|)^2 = 3(1+|b|)(1-3|b|) >= 0.)
- (F3) 5 eta/4 <= 1 - |b|/2. (This is sqrt(3-2b^2) <= (9 - 2|b|)/5, and (9-2|b|)^2 - 25(3-2b^2) = 6(3|b|-1)^2 >= 0.)

### 3.2 The distribution q

For {i,j,k} = {1,2,3} put

  G_k = (eta + 2b)(I - n_k.s)/4,  H_k = (eta - 2b)(I + n_k.s)/4.

They are positive by (F1). They are the elements (1,1) and (0,0) of a joint POVM of the pair i, j. Indeed I - M_i - M_j + G_k = H_k, and

(3.2) M_i - G_k = (2 - eta)(I - w_ij.s)/4 with w_ij = [eta (n_j - n_i) - 2b n_k]/(2 - eta),

where we used 2 n_i + n_k = n_i - n_j. By (3.1) w_ij is a unit vector, so (3.2) is positive.

Let x_k = v.n_k, so x_1 + x_2 + x_3 = 0. Then tr(r G_k) = (eta+2b)(1-x_k)/4 and tr(r H_k) = (eta-2b)(1+x_k)/4. Put T = 3 eta/4 - 1/2, which is >= 0 by (F1). For a number t to be chosen let

- q(1,1,1) = t and q(0,0,0) = T - t,
- q(a) = tr(r G_k) - t if a_k = 0 and the other two entries are 1,
- q(a) = tr(r H_k) - (T - t) if a_k = 1 and the other two entries are 0.

The pair marginals are q(a_i = a_j = 1) = tr(r G_k), q(a_i = a_j = 0) = tr(r H_k), and

(3.3) q(a_i = 1, a_j = 0) = tr(r H_i) + tr(r G_j) - T = [2 - eta + eta(x_i - x_j) + 2b x_k]/4 = tr(r (M_i - G_k)).

So the total is 1 and q(a_i = 1) = tr(r M_i). By (0.1), applied to the four elements of the pair POVM (G(x,y) >= 0 and G(x,y) - (M_i^x + M_j^y - I) >= 0, which is the opposite element), condition (P) holds for every t.

### 3.3 The lower conditions

Put c = (1-b)/2 and c' = (1+b)/2. The operators in (L) are

- a = (1,1,1): (3b-1)/2 I <= 0. a = (0,0,0): -(1+3b)/2 I <= 0. The right side of (L) is 0.
- a_k = 0, others 1: X_k = M_i + M_j - M_k - I = -(c I + eta n_k.s). Put L_k = tr (X_k~)_+.
- a_k = 1, others 0: X'_k = M_k - M_i - M_j = -(c' I - eta n_k.s). Put L'_k = tr (X'_k~)_+.

Put A_k = tr(r G_k) - L_k and A'_k = tr(r H_k) - L'_k. Condition (L) and q >= 0 hold if 0 <= t <= T, t <= A_k and T - t <= A'_k for all k. We choose

  t = max(0, T - min_j A'_j).

This works if

- (a) A_k >= 0 and A'_k >= 0 for all k,
- (b) A_k + A'_j >= T for all k, j.

*Proof of (a).* G_k - X_k = [(eta + 2) I + (3 eta - 2b) n_k.s]/4 is positive because 3 eta - 2b >= 0 and eta + 2 >= 3 eta - 2b, that is, eta <= 1 + b. With G_k >= 0 and (0.1) we get L_k <= tr(r G_k). The statement for A'_k
follows by (b, n_k) -> (-b, -n_k).

*Constants.* Let e = eta^2 - c^2 and e' = eta^2 - c'^2. Both are >= 0 by (F2).

*Proof of (b) for j = k.* Lemma 2 with w = n_k gives C = c + eta and L_k <= (eta - c)(1 - x_k)/2. For X'_k take w = -n_k. Then C = c' + eta and L'_k <= (eta - c')(1 + x_k)/2. With c + c' = 1 and c - c' = -b,

  L_k + L'_k <= (2 eta - 1 - b x_k)/2.

And tr(r G_k) + tr(r H_k) = eta/2 - b x_k. So A_k + A'_k - T >= 1 - 5 eta/4 - b x_k/2 >= 1 - |b|/2 - 5 eta/4 >= 0 by (F3).

*Proof of (b) for j != k.* Let w = w_jk = [eta(n_k - n_j) - 2b n_i]/(2 - eta), a unit vector. By (3.3) with (i, j, k) replaced by (j, k, i),

  tr(r G_k) + tr(r H_j) - T = (2 - eta)(1 - v.w)/4.

We have n_k.w = (3 eta + 2b)/(4 - 2 eta) and -n_j.w = (3 eta - 2b)/(4 - 2 eta). Lemma 2 for X_k and for X'_j with this w has the constants

  C = c + eta (3 eta + 2b)/(4 - 2 eta),  C' = c' + eta (3 eta - 2b)/(4 - 2 eta),

both positive. It gives L_k + L'_j <= (1 - v.w)(e/C + e'/C')/2. So it suffices to prove

(3.4) e/C + e'/C' <= (2 - eta)/2.

*C >= 1 and C' >= 1.* Let h = 2 - eta. By (3.1), 3 eta^2 = h^2 - 4b^2 and h^2 = 6h - 6 - 2b^2. So

  2h(C' - 1) = (1+b)h + 3 eta^2 - 2b eta - 2h = h^2 - (1-3b)h - 4b - 4b^2 = (5+3b)h - 6 - 4b - 6b^2.

This is >= 0 if and only if sqrt(3 - 2b^2) = 3 - h <= (9 + 5b - 6b^2)/(5 + 3b). The right side is positive for |b| <= 1/3, and

  (9 + 5b - 6b^2)^2 - (3 - 2b^2)(5 + 3b)^2 = 6(1 - b^2)(1 - 9b^2) >= 0.

C is C' with b replaced by -b, so C >= 1 too.

*End of the proof of (3.4).* So e/C + e'/C' <= e + e' = 2 eta^2 - (1 + b^2)/2 <= 2 eta^2 - 1/2. Since eta <= sqrt3 - 1,

  2 eta^2 + eta/2 <= 2(4 - 2 sqrt3) + (sqrt3 - 1)/2 = (15 - 7 sqrt3)/2 < 3/2,

because 7 sqrt3 > 12. This is 2 eta^2 - 1/2 < 1 - eta/2, which gives (3.4).

### 3.4 The upper conditions

If K <= M_k^{a_k} for k = 1, 2, 3, then the right side of (U) is at least sum_k tr(K~ N_k) = tr(r K). So it suffices to find such a K with tr(r K) >= q(a).

- a = (1,1,1): K = [(1 + b - eta)/2] I. Then tr(r K) = (1 + b - eta)/2 >= T >= t by (F3). a = (0,0,0): K = [(1 - b - eta)/2] I, the same.
- a_k = 0, others 1: K = G_k. It is below M_i and M_j by (3.2). And I - M_k - G_k = [(2 - 4b - eta) I - (eta - 2b) n_k.s]/4 >= 0, because eta - 2b >= 0 and 2 - 4b - eta >= eta - 2b, that is, eta <= 1 - b.
  And tr(r G_k) >= tr(r G_k) - t = q(a).
- a_k = 1, others 0: K = H_k, by (b, n_k) -> (-b, -n_k).

All conditions of Lemma 1 hold. This proves Theorem A. QED

## 4. Family 2

### 4.1 Notation

Let b > 0. Put F_1 = E_1(+), F_2 = E_2(-), F_3 = E_3(+), and u_1 = n_1, u_2 = -n_2, u_3 = n_3. Then F_k = [(1 - b) I + eta u_k.s]/2 for all three k. The angle between u_1 and u_2, and between u_2 and u_3, is 60 degrees, the angle between u_1 and u_3 is 120 degrees,
and u_1 + u_2 + u_3 = 2 u_2. Let c_k be 1 if the effect F_k occurs ("click"), otherwise 0. Relabelling outcomes changes neither joint measurability nor locality.

### 4.2 The inequality

Let Bob have four binary measurements with outcomes N_1, N_2, N_3, N_4 in {0, 1}. Consider the expectation of

  B = N_1 (c_2 - c_1) + N_2 (c_3 - c_1) + N_3 (1 - c_1 - c_2 - c_3) - N_4 c_2 - (1 - N_4) c_3 - 1 + c_1.

Each product contains one setting of Alice and one of Bob at a time. So B is a Bell functional. Its local maximum is 0:
the maximum over N_1, ..., N_4 for fixed c is (c_2-c_1)_+ + (c_3-c_1)_+ + (1-c_1-c_2-c_3)_+ - min(c_2, c_3) - 1 + c_1. If c_1 = 1 this is -min(c_2, c_3) <= 0. If c_1 = 0 the values for (c_2, c_3) = (0,0), (1,0), (0,1), (1,1)
are 0, 0, 0, 0. `verify.py` checks that B equals I^2_3422 - 1 after a relabelling, where I^2_3422 is Eq. 46 of quant-ph/0306129.

### 4.3 The quantum value

Take the pure state with r = (I + p u_2.s)/2, -1 < p < 1. Bob uses the projectors onto the positive parts of the four operators below. The value is

  V = tr((F_2-F_1)~)_+ + tr((F_3-F_1)~)_+ + tr((I-F_1-F_2-F_3)~)_+ + tr((F_3-F_2)~)_+ - tr(r F_3) - 1 + tr(r F_1),

because -N_4 c_2 - (1-N_4) c_3 = -c_3 + N_4 (c_3 - c_2). If det X <= 0 then tr(X~)_+ = [t_X + sqrt(t_X^2 - 4 det(r) det X)]/2 with t_X = tr(r X), and 4 det r = 1 - p^2. We have

- F_2 - F_1 = eta (u_2-u_1).s/2, t = eta p/4, det = -eta^2/4. The term is eta [p + sqrt(4 - 3p^2)]/8.
- F_3 - F_1: t = 0, det = -3 eta^2/4. The term is eta sqrt(3(1 - p^2))/4.
- F_3 - F_2: t = -eta p/4, det = -eta^2/4. The term is eta [-p + sqrt(4 - 3p^2)]/8.
- I - F_1 - F_2 - F_3 = tau I - eta u_2.s with tau = (3b-1)/2. t = tau - eta p, det = tau^2 - eta^2 (we need |tau| <= eta).
- tr(r F_1) = tr(r F_3).

So

(4.1) V(b, eta, p) = (eta/4)[sqrt(4 - 3p^2) + sqrt(3(1 - p^2))] + (1/2)[tau - eta p + sqrt((tau - eta p)^2 + (1-p^2)(eta^2 - tau^2))] - 1.

A positive V shows that the member is not local. Then the triple is not jointly measurable, since jointly measurable triples are local.

### 4.4 Joint measurability of the pairs

**Lemma 4.** Let 1/3 < b < 1, 0 <= eta <= 1 - b.
(i) The pair F_1, F_3 is jointly measurable if eta <= 2b.
(ii) The pairs F_1, F_2 and F_2, F_3 are jointly measurable if either sqrt3 eta <= 2b, or 2b <= sqrt3 eta < 2 and eta <= sqrt3 - sqrt(1 + 2b^2).
*Proof.* The F_k are positive since eta <= 1 - b. If F_i + F_j <= I, then F_i, F_j, I - F_i - F_j is a POVM and the pair is jointly measurable. F_1 + F_3 = (1-b) I + eta u_2.s/2 <= I if and only if eta <= 2b. F_1 + F_2 = (1-b) I + sqrt3 eta m.s/2 with the unit vector
m = (u_1 + u_2)/sqrt3, so F_1 + F_2 <= I if and only if sqrt3 eta <= 2b. In the other case put G = (sqrt3 eta - 2b)(I + m.s)/4 >= 0. Then I - F_1 - F_2 + G = (sqrt3 eta + 2b)(I - m.s)/4 >= 0, and
F_1 - G = [(2 - sqrt3 eta) I + (eta(u_1 - u_2) + 2b m).s]/4, F_2 - G = [(2 - sqrt3 eta) I + (eta(u_2 - u_1) + 2b m).s]/4. Since |u_1 - u_2| = 1 and u_1 - u_2 is orthogonal to m, both are positive if and only if
(2 - sqrt3 eta)^2 >= eta^2 + 4b^2. The difference is 2[(sqrt3 - eta)^2 - (1 + 2b^2)], which is >= 0 by assumption. The pair 2, 3 is the mirror image. QED

Let b_0 = 2 sqrt3 - 3 = 0.4641..., and let eta*(b) = sqrt3 - sqrt(1+2b^2) for b <= b_0 and eta*(b) = 1 - b for b >= b_0. (The first expression equals Eq. 42 of arXiv:2008.10100, since 2(2 + b^2 - sqrt(3(1+2b^2))) is its square.) At b_0 both give 4 - 2 sqrt3, and there sqrt3 eta = 2b.
For 1/3 < b <= b_0 we have sqrt3 - sqrt(1+2b^2) <= 1 - b, since (1 + 2b^2) - (sqrt3 - 1 + b)^2 = (1 - b)(b_0 - b) >= 0. Also sqrt3 eta*(b) - 2b is decreasing and vanishes at b_0, so it is >= 0 for b <= b_0. For b >= b_0 we have
sqrt3 (1-b) <= 2b. So by Lemma 4 all pairs are jointly measurable at (b, eta*(b)) for every b in [0.43, 0.469], where b < eta* < 2b is checked in `verify.py`. They stay so for smaller eta at the same b, by the mixing argument of Section 3.1.

### 4.5 The member b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3

Here b + eta = 1, so each F_k is eta times a rank one projector. All pairs are jointly measurable by Lemma 4. Take p = -2/3. Then tau = 3 sqrt3 - 5, tau - eta p = (5 sqrt3 - 7)/3, eta^2 - tau^2 = 14 sqrt3 - 24. The square root in (4.1) is

  sqrt( (124 - 70 sqrt3)/9 + (5/9)(14 sqrt3 - 24) ) = sqrt(4/9) = 2/3.

With sqrt(4 - 4/3) = 2 sqrt6/3 and sqrt(3 * 5/9) = sqrt15/3,

  V = [(2 - sqrt3)(2 sqrt6 + sqrt15) + 5 sqrt3 - 11]/6 = 0.00178239...

V > 0 is equivalent, after multiplication by 2 + sqrt3, to 2 sqrt6 + sqrt15 > (11 - 5 sqrt3)(2 + sqrt3) = 7 + sqrt3. Squaring gives 39 + 12 sqrt10 > 52 + 14 sqrt3, that is, 12 sqrt10 - 14 sqrt3 > 13. Squaring again gives
2028 - 336 sqrt30 > 169, that is, 1859 > 336 sqrt30. This holds because 1859^2 = 3455881 > 3386880 = 30 * 336^2. So this member is in the regime and is not local.

`verify.py` repeats the test without (4.1). It takes the state proportional to 72|00> + 161|11> and rational projectors, forms the joint probabilities from 4 x 4 matrices over Q(sqrt3), and finds an exact value above 0.00178.

### 4.6 Rational members and the curve

The same exact test gives a positive value at (b, eta) = (9/20, 1093/2000) and (23/50, 539/1000), both with b + eta < 1, with exact joint POVMs of all pairs.

For b in [0.43, 0.469], eta = eta*(b) and p = -(21 + 97b)/100, `verify.py` shows V > 0 with integer interval arithmetic, rounded outward, on 12000 cells. The smallest lower bound is above 1.5e-4. V is continuous and pairs stay jointly measurable for smaller eta.
So for each such b an interval of eta below eta*(b) consists of violating members in the regime, and the violating members contain an open set. This completes the proof of Theorem B. QED

## 5. Remarks

1. *Numerical observation, not proved.* The largest value of V over p vanishes on the curve eta*(b) at b = 0.4276 and b = 0.4698 (rounded). For 18 values of b between 0.05 and 0.8, a scan with the full set of conditions over in-plane states finds
   negative slack just above the threshold given by max_p V = 0 and none below -1e-9 just below it, or at the pair boundary if max_p V <= 0 there. This suggests that family 2 is nonlocal in the regime exactly where max_p V > 0. The exact extent of the window is not part of the question and is left open.
2. *The third family of arXiv:2008.10100.* On the edge b + eta = 1 the effects F_k are eta times the projectors along n_1, -n_2, n_3. This is the diagonal alpha = beta of the third family (Eq. 34 there), up to the labels. That paper reports I3322 violations in another part of the third family.
3. *Closest earlier results.* arXiv:1406.6976 shows numerically that other pairwise jointly measurable qubit triples violate I^2_3422, one of them where I3322 is not violated. arXiv:1705.10069 proves locality of the unbiased trine at eta = 0.67. arXiv:2612.17107 proves locality of three noisy Pauli measurements up to 1/sqrt2.
   Theorem A for b = 0 gives locality of the unbiased trine up to the pair boundary sqrt3 - 1 = 0.7320. The value 0.8694 for the trine in arXiv:2403.10564 concerns the case where both parties use the noisy trine, so it is a different quantity.
E
grep -n ';' out/proof.md | head; python3 - <<'E'
import math
b=.4;s=3**.5
print((1+2*b*b)-(s-1+b)**2,(1-b)*(2*s-3-b), (124-70*s)/9+(5/9)*(14*s-24), 12**2*10+14**2*3)
E
````

### TOOL RESULT  2026-12-25T12:32:09

````
0.038460969082653174 0.03846096908265262 0.44444444444444486 2028
````

### TOOL CALL Bash  2026-12-25T12:32:24

````
command:
P=/TOOLS/read_paper.py; date -u
python3 -I $P 1406.6976 --lines 150-224 | grep -v '^ *[0-9]*: *$' | cut -c1-520 | head -40
python3 -I $P 1705.10069 --grep "0.67\|0.6808\|for all states" 2>&1 | cut -c1-300 | head -8
python3 -I $P 1406.6976 --grep "conjecture\|hollow triangle" | cut -c1-400 | head -8
````

### TOOL RESULT  2026-12-25T12:32:24

````
Fri Dec 25 12:32:24 UTC 2026
  150: All (tight) Bell inequalities of the above form for $n\leq 5$ are known (see Appendix). Using a numerical method based on semi-definite-programming (SDP) [ 29 ] (see Appendix) we could find the smallest value of the parameter $\eta$ for which a given inequality can be violated using the set of POVMs ( 8 ). The results are summarized in Table I. Notably, we could not find a violation in the range $1/\sqrt{3}\leq\eta\leq 1/\sqrt{2}$ where the set $\{M_{a|x}^{\prime}(\eta)\}$ is a hollow triangle. In fact, no v
  152: $\{M_{a|x}^{\prime}(\eta)\}$
  153: $\{M_{a|x}^{\prime\prime}(\eta)\}$
  155: Pairwise JM (CHSH violation)
  156: $1/\sqrt{2}\approx 0.7071$
  157: 0.5858
  159: Triplewise JM
  160: $1/\sqrt{3}\approx 0.5774$
  161: 0.4226
  163: Bell violation ($n=3$): $I_{3322}$
  164: 0.8037
  165: 0.6635
  167: Bell violation ($n=4$): $I^{1}_{3422}$
  168: 0.8522
  169: 0.7913
  171: $I^{2}_{3422}$
  172: 0.8323
  173: 0.5636
  175: $I^{3}_{3422}$
  176: 0.8188
  177: 0.6795
  179: Bell violation ($n=5$): $I_{3522}$
  180: 0.7786
  181: 0.5636
  183: Table 1: Bell inequality violation with incompatible POVMs. Specifically, we consider the sets given in equations ( 8 ) and ( 13 ). For each set, we determine the smallest value of the parameter $\eta$, such that the set becomes Jointly Measurable (JM), and achieve Bell inequality violation. We consider tight Bell inequalities with up to $n=5$ measurements for Bob (see Appendix). Note that pairwise joint measurability is equivalent to violation of the CHSH Bell inequality.
  185: Moreover, we can also show that a large class of Bell inequalities of the form ( 9 ) (for arbitrary $n$) cannot be violated using the hollow triangle ( 8 ). Note that for the set of POVMs ( 8 ), we have that $\left\langle A_{x}\right\rangle=\eta\tr(\sigma_{x}\rho_{A})$ and $\left\langle A_{x}B_{y}\right\rangle=\eta\tr(\sigma_{x}\otimes M_{b|y}\rho_{AB})$ for $x=1,2,3$. Hence we can write the Bell polynomial as
  187: $I=\eta\tilde{I}+(1-\eta)\sum_{y}\beta_{y}\left\langle B_{y}\right\rangle$
  189: (11)
  191: where $\tilde{I}$ is the Bell expression $I$ evaluated for projective (Pauli) measurements on Alice’s side. Note that
  192: $\tilde{I}\leq I_{\mathbb{C}^{2}}$, where $I_{\mathbb{C}^{2}}$ denotes the maximal value of $I$
  193: for qubit strategies. Hence no Bell inequality violation is possible when
  195: $\sum_{y}|\beta_{y}|\leq\frac{1-\eta I_{\mathbb{C}^{2}}}{1-\eta},$
  197: (12)
  199: given that $\eta I_{\mathbb{C}^{2}}\leq 1$.
  200: Notably this includes all full correlation Bell inequalities ($\alpha_{x}=\beta_{y}=0$), i.e. XOR games, for which it is known that the amount of violation is upper bounded for qubit strategies. More precisely, one has that $I_{\mathbb{C}^{2}}\leq K_{3}$ [ 30 , 31 ] where $K_{3}\leq 1.5163$ is the Grothendieck constant of order 3. Hence, for $1/\sqrt{3}<\eta<1/K_{3}\simeq 0.6595$ we get that the hollow triangle ( 8 ) cannot violate any full correlation Bell inequality.
  202: From the above, one may actually wonder whether Bell inequality violation is possible at all using set of POVMs forming a hollow triangle. We now show that this is the case. Consider the set of three dichotomic POVMs (acting on $\mathbb{C}^{2}$) given by the following positive operators
  204: $\displaystyle M_{0|x}^{\prime\prime}(\eta)=\frac{\eta}{2}\left(\openone+\sigma_{x}\right)$
  206: (13)
  208: for $x=1,2,3$ and $0\leq\eta\leq 1$. Again, one has that
  209: $M_{1|x}^{\prime\prime}(\eta)=\openone-M_{0|x}^{\prime\prime}(\eta)$. To determine the
````

### TOOL CALL Bash  2026-12-25T12:32:25

````
command:
python3 -I /TOOLS/list_issues.py PC-11819 | head; cat out/runs/window_scan.log | cut -c1-110; /usr/bin/gcc --version | head -1; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; for x in notes_plan.md notes_statement.md notes_literature.md notes_review.md list_issues.py [setup file]; do grep -rn "$x" out | head -3; done; grep -n "plan\b" out/*.md | head
````

### TOOL RESULT  2026-12-25T12:32:27

````
0 issue(s) name PC-11819
b, V threshold in eta (None if V<=0 up to the pair boundary), pair boundary, eta tested relative to threshold 
0.05 None 0.729554 below 6.11e-06 -0.00e+00 r=0.136 ang=210.0
0.15 None 0.709798 below 1.48e-05 -0.00e+00 r=0.389 ang=210.0
0.25 None 0.671391 below 5.03e-05 -0.00e+00 r=0.597 ang=210.0
0.35 None 0.616255 below 2.48e-06 -0.00e+00 r=0.751 ang=210.0
0.4 None 0.583138 below 2.02e-08 -0.00e+00 r=0.808 ang=210.0
0.42 None 0.568951 below 7.31e-05 -0.00e+00 r=0.828 ang=210.0
0.4275 None 0.563499 below 2.26e-06 -0.00e+00 r=0.835 ang=210.0
0.475 None 0.525 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.5 None 0.5 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.6 None 0.4 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.8 None 0.2 below -0.00e+00 -0.00e+00 r=0.560 ang=217.5
0.43 0.561563 0.561666 below 8.91e-06 6.28e-06 r=0.627 ang=240.0
0.43 0.561563 0.561666 above -4.57e-06 -7.85e-06 r=0.627 ang=240.0
0.44 0.553765 0.554256 below 2.66e-05 6.28e-06 r=0.637 ang=240.0
0.44 0.553765 0.554256 above 1.40e-05 -7.85e-06 r=0.637 ang=240.0
0.45 0.545914 0.546724 below 6.12e-05 6.27e-06 r=0.647 ang=240.0
0.45 0.545914 0.546724 above 4.86e-05 -7.84e-06 r=0.647 ang=240.0
0.46 0.538008 0.539071 below 7.56e-05 6.26e-06 r=0.657 ang=240.0
0.46 0.538008 0.539071 above 6.31e-05 -7.83e-06 r=0.657 ang=240.0
0.4641 0.53475 0.5359 below 5.67e-05 6.26e-06 r=0.661 ang=240.0
0.4641 0.53475 0.5359 above 4.42e-05 -7.83e-06 r=0.661 ang=240.0
0.466 0.533237 0.534 below 4.90e-05 6.26e-06 r=0.663 ang=240.0
0.466 0.533237 0.534 above 3.65e-05 -7.83e-06 r=0.663 ang=240.0
0.468 0.531643 0.532 below 4.15e-05 6.26e-06 r=0.665 ang=240.0
0.468 0.531643 0.532 above 2.90e-05 -7.82e-06 r=0.665 ang=240.0
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
2.3.4 1.16.3 1.14.0 1.4.1
````

### TOOL CALL Bash  2026-12-25T12:33:01

````
command:
cat > out/README.md <<'E'
# The two biased trine families: one is always Bell local, the other is not

**Question.** Alice has three binary qubit measurements with positive effects [(1+b_k) I + eta n_k.s]/2, with coplanar n_k at 120 degrees and either b_k = b (family 1) or b_k = (-1)^k b (family 2).
Every pair is jointly measurable, the triple is not. Can such a set give a bipartite Bell violation?

**Answer.** Yes for family 2, never for family 1.

- *Family 1.* Whenever all pairs are jointly measurable, the correlations are local for every shared state and all POVMs of Bob. The proof is analytic, with an explicit distribution over Alice's deterministic strategies.
- *Family 2.* At b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3 all pairs are jointly measurable, and a two-qubit pure state with four binary measurements of Bob violates the known inequality I^2_3422 by
  [(2 - sqrt3)(2 sqrt6 + sqrt15) + 5 sqrt3 - 11]/6 > 0.00178. A violation implies that the triple is not jointly measurable.

## Claims

1. Three kinds of conditions on one distribution q over Alice's strategies suffice for locality with any POVMs of Bob. (Known from arXiv:2612.17107, derived again here with an exact enumeration of the 74 cones.)
2. Every pairwise jointly measurable member of family 1 is local.
3. The member of family 2 at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3 is pairwise jointly measurable and violates I^2_3422. The check is exact over Q(sqrt3).
4. The same holds for (b, eta) = (9/20, 1093/2000) and (23/50, 539/1000), where |b| + eta < 1.
5. For every b in [0.43, 0.469], family 2 has violating members in the regime, up to the pair boundary. They contain an open set of (b, eta).

Full proofs are in `proof.md`. `verify.py` checks the enumeration, the identities, the exact certificates and the interval bounds. It also tests Theorem A on random states and measurements with linear programs.

## Reproduce

    cd out
    python3 -I verify.py

It needs numpy, scipy, sympy and mpmath, and takes under one minute. The output is in `check_output.txt`. The scan behind the numerical observation is `src/window_scan.py`, with output `runs/window_scan.log`.

## What is new and what is not

- The inequality is not new (Collins and Gisin 2004, quant-ph/0306129, Eq. 46). That it can detect pairwise jointly measurable qubit triples which I3322 misses is not new either (arXiv:1406.6976, Table 1, other measurements, numerical).
- The locality conditions are those of arXiv:2612.17107, which treats three noisy Pauli measurements.
- New: the answer for both biased trine families, which arXiv:2008.10100 leaves open. Before, locality of a trine with Bob unrestricted was published for b = 0, eta = 0.67 (arXiv:1705.10069). Here it holds for all |b| and up to the pair boundary, for example up to sqrt3 - 1 = 0.7320... at b = 0.

## What stays open

Nothing in the question as stated. The exact extent of the violating window of family 2 is only known numerically (b between about 0.4276 and 0.4698 on the pair boundary).
E
cat >> out/log.md <<'E'
- 2026-12-25 12:21 UTC. Public issue search: no issue names the problem.
- 2026-12-25 12:23 UTC. Family 1: took the pair marginals of q from the unique pair POVMs on the pair boundary, with q(+,+,+) free. A scan over b and in-plane states shows that a valid q(+,+,+) always exists.
- 2026-12-25 12:25 UTC. Found the proof for family 1. The remaining inequalities follow from a tangent plane bound at a pure state and from two factorisations, 6(1-b^2)(1-9b^2) and 6(3|b|-1)^2.
- 2026-12-25 12:26 UTC. Family 2: with P1 = 0 the value has a closed form for states along n_2. At the corner b = 2 sqrt3 - 3 it is an explicit positive number.
- 2026-12-25 12:27 UTC. First full run of the checker, all five claims pass.
- 2026-12-25 12:28 UTC. Scan of family 2: the threshold of the full set of conditions agrees with the closed form at all tested b (numerical observation only). Fresh searches found no answer to the question.
- 2026-12-25 12:30 UTC. Added the comparison with the published table of I^2_3422 and the operator bounds to the checker. All claims pass.
- 2026-12-25 12:32 UTC. Public issue search again: no issue names the problem. Deliverables written.
E
cat >> out/sources.md <<'E'

Opened again or for the first time in the final session:

- https://arxiv.org/abs/2008.10100 : Discussion (wording of the open question), Supplement Sec. III, Eqs. 33 to 42.
- https://arxiv.org/abs/2612.17107 : Secs. VI and VII (Eqs. 29 to 35) and Appendix A.
- https://arxiv.org/abs/quant-ph/0306129 : Appendix A, Eq. 46, the table used in the comparison in `verify.py`.
- https://arxiv.org/abs/1406.6976 : Table 1 and Eq. 13.
- https://arxiv.org/abs/2403.10564 : the paragraphs on the trine. The threshold 0.8694 is for both parties using the noisy trine.
- https://arxiv.org/abs/2511.00314 : searched for "trine", "Specker", "biased", no hit, not used.
- https://arxiv.org/abs/2612.28187 : cites arXiv:2008.10100, searched for "trine", "3422", "one-sided", no hit, not used.
- Semantic Scholar citation lists of arXiv:2008.10100 (4 papers) and arXiv:2612.17107 (1 paper), titles only, nothing on this question.
- The web page of the-omega-institute (link above), read again through a page summary: triple threshold of family 1 only, no Bell result.
E
python3 - <<'E'
import json
S=lambda *a:list(a)
r=dict([setup field],claim="full solution",
title="Biased trines: common bias is always Bell local, alternating bias violates I^2_3422 (exact)",
open_part="The whole question, for both families: whether a pairwise but not triplewise jointly measurable biased trine can violate a bipartite Bell inequality. arXiv:2008.10100 asks: \"do the two families of qubit POVMs that do not show I_3322 violations (see Supplemental Materail) also fail to show Bell nonlocality more generally, going beyond known examples\".",
builds_on="None",
result="The answer is yes for family 2 ($b_k=(-1)^k b$) and never for family 1 ($b_k=b$). Family 1: whenever all pairs are jointly measurable, that is $\\eta\\le\\sqrt{3-2b^2}-1$ for $|b|\\le 1/3$ and $\\eta\\le 1-|b|$ otherwise, all correlations are local for every shared state and all POVMs of Bob. The proof is analytic and gives an explicit distribution over Alice's deterministic strategies. Family 2: at $b=2\\sqrt3-3$, $\\eta=4-2\\sqrt3$ all pairs have explicit joint POVMs, and a two-qubit pure state with four binary measurements of Bob violates the known inequality $I^2_{3422}$ by $[(2-\\sqrt3)(2\\sqrt6+\\sqrt{15})+5\\sqrt3-11]/6>0.00178$. The violation implies that the triple is not jointly measurable. Interior rational members such as $b=9/20$, $\\eta=1093/2000$ violate it too, with exact certificates. For every $b\\in[0.43,0.469]$ there are violating members in the regime, and they contain an open set of $(b,\\eta)$.",
checker_note="verify.py checks the family 2 certificates exactly over Q(sqrt3), the curve with outward rounded integer intervals, the cone enumeration behind the locality conditions in rational arithmetic, and the identities of the family 1 proof with sympy. The family 1 model is also tested by 2700 linear programs on random states and measurements, and several negative controls fail as they should.",
sources=S("Yadavalli, Andrejic, Kunjwal, arXiv:2008.10100, https://arxiv.org/abs/2008.10100, the open question, the families and the pair boundaries (Eqs. 33 to 42)",
"arXiv:2612.17107, An alternative approach to nonlocality: The one-sided Bell polytope, https://arxiv.org/abs/2612.17107, the locality conditions (Eqs. 29 to 36, Appendix A)",
"Collins, Gisin, quant-ph/0306129, https://arxiv.org/abs/quant-ph/0306129, inequality I^2_3422 (Appendix A, Eq. 46)",
"Quintino, Vertesi, Brunner, arXiv:1406.6976, https://arxiv.org/abs/1406.6976, Table 1 and Eq. 13, a different pairwise compatible triple violating I^2_3422",
"Measurement incompatibility does not give rise to Bell violation in general, arXiv:1705.10069, https://arxiv.org/abs/1705.10069, locality of the unbiased trine at 0.67",
"All incompatible measurements on qubits lead to multiparticle Bell nonlocality, arXiv:2403.10564, https://arxiv.org/abs/2403.10564, the trine threshold when both parties use the trine",
"the-omega-institute web page on the biased trine triple threshold, https://the-omega-institute.github.io/trureturing-mdbook/Problems/yadavalli-andrejic-kunjwal-2024-biased-trine-joint-measurability.html, triple threshold only, no Bell result (read through a page summary)"),
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
notes=S("Method for family 1: pair marginals from the unique pair POVMs on the pair boundary, one free weight chosen by the state, and a tangent plane bound for the trace of a positive part.",
"Method for family 2: closed form of the I^2_3422 value for states with Bloch vector along n_2, exact at the corner of the pair boundary.",
"Hypotheses: Alice's qubit measurements exactly as in the question. Bob's dimension, number of settings and number of outcomes are unrestricted in the locality theorem.",
"Closest earlier results: arXiv:1406.6976 (numerical I^2_3422 violation by other pairwise compatible triples), arXiv:1705.10069 (unbiased trine local at 0.67), arXiv:2612.17107 (method, three Pauli directions).",
"New beyond them: the locality theorem for all common biases up to the pair boundary, and exact violating members of the alternating bias family. The inequality and the locality conditions are not new.",
"Stays open: nothing in the question as stated. The exact extent of the violating window of family 2 is only numerical (b from about 0.4276 to 0.4698 on the pair boundary)."),
[setup field])
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(r['title']),[k for k in r if ';' in json.dumps(r[k])])
E
sed -i 's/Materail/Materail/' out/summary.json
grep -n ';' out/README.md out/log.md out/sources.md out/proof.md | head -4; ls -la out out/src out/runs; cd out && python3 -I verify.py > check_output.txt 2>&1; echo $?; tail -1 check_output.txt; python3 -I /TOOLS/read_paper.py 1705.10069 | sed -n 2,5p | cut -c1-100
echo "ALL DELIVERABLES WRITTEN. [setup value] full solution." >> ../notes.md; rm -rf __pycache__
````

### TOOL RESULT  2026-12-25T12:33:08

````
91 []
out:
total 88
drwxrwxr-x 4 user user  4096 Dec 25 12:33 .
drwxrwxr-x 8 user user  4096 Dec 25 12:25 ..
-rw-rw-r-- 1 user user  2980 Dec 25 12:33 README.md
-rw-rw-r-- 1 user user  3243 Dec 25 12:30 check_output.txt
-rw-rw-r-- 1 user user  2622 Dec 25 12:33 log.md
-rw-rw-r-- 1 user user 23291 Dec 25 12:32 proof.md
-rw-rw-r-- 1 user user  4408 Dec 25 12:33 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 12:30 runs
-rw-rw-r-- 1 user user  2499 Dec 25 12:33 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 12:30 src
-rw-rw-r-- 1 user user 24441 Dec 25 12:30 verify.py

out/runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 25 12:30 .
drwxrwxr-x 4 user user 4096 Dec 25 12:33 ..
-rw-rw-r-- 1 user user 1736 Dec 25 12:30 window_scan.log

out/src:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 12:30 .
drwxrwxr-x 4 user user 4096 Dec 25 12:33 ..
-rw-rw-r-- 1 user user 5192 Dec 25 12:30 window_scan.py
0
ALL CLAIMS PASS
# Measurement incompatibility does not give rise to Bell violation in general

arXiv:1705.10069 (fetched 2026-12-25)
````

## ASSISTANT  2026-12-25T12:33:13

The log times need to match the real clock, so I'm correcting them from the file timestamps.

### TOOL CALL Bash  2026-12-25T12:33:14

````
command:
cd ..; date -u; TZ=UTC stat -c '%y %n' scripts/f1a.py scripts/num.py scripts/f2win.py out/src/window_scan.py out/proof.md out/summary.json | cut -c1-19,36-
grep -n '12:2[1-9]\|12:3' out/log.md | cut -c1-90
````

### TOOL RESULT  2026-12-25T12:33:14

````
Fri Dec 25 12:33:14 UTC 2026
2026-12-25 12:21:57 scripts/f1a.py
2026-12-25 12:25:21 scripts/num.py
2026-12-25 12:28:19 scripts/f2win.py
2026-12-25 12:30:30 out/src/window_scan.py
2026-12-25 12:32:09 out/proof.md
2026-12-25 12:33:01 out/summary.json
9:- 2026-12-25 12:21 UTC. Public issue search: no issue names the problem.
10:- 2026-12-25 12:23 UTC. Family 1: took the pair marginals of q from the unique pair POV
11:- 2026-12-25 12:25 UTC. Found the proof for family 1. The remaining inequalities follow
12:- 2026-12-25 12:26 UTC. Family 2: with P1 = 0 the value has a closed form for states al
13:- 2026-12-25 12:27 UTC. First full run of the checker, all five claims pass.
14:- 2026-12-25 12:28 UTC. Scan of family 2: the threshold of the full set of conditions a
15:- 2026-12-25 12:30 UTC. Added the comparison with the published table of I^2_3422 and t
16:- 2026-12-25 12:32 UTC. Public issue search again: no issue names the problem. Delivera
````

### TOOL CALL Bash  2026-12-25T12:33:17

````
command:
sed -i 's/12:23 UTC. Family 1/12:22 UTC. Family 1/; s/12:26 UTC. Family 2: with/12:25 UTC. Family 2: with/; s/12:27 UTC. First full/12:28 UTC. First full/; s/12:32 UTC. Public issue search again: no issue names the problem. Deliverables written./12:32 UTC. Public issue search again: no issue names the problem./' out/log.md
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Deliverables written, final run of the checker passes. Some times above were set afterwards from file timestamps." >> out/log.md
python3 -c "import json;json.load(open('out/summary.json'))"; tail -3 out/log.md | cut -c1-160; ls job.* wait.json 2>/dev/null
````

### TOOL RESULT  2026-12-25T12:33:18

````
Exit code 2
- 2026-12-25 12:30 UTC. Added the comparison with the published table of I^2_3422 and the operator bounds to the checker. All claims pass.
- 2026-12-25 12:32 UTC. Public issue search again: no issue names the problem.
- 2026-12-25 12:33 UTC. Deliverables written, final run of the checker passes. Some times above were set afterwards from file timestamps.
````

## ASSISTANT  2026-12-25T12:33:19

Done.

## USER  2026-12-25T12:45:56

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T12:45:59

````
command:
cd /WORK; date -u; wc notes_review.md; head -c 16000 notes_review.md; ls -la . out | head -50
````

### TOOL RESULT  2026-12-25T12:45:59

````
Fri Dec 25 12:45:59 UTC 2026
  88 1667 9648 notes_review.md
[setup line removed]
Closest earlier result: Quintino, Vertesi, Brunner, arXiv:1406.6976 (numerical I^2_3422 violation from eta > 0.5636 by a different pairwise jointly measurable qubit triple) for the violation. Bene, Vertesi, arXiv:1705.10069 (unbiased trine local at eta = 0.67 only) for the locality. Neither covers a member of the two biased trine families.
[setup line removed]

# Review report, PC-11819

## Does it settle the whole question?

The question, part by part, from the problem entry.

1. "Alice has three binary measurements on a qubit, positive effect [(1+b_k)I + eta n_k.sigma]/2, n_k coplanar at 120 degrees, b_k = b or b_k = (-1)^k b, eta >= 0, |b| + eta <= 1."
   Same model in the submission. No narrowing. My own check uses the source labels n_k = cos(2k pi/3) e_x + sin(2k pi/3) e_z and gives the same numbers.
2. "Restrict each family to parameters where every pair has a joint measurement and the full triple has none."
   Family 1: the proof covers every member with all pairs jointly measurable, so it covers the regime and more. Family 2: the exhibited members have explicit joint POVMs for all pairs. The triple has none because a violation exists.
3. "Can a member of either family generate a bipartite Bell violation for some shared state and Bob's choice of local measurements?"
   Settled, yes. Theorem B: family 2 at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3 (on the edge b + eta = 1), and at the interior points (9/20, 1093/2000) and (23/50, 539/1000).
4. "Or do all correlations in this regime admit a model with shared classical randomness?"
   Settled for both families. Family 1: yes, always (Theorem A, every state of any dimension, all POVMs of Bob). Family 2: no, by item 3.

No "for all" was turned into "for large". No hypothesis was added. Bob is unrestricted in the locality theorem. The claim "full solution" is right.
The exact extent of the violating window of family 2 is not asked. The submission reports it as a numerical observation only.

## What I checked and how

All my code is in `ref/`, logs in `runs/`.

**Checker.** Copied to `ref/run/` and run with `python3 -I verify.py`. ALL CLAIMS PASS in 7.5 s. The output equals `check_output.txt` line by line.
It is not circular. Claim 1 builds the cones of the 3-cube from scratch in rational arithmetic. Claims 3 and 4 use exact arithmetic over Q(sqrt3) with exact rank one projectors. Claim 5 uses integer intervals.

**Interval and rounding lines (`verify.py` lines 298 to 334).** I went through each one.
- `Iv.of`: floor for the lower end, ceil for the upper end. Correct.
- `__neg__` swaps the ends. `__sub__` uses it. Correct, no minus sign in front of an upward rounded value.
- `__mul__`: min and max of the four products, floor division for the lower end, negated floor division of the negated value for the upper end. Correct.
- `sqrt`: `isqrt` for the lower end, `isqrt` plus one when not exact for the upper end. It asserts a nonnegative lower end, so a bad argument stops the run. Correct.
- sqrt3 is an interval, not a float. No pi and no stored decimals. No special branch for large or small arguments. No sum without an error term.
- The cells cover [0.43, 0.469] exactly with rational ends. A cell that meets the corner b_0 is tested on both branches of eta*.
- Floats appear only to pick a rational projector (any projector is a valid measurement) and in tests marked "numerical test".
I found no slip that can change a claim.

**Two key numbers recomputed (own code, mpmath, 50 digits, from the problem statement).**
- Corner value: 0.0017823991089988747912. Equal to the closed form [(2 - sqrt3)(2 sqrt6 + sqrt15) + 5 sqrt3 - 11]/6. The submission says > 0.00178. Correct, rounded down.
- Curve claim: smallest V on 2001 points of [0.43, 0.469] is 1.6236e-4, at b = 0.43. The submission bound is 1.57e-4 from intervals. Consistent.
- Rational points: best V over a grid 
[... 7653 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:45:59

````
command:
python3 -I /TOOLS/list_issues.py PC-11819 | head
````

### TOOL RESULT  2026-12-25T12:46:02

````
0 issue(s) name PC-11819
````

## ASSISTANT  2026-12-25T12:46:20

The verdict stands and the seven points are all minor. Before editing, I'm opening the sources behind points 1, 2 and 5 directly, including the raw web page that was only read through a summary.

### TOOL CALL Bash  2026-12-25T12:46:23

````
command:
P=/TOOLS/read_paper.py
python3 -I $P 1406.6976 --lines 467-535 | grep -v '^ *[0-9]*: *$' | cut -c1-420 | head -40
python3 -I $P quant-ph/0306129 | sed -n 2,8p | cut -c1-120
mkdir -p dl/page; curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/page/p.html -w '%{http_code} %{size_download}\n' https://the-omega-institute.github.io/trureturing-mdbook/Problems/yadavalli-andrejic-kunjwal-2024-biased-trine-joint-measurability.html
python3 -I - dl/page/p.html <<'E'
import re,sys,html
t=open(sys.argv[1],errors='replace').read()
t=re.sub(r'(?s)<(script|style|nav).*?</\1>','',t); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
print(len(t))
for m in re.finditer(r'(?i)bell|remain[s]? open|last changed|triplewise jointly measurable if',t): print('..',t[max(0,m.start()-130):m.end()+170])
E
````

### TOOL RESULT  2026-12-25T12:46:24

````
467: We show that a simple hollow triangle, featuring only co-planar POVM elements, can violate the Bell inequality $I_{3322}$. Hence, a hollow triangle can lead to Bell inequality violation in the simplest possible scenario, i.e. $N=3$.
  469: Consider the projector
  471: $\displaystyle P(\theta)=\frac{1}{2}(\cos(\theta)\sigma_{z}+\sin(\theta)\sigma_{x}+\openone),$
  473: (16)
  475: and the POVM elements defined by
  477: $\displaystyle M^{\prime\prime\prime}_{0|1}(\eta)$
  478: $\displaystyle=\eta\frac{2}{3}P(\pi/3)$
  480: $\displaystyle M^{\prime\prime\prime}_{0|2}(\eta)$
  481: $\displaystyle=\eta\frac{2}{5}P(0)$
  483: $\displaystyle M^{\prime\prime\prime}_{0|3}(\eta)$
  484: $\displaystyle=\eta\frac{2}{3}P(-\pi/3)$
  486: (17)
  488: and $M_{1|x}^{\prime\prime\prime}(\eta)=\openone-M_{0|x}^{\prime\prime\prime}(\eta)$, and $0\leq\eta\leq 1$. For any $\eta$, this set of POVMs is pairwise jointly measurable, hence it cannot violate the CHSH Bell inequality. However, for $\eta=1$, the set is not jointly measurable, as it can be used to violate the Bell inequality $I_{3322}$ ( 14 ), the state and measurements (for Bob) leading to the maximal vi
  490: $\displaystyle\left|\psi\right\rangle=$
  491: $\displaystyle 0.369888\left|00\right\rangle+0.316512\left|01\right\rangle$
  493: $\displaystyle+0.543175\left|10\right\rangle-0.684079\left|11\right\rangle$
  495: (18)
  497: and
  499: $\displaystyle M^{B}_{0|1}$
  500: $\displaystyle=P(1.353699)$
  502: $\displaystyle M^{B}_{0|2}$
  503: $\displaystyle=P(0)$
  505: $\displaystyle M^{B}_{0|3}$
  506: $\displaystyle=P(-0.598747).$
  508: (19)
  510: The threshold values of $\eta$ for violation of tight Bell inequalities with $n=4,5$ are given in Table II.
  512: $\{M_{a|x}^{\prime\prime\prime}(\eta)\}$
  514: Pairwise JM (CHSH violation)
  515: 1
  517: Triplewise JM
  518: 0.7142
  520: Bell violation ($n=3$): $I_{3322}$
  521: 0.9375
  523: Bell violation ($n=4$): $I^{1}_{3422}$
  524: 0.9616
  526: Bell violation ($n=4$) $I^{2}_{3422}$
  527: 0.8999
  529: Bell violation ($n=4$) $I^{3}_{3422}$
  530: 0.9382
  532: Bell violation ($n=5$): $I_{3522}$
# A Relevant Two Qubit Bell Inequality Inequivalent to the CHSH Inequality

arXiv:quant-ph/0306129 (fetched 2026-12-25)

## Abstract

We computationally investigate the complete polytope of Bell inequalities for 2 particles with small numbers of possible
200 28396
12426
.. trine qubit measurements Problem S. A. Yadavalli, N. Andrejic and R. Kunjwal, Qualitative equivalence between incompatibility and Bell nonlocality , arXiv:2008.10100v3; Phys. Rev. A 110, L060201 (2024), Supplemental Material, Section III, Example 1. Its TeX source qualequiv_supp_arxiv.tex , lines 151–15
.. G_s=E_k(x) for every k and x . Issue #22692 fixes the reading: for every real b,\eta in this domain, these three measurements are triplewise jointly measurable if and only if \eta\leq\eta_1^{(3)}(b) for the displayed piecewise function. This is proved. Motivation The paper studies which quantum realizations of a joint measurabilit
.. unction. This is proved. Motivation The paper studies which quantum realizations of a joint measurability structure can violate a Bell inequality. Its first biased trine family provides a two-parameter setting in which to distinguish pairwise compatibility from compatibility of the whole triple. The con
.. eta with -1\leq b\leq1 , 0\leq\eta\leq1 and |b|\leq1-\eta , the three binary measurements with effects defined by trineEffect are triplewise jointly measurable if and only if \eta\leq\operatorname{trineThreshold}(b) , where trineThreshold is exactly the three-branch function in the quoted conjecture. Computed, not formalized (orch
.. pplies the previously conjectural triplewise ingredient; it does not formalize the pairwise criterion. Neighbouring questions and Bell nonlocality. The source’s second biased family in lines 166–193 has a numerical triplewise boundary, and its third family has a different conjecture in lines 195–21
[... 2176 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:46:24

````
command:
grep -n "Eq. 46\|1/3 < b\|0.4276\|0306129\|third family" out/*.md out/verify.py out/summary.json | cut -c1-230; grep -n "smallest margin\|def claim4\|for b, eta, a, c\|closed form against\|linear programs (random" out/verify.py; tail -12 out/src/window_scan.py | cut -c1-200
````

### TOOL RESULT  2026-12-25T12:46:24

````
out/README.md:31:- The inequality is not new (Collins and Gisin 2004, quant-ph/0306129, Eq. 46). That it can detect pairwise jointly measurable qubit triples which I3322 misses is not new either (arXiv:1406.6976, Table 1, other me
out/README.md:37:Nothing in the question as stated. The exact extent of the violating window of family 2 is only known numerically (b between about 0.4276 and 0.4698 on the pair boundary).
out/proof.md:25:self-contained derivation for three binary settings. The inequality in Theorem B is from quant-ph/0306129, Appendix A, Eq. 46.
out/proof.md:249:are 0, 0, 0, 0. `verify.py` checks that B equals I^2_3422 - 1 after a relabelling, where I^2_3422 is Eq. 46 of quant-ph/0306129.
out/proof.md:273:**Lemma 4.** Let 1/3 < b < 1, 0 <= eta <= 1 - b.
out/proof.md:282:For 1/3 < b <= b_0 we have sqrt3 - sqrt(1+2b^2) <= 1 - b, since (1 + 2b^2) - (sqrt3 - 1 + b)^2 = (1 - b)(b_0 - b) >= 0. Also sqrt3 eta*(b) - 2b is decreasing and vanishes at b_0, so it is >= 0 for b <= b_0. For b 
out/proof.md:309:1. *Numerical observation, not proved.* The largest value of V over p vanishes on the curve eta*(b) at b = 0.4276 and b = 0.4698 (rounded). For 18 values of b between 0.05 and 0.8, a scan with the full set of cond
out/proof.md:311:2. *The third family of arXiv:2008.10100.* On the edge b + eta = 1 the effects F_k are eta times the projectors along n_1, -n_2, n_3. This is the diagonal alpha = beta of the third family (Eq. 34 there), up to the
out/sources.md:10:- https://arxiv.org/abs/quant-ph/0306129 : Appendix A, Eqs. 45 to 47, the three I3422 inequalities.
out/sources.md:18:- https://arxiv.org/abs/quant-ph/0306129 : Appendix A, Eq. 46, the table used in the comparison in `verify.py`.
out/verify.py:263:    # comparison with the published table of I^2_3422 (Collins and Gisin, Eq. 46), local maximum 1
out/summary.json:12:  "Collins, Gisin, quant-ph/0306129, https://arxiv.org/abs/quant-ph/0306129, inequality I^2_3422 (Appendix A, Eq. 46)",
out/summary.json:25:  "Stays open: nothing in the question as stated. The exact extent of the violating window of family 2 is only numerical (b from about 0.4276 to 0.4698 on the pair boundary)."
209:    claim(2, worst > -1e-9, f"numerical test: 40000 random (b, r), smallest margin of the constructed q {worst:.1e}")
220:    claim(2, feas == tot, f"numerical test: Bob's responses exist in {feas} of {tot} linear programs (random and optimal measurements)")
289:def claim4():
290:    for b, eta, a, c in ((Fr(9, 20), Fr(1093, 2000), 72, 157), (Fr(23, 50), Fr(539, 1000), 72, 160)):
352:    claim(5, err < 1e-10, f"numerical test: closed form against eigenvalues, largest difference {err:.1e}")
            t=np.radians(240+ph)
            for s in (1,-1): out.append((slack(bv,e,s*R*np.array([np.cos(t),np.sin(t),0])),s*R,t))
    out.sort(); best=(9,)
    for s,R,t in out[:3]:
        m=minimize(lambda v:slack(bv,e,min(max(v[0],-.9999),.9999)*np.array([np.cos(v[1]),np.sin(v[1]),0])),[R,t],method='Nelder-Mead',options=dict(xatol=1e-6,fatol=1e-12,maxfev=250))
        best=min(best,(m.fun,m.x[0],np.degrees(m.x[1])))
    return b,th,top,kind,out[0][0],best
if __name__=='__main__':
    print('b, V threshold in eta (None if V<=0 up to the pair boundary), pair boundary, eta tested relative to threshold (offset 2e-5), grid slack, refined slack and state')
    jobs=[(b,k) for b in(.05,.15,.25,.35,.40,.42,.4275,.475,.5,.6,.8) for k in(1,)]+[(b,k) for b in(.43,.44,.45,.46,.4641,.466,.468) for k in(1,0)]
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 8) as p:
        for x in p.imap(job,jobs): print(x[0],x[1] and round(x[1],6),round(x[2],6),'below' if x[3] else 'above','%.2e'%x[4],'%.2e r=%.3f ang=%.1f'%x[5],flush=True)
````

### TOOL CALL Bash  2026-12-25T12:47:01

````
command:
cat > work/fix.py <<'E'
import json
def sub(path, reps):
    s=open(path).read()
    for a,b in reps:
        assert s.count(a)==1,(path,s.count(a),a[:70]); s=s.replace(a,b)
    open(path,'w').write(s)
sub('out/verify.py',[
("(Collins and Gisin, Eq. 46), local maximum 1","(Collins and Gisin, quant-ph/0306129, Appendix A), local maximum 1"),
("    worst = 1; feas = tot = 0\n","    TOL = 1e-9; wq = wa = 1; feas = tot = 0\n"),
("worst = min(worst, gap, mn)","wa = min(wa, gap); wq = min(wq, mn)"),
('''    claim(2, worst > -1e-9, f"numerical test: 40000 random (b, r), smallest margin of the constructed q {worst:.1e}")
''','''    claim(2, min(wa, wq) > -TOL, f"numerical test: 40000 random (b, r), smallest min_k A_k - t {wa:.2e}, smallest weight q(a) {wq:.2e} (t = 0 is a common choice, so 0 is expected), tolerance {TOL:.0e}")
    wc = 1
    for t in range(4000):        # conditions (P) and (L) directly from eigenvalues, not from the formulas of the proof
        bb = rng.uniform(-1/3, 1/3); eta = math.sqrt(3-2*bb*bb)-1; v = rng.normal(size=3); v[1] *= rng.integers(0, 2)
        r = v/np.linalg.norm(v)*rng.uniform(0, 1)**rng.choice([.05, .3, 1]); q, _, _ = model(bb, eta, r); S = root((I2+ds(r))/2)
        MA = [((1+bb)*I2+eta*ds(u))/2 for u in n]; lit = lambda k, s: MA[k] if s > 0 else I2-MA[k]
        wc = min([wc]+[q[l]-pos(S@(sum(lit(k, l[k]) for k in range(3))-2*I2)@S) for l in L8]
                 +[sum(q[l] for l in L8 if l[i] == s and l[j] == u)-pos(S@(lit(i, s)+lit(j, u)-I2)@S) for i, j in ((0, 1), (0, 2), (1, 2)) for s in (1, -1) for u in (1, -1)])
    claim(2, wc > -TOL, f"numerical test: conditions (P) and (L) from eigenvalues at 4000 random (b, r), smallest margin {wc:.1e} (a value near -1e-16 is rounding), tolerance {TOL:.0e}")
'''),
('linear programs (random and optimal measurements)"','linear programs (random and optimal measurements), solver feasibility tolerance 1e-7 (HiGHS default)"'),
("(Fr(23, 50), Fr(539, 1000), 72, 160)):","(Fr(23, 50), Fr(539, 1000), 72, 160), (Fr(58, 125), Fr(5359, 10000), 72, 160)):"),
("largest difference {err:.1e}","largest difference {err:.1e}, tolerance 1e-10"),
("K <= M used for the upper conditions, on a grid of b","K <= M used for the upper conditions, on a grid of b, tolerance 1e-12"),
])
sub('out/src/window_scan.py',[("    jobs=[(b,k)","""    P=lambda b:min(s3-np.sqrt(1+2*b*b),1-b)
    print('sign changes of max_rho V on the pair boundary (states along n_2, this inequality only): b = %.6f and %.6f'%(brentq(lambda b:mx(b,P(b))[0],.42,.44),brentq(lambda b:mx(b,P(b))[0],2*s3-3,.48)),flush=True)
    jobs=[(b,k)""")])
sub('out/proof.md',[
("of Bob. One member is b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3. The inequality I^2_3422 of Collins and Gisin,","of Bob. One member is b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3. The known inequality I^2_3422 of Collins and Gisin,"),
("The inequality in Theorem B is from quant-ph/0306129, Appendix A, Eq. 46.","The inequality in Theorem B is I^2_3422 from quant-ph/0306129, Appendix A (numbered Eq. 46 in the arXiv HTML text)."),
("where I^2_3422 is Eq. 46 of quant-ph/0306129.","where I^2_3422 is the second new inequality in Appendix A of quant-ph/0306129 (numbered Eq. 46 in the arXiv HTML text)."),
("**Lemma 4.** Let 1/3 < b < 1, 0 <= eta <= 1 - b.\n","**Lemma 4 (sufficient conditions).** Let 0 <= b < 1 and 0 <= eta <= 1 - b. The following conditions are sufficient. We do not claim that they are necessary, and Theorem B does not need it.\n"),
("(ii) The pairs F_1, F_2 and F_2, F_3 are jointly measurable if either","(ii) Each of the pairs F_1, F_2 and F_2, F_3 is jointly measurable if either"),
("For 1/3 < b <= b_0 we have sqrt3 - sqrt(1+2b^2) <= 1 - b,","For 0 <= b <= b_0 we have sqrt3 - sqrt(1+2b^2) <= 1 - b,"),
("The same exact test gives a positive value at (b, eta) = (9/20, 1093/2000) and (23/50, 539/1000), both with b + eta < 1,","The same exact test gives a positive value at (b, eta) = (9/20, 1093/2000), (23/50, 539/1000) and (58/125, 5359/10000), all with b + eta < 1,"),
("1. *Numerical observation, not proved.* The largest value of V over p vanishes on the curve eta*(b) at b = 0.4276 and b = 0.4698 (rounded). For","1. *Numerical observation, not proved.* The largest value of V over p vanishes on the curve eta*(b) at b = 0.4276 and b = 0.4698 (rounded). These two numbers refer only to states with Bloch vector along n_2 and to the inequality I^2_3422 in the form of Section 4.2. For"),
("That paper reports I3322 violations in another part of the third family.","""That paper reports I3322 violations in another part of the third family.
   The triple of arXiv:1406.6976, Appendix B, Eq. 17, has the same three axes with weights (2/3, 2/5, 2/3) times a parameter. It lies on the line beta = 3 alpha/5 of the third family, and it violates I^2_3422 numerically for parameter values above 0.8999 (Table 2 there). So neighbours of the corner member on another line were known to violate the same
   inequality. The corner member itself was not treated. We make no claim about I3322 for family 2. That it shows no I3322 violation in the regime is a numerical statement of arXiv:2008.10100, not a theorem, and nothing here depends on it."""),
])
sub('out/README.md',[
("4. The same holds for (b, eta) = (9/20, 1093/2000) and (23/50, 539/1000), where","4. The same holds for (b, eta) = (9/20, 1093/2000), (23/50, 539/1000) and (58/125, 5359/10000), where"),
("(Collins and Gisin 2004, quant-ph/0306129, Eq. 46)","(Collins and Gisin 2004, quant-ph/0306129, Appendix A, I^2_3422, numbered Eq. 46 in the arXiv HTML text)"),
("(arXiv:1406.6976, Table 1, other measurements, numerical).","""(arXiv:1406.6976, Table 1, other measurements, numerical).
- The corner member of family 2 also lies in the third family of arXiv:2008.10100 (diagonal alpha = beta of Eq. 34, up to labels). A triple on another line of that family (beta = 3 alpha/5) was known to violate I^2_3422 numerically (arXiv:1406.6976, Appendix B, parameter above 0.8999).
- That I3322 shows no violation for family 2 in the regime is a numerical statement of arXiv:2008.10100. It is not proved here and nothing here depends on it."""),
("is only known numerically (b between about 0.4276 and 0.4698 on the pair boundary).","is not determined. For states with Bloch vector along n_2 and this one inequality, the violation on the pair boundary runs numerically from b = 0.4276 to b = 0.4698 (rounded). This is an observation, not a claim."),
])
r=json.load(open('out/summary.json'))
r['title']="Common-bias trines are always Bell local, alternating-bias ones violate the known I^2_3422 (exact)"
a="Interior rational members such as $b=9/20$, $\\eta=1093/2000$ violate it too, with exact certificates."
assert a in r['result']; r['result']=r['result'].replace(a,"Three rational members with $|b|+\\eta<1$, for example $b=9/20$, $\\eta=1093/2000$, violate it too, with exact certificates.")
r['sources']=[x.replace("(Appendix A, Eq. 46)","(Appendix A, numbered Eq. 46 in the arXiv HTML text)").replace("Table 1 and Eq. 13, a different pairwise compatible triple violating I^2_3422","Table 1 with Eq. 13 and Appendix B (Eq. 17, Table 2), other pairwise compatible triples violating I^2_3422").replace("triple threshold only, no Bell result (read through a page summary)","triple threshold only, no Bell result (page text read directly)") for x in r['sources']]
r['checker_note']=r['checker_note'].replace("The family 1 model is also tested by 2700 linear programs on random states and measurements","The family 1 model is also tested numerically (stated tolerances) by eigenvalues and by 2700 linear programs on random states and measurements")
r['notes'][3]=r['notes'][3].replace("(numerical I^2_3422 violation by other pairwise compatible triples)","(numerical I^2_3422 violation by other pairwise compatible triples, one of them in the third family of arXiv:2008.10100, which also contains the corner member used here)")
r['notes'][-1]="Stays open: nothing in the question as stated. The exact extent of the violating window of family 2 is not determined. For states along n_2 and this one inequality it runs numerically from b = 0.4276 to b = 0.4698 on the pair boundary."
r['notes'].append("The absence of I3322 violations for family 2 is a numerical statement of arXiv:2008.10100. It is not proved here and not used.")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/sources.md','w').write('''# Sources opened

- https://arxiv.org/abs/2008.10100 : the open question (Discussion, last paragraph), the families (Supplement Sec. III, Eqs. 33 and 34), pair boundaries (Eqs. 36, 41, 42), the numerical absence of I3322 violations for the first two families.
- https://arxiv.org/abs/2612.17107 : one-sided locality conditions (Secs. VI and VII, Eqs. 29 to 36, Appendices A and C), result for three noisy Pauli measurements.
- https://arxiv.org/abs/quant-ph/0306129 : Appendix A, the inequality I^2_3422 (numbered Eq. 46 in the arXiv HTML text), the table used in the comparison in `verify.py`.
- https://arxiv.org/abs/1406.6976 : Table 1 with Eq. 13, and Appendix B with Eq. 17 and Table 2. Pairwise jointly measurable triples that violate I3322 or I^2_3422, with numerical thresholds.
- https://arxiv.org/abs/1705.10069 : local model for the unbiased trine at visibility 0.67 (Secs. II and III).
- https://arxiv.org/abs/2403.10564 : multiparty violation for incompatible qubit measurements, and the bipartite threshold 0.8694 for the trine when both parties use it.
- https://arxiv.org/abs/2611.37893 : bound on the number of settings of Bob (abstract only).
- https://the-omega-institute.github.io/trureturing-mdbook/Problems/yadavalli-andrejic-kunjwal-2024-biased-trine-joint-measurability.html : triple threshold for common bias. Page text downloaded and searched directly for every mention of "Bell". It states no Bell result and lists the second and third families as open.
- https://github.com/AnnaSteffinlongo/One-sided-Bell-Polytope : file list and README of the code of arXiv:2612.17107, no trine example.

Opened, searched and not used:

- https://arxiv.org/abs/2511.00314 : no hit for "trine", "Specker", "biased".
- https://arxiv.org/abs/2612.28187 : cites arXiv:2008.10100, no hit for "trine", "3422", "one-sided".
- Semantic Scholar citation lists of arXiv:2008.10100 (4 papers) and arXiv:2612.17107 (1 paper) : titles only, nothing on this question.
''')
E
python3 work/fix.py && cd out && export OMP_NUM_THREADS=1 && (python3 -I src/window_scan.py 26 > runs/window_scan.log 2>&1 & python3 -I verify.py > check_output.txt 2>&1; echo exit $?; wait); grep 'tolerance\|CLAIM\|b = ' check_output.txt | cut -c1-240; sed -n 1,3p runs/window_scan.log | cut -c1-160; wc -l runs/window_scan.log
````

### TOOL RESULT  2026-12-25T12:47:10

````
exit 0
CLAIM 1: PASS  the 22 one-sided conditions suffice for a local model with a given q
  [ok] numerical test: the operator bounds K <= M used for the upper conditions, on a grid of b, tolerance 1e-12
  [ok] numerical test: 40000 random (b, r), smallest min_k A_k - t 6.97e-08, smallest weight q(a) 0.00e+00 (t = 0 is a common choice, so 0 is expected), tolerance 1e-09
  [ok] numerical test: conditions (P) and (L) from eigenvalues at 4000 random (b, r), smallest margin -3.9e-16 (a value near -1e-16 is rounding), tolerance 1e-09
  [ok] numerical test: Bob's responses exist in 2700 of 2700 linear programs (random and optimal measurements), solver feasibility tolerance 1e-7 (HiGHS default)
  [ok] negative control: a product q at b = 0, eta = 0.9 is rejected by the same linear program
CLAIM 2: PASS  family 1 is local on the whole pairwise compatible range
  [ok] b = 2 sqrt3 - 3 and eta = 4 - 2 sqrt3 satisfy b + eta = 1
CLAIM 3: PASS  family 2 contains an exact violating member at b = 2 sqrt3 - 3, eta = 4 - 2 sqrt3
  [ok] b = 9/20, eta = 1093/2000: interior point, all pairs jointly measurable (exact)
  [ok] b = 9/20, eta = 1093/2000: exact Bell value positive (about 0.000905)
  [ok] b = 23/50, eta = 539/1000: interior point, all pairs jointly measurable (exact)
  [ok] b = 23/50, eta = 539/1000: exact Bell value positive (about 0.001534)
  [ok] b = 58/125, eta = 5359/10000: interior point, all pairs jointly measurable (exact)
  [ok] b = 58/125, eta = 5359/10000: exact Bell value positive (about 0.001672)
CLAIM 4: PASS  rational violating members with |b| + eta < 1
  [ok] negative control: the value is negative at b = 0.42
  [ok] numerical test: closed form against eigenvalues, largest difference 3.6e-16, tolerance 1e-10
CLAIM 5: PASS  for every b in [0.43, 0.469] family 2 has violating members in the regime
ALL CLAIMS PASS
b, V threshold in eta (None if V<=0 up to the pair boundary), pair boundary, eta tested relative to threshold (offset 2e-5), grid slack, refined slack and state
sign changes of max_rho V on the pair boundary (states along n_2, this inequality only): b = 0.427604 and 0.469772
0.05 None 0.729554 below 6.11e-06 -0.00e+00 r=0.136 ang=210.0
27 runs/window_scan.log
````

### TOOL CALL Bash  2026-12-25T12:47:21

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 2008.10100 --lines 738-800 | grep -v '^ *[0-9]*: *$' | cut -c1-450 | head -22
python3 - <<'E'
import subprocess
s=open('out/log.md').read()
a=" Some times above were set afterwards from file timestamps."
assert a in s
s=s.replace(a," The times of the entries from 12:22 to 12:30 were set afterwards from file timestamps and are accurate to a few minutes. The entries at 12:21, 12:32 and 12:33 come from the clock.")
now=subprocess.check_output(['date','-u','+%Y-%m-%d %H:%M'],text=True).strip()
s=s.rstrip('\n')+f"""
- {now} UTC. Revision after a review report (no error found in the results, seven minor points). Public issue search: no issue names the problem.
  Title and theorem now say "known inequality". The table of I^2_3422 is cited by appendix, with the source of its number. Lemma 4 is stated as sufficient conditions, without the unused hypothesis b > 1/3.
  The window ends 0.4276 and 0.4698 are labelled as values for states along n_2 and one inequality, and the scan program now prints them. The link to the third family and the status of the I3322 statement are spelled out.
  The source list has no duplicates, and the web page on the triple threshold was read directly. The third certificate (58/125, 5359/10000) from 03:14 is now part of claim 4.
  The checker prints its tolerances and has a new eigenvalue test of the conditions for family 1 (smallest margin about -4e-16, which is rounding). All five claims pass.
"""
open('out/log.md','w').write(s)
import json; r=json.load(open('out/summary.json')); print(len(r['title']),r['title']); print(r['result'][-420:]); print(';' in json.dumps(r))
E
grep -n ';' out/*.md; grep -rnE "notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]" out; rm -rf out/__pycache__ out/src/__pycache__; sed -n 271,284p out/proof.md | cut -c1-260; tail -1 out/check_output.txt; du -sh out
echo "12:5x revision after review done, all 7 points fixed." >> notes.md
````

### TOOL RESULT  2026-12-25T12:47:21

````
739: We solve an SDP—that maximizes $\eta$ for each $b$ picked from a discretization of the interval $[-1,1]$, subject to the existence of a triplewise joint POVM—to obtain $\eta_{2}^{(3)}(b)$ such that we have triplewise joint measurability iff (red line in Fig. 3 )
  741: $\eta\leq\eta_{2}^{(3)}(b).$
  743: (43)
  745: As is clear in Fig. 3 , there is no violation of the $I_{3322}$ inequality using such measurements when they form a $3$-Specker scenario.
  747: ###### Example 3 .
  749: We consider the family given in Eq. ( 34 ). Pairs $\{E_{1},E_{3}\}$ and $\{E_{2},E_{3}\}$ are jointly measurable iff (blue diagonal line in Fig. 4 )
  751: $\beta\leq\frac{4-4\alpha}{4-\alpha}.$
  753: (44)
  755: The pair $\{E_{1},E_{2}\}$ is jointly measurable iff (blue vertical line in Fig 4 )
  757: $\alpha\leq\frac{2}{3}.$
  759: (45)
  761: From an SDP—maximizing $\beta$ for each value of $\alpha$ picked from a discretization of the interval $[0,1]$ subject to the existence of a triplewise joint POVM—we obtain the boundary for triplewise joint measurability, i.e. , our family is compatible iff
  763: $\beta\leq\beta^{(3)}(\alpha).$
  765: (46)
  767: Based on our numerical evaluation and visual inspection, we conjecture the boundary $\beta^{(3)}(\alpha)$ (red line in Fig 4 ) to be
  769: $\beta^{(3)}(\alpha)=\begin{cases}1-\frac{3}{2}\alpha,\textrm{ for }\alpha<\frac{2}{3},\\
  770: 0,\textrm{ for }\frac{2}{3}\leq\alpha\leq 1\end{cases}.$
  772: (47)
  774: We refer to Fig. 4 for a depiction of the region (“BCD”) where the $I_{3322}$ inequality is violated by a $3$-Specker scenario.
  776: Figure 2: Red line represents the upper bound for $\eta$ given $b$ such that the whole set is compatible. Blue line (coinciding with the red one for $|b|>1/3$) represents the upper bound for $\eta$ such that each pair is jointly measurable. Black line represents lower bound for $\eta$ such that we have $I_{3322}$ violation. The points along the black line are numerically obtained and the rest of it is an extrapolation. In the region betwee
  778: Figure 3: Red line represents the upper bound for $\eta$ given $b$ such that the whole set is compatible. Blue line represents the upper bound for $\eta$ such that $\{E_{1},E_{3}\}$ is compatible. Green line represents the upper bound for $\eta$ such that each of the pairs $\{E_{1},E_{2}\}$ and $\{E_{2},E_{3}\}$ is compatible. Black line represents lower bound for $\eta$ such that we have $I_{3322}$ violation. In the region between the gre
  780: Figure 4: Red line represents upper bound for $\beta$ such that we have 3-way compatibility. Blue line passing through points A and B represents the upper bound for $\beta$ such that $\{E_{1},E_{3}\}$ and $\{E_{2},E_{3}\}$ are compatible. Vertical blue line represents the upper bound for alpha such that the pair $\{E_{1},E_{2}\}$ is compatible. For triangle-like region ABC, 3-Specker is realized. Black line represents the lower bound for $
98 Common-bias trines are always Bell local, alternating-bias ones violate the known I^2_3422 (exact)
rements of Bob violates the known inequality $I^2_{3422}$ by $[(2-\sqrt3)(2\sqrt6+\sqrt{15})+5\sqrt3-11]/6>0.00178$. The violation implies that the triple is not jointly measurable. Three rational members with $|b|+\eta<1$, for example $b=9/20$, $\eta=1093/2000$, violate it too, with exact certificates. For every $b\in[0.43,0.469]$ there are violating members in the regime, and they contain an open set of $(b,\eta)$.
False
### 4.4 Joint measurability of the pairs

**Lemma 4 (sufficient conditions).** Let 0 <= b < 1 and 0 <= eta <= 1 - b. The following conditions are sufficient. We do not claim that they are necessary, and Theorem B does not need it.
(i) The pair F_1, F_3 is jointly measurable if eta <= 2b.
(ii) Each of the pairs F_1, F_2 and F_2, F_3 is jointly measurable if either sqrt3 eta <= 2b, or 2b <= sqrt3 eta < 2 and eta <= sqrt3 - sqrt(1 + 2b^2).
*Proof.* The F_k are positive since eta <= 1 - b. If F_i + F_j <= I, then F_i
[... 1501 more characters cut ...]
````

## ASSISTANT  2026-12-25T12:47:24

Done.
