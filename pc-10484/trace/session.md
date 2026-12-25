# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-10484. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T08:10:47 to 2026-12-25T12:22:52.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T08:10:47

[Instruction text removed. It starts the work on PC-10484 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T08:10:50

````
command:
cd /WORK; date -u; ls -la . input out; wc notes_plan.md notes_statement.md notes_literature.md notes.md; python3 -I /TOOLS/list_issues.py PC-10484 | head -40; cat notes_plan.md

description:
Start session: list files, public issues, plan
````

### TOOL RESULT  2026-12-25T08:10:50

````
Fri Dec 25 08:10:50 UTC 2026
.:
total 140
drwxrwxr-x   7 user user  4096 Dec 25 08:10 .
drwxrwxr-x 532 user user 20480 Dec 25 08:10 ..
drwxrwxr-x   2 user user  4096 Dec 25 07:40 __pycache__
-rw-rw-r--   1 user user  3604 Dec 25 07:44 notes_statement.md
-rw-rw-r--   1 user user  2977 Dec 25 07:40 cert.cpp
drwxrwxr-x   5 user user  4096 Dec 25 07:59 dl
-rw-rw-r--   1 user user  1385 Dec 25 07:41 exact.py
-rw-rw-r--   1 user user   357 Dec 25 07:44 gend.py
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
-rw-rw-r--   1 user user  1437 Dec 25 07:41 local.py
drwxrwxr-x   2 user user  4096 Dec 25 07:43 out
-rw-rw-r--   1 user user  1676 Dec 25 07:44 pdfraw.py
-rw-rw-r--   1 user user   536 Dec 25 07:43 pdft.py
-rw-rw-r--   1 user user  3288 Dec 25 07:44 notes_plan.md
-rw-rw-r--   1 user user  5413 Dec 25 08:00 notes_literature.md
-rw-rw-r--   1 user user  2103 Dec 25 07:38 probe.py
-rw-rw-r--   1 user user   331 Dec 25 07:44 repo_state.py
-rw-rw-r--   1 user user   276 Dec 25 07:40 round.py
drwxrwxr-x   2 user user  4096 Dec 25 08:00 runs
-rw-rw-r--   1 user user  2628 Dec 25 07:40 sym.py
-rw-rw-r--   1 user user  1435 Dec 25 07:39 verify.py
-rw-rw-r--   1 user user  1405 Dec 25 07:42 verify_cex.py

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Dec 25 08:10 ..
-rw-rw-r-- 1 user user    2 Dec 25 02:57 accepted_results.json
-rw-rw-r-- 1 user user 2430 Dec 25 02:57 problem.json
-rw-rw-r-- 1 user user  102 Dec 25 02:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 02:57 related_issues.json

out:
total 20
drwxrwxr-x 2 user user 4096 Dec 25 07:43 .
drwxrwxr-x 7 user user 4096 Dec 25 08:10 ..
-rw-rw-r-- 1 user user 1875 Dec 25 08:00 log.md
-rw-rw-r-- 1 user user 4104 Dec 25 08:00 sources.md
   47   526  3288 notes_plan.md
   41   575  3604 notes_statement.md
   41   902  5413 notes_literature.md
wc: notes.md: No such file or directory
  129  2003 12305 total
0 issue(s) name PC-10484
[setup line removed]

## Main target
Theorem. The answer is no. The four-qutrit state ψ = (1/√12) Σ (δ_ac δ_bd − δ_ad δ_bc) |a,b,c,d⟩ has G(ψ) = 11/12 > 8/9.

## What counts as settled
One normalized state in (ℂ³)⊗⁴ with a proof that every squared product overlap is below 1/9. The state above has exact maximum 1/12. The proof is complete (see Routes).

## Routes
Route A (chosen, no open step):
1. Norm. The 12 nonzero entries are ±1, so the norm of ψ is 1. Routine.
2. For product vectors the amplitude with x = conjugated factors is (1/√12)[(a·c)(b·d) − (a·d)(b·c)] = (1/√12)(a×b)·(c×d), bilinear dot product. Known (Binet-Cauchy identity).
3. |(a×b)·(c×d)| ≤ |a×b||c×d| ≤ |a||b||c||d| = 1. Known (Cauchy-Schwarz, and Lagrange: |a×b|² = |a|²|b|² − |⟨a,b⟩|²).
4. Equality at |0,1,0,1⟩. So the maximum is exactly 1/12 and G = 11/12. Routine.

Route B (fallback, not needed): exact grid certificate for a numerically found state. My first try failed because some grid pairs exceeded the threshold.

Route C (not possible now): a proof of G ≤ 8/9. The statement is false.

Extension, same proof: for every d ≥ 2 the state with norm² 2d(d−1) has G = 1 − 1/(2d(d−1)). This exceeds 1 − 1/d² for every d ≥ 3.

## Probe
- `probe.py`: unconstrained descent gave many states with maximum squared overlap below 1/9 (best 0.0913 in the first run).
- `verify.py`: separate code (L-BFGS and power iteration) agreed, and gave 1/9 for th
[... 1735 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:10:50

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =======; head -c 9000 notes_literature.md

description:
Read brief and prior-work search
````

### TOOL RESULT  2026-12-25T08:10:50

````
# Brief: counterexample for four qutrits

## Exact statement
G(ψ) = 1 − max |⟨a⊗b⊗c⊗d|ψ⟩|² over unit vectors a, b, c, d in ℂ³. Question: "Does G(ψ) ≤ 8/9 hold for every normalized state in (ℂ³)⊗⁴?"
The reference state has amplitude 1/3 on |i,j,i+j,2i+j⟩ (mod 3) and G = 8/9. Success is one normalized state with a proof that G > 8/9.

## Answer: no
ψ_abcd = (δ_ac δ_bd − δ_ad δ_bc)/√12 = (1/√12) Σ_k ε_kab ε_kcd. It has 12 nonzero amplitudes, each ±1/√12.

Proof.
1. Σ|entries|² of the integer tensor is 12, so ψ is normalized.
2. Let a, b, c, d be the complex conjugates of the unit product factors. The overlap is (1/√12)(a×b)·(c×d) with the bilinear dot product.
3. Cauchy-Schwarz gives |(a×b)·(c×d)| ≤ |a×b||c×d|. Lagrange gives |a×b|² = |a|²|b|² − |⟨a,b⟩|² ≤ 1, and the same for c, d.
4. |0,1,0,1⟩ attains 1/√12. So the maximum squared overlap is 1/12 and G = 11/12 = 0.91667 > 8/9.

General d ≥ 2: the same tensor has norm² 2d(d−1) and overlap numerator (a·c)(b·d) − (a·d)(b·c) = ⟨conj(a∧b), c∧d⟩, bounded by |a∧b||c∧d| ≤ 1. So G = 1 − 1/(2d(d−1)). This is above 1 − 1/d² exactly when d > 2. For d = 4 it is 23/24, equal to the antisymmetric state value in arXiv:2210.13475.

Properties of ψ for d = 3: all one-party marginals are I/3 (parties 1 to 3 computed, party 4 by symmetry). Cut 12|34 has spectrum (1/3, 1/3, 1/3, 0 six times). Cuts 13|24 and 14|23 have spectrum (1/3, 1/12 eight times). So ψ is not absolutely maximally entangled.

## The bar
- 8/9 conjectured maximal: arXiv:2508.04777, Section III.1 (cache lines 677 to 686) and Appendix C.2 (cache lines 2149 to 2153). Quote the second one.
- Numerical origin: arXiv:2210.13475, Section VII (cache lines 370 to 377), "a geometric measure of $0.888\approx\frac{8}{9}$".
- arXiv:2512.02749, Table 2: log 9 as the previous maximum at q = infinity for four qutrits.

## Source notes
- arXiv:2210.13475: proposes the search algorithm. It does not prove optimality for four qutrits.
- arXiv:2512.02749: random ensembles, no state above the known maxima. Its data file for four qutrits has overlap 0.1715.
- Survey, J. Phys. Conf. Ser. 698 (2016) 012003, Table 1: the entry log 12 is for the symmetric state D[4,(2,1,1,0)] at q = 1 and 2. Its last column is log(16/3), overlap 3/16. It is not our state.
- arXiv:1002.2511: antisymmetric and antisymmetric projector states. Closest in spirit. Keyword search only, so read it before claiming novelty.
- arXiv:2503.23247 and arXiv:2506.15609: antisymmetric projector and chiral subspaces. No hit for 1/12, 11/12 or 8/9.

## Files
- `exact.py` (log `runs/exact.log`): exact sympy check. `verify_cex.py`: floating check. `gend.py` (log `runs/gend.log`): d = 2 to 6.
- `probe.py`, `sym.py`, `local.py` (logs in `runs/`): searches. `cert.cpp`: grid certificate, failed for a rounded generic state, not needed.
- `runs/cex.npy`: the state as 81 amplitudes.
- Do not release `dl/survey/iop.pdf` or `runs/survey.txt`. The publisher stamped this machine's IP address into the PDF.

## Left to do
1. One self-contained exact script (integers only) that checks norm, both identities and the attaining product vector.
2. A closer prior-work search: "maximally entangled state on the antisymmetric subspace", "antisymmetric projector" as a four-party pure state, minimal spectral norm of 3x3x3x3 tensors.
3. Optional: is 11/12 the maximum? Evidence so far is numerical (`local.py`). State it as open. The other plateau near 0.0889 is a separate local optimum candidate without closed form here.

=======
[setup line removed]
Closest earlier result: Zenodo record 25265415 (16 Dec 2026), the "antisymmetric one-sided SWAP core" defined just before Eq. (4), is the same vector for every d, but no text found there gives its product overlap. The nearest computation is arXiv:1002.2511, Prop. 21 with N = 2 (antisymmetric Werner state, largest product overlap 1/(d(d-1))).

Verdict in short: no public source found says that a four-qutrit state exceeds 8/9, or gives 1/12 or 11/12 for this state. The state itself is public, and th
[... 4912 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:11:17

````
command:
cd /WORK; cat input/problem.json; echo; cat out/log.md; cat out/sources.md; ls runs dl/*; cat verify.py | head -40; python3 -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 --version

description:
Read problem statement, log, sources, tool versions
````

### TOOL RESULT  2026-12-25T08:11:17

````
{
 "id": "PC-010484",
 "no": 10484,
 "title": "Maximum geometric entanglement of four qutrits",
 "summary": "Is a known four-qutrit state with geometric entanglement eight ninths the most entangled four-qutrit state by this measure?",
 "statement": "For a normalized pure state ψ of four three-level quantum systems, let G(ψ) be one minus the largest squared overlap of ψ with any product of four unit single-qutrit states. Consider the state with amplitude 1/3 on each basis vector |i,j,i+j,2i+j⟩ for i,j in {0,1,2}, with the last two labels evaluated modulo 3, and zero amplitude elsewhere. Every two-qutrit marginal of this state is I/9, so it is absolutely maximally entangled. Its geometric entanglement is 8/9. Does G(ψ) ≤ 8/9 hold for every normalized state in (ℂ³)⊗⁴?",
 "field": "quantum_information",
 "sub": "entanglement-theory",
 "also": [
  "mathematical_physics",
  "quantum_physics"
 ],
 "tags": [
  "geometric measure of entanglement",
  "injective tensor norm",
  "tensor optimization",
  "multipartite pure states"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2025,
 "evidence": "E2",
 "tier": "open_problem",
 "checked": "2026-12-05",
 "sources": [
  {
   "title": "Absolutely maximally entangled pure states of multipartite quantum systems",
   "venue": "Rep. Prog. Phys. 89 057601 (2026)",
   "year": 2026,
   "url": "https://arxiv.org/abs/2508.04777",
   "role": "posed"
  },
  {
   "title": "Finding maximal quantum resources",
   "venue": "Physical Review A",
   "year": 2024,
   "url": "https://doi.org/10.1103/physreva.110.062428",
   "role": "progress"
  }
 ],
 "verification": "expert",
 "still_open": "Does G(ψ) ≤ 8/9 hold for every normalized state in (ℂ³)⊗⁴?",
 "settled": [
  {
   "text": "Section IV.2 and Table 2 compare random and AME ensembles. The AME(4,3) value is log 9 in the logarithmic convention, and the finite ensemble search does not establish a global upper bound.",
   "url": "https://arxiv.org/abs/2512.02749",
   "locator": ""
  }
 ],
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Prove a certified upper bound using semidefinite relaxations of the product-state overlap, possibly restricted by symmetry arguments.",
 "importance_why": "It would give a rare exact value of maximal geometric entanglement in a multipartite system, benchmarking numerical methods and AME state characterizations."
}
- Fri Dec 25 07:38:23 UTC 2026 Started preparation. No earlier issue names the problem.
- Fri Dec 25 07:39:06 UTC 2026 First numerical search reports states with largest squared product overlap near 0.0913, below 1/9. Not yet verified.
- Fri Dec 25 07:40:44 UTC 2026 Independent code (L-BFGS and power iteration) confirms: AME state 0.11111, candidate 0.09129. The statement looks false. Next: exact certificate, structured state, newer literature.
- Fri Dec 25 07:41:55 UTC 2026 Symmetric search: subspace antisymmetric in (1,2) and in (3,4) reaches 0.0834. Closed form: psi=(1/sqrt12)(d_ac d_bd - d_ad d_bc), overlap (a x b).(c x d)/sqrt12, so max squared overlap 1/12 and G=11/12>8/9. The first grid certificate for a generic rounded state failed (some grid pairs exceeded the threshold) and is not needed.
- Fri Dec 25 07:42:41 UTC 2026 Exact check passed (sympy): norm^2 12, form equals (a x b).(c x d), Lagrange identity zero. Independent optimisers give 0.0833333. Local-optimality run crashed (file order), rerun.
- Fri Dec 25 07:44:50 UTC 2026 Rerun done. From small perturbations of the closed-form state the descent returns to 0.08333. From random starts it stalls near 0.0889. Nothing below 1/12 was found. This is numerical evidence only.
- Fri Dec 25 07:44:50 UTC 2026 A published table lists log 12 for four qutrits. Traced to the 2016 survey: it is the symmetric state D[4,(2,1,1,0)] at q = 1 and 2, with log(16/3) at q = infinity. Not the same state and not a counterexample.
- Fri Dec 25 07:44:50 UTC 2026 Same construction checked numerically for d = 2 to 6: largest squared overl
[... 7584 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:11:33

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/src/kernel.py <<'E'
# real span of the phase-fixed maximisers of psi versus the tangent space of the local unitary orbit
import numpy as np, sys
def T_(d):
    I=np.eye(d); return np.einsum('ac,bd->abcd',I,I)-np.einsum('ad,bc->abcd',I,I)
def qr(rng,m,n):
    q,_=np.linalg.qr(rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))); return q
rng=np.random.default_rng(1)
for d in map(int,sys.argv[1:] or ['3']):
    T=T_(d).astype(complex); T/=np.linalg.norm(T); R=[]
    for _ in range(3*2*d**4):
        P=qr(rng,d,2); U=qr(rng,2,2); Q=P.conj()@U
        v=np.einsum('a,b,c,d->abcd',P[:,0],P[:,1],Q[:,0],Q[:,1])
        o=np.vdot(v,T); v=v*(o/abs(o)); R.append(np.r_[v.real.ravel(),v.imag.ravel()])
    s=np.linalg.svd(np.array(R),compute_uv=0); r=int((s>1e-8*s[0]).sum())
    G=[1j*T]
    for k in range(4):
        for i in range(d):
            for j in range(d):
                for z in (1,1j):
                    H=np.zeros((d,d),complex); H[i,j]+=z; H[j,i]+=np.conj(z)
                    G.append(1j*np.moveaxis(np.tensordot(H,T,axes=(1,k)),0,k))
    G=np.array([np.r_[g.real.ravel(),g.imag.ravel()] for g in G]); t=np.linalg.matrix_rank(G,tol=1e-9)
    print('d',d,'real dim',2*d**4,'span of maximisers',r,'kernel',2*d**4-r,'orbit tangent dim',t,'gap',s[r-1]/s[0],s[r:r+1],'tangent orth',abs(np.array(R)@G.T).max(),flush=True)
E
python3 -I out/src/kernel.py 2 3 4

description:
Compute the first-order kernel at the state and compare with the orbit tangent space
````

### TOOL RESULT  2026-12-25T08:11:34

````
d 2 real dim 32 span of maximisers 16 kernel 16 orbit tangent dim 7 gap 0.19686499706911065 [9.60853764e-16] tangent orth 2.323827468989849e-16
d 3 real dim 162 span of maximisers 136 kernel 26 orbit tangent dim 25 gap 0.05260745321386304 [1.46009015e-15] tangent orth 1.4686646040280688e-16
d 4 real dim 512 span of maximisers 445 kernel 67 orbit tangent dim 46 gap 0.055076829873567164 [1.71546181e-15] tangent orth 1.343665470119667e-16
````

### TOOL CALL Bash  2026-12-25T08:12:42

````
command:
cd /WORK; cat > out/src/theta.py <<'E'
# largest squared product overlap of e^{it} d_ac d_bd - e^{-it} d_ad d_bc, by alternating maximisation (batched)
import numpy as np, sys
def smax(T,rng,N=4000,it=300):
    n=T.shape; V=[rng.normal(size=(N,m))+1j*rng.normal(size=(N,m)) for m in n]
    V=[v/np.linalg.norm(v,axis=1,keepdims=True) for v in V]
    S=['Nb,Nc,Nd,abcd->Na','Na,Nc,Nd,abcd->Nb','Na,Nb,Nd,abcd->Nc','Na,Nb,Nc,abcd->Nd']
    for _ in range(it):
        for k in range(4):
            o=[V[j] for j in range(4) if j!=k]
            x=np.einsum(S[k],*o,T,optimize=True).conj(); r=np.linalg.norm(x,axis=1); V[k]=x/r[:,None]
    return r.max()**2/np.linalg.norm(T)**2
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for d in map(int,sys.argv[1:] or ['3']):
        I=np.eye(d); X=np.einsum('ac,bd->abcd',I,I); Y=np.einsum('ad,bc->abcd',I,I)
        for deg in (0,5,10,15,20,25,28,30,32,35,45,60,90):
            t=np.radians(deg); T=np.exp(1j*t)*X-np.exp(-1j*t)*Y
            print(d,deg,'norm2',round(np.linalg.norm(T)**2,6),'overlap',smax(T,rng,1000,200),'spec2',smax(T,rng,1000,200)*np.linalg.norm(T)**2,flush=True)
E
python3 -I out/src/theta.py 3 2 4

description:
Scan the one-parameter invariant family for its largest product overlap
````

### TOOL RESULT  2026-12-25T08:13:45

````
3 0 norm2 12.0 overlap 0.08333333333333343 spec2 1.0000000000000009
3 5 norm2 12.091153 overlap 0.08333814203514528 spec2 1.0076542662455528
3 10 norm2 12.361844 overlap 0.0834091727063137 spec2 1.031091204125764
3 15 norm2 12.803848 overlap 0.08370896039290882 spec2 1.0717967697244921
3 20 norm2 13.403733 overlap 0.08448947040326084 spec2 1.132474331431796
3 25 norm2 14.143274 overlap 0.08607927716207375 spec2 1.2174428320540005
3 28 norm2 14.644843 overlap 0.0875881671505129 spec2 1.282714919717774
3 30 norm2 15.0 overlap 0.08888888888888893 spec2 1.3333333333333337
3 32 norm2 15.369773 overlap 0.09046728902020577 spec2 1.390461706955584
3 35 norm2 15.947879 overlap 0.09344757277621345 spec2 1.4902905965657038
3 45 norm2 18.0 overlap 0.11111105644072107 spec2 1.9999977806631142
3 60 norm2 21.0 overlap 0.142857142857143 spec2 3.0000000000000027
3 90 norm2 24.0 overlap 0.1666666666666669 spec2 4.0000000000000036
2 0 norm2 4.0 overlap 0.2500000000000002 spec2 1.0000000000000013
2 5 norm2 4.060769 overlap 0.24814370609000277 spec2 1.0076542662455528
2 10 norm2 4.24123 overlap 0.24311139022959954 spec2 1.031091204125764
2 15 norm2 4.535898 overlap 0.2362920592095765 spec2 1.0717967697244921
2 20 norm2 4.935822 overlap 0.22943985403620754 spec2 1.1324743314317955
2 25 norm2 5.42885 overlap 0.22425429519045675 spec2 1.2174428320540005
2 28 norm2 5.763228 overlap 0.22256881625716823 spec2 1.282714919717774
2 30 norm2 6.0 overlap 0.22222222222222232 spec2 1.3333333333333337
2 32 norm2 6.246515 overlap 0.22259797904230005 spec2 1.3904617069555847
2 35 norm2 6.631919 overlap 0.22471482246397909 spec2 1.4902905965657032
2 45 norm2 8.0 overlap 0.24999997731845358 spec2 1.9999999456119515
2 60 norm2 10.0 overlap 0.3000000000000003 spec2 3.0000000000000027
2 90 norm2 12.0 overlap 0.3333333333333337 spec2 4.0000000000000036
4 0 norm2 24.0 overlap 0.04166666666666671 spec2 1.0000000000000013
4 5 norm2 24.121538 overlap 0.04177404721258693 spec2 1.0076542662455528
4 10 norm2 24.482459 overlap 0.04211550819735614 spec2 1.0310912041257645
4 15 norm2 25.071797 overlap 0.04274910089486458 spec2 1.0717967697244921
4 20 norm2 25.871644 overlap 0.043772800503634884 spec2 1.1324743314317955
4 25 norm2 26.857699 overlap 0.04532937935229682 spec2 1.2174428320540005
4 28 norm2 27.526457 overlap 0.04659934732361378 spec2 1.282714919717774
4 30 norm2 28.0 overlap 0.047619047619047644 spec2 1.3333333333333341
4 32 norm2 28.493031 overlap 0.04880006326677045 spec2 1.3904617069555847
4 35 norm2 29.263839 overlap 0.050926011588285774 spec2 1.4902905965657038
4 45 norm2 32.0 overlap 0.06249993091026878 spec2 1.99999886510045
4 60 norm2 36.0 overlap 0.08333333333333341 spec2 3.0000000000000027
4 90 norm2 40.0 overlap 0.10000000000000007 spec2 4.000000000000005
````

### TOOL CALL Bash  2026-12-25T08:14:57

````
command:
cd /WORK; cat > notes.md <<'E'
# Notes (08:25 UTC start of session 08:10)
- Base: psi=(d_ac d_bd - d_ad d_bc)/sqrt12, G=11/12. Proof done (Lagrange).
- NEW family T_t = e^{it} d_ac d_bd - e^{-it} d_ad d_bc, norm^2 = 2d^2-2d cos2t. Spectral norm^2 = sec^2 t for |t|<=45deg, 4 sin^2 t for 45..90.
  Proof: fix a,b, W=e^{it}ab^T-e^{-it}ba^T, rank<=2, |W|_F^2=2-2pC (C=cos2t,p=|<a,b>|^2), s1 s2=1-p.
  m=2/(1+C): m^2-2m(1-pC)+(1-p)^2=(p-(m-1))^2>=0, equality p=tan^2 t. For C<0 max at p=1.
  d=3: overlap=1/(12c(2-c)), c=cos^2 t, <1/9 iff t<45deg. d=2,t=30deg: 2/9 (Higuchi-Sudbery). t=30,d=3: 4/45=0.0889 (the plateau seen in searches!)
  All invariant x,y: |x|!=|y| never better (replace |xy| by its max with Re(x ybar) fixed).
- Local: kernel of maximisers at psi (d=3) real dim 26 = LU orbit tangent 25 + direction i*S+ (the family). Along it overlap grows like t^4/12.
  Plan strict local max: Max_t limit set as t->0 must have kernel 26 too (check), then compactness.
- Lambda2 x Lambda2 states: M 3x3, overlap = s_max(M)^2/4 >= 1/12, so psi optimal there.
E
cat > out/src/limitset.py <<'E'
import numpy as np, sys
t=float(sys.argv[1]); d=3; rng=np.random.default_rng(3); R=[]; gap=[]
def rv(v): return np.r_[v.real.ravel(),v.imag.ravel()]
I=np.eye(d); X=np.einsum('ac,bd->abcd',I,I); Y=np.einsum('ad,bc->abcd',I,I)
T=np.exp(1j*t)*X-np.exp(-1j*t)*Y
for _ in range(1200):
    q,_=np.linalg.qr(rng.normal(size=(d,2))+1j*rng.normal(size=(d,2)))
    ph=np.exp(2j*np.pi*rng.random()); a=q[:,0]; b=np.tan(t)*ph*a+np.sqrt(1-np.tan(t)**2)*q[:,1]
    W=np.exp(1j*t)*np.outer(a,b)-np.exp(-1j*t)*np.outer(b,a)      # sum a_a b_b T_abcd = W_cd
    u,s,vh=np.linalg.svd(W); c=u[:,0].conj(); e=vh[0].conj()
    v=np.einsum('a,b,c,d->abcd',a,b,c,e).conj()                 # <v,T> = s[0] > 0
    o=np.vdot(v,T); assert abs(o-1/np.cos(t))<1e-9; gap.append(s[0]-s[1]); R.append(rv(v))
s=np.linalg.svd(np.array(R),compute_uv=0)
print('t',t,'sv gap',min(gap),max(gap)); print('sv/s0 idx 128..140',np.array2string(s[126:140]/s[0],precision=3)); print('ranks',[(e,int((s>e*s[0]).sum())) for e in (1e-2,1e-3,1e-5,1e-8,1e-11)])
E
cat > out/src/search.py <<'E'
# global search: minimise the largest squared product overlap over unit tensors in (C^3)^{x4} (cutting pool + soft maximum)
import numpy as np, sys, time
from scipy.optimize import minimize
seed=int(sys.argv[1]); tl=float(sys.argv[2]); rng=np.random.default_rng(seed); d=3; t0=time.time()
def rnd(N): 
    V=[rng.normal(size=(N,d))+1j*rng.normal(size=(N,d)) for _ in range(4)]; return [v/np.linalg.norm(v,axis=1,keepdims=True) for v in V]
def kr(a,b): return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)
def als(T,V,it):
    M=T.reshape(9,9); Mt=M.T
    for _ in range(it):
        for (i,j,k,l,A) in ((0,1,2,3,Mt),(2,3,0,1,M)):
            Z=(kr(V[k],V[l])@A).reshape(-1,3,3)
            for _ in range(2):
                x=np.einsum('nij,nj->ni',Z,V[j]).conj(); V[i]=x/np.linalg.norm(x,axis=1,keepdims=True)
                x=np.einsum('nij,ni->nj',Z,V[i]).conj(); r=np.linalg.norm(x,axis=1); V[j]=x/r[:,None]
    return V,r**2
def fg(x,A,b):
    n=np.sqrt(x@x); u=x/n; T=u[:81]+1j*u[81:]; o=A@T; f=np.abs(o)**2; m=f.max(); w=np.exp(b*(f-m)); s=w.sum(); w/=s
    g=2*((w*o)@A.conj()); g=np.r_[g.real,g.imag]; g=(g-(g@u)*u)/n
    return m+np.log(s)/b,g
best=9; res=[]
while time.time()-t0<tl:
    x=rng.normal(size=162); x/=np.linalg.norm(x); pool=[]; V=rnd(400); cur=9; hist=[]
    for k in range(400):
        T=x[:81]+1j*x[81:]; V,r=als(T,V,6 if k else 30); m=r.max()
        if m<cur: cur=m; xb=x.copy()
        hist.append(m)
        if time.time()-t0>tl or (k>120 and min(hist[-60:])>min(hist[:-60])-2e-6): break
        keep=r>m-0.03; pool.append(kr(kr(V[0],V[1]),kr(V[2],V[3]))[keep]); pool=pool[-12:]
        b=min(200*1.03**k,20000); y=minimize(fg,x,args=(np.vstack(pool),b),jac=True,method='L-BFGS-B',options=dict(maxiter=12)).x; y/=np.linalg.norm(y)
        st=0.5 if k<150 else 0.25; x=(1-st)*x+st*y; x/=np.linalg.norm(x)
        V=[np.vstack([v[:300],w]) for v,w in zip(V,rnd(100))]
    T=xb[:81]+1j*xb[81:]; _,r=als(T,rnd(1500),80); res.append(float(r.max()))
    print(seed,k,'%.6f'%r.max(),'t=%.0f'%(time.time()-t0),flush=True)
    if r.max()<best: best=r.max(); np.save(sys.argv[3]+f'/s{seed}.npy',xb)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
(python3 -I out/src/limitset.py 0.1; python3 -I out/src/limitset.py 0.001; python3 -I out/src/limitset.py 0.0001) &
mkdir -p runs/gs; for s in $(seq 1 28); do python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1 & done; wait
cat runs/gs/s*.log | grep -v Trace | sort -k3 | head -12; cat runs/gs/s*.log | wc -l; tail -2 runs/gs/s1.log

description:
Check the limit set of maximisers and run a one-minute parallel global search

timeout:
200000
````

### TOOL RESULT  2026-12-25T08:15:58

````
t 0.1 sv gap 0.020033506244858224 0.02003350624486
sv/s0 idx 128..140 [8.902e-02 6.053e-15 2.227e-15 2.102e-15 2.075e-15 2.044e-15 1.945e-15
 1.935e-15 1.836e-15 1.702e-15 5.160e-16 4.796e-16 4.422e-16 4.184e-16]
ranks [(0.01, 127), (0.001, 127), (1e-05, 127), (1e-08, 127), (1e-11, 127)]
t 0.001 sv gap 2.0000003323472626e-06 2.000000334345664e-06
sv/s0 idx 128..140 [8.488e-02 5.954e-11 2.167e-11 2.001e-11 1.920e-11 1.884e-11 1.834e-11
 1.755e-11 1.706e-11 1.616e-11 5.113e-14 4.368e-14 4.259e-14 4.155e-14]
ranks [(0.01, 127), (0.001, 127), (1e-05, 127), (1e-08, 127), (1e-11, 136)]
t 0.0001 sv gap 1.9999999101294463e-08 2.0000000766629e-08
sv/s0 idx 128..140 [8.488e-02 5.727e-09 2.244e-09 2.081e-09 2.018e-09 1.909e-09 1.892e-09
 1.868e-09 1.773e-09 1.703e-09 5.601e-13 4.875e-13 4.705e-13 4.362e-13]
ranks [(0.01, 127), (0.001, 127), (1e-05, 127), (1e-08, 127), (1e-11, 136)]
[1]   Done                    ( python3 -I out/src/limitset.py 0.1; python3 -I out/src/limitset.py 0.001; python3 -I out/src/limitset.py 0.0001 )
[2]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[3]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[4]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[10]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[12]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[13]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[22]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[23]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[24]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[25]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[27]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[28]-  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[29]+  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[5]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[9]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[15]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[17]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[26]+  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[6]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[8]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[20]-  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[21]+  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[7]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[14]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[16]   Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[18]-  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[11]-  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
[19]+  Done                    python3 -I out/src/search.py $s 60 runs/gs > runs/gs/s$s.log 2>&1
18 399 0.088472 t=55
17 399 0.088498 t=39
19 377 0.088508 t=29
28 281 0.088512 t=8
22 399 0.088521 t=45
21 306 0.088528 t=26
10 399 0.088530 t=11
24 399 0.088538 t=30
11 399 0.088545 t=17
1 399 0.088559 t=33
12 399 0.088566 t=43
26 353 0.088567 t=27
562
1 144 0.
[... 31 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:17:38

````
command:
cd /WORK; cat >> notes.md <<'E'
- Search 1: out/src/search.py, 28 procs x 60 s, 562 runs, best 0.08847, none reached 1/12. Logs runs/gs/.
- LOCAL THEOREM (proof plan, works): T=X-Y, S=X+Y. phi ~ T+i tau S+alpha S+eta, eta _|_ span(X,Y), and _|_ LU tangent.
  (i) twirl: s(phi)>=s(inv part), s(inv)^2>=(1+rho^2)^2, rho^2=tau^2+alpha^2; |phi|^2/12=1+2rho^2+|eta|^2/12. So violation needs |eta|^2>=12 rho^4.
  (ii) first order on Max0 => alpha,|eta|=O(tau^2). Scale zeta=tau^2 omega.
  (iii) test vectors a,b orthonormal, c=cosB a*+sinB z b*, d=cosB b*-sinB z* a*, sheared b+=tau i z t a, d-= tau i z* t c, t=sin2B:
     |value|/norm=1+tau^2(1-x^2/2), x=cos2B. => Re<v,omega><=x^2/2 => omega kills M'(x=0) (average) and d/dB there => rank 136 => omega=0. Contradiction.
  Needs: rank{v0, dv/dB at B=45deg}=136 (exact mod p), LU tangent rank 25.
E
cat > out/src/rank_exact.py <<'E'
import sys, random
from fractions import Fraction as F
p=2**31-1          # p = 3 mod 4, only real and imaginary parts are used
def rank(M):
    M=[[x%p for x in r] for r in M]; rk=0; n=len(M[0])
    for c in range(n):
        q=next((i for i in range(rk,len(M)) if M[i][c]),None)
        if q is None: continue
        M[rk],M[q]=M[q],M[rk]; iv=pow(M[rk][c],-1,p); M[rk]=[x*iv%p for x in M[rk]]
        for i in range(rk+1,len(M)):
            f=M[i][c]
            if f: M[i]=[(x-f*y)%p for x,y in zip(M[i],M[rk])]
        rk+=1
    return rk
# Gaussian integers as pairs
mul=lambda x,y:(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]); add=lambda x,y:(x[0]+y[0],x[1]+y[1]); cj=lambda x:(x[0],-x[1]); sc=lambda k,v:[mul(k,x) for x in v]
va=lambda u,v:[add(x,y) for x,y in zip(u,v)]
def ten(*v):
    r=[(1,0)]
    for w in v: r=[mul(x,y) for x in r for y in w]
    return r
rng=random.Random(5); R=lambda:(rng.randint(-3,3),rng.randint(-3,3)); rows=[]; rows0=[]
S5=[((3,4),5),((0,1),1),((1,0),1),((-4,3),5),((5,12),13),((-8,15),17)]
while len(rows)<2*170:
    a=[R() for _ in range(3)]; b0=[R() for _ in range(3)]
    na=sum(x*x+y*y for x,y in a)
    if not na: continue
    ip=(0,0)
    for x,y in zip(a,b0): ip=add(ip,mul(cj(x),y))
    b=va(sc((na,0),b0),sc((-ip[0],-ip[1]),a)); nb=sum(x*x+y*y for x,y in b)
    if not nb: continue
    # need |a|=|b| up to a rational factor: |b|/|a| = r rational -> keep only square ratios
    from math import isqrt
    if isqrt(na*nb)**2!=na*nb: continue
    a=sc((nb,0),a); b=sc((isqrt(na*nb),0),b)          # now |a|=|b|
    (z,k)=S5[rng.randrange(6)]
    A=sc((k,0),[cj(x) for x in a]); B=[cj(x) for x in b]
    c=va(A,sc(z,B)); d=va(sc((k,0),B),sc((-z[0],z[1]),[cj(x) for x in a]))
    dc=va(sc((-k,0),[cj(x) for x in a]),sc(z,B)); dd=va(sc((-k,0),B),sc((-z[0],z[1]),[cj(x) for x in a]))
    v=ten(a,b,c,d); w=[add(x,y) for x,y in zip(ten(a,b,dc,d),ten(a,b,c,dd))]
    rows0.append([x[0] for x in v]+[x[1] for x in v]); rows.append(rows0[-1]); rows.append([x[0] for x in w]+[x[1] for x in w])
print('rank M0',rank(rows0),'rank with derivative',rank(rows))
E
cat > out/src/symsearch.py <<'E'
# search inside joint eigenspaces of random finite-order symmetries (local monomial or Fourier matrices composed with a permutation of the parties)
import numpy as np, sys, time, itertools, importlib.util
seed=int(sys.argv[1]); tl=float(sys.argv[2]); argv=sys.argv; sys.argv=['x',str(seed),'0','.']
sp=importlib.util.spec_from_file_location('s',argv[3]); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
from scipy.optimize import minimize
rng=np.random.default_rng(1000+seed); w=np.exp(2j*np.pi/3); I=np.eye(3); X=np.roll(I,1,0); Z=np.diag([1,w,w*w]); Fm=np.array([[w**(i*j) for j in range(3)] for i in range(3)])/3**.5
L=[I,I,X,Z,X@Z,X@X,Z@Z,np.diag([1,-1,1]),np.diag([1,-1,-1]),np.diag([1,1j,-1j]),np.diag([1,1,w]),np.eye(3)[[1,0,2]],Fm,np.diag([1,np.exp(2j*np.pi/5),np.exp(-2j*np.pi/5)]),np.diag(np.exp(2j*np.pi*np.array([1,2,4])/7))]
P=list(itertools.permutations(range(4))); t0=time.time(); best=9
def elem():
    U=[L[i] for i in rng.integers(len(L),size=4)]
    if rng.random()<.5: U=[U[0]]*4
    K=np.kron(np.kron(U[0],U[1]),np.kron(U[2],U[3])); s=P[rng.integers(24)]
    Q=np.eye(81).reshape((3,)*4+(81,)).transpose(s+(4,)).reshape(81,81); return K@Q,(s,)
while time.time()-t0<tl:
    B=np.eye(81,dtype=complex)
    for _ in range(rng.integers(1,4)):
        g,_=elem(); ev,V=np.linalg.eig(g); lam=ev[rng.integers(81)]
        M=(g-lam*np.eye(81))@B; u,s,vh=np.linalg.svd(M); k=int((s>1e-9).sum())
        if B.shape[1]-k<2: continue
        B=B@vh[k:].conj().T
    n=B.shape[1]
    if n>45: continue
    x=rng.normal(size=2*n); x/=np.linalg.norm(x); pool=[]; V=m.rnd(300); hist=[]; cur=9
    for k in range(160):
        T=B@(x[:n]+1j*x[n:]); V,r=m.als(T,V,6 if k else 25); q=r.max(); hist.append(q)
        if q<cur: cur=q; xb=T.copy()
        if time.time()-t0>tl or (k==30 and cur>.13) or (k>70 and min(hist[-30:])>min(hist[:-30])-1e-5): break
        keep=r>q-.03; pool.append(m.kr(m.kr(V[0],V[1]),m.kr(V[2],V[3]))[keep]@B); pool=pool[-10:]
        A=np.vstack(pool)
        def fg(y):
            nn=np.sqrt(y@y); u=y/nn; o=A@(u[:n]+1j*u[n:]); f=abs(o)**2; mm=f.max(); ww=np.exp(b*(f-mm)); s=ww.sum(); ww/=s
            g=2*((ww*o)@A.conj()); g=np.r_[g.real,g.imag]; return mm+np.log(s)/b,(g-(g@u)*u)/nn
        b=min(200*1.05**k,20000); y=minimize(fg,x,jac=True,method='L-BFGS-B',options=dict(maxiter=12)).x; y/=np.linalg.norm(y)
        x=.5*x+.5*y; x/=np.linalg.norm(x); V=[np.vstack([v[:220],z]) for v,z in zip(V,m.rnd(80))]
    _,r=m.als(xb,m.rnd(1500),60); val=float(r.max()); print(seed,n,'%.6f'%val,flush=True)
    if val<best: best=val; np.save(argv[4]+f'/y{seed}.npy',xb)
E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p runs/sy
{ python3 -I out/src/rank_exact.py > runs/rank.log 2>&1 & 
for s in $(seq 1 28); do python3 -I out/src/symsearch.py $s 60 out/src/search.py runs/sy > runs/sy/y$s.log 2>&1 & done; wait; } 2>/dev/null
cat runs/rank.log; cat runs/sy/y*.log | grep -c .; cat runs/sy/y*.log | sort -k3 | awk '{print $2,$3}' | head -30 | paste -sd' '; tail -3 runs/sy/y1.log

description:
Exact rank check and a one-minute parallel search in symmetric subspaces

timeout:
150000
````

### TOOL RESULT  2026-12-25T08:18:38

````
rank M0 127 rank with derivative 136
6621
2 0.083335 3 0.083335 9 0.083341 3 0.083342 6 0.083347 9 0.083360 9 0.083362 9 0.083368 7 0.083373 7 0.083374 9 0.083377 9 0.083377 9 0.083384 9 0.083386 9 0.083386 9 0.083386 9 0.083388 9 0.083389 7 0.083394 7 0.083396 9 0.083397 9 0.083398 9 0.083398 9 0.083399 9 0.083399 7 0.083403 9 0.083404 9 0.083405 9 0.083407 9 0.083407
1 24 0.243837
1 7 0.083396
1 3 0.157190
````

### TOOL CALL Bash  2026-12-25T08:19:37

````
command:
cd /WORK; cat >> notes.md <<'E'
- DONE: rank 136 exact (127 at x=0 only). Local theorem proof complete (write up). Symmetric search 6621 runs (runs/sy) best 0.083335, many at 1/12, none below.
- d=2,t=30 equals Higuchi-Sudbery after eps on parties 3,4 (checked by hand).
E
P="python3 -I /TOOLS/read_paper.py"
$P 2508.04777 --grep "maximal geometric" 2>&1 | cut -c1-500 | head -12; echo ---; $P 2506.15609 --grep "largest possible" 2>&1 | cut -c1-500| head; echo ---; $P quant-ph/0005013 2>&1 | cut -c1-900 | head -20; echo ---; $P 2210.13475 --grep "0.888" 2>&1 | cut -c1-600 | head -8; echo ---; $P 1705.07160 --grep "2/9|frac{2}{9}|Higuchi" 2>&1 | cut -c1-400 | head; echo ---; $P 1002.2511 --grep "Proposition 21|antisymmetric Werner" 2>&1 | cut -c1-400 | head -8; grep -n -i "SWAP core\|U_2\|Psi_+" runs/zen.txt | cut -c1-300 | head -8

description:
Verify cited statements in the cached papers
````

### TOOL CALL WebSearch  2026-12-25T08:19:38

````
query:
four-qutrit state geometric measure of entanglement larger than AME(4,3) 8/9 counterexample 11/12

mode:
extended
````

### TOOL RESULT  2026-12-25T08:19:39

````
680: to provide maximal geometric entanglement,
---
  621: Lastly, the strucute of the flip-conjugate symmetric states inspires us to consider generalizations of LU equivalent highly entangled subspaces. First, note that the fact that $\mathcal{H_{I}}$ is LU equivalent does not depend on the choice of the complex coefficients $z_{d}$ in the basis vectors. S
  659: with $\omega_{4}=e^{\mathbf{i}\frac{\pi}{2}}=\mathbf{i}$, yields a state that is chiral symmetric, (i.e., $T|\psi\rangle=\mathbf{i}|\psi\rangle$) and has geometric measure $G(|\psi_{0}\rangle)=\nicefrac{{7}}{{8}}$. For four qutrits the largest possible value is $G(|\psi_{\mathrm{max}}\rangle)=\nicef
  790: largest possible geometric measure [ 49 ]
 1016: and knowing that $\nicefrac{{5}}{{9}}$ is the largest possible GM in the three qubit case [ 53 ] , we showed that for any state in the chiral symmetric subspace $\mathcal{H_{J}}$ the geometric measure of entanglement fulfills $G(|\psi\rangle)=\nicefrac{{5}}{{9}}$.
---
cache file: /PAPERS/quant_ph_0005013.txt (452 lines)
# How entangled can two couples get?

arXiv:quant-ph/0005013 (fetched 2026-12-25)

## Abstract

We describe a pure state of four qubits whose single-qubit density matrices are all maximally mixed and whose average entanglement as a system of two pairs of qubits appears to be maximal.

Full text source: arxiv html

section headings:
   11: # How entangled can two couples get?
   26: ###### Abstract
   33: ## 1 Introduction
  150: ## 2 Non-existence of maximal entanglement
  154: ###### Theorem 1 .
  159: ###### Proof.
  255: ## 3 A Maximally Entangled Four-qubit State?
  361: ## 4 Robustness of the entanglement
---
  371: a geometric measure of $0.888\approx\frac{8}{9}$. This state can be identified
---
---
grep: runs/zen.txt: binary file matches
````

### TOOL CALL WebSearch  2026-12-25T08:19:39

````
query:
minimal spectral norm (injective norm) of unit 3x3x3x3 complex tensors best rank-one approximation ratio 1/sqrt(12) antisymmetrizer tensor

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:19:39

````
query:
github.io OR Zenodo 2026 maximally entangled four qutrits geometric entanglement conjecture AME(4,3) disproved SU(3) invariant state

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T08:19:40

````
query:
geometric entanglement of SU(d) invariant pure states U⊗U⊗U*⊗U* four parties identity and swap, Higuchi-Sudbery state generalization to qudits injective norm

mode:
standard
````

### TOOL RESULT  2026-12-25T08:19:44

````
Web search results for query: "github.io OR Zenodo 2026 maximally entangled four qutrits geometric entanglement conjecture AME(4,3) disproved SU(3) invariant state"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2601.19677v1"},{"title":"Introduction to quantum entanglement in many-body systems","url":"https://arxiv.org/pdf/2402.09523"},{"title":"Absolutely Maximally Entangled States: Existence and Applications","url":"https://arxiv.org/pdf/1306.2536"},{"title":"Absolutely Maximally Entangled states, combinatorial designs and multi-unitary matrices","url":"https://arxiv.org/pdf/1506.08857"},{"title":"License: CC BY-NC-ND 4.0","url":"https://arxiv.org/html/2603.13442v1"},{"title":"Operational approach to Bell inequalities: applications to qutrits","url":"https://arxiv.org/pdf/1606.01991"},{"title":"Maximal Entanglement: Applications in Quantum Information and Particle Physics","url":"https://arxiv.org/pdf/1906.12099"},{"title":"Absolutely maximally entangled pure states of multipartite quantum systems","url":"https://arxiv.org/pdf/2508.04777"},{"title":"arxiv.org","url":"https://arxiv.org/html/2601.19677v1"},{"title":"Finding maximal quantum resources","url":"https://arxiv.org/pdf/2210.13475"}]

The search didn't turn up the specific 2026 paper you're describing (a disproof of a geometric entanglement conjecture, or an SU(3)-invariant construction). What it did return is background on AME(4,3), which is relevant context.

- **AME(4,3) exists.** One source notes that an AME(4,3) state for four qutrits shared among four parties exists, and that its construction has been known for a while. So any claim that AME(4,3) is disproved would conflict with these sources.
- **Uniqueness (2026).** A January 2026 preprint by Ian Tan argues that the AME state of 4 qutrits and the pure ((3,3,2))_3 qutrit code are both unique up to the action of the LU group.
- **Geometric measure.** A numerical study found that in the case of four qutrits the algorithm converges to a state with a geometric measure of 0.888 ≈ 8/9. This state can be identified to be the AME(4,3) state.
- **Structure.** Another source notes that AME(4,3) states are all locally equivalent to |Ψ_P9⟩, which is relevant if you're checking symmetry claims.

I did not find any source on an SU(3)-invariant four-qutrit state or on a disproof of a geometric entanglement conjecture. If you have the paper's title or arXiv ID, a targeted search for it would be the next step.


````

### TOOL RESULT  2026-12-25T08:19:45

````
Web search results for query: "four-qutrit state geometric measure of entanglement larger than AME(4,3) 8/9 counterexample 11/12"

Links: [{"title":"Finding maximal quantum resources","url":"https://arxiv.org/html/2210.13475v3"},{"title":"Absolutely Maximally Entangled states, combinatorial designs and multi-unitary","url":"https://arxiv.org/pdf/1506.08857"},{"title":"Absolutely maximally entangled pure states of multipartite quantum systems","url":"https://arxiv.org/pdf/2508.04777"},{"title":"Multipartite Entanglement: Combinatorics, Topology and Astronomy","url":"http://iicqi.sharif.ir/sites/default/files/talks/IICQI-20-Karol-Zyczkowski-Slides.pdf"},{"title":"Finding maximal quantum resources","url":"https://arxiv.org/pdf/2210.13475"},{"title":"Finding maximal quantum resources","url":"https://arxiv.org/html/2210.13475"},{"title":"Absolutely Maximally Entangled States: Existence and Applications Wolfram","url":"https://arxiv.org/pdf/1306.2536"},{"title":"Absolutely maximally entangled pure states of multipartite quantum systems","url":"https://arxiv.org/html/2508.04777v2"},{"title":"Geometric genuine multipartite entanglement for four-qubit systems","url":"https://arxiv.org/html/2212.11690"}]

The search didn't turn up a four-qutrit state with geometric measure 11/12, so I found no direct support for that counterexample. The results do establish the 8/9 baseline and the conjecture that it is maximal.

- **The 8/9 value:** A numerical search for maximal geometric entanglement converged on four qutrits with a geometric measure of about 8/9, and the authors identify that state as the AME(4,3) state from Goyeneche et al. (2018) In the case of four qutrits the algorithm converges to a state with a geometric measure of $0.888 \approx \frac{8}{9}$ . (arXiv:2210.13475).
- **The conjecture:** A later review says the AME(4,3) state is also conjectured [90] to provide maximal geometric entanglement, defined by the geodesic distance to the set of separable pure states. Another review says the same conjecture holds for four qutrits, which is not the case in other dimensions. (arXiv:2508.04777)
- **Counterexamples in other dimensions:** The same review notes that the property does not hold for AME(4, d) with d = 4 and 6, as in these cases states with larger geometric entanglement were found [90]. The 2210.13475 paper likewise reports that for four ququads the algorithm gives 23/24, and that AME(4,6) is not maximally entangled with respect to the geometric measure.

So the literature I found treats AME(4,3) at 8/9 as the conjectured maximum for four qutrits, with counterexamples reported only for d = 4 and 6. A four-qutrit state at 11/12 would contradict that conjecture, so it would need a specific source. Searching for a 2024–2026 paper on geometric entanglement of four-qutrit states, or for "11/12" directly, would be the next step.


````

### TOOL RESULT  2026-12-25T08:19:46

````
Web search results for query: "minimal spectral norm (injective norm) of unit 3x3x3x3 complex tensors best rank-one approximation ratio 1/sqrt(12) antisymmetrizer tensor"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/1707.02569v1"},{"title":"sissa.it","url":"https://iris.sissa.it/bitstream/20.500.11767/108874/2/chebyshev.pdf"},{"title":"Spectral norm of a symmetric tensor and its computation","url":"https://ar5iv.labs.arxiv.org/html/1808.03864"},{"title":"On orthogonal tensors and best rank-one approximation ratio","url":"https://ar5iv.arxiv.org/html/1707.02569"},{"title":"Spectral norm of a symmetric tensor and its computation","url":"https://ar5iv.arxiv.org/html/1808.03864"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2005.12988"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1808.03864v1"},{"title":"on orthogonal tensors and best rank one approximation ratio urpz0psdnb","url":"https://typeset.io/pdf/on-orthogonal-tensors-and-best-rank-one-approximation-ratio-urpz0psdnb.pdf"},{"title":"Theoretical and computational aspects of entanglement","url":"https://arxiv.org/pdf/1705.07160"},{"title":"CP decomposition and low-rank approximation of antisymmetric tensors","url":"https://arxiv.org/pdf/2212.13389"}]

The search didn't turn up a source for the 1/√12 figure or for the antisymmetrizer tensor specifically. It did find the general framework.

- **Lower bound and extremal tensors:** The best rank-one approximation ratio is the spectral norm divided by the Frobenius norm. The bound is 1/√(n₁⋯n_{d−1}), and equality holds exactly when the tensor is unitary up to scaling (it is shown that the obvious lower bound 1/√(n₁⋯n_{d−1}) is attained if and only if a tensor is orthogonal (resp. unitary) up to scaling. Source: arXiv 1707.02569, Li, Nakatsukasa, Soma and Uschmajew).
- **Existence in the complex case:** unitary tensors of size ℓ × m × n with ℓ ≤ m ≤ n exist only when ℓm ≤ n. That result is stated for three-way tensors. For 3×3×3 it rules out unitary tensors, since 3·3 > 3.
- **Implication for your question:** For a 3×3×3×3 tensor, the formula gives a lower bound of 1/√27, not 1/√12. So the 1/√12 value needs a separate check. I could not confirm it from these results.
- **Antisymmetrizer:** The antisymmetrizer is defined as the orthogonal projection onto antisymmetric tensors (the orthogonal projection of a general cubical order-d tensor B to the subspace of antisymmetric tensors, arXiv 2212.13389). That paper does not discuss its spectral norm or ratio.

I'd recommend a follow-up search for the spectral norm of the normalized antisymmetrizer in 3×3×3×3 or for the Li et al. paper's numerical examples.


````

### TOOL RESULT  2026-12-25T08:19:47

````
Web search results for query: "geometric entanglement of SU(d) invariant pure states U⊗U⊗U*⊗U* four parties identity and swap, Higuchi-Sudbery state generalization to qudits injective norm"

Links: [{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2212.11690"},{"title":"Accurate calculation of the geometric measure of entanglement for multipartite quantum states","url":"https://arxiv.org/pdf/1609.02076"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2212.11690v2"},{"title":"Geometric Invariants of Quantum Metrology","url":"https://arxiv.org/pdf/2507.06128"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/2212.11690"},{"title":"Multipartite Entanglement Measure : Genuine to Absolutely Maximally Entangled","url":"https://arxiv.org/html/2410.15864v1"},{"title":"Generalized concurrence measure for faithful quantification of multiparticle pure state entanglement using Lagrange's identity and wedge product","url":"https://arxiv.org/pdf/1607.00164"},{"title":"Four-qubit critical states","url":"https://arxiv.org/pdf/2410.08317"},{"title":"Geometric genuine multipartite entanglement for four-qubit systems","url":"https://arxiv.org/pdf/2212.11690"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2304.03281.pdf"}]

The search didn't turn up anything on the specific question, which is the geometric entanglement of SU(d)-invariant U⊗U⊗U*⊗U* states for general d, or their injective norm. The results cover the four-qubit Higuchi-Sudbery (HS) state and related measures.

- **Four-qubit HS state:** A geometric-measure study reports that the four qubits quantum state, Higuchi-Sudbery (HS) state, is conjectured to be maximally entangled. It also gives an explicit HS family with a phase parameter w, and reports a maximal geometric entanglement value of E_max = 0.7778. The same study notes that these states might be equivalent under local unity transformations.
- **Another paper on the same measure:** Another paper gives the HS state's expansion in the qubit basis and reports the geometric measure for it, for the four-qubit Higuchi-Sudbery state found numerically by Higuchi et al., with a general bound on the measure for four qubits.
- **Critical-state context:** A four-qubit critical-states paper lists the Higuchi-Sudbery state among highly entangled states that are stationary points of $E|_M$ for natural choices of f, but the snippet doesn't give its geometric entanglement value.
- **Qudit and SU(d) context:** A quantum metrology paper notes that for SU(d)-symmetric states, these states similarly form an equivalence class under SU(d) actions for N ≥ 2. This is related but doesn't address entanglement or injective norm.

Not found: a qudit generalization of the HS state, its geometric entanglement for general d, or any injective-norm result for U⊗U⊗U*⊗U* states. A follow-up search on "injective norm U⊗U⊗U̅⊗Ū tensors" or "qudit Higuchi-Sudbery generalization" might help, though I haven't run one.


````

### TOOL CALL Bash  2026-12-25T08:19:56

````
command:
cd /WORK
P="python3 -I /TOOLS/read_paper.py"
$P 2508.04777 --lines 676-688 | cut -c1-400; $P 2508.04777 --lines 2147-2154 | cut -c1-500; echo ---HS; $P quant-ph/0005013 --lines 255-290 | cut -c1-500; echo ---2212; $P 2212.11690 --grep "Higuchi" | cut -c1-450 | head -8;  $P 2212.11690 --grep "7778" | cut -c1-450 | head -5; echo ---ZCH; $P 1002.2511 --lines 2100-2130 | cut -c1-300; $P 2506.15609 --lines 657-662 | cut -c1-700; echo --zen; grep -a -n -i "SWAP core" runs/zen.txt | cut -c1-400 | head -4
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=%22geometric+entanglement%22+qutrit&sort=mostrecent&size=15" | python3 -I -c "import json,sys;[print(h['id'],h['metadata']['publication_date'],h['metadata']['title'][:110]) for h in json.load(sys.stdin)['hits']['hits']]"
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=%22four+qutrits%22&sort=mostrecent&size=15" | python3 -I -c "import json,sys;[print(h['id'],h['metadata']['publication_date'],h['metadata']['title'][:110]) for h in json.load(sys.stdin)['hits']['hits']]"
python3 -I /TOOLS/list_issues.py PC-10484 | head -5

description:
Read the exact quoted passages and query Zenodo and the issue list
````

### TOOL CALL WebSearch  2026-12-25T08:19:57

````
query:
"four-qubit" states maximal geometric entanglement 7/9 one-parameter family singlet pairings Higuchi-Sudbery generalization SU(3) singlets four qutrits "geometric measure"

mode:
standard
````

### TOOL RESULT  2026-12-25T08:20:02

````
676: is of the form $\ket{\text{Address}|\text{Entry}}$.
  677: The state ( 14 ), distinguished by the AME property of maximal correlations for all three symmetric partitions,
  678: 
  679: is also conjectured [ 177 ]
  680: to provide maximal geometric entanglement,
  681: defined by the geodesic distance to the set of
  682: separable pure states.
  683: However, this property is not
  684: universal: it does not hold for
  685: AME$(4,d)$ with $d=4$ and $6$,
  686: as in these cases states with larger geometric entanglement were found [ 177 ] .
  687: 
  688: Alternatively, to find an AME(4,3) state, one can use another tool
 2147: determined by a $2-$unitary permutation matrix $P_{9}$,
 2148: contains a superposition of 9 states of computational basis, it belongs to the class of minimal support AME states.
 2149: It is conjectured
 2150: that this state provides maximal
 2151: geometric entanglement among all states of the
 2152: four-qutrit system [ 177 ] ,
 2153: which is not the case in other dimensions.
 2154: 
---HS
  255: ## 3 A Maximally Entangled Four-qubit State?
  256: 
  257: Given that a four-qubit state cannot have maximal entropy of entanglement
  258: for every two-qubit subset, we now ask what is the greatest possible
  259: average for such entropies, i.e. we seek to maximise
  260: 
  261: $\displaystyle\langle E_{2}\rangle$
  262: $\displaystyle=\tfrac{1}{6}(E_{AB}+E_{AC}+E_{AD}+E_{BC}+E_{BD}+E_{CD})$
  263: 
  264: $\displaystyle=\tfrac{1}{3}(E_{AB}+E_{AC}+E_{AD}).$
  265: 
  266: The second equality holds because complementary pairs have equal entropy.
  267: 
  268: We have not been able to solve this problem analytically. We will
  269: adopt a heuristic approach, using an (indefensible) analogy with the
  270: two-qubit system to obtain a candidate maximally entangled state and then
  271: showing that $\langle E_{2}\rangle$ is indeed stationary at this state and appears to
  272: be maximal.
  273: 
  274: Maximally entangled states of two qubits like ( 1.1 ) are
  275: often referred to as “singlet” states, since an example of such a state
  276: is the state of two spin-$\tfrac{1}{2}$ particles with zero total
  277: angular momentum. This description is not invariant under local unitary
  278: transformations, which need not preserve the total angular momentum.
  279: Nevertheless, let us take this as a hint in investigating four-qubit
  280: states. A system of four spin-$\tfrac{1}{2}$ particles has two independent
  281: singlet states. The most symmetric combination of these, in the sense
  282: that all of its two-qubit density matrices are unitarily equivalent, is
  283: locally equivalent to
  284: 
  285: $|M_{4}\rangle=\frac{1}{\sqrt{6}}\left[|0011\rangle+|1100\rangle+\omega(|1010\rangle+|0101\rangle)+\omega^{2}(|1001\rangle+|0110\rangle)\right],$
  286: 
  287: where $\omega=e^{2\pi i/3}$,
  288: or to $|\overline{M}_{4}\rangle$, the complex conjugate of $|M_{4}\rangle$ in the
  289: computation basis.
  290: Note that this state is not symmetric
---2212
   92: The concept of “genuine” entanglement means that the state is inseparable across all possible bi-partitions i.e., each qubit is entangled with all other qubits. Mathematically, genuinely entangled pure states cannot be written as a tensor product of states across any bi-partition. For pure three-qub
  305: The following table summarizes the values of the entanglement measures $\mathcal{F}$ and $\mathcal{F}_{1}$ for specific quantum states, including the GHZ-state, W-state, four-qubit cluster state, and Higuchi-Sudbery state:
  845: Higuchi, A., Sudbery, A.: How entangled can two couples get?
---ZCH
 2100: state must be of this form if $N\geq 3$.
 2101: 
 2102: GM, REE and LGR of $\rho_{d,N}$ are all non-additive if $d\geq 3$ and
 2103: $2\leq N\leq d$. Moreover, REE (LGR) of $\rho_{d,N}^{\otimes 2}$ is
 2104: almost equal to REE (LGR) of $\rho_{d,N}$ if $d\gg 1$.
 2105: 
 2106: When $d=N$, $\rho_{d,N}=P_{d,N}=|\psi_{N-}\rangle\l
[... 4001 more characters cut ...]
````

### TOOL RESULT  2026-12-25T08:20:08

````
Web search results for query: ""four-qubit" states maximal geometric entanglement 7/9 one-parameter family singlet pairings Higuchi-Sudbery generalization SU(3) singlets four qutrits "geometric measure""

Links: [{"title":"Complete hierarchies of efficient approximations to problems in entanglement theory","url":"https://arxiv.org/pdf/quant-ph/0407135"},{"title":"Barycentric measure of quantum entanglement","url":"https://arxiv.org/pdf/1112.0437"},{"title":"The Entanglement Content of Quantum Measurement Bases","url":"https://arxiv.org/pdf/2608.21185"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/0905.3791"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/0806.1314"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/quant-ph/0109033v1"},{"title":"Quantum Physics","url":"https://arxiv.org/abs/0905.3791v4"},{"title":"Geometric Quantum Mechanics","url":"https://arxiv.org/pdf/quant-ph/9906086"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/0905.3791"},{"title":"Hierarchies of Geometric Entanglement","url":"https://arxiv.org/pdf/0712.4085"}]

The search didn't turn up a paper on four-qutrit SU(3)-singlet states, so the closest matches are four-qubit results.

- **One-parameter family:** A paper on complete hierarchies of entanglement approximations studies a one-parameter family of four-qubit states and notes that the geometric measure changes behavior at the singlet value p=2/3. Its endpoints give Λ² = 1/2 and 1/4. (We calculate the geometric measure of entanglement also for the following one parameter family of state vectors; It is interesting to note that at the singlet value p=2/3, the behavior of the geometric measure changes.)
- **The 7/9 figure:** A recent paper gives the universal lower bound Λ² ≥ 2/9 for four-qubit pure states, with the state |M₄⟩ attaining it. Since a smaller value of Λ² means larger geometric entanglement, the 7/9 value in your query likely corresponds to 1 − 2/9 under a convention where E_G = 1 − Λ². I haven't confirmed that convention against a source.
- **Maximality status:** The same paper says the state is a proven local maximum, and Gour and Wallach proved global maximality within the 1-uniform family; its unrestricted global maximality remains conjectural.

I didn't find a source on the Higuchi-Sudbery generalization or four-qutrit SU(3) singlets. A more specific search on those terms would be needed.


````

### TOOL CALL Bash  2026-12-25T08:20:13

````
command:
cd /WORK
P="python3 -I /TOOLS/read_paper.py"
$P 2608.21185 --grep "2/9|\{2\}\{9\}|M_\{4\}|M_4" 2>&1 | cut -c1-700 | head -14; echo ----; $P quant-ph/0407135 --grep "one parameter family|singlet" 2>&1 | cut -c1-900 | head -8
$P 2608.21185 --grep "qutrit" 2>&1 | cut -c1-300 | head -12
curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/25597708 | python3 -I -c "import json,sys,re;h=json.load(sys.stdin);print(re.sub('<[^>]+>',' ',h['metadata'].get('description',''))[:900]);print([f['key'] for f in h['files']])"

description:
Read four-qubit family passages and the newest Zenodo note's abstract
````

### TOOL RESULT  2026-12-25T08:20:16

````
----
  142: numerical evidence that every state of three qubits or of two qutrits is
 Working notes and scripts. Restricted while the project is in progress. 
[]
````

### TOOL CALL Bash  2026-12-25T08:20:20

````
command:
cd /WORK
P="python3 -I /TOOLS/read_paper.py"
$P 2608.21185 2>&1 | cut -c1-600 | head -40; for w in "four-qubit" "frac" "Gour" "family of state"; do echo "== $w"; $P 2608.21185 --grep "$w" 2>&1 | cut -c1-350 | head -6; done
echo; $P quant-ph/0407135 2>&1 | cut -c1-300 | head -12; for w in "following one" "0110" "behavior of the geometric"; do echo "== $w"; $P quant-ph/0407135 --grep "$w" 2>&1 | cut -c1-600 | head -6; done

description:
Locate the four-qubit value and family passages
````

### TOOL RESULT  2026-12-25T08:20:20

````
cache file: /PAPERS/2608.21185.txt (3272 lines)
# The Entanglement Content of Quantum Measurement Bases

arXiv:2608.21185 (fetched 2026-12-25)

## Abstract

Bell-state measurements are essential ingredients in many protocols for quantum information processing, ranging from quantum teleportation and dense coding to entanglement distribution in quantum networks. Their power relies on the fact that they are measurements in an entangled basis of a two-particle system and that the used Bell-state basis can be generated from a single Bell state by local unitary transformations. How can these measurements be generalized to more particles? We develop a general framework for this state-to-measurement problem: We introduce a hierarchy of classes of measurem

Full text source: arxiv html

section headings:
   11: # The Entanglement Content of Quantum Measurement Bases
   23: ###### Abstract
   42: ## I Introduction
  268: ## II Local-unitary orbits and encoder structures
  289: ###### Definition 1 (Iso-entangled basis) .
  294: ###### Definition 2 (Local encoding) .
  323: ###### Definition 3 (Encoder structures) .
  395: ### II.1 Independent choices and LME states
  399: ###### Theorem 4 (Kruszyńska–Kraus [ 35 ] ) .
  427: ### II.2 Graph-state notation
  473: ## III Commuting-reflection encoders: an exact graph-basis characterization
  484: ###### Lemma 5 (Alignment of commuting product reflections) .
  494: ###### Proof.
  533: ###### Theorem 6 (Characterization of commuting-reflection encodings) .
  596: ###### Proof.
  697: ## IV Separating the encoder classes:
  706: ### IV.1 The $W$ state:
  724: ###### Proposition 7 (A commuting-reflection $W$ basis) .
  757: ###### Corollary 8 .
  763: ###### Proof.
  774: ###### Remark 9 (A four-qubit witness for the first separation) .
  787: ### IV.2 The $M_{4}$ basis: exact encoding and
  827: ###### Proposition 10 (The $M_{4}$ basis) .
  835: ###### Proof.
  942: ###### Proposition 11 (The $M_{4}$ separator) .
 1029: ## V A four-qubit obstruction to unrestricted local encoding
 1140: ###### Theorem 12 (Non-universality of local encodings) .
 1155: ### V.1 The 1-uniform test family
== four-qubit
  148: [ 59 ] . Interestingly, their explicit four-qubit candidate turns out
  176: $\mathbb{CP}^{15}$ : four-qubit pure states $E_{\mathrm{I}}=\mathrm{LME}$ $E_{\mathrm{CR}}$ $E_{\mathrm{gen}}$ $\mathcal{Z}_{4}$ 1-uniform $\ket{W_3}\!\otimes\!\ket{0}$ $\ket{M_4}$ $\ket{\Psi_{\mathrm{ex}}}$ $E_{\mathrm{I}}^{(4)}\subsetneq E_{\mathrm{CR}}^{(4)}\subsetneq E_{\mathrm{gen}}^{(4)}\subse
  177: Figure 1: The four-qubit encoding hierarchy
  205: Bell-basis motivation, we consider the four-qubit Higuchi–Sudbery state $M_{4}$ [ 30 ] which can be considered to be
  206: the maximally entangled four-qubit state [ 14 , 23 ] , e.g., in terms of
  208: we construct a natural four-qubit analogue of the Bell basis: a complete
== frac
  312: $\frac{1}{N}\sum_{a=1}^{N}U_{a}\ket{\psi}\!\bra{\psi}U_{a}^{\dagger}=\frac{\mathds{1}}{N}.$
  412: $\ket{\psi}\stackrel{{\scriptstyle LU}}{{\sim}}\frac{1}{\sqrt{N}}\sum_{x\in\{0,1\}^{n}}e^{i\alpha_{x}}\ket{x};$
  555: $V\ket{\psi}=\frac{1}{\sqrt{N}}\sum_{b\in\{0,1\}^{n}}e^{i\beta_{b}}\ket{G_b}.$
  605: $\langle\psi|V^{\dagger}S_{a}^{\dagger}S_{a^{\prime}}V|\psi\rangle=\frac{1}{N}\sum_{b}(-1)^{(a\oplus a^{\prime})\cdot b}=\delta_{aa^{\prime}}.$
  674: $\displaystyle=C_{\mathcal{U}}\bigl(\ket{+}_{A}^{\otimes n}\otimes\ket{\psi}_{S}\bigr)=\frac{1}{\sqrt{N}}\sum_{a}\ket{a}_{A}\,U_{a}\ket{\psi}_{S}.$
  711: $\ket{W_3}=\frac{1}{\sqrt{3}}\left(\ket{001}+\ket{010}+\ket{100}\right)$
== Gour
 1995: G. Gour and N. R. Wallach (2010)
 2849: Gour and Wallach proved global maximality within the 1-uniform family; its
== family of state
 1710: family of states, this converts the orthogonality constraints into a

cache file: /PAPERS/quant_ph_0407135.txt (2322 lines)
# Complete hierarchies of efficient approximations to problems in entanglement theory

arXiv:quant-p
[... 508 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T08:20:23

````
command:
cd /WORK
P="python3 -I /TOOLS/read_paper.py"
$P 2608.21185 --lines 2836-2856 | cut -c1-400; $P quant-ph/0407135 --lines 1615-1675 | cut -c1-400
sed -n '560,585p' runs/zen.txt | cut -c1-160 | strings | head -30

description:
Read the four-qubit passages and the Zenodo definition
````

### TOOL RESULT  2026-12-25T08:20:23

````
2836: conclusion for every vector in the basis of Proposition 10 .
 2837: 
 2838: The original Higuchi–Sudbery criterion gives a related, but more nuanced,
 2839: extremal statement. A direct partial trace shows that every two-qubit
 2840: reduction of $\ket{M_4}$ has spectrum
 2841: $\{1/2,1/6,1/6,1/6\}$, and hence von Neumann entropy
 2842: 
 2843: $S(\rho_{jk})=1+\frac{1}{2}\log_{2}3.$
 2844: 
 2845: (67)
 2846: 
 2847: Higuchi and Sudbery proposed maximizing the average of this entropy over the
 2848: three inequivalent $2|2$ cuts. The state is a proven local maximum, and
 2849: Gour and Wallach proved global maximality within the 1-uniform family; its
 2850: unrestricted global maximality remains conjectural
 2851: [ 30 , 7 , 23 ] . By contrast, the associated
 2852: average linear entropy is globally maximized by $\ket{M_4}$: using the
 2853: definition without an additional normalization factor, each cut has
 2854: $1-\Tr(\rho_{jk}^2)=2/3$. This global optimizer is not unique
 2855: [ 23 ] .
 2856: 
 1615: B
 1616: 2
 1617: 12
 1618: 1819
 1619: 103.97 $s$
 1620: 
 1621: C
 1622: 2
 1623: 9
 1624: 714
 1625: 6.14 $s$
 1626: 
 1627: Table 1: Details of the relaxations in the three
 1628: numerical examples discussed above for one point
 1629: of each example. The provided CPU time refers
 1630: to a machine with a Intel Xeon Processor, 2.2 GHz, 1GB Ram, using
 1631: GloptiPoly 2.2e [ 45 ] , SeDuMi 1.05 [ 46 ] , and MatLab
 1632: 6.5.1.199709 (release 13).
 1633: In all cases $h=h_{\rm min}=2$, so that the
 1634: result was obtained after the first relaxation step.
 1635: 
 1636: ### IV.2 Geometric measure for 4-qubit states
 1637: 
 1638: We calculate the geometric measure of entanglement
 1639: also for the following one parameter family of state
 1640: vectors
 1641: 
 1642: $|\psi_{4}(p)\rangle=\sqrt{p}|\text{GHZ}^{\prime}\rangle-\sqrt{1-p}\,|\psi^{+}\rangle\otimes|\psi^{+}\rangle,$
 1643: 
 1644: (74)
 1645: 
 1646: where
 1647: 
 1648: $|\text{GHZ}^{\prime}\rangle=(|0011\rangle+|1100\rangle)/\sqrt{2},$
 1649: 
 1650: (75)
 1651: 
 1652: $|\psi^{+}\rangle=(|01\rangle+|10\rangle)/\sqrt{2}$, and
 1653: $p\in[0,1]$.
 1654: The state vector $|\psi_{4}(2/3)\rangle$ corresponds to
 1655: the 4-qubit singlet state, i.e., the state vector satisfying
 1656: 
 1657: $U^{\otimes 4}|\psi\rangle=|\psi\rangle$
 1658: 
 1659: (76)
 1660: 
 1661: for all unitary $U$ [ 48 ] . For the two individual states
 1662: in the above
 1663: superpositions in Eq. ( 74 ),
 1664: the geometric measure can be directly evaluated
 1665: [ 36 ] : For $p=1$ we find $\Lambda^{2}=1/2$, and for
 1666: $p=0$ we obtain
 1667: $\Lambda^{2}=1/4$ from $\Lambda^{2}_{\psi^{+}}=1/2$.
 1668: The numerical results for the geometric measure of entanglement
 1669: for other values of $p$ are plotted in
 1670: Fig. 2 .
 1671: 
 1672: Figure 2: The numerical values of the geometric measure of entanglement
 1673: $E$
 1674: of the family of states of Eq. ( 74 ).
 1675: 
 j e BD \( d \) i = 1
a;b =1
j a;b;a;b i ;
j U 2 \( d \) i := j e AD \( d \) i 
 j e BC \( d \) i = 1
a;b =1
j a;b;b;a i ;
and the antisymmetric one-sided SWAP core
j 	 + \( d \) i := j 
\( d \) i 
 j U 2 \( d \) i = 2
 a<b 
 ab i AB 
 ab i CD ; j 
 ab i := j a;b i 
 j b;a i
Because the
vectors fj 
 ab ig 1 
 a<b 
 d are orthonormal in C d
````

## ASSISTANT  2026-12-25T08:20:35

The citations check out and no public counterexample turned up. No issue on this problem has been posted yet. I'm now writing the verifier and the full proof.

### TOOL CALL Bash  2026-12-25T08:21:34

````
command:
cd /WORK
python3 -I /TOOLS/read_paper.py 2608.21185 --lines 2815-2836 | cut -c1-300
cat > out/state.json <<'E'
{"description": "psi = (1/sqrt(12)) * sum of sign * |a,b,c,d>, basis labels 0,1,2", "norm_squared_of_integer_tensor": 12,
 "entries": {"0101": 1, "0202": 1, "1010": 1, "1212": 1, "2020": 1, "2121": 1, "0110": -1, "0220": -1, "1001": -1, "1221": -1, "2002": -1, "2112": -1}}
E
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the four-qutrit counterexample. Run: python3 -I verify.py (inside out/).
Exact parts use integers, fractions, a rank modulo a prime (a lower bound for the rational rank) and sympy.
Floating parts are independent cross-checks of statements that are proved in proof.md."""
import json, os, random, sys, time
from fractions import Fraction as F
from itertools import product
import numpy as np, sympy as sp
os.chdir(os.path.dirname(os.path.abspath(__file__)))
T0 = time.time(); ok_all = True
def claim(n, tests, text):
    global ok_all
    bad = [k for k, v in tests.items() if not v]; ok_all &= not bad
    print(f"CLAIM {n}: {'PASS' if not bad else 'FAIL'}  {text}" + (f"  failed: {bad}" if bad else ""), flush=True)
    for k in tests: print(f"    [{'ok' if tests[k] else 'NO'}] {k}", flush=True)

# ---------- exact Gaussian rationals as pairs ----------
def mul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def add(x, y): return (x[0]+y[0], x[1]+y[1])
def cj(x): return (x[0], -x[1])
def ab2(x): return x[0]*x[0]+x[1]*x[1]
def scal(k, v): return [mul(k, x) for x in v]
def vadd(u, v): return [add(x, y) for x, y in zip(u, v)]
def vcj(v): return [cj(x) for x in v]
def dot(u, v):                       # bilinear, no conjugation
    r = (F(0), F(0))
    for x, y in zip(u, v): r = add(r, mul(x, y))
    return r
def n2(v): return sum(ab2(x) for x in v)
def XY(a, b, c, d): return mul(dot(a, c), dot(b, d)), mul(dot(a, d), dot(b, c))
def outer4(*v):
    r = [(F(1), F(0))]
    for w in v: r = [mul(x, y) for x in r for y in w]
    return r
P = 2**31-1
def rank_mod(M):
    A = np.array([[int(F(x).numerator) % P * pow(int(F(x).denominator), -1, P) % P for x in r] for r in M], dtype=np.int64); rk = 0
    for c in range(A.shape[1]):
        nz = np.nonzero(A[rk:, c])[0]
        if len(nz) == 0: continue
        q = rk+nz[0]; A[[rk, q]] = A[[q, rk]]; A[rk] = A[rk]*pow(int(A[rk, c]), -1, P) % P
        for i in np.nonzero(A[rk+1:, c])[0]+rk+1: A[i] = (A[i]-A[i, c]*A[rk]) % P
        rk += 1
        if rk == len(A): break
    return rk

# ---------- floating-point largest squared overlap (alternating maximisation from many starts) ----------
def smax(T, rng, N=400, it=250):
    V = [rng.normal(size=(N, m))+1j*rng.normal(size=(N, m)) for m in T.shape]
    S = ['Nb,Nc,Nd,abcd->Na', 'Na,Nc,Nd,abcd->Nb', 'Na,Nb,Nd,abcd->Nc', 'Na,Nb,Nc,abcd->Nd']
    V = [v/np.linalg.norm(v, axis=1, keepdims=True) for v in V]
    for _ in range(it):
        for k in range(4):
            x = np.einsum(S[k], *[V[j] for j in range(4) if j != k], T, optimize=True).conj()
            r = np.linalg.norm(x, axis=1); V[k] = x/r[:, None]
    return float(r.max()**2/np.linalg.norm(T)**2)
def XYf(d): I = np.eye(d); return np.einsum('ac,bd->abcd', I, I), np.einsum('ad,bc->abcd', I, I)
rng = np.random.default_rng(20261225); rnd = random.Random(20261225)
def gi(k=4): return (F(rnd.randint(-k, k)), F(rnd.randint(-k, k)))

# ================= CLAIM 1 =================
R3 = range(3); dl = lambda i, j: int(i == j); eps = lambda i, j, k: (i-j)*(j-k)*(k-i)//2
ent = {tuple(map(int, k)): v for k, v in json.load(open('state.json'))['entries'].items()}
t = {}
t["state.json is d_ac d_bd - d_ad d_bc, 12 entries of size 1, squared norm 12"] = len(ent) == 12 and sum(v*v for v in ent.values()) == 12 and all(
    ent.get(q, 0) == dl(q[0], q[2])*dl(q[1], q[3])-dl(q[0], q[3])*dl(q[1], q[2]) for q in product(R3, repeat=4))
t["epsilon contraction: sum_k e_kab e_kcd equals the tensor (gives Binet-Cauchy and Lagrange)"] = all(
    sum(eps(k, a, b)*eps(k, c, d) for k in R3) == ent.get((a, b, c, d), 0) for a, b, c, d in product(R3, repeat=4))
def cross(u, v): return [add(mul(u[(i+1) % 3], v[(i+2) % 3]), scal((-1, 0), [mul(u[(i+2) % 3], v[(i+1) % 3])])[0]) for i in R3]
good = True
for _ in range(200):
    a, b, c, d = [[gi() for _ in R3] for _ in range(4)]; x, y = XY(a, b, c, d); val = add(x, (-y[0], -y[1]))
    good &= val == dot(cross(a, b), cross(c, d)) and n2(cross(a, b)) == n2(a)*n2(b)-ab2(dot(vcj(a), b)) and ab2(val) <= n2(a)*n2(b)*n2(c)*n2(d)
t["form = (a x b).(c x d), Lagrange identity and bound by the norms (200 exact random instances)"] = good
t["|0,1,0,1> attains 1/12, so G = 11/12 > 8/9"] = F(ent[(0, 1, 0, 1)]**2, 12) == F(1, 12) and 1-F(1, 12) > F(8, 9)
t["1/3 - 1/sqrt(12) > 0.044 (exact: (1/3 - 0.044)^2 > 1/12)"] = (F(1, 3)-F(44, 1000))**2 > F(1, 12)
ame = {(i, j, (i+j) % 3, (2*i+j) % 3): 1 for i in R3 for j in R3}
def flat_ok(E, cut):                  # E/3 has reduced state I/9 on the cut
    o = [k for k in range(4) if k not in cut]; g = {}
    for q, v in E.items(): g.setdefault(tuple(q[k] for k in o), []).append((tuple(q[k] for k in cut), v))
    rho = {}
    for L in g.values():
        for (u, x), (w, y) in product(L, L): rho[u, w] = rho.get((u, w), 0)+x*y
    return all(rho.get((u, w), 0) == dl(u, w) for u in product(R3, repeat=2) for w in product(R3, repeat=2))
t["reference state: all three two-party marginals I/9 and overlap 1/9 at |0000>, so its G is 8/9"] = all(flat_ok(ame, c) for c in ((0, 1), (0, 2), (0, 3))) and ame[(0, 0, 0, 0)] == 1
t["negative control: the counterexample state itself is not absolutely maximally entangled"] = not flat_ok({k: v for k, v in ent.items()}, (0, 1))
Tf = np.zeros((3,)*4); [Tf.__setitem__(k, v) for k, v in ent.items()]
Af = np.zeros((3,)*4); [Af.__setitem__(k, v) for k, v in ame.items()]
s1, s2 = smax(Tf, rng, 2000, 200), smax(Af, rng, 2000, 200)
t[f"floating maximiser: state {s1:.9f} (1/12), reference {s2:.9f} (1/9)"] = abs(s1-1/12) < 1e-9 and abs(s2-1/9) < 1e-6
claim(1, t, "G(psi) = 11/12 > 8/9, and every unit state within 0.044 of psi also has G > 8/9")

# ================= CLAIM 2 =================
t = {}; good = True
for _ in range(150):                  # W = x a b^T - y b a^T, exact invariants for arbitrary x, y (also used in claim 3)
    d = rnd.randint(2, 5); a, b = [[gi() for _ in range(d)] for _ in range(2)]; x, y = gi(), gi()
    W = [[add(mul(x, mul(a[i], b[j])), mul((-y[0], -y[1]), mul(b[i], a[j]))) for j in range(d)] for i in range(d)]
    N, pp = n2(a)*n2(b), ab2(dot(vcj(a), b)); fro = sum(ab2(e) for r in W for e in r)
    good &= fro == (ab2(x)+ab2(y))*N-2*mul(x, cj(y))[0]*pp
    minors = sum(ab2(add(mul(W[i][k], W[j][l]), scal((-1, 0), [mul(W[i][l], W[j][k])])[0])) for i in range(d) for j in range(i) for k in range(d) for l in range(k))
    good &= minors == ab2(x)*ab2(y)*(N-pp)**2     # sum of squared 2x2 minors = (s1 s2)^2
t["|W|^2 and (s1 s2)^2 formulas for W = x a b^T - y b a^T (150 exact instances, d = 2..5)"] = good
p, C, m = sp.symbols('p C m', real=True); m0 = 2/(1+C)
t["perfect square: m^2 - 2m(1-pC) + (1-p)^2 = (p-(m-1))^2 at m = 2/(1+C)"] = sp.simplify(m0**2-2*m0*(1-p*C)+(1-p)**2-(p-(m0-1))**2) == 0
M = 2*(1-C); g = sp.expand(M**2-2*M*(1-p*C)+(1-p)**2)
t["C < 0: at M = 2(1-C) the same quadratic factors as (1-p)(1-p-4C(1-C)) >= 0"] = sp.expand(g-(1-p)*(1-p-4*C*(1-C))) == 0
t["norms: |X|^2 = |Y|^2 = d^2 and <X,Y> = d for d = 2..7"] = all((A*A).sum() == d*d == (B*B).sum() and (A*B).sum() == d for d in range(2, 8) for A, B in [XYf(d)])
def lam(d, deg): th = np.radians(deg); return (1/np.cos(th)**2 if deg <= 45 else 4*np.sin(th)**2)/(2*d*d-2*d*np.cos(2*th))
worst = 0
for d in (2, 3, 4):
    A, B = XYf(d)
    for deg in (0, 7, 15, 30, 40, 52, 70, 90):
        th = np.radians(deg); worst = max(worst, abs(smax(np.exp(1j*th)*A-np.exp(-1j*th)*B, rng, 300, 200)-lam(d, deg)))
t[f"floating maximiser agrees with the formula, d = 2,3,4 and 8 angles (largest error {worst:.1e})"] = worst < 1e-6
c = sp.symbols('c', real=True)
t["d = 3: overlap is 1/(12c(2-c)), c = cos^2 t, equal to 1/9 exactly at c = 1/2"] = sp.simplify(1/c/(18-6*(2*c-1))-1/(12*c*(2-c))) == 0 and set(sp.solve(sp.Eq(12*c*(2-c), 9), c)) == {sp.Rational(1, 2), sp.Rational(3, 2)}
t["negative control: t = 50 degrees, d = 3 does not beat 1/9"] = lam(3, 50) > 1/9
w = np.exp(2j*np.pi/3); hs = np.zeros((2,)*4, complex)
for k, v in {'0011': 1, '1100': 1, '1010': w, '0101': w, '1001': w*w, '0110': w*w}.items(): hs[tuple(map(int, k))] = v
A, B = XYf(2); e = np.array([[0, 1], [-1, 0]]); Q = np.einsum('abcd,ce,df->abef', np.exp(1j*np.pi/6)*A-np.exp(-1j*np.pi/6)*B, e, e)
t["d = 2, t = 30 degrees is locally equivalent to the Higuchi-Sudbery state or its conjugate, overlap 2/9"] = max(abs(np.vdot(h, Q)) for h in (hs, hs.conj()))/np.linalg.norm(hs)/np.linalg.norm(Q) > 1-1e-12 and abs(lam(2, 30)-2/9) < 1e-12
claim(2, t, "exact G for e^{it} d_ac d_bd - e^{-it} d_ad d_bc, all d >= 2. For d = 3 it exceeds 8/9 exactly when |t| < 45 degrees")

# ================= CLAIM 3 =================
t = {}; d = sp.symbols('d', positive=True)
h = (1+C)*(d-C)
t["C >= 0: derivative of (1+C)(d-C) is d-1-2C (>= 0 on [0,1] for d >= 3), value 2(d-1) at C = 1"] = sp.expand(sp.diff(h, C)-(d-1-2*C)) == 0 and sp.expand(h.subs(C, 1)-2*(d-1)) == 0
t["d = 2: (1+C)(2-C) = 9/4 - (C-1/2)^2, so the least overlap is 1/(2*9/4) = 2/9"] = sp.expand(h.subs(d, 2)-sp.Rational(9, 4)+(C-sp.Rational(1, 2))**2) == 0
t["C < 0: (1-C)/(d(d-C)) - 1/d^2 = -C(d-1)/(d^2(d-C)) >= 0"] = sp.simplify((1-C)/(d*(d-C))-1/d**2+C*(d-1)/(d**2*(d-C))) == 0
A2, B2 = XYf(2); A3, B3 = XYf(3); lo2 = lo3 = 9
for _ in range(60):
    x, y = rng.normal(size=2)@[1, 1j], rng.normal(size=2)@[1, 1j]
    lo2 = min(lo2, smax(x*A2-y*B2, rng, 60, 150)); lo3 = min(lo3, smax(x*A3-y*B3, rng, 60, 150))
t[f"60 random invariant states: least overlap d=2 {lo2:.5f} (>= 2/9), d=3 {lo3:.5f} (>= 1/12)"] = lo2 > 2/9-1e-6 and lo3 > 1/12-1e-6
t["negative control: for d = 2 the t = 0 state is not optimal (1/4 > 2/9)"] = lam(2, 0) > 2/9+1e-3
claim(3, t, "among all states x d_ac d_bd - y d_ad d_bc the largest G is 1-1/(2d(d-1)) for d >= 3 and 7/9 for d = 2")

# ================= CLAIM 4 =================
t = {}; E = np.array([[[eps(k, a, b) for b in R3] for a in R3] for k in R3])
t["epsilon_k have squared norm 2 and are orthogonal (exact integers)"] = (np.einsum('kab,lab->kl', E, E) == 2*np.eye(3, dtype=int)).all()
worst = 0; low = 9
for _ in range(12):
    M_ = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)); M_ /= np.linalg.norm(M_); val = np.linalg.svd(M_, compute_uv=0)[0]**2/4
    worst = max(worst, abs(smax(np.einsum('kl,kab,lcd->abcd', M_, E, E)/2, rng, 300, 150)-val)); low = min(low, val)
t[f"overlap = s_max(M)^2/4 for 12 random M (error {worst:.1e}), least {low:.5f} >= 1/12"] = worst < 1e-6 and low >= 1/12
claim(4, t, "psi has the largest G among states antisymmetric in parties (1,2) and in (3,4), unique up to local unitaries")

# ================= CLAIM 5 =================
t = {}
def refl():                            # rational unitary 1 - 2 w w^*/|w|^2
    w = [gi(3) for _ in R3]
    while n2(w) == 0: w = [gi(3) for _ in R3]
    k = F(2)/n2(w); return [[add((F(dl(i, j)), F(0)), mul((-k, F(0)), mul(w[i], cj(w[j])))) for j in R3] for i in R3]
def pair():
    U, V = refl(), refl(); cols = [[dot(U[i], [V[k][j] for k in R3]) for i in R3] for j in (0, 1)]; return cols
UN = [(F(3, 5), F(4, 5)), (F(0), F(1)), (F(1), F(0)), (F(-4, 5), F(3, 5)), (F(5, 13), F(12, 13)), (F(-8, 17), F(-15, 17))]
CS = [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(1), F(0)), (F(15, 17), F(-8, 17)), (F(0), F(1))]
def cd(a, b, z, co, si): return vadd(scal((co, F(0)), vcj(a)), scal(mul((si, F(0)), z), vcj(b))), vadd(scal((co, F(0)), vcj(b)), scal(mul((-si, F(0)), cj(z)), vcj(a)))
row = lambda v: [x[0] for x in v]+[-x[1] for x in v]      # real functional zeta -> Re zeta(a,b,c,d)
rows0, rows1, good, gexp = [], [], True, True
for n in range(200):
    a, b = pair(); z = UN[n % 6]
    if n < 90 or True:
        c1, d1 = cd(a, b, z, F(1), F(1)); c2, d2 = cd(a, b, z, F(-1), F(1))        # sqrt2 times (c,d) and its beta-derivative at 45 degrees
        rows0.append(row(outer4(a, b, c1, d1))); rows1.append(row(vadd(outer4(a, b, c2, d1), outer4(a, b, c1, d2))))
    co, si = CS[n % 5]; c_, d_ = cd(a, b, z, co, si); x, y = XY(a, b, c_, d_); tt = 2*co*si; xx = co*co-si*si
    good &= n2(a) == n2(b) == n2(c_) == n2(d_) == 1 and add(x, (-y[0], -y[1])) == (1, 0) and add(x, y) == (xx, 0)
    tau = F(rnd.randint(-9, 9), 10); mu = mul((F(0), tt), z); de = mul((F(0), -tt), cj(z)); T_ = (tau, F(0))
    b_, dd = vadd(b, scal(mul(T_, mu), a)), vadd(d_, scal(mul(T_, de), c_)); x, y = XY(a, b_, c_, dd); S0 = add(x, y)
    r2 = mul(mu, de); s2 = mul(dot(a, c_), dot(a, c_))        # tau^2 term of S: 2 mu delta (a.c)^2
    want = add((xx, F(0)), add((F(0), -2*tau*tt*tt), scal((2*tau*tau, F(0)), [mul(r2, s2)])[0]))
    gexp &= add(x, (-y[0], -y[1])) == (1, 0) and S0 == want and n2(b_) == n2(dd) == 1+tau*tau*tt*tt
t["maximiser family: unit vectors, T = 1, S = cos 2B (200 exact instances)"] = good
t["sheared test vectors: T = 1, S = x - 2i tau t^2 + 2 tau^2 mu delta (a.c)^2, squared norms 1+tau^2 t^2 (200 exact instances)"] = gexp
r0, r1 = rank_mod(rows0), rank_mod(rows0+rows1)
t[f"rank of maximisers at B = 45 degrees with their B-derivatives is at least 136 (found {r1})"] = r1 == 136
t[f"negative control: without the derivatives the rank is only {r0}"] = r0 < 136
A, B = [q.astype(int) for q in XYf(3)]; Ti, S = A-B, A+B; tang = []; H0 = []
ri = lambda R, I: list(map(int, R.ravel()))+list(map(int, I.ravel()))
for k in range(4):
    for i, j in product(R3, R3):
        for kind in (0, 1):
            Hr = np.zeros((3, 3), int); Hi = np.zeros((3, 3), int)
            if kind == 0: Hr[i, j] = Hr[j, i] = 1
            elif i < j: Hi[i, j] = 1; Hi[j, i] = -1
            else: continue
            ap = lambda H: np.moveaxis(np.tensordot(H, Ti, axes=(1, k)), 0, k)
            tang.append(ri(-ap(Hi), ap(Hr)))             # i H_k T
iS = ri(0*S, S); r_t, r_ts = rank_mod(tang), rank_mod(tang+[iS])
t[f"local-unitary tangent space has rank {r_t} (25), with iS {r_ts} (26 = 162 - 136)"] = (r_t, r_ts) == (25, 26)
t["iS is orthogonal to the tangent space (exact integers)"] = all(sum(x*y for x, y in zip(v, iS)) == 0 for v in tang)
t["tangent space and iS vanish on the maximisers (exact, 40 instances)"] = all(sum(x*y for x, y in zip(v, r)) == 0 for v in tang+[iS] for r in rows0[:20]+rows1[:20])
t["|S|^2 = 24, <T,S> = 0"] = (S*S).sum() == 24 and (Ti*S).sum() == 0
low = 9
for k in range(60):
    e_ = rng.normal(size=(3,)*4)+1j*rng.normal(size=(3,)*4); r = 10**rng.uniform(-2.5, -.7)
    if k % 2: th = r; Z = np.exp(1j*th)*XYf(3)[0]-np.exp(-1j*th)*XYf(3)[1]; Z = Z+e_/np.linalg.norm(e_)*th**2
    else: Z = Tf/12**.5+r*e_/np.linalg.norm(e_)
    low = min(low, smax(Z, rng, 150, 120)-1/12)
t[f"60 random nearby states, half of them along the flat direction: overlap - 1/12 >= {low:.2e} > 0"] = low > 0
claim(5, t, "psi is a strict local maximum of G modulo local unitaries")
print(f"time {time.time()-T0:.0f} s"); print("ALL CLAIMS PASS" if ok_all else "SOME CLAIM FAILED"); sys.exit(0 if ok_all else 1)
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-230 check_output.txt

description:
Write the verifier and run it

timeout:
300000
````

### TOOL RESULT  2026-12-25T08:21:56

````
2815: 
 2816: $\displaystyle\ket{M_4}$
 2817: $\displaystyle=\frac{1}{\sqrt{2}}\left(\ket{\phi_1}\ket{1}+\ket{\phi_2}\ket{0}\right),$
 2818: 
 2819: (66)
 2820: 
 2821: $\displaystyle\ket{\phi_1}$
 2822: $\displaystyle=\frac{1}{\sqrt{3}}\left(\ket{001}+\omega\ket{010}+\omega^{2}\ket{100}\right),$
 2823: 
 2824: $\displaystyle\ket{\phi_2}$
 2825: $\displaystyle=\frac{1}{\sqrt{3}}\left(\ket{110}+\omega\ket{101}+\omega^{2}\ket{011}\right).$
 2826: 
 2827: The vectors $\ket{\phi_1},\ket{\phi_2}$ span the three-qubit chiral
 2828: subspace. It was proven that every normalized state in
 2829: this subspace has maximal squared product overlap $4/9$
 2830: [ 13 ] . Contracting the fourth qubit of $\ket{M_4}$
 2831: with any normalized state therefore leaves, up to the factor $1/\sqrt{2}$,
 2832: a normalized vector in this subspace. Hence
 2833: $\Lambda^{2}(M_{4})=(1/2)(4/9)=2/9$. Together with the universal lower bound
 2834: above, this shows that $\ket{M_4}$ globally maximizes the geometric measure
 2835: of four-qubit entanglement. Local-unitary invariance gives the same
 2836: conclusion for every vector in the basis of Proposition 10 .

real	0m21.662s
user	0m21.575s
sys	0m0.068s
exit 0
CLAIM 1: PASS  G(psi) = 11/12 > 8/9, and every unit state within 0.044 of psi also has G > 8/9
    [ok] state.json is d_ac d_bd - d_ad d_bc, 12 entries of size 1, squared norm 12
    [ok] epsilon contraction: sum_k e_kab e_kcd equals the tensor (gives Binet-Cauchy and Lagrange)
    [ok] form = (a x b).(c x d), Lagrange identity and bound by the norms (200 exact random instances)
    [ok] |0,1,0,1> attains 1/12, so G = 11/12 > 8/9
    [ok] 1/3 - 1/sqrt(12) > 0.044 (exact: (1/3 - 0.044)^2 > 1/12)
    [ok] reference state: all three two-party marginals I/9 and overlap 1/9 at |0000>, so its G is 8/9
    [ok] negative control: the counterexample state itself is not absolutely maximally entangled
    [ok] floating maximiser: state 0.083333333 (1/12), reference 0.111111111 (1/9)
CLAIM 2: PASS  exact G for e^{it} d_ac d_bd - e^{-it} d_ad d_bc, all d >= 2. For d = 3 it exceeds 8/9 exactly when |t| < 45 degrees
    [ok] |W|^2 and (s1 s2)^2 formulas for W = x a b^T - y b a^T (150 exact instances, d = 2..5)
    [ok] perfect square: m^2 - 2m(1-pC) + (1-p)^2 = (p-(m-1))^2 at m = 2/(1+C)
    [ok] C < 0: at M = 2(1-C) the same quadratic factors as (1-p)(1-p-4C(1-C)) >= 0
    [ok] norms: |X|^2 = |Y|^2 = d^2 and <X,Y> = d for d = 2..7
    [ok] floating maximiser agrees with the formula, d = 2,3,4 and 8 angles (largest error 3.9e-16)
    [ok] d = 3: overlap is 1/(12c(2-c)), c = cos^2 t, equal to 1/9 exactly at c = 1/2
    [ok] negative control: t = 50 degrees, d = 3 does not beat 1/9
    [ok] d = 2, t = 30 degrees is locally equivalent to the Higuchi-Sudbery state or its conjugate, overlap 2/9
CLAIM 3: PASS  among all states x d_ac d_bd - y d_ad d_bc the largest G is 1-1/(2d(d-1)) for d >= 3 and 7/9 for d = 2
    [ok] C >= 0: derivative of (1+C)(d-C) is d-1-2C (>= 0 on [0,1] for d >= 3), value 2(d-1) at C = 1
    [ok] d = 2: (1+C)(2-C) = 9/4 - (C-1/2)^2, so the least overlap is 1/(2*9/4) = 2/9
    [ok] C < 0: (1-C)/(d(d-C)) - 1/d^2 = -C(d-1)/(d^2(d-C)) >= 0
    [ok] 60 random invariant states: least overlap d=2 0.22504 (>= 2/9), d=3 0.08443 (>= 1/12)
    [ok] negative control: for d = 2 the t = 0 state is not optimal (1/4 > 2/9)
CLAIM 4: PASS  psi has the largest G among states antisymmetric in parties (1,2) and in (3,4), unique up to local unitaries
    [ok] epsilon_k have squared norm 2 and are orthogonal (exact integers)
    [ok] overlap = s_max(M)^2/4 for 12 random M (error 3.1e-16), least 0.14385 >= 1/12
CLAIM 5: PASS  psi is a strict local maximum of G modulo local unitaries
    [ok] maximiser family: unit vectors, T = 1, S = cos 2B (200 exact instances)
    [ok] sheared test vectors: T = 1, S = x - 2i tau t^2 + 2 tau^2 mu delta (a.c)^2, squared norms 1+tau^2 t^2 (200 exact instances)
    [ok] rank of maximisers at B = 45 degrees with their B-derivatives is a
[... 480 more characters cut ...]
````

## ASSISTANT  2026-12-25T08:22:06

All five claims pass in 22 s. I'm writing the proof and the other deliverables now.

### TOOL CALL Bash  2026-12-25T08:23:13

````
command:
cd /WORK
awk 'NR<2836 && /^#+ /{l=$0} END{print l}' /PAPERS/2608.21185.txt
cat runs/gs/s*.log > out/runs/search_random.log; cat runs/sy/y*.log > out/runs/search_symmetric.log; cp runs/rank.log out/runs/rank_exact.log
awk '{print $3}' out/runs/search_random.log | sort -n | head -1; awk '{print $3}' out/runs/search_symmetric.log | sort -n | awk 'NR==1{print} $1<0.0834{k++} $1<0.083333{j++} END{print NR,k,j+0}'
wc -l out/runs/*.log; du -sh out/runs
cat > out/proof.md <<'E'
# Four qutrits: 8/9 is not the maximal geometric entanglement

## 0. Setting

For a tensor $\varphi$ in $(\mathbb C^d)^{\otimes 4}$ and vectors $a,b,c,d$ write
$\varphi(a,b,c,d)=\sum\varphi_{ijkl}a_ib_jc_kd_l$ (no conjugation), $|\varphi|$ for the Euclidean norm, and
$\sigma(\varphi)=\max|\varphi(a,b,c,d)|$ over unit vectors. The complex conjugates of unit vectors are all unit vectors, so
the largest squared overlap of a unit state $\varphi$ with a product state is $\sigma(\varphi)^2$, and
$G(\varphi)=1-\sigma(\varphi)^2$. For general $\varphi\ne0$ put $m(\varphi)=\sigma(\varphi)^2/|\varphi|^2$.
The function $\sigma$ is a norm and is invariant under local unitaries. The dot product $u\cdot v=\sum u_iv_i$ is bilinear.
$\langle u,v\rangle=\sum\bar u_iv_i$.

The letter $d$ is the local dimension or the fourth vector, as the context shows. Define
$$X_{abcd}=\delta_{ac}\delta_{bd},\quad Y_{abcd}=\delta_{ad}\delta_{bc},\quad T=X-Y,\quad S=X+Y.$$
Then $X(a,b,c,d)=(a\cdot c)(b\cdot d)$ and $Y(a,b,c,d)=(a\cdot d)(b\cdot c)$. Counting entries gives $|X|^2=|Y|^2=d^2$ and
$\langle X,Y\rangle=d$. For $d=3$: $|T|^2=12$, $|S|^2=24$, $\langle T,S\rangle=0$.

The counterexample is $\psi=T/\sqrt{12}$ for $d=3$. It has 12 nonzero amplitudes $\pm1/\sqrt{12}$.

## 1. Claim 1: $G(\psi)=11/12>8/9$

**Theorem 1.** For $d=3$, $\sigma(T)=1$. So $G(\psi)=11/12$, and the answer to the question is no.
Every unit state $\varphi$ with $|\varphi-\psi|\le 0.044$ also has $G(\varphi)>8/9$.

*Proof.* The identity $\sum_k\varepsilon_{kab}\varepsilon_{kcd}=\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc}$ gives
$T(a,b,c,d)=(a\times b)\cdot(c\times d)$. Cauchy-Schwarz gives $|T(a,b,c,d)|\le|a\times b|\,|c\times d|$. The Lagrange identity
$|a\times b|^2=|a|^2|b|^2-|\langle a,b\rangle|^2$ bounds both factors by 1 for unit vectors. The basis vectors $(e_0,e_1,e_0,e_1)$ give
$T=1$. Hence $\sigma(T)=1$ and $m(T)=1/12<1/9$.
For the second statement, $\sigma(\varphi)\le\sigma(\psi)+\sigma(\varphi-\psi)\le 1/\sqrt{12}+0.044<1/3$. $\square$

## 2. Claim 2: a one-parameter family with an exact value

**Lemma 2.** Let $x,y\in\mathbb C$, let $a,b\in\mathbb C^d$ be unit vectors, $p=|\langle a,b\rangle|^2$, and $W=x\,ab^T-y\,ba^T$.
Then $W$ has rank at most 2, and its two largest singular values satisfy
$$s_1^2+s_2^2=|x|^2+|y|^2-2p\,\mathrm{Re}(x\bar y),\qquad s_1s_2=|xy|(1-p).$$
*Proof.* The squared Frobenius norms of $ab^T$ and $ba^T$ are 1 and their inner product is $\langle ba^T,ab^T\rangle=\langle b,a\rangle\langle a,b\rangle=p$. This gives
the first formula. For the second write $W=AJA^T$ with $A=[a\ b]$ ($d\times2$) and $J=\begin{pmatrix}0&x\\-y&0\end{pmatrix}$.
Write $A=QR$ with $Q$ having orthonormal columns and $R$ of size $2\times 2$. Then $W=Q(RJR^T)Q^T$ has the singular values of $RJR^T$ (and zeros), and
$|\det(RJR^T)|=|\det R|^2|\det J|=\det(A^*A)\,|xy|=(1-p)|xy|$. $\square$

For fixed $a,b$ the maximum of $|(xX-yY)(a,b,c,d)|=|c^TWd|$ over unit $c,d$ is $s_1$. So
$$\sigma(xX-yY)^2=\max_{0\le p\le1}\Big(h+\sqrt{h^2-|xy|^2(1-p)^2}\Big),\quad h=\tfrac12\big(|x|^2+|y|^2\big)-p\,\mathrm{Re}(x\bar y),\tag{1}$$
because every $p\in[0,1]$ occurs (here $d\ge2$). The root is real since $h=(s_1^2+s_2^2)/2\ge s_1s_2$.

**Theorem 2.** Let $d\ge2$, $|t|\le\pi/2$ and $T_t=e^{it}X-e^{-it}Y$. Then $|T_t|^2=2d^2-2d\cos2t$ and
$$\sigma(T_t)^2=\frac1{\cos^2t}\ \ (|t|\le\pi/4),\qquad \sigma(T_t)^2=4\sin^2t\ \ (\pi/4\le|t|\le\pi/2).$$
For $d=3$ this gives $m(T_t)=1/(12c(2-c))$ with $c=\cos^2t\ge\frac12$, and $G>8/9$ holds exactly for $|t|<\pi/4$.

*Proof.* The norm is $d^2+d^2-2\,\mathrm{Re}(e^{2it})\,d$. Put $C=\cos2t$. In (1) we have $|xy|=1$ and $h=1-pC$. A number $m\ge h$ satisfies
$m\ge h+\sqrt{h^2-(1-p)^2}$ if and only if $q(m)=m^2-2mh+(1-p)^2\ge0$.

*Case $C\ge0$.* Let $m=2/(1+C)=1/\cos^2t$. Then $m\ge1\ge h$. Since $mC-1=-(m-1)$,
$$q(m)=p^2+2p(mC-1)+(m-1)^2=\big(p-(m-1)\big)^2\ge0 .$$
So $\sigma^2\le m$. At $p=m-1=\tan^2t\in[0,1]$ we have $q(m)=0$, so $m$ is a root of $q$ with $m\ge h$, which is the larger root. Hence $\sigma^2=m$.

*Case $C<0$.* Let $m=2(1-C)=4\sin^2t$. Then $m-h=1-(2-p)C>0$ and $q(m)=(1-p)\big(1-p-4C(1-C)\big)\ge0$. At $p=1$ the value in (1) is
$2h=2(1-C)=m$. Hence $\sigma^2=m$.

For $d=3$ and $c=\cos^2t\ge\frac12$: $|T_t|^2=18-6(2c-1)=12(2-c)$, so $m(T_t)=1/(12c(2-c))$. This is below $1/9$ exactly when $c(2-c)>3/4$, that is
$c>1/2$. For $c\le\frac12$: $m(T_t)=4(1-c)/(12(2-c))=(1-c)/(3(2-c))$, which decreases in $c$ and equals $1/9$ at $c=\frac12$, so it is at least $1/9$. $\square$

*Remark.* For $d=2$ and $t=\pi/6$ the value is $2/9$. Applying the matrix $\varepsilon$ to parties 3 and 4 turns $T_{\pi/6}$ into a multiple of the
Higuchi-Sudbery state (or its conjugate). So the known four-qubit state and the state $\psi$ belong to the same family. The value $2/9$ of that state is known.

## 3. Claim 3: optimality among the invariant states

The tensors $xX-yY$ are exactly the tensors fixed by all $U\otimes U\otimes\bar U\otimes\bar U$, $U\in U(d)$. (Reading a tensor as an operator on
$\mathbb C^d\otimes\mathbb C^d$, this is the commutant of $\{U\otimes U\}$, which is spanned by the identity and the swap by Schur-Weyl duality.)

**Theorem 3.** Let $(x,y)\neq(0,0)$. For $d\ge3$, $m(xX-yY)\ge\frac1{2d(d-1)}$, with equality for $x=y$. For $d=2$, $m(xX-yY)\ge\frac29$, with equality for $t=\pi/6$.

*Proof.* Scale so that $|x|^2+|y|^2=2$, and put $C=\mathrm{Re}(x\bar y)\in[-1,1]$. The norm $2d^2-2dC$ and the number $h=1-pC$ depend on $C$ only.
Since $|xy|\le1$, every value in (1) is at least the value with $|xy|$ replaced by 1. That is the value for $T_t$ with $\cos2t=C$. So
$$\sigma(xX-yY)\ge\sigma(T_t),\qquad |xX-yY|=|T_t|,\qquad \cos 2t=C.\tag{2}$$
It remains to minimise $m(T_t)$. For $C\ge0$ it equals $1/(d(1+C)(d-C))$. The derivative of $(1+C)(d-C)$ is $d-1-2C$. For $d\ge3$ it is nonnegative on
$[0,1]$, so the largest value is $2(d-1)$ at $C=1$. For $d=2$, $(1+C)(2-C)=\frac94-(C-\frac12)^2\le\frac94$. For $C<0$,
$m(T_t)=\frac{1-C}{d(d-C)}\ge\frac1{d^2}$, because the difference is $\frac{-C(d-1)}{d^2(d-C)}\ge0$. And $\frac1{d^2}\ge\frac1{2d(d-1)}$ for $d\ge2$, and $\frac14>\frac29$. $\square$

So $G(T/|T|)=1-\frac1{2d(d-1)}$ for all $d\ge2$. This exceeds $1-1/d^2$ for every $d\ge3$.

## 4. Claim 4: optimality among states antisymmetric in (1,2) and in (3,4)

**Theorem 4.** Let $d=3$ and let $\varphi$ be a unit state that is antisymmetric under the exchange of parties 1, 2 and of parties 3, 4. Then
$\sigma(\varphi)^2\ge1/12$, with equality if and only if $\varphi$ is locally unitarily equivalent to $\psi$.

*Proof.* The tensors $\varepsilon_k/\sqrt2$, $(\varepsilon_k)_{ab}=\varepsilon_{kab}$, are an orthonormal basis of the antisymmetric tensors in $\mathbb C^3\otimes\mathbb C^3$. So
$\varphi=\frac12\sum M_{kl}\,\varepsilon_k\otimes\varepsilon_l$ with $\sum|M_{kl}|^2=1$, and $\varphi(a,b,c,d)=\frac12(a\times b)^TM(c\times d)$. For unit
$a,b$ the vector $a\times b$ has norm at most 1, and every unit vector occurs. (Given a unit vector $n$, take $a,b$ orthonormal and orthogonal to $\bar n$, and adjust a phase.)
Hence $\sigma(\varphi)=\frac12s_{\max}(M)$. Since $1=\sum s_i(M)^2\le3s_{\max}^2$, we get $\sigma^2\ge\frac1{12}$, with equality if and only if $M=V/\sqrt3$ with $V$ unitary.
For unitary $U$ we have $(Ua)\times(Ub)=\det(U)\,\bar U(a\times b)$. So acting with a unitary on parties 1 and 2 multiplies $M$ from the left by an arbitrary unitary,
and all such $\varphi$ are locally equivalent to the one with $M=I/\sqrt3$, which is $\psi$. $\square$

## 5. Claim 5: $\psi$ is a strict local maximum of $G$

Let $d=3$. Let $K$ be the compact group of maps $e^{i\chi}U_1\otimes U_2\otimes U_3\otimes U_4$, and $\mathcal O=K\psi$.

**Theorem 5.** There is $\delta>0$ such that every unit state $\varphi$ with distance less than $\delta$ from $\mathcal O$ satisfies $G(\varphi)\le11/12$, with equality
only for $\varphi\in\mathcal O$.

The number $\delta$ is not computed. The proof needs three lemmas. All orthogonality is for the real inner product $\mathrm{Re}\langle\cdot,\cdot\rangle$ on
the real space $V=(\mathbb C^3)^{\otimes4}$ of dimension 162.

**Maximisers.** For orthonormal $a,b$, $|\zeta|=1$ and real $\beta$ put
$$c=\cos\beta\,\bar a+\sin\beta\,\zeta\bar b,\qquad d=\cos\beta\,\bar b-\sin\beta\,\bar\zeta\bar a.$$
These are orthonormal, $a\cdot c=b\cdot d=\cos\beta$, $a\cdot d=-\bar\zeta\sin\beta$ and $b\cdot c=\zeta\sin\beta$. So $T(v)=1$ and $S(v)=\cos2\beta$ for $v=(a,b,c,d)$.
Let $\mathcal M$ be the compact set of all these $v$. For $\xi\in V$ write $\ell_v(\xi)=\mathrm{Re}\,\xi(v)$.

**Lemma 5.1.** Let $\mathcal T$ be the tangent space of $K T$ at $T$, spanned over the reals by $iH_kT$ with $H$ Hermitian acting on party $k$. (Scalars $H$ give $iT$.) Let
$N=\{\xi:\ell_v(\xi)=0\ \forall v\in\mathcal M\}$. Then $N=\mathcal T\oplus\mathbb R\,iS$, an orthogonal sum, and $\dim N=26$. Also, if $\ell_v(\xi)=0$ and
$\partial_\beta\ell_v(\xi)=0$ for all $v\in\mathcal M$ with $\beta=\pi/4$, then $\xi\in N$.

*Proof.* (a) $\mathcal T\subseteq N$: for $v\in\mathcal M$ and a one-parameter subgroup $g_s$ of $K$, the function $s\mapsto\mathrm{Re}\,(g_sT)(v)$ is at most
$\sigma(T)=1$ and equals 1 at $s=0$, so its derivative vanishes. (b) $iS\in N$: $\mathrm{Re}(i\cos2\beta)=0$. (c) $iS\perp\mathcal T$, and $\mathcal T$ has dimension at least 25: this
is an integer computation. The 36 integer vectors $iH_kT$ (with $H$ in the standard basis of Hermitian matrices) are orthogonal to $iS$ and have rank at least 25, since their rank
modulo the prime $2^{31}-1$ is 25. So $\dim N\ge26$. (d) Let $N'$ be the space of $\xi$ that satisfy the two conditions at $\beta=\pi/4$. Then $N\subseteq N'$. For 200 explicit
choices of rational orthonormal $a,b$ and rational unit $\zeta$, the functionals $\ell_v$ and $\partial_\beta\ell_v$ at $\beta=\pi/4$, multiplied by 2, are rational vectors.
Their rank modulo $2^{31}-1$ is 136. A rank modulo a prime is a lower bound for the rational rank, so $\dim N'\le162-136=26$. Therefore
$26\le\dim(\mathcal T\oplus\mathbb R iS)\le\dim N\le\dim N'\le26$, and all are equal. The ranks are computed by `verify.py`. $\square$

**Lemma 5.2 (averaging).** Let $\eta\in V$ be orthogonal to $X,Y,iX,iY$. Then the average of $\eta(Ua,Ub,\bar Uc,\bar Ud)$ over Haar measure on $U(3)$ is 0 for all $a,b,c,d$.
For $\xi=zS+wT+\eta$ with $z,w\in\mathbb C$: $\sigma(\xi)\ge\sigma(zS+wT)$.

*Proof.* The average of the unitary operators $\xi\mapsto\xi(U\cdot,U\cdot,\bar U\cdot,\bar U\cdot)$ is the orthogonal projection onto the invariant tensors, which are
$\mathrm{span}_{\mathbb C}(X,Y)=\mathrm{span}_{\mathbb C}(S,T)$ by Section 3. It kills $\eta$. The second statement holds since $\sigma$ is a norm that is invariant under these operators. $\square$

**Lemma 5.3.** There is $\kappa>0$ with $\max_{v\in\mathcal M}\ell_v(\xi)\ge\kappa|\xi|$ for every $\xi=\alpha S+\eta$ with $\alpha$ real, $\eta\perp X,Y,iX,iY$ and $\xi\perp N$.

*Proof.* The set of such $\xi$ is a real linear space. The left side is continuous in $\xi$, so by compactness of the unit sphere it is enough to show that it is positive for $\xi\neq0$. The set
$\mathcal M$ is mapped to itself by $(a,b,c,d)\mapsto(Ua,Ub,\bar Uc,\bar Ud)$. By Lemma 5.2 the average of $\ell_v(\xi)$ over $U$ is $\alpha\cos2\beta$, and the average of this over
$\beta\in[0,2\pi]$ is 0. If $\ell_v(\xi)\le0$ on $\mathcal M$, then this continuous function with zero mean vanishes on $\mathcal M$. So $\xi\in N$ and $\xi\perp N$, hence $\xi=0$. $\square$

*Proof of Theorem 5.* Suppose the theorem fails. Then there are unit states $\varphi_n\notin\mathcal O$ with distance to $\mathcal O$ tending to 0 and $m(\varphi_n)\le1/12$.

*Step 1 (normal form).* Choose $g\in K$ that maximises $\mathrm{Re}\langle g\varphi_n,T\rangle$, and let $r=\mathrm{Re}\langle g\varphi_n,T\rangle/12>0$.
Replace $\varphi_n$ by $g\varphi_n/r=T+\xi_n$. Then $\xi_n\perp T$. By maximality $\mathrm{Re}\langle L(T+\xi_n),T\rangle=0$ for all $L$ in the Lie algebra of $K$. These $L$ are
anti-Hermitian, so $\mathrm{Re}\langle LT,T\rangle=0$ and $\mathrm{Re}\langle\xi_n,LT\rangle=0$, that is $\xi_n\perp\mathcal T$. Also $\xi_n\to0$, and $\xi_n\ne0$ because
$\varphi_n\notin\mathcal O$. Since $\xi_n\perp T,iT$, its projection to the invariant tensors is a complex multiple of $S$. So (dropping $n$)
$$\xi=i\tau S+\zeta,\qquad\zeta=\alpha S+\eta,\qquad \tau,\alpha\in\mathbb R,\ \eta\perp X,Y,iX,iY.$$
Because $iS\perp\mathcal T$ and $\xi\perp\mathcal T$, we have $\zeta\perp\mathcal T$. Also $\zeta\perp iS$. By Lemma 5.1, $\zeta\perp N$. Put $\rho^2=\tau^2+\alpha^2$. Then
$|T+\xi|^2=12+24\rho^2+|\eta|^2$, and the assumption reads
$$\sigma(T+\xi)^2\le1+2\rho^2+\tfrac1{12}|\eta|^2.\tag{3}$$

*Step 2 (invariant part).* By Lemma 5.2, $\sigma(T+\xi)\ge\sigma(T+(\alpha+i\tau)S)$. Here $T+(\alpha+i\tau)S=xX-yY$ with $x=1+\alpha+i\tau$, $y=1-\alpha-i\tau$.
So $|x|^2+|y|^2=2(1+\rho^2)$ and $\mathrm{Re}(x\bar y)=1-\rho^2$. By (2), applied after scaling by $(1+\rho^2)^{-1/2}$, and Theorem 2 with
$C=(1-\rho^2)/(1+\rho^2)\ge0$ (for $\rho\le1$), $\sigma(xX-yY)^2\ge(1+\rho^2)\cdot\frac2{1+C}=(1+\rho^2)^2$. With (3) this gives
$$|\eta|^2\ge12\rho^4\ge12\tau^4.\tag{4}$$

*Step 3 (first order).* For $v\in\mathcal M$, $\sigma(T+\xi)\ge\mathrm{Re}(T+\xi)(v)=1+\ell_v(\zeta)$. Lemma 5.3 gives $\sigma(T+\xi)\ge1+\kappa|\zeta|$. Since
$|\zeta|^2=24\alpha^2+|\eta|^2$, the right side of (3) is $1+2\tau^2+\frac1{12}|\zeta|^2$. So $2\kappa|\zeta|\le2\tau^2+\frac1{12}|\zeta|^2$. As soon as $|\zeta|\le12\kappa$ this
gives $|\zeta|\le2\tau^2/\kappa$. In particular $\tau\ne0$, since otherwise $\xi=0$. Put $\omega=\zeta/\tau^2$. The sequence $\omega_n$ is bounded. Pass to a subsequence with
$\omega_n\to\omega_\infty=\alpha_\infty S+\eta_\infty$. Then $\omega_\infty\perp N$, and (4) gives $|\eta_\infty|^2\ge12$.

*Step 4 (second order).* Let $v=(a,b,c,d)\in\mathcal M$, $x=\cos2\beta$, $s=\sin2\beta$. Use the test vectors
$$b_\tau=b+\tau\mu a,\quad d_\tau=d+\tau\nu c,\qquad\mu=i\zeta s,\quad\nu=-i\bar\zeta s ,$$
where $\zeta$ is now the phase in the definition of $v$. Since $T$ is antisymmetric in its first two and in its last two arguments, $T(a,b_\tau,c,d_\tau)=T(v)=1$. Further
$S(a,a,c,d)=2(a\cdot c)(a\cdot d)=-\bar\zeta s$ and $S(a,b,c,c)=2(a\cdot c)(b\cdot c)=\zeta s$. So
$$S(a,b_\tau,c,d_\tau)=x+\tau(-\bar\zeta s\mu+\zeta s\nu)+O(\tau^2)=x-2i\tau s^2+O(\tau^2).$$
Hence, with $\xi=i\tau S+\tau^2\omega$ and uniformly in $v\in\mathcal M$,
$$(T+\xi)(a,b_\tau,c,d_\tau)=1+i\tau x+2\tau^2s^2+\tau^2\omega(v)+O(|\tau|^3).$$
Its modulus is $1+\tau^2\big(2s^2+\ell_v(\omega)+\frac12x^2\big)+O(|\tau|^3)$. Since $a\perp b$ and $c\perp d$, the product of the norms of the test vectors is $1+\tau^2s^2$. Therefore, with $s^2=1-x^2$,
$$\sigma(T+\xi)\ge1+\tau^2\big(1-\tfrac12x^2+\ell_v(\omega)\big)+O(|\tau|^3).$$
On the other side, $\alpha$ and $|\eta|$ are $O(\tau^2)$, so (3) gives $\sigma(T+\xi)\le1+\tau^2+O(\tau^4)$. In the limit
$$\ell_v(\omega_\infty)\le\tfrac12\cos^22\beta\qquad\text{for all }v\in\mathcal M.\tag{5}$$

*Step 5 (conclusion).* At $\beta=\pi/4$ the right side of (5) is 0. By Lemma 5.2 the average of $\ell_v(\omega_\infty)$ over the $U(3)$ orbit of such a $v$ is
$\alpha_\infty\cos2\beta=0$. So $\ell_v(\omega_\infty)=0$ whenever $\beta=\pi/4$. Now fix $a,b,\zeta$ and let $\beta$ vary. The function $\beta\mapsto\ell_v(\omega_\infty)$ vanishes at $\pi/4$ and
is bounded above by $\frac12\cos^22\beta=O((\beta-\pi/4)^2)$ on both sides. So its derivative at $\pi/4$ is 0. By Lemma 5.1, $\omega_\infty\in N$. With $\omega_\infty\perp N$ this gives
$\omega_\infty=0$, which contradicts $|\eta_\infty|^2\ge12$. $\square$

*Remark.* The direction $iS$ is the tangent of the family of Section 2. Along it $m(T_t)=\frac1{12(1-\sin^4t)}$ (for $|t|\le\pi/4$), so the overlap grows only to fourth order. This is why a second-order
test at $\psi$ alone is not enough.

## 6. What is not proved

Whether $11/12$ is the maximum of $G$ over all four-qutrit states is open here. Numerical searches found nothing better (see `README.md`). That is evidence and not a proof.
E
python3 -c "
import re
s=open('out/proof.md').read(); print([l for l in s.split('\n') if ';' in l])"

description:
Collect search logs and write the full proof
````

### TOOL RESULT  2026-12-25T08:23:13

````
#### Maximal entanglement and local discrimination.
0.088472
0.083335
6621 25 0
     1 out/runs/rank_exact.log
   562 out/runs/search_random.log
  6621 out/runs/search_symmetric.log
  7184 total
112K	out/runs
[]
````

### TOOL CALL Bash  2026-12-25T08:23:59

````
command:
cd /WORK
cat > out/README.md <<'E'
# PC-10484: the answer is no. A four-qutrit state with geometric entanglement 11/12

**Question.** Does $G(\psi)\le 8/9$ hold for every normalized state in $(\mathbb C^3)^{\otimes4}$? **Answer: no.**

The state $\psi=\frac{1}{\sqrt{12}}\sum(\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc})|abcd\rangle$ (12 amplitudes $\pm1/\sqrt{12}$, listed in `state.json`)
has largest squared product overlap exactly $1/12$. So $G(\psi)=11/12>8/9$. The proof takes a few lines: the overlap amplitude is
$(a\times b)\cdot(c\times d)/\sqrt{12}$, and Cauchy-Schwarz with the Lagrange identity bounds it by $1/\sqrt{12}$.

## Claims

1. $G(\psi)=11/12>8/9$. Every unit state within distance 0.044 of $\psi$ also has $G>8/9$.
2. For $T_t=e^{it}\delta_{ac}\delta_{bd}-e^{-it}\delta_{ad}\delta_{bc}$ in any local dimension $d\ge2$ the largest squared overlap is
   $\sec^2t/(2d^2-2d\cos2t)$ for $|t|\le45^\circ$ and $4\sin^2t/(2d^2-2d\cos2t)$ for $45^\circ\le|t|\le90^\circ$. For $d=3$, $G>8/9$ holds exactly for $|t|<45^\circ$.
   At $d=2$, $t=30^\circ$ the state is the Higuchi-Sudbery state (known value $7/9$).
3. Among all states $x\,\delta_{ac}\delta_{bd}-y\,\delta_{ad}\delta_{bc}$ the largest $G$ is $1-1/(2d(d-1))$ for $d\ge3$ and $7/9$ for $d=2$.
4. $\psi$ has the largest $G$ among all four-qutrit states antisymmetric in parties (1,2) and in parties (3,4), and it is the only one up to local unitaries.
5. $\psi$ is a strict local maximum of $G$ on the whole state space, modulo local unitaries.

Proofs are in `proof.md`. Claim 5 uses exact integer rank computations that `verify.py` carries out.

## Reproduce

`python3 -I verify.py` (about 30 seconds on one core, needs numpy and sympy). It prints one line per claim and exits 0 only if all pass. The saved output is `check_output.txt`.

## What is new and what is not

- The bound $8/9$ was conjectured in arXiv:2508.04777 (Section III.1 and Appendix C.2), based on the numerical search of arXiv:2210.13475. arXiv:2506.15609 calls $8/9$ the largest possible value. Claim 1 refutes this.
- The vector itself is not new. It appears for every $d$ in Zenodo record 25265415 (16 December 2026), as part of a study of LOCC conversion. We found no product overlap for it there.
- The closest earlier computation is Proposition 21 of arXiv:1002.2511. For two parties it gives the largest product overlap $1/(d(d-1))$ of the antisymmetric Werner state. $\psi$ is a purification of that state for $d=3$ with the purifying system split in two, and the split costs another factor 1/2.
- New, as far as our search shows: the refutation, the exact value $11/12$, and Claims 2 to 5 for $d\ge3$. No novelty is claimed for $d=2$, or for the value $23/24$ at $d=4$, which arXiv:2210.13475 already reached with another state.

## What stays open

The maximum of $G$ over all four-qutrit states is not determined. We do not claim that $11/12$ is the maximum. Two heuristic searches found nothing better:

- `src/search.py`: 562 runs from random starts, best overlap 0.08847, which is worse than $1/12=0.08333\ldots$ (raw values in `runs/search_random.log`).
- `src/symsearch.py`: 6621 runs inside random symmetric subspaces, best overlap 0.083335. Many runs approach $1/12$ and none goes below it (`runs/search_symmetric.log`).

The first search never reached $1/12$, so it can miss good states.

## Files

`proof.md`, `verify.py`, `check_output.txt`, `state.json`, `sources.md`, `log.md`, `summary.json`.
In `src/`: `search.py SEED SECONDS OUTDIR`, `symsearch.py SEED SECONDS search.py OUTDIR`, and the exploratory scripts `theta.py`, `kernel.py`, `limitset.py`, `rank_exact.py`.
E
cat >> out/sources.md <<'E'

Added in the final session (2026-12-25):

- arXiv:2508.04777, https://arxiv.org/abs/2508.04777. Section III.1 and Appendix C.2 read again. Quote: "It is conjectured that this state provides maximal geometric entanglement among all states of the four-qutrit system".
- arXiv:2506.15609, https://arxiv.org/abs/2506.15609. Quote: "For four qutrits the largest possible value is" 8/9.
- arXiv:quant-ph/0005013, https://arxiv.org/abs/quant-ph/0005013 (Higuchi, Sudbery, How entangled can two couples get?). Section 3, definition of the four-qubit state M4 used in Claim 2.
- arXiv:2608.21185, https://arxiv.org/abs/2608.21185. Section on maximal entanglement and local discrimination, Eq. (66) and the text after it. It gives the squared overlap 2/9 for M4.
- arXiv:quant-ph/0407135, https://arxiv.org/abs/quant-ph/0407135 (Eisert, Hyllus, Guehne, Curty, complete hierarchies). Section IV.2. It treats another one-parameter family of four-qubit states numerically. No qutrit value.
- arXiv:2212.11690, https://arxiv.org/abs/2212.11690 (geometric measure for four-qubit systems). Keyword search for the Higuchi-Sudbery state only.
- Zenodo record 25265415, https://zenodo.org/records/25265415. The definition of the vector was read again in the extracted text.
- Zenodo API, two queries (geometric entanglement with qutrit, four qutrits), newest first, titles of up to 15 hits each read. No related title.
- Five web searches: four-qutrit counterexample to 8/9, minimal spectral norm of 3x3x3x3 tensors, github.io and Zenodo pages, invariant states of identity and swap type, one-parameter families through the Higuchi-Sudbery state. No source with a four-qutrit value above 8/9.
E
python3 - <<'E'
import re
s=open('out/sources.md').read(); s=s.replace(' (Eisert, Hyllus, Guehne, Curty, complete hierarchies)',' (Complete hierarchies of efficient approximations to problems in entanglement theory)'); open('out/sources.md','w').write(s)
E
D=$(date -u); cat >> out/log.md <<E
- $D Session of 08:10 to now, main steps in order. (1) Public issue search: no issue names the problem.
- $D (2) First-order analysis at the state found one flat direction beyond local unitaries (kernel 26 against orbit dimension 25). It led to the one-parameter family with exact value sec^2 t and to the link with the Higuchi-Sudbery state.
- $D (3) Limits of the maximisers along the family span only 127 dimensions, so a plain compactness argument for local maximality fails. A second-order test-vector argument with the derivative in B restores rank 136. Exact rank confirmed.
- $D (4) Random search: 562 runs, best overlap 0.08847. Symmetric search: 6621 runs, best 0.083335, none below 1/12.
- $D (5) verify.py written and run: all five claims pass in about 22 s. proof.md written.
- $D (6) Prior-work search repeated: no public source with a four-qutrit value above 8/9.
E
cat > /tmp/mk_10484.py <<'E'
import json,sys
r={[setup field],"claim":"negative result",
"title":"No: an explicit four-qutrit state has geometric entanglement 11/12, above the conjectured maximum 8/9",
"open_part":"The question as stated: does G(psi) <= 8/9 hold for every normalized four-qutrit state? The answer is no, by an explicit state with an exact proof.",
"builds_on":"None",
"result":"The answer is no. The state with amplitudes $(\\delta_{ac}\\delta_{bd}-\\delta_{ad}\\delta_{bc})/\\sqrt{12}$ on $|a,b,c,d\\rangle$ has 12 nonzero amplitudes $\\pm 1/\\sqrt{12}$ and largest squared product overlap exactly $1/12$, so $G=11/12>8/9$. The overlap amplitude is $(a\\times b)\\cdot(c\\times d)/\\sqrt{12}$, and Cauchy-Schwarz with the Lagrange identity bounds it. Every state within distance 0.044 also exceeds 8/9. More generally, for $e^{it}\\delta_{ac}\\delta_{bd}-e^{-it}\\delta_{ad}\\delta_{bc}$ in local dimension $d\\ge 2$ the largest squared overlap is exactly $\\sec^2 t/(2d^2-2d\\cos 2t)$ for $|t|\\le 45$ degrees, and for $d=3$ every $|t|<45$ degrees gives a counterexample. The state at $t=0$ is optimal among all $U\\otimes U\\otimes\\bar U\\otimes\\bar U$ invariant states for $d\\ge 3$, and for $d=3$ among all states antisymmetric in parties (1,2) and in (3,4). It is also a strict local maximum of $G$ on the full four-qutrit state space modulo local unitaries. Whether 11/12 is the global maximum stays open.",
"checker_note":"verify.py checks five claims in about 30 seconds with exact integer, rational and symbolic arithmetic, plus independent floating-point maximisation and negative controls. The analytic arguments are written in full in proof.md.",
"sources":[
"Absolutely maximally entangled pure states of multipartite quantum systems, arXiv:2508.04777, https://arxiv.org/abs/2508.04777, Section III.1 and Appendix C.2, statement of the conjecture",
"Finding maximal quantum resources, arXiv:2210.13475, https://arxiv.org/abs/2210.13475, Section VII, numerical value 8/9 for four qutrits and 23/24 for four ququads",
"arXiv:2506.15609, https://arxiv.org/abs/2506.15609, statement that 8/9 is the largest possible value for four qutrits",
"Zhu, Chen, Hayashi, arXiv:1002.2511, https://arxiv.org/abs/1002.2511, Proposition 21, geometric measure of the antisymmetric Werner state",
"Zenodo record 25265415, https://zenodo.org/records/25265415, the same vector for every d in an LOCC study, no product overlap found there",
"Higuchi, Sudbery, How entangled can two couples get?, arXiv:quant-ph/0005013, https://arxiv.org/abs/quant-ph/0005013, Section 3, the four-qubit state in the family at d = 2",
"The Entanglement Content of Quantum Measurement Bases, arXiv:2608.21185, https://arxiv.org/abs/2608.21185, text after Eq. (66), squared overlap 2/9 of the Higuchi-Sudbery state",
"arXiv:2512.02749, https://arxiv.org/abs/2512.02749, Section IV.2 and Table 2, random ensembles and the value log 9",
"arXiv:1707.02569, https://arxiv.org/abs/1707.02569, Sections 2, 4.2 and 5.3, best rank-one approximation ratios"],
"software":sys.argv[1],
"notes":["Method: Binet-Cauchy and Lagrange identities, a 2x2 singular value formula with a perfect-square identity, twirling, and a second-order local analysis with exact rank certificates.",
"Hypotheses: pure four-party states, G as defined in the problem. The local maximum statement is qualitative, no radius is computed.",
"Open: the global maximum of G for four qutrits. Heuristic searches (562 random starts, 6621 symmetric subspace runs) found no overlap below 1/12.",
"Closest earlier result: Proposition 21 of arXiv:1002.2511 (overlap 1/(d(d-1)) for the antisymmetric Werner state). The vector itself appears in Zenodo record 25265415.",
"New beyond it: the refutation of the 8/9 conjecture, the exact value 11/12, the exact one-parameter family, and the optimality statements. No novelty is claimed for d = 2 or for the value 23/24 at d = 4."],
[setup field]}
assert len(r["title"])<=110
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I /tmp/mk_10484.py "$(python3 -c "import sys,numpy,sympy,scipy;print('Python',sys.version.split()[0]+', numpy',numpy.__version__+', sympy',sympy.__version__+', scipy',scipy.__version__)")"
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt | cut -c1-60; tail -2 check_output.txt; cd ..
grep -n ";" out/README.md out/sources.md out/log.md out/summary.json | cut -c1-120
grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|notes\.md|/lvm" out | cut -c1-140 | head; ls -R out | head -40
python3 -I /TOOLS/list_issues.py PC-10484 | head -3; echo "- 5 claims done, deliverables written, only final checks left" >> notes.md; date -u

description:
Write README, sources, log and result, rerun the verifier, and lint the deliverables

timeout:
200000
````

### TOOL RESULT  2026-12-25T08:24:22

````
exit 0
CLAIM 1: PASS  G(psi) = 11/12 > 8/9, and every unit state wi
CLAIM 2: PASS  exact G for e^{it} d_ac d_bd - e^{-it} d_ad d
CLAIM 3: PASS  among all states x d_ac d_bd - y d_ad d_bc th
CLAIM 4: PASS  psi has the largest G among states antisymmet
CLAIM 5: PASS  psi is a strict local maximum of G modulo loc
ALL CLAIMS PASS
time 22 s
ALL CLAIMS PASS
grep: out/src/__pycache__/search.cpython-312.pyc: binary file matches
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
rank_exact.log
search_random.log
search_symmetric.log

out/src:
__pycache__
kernel.py
limitset.py
rank_exact.py
search.py
symsearch.py
theta.py

out/src/__pycache__:
search.cpython-312.pyc
0 issue(s) name PC-10484
Fri Dec 25 08:24:22 UTC 2026
````

### TOOL CALL Bash  2026-12-25T08:24:27

````
command:
cd /WORK
rm -r out/src/__pycache__; rm /tmp/mk_10484.py
sed -i 's/562 runs from random starts, best overlap/562 runs from random starts (some cut off by the time limit), best overlap/' out/README.md
python3 -I -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']),r['software'])"
grep -rlE "user|/lvm" out; echo "- $(date -u) Deliverables final. Public issue search repeated: no issue names the problem. Verdict: candidate." >> out/log.md; ls out

description:
Clean up my cache file, validate the result file, close the log
````

### TOOL RESULT  2026-12-25T08:24:27

````
[setup value] negative result 101 Python 3.12.9, numpy 2.3.4, sympy 1.14.0, scipy 1.16.3
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
````

## ASSISTANT  2026-12-25T08:24:29

Done.

## USER  2026-12-25T12:21:00

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T12:21:05

````
command:
cd /WORK; date -u; wc notes_review.md; cat notes_review.md; ls -la out; python3 -I /TOOLS/list_issues.py PC-10484 | head -5

description:
Read the review and the current public issue status
````

### TOOL RESULT  2026-12-25T12:21:07

````
Fri Dec 25 12:21:05 UTC 2026
   83  1687 10088 notes_review.md
[setup line removed]
Closest earlier result: arXiv:1002.2511, Proposition 21 (largest product overlap 1/(d(d-1)) of the antisymmetric Werner state, of which the state is a purification with the purifier split in two). The vector itself is in Zenodo record 25265415, Eq. (4), with no overlap computed. The conjecture is in arXiv:2508.04777, Appendix C.2.
[setup line removed]

# Review report, PC-10484

## Does it settle the whole question?

The question has one part.

| Part of the question | Status | Claim that settles it |
|---|---|---|
| "Does G(ψ) ≤ 8/9 hold for every normalized state in (ℂ³)⊗⁴?" | settled, answer no | Theorem 1: ψ = (δ_ac δ_bd − δ_ad δ_bc)/√12 has largest squared product overlap exactly 1/12, so G(ψ) = 11/12 > 8/9 |

Nothing was narrowed. G is the quantity of the problem (one minus the largest squared overlap with a product of four unit qutrit vectors). The state is a normalized pure state of four qutrits. No extra hypothesis is used. The premises of the problem (the reference state has all two-party marginals I/9 and G = 8/9) are also checked exactly by the checker. "Full solution" is the right claim type. The submission also says clearly that the true maximum of G is not determined, and the question does not ask for it.

## What I checked and how

### 1. Statement
Same model, same quantity, same conventions as the problem. The 12 amplitudes in `state.json` are the tensor δ_ac δ_bd − δ_ad δ_bc (my count: 12 nonzero entries, squared norm 12).

### 2. Proof, line by line
I rederived every displayed step by hand and tested each lemma with my own code (`ref/check.py`, written from the formulas).

- Theorem 1. The overlap amplitude is (a×b)·(c×d)/√12 with the bilinear dot product. My symbolic check of the Binet-Cauchy identity and of the complex Lagrange identity |a×b|² = |a|²|b|² − |⟨a,b⟩|² returns zero in both cases. My own maximiser (pair updates by SVD, a different method from the checker) gives 0.0833333333 for ψ and 0.1111111111 for the reference state. The neighbourhood radius is sound: 1/3 − 1/√12 = 0.044658, rounded down to 0.044.
- Marginals of ψ, my numbers: one-party I/3. Cut 12|34 spectrum (1/3, 1/3, 1/3, 0 six times). Cuts 13|24 and 14|23 spectrum (1/3, 1/12 eight times). So ψ is not absolutely maximally entangled, as stated.
- Lemma 2 and Theorem 2. I rederived s₁² + s₂², s₁s₂, the perfect square (p − (m−1))² and the factorisation (1−p)(1−p−4C(1−C)). My maximiser agrees with the closed form for d = 2 to 5 and ten angles (including 44, 45, 46 and −25 degrees) to 2.0e-07. For d = 3 the overlap minus 1/9 is −0.002483 at 44 degrees, 0 at 45 and +0.002555 at 46. For d = 2 and t = 30 degrees the value is 2/9, and my own overlap with the Higuchi-Sudbery state after the stated local map is 1.0000000000.
- Theorem 3. Algebra rederived. Forty random (x, y) for each d gave least overlaps 0.229301 (d = 2, bound 0.222222), 0.085420 (d = 3, bound 0.083333) and 0.042207 (d = 4, bound 0.041667). No violation.
- Theorem 4. The reduction to s_max(M)/2 and the identity (Ua)×(Ub) = det(U) conj(U)(a×b) are correct. Eight random M: largest deviation 4.7e-16.
- Theorem 5 (strict local maximum). I followed Steps 1 to 5 and Lemmas 5.1 to 5.3 and found no gap. I recomputed the ranks with a different method (floating SVD on 600 random maximisers that are not rational): rank 127 at 45 degrees, rank 136 with the derivatives (last kept singular value 0.055, first dropped 2.4e-16), rank 136 for maximisers at all angles, tangent rank 25, with iS 26, null space of dimension 26 that contains the tangent space and iS to 1.8e-15. These equal the checker's exact ranks 127, 136, 25, 26. Random perturbations of ψ at radius 0.3, 0.1, 0.03, 0.01 raise the overlap by at least 0.0473, 0.0162, 0.0048, 0.0015. Along
[... 6729 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:13

````
command:
cd /WORK; awk '{k+=($3<0.0834);m+=($3<0.084);j+=($3<1/12)} END{print NR,k,m,j}' out/runs/search_symmetric.log
P="python3 -I /TOOLS/read_paper.py"; $P 1803.09788 | cut -c1-900 | head -24; $P 1803.09788 --grep "Theorem 1.5" | cut -c1-300 | head -5
F=$(ls /PAPERS/1803.09788.txt); n=$(grep -n "Theorem 1.5" $F | head -1 | cut -d: -f1); sed -n "$((n-25)),$((n+22))p" $F | cut -c1-420
grep -n "2611.05757\|2608.21185\|2506.15609\|1002.2511\|2508.04777\|25265415\|2512.02749" out/sources.md | cut -c1-170
grep -n "200\|0.044\|I/9" out/proof.md out/verify.py out/README.md | cut -c1-220

description:
Count search results, open the suggested paper, and find lines to fix
````

### TOOL RESULT  2026-12-25T12:21:13

````
6621 25 91 0
cache file: /PAPERS/1803.09788.txt (690 lines)
# Highly entangled tensors

arXiv:1803.09788 (fetched 2026-12-25)

## Abstract

A geometric measure for the entanglement of a unit length tensor $T \in (\mathbb{C}^n)^{\otimes k}$ is given by $- 2 \log_2 ||T||_\sigma$, where $||.||_\sigma$ denotes the spectral norm. A simple induction gives an upper bound of $(k-1) \log_2(n)$ for the entanglement. We show the existence of tensors with entanglement larger than $k \log_2(n) - \log_2(k) - o(\log_2(k))$. Friedland and Kemp have similar results in the case of symmetric tensors. Our techniques give improvements in this case.

Full text source: arxiv html

section headings:
   15: ###### Abstract.
   19: ## 1. Introduction
   36: ###### Definition 1.1 .
   41: ###### Definition 1.2 .
   55: ###### Definition 1.3 .
   63: ### 1.1. General tensors
   67: ###### Proposition 1.4 .
   75: ###### Theorem 1.5 .
   90: ###### Corollary 1.6 .
   98: ###### Corollary 1.7 .
  113: ###### Problem 1.8 .
  127: ###### Proposition 1.9 .
   75: ###### Theorem 1.5 .
  133: Let us observe that Theorem 1.5 is valid as long as $n,k\geq 2$. So, one can also consider the situation when $k$ is fixed. In this case, $\ln(\frac{4}{\varepsilon})/(1-\varepsilon)^{k}$ is simply a constant for any $0<\varepsilon<1$. One can optimize the value of this constant by choosing an
  351: In this section, we will give proofs of our main lower bound results on entanglement for general tensors. For this section, we will fix $v_{1},v_{2},\dots,v_{N}\in S^{2n-1}\subset{\mathbb{C}}^{n}$ such that $\bigcup\limits_{i=1}^{N}B(v_{i},\varepsilon)$ is all of $S^{2n-1}$. The following pro
  389: We have all the tools required to prove Theorem 1.5 .
  391: ###### Proof of Theorem 1.5 .

$|\langle T,S\rangle|\leq\|T\|_{\sigma}\|S\|_{\star}.$

The following measures of entanglement were considered in [ 6 ] .

###### Definition 1.3 .

For a unit tensor $T$ we define two entanglement measures by

$E(T)=-2\log_{2}(\|T\|_{\sigma})\mbox{ and }F(T)=2\log_{2}(\|T\|_{\star}).$

From ( 1 ), it follows that $\|T\|_{\sigma}\|T\|_{\star}\geq\langle T,T\rangle=1$ and $F(T)\geq E(T)$. From the Cauchy-Schwarz inequality follows $\|T\|_{\sigma}\leq\|T\|=1$ and $E(T)\geq 0$. It is also known that the maximum possible entanglement in both measures is the same, see [ 6 , Corollary 6.1] . The measure $E(T)$ is the geometric measure of entanglement that we mentioned before.

### 1.1. General tensors

We consider the setting when $V_{1}=V_{2}=\cdots=V_{k}={\mathbb{C}}^{n}$, and $V={\mathbb{C}}^{n}\otimes{\mathbb{C}}^{n}\otimes\cdots\otimes{\mathbb{C}}^{n}=({\mathbb{C}}^{n})^{\otimes k}$. The following result was obtained in [ 15 ] , but we include a proof in Section 1.5 for completeness.

###### Proposition 1.4 .

For all unit length tensors $T\in({\mathbb{C}}^{n})^{\otimes k}$, we have

$E(T)\leq F(T)\leq(k-1)\log_{2}(n).$

We adapt a technique often found in coding theory to show the existence of tensors whose entanglement is very close to the upper bounds given above.

###### Theorem 1.5 .

Let $n,k\geq 2$, and let

$C=\min\{||T||_{\sigma}\ |\ T\in({\mathbb{C}}^{n})^{\otimes k}\text{ with }||T||=1\}.$

Then for any $0<\varepsilon<1$, we have

$C^{2}\leq\frac{k(n-1)\ln(\frac{4}{\varepsilon})}{(n^{k}-1)(1-\varepsilon)^{k}}.$

Let $E_{\max}$ denote the maximum entanglement of a unit length tensor in $({\mathbb{C}}^{n})^{\otimes k}$, i.e.,
let us define

$E_{\max}=\max\{E(T)\ |\ T\in({\mathbb{C}}^{n})^{\otimes k}\text{ with }||T||=1\}.$

###### Corollary 1.6 .

Let $n\geq 2$ be fixed. Then for $k\geq 21$, we have

$E_{\max}\geq(k-1)\log_{2}(n)-\log_{2}(k)-\log_{2}(\ln(k))-2.$

The result in [ 4 ] is a concentration of measure result in the case of $n=2$. With a slight modification of the argument we can also recover such a result. Note that the set of all unit length tensors in $({\mathbb{C}}^{2})^{\otimes k}$ is just the (real) sphere $S^{2(2^{k})-1}\subseteq({\mathbb{C}}^{2})^{\ot
[... 4049 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:21:49

````
command:
cd /WORK; cat > fix1.py <<'E'
import json, math
def sub(fn, prs):
    s=open(fn).read()
    for a,b in prs: assert s.count(a)==1,(fn,a,s.count(a)); s=s.replace(a,b)
    open(fn,'w').write(s)
best=min(8*math.log(4/e)/(80*(1-e)**4) for e in [k/10000 for k in range(1,9999)]); print('Theorem 1.5 bound n=3,k=4:',best)
sub('out/proof.md',[
 ("For 200 explicit\nchoices of rational orthonormal $a,b$ and rational unit $\\zeta$,","For 200 choices of rational\northonormal $a,b$ and rational unit $\\zeta$, generated by the seeded generator in `verify.py`,"),
 ("Every unit state $\\varphi$ with $|\\varphi-\\psi|\\le 0.044$ also has $G(\\varphi)>8/9$.","Every unit state $\\varphi$ with Euclidean distance $|\\varphi-\\psi|\\le 0.044$ also has $G(\\varphi)>8/9$."),
 ("\\le 1/\\sqrt{12}+0.044<1/3$. $\\square$\n","\\le 1/\\sqrt{12}+0.044<1/3$. $\\square$\n\n*Remark (the reference state).* If a unit state has two-party marginal $\\rho_{12}=I/9$, then for unit product vectors its squared overlap is at most\n$\\langle ab|\\rho_{12}|ab\\rangle=1/9$, because projecting parties 3 and 4 onto $|cd\\rangle$ cannot increase the probability of finding $|ab\\rangle$. The reference state of the question\nhas this marginal and amplitude $1/3$ on $|0000\\rangle$, so its largest squared overlap is exactly $1/9$.\n"),
 ("The number $\\delta$ is not computed. The proof needs three lemmas.","The number $\\delta$ is not computed. The proof uses exact ranks computed by `verify.py` (Lemma 5.1). It needs three lemmas."),
])
sub('out/verify.py',[
 ('marginals I/9 and overlap 1/9 at |0000>, so its G is 8/9"]','marginals are I/9, so each squared overlap is at most <ab|I/9|ab> = 1/9, and |0000> attains 1/9. So its G is 8/9"]'),
 ('every unit state within 0.044 of psi also','every unit state within Euclidean distance 0.044 of psi also'),
 ('psi is a strict local maximum of G modulo local unitaries")','psi is a strict local maximum of G modulo local unitaries (uses exact computer ranks, no radius is computed)")'),
])
sub('out/README.md',[
 ("Every unit state within distance 0.044 of $\\psi$ also has $G>8/9$.","Every unit state within Euclidean distance 0.044 of the unit vector $\\psi$ also has $G>8/9$."),
 ("modulo local unitaries.\n\nProofs are in `proof.md`. Claim 5 uses exact integer rank computations that `verify.py` carries out.","modulo local unitaries. This claim rests on exact computer ranks and gives no radius.\n\nProofs are in `proof.md`. The ranks for Claim 5 are computed exactly by `verify.py`, at rational points from its seeded generator."),
 ("Many runs approach $1/12$ and none goes below it (`runs/search_symmetric.log`).","Of these, 25 end below 0.0834, 91 end below 0.084 and none ends below $1/12$ (`runs/search_symmetric.log`)."),
 ("- New, as far as our search shows:","- On the mathematics side, Theorem 1.5 of arXiv:1803.09788 bounds the least squared spectral norm of a unit tensor from above. For $3\\times3\\times3\\times3$ tensors it gives only 0.54 (our evaluation), far above $1/12$.\n- New, as far as our search shows:"),
])
open('out/sources.md','w').write('''# Sources opened

One entry per source. "Abstract only" and "keyword search" say how much was read.

## The conjecture and its background

- arXiv:2508.04777, https://arxiv.org/abs/2508.04777 (Absolutely maximally entangled pure states of multipartite quantum systems). Section III.1 and Appendix C.2. Quote: "It is conjectured that this state provides maximal geometric entanglement among all states of the four-qutrit system".
- arXiv:2210.13475, https://arxiv.org/abs/2210.13475 (Finding maximal quantum resources). Section VII reports that the numerical search for four qutrits converges to a geometric measure of about 8/9 and identifies the AME(4,3) state. It gives 23/24 for four ququads. Appendix I gives general bounds.
- arXiv:2506.15609, https://arxiv.org/abs/2506.15609 (chiral symmetries). Quote: "For four qutrits the largest possible value is" 8/9. It also gives a four-qutrit chiral state with 7/8. A search for 1/12 and 11/12 gave no hit.
- arXiv:2512.02749, https://arxiv.org/abs/2512.02749 (Minimal decomposition entropy). Section IV.2 and Table 2. No new state above the previously known maxima in random ensembles.
- Data repository of arXiv:2512.02749, https://github.com/Izwez/minimal-decomposition-entropy, file ensemble-maximum/state_N_4_d_3.npy. Its largest squared product overlap was computed here as 0.1715, so it is not a counterexample.

## Closest earlier results

- arXiv:1002.2511, https://arxiv.org/abs/1002.2511 (Zhu, Chen, Hayashi, additivity of entanglement measures). Sections 4.1, 4.3, 4.4 and 5.1. Prop. 21 gives the geometric measure log(d(d-1)) of the antisymmetric Werner state. Prop. 23 bounds the two-copy measure of real states. The four-qutrit state used here and the values 1/12 and 11/12 were not found.
- Zenodo record 25265415, https://zenodo.org/records/25265415 (LOCC cut-cone thresholds, 16 Dec 2026). Description and extracted PDF text around Eq. (4). It defines the same four-party vector for every d, with squared norm 2(1-1/d) and rank d(d-1)/2. No product overlap was found in it.
- arXiv:1803.09788, https://arxiv.org/abs/1803.09788 (Highly entangled tensors). Section 1.1, Theorem 1.5: an upper bound for the least squared spectral norm of unit tensors. For n = 3 and k = 4 its smallest value over the free parameter is BOUND (our evaluation), so it does not reach 1/9 or 1/12.
- arXiv:1707.02569, https://arxiv.org/abs/1707.02569 (best rank-one approximation ratio). Sections 2, 4.2 and 5.3. No 3x3x3x3 value in the parts read.

## Four-qubit states (used for the remark at d = 2)

- arXiv:quant-ph/0005013, https://arxiv.org/abs/quant-ph/0005013 (Higuchi, Sudbery, How entangled can two couples get?). Section 3, definition of the four-qubit state M4 used in Claim 2.
- arXiv:2608.21185, https://arxiv.org/abs/2608.21185 (The Entanglement Content of Quantum Measurement Bases). Abstract, and the section on maximal entanglement and local discrimination, Eq. (66) and the text after it. It gives the squared overlap 2/9 for M4. A keyword search found no four-qutrit value.
- arXiv:quant-ph/0407135, https://arxiv.org/abs/quant-ph/0407135 (Complete hierarchies of efficient approximations to problems in entanglement theory). Section IV.2. It treats another one-parameter family of four-qubit states numerically. No qutrit value.
- arXiv:2212.11690, https://arxiv.org/abs/2212.11690 (geometric measure for four-qubit systems). Keyword search for the Higuchi-Sudbery state only.

## Opened and found not to bear on the result

- arXiv:2611.05757, https://arxiv.org/abs/2611.05757 (four and seven qubits). Abstract and headings. It treats entropies of qubit states.
- arXiv:2503.23247, https://arxiv.org/abs/2503.23247 (non-multiplicativity of the geometric measure). Abstract and keyword search. It treats mixed states near the antisymmetric projector. No hit for 1/12, 11/12 or 8/9.
- arXiv:2601.23243, https://arxiv.org/abs/2601.23243 (hierarchies for the geometric measure). Abstract and one keyword search. No four-qutrit result seen.
- arXiv:1705.07160, https://arxiv.org/abs/1705.07160 (theoretical and computational aspects of entanglement). Abstract and keyword searches. No four-qutrit result seen.
- arXiv:2601.19677, https://arxiv.org/abs/2601.19677 (transversal gates and the AME(4,3) state). Abstract only. It concerns local symmetries.
- arXiv:1506.04788, https://arxiv.org/abs/1506.04788 (minimal decomposition entropy). Abstract and keyword search. No four-qutrit result seen.
- arXiv:2508.04310, https://arxiv.org/abs/2508.04310 (parity of permutations). Table 1 and Supplement III. No four-qutrit value above 8/9.
- arXiv:1805.00364, https://arxiv.org/abs/1805.00364 (Young diagram subspaces). Theorem 1. It bounds one-party Schmidt coefficients.
- Enriquez, Wintrowicz, Zyczkowski, Maximally Entangled Multipartite States: A Brief Survey, J. Phys. Conf. Ser. 698 (2016) 012003, https://doi.org/10.1088/1742-6596/698/1/012003. Table 1 and Section 5.6. For four qutrits it lists only the AME state (log 9 for all q) and the symmetric state D[4,(2,1,1,0)] (log 12 for q = 1 and 2, log(16/3) in the last column). Neither is the state used here.
- Zenodo records 24612507 and 24627728. Abstracts only. They treat AME(4,3) for other questions.

## Searches without a relevant hit

- Zenodo API, two queries (geometric entanglement with qutrit, four qutrits), newest first, titles of up to 15 hits each read.
- Web searches: four-qutrit counterexample to 8/9, minimal spectral norm of 3x3x3x3 tensors, github.io and Zenodo pages, invariant states of identity and swap type, one-parameter families through the Higuchi-Sudbery state. No source with a four-qutrit value above 8/9.
'''.replace('BOUND','about %.3f'%best))
r=json.load(open('out/summary.json'))
def rs(k,a,b): assert r[k].count(a)==1,(k,a); r[k]=r[k].replace(a,b)
rs('result','Every state within distance 0.044 also','Every unit state within Euclidean distance 0.044 also')
rs('result','modulo local unitaries.','modulo local unitaries (this part rests on exact computer ranks and gives no radius).')
r['notes'][1]="Hypotheses: pure four-party states, G as defined in the problem. The local maximum statement rests on exact computer ranks and gives no radius."
r['notes'][2]="Open: the global maximum of G for four qutrits. Heuristic searches found no overlap below 1/12: 562 random starts (best 0.0884) and 6621 symmetric subspace runs (best 0.0833, 25 below 0.0834)."
r['notes'][3]+=" The general existence bound in Theorem 1.5 of arXiv:1803.09788 gives only 0.54 for tensors of this size."
r['sources'].append("Highly entangled tensors, arXiv:1803.09788, https://arxiv.org/abs/1803.09788, Theorem 1.5, general bound on the least spectral norm of unit tensors")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I fix1.py && cd out && OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt; grep "reference state:" check_output.txt; grep -c "\[NO\]" check_output.txt; tail -2 check_output.txt

description:
Apply all seven review fixes and rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-25T12:22:11

````
Theorem 1.5 bound n=3,k=4: 0.5375232912208533
exit 0
CLAIM 1: PASS  G(psi) = 11/12 > 8/9, and every unit state within Euclidean distance 0.044 of psi also has G > 8/9
CLAIM 2: PASS  exact G for e^{it} d_ac d_bd - e^{-it} d_ad d_bc, all d >= 2. For d = 3 it exceeds 8/9 exactly when |t| < 45 degrees
CLAIM 3: PASS  among all states x d_ac d_bd - y d_ad d_bc the largest G is 1-1/(2d(d-1)) for d >= 3 and 7/9 for d = 2
CLAIM 4: PASS  psi has the largest G among states antisymmetric in parties (1,2) and in (3,4), unique up to local unitaries
CLAIM 5: PASS  psi is a strict local maximum of G modulo local unitaries (uses exact computer ranks, no radius is computed)
ALL CLAIMS PASS
    [ok] reference state: all three two-party marginals are I/9, so each squared overlap is at most <ab|I/9|ab> = 1/9, and |0000> attains 1/9. So its G is 8/9
0
time 21 s
ALL CLAIMS PASS
````

### TOOL CALL Bash  2026-12-25T12:22:21

````
command:
cd /WORK
sed -i 's/best overlap 0\.08847, which/best overlap 0.08848, which/' out/README.md
sed -i 's/(best 0\.0884)/(best 0.08848)/; s/(best 0\.0833, 25/(best 0.083335, 25/' out/summary.json
cat >> out/log.md <<E
- $(date -u) Revision after an independent report (no fatal problem, seven minor points). Changes: Lemma 5.1 now says the 200 points come from the seeded generator. The README and the result state that Claim 5 rests on exact computer ranks and gives no radius. sources.md merged to one entry per source, with conflicting entries removed. README gives counts (25 runs below 0.0834, 91 below 0.084, none below 1/12). The reason why marginals I/9 bound the overlap by 1/9 was added to the checker label and to proof.md. arXiv:1803.09788 opened and cited, its Theorem 1.5 gives 0.5375 here. The distance 0.044 is now called Euclidean. No claim changed. Checker rerun: all five claims pass, exit 0. Public issue search: no issue names the problem.
E
grep -n "0.0884\|0.08848" out/README.md out/summary.json | cut -c1-160
grep -nE "^[^\`]*;" out/README.md out/proof.md out/sources.md out/log.md out/summary.json | cut -c1-120
grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|user|notes\.md|/lvm" out | head
grep -oE "(arXiv:[a-z/-]*[0-9.]+[0-9]|record [0-9]+), https" out/sources.md | sort | uniq -d
python3 -I -c "
import json,re;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']),len(re.findall(r'\.(?: |$)',r['result'])),len(r['sources']))"
python3 -I /TOOLS/list_issues.py PC-10484 | head -2; ls -R out | head -30

description:
Finish rounding and log, then lint all deliverables
````

### TOOL CALL WebSearch  2026-12-25T12:22:22

````
query:
four qutrits maximal geometric measure of entanglement 11/12 antisymmetric pairs state exceeds AME(4,3) 2026

mode:
standard
````

### TOOL RESULT  2026-12-25T12:22:22

````
out/README.md:37:- `src/search.py`: 562 runs from random starts (some cut off by the time limit), best overlap 0.08848, which is worse than $1/12=0.08333\ldots$
out/summary.json:25:  "Open: the global maximum of G for four qutrits. Heuristic searches found no overlap below 1/12: 562 random starts (best 0.08848) and 6621 
arXiv:2512.02749, https
[setup value] negative result 101 8 10
0 issue(s) name PC-10484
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
rank_exact.log
search_random.log
search_symmetric.log

out/src:
kernel.py
limitset.py
rank_exact.py
search.py
symsearch.py
theta.py
````

### TOOL RESULT  2026-12-25T12:22:27

````
Web search results for query: "four qutrits maximal geometric measure of entanglement 11/12 antisymmetric pairs state exceeds AME(4,3) 2026"

Links: [{"title":"Absolutely maximally entangled pure states of multipartite quantum systems","url":"https://arxiv.org/pdf/2508.04777"},{"title":"Absolutely Maximally Entangled states, combinatorial designs and multi-unitary matrices","url":"https://arxiv.org/pdf/1506.08857"},{"title":"PhD thesis: Multipartite entanglement and quantum algorithms","url":"https://arxiv.org/pdf/1706.08318"},{"title":"Introduction to quantum entanglement in many-body systems","url":"https://arxiv.org/pdf/2402.09523"},{"title":"Maximal Entanglement: Applications in Quantum Information and Particle Physics","url":"https://arxiv.org/pdf/1906.12099"},{"title":"Quantum version of the Euler's problem: a geometric perspective","url":"https://arxiv.org/pdf/2212.03903"},{"title":"Operational approach to Bell inequalities: applications to qutrits","url":"https://arxiv.org/pdf/1606.01991"},{"title":"Analog preparation of absolutely maximally entangled states","url":"https://arxiv.org/pdf/2611.37787"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2410.15864"},{"title":"How entangled can a multi-party system possibly be?","url":"https://arxiv.org/pdf/1710.02267"}]

The search didn't turn up anything on the specific claim in your query: a four-qutrit state with maximal geometric entanglement built from 11/12 antisymmetric pairs that exceeds AME(4,3). The results cover AME(4,3) itself and a related conjecture about geometric entanglement.

- **Geometric entanglement conjecture:** A 2025 review notes that AME(4,3) is conjectured to provide maximal geometric entanglement, defined by the geodesic distance to the set of separable pure states. The same review says this property is not universal: it does not hold for AME(4, d) with d = 4 and 6, as in these cases states with larger geometric entanglement were found. I found no d=3 counterexample in these results.
- **Uniqueness of AME(4,3):** Another source reports that all AME(4,3) states are locally equivalent to |Ψ_P9⟩, which makes a claimed counterexample for d=3 a strong result that would need checking.
- **Construction:** The standard AME(4,3) state is given explicitly as a sum over i,j=0,1,2 of |i⟩|j⟩|i+j⟩|i+2j⟩, with a quantum circuit for it described in a sequence of a Fourier F3 and C3-adders.

I could not verify the 11/12 antisymmetric-pairs construction or whether it beats AME(4,3). A follow-up search on the source paper for the 2025 review's reference [90], or on "maximal geometric entanglement four qutrits" with a 2026 date, would be the next step.


````

### TOOL CALL Bash  2026-12-25T12:22:31

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 1710.02267 | cut -c1-900 | head -30; for w in qutrit "sqrt{12}" "1/12" "11/12" "four"; do echo "== $w"; $P 1710.02267 --grep "$w" | cut -c1-260 | head -6; done

description:
Check one new search lead for a four-qutrit value
````

### TOOL RESULT  2026-12-25T12:22:32

````
cache file: /PAPERS/1710.02267.txt (801 lines)
# How entangled can a multi-party system possibly be?

arXiv:1710.02267 (fetched 2026-12-25)

## Abstract

The geometric measure of entanglement of a pure quantum state is defined to be its distance to the space of product (seperable) states. Given an $n$-partite system composed of subsystems of dimensions $d_1,\ldots, d_n$, an upper bound for maximally allowable entanglement is derived in terms of geometric measure of entanglement. This upper bound is characterized exclusively by the dimensions $d_1,\ldots, d_n$ of composite subsystems. Numerous examples demonstrate that the upper bound appears to be reasonably tight.

Full text source: arxiv html

section headings:
   11: # How entangled can a multi-party system possibly be?
   33: ###### Abstract
   37: ###### pacs
   40: ## I Introduction
   50: ## II Geometric measure of entanglement (GME)
  166: ## III The theoretical upper bound
  243: ## IV Examples
  582: ## V Concluding remarks
  592: ## Appendix
  620: ## References
== qutrit
  368: Example 5: 3-qutrit system. In this case, the theoretical upper bound is $1.1547$. It can be verified that
  369: the GME of the 3-qutrit GHZ state
  374: $\ket{\phi_{\Psi}}=\ket{000}$. On the other hand, the GME of the 3-qutrit Dicke state $\ket{\Psi}=\frac{1}{\sqrt{6}}(\ket{012}+\ket{021}+\ket{102}+\ket{120}+\ket{201}+\ket{210})$ is $1.0282$ with the closest product state
  378: where $\ket{\phi}=(\ket{0}+\ket{1}+\ket{2})/\sqrt{3}$. Notice that this $3$-qutrit Dicke state has the same entanglement content as the $4$-qubit state in Example 2.
  380: Example 6: 4-qutrit system. In this case, the theoretical upper bound $1.2709$. The GME of the following state, [ 41 , (B1)] ,
  413: Remark 2. The results in Examples 2 and 6-7 are summarized inTable 2 . From Table 2 we can see that the theoretical upper bound of entanglement allowed in all $4$-qubit systems can be overpassed by the GME of a particular $4$-qutrit state, and the theor
== sqrt{12}
== 1/12
== 11/12
== four
````

## ASSISTANT  2026-12-25T12:22:35

That lead has a four-qutrit example, so I'm reading it in full before closing.

### TOOL CALL Bash  2026-12-25T12:22:36

````
command:
cd /WORK; sed -n '166,175p;225,242p;378,470p' /PAPERS/1710.02267.txt | cut -c1-600; python3 -c "
for m in (1/27,1/12,1/9): print(m,(2-2*m**.5)**.5)"

description:
Read the four-qutrit example and compare values
````

### TOOL RESULT  2026-12-25T12:22:36

````
## III The theoretical upper bound

In this section, a theoretical upper bound is proposed for entanglement possibly allowed by a given $n$-partite system.

Define

$\sigma\triangleq\min\left\{\langle\Psi|\phi_{\Psi}\rangle:|\Psi\rangle\in{\cal H},\langle\Psi|\Psi\rangle=1\right\},$

(14)

$\sigma({\cal A})\geq 1/\sqrt{d_{1}\cdots d_{n-1}}.$

(18)

Because this is true for all ${\cal A}$ with $\|{\cal A}\|=1$, by the definition of $\sigma$, we have
$\sigma\geq 1/\sqrt{d_{1}\cdots d_{n-1}}$.
Therefore, the upper bound is

$d\leq\sqrt{2-2/{\sqrt{d_{1}\cdots d_{n-1}}}}.$

(19)

In particular, for an $n$-qubit system, namely $d_{k}=2$ for all $k=1,\ldots,n$, ( 19 ) reduces to

$d\leq\sqrt{2-2/\sqrt{2^{n-1}}}.$

(20)

where $\ket{\phi}=(\ket{0}+\ket{1}+\ket{2})/\sqrt{3}$. Notice that this $3$-qutrit Dicke state has the same entanglement content as the $4$-qubit state in Example 2.

Example 6: 4-qutrit system. In this case, the theoretical upper bound $1.2709$. The GME of the following state, [ 41 , (B1)] ,

$\displaystyle\ket{\Psi}$
$\displaystyle=$
$\displaystyle\frac{1}{3}(\ket{0000}+\ket{0112}+\ket{0221}+\ket{1011}+\ket{1120}$

$\displaystyle~~+\ket{1202}+\ket{2022}+\ket{2101}+\ket{2210})$

is $1.1547$ with the closest product state

$\ket{\phi_{\Psi}}=\ket{\phi}\otimes\ket{\phi}\otimes\ket{\phi}\otimes\ket{\phi},$

where $\ket{\phi}=(\ket{0}+\ket{1}+\ket{2})/\sqrt{3}$.

Example 7: 4-ququart system. In this case, the theoretical upper bound is $1.3229$. The GME of the following 3-uniform state, [ 42 , (B4)] ,

$\displaystyle\ket{\Psi}$
$\displaystyle=$
$\displaystyle\frac{1}{4}\left(\ket{0000}+\ket{0123}+\ket{0231}+\ket{0312}\right.$

$\displaystyle+\ket{1111}+\ket{1032}+\ket{1320}+\ket{1203}$

$\displaystyle+\ket{2222}+\ket{2301}+\ket{2013}+\ket{2130}$

$\displaystyle+\left.\ket{3333}+\ket{3210}+\ket{3102}+\ket{3021}\right)$

is $1.2247$, with the closest product state

$\ket{\phi_{\Psi}}=\ket{\phi}\otimes\ket{\phi}\otimes\ket{\phi}\otimes\ket{\phi},$

where
$\ket{\phi}=-(i\ket{0}+i\ket{1}+\ket{2}-\ket{3})/2$. Interestingly, the GME of this $4$-ququart system is the same as the theoretical upper bound of entanglement possibly allowed by all $5$-qubit systems. It should be noted that the pure state $\ket{\Psi}$ is not symmetric. Intuitively, the closest product state should also be non-symmetric. Interestingly, for this state, the largest U-eigenvalue can be obtained with the above product state $\ket{\phi_{\Psi}}$ which is symmetric. The same is true for Example 6.

Remark 2. The results in Examples 2 and 6-7 are summarized inTable 2 . From Table 2 we can see that the theoretical upper bound of entanglement allowed in all $4$-qubit systems can be overpassed by the GME of a particular $4$-qutrit state, and the theoretical upper bound of entanglement allowed in all $4$-qutrit systems can be approached by the GME of a particular $4$-ququart state.

Table 2:

$4$-party
theoretical upper bound
best GME found

$4$-qubit
1.1371
1.0282

$4$-qutrit
1.2709
1.1547

$4$-ququart
1.3229
1.2247

Example 8: $2\times 2\times 3$ system.
For this example, the first two particles are qubits whereas third one is a qutrit. The theoretical upper bound is 1. It can be verified that the GME of the following 1-uniform state, [ 42 , (A2)] ,

$\displaystyle|\Psi\rangle=\frac{1}{\sqrt{6}}(\ket{000}+\ket{110}+\ket{011}+\ket{101}+\ket{002}-\ket{112}).$

is $0.9194$ with the closest product state

$\ket{\phi_{\Psi}}=\ket{\phi_{1}}\otimes\ket{\phi_{2}}\otimes\ket{\phi_{3}},$

where

$\displaystyle\ket{\phi_{1}}$
$\displaystyle=$
$\displaystyle(0.2887+0.1283i)\ket{0}+(-0.1999-0.9275i)\ket{1},$

$\displaystyle\ket{\phi_{2}}$
$\displaystyle=$
$\displaystyle(-0.0366-0.3138i)\ket{0}+(-0.6964+0.6443i)\ket{1},$

$\displaystyle\ket{\phi_{1}}$
$\displaystyle=$
$\displaystyle(0.5420-0.2983i)\ket{0}+(-0.4013-0.1367i)\ket{1}$

$\displaystyle+(-0.5+0.4331i)\ket{2}.$

Example 9: $2\times 3\times 3$ system. In this case, the theoretical upper bound is $1.0879$. It can be ver
[... 512 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T12:22:48

````
command:
cd /WORK; cat > fix2.py <<'E'
import json,subprocess
def sub(fn,a,b):
    s=open(fn).read(); assert s.count(a)==1,(fn,a); open(fn,'w').write(s.replace(a,b))
sub('out/README.md',"We do not claim that $11/12$ is the maximum.","The general bound in Eq. (18) of arXiv:1710.02267 gives an overlap of at least $1/27$, so the maximum lies between $11/12$ and $26/27$. We do not claim that $11/12$ is the maximum.")
sub('out/README.md',"arXiv:2506.15609 calls $8/9$ the largest possible value.","arXiv:2506.15609 calls $8/9$ the largest possible value. Table 2 of arXiv:1710.02267 lists the same value (distance 1.1547) as the best found for four qutrits. The distance for $\\psi$ is 1.1927.")
sub('out/sources.md',"\n## Closest earlier results\n","- arXiv:1710.02267, https://arxiv.org/abs/1710.02267 (How entangled can a multi-party system possibly be?). Eq. (18) and (19), Example 6 and Table 2. The best value listed for four qutrits is the distance 1.1547, which is overlap 1/9. The general bound gives overlap at least 1/27.\n\n## Closest earlier results\n")
s=open('out/sources.md').read().replace("so it is not a counterexample.\n- arXiv:1710","so it is not a counterexample.\n- arXiv:1710").replace("counterexample.\n\n- arXiv:1710","counterexample.\n- arXiv:1710"); open('out/sources.md','w').write(s)
r=json.load(open('out/summary.json'))
r['notes'][2]+=" The general bound of arXiv:1710.02267 leaves the maximum between 11/12 and 26/27."
r['sources'].append("How entangled can a multi-party system possibly be?, arXiv:1710.02267, https://arxiv.org/abs/1710.02267, Eq. (18), Example 6 and Table 2, general bound 1/27 and best listed four-qutrit value equal to the 8/9 state")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
d=subprocess.run(['date','-u'],capture_output=True,text=True).stdout.strip()
open('out/log.md','a').write(f"- {d} Fresh web search on the exact claim: no four-qutrit value above 8/9. One new lead opened, arXiv:1710.02267. Its best four-qutrit value is again the 8/9 state. Its general bound shows that the maximum is at most 26/27. Both facts added to the README, the sources and the result.\n")
E
python3 -I fix2.py; rm fix1.py fix2.py; python3 -I -c "import json;json.load(open('out/summary.json'));print('json ok')"; grep -n "1710" out/*.md out/summary.json | cut -c1-110; grep -nE ";" out/README.md out/sources.md out/log.md out/summary.json | head -3; tail -1 out/check_output.txt; echo "- 12:3x UTC review fixes done, all seven points, plus arXiv:1710.02267 cited" >> notes.md

description:
Add the comparison paper to the deliverables and validate
````

### TOOL RESULT  2026-12-25T12:22:48

````
json ok
out/README.md:27:- The bound $8/9$ was conjectured in arXiv:2508.04777 (Section III.1 and Appendix C.2), based
out/README.md:35:The maximum of $G$ over all four-qutrit states is not determined. The general bound in Eq. (1
out/log.md:18:- Fri Dec 25 12:22:48 UTC 2026 Fresh web search on the exact claim: no four-qutrit value above 8
out/sources.md:12:- arXiv:1710.02267, https://arxiv.org/abs/1710.02267 (How entangled can a multi-party system
out/summary.json:20:  "How entangled can a multi-party system possibly be?, arXiv:1710.02267, https://arxiv.org
out/summary.json:26:  "Open: the global maximum of G for four qutrits. Heuristic searches found no overlap belo
ALL CLAIMS PASS
````

## ASSISTANT  2026-12-25T12:22:49

Done.
