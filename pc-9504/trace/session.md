# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-9504. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-24T23:40:31 to 2026-12-25T02:22:00.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-24T23:40:32

[Instruction text removed. It starts the work on PC-9504 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-24T23:40:34

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-9504 | head -40
````

### TOOL CALL Bash  2026-12-24T23:40:34

````
command:
cd /WORK; cat notes_plan.md | head -150
````

### TOOL RESULT  2026-12-24T23:40:34

````
Thu Dec 24 23:40:34 UTC 2026
.:
total 100
drwxrwxr-x   7 user user  4096 Dec 24 23:40 .
drwxrwxr-x 480 user user 20480 Dec 24 23:38 ..
-rw-rw-r--   1 user user  6435 Dec 24 23:10 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 24 23:37 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
drwxrwxr-x   2 user user  4096 Dec 24 23:10 out
-rw-rw-r--   1 user user  4487 Dec 24 23:10 notes_plan.md
-rw-rw-r--   1 user user  5871 Dec 24 23:40 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 24 23:08 probe
drwxrwxr-x   2 user user  4096 Dec 24 23:39 runs

input:
total 28
drwxrwxr-x 2 user user 4096 Dec 24 22:18 .
drwxrwxr-x 7 user user 4096 Dec 24 23:40 ..
-rw-rw-r-- 1 user user    2 Dec 24 22:18 accepted_results.json
-rw-rw-r-- 1 user user 4150 Dec 24 22:18 problem.json
-rw-rw-r-- 1 user user  101 Dec 24 22:18 related_index.md
-rw-rw-r-- 1 user user    2 Dec 24 22:18 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 23:10 .
drwxrwxr-x 7 user user 4096 Dec 24 23:40 ..
-rw-rw-r-- 1 user user 1280 Dec 24 23:40 log.md
-rw-rw-r-- 1 user user 1411 Dec 24 23:40 sources.md
   51   728  4487 notes_plan.md
   64  1169  6435 notes_statement.md
   45  1014  5871 notes_literature.md
  160  2911 16793 total
0 issue(s) name PC-9504
````

### TOOL RESULT  2026-12-24T23:40:35

````
[setup line removed]

## Main target
The answer to the question is no. Theorem: in d = 4 let a = (1, 1+i)/sqrt(3), V = a (x) C^2 = span{e0+(1+i)e2, e1+(1+i)e3}, and take the
seed F = P_V/8. Its Weyl-Heisenberg covariant POVM is simulable by 4-outcome measurements at t = 1, but its projective threshold is
strictly below 1. This refutes the conjecture of arXiv:1609.06139 (Supplement, after Eq. (70)).

## What counts as settled
One explicit seed in one dimension with t_proj < t_d. "Every seed in every dimension" then fails. A complete proof plus one exact checking
program is enough. The preparation already found the seed, a hand proof (written in the brief) and an enumeration that agrees with it.

## Routes
1. Hand proof with the seed above (preferred).
   - t_4 = 1: the four effects P_{V_g}/2 for g in {(0,0),(0,1),(2,0),(2,1)} sum to I. Averaging over the 16 translates gives the target. Routine, checked in exact integers.
   - At t = 1 every projective measurement in a simulation has N_g supported on V_g = U_g V. Known (positivity).
   - No projective measurement has that support property. Routine, proof in the brief (four affinely independent Bloch vectors, then the off-diagonal block).
   - Hence t_proj < 1, because the set of projective-simulable POVMs is compact. Known.
   - Open steps: none.
2. Exact linear algebra. For a generic 2-dimensional V over the Gaussian rationals, each 4-subset of labels gives 16 real equations in 16
   real unknowns. Solve all 122 translation classes exactly. If no solution is projective and one is positive, the seed is a counterexample. No open steps. Many examples found.
3. Dual witness route: W = P_V. The 4-outcome value is 4 and the projective maximum v_proj is below 4. Then t_proj <= (v_proj - 2)/2.
   A certified number for v_proj is open. It is only needed for an explicit gap, not for the answer.

## Probe
- `probe/scan.py` (log `runs/scan_d3.log`, `runs/scan_d4.log`): dual SDP scan. Generic random witnesses gave rank-1 projective optima. Rank-2 witnesses in d = 4 gave tied non-projective optima, which suggested seeds on a 2-dimensional V.
- `probe/exact4.py` (logs `runs/exact4_*.log`): 329 of the random small-integer V tried give exact rational counterexamples in d = 4.
- `probe/small.py`: smallest entries. The first hit is the seed above.
- `probe/verify.py` (log `runs/verify.log`): separate code. The simulation identity holds in exact integers. Over all 1820 label 4-subsets, 1756
  systems are inconsistent and 64 have a unique solution. No unique solution is projective (each h is at distance at least 0.3536 from h^2). This second part uses floats, with smallest singular value 0.47 and smallest inconsistent residual 0.37.
- `probe/gap2.py`: numerical v_proj = 3.943651, so t_proj is at most about 0.971825. This is a heuristic maximum, NOT a certified bound. The SIC vector a gives no gap, as the proof predicts (it needs y^2 != z^2).
- `probe/alld.py`: a similar rank-2 family shows no gap in d = 3 (3 seeds) and numerical gaps in d = 4, 5, 6. Heuristic. In d = 4 those gaps are below 0.002.

## The bar
- arXiv:1609.06139: thresholds coincide for every covariant POVM in d = 3 (stated in the Supplement after Eq. (70)). For d = 2 two-outcome measurements are mixtures of projective ones.
- arXiv:1609.06139 Lemma 10: for d > 3 there are d-outcome POVMs with unit-trace effects that are not projective-simulable (two qubit tetrahedra on orthogonal planes).
  This is the closest earlier result. It is not covariant and the authors still conjectured equality for covariant targets. Name it openly.
- No public counterexample was found in four searches or in the opened papers.

## Open statement
"We thus conjecture that for any covariant POVM, the best $d$-outcome simulators are already PMs." (arXiv:1609.06139, Supplement, two sentences after Eq. (70)).

## Risks
- Low mathematical risk. The hand proof should be rewritten carefully and checked once more.
- A
[... 486 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:40:35

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 10000 notes_literature.md
````

### TOOL RESULT  2026-12-24T23:40:35

````
# Brief: projective versus d-outcome simulation of Weyl-Heisenberg covariant POVMs

## Exact statement
Dimension d. X shifts the computational basis cyclically, Z multiplies e_j by exp(2 pi i j/d). Seed F >= 0 with Tr F = 1/d. The target has d^2 effects
M_(a,b) = U F U^dag, U = X^a Z^b. Noise: M -> tM + (1-t) Tr(M) I/d, 0 <= t <= 1.
t_proj(F): greatest t reachable by mixing projective measurements on the system. t_d(F): greatest t reachable by mixing arbitrary measurements with at
most d nonzero effects each. Simulator effects carry labels of the target, with zeros for unused labels.
Question: must t_proj = t_d for every seed in every dimension? Success is one explicit seed with t_proj < t_d, fully proved.

## The bar
- Conjecture (arXiv:1609.06139, Supplement, just after Eq. (70), cache line 1279): "We thus conjecture that for any covariant POVM, the best
  $d$-outcome simulators are already PMs."
- Same place (line 1278): equality holds for every qutrit covariant POVM. Problem entry points to Lemmas 11-12 (the SDPs, lines 1008 and 1071).
- Closest earlier result: Lemma 10 there (line 964). For d > 3 there are d-outcome POVMs with unit-trace effects that are not projective-simulable. Example M_i = T_i + T'_i, two tetrahedra on orthogonal planes. Not covariant.
- Fact 1 there (line 111): post-processing adds nothing, so the projective-simulable set is the convex hull of labelled projective measurements.

## The counterexample (d = 4)
Write j = 2p + q, C^4 = C^2_p (x) C^2_q. Then Z = sigma_z (x) diag(1,i), X(w (x) e0) = w (x) e1, X(w (x) e1) = sigma_x w (x) e0, X^2 = sigma_x (x) 1.
a = (1, 1+i)/sqrt(3), Bloch vector (x,y,z) = (2/3, 2/3, -1/3). V = a (x) C^2. F = P_V/8, trace 1/4.
In integers 24 F = B B^dag with B = [[1,0],[0,1],[1+i,0],[0,1+i]].

### Step 1. t_4(F) = 1
S = {(0,0),(0,1),(2,0),(2,1)}. N_g = P_{V_g}/2 with V_g = U_g V = u_g (x) C^2 and u_g = a, sigma_z a, sigma_x a, sigma_x sigma_z a.
The four Bloch vectors are (x,y,z), (-x,-y,z), (x,-y,-z), (-x,y,-z). They sum to zero, so sum N_g = I. The uniform mixture over h of the translates
(label g+h carries U_h N_g U_h^dag) equals the target exactly. Four nonzero effects.

### Step 2. No projective simulation at t = 1
Suppose M = sum_i p_i P^i with projective P^i, p_i > 0. Each P^i_g <= M_g/p_i, so P^i_g is supported on V_g. At most 4 labels are nonzero. Fix one such measurement N.
Supports: for a-label even, V_g = u (x) C^2 with u one of the four vectors. For a-label odd, V_g = span{sigma_x w (x) e0, w (x) e1} with w one of the four vectors.
Diagonal blocks (q = 0 and q = 1): each block of N_g is a nonnegative multiple of the projector on one of the four vectors, and the blocks sum to I_2.
The four projectors are a basis of Herm(2) (x, y, z all nonzero) and I_2 = (1/2) sum of the four. So all four vectors must occur in each block.
With at most 4 labels, each occurs exactly once with weight 1/2. So in the natural orthonormal basis of V_g, N_g has diagonal (1/2, 1/2) and off-diagonal c_g.
Projective would force |c_g| = 1/2. The claim is c_g = 0.
Off-diagonal block of sum N_g = I: sum_even c_g P_{u_g} + sum_odd c_g sigma_x P_{w_g} = 0.
Let E = set of even u, O = set of odd w. Block q=1 gives E and O disjoint with union all four. Block q=0 gives the same for E and sigma_x O. So sigma_x O = O.
- O empty or everything: the four projectors are linearly independent, so c = 0.
- Otherwise E = {m, sigma_x m}, O = {k, sigma_x k} with Bloch k = (-x_m, -y_m, z_m). Use sigma_x P_k = (1/2)(sigma_x + x_k I + i y_k sigma_z - i z_k sigma_y).
  With alpha, beta on E and gamma, delta on O the coefficients give
  I: (alpha+beta) + (gamma+delta) x_k = 0.  sigma_x: (alpha+beta) x_m + (gamma+delta) = 0.  So both sums vanish, since 1 + x^2 != 0.
  sigma_y: (alpha-beta) y_m - i z_k (gamma-delta) = 0.  sigma_z: (alpha-beta) z_m + i y_k (gamma-delta) = 0.
  The determinant is i (z^2 - y^2), nonzero because 4/9 != 1/9. So all c = 0.
Then N_g has eigenvalue 1/2 twice and is not a projector. Contradict
[... 8287 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:45:31

````
command:
cd /WORK; cat input/problem.json; echo; cat out/log.md out/sources.md; ls -R dl | head -30; ls probe runs; /TOOLS/python3 -c "import sys,numpy,scipy;print(sys.version,numpy.__version__,scipy.__version__)"; python3 -c "import numpy;print(numpy.__version__)"; python3 -V
````

### TOOL RESULT  2026-12-24T23:45:32

````
{
 "id": "PC-009504",
 "no": 9504,
 "title": "Projective versus d-outcome simulation of Weyl–Heisenberg covariant measurements",
 "summary": "Can noisy symmetric quantum measurements always be imitated equally well using simple projective measurements or more general measurements with limited outcomes?",
 "statement": "In dimension d choose a positive semidefinite seed F with trace 1/d. Let X shift the computational basis cyclically and let Z multiply basis state j by exp(2πij/d). The d² effects XᵃZᵇ F (XᵃZᵇ)†, with a and b taken modulo d, form a Weyl–Heisenberg covariant positive operator-valued measurement. Depolarize each effect M to tM+(1−t)Tr(M)I/d with 0≤t≤1. For a fixed seed, compare the greatest t obtainable by mixing projective measurements on the system with the greatest t obtainable by mixing arbitrary system measurements with at most d nonzero effects each. Effects in each simulator carry labels from the target measurement, with zeros for unused labels. Must the two thresholds coincide for every seed in every dimension?",
 "field": "quantum_information",
 "sub": "bell-nonlocality",
 "also": [
  "mathematical_physics"
 ],
 "tags": [
  "Weyl–Heisenberg covariance",
  "quantum measurement",
  "depolarizing noise",
  "semidefinite programming"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2016,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-12-13",
 "sources": [
  {
   "title": "[1609.06139] Simulating positive-operator-valued measures with projective measurements",
   "venue": "Phys. Rev. Lett. (2017)",
   "year": 2016,
   "url": "https://arxiv.org/abs/1609.06139",
   "role": "posed"
  },
  {
   "title": "Maximally non-projective measurements are not always symmetric informationally complete",
   "venue": "Phys. Rev. Lett. 136, 060201, 2026",
   "year": 2026,
   "url": "https://arxiv.org/abs/2508.03652",
   "role": "progress"
  },
  {
   "title": "[1609.06139] Simulating positive-operator-valued measures with projective measurements",
   "venue": "Phys. Rev. Lett. (2017)",
   "year": 2016,
   "url": "https://arxiv.org/abs/1609.06139",
   "role": "progress"
  },
  {
   "venue": "Author preprint",
   "year": 2026,
   "url": "https://raw.githubusercontent.com/vexpaer/oqp-n22/ec300aba62df73e38473a322d4fecf29f37042b9/paper/oqp_n22_paper.pdf",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "Must the two thresholds coincide for every seed in every dimension?",
 "settled": [
  {
   "text": "Computes the projective threshold for the qutrit SIC family and constructs a projective decomposition at the Hesse optimum. Higher-dimensional SIC results give bounds on the projective side.",
   "url": "https://arxiv.org/abs/2508.03652",
   "locator": "Qutrit SIC-POVMs, Eq. (9) and following paragraph"
  },
  {
   "text": "Benchmarks projective-simulability relaxations on Weyl–Heisenberg covariant examples and explicitly resolves the projective visibility for some of them.",
   "url": "https://arxiv.org/abs/2511.04446",
   "locator": ""
  },
  {
   "text": "Sharp WH-covariant lower bound: Theorem 2 gives the exact minimum (1 + 4 cos(π/9))/6 for the Weyl–Heisenberg covariant qutrit family.",
   "url": "https://raw.githubusercontent.com/vexpaer/oqp-n22/ec300aba62df73e38473a322d4fecf29f37042b9/paper/oqp_n22_paper.pdf",
   "locator": "Sec. 1, sharp WH-covariant lower bound, with Sec. 3, Theorem 2"
  },
  {
   "text": "It is worthy to mention that for every qutrit covariant POVM, the critical depolarization needed to make it projective-simulable matches the critical depolarization needed to make it 3-outcome-simulable.",
   "url": "https://arxiv.org/abs/1609.06139",
   "locator": "Supplement, after Eq. (70). See also Lemmas 11–12"
  }
 ],
 "difficulty": 1,
 "importance": 1,
 "entry_point": "Compute both thresholds by semidefinite programming for random qutrit and four-level seeds and look for a gap.",
 "importance_why": "It would clarify whether limiting 
[... 3842 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:45:37

````
command:
cat > /WORK/notes.md <<'E'
# notes (session start 23:40 UTC 2026-12-24)
GOAL now stronger: conjecture fails for EVERY d>=4 (holds d<=3, known). d=4 explicit seed (brief) + certified gap by dual certificates; d>=5 perturbative seed with explicit eps.
## d>=5 theorem (proof idea, found 23:55)
Fourier basis e_k, Z e_k=e_{k+1}, X e_k=w^{-k}e_k. Seed F=GG^+/d^2, unit rows r_j = n_j[(1,w^j)+eps u_j (1,-w^j)]/sqrt2,
u_j=4w^j+w^{2j}+zeta w^{3j}, zeta=e^{i pi/4}/2 (d>=6), 0 (d=5). V=D(1+eps J)span(e0,e1), Je0=4e1+e2+zeta e3, Je1=-(4e2+e3+zeta e4).
t_d=1: N_b=Z^b GG^+ Z^-b/d sums to I (unit rows).
Exclusion: T_b=sum_a P_(a,b) near projector in span(e_b,e_b+1), off-diagonal small => near coordinate projector. Every j covered by b=j or j-1.
So there are covering groups b, b+2 (d>=5). Orthogonality of labels (.,b),(.,b+2): <Jx|y>+<x|J'y>=O(eps). Matrix moduli [[1,c3],[4,1]],
c3=1 (d=5), 1/sqrt2 (d=6), 1/2 (d>=7). Contradiction in all cases (4>2+c3; 1>c3; d=5: -1 is no 5th root of unity).
eps=1/(1000 sqrt d), sqrt(eta)=eps/100: v_proj<=d-eta, t_proj<=1-eta/(d-2).
## d=4 gap: for each of 1820 label sets exact dual Y_S over Q(i), P_Vg Y P_Vg=0, Tr Y!=0 (or unique solution I/2).
E
````

### TOOL RESULT  2026-12-24T23:45:37

````
(Bash completed with no output)
````

### TOOL CALL Bash  2026-12-24T23:45:53

````
command:
cd /WORK; date -u; mkdir -p out/src out/runs; cat > out/src/seesaw.py <<'E'
"""Heuristic (not a certificate): local maxima of sum_i <v_i|P_{V_{g_i}}|v_i> over orthonormal bases and labels.
usage: seesaw.py d eps starts seed"""
import sys, numpy as np
def seedG(d, eps):
    j=np.arange(d); w=np.exp(2j*np.pi/d); z=0 if d==5 else np.exp(1j*np.pi/4)/2
    u=4*w**j+w**(2*j)+z*w**(3*j)
    n=1/np.sqrt(1+eps**2*abs(u)**2)
    return np.stack([n*(1+eps*u),n*w**j*(1-eps*u)],1)/np.sqrt(2)
def projs(G):
    d=G.shape[0]; Q,_=np.linalg.qr(G); w=np.exp(2j*np.pi/d); out=[]
    for a in range(d):
        for b in range(d):
            out.append(np.roll((w**(b*np.arange(d)))[:,None]*Q,a,axis=0))
    return np.array(out)               # d^2 x d x 2
def run(B,d,rng,start=None,it=3000):
    M=start if start is not None else np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
    old=-1
    for k in range(it):
        c=np.einsum('gjr,ji->gri',B.conj(),M); val=(abs(c)**2).sum(1)
        lab=val.argmax(0); v=val.max(0).sum()
        T=np.stack([B[lab[i]]@c[lab[i],:,i] for i in range(d)],1)
        U,s,Vh=np.linalg.svd(T); M=U@Vh
        if v-old<1e-13: break
        old=v
    return v,lab,M
if __name__=="__main__":
    d=int(sys.argv[1]); eps=float(sys.argv[2]); n=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]))
    G=seedG(d,eps); S=sum(np.outer(w:=np.exp(2j*np.pi*b*np.arange(d)/d)[:],1) *0 for b in range(d))
    B=projs(G); w=np.exp(2j*np.pi/d); F=np.eye(d,dtype=complex); F=np.array([[w**(j*k) for k in range(d)] for j in range(d)])/np.sqrt(d)
    best=-1
    for s in range(n):
        st=None
        if s%2: # start near a coordinate-type configuration in the Fourier basis with random pair rotations
            M=F.copy(); k=int(rng.integers(d))
            while k<2*d-1 and rng.random()<.8:
                i=k%d; j=(k+1)%d; q=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
                M[:,[i,j]]=M[:,[i,j]]@q; k+=2
            st=np.linalg.qr(M+eps*(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))/np.sqrt(d))[0]
        v,l,M=run(B,d,rng,st)
        if v>best: best=v; bl=[divmod(int(x),d) for x in l]
    print(f"d={d} eps={eps} starts={n} best={best:.9f} deficit={d-best:.3e} deficit/eps^2={(d-best)/eps**2:.4f} labels={bl}",flush=True)
E
PY=/TOOLS/python3
export OMP_NUM_THREADS=1
for d in 5 6 7 8; do for e in 0.2 0.1 0.03 0.01 0.003; do echo $d $e; done; done | xargs -P 20 -L1 sh -c "timeout 500 $PY -I out/src/seesaw.py \$0 \$1 400 1 >> out/runs/seesaw.log 2>&1"; sort out/runs/seesaw.log | cut -c1-150
````

### TOOL RESULT  2026-12-24T23:47:23

````
Thu Dec 24 23:45:53 UTC 2026
d=5 eps=0.003 starts=400 best=4.999975745 deficit=2.426e-05 deficit/eps^2=2.6950 labels=[(3, 0), (1, 1), (4, 2), (2, 3), (0, 4)]
d=5 eps=0.01 starts=400 best=4.999767182 deficit=2.328e-04 deficit/eps^2=2.3282 labels=[(3, 1), (3, 0), (4, 3), (1, 4), (0, 2)]
d=5 eps=0.03 starts=400 best=4.998463760 deficit=1.536e-03 deficit/eps^2=1.7069 labels=[(4, 2), (0, 1), (2, 0), (1, 3), (4, 4)]
d=5 eps=0.1 starts=400 best=4.972143608 deficit=2.786e-02 deficit/eps^2=2.7856 labels=[(1, 1), (0, 4), (3, 0), (4, 2), (2, 3)]
d=5 eps=0.2 starts=400 best=4.989162865 deficit=1.084e-02 deficit/eps^2=0.2709 labels=[(2, 2), (4, 0), (4, 2), (0, 2), (4, 4)]
d=6 eps=0.003 starts=400 best=5.999964140 deficit=3.586e-05 deficit/eps^2=3.9845 labels=[(4, 0), (0, 1), (2, 2), (1, 3), (3, 4), (5, 5)]
d=6 eps=0.01 starts=400 best=5.999650722 deficit=3.493e-04 deficit/eps^2=3.4928 labels=[(4, 2), (0, 0), (4, 5), (4, 4), (0, 3), (2, 1)]
d=6 eps=0.03 starts=400 best=5.997825833 deficit=2.174e-03 deficit/eps^2=2.4157 labels=[(5, 4), (0, 0), (3, 5), (2, 1), (4, 2), (2, 3)]
d=6 eps=0.1 starts=400 best=5.965961299 deficit=3.404e-02 deficit/eps^2=3.4039 labels=[(1, 5), (0, 1), (3, 1), (5, 3), (2, 3), (4, 5)]
d=6 eps=0.2 starts=400 best=5.993233762 deficit=6.766e-03 deficit/eps^2=0.1692 labels=[(1, 5), (0, 1), (3, 1), (5, 3), (2, 3), (4, 5)]
d=7 eps=0.003 starts=400 best=6.999957543 deficit=4.246e-05 deficit/eps^2=4.7175 labels=[(3, 0), (3, 1), (2, 2), (3, 3), (6, 4), (5, 5), (6, 6)]
d=7 eps=0.01 starts=400 best=6.999570843 deficit=4.292e-04 deficit/eps^2=4.2916 labels=[(6, 6), (1, 5), (1, 1), (0, 4), (5, 3), (4, 2), (4, 0)]
d=7 eps=0.03 starts=400 best=6.997311324 deficit=2.689e-03 deficit/eps^2=2.9874 labels=[(6, 1), (3, 0), (2, 5), (0, 6), (3, 2), (0, 3), (5, 4)]
d=7 eps=0.1 starts=400 best=6.941241690 deficit=5.876e-02 deficit/eps^2=5.8758 labels=[(6, 0), (2, 0), (1, 2), (2, 2), (4, 5), (1, 3), (0, 5)]
d=7 eps=0.2 starts=400 best=6.959524522 deficit=4.048e-02 deficit/eps^2=1.0119 labels=[(0, 6), (1, 0), (1, 1), (0, 3), (2, 3), (0, 5), (6, 4)]
d=8 eps=0.003 starts=400 best=7.999951446 deficit=4.855e-05 deficit/eps^2=5.3949 labels=[(1, 0), (3, 1), (6, 2), (6, 3), (7, 4), (6, 5), (4, 6), (2, 7
d=8 eps=0.01 starts=400 best=7.999363508 deficit=6.365e-04 deficit/eps^2=6.3649 labels=[(1, 0), (3, 1), (6, 2), (6, 3), (7, 4), (6, 5), (4, 6), (2, 7)
d=8 eps=0.03 starts=400 best=7.996890658 deficit=3.109e-03 deficit/eps^2=3.4548 labels=[(2, 6), (2, 4), (7, 7), (5, 5), (7, 3), (1, 1), (3, 0), (4, 2)
d=8 eps=0.1 starts=400 best=7.953624224 deficit=4.638e-02 deficit/eps^2=4.6376 labels=[(3, 0), (7, 0), (2, 2), (6, 2), (5, 4), (1, 4), (4, 6), (0, 6)]
d=8 eps=0.2 starts=400 best=7.984138170 deficit=1.586e-02 deficit/eps^2=0.3965 labels=[(0, 7), (0, 0), (7, 2), (3, 2), (2, 4), (6, 4), (1, 6), (5, 6)]
````

### TOOL CALL Bash  2026-12-24T23:47:46

````
command:
cd /WORK; date -u; cat > out/src/d4_dual_float.py <<'E'
"""Float exploration of the d = 4 dual certificates: minimum Frobenius norm Y for each 4-set of labels."""
import numpy as np, itertools
X=np.roll(np.eye(4),1,axis=0); Z=np.diag([1,1j,-1,-1j])
B=np.array([[1,0],[0,1],[1+1j,0],[0,1+1j]])/np.sqrt(3)
Q=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b)@B for a in range(4) for b in range(4)]
P2=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
H=[]
for i in range(4):
    E=np.zeros((4,4),complex);E[i,i]=1;H.append(E)
    for j in range(i):
        E=np.zeros((4,4),complex);E[i,j]=E[j,i]=1/np.sqrt(2);H.append(E)
        E=np.zeros((4,4),complex);E[i,j]=1j/np.sqrt(2);E[j,i]=-1j/np.sqrt(2);H.append(E)
row=np.array([[[np.trace(q.conj().T@h@q@p).real/2 for h in H] for p in P2] for q in Q]) # 16x4x16
tr=np.array([np.trace(h).real for h in H])
inc=[];con=[]
for S in itertools.combinations(range(16),4):
    A=np.concatenate([row[g] for g in S])
    x,*_=np.linalg.lstsq(A.T,tr,rcond=1e-9); r=tr-A.T@x
    if np.linalg.norm(r)>1e-8:
        y=r/(r@tr); Y=sum(c*h for c,h in zip(y,H)); inc.append((np.linalg.norm(Y,2),np.linalg.norm(y),S))
    else:
        assert np.linalg.matrix_rank(A,1e-9)==16
        Ai=np.linalg.inv(A); ks=[];ki=[]
        for g in range(4):
            y=Ai[:,4*g]; ki.append(np.linalg.norm(sum(c*h for c,h in zip(y,H)),2)); ks.append(np.linalg.norm(Ai[:,4*g+1:4*g+4],2))
        con.append((max(ki),max(ks),S))
print(len(inc),len(con)); print(max(inc),max(i[1] for i in inc)); print(max(c[0] for c in con),max(c[1] for c in con))
E
/TOOLS/python3 -I out/src/d4_dual_float.py
````

### TOOL RESULT  2026-12-24T23:47:46

````
Thu Dec 24 23:47:46 UTC 2026
1756 64
(np.float64(2.337117307087438), np.float64(2.6925824035673225), (1, 2, 11, 14)) 2.6925824035673225
1.1685586535436923 2.385855756810896
````

### TOOL CALL Bash  2026-12-24T23:49:07

````
command:
cd /WORK; cat >> notes.md <<'E'
23:55 numerics (src/seesaw.py) confirm gap ~ 2.5..5 eps^2 for d=5..8. d=4: certificates with ||Y||_F^2<=29/4 give eta=1/125, t_proj<=249/250. Constants for d>=5 worked out, now writing out/src/make_cert.py, verify.py, proof.md.
E
cat > out/src/make_cert.py <<'E'
"""Builds ../d4_certificate.json: minimum-Frobenius-norm dual matrices for the d = 4 seed, exact rationals."""
import json, itertools, os
from fractions import Fraction as Fr
from math import lcm
def mul(A,B): return [[(sum(A[i][k][0]*B[k][j][0]-A[i][k][1]*B[k][j][1] for k in range(len(B))),
                        sum(A[i][k][0]*B[k][j][1]+A[i][k][1]*B[k][j][0] for k in range(len(B)))) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[(A[i][j][0],-A[i][j][1]) for i in range(len(A))] for j in range(len(A[0]))]
IP=[(1,0),(0,1),(-1,0),(0,-1)]
B0=[[(1,0),(0,0)],[(0,0),(1,0)],[(1,1),(0,0)],[(0,0),(1,1)]]
def Bg(a,b):
    out=[None]*4
    for j in range(4):
        c=IP[(b*j)%4]; out[(j+a)%4]=[(c[0]*z[0]-c[1]*z[1],c[0]*z[1]+c[1]*z[0]) for z in B0[j]]
    return out
SIG=[[[(1,0),(0,0)],[(0,0),(1,0)]],[[(0,0),(1,0)],[(1,0),(0,0)]],[[(0,0),(0,-1)],[(0,1),(0,0)]],[[(1,0),(0,0)],[(0,0),(-1,0)]]]
M={(g,s):mul(mul(Bg(*divmod(g,4)),SIG[s]),dag(Bg(*divmod(g,4)))) for g in range(16) for s in range(4)}
ID=[[(int(i==j),0) for j in range(4)] for i in range(4)]
ip=lambda A,B: sum(A[i][j][0]*B[i][j][0]+A[i][j][1]*B[i][j][1] for i in range(4) for j in range(4))
def solve(G,R):
    """row reduce [G|R]; returns (solution with free variables 0, rank)"""
    n=len(G); A=[[Fr(x) for x in G[i]]+[Fr(x) for x in R[i]] for i in range(n)]; piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,n) if A[i][c]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]; q=A[r][c]; A[r]=[x/q for x in A[r]]
        for i in range(n):
            if i!=r and A[i][c]:
                f=A[i][c]; A[i]=[x-f*y for x,y in zip(A[i],A[r])]
        piv.append(c); r+=1
    assert all(not any(A[i][n:]) for i in range(r,n))
    X=[[Fr(0)]*len(R[0]) for _ in range(n)]
    for i,c in enumerate(piv): X[c]=A[i][n:]
    return X,r
def comb(co,Ms,base=None):
    return [[tuple((base[i][j][t] if base else 0)+sum(c*m[i][j][t] for c,m in zip(co,Ms)) for t in (0,1)) for j in range(4)] for i in range(4)]
def pack(Y):
    d=lcm(*[Fr(t).denominator for r in Y for z in r for t in z]); return {"den":d,"num":[[[int(t*d) for t in z] for z in r] for r in Y]}
def canon(S): return min(tuple(sorted(((g//4+a)%4)*4+(g+b)%4 for g in S)) for a in range(4) for b in range(4))
out=[]
for S in sorted({canon(S) for S in itertools.combinations(range(16),4)}):
    Ms=[M[g,s] for g in S for s in range(4)]; G=[[ip(p,q) for q in Ms] for p in Ms]
    X,rk=solve(G,[[ip(p,ID)] for p in Ms]); r=comb([-x[0] for x in X],Ms,ID); tr=sum(r[i][i][0] for i in range(4))
    if tr!=0:
        out.append({"S":S,"type":"inconsistent","Y":pack([[tuple(t/tr for t in z) for z in row] for row in r])})
    else:
        assert rk==16
        X,_=solve(G,[[6 if i==j else 0 for j in range(16)] for i in range(16)])
        out.append({"S":S,"type":"half","Y":[pack(comb([X[i][k] for i in range(16)],Ms)) for k in range(16)]})
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","d4_certificate.json")
json.dump(out,open(p,"w"),separators=(",",":")); print(len(out),sum(o["type"]=="half" for o in out),os.path.getsize(p))
E
time python3 -I out/src/make_cert.py
````

### TOOL RESULT  2026-12-24T23:49:08

````
122 7 34632

real	0m0.427s
user	0m0.423s
sys	0m0.004s
````

### TOOL CALL Bash  2026-12-24T23:50:03

````
command:
cd /WORK; cat > out/verify.py <<'E'
"""Checker for: projective versus d-outcome simulation of Weyl-Heisenberg covariant measurements.
Run: python3 -I verify.py   (needs numpy for claims 3 and 6 only, d4_certificate.json in the same folder)
Claims 1, 2, 4, 5 use exact integers and fractions. Claims 3 and 6 are floating-point tests of statements proved in proof.md."""
import json, os, sys, itertools
from fractions import Fraction as Fr
from math import isqrt
HERE = os.path.dirname(os.path.abspath(__file__)); ok_all = True
def report(n, ok, msg):
    global ok_all; ok_all &= bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {msg}", flush=True)

# ---------- exact Gaussian arithmetic, matrices of pairs (re, im) ----------
def mul(A, B):
    return [[(sum(A[i][k][0]*B[k][j][0]-A[i][k][1]*B[k][j][1] for k in range(len(B))),
              sum(A[i][k][0]*B[k][j][1]+A[i][k][1]*B[k][j][0] for k in range(len(B)))) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[(A[i][j][0], -A[i][j][1]) for i in range(len(A))] for j in range(len(A[0]))]
def add(A, B): return [[(x[0]+y[0], x[1]+y[1]) for x, y in zip(r, s)] for r, s in zip(A, B)]
def scal(c, A): return [[(c*x[0], c*x[1]) for x in r] for r in A]
def eye(n): return [[(int(i == j), 0) for j in range(n)] for i in range(n)]
def eq(A, B): return all(x[0] == y[0] and x[1] == y[1] for r, s in zip(A, B) for x, y in zip(r, s))
def zero(n): return scal(0, eye(n))
def trace(A): return (sum(A[i][i][0] for i in range(len(A))), sum(A[i][i][1] for i in range(len(A))))
def frob(A, B): return sum(x[0]*y[0]+x[1]*y[1] for r, s in zip(A, B) for x, y in zip(r, s))
IP = [(1, 0), (0, 1), (-1, 0), (0, -1)]
X4 = [[(int(i == (j+1) % 4), 0) for j in range(4)] for i in range(4)]
Z4 = [[IP[j] if i == j else (0, 0) for j in range(4)] for i in range(4)]
def power(A, n):
    R = eye(4)
    for _ in range(n): R = mul(R, A)
    return R
U = [mul(power(X4, a), power(Z4, b)) for a in range(4) for b in range(4)]     # label g = 4a+b
SIG = [eye(2), [[(0,0),(1,0)],[(1,0),(0,0)]], [[(0,0),(0,-1)],[(0,1),(0,0)]], [[(1,0),(0,0)],[(0,0),(-1,0)]]]
def seedB(p, q): return [[p,(0,0)],[(0,0),p],[q,(0,0)],[(0,0),q]]             # columns span (p,q) tensor C^2
def shift(g, h): return ((g//4+h//4) % 4)*4+(g+h) % 4

# ---------- claim 1: t_4 = 1 for the d = 4 seed ----------
B = seedB((1,0), (1,1)); n2 = 3                                              # B^dag B = 3 I
BB = [mul(u, B) for u in U]; Q = [mul(b, dag(b)) for b in BB]               # Q_g = 3 P_{V_g}
S0 = [0, 1, 8, 9]                                                           # (0,0),(0,1),(2,0),(2,1)
def claim1(S):
    c = eq(mul(dag(B), B), scal(n2, eye(2))) and all(eq(mul(q, q), scal(n2, q)) for q in Q)
    tot = zero(4)
    for g in S: tot = add(tot, Q[g])
    c &= eq(tot, scal(2*n2, eye(4)))                                        # sum of P_{V_g}/2 over S is I
    acc = [zero(4) for _ in range(16)]                                      # uniform mixture of 16 translates
    for h in range(16):
        for g in S: acc[shift(g, h)] = add(acc[shift(g, h)], mul(mul(U[h], Q[g]), dag(U[h])))
    # mixture effect = acc/(16*2*3), target effect = P_{V_g}/8 = Q_g/24
    return c and all(eq(acc[g], scal(4, Q[g])) for g in range(16)) and trace(Q[0]) == (6, 0)
bad = claim1([0, 1, 8, 10])
report(1, claim1(S0) and not bad, "d=4 seed P_V/8 has trace 1/4 and equals a mixture of 16 four-outcome measurements, so t_4 = 1 (control: another label set fails)")

# ---------- claim 2: t_proj <= 249/250 for the d = 4 seed ----------
ETA = Fr(1, 125); K2 = Fr(29, 4)
def sqrt_up(x, s=10**12):
    x = Fr(x); r = Fr(isqrt((x*s*s).__ceil__())+1, s); assert r*r >= x; return r
def unpack(P): return [[(Fr(z[0], P["den"]), Fr(z[1], P["den"])) for z in r] for r in P["num"]]
def herm(Y): return eq(Y, dag(Y))
def comp(Y, g): return mul(mul(dag(BB[g]), Y), BB[g])                       # = 3 * compression of Y to V_g
def psd3(A):
    m = lambda i, j: A[i][i]*A[j][j]-A[i][j]*A[j][i]
    det = sum(A[0][i]*(A[1][(i+1)%3]*A[2][(i+2)%3]-A[1][(i+2)%3]*A[2][(i+1)%3]) for i in range(3))
    return all(A[i][i] >= 0 for i in range(3)) and m(0,1) >= 0 and m(0,2) >= 0 and m(1,2) >= 0 and det >= 0
def check_entry(e):
    S = e["S"]
    if e["type"] == "inconsistent":
        Y = unpack(e["Y"])
        return herm(Y) and trace(Y) == (1, 0) and all(eq(comp(Y, g), zero(2)) for g in S) and frob(Y, Y) <= K2
    Ys = [unpack(p) for p in e["Y"]]
    for k, Y in enumerate(Ys):
        g0, s0 = S[k//4], k % 4
        if not (herm(Y) and trace(Y) == (int(s0 == 0), 0) and frob(Y, Y) <= K2): return False
        if not all(eq(comp(Y, g), scal(3, SIG[s0]) if g == g0 else zero(2)) for g in S): return False
    for i in range(4):                                                      # Gram matrix of Y_x, Y_y, Y_z at most 29/4
        T = Ys[4*i+1:4*i+4]
        if not psd3([[K2*(a == b)-frob(T[a], T[b]) for b in range(3)] for a in range(3)]): return False
    return True
def claim2(cert):
    # covariance U_h V_g = V_{g+h}, so one certificate per translation class is enough
    c = all(eq(mul(mul(U[h], Q[g]), dag(U[h])), Q[shift(g, h)]) for g in range(16) for h in range(16))
    covered = {tuple(sorted(shift(g, h) for g in e["S"])) for e in cert for h in range(16)}
    c &= covered == set(itertools.combinations(range(16), 4)) and len(covered) == 1820
    c &= all(check_entry(e) for e in cert)
    lhs = sqrt_up(K2)*(4*sqrt_up(ETA)+ETA)                                  # largest error term, must stay below 1-ETA
    return c and lhs+ETA < 1, lhs+ETA
cert = json.load(open(os.path.join(HERE, "d4_certificate.json")))
good, margin = claim2(cert)
broken = json.loads(json.dumps(cert)); e = next(x for x in broken if x["type"] == "inconsistent"); e["Y"]["num"][0][0][0] += 1
tbound = 1-ETA/2
# control: the vector (5, 1+2i) has Bloch components with y^2 = z^2, where the hand proof does not apply.
def rank_frac(M):
    M = [[Fr(x) for x in r] for r in M]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r+1, len(M)):
            if M[i][c]: f = M[i][c]/M[r][c]; M[i] = [x-f*y for x, y in zip(M[i], M[r])]
        r += 1
    return r
def under(Bm):
    """number of label classes where I is reachable but the solution is not unique"""
    bb = [mul(u, Bm) for u in U]; num = 0
    vec = lambda A: [x for r in A for z in r for x in z]
    for e in cert:
        rows = [vec(mul(mul(bb[g], s), dag(bb[g]))) for g in e["S"] for s in SIG]; r = rank_frac(rows)
        num += r < 16 and rank_frac(rows+[vec(eye(4))]) == r
    return num
u_seed, u_ctrl = under(B), under(seedB((5,0), (1,2)))
report(2, good and not claim2(broken)[0] and tbound == Fr(249, 250) and u_seed == 0 and u_ctrl > 0,
       f"d=4: {len(cert)} exact dual certificates cover all 1820 label sets, error sum {float(margin):.4f} < 1, so t_proj <= {tbound} "
       f"(controls: altered certificate fails, non-unique classes {u_seed} for the seed and {u_ctrl} for the control vector)")

# ---------- claim 4: first-order overlap matrix for d >= 5, exact phases ----------
# numbers are dicts phase -> coefficient, phase a Fraction of a full turn modulo 1
def J(d): # J e_0 = 4 e_1 + e_2 + zeta e_3,  J e_1 = -(4 e_2 + e_3 + zeta e_4), zeta = exp(i pi/4)/2 (0 for d = 5)
    z = [] if d == 5 else [(3, Fr(1,2), Fr(1,8))]
    c0 = [(1, Fr(4), Fr(0)), (2, Fr(1), Fr(0))]+z
    return [c0, [(k+1, c, p+Fr(1,2)) for k, c, p in c0]]
def entry(d, a, a2, i, i2):
    """<J_g e_{b+i}|e_{b+2+i'}> + <e_{b+i}|J_g' e_{b+2+i'}> as list of (coefficient, phase), b = 0"""
    out = []
    for k, c, p in J(d)[i]:
        if (k-2-i2) % d == 0: out.append((c, (-(p-Fr(a*(k-i), d))) % 1))
    for k, c, p in J(d)[i2]:
        if (2+k-i) % d == 0: out.append((c, (p-Fr(a2*(k-i2), d)) % 1))
    return out
def mod2(t):
    if len(t) == 1: return t[0][0]**2
    if len(t) == 2:
        (c1, p1), (c2, p2) = t; q = (p1-p2) % 1
        assert q in (Fr(1,4), Fr(3,4)); return c1**2+c2**2                  # quarter-turn phase difference
    raise AssertionError
ok4 = True
for d in range(5, 41):
    c3 = Fr(1) if d == 5 else Fr(1,2) if d == 6 else Fr(1,4)                # squared modulus of entry (0,1)
    for a in range(d):
        for a2 in range(d):
            E = [[entry(d, a, a2, i, j) for j in (0, 1)] for i in (0, 1)]
            ok4 &= [[mod2(x) for x in r] for r in E] == [[1, c3], [16, 1]]
            if d == 5:                                                      # phases used in the exceptional case
                ok4 &= E[0][0] == [(1, Fr(2*a, 5) % 1)] and E[0][1] == [(1, (Fr(1,2)-Fr(2*a2, 5)) % 1)] and E[1][1] == [(1, (Fr(1,2)+Fr(2*a, 5)) % 1)]
ok4 &= all((Fr(2*s, 5)-Fr(1, 2)) % 1 != 0 for s in range(5))                # -1 is not a fifth root of unity
report(4, ok4, "d=5..40, all a, a': overlap matrix has squared moduli [[1,c],[16,1]] with c = 1 (d=5), 1/2 (d=6), 1/4 (d>=7), d=5 phases as stated")

# ---------- claim 5: the chain of constants in the proof for d >= 5 ----------
def constants(epsd2, etafac):
    """epsd2 = bound for d*eps^2, etafac = sqrt(eta)/eps. Worst case d = 5. Returns True if every step closes."""
    e = sqrt_up(epsd2/5); r = []
    rho = etafac*e+Fr(152,10)*e*e;               r.append(Fr(15125,1000)/(1-Fr(15125,1000)*e*e) <= Fr(152,10)); r.append(rho <= Fr(17,1000)*e)
    r.append(Fr(467,100)**2 >= Fr(2175,100))     # norm of J
    xn = (1+Fr(152,10)*e*e)/(1-Fr(467,100)*e);   r.append(xn <= Fr(101,100))
    de = Fr(48,10)*e;                            r.append(rho+Fr(467,100)*e*xn <= de); r.append(de*de < Fr(1,3))
    dd2 = Fr(2304,100)*epsd2
    tau = 2*sqrt_up(2)*de+2*dd2
    ga = 2*(tau*tau+2*de*de);                    r.append(ga <= Fr(1,10**4)); ga = Fr(1,10**4)
    r.append(2*ga+2*dd2 < 1); r.append(1+ga+2*de*de < 2 and 2-2*ga > 1)
    phi = (2+rho)*rho/e+Fr(2175,100)*e*xn*xn;    r.append(phi <= Fr(45,1000)); phi = Fr(45,1000)
    down = lambda x: sqrt_up(x)-Fr(3, 10**12)
    big, small = Fr(997,1000), Fr(122,10000);    r += [down(1-ga)-de >= big, sqrt_up(ga)+de <= small]
    lo, hi = Fr(704,1000), Fr(71,100);           r += [down((1-ga)/2)-de >= lo, sqrt_up((1+ga)/2)+de <= hi]
    q = hi/lo; c6 = sqrt_up(Fr(1,2))
    r.append(lo*lo*(4-2*q-q*q) > phi)                                       # both groups full, c3 <= 1
    r.append(big*big/2-6*small*Fr(101,100) > phi)                           # both groups single
    row = sqrt_up(17)*Fr(101,100)*small
    r.append(big*(lo-c6*hi)-row > phi)                                      # one single, one full, ratio at least sqrt 2
    m = (phi+row)/big                                                       # exceptional case d = 5
    ylo = (sqrt_up(2*(1-de)**2-m*m)-Fr(3,10**12)-m)/2                       # y0 <= y1+m and y0^2+y1^2 >= (1-de)^2
    yhi = (sqrt_up(2*Fr(101,100)**2-m*m)+m)/2                               # y0 >= y1-m and y0^2+y1^2 <= 1.01^2
    r.append(Fr(618,1000)*ylo*ylo > 2*m*yhi+m*m+Fr(201,100)*de)
    return all(r)
eta_ok = Fr(1,10**6)*Fr(1,100)**2 == Fr(1, 10**10)
report(5, constants(Fr(1,10**6), Fr(1,100)) and eta_ok and not constants(Fr(1,10**2), Fr(1,100)),
       "all inequalities of the d>=5 proof hold for eps = 1/(1000 sqrt d), eta = 1/(10^10 d), so t_proj <= 1 - 1/(10^10 d(d-2)) (control: eps = 1/(10 sqrt d) does not close)")

# ---------- claims 3 and 6: floating-point tests ----------
import numpy as np
def G5(d, eps, flat=False):
    j = np.arange(d); w = np.exp(2j*np.pi/d); z = 0 if d == 5 else np.exp(1j*np.pi/4)/2
    u = np.zeros(d) if flat else 4*w**j+w**(2*j)+z*w**(3*j); n = 1/np.sqrt(1+eps**2*abs(u)**2)
    return np.stack([n*(1+eps*u), n*w**j*(1-eps*u)], 1)/np.sqrt(2)
def act(d, a, b, M): return np.roll(np.exp(2j*np.pi*b*np.arange(d)/d)[:, None]*M, a, axis=0)
worst = 0; ctrl = 9
for d in range(5, 13):
    for eps in (1/(1000*np.sqrt(d)), .1):
        G = G5(d, eps); F = [email redacted]().T/d**2; worst = max(worst, abs(np.trace(F)-1/d))
        N = {(a, b): (lambda v: [email redacted]().T/d)(act(d, a, b, G)) for a in range(d) for b in range(d)}
        for a in range(d): worst = max(worst, abs(sum(N[a, b] for b in range(d))-np.eye(d)).max())
        Xm = np.roll(np.eye(d), 1, axis=0); Zm = np.diag(np.exp(2j*np.pi*np.arange(d)/d))
        for a in range(d):
            for b in range(d):
                V = np.linalg.matrix_power(Xm, a)@np.linalg.matrix_power(Zm, b)
                worst = max(worst, abs(V@[email redacted]().T-N[a, b]/d).max())     # mixture with weights 1/d
        H = G.copy(); H[0] *= 1.1; ctrl = min(ctrl, abs(sum((lambda v: [email redacted]().T/d)(act(d, 0, b, H)) for b in range(d))-np.eye(d)).max())
report(3, worst < 1e-12 and ctrl > .1, f"d=5..12: the seed is a mixture of d measurements with d outcomes each, so t_d = 1 (float error {worst:.1e}, control with a longer row {ctrl:.2f})")

def seesaw(Bs, d, M, it=400):
    for _ in range(it):
        c = np.einsum('gjr,ji->gri', Bs.conj(), M); val = (abs(c)**2).sum(1); lab = val.argmax(0)
        A = np.stack([Bs[lab[i]]@c[lab[i], :, i] for i in range(d)], 1); P, _, R = np.linalg.svd(A); M = P@R
    # deficit is summed from the small parts, to avoid cancellation
    return sum(np.linalg.norm(M[:, i]-Bs[lab[i]]@(Bs[lab[i]].conj().T@M[:, i]))**2 for i in range(d))
rng = np.random.default_rng(5); res = []; ok6 = True
def best(G, d, eps, starts):
    Qr = np.linalg.qr(G)[0]; Bs = np.array([act(d, a, b, Qr) for a in range(d) for b in range(d)]); m = 9
    F = np.array([[np.exp(2j*np.pi*j*k/d) for k in range(d)] for j in range(d)])/np.sqrt(d)
    for s in range(starts):
        R = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
        m = min(m, seesaw(Bs, d, np.linalg.qr(R if s % 2 else F+eps*R)[0]))
    return m
for d in (5, 6, 7, 8):
    eps = 1/(1000*np.sqrt(d)); m = best(G5(d, eps), d, eps, 16); f = best(G5(d, eps, True), d, eps, 6)
    ok6 &= m > 1e-10/d and f < 1e-20; res.append(f"d={d}: {m/eps**2:.2f} eps^2")
Q4 = np.array([[complex(*z) for z in r] for r in B])/np.sqrt(3); m4 = best(Q4, 4, .1, 60); ok6 &= m4 > float(ETA)
report(6, ok6, "local searches over orthonormal bases never get below the proved deficits (smallest found "+", ".join(res)+f", and {m4:.4f} for d=4, proved 0.008), control seed without perturbation reaches 0")
print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)
E
cd out; time python3 -I verify.py > check_output.txt 2>&1; tail -20 check_output.txt
````

### TOOL RESULT  2026-12-24T23:50:08

````
real	0m4.724s
user	0m4.696s
sys	0m0.024s
CLAIM 1: PASS  d=4 seed P_V/8 has trace 1/4 and equals a mixture of 16 four-outcome measurements, so t_4 = 1 (control: another label set fails)
CLAIM 2: PASS  d=4: 122 exact dual certificates cover all 1820 label sets, error sum 0.9929 < 1, so t_proj <= 249/250 (controls: altered certificate fails, non-unique classes 0 for the seed and 4 for the control vector)
CLAIM 4: PASS  d=5..40, all a, a': overlap matrix has squared moduli [[1,c],[16,1]] with c = 1 (d=5), 1/2 (d=6), 1/4 (d>=7), d=5 phases as stated
CLAIM 5: PASS  all inequalities of the d>=5 proof hold for eps = 1/(1000 sqrt d), eta = 1/(10^10 d), so t_proj <= 1 - 1/(10^10 d(d-2)) (control: eps = 1/(10 sqrt d) does not close)
CLAIM 3: PASS  d=5..12: the seed is a mixture of d measurements with d outcomes each, so t_d = 1 (float error 1.4e-15, control with a longer row 0.21)
CLAIM 6: PASS  local searches over orthonormal bases never get below the proved deficits (smallest found d=5: 2.53 eps^2, d=6: 3.79 eps^2, d=7: 4.42 eps^2, d=8: 5.05 eps^2, and 0.0563 for d=4, proved 0.008), control seed without perturbation reaches 0
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-24T23:50:26

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-9504 | head; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace('''HERE = os.path.dirname(os.path.abspath(__file__)); ok_all = True
def report(n, ok, msg):
    global ok_all; ok_all &= bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {msg}", flush=True)''','''HERE = os.path.dirname(os.path.abspath(__file__)); ok_all = True; LINES = {}
def report(n, ok, msg):
    global ok_all; ok_all &= bool(ok); LINES[n] = f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {msg}"''')
s=s.replace('print("ALL CLAIMS PASS"','for n in sorted(LINES): print(LINES[n])\nok_all &= sorted(LINES) == [1, 2, 3, 4, 5, 6]\nprint("ALL CLAIMS PASS"')
open(p,'w').write(s)
E
cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-60 check_output.txt; python3 -I /TOOLS/read_paper.py 1609.06139 --grep "covariant" | cut -c1-600 | head -30
````

### TOOL CALL WebSearch  2026-12-24T23:50:26

````
query:
counterexample conjecture covariant POVM best d-outcome simulators are projective measurements Weyl-Heisenberg critical visibility

mode:
standard
````

### TOOL CALL WebSearch  2026-12-24T23:50:27

````
query:
github.io OR Zenodo 2026 projective simulability d-outcome simulability Weyl-Heisenberg covariant POVM gap every dimension d>=4

mode:
extended
````

### TOOL CALL WebSearch  2026-12-24T23:50:28

````
query:
orthogonal projections with prescribed ranges summing to identity group orbit of subspaces extremal d-outcome POVM not projective covariant measurement rank two

mode:
standard
````

### TOOL RESULT  2026-12-24T23:50:31

````
Thu Dec 24 23:50:26 UTC 2026
0 issue(s) name PC-9504
exit 0
CLAIM 1: PASS  d=4 seed P_V/8 has trace 1/4 and equals a mix
CLAIM 2: PASS  d=4: 122 exact dual certificates cover all 18
CLAIM 3: PASS  d=5..12: the seed is a mixture of d measureme
CLAIM 4: PASS  d=5..40, all a, a': overlap matrix has square
CLAIM 5: PASS  all inequalities of the d>=5 proof hold for e
CLAIM 6: PASS  local searches over orthonormal bases never g
ALL CLAIMS PASS
  226: In Supplemental Material we present the results of exploratory studies of application of quasi POVMs for PM-simulability for qutrit POVMs that are covariant with respect to $\mathbb{Z}_{3}\times\mathbb{Z}_{3}$ group [ 2 ] . We expect that quasi-POVMs can be applied in other problems, such as constru
 1248: #### Potytopes approximating covariant measurements for qutrits
 1252: However, if we aim at the set $\mathcal{P}_{\mathrm{cov}}(3,9)$ of qutrit covariant POVMs regarding the discrete Heisenberg group $\mathbb{Z}^{3}\times\mathbb{Z}^{3}$ [ 2 ] the task becomes easier, since for this class of POVMs from one effect we are able to derive the others.
 1253: Indeed, starting from a positive semi-definite seed $M\in\mathrm{Herm}(\mathbb{C}^{3})$, having trace 1/3, we obtain the effects $M_{1}=M,M_{2},...,M_{9}$ of a covariant POVM by conjugating $M$ by the unitaries
 1261: In order to construct a polytope of covariant quasi-POVMs, we relax the positivity of the seed by ensuring $|\phi_{i}\rangle$ $\langle\phi_{i}|$ $tr(M\mbox{$ $}\mbox{$ $})\geq 0$, for some finite set $|\phi_{i}\rangle$ $\{\mbox{$ $}\}_{i=1}^{N}$, and construct the corresponding quasi-effects.
 1265: An heuristic search revealed that there are covariant POVMs with robustness $t(\mathbf{M})\approx 0.7934$, leading to the bound
 1271: where $t_{\mathrm{cov}}(d)$ denotes the robustness of the most robust covariant POVM in $\mathcal{P}_{\mathrm{cov}}(d,d^{2})$. Based on the approximation given by $N=180$ pure states chosen uniformly at random, we constructed a polytope of covariant quasi-POVMs with nearly 316.000 extremal points.
 1278: As mentioned in the main text, we do not have a characterization of $\mathcal{P}(d,d^{2})$ that allows to decide whether a given POVM is projective-simulable or not for $d>3$. Nevertheless, we presented an SDP to check the simulation of a POVM in terms of $d$-outcome POVMs. It is worthy to mention t
 1279: We thus conjecture that for any covariant POVM, the best $d$-outcome simulators are already PMs.
 1280: If that is indeed the case, the strategy of constructing polytopes of covariant quasi-POVMs and optimizing over extremal points could be used to find arbitrarily sharp bounds on $t_{\mathrm{cov}}(d)$, for any dimension $d$, provided enough computational power.
 1281: Moreover, if the most robust POVMs are indeed covariant, then $t_{\mathrm{cov}}(d)=t(d)$ and this approach is general enough to convert a projective-LHV model into a LHV model for general POVMs in any dimension.
````

### TOOL RESULT  2026-12-24T23:50:37

````
Web search results for query: "github.io OR Zenodo 2026 projective simulability d-outcome simulability Weyl-Heisenberg covariant POVM gap every dimension d>=4"

Links: [{"title":"Implementation of quantum measurements using classical resources and only a single ancillary qubit","url":"https://arxiv.org/html/2104.05612.pdf"},{"title":"Implementation of quantum measurements using classical resources and only a single ancillary qubit","url":"https://arxiv.org/pdf/2104.05612v2"},{"title":"Simulating positive-operator-valued measures with projective measurements","url":"https://www.diva-portal.org/smash/get/diva2:1062340/FULLTEXT01.pdf"},{"title":"[New problem] Is the flagged Hesse SIC the most non-projective ququart measurement? · Issue #939 · OpenRSI-Foundation/physics-commons · GitHub","url":"https://github.com/OpenRSI-Foundation/physics-commons/issues/939"},{"title":"University of Massachusetts Boston University of Massachusetts Boston","url":"https://scholarworks.umb.edu/cgi/viewcontent.cgi?article=2205&context=doctoral_dissertations"},{"title":"Arxiv","url":"https://arxiv.org/pdf/2508.03652"},{"title":"Operational framework for quantum measurement simulability","url":"https://arxiv.org/pdf/1705.06343"},{"title":"Implementation of quantum measurements using classical resources and only a single ancillary qubit","url":"https://d-nb.info/126834351X/34"},{"title":"Semidefinite-programming hierarchies for classically simulable state sets","url":"https://arxiv.org/pdf/2606.06204"}]

The search didn't turn up any github.io or Zenodo page, so I can't confirm the 2026 work you're after. The results do cover the surrounding literature.

- **Ququart threshold (most recent, a GitHub issue about 10 days old):** The issue states a best known bound of v₄ ≥ 3/5 for all finite POVMs. It cites 0xVora's manuscript for a fixed flagged Hesse threshold of about 0.78233 and a computer-assisted result for the flagged Weyl–Heisenberg-covariant subclass. The issue says the unrestricted question remains open. (https://github.com/OpenRSI-Foundation/physics-commons/issues/939)
- **Gap between projective and d-outcome POVMs:** Work on implementing POVMs with a single ancilla argues that if a robustness gap exists, it most likely lies between projective measurements and d-outcome POVMs, though this is conjectural. It also gives a Weyl–Heisenberg SIC construction for dimensions up to 1299. (https://arxiv.org/pdf/2104.05612v2)
- **Conjecture on d-outcome simulators:** A paper on simulating POVMs with projective measurements conjectures that for covariant POVMs, the best d-outcome simulators are already projective. (https://www.diva-portal.org/smash/get/diva2:1062340/FULLTEXT01.pdf)
- **Flagged measurements in d=4:** An arXiv paper (2508.03652) discusses flagged measurements that defy projective simulation and reports a visibility of about 0.798 for a related construction. I didn't confirm its exact framing. (https://arxiv.org/pdf/2508.03652)

Two gaps remain: no source I found addresses the "every dimension d≥4" claim directly, and the 2026 work itself wasn't located. The GitHub issue and its linked manuscript are the most likely leads.


````

### TOOL RESULT  2026-12-24T23:50:38

````
Web search results for query: "orthogonal projections with prescribed ranges summing to identity group orbit of subspaces extremal d-outcome POVM not projective covariant measurement rank two"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0603168"},{"title":"Extremal covariant measurements","url":"https://ar5iv.labs.arxiv.org/html/quant-ph/0603168"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1609.06139"},{"title":"Effective methods for constructing","url":"https://ar5iv.labs.arxiv.org/html/1809.09935"},{"title":"Device-independent certification of maximal randomness from pure entangled two-qutrit states using non-projective measurements","url":"https://arxiv.org/pdf/2201.08649"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0408115v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2009.14080"},{"title":"Extremal covariant quantum operations and POVM's","url":"https://arxiv.org/pdf/quant-ph/0310024"},{"title":"Extreme quantum states and processes, and extreme points of general spectrahedra in finite dimensional algebras","url":"https://arxiv.org/pdf/2311.10929"},{"title":"Extremal covariant POVM's","url":"https://arxiv.org/pdf/quant-ph/0406237"}]

The search turned up several papers on extremal covariant POVMs and the ranks of their elements, but none directly addresses the exact combination of prescribed-rank orthogonal projections summing to the identity.

- **Extremal covariant POVMs (Chiribella and D'Ariano):** Their work characterizes extreme points of covariant measurement sets, including non-transitive group actions. In this case the POVM density is made of multiple orbits of positive operators, and, in the case of extremal measurements, they provide a bound for the number of orbits and for the rank of POVM elements. A separate paper by the same authors shows that the optimal covariant POVM can have rank larger than one.
- **Rank-one covariance result:** One paper states that a POVM which is covariant under an irreducible representation is extremal iff it is rank one. It also notes that for a U(1) example, in order to have rank 2 one must have dim(H) ≥ 4.
- **Extreme POVM rank combinations:** A paper on extreme points of finite-outcome POVMs studies the possible ranks of an extreme POVM. It gives a sufficient condition on rank combinations for an extreme POVM with those ranks to exist, but the condition is not, however, necessary. This is the closest match to your question about prescribed ranks.
- **Extremality versus rank:** Another paper observes that there are rank-one POVMs that are not extremal, whereas, on the opposite side, there are higher-rank POVMs which are extremal.
- **d²-outcome case:** A device-independence paper cites a classification stating that an extremal POVM with d² outcomes must necessarily be rank-one, and its elements must be linearly independent. This bears on your d-outcome question only indirectly.

For the specific construction (orthogonal projections of prescribed ranks summing to the identity, forming a group orbit of subspaces, and extremal but not projective), the Chiribella–D'Ariano "Extremal covariant POVM's" paper (quant-ph/0406237) and the Chiribella–D'Ariano non-transitive paper (quant-ph/0603168) are the most relevant starting points. A follow-up search aimed at "rank-two extremal POVM non-projective example" might locate a concrete construction.


````

### TOOL RESULT  2026-12-24T23:50:38

````
Web search results for query: "counterexample conjecture covariant POVM best d-outcome simulators are projective measurements Weyl-Heisenberg critical visibility"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/html/2508.03652v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2508.03652"},{"title":"arxiv.org","url":"https://arxiv.org/html/2508.03652v2"},{"title":"slt1 gfv6","url":"https://journals.aps.org/prl/pdf/10.1103/slt1-gfv6"},{"title":"Pretty-good simulation of all quantum measurements by projective measurements","url":"https://arxiv.org/html/2501.09339v1"},{"title":"thanks: These authors contributed equallythanks: These authors contributed equally","url":"https://arxiv.org/html/2511.04446v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2606.06204"},{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2501.09339"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2304.08548"},{"title":"Pretty-good simulation of all quantum measurements by projective measurements","url":"https://arxiv.org/pdf/2501.09339"}]

The search did not find a source that directly addresses a counterexample to a conjecture about covariant POVMs being the best d-outcome simulators. It did surface related work on projective simulability and critical visibility.

- **Definition of critical visibility:** A 2025 paper by Kampermann and Bruß (arXiv 2508.03652) defines the projective simulability threshold, also called critical visibility, as the largest depolarization visibility at which the depolarized POVM elements still admit a projective simulation. The paper frames this as a white-noise tolerance measure for non-projective features. The projective simulability threshold (sometimes called critical visibility) for E becomes v∗(E) = max{v|{Φv(Ea)}a ∈ P}.
- **Ququart result:** The same paper's numerical search for the most strongly non-projective POVM returns a SIC-POVM for qutrits, and for ququarts it returns a ten-outcome POVM that is not SIC but resembles one. For ququarts, it returns a ten-outcome POVM which is not a SIC-POVM but bears a clear conceptual resemblance to it.
- **Covariant parent POVM:** A paper by Oszmaniec and collaborators (arXiv 2304.08548, on jointly measurable projective measurements under white noise and loss) argues that the optimal parent POVM is the covariant one, and that the same covariant POVM in dimension d serves as the parent for the noisy measurement family. Since the measurement assemblage is invariant under basis change the optimal parent POVM is the covariant one. This is a different setting from simulability by projective measurements, so it may not settle the conjecture.
- **Pretty-good simulation:** Oszmaniec et al. (arXiv 2501.09339) show that depolarizing noise with a constant visibility parameter makes any POVM simulable by randomized projective measurements. We show that in d-dimensional quantum systems an application of depolarizing noise with constant (independent of d) visibility parameter makes any POVM simulable by a randomized implementation of projective measurements that do not require any auxiliary systems to be realized.
- **Upper bounds on critical visibility:** A 2025 paper (arXiv 2511.04446) introduces semidefinite programming outer approximations of the simulable set to bound critical visibility from above. it introduces a hierarchy of semidefinite programs that yields a sequence of efficiently computable outer approximations of the set of simulable POVMs.

Suggested next search: the exact conjecture wording, or "Weyl-Heisenberg covariant POVM simulability" to locate the specific counterexample paper.


````

## ASSISTANT  2026-12-24T23:50:40

No issue or public source covers this, and all six checks pass. Next is the full proof and the other deliverables.

### TOOL CALL Bash  2026-12-24T23:51:53

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1609.06139 --lines 1278-1279
python3 -I /TOOLS/read_paper.py 1609.06139 --lines 964-972 | cut -c1-900
cat > out/proof.md <<'E'
# Projective and d-outcome thresholds differ for some covariant measurement in every dimension d >= 4

## 0. Setting and statement

Dimension d. The computational basis is |0>, ..., |d-1>, X|j> = |j+1>, Z|j> = w^j |j>, with w = exp(2 pi i/d). A label is g = (a,b) modulo d, and U_g = X^a Z^b. A seed is F >= 0 with Tr F = 1/d. The target has effects M_g = U_g F U_g^dag. Depolarized effects are t M_g + (1-t) Tr(M_g) I/d.

- t_proj(F) is the greatest t in [0,1] for which the depolarized target is a mixture of projective measurements (labelled by g, zeros for unused labels).
- t_d(F) is the same with arbitrary measurements that have at most d nonzero effects.

A projective measurement in dimension d has at most d nonzero effects, so t_proj <= t_d.

The conjecture (arXiv:1609.06139, Supplement, after Eq. (70)): "We thus conjecture that for any covariant POVM, the best $d$-outcome simulators are already PMs."

**Theorem 1 (d = 4, exact seed).** Let V = span{|0>+(1+i)|2>, |1>+(1+i)|3>} and F = P_V/8, where P_V is the orthogonal projector on V. Then t_4(F) = 1 and t_proj(F) <= 249/250.

**Theorem 2 (every d >= 5, explicit seed).** Put zeta = exp(i pi/4)/2 for d >= 6 and zeta = 0 for d = 5. Let 0 < eps <= 1/(1000 sqrt d),

    u_j = 4 w^j + w^(2j) + zeta w^(3j),      n_j = (1 + eps^2 |u_j|^2)^(-1/2),
    G_j0 = n_j (1 + eps u_j)/sqrt 2,         G_j1 = n_j w^j (1 - eps u_j)/sqrt 2     (j = 0, ..., d-1),

and F = G G^dag/d^2. Then t_d(F) = 1 and t_proj(F) <= 1 - eta/(d-2) with eta = eps^2/10^4. For eps = 1/(1000 sqrt d) this is t_proj(F) <= 1 - 1/(10^10 d (d-2)).

**Corollary 3.** The conjecture fails in every dimension d >= 4. In d = 3 the two thresholds coincide for every seed (stated in arXiv:1609.06139, Supplement, after Eq. (70), not reproved here). In d = 2 they coincide for every seed (Section 5). So the thresholds coincide for all seeds exactly when d <= 3.

The bounds on t_proj are not sharp. They are only meant to be explicit and strictly below 1.

## 1. Two general facts

**Lemma 1 (projective measurements as labelled bases).** Every projective measurement (P_g) has an orthonormal basis v_1, ..., v_d and labels g_1, ..., g_d with P_g = sum over {i : g_i = g} of |v_i><v_i|.

Proof. The projectors P_g sum to I, so their ranges are pairwise orthogonal and span C^d. Take an orthonormal basis of each range. QED

**Lemma 2 (witness).** Let F = c P for a positive operator P with range V, dim V = 2, and suppose that for every orthonormal basis (v_i) with labels (g_i)

    sum_i || (1 - P_{V_{g_i}}) v_i ||^2 > eta,       V_g = U_g V.

Then t_proj(F) <= 1 - eta/(d-2).

Proof. For a labelled measurement N put w(N) = sum_g Tr(N_g P_{V_g}). It is linear in N. By Lemma 1 a projective measurement has w = sum_i (1 - ||(1-P_{V_{g_i}}) v_i||^2) < d - eta. So every mixture of projective measurements has w <= d - eta. The target effect M_g is supported on V_g, so w(M) = sum_g Tr M_g = d. The measurement Tr(M_g) I/d has w = sum_g (1/d)(2/d) = 2, because Tr M_g = 1/d, Tr P_{V_g} = 2 and there are d^2 labels. The depolarized target has w = t d + 2(1-t). Hence t(d-2) <= d - 2 - eta. QED

## 2. Dimension 4, simulation by four outcomes

Let B be the 4 x 2 matrix with columns (1,0,1+i,0) and (0,1,0,1+i). Then B^dag B = 3 I and P_V = B B^dag/3, so F = B B^dag/24 and Tr F = 1/4.

Write j = 2p + q, so C^4 = C^2_p tensor C^2_q and V = m tensor C^2 with m = (1,1+i)/sqrt 3. Here X^2 = sigma_x tensor 1 and Z = sigma_z tensor diag(1,i). So for the labels S = {(0,0),(0,1),(2,0),(2,1)} the spaces V_g are m' tensor C^2 with m' = m, sigma_z m, sigma_x m, sigma_x sigma_z m. The Bloch vector of m is (x,y,z) = (2/3, 2/3, -1/3). The four Bloch vectors are (x,y,z), (-x,-y,z), (x,-y,-z), (-x,y,-z). They sum to zero, so the four projectors on m' sum to 2 I, and

    sum over g in S of P_{V_g}/2 = I.

This is a measurement N with four nonzero effects. For each label h let N^h have the effect U_h N_g U_h^dag at label g+h. Weyl-Heisenberg operators multiply up to phases, so U_h N_g U_h^dag = P_{V_{g+h}}/2. The uniform mixture of the 16 measurements N^h has at label k the effect (1/16) * 4 * P_{V_k}/2 = P_{V_k}/8 = M_k. So t_4(F) = 1. Claim 1 of the checker repeats this in Gaussian integers.

## 3. Dimension 4, no projective simulation

**Certificates.** Let Q_g = U_g B/sqrt 3, an isometry with range V_g. The file `d4_certificate.json` lists 122 label sets S of size 4, one from each class under translation of labels. For each it gives Hermitian matrices with entries in Q(i), of one of two types.

- Type "inconsistent": one matrix Y with Tr Y = 1, Q_g^dag Y Q_g = 0 for all g in S, and ||Y||_F^2 <= 29/4.
- Type "half": for each g in S and s in {1, x, y, z} a matrix Y_{g,s} with Q_g^dag Y_{g,s} Q_g = sigma_s (sigma_1 = I), Q_h^dag Y_{g,s} Q_h = 0 for the other h in S, Tr Y_{g,1} = 1, Tr Y_{g,x} = Tr Y_{g,y} = Tr Y_{g,z} = 0, ||Y_{g,1}||_F^2 <= 29/4, and the 3 x 3 Gram matrix of Y_{g,x}, Y_{g,y}, Y_{g,z} in the Frobenius product is at most (29/4) I.

The checker verifies all these properties in exact arithmetic. It also verifies U_h P_{V_g} U_h^dag = P_{V_{g+h}} and that the translates of the 122 sets are all 1820 sets of four labels. Conjugation by U_h carries certificates for S to certificates for S+h, up to the choice of the isometries Q_{g+h}. Changing Q_g to Q_g W with W unitary rotates (x,y,z) by a rotation, which keeps all properties used below. So certificates exist for every S.

**Proof of t_proj(F) <= 249/250.** Put eta = 1/125 and K = sqrt(29/4). By Lemma 2 it is enough to exclude an orthonormal basis v_1..v_4 with labels g_1..g_4 and sum_i s_i <= eta, where s_i = ||(1-P_{V_{g_i}}) v_i||^2. Suppose there is one. Choose a set S of four labels that contains all g_i. Write v_i = p_i + q_i with p_i in V_{g_i} and q_i orthogonal to it, so ||p_i|| <= 1 and ||q_i||^2 = s_i. For Hermitian Y with ||Y|| <= K,

    | <v_i|Y|v_i> - <p_i|Y|p_i> | <= K (2 sqrt(s_i) + s_i).

By Cauchy-Schwarz sum_i sqrt(s_i) <= 2 sqrt(eta). So the four errors sum to at most R = K(4 sqrt(eta) + eta), and R + eta < 1 (checked with exact rational upper bounds, the value is below 0.993).

*Type "inconsistent".* All <p_i|Y|p_i> vanish, and sum_i <v_i|Y|v_i> = Tr Y = 1. So 1 <= R, a contradiction.

*Type "half".* Fix g in S and let n_g be the number of i with g_i = g. With Y = Y_{g,1} we have <p_i|Y|p_i> = ||p_i||^2 = 1 - s_i when g_i = g, and 0 otherwise. The sum of <v_i|Y|v_i> is 1. So |n_g - 1| <= eta + R < 1 and n_g = 1. Let i be the only index with g_i = g. Let p_i = Q_g c. There is a unit vector n in R^3 with c^dag (n.sigma) c = ||c||^2. Put Y = n_x Y_{g,x} + n_y Y_{g,y} + n_z Y_{g,z}. The Gram matrix bound gives ||Y|| <= ||Y||_F <= K. Now Tr Y = 0, <p_i|Y|p_i> = 1 - s_i, and the other <p_k|Y|p_k> vanish. So 1 - eta <= R, a contradiction.

Hence sum_i s_i > eta for every labelled basis, and Lemma 2 with d = 4 gives t_proj(F) <= 1 - eta/2 = 249/250. QED

**Why it works (hand argument for t_proj < 1 alone, not needed above).** At t = 1 every measurement N in a mixture that gives the target has N_g supported on V_g. For even a the space V_g is m' tensor C^2, and for odd a it is span{sigma_x m' tensor e_0, m' tensor e_1}, with m' one of the four vectors above. The two diagonal blocks (q = 0 and q = 1) of the N_g are multiples of the four projectors on the vectors m'. Those projectors are a basis of Herm(2) because x, y, z are nonzero, and I is half their sum. With at most four labels each vector then occurs once in each block with weight 1/2. A comparison of the off-diagonal block, where y^2 is different from z^2, shows that every N_g is half of a rank-2 projector. So N is not projective.

## 4. Dimension d >= 5

### 4.1 Simulation by d outcomes

The rows of G are unit vectors: |G_j0|^2 + |G_j1|^2 = n_j^2 (|1+eps u_j|^2 + |1-eps u_j|^2)/2 = n_j^2 (1 + eps^2 |u_j|^2) = 1. So Tr F = d/d^2 = 1/d. For fixed a put N^a_{(a,b)} = X^a Z^b G G^dag Z^(-b) X^(-a)/d for b = 0..d-1, and zero at all other labels. The matrix element (j,k) of sum_b Z^b G G^dag Z^(-b)/d is (G G^dag)_{jk} (1/d) sum_b w^(b(j-k)) = delta_{jk}. So N^a is a measurement with at most d nonzero effects. The mixture of N^0, ..., N^(d-1) with weights 1/d has at label (a,b) the effect U_g G G^dag U_g^dag/d^2 = M_g. So t_d(F) = 1.

### 4.2 The range of F in the Fourier basis

Let e_k = d^(-1/2) sum_j w^(jk) |j>, indices modulo d. Then Z e_k = e_{k+1} and X e_k = w^(-k) e_k. Let D = diag(n_j) in the computational basis. Define J on span(e_0,e_1) by

    J e_0 = 4 e_1 + e_2 + zeta e_3,      J e_1 = -(4 e_2 + e_3 + zeta e_4).

The columns of G are sqrt(d/2) D(1+eps J)e_0 and sqrt(d/2) D(1+eps J)e_1. So V = D(1+eps J) span(e_0,e_1). It is two-dimensional, because D is invertible and eps ||J|| < 1 (below).

*Norm of J.* Each column has squared norm at most 16+1+1/4 = 69/4. The inner product <J e_0|J e_1> has modulus at most 4 + |zeta| <= 9/2. So ||J||^2 <= 87/4 = 21.75 and ||J|| <= 4.67.

For g = (a,b) let E_b = span(e_b, e_{b+1}), let Pi_b be its projector and J_g = U_g J U_g^dag on E_b. If J e_i = sum_k J_{ki} e_k, then

    J_g e_{b+i} = sum_k J_{ki} w^(-a(k-i)) e_{b+k}.                                   (1)

Also V_g = D_g (1 + eps J_g) E_b with D_g = U_g D U_g^dag. Since |u_j| <= 5.5, the operator D_g has eigenvalues between 1 - 15.125 eps^2 and 1.

### 4.3 Assumption and first estimates

Let eta = (eps/100)^2. By Lemma 2 it is enough to exclude an orthonormal basis v_1..v_d with labels g_i = (a_i,b_i) and sum_i ||(1-P_{V_{g_i}}) v_i||^2 <= eta. **Assume there is one.** We use d eps^2 <= 10^(-6) and eps <= 1/(1000 sqrt 5) < 1/2236. All numerical inequalities below are checked with exact rational bounds in Claim 5.

(a) Let v = v_i and g = g_i = (a,b). Then P_{V_g} v = D_g y with y = (1+eps J_g)x for some x in E_b. We have ||y|| <= 1/(1-15.125 eps^2) <= 1 + 15.2 eps^2, and ||y - D_g y|| <= 15.2 eps^2. So

    || v - (1+eps J_g) x || <= rho,   rho = eps/100 + 15.2 eps^2 <= 0.017 eps.       (2)

Also ||x|| <= (1+15.2 eps^2)/(1-4.67 eps) <= 1.01, and

    || v - x || <= rho + 4.67 * 1.01 eps <= delta,   delta = 4.8 eps.                (3)

Write x = x_0 e_b + x_1 e_{b+1}. By (3) |x_i - <e_{b+i}|v>| <= delta.

(b) Let R_b be the span of the v_i with b_i = b, and T_b its projector. Then sum_b T_b = I. Let n = dim R_b. By (3) each of these n orthonormal vectors has <v|Pi_b|v> >= 1 - delta^2, so n(1-delta^2) <= Tr Pi_b = 2. As delta^2 < 1/3 we get n <= 2. The Frobenius norm of (1-Pi_b)T_b is at most sqrt 2 delta. So for every unit vector e orthogonal to E_b

    ||T_b e|| <= sqrt 2 delta,     <e|T_b|e> <= 2 delta^2.                            (4)

(c) Let t = <e_b|T_b|e_{b+1}>. Since sum_{b'} T_{b'} = I, t = - sum over b' different from b of <e_b|T_{b'}|e_{b+1}>. For b' = b-1 the vector e_{b+1} is orthogonal to E_{b'}. For b' = b+1 the vector e_b is orthogonal to E_{b'}. Each of these two terms is at most sqrt 2 delta by (4). For all other b' both vectors are orthogonal to E_{b'}, and the term <T_{b'} e_b|T_{b'} e_{b+1}> is at most 2 delta^2. So |t| <= tau = 2 sqrt 2 delta + 2 d delta^2.

(d) Let e be e_b or e_{b+1} and c = <e|T_b|e> = ||T_b e||^2. Expanding T_b e in the Fourier basis, c = c^2 + |t|^2 + ||(1-Pi_b)T_b e||^2. So c(1-c) <= tau^2 + 2 delta^2 and min(c,1-c) <= 2 tau^2 + 4 delta^2 <= gamma with gamma = 10^(-4).

Say that b **covers** b+i (i = 0 or 1) if <e_{b+i}|T_b|e_{b+i}> >= 1 - gamma. Otherwise this number is at most gamma.

(e) Every j is covered by b = j or by b = j-1. If not, then by (4) 1 = sum_{b'} <e_j|T_{b'}|e_j> <= 2 gamma + 2 d delta^2 < 1, a contradiction.

(f) Let A be the set of b that cover something. There is a b with b in A and b+2 in A. To see this take b' in A (nonempty by (e)). If b'+2 is in A, take b = b'. If not, then b'+2 must be covered by b'+1, so b'+1 is in A. The index b'+3 must be covered by b'+3 or by b'+2, and b'+2 is not in A, so b'+3 is in A. Take b = b'+1.

(g) Let b be in A. There are two cases.

- *Single.* b covers exactly one index b+i. Then Tr T_b <= 1 + gamma + 2 delta^2 < 2 and Tr T_b > 0, so R_b is spanned by one basis vector v, with one label. By (3), |x_i| >= sqrt(1-gamma) - delta >= 0.997 and |x_{1-i}| <= sqrt(gamma) + delta <= 0.0122.
- *Full.* b covers b and b+1. Then Tr T_b >= 2 - 2 gamma > 1, so R_b is spanned by two basis vectors v^1, v^2, with labels (a^1,b), (a^2,b) that may be equal or different. For each i, |<e_{b+i}|v^1>|^2 + |<e_{b+i}|v^2>|^2 >= 1 - gamma. So for each i we can choose one of the two vectors with |x_i| >= sqrt((1-gamma)/2) - delta >= 0.704 and |x_{1-i}| <= sqrt((1+gamma)/2) + delta <= 0.71.

(For the bound on Tr T_b, the part outside E_b is the squared Frobenius norm of (1-Pi_b)T_b, at most 2 delta^2.)

### 4.4 The overlap condition

Fix b as in (f). By the cyclic symmetry of all statements we write b' = b+2. Let v, v' be basis vectors with labels (a,b) and (a',b+2), with x in E_b and y in E_{b+2} from (2). As d >= 5, the indices b, b+1, b+2, b+3 are distinct, so <x|y> = 0. Also <v|v'> = 0. By (2) the vectors (1+eps J_g)x and (1+eps J_{g'})y have an inner product of modulus at most rho(2+rho). Expanding it,

    | <J_g x|y> + <x|J_{g'} y> | <= rho(2+rho)/eps + 21.75 * 1.01^2 * eps <= phi,   phi = 0.045.     (5)

(The program uses the sharper bound on ||x|| from (a) in place of 1.01.) Write the left side as |sum_{i,i'} conj(x_i) E_{ii'} y_{i'}| with

    E_{ii'} = <J_g e_{b+i}|e_{b+2+i'}> + <e_{b+i}|J_{g'} e_{b+2+i'}>.

**Lemma 3.** |E_00| = 1, |E_10| = 4, |E_11| = 1, and |E_01| = c with c = 1 for d = 5, c = 1/sqrt 2 for d = 6, c = 1/2 for d >= 7. For d = 5, E_00 depends only on a, E_01 = -w^(-2a'), and E_11 = -w^(2a).

Proof. By (1) the first terms are, for (i,i') = (0,0), (0,1), (1,0), (1,1),

    w^(2a),   conj(zeta) w^(3a),   -4 w^a,   -w^(2a).

The second term asks for the coefficient of e_b or e_{b+1} in J_{g'} e_{b+2} (a combination of e_{b+3}, e_{b+4}, e_{b+5}) or in J_{g'} e_{b+3} (a combination of e_{b+4}, e_{b+5}, e_{b+6}).
- d >= 7: these indices b+3..b+6 are different from b and b+1 modulo d. (b+d = b+7 or more.) So the second terms vanish.
- d = 6: only b+6 = b occurs, in J_{g'} e_{b+3}, with coefficient -zeta w^(-3a'). So E_01 = conj(zeta) w^(3a) - zeta w^(-3a'). Here w^3 = -1, so both powers are signs. The two terms have modulus 1/2 and phases -pi/4 and pi/4 up to signs, so they are orthogonal in the complex plane and |E_01|^2 = 1/4 + 1/4.
- d = 5: zeta = 0, so the combinations are e_{b+3}, e_{b+4} and e_{b+4}, e_{b+5}. Only b+5 = b occurs, in J_{g'} e_{b+3}, with coefficient -w^(-a'(3-1)). The first term of E_01 is zero. So E_01 = -w^(-2a'). QED

Claim 4 of the checker recomputes this for d = 5..40 and all a, a'.

### 4.5 Contradiction in every case

All |x_i|, |y_i| are at most 1.01. We contradict (5).

**Both b and b+2 full.** Choose v with |x_1| >= 0.704, |x_0| <= 0.71 and v' with |y_0| >= 0.704, |y_1| <= 0.71. With q = 0.71/0.704 the left side of (5) is at least |x_1||y_0|(4 - 2q - c q^2) >= 0.704^2 (4 - 2q - q^2) > 0.4 > phi.

**Both single.** Let the covered indices be b+i and b+2+i'. The main term has modulus at least 0.997^2/2. Each of the other three terms contains a factor of modulus at most 0.0122, and their coefficients sum to at most 6. So the left side is at least 0.497 - 6 * 0.0122 * 1.01 > 0.42 > phi.

**b single, b+2 full, and not (d = 5, i = 0).** Let b cover b+i. The row (E_i0, E_i1) has moduli (1,c) with c <= 1/sqrt 2, or (4,1). Choose v' with |y_0| >= 0.704 and |y_1| <= 0.71. Then |E_i0 y_0 + E_i1 y_1| >= 0.704 - 0.71/sqrt 2 > 0.2. The other row has norm at most sqrt 17, so it contributes at most 0.0122 * 1.01 * sqrt 17 < 0.051. The left side is at least 0.997 * 0.2 - 0.051 > 0.14 > phi.

**b full, b+2 single, and not (d = 5, i' = 1).** Let b+2 cover b+2+i'. The column (E_0i', E_1i') has moduli (1,4) or (c,1) with c <= 1/sqrt 2. Choose v with |x_1| >= 0.704 and |x_0| <= 0.71. The same estimate applies, since columns also have norm at most sqrt 17.

**d = 5, b single covering b, b+2 full.** Let v^1, v^2 be the two basis vectors of R_{b+2}, with labels (a'_s, b+2) and vectors y^s (s = 1, 2). The label (a,b) of v is fixed. From (5) and the bound 0.051 for the other row, |E_00 y^s_0 + E_01^s y^s_1| <= m with m <= (0.045+0.051)/0.997 < 0.097. By Lemma 3 E_00 does not depend on s and E_01^s = -w^(-2a'_s). So

    y^s_0 = theta w^(-2a'_s) y^s_1 + r_s,    |theta| = 1,  |r_s| <= m.

By (3) 1 - delta <= ||y^s|| <= 1.01, so with | |y^s_0| - |y^s_1| | <= m we get 0.65 < |y^s_1| < 0.77. Since <v^1|v^2> = 0, (3) gives |<y^1|y^2>| <= 2.01 delta. On the other hand

    <y^1|y^2> = (1 + w^(2(a'_1-a'_2))) conj(y^1_1) y^2_1 + error,   |error| <= 2 m * 0.77 + m^2.

As -1 is not a fifth root of unity, |1 + w^k| >= 2 cos(2 pi/5) > 0.618 for every integer k. So 0.618 * 0.65^2 <= 2 m * 0.77 + m^2 + 2.01 delta. The left side is above 0.26 and the right side is below 0.18, a contradiction.

**d = 5, b full, b+2 single covering b+3.** Let v^1, v^2 be the basis vectors of R_b with labels (a_s,b) and vectors x^s. The label a' is fixed. Now |conj(x^s_0) E_01 + conj(x^s_1) E_11^s| <= m with E_01 = -w^(-2a') fixed and E_11^s = -w^(2a_s). So conj(x^s_0) = -w^(2a_s+2a') conj(x^s_1) + r_s with |r_s| <= m, and <x^1|x^2> = (1 + w^(2(a_1-a_2))) conj(x^1_1) x^2_1 + error with the same bounds. The same contradiction follows.

All cases are covered, since each of b, b+2 is single or full. So the assumption of 4.3 is false. Lemma 2 gives t_proj(F) <= 1 - eta/(d-2) with eta = eps^2/10^4. QED

**Remark (origin of the seed).** For eps = 0 the rows of G are (1, w^j)/sqrt 2. As points of the Bloch sphere they lie on one circle, and then the Fourier basis is a projective measurement supported on the spaces V_g. The term eps u_j moves the rows off the circle. Three points always lie on a circle, so this mechanism is absent for d = 3.

## 5. Dimension 2

Let N, I-N be a two-outcome measurement and N = sum_i l_i |f_i><f_i|. For s in [0,1] let P^s be the projector on the f_i with l_i > s. Then N is the average of P^s over uniform s, a finite mixture. So {N, I-N} is a mixture of the projective measurements {P^s, I-P^s} with the same labels. Hence t_2 = t_proj for every seed in d = 2. (This is well known.)

## 6. Relation to earlier results

- arXiv:1609.06139, Lemma 10: for d > 3 there are d-outcome measurements with unit-trace effects that are not projective-simulable. The example is not Weyl-Heisenberg covariant, and the authors conjecture equality for covariant targets in the same paper.
- Zenodo record 10.5281/zenodo.24744541, manuscript Theorem 2: the measurement (qubit tetrahedron) tensor I_m has projective threshold at most sqrt(3)/2. For d = 2m with m odd, m >= 3, the Weyl-Heisenberg group splits into factors of dimension 2 and m. The seed (T_1 tensor I_m)/m^2, with T_1 an effect of the tetrahedron, is then covariant, has t_d = 1, and by that theorem t_proj <= sqrt(3)/2. So for d = 6, 10, 14, ... a counterexample follows from known results in a few lines, with a larger gap than ours. We did not find this remark in print. It does not cover d = 4, odd d, or d divisible by 4.
- New here: the seeds in d = 4, in every odd d >= 5 and in every d divisible by 4, one uniform construction for all d >= 5, and with it the exact list of dimensions where the conjecture holds (d <= 3).

## 7. What stays open

The exact values of t_proj for these seeds, and the largest possible gap in each dimension. The bounds above are far from sharp. Local searches suggest a deficit of about 2.5 eps^2 to 5 eps^2 for d = 5..8, and t_proj of at most about 0.972 for the d = 4 seed. These numbers are heuristic. The d = 3 equality is cited, not reproved.
E
cp notes_plan.md /dev/null; echo "00:00 proof.md written, remaining: README, summary.json, sources, log, self-check of constants quoted in 4.5" >> notes.md
````

### TOOL RESULT  2026-12-24T23:51:53

````
1278: As mentioned in the main text, we do not have a characterization of $\mathcal{P}(d,d^{2})$ that allows to decide whether a given POVM is projective-simulable or not for $d>3$. Nevertheless, we presented an SDP to check the simulation of a POVM in terms of $d$-outcome POVMs. It is worthy to mention that for every qutrit covariant POVM, the critical depolarization needed to make it projective-simulable matches the critical depolarization needed to make it 3-outcome-simulable.
 1279: We thus conjecture that for any covariant POVM, the best $d$-outcome simulators are already PMs.
  964: For dimension $d>3$, there exist $d$ output POVMs $\mathbf{M}\in\mathcal{P}(d,d)$ with effects having unit trace that are not PM-simulable.
  965: 
  966: ###### Proof.
  967: 
  968: First consider the case $d=4$ and take two qubit tetrahedron measurements
  969: 
  970: $\mathbf{T}=\left(T_{1},T_{2},T_{3},T_{4}\right)\,,\,\mathbf{T}^{\prime}=\left(T^{\prime}_{1},T^{\prime}_{2},T^{\prime}_{3},T^{\prime}_{4}\right)\,,$
  971: 
  972: (52)
````

### TOOL CALL Bash  2026-12-24T23:52:16

````
command:
cd /WORK; cat > out/src/test_random.py <<'E'
"""Independent float tests on random instances: (A) formula for the overlap matrix E from actual vectors in V_g,
(B) operators applied as explicit matrices, (C) error estimate (3) of the proof."""
import numpy as np
rng=np.random.default_rng(11); err=0; big=0
for d in range(5,14):
    w=np.exp(2j*np.pi/d); X=np.roll(np.eye(d),1,axis=0); Z=np.diag(w**np.arange(d)); z=0 if d==5 else np.exp(1j*np.pi/4)/2
    eps=1/(1000*np.sqrt(d)); j=np.arange(d); u=4*w**j+w**(2*j)+z*w**(3*j); n=(1+eps**2*abs(u)**2)**-.5
    G=np.array([[n[k]*(1+eps*u[k]),n[k]*w**k*(1-eps*u[k])] for k in range(d)])/np.sqrt(2)
    e=lambda k: w**(j*k)/np.sqrt(d)
    for _ in range(300):
        a,b,a2=rng.integers(d,size=3); U1=np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b); U2=np.linalg.matrix_power(X,a2)@np.linalg.matrix_power(Z,(b+2)%d)
        def rv():
            c=rng.normal(size=2)+1j*rng.normal(size=2); return c/np.linalg.norm(c)
        v=U1@G@rv(); v/=np.linalg.norm(v); y=U2@G@rv(); y/=np.linalg.norm(y)
        x0=[np.vdot(e(b+i),v) for i in (0,1)]; y0=[np.vdot(e(b+2+i),y) for i in (0,1)]
        c=np.conj(z)*w**(3*a)-(z*w**(-3*a2) if d==6 else 0)-(w**(-2*a2) if d==5 else 0)
        E=np.array([[w**(2*a),c],[-4*w**a,-w**(2*a)]])
        err=max(err,abs(np.vdot(v,y)/eps-np.conj(x0)@[email redacted](y0))/eps)
        big=max(big,np.linalg.norm(v-x0[0]*e(b)-x0[1]*e(b+1))/eps)
print(f"max |<v|v'>/eps - x^dag E y| / eps = {err:.2f} (should stay of order 22+16*2), max dist(v,E_b)/eps = {big:.2f} (proof: at most 4.8)")
E
/TOOLS/python3 -I out/src/test_random.py | tee out/runs/test_random.log
mv out/src/d4_dual_float.py out/src/d4_dual_explore.py; ls -la out out/src out/runs; date -u; gcc --version | head -1; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|[setup file]|list_issues\.py" out | head; grep -n ";" out/proof.md | head
````

### TOOL RESULT  2026-12-24T23:52:16

````
max |<v|v'>/eps - x^dag E y| / eps = 19.33 (should stay of order 22+16*2), max dist(v,E_b)/eps = 4.29 (proof: at most 4.8)
out:
total 100
drwxrwxr-x 4 user user  4096 Dec 24 23:51 .
drwxrwxr-x 7 user user  4096 Dec 24 23:45 ..
-rw-rw-r-- 1 user user  1110 Dec 24 23:50 check_output.txt
-rw-rw-r-- 1 user user 34632 Dec 24 23:49 d4_certificate.json
-rw-rw-r-- 1 user user  1280 Dec 24 23:40 log.md
-rw-rw-r-- 1 user user 19643 Dec 24 23:51 proof.md
drwxrwxr-x 2 user user  4096 Dec 24 23:52 runs
-rw-rw-r-- 1 user user  1411 Dec 24 23:40 sources.md
drwxrwxr-x 2 user user  4096 Dec 24 23:52 src
-rw-rw-r-- 1 user user 14440 Dec 24 23:50 verify.py

out/runs:
total 16
drwxrwxr-x 2 user user 4096 Dec 24 23:52 .
drwxrwxr-x 4 user user 4096 Dec 24 23:51 ..
-rw-rw-r-- 1 user user 2796 Dec 24 23:47 seesaw.log
-rw-rw-r-- 1 user user  123 Dec 24 23:52 test_random.log

out/src:
total 24
drwxrwxr-x 2 user user 4096 Dec 24 23:52 .
drwxrwxr-x 4 user user 4096 Dec 24 23:51 ..
-rw-rw-r-- 1 user user 1541 Dec 24 23:47 d4_dual_explore.py
-rw-rw-r-- 1 user user 3120 Dec 24 23:49 make_cert.py
-rw-rw-r-- 1 user user 2231 Dec 24 23:45 seesaw.py
-rw-rw-r-- 1 user user 1515 Dec 24 23:52 test_random.py
Thu Dec 24 23:52:16 UTC 2026
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
````

### TOOL CALL Bash  2026-12-24T23:52:32

````
command:
cd /WORK; python3 -I - <<'E'
import zipfile
z=zipfile.ZipFile('dl/prior/vora.zip')
for n in z.namelist():
    if n.endswith('manuscript.md'):
        L=z.read(n).decode().split('\n'); print(n)
        for i in list(range(92,110)): print(i+1,L[i][:700])
E
cat > out/README.md <<'E'
# The projective and d-outcome thresholds differ in every dimension d >= 4

**Question.** For a Weyl-Heisenberg covariant measurement with seed F in dimension d, must the best depolarizing threshold for projective simulation (t_proj) equal the best threshold for simulation by measurements with at most d outcomes (t_d), for every seed in every dimension?

**Answer: no.** The conjecture of arXiv:1609.06139 (Supplement, after Eq. (70)) fails in every dimension d >= 4.

- d = 4: F = P_V/8 with V = span{|0>+(1+i)|2>, |1>+(1+i)|3>} has t_4 = 1 and t_proj <= 249/250.
- d >= 5: an explicit rank-2 seed F = G G^dag/d^2 (formula in `proof.md`, Theorem 2) has t_d = 1 and t_proj <= 1 - 1/(10^10 d(d-2)).

With the published equality for d = 3 and the elementary case d = 2, the thresholds coincide for all seeds exactly when d <= 3.

## Claims

1. The d = 4 seed is a uniform mixture of 16 four-outcome measurements, so t_4 = 1. (Exact integers.)
2. For that seed t_proj <= 249/250. (Exact dual certificates in `d4_certificate.json` for all 1820 sets of four labels, plus the argument in Section 3 of the proof.)
3. For every d >= 5 the seed of Theorem 2 is a mixture of d measurements with d outcomes, so t_d = 1. (Proved, float test for d = 5..12.)
4. The first-order overlap matrix used in the exclusion has moduli [[1,c],[4,1]] with c = 1, 1/sqrt 2, 1/2 for d = 5, d = 6, d >= 7. (Proved, recomputed with exact phases for d = 5..40.)
5. All numerical inequalities of the exclusion proof hold for every d >= 5, so t_proj <= 1 - 1/(10^10 d(d-2)). (Exact fractions.)
6. Local searches over orthonormal bases with free labels never beat the proved bounds. (Float test for d = 4..8, supporting evidence only.)

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy, takes about 5 seconds, and exits 0 only if all claims pass. Its output is in `check_output.txt`. The proof is in `proof.md`. The certificate is built by `src/make_cert.py`. The checker does not rerun that computation.

`src/seesaw.py`, `src/d4_dual_explore.py` and `src/test_random.py` are exploration and test programs. Their logs are in `runs/`.

## Closest earlier results

- Lemma 10 of arXiv:1609.06139: non-projective d-outcome measurements for d > 3, not covariant.
- Zenodo 10.5281/zenodo.24744541, Theorem 2: threshold at most sqrt(3)/2 for (qubit tetrahedron) tensor I_m. For d = 2m, m odd, m >= 3, this gives a covariant counterexample in a few lines (Section 6 of the proof), with a larger gap than ours. It does not cover d = 4, odd d, or d divisible by 4.

New: d = 4, all odd d >= 5, all d divisible by 4, and one uniform construction for all d >= 5.

## What stays open

The exact projective thresholds of these seeds and the largest gap in each dimension. Our upper bounds are explicit but far from sharp. The d = 3 equality is cited from the literature.
E
cat >> out/log.md <<'E'
- 2026-12-24 23:40 UTC. Work session started. Public issue search: no issue on this problem.
- 2026-12-24 23:45 UTC. Found a construction for all d >= 5: perturb the Fourier configuration so that the rows of the seed leave a common Bloch circle. Local search confirms a gap of order eps^2 for d = 5..8 (runs/seesaw.log).
- 2026-12-24 23:47 UTC. d = 4: float exploration of dual matrices, norms small enough for a certified gap.
- 2026-12-24 23:49 UTC. Exact certificates written (122 label classes, 7 of type "half").
- 2026-12-24 23:50 UTC. Checker passes all claims. Public issue search repeated: none. Three web searches for a public counterexample: none.
- 2026-12-24 23:52 UTC. Proof written. Independent float test of the overlap formula with explicit matrices passed (runs/test_random.log).
E
cat >> out/sources.md <<'E'
- Work session, 2026-12-24: arXiv:1609.06139 Supplement (conjecture, qutrit statement, Lemma 10) read again. Three more web searches (exact claim, personal pages and Zenodo, general theorem on projections with prescribed ranges) found no public counterexample.
E
````

### TOOL RESULT  2026-12-24T23:52:32

````
0xVora-nonprojective-povm-d4-1cc66a5/paper/manuscript.md
93 3. **Exact 54D Curvature-Corrected Hessian & 40D Gauge-Fixed Slice:** On the 54D rank-1 tangent space, $Q_{\mathrm{net}} = Q_{\mathrm{POVM}} - Q_{\mathrm{PVM}} - g_0 Q_{\delta_9}$ has **14 exact zeros** (the $U(4)$ gauge orbit) and **40 strictly positive transverse eigenvalues**: $+0.10202241\;(\times 8)$, $+0.11388075\;(\times 12)$, and $+0.41453815\;(\times 20)$.
94 4. **Exact Banach Contraction Mapping (Zero Error Floor as $\varepsilon \to 0^+$):** Pure `mpmath.iv` inversion of the $160\times 160$ coordinate map ($\le 2.68 \times 10^{-14}$) and exact $142\times 142$ Jacobian ($\rho_J \le 2.85 \times 10^{-15}$, $\|J_{\mathrm{exact}}^{-1}\|_2 \le 2.93712$) yields contraction constant $\kappa_T \le 0.080082 < 0.5$, uniform PVM positivity $q_{\min} \ge 0.002314 > 0$, and strict positivity of $N(\beta^*, \alpha^*) > 0$ for all $0 < \operatorname{dist}_{U(4)}(\mathbf{E}, \mathbf{E}^*) \le 2 \times 10^{-8}$. $\square$
95 
96 *Global Counterexample & Rank-1 Blind-Spot Screening (`src/track_a_d4_blindspot_search.py`):* Across 271 diverse $d = 4$ rank-1 POVMs ($n = 5..16$, structural and random) and multi-family global searches (overlapping 3D subspaces, 4D MUBs, finite subgroups $A_4, Q_8, D_6, S_5, \mathrm{WH}_4$, Pauli2, flag-split $\mathbf{E}_{\mathrm{fSIC3}}$, and Direct-$\mathcal{P}_4$ Frank–Wolfe seesaw bypassing Eq. (3)), **zero confirmed $d = 4$ rank-1 blind spots** and **zero counterexamples below $v_4^*$** were found.
97 
98 ---
99 
100 ## 4. Infinite Blind-Spot Families of Cobucci Eq. (3) and Universal Tracial SOS Bounds (Theorem 2)
101 
102 ### Theorem 2 (Infinite Blind-Spot Families, Mixed-Rank Level-2 Gap, and Universal Unknown-Ancilla Limits)
103 
104 Let $\mathbf{E}_{\mathrm{SIC2}} = \{\frac{1}{4}(I_2 + \frac{1}{\sqrt{3}} w_k)\}_{k=1}^4$ and $\mathbf{E}_{\mathrm{Trine2}} = \{\frac{1}{3}(I_2 + \vec{n}_k \cdot \vec{\sigma})\}_{k=0}^2$.
105 1. **Universal One-Line Tracial SOS for $\mathbf{E}_{\mathrm{SIC2}} \otimes I_m$ ($d = 2m$, all $m \ge 1$):** For any 4-outcome PVM $\{P_k\}$ on $\mathbb{C}^2 \otimes \mathbb{C}^m$ with commuting involutions $A_1 = P_1+P_2-P_3-P_4$, $A_2 = P_1-P_2+P_3-P_4$, $A_3 = P_1-P_2-P_3+P_4$, the single Hermitian operator $K := X_m - A_1 + \frac{1+i}{2}Y_m A_3 + \frac{1-i}{2}A_3 Y_m$ satisfies identically
106    $$0 \le \operatorname{Tr}(K^2) = 6m - 2\sum_{k=1}^4 \operatorname{Tr}\big((w_k \otimes I_m) P_k\big) \implies v^*\!\left(\mathbf{E}_{\mathrm{SIC2}} \otimes I_m\right) \le \frac{\sqrt{3}}{2} \qquad \forall\, m \ge 1.$$
107 2. **Exact $d = 4r$ Blind-Spot Family and Mixed-Rank Level-2 Residual Gap:** For every even $m = 2r \ge 2$ ($d = 4r \ge 4$), the 4-PVM entangled construction (concurrence $C = 1/2$) saturates $v^*(\mathbf{E}_{\mathrm{SIC2}} \otimes I_{2r}) = \frac{\sqrt{3}}{2} < 1 = v_{\mathrm{SDP}}(\mathbf{E}_{\mathrm{SIC2}} \otimes I_{2r})$ (exact gap $1 - \sqrt{3}/2 \approx 0.133975$). For odd $m = 2r+1$, $\frac{2r(\sqrt{3}/2)+\sqrt{2/3}}{2r+1} \le v^*(\mathbf{E}_{\mathrm{SIC2}} \otimes I_{2r+1}) \le \frac{\sqrt{3}}{2}$. In $d = 4$, the two-copy witness $Q_k = [2P_{\mathrm{sym}}^A - (w_k\otimes I_2 + I_2\otimes w_k)] \otimes P_{\mathrm{asym}}^B$ and Level-2 Moment-SDP close the $\mathbf{E}_{\mathrm{SIC2}}
108 3. **Universal Zero-Ancilla-Advantage Theorem and $d = 6r$ 3-Outcome Blind Spots for $\mathbf{E}_{\mathrm{Trine2}} \otimes I_m$:** For every $m \ge 1$, the 3-operator tracial SOS $3\operatorname{Tr}(A_1^\dagger A_1) + \operatorname{Tr}(A_2^\dagger A_2) + 8\operatorname{Tr}(A_3^\dagger A_3) = 576m - 192\sqrt{3}\sum_{k=0}^2 \operatorname{Tr}((\vec{n}_k\cdot\vec{\sigma} \otimes I_m)P_k) \ge 0$ proves $v^*(\mathbf{E}_{\mathrm{Trine2}} \otimes I_m) = \frac{\sqrt{3}}{2}$ identically, while for every $m = 3r$ ($d = 6r \ge 6$), $\operatorname{Tr}(E_k) = 2r \in \mathbb{Z}$ gives $v_{\mathrm{SDP}} = 1$ even for a **3-outcome** POVM.
109 
110 *Verification:* `proofs/prove_ancilla_and_directsum.py`, `src/verify_sic2_tensor_theorem
[... 43 more characters cut ...]
````

### TOOL CALL Bash  2026-12-24T23:52:48

````
command:
cd /WORK; python3 -I - <<'E'
import json
r={[setup field],"claim":"negative result",
"title":"No: projective and d-outcome thresholds differ for explicit covariant seeds in every dimension d >= 4",
"open_part":"The whole question: whether the projective and the d-outcome depolarizing thresholds coincide for every Weyl-Heisenberg covariant seed in every dimension. The answer is no, and the conjecture fails in every dimension d >= 4.",
"builds_on":"None",
"result":"The conjecture of arXiv:1609.06139 (Supplement, after Eq. (70)) is false in every dimension $d \\ge 4$. In $d=4$ take $F=P_V/8$, where $P_V$ projects onto the span of $|0>+(1+i)|2>$ and $|1>+(1+i)|3>$. The covariant measurement with this seed is a uniform mixture of 16 four-outcome measurements, so its 4-outcome threshold is 1. Exact rational dual certificates for all 1820 sets of four labels show that its projective threshold is at most $249/250$. For every $d \\ge 5$ an explicit rank-2 seed $F=GG^\\dagger/d^2$, a small perturbation of a Fourier-basis configuration, has d-outcome threshold 1 and projective threshold at most $1-1/(10^{10}d(d-2))$. This is proved in full by one argument for all $d \\ge 5$. Together with the published equality for $d=3$ and the elementary case $d=2$, the two thresholds coincide for all seeds exactly when $d \\le 3$. The upper bounds on the projective threshold are explicit but far from sharp.",
"checker_note":"verify.py checks the d = 4 simulation and the certificates in exact integers and fractions, the overlap matrix for d = 5 to 40 with exact phases, and all constants of the general proof with rational bounds. Float tests and negative controls are included, and the argument for general d is written in proof.md.",
"sources":[
"Oszmaniec, Guerini, Wittek, Acin, Simulating positive-operator-valued measures with projective measurements, arXiv:1609.06139, https://arxiv.org/abs/1609.06139, the conjecture and the qutrit equality (Supplement after Eq. (70)), Fact 1, Lemma 10",
"arXiv:2508.03652, Maximally non-projective measurements are not always symmetric informationally complete, https://arxiv.org/abs/2508.03652, simulation criterion and d = 4 context",
"arXiv:2511.04446, https://arxiv.org/abs/2511.04446, abstract and passages on Weyl-Heisenberg symmetry, no result on the conjecture",
"arXiv:2606.06204, https://arxiv.org/abs/2606.06204, abstract only, no result on the conjecture",
"Zenodo record 24744541, https://zenodo.org/records/24744541, manuscript Theorem 2: threshold of (qubit tetrahedron) tensor I_m at most sqrt(3)/2",
"Author preprint oqp_n22, https://raw.githubusercontent.com/vexpaer/oqp-n22/ec300aba62df73e38473a322d4fecf29f37042b9/paper/oqp_n22_paper.pdf, abstract and word search, qutrit covariant minimum"],
"software":"Python 3.12.9, numpy 2.3.4 (checker), numpy 2.5.5 (exploration)",
"notes":[
"Method: in d = 4 exact dual matrices exclude every labelled orthonormal basis. In d >= 5 the seed's unit rows are moved off a common Bloch circle, and a quantitative first-order argument excludes every labelled orthonormal basis.",
"Hypotheses: the setting of the problem, with no extra assumption. For d >= 5 the seed has a parameter eps with 0 < eps <= 1/(1000 sqrt d).",
"Closest earlier results: Lemma 10 of arXiv:1609.06139 (non-projective d-outcome measurements for d > 3, not covariant) and Theorem 2 of Zenodo 24744541 (tetrahedron tensor I_m).",
"For d = 2m with m odd, m >= 3, the Zenodo theorem and the splitting of the Weyl-Heisenberg group give a covariant counterexample in a few lines, with a larger gap. We did not find this in print. New beyond it: d = 4, all odd d >= 5, all d divisible by 4, and one uniform construction.",
"Open: exact projective thresholds of these seeds and the largest gap in each dimension. The d = 3 equality is cited from arXiv:1609.06139, not reproved."],
[setup field]}
assert len(r["title"])<=110 and not any(";" in str(v) for v in r.values())
json.dump(r,open('out/summary.json','w'),indent=1)
E
grep -n -i "author\|^title\|Oszmaniec" <(python3 -I /TOOLS/read_paper.py 1609.06139 | head -15) | cut -c1-300
cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; tail -1 check_output.txt; cd ..; python3 -I /TOOLS/list_issues.py PC-9504 | head -5
echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Deliverables final. Checker exit code 0. Last public issue search: no issue on this problem." >> out/log.md
grep -nE ";" out/README.md out/proof.md out/log.md out/sources.md | head; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|/lvm|user" out | head; rm -rf out/src/__pycache__; du -sh out; echo "ALL DONE, deliverables final" >> notes.md
````

### TOOL RESULT  2026-12-24T23:52:54

````
exit 0
ALL CLAIMS PASS
0 issue(s) name PC-9504
128K	out
````

## ASSISTANT  2026-12-24T23:52:56

Done.

## USER  2026-12-25T02:21:00

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T02:21:06

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 16000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-9504 | head -5
````

### TOOL RESULT  2026-12-25T02:21:07

````
Fri Dec 25 02:21:07 UTC 2026
.:
total 116
drwxrwxr-x   7 user user  4096 Dec 25 02:21 .
drwxrwxr-x 483 user user 20480 Dec 25 02:20 ..
-rw-rw-r--   1 user user  6435 Dec 24 23:10 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 24 23:37 dl
drwxrwxr-x   2 user user  4096 Dec 24 22:18 input
-rw-rw-r--   1 user user  1519 Dec 24 23:52 notes.md
drwxrwxr-x   4 user user  4096 Dec 24 23:52 out
-rw-rw-r--   1 user user  4487 Dec 24 23:10 notes_plan.md
-rw-rw-r--   1 user user  5871 Dec 24 23:40 notes_literature.md
drwxrwxr-x   3 user user  4096 Dec 24 23:08 probe
-rw-rw-r--   1 user user  8109 Dec 25 02:21 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 24 23:39 runs

out:
total 108
drwxrwxr-x 4 user user  4096 Dec 24 23:52 .
drwxrwxr-x 7 user user  4096 Dec 25 02:21 ..
-rw-rw-r-- 1 user user  2849 Dec 24 23:52 README.md
-rw-rw-r-- 1 user user  1110 Dec 24 23:52 check_output.txt
-rw-rw-r-- 1 user user 34632 Dec 24 23:49 d4_certificate.json
-rw-rw-r-- 1 user user  2195 Dec 24 23:52 log.md
-rw-rw-r-- 1 user user 19643 Dec 24 23:51 proof.md
-rw-rw-r-- 1 user user  3885 Dec 24 23:52 summary.json
drwxrwxr-x 2 user user  4096 Dec 24 23:52 runs
-rw-rw-r-- 1 user user  1672 Dec 24 23:52 sources.md
drwxrwxr-x 2 user user  4096 Dec 24 23:52 src
-rw-rw-r-- 1 user user 14440 Dec 24 23:50 verify.py
  52 1442 8109 notes_review.md
[setup line removed]
Closest earlier result: No public counterexample found. Closest are Lemma 10 of arXiv:1609.06139 (non-covariant d-outcome POVMs that are not projective-simulable, d > 3) and Theorem 2 of the manuscript in Zenodo 10.5281/zenodo.24744541 (tetrahedron tensor I_m has threshold at most sqrt(3)/2), which with the splitting of the Weyl-Heisenberg group gives a covariant counterexample only for d = 2m, m odd, m >= 3.
[setup line removed]

# Review report, PC-9504

## Does it settle the whole question?

The question has one part: "Must the two thresholds coincide for every seed in every dimension?"

- Status: settled, answer no. Theorem 1 (d = 4, seed P_V/8, t_4 = 1, t_proj <= 249/250) is enough alone. Theorem 2 adds every d >= 5.
- Nothing was narrowed. Same operators X and Z, same seed condition (F >= 0, Tr F = 1/d), same noise map tM + (1-t)Tr(M)I/d, same two simulator classes with target labels and zeros for unused labels. No added hypothesis. The seeds have rank 2, which the question allows.
- The claim type "negative result" (a full answer by counterexample) is right.

## What I checked and how

1. Statement. Compared Section 0 of the proof with the problem entry word by word. Same model and conventions. The conjecture quote matches arXiv:1609.06139 (Supplement, sentence after Eq. (70)).

2. Proof, read line by line.
   - Lemma 2 (witness w(N) = sum_g Tr(N_g P_{V_g})): target value d, noise value 2, projective value below d - eta. Correct. It needs only that F has range V of dimension 2, which holds for both seeds.
   - d = 4, Section 3: the two certificate types and the error term K(2 sqrt(s) + s) are correct. The case of repeated labels is covered by the count n_g = 1.
   - d >= 5, Sections 4.1 to 4.5: I rederived formula (1), the Fourier form of the columns of G, estimates (2) to (5), steps (b) to (g), Lemma 3 for d = 5, d = 6 and d >= 7, and each of the six cases of 4.5. I found no gap. Every index coincid
[... 6150 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:20

````
command:
cd /WORK; grep -nE "d <= 3|d = 3|d=3|exact list|qutrit|0\.056|0\.972|2\.5|squared moduli|\[4,1\]|\[16,1\]|24744541|smallest" out/README.md out/proof.md out/sources.md out/summary.json out/verify.py out/log.md | cut -c1-420; grep -n "ok6\|res.append" out/verify.py | cut -c1-200
````

### TOOL RESULT  2026-12-25T02:21:20

````
out/README.md:10:With the published equality for d = 3 and the elementary case d = 2, the thresholds coincide for all seeds exactly when d <= 3.
out/README.md:17:4. The first-order overlap matrix used in the exclusion has moduli [[1,c],[4,1]] with c = 1, 1/sqrt 2, 1/2 for d = 5, d = 6, d >= 7. (Proved, recomputed with exact phases for d = 5..40.)
out/README.md:30:- Zenodo 10.5281/zenodo.24744541, Theorem 2: threshold at most sqrt(3)/2 for (qubit tetrahedron) tensor I_m. For d = 2m, m odd, m >= 3, this gives a covariant counterexample in a few lines (Section 6 of the proof), with a larger gap than ours. It does not cover d = 4, odd d, or d divisible by 4.
out/README.md:36:The exact projective thresholds of these seeds and the largest gap in each dimension. Our upper bounds are explicit but far from sharp. The d = 3 equality is cited from the literature.
out/proof.md:23:**Corollary 3.** The conjecture fails in every dimension d >= 4. In d = 3 the two thresholds coincide for every seed (stated in arXiv:1609.06139, Supplement, after Eq. (70), not reproved here). In d = 2 they coincide for every seed (Section 5). So the thresholds coincide for all seeds exactly when d <= 3.
out/proof.md:180:**Remark (origin of the seed).** For eps = 0 the rows of G are (1, w^j)/sqrt 2. As points of the Bloch sphere they lie on one circle, and then the Fourier basis is a projective measurement supported on the spaces V_g. The term eps u_j moves the rows off the circle. Three points always lie on a circle, so this mechanism is absent for d = 3.
out/proof.md:189:- Zenodo record 10.5281/zenodo.24744541, manuscript Theorem 2: the measurement (qubit tetrahedron) tensor I_m has projective threshold at most sqrt(3)/2. For d = 2m with m odd, m >= 3, the Weyl-Heisenberg group splits into factors of dimension 2 and m. The seed (T_1 tensor I_m)/m^2, with T_1 an effect of the tetrahedron, is then covariant, has t_d = 1, and by that theorem t_proj <= sqrt(3)/2. So for 
out/proof.md:190:- New here: the seeds in d = 4, in every odd d >= 5 and in every d divisible by 4, one uniform construction for all d >= 5, and with it the exact list of dimensions where the conjecture holds (d <= 3).
out/proof.md:194:The exact values of t_proj for these seeds, and the largest possible gap in each dimension. The bounds above are far from sharp. Local searches suggest a deficit of about 2.5 eps^2 to 5 eps^2 for d = 5..8, and t_proj of at most about 0.972 for the d = 4 seed. These numbers are heuristic. The d = 3 equality is cited, not reproved.
out/sources.md:2:- https://arxiv.org/abs/1609.06139 : Fact 1, Lemma 10, Lemmas 11-12 (headings), Supplement after Eq. (70). Source of the conjecture and of the qutrit equality.
out/sources.md:8:- https://zenodo.org/records/24744541 : manuscript, Theorem 2 (threshold of tetrahedron (x) I_m at most sqrt(3)/2) and the d = 4 rank-1 numerical search.
out/sources.md:13:- Work session, 2026-12-24: arXiv:1609.06139 Supplement (conjecture, qutrit statement, Lemma 10) read again. Three more web searches (exact claim, personal pages and Zenodo, general theorem on projections with prescribed ranges) found no public counterexample.
out/summary.json:7: "result": "The conjecture of arXiv:1609.06139 (Supplement, after Eq. (70)) is false in every dimension $d \\ge 4$. In $d=4$ take $F=P_V/8$, where $P_V$ projects onto the span of $|0>+(1+i)|2>$ and $|1>+(1+i)|3>$. The covariant measurement with this seed is a uniform mixture of 16 four-outcome measurements, so its 4-outcome threshold is 1. Exact rational dual certificates for all 1820 sets of four l
out/summary.json:10:  "Oszmaniec, Guerini, Wittek, Acin, Simulating positive-operator-valued measures with projective measurements, arXiv:1609.06139, https://arxiv.org/abs/1609.06139, the conjecture and the qutrit equality (Supplement after Eq. (70)), Fact 1, Lemma 10",
out/summary.json:14:  "Zenodo record 24744541, https://zenodo.org/records/24744541, manuscript Theorem 2: threshold of (qubit tetrahedron) tensor I
[... 1768 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T02:21:22

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 1609.06139 --lines 1246-1249 | cut -c1-600; python3 -I /TOOLS/read_paper.py 1609.06139 --lines 226-226 | cut -c1-500; python3 -I -c "
import zipfile
z=zipfile.ZipFile('dl/prior/vora.zip');print([n for n in z.namelist() if n.endswith('manuscript.md')]);t=z.read('0xVora-nonprojective-povm-d4-1cc66a5/paper/manuscript.md').decode();print(t[:500])"; grep -o '"version": *"[^"]*"' dl/prior/z24744541.json | head -3
````

### TOOL RESULT  2026-12-25T02:21:22

````
1246: Setting $\{\vec{w}_{i}\}_{i=1}^{N^{\prime}}$ to be the vertices of “regular half-polygon” of 100 sides and the remaining $\vec{v}_{i}$ to be the vertices of the Archimedean solid called truncated icosahedron (together with its dual), we obtain a polytope $\Delta$ with $\approx 850,000$ extremal points and $t_{\Delta}=0.8152$, quite close to $t(\mathbf{M}^{\mathrm{tetra}})=\sqrt{2/3}\approx 0.8165$.
 1247: 
 1248: #### Potytopes approximating covariant measurements for qutrits
 1249: 
  226: In Supplemental Material we present the results of exploratory studies of application of quasi POVMs for PM-simulability for qutrit POVMs that are covariant with respect to $\mathbb{Z}_{3}\times\mathbb{Z}_{3}$ group [ 2 ] . We expect that quasi-POVMs can be applied in other problems, such as construction of local hidden-variable models for general quantum states [ 15 , 16 ] or the problem of joint measurability [ 33 , 34 ] .
['0xVora-nonprojective-povm-d4-1cc66a5/paper/manuscript.md']
# Global and Unrestricted Local Optimality of Flagged SIC-POVMs, Exact All-Dimension Phase Transitions, Collinearity Barriers, and Universal Projective Simulability Bounds

**Author:** 0xVora (Independent Researcher)  
**Date:** December 2026

## Abstract

We investigate the projective simulability of generalized quantum measurements (POVMs) in dimensions $d \ge 3$, motivated by Open Quantum Problems N22 and the discovery by Cobucci *et al.* [*Phys. Rev. Lett.* **136**, 060201 (2026)] that flagg
"version": "v1.1.0"
````

### TOOL CALL Bash  2026-12-25T02:21:46

````
command:
cd /WORK; cat > /tmp/fix_pc9504.py <<'E'
import json,sys
o=sys.argv[1]+'/'
def sub(f,prs):
    s=open(o+f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,a[:60],s.count(a)); s=s.replace(a,b)
    open(o+f,'w').write(s)
D3="arXiv:1609.06139 reports equality of the two thresholds for every qutrit covariant measurement in one sentence, without proof, in a part of the Supplement on exploratory numerical studies"
sub('README.md',[
("- d = 4: F = P_V/8","The two main results are the exact d = 4 seed and one uniform proof for all d >= 5.\n\n- d = 4: F = P_V/8"),
("With the published equality for d = 3 and the elementary case d = 2, the thresholds coincide for all seeds exactly when d <= 3.",
 "Lower dimensions: d = 2 is elementary (the thresholds coincide). For d = 3, "+D3+". We do not prove or check it, and nothing above depends on it. If it holds, d = 4 is the smallest dimension where the conjecture fails."),
("The first-order overlap matrix used in the exclusion has moduli [[1,c],[4,1]]","The entries of the first-order overlap matrix used in the exclusion have moduli [[1,c],[4,1]]"),
("Zenodo 10.5281/zenodo.24744541, Theorem 2: threshold","Zenodo 10.5281/zenodo.24744541, release v1.1.0, file `paper/manuscript.md`, Theorem 2, part 1 (lines 102 to 107, an unreviewed manuscript): threshold"),
("The d = 3 equality is cited from the literature.","A proof of the reported equality in d = 3 is also open as far as we know."),
])
sub('proof.md',[
("In d = 3 the two thresholds coincide for every seed (stated in arXiv:1609.06139, Supplement, after Eq. (70), not reproved here). In d = 2 they coincide for every seed (Section 5). So the thresholds coincide for all seeds exactly when d <= 3.",
 "In d = 2 the two thresholds coincide for every seed (Section 5).\n\n**Status of d = 3.** "+D3+" (after Eq. (70): \"It is worthy to mention that for every qutrit covariant POVM, the critical depolarization needed to make it projective-simulable matches the critical depolarization needed to make it 3-outcome-simulable.\"). We neither prove nor check this, and no result here uses it. If it holds, d = 4 is the smallest dimension where the conjecture fails."),
("- Zenodo record 10.5281/zenodo.24744541, manuscript Theorem 2: the measurement","- Zenodo record 10.5281/zenodo.24744541, release v1.1.0, file `paper/manuscript.md`, Theorem 2, part 1 (lines 102 to 107): the measurement"),
("- New here: the seeds in d = 4, in every odd d >= 5 and in every d divisible by 4, one uniform construction for all d >= 5, and with it the exact list of dimensions where the conjecture holds (d <= 3).",
 "  This manuscript is unreviewed work by one author. We use it only to describe prior art, not in any proof here.\n- New here: the seeds in d = 4, in every odd d >= 5 and in every d divisible by 4, and one uniform construction and proof for all d >= 5."),
("a deficit of about 2.5 eps^2 to 5 eps^2 for d = 5..8, and t_proj of at most about 0.972 for the d = 4 seed. These numbers are heuristic. The d = 3 equality is cited, not reproved.",
 "a smallest deficit of about 2.54, 3.79, 4.42 and 5.05 times eps^2 for d = 5, 6, 7, 8 (at eps = 1/(1000 sqrt d)), and about 0.0564 for the d = 4 seed, which would mean t_proj of about 0.972. These are the smallest values found in a search, rounded up. They are heuristic. A proof of the reported equality in d = 3 is also open as far as we know."),
])
sub('sources.md',[
("Source of the conjecture and of the qutrit equality.","Source of the conjecture. The qutrit equality is one sentence there, without proof, in a part on exploratory numerical studies."),
("- https://zenodo.org/records/24744541 : manuscript, Theorem 2 (threshold of tetrahedron (x) I_m at most sqrt(3)/2) and the d = 4 rank-1 numerical search.",
 "- https://zenodo.org/records/24744541 : release v1.1.0, file `paper/manuscript.md` in the archive (the record page does not show the theorem). Theorem 2, part 1, lines 102 to 107 (threshold of tetrahedron (x) I_m at most sqrt(3)/2), and line 96 (the d = 4 rank-1 numerical search). Unreviewed work by one author, used only to describe prior art."),
])
sub('verify.py',[
("overlap matrix has squared moduli [[1,c],[16,1]] with c = 1 (d=5), 1/2 (d=6), 1/4 (d>=7), d=5 phases as stated","overlap matrix has moduli [[1,c],[4,1]] with c = 1 (d=5), 1/sqrt 2 (d=6), 1/2 (d>=7) (squares compared exactly), d=5 phases as stated"),
("def best(G, d, eps, starts):","up = lambda x, k: np.ceil(x*10**k)/10**k                                   # search minima are printed rounded up\ndef best(G, d, eps, starts):"),
("{m/eps**2:.2f} eps^2","{up(m/eps**2, 2):.2f} eps^2"),
("(smallest found \"+","(smallest found, rounded up: \"+"),
("and {m4:.4f} for d=4","and {up(m4, 4):.4f} for d=4"),
])
r=json.load(open(o+'summary.json'))
s=r["result"]; a="Together with the published equality for $d=3$ and the elementary case $d=2$, the two thresholds coincide for all seeds exactly when $d \\le 3$."
assert s.count(a)==1
r["result"]=s.replace(a,"For $d=2$ the thresholds coincide by an elementary argument, and for $d=3$ the source reports equality in one sentence without proof, which is not used here.")
S=r["sources"]; assert "the conjecture and the qutrit equality" in S[0] and "24744541" in S[4]
S[0]=S[0].replace("the conjecture and the qutrit equality (Supplement after Eq. (70))","the conjecture and the qutrit equality reported without proof (Supplement after Eq. (70))")
S[4]="Zenodo record 24744541, release v1.1.0, https://zenodo.org/records/24744541, file paper/manuscript.md, Theorem 2, part 1 (lines 102 to 107): threshold of (qubit tetrahedron) tensor I_m at most sqrt(3)/2, unreviewed, used only to describe prior art"
N=r["notes"]
assert "Theorem 2 of Zenodo 24744541" in N[2] and N[4].startswith("Open")
N[2]=N[2].replace("Theorem 2 of Zenodo 24744541","Theorem 2, part 1, of the unreviewed manuscript in Zenodo 24744541")
N[4]="Open: exact projective thresholds of these seeds and the largest gap in each dimension. For d = 3 arXiv:1609.06139 reports equality without proof, in a part on exploratory numerical studies. It is neither proved nor used here. If it holds, d = 4 is the smallest failing dimension."
assert not any(";" in str(v) for v in r.values())
json.dump(r,open(o+'summary.json','w'),indent=1)
E
python3 -I /tmp/fix_pc9504.py out && rm /tmp/fix_pc9504.py
cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt; cd ..
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M') UTC. Revision after a review report. No change to the seeds, the proofs or the certificates. The d = 3 equality is now described as reported without proof in the source, and the statement "exactly when d <= 3" is removed. Search minima are rounded up. The Zenodo theorem has an exact locator. The checker and the README both use moduli. Checker rerun, exit code 0. Public issue search: no issue on this problem.
E
grep -rnE "exactly when|exact list|squared moduli|published equality|0\.0563" out --include=*.md --include=*.json --include=*.txt --include=*.py; grep -nE ";" out/*.md | head; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|/lvm|user" out | head; python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']));print(r['result'])"; echo "02:2x 12-25 revision after review report done" >> notes.md
````

### TOOL RESULT  2026-12-25T02:21:51

````
exit 0
CLAIM 1: PASS  d=4 seed P_V/8 has trace 1/4 and equals a mixture of 16 four-outcome measurements, so t_4 = 1 (control: another label set fails)
CLAIM 2: PASS  d=4: 122 exact dual certificates cover all 1820 label sets, error sum 0.9929 < 1, so t_proj <= 249/250 (controls: altered certificate fails, non-unique classes 0 for the seed and 4 for the control vector)
CLAIM 3: PASS  d=5..12: the seed is a mixture of d measurements with d outcomes each, so t_d = 1 (float error 1.4e-15, control with a longer row 0.21)
CLAIM 4: PASS  d=5..40, all a, a': overlap matrix has moduli [[1,c],[4,1]] with c = 1 (d=5), 1/sqrt 2 (d=6), 1/2 (d>=7) (squares compared exactly), d=5 phases as stated
CLAIM 5: PASS  all inequalities of the d>=5 proof hold for eps = 1/(1000 sqrt d), eta = 1/(10^10 d), so t_proj <= 1 - 1/(10^10 d(d-2)) (control: eps = 1/(10 sqrt d) does not close)
CLAIM 6: PASS  local searches over orthonormal bases never get below the proved deficits (smallest found, rounded up: d=5: 2.54 eps^2, d=6: 3.79 eps^2, d=7: 4.42 eps^2, d=8: 5.05 eps^2, and 0.0564 for d=4, proved 0.008), control seed without perturbation reaches 0
ALL CLAIMS PASS
out/log.md:17:- 2026-12-25 02:21 UTC. Revision after a review report. No change to the seeds, the proofs or the certificates. The d = 3 equality is now described as reported without proof in the source, and the statement "exactly when d <= 3" is removed. Search minima are rounded up. The Zenodo theorem has an exact locator. The checker and the README both use moduli. Checker rerun, exit code 0. Public issue search: no issue on this problem.
[setup value] negative result 101
The conjecture of arXiv:1609.06139 (Supplement, after Eq. (70)) is false in every dimension $d \ge 4$. In $d=4$ take $F=P_V/8$, where $P_V$ projects onto the span of $|0>+(1+i)|2>$ and $|1>+(1+i)|3>$. The covariant measurement with this seed is a uniform mixture of 16 four-outcome measurements, so its 4-outcome threshold is 1. Exact rational dual certificates for all 1820 sets of four labels show that its projective threshold is at most $249/250$. For every $d \ge 5$ an explicit rank-2 seed $F=GG^\dagger/d^2$, a small perturbation of a Fourier-basis configuration, has d-outcome threshold 1 and projective threshold at most $1-1/(10^{10}d(d-2))$. This is proved in full by one argument for all $d \ge 5$. For $d=2$ the thresholds coincide by an elementary argument, and for $d=3$ the source reports equality in one sentence without proof, which is not used here. The upper bounds on the projective threshold are explicit but far from sharp.
````

## ASSISTANT  2026-12-25T02:21:57

All five problems in `notes_review.md` are fixed. The checker was rerun with exit code 0, and all six claims pass. The seeds, proofs and certificates did not change.

1. **d = 3 wording:** The statements "exactly when d <= 3" and "exact list of dimensions" are gone. The deliverables now say the source reports the qutrit equality in one sentence without proof, in a part on exploratory numerical studies, and that nothing here uses it. Calling d = 4 the smallest failing dimension is now conditional on that equality.
2. **Search minima:** These are now rounded up in the checker output and the proof (0.0564 for d = 4, and 2.54, 3.79, 4.42 and 5.05 times eps² for d = 5 to 8).
3. **Zenodo source:** It now has an exact locator (release v1.1.0, `paper/manuscript.md`, Theorem 2, part 1, lines 102 to 107). It is marked as unreviewed and used only to describe prior art.
4. **Overlap matrix:** The checker and the README now both state moduli [[1,c],[4,1]].
5. **Headline:** The README now leads with the exact d = 4 seed and the uniform proof for all d >= 5. The short corollary for d = 6, 10, 14, ... is still disclosed.

`summary.json`, `sources.md` and `log.md` are updated to match. The public issue search still shows no issue on this problem.

Done.
