# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90131. Model: claude-opus-5-5. All times are UTC. The record covers 2026-12-18T04:36:48 to 2026-12-18T05:19:59.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

## USER  2026-12-18T04:36:48

Work on PC-90131: follow the instructions for this folder.

### TOOL CALL Bash  2026-12-18T04:36:51

````
command:
date -u && ls -la && ls -la input/ && cat plan.md

description:
Show time, list folder and read the plan
````

### TOOL RESULT  2026-12-18T04:36:51

````
Fri Dec 18 04:36:51 UTC 2026
total 56
drwxrwxr-x  6 user user 4096 Dec 18 04:36 .
drwxrwxr-x 13 user user 4096 Dec 18 04:36 ..
-rw-rw-r--  1 user user 5594 Dec 18 04:36 CLAUDE.md
drwxrwxr-x  3 user user 4096 Dec 18 04:26 dl
drwxrwxr-x  2 user user 4096 Dec 18 04:23 input
drwxrwxr-x  3 user user 4096 Dec 18 04:35 out
-rw-rw-r--  1 user user 8445 Dec 18 04:36 plan.md
-rw-rw-r--  1 user user    0 Dec 18 04:24 run_triage.err
-rw-rw-r--  1 user user 5422 Dec 18 04:36 run_triage.json
-rw-rw-r--  1 user user    0 Dec 18 04:36 run_worker.err
-rw-rw-r--  1 user user    0 Dec 18 04:36 run_worker.json
drwxrwxr-x  2 user user 4096 Dec 18 04:30 scripts
-rw-rw-r--  1 user user  829 Dec 18 04:36 state.json
total 32
drwxrwxr-x 2 user user 4096 Dec 18 04:23 .
drwxrwxr-x 6 user user 4096 Dec 18 04:36 ..
-rw-rw-r-- 1 user user    2 Dec 18 04:23 accepted_results.json
-rw-rw-r-- 1 user user 1210 Dec 18 04:23 lessons.md
-rw-rw-r-- 1 user user 3490 Dec 18 04:23 problem.json
-rw-rw-r-- 1 user user 4866 Dec 18 04:23 proposal_issue.md
-rw-rw-r-- 1 user user    2 Dec 18 04:23 related_issues.json
DECISION: ATTEMPT
FULL_ANSWER_ODDS: 3%
KIND: proof
COMPUTE: light

# Plan for PC-90131 (UBB / mutually maximally entangled states beyond prime powers)

Realistic deliverable: fallback 1 (a short topological proof for every controlled gate in every dimension). The main target is a known open problem in symplectic topology. I give it about 3 percent.

## Main target

Prove Conjecture 7.1 of arXiv:2612.09574 for every d that is not a prime power. Statement: for every U in U(d^2) there is A in U(d) with mat(U vec(A)) in U(d). The minimum useful version is d = 6 for all U.

A counterexample is not a realistic target. Three independent numerical studies point the other way: SBZ for d <= 100, Brahmachari et al. for d = 3, 4, and my own check at d = 6 (below).

## Fallback targets

F1. Controlled gates, every d. Let U = (L1 ⊗ L2) (Σ_i |i⟩⟨i| ⊗ V_i) (L3 ⊗ L4), with arbitrary V_i in U(d), local L's, and control on either side. Then U has a maximally entangled input with a maximally entangled output.
Proof sketch, checked on paper but not written out:
- Write vec(A) = Σ_i |i⟩ ⊗ a_i, where a_i is row i of A. U acts row by row, a_i ↦ V_i a_i. So we need an orthonormal basis {a_i} for which {V_i a_i} is also orthonormal.
- The set F of orthonormal frames, taken up to the phase of each vector, is the flag manifold Fl(d) inside (CP^{d-1})^d.
- F is a Lagrangian submanifold. It is the orbit of the diagonal U(d) action at the central level Σ_i P_{a_i} = I of the moment map. Its dimension d(d-1) is half the ambient dimension.
- So [F]·[F] = ±χ(Fl(d)) = ±d!, which is nonzero. The product map (V_0, ..., V_{d-1}) is isotopic to the identity. Hence F meets its image, and this needs only ordinary intersection theory, not Floer theory.
- For transverse intersections this also gives at least d! solution orbits (each orbit is a torus of row phases).
The class contains:
- the problem's own calibration gate, the controlled shift,
- all diagonal gates (Brahmachari III.2) and hence all Schmidt-rank-2 gates (Cohen–Yu).
At d = 6 the controlled gates form a 216-dimensional family. Dressed diagonal gates and dressed Bell-diagonal gates (SBZ Lemma 6.1) give families of dimension at most 176 and 175. So the class is not contained in any class already settled.

F2. Gates with a local torus symmetry of rank d-1, every d. Take U that commutes with a rank-(d-1) torus S of local unitaries. Three cases are already covered:
- S = T ⊗ 1 gives controlled gates (F1).
- S = {D ⊗ conj(D)} gives U = W on span{|ii⟩} plus a diagonal part elsewhere. The phase-vector theorem of Idel–Wolf then gives an input Σ_i e^{iφ_i}|ii⟩ whose output is also maximally entangled.
- Generic graph-type tori {D ⊗ D^M} force U to be diagonal.
The remaining work is to classify the subtori and close each case, by symplectic reduction at μ_S = 0 (where L lie
[... 5541 more characters cut ...]
````

### TOOL CALL Bash  2026-12-18T04:36:53

````
command:
cat input/problem.json && echo ---- && cat input/proposal_issue.md && echo ---- && cat input/lessons.md && echo ---- && cat input/accepted_results.json input/related_issues.json && echo ---- && cat state.json && ls -R out dl scripts | head -50

description:
Read all input files and list existing folders
````

### TOOL RESULT  2026-12-18T04:36:53

````
{
 "id": "PC-090131",
 "no": 90131,
 "title": "Must every bipartite unitary preserve maximal entanglement for some input beyond prime powers?",
 "summary": "Let $d\\ge 2$ be an integer with at least two distinct prime divisors. On $\\mathbb C^d\\otimes\\mathbb C^d$, call a unit vector maximally entangled if its reduced density matrix on the first factor is $I_d/d$. Prove or disprove: for",
 "statement": "Let $d\\ge 2$ be an integer with at least two distinct prime divisors. On $\\mathbb C^d\\otimes\\mathbb C^d$, call a unit vector maximally entangled if its reduced density matrix on the first factor is $I_d/d$.\n\nProve or disprove: for every such $d$ and every unitary $U$ on the joint space, **there exists** a maximally entangled vector $\\psi$ for which $U\\psi$ is also maximally entangled. The input can depend on $U$, the output need not be the same ray, and no ancillary systems are allowed.\n\nEquivalently, put $\\mathrm{vec}(A)=\\sum_{i,j=0}^{d-1}A_{ij}|i\\rangle|j\\rangle$. Must some $A\\in U(d)$ give $B\\in U(d)$ under $\\mathrm{vec}(B)=U\\mathrm{vec}(A)$? The physical input is $\\mathrm{vec}(A)/\\sqrt d$. The first outstanding local dimension in this formulation is $6$.",
 "best_known": "Sawicki, Borówka and Życzkowski [1, Theorem 1.1, December 2026 preprint] report a proof for all prime powers, and explicitly leave other dimensions open in §7.2, Conjecture 7.1. Vanishing of the particular Floer invariant used there in the remaining dimensions does not establish displaceability. Special gates are understood even there: e.g. a unitary with a maximally entangled eigenvector, dressed on either side by local unitaries [1, Lemma 6.1]. See also the original two-qubit result [2] and the UBB formulation [3].\n\nA calibration at $d=6$: for $U|i,j\\rangle=|i,(j+i)\\bmod 6\\rangle$, the choice $A=I$ gives Schmidt rank three at the output. But for $A_{ij}=\\omega^{ij}/\\sqrt 6$ with $\\omega=e^{2\\pi i/6}$, one gets $B_{ij}=\\omega^{-i^2}A_{ij}$, which is unitary. Failure on one input does not rule out the others.",
 "field": "quantum_information",
 "sub": "other",
 "also": [],
 "tags": [],
 "status": "open",
 "type": "conjecture",
 "tier": "research_frontier",
 "evidence": "E3",
 "checked": "2026-12-16",
 "verification": "expert",
 "sources": [
  {
   "url": "https://arxiv.org/abs/2612.09574",
   "title": "Maximally entangled states are non-displaceable in prime-power local dimensions",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/1506.07709",
   "title": "Certainty relations, mutual entanglement and non-displacable manifolds",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2210.13307",
   "title": "Dual unitaries as maximizers of the distance to local product gates",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/1905.04005",
   "title": "A monotone Lagrangian casebook",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/1507.05842",
   "title": "Generating the Fukaya categories of Hamiltonian G-manifolds",
   "role": "background"
  },
  {
   "url": "https://arxiv.org/abs/2306.02755",
   "title": "Quantum operations with the time axis in a superposed direction",
   "role": "background"
  }
 ],
 "proposers": [
  {
   "name": "Xinglang Zhang",
   "affiliation": "Independent Researcher"
  },
  {
   "name": "Zhiqing Cui",
   "affiliation": "HKUST"
  }
 ],
 "community_issue": 1679,
 "url": "https://github.com/OpenRSI-Foundation/physics-commons/issues/1679"
}----
# [New problem] Must every bipartite unitary preserve maximal entanglement for some input beyond prime powers?

### Field

Quantum information — bipartite gates and pure-state entanglement

### Statement

Let $d\ge 2$ be an integer with at least two distinct prime divisors. On $\mathbb C^d\otimes\mathbb C^d$, call a unit vector maximally entangled if its reduced density matrix on the first factor is $I_d/d$.

Prove or disprove: for every such $d$ and every unitary $U$ on the joint space, **there exists*
[... 6734 more characters cut ...]
````

### TOOL CALL Bash  2026-12-18T04:36:56

````
command:
cat out/log.md && echo ---- && cat out/sources.md && echo ---- && head -30 out/num/*.txt && wc -c dl/arxiv/*.txt && cat run_triage.json | head -c 3000

description:
Read existing log, sources and numeric outputs
````

### TOOL RESULT  2026-12-18T04:36:56

````
# Log PC-90131 triage

- 2026-12-18T04:26:35Z Read all inputs (problem.json, proposal_issue.md, related_issues.json = [], accepted_results.json = [], lessons.md). No earlier issues or accepted results.
- 2026-12-18T04:27:09Z Downloaded arXiv abstracts of the 5 arXiv sources and the HTML of 2612.09574v1 (Sawicki, Borowka, Zyczkowski). Read it in full. Prime-power proof is Evans-Lekili Ex. 7.2.3 plus Smith Thm 4.11 (HF over F_p nonzero), quoted as input. Theorem 4.2 there says HF vanishes over every field when d is not a prime power. Conjecture 7.1 (all d) and 7.2 (Hamiltonian) stated open. Concluding remarks report numerics for d<=100 supporting a positive answer. No treatment of controlled unitaries.
- 2026-12-18T04:28:16Z Read 2210.13307v2 (Brahmachari et al.) Sec. III.1, III.2, IV, VI. UBB stated as conjecture for d>2. Sec. III.2 proves UBB for diagonal unitaries up to local dressing, all d. Numerical Sinkhorn-like algorithm always found ME pairs (d=3,4 shown).
- 2026-12-18T04:28:23Z Read 1506.07709v3 (Puchala et al.) Prop. 1 and Sec. V. Two-qubit case proved. Conjecture for N>=3 posed via non-displaceability of U(N)/U(1) in CP^{N^2-1}.
- 2026-12-18T04:29:16Z No pdftotext here. Wrote scripts/pdftext.py (zlib stream decoder) and extracted text of 1905.04005 (Smith) and 1507.05842 (Evans-Lekili). Smith Thm 4.10: for n not a prime power the Amarzaya-Ohnita-Chiang PSU(n) in CP^{n^2-1} is narrow (HF=0) over every field, relative spin structure and flat line bundle. Smith credits Iriyeh (powers of 2) and Evans-Lekili Ex. 7.2.3 (powers of p, wide in char p). So prime-power non-displaceability was already a consequence of 2015-2019 work. Local systems do not rescue the Floer route at d=6.
- 2026-12-18T04:30:26Z Web searches (generic queries, no personal data). Found no follow-up to 2612.09574 that settles non-prime-power d. Found Cohen-Yu arXiv:1211.5201 (Schmidt-rank-2 unitaries are locally diagonal, hence covered by Brahmachari III.2) and Chen-Yu arXiv:1403.5720 (Schmidt rank 3 controlled only for d_A<=3). Found no published UBB proof for general controlled unitaries.
- 2026-12-18T04:32:09Z Wrote scripts/ubb_check.py (alternating polar projections, Brahmachari Sec. IV.1). Calibration gate of the problem confirmed: Fourier input residual 8.9e-16, identity input residual 1.0. d=6: 8 Haar U(36) gates gave residuals <= 2.3e-12 for 7 and 5.0e-08 for 1 (slow convergence, 3000 iterations cap). 8 random controlled gates all < 1e-12. Outputs in out/num/. Supports a positive answer, as SBZ report. Not a proof.
- 2026-12-18T04:32:21Z Opened arXiv abstracts 1211.5201 (Cohen-Yu: Schmidt-rank-2 unitaries are locally diagonal, any dimensions) and 1403.5720 (Chen-Yu: Schmidt rank 3 is controlled when d_A<=3). Sketched fallback 1 (controlled gates, all d): the orthonormal-frame locus F = Fl(d) in (CP^{d-1})^d is Lagrangian (central moment-map level), chi(Fl(d)) = d! != 0, so [F].[F] = +-d! and F meets V(F) for every product V. Dimension count: controlled gates form a 216-dim family at d=6, above the <=176-dim dressed diagonal and dressed Bell-diagonal families. Proof not yet written or checked.
- 2026-12-18T04:35:04Z Opened arXiv abstract 1408.5728 (Idel-Wolf, Sinkhorn normal form for unitaries, symplectic proof). It gives UBB for gates commuting with the torus {D (x) conj(D)} (U acts on span{|ii>} and diagonally elsewhere), a candidate piece of fallback 2. Considered a Entov-Polterovich stem route for the main target (all fibres of fixed non-uniform Schmidt spectrum displaceable implies L superheavy). Not checked. Product-state fibre is displaceable for d>=4 by a dimension count, which does not settle the other fibres. Writing plan.md.
- 2026-12-18T04:36:18Z Wrote plan.md (ATTEMPT, odds 3%, proof, light) and out/sources.md. Main deliverable expected: fallback F1 (controlled gates, all d).
----
# Sources opened during triage of PC-90131

All files were saved under `dl/arxiv/` and read as data only.

1. A. Sawicki, A. Borówka, K. Życzkowski, "Maxim
[... 7829 more characters cut ...]
````

### TOOL CALL Bash  2026-12-18T04:40:20

````
command:
cat scripts/ubb_check.py | head -80 && /WORK/hf-env/bin/python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 -c "import numpy,sys;print(sys.version, numpy.__version__)"; python3 -c "import scipy, sympy, mpmath; print(scipy.__version__, sympy.__version__, mpmath.__version__)"

description:
Check existing solver script and Python package versions
````

### TOOL RESULT  2026-12-18T04:40:20

````
"""Light numerical sanity check for triage of PC-90131 (not a proof).

Convention: vec(A) = sum_ij A_ij |i>|j>, index i*d+j (row-major).
For a unitary U on C^d (x) C^d we look for A in U(d) with B = mat(U vec(A)) in U(d).
Method: alternating polar projections (the algorithm of Brahmachari et al., arXiv:2210.13307, Sec. IV.1).
Residual = max_k |s_k(B) - 1| over singular values s_k of B, with A exactly unitary.
"""
import sys
import numpy as np


def haar(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    ph = np.diag(r) / np.abs(np.diag(r))
    return q * ph


def polar_u(m):
    x, s, yh = np.linalg.svd(m)
    return x @ yh


def residual(U, A, d):
    B = (U @ A.reshape(-1)).reshape(d, d)
    s = np.linalg.svd(B, compute_uv=False)
    return np.max(np.abs(s - 1.0))


def ubb_search(U, d, rng, seeds=20, iters=3000, tol=1e-12):
    best = (np.inf, None)
    Uh = U.conj().T
    for _ in range(seeds):
        A = haar(d, rng)
        for _ in range(iters):
            B = polar_u((U @ A.reshape(-1)).reshape(d, d))
            A = polar_u((Uh @ B.reshape(-1)).reshape(d, d))
            r = residual(U, A, d)
            if r < tol:
                break
        if r < best[0]:
            best = (r, A)
        if r < tol:
            break
    return best


def controlled(d, rng):
    U = np.zeros((d * d, d * d), dtype=complex)
    for i in range(d):
        U[i * d:(i + 1) * d, i * d:(i + 1) * d] = haar(d, rng)
    return U


def main():
    d = int(sys.argv[1])
    n = int(sys.argv[2])
    kind = sys.argv[3]
    seed = int(sys.argv[4])
    rng = np.random.default_rng(seed)
    if kind == "calib":
        # U|i,j> = |i, j+i mod d>, A_ij = w^{ij}/sqrt(d)
        U = np.zeros((d * d, d * d))
        for i in range(d):
            for j in range(d):
                U[i * d + (j + i) % d, i * d + j] = 1.0
        w = np.exp(2j * np.pi / d)
        A = np.array([[w ** (i * j) for j in range(d)] for i in range(d)]) / np.sqrt(d)
        print("calib Fourier input residual", residual(U, A, d))
        print("calib identity input residual", residual(U, np.eye(d), d))
        return
    res = []
    for t in range(n):
        U = haar(d * d, rng) if kind == "haar" else controlled(d, rng)
        r, _ = ubb_search(U, d, rng)
        res.append(r)
        print(kind, d, t, "best residual %.3e" % r, flush=True)
    res = np.array(res)
    print("SUMMARY", kind, d, "n=%d" % n, "solved(<1e-9)=%d" % np.sum(res < 1e-9), "max=%.3e" % res.max())

Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4
1.16.3 1.14.0 1.4.1
````

### TOOL CALL Bash  2026-12-18T04:40:26

````
command:
T=$(date -u +%Y-%m-%dT%H:%M:%SZ) && cat >> out/log.md <<EOF

# Log PC-90131 work stage

- $T Work stage started (clock start 04:36:51Z, hard stop 05:56Z). Read plan.md, CLAUDE.md, every file in input/ (problem.json, proposal_issue.md, lessons.md, accepted_results.json = [], related_issues.json = []) and the triage log. System python3 3.12.9 has numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1. Decision: main target (general U, non-prime-power d) has no concrete route (Floer theory vanishes by Smith Thm 4.10, and the classical intersection number of PU(d) is zero since chi(PU(d)) = 0). Going directly for fallback F1 (controlled gates, all d) with a full proof, a transversality count, and interval-certified solutions.
EOF
grep -n -i "control" dl/arxiv/sbz.txt | head -20; grep -n -i "Lemma 6.1" dl/arxiv/sbz.txt | head; python3 -I scripts/html2txt.py dl/arxiv/abs_1403.5720.html 2>/dev/null | grep -i -A3 "abstract" | head -20

description:
Log start and search SBZ text for controlled gates
````

### TOOL RESULT  2026-12-18T04:40:26

````
1921:Time optimal control in spin systems,
1502:Lemma 6.1 (Maximally entangled eigenvector criterion).
````

### TOOL CALL Bash  2026-12-18T04:40:29

````
command:
sed -n 1490,1600p dl/arxiv/sbz.txt; grep -o -i '<meta name="citation_abstract"[^>]*>\|<blockquote class="abstract[^<]*<[^>]*>[^<]*' dl/arxiv/abs_1403.5720.html | head -5

description:
Read SBZ Section 6 around Lemma 6.1 and Chen-Yu abstract
````

### TOOL RESULT  2026-12-18T04:40:29

````
unitary.

6 A maximally entangled eigenvector criterion

The argument used in the two-qubit case admits the following
dimension-independent formulation. Equation
(35) holds without change in local dimension
 $d$ : pre- and post-composition by local gates cannot alter Schmidt
coefficients. The only nontrivial step is therefore to find a
maximally entangled vector that the middle operator changes by a phase
alone.

Lemma 6.1 (Maximally entangled eigenvector criterion).

Suppose $U\in U(d^{2})$ can be written as

 $U=(u_{1}\otimes u_{2})\,A\,(v_{1}\otimes v_{2}),$ 

where $A\in U(d^{2})$ and
 $u_{1},u_{2},v_{1},v_{2}\in U(d)$ . Thus $u_{1}\otimes u_{2}$ and
 $v_{1}\otimes v_{2}$ are local gates on $\mathbb{C}^{d}\otimes\mathbb{C}^{d}$ . If $A$ has a
maximally entangled eigenvector $\lvert B\rangle$ , then

 $\mathcal{M}_{d}\cap U\mathcal{M}_{d}\neq\varnothing.$ 

Proof.

Let $\lvert\psi\rangle=(v_{1}\otimes v_{2})^{\dagger}\lvert B\rangle$ . It is maximally
entangled. If $A\lvert B\rangle=e^{i\theta}\lvert B\rangle$ , then

 $U\lvert\psi\rangle=e^{i\theta}(u_{1}\otimes u_{2})\lvert B\rangle,$ 

which is also maximally entangled. Thus the output ray belongs both to
 $\mathcal{M}_{d}$ and to $U\mathcal{M}_{d}$ .
∎

Two bipartite gates $U$ and $A$ are called locally equivalent
when

 $U=L_{\mathrm{out}}AL_{\mathrm{in}},$ 

where $L_{\mathrm{in}}$ and $L_{\mathrm{out}}$ are local product
unitaries. In this situation we also call $U$ a locally
dressed version of $A$ . The lemma gives a sufficient, constructive
criterion for any such factorization.

Equivalently, the proof follows the state through the three factors:

 $\lvert\psi\rangle\xmapsto{v_{1}\otimes v_{2}}\lvert B\rangle\xmapsto{A}e^{i\theta}\lvert B\rangle\xmapsto{u_{1}\otimes u_{2}}e^{i\theta}(u_{1}\otimes u_{2})\lvert B\rangle.$ 

It is not claimed to characterize every gate having the UBB property.

6.1 A Bell-diagonal family in arbitrary dimension

Let $\mathbb{Z}/d\mathbb{Z}$ denote the cyclic group of residue classes;
we represent its elements by $0,1,\ldots,d-1$ , and all index arithmetic
below is modulo $d$ . Set $\zeta_{d}=e^{2\pi i/d}$ . Define the shift and
clock, or Weyl, operators
on the computational basis of $\mathbb{C}^{d}$ by

 $X_{d}\lvert j\rangle=\lvert j+1\!\!\!\pmod{d}\rangle,\hskip 20.00003ptZ_{d}\lvert j\rangle=\zeta_{d}^{j}\lvert j\rangle.$ 

Both operators are unitary. They obey
 $Z_{d}X_{d}=\zeta_{d}X_{d}Z_{d}$ and generate the finite-dimensional analogue of
phase-space translations.
Recall the reference maximally entangled state $\lvert\Phi_{d}\rangle$ from
Subsection 2.2. The generalized Bell states

 $\lvert B_{ab}\rangle:=(I_{d}\otimes X_{d}^{a}Z_{d}^{b})\lvert\Phi_{d}\rangle=\frac{1}{\sqrt{d}}\sum_{j=0}^{d-1}\zeta_{d}^{bj}\lvert j\rangle\otimes\lvert j+a\rangle,\hskip 20.00003pta,b\in\mathbb{Z}/d\mathbb{Z},$ 

(39)

form an orthonormal basis. Indeed,

 $\displaystyle\langle B_{ab}\mid B_{a^{\prime}b^{\prime}}\rangle$ 
 $\displaystyle=\delta_{a,a^{\prime}}\frac{1}{d}\sum_{j=0}^{d-1}\zeta_{d}^{(b^{\prime}-b)j}=\delta_{a,a^{\prime}}\delta_{b,b^{\prime}}.$ 

(40)

The last step is the finite geometric-series identity: the sum of all
powers of a nontrivial $d$ th root of unity is zero. There are $d^{2}$ 
such orthonormal states in the $d^{2}$ -dimensional bipartite Hilbert
space, so they form a basis.

Each state is maximally entangled. This follows immediately from
(39), because it is obtained from $\lvert\Phi_{d}\rangle$ 
by a unitary on the second subsystem. Directly,

 $\displaystyle\rho_{A}(B_{ab})$ 
 $\displaystyle=\Tr_{B}\lvert B_{ab}\rangle\!\langle B_{ab}\rvert$ 

 $\displaystyle=\frac{1}{d}\sum_{j,k=0}^{d-1}\zeta_{d}^{b(j-k)}\lvert j\rangle\!\langle k\rvert\langle k+a\mid j+a\rangle=\frac{I_{d}}{d}.$ 

(41)

Let
 $\boldsymbol{\theta}=(\theta_{ab})_{a,b\in\mathbb{Z}/d\mathbb{Z}}$ with each
 $\theta_{ab}\in\mathbb{R}$ understood modulo $2\pi$ . Consider an
operator diagonal in the generalized Bell basis,

 $A_{\boldsymbol{\theta}}=\sum_{a,b\
[... 1209 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-18T04:40:33

````
query:
controlled unitary maps maximally entangled state to maximally entangled state every dimension flag manifold Lagrangian product of projective spaces

mode:
standard
````

### TOOL CALL WebSearch  2026-12-18T04:40:34

````
query:
orthonormal basis a_i such that U_i a_i orthonormal for any unitaries U_1,...,U_n non-displaceable flag manifold

mode:
standard
````

### TOOL RESULT  2026-12-18T04:40:40

````
Web search results for query: "controlled unitary maps maximally entangled state to maximally entangled state every dimension flag manifold Lagrangian product of projective spaces"

Links: [{"title":"On the Preservers of Maximally Entangled States","url":"https://arxiv.org/pdf/1909.05086"},{"title":"An Introduction to Quantum Entanglement: a Geometric Approach","url":"https://arxiv.org/pdf/quant-ph/0606228"},{"title":"On duality between quantum maps and quantum states","url":"https://arxiv.org/pdf/quant-ph/0401119"},{"title":"On Multiquantum Bits, Segre Embeddings and Coxeter Chambers","url":"https://arxiv.org/pdf/2502.00461"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2503.08646"},{"title":"Maximally entangled states are non-displaceable in prime-power local dimensions","url":"https://arxiv.org/pdf/2612.09574"},{"title":"A Curious Geometrical Fact About Entanglement","url":"https://arxiv.org/pdf/0707.3512"},{"title":"Two and Three Qubits Geometry and Hopf Fibrations","url":"https://arxiv.org/pdf/quant-ph/0310053"},{"title":"Entanglement of Sections, Examples Looking for a Theory","url":"https://arxiv.org/pdf/2304.01072"},{"title":"Quantum version of the Euler's problem: a geometric perspective","url":"https://arxiv.org/pdf/2212.03903"}]

The search turned up related literature, but no paper that matches the full query (controlled unitary maps, flag manifolds, and a product of projective spaces together).

- **Maps that preserve maximal entanglement:** Grossmann and Woerdeman characterize linear maps that send maximally entangled states to maximally entangled states when dim(X) divides dim(Y). Their answer has the form X ↦ (U⊗V)X^σ(U⊗V)*, with U and V unitary and σ either identity or transpose ([arXiv:1909.05086](https://arxiv.org/pdf/1909.05086)). This is the closest match to the "controlled unitary" part of your query.
- **Lagrangian structure:** The set of maximally entangled pure states is a Lagrangian submanifold of projective space. It is homogeneous, diffeomorphic to PSU(d), and sits in CP^(d²−1) ([arXiv:2612.09574](https://arxiv.org/pdf/2612.09574)). Another source identifies it with SU(N)/Z_N inside P^(N²−1) and notes it is also minimal ([arXiv:2502.00461](https://arxiv.org/pdf/2502.00461)).
- **Flag manifolds:** A 2025 paper studies isotropic and sometimes Lagrangian embeddings of generalized flag manifolds into products of other flag manifolds, such as products of Grassmannians. It notes that the general embedding is not Lagrangian, but gives a family of two-step flag manifolds that are Lagrangian in a product of Grassmannians ([arXiv:2503.08646](https://www.arxiv.org/pdf/2503.08646)). I did not find a source connecting this to entanglement or to controlled unitaries.

If you want the link between the controlled-unitary maps and the flag-manifold/Lagrangian picture, a follow-up search on the Grossmann–Woerdeman paper's geometric section or on Lagrangian flag embeddings applied to quantum states would be the next step.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
````

### TOOL RESULT  2026-12-18T04:40:41

````
Web search results for query: "orthonormal basis a_i such that U_i a_i orthonormal for any unitaries U_1,...,U_n non-displaceable flag manifold"

Links: [{"title":"Equivalence of mutually unbiased bases via orbits: general theory and a $d=4$ case study","url":"https://arxiv.org/pdf/2508.15412"},{"title":"Simple matrix models for the flag, Grassmann, and Stiefel manifolds","url":"https://arxiv.org/html/2407.13482v1"},{"title":"[1]\\fnmAmit \\surTe’eni","url":"https://arxiv.org/html/2508.15412v1"},{"title":"The intersection of two real flag manifolds in a complex flag manifold, and the canonical form of a compact symmetric triad","url":"https://arxiv.org/pdf/2610.09743"},{"title":"Simple matrix models for the flag, Grassmann, and Stiefel manifolds","url":"https://ar5iv.labs.arxiv.org/html/2407.13482"},{"title":"Generalized flag variety","url":"https://en.wikipedia.org/wiki/Generalized_flag_variety"},{"title":"Generalized flag variety","url":"https://en.wikipedia.com/wiki/Flag_variety"},{"title":"Nonlinear sigma models, antiperiodic boundary conditions, spin chains, and 't Hooft anomalies","url":"https://arxiv.org/pdf/2606.07041"},{"title":"On the case where Adjoint and Coadjoint Orbit Spaces are Symplectomorphic","url":"https://arxiv.org/pdf/2004.02507"},{"title":"Decompositions and complexifications of homogeneous spaces","url":"https://arxiv.org/pdf/1307.1138"}]

The search didn't find a direct answer. None of the results mention "non-displaceable" flag manifolds or a basis that stays orthonormal under arbitrary unitaries applied to each vector.

Some related material did come up:

- **Basis-as-unitary setup:** A Te'eni paper on mutually unbiased bases treats each unitary as defining an orthonormal basis via its columns, and quotients by phase multiplication to get the complete flag manifold. Any unitary matrix U ∈ U(n) defines an orthonormal basis by taking its columns as the basis vectors. The quotient of U(n) by the first action is precisely the complete flag manifold. This is the closest match to the orthonormal-basis side of your question, but it doesn't address displaceability.
- **Lemma with orthonormal families:** A 2026 paper on real flag manifolds in a complex flag manifold has a lemma that gives orthonormal bases indexed by ε ∈ U(1) and roots α. It is a symmetric-triad construction, not the unitary-perturbation property you describe. For each ε ∈ U(1) and α ∈ Σ_ε^+, there exist orthonormal bases {X_{α,i}^ε} and {Y_{α,i}^ε}.
- **Flag manifold background:** The action of U(n) on the set of flags in C^n is transitive.

"Non-displaceable" is a symplectic-topology term (a Lagrangian or subset that no Hamiltonian flow can move off itself), so the property you're after may come from a paper in that area. Searching for "non-displaceable Lagrangian flag manifold" or "Clifford torus displaceability unitary orthonormal" might surface it.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
````

### TOOL CALL Bash  2026-12-18T04:40:44

````
command:
mkdir -p dl/web && curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://arxiv.org/abs/2503.08646 -o dl/web/abs_2503.08646.html && grep -o '<meta name="citation_title"[^>]*>\|<meta name="citation_abstract"[^>]*>\|<meta name="citation_author"[^>]*>' dl/web/abs_2503.08646.html

description:
Download abstract page of arXiv 2503.08646 and show metadata
````

### TOOL RESULT  2026-12-18T04:40:45

````
<meta name="citation_title" content="Isotropic embeddings of coadjoint orbits and magnetic geodesic flows" />
<meta name="citation_author" content="Bykov, Dmitri" />
<meta name="citation_author" content="Kuzovchikov, Andrew" />
<meta name="citation_abstract" content="We consider isotropic and Lagrangian embeddings of coadjoint orbits of compact Lie groups into products of coadjoint orbits. After reviewing the known facts in the case of $\mathrm{SU}(n)$ we initiate a similar study for $\mathrm{SO}$ and $\mathrm{Sp}$ cases. In the second part we apply this to the study of dynamical systems with $\mathrm{SU}(n)$ symmetry, proving equivalence between systems of two types: those describing magnetic geodesic flow on flag manifolds and classical `spin chains&#39; of a special type." />
````

### TOOL CALL Bash  2026-12-18T04:44:58

````
command:
date -u && python3 -I scripts/html2txt.py dl/arxiv/abs_1408.5728.html 2>/dev/null | head -5; grep -o '<meta name="citation_abstract"[^>]*>' dl/arxiv/abs_1408.5728.html; grep -n -i "Sinkhorn\|phase vector\|Idel" dl/arxiv/bra.txt dl/arxiv/sbz.txt | head

description:
Check time, read Idel-Wolf abstract, search for Sinkhorn mentions
````

### TOOL RESULT  2026-12-18T04:44:58

````
Fri Dec 18 04:44:58 UTC 2026
<meta name="citation_abstract" content="Sinkhorn proved that every entry-wise positive matrix can be made doubly stochastic by multiplying with two diagonal matrices. In this note we prove a recently conjectured analogue for unitary matrices: every unitary can be decomposed into two diagonal unitaries and one whose row- and column sums are equal to one. The proof is non-constructive and based on a reformulation in terms of symplectic topology. As a corollary, we obtain a decomposition of unitary matrices into an interlaced product of unitary diagonal matrices and discrete Fourier transformations. This provides a new decomposition of linear optics arrays into phase shifters and canonical multiports described by Fourier transformations." />
dl/arxiv/bra.txt:520:proving a conjecture that every bipartite unitary preserves the entanglement of a maximally entangled state. We have presented a simple Sinkhorn-like algorithm for finding such states for any bipartite unitary.
dl/arxiv/bra.txt:528:The case of diagonal unitary matrices presents a proxy for the larger group, however even in this limited subset the $K_{D}(U)$ problem is not fully resolved. The diagonals constructed from complex Hadamard matrices forms the equivalent of the general dual-unitary matrices. In this case we have been able to explicitly evaluate the distance to the nearest product unitary, thanks to a remarkable result concerning a Sinkhorn-like decomposition of a unitary matrix. However, even here it is left unresolved that these maximize the distance to the nearest
dl/arxiv/bra.txt:671:M. Idel and M. Wolf, Sinkhorn normal form for unitary matrices, Linear Algebra Appl.
````

### TOOL CALL Bash  2026-12-18T04:45:02

````
command:
grep -n -i "diagonal" dl/arxiv/bra.txt | head -40

description:
Find diagonal-gate discussion in Brahmachari text
````

### TOOL RESULT  2026-12-18T04:45:02

````
55:V.2 Case of diagonal unitaries
69:C Analytical considerations of $K_{D}(U)$ for block-diagonal unitaries
71:C.1 Upper-bound of $K_{D}(U)$ for block-diagonal unitaries
73:C.2 $K_{D}(U)$ for an nearly Identity class of block-diagonal unitaries
320:One important special case for which UBB is easily shown to hold for all local-dimensions $d$ is when $V=\mathcal{D}$ is diagonal, and hence also for all $V$ that is local-unitary connected to diagonals: $V=(u_{A}\otimes u_{B})\mathcal{D}(u_{A}^{\prime}\otimes u_{B}^{\prime})$ . If
361:for any diagonal unitary $\mathcal{D}$ . Note though that we have not evaluated $K_{D}(\mathcal{D})$ itself, later we present numerical results for these, while presenting analytical results for a special class of diagonal unitaries.
450:V.2 Case of diagonal unitaries
452:Diagonal unitary matrices have been studied from the point of view of using them as approximate sources of 2-designs [34], their entangling powers [33], and as important constituents of quantum algorithms [35] such as Grover’s search. In the context of this paper, they provide a simpler set of matrices which are not dual-unitary, but share some properties with these. In particular there is a special subset that has maximal operator entanglement allowed for diagonal unitaries,
453:whose $K_{D}(U)$ can be analytically calculated with a generalized version of the UBB being explicitly valid. The special subset consists of diagonal unitaries of size $d^{2}$ constructed from a ( $d\times d$ ) complex Hadamard matrix (CHM) [31] which are unitary matrices filled with phases (up to normalization)
468:be the corresponding diagonal unitary in $\mathcal{H}_{d}\otimes\mathcal{H}_{d}$ . Then
485:Figure 5: $K_{D}(U)$ obtained from the algorithm vs the corresponding analytical lower bound $K_{D}^{*}(U)$ . This is displayed for random diagonal unitaries of size $d^{2}=9$ , and random unitaries in the neighborhood of $\mathcal{D}_{H}$ (also magnified in the inset), number of samples taken in each case is $10^{3}$ . The horizontal solid line is at $K_{D}^{2}(\mathcal{D}_{H})=18-9\sqrt{3}\approx 7.6$ , and the dashed line is the equality $K_{D}^{2}(U)=K_{D}^{*2}$ .
489:are diagonal and have only phases in them. Thus in the Schmidt decomposition of $\mathcal{D}_{H}$ at least one pair $(m_{i}^{A},m_{i}^{B})$ may be chosen unitary. Hence for this family of diagonal unitaries the lower bound for $K_{D}(U)$ in Eq. (5) is tight, and
497:In Fig. (5), $K^{2}_{D}(U)$ is plotted for a random ensemble of diagonals $\mathcal{D}$ and perturbed $\mathcal{D}_{H}$ diagonal unitaries for $d=3$ . The perturbed $\mathcal{D}_{H}$ diagonal unitaries are obtained by multiplying the diagonal unitary obtained from a complex Hadamard matrix (for example, Fourier matrix) with diagonal unitaries that are close to the identity matrix.
499:are less than this, making it possible that $K_{D}(\mathcal{D})\leq K_{D}(\mathcal{D}_{H})$ , that is the CHM based diagonal unitaries have
500:the largest value of $K_{D}$ within the subset of diagonal unitaries. Indeed they have the largest possible operator entanglement $E(U)$ ,
501:for a study of the operator entanglement in diagonal unitaries, see [33].
528:The case of diagonal unitary matrices presents a proxy for the larger group, however even in this limited subset the $K_{D}(U)$ problem is not fully resolved. The diagonals constructed from complex Hadamard matrices forms the equivalent of the general dual-unitary matrices. In this case we have been able to explicitly evaluate the distance to the nearest product unitary, thanks to a remarkable result concerning a Sinkhorn-like decomposition of a unitary matrix. However, even here it is left unresolved that these maximize the distance to the nearest
684:A. Horn, Doubly stochastic matrices and the diagonal of a rotation matrix, Am. J. Math. 76, 620 (1954).
689:Diagonal unitary entangling gates and contradiagonal quantum states
695:Unitary 2-designs from random X- and Z-diagonal unitaries, J
[... 765 more characters cut ...]
````

### TOOL CALL Bash  2026-12-18T04:45:05

````
command:
sed -n 316,335p dl/arxiv/bra.txt && echo ----- && sed -n 756,800p dl/arxiv/bra.txt

description:
Read Brahmachari Sec III.2 and Appendix C on block-diagonal gates
````

### TOOL RESULT  2026-12-18T04:45:06

````
Note that the property UBB is local-unitary invariant and that the canonical decomposition in the case of qubits, Eq. (12) is such that the standard Bell states are eigenvectors and the corresponding eigenvalues have absolute values of 1. The decomposition in Eq. (13) also shows explicitly that all four Schmidt operators can be taken to be unitary. Thus for $d=2$ , the UBB property is already proven valid in general. It is unsurprising that such a basic property as UBB has in fact been discussed earlier [20], however it is surprising that it remains, to the best of our knowledge, unproven (or contradicted) in general for $d>2$ .

III.2 A special case where UBB is provable

One important special case for which UBB is easily shown to hold for all local-dimensions $d$ is when $V=\mathcal{D}$ is diagonal, and hence also for all $V$ that is local-unitary connected to diagonals: $V=(u_{A}\otimes u_{B})\mathcal{D}(u_{A}^{\prime}\otimes u_{B}^{\prime})$ . If

 $\mathcal{D}=\text{diag}(e^{\phi_{11}},\cdots e^{i\phi_{dd}}),$ 

(19)

this follows as $\mathcal{D}\ket{\Phi^+}=$ 

 $\mathcal{D}\left(\frac{1}{\sqrt{d}}\sum_{k=1}^{d}\ket{kk}\right)=\ket{\Phi_1}=\frac{1}{\sqrt{d}}\sum_{k=1}^{d}e^{i\phi_{kk}}\ket{kk}.$ 

(20)

That is, the standard maximally entangled state $\ket{\Phi^+}$ along with a phase-decorated state $\ket{\Phi_1}$ , which is also maximally entangled, is one such required pair. In fact this can be generalized to provide a maximally entangled basis that remains maximally entangled under $\mathcal{D}$ . Let

 $\ket{W_{mn}}=\frac{1}{\sqrt{d}}\sum_{\ell=1}^{d}e^{2\pi im\ell/d}\ket{\ell,\ell+n}.$ 

-----
 $|\langle\phi_{0}|U^{\dagger}|\phi_{1}\rangle|=\max_{|w\rangle\in\text{ME}}|\langle w|U^{\dagger}|\phi_{1}\rangle|$ 

It can be shown that there exists an unique maximally entangled state obtained from the unitary part of the polar decomposition that maximises this expression [25]. This means that in order for $d_{0}=d_{1}$ , $|\phi_{0}\rangle$ minimises the R.H.S of the above equation and therefore, $\ket{\phi_2}=\ket{\phi_0}$ . This implies that the map has reached a fixed point. In short, we show that if there exists a period-cycle in this map, it is a fixed point.

Appendix C Analytical considerations of $K_{D}(U)$ for block-diagonal unitaries

C.1 Upper-bound of $K_{D}(U)$ for block-diagonal unitaries

We illustrate a proof that $K_{D}(U)\leq\sqrt{2d^{2}-2d}=K_{D}^{*}$ for the special family of block diagonal unitaries. Let $U$ be a block diagonal consisting of $d\times d$ unitary blocks $u_{i}$ , $i=1,\cdots,d$ .

 $\begin{split}K_{D}^{2}(U)&=2d^{2}-2\max_{u_{A},u_{B}}\left|\tr(U^{\dagger}(u_A \otimes u_B))\right|,\\
&=2d^{2}-2\max_{u_{A},u_{B}}\left|\tr_{A}(\tr_{B}(U^{\dagger}\mathbb{I}_{d}\otimes u_{B})u_{A})\right|,\\
&=2d^{2}-2\max_{u_{A},u_{B}}|M\,u_{A}|,\end{split}$ 

where $M$ is a $d\times d$ diagonal whose $i^{th}$ diagonal element is tr $(u_{i}^{\dagger}u_{B})$ .
Using the inequality $\max_{u}|\tr( A \,u)|=\|A\|_{1}$ ,

 $K_{D}^{2}(U)=2d^{2}-2\max_{u_{B}}\sum_{i=1}^{d}{\left|\tr(u_i^\dagger u_B)\right|}.$ 

From here, it is clear that for all $v\in\mathbb{U}(d)$ ,

 $K_{D}^{2}(U)\leq 2d^{2}-2\sum_{i=1}^{d}{\left|\tr(u_i^\dagger v)\right|}.$ 

Let $v=u_{1}$ , the first block in $U$ for instance, then

 $K_{D}^{2}(U)\leq 2d^{2}-2d-2\sum_{i=2}^{d}{\left|\tr(u_i^\dagger v)\right|}\leq 2d^{2}-2d,$ 

which concludes our proof. In fact, it can be shown that $K_{D}^{2}(U)[11].

C.2 $K_{D}(U)$ for an nearly Identity class of block-diagonal unitaries

In this subsection, we discuss a simple class of block diagonal unitaries which are Identity, except for one
of the elements, which is changed to $-1$ . Let

 $U_{CZ}=\mathbb{I}_{d^{2}-1}\oplus-1=\mathbb{I}_{d^{2}}-2\ket{d^2}\bra{d^2}.$ 

Note that for $d=2$ , $U_{CZ}$ it is the well known controlled Z (CZ) gate. For $U_{CZ}$ 

 $K_{D}^{2}(U_{CZ})=2d^{2}-\max_{u\in\mathbb{U}(d)}\sum_{i=0}^{d-1}(d-1)|\tr(u)|+|\tr(Mu)|$ 

Where $M=\mathbb{I}_{d}-2\ket{d}\bra{d}$ is the non-t
[... 200 more characters cut ...]
````

### TOOL CALL Bash  2026-12-18T04:45:12

````
command:
T=$(date -u +%Y-%m-%dT%H:%M:%SZ) && cat >> out/log.md <<EOF
- $T Novelty checks. Web search (two generic queries) found Bykov-Kuzovchikov arXiv:2503.08646, which reviews Lagrangian embeddings of SU(n) flag manifolds into products of coadjoint orbits (so the Lagrangian property of the frame manifold is a known ingredient), but nothing applying it to maximally entangled states or controlled gates. Brahmachari et al. App. C treats block-diagonal (controlled) gates only for the distance K_D to local gates, and does not prove UBB for them. SBZ Lemma 6.1 is a criterion, not a class. Observed a second, larger class: any U leaving span{|ii>} invariant satisfies UBB by the Idel-Wolf Sinkhorn form (arXiv:1408.5728), whatever U does on the complement. Brahmachari mention Idel-Wolf only for K_D of Hadamard diagonals.
EOF
mkdir -p out/src out/runs out/certs

description:
Log novelty checks and create output folders
````

### TOOL RESULT  2026-12-18T04:45:12

````
(Bash completed with no output)
````

### TOOL CALL Write  2026-12-18T04:47:19

````
file_path:
/WORK/out/verify.py

content:
"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.

Run from inside out/ as:  python3 -I verify.py
Standard library + numpy only. All checks that are part of a proof use exact
rational (Gaussian-rational) arithmetic. Floating point is used only to produce
an approximate inverse Y of a Jacobian; every inequality is then checked exactly.

Conventions. vec(A) = sum_ij A_ij |i>|j>. A controlled gate is
U = sum_i |i><i| (x) V_i. Then U vec(A) = vec(B) where row i of B is V_i applied to
row i of A (rows read as column vectors). A is unitary iff its rows are orthonormal.

Certificates (files in certs/) contain exact unitaries V_i = N_i / q_i (N_i Gaussian
integers) and dyadic approximate solutions. Nothing here reruns a search.
"""
import json
import math
import os
import sys
from fractions import Fraction as Fr

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- Gaussian rationals
# a complex number is a pair (re, im) of Fractions


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cconj(a):
    return (a[0], -a[1])


CZERO = (Fr(0), Fr(0))
CONE = (Fr(1), Fr(0))


def mat_from_cert(N, q):
    """N: list of rows of [re, im] integer pairs, q: positive integer."""
    return [[(Fr(e[0], q), Fr(e[1], q)) for e in row] for row in N]


def mmul(X, Y):
    n, k, m = len(X), len(Y), len(Y[0])
    Z = [[CZERO] * m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            s = CZERO
            for t in range(k):
                s = cadd(s, cmul(X[i][t], Y[t][j]))
            Z[i][j] = s
    return Z


def mdag(X):
    return [[cconj(X[j][i]) for j in range(len(X))] for i in range(len(X[0]))]


def is_exact_unitary(X):
    d = len(X)
    P = mmul(X, mdag(X))
    return all(P[i][j] == (CONE if i == j else CZERO) for i in range(d) for j in range(d))


# ---------------------------------------------------------------- real quadratic systems
# An equation is [const, lin, quad]: const Fraction, lin {l: coef}, quad {(l,m): coef} with
# l <= m, meaning const + sum lin_l x_l + sum quad_lm x_l x_m.


def new_eq(const=Fr(0)):
    return [Fr(const), {}, {}]


def addlin(eq, l, c):
    if c != 0:
        eq[1][l] = eq[1].get(l, Fr(0)) + c


def addquad(eq, l, m, c):
    if c != 0:
        key = (l, m) if l <= m else (m, l)
        eq[2][key] = eq[2].get(key, Fr(0)) + c


def add_bilinear(eq_re, eq_im, c, z, w):
    """Add c * z * conj(w) to (eq_re, eq_im); z, w are (re_index, im_index) of complex unknowns.
    eq_re or eq_im may be None (part not needed)."""
    cr, ci = c
    x, y = z
    u, v = w
    # c z conj(w) = (cr + i ci)((xu + yv) + i (yu - xv))
    if eq_re is not None:
        addquad(eq_re, x, u, cr)
        addquad(eq_re, y, v, cr)
        addquad(eq_re, y, u, -ci)
        addquad(eq_re, x, v, ci)
    if eq_im is not None:
        addquad(eq_im, y, u, cr)
        addquad(eq_im, x, v, -cr)
        addquad(eq_im, x, u, ci)
        addquad(eq_im, y, v, ci)


def controlled_system(V):
    """Equations (without gauge) for: rows a_i of A orthonormal, rows V_i a_i orthonormal (off-diagonal).
    Unknown A_ij has real index 2(i d + j), imaginary index 2(i d + j) + 1."""
    d = len(V)
    var = lambda i, j: (2 * (i * d + j), 2 * (i * d + j) + 1)
    eqs = []
    for i in range(d):
        for k in range(i, d):
            er = new_eq(-1 if i == k else 0)
            ei = new_eq() if i < k else None
            for j in range(d):
                add_bilinear(er, ei, CONE, var(i, j), var(k, j))
            eqs.append(er)
            if ei is not None:
                eqs.append(ei)
    for i in range(d):
        for k in range(i + 1, d):
            G = mmul(mdag(V[k]), V[i])  # (B B^dag)_ik = sum_{j,m} G_mj A_ij conj(A_km)
            er, ei = new_eq(), new_eq()
            for j in range(d):
                for m in range(d):
                    add_bilinear(er, ei, G[m][j], var(i, j), var(k, m))
            eqs.append(er)
            eqs.append(ei)
    return eqs


def controlled_gauge(d, xhat):
    """Im(sum_j conj(Ahat_ij) A_ij) = 0 for each row i (fixes the phase of each row)."""
    eqs = []
    for i in range(d):
        e = new_eq()
        for j in range(d):
            ir, ii = 2 * (i * d + j), 2 * (i * d + j) + 1
            addlin(e, ii, xhat[ir])
            addlin(e, ir, -xhat[ii])
        eqs.append(e)
    return eqs


def phase_system(W):
    """Unknown z in C^d (index 2j, 2j+1): |z_j|^2 = 1 for all j, |(W z)_i|^2 = 1 for i >= 1."""
    d = len(W)
    eqs = []
    for j in range(d):
        e = new_eq(-1)
        add_bilinear(e, None, CONE, (2 * j, 2 * j + 1), (2 * j, 2 * j + 1))
        eqs.append(e)
    for i in range(1, d):
        e = new_eq(-1)
        for j in range(d):
            for m in range(d):
                c = cmul(W[i][j], cconj(W[i][m]))
                add_bilinear(e, None, c, (2 * j, 2 * j + 1), (2 * m, 2 * m + 1))
        eqs.append(e)
    return eqs


def phase_gauge(xhat):
    e = new_eq()
    addlin(e, 1, xhat[0])
    addlin(e, 0, -xhat[1])
    return [e]


def eval_f(eqs, x):
    out = []
    for c, lin, quad in eqs:
        s = c
        for l, a in lin.items():
            s += a * x[l]
        for (l, m), a in quad.items():
            s += a * x[l] * x[m]
        out.append(s)
    return out


def eval_J(eqs, x):
    n = len(x)
    J = []
    for c, lin, quad in eqs:
        row = [Fr(0)] * n
        for l, a in lin.items():
            row[l] += a
        for (l, m), a in quad.items():
            if l == m:
                row[l] += 2 * a * x[l]
            else:
                row[l] += a * x[m]
                row[m] += a * x[l]
        J.append(row)
    return J


def lcm_den(vals):
    D = 1
    for v in vals:
        D = D * v.denominator // math.gcd(D, v.denominator)
    return D


def newton_kantorovich(eqs, xhat, tscale=60):
    """Exact check that f has a unique zero in the sup-norm ball B(xhat, r).
    T(delta) = delta - Y f(xhat + delta). With M = I - Y J(xhat), C = max_k sum |quad coefs|:
    ||T(0)|| <= eta := ||Y f(xhat)||, ||DT(delta)|| <= kappa(r) := ||M|| + 2 ||Y|| C r.
    If kappa(r) < 1 and eta + kappa(r) r <= r, T is a contraction of the ball into itself,
    and Y is invertible (||I - Y J|| < 1), so f has exactly one zero in the ball.
    Returns (ok, r, eta, normM)."""
    n = len(xhat)
    assert len(eqs) == n, (len(eqs), n)
    f0 = eval_f(eqs, xhat)
    J = eval_J(eqs, xhat)
    C = max(sum(abs(a) for a in q.values()) for _, _, q in eqs)
    Jf = np.array([[float(v) for v in row] for row in J])
    Yf = np.linalg.inv(Jf)
    S = 1 << tscale
    smax = np.max(np.abs(Yf))
    shift = max(0, int(math.ceil(math.log2(smax))) + 1)
    scale = 1 << (tscale - shift)  # Y = Yint / scale, Yint entries below 2^tscale in size
    Yint = np.array([[int(round(v * scale)) for v in row] for row in Yf], dtype=object)
    DJ = lcm_den([v for row in J for v in row])
    Jint = np.array([[int(v * DJ) for v in row] for row in J], dtype=object)
    M = -Yint.dot(Jint)
    for i in range(n):
        M[i, i] += scale * DJ
    normM = Fr(max(sum(abs(v) for v in M[i, :]) for i in range(n)), scale * DJ)
    Df = lcm_den(f0)
    fint = np.array([int(v * Df) for v in f0], dtype=object)
    Yfv = Yint.dot(fint)
    eta = Fr(max(abs(v) for v in Yfv), scale * Df)
    normY = Fr(max(sum(abs(v) for v in Yint[i, :]) for i in range(n)), scale)
    if normM >= 1:
        return False, None, eta, normM
    base = max(eta, Fr(1, 1 << 200))
    for k in range(1, 80):
        r = base * (Fr(2) ** k) / (1 - normM)
        kappa = normM + 2 * normY * C * r
        if kappa < 1 and eta + kappa * r <= r:
            return True, r, eta, normM
        if kappa >= 1:
            break
    return False, None, eta, normM


def dyadic_vec(vals):
    return [Fr(int(v[0]), 1 << int(v[1])) for v in vals]


def certify_controlled(cert):
    d = cert["d"]
    V = [mat_from_cert(N, q) for N, q in zip(cert["N"], cert["q"])]
    if not all(is_exact_unitary(Vi) for Vi in V):
        return None, "V not exactly unitary"
    base = controlled_system(V)
    sols = []
    for s in cert["solutions"]:
        xhat = dyadic_vec(s)
        eqs = base + controlled_gauge(d, xhat)
        ok, r, eta, normM = newton_kantorovich(eqs, xhat)
        sols.append((ok, r, xhat))
    return sols, "ok"


def row_projector_bounds(d, xhat, r):
    """Row projectors P_i = a_i a_i^dag of the exact solution lie within err of those of xhat.
    Each complex entry of A moves by at most 2r in modulus (|re| + |im| bound)."""
    A = [[(xhat[2 * (i * d + j)], xhat[2 * (i * d + j) + 1]) for j in range(d)] for i in range(d)]
    l1 = lambda z: abs(z[0]) + abs(z[1])
    P = {}
    err = {}
    for i in range(d):
        for j in range(d):
            for m in range(d):
                P[(i, j, m)] = cmul(A[i][j], cconj(A[i][m]))
                err[(i, j, m)] = 2 * r * (l1(A[i][m]) + 2 * r) + l1(A[i][j]) * 2 * r
    return P, err


def distinct_orbits(d, s1, s2):
    """True if the left-diagonal-phase orbits of the two exact solutions are certainly different."""
    (x1, r1), (x2, r2) = s1, s2
    P1, e1 = row_projector_bounds(d, x1, r1)
    P2, e2 = row_projector_bounds(d, x2, r2)
    for key in P1:
        diff = csub(P1[key], P2[key])
        lower = max(abs(diff[0]), abs(diff[1]))
        if lower > e1[key] + e2[key]:
            return True
    return False


# ---------------------------------------------------------------- claims


def claim1():
    """F = orthonormal frames in (CP^{d-1})^d is isotropic: omega vanishes on the orbit tangent
    vectors, exactly, at exact rational frames, d = 2..6. Orbit tangent space has dimension d(d-1).
    Negative control: a non-orthogonal tuple (a non-central moment level) gives omega != 0.
    Euler characteristic chi(F_d) = d * chi(F_{d-1}) = d! from the fibration F_d -> CP^{d-1}."""
    with open(os.path.join(HERE, "certs", "frames.json")) as fh:
        data = json.load(fh)
    ok = True
    neg_nonzero = True
    for item in data:
        d = item["d"]
        Q = mat_from_cert(item["Q"], item["qQ"])
        X = mat_from_cert(item["X"], item["qX"])
        Y = mat_from_cert(item["Y"], item["qY"])
        if not is_exact_unitary(Q):
            return False, "frame not unitary"
        for M in (X, Y):  # anti-Hermitian
            if any(M[i][j] != (-M[j][i][0], M[j][i][1]) for i in range(d) for j in range(d)):
                return False, "X/Y not anti-Hermitian"

        def omega(cols, XX, YY):
            tot = Fr(0)
            for a in cols:
                Xa = [sum((cmul(XX[i][t], a[t]) for t in range(d)), CZERO) for i in range(d)]
                Ya = [sum((cmul(YY[i][t], a[t]) for t in range(d)), CZERO) for i in range(d)]
                ip = lambda u, v: sum((cmul(cconj(u[t]), v[t]) for t in range(d)), CZERO)
                ax, ay = ip(a, Xa), ip(a, Ya)
                xi = [csub(Xa[t], cmul(ax, a[t])) for t in range(d)]
                eta = [csub(Ya[t], cmul(ay, a[t])) for t in range(d)]
                tot += ip(xi, eta)[1]
            return tot

        cols = [[Q[t][i] for t in range(d)] for i in range(d)]
        if omega(cols, X, Y) != 0:
            ok = False
        bad = [cols[0], cols[0]] + cols[2:]
        if omega(bad, X, Y) == 0:
            neg_nonzero = False
        # exact rank of X -> (P_i^perp X a_i)_i on a real basis of u(d)
        basis = []
        for j in range(d):
            for k in range(d):
                E = [[CZERO] * d for _ in range(d)]
                if j == k:
                    E[j][j] = (Fr(0), Fr(1))
                elif j < k:
                    E[j][k] = (Fr(1), Fr(0)); E[k][j] = (Fr(-1), Fr(0))
                else:
                    E[j][k] = (Fr(0), Fr(1)); E[k][j] = (Fr(0), Fr(1))
                basis.append(E)
        rows = []
        for E in basis:
            vec = []
            for a in cols:
                Ea = [sum((cmul(E[i][t], a[t]) for t in range(d)), CZERO) for i in range(d)]
                ae = sum((cmul(cconj(a[t]), Ea[t]) for t in range(d)), CZERO)
                xi = [csub(Ea[t], cmul(ae, a[t])) for t in range(d)]
                for z in xi:
                    vec += [z[0], z[1]]
            rows.append(vec)
        rank = exact_rank(rows)
        if rank != d * (d - 1):
            ok = False
    chi = [1]
    for d in range(2, 7):
        chi.append(d * chi[-1])
    ok = ok and chi == [math.factorial(d) for d in range(1, 7)]
    msg = "omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = %s; negative control omega != 0: %s" % (
        chi, neg_nonzero)
    return ok and neg_nonzero, msg


def exact_rank(rows):
    M = [r[:] for r in rows]
    rank, col = 0, 0
    ncol = len(M[0])
    while rank < len(M) and col < ncol:
        piv = next((i for i in range(rank, len(M)) if M[i][col] != 0), None)
        if piv is None:
            col += 1
            continue
        M[rank], M[piv] = M[piv], M[rank]
        p = M[rank][col]
        for i in range(len(M)):
            if i != rank and M[i][col] != 0:
                f = M[i][col] / p
                M[i] = [a - f * b for a, b in zip(M[i], M[rank])]
        rank += 1
        col += 1
    return rank


def claim2():
    """Theorem A instances: certified exact solutions for exact rational controlled gates, d = 2..6,
    and the calibration gate (controlled shift, d = 6) with the Fourier input, exactly in Z[w]."""
    with open(os.path.join(HERE, "certs", "controlled_one.json")) as fh:
        data = json.load(fh)
    ok = True
    parts = []
    for cert in data:
        sols, msg = certify_controlled(cert)
        if sols is None:
            return False, msg
        good = sols[0][0]
        ok = ok and good
        parts.append("d=%d %s r=%.1e" % (cert["d"], "certified" if good else "FAILED",
                                         float(sols[0][1]) if good else -1))
    # calibration gate: U|i,j> = |i, j+i mod 6>, input A_ij = w^{ij}/sqrt 6, w = exp(2 pi i/6).
    # B_ij = A_{i, j-i} = w^{i(j-i)}/sqrt 6. (B B^dag)_ik = (1/6) sum_j w^{e_j}, e_j = i(j-i) - k(j-k).
    # Evaluate sum_j x^{e_j mod 6} modulo the cyclotomic polynomial x^2 - x + 1 with integers.
    def red(coeffs):  # coeffs of x^0..x^5, reduce modulo x^2 - x + 1
        c = list(coeffs)
        for p in range(len(c) - 1, 1, -1):
            a = c[p]
            if a:
                c[p] = 0
                c[p - 1] += a  # x^p = x^{p-1} - x^{p-2}
                c[p - 2] -= a
        return c[0], c[1]

    calib = True
    for i in range(6):
        for k in range(6):
            co = [0] * 6
            for j in range(6):
                co[(i * (j - i) - k * (j - k)) % 6] += 1
            val = red(co)
            want = (6, 0) if i == k else (0, 0)
            calib = calib and (val == want)
    # identity input A = I: B_{i, 2i mod 6} = 1, so rows i and i+3 coincide and B B^dag != I.
    Bid = [[1 if j == (2 * i) % 6 else 0 for j in range(6)] for i in range(6)]
    gram = [[sum(Bid[i][j] * Bid[k][j] for j in range(6)) for k in range(6)] for i in range(6)]
    neg = gram != [[int(i == k) for k in range(6)] for i in range(6)]
    rank_rows = len(set(tuple(r) for r in Bid))
    parts.append("calibration Fourier input exact: %s, identity input fails (output rank %d): %s" % (
        calib, rank_rows, neg))
    return ok and calib and neg, "; ".join(parts)


def claim3():
    """Theorem B instances: at least d! certified, pairwise distinct solution orbits for one exact
    rational controlled gate at d = 3 (>= 6) and d = 4 (>= 24)."""
    with open(os.path.join(HERE, "certs", "controlled_many.json")) as fh:
        data = json.load(fh)
    ok = True
    parts = []
    for cert in data:
        d = cert["d"]
        sols, msg = certify_controlled(cert)
        if sols is None:
            return False, msg
        good = [(x, r) for (o, r, x) in sols if o]
        distinct = True
        for a in range(len(good)):
            for b in range(a + 1, len(good)):
                if not distinct_orbits(d, good[a], good[b]):
                    distinct = False
        need = math.factorial(d)
        this = distinct and len(good) >= need and len(good) == len(sols)
        ok = ok and this
        parts.append("d=%d: %d certified pairwise-distinct orbits (need >= %d)" % (d, len(good), need))
    return ok, "; ".join(parts)


def claim4():
    """Theorem C instance: a gate preserving span{|ii>} with block W (exact rational, d = 6 and 10):
    certified phase vector z with W z a phase vector. Negative control: the same certificate fails for
    a different W."""
    with open(os.path.join(HERE, "certs", "phase.json")) as fh:
        data = json.load(fh)
    ok = True
    parts = []
    for cert in data:
        W = mat_from_cert(cert["N"], cert["q"])
        if not is_exact_unitary(W):
            return False, "W not unitary"
        xhat = dyadic_vec(cert["z"])
        good, r, eta, nm = newton_kantorovich(phase_system(W) + phase_gauge(xhat), xhat)
        ok = ok and good
        parts.append("d=%d %s r=%.1e" % (len(W), "certified" if good else "FAILED", float(r) if good else -1))
    # negative control: certificate of the first instance checked against the second instance's W
    # restricted to the same size is impossible (sizes differ), so use the transpose of W instead.
    cert = data[0]
    W = mat_from_cert(cert["N"], cert["q"])
    Wt = [[W[j][i] for j in range(len(W))] for i in range(len(W))]
    xhat = dyadic_vec(cert["z"])
    bad, _, eta, _ = newton_kantorovich(phase_system(Wt) + phase_gauge(xhat), xhat)
    parts.append("negative control (W^T with the same z) rejected: %s (residual image %.2e)" % (not bad, float(eta)))
    return ok and not bad, "; ".join(parts)


def claim5():
    """Novelty count at d = 6: the undressed controlled family {sum_i |i><i| (x) V_i} is an embedded
    copy of U(6)^6, of dimension 6^3 = 216. The dressed diagonal family and the dressed
    generalized-Bell-diagonal family are images of smooth maps from manifolds of dimension
    d^2 + 4 d^2 = 5 d^2 = 180, hence of dimension <= 180 < 216 (a smooth image of a lower
    dimensional manifold has measure zero in a 216-dimensional submanifold). Checked: the Jacobian
    of the controlled parametrisation has full rank 216 at a random point (numerically, gap shown).
    Negative control: the same rank test on the diagonal family returns d^2 = 36, not 216."""
    d = 6
    rng = np.random.default_rng(7)

    def haar(n):
        z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
        qq, rr = np.linalg.qr(z)
        return qq * (np.diag(rr) / np.abs(np.diag(rr)))

    Vs = [haar(d) for _ in range(d)]
    # tangent vectors: V_i -> V_i exp(t H), H in u(d); embed into C^{d^2 x d^2}
    cols = []
    for i in range(d):
        for j in range(d):
            for k in range(d):
                for kind in range(1 if j == k else 2):
                    H = np.zeros((d, d), complex)
                    if j == k:
                        H[j, j] = 1j
                    elif kind == 0:
                        H[j, k], H[k, j] = 1, -1
                    else:
                        H[j, k], H[k, j] = 1j, 1j
                    if j > k:
                        continue
                    T = np.zeros((d * d, d * d), complex)
                    T[i * d:(i + 1) * d, i * d:(i + 1) * d] = Vs[i] @ H
                    cols.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
    Jm = np.array(cols).T
    s = np.linalg.svd(Jm, compute_uv=False)
    rank = int(np.sum(s > 1e-9 * s[0]))
    # negative control: diagonal gates diag(e^{i theta}) have a d^2-dimensional tangent space
    cols2 = []
    for t in range(d * d):
        T = np.zeros((d * d, d * d), complex)
        T[t, t] = 1j
        cols2.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
    rank2 = np.linalg.matrix_rank(np.array(cols2).T)
    bound = 5 * d * d
    ok = rank == d ** 3 and len(s) >= d ** 3 and d ** 3 > bound and rank2 == d * d
    gap = s[d ** 3 - 1] if len(s) >= d ** 3 else 0
    return ok, "controlled family rank %d (smallest singular value %.3f) > %d = 5 d^2 bound for dressed diagonal and dressed Bell-diagonal families; diagonal family rank %d (negative control)" % (
        rank, gap, bound, rank2)


def main():
    claims = [claim1, claim2, claim3, claim4, claim5]
    allok = True
    for n, c in enumerate(claims, 1):
        try:
            ok, msg = c()
        except Exception as e:  # report as failure
            ok, msg = False, "exception %r" % (e,)
        allok = allok and ok
        print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", msg), flush=True)
    print("ALL PASS" if allok else "SOME FAIL")
    sys.exit(0 if allok else 1)


if __name__ == "__main__":
    main()

````

### TOOL RESULT  2026-12-18T04:47:19

````
File created successfully at: /WORK/out/verify.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Write  2026-12-18T04:47:58

````
file_path:
/WORK/out/src/search.py

content:
"""Search code for PC-90131 (writes certificate files; verify.py never reruns this).

Usage (from out/):  python3 -I src/search.py <task> <seed> [args]
  frames   : exact rational frames and anti-Hermitian matrices for claim 1
  one      : one certified-candidate solution for exact controlled gates, d = 2..6
  many d n : as many distinct solution orbits as possible for one exact controlled gate (n starts)
  phase    : phase vector z with W z a phase vector, exact W, d = 6 and 10
Exact unitaries come from the Cayley transform V = (m I - K)(m I + K)^{-1}, K anti-Hermitian with
Gaussian-integer entries, computed in exact Gaussian-rational arithmetic.
"""
import json
import math
import os
import sys
import time
from fractions import Fraction as Fr

import numpy as np

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, OUT)
import verify as V  # noqa: E402  (exact helpers and the equation builders)


def cdiv(a, b):
    den = b[0] * b[0] + b[1] * b[1]
    n = V.cmul(a, V.cconj(b))
    return (n[0] / den, n[1] / den)


def exact_inverse(M):
    d = len(M)
    A = [row[:] + [V.CONE if i == j else V.CZERO for j in range(d)] for i, row in enumerate(M)]
    for c in range(d):
        p = next(i for i in range(c, d) if A[i][c] != V.CZERO)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [cdiv(x, piv) for x in A[c]]
        for i in range(d):
            if i != c and A[i][c] != V.CZERO:
                f = A[i][c]
                A[i] = [V.csub(x, V.cmul(f, y)) for x, y in zip(A[i], A[c])]
    return [row[d:] for row in A]


def random_antiherm_int(d, rng, amp):
    K = [[V.CZERO] * d for _ in range(d)]
    for i in range(d):
        K[i][i] = (Fr(0), Fr(int(rng.integers(-amp, amp + 1))))
        for j in range(i + 1, d):
            a, b = int(rng.integers(-amp, amp + 1)), int(rng.integers(-amp, amp + 1))
            K[i][j] = (Fr(a), Fr(b))
            K[j][i] = (Fr(-a), Fr(b))
    return K


def cayley(d, rng, amp=3, m=None):
    if m is None:
        m = int(rng.integers(1, 4))
    K = random_antiherm_int(d, rng, amp)
    P = [[V.csub((Fr(m) if i == j else Fr(0), Fr(0)), K[i][j]) for j in range(d)] for i in range(d)]
    Q = [[V.cadd((Fr(m) if i == j else Fr(0), Fr(0)), K[i][j]) for j in range(d)] for i in range(d)]
    U = V.mmul(P, exact_inverse(Q))
    assert V.is_exact_unitary(U)
    return U


def to_cert(M):
    q = 1
    for row in M:
        for z in row:
            for t in z:
                q = q * t.denominator // math.gcd(q, t.denominator)
    N = [[[int(z[0] * q), int(z[1] * q)] for z in row] for row in M]
    return N, q


def to_float(M):
    return np.array([[float(z[0]) + 1j * float(z[1]) for z in row] for row in M])


class FloatSys:
    def __init__(self, eqs, n):
        self.n = n
        self.c = np.array([float(e[0]) for e in eqs])
        self.L = np.zeros((len(eqs), n))
        K, Li, Mi, co = [], [], [], []
        for k, (c, lin, quad) in enumerate(eqs):
            for l, a in lin.items():
                self.L[k, l] += float(a)
            for (l, m), a in quad.items():
                K.append(k); Li.append(l); Mi.append(m); co.append(float(a))
        self.K, self.Li, self.Mi, self.co = map(np.array, (K, Li, Mi, co))

    def f(self, x):
        out = self.c + self.L @ x
        np.add.at(out, self.K, self.co * x[self.Li] * x[self.Mi])
        return out

    def J(self, x):
        Jm = self.L.copy()
        np.add.at(Jm, (self.K, self.Li), self.co * x[self.Mi])
        np.add.at(Jm, (self.K, self.Mi), self.co * x[self.Li])
        return Jm


def gauss_newton(S, x, iters=80, tol=1e-14):
    for _ in range(iters):
        fx = S.f(x)
        if np.max(np.abs(fx)) < tol:
            return x, np.max(np.abs(fx))
        dx = np.linalg.lstsq(S.J(x), -fx, rcond=None)[0]
        x = x + dx
        if np.max(np.abs(x)) > 10:
            return x, np.inf
    return x, np.max(np.abs(S.f(x)))


def haar(n, rng):
    z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / np.abs(np.diag(r)))


def A_to_x(A):
    d = A.shape[0]
    x = np.zeros(2 * d * d)
    x[0::2] = A.real.ravel()
    x[1::2] = A.imag.ravel()
    return x


def x_to_A(x, d):
    return (x[0::2] + 1j * x[1::2]).reshape(d, d)


def dyadic(x, e=52):
    return [[int(round(v * (1 << e))), e] for v in x]


def orbit_key(A):
    return np.concatenate([np.outer(a, a.conj()).ravel() for a in A])


def solve_controlled(Vex, rng, nstarts, want=None, tmax=None):
    d = len(Vex)
    S = FloatSys(V.controlled_system(Vex), 2 * d * d)
    Vf = [to_float(M) for M in Vex]
    found, keys = [], []
    t0 = time.time()
    for s in range(nstarts):
        x, res = gauss_newton(S, A_to_x(haar(d, rng)))
        if res < 1e-13:
            A = x_to_A(x, d)
            B = np.array([Vf[i] @ A[i] for i in range(d)])
            assert np.allclose(A @ A.conj().T, np.eye(d), atol=1e-10)
            assert np.allclose(B @ B.conj().T, np.eye(d), atol=1e-10)
            k = orbit_key(A)
            if all(np.max(np.abs(k - kk)) > 1e-6 for kk in keys):
                keys.append(k)
                found.append(x)
        if want is not None and len(found) >= want:
            break
        if tmax is not None and time.time() - t0 > tmax:
            break
    return found, s + 1


def main():
    task = sys.argv[1]
    seed = int(sys.argv[2])
    rng = np.random.default_rng(seed)
    os.makedirs(os.path.join(OUT, "certs"), exist_ok=True)
    if task == "frames":
        data = []
        for d in range(2, 7):
            Q = cayley(d, rng)
            X = random_antiherm_int(d, rng, 4)
            Y = random_antiherm_int(d, rng, 4)
            NQ, qQ = to_cert(Q)
            NX, qX = to_cert(X)
            NY, qY = to_cert(Y)
            data.append(dict(d=d, Q=NQ, qQ=qQ, X=NX, qX=qX, Y=NY, qY=qY))
        with open(os.path.join(OUT, "certs", "frames.json"), "w") as fh:
            json.dump(data, fh)
        print("frames written")
    elif task == "one":
        data = []
        for d in range(2, 7):
            Vex = [cayley(d, rng) for _ in range(d)]
            sols, tries = solve_controlled(Vex, rng, 200, want=1)
            print("d", d, "found", len(sols), "in", tries, "starts", flush=True)
            certs = [to_cert(M) for M in Vex]
            data.append(dict(d=d, N=[c[0] for c in certs], q=[c[1] for c in certs],
                             solutions=[dyadic(sols[0])]))
        with open(os.path.join(OUT, "certs", "controlled_one.json"), "w") as fh:
            json.dump(data, fh)
    elif task == "many":
        d = int(sys.argv[3])
        n = int(sys.argv[4])
        Vex = [cayley(d, rng) for _ in range(d)]
        sols, tries = solve_controlled(Vex, rng, n, tmax=float(sys.argv[5]) if len(sys.argv) > 5 else None)
        print("d", d, "distinct orbits", len(sols), "from", tries, "starts", flush=True)
        certs = [to_cert(M) for M in Vex]
        out = dict(d=d, seed=seed, starts=tries, N=[c[0] for c in certs], q=[c[1] for c in certs],
                   solutions=[dyadic(x) for x in sols])
        with open(os.path.join(OUT, "runs", "many_d%d_seed%d.json" % (d, seed)), "w") as fh:
            json.dump(out, fh)
    elif task == "phase":
        data = []
        for d in (6, 10):
            W = cayley(d, rng)
            Wf = to_float(W)
            S = FloatSys(V.phase_system(W), 2 * d)
            best = None
            for _ in range(200):
                z = np.exp(2j * np.pi * rng.random(d))
                for _ in range(300):  # alternating phase projections
                    z = np.exp(1j * np.angle(Wf.conj().T @ np.exp(1j * np.angle(Wf @ z))))
                x = np.zeros(2 * d)
                x[0::2], x[1::2] = z.real, z.imag
                x, res = gauss_newton(S, x)
                if res < 1e-13:
                    best = x
                    break
            z = best[0::2] + 1j * best[1::2]
            print("d", d, "phase residuals", np.max(np.abs(np.abs(z) - 1)), np.max(np.abs(np.abs(Wf @ z) - 1)))
            N, q = to_cert(W)
            data.append(dict(N=N, q=q, z=dyadic(best)))
        with open(os.path.join(OUT, "certs", "phase.json"), "w") as fh:
            json.dump(data, fh)


if __name__ == "__main__":
    main()

````

### TOOL RESULT  2026-12-18T04:47:58

````
File created successfully at: /WORK/out/src/search.py (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T04:48:00

````
command:
cd /WORK/out && date -u && OMP_NUM_THREADS=1 timeout 300 python3 -I src/search.py frames 1 && OMP_NUM_THREADS=1 timeout 300 python3 -I src/search.py one 2 && OMP_NUM_THREADS=1 timeout 300 python3 -I src/search.py phase 3 && ls -la certs && date -u

description:
Generate frames, single-solution and phase-vector certificates
````

### TOOL RESULT  2026-12-18T04:48:01

````
Fri Dec 18 04:48:00 UTC 2026
frames written
d 2 found 1 in 1 starts
d 3 found 1 in 2 starts
d 4 found 1 in 1 starts
d 5 found 1 in 2 starts
d 6 found 1 in 1 starts
d 6 phase residuals 1.7763568394002505e-15 1.3322676295501878e-15
d 10 phase residuals 1.1102230246251565e-16 4.440892098500626e-16
total 36
drwxrwxr-x 2 user user  4096 Dec 18 04:48 .
drwxrwxr-x 7 user user  4096 Dec 18 04:48 ..
-rw-rw-r-- 1 user user 13550 Dec 18 04:48 controlled_one.json
-rw-rw-r-- 1 user user  3725 Dec 18 04:48 frames.json
-rw-rw-r-- 1 user user  5467 Dec 18 04:48 phase.json
Fri Dec 18 04:48:01 UTC 2026
````

### TOOL CALL Bash  2026-12-18T04:48:04

````
command:
OMP_NUM_THREADS=1 timeout 300 python3 -I src/search.py many 11 3 400 && OMP_NUM_THREADS=1 timeout 300 python3 -I src/search.py many 12 4 1500 120 && date -u

description:
Search for many distinct solution orbits at d=3 and d=4
````

### TOOL RESULT  2026-12-18T04:48:09

````
d 3 distinct orbits 8 from 400 starts
d 4 distinct orbits 40 from 1500 starts
Fri Dec 18 04:48:09 UTC 2026
````

### TOOL CALL Bash  2026-12-18T04:48:13

````
command:
python3 -I -c "
import json
a=json.load(open('runs/many_d3_seed11.json')); b=json.load(open('runs/many_d4_seed12.json'))
json.dump([a,b], open('certs/controlled_many.json','w'))
" && ls -la runs certs && time python3 -I verify.py; echo exit=$?

description:
Assemble many-solution certificate and run verify.py
````

### TOOL RESULT  2026-12-18T04:48:16

````
certs:
total 72
drwxrwxr-x 2 user user  4096 Dec 18 04:48 .
drwxrwxr-x 7 user user  4096 Dec 18 04:48 ..
-rw-rw-r-- 1 user user 35935 Dec 18 04:48 controlled_many.json
-rw-rw-r-- 1 user user 13550 Dec 18 04:48 controlled_one.json
-rw-rw-r-- 1 user user  3725 Dec 18 04:48 frames.json
-rw-rw-r-- 1 user user  5467 Dec 18 04:48 phase.json

runs:
total 44
drwxrwxr-x 2 user user  4096 Dec 18 04:48 .
drwxrwxr-x 7 user user  4096 Dec 18 04:48 ..
-rw-rw-r-- 1 user user  3939 Dec 18 04:48 many_d3_seed11.json
-rw-rw-r-- 1 user user 31992 Dec 18 04:48 many_d4_seed12.json
CLAIM 1: FAIL  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = [1, 2, 6, 24, 120, 720]; negative control omega != 0: False
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r=3.9e-16; d=5 certified r=4.4e-16; d=6 certified r=1.0e-15; calibration Fourier input exact: True, identity input fails (output rank 3): True
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6); d=4: 40 certified pairwise-distinct orbits (need >= 24)
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative control (W^T with the same z) rejected: True (residual image 3.10e+00)
CLAIM 5: PASS  controlled family rank 216 (smallest singular value 1.000) > 180 = 5 d^2 bound for dressed diagonal and dressed Bell-diagonal families; diagonal family rank 36 (negative control)
SOME FAIL

real	0m2.569s
user	0m2.535s
sys	0m0.032s
exit=1
````

### TOOL CALL Bash  2026-12-18T04:48:24

````
command:
python3 -I -c "
import json, verify as V
from fractions import Fraction as Fr
data=json.load(open('certs/frames.json'))
for item in data:
    d=item['d']; Q=V.mat_from_cert(item['Q'],item['qQ']); X=V.mat_from_cert(item['X'],item['qX']); Y=V.mat_from_cert(item['Y'],item['qY'])
    cols=[[Q[t][i] for t in range(d)] for i in range(d)]
    def omega(cols):
        tot=Fr(0); parts=[]
        for a in cols:
            Xa=[sum((V.cmul(X[i][t],a[t]) for t in range(d)),V.CZERO) for i in range(d)]
            Ya=[sum((V.cmul(Y[i][t],a[t]) for t in range(d)),V.CZERO) for i in range(d)]
            ip=lambda u,v: sum((V.cmul(V.cconj(u[t]),v[t]) for t in range(d)),V.CZERO)
            ax,ay=ip(a,Xa),ip(a,Ya)
            xi=[V.csub(Xa[t],V.cmul(ax,a[t])) for t in range(d)]
            eta=[V.csub(Ya[t],V.cmul(ay,a[t])) for t in range(d)]
            parts.append(float(ip(xi,eta)[1])); tot+=ip(xi,eta)[1]
        return float(tot), parts
    print(d, omega(cols), omega([cols[0],cols[0]]+cols[2:]))
"


description:
Debug symplectic form values per dimension
````

### TOOL RESULT  2026-12-18T04:48:24

````
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
ModuleNotFoundError: No module named 'verify'
````

### TOOL CALL Bash  2026-12-18T04:48:30

````
command:
python3 -I -c "
import sys; sys.path.insert(0,'.')
import json, verify as V
from fractions import Fraction as Fr
data=json.load(open('certs/frames.json'))
for item in data:
    d=item['d']; Q=V.mat_from_cert(item['Q'],item['qQ']); X=V.mat_from_cert(item['X'],item['qX']); Y=V.mat_from_cert(item['Y'],item['qY'])
    cols=[[Q[t][i] for t in range(d)] for i in range(d)]
    def omega(cols):
        tot=Fr(0); parts=[]
        for a in cols:
            Xa=[sum((V.cmul(X[i][t],a[t]) for t in range(d)),V.CZERO) for i in range(d)]
            Ya=[sum((V.cmul(Y[i][t],a[t]) for t in range(d)),V.CZERO) for i in range(d)]
            ip=lambda u,v: sum((V.cmul(V.cconj(u[t]),v[t]) for t in range(d)),V.CZERO)
            ax,ay=ip(a,Xa),ip(a,Ya)
            xi=[V.csub(Xa[t],V.cmul(ax,a[t])) for t in range(d)]
            eta=[V.csub(Ya[t],V.cmul(ay,a[t])) for t in range(d)]
            parts.append(float(ip(xi,eta)[1])); tot+=ip(xi,eta)[1]
        return float(tot), parts
    print(d, omega(cols), omega([cols[0],cols[0]]+cols[2:]))
"


description:
Debug symplectic form values per dimension
````

### TOOL RESULT  2026-12-18T04:48:30

````
2 (0.0, [0.0, 0.0]) (0.0, [0.0, 0.0])
3 (0.0, [0.0, 0.0, 0.0]) (0.0, [0.0, 0.0, 0.0])
4 (0.0, [0.0, 0.0, 0.0, 0.0]) (0.0, [0.0, 0.0, 0.0, 0.0])
5 (0.0, [0.0, 0.0, 0.0, 0.0, 0.0]) (0.0, [0.0, 0.0, 0.0, 0.0, 0.0])
6 (0.0, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0]) (0.0, [0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
````

### TOOL CALL Bash  2026-12-18T04:48:39

````
command:
grep -n "sum((" verify.py

description:
Find tuple-sum bug sites in verify.py
````

### TOOL RESULT  2026-12-18T04:48:39

````
332:                Xa = [sum((cmul(XX[i][t], a[t]) for t in range(d)), CZERO) for i in range(d)]
333:                Ya = [sum((cmul(YY[i][t], a[t]) for t in range(d)), CZERO) for i in range(d)]
334:                ip = lambda u, v: sum((cmul(cconj(u[t]), v[t]) for t in range(d)), CZERO)
363:                Ea = [sum((cmul(E[i][t], a[t]) for t in range(d)), CZERO) for i in range(d)]
364:                ae = sum((cmul(cconj(a[t]), Ea[t]) for t in range(d)), CZERO)
````

### TOOL CALL Bash  2026-12-18T04:48:43

````
command:
python3 -I - <<'EOF'
import re
p='verify.py'
s=open(p).read()
s=s.replace("sum((cmul(","csum((cmul(").replace(", CZERO) for i in range(d)]",") for i in range(d)]").replace("for t in range(d)), CZERO)","for t in range(d)))")
s=s.replace('''CZERO = (Fr(0), Fr(0))
CONE = (Fr(1), Fr(0))
''','''CZERO = (Fr(0), Fr(0))
CONE = (Fr(1), Fr(0))


def csum(it):
    s = CZERO
    for z in it:
        s = cadd(s, z)
    return s
''')
open(p,'w').write(s)
EOF
grep -n "csum\|CZERO)" verify.py | head -20

description:
Replace tuple sums with an exact complex sum helper
````

### TOOL RESULT  2026-12-18T04:48:43

````
49:def csum(it):
80:    return all(P[i][j] == (CONE if i == j else CZERO) for i in range(d) for j in range(d))
339:                Xa = [csum((cmul(XX[i][t], a[t]) for t in range(d))) for i in range(d)]
340:                Ya = [csum((cmul(YY[i][t], a[t]) for t in range(d))) for i in range(d)]
341:                ip = lambda u, v: csum((cmul(cconj(u[t]), v[t]) for t in range(d)))
370:                Ea = [csum((cmul(E[i][t], a[t]) for t in range(d))) for i in range(d)]
371:                ae = csum((cmul(cconj(a[t]), Ea[t]) for t in range(d)))
````

### TOOL CALL Bash  2026-12-18T04:48:45

````
command:
time python3 -I verify.py; echo exit=$?

description:
Rerun verify.py after the fix
````

### TOOL RESULT  2026-12-18T04:48:48

````
CLAIM 1: PASS  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = [1, 2, 6, 24, 120, 720]; negative control omega != 0: True
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r=3.9e-16; d=5 certified r=4.4e-16; d=6 certified r=1.0e-15; calibration Fourier input exact: True, identity input fails (output rank 3): True
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6); d=4: 40 certified pairwise-distinct orbits (need >= 24)
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative control (W^T with the same z) rejected: True (residual image 3.10e+00)
CLAIM 5: PASS  controlled family rank 216 (smallest singular value 1.000) > 180 = 5 d^2 bound for dressed diagonal and dressed Bell-diagonal families; diagonal family rank 36 (negative control)
ALL PASS

real	0m2.810s
user	0m2.776s
sys	0m0.032s
exit=0
````

### TOOL CALL Bash  2026-12-18T04:49:11

````
command:
cd /WORK && date -u && grep -n -i "torus\|clifford\|phase vector\|block\|invariant subspace\|span" dl/arxiv/sbz.txt | head -30; grep -n -i "torus\|clifford\|invariant subspace" dl/arxiv/bra.txt dl/arxiv/puc.txt | head

description:
Search SBZ, Brahmachari, Puchala texts for torus or subspace arguments
````

### TOOL RESULT  2026-12-18T04:49:11

````
Fri Dec 18 04:49:11 UTC 2026
dl/arxiv/puc.txt:173:Making use of the fact that a great torus $T_{N-1}$ embedded
dl/arxiv/puc.txt:291:fact that any two great circles on a sphere do intersect. Therefore the torus $T^{N-1}$ 
dl/arxiv/puc.txt:297:and the torus $U|\psi_{{\rm coh}}^{\boldsymbol{\phi}}\rangle$ , defined
dl/arxiv/puc.txt:320:forms a torus, and the set of spin coherent states
dl/arxiv/puc.txt:1196:This result, related to non-displacablity of the great torus
dl/arxiv/puc.txt:1699:and Floer cohomology of the Clifford torus, Int. Math. Res. Not.
dl/arxiv/puc.txt:1721: O. Andersson and I. Bengtsson, Clifford tori and unbiased vectors,
````

### TOOL CALL Bash  2026-12-18T04:49:14

````
command:
sed -n 165,180p dl/arxiv/puc.txt; echo ----; sed -n 285,300p dl/arxiv/puc.txt; echo -----; sed -n 1185,1215p dl/arxiv/puc.txt

description:
Read Puchala et al. passages on the Clifford torus
````

### TOOL RESULT  2026-12-18T04:49:14

````
have been derived [29, 30, 31, 32, 33], there were
no corresponding results valid for two arbitrary measurements. The
two very recent contributions [34, 35] independently solved
that long-standing problem.

An equator of a sphere is non-displacable as any two
great circles do intersect.
Such a statement can be generalized in various ways for higher dimensions.
Making use of the fact that a great torus $T_{N-1}$ embedded
in a complex projective space $\mathbb{C}P^{N-1}$ 
is nondisplacable with respect to transformations
by a unitary $U\in\mathcal{U}(N)$ [36],
it is possible to show that there exists a quantum state
mutually unbiased with respect to both bases.
We shall further refer to such kind of state as being mutually coherent.

----
This leads to the upper bound $B_{{\rm max}}=\log N$ . Hence for any two orthogonal measurements in any dimension $N$ 
there exist no non-trivial upper bounds and certainty relations.
This counter-intuitive statement
follows from the fact that the great tori $T^{N-1}$ embedded in the set of
pure states $\mathbb{C}P^{N-1}$ is nondisplacable with respect to action of
 $\mathcal{U}(N)$  [36, 39]. More intuitively, it is a generalization of an easy
fact that any two great circles on a sphere do intersect. Therefore the torus $T^{N-1}$ 
of basis coherent states [40]
( $\phi_{1}\equiv 0$ )

 $|\psi_{{\rm coh}}^{\boldsymbol{\phi}}\rangle=\frac{1}{\sqrt{N}}\sum_{j=1}^{N}e^{i\phi_{j}}|j\rangle,$ 

and the torus $U|\psi_{{\rm coh}}^{\boldsymbol{\phi}}\rangle$ , defined
in terms of any unitary matrix $U$ (which in the above scheme is
equal to $U_{2}U_{1}^{\dagger}$ ), of states coherent with respect
to the transformed basis do intersect [34]. An arbitrary
-----
[29] in this work we analyzed in parallel also upper bounds for the
average entropy, and obtained entropic uncertainty (27) and certainty (28) relations
valid for an arbitrary number of measurements of any pure state in ${\cal H}_{N}$ .
Main motivation for such a study stems from a search of states which are
simultaneously unbiased with respect to bases determining orthogonal measurements.
Such states display the effects of quantum coherence with respect to all these bases,
so that the average entropy becomes maximal.

In the case of any $L=2$ measurements in an arbitrary $N$ –dimensional
Hilbert space mutually coherent states exist, so the upper bound for the
average entropy is saturated, ${\bar{S}}=\log N$ .
This result, related to non-displacablity of the great torus
in complex projective space $\mathbb{C}P^{N-1}$  [36],
does not hold for a larger number of $L\geq 3$ measurements,
for which certainty relations become non-trivial. Numerical results
show that the analytic upper bound derived for MUBs
by Sanchez [29] is rather precise, so
it would be desirable to generalize them for other collections
of orthogonal bases.

Analyzing probabilities obtained in sequence
of $L$ orthogonal measurements of a quantum state
one can also interpreted them
as a result of a single generalized measurement $P$ , called positive
operator valued measure (POVM), which consist of $N\cdot L$ projection
operators. Hence the averaged entropy (12) of $L$ orthogonal
measurements is equal, up to an additive constant $\log L$ , to the
entropy of the probability vector describing the POVM. Furthermore,
the so-called informational power of $P$ [67]
associated to the set of MUBs, is closely related with the minimal
entropy ${\bar{S}}_{\rm min}$ , averaged over $L=N+1$ measurements and minimized
````

### TOOL CALL Bash  2026-12-18T04:49:19

````
command:
grep -n -i "mutually entangled\|maximally entangled" dl/arxiv/puc.txt | head -20

description:
Locate mutual entanglement section in Puchala et al.
````

### TOOL RESULT  2026-12-18T04:49:19

````
53:V mutually entangled states
61:A Mutually entangled states and mutually separable states for two qubits
63:B Examples of mutually entangled bases
130:quantum gates. We show that for any two-qubit unitary gate $U\in\mathcal{U}(4)$ there exist states being mutually separable or mutually entangled with respect to
135:mutually entangled bases, formed by two mutually entangling gates.
201:mutually entangled state, maximally entangled
214:and quantum entanglement by searching for mutually entangled states and
898:V mutually entangled states
933:Projection of intersection points marked by crosses correspond to the mutually entangled states.
945:is saturated as there exists a mutually entangled state $|\psi_{{\rm ent}}\rangle$ ,
954:that in the two-qubit case the manifold of maximally entangled states
962:there exists a mutually entangled state $|\psi_{{\rm ent}}\rangle$ 
963:maximally entangled with respect to the partition of the Hilbert space in
1008:for maximally entangled multipartite states [56, 57, 58, 59] such that all their reductions are maximally mixed.
1009:In the case of four qubits, there are no pure states, maximally entangled with
1016:gate, if all its columns are maximally entangled [63],
1018:into maximally entangled states
1033:gates, able to transform product states into states maximally entangled
1035:unitary matrices are formed out of maximally entangled vectors, which
1036:remain maximally entangled in any transformed splitting. In a direct
````

### TOOL CALL Bash  2026-12-18T04:49:20

````
command:
sed -n 940,1000p dl/arxiv/puc.txt

description:
Read Puchala et al. mutual entanglement discussion
````

### TOOL RESULT  2026-12-18T04:49:20

````
Proposition 1

Consider the case $N=2$ and $L=2$ , and an arbitrary
unitary matrix $W_{2}\in\mathcal{U}(4)$ . Then a) the upper bound in (38)
is saturated as there exists a mutually entangled state $|\psi_{{\rm ent}}\rangle$ ,
so that $E_{{\rm max}}=\log 2$ ; b) the lower bound in (38)
is saturated as well and there exists a mutually separable
state $|\psi_{{\rm sep}}\rangle$ , so that $E_{{\rm min}}=0$ .

A proof of this proposition based on canonical form of a two-qubit
gate [53, 54] is provided in Appendix A.
To show part b) of the above proposition one can also rely on
geometric properties of projective spaces. Let us recall
that in the two-qubit case the manifold of maximally entangled states
is $\mathcal{U}(2)/\mathcal{U}(1)=\mathbb{R}P^{3}$ . As it is known that $\mathbb{R}P^{M}$ 
is nondisplacable in $\mathbb{C}P^{M}$ with respect to transformations
by $\mathcal{U}(M+1)$ [55, 39],
two real manifolds embedded into a complex one have to
intersect – see Fig. 9.
In a particular case $M=3$ , the presence of the intersection points directly implies
that for any choice of $W_{2}\in\mathcal{U}(4)$ 
there exists a mutually entangled state $|\psi_{{\rm ent}}\rangle$ 
maximally entangled with respect to the partition of the Hilbert space in
the computational basis $W_{1}={\rm 1\hskip-2.56073ptl}$ and in the basis rotated by $W_{2}$ .

For any family of $L=2$ unitary matrices $W_{1},W_{2}$ of order $4$ 
the upper bound for the averaged entanglement is saturated,
 ${\bar{E}}=\log 2$ . Therefore we show in Fig. 10
the averaged entanglement ${\bar{E}}$ for a family of $L=3$ 
unitary matrices of order $4$ explicitly given later in Eq. (50). This plot, analogous to Fig. 3,
displays nontrivial upper bounds for ${\bar{E}}$ .
Moreover, these results suggest that there exists a state mutually
separable with respect to all three splittings of ${\cal H}_{4}$ 
into ${\cal H}_{2}\otimes{\cal H}_{2}$ .

Numerical results obtained for the dimension $N=3$ suggest that for any
unitary gate $W_{2}$ of order $9$ , there exists a related mutually
entangled state, so that we conjecture that in general $E_{{\rm max}}=\log N$ . To prove
this conjecture it would be enough to show that the space of maximally
entangled states $\mathcal{U}(N)/\mathcal{U}(1)$ is non-displacable in $\mathbb{C}P^{N^{2}-1}$ 
with respect to action of $\mathcal{U}(N^{2})$ .
Note that the dimension of this space is $N^{2}-1$ , and equals the
half of the dimension of the embedding space, as it forms
a Lagrangian manifold. Since the similar scenario occurred for quantum coherences, it is thus tempting to conjecture that the above statement,
true if $N=2$ , holds also for any $N\geq 3$ .

VI Mutually entangling gates

In the previous section we introduced the concept of mutual entanglement
and studied this notion in the simplest case of two different splittings
of the composite Hilbert space. Now we aim to consider an arbitrary
number of $L\geq 3$ bi-partite unitary matrices $W_{j}$ , $j=1,\dots,L$ 
(with $W_{1}={\rm 1\hskip-2.56073ptl}$ ), which define different tensor-product structures.
Since one copes with $L$ different splittings of the entire system
into subsystems, one can define the notion of separable and maximally
entangled states with respect to these partitions and ask about
the quantum states for which $\bar{E}$ given in Eq. (39) is
minimal or maximal.

The same approach can be applied
````

### TOOL CALL Bash  2026-12-18T04:50:58

````
command:
T=$(date -u +%Y-%m-%dT%H:%M:%SZ) && cat >> out/log.md <<EOF
- $T Wrote out/verify.py (exact Gaussian-rational Newton-Kantorovich certification of square quadratic systems, no search) and out/src/search.py (Cayley-transform exact unitaries, Gauss-Newton search, writes certs/). Ran search: frames (seed 1), one solution for exact controlled gates d=2..6 (seed 2), phase vectors for exact W at d=6,10 (seed 3), many orbits at d=3 (seed 11, 400 starts, 8 distinct orbits) and d=4 (seed 12, 1500 starts, 40 distinct orbits). Both counts are at least d! and have the parity of d!, as the intersection-number argument predicts.
- $T Dead end and fix: the first verify run reported omega = 0 also for the negative control. Cause: Python sum() over tuples concatenated them. Replaced by an exact complex sum. Rerun: all 5 claims PASS in 2.8 s, negative controls behave.
- $T Read Puchala et al. Sec. V again and Brahmachari App. C. Observed that Bell-diagonal gates (SBZ Sec. 6.1) also preserve span{|jj>} (the Bell states with a = 0 span it), so the Idel-Wolf corollary (Theorem C) contains both the dressed diagonal and the dressed Bell-diagonal families. Also observed that Theorem A is equivalent to: every controlled gate maps some product-diagonal subspace span{e_i (x) f_i} onto another one.
EOF
date -u

description:
Log search, verification and observations
````

### TOOL RESULT  2026-12-18T04:50:58

````
Fri Dec 18 04:50:58 UTC 2026
````

### TOOL CALL Read  2026-12-18T04:52:36

````
file_path:
/WORK/out/verify.py

offset:
470

limit:
70
````

### TOOL RESULT  2026-12-18T04:52:36

````
470	            for b in range(a + 1, len(good)):
471	                if not distinct_orbits(d, good[a], good[b]):
472	                    distinct = False
473	        need = math.factorial(d)
474	        this = distinct and len(good) >= need and len(good) == len(sols)
475	        ok = ok and this
476	        parts.append("d=%d: %d certified pairwise-distinct orbits (need >= %d)" % (d, len(good), need))
477	    return ok, "; ".join(parts)
478	
479	
480	def claim4():
481	    """Theorem C instance: a gate preserving span{|ii>} with block W (exact rational, d = 6 and 10):
482	    certified phase vector z with W z a phase vector. Negative control: the same certificate fails for
483	    a different W."""
484	    with open(os.path.join(HERE, "certs", "phase.json")) as fh:
485	        data = json.load(fh)
486	    ok = True
487	    parts = []
488	    for cert in data:
489	        W = mat_from_cert(cert["N"], cert["q"])
490	        if not is_exact_unitary(W):
491	            return False, "W not unitary"
492	        xhat = dyadic_vec(cert["z"])
493	        good, r, eta, nm = newton_kantorovich(phase_system(W) + phase_gauge(xhat), xhat)
494	        ok = ok and good
495	        parts.append("d=%d %s r=%.1e" % (len(W), "certified" if good else "FAILED", float(r) if good else -1))
496	    # negative control: certificate of the first instance checked against the second instance's W
497	    # restricted to the same size is impossible (sizes differ), so use the transpose of W instead.
498	    cert = data[0]
499	    W = mat_from_cert(cert["N"], cert["q"])
500	    Wt = [[W[j][i] for j in range(len(W))] for i in range(len(W))]
501	    xhat = dyadic_vec(cert["z"])
502	    bad, _, eta, _ = newton_kantorovich(phase_system(Wt) + phase_gauge(xhat), xhat)
503	    parts.append("negative control (W^T with the same z) rejected: %s (residual image %.2e)" % (not bad, float(eta)))
504	    return ok and not bad, "; ".join(parts)
505	
506	
507	def claim5():
508	    """Novelty count at d = 6: the undressed controlled family {sum_i |i><i| (x) V_i} is an embedded
509	    copy of U(6)^6, of dimension 6^3 = 216. The dressed diagonal family and the dressed
510	    generalized-Bell-diagonal family are images of smooth maps from manifolds of dimension
511	    d^2 + 4 d^2 = 5 d^2 = 180, hence of dimension <= 180 < 216 (a smooth image of a lower
512	    dimensional manifold has measure zero in a 216-dimensional submanifold). Checked: the Jacobian
513	    of the controlled parametrisation has full rank 216 at a random point (numerically, gap shown).
514	    Negative control: the same rank test on the diagonal family returns d^2 = 36, not 216."""
515	    d = 6
516	    rng = np.random.default_rng(7)
517	
518	    def haar(n):
519	        z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
520	        qq, rr = np.linalg.qr(z)
521	        return qq * (np.diag(rr) / np.abs(np.diag(rr)))
522	
523	    Vs = [haar(d) for _ in range(d)]
524	    # tangent vectors: V_i -> V_i exp(t H), H in u(d); embed into C^{d^2 x d^2}
525	    cols = []
526	    for i in range(d):
527	        for j in range(d):
528	            for k in range(d):
529	                for kind in range(1 if j == k else 2):
530	                    H = np.zeros((d, d), complex)
531	                    if j == k:
532	                        H[j, j] = 1j
533	                    elif kind == 0:
534	                        H[j, k], H[k, j] = 1, -1
535	                    else:
536	                        H[j, k], H[k, j] = 1j, 1j
537	                    if j > k:
538	                        continue
539	                    T = np.zeros((d * d, d * d), complex)
````

### TOOL CALL Read  2026-12-18T04:52:38

````
file_path:
/WORK/out/verify.py

offset:
539

limit:
40
````

### TOOL RESULT  2026-12-18T04:52:38

````
539	                    T = np.zeros((d * d, d * d), complex)
540	                    T[i * d:(i + 1) * d, i * d:(i + 1) * d] = Vs[i] @ H
541	                    cols.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
542	    Jm = np.array(cols).T
543	    s = np.linalg.svd(Jm, compute_uv=False)
544	    rank = int(np.sum(s > 1e-9 * s[0]))
545	    # negative control: diagonal gates diag(e^{i theta}) have a d^2-dimensional tangent space
546	    cols2 = []
547	    for t in range(d * d):
548	        T = np.zeros((d * d, d * d), complex)
549	        T[t, t] = 1j
550	        cols2.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
551	    rank2 = np.linalg.matrix_rank(np.array(cols2).T)
552	    bound = 5 * d * d
553	    ok = rank == d ** 3 and len(s) >= d ** 3 and d ** 3 > bound and rank2 == d * d
554	    gap = s[d ** 3 - 1] if len(s) >= d ** 3 else 0
555	    return ok, "controlled family rank %d (smallest singular value %.3f) > %d = 5 d^2 bound for dressed diagonal and dressed Bell-diagonal families; diagonal family rank %d (negative control)" % (
556	        rank, gap, bound, rank2)
557	
558	
559	def main():
560	    claims = [claim1, claim2, claim3, claim4, claim5]
561	    allok = True
562	    for n, c in enumerate(claims, 1):
563	        try:
564	            ok, msg = c()
565	        except Exception as e:  # report as failure
566	            ok, msg = False, "exception %r" % (e,)
567	        allok = allok and ok
568	        print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", msg), flush=True)
569	    print("ALL PASS" if allok else "SOME FAIL")
570	    sys.exit(0 if allok else 1)
571	
572	
573	if __name__ == "__main__":
574	    main()
575
````

### TOOL CALL Bash  2026-12-18T04:52:54

````
command:
cd /WORK/out && python3 -I - <<'EOF'
p='verify.py'
s=open(p).read()
old_start = s.index("def claim5():")
old_end = s.index("def main():")
new = '''def claim5():
    """Size of the new classes at d = 6 (bookkeeping for the novelty statement).
    (a) The undressed controlled family {sum_i |i><i| (x) V_i} is an embedded copy of U(6)^6, of
    dimension 6^3 = 216. The Jacobian of this parametrisation has rank 216 (numerical, gap shown).
    (b) The family {W (+) U'} (W on span{|ii>}, U' on its complement) is an embedded copy of
    U(6) x U(30), of dimension 36 + 900 = 936.
    (c) The dressed diagonal and dressed generalized-Bell-diagonal families (the earlier classes) are
    smooth images of manifolds of dimension d^2 + 4 d^2 = 180 < 216 < 936.
    (d) Operator Schmidt rank (rank of the realigned matrix): a controlled gate has rank <= d by
    construction, a random W (+) U' has full rank d^2 = 36 (numerical, gap shown).
    Negative control: the same tangent-rank test on the diagonal family gives d^2 = 36, not 216."""
    d = 6
    rng = np.random.default_rng(7)

    def haar(n):
        z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2)
        qq, rr = np.linalg.qr(z)
        return qq * (np.diag(rr) / np.abs(np.diag(rr)))

    Vs = [haar(d) for _ in range(d)]
    cols = []  # tangent vectors V_i -> V_i H, H in a real basis of u(d)
    for i in range(d):
        for j in range(d):
            for k in range(j, d):
                for kind in range(1 if j == k else 2):
                    H = np.zeros((d, d), complex)
                    if j == k:
                        H[j, j] = 1j
                    elif kind == 0:
                        H[j, k], H[k, j] = 1, -1
                    else:
                        H[j, k], H[k, j] = 1j, 1j
                    T = np.zeros((d * d, d * d), complex)
                    T[i * d:(i + 1) * d, i * d:(i + 1) * d] = Vs[i] @ H
                    cols.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
    s = np.linalg.svd(np.array(cols).T, compute_uv=False)
    rank = int(np.sum(s > 1e-9 * s[0]))
    cols2 = []
    for t in range(d * d):
        T = np.zeros((d * d, d * d), complex)
        T[t, t] = 1j
        cols2.append(np.concatenate([T.real.ravel(), T.imag.ravel()]))
    rank2 = int(np.linalg.matrix_rank(np.array(cols2).T))

    def realign(U):  # R[(i,k),(j,l)] = <i j|U|k l>
        return U.reshape(d, d, d, d).transpose(0, 2, 1, 3).reshape(d * d, d * d)

    C = np.zeros((d * d, d * d), complex)
    for i in range(d):
        C[i * d:(i + 1) * d, i * d:(i + 1) * d] = Vs[i]
    sc = np.linalg.svd(realign(C), compute_uv=False)
    rc = int(np.sum(sc > 1e-9 * sc[0]))
    diag_idx = [i * d + i for i in range(d)]
    rest = [t for t in range(d * d) if t not in diag_idx]
    Wb, Ub = haar(d), haar(d * d - d)
    G = np.zeros((d * d, d * d), complex)
    G[np.ix_(diag_idx, diag_idx)] = Wb
    G[np.ix_(rest, rest)] = Ub
    unit_ok = np.allclose(G.conj().T @ G, np.eye(d * d))
    sg = np.linalg.svd(realign(G), compute_uv=False)
    rg = int(np.sum(sg > 1e-9 * sg[0]))
    bound = 5 * d * d
    dimC = d * d + (d * d - d) ** 2
    ok = (rank == d ** 3 and d ** 3 > bound and dimC > bound and rank2 == d * d and rc <= d
          and rg == d * d and unit_ok)
    return ok, ("controlled family dim %d (tangent rank, smallest sing. value %.3f); W(+)U' family dim %d; "
                "earlier families dim <= %d; operator Schmidt rank: controlled %d, W(+)U' %d (smallest sing. value %.3f); "
                "negative control: diagonal family tangent rank %d") % (
        rank, s[d ** 3 - 1], dimC, bound, rc, rg, sg[d * d - 1], rank2)


'''
s = s[:old_start] + new + s[old_end:]
s = s.replace('''    # negative control: certificate of the first instance checked against the second instance's W
    # restricted to the same size is impossible (sizes differ), so use the transpose of W instead.
''','''    # negative control: the certified z of the first instance, checked against W^T (a different gate)
''')
s = s.replace('''certified phase vector z with W z a phase vector. Negative control: the same certificate fails for
    a different W."""''','''certified phase vector z with W z a phase vector. Negative control: the same z is rejected for W^T."""''')
open(p,'w').write(s)
EOF
time python3 -I verify.py; echo exit=$?

description:
Rewrite claim 5 with Schmidt-rank and dimension checks and rerun
````

### TOOL RESULT  2026-12-18T04:52:57

````
CLAIM 1: PASS  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = [1, 2, 6, 24, 120, 720]; negative control omega != 0: True
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r=3.9e-16; d=5 certified r=4.4e-16; d=6 certified r=1.0e-15; calibration Fourier input exact: True, identity input fails (output rank 3): True
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6); d=4: 40 certified pairwise-distinct orbits (need >= 24)
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative control (W^T with the same z) rejected: True (residual image 3.10e+00)
CLAIM 5: PASS  controlled family dim 216 (tangent rank, smallest sing. value 1.000); W(+)U' family dim 936; earlier families dim <= 180; operator Schmidt rank: controlled 6, W(+)U' 36 (smallest sing. value 0.027); negative control: diagonal family tangent rank 36
ALL PASS

real	0m2.792s
user	0m2.758s
sys	0m0.032s
exit=0
````

## ASSISTANT  2026-12-18T04:53:09

Now writing `proof.md` with the full statements and arguments.

### TOOL CALL Write  2026-12-18T04:54:32

````
file_path:
/WORK/out/proof.md

content:
# UBB for controlled gates in every local dimension

Problem PC-90131 asks whether every unitary $U$ on $\mathbb C^d\otimes\mathbb C^d$ maps some maximally entangled vector to a maximally entangled vector (the UBB property). The answer is known for prime powers $d$ (Sawicki, Borówka, Życzkowski, arXiv:2612.09574, Theorem 1.1, resting on Evans and Lekili, arXiv:1507.05842, Example 7.2.3, and Smith, arXiv:1905.04005). It is open for every other $d$, the first case being $d=6$. This file does not settle the general question. It proves UBB, for every $d\ge 2$, for two explicit classes of gates.

- Theorem A covers all gates that are locally equivalent to a controlled unitary, with the control on either party. The proof is an intersection-number argument on the manifold of orthonormal frames.
- Theorem B is quantitative. For almost every controlled gate the solutions form at least $d!$ distinct orbits of the row-phase torus, and their number has the parity of $d!$.
- Theorem C (a short corollary of the Idel–Wolf Sinkhorn form) covers every gate that maps one product-diagonal subspace $\mathrm{span}\{e_i\otimes f_i\}$ onto another. This class contains the two families that were known before, the dressed diagonal gates and the dressed Bell-diagonal gates.

## 0. Conventions

- $\langle u,v\rangle=\sum_t \overline{u_t}v_t$ is conjugate-linear in the first slot.
- For $A\in\mathbb C^{d\times d}$ put $\mathrm{vec}(A)=\sum_{i,j}A_{ij}|i\rangle|j\rangle$, and let $\mathrm{mat}$ be the inverse map.
- $\alpha_i:=\sum_j A_{ij}|j\rangle\in\mathbb C^d$ is row $i$ of $A$, read as a column vector. Then $\mathrm{vec}(A)=\sum_i |i\rangle\otimes\alpha_i$, and $(AA^\dagger)_{ik}=\sum_j A_{ij}\overline{A_{kj}}=\langle\alpha_k,\alpha_i\rangle$. So $A\in U(d)$ if and only if $(\alpha_0,\dots,\alpha_{d-1})$ is an orthonormal basis.
- A unit vector $\psi=\mathrm{vec}(M)$ has reduced state $\rho_A=MM^\dagger$. So $\psi$ is maximally entangled ($\rho_A=I/d$) if and only if $\sqrt d\,M\in U(d)$. The set of maximally entangled rays is therefore $\mathcal M_d=\{[\mathrm{vec}(A)]:A\in U(d)\}$.
- **UBB for $U$** means that there is $A\in U(d)$ with $\mathrm{mat}(U\,\mathrm{vec}(A))\in U(d)$. Equivalently, $\mathcal M_d\cap U^{-1}\mathcal M_d\neq\emptyset$.
- $S$ denotes the swap, $S(x\otimes y)=y\otimes x$, so that $S\,\mathrm{vec}(A)=\mathrm{vec}(A^T)$.
- A **controlled gate** (control on the first party) is $C=\sum_k P_k\otimes V_k$, where the $P_k$ are orthogonal projections on $\mathbb C^d$ with $\sum_kP_k=I$ and $V_k\in U(d)$. Control on the second party means $C=\sum_k V_k\otimes P_k$.

## 1. Reductions

**Lemma 1.** Let $\mathcal G\subset U(d^2)$ be the group generated by the local gates $L\otimes L'$ ($L,L'\in U(d)$) and by $S$. If $U$ has UBB, then so do $gUh$ for all $g,h\in\mathcal G$, and so does $U^{-1}$.

*Proof.* Every $g\in\mathcal G$ maps $\mathrm{vec}(U(d))$ onto itself. Indeed $(L\otimes L')\mathrm{vec}(A)=\mathrm{vec}(LAL'^T)$, $LAL'^T\in U(d)$, and $S\,\mathrm{vec}(A)=\mathrm{vec}(A^T)$, $A^T\in U(d)$. Suppose $\mathrm{vec}(A)$ and $U\mathrm{vec}(A)$ both lie in $\mathrm{vec}(U(d))$. Then $h^{-1}\mathrm{vec}(A)$ lies in $\mathrm{vec}(U(d))$, and its image under $gUh$ is $g\,U\mathrm{vec}(A)$, which also lies in $\mathrm{vec}(U(d))$. For the inverse, $U^{-1}$ maps $U\mathrm{vec}(A)\in\mathrm{vec}(U(d))$ to $\mathrm{vec}(A)$. ∎

**Lemma 2.** Every controlled gate (control on either party) lies in $\mathcal G\,C_0\,\mathcal G$ for some gate of the form $C_0=\sum_{i=0}^{d-1}|i\rangle\langle i|\otimes V_i$ with $V_i\in U(d)$.

*Proof.* Let $C=\sum_kP_k\otimes V_k$. Choose an orthonormal basis $(e_i)$ of $\mathbb C^d$ made of eigenvectors of all $P_k$. This is possible because the $P_k$ are commuting orthogonal projections with sum $I$, so $\mathbb C^d=\bigoplus_k\mathrm{ran}\,P_k$. Each $e_i$ lies in the range of exactly one $P_{k(i)}$. Let $X|i\rangle=e_i$. Then $C=(X\otimes I)\big(\sum_i|i\rangle\langle i|\otimes V_{k(i)}\big)(X^\dagger\otimes I)$. If the control is on the second party, then $\sum_kV_k\otimes P_k=S\big(\sum_kP_k\otimes V_k\big)S$. ∎

**Lemma 3.** Let $C_0=\sum_i|i\rangle\langle i|\otimes V_i$. Then $C_0\,\mathrm{vec}(A)=\mathrm{vec}(B)$, where row $i$ of $B$ is $\beta_i=V_i\alpha_i$. Hence $C_0$ has UBB if and only if there is an orthonormal basis $(\alpha_i)$ of $\mathbb C^d$ such that $(V_i\alpha_i)$ is also an orthonormal basis.

*Proof.* $C_0\sum_{i'}|i'\rangle\otimes\alpha_{i'}=\sum_i|i\rangle\otimes V_i\alpha_i$. Then apply the row criterion of Section 0 to $A$ and to $B$. ∎

The solution set of Lemma 3 is invariant under $\alpha_i\mapsto e^{i\theta_i}\alpha_i$, that is, under $A\mapsto DA$ with $D$ diagonal unitary (and then $B\mapsto DB$). We call the orbits of this action *row-phase orbits*.

## 2. The frame manifold

Let $M=(\mathbb{CP}^{d-1})^d$ with the product of Fubini–Study forms, $\omega=\sum_i\mathrm{pr}_i^*\omega_{FS}$. This is a closed Kähler manifold of real dimension $2n$, where $n=d(d-1)$. Its complex structure $J$ is the product one, and its metric is $g(\cdot,\cdot)=\omega(\cdot,J\cdot)$. We use the following description of the tangent spaces. For a unit vector $a$, identify $T_{[a]}\mathbb{CP}^{d-1}$ with $a^\perp$ through the derivative of $v\mapsto[a+v]$. Then $\omega_{FS}(\xi,\eta)=c\,\mathrm{Im}\langle\xi,\eta\rangle$ for $\xi,\eta\in a^\perp$, with a constant $c>0$ fixed by the normalisation. The value of $c$ plays no role below.

Let
$$F=\{([\alpha_0],\dots,[\alpha_{d-1}])\in M:\ \langle\alpha_i,\alpha_j\rangle=0\ \text{for } i\neq j\}.$$

**Lemma 4.** $F$ is a compact connected embedded submanifold of $M$ of real dimension $n=d(d-1)$. It is diffeomorphic to $U(d)/T^d$, where $T^d$ is the diagonal torus.

*Proof.* $U(d)$ acts smoothly on $M$ by $g\cdot([a_i])_i=([ga_i])_i$. Let $o=([e_0],\dots,[e_{d-1}])$ be the point given by the standard basis. Every orthonormal basis is the column set of a unitary matrix, so the orbit $U(d)\cdot o$ equals $F$. The stabiliser of $o$ is $\{g: ge_i\in\mathbb Ce_i\ \forall i\}=T^d$. An orbit of a smooth action of a compact Lie group is a compact embedded submanifold, diffeomorphic to the quotient of the group by the stabiliser. So $F\cong U(d)/T^d$, which is connected and has dimension $d^2-d$. ∎

**Lemma 5.** $F$ is a Lagrangian submanifold of $(M,\omega)$.

*Proof.* By Lemma 4 the tangent space of $F$ at $x=([\alpha_i])$, with orthonormal representatives $\alpha_i$, is spanned by the infinitesimal action. This is the set of vectors $\xi^X=(P_i^\perp X\alpha_i)_i$ with $X\in\mathfrak u(d)$ (anti-Hermitian) and $P_i^\perp=I-\alpha_i\alpha_i^\dagger$. For $X,Y\in\mathfrak u(d)$,
$$\tfrac1c\,\omega(\xi^X,\xi^Y)=\sum_i\mathrm{Im}\big(\langle X\alpha_i,Y\alpha_i\rangle-\langle X\alpha_i,\alpha_i\rangle\langle\alpha_i,Y\alpha_i\rangle\big).$$
The first terms sum to $\mathrm{Im}\,\mathrm{tr}(X^\dagger Y)=-\mathrm{Im}\,\mathrm{tr}(XY)$, because $(\alpha_i)$ is an orthonormal basis. Now $\overline{\mathrm{tr}(XY)}=\mathrm{tr}((XY)^\dagger)=\mathrm{tr}(Y^\dagger X^\dagger)=\mathrm{tr}(YX)=\mathrm{tr}(XY)$, so this trace is real and its imaginary part vanishes. In the second terms, $\langle\alpha_i,X\alpha_i\rangle=:\mathrm i x_i$ and $\langle\alpha_i,Y\alpha_i\rangle=:\mathrm i y_i$ are purely imaginary, since $X$ and $Y$ are anti-Hermitian. Hence $\langle X\alpha_i,\alpha_i\rangle\langle\alpha_i,Y\alpha_i\rangle=\overline{\mathrm i x_i}\,\mathrm i y_i=x_iy_i\in\mathbb R$. So $\omega$ vanishes on $T_xF$. Since $\dim F=n=\frac12\dim M$, $F$ is Lagrangian. ∎

(Equivalently, $F$ is the level set $\{\sum_iP_{\alpha_i}=I\}$ of the moment map of the diagonal $U(d)$ action at a central value. The direct computation above is all that is used. Claim 1 of `verify.py` checks the identity $\omega(\xi^X,\xi^Y)=0$ exactly in rational arithmetic for $d=2,\dots,6$, and checks that the tangent space has dimension $d(d-1)$. As a negative control it checks that $\omega\neq0$ at a tuple that is not orthogonal.)

**Lemma 6.** $\chi(F)=d!$.

*Proof.* Induction on $d$, with $F_d$ denoting the frame manifold for $\mathbb C^d$. For $d=1$, $F_1$ is a point. The map $F_d\to\mathbb{CP}^{d-1}$, $([\alpha_i])\mapsto[\alpha_0]$, is the projection $U(d)/T^d\to U(d)/(U(1)\times U(d-1))$. This is a smooth fibre bundle, because it comes from the inclusion of closed subgroups $T^d\subset U(1)\times U(d-1)$. Its fibre is $(U(1)\times U(d-1))/T^d\cong U(d-1)/T^{d-1}=F_{d-1}$, the frames of $\alpha_0^\perp$. For a fibre bundle with compact manifold base and fibre, the Euler characteristic is multiplicative. Hence $\chi(F_d)=\chi(\mathbb{CP}^{d-1})\chi(F_{d-1})=d\,\chi(F_{d-1})$, and so $\chi(F_d)=d!$. ∎

## 3. Theorem A

**Theorem A.** Let $d\ge2$ and $V_0,\dots,V_{d-1}\in U(d)$. Then there is an orthonormal basis $(\alpha_i)$ of $\mathbb C^d$ such that $(V_i\alpha_i)$ is an orthonormal basis. Consequently, every $U\in U(d^2)$ of the form $U=g\,C\,h$, with $C$ a controlled gate (control on either party) and $g,h\in\mathcal G$ (local gates and swap), has the UBB property. Every inverse of such a gate also has it.

We use three standard facts of differential topology, for a closed oriented manifold $M$ and a closed oriented submanifold $F$ with $2\dim F=\dim M$.

- (T1) *Homotopy invariance.* For a smooth map $f:F\to M$, the intersection number $I(f,F)$ is defined by perturbing $f$ to be transverse to $F$ and counting the intersection points with signs. It depends only on the homotopy class of $f$. If $f(F)\cap F=\emptyset$, then $I(f,F)=0$.
- (T2) *Self-intersection.* $I(\mathrm{incl},F)=\langle e(\nu_F),[F]\rangle$, the Euler number of the normal bundle. To see this, push $F$ off itself along a section of $\nu_F$ with nondegenerate zeros, using a tubular neighbourhood. The push-off is homotopic to the inclusion and meets $F$ transversally, exactly at the zeros of the section, with signs equal to their indices.
- (T3) *Poincaré–Hopf.* $\langle e(TF),[F]\rangle=\chi(F)$.

*Proof of Theorem A.* $F$ is orientable, since it is diffeomorphic to $U(d)/T^d$, a complex manifold (it is the complete flag manifold). $M$ is oriented by its complex structure.

*Step 1: $I(F,F)=\pm d!$.* Let $v\in T_xF$ with $Jv\in T_xF$. By Lemma 5, $g(v,v)=\omega(v,Jv)=0$, so $v=0$. Hence $T_xF\cap J\,T_xF=0$, and by counting dimensions $T_xM=T_xF\oplus J\,T_xF$. So $J$ induces a real vector bundle isomorphism $TF\to\nu_F$. Let $X$ be a vector field on $F$ with nondegenerate zeros. Then $s=JX$, followed by the projection to $\nu_F$, is a section of $\nu_F$ with the same zeros. Its local indices agree with those of $X$ up to one global sign, which is the sign by which the isomorphism changes the chosen orientations (constant, since $F$ is connected). By (T2) and (T3), $I(F,F)=\pm\chi(F)=\pm d!$ by Lemma 6. This is nonzero.

*Step 2: isotopy.* The diagonal-free action of $U(d)^d$ on $M$, $(g_i)\cdot([a_i])=([g_ia_i])$, is smooth, and $U(d)^d$ is connected. Choose a smooth path $t\mapsto(V_i(t))$ from $(I,\dots,I)$ to $(V_i)$. It gives a smooth homotopy $\phi_t|_F$ from the inclusion to $\phi_1|_F$, where $\phi=\phi_1:([a_i])\mapsto([V_ia_i])$. By (T1), $I(\phi|_F,F)=I(F,F)\ne0$. So $\phi(F)\cap F\neq\emptyset$.

*Step 3: conclusion.* Take $x=([\alpha_i])\in F$ with $\phi(x)\in F$, and unit representatives $\alpha_i$. Then $(\alpha_i)$ is an orthonormal basis, and the unit vectors $V_i\alpha_i$ are pairwise orthogonal, hence an orthonormal basis. The statement about gates follows from Lemmas 1, 2 and 3. ∎

**Remarks.**

1. The argument uses only that $\phi$ is homotopic to the identity through maps of $M$. It does not use Floer theory. It fails for the full problem because $\chi(PU(d))=0$. Indeed $\mathcal M_d\cong PU(d)$ is a Lagrangian with zero self-intersection number. That is why prime-power $d$ needed Floer cohomology in characteristic $p$, and why the non-prime-power case is open.
2. Theorem A is equivalent to the following statement: every controlled gate $\sum_i|i\rangle\langle i|\otimes V_i$ maps some product-diagonal subspace $\mathrm{span}\{|i\rangle\otimes\alpha_i\}$ onto another one, $\mathrm{span}\{|i\rangle\otimes V_i\alpha_i\}$. This links it to Theorem C.
3. The calibration gate of the problem, $U|i,j\rangle=|i,j+i \bmod 6\rangle$, is the controlled gate $\sum_i|i\rangle\langle i|\otimes X^i$. Its Fourier solution is one instance of Theorem A (checked exactly in Claim 2).

## 4. Theorem B (number of solutions)

**Theorem B.** Let $d\ge2$. There is a closed subset $Z\subset U(d)^d$ of Haar measure zero with the following property. For $(V_i)\notin Z$, the solution set $\{A\in U(d):\mathrm{mat}(C_0\mathrm{vec}(A))\in U(d)\}$ of $C_0=\sum_i|i\rangle\langle i|\otimes V_i$ is a finite union of row-phase orbits $\{DA\}$. The number $N$ of these orbits satisfies $N\ge d!$ and $N\equiv d!\pmod 2$.

*Proof.* Let $G=U(d)^d$ and $\Psi:G\times F\to M$, $\Psi(g,x)=g\cdot x$. For fixed $x$, the map $g\mapsto g\cdot x$ is a submersion. Each factor $U(d)$ acts on $\mathbb{CP}^{d-1}$, and at $[a]$ (with $|a|=1$) the infinitesimal action $X\mapsto P^\perp Xa$ is onto $a^\perp$: for $v\perp a$, the anti-Hermitian $X=va^\dagger-av^\dagger$ gives $P^\perp Xa=v$. So $\Psi$ is a submersion, hence transverse to $F$. By the parametric transversality theorem, $\Psi_g=g\cdot(\,\cdot\,)|_F$ is transverse to $F$ for all $g$ outside a set of measure zero. The set of $g$ with $\Psi_g\pitchfork F$ is open, since $F$ is compact and transversality is an open condition. So its complement $Z$ is closed and of measure zero.

For $g=(V_i)\notin Z$, the compact submanifolds $g(F)$ and $F$, of complementary dimension, meet transversally in finitely many points. By (T1) and Step 1 of Theorem A, the signed count of these points is $\pm d!$. So their number $N$ satisfies $N\ge d!$ and $N\equiv d!\pmod2$.

Finally, $x\mapsto g\cdot x$ is a bijection from $F\cap g^{-1}(F)$ onto $g(F)\cap F$. Points of $F\cap g^{-1}F$ are exactly the tuples of lines $([\alpha_i])$ of solutions $A$ (Lemma 3). Two solutions give the same tuple of lines if and only if they differ by $A\mapsto DA$. ∎

Claim 3 of `verify.py` illustrates Theorem B on exact rational gates. It certifies 8 distinct orbits at $d=3$ (at least $3!=6$, and of the parity of 6) and 40 distinct orbits at $d=4$ (at least $4!=24$, and of the parity of 24). These are lower bounds from a search. The search does not claim to have found all orbits.

## 5. Theorem C (gates with a product-diagonal invariant pair)

**Theorem C.** Let $(e_i),(f_i),(e'_i),(f'_i)$ be orthonormal bases of $\mathbb C^d$. Put $\Delta=\mathrm{span}\{e_i\otimes f_i\}$ and $\Delta'=\mathrm{span}\{e'_i\otimes f'_i\}$. If $U\in U(d^2)$ satisfies $U\Delta=\Delta'$, then $U$ has UBB. No condition is placed on $U$ restricted to $\Delta^\perp$.

*Proof.* Let $X|i\rangle=e_i$, $Y|i\rangle=f_i$, $X'|i\rangle=e'_i$ and $Y'|i\rangle=f'_i$. Then $U'=(X'\otimes Y')^\dagger U(X\otimes Y)$ maps $\Delta_0=\mathrm{span}\{|ii\rangle\}$ onto itself. By Lemma 1 it suffices to treat $U'$. Let $W\in U(d)$ be the matrix of $U'|_{\Delta_0}$ in the basis $(|ii\rangle)$. By the theorem of Idel and Wolf (arXiv:1408.5728), $W=D_1XD_2$ with $D_1,D_2$ diagonal unitary and $X$ unitary with all row sums equal to one, so that $X\mathbf 1=\mathbf 1$ for the all-ones vector $\mathbf 1$. Put $z=D_2^{-1}\mathbf 1$. Then all $|z_i|=1$, and $Wz=D_1X\mathbf 1=D_1\mathbf 1$ also has all entries of modulus one. Now $A=\mathrm{diag}(z)\in U(d)$ and $\mathrm{vec}(A)=\sum_iz_i|ii\rangle\in\Delta_0$. Hence $U'\mathrm{vec}(A)=\sum_i(Wz)_i|ii\rangle=\mathrm{vec}(\mathrm{diag}(Wz))$, and $\mathrm{diag}(Wz)\in U(d)$. ∎

The existence of $z$ is the statement that the Clifford torus in $\mathbb{CP}^{d-1}$ meets its image under every unitary, as used by Puchała et al. (arXiv:1506.07709, Sec. II and V) for mutually coherent states.

**Consequences.**

- *Diagonal gates.* A diagonal gate $\sum_{ij}e^{\mathrm i\theta_{ij}}|ij\rangle\langle ij|$ preserves $\Delta_0$. With local dressing (Lemma 1) this recovers Brahmachari et al., arXiv:2210.13307, Sec. III.2.
- *Bell-diagonal gates.* The generalized Bell states $|B_{0b}\rangle=d^{-1/2}\sum_j\zeta^{bj}|jj\rangle$ ($b=0,\dots,d-1$) span $\Delta_0$. A gate diagonal in the Bell basis therefore preserves $\Delta_0$, and Theorem C contains the dressed Bell-diagonal family of SBZ (arXiv:2612.09574, Sec. 6.1).
- *Full operator Schmidt rank.* $U=W\oplus U'$, with $U'$ arbitrary on $\Delta_0^\perp$, can have full operator Schmidt rank $d^2$. Claim 5 finds rank 36 for a random example at $d=6$. Controlled gates have operator Schmidt rank at most $d$.

Claim 4 of `verify.py` certifies, in exact arithmetic, a phase vector $z$ with $Wz$ a phase vector for exact rational $W$ at $d=6$ and $d=10$. These are instances, and the proof above does not depend on them.

## 6. How the certificates are checked (Claims 2, 3, 4)

All gates in the certificates are exactly unitary, $V=N/q$ with $N$ a Gaussian-integer matrix. They come from the Cayley transform, and `verify.py` checks $VV^\dagger=I$ exactly. The approximate solutions are dyadic rationals.

For the controlled system we take as unknowns $x=(\mathrm{Re}A,\mathrm{Im}A)\in\mathbb R^{2d^2}$ and the following $2d^2$ real equations:

- $(AA^\dagger)_{ik}=\delta_{ik}$ for $i\le k$ ($d^2$ real equations),
- $(BB^\dagger)_{ik}=0$ for $i<k$, with $\beta_i=V_i\alpha_i$ ($d^2-d$ real equations),
- one gauge equation per row, $\mathrm{Im}\langle\hat\alpha_i,\alpha_i\rangle=0$ ($d$ equations).

The diagonal entries $(BB^\dagger)_{ii}=|V_i\alpha_i|^2=|\alpha_i|^2$ are then automatic. For the phase system the unknowns are $z\in\mathbb C^d$ and the equations are $|z_j|^2=1$ for all $j$, $|(Wz)_i|^2=1$ for $i\ge1$, and $\mathrm{Im}(\overline{\hat z_0}z_0)=0$. The equation $|(Wz)_0|^2=1$ is then automatic, because $\sum_i|(Wz)_i|^2=\sum_j|z_j|^2$.

All equations are real quadratic: $f_k(x)=c_k+b_k\cdot x+\sum_{l\le m}q^{(k)}_{lm}x_lx_m$. Let $J=Df(\hat x)$ and $C=\max_k\sum|q^{(k)}_{lm}|$, and let $Y$ be any matrix. Consider $T(\delta)=\delta-Yf(\hat x+\delta)$. For $\|\delta\|_\infty\le r$ the derivative satisfies $\|DT(\delta)\|_\infty\le\|I-YJ\|_\infty+2\|Y\|_\infty Cr=:\kappa$. Suppose $\kappa<1$ and $\|Yf(\hat x)\|_\infty+\kappa r\le r$. Then $T$ maps the ball into itself and is a contraction. Also $Y$ is invertible, because $\|I-YJ\|<1$. So $f$ has exactly one zero in the ball. All these norms are computed exactly with integers and fractions. Floating point is used only to choose $Y$. A zero of the controlled system gives $A\in U(d)$ and $B\in U(d)$ exactly.

Two certified solutions lie in different row-phase orbits if some entry of the row projectors $\alpha_i\alpha_i^\dagger$ differs by more than the sum of the two rigorous error bounds. This holds because the row projectors are invariant under $A\mapsto DA$.

## 7. What is new, and what stays open

- *Closest earlier results.* Brahmachari et al. (arXiv:2210.13307, Sec. III.2) prove UBB for dressed diagonal gates in every $d$. Through Cohen–Yu (arXiv:1211.5201) this covers all gates of operator Schmidt rank 2. SBZ (arXiv:2612.09574, Sec. 6.1) cover dressed Bell-diagonal gates. A diagonal gate is the controlled gate with commuting (simultaneously diagonal) $V_i$.
- *New here.* Theorem A removes the commutativity: the $V_i$ are arbitrary. At $d=6$ the undressed controlled family has dimension $216$, and the earlier families are smooth images of manifolds of dimension $5d^2=180$ (Claim 5). So almost every controlled gate lies outside them.
- *Also new.* Theorem B gives the count of at least $d!$ row-phase orbits for generic controlled gates. Theorem C extends both earlier families to the $936$-dimensional family $W\oplus U'$ at $d=6$, which also contains gates of full operator Schmidt rank.
- *Ingredients that are not new.* The Lagrangian property of $U(d)/T$ in a product of projective spaces (it is reviewed by Bykov and Kuzovchikov, arXiv:2503.08646), classical intersection theory, and the Idel–Wolf theorem.
- *Hypotheses.* $d\ge2$, any $d$. The gate must be locally equivalent (up to swap and inverse) to a controlled gate (Theorems A and B), or must map a product-diagonal subspace onto a product-diagonal subspace (Theorem C). Theorem B needs $(V_i)$ outside a closed null set.
- *Open.* UBB for general $U\in U(d^2)$ when $d$ is not a prime power (first case $d=6$). For example, products $C_AC_B$ of a gate controlled by the first party and one controlled by the second are not covered. The symplectic Conjecture 7.2 of SBZ (Hamiltonian diffeomorphisms) is also open. Neither theorem says anything about it, beyond the remark that the argument of Theorem A works for every diffeomorphism of $(\mathbb{CP}^{d-1})^d$ isotopic to the identity.

````

### TOOL RESULT  2026-12-18T04:54:32

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T04:54:39

````
command:
cd /WORK && grep -n ";" out/proof.md | head; grep -n "^[IVX]* \|^[IVX]\+ [A-Z]" dl/arxiv/puc.txt | head -20

description:
Check proof.md for semicolons and list Puchala section headings
````

### TOOL RESULT  2026-12-18T04:54:39

````
8: ×
10: Title:
14: Description:
16: Submit without GitHub
17: Submit in GitHub
19: Why HTML?
35:I Introduction
37:II Certainty relations and mutually coherent states
39:III Further consequences of trivial certainty relation
41:IV mutual coherence for several measurements
53:V mutually entangled states
55:VI Mutually entangling gates
59:VII Concluding remarks
69: License: arXiv.org perpetual non-exclusive license
139:I Introduction
198: $\mathbb{R}P^{3}$ is non-displacable in $\mathbb{C}P^{3}$ 
217:II Certainty relations and mutually coherent states
227: $S^{IU}(|\psi\rangle,U_{k})=S_{k}=-\sum_{i=1}^{N}p_{i}^{(k)}\log p_{i}^{(k)},$ 
232: $p_{i}^{(k)}=|\langle i|U_{k}|\psi\rangle|^{2}$ .
243: $0\leq B_{{\rm min}}\leq\frac{S_{1}+S_{2}}{2}\leq B_{{\rm max}}\leq\log N.$
````

### TOOL CALL Bash  2026-12-18T04:54:43

````
command:
cd /WORK/out && python3 -I - <<'EOF'
p='proof.md'
s=open(p).read()
s=s.replace("*Step 2: isotopy.* The diagonal-free action of $U(d)^d$ on $M$","*Step 2: isotopy.* The factorwise action of $U(d)^d$ on $M$")
s=s.replace("For a fibre bundle with compact manifold base and fibre, the Euler characteristic is multiplicative.","For a fibre bundle with compact manifold fibre over a compact simply connected manifold base, the Euler characteristic is multiplicative (Serre spectral sequence with rational coefficients, or Leray–Hirsch). The base $\\mathbb{CP}^{d-1}$ is simply connected.")
open(p,'w').write(s)
EOF
grep -n "factorwise\|Leray" proof.md; date -u

description:
Fix two phrasings in proof.md
````

### TOOL RESULT  2026-12-18T04:54:43

````
56:*Proof.* Induction on $d$, with $F_d$ denoting the frame manifold for $\mathbb C^d$. For $d=1$, $F_1$ is a point. The map $F_d\to\mathbb{CP}^{d-1}$, $([\alpha_i])\mapsto[\alpha_0]$, is the projection $U(d)/T^d\to U(d)/(U(1)\times U(d-1))$. This is a smooth fibre bundle, because it comes from the inclusion of closed subgroups $T^d\subset U(1)\times U(d-1)$. Its fibre is $(U(1)\times U(d-1))/T^d\cong U(d-1)/T^{d-1}=F_{d-1}$, the frames of $\alpha_0^\perp$. For a fibre bundle with compact manifold fibre over a compact simply connected manifold base, the Euler characteristic is multiplicative (Serre spectral sequence with rational coefficients, or Leray–Hirsch). The base $\mathbb{CP}^{d-1}$ is simply connected. Hence $\chi(F_d)=\chi(\mathbb{CP}^{d-1})\chi(F_{d-1})=d\,\chi(F_{d-1})$, and so $\chi(F_d)=d!$. ∎
72:*Step 2: isotopy.* The factorwise action of $U(d)^d$ on $M$, $(g_i)\cdot([a_i])=([g_ia_i])$, is smooth, and $U(d)^d$ is connected. Choose a smooth path $t\mapsto(V_i(t))$ from $(I,\dots,I)$ to $(V_i)$. It gives a smooth homotopy $\phi_t|_F$ from the inclusion to $\phi_1|_F$, where $\phi=\phi_1:([a_i])\mapsto([V_ia_i])$. By (T1), $I(\phi|_F,F)=I(F,F)\ne0$. So $\phi(F)\cap F\neq\emptyset$.
Fri Dec 18 04:54:43 UTC 2026
````

### TOOL CALL WebSearch  2026-12-18T04:56:06

````
query:
"controlled unitary" bipartite gate maps maximally entangled input to maximally entangled output proof all dimensions UBB conjecture

mode:
standard
````

### TOOL CALL WebSearch  2026-12-18T04:56:06

````
query:
Sawicki Borówka Życzkowski maximally entangled non-displaceable controlled gates flag manifold Euler characteristic

mode:
standard
````

### TOOL RESULT  2026-12-18T04:56:12

````
Web search results for query: ""controlled unitary" bipartite gate maps maximally entangled input to maximally entangled output proof all dimensions UBB conjecture"

Links: [{"title":"Dual unitaries as maximizers of the distance to local product gates","url":"https://arxiv.org/pdf/2210.13307"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2508.00055?context=cs"},{"title":"Nonlocal and controlled unitary operators of Schmidt rank three","url":"https://arxiv.org/pdf/1403.5720"},{"title":"people.engr.tamu.edu","url":"https://people.engr.tamu.edu/andreas-klappenecker/csce640-f16/controlledU.pdf"},{"title":"Intuitionistic Unitary Linear Logic: A Proof-Theoretical Approach to Purely Quantum Higher-Order","url":"https://arxiv.org/pdf/2609.02661"},{"title":"On the Schmidt-rank-three bipartite and multipartite unitary operator","url":"https://arxiv.org/pdf/1407.5464"},{"title":"Entangling and assisted entangling power of bipartite unitary operations","url":"https://arxiv.org/pdf/1604.05788"},{"title":"Introduction to Grassmann Manifolds and Quantum Computation","url":"https://arxiv.org/pdf/quant-ph/0103011"},{"title":"Optimal Realizations of Controlled Unitary Gates","url":"https://arxiv.org/pdf/quant-ph/0207157"},{"title":"Characterization of three-qubit controlled unitary gates of Schmidt rank three","url":"https://arxiv.org/pdf/2606.18612"}]

The search didn't turn up a general proof of the UBB conjecture for all dimensions. The results suggest it remains open for d > 2.

- **Statement and status:** One paper defines UBB ("unitary-times Bell is Bell") as the claim that for any bipartite unitary on two d-dimensional systems, some maximally entangled input is sent to a maximally entangled output. It notes that for d=2 the property is already proven in general. It also says that it remains, to the best of its knowledge, unproven or contradicted for d>2. That paper is from 2022, so newer work may exist that this search missed.
- **Controlled unitaries:** I found no result tying controlled unitaries directly to the UBB property. Related results cover Schmidt rank. One paper proves that any bipartite unitary of Schmidt rank three is a controlled unitary. Another paper's abstract is about whether controlled access helps quantum algorithms, which is a different question. It shows that having access to cU does not help for a large class of quantum problems.

If you need a definitive answer on d > 2, search for the UBB conjecture by its author-given name or check recent arXiv quant-ph listings.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
````

### TOOL RESULT  2026-12-18T04:56:16

````
Web search results for query: "Sawicki Borówka Życzkowski maximally entangled non-displaceable controlled gates flag manifold Euler characteristic"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2212.03903v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2212.03903v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2212.03903"},{"title":"Maximally entangled states are non-displaceable in prime-power local dimensions","url":"https://arxiv.org/pdf/2612.09574"},{"title":"A geometric theory of non-local two-qubit operations","url":"https://arxiv.org/pdf/quant-ph/0209120"},{"title":"Quantifying Entangling Power of Controlled Unitary Gates","url":"https://arxiv.org/pdf/2608.21105"},{"title":"Optimal manipulations with qubits: Universal quantum entanglers","url":"https://arxiv.org/pdf/quant-ph/0006045"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2204.13008"},{"title":"Quantum version of the Euler's problem: a geometric perspective","url":"https://arxiv.org/pdf/2212.03903"},{"title":"Entangling characterization of (SWAP)1/m and Controlled unitary gates","url":"https://arxiv.org/pdf/0808.1649"}]

The search didn't surface a paper that combines all four terms (Sawicki, Borówka, Życzkowski, flag manifold, Euler characteristic). It did turn up related work.

- **Życzkowski's geometric view of Euler's problem (arXiv:2212.03903):** The paper recalls that a non-displaceable manifold forces any two copies to intersect, and uses this to show that three copies of the manifold of maximally entangled 36×36 states intersect, which relates to the quantum Graeco-Latin square of size six. The notion of a non-displaceable manifold embedded in a larger space is recalled. This property implies that any two copies of such a manifold, like two great circles on a sphere, do intersect.
- **Non-displaceability in prime-power dimensions (arXiv:2612.09574):** A recent paper with this title appeared in the results. Its reference list includes Sawicki, Oszmaniec and Kuś on the convexity of the momentum map and Morse index, and Sawicki, Huckleberry and Kuś on the symplectic geometry of entanglement. I could not confirm its content on flag manifolds or Euler characteristics from the snippets.
- **Controlled gates:** A separate arXiv paper (2608.21105) studies the entanglement generated by controlled unitary gates. It states that a maximally entangled output is achievable for some input iff the unitary U is traceless. This is a different line of work from the flag-manifold and Euler-characteristic questions.

For the specific flag-manifold and Euler-characteristic results, a more targeted search (for example, the arXiv listing of the 2612.09574 paper, or author-name searches on arXiv) would be the next step.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
````

### TOOL CALL Bash  2026-12-18T04:56:21

````
command:
cd /WORK && for id in 2212.03903 2608.21105; do curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://arxiv.org/abs/$id -o dl/web/abs_$id.html; grep -o '<meta name="citation_title"[^>]*>\|<meta name="citation_abstract"[^>]*>\|<meta name="citation_date"[^>]*>' dl/web/abs_$id.html; echo; done

description:
Download two arXiv abstract pages and show metadata
````

### TOOL RESULT  2026-12-18T04:56:22

````
<meta name="citation_title" content="Quantum version of the Euler&#39;s problem: a geometric perspective" />
<meta name="citation_date" content="2022/12/07" />
<meta name="citation_abstract" content="The classical combinatorial problem of $36$ officers has no solution, as there are no Graeco-Latin squares of order six. The situation changes if one works in a quantum setup and allows for superpositions of classical objects and admits entangled states. We analyze the recently found solution to the quantum version of the Euler&#39;s problem from a geometric point of view. The notion of a non-displaceable manifold embedded in a larger space is recalled. This property implies that any two copies of such a manifold, like two great circles on a sphere, do intersect. Existence of a quantum Graeco-Latin square of size six, equivalent to a maximally entangled state of four subsystems with d=6 levels each, implies that three copies of the manifold U(36)/U(1) of maximally entangled states of the $36\times 36$ system, embedded in the complex projective space ${C}P^{36\times 36 -1}$, do intersect simultaneously at a certain point." />

<meta name="citation_title" content="Quantifying Entangling Power of Controlled Unitary Gates" />
<meta name="citation_date" content="2026/08/21" />
<meta name="citation_abstract" content="Applying controlled unitary gates to generate entanglement between qubits is a routine task in both quantum communication and computation. The existing tools for predicting how much entanglement a given gate can generate require either simulation of the entangling circuit or averaging over a distribution of inputs for a given controlled unitary gate. Here, we introduce a computable quantity $\zeta$ that not only determines whether a controlled unitary gate generates entanglement, but also quantifies the entanglement for any specific input without requiring the construction of the output state. For two-qubit controlled unitary gates, we establish the physical conditions corresponding to the extremum values of the proposed quantity. Extending the dimension of control and target registers to arbitrary size through a generalized controlled unitary architecture, we derive a universal upper bound on $\zeta$ and identify the conditions for its saturation. Later we establish functional relation between the quantity and other known quantities, such as purity, normalized linear entropy, and von Neumann entropy. Finally, we compare our results with previous research work and show that the quantity proposed in this work achieves the previously known optimal values of entangling power of controlled unitary gates for some specific dimensions of target and control registers." />
````

### TOOL CALL Bash  2026-12-18T04:57:10

````
command:
cd /WORK/out && T=$(date -u +%Y-%m-%dT%H:%M:%SZ) && cat >> log.md <<EOF
- $T Wrote proof.md (Theorems A, B, C with full proofs). Second novelty search (two generic queries): no paper proves UBB for controlled gates. Opened abstracts of arXiv:2212.03903 (quantum Euler problem, three copies of the maximally entangled manifold at 36x36, a different question) and arXiv:2608.21105 (entangling power of controlled gates from product inputs, a different question). Next: test whether the bound d! of Theorem B is attained, using diagonal gates V_i = exp(i eps c_i H) near the identity (expected exactly d! orbits by an implicit-function argument around the eigenframes).
EOF
cat > src/sharp.py <<'EOF'
"""Numerical sanity test (not a proof): count solution orbits for V_i = exp(i eps c_i H), H diagonal.
Usage: python3 -I src/sharp.py d eps starts seed"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import verify as V
from fractions import Fraction as Fr
from search import FloatSys, gauss_newton, haar, A_to_x, x_to_A, orbit_key

d, eps, n, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed)
lam = np.sort(rng.random(d)) * 3
c = np.sort(rng.random(d)) * 3
Vf = [np.diag(np.exp(1j * eps * c[i] * lam)) for i in range(d)]
# build float system directly using exact builder on Fraction approximations of Vf
Vex = [[[(Fr(float(Vf[i][a, b].real)), Fr(float(Vf[i][a, b].imag))) for b in range(d)] for a in range(d)] for i in range(d)]
S = FloatSys(V.controlled_system(Vex), 2 * d * d)
keys = []
perm_like = 0
for s in range(n):
    x, res = gauss_newton(S, A_to_x(haar(d, rng)))
    if res < 1e-12:
        A = x_to_A(x, d)
        k = orbit_key(A)
        if all(np.max(np.abs(k - kk)) > 1e-6 for kk in keys):
            keys.append(k)
            perm_like += int(np.allclose(np.abs(A), np.round(np.abs(A)), atol=1e-8))
print("d", d, "eps", eps, "distinct orbits", len(keys), "monomial", perm_like, "starts", n)
EOF
for e in 0.05 0.3 1.0; do OMP_NUM_THREADS=1 timeout 200 python3 -I src/sharp.py 3 $e 600 5; done; OMP_NUM_THREADS=1 timeout 300 python3 -I src/sharp.py 4 0.05 3000 6

description:
Log progress and test sharpness numerically for small diagonal gates
````

### TOOL RESULT  2026-12-18T04:57:10

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/out/src/sharp.py", line 8, in <module>
    from search import FloatSys, gauss_newton, haar, A_to_x, x_to_A, orbit_key
ModuleNotFoundError: No module named 'search'
Traceback (most recent call last):
  File "/WORK/out/src/sharp.py", line 8, in <module>
    from search import FloatSys, gauss_newton, haar, A_to_x, x_to_A, orbit_key
ModuleNotFoundError: No module named 'search'
Traceback (most recent call last):
  File "/WORK/out/src/sharp.py", line 8, in <module>
    from search import FloatSys, gauss_newton, haar, A_to_x, x_to_A, orbit_key
ModuleNotFoundError: No module named 'search'
Traceback (most recent call last):
  File "/WORK/out/src/sharp.py", line 8, in <module>
    from search import FloatSys, gauss_newton, haar, A_to_x, x_to_A, orbit_key
ModuleNotFoundError: No module named 'search'
````

### TOOL CALL Bash  2026-12-18T04:57:13

````
command:
cd /WORK/out && sed -i 's|^sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))|sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))\nsys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))|' src/sharp.py && for e in 0.05 0.3 1.0; do OMP_NUM_THREADS=1 timeout 200 python3 -I src/sharp.py 3 $e 600 5; done; OMP_NUM_THREADS=1 timeout 300 python3 -I src/sharp.py 4 0.05 3000 6

description:
Fix import path and rerun the sharpness test
````

### TOOL RESULT  2026-12-18T04:57:15

````
d 3 eps 0.05 distinct orbits 6 monomial 6 starts 600
d 3 eps 0.3 distinct orbits 6 monomial 6 starts 600
d 3 eps 1.0 distinct orbits 6 monomial 6 starts 600
d 4 eps 0.05 distinct orbits 24 monomial 24 starts 3000
````

### TOOL CALL Bash  2026-12-18T04:58:23

````
command:
python3 -I - <<'EOF'
p='proof.md'
s=open(p).read()
anchor = "Claim 3 of `verify.py` illustrates Theorem B"
add = r'''**Proposition D (the bound $d!$ is attained).** Let $H=\mathrm{diag}(\lambda_1,\dots,\lambda_d)$ with distinct real $\lambda_k$, and let $c_0,\dots,c_{d-1}$ be distinct reals. Put $V_i(\varepsilon)=\exp(\mathrm i\varepsilon c_iH)$. There is $\varepsilon_0>0$ such that for $0<|\varepsilon|<\varepsilon_0$ the following holds. The solutions for $C_0(\varepsilon)=\sum_i|i\rangle\langle i|\otimes V_i(\varepsilon)$ are exactly the $d!$ row-phase orbits of the permutation matrices (rows $\alpha_i=e_{\sigma(i)}$), and $F$ meets $\phi_\varepsilon^{-1}(F)$ transversally. Hence, for every $d$, the minimum of $N$ over controlled gates with transverse intersection is exactly $d!$.

*Proof.* Put $\delta_{ij}=c_i-c_j\neq0$ for $i\neq j$, and let $E(Y)=\sum_{k\ge0}(\mathrm iY)^k/(k+1)!$, an entire function of a matrix with $E(0)=I$ and $\mathrm i Y E(Y)=e^{\mathrm iY}-I$. For $A\in U(d)$ with rows $\alpha_i$ and $(A,\varepsilon)\in U(d)\times\mathbb R$, define
$$g_{ij}(A,\varepsilon)=\langle\alpha_j,E(\varepsilon\delta_{ij}H)\alpha_i\rangle\qquad(i<j).$$
This is smooth in $(A,\varepsilon)$. Under $A\mapsto DA$ it is multiplied by a phase, so $|g_{ij}|$ is a function on $F\times\mathbb R$. Since $\langle\alpha_j,\alpha_i\rangle=0$,
$$\langle V_j\alpha_j,V_i\alpha_i\rangle=\langle\alpha_j,e^{\mathrm i\varepsilon\delta_{ij}H}\alpha_i\rangle=\mathrm i\varepsilon\delta_{ij}\,g_{ij}(A,\varepsilon).$$
So for $\varepsilon\neq0$ the solutions are exactly the zeros of $g(\cdot,\varepsilon)$ (Lemma 3). The permutation matrices are zeros for every $\varepsilon$, because $V_ie_{\sigma(i)}$ is a multiple of $e_{\sigma(i)}$.

*At $\varepsilon=0$.* $g_{ij}(A,0)=\langle\alpha_j,H\alpha_i\rangle$. If all these vanish for $i\neq j$, then $H\alpha_i=\sum_j\langle\alpha_j,H\alpha_i\rangle\alpha_j=\langle\alpha_i,H\alpha_i\rangle\alpha_i$. So every $\alpha_i$ is an eigenvector of $H$, and since the eigenvalues are distinct, $\alpha_i\in\mathbb C e_{\sigma(i)}$ for a permutation $\sigma$. Hence the zeros of $g(\cdot,0)$ in $F$ are the $d!$ points $x_\sigma$ given by the permutation frames.

*Nondegeneracy at $\varepsilon=0$.* Move the frame by $\alpha_i(t)=e^{tY}\alpha_i$ with $Y\in\mathfrak u(d)$. At $x_\sigma$ (take $\alpha_i=e_{\sigma(i)}$) we get
$$\tfrac{d}{dt}g_{ij}=\langle Y\alpha_j,H\alpha_i\rangle+\langle\alpha_j,HY\alpha_i\rangle=\langle\alpha_j,[H,Y]\alpha_i\rangle=(\lambda_{\sigma(j)}-\lambda_{\sigma(i)})\,Y_{\sigma(j)\sigma(i)}.$$
As $\{i,j\}$ runs over the pairs $i<j$, the unordered pair $\{\sigma(i),\sigma(j)\}$ runs once over all pairs $\{a,b\}$, $a\neq b$. The off-diagonal entry $Y_{ab}$ ($a<b$) is a free complex number, and $Y_{ba}=-\overline{Y_{ab}}$. So $Y\mapsto(dg_{ij}/dt)_{i<j}$ is a real-linear map from $\mathfrak u(d)$ onto $\mathbb C^{d(d-1)/2}$. Its kernel is the set of diagonal $Y$, which are exactly the tangent directions of the row-phase orbit. Restricted to the slice of anti-Hermitian $Y$ with zero diagonal (a chart of $F$ near $x_\sigma$ through $Y\mapsto e^{Y}\cdot x_\sigma$, of real dimension $d(d-1)$), the derivative is a linear isomorphism.

*Implicit function theorem and compactness.* For each $\sigma$ the implicit function theorem, in the slice chart, gives an open neighbourhood $N_\sigma$ of $x_\sigma$ in $F$ and $\varepsilon_\sigma>0$. For $|\varepsilon|<\varepsilon_\sigma$, $g(\cdot,\varepsilon)$ has exactly one zero in $N_\sigma$, and its derivative there is invertible. Since $x_\sigma$ is always a zero, that zero is $x_\sigma$. The set $K=F\setminus\bigcup_\sigma N_\sigma$ is compact, and $m=\min_K\max_{i<j}|g_{ij}(\cdot,0)|>0$. By uniform continuity of $|g_{ij}|$ on $K\times[-1,1]$, there is $\varepsilon'>0$ such that $\max_{i<j}|g_{ij}(\cdot,\varepsilon)|>m/2$ on $K$ for $|\varepsilon|<\varepsilon'$. Take $\varepsilon_0=\min(\varepsilon',\min_\sigma\varepsilon_\sigma)$.

*Transversality.* Near any point of $M$, choose smooth local unit representatives $a_i$. Then $F$ is the zero set of $\Omega=(\langle a_j,a_i\rangle)_{i<j}$, and this zero set is regular. At a frame, the variation $a_i\mapsto a_i+sa_j$ changes only the $(i,j)$ entry, by $s$, so $D\Omega$ is onto. Hence $\phi_\varepsilon^{-1}F$ is the regular zero set of $\Omega\circ\phi_\varepsilon$, and $T(\phi_\varepsilon^{-1}F)=\ker D(\Omega\circ\phi_\varepsilon)$. For a linear surjection $L$, a subspace $S$ satisfies $S+\ker L=$ (whole space) if and only if $L(S)$ is everything. So $F\pitchfork\phi_\varepsilon^{-1}F$ at $x$ if and only if $D(\Omega\circ\phi_\varepsilon)$ restricted to $T_xF$ is onto. On $F$, $\Omega\circ\phi_\varepsilon$ equals $(\mathrm i\varepsilon\delta_{ij}g_{ij})$ up to nonzero smooth phase factors, so this is the invertibility proved above. ∎

'''
s = s.replace(anchor, add + anchor)
s = s.replace("Claim 3 of `verify.py` illustrates Theorem B on exact rational gates. It certifies 8 distinct orbits at $d=3$ (at least $3!=6$, and of the parity of 6) and 40 distinct orbits at $d=4$ (at least $4!=24$, and of the parity of 24). These are lower bounds from a search. The search does not claim to have found all orbits.",
"Claim 3 of `verify.py` illustrates Theorem B on exact rational gates. It certifies 8 distinct orbits at $d=3$ (at least $3!=6$, and of the parity of 6) and 40 distinct orbits at $d=4$ (at least $4!=24$, and of the parity of 24). These are lower bounds from a search, and the search does not claim to have found all orbits. For Proposition D, Claim 3 also certifies that, for an exact rational diagonal controlled gate at $d=3$ and $d=4$, the $d!$ permutation frames are nondegenerate zeros (transverse intersection points). As a numerical sanity check only (`src/sharp.py`, not part of the proof), random-start searches for $V_i=\exp(\mathrm i\varepsilon c_iH)$ found exactly $6$ orbits at $d=3$ for $\varepsilon\in\{0.05,0.3,1\}$ (600 starts) and exactly $24$ at $d=4$ for $\varepsilon=0.05$ (3000 starts), all of them permutation frames.")
s = s.replace("- *Also new.* Theorem B gives the count of at least $d!$ row-phase orbits for generic controlled gates.",
"- *Also new.* Theorem B gives the count of at least $d!$ row-phase orbits for generic controlled gates, and Proposition D shows that $d!$ is attained.")
s = s.replace("- Theorem B is quantitative. For almost every controlled gate the solutions form at least $d!$ distinct orbits of the row-phase torus, and their number has the parity of $d!$.",
"- Theorem B is quantitative. For almost every controlled gate the solutions form at least $d!$ distinct orbits of the row-phase torus, and their number has the parity of $d!$. Proposition D shows that the bound $d!$ is attained.")
open(p,'w').write(s)
EOF
grep -c "Proposition D" proof.md; grep -n ";" proof.md | head

description:
Add Proposition D (sharpness) to proof.md
````

### TOOL RESULT  2026-12-18T04:58:23

````
<stdin>:25: SyntaxWarning: invalid escape sequence '\e'
4
````

### TOOL CALL Bash  2026-12-18T04:58:29

````
command:
grep -c $'\x0b' proof.md; grep -c $'\x07\|\x08\|\x0c' proof.md; sed -i 's/\x0b/\\v/g' proof.md && grep -c $'\x0b' proof.md; grep -n "sharp.py" proof.md | cut -c1-400

description:
Detect and repair vertical-tab characters in proof.md
````

### TOOL RESULT  2026-12-18T04:58:29

````
1
0
0
110:Claim 3 of `verify.py` illustrates Theorem B on exact rational gates. It certifies 8 distinct orbits at $d=3$ (at least $3!=6$, and of the parity of 6) and 40 distinct orbits at $d=4$ (at least $4!=24$, and of the parity of 24). These are lower bounds from a search, and the search does not claim to have found all orbits. For Proposition D, Claim 3 also certifies that, for an exact rational dia
[This command modified 1 file you've previously read: proof.md. Call Read before editing.]
````

### TOOL CALL Bash  2026-12-18T04:58:31

````
command:
sed -n 110p proof.md | cut -c400-1200; grep -n '\\\\' proof.md | head -3

description:
Inspect the repaired line in proof.md
````

### TOOL RESULT  2026-12-18T04:58:31

````
al controlled gate at $d=3$ and $d=4$, the $d!$ permutation frames are nondegenerate zeros (transverse intersection points). As a numerical sanity check only (`src/sharp.py`, not part of the proof), random-start searches for $V_i=\exp(\mathrm i\varepsilon c_iH)$ found exactly $6$ orbits at $d=3$ for $\varepsilon\in\{0.05,0.3,1\}$ (600 starts) and exactly $24$ at $d=4$ for $\varepsilon=0.05$ (3000 starts), all of them permutation frames.
````

### TOOL CALL Bash  2026-12-18T04:58:45

````
command:
python3 -I - <<'EOF'
p='verify.py'
s=open(p).read()
old='''        parts.append("d=%d: %d certified pairwise-distinct orbits (need >= %d)" % (d, len(good), need))
    return ok, "; ".join(parts)
'''
new='''        parts.append("d=%d: %d certified pairwise-distinct orbits (need >= %d)" % (d, len(good), need))
    # Proposition D check: exact rational diagonal gate V_i = diag(z_ik), z = ((m^2-n^2) + 2mn i)/(m^2+n^2),
    # n_ik = c_i * lam_k. Each of the d! permutation frames is an exact zero, and the Newton-Kantorovich
    # test (||I - YJ|| < 1) shows the Jacobian is invertible there, i.e. a transverse intersection point.
    from itertools import permutations
    for d in (3, 4):
        m, c, lam = 50, [1, 2, 3, 5][:d], [1, 2, 4, 7][:d]
        V = []
        for i in range(d):
            Vi = [[CZERO] * d for _ in range(d)]
            for k in range(d):
                n_ = c[i] * lam[k]
                Vi[k][k] = (Fr(m * m - n_ * n_, m * m + n_ * n_), Fr(2 * m * n_, m * m + n_ * n_))
            V.append(Vi)
        if not all(is_exact_unitary(Vi) for Vi in V):
            return False, "diagonal V not unitary"
        base = controlled_system(V)
        cnt = 0
        for sig in permutations(range(d)):
            xhat = [Fr(0)] * (2 * d * d)
            for i in range(d):
                xhat[2 * (i * d + sig[i])] = Fr(1)
            eqs = base + controlled_gauge(d, xhat)
            if any(v != 0 for v in eval_f(eqs, xhat)):
                continue
            good_, r, eta, normM = newton_kantorovich(eqs, xhat)
            cnt += int(good_)
        ok = ok and cnt == math.factorial(d)
        parts.append("diagonal gate d=%d: %d of %d permutation frames are exact nondegenerate zeros" % (
            d, cnt, math.factorial(d)))
    return ok, "; ".join(parts)
'''
assert old in s
s=s.replace(old,new)
open(p,'w').write(s)
EOF
time python3 -I verify.py; echo exit=$?

description:
Add Proposition D nondegeneracy check to claim 3 and rerun
````

### TOOL RESULT  2026-12-18T04:58:48

````
CLAIM 1: PASS  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = [1, 2, 6, 24, 120, 720]; negative control omega != 0: True
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r=3.9e-16; d=5 certified r=4.4e-16; d=6 certified r=1.0e-15; calibration Fourier input exact: True, identity input fails (output rank 3): True
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6); d=4: 40 certified pairwise-distinct orbits (need >= 24); diagonal gate d=3: 6 of 6 permutation frames are exact nondegenerate zeros; diagonal gate d=4: 24 of 24 permutation frames are exact nondegenerate zeros
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative control (W^T with the same z) rejected: True (residual image 3.10e+00)
CLAIM 5: PASS  controlled family dim 216 (tangent rank, smallest sing. value 1.000); W(+)U' family dim 936; earlier families dim <= 180; operator Schmidt rank: controlled 6, W(+)U' 36 (smallest sing. value 0.027); negative control: diagonal family tangent rank 36
ALL PASS

real	0m3.008s
user	0m2.966s
sys	0m0.040s
exit=0
````

### TOOL CALL Bash  2026-12-18T04:58:55

````
command:
python3 -I verify.py > check_output.txt; echo exit=$?; cat check_output.txt | cut -c1-80; T=$(date -u +%Y-%m-%dT%H:%M:%SZ) && cat >> log.md <<EOF
- $T Sharpness test (src/sharp.py, numerical only): V_i = exp(i eps c_i H), H diagonal. d=3, eps in {0.05, 0.3, 1.0}, 600 starts each: exactly 6 orbits, all permutation frames. d=4, eps=0.05, 3000 starts: exactly 24, all permutation frames. Proved Proposition D (exactly d! transverse orbits for small eps, by the implicit function theorem at the eigenframes plus compactness), so the d! bound of Theorem B is attained. Added to proof.md. Added to Claim 3 an exact check that all d! permutation frames are nondegenerate zeros for an exact rational diagonal gate at d=3 and d=4. A Python escape bug put a vertical-tab character into proof.md ("\\v" in a non-raw string). Found and repaired it.
- $T verify.py: all 5 claims PASS in 3.0 s. Saved check_output.txt.
EOF
du -sh certs runs src; date -u

description:
Save check output, log progress and check sizes
````

### TOOL RESULT  2026-12-18T04:58:58

````
exit=0
CLAIM 1: PASS  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6); d=4: 40 ce
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative contr
CLAIM 5: PASS  controlled family dim 216 (tangent rank, smallest sing. value 1.0
ALL PASS
68K	certs
40K	runs
44K	src
Fri Dec 18 04:58:58 UTC 2026
````

### TOOL CALL Read  2026-12-18T04:59:26

````
file_path:
/WORK/out/sources.md
````

### TOOL RESULT  2026-12-18T04:59:26

````
1	# Sources opened during triage of PC-90131
2	
3	All files were saved under `dl/arxiv/` and read as data only.
4	
5	1. A. Sawicki, A. Borówka, K. Życzkowski, "Maximally entangled states are non-displaceable in prime-power local dimensions", arXiv:2612.09574v1 (6 Dec 2026).
6	   URL: https://arxiv.org/abs/2612.09574 and https://arxiv.org/html/2612.09574v1 (read in full).
7	   Taken: Theorem 1.1 (prime powers, Hamiltonian non-displaceability). Theorem 4.2 quotes Evans-Lekili Ex. 7.2.3 and Smith Thm 4.11 as the Floer input. HF vanishes over every field when d is not a prime power. Lemma 6.1 (maximally entangled eigenvector criterion) and Sec. 6.1 (dressed generalized-Bell-diagonal gates, every d). Sec. 6.3 dimension count 5(d^2-1). Conjecture 7.1 and 7.2. Concluding remarks: "The present invariant does not decide the non-prime-power case, where both the UBB conjecture and its stronger symplectic form remain open." They also report numerics for d <= 100 that favour a positive answer (no data given).
8	
9	2. S. Brahmachari, R. N. Rajmohan, S. A. Rather, A. Lakshminarayan, "Dual unitaries as maximizers of the distance to local product gates", arXiv:2210.13307v2, Phys. Rev. A 109, 022610 (2024).
10	   URL: https://arxiv.org/html/2210.13307v2 (Sec. III, IV, V.2, VI read).
11	   Taken: UBB conjecture for d > 2 (Sec. III.1). Quote: "it is surprising that it remains, to the best of our knowledge, unproven (or contradicted) in general for d>2." Sec. III.2 proves UBB for diagonal gates up to local dressing, every d (and for SWAP times diagonal). Sec. IV.1 alternating polar algorithm, used in my numerical check.
12	
13	3. Z. Puchała, Ł. Rudnicki, K. Chabuda, M. Paraniak, K. Życzkowski, "Certainty relations, mutual entanglement and non-displacable manifolds", arXiv:1506.07709v3, Phys. Rev. A 92, 032109 (2015).
14	   URL: https://arxiv.org/html/1506.07709v3 (Sec. V read).
15	   Taken: Proposition 1 (two qubits, via RP^3 non-displaceability). Original conjecture for N >= 3 via non-displaceability of U(N)/U(1) in CP^{N^2-1}.
16	
17	4. J. Smith, "A monotone Lagrangian casebook", arXiv:1905.04005, Algebr. Geom. Topol. 21 (2021).
18	   URL: https://arxiv.org/pdf/1905.04005 (text extracted with scripts/pdftext.py, Sec. 1 and 4.3 read).
19	   Taken: Theorem 4.10: if n is not a prime power, the Amarzaya-Ohnita-Chiang Lagrangian PSU(n) in CP^{n^2-1} is narrow for every coefficient field, relative spin structure and flat line bundle. Theorem 4.11 (dichotomy). History: Iriyeh proved wide in char 2 for n a power of 2, Evans-Lekili Ex. 7.2.3 wide in char p for n a power of p.
20	
21	5. J. D. Evans, Y. Lekili, "Generating the Fukaya categories of Hamiltonian G-manifolds", arXiv:1507.05842, J. Amer. Math. Soc. 32 (2019).
22	   URL: https://arxiv.org/pdf/1507.05842 (text extracted, Sec. 1.3 and Example 7.2.3 located).
23	   Taken: Prop. 1.3.5(c) and Example 7.2.3: PSU(n) in CP^{n^2-1} has nonzero HF and split-generates in characteristic p when n = p^k. So prime-power non-displaceability was available from 2015 (arXiv) and 2019 (journal).
24	
25	6. S. M. Cohen, L. Yu, "All unitaries having operator Schmidt rank 2 are controlled unitaries", arXiv:1211.5201, Phys. Rev. A 87, 022329 (2013).
26	   URL: https://arxiv.org/abs/1211.5201 (abstract).
27	   Taken: every Schmidt-rank-2 unitary is diagonal up to local unitaries, in any dimensions. With source 2 this settles UBB for all Schmidt-rank-2 gates.
28	
29	7. L. Chen, L. Yu, "Nonlocal and controlled unitary operators of Schmidt rank three", arXiv:1403.5720, Phys. Rev. A 89, 062326 (2014).
30	   URL: https://arxiv.org/abs/1403.5720 (abstract).
31	   Taken: Schmidt-rank-3 unitaries are locally equivalent to controlled unitaries when d_A <= 3 (so not useful at d = 6).
32	
33	8. M. Idel, M. M. Wolf, "Sinkhorn normal form for unitary matrices", arXiv:1408.5728, Linear Algebra Appl. 471 (2015) 76-84.
34	   URL: https://arxiv.org/abs/1408.5728 (abstract).
35	   Taken: every unitary is D1 X D2 with X having unit row and
[... 304 more characters cut ...]
````

### TOOL CALL Bash  2026-12-18T04:59:31

````
command:
cd /WORK && grep -o '<meta name="citation_abstract"[^>]*>' dl/arxiv/abs_1211.5201.html

description:
Read Cohen-Yu abstract
````

### TOOL RESULT  2026-12-18T04:59:31

````
<meta name="citation_abstract" content="We prove that every unitary acting on any multipartite system and having operator Schmidt rank equal to 2 can be diagonalized by local unitaries. This then implies that every such multipartite unitary is locally equivalent to a controlled unitary with every party but one controlling a set of unitaries on the last party. We also prove that any bipartite unitary of Schmidt rank 2 is locally equivalent to a controlled unitary where either party can be chosen as the control, and at least one party can control with two terms, which implies that each such unitary can be implemented using local operations and classical communication (LOCC) and a maximally entangled state on two qubits. These results hold regardless of the dimensions of the systems on which the unitary acts." />
````

## ASSISTANT  2026-12-18T04:59:33

Now the sources file, README and result.json.

### TOOL CALL Write  2026-12-18T04:59:50

````
file_path:
/WORK/out/sources.md

content:
# Sources opened for PC-90131

Every file was saved under `dl/arxiv/` (triage) or `dl/web/` (work stage) and read as data only. Nothing downloaded was executed.

1. A. Sawicki, A. Borówka, K. Życzkowski, "Maximally entangled states are non-displaceable in prime-power local dimensions", arXiv:2612.09574v1 (6 Dec 2026).
   URL: https://arxiv.org/abs/2612.09574 and https://arxiv.org/html/2612.09574v1 (read in full).
   Used: Theorem 1.1 (prime powers, all U and Hamiltonian diffeomorphisms). Theorem 4.2 quotes Evans–Lekili Ex. 7.2.3 and Smith Thm 4.11 as the Floer input. HF vanishes over every field when d is not a prime power. Lemma 6.1 (maximally entangled eigenvector criterion, a criterion rather than a class). Sec. 6.1 (dressed generalized-Bell-diagonal gates, every d, and the Bell states $|B_{ab}\rangle$, used to see that the Bell-diagonal family preserves span{|jj>}). Conjecture 7.1 and 7.2. Concluding remarks: "The present invariant does not decide the non-prime-power case, where both the UBB conjecture and its stronger symplectic form remain open." No treatment of controlled gates.

2. S. Brahmachari, R. N. Rajmohan, S. A. Rather, A. Lakshminarayan, "Dual unitaries as maximizers of the distance to local product gates", arXiv:2210.13307v2, Phys. Rev. A 109, 022610 (2024).
   URL: https://arxiv.org/html/2210.13307v2 (Sec. III, IV, V.2, VI and App. C read).
   Used: the UBB conjecture for d > 2 (Sec. III.1), with the quote "it is surprising that it remains, to the best of our knowledge, unproven (or contradicted) in general for d>2". Sec. III.2 proves UBB for diagonal gates up to local dressing, every d (the closest earlier result). App. C studies block-diagonal (controlled) gates only for the distance K_D to local gates. It does not prove UBB for them. Sec. IV.1 alternating polar algorithm (triage numerics).

3. Z. Puchała, Ł. Rudnicki, K. Chabuda, M. Paraniak, K. Życzkowski, "Certainty relations, mutual entanglement and non-displacable manifolds", arXiv:1506.07709v3, Phys. Rev. A 92, 032109 (2015).
   URL: https://arxiv.org/html/1506.07709v3 (Sec. II and V read).
   Used: Sec. II, existence of states coherent with respect to two bases from the non-displaceability of the Clifford torus (an equivalent form of the phase-vector fact used in Theorem C). Sec. V, Proposition 1 (two qubits) and the conjecture for N >= 3 via non-displaceability of U(N)/U(1) in CP^{N^2-1}.

4. J. Smith, "A monotone Lagrangian casebook", arXiv:1905.04005, Algebr. Geom. Topol. 21 (2021).
   URL: https://arxiv.org/pdf/1905.04005 (text extracted, Sec. 1 and 4.3 read).
   Used: Theorem 4.10. If n is not a prime power, the Lagrangian PSU(n) in CP^{n^2-1} is narrow for every coefficient field, relative spin structure and flat line bundle. This is why Floer theory does not reach d = 6.

5. J. D. Evans, Y. Lekili, "Generating the Fukaya categories of Hamiltonian G-manifolds", arXiv:1507.05842, J. Amer. Math. Soc. 32 (2019).
   URL: https://arxiv.org/pdf/1507.05842 (text extracted, Example 7.2.3 located).
   Used: PSU(n) in CP^{n^2-1} is wide in characteristic p when n = p^k (the input behind the prime-power case).

6. S. M. Cohen, L. Yu, "All unitaries having operator Schmidt rank 2 are controlled unitaries", arXiv:1211.5201, Phys. Rev. A 87, 022329 (2013).
   URL: https://arxiv.org/abs/1211.5201 (abstract).
   Used: every unitary of operator Schmidt rank 2 can be diagonalized by local unitaries, in any dimensions. So Schmidt-rank-2 gates were already covered by source 2.

7. L. Chen, L. Yu, "Nonlocal and controlled unitary operators of Schmidt rank three", arXiv:1403.5720, Phys. Rev. A 89, 062326 (2014).
   URL: https://arxiv.org/abs/1403.5720 (abstract).
   Used: Schmidt-rank-3 bipartite unitaries are locally equivalent to controlled unitaries when d_A <= 3. With Theorem A this gives UBB for them (but only for d <= 3 in the symmetric d x d setting, where it was known already).

8. M. Idel, M. M. Wolf, "Sinkhorn normal form for unitary matrices", arXiv:1408.5728, Linear Algebra Appl. 471 (2015) 76-84.
   URL: https://arxiv.org/abs/1408.5728 (abstract).
   Used: every unitary is D1 X D2 with D1, D2 diagonal unitary and X unitary with unit row and column sums. This is the input of Theorem C.

9. D. Bykov, A. Kuzovchikov, "Isotropic embeddings of coadjoint orbits and magnetic geodesic flows", arXiv:2503.08646.
   URL: https://arxiv.org/abs/2503.08646 (abstract).
   Used: the abstract says that isotropic and Lagrangian embeddings of SU(n) coadjoint orbits (flag manifolds) into products of coadjoint orbits are known. So Lemma 5 (the frame manifold is Lagrangian in (CP^{d-1})^d) is a known ingredient. Our proof of it is self-contained.

10. Quantum version of the Euler's problem: a geometric perspective, arXiv:2212.03903 (2022).
    URL: https://arxiv.org/abs/2212.03903 (abstract).
    Used: checked for prior work. It concerns three copies of the maximally entangled manifold of the 36 x 36 system (AME states), not UBB for controlled gates.

11. Quantifying Entangling Power of Controlled Unitary Gates, arXiv:2608.21105 (2026).
    URL: https://arxiv.org/abs/2608.21105 (abstract).
    Used: checked for prior work. It concerns the entanglement that controlled gates create from inputs, not maximally entangled inputs that stay maximally entangled.

Web searches (generic queries, no personal data) on 2026-12-18, four during the work stage plus one final search. None found a proof of UBB for controlled gates, for gates preserving a product-diagonal subspace, or for the non-prime-power case in general.

````

### TOOL RESULT  2026-12-18T04:59:50

````
The file /WORK/out/sources.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T04:59:53

````
command:
for f in dl/web/abs_2212.03903.html dl/web/abs_2608.21105.html dl/arxiv/abs_1408.5728.html; do grep -o '<meta name="citation_author" content="[^"]*"' $f | sed 's/.*content=//' | tr '\n' ' '; echo; done

description:
Extract author lists from downloaded abstract pages
````

### TOOL RESULT  2026-12-18T04:59:53

````
"Zyczkowski, Karol" 
"Haldar, Ankur" "Agrawal, Pankaj" "Deb, Prasenjit" 
"Idel, Martin" "Wolf, Michael M."
````

### TOOL CALL Bash  2026-12-18T04:59:57

````
command:
cd /WORK/out && python3 -I - <<'EOF'
p='sources.md'
s=open(p).read()
s=s.replace('10. Quantum version of the Euler\'s problem: a geometric perspective, arXiv:2212.03903 (2022).','10. K. Życzkowski, "Quantum version of the Euler\'s problem: a geometric perspective", arXiv:2212.03903 (2022).')
s=s.replace('11. Quantifying Entangling Power of Controlled Unitary Gates, arXiv:2608.21105 (2026).','11. A. Haldar, P. Agrawal, P. Deb, "Quantifying Entangling Power of Controlled Unitary Gates", arXiv:2608.21105 (2026).')
open(p,'w').write(s)
EOF
grep -n "^10\|^11" sources.md

description:
Add author names to sources 10 and 11
````

### TOOL RESULT  2026-12-18T04:59:57

````
41:10. K. Życzkowski, "Quantum version of the Euler's problem: a geometric perspective", arXiv:2212.03903 (2022).
45:11. A. Haldar, P. Agrawal, P. Deb, "Quantifying Entangling Power of Controlled Unitary Gates", arXiv:2608.21105 (2026).
````

### TOOL CALL Write  2026-12-18T05:00:19

````
file_path:
/WORK/out/README.md

content:
# PC-90131: UBB for controlled gates in every local dimension (partial result)

**Result.** For every $d\ge2$, including every $d$ that is not a prime power (first case $d=6$), every gate that is locally equivalent to a controlled unitary has a maximally entangled input with a maximally entangled output. This holds with the control on either party, and also after a swap or an inverse. The proof is an intersection-number argument. The orthonormal frames form a Lagrangian copy of the flag manifold in $(\mathbb{CP}^{d-1})^d$, with Euler characteristic $d!\neq0$.

For almost every controlled gate the solutions form at least $d!$ row-phase orbits, a number with the parity of $d!$, and $d!$ is attained. Separately, a short corollary of the Idel–Wolf Sinkhorn form gives UBB for every gate that maps one product-diagonal subspace $\mathrm{span}\{e_i\otimes f_i\}$ onto another. That class contains the dressed diagonal and dressed Bell-diagonal gates, the only families settled before for non-prime-power $d$.

The general question (all $U$, $d$ not a prime power) stays open.

## Claims

1. The set $F$ of orthonormal frames, as tuples of lines in $(\mathbb{CP}^{d-1})^d$, is a Lagrangian submanifold diffeomorphic to $U(d)/T^d$, with $\chi(F)=d!$. (Proof: `proof.md` Lemmas 4–6. Exact rational check of $\omega|_{TF}=0$ and of $\dim TF=d(d-1)$ for $d=2,\dots,6$, with a negative control.)
2. **Theorem A.** For every $d\ge2$ and $V_0,\dots,V_{d-1}\in U(d)$ there is an orthonormal basis $(\alpha_i)$ such that $(V_i\alpha_i)$ is orthonormal. Hence every $U=g\,C\,h$ (with $C$ controlled on either party and $g,h$ products of local gates and swaps), and its inverse, has UBB. (Proof: `proof.md` Sec. 3. Check: exact Newton–Kantorovich certificates for exact rational controlled gates at $d=2,\dots,6$, and the problem's calibration gate checked exactly in $\mathbb Z[\omega]$.)
3. **Theorem B and Proposition D.** Outside a closed Haar-null set of $(V_i)$, the solutions form $N$ row-phase orbits with $N\ge d!$ and $N\equiv d!\pmod 2$. For $V_i=\exp(\mathrm i\varepsilon c_iH)$ with small $\varepsilon$, $N=d!$ exactly, so the bound is attained. (Proof: `proof.md` Sec. 4. Check: 8 pairwise distinct certified orbits at $d=3$ and 40 at $d=4$ for exact rational gates. All $d!$ permutation frames are certified nondegenerate for exact diagonal gates at $d=3,4$.)
4. **Theorem C.** If $U\,\mathrm{span}\{e_i\otimes f_i\}=\mathrm{span}\{e'_i\otimes f'_i\}$ for orthonormal bases, then $U$ has UBB, whatever $U$ does on the complement. (Proof: `proof.md` Sec. 5, from Idel–Wolf. Check: certified phase vectors for exact rational $W$ at $d=6$ and $d=10$, with a negative control.)
5. **Size.** At $d=6$ the undressed controlled family has dimension $216$ and the family $W\oplus U'$ has dimension $936$. The earlier settled families are smooth images of manifolds of dimension $5d^2=180$. Controlled gates have operator Schmidt rank at most $d$, while $W\oplus U'$ reaches full rank $36$. (Check: tangent ranks and Schmidt ranks, numerical with gaps shown.)

## Reproduce

```
cd out
python3 -I verify.py      # about 3 s, prints CLAIM 1..5: PASS, exits 0
```

`verify.py` uses only the standard library and numpy. It reads the certificate files in `certs/` and never reruns a search. Every inequality is checked in exact rational arithmetic, and floating point only proposes the approximate inverse $Y$. The output is saved in `check_output.txt`.

To regenerate the certificates (optional): `python3 -I src/search.py frames 1`, `... one 2`, `... phase 3`, `... many 11 3 400`, `... many 12 4 1500 120`. Then merge `runs/many_d3_seed11.json` and `runs/many_d4_seed12.json` into `certs/controlled_many.json` (a JSON list of the two). `src/sharp.py` is the numerical sanity test for Proposition D (not part of any proof).

## Closest earlier results and what is new

- Brahmachari et al. (arXiv:2210.13307, Sec. III.2) prove UBB for dressed diagonal gates, which are controlled gates with commuting $V_i$. Cohen–Yu (arXiv:1211.5201) put all Schmidt-rank-2 gates into that class. SBZ (arXiv:2612.09574, Sec. 6.1) cover dressed Bell-diagonal gates.
- Theorem A allows arbitrary, non-commuting $V_i$. Theorems B and D add the sharp orbit count.
- Theorem C contains both earlier families and is much larger. It is a direct corollary of Idel–Wolf and is listed as such.
- For prime-power $d$ all gates were already settled (SBZ Theorem 1.1), so the new content concerns non-prime-power $d$ (6, 10, 12, ...). The counts of Theorem B and Proposition D are new for every $d\ge3$.

## What stays open

- UBB for a general $U\in U(d^2)$ when $d$ is not a prime power. The argument of Theorem A cannot reach it, because $\mathcal M_d\cong PU(d)$ has Euler characteristic 0 and its Floer cohomology vanishes (Smith, arXiv:1905.04005, Thm 4.10).
- Products $C_AC_B$ of gates controlled by different parties are not covered.
- The Hamiltonian Conjecture 7.2 of SBZ is not addressed.

````

### TOOL RESULT  2026-12-18T05:00:19

````
File created successfully at: /WORK/out/README.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL WebSearch  2026-12-18T05:00:28

````
query:
every unitaries V_1..V_d orthonormal basis such that V_i a_i also orthonormal basis flag manifold Lagrangian intersection Euler characteristic d!

mode:
standard
````

### TOOL RESULT  2026-12-18T05:00:35

````
Web search results for query: "every unitaries V_1..V_d orthonormal basis such that V_i a_i also orthonormal basis flag manifold Lagrangian intersection Euler characteristic d!"

Links: [{"title":"Schubert calculus on the grassmannian of hermitian lagrangian spaces","url":"https://ar5iv.labs.arxiv.org/html/0708.2669"},{"title":"Schubert calculus and Intersection theory of Flag manifolds","url":"https://arxiv.org/pdf/2110.14989"},{"title":"The Geometry of Fixed Point Varieties on Affine Flag Manifolds","url":"https://arxiv.org/pdf/math/9901097"},{"title":"Many partitions of mass assignments","url":"https://arxiv.org/pdf/2303.01085"},{"title":"Universal subspaces for compact Lie groups","url":"https://arxiv.org/pdf/0802.1915"},{"title":"The intersection of two real flag manifolds in a complex flag manifold, and the canonical form of a compact symmetric triad","url":"https://arxiv.org/pdf/2610.09743"},{"title":"An example of orthogonal triple flag variety of finite type","url":"https://arxiv.org/pdf/1011.6468"},{"title":"Localization formulae in odd K-theory","url":"https://arxiv.org/pdf/0901.2563"},{"title":"Homogeneous Lagrangian submanifolds of positive Euler characteristic","url":"https://arxiv.org/pdf/0812.0162"},{"title":"Haldane limits via Lagrangian embeddings","url":"https://arxiv.org/pdf/1104.1419"}]

The search didn't turn up a source that states this exact result, which concerns unitaries V_1..V_d such that both {V_i a_i} and the original basis are orthonormal, tied to a flag manifold and Lagrangian intersections with Euler characteristic d!. The closest hits are these:

- **Lagrangian embedding of the flag manifold:** A paper on Haldane limits argues that the embedding of a complete flag manifold into a product of projective spaces is Lagrangian. Its flag is built from N mutually orthogonal lines in C^N. It follows that there's an embedding $\mathscr{F}_N \hookrightarrow (\mathbb{C}\mathrm{P}^{N-1})^{\times N}$ . Our statement is as follows: this embedding is Lagrangian. This is probably the nearest match to the Lagrangian side of your question.
- **Euler characteristic of G/T:** A paper on flag manifolds notes that the number of Schubert classes of G/P agrees with the Euler characteristic $\chi(G/P)$. For G = U(d) with maximal torus T, this gives χ = d!, since the Weyl group has order d!. I'm inferring that last step rather than reading it from the source.
- **Intersection of Lagrangians in the Lagrangian Grassmannian:** Nicolaescu's paper on Hermitian Lagrangian spaces uses Morse theory and Schubert calculus to study intersection cycles. Given that the Morse-Floer complex is perfect it is natural to ask if the unstable manifolds WIsuperscriptsubscript𝑊𝐼 define geometric cycles. This is related but does not address the unitary-basis condition.

For the specific unitary-basis formulation, I'd suggest searching for terms like "unitary orthonormal bases intersection of Lagrangians" or "Lagrangian intersection Weyl group d! unitary bases" (for example, in the context of Gromov–Witten or Lagrangian Floer theory for the flag manifold).


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
````

### TOOL CALL Bash  2026-12-18T05:00:40

````
command:
cd /WORK && for id in 0812.0162 1104.1419; do curl -s -A "Mozilla/5.0 (compatible; generic-research-client)" https://arxiv.org/abs/$id -o dl/web/abs_$id.html; grep -o '<meta name="citation_title"[^>]*>\|<meta name="citation_abstract"[^>]*>\|<meta name="citation_author"[^>]*>\|<meta name="citation_date"[^>]*>' dl/web/abs_$id.html; echo; done

description:
Download abstracts of two possibly related arXiv papers
````

### TOOL RESULT  2026-12-18T05:00:41

````
<meta name="citation_title" content="Homogeneous Lagrangian submanifolds of positive Euler characteristic" />
<meta name="citation_author" content="Podestà, Fabio" />
<meta name="citation_date" content="2008/11/30" />
<meta name="citation_abstract" content=" We fully classify all Lagrangian submanifolds of a complex Grassmannian which are an orbit of a compact group of isometries and have positive Euler characteristic." />

<meta name="citation_title" content="Haldane limits via Lagrangian embeddings" />
<meta name="citation_author" content="Bykov, Dmitri" />
<meta name="citation_date" content="2011/04/07" />
<meta name="citation_abstract" content="In the present paper we revisit the so-called Haldane limit, i.e. a particular continuum limit, which leads from a spin chain to a sigma model. We use the coherent state formulation of the path integral to reduce the problem to a semiclassical one, which leads us to the observation that the Haldane limit is closely related to a Lagrangian embedding into the classical phase space of the spin chain. Using this property, we find a spin chain whose limit produces a relativistic sigma model with target space the manifold of complete flags U(N)/U(1)^N. We discuss possible other future applications of Lagrangian/isotropic embeddings in this context." />
````

### TOOL CALL Bash  2026-12-18T05:00:56

````
command:
cd /WORK/out && python3 -I - <<'EOF'
p='sources.md'
s=open(p).read()
add='''
12. D. Bykov, "Haldane limits via Lagrangian embeddings", arXiv:1104.1419 (2011).
    URL: https://arxiv.org/abs/1104.1419 (abstract, and the search-result excerpt stating that the embedding of the complete flag manifold into (CP^{N-1})^N by N mutually orthogonal lines is Lagrangian).
    Used: earlier source of the Lagrangian property in Lemma 5. Our proof of Lemma 5 is self-contained. The paper concerns spin chains and sigma models, not maximally entangled states or Lagrangian intersections.

13. F. Podestà, "Homogeneous Lagrangian submanifolds of positive Euler characteristic", arXiv:0812.0162 (2008).
    URL: https://arxiv.org/abs/0812.0162 (abstract).
    Used: checked for prior work (classification of homogeneous Lagrangians of positive Euler characteristic in complex Grassmannians). It does not treat products of projective spaces or UBB.
'''
s=s.replace("\nWeb searches (generic queries", add + "\nWeb searches (generic queries")
s=s.replace("four during the work stage plus one final search","four during the work stage plus one final search (the final one found sources 12 and 13)")
open(p,'w').write(s)
p='proof.md'
s=open(p).read()
old="- *Ingredients that are not new.* The Lagrangian property of $U(d)/T$ in a product of projective spaces (it is reviewed by Bykov and Kuzovchikov, arXiv:2503.08646), classical intersection theory, and the Idel–Wolf theorem."
new="- *Ingredients that are not new.* The Lagrangian property of $U(d)/T$ in a product of projective spaces (stated by Bykov, arXiv:1104.1419, and reviewed by Bykov and Kuzovchikov, arXiv:2503.08646), classical intersection theory, and the Idel–Wolf theorem. We did not find the application to UBB, or the orbit counts of Theorem B and Proposition D, in the literature we searched."
assert old in s
s=s.replace(old,new)
open(p,'w').write(s)
p='README.md'
s=open(p).read()
old="The counts of Theorem B and Proposition D are new for every $d\\ge3$."
assert old in s
s=s.replace(old,"We did not find the counts of Theorem B and Proposition D in the literature for any $d\\ge3$.")
s=s.replace("- Theorem C contains both earlier families and is much larger. It is a direct corollary of Idel–Wolf and is listed as such.","- Theorem C contains both earlier families and is much larger. It is a direct corollary of Idel–Wolf and is listed as such.\n- Known ingredients: the Lagrangian flag embedding (Bykov, arXiv:1104.1419), classical intersection theory, and Idel–Wolf.")
open(p,'w').write(s)
EOF
T=$(date -u +%Y-%m-%dT%H:%M:%SZ) && cat >> log.md <<EOF
- $T Final prior-work check. related_issues.json and accepted_results.json are empty. Re-read the SBZ, Brahmachari and Puchala texts for controlled or block gates: only Brahmachari App. C (distance K_D, not UBB). Fresh web search (generic query on orthonormal bases mapped by unitaries V_i, flag-manifold Lagrangian, Euler characteristic d!) found Bykov arXiv:1104.1419 (the Lagrangian flag embedding in (CP^{N-1})^N, an ingredient, now cited) and Podesta arXiv:0812.0162 (homogeneous Lagrangians of positive Euler characteristic in Grassmannians, a different setting). Nothing public gives Theorem A, B, D or C. Verdict CANDIDATE (partial result).
EOF
date -u

description:
Cite Bykov 2011 and Podesta, soften novelty wording, log final search
````

### TOOL RESULT  2026-12-18T05:00:56

````
Fri Dec 18 05:00:56 UTC 2026
````

### TOOL CALL Read  2026-12-18T05:01:10

````
file_path:
/WORK/out/proof.md
````

### TOOL RESULT  2026-12-18T05:01:10

````
1	# UBB for controlled gates in every local dimension
2	
3	Problem PC-90131 asks whether every unitary $U$ on $\mathbb C^d\otimes\mathbb C^d$ maps some maximally entangled vector to a maximally entangled vector (the UBB property). The answer is known for prime powers $d$ (Sawicki, Borówka, Życzkowski, arXiv:2612.09574, Theorem 1.1, resting on Evans and Lekili, arXiv:1507.05842, Example 7.2.3, and Smith, arXiv:1905.04005). It is open for every other $d$, the first case being $d=6$. This file does not settle the general question. It proves UBB, for every $d\ge 2$, for two explicit classes of gates.
4	
5	- Theorem A covers all gates that are locally equivalent to a controlled unitary, with the control on either party. The proof is an intersection-number argument on the manifold of orthonormal frames.
6	- Theorem B is quantitative. For almost every controlled gate the solutions form at least $d!$ distinct orbits of the row-phase torus, and their number has the parity of $d!$. Proposition D shows that the bound $d!$ is attained.
7	- Theorem C (a short corollary of the Idel–Wolf Sinkhorn form) covers every gate that maps one product-diagonal subspace $\mathrm{span}\{e_i\otimes f_i\}$ onto another. This class contains the two families that were known before, the dressed diagonal gates and the dressed Bell-diagonal gates.
8	
9	## 0. Conventions
10	
11	- $\langle u,v\rangle=\sum_t \overline{u_t}v_t$ is conjugate-linear in the first slot.
12	- For $A\in\mathbb C^{d\times d}$ put $\mathrm{vec}(A)=\sum_{i,j}A_{ij}|i\rangle|j\rangle$, and let $\mathrm{mat}$ be the inverse map.
13	- $\alpha_i:=\sum_j A_{ij}|j\rangle\in\mathbb C^d$ is row $i$ of $A$, read as a column vector. Then $\mathrm{vec}(A)=\sum_i |i\rangle\otimes\alpha_i$, and $(AA^\dagger)_{ik}=\sum_j A_{ij}\overline{A_{kj}}=\langle\alpha_k,\alpha_i\rangle$. So $A\in U(d)$ if and only if $(\alpha_0,\dots,\alpha_{d-1})$ is an orthonormal basis.
14	- A unit vector $\psi=\mathrm{vec}(M)$ has reduced state $\rho_A=MM^\dagger$. So $\psi$ is maximally entangled ($\rho_A=I/d$) if and only if $\sqrt d\,M\in U(d)$. The set of maximally entangled rays is therefore $\mathcal M_d=\{[\mathrm{vec}(A)]:A\in U(d)\}$.
15	- **UBB for $U$** means that there is $A\in U(d)$ with $\mathrm{mat}(U\,\mathrm{vec}(A))\in U(d)$. Equivalently, $\mathcal M_d\cap U^{-1}\mathcal M_d\neq\emptyset$.
16	- $S$ denotes the swap, $S(x\otimes y)=y\otimes x$, so that $S\,\mathrm{vec}(A)=\mathrm{vec}(A^T)$.
17	- A **controlled gate** (control on the first party) is $C=\sum_k P_k\otimes V_k$, where the $P_k$ are orthogonal projections on $\mathbb C^d$ with $\sum_kP_k=I$ and $V_k\in U(d)$. Control on the second party means $C=\sum_k V_k\otimes P_k$.
18	
19	## 1. Reductions
20	
21	**Lemma 1.** Let $\mathcal G\subset U(d^2)$ be the group generated by the local gates $L\otimes L'$ ($L,L'\in U(d)$) and by $S$. If $U$ has UBB, then so do $gUh$ for all $g,h\in\mathcal G$, and so does $U^{-1}$.
22	
23	*Proof.* Every $g\in\mathcal G$ maps $\mathrm{vec}(U(d))$ onto itself. Indeed $(L\otimes L')\mathrm{vec}(A)=\mathrm{vec}(LAL'^T)$, $LAL'^T\in U(d)$, and $S\,\mathrm{vec}(A)=\mathrm{vec}(A^T)$, $A^T\in U(d)$. Suppose $\mathrm{vec}(A)$ and $U\mathrm{vec}(A)$ both lie in $\mathrm{vec}(U(d))$. Then $h^{-1}\mathrm{vec}(A)$ lies in $\mathrm{vec}(U(d))$, and its image under $gUh$ is $g\,U\mathrm{vec}(A)$, which also lies in $\mathrm{vec}(U(d))$. For the inverse, $U^{-1}$ maps $U\mathrm{vec}(A)\in\mathrm{vec}(U(d))$ to $\mathrm{vec}(A)$. ∎
24	
25	**Lemma 2.** Every controlled gate (control on either party) lies in $\mathcal G\,C_0\,\mathcal G$ for some gate of the form $C_0=\sum_{i=0}^{d-1}|i\rangle\langle i|\otimes V_i$ with $V_i\in U(d)$.
26	
27	*Proof.* Let $C=\sum_kP_k\otimes V_k$. Choose an orthonormal basis $(e_i)$ of $\mathbb C^d$ made of eigenvectors of all $P_k$. This is possible because the $P_k$ are commuting orthogonal projections with sum $I$, so $\mathbb C^d=\bigoplus_k\mathrm{ran}\,P_k$. Each $e_i$ lies in the range of exactly o
[... 22917 more characters cut ...]
````

### TOOL CALL Bash  2026-12-18T05:01:37

````
command:
python3 -I - <<'EOF'
p='proof.md'
s=open(p).read()
old="For a linear surjection $L$, a subspace $S$ satisfies $S+\\ker L=$ (whole space) if and only if $L(S)$ is everything."
assert old in s
s=s.replace(old,"For a linear surjection $L$, a subspace $R$ satisfies $R+\\ker L=$ (whole space) if and only if $L(R)$ is everything.")
open(p,'w').write(s)
EOF
grep -c "subspace \$R\$" proof.md; date -u

description:
Rename clashing subspace symbol in proof.md
````

### TOOL RESULT  2026-12-18T05:01:37

````
0
Fri Dec 18 05:01:37 UTC 2026
````

### TOOL CALL Bash  2026-12-18T05:01:39

````
command:
grep -n "a subspace" proof.md | cut -c1-200

description:
Check the subspace sentence after the edit
````

### TOOL RESULT  2026-12-18T05:01:39

````
108:*Transversality.* Near any point of $M$, choose smooth local unit representatives $a_i$. Then $F$ is the zero set of $\Omega=(\langle a_j,a_i\rangle)_{i<j}$, and this zero set is regular. At a fra
````

### TOOL CALL Bash  2026-12-18T05:01:40

````
command:
grep -o "a subspace .\{60\}" proof.md

description:
Show the subspace phrase text
````

### TOOL RESULT  2026-12-18T05:01:40

````
a subspace $R$ satisfies $R+\ker L=$ (whole space) if and only if $L(R)
````

## ASSISTANT  2026-12-18T05:01:43

The proof review is done. One notation clash is fixed, and I found no gaps in the arguments. Writing result.json now.

### TOOL CALL Bash  2026-12-18T05:02:04

````
command:
python3 -I - <<'EOF'
import json
r = {
 "verdict": "CANDIDATE",
 "claim": "partial result",
 "title_result": "UBB holds for every locally controlled gate in every dimension d, with at least d! solution orbits (sharp)",
 "open_part": "Conjecture 7.1 of arXiv:2612.09574 (UBB) for d that is not a prime power, first case d = 6. This settles it, in every d, for all gates locally equivalent to a controlled unitary and for all gates that map one product-diagonal subspace onto another.",
 "builds_on": "None",
 "result": "For every d >= 2 and any unitaries $V_0,\\dots,V_{d-1}$ on $\\mathbb{C}^d$ there is an orthonormal basis $(\\alpha_i)$ such that $(V_i\\alpha_i)$ is again orthonormal. Hence every gate locally equivalent to a controlled unitary (control on either party, also after a swap or an inverse) maps some maximally entangled input to a maximally entangled output, including d = 6, 10, 12 and every other non-prime-power d. The proof is classical intersection theory: the orthonormal frames form a Lagrangian flag manifold in $(\\mathbb{CP}^{d-1})^d$ with Euler characteristic d!, so it cannot be displaced by any product of unitaries. For Haar-almost every controlled gate the solutions form at least d! orbits of the row-phase torus, their number has the parity of d!, and d! is attained for small diagonal gates. Separately, by the Idel-Wolf Sinkhorn form, every gate mapping one product-diagonal subspace span$\\{e_i\\otimes f_i\\}$ onto another has the property. This contains the earlier dressed diagonal and dressed Bell-diagonal families and gates of full operator Schmidt rank. At d = 6 the new families have dimensions 216 (controlled) and 936, while the earlier families have dimension at most 180. The general case (all U, d not a prime power) stays open.",
 "checker_note": "Theorems A, B, C and Proposition D are proved in proof.md. verify.py (standard library and numpy, about 3 s) checks the Lagrangian identity exactly. It certifies exact solutions of exact rational controlled gates for d = 2 to 6 (and 8 and 40 distinct orbits at d = 3 and 4), and phase vectors at d = 6 and 10, by exact-rational Newton-Kantorovich bounds without rerunning any search. Negative controls are included.",
 "sources": [
  "A. Sawicki, A. Borowka, K. Zyczkowski, Maximally entangled states are non-displaceable in prime-power local dimensions, arXiv:2612.09574, https://arxiv.org/abs/2612.09574, prime-power theorem, Lemma 6.1, Bell-diagonal family (Sec. 6.1), Conjecture 7.1 and the statement that the non-prime-power case is open",
  "S. Brahmachari, R. N. Rajmohan, S. A. Rather, A. Lakshminarayan, Dual unitaries as maximizers of the distance to local product gates, arXiv:2210.13307, https://arxiv.org/abs/2210.13307, UBB for dressed diagonal gates (Sec. III.2, closest earlier result), open status for d > 2, App. C on block-diagonal gates (distance only)",
  "Z. Puchala, L. Rudnicki, K. Chabuda, M. Paraniak, K. Zyczkowski, Certainty relations, mutual entanglement and non-displacable manifolds, arXiv:1506.07709, https://arxiv.org/abs/1506.07709, two-qubit case, original conjecture, Clifford-torus argument for mutually coherent states",
  "J. Smith, A monotone Lagrangian casebook, arXiv:1905.04005, https://arxiv.org/abs/1905.04005, Thm 4.10 (Floer cohomology of PSU(n) vanishes for n not a prime power)",
  "J. D. Evans, Y. Lekili, Generating the Fukaya categories of Hamiltonian G-manifolds, arXiv:1507.05842, https://arxiv.org/abs/1507.05842, Example 7.2.3 (prime-power input)",
  "M. Idel, M. M. Wolf, Sinkhorn normal form for unitary matrices, arXiv:1408.5728, https://arxiv.org/abs/1408.5728, every unitary is D1 X D2 with unit row sums (input of Theorem C)",
  "S. M. Cohen, L. Yu, All unitaries having operator Schmidt rank 2 are controlled unitaries, arXiv:1211.5201, https://arxiv.org/abs/1211.5201, Schmidt-rank-2 gates are locally diagonal",
  "L. Chen, L. Yu, Nonlocal and controlled unitary operators of Schmidt rank three, arXiv:1403.5720, https://arxiv.org/abs/1403.5720, Schmidt-rank-3 gates are controlled when d_A <= 3",
  "D. Bykov, Haldane limits via Lagrangian embeddings, arXiv:1104.1419, https://arxiv.org/abs/1104.1419, the flag-manifold embedding in (CP^{N-1})^N is Lagrangian (known ingredient)",
  "D. Bykov, A. Kuzovchikov, Isotropic embeddings of coadjoint orbits and magnetic geodesic flows, arXiv:2503.08646, https://arxiv.org/abs/2503.08646, review of Lagrangian embeddings of SU(n) flag manifolds",
  "F. Podesta, Homogeneous Lagrangian submanifolds of positive Euler characteristic, arXiv:0812.0162, https://arxiv.org/abs/0812.0162, checked for prior work (different setting)",
  "K. Zyczkowski, Quantum version of the Euler's problem: a geometric perspective, arXiv:2212.03903, https://arxiv.org/abs/2212.03903, checked for prior work (different question)",
  "A. Haldar, P. Agrawal, P. Deb, Quantifying Entangling Power of Controlled Unitary Gates, arXiv:2608.21105, https://arxiv.org/abs/2608.21105, checked for prior work (different question)"
 ],
 "software": "Python 3.12.9, numpy 2.3.4 (verify.py uses only the standard library fractions module and numpy)",
 "notes": [
  "Method: a controlled gate acts row by row on A, so UBB reduces to a Lagrangian intersection of the flag manifold U(d)/T in (CP^{d-1})^d, whose self-intersection number is +-chi = +-d!, nonzero. No Floer theory is needed.",
  "Hypotheses: any d >= 2. The gate is locally equivalent (up to swap and inverse) to a controlled unitary (Theorems A, B), or maps span{e_i (x) f_i} onto span{e'_i (x) f'_i} (Theorem C). The count needs the V_i outside a closed Haar-null set.",
  "Open: UBB for general U when d is not a prime power (first d = 6), for example products of gates controlled by different parties, and the Hamiltonian Conjecture 7.2 of arXiv:2612.09574.",
  "Closest earlier result: Brahmachari et al. arXiv:2210.13307 Sec. III.2 (dressed diagonal gates, i.e. controlled gates with commuting V_i) and SBZ Sec. 6.1 (dressed Bell-diagonal gates). New: arbitrary non-commuting V_i, the sharp count of d! orbits, and the larger Theorem C family (dimension 936 against at most 180 at d = 6).",
  "Known ingredients: the Lagrangian flag embedding (Bykov arXiv:1104.1419), classical intersection theory, and the Idel-Wolf theorem (Theorem C is a direct corollary of it).",
  "For prime-power d all gates were already settled by arXiv:2612.09574, so Theorems A and C add new cases only for non-prime-power d."
 ],
 "hold_reason": ""
}
assert len(r["title_result"]) <= 110, len(r["title_result"])
assert ";" not in json.dumps(r)
json.dump(r, open("result.json", "w"), indent=1, ensure_ascii=False)
print(len(r["title_result"]))
EOF
python3 -I -c "import json;d=json.load(open('result.json'));print(sorted(d.keys()))"

description:
Write and validate result.json
````

### TOOL RESULT  2026-12-18T05:02:04

````
106
['builds_on', 'checker_note', 'claim', 'hold_reason', 'notes', 'open_part', 'result', 'software', 'sources', 'title_result', 'verdict']
````

### TOOL CALL Bash  2026-12-18T05:02:09

````
command:
grep -n ";" README.md proof.md sources.md log.md result.json | head; echo "---"; ls -la; du -sh .

description:
Check prose files for semicolons and list deliverables
````

### TOOL RESULT  2026-12-18T05:02:09

````
---
total 120
drwxrwxr-x 7 user user  4096 Dec 18 05:02 .
drwxrwxr-x 6 user user  4096 Dec 18 04:36 ..
-rw-rw-r-- 1 user user  5129 Dec 18 05:00 README.md
drwxrwxr-x 2 user user  4096 Dec 18 04:57 __pycache__
drwxrwxr-x 2 user user  4096 Dec 18 04:48 certs
-rw-rw-r-- 1 user user  1069 Dec 18 04:58 check_output.txt
-rw-rw-r-- 1 user user  8665 Dec 18 05:00 log.md
drwxrwxr-x 2 user user  4096 Dec 18 04:30 num
-rw-rw-r-- 1 user user 26455 Dec 18 05:01 proof.md
-rw-rw-r-- 1 user user  6429 Dec 18 05:02 result.json
drwxrwxr-x 2 user user  4096 Dec 18 04:48 runs
-rw-rw-r-- 1 user user  6519 Dec 18 05:00 sources.md
drwxrwxr-x 3 user user  4096 Dec 18 04:57 src
-rw-rw-r-- 1 user user 23357 Dec 18 04:58 verify.py
308K	.
````

### TOOL CALL Bash  2026-12-18T05:02:35

````
command:
rm -rf __pycache__ src/__pycache__ && python3 -I verify.py > check_output.txt; echo exit=$?; rm -rf __pycache__ src/__pycache__; T=$(date -u +%Y-%m-%dT%H:%M:%SZ) && cat >> log.md <<EOF
- $T Proofread proof.md in full (fixed a clash of the symbol S between the swap and a subspace). Wrote README.md, sources.md (13 sources, all opened), result.json (verdict CANDIDATE, partial result, title 106 characters). Checked that no prose file contains a semicolon. Reran verify.py: all 5 claims PASS, exit 0, check_output.txt refreshed. Removed __pycache__ folders created by the imports. Stopped well before the 70-minute mark. The main target (all U, d not a prime power) stays open.
EOF
cat check_output.txt; ls -R . | head -40

description:
Final verify run, cleanup, log and listing
````

### TOOL RESULT  2026-12-18T05:02:38

````
exit=0
CLAIM 1: PASS  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = [1, 2, 6, 24, 120, 720]; negative control omega != 0: True
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r=3.9e-16; d=5 certified r=4.4e-16; d=6 certified r=1.0e-15; calibration Fourier input exact: True, identity input fails (output rank 3): True
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6); d=4: 40 certified pairwise-distinct orbits (need >= 24); diagonal gate d=3: 6 of 6 permutation frames are exact nondegenerate zeros; diagonal gate d=4: 24 of 24 permutation frames are exact nondegenerate zeros
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative control (W^T with the same z) rejected: True (residual image 3.10e+00)
CLAIM 5: PASS  controlled family dim 216 (tangent rank, smallest sing. value 1.000); W(+)U' family dim 936; earlier families dim <= 180; operator Schmidt rank: controlled 6, W(+)U' 36 (smallest sing. value 0.027); negative control: diagonal family tangent rank 36
ALL PASS
.:
README.md
certs
check_output.txt
log.md
num
proof.md
result.json
runs
sources.md
src
verify.py

./certs:
controlled_many.json
controlled_one.json
frames.json
phase.json

./num:
ctrl6.txt
haar6.txt

./runs:
many_d3_seed11.json
many_d4_seed12.json

./src:
search.py
sharp.py
````

## ASSISTANT  2026-12-18T05:02:47

I did not settle the general question. Whether every gate keeps some maximally entangled state when d is not a prime power (first case d = 6) is still open. What I did prove is a partial result that holds in every dimension, including d = 6, 10 and 12. All files are in `out/`.

**What is proved**
- **Theorem A:** for any unitaries V_0,…,V_{d−1} there is an orthonormal basis (α_i) such that (V_iα_i) is also orthonormal. So every gate that is a controlled unitary after local gates, a swap or an inverse (control on either party) sends some maximally entangled input to a maximally entangled output. The proof uses ordinary intersection theory and no Floer theory. The orthonormal frames form a Lagrangian copy of the flag manifold inside (CP^{d−1})^d, whose Euler characteristic is d!, which is not zero.
- **Theorem B and Proposition D:** for almost every controlled gate, the solutions fall into at least d! families (one family is a solution with every row's phase varied). Their number has the same parity as d!, and exactly d! occurs for small diagonal gates, so the bound cannot be improved.
- **Theorem C:** any gate that maps one subspace span{e_i⊗f_i} onto another has the property, whatever it does elsewhere. This is a short corollary of the Idel–Wolf factorisation of unitary matrices. It contains both families settled before (dressed diagonal and dressed Bell-diagonal gates).
- **Size:** at d = 6 the controlled family has dimension 216 and the Theorem C family has dimension 936. The earlier families have dimension at most 180, so the new classes are not contained in them.

**Checks:** `python3 -I verify.py` runs in about 3 seconds and prints PASS for all 5 claims. It checks stored approximate solutions in exact rational arithmetic and does not rerun any search. This covers exact controlled gates for d = 2 to 6, 8 distinct solution families at d = 3 and 40 at d = 4, and the problem's own d = 6 example. It also includes negative controls that must fail and do.

**Prior work:** I found nothing that proves this for controlled gates. The closest earlier result is Brahmachari et al. (diagonal gates, which are controlled gates whose V_i commute). Some ingredients are known, and I cite them: Bykov (2011) already states that the flag manifold sits there as a Lagrangian, and Theorem C rests on the Idel–Wolf theorem.

**Not covered:**
- Gates that are a product of one gate controlled by each party.
- General gates at d = 6.
- The stronger Hamiltonian version of the conjecture.

`proof.md` has the full proofs.

DONE CANDIDATE

## USER  2026-12-18T05:14:37

A reviewer read out/ for PC-90131 and listed problems in review.md. Fix every problem listed there, rerun the checker, and update all deliverables, including result.json and log.md. Finish with DONE CANDIDATE or DONE HOLD.

### TOOL CALL Bash  2026-12-18T05:14:39

````
command:
date -u && ls -la . out && find . -name "review.md" && cat $(find . -name "review.md" | head -1)

description:
Locate and read review.md
````

### TOOL RESULT  2026-12-18T05:14:40

````
Fri Dec 18 05:14:40 UTC 2026
.:
total 76
drwxrwxr-x  6 user user 4096 Dec 18 05:14 .
drwxrwxr-x 21 user user 4096 Dec 18 05:10 ..
-rw-rw-r--  1 user user 5594 Dec 18 05:14 CLAUDE.md
drwxrwxr-x  4 user user 4096 Dec 18 04:40 dl
drwxrwxr-x  2 user user 4096 Dec 18 04:23 input
drwxrwxr-x  6 user user 4096 Dec 18 05:02 out
-rw-rw-r--  1 user user 8445 Dec 18 04:36 plan.md
-rw-rw-r--  1 user user 9831 Dec 18 05:14 review.md
-rw-rw-r--  1 user user    0 Dec 18 05:14 run_revise.err
-rw-rw-r--  1 user user    0 Dec 18 05:14 run_revise.json
-rw-rw-r--  1 user user    0 Dec 18 04:24 run_triage.err
-rw-rw-r--  1 user user 5422 Dec 18 04:36 run_triage.json
-rw-rw-r--  1 user user    0 Dec 18 04:36 run_worker.err
-rw-rw-r--  1 user user 4973 Dec 18 05:02 run_worker.json
drwxrwxr-x  2 user user 4096 Dec 18 04:30 scripts
-rw-rw-r--  1 user user 1821 Dec 18 05:14 state.json

out:
total 116
drwxrwxr-x 6 user user  4096 Dec 18 05:02 .
drwxrwxr-x 6 user user  4096 Dec 18 05:14 ..
-rw-rw-r-- 1 user user  5129 Dec 18 05:00 README.md
drwxrwxr-x 2 user user  4096 Dec 18 04:48 certs
-rw-rw-r-- 1 user user  1069 Dec 18 05:02 check_output.txt
-rw-rw-r-- 1 user user  9175 Dec 18 05:02 log.md
drwxrwxr-x 2 user user  4096 Dec 18 04:30 num
-rw-rw-r-- 1 user user 26455 Dec 18 05:01 proof.md
-rw-rw-r-- 1 user user  6429 Dec 18 05:02 result.json
drwxrwxr-x 2 user user  4096 Dec 18 04:48 runs
-rw-rw-r-- 1 user user  6519 Dec 18 05:00 sources.md
drwxrwxr-x 2 user user  4096 Dec 18 05:02 src
-rw-rw-r-- 1 user user 23357 Dec 18 04:58 verify.py
./review.md
VERDICT: CANDIDATE
CLAIM_TYPE_OK: yes (partial result)
CLOSEST_PRIOR: Brahmachari et al., arXiv:2210.13307v2, Sec. III.2 (UBB for locally dressed diagonal gates, i.e. controlled gates with commuting V_i, every d), with SBZ arXiv:2612.09574v1 Sec. 6.1 (dressed generalized-Bell-diagonal gates, every d)

# Referee report, PC-90131

## Summary

The submission proves UBB for every d (so also for d = 6, 10, 12, ...) for two classes of gates.

- Theorem A covers all gates locally equivalent to a controlled unitary sum_i |i><i| (x) V_i with arbitrary V_i.
- Theorem B and Proposition D add a sharp orbit count of d! for generic gates.
- Theorem C covers all gates that map one product-diagonal subspace onto another (a corollary of Idel–Wolf).

The general question (all U, d not a prime power) stays open, and the submission says so. I found no fatal problem. The checker passes when I run it. I found no earlier public proof of these classes. There are several minor problems, listed below, which should be fixed before release.

## 1. Statement and claim type

- Model, quantity and conventions match `input/problem.json`: vec(A) = sum A_ij |i>|j>, the reduced state on the first factor, and A in U(d) mapped to B in U(d). Lemma 3 uses rows of A, which matches this vec convention. I checked it with my own code through the full 36 x 36 gate (`ref/indep.py`, task `solve`).
- Claim type "partial result" is correct. The result covers special classes of gates, not all U, and does not settle any single non-prime-power d.

## 2. Proof (line-by-line reading and my own tests)

- Lemma 1 (local gates, swap, inverse) is correct.
- Lemma 2 (reduction of controlled gates to the standard form) is correct.
- Lemma 3 (row criterion) is correct.
- Lemma 4 (F = U(d)/T^d) is correct.
- Lemma 5 (F is Lagrangian) is correct. Own test with random frames and random anti-Hermitian X, Y for d = 2..7: |omega| at most 4.4e-16. A non-orthogonal tuple gives |omega| of at least 2.1e-2. The tangent rank is exactly d(d-1) for d = 2..7, with a gap of about 1 against 1e-15.
- Lemma 6 (chi = d!) is correct. Multiplicativity of chi for this bundle is standard, and chi(U(d)/T) = |S_d| is classical.
- Theorem A is correct. It is the standard argument that a closed Lagrangian with nonzero Euler characteristic has self-intersection number ±chi, so every ma
[... 7473 more characters cut ...]
````

### TOOL CALL Grep  2026-12-18T05:15:28

````
pattern:
g_\{ij\}|E\(|Proposition D

path:
/WORK/out/proof.md

output_mode:
content
````

### TOOL RESULT  2026-12-18T05:15:28

````
6:- Theorem B is quantitative. For almost every controlled gate the solutions form at least $d!$ distinct orbits of the row-phase torus, and their number has the parity of $d!$. Proposition D shows that the bound $d!$ is attained.
92:[Omitted long matching line]
94:*Proof.* Put $\delta_{ij}=c_i-c_j\neq0$ for $i\neq j$, and let $E(Y)=\sum_{k\ge0}(\mathrm iY)^k/(k+1)!$, an entire function of a matrix with $E(0)=I$ and $\mathrm i Y E(Y)=e^{\mathrm iY}-I$. For $A\in U(d)$ with rows $\alpha_i$ and $(A,\varepsilon)\in U(d)\times\mathbb R$, define
95:$$g_{ij}(A,\varepsilon)=\langle\alpha_j,E(\varepsilon\delta_{ij}H)\alpha_i\rangle\qquad(i<j).$$
96:This is smooth in $(A,\varepsilon)$. Under $A\mapsto DA$ it is multiplied by a phase, so $|g_{ij}|$ is a function on $F\times\mathbb R$. Since $\langle\alpha_j,\alpha_i\rangle=0$,
97:$$\langle V_j\alpha_j,V_i\alpha_i\rangle=\langle\alpha_j,e^{\mathrm i\varepsilon\delta_{ij}H}\alpha_i\rangle=\mathrm i\varepsilon\delta_{ij}\,g_{ij}(A,\varepsilon).$$
100:*At $\varepsilon=0$.* $g_{ij}(A,0)=\langle\alpha_j,H\alpha_i\rangle$. If all these vanish for $i\neq j$, then $H\alpha_i=\sum_j\langle\alpha_j,H\alpha_i\rangle\alpha_j=\langle\alpha_i,H\alpha_i\rangle\alpha_i$. So every $\alpha_i$ is an eigenvector of $H$, and since the eigenvalues are distinct, $\alpha_i\in\mathbb C e_{\sigma(i)}$ for a permutation $\sigma$. Hence the zeros of $g(\cdot,0)$ in $F$ are the $d!$ points $x_\sigma$ given by the permutation frames.
103:$$\tfrac{d}{dt}g_{ij}=\langle Y\alpha_j,H\alpha_i\rangle+\langle\alpha_j,HY\alpha_i\rangle=\langle\alpha_j,[H,Y]\alpha_i\rangle=(\lambda_{\sigma(j)}-\lambda_{\sigma(i)})\,Y_{\sigma(j)\sigma(i)}.$$
104:[Omitted long matching line]
106:[Omitted long matching line]
108:[Omitted long matching line]
110:[Omitted long matching line]
148:- *Also new.* Theorem B gives the count of at least $d!$ row-phase orbits for generic controlled gates, and Proposition D shows that $d!$ is attained. Theorem C extends both earlier families to the $936$-dimensional family $W\oplus U'$ at $d=6$, which also contains gates of full operator Schmidt rank.
149:- *Ingredients that are not new.* The Lagrangian property of $U(d)/T$ in a product of projective spaces (stated by Bykov, arXiv:1104.1419, and reviewed by Bykov and Kuzovchikov, arXiv:2503.08646), classical intersection theory, and the Idel–Wolf theorem. We did not find the application to UBB, or the orbit counts of Theorem B and Proposition D, in the literature we searched.
````

### TOOL CALL Read  2026-12-18T05:15:32

````
file_path:
/WORK/out/proof.md
````

### TOOL RESULT  2026-12-18T05:15:32

````
1	# UBB for controlled gates in every local dimension
2	
3	Problem PC-90131 asks whether every unitary $U$ on $\mathbb C^d\otimes\mathbb C^d$ maps some maximally entangled vector to a maximally entangled vector (the UBB property). The answer is known for prime powers $d$ (Sawicki, Borówka, Życzkowski, arXiv:2612.09574, Theorem 1.1, resting on Evans and Lekili, arXiv:1507.05842, Example 7.2.3, and Smith, arXiv:1905.04005). It is open for every other $d$, the first case being $d=6$. This file does not settle the general question. It proves UBB, for every $d\ge 2$, for two explicit classes of gates.
4	
5	- Theorem A covers all gates that are locally equivalent to a controlled unitary, with the control on either party. The proof is an intersection-number argument on the manifold of orthonormal frames.
6	- Theorem B is quantitative. For almost every controlled gate the solutions form at least $d!$ distinct orbits of the row-phase torus, and their number has the parity of $d!$. Proposition D shows that the bound $d!$ is attained.
7	- Theorem C (a short corollary of the Idel–Wolf Sinkhorn form) covers every gate that maps one product-diagonal subspace $\mathrm{span}\{e_i\otimes f_i\}$ onto another. This class contains the two families that were known before, the dressed diagonal gates and the dressed Bell-diagonal gates.
8	
9	## 0. Conventions
10	
11	- $\langle u,v\rangle=\sum_t \overline{u_t}v_t$ is conjugate-linear in the first slot.
12	- For $A\in\mathbb C^{d\times d}$ put $\mathrm{vec}(A)=\sum_{i,j}A_{ij}|i\rangle|j\rangle$, and let $\mathrm{mat}$ be the inverse map.
13	- $\alpha_i:=\sum_j A_{ij}|j\rangle\in\mathbb C^d$ is row $i$ of $A$, read as a column vector. Then $\mathrm{vec}(A)=\sum_i |i\rangle\otimes\alpha_i$, and $(AA^\dagger)_{ik}=\sum_j A_{ij}\overline{A_{kj}}=\langle\alpha_k,\alpha_i\rangle$. So $A\in U(d)$ if and only if $(\alpha_0,\dots,\alpha_{d-1})$ is an orthonormal basis.
14	- A unit vector $\psi=\mathrm{vec}(M)$ has reduced state $\rho_A=MM^\dagger$. So $\psi$ is maximally entangled ($\rho_A=I/d$) if and only if $\sqrt d\,M\in U(d)$. The set of maximally entangled rays is therefore $\mathcal M_d=\{[\mathrm{vec}(A)]:A\in U(d)\}$.
15	- **UBB for $U$** means that there is $A\in U(d)$ with $\mathrm{mat}(U\,\mathrm{vec}(A))\in U(d)$. Equivalently, $\mathcal M_d\cap U^{-1}\mathcal M_d\neq\emptyset$.
16	- $S$ denotes the swap, $S(x\otimes y)=y\otimes x$, so that $S\,\mathrm{vec}(A)=\mathrm{vec}(A^T)$.
17	- A **controlled gate** (control on the first party) is $C=\sum_k P_k\otimes V_k$, where the $P_k$ are orthogonal projections on $\mathbb C^d$ with $\sum_kP_k=I$ and $V_k\in U(d)$. Control on the second party means $C=\sum_k V_k\otimes P_k$.
18	
19	## 1. Reductions
20	
21	**Lemma 1.** Let $\mathcal G\subset U(d^2)$ be the group generated by the local gates $L\otimes L'$ ($L,L'\in U(d)$) and by $S$. If $U$ has UBB, then so do $gUh$ for all $g,h\in\mathcal G$, and so does $U^{-1}$.
22	
23	*Proof.* Every $g\in\mathcal G$ maps $\mathrm{vec}(U(d))$ onto itself. Indeed $(L\otimes L')\mathrm{vec}(A)=\mathrm{vec}(LAL'^T)$, $LAL'^T\in U(d)$, and $S\,\mathrm{vec}(A)=\mathrm{vec}(A^T)$, $A^T\in U(d)$. Suppose $\mathrm{vec}(A)$ and $U\mathrm{vec}(A)$ both lie in $\mathrm{vec}(U(d))$. Then $h^{-1}\mathrm{vec}(A)$ lies in $\mathrm{vec}(U(d))$, and its image under $gUh$ is $g\,U\mathrm{vec}(A)$, which also lies in $\mathrm{vec}(U(d))$. For the inverse, $U^{-1}$ maps $U\mathrm{vec}(A)\in\mathrm{vec}(U(d))$ to $\mathrm{vec}(A)$. ∎
24	
25	**Lemma 2.** Every controlled gate (control on either party) lies in $\mathcal G\,C_0\,\mathcal G$ for some gate of the form $C_0=\sum_{i=0}^{d-1}|i\rangle\langle i|\otimes V_i$ with $V_i\in U(d)$.
26	
27	*Proof.* Let $C=\sum_kP_k\otimes V_k$. Choose an orthonormal basis $(e_i)$ of $\mathbb C^d$ made of eigenvectors of all $P_k$. This is possible because the $P_k$ are commuting orthogonal projections with sum $I$, so $\mathbb C^d=\bigoplus_k\mathrm{ran}\,P_k$. Each $e_i$ lies in the range of exactly o
[... 22917 more characters cut ...]
````

### TOOL CALL Read  2026-12-18T05:15:33

````
file_path:
/WORK/out/README.md
````

### TOOL RESULT  2026-12-18T05:15:33

````
1	# PC-90131: UBB for controlled gates in every local dimension (partial result)
2	
3	**Result.** For every $d\ge2$, including every $d$ that is not a prime power (first case $d=6$), every gate that is locally equivalent to a controlled unitary has a maximally entangled input with a maximally entangled output. This holds with the control on either party, and also after a swap or an inverse. The proof is an intersection-number argument. The orthonormal frames form a Lagrangian copy of the flag manifold in $(\mathbb{CP}^{d-1})^d$, with Euler characteristic $d!\neq0$.
4	
5	For almost every controlled gate the solutions form at least $d!$ row-phase orbits, a number with the parity of $d!$, and $d!$ is attained. Separately, a short corollary of the Idel–Wolf Sinkhorn form gives UBB for every gate that maps one product-diagonal subspace $\mathrm{span}\{e_i\otimes f_i\}$ onto another. That class contains the dressed diagonal and dressed Bell-diagonal gates, the only families settled before for non-prime-power $d$.
6	
7	The general question (all $U$, $d$ not a prime power) stays open.
8	
9	## Claims
10	
11	1. The set $F$ of orthonormal frames, as tuples of lines in $(\mathbb{CP}^{d-1})^d$, is a Lagrangian submanifold diffeomorphic to $U(d)/T^d$, with $\chi(F)=d!$. (Proof: `proof.md` Lemmas 4–6. Exact rational check of $\omega|_{TF}=0$ and of $\dim TF=d(d-1)$ for $d=2,\dots,6$, with a negative control.)
12	2. **Theorem A.** For every $d\ge2$ and $V_0,\dots,V_{d-1}\in U(d)$ there is an orthonormal basis $(\alpha_i)$ such that $(V_i\alpha_i)$ is orthonormal. Hence every $U=g\,C\,h$ (with $C$ controlled on either party and $g,h$ products of local gates and swaps), and its inverse, has UBB. (Proof: `proof.md` Sec. 3. Check: exact Newton–Kantorovich certificates for exact rational controlled gates at $d=2,\dots,6$, and the problem's calibration gate checked exactly in $\mathbb Z[\omega]$.)
13	3. **Theorem B and Proposition D.** Outside a closed Haar-null set of $(V_i)$, the solutions form $N$ row-phase orbits with $N\ge d!$ and $N\equiv d!\pmod 2$. For $V_i=\exp(\mathrm i\varepsilon c_iH)$ with small $\varepsilon$, $N=d!$ exactly, so the bound is attained. (Proof: `proof.md` Sec. 4. Check: 8 pairwise distinct certified orbits at $d=3$ and 40 at $d=4$ for exact rational gates. All $d!$ permutation frames are certified nondegenerate for exact diagonal gates at $d=3,4$.)
14	4. **Theorem C.** If $U\,\mathrm{span}\{e_i\otimes f_i\}=\mathrm{span}\{e'_i\otimes f'_i\}$ for orthonormal bases, then $U$ has UBB, whatever $U$ does on the complement. (Proof: `proof.md` Sec. 5, from Idel–Wolf. Check: certified phase vectors for exact rational $W$ at $d=6$ and $d=10$, with a negative control.)
15	5. **Size.** At $d=6$ the undressed controlled family has dimension $216$ and the family $W\oplus U'$ has dimension $936$. The earlier settled families are smooth images of manifolds of dimension $5d^2=180$. Controlled gates have operator Schmidt rank at most $d$, while $W\oplus U'$ reaches full rank $36$. (Check: tangent ranks and Schmidt ranks, numerical with gaps shown.)
16	
17	## Reproduce
18	
19	```
20	cd out
21	python3 -I verify.py      # about 3 s, prints CLAIM 1..5: PASS, exits 0
22	```
23	
24	`verify.py` uses only the standard library and numpy. It reads the certificate files in `certs/` and never reruns a search. Every inequality is checked in exact rational arithmetic, and floating point only proposes the approximate inverse $Y$. The output is saved in `check_output.txt`.
25	
26	To regenerate the certificates (optional): `python3 -I src/search.py frames 1`, `... one 2`, `... phase 3`, `... many 11 3 400`, `... many 12 4 1500 120`. Then merge `runs/many_d3_seed11.json` and `runs/many_d4_seed12.json` into `certs/controlled_many.json` (a JSON list of the two). `src/sharp.py` is the numerical sanity test for Proposition D (not part of any proof).
27	
28	## Closest earlier results and what is new
29	
30	- Brahmachari et al. (arXiv:2210.13307, Sec. III.2) pr
[... 1228 more characters cut ...]
````

### TOOL CALL Read  2026-12-18T05:15:34

````
file_path:
/WORK/out/sources.md
````

### TOOL RESULT  2026-12-18T05:15:34

````
1	# Sources opened for PC-90131
2	
3	Every file was saved under `dl/arxiv/` (triage) or `dl/web/` (work stage) and read as data only. Nothing downloaded was executed.
4	
5	1. A. Sawicki, A. Borówka, K. Życzkowski, "Maximally entangled states are non-displaceable in prime-power local dimensions", arXiv:2612.09574v1 (6 Dec 2026).
6	   URL: https://arxiv.org/abs/2612.09574 and https://arxiv.org/html/2612.09574v1 (read in full).
7	   Used: Theorem 1.1 (prime powers, all U and Hamiltonian diffeomorphisms). Theorem 4.2 quotes Evans–Lekili Ex. 7.2.3 and Smith Thm 4.11 as the Floer input. HF vanishes over every field when d is not a prime power. Lemma 6.1 (maximally entangled eigenvector criterion, a criterion rather than a class). Sec. 6.1 (dressed generalized-Bell-diagonal gates, every d, and the Bell states $|B_{ab}\rangle$, used to see that the Bell-diagonal family preserves span{|jj>}). Conjecture 7.1 and 7.2. Concluding remarks: "The present invariant does not decide the non-prime-power case, where both the UBB conjecture and its stronger symplectic form remain open." No treatment of controlled gates.
8	
9	2. S. Brahmachari, R. N. Rajmohan, S. A. Rather, A. Lakshminarayan, "Dual unitaries as maximizers of the distance to local product gates", arXiv:2210.13307v2, Phys. Rev. A 109, 022610 (2024).
10	   URL: https://arxiv.org/html/2210.13307v2 (Sec. III, IV, V.2, VI and App. C read).
11	   Used: the UBB conjecture for d > 2 (Sec. III.1), with the quote "it is surprising that it remains, to the best of our knowledge, unproven (or contradicted) in general for d>2". Sec. III.2 proves UBB for diagonal gates up to local dressing, every d (the closest earlier result). App. C studies block-diagonal (controlled) gates only for the distance K_D to local gates. It does not prove UBB for them. Sec. IV.1 alternating polar algorithm (triage numerics).
12	
13	3. Z. Puchała, Ł. Rudnicki, K. Chabuda, M. Paraniak, K. Życzkowski, "Certainty relations, mutual entanglement and non-displacable manifolds", arXiv:1506.07709v3, Phys. Rev. A 92, 032109 (2015).
14	   URL: https://arxiv.org/html/1506.07709v3 (Sec. II and V read).
15	   Used: Sec. II, existence of states coherent with respect to two bases from the non-displaceability of the Clifford torus (an equivalent form of the phase-vector fact used in Theorem C). Sec. V, Proposition 1 (two qubits) and the conjecture for N >= 3 via non-displaceability of U(N)/U(1) in CP^{N^2-1}.
16	
17	4. J. Smith, "A monotone Lagrangian casebook", arXiv:1905.04005, Algebr. Geom. Topol. 21 (2021).
18	   URL: https://arxiv.org/pdf/1905.04005 (text extracted, Sec. 1 and 4.3 read).
19	   Used: Theorem 4.10. If n is not a prime power, the Lagrangian PSU(n) in CP^{n^2-1} is narrow for every coefficient field, relative spin structure and flat line bundle. This is why Floer theory does not reach d = 6.
20	
21	5. J. D. Evans, Y. Lekili, "Generating the Fukaya categories of Hamiltonian G-manifolds", arXiv:1507.05842, J. Amer. Math. Soc. 32 (2019).
22	   URL: https://arxiv.org/pdf/1507.05842 (text extracted, Example 7.2.3 located).
23	   Used: PSU(n) in CP^{n^2-1} is wide in characteristic p when n = p^k (the input behind the prime-power case).
24	
25	6. S. M. Cohen, L. Yu, "All unitaries having operator Schmidt rank 2 are controlled unitaries", arXiv:1211.5201, Phys. Rev. A 87, 022329 (2013).
26	   URL: https://arxiv.org/abs/1211.5201 (abstract).
27	   Used: every unitary of operator Schmidt rank 2 can be diagonalized by local unitaries, in any dimensions. So Schmidt-rank-2 gates were already covered by source 2.
28	
29	7. L. Chen, L. Yu, "Nonlocal and controlled unitary operators of Schmidt rank three", arXiv:1403.5720, Phys. Rev. A 89, 062326 (2014).
30	   URL: https://arxiv.org/abs/1403.5720 (abstract).
31	   Used: Schmidt-rank-3 bipartite unitaries are locally equivalent to controlled unitaries when d_A <= 3. With Theorem A this gives UBB for them (but only for d <= 3 in the symmetric d x d setting, where it was known already
[... 2674 more characters cut ...]
````

### TOOL CALL Read  2026-12-18T05:15:34

````
file_path:
/WORK/out/result.json
````

### TOOL RESULT  2026-12-18T05:15:34

````
1	{
2	 "verdict": "CANDIDATE",
3	 "claim": "partial result",
4	 "title_result": "UBB holds for every locally controlled gate in every dimension d, with at least d! solution orbits (sharp)",
5	 "open_part": "Conjecture 7.1 of arXiv:2612.09574 (UBB) for d that is not a prime power, first case d = 6. This settles it, in every d, for all gates locally equivalent to a controlled unitary and for all gates that map one product-diagonal subspace onto another.",
6	 "builds_on": "None",
7	 "result": "For every d >= 2 and any unitaries $V_0,\\dots,V_{d-1}$ on $\\mathbb{C}^d$ there is an orthonormal basis $(\\alpha_i)$ such that $(V_i\\alpha_i)$ is again orthonormal. Hence every gate locally equivalent to a controlled unitary (control on either party, also after a swap or an inverse) maps some maximally entangled input to a maximally entangled output, including d = 6, 10, 12 and every other non-prime-power d. The proof is classical intersection theory: the orthonormal frames form a Lagrangian flag manifold in $(\\mathbb{CP}^{d-1})^d$ with Euler characteristic d!, so it cannot be displaced by any product of unitaries. For Haar-almost every controlled gate the solutions form at least d! orbits of the row-phase torus, their number has the parity of d!, and d! is attained for small diagonal gates. Separately, by the Idel-Wolf Sinkhorn form, every gate mapping one product-diagonal subspace span$\\{e_i\\otimes f_i\\}$ onto another has the property. This contains the earlier dressed diagonal and dressed Bell-diagonal families and gates of full operator Schmidt rank. At d = 6 the new families have dimensions 216 (controlled) and 936, while the earlier families have dimension at most 180. The general case (all U, d not a prime power) stays open.",
8	 "checker_note": "Theorems A, B, C and Proposition D are proved in proof.md. verify.py (standard library and numpy, about 3 s) checks the Lagrangian identity exactly. It certifies exact solutions of exact rational controlled gates for d = 2 to 6 (and 8 and 40 distinct orbits at d = 3 and 4), and phase vectors at d = 6 and 10, by exact-rational Newton-Kantorovich bounds without rerunning any search. Negative controls are included.",
9	 "sources": [
10	  "A. Sawicki, A. Borowka, K. Zyczkowski, Maximally entangled states are non-displaceable in prime-power local dimensions, arXiv:2612.09574, https://arxiv.org/abs/2612.09574, prime-power theorem, Lemma 6.1, Bell-diagonal family (Sec. 6.1), Conjecture 7.1 and the statement that the non-prime-power case is open",
11	  "S. Brahmachari, R. N. Rajmohan, S. A. Rather, A. Lakshminarayan, Dual unitaries as maximizers of the distance to local product gates, arXiv:2210.13307, https://arxiv.org/abs/2210.13307, UBB for dressed diagonal gates (Sec. III.2, closest earlier result), open status for d > 2, App. C on block-diagonal gates (distance only)",
12	  "Z. Puchala, L. Rudnicki, K. Chabuda, M. Paraniak, K. Zyczkowski, Certainty relations, mutual entanglement and non-displacable manifolds, arXiv:1506.07709, https://arxiv.org/abs/1506.07709, two-qubit case, original conjecture, Clifford-torus argument for mutually coherent states",
13	  "J. Smith, A monotone Lagrangian casebook, arXiv:1905.04005, https://arxiv.org/abs/1905.04005, Thm 4.10 (Floer cohomology of PSU(n) vanishes for n not a prime power)",
14	  "J. D. Evans, Y. Lekili, Generating the Fukaya categories of Hamiltonian G-manifolds, arXiv:1507.05842, https://arxiv.org/abs/1507.05842, Example 7.2.3 (prime-power input)",
15	  "M. Idel, M. M. Wolf, Sinkhorn normal form for unitary matrices, arXiv:1408.5728, https://arxiv.org/abs/1408.5728, every unitary is D1 X D2 with unit row sums (input of Theorem C)",
16	  "S. M. Cohen, L. Yu, All unitaries having operator Schmidt rank 2 are controlled unitaries, arXiv:1211.5201, https://arxiv.org/abs/1211.5201, Schmidt-rank-2 gates are locally diagonal",
17	  "L. Chen, L. Yu, Nonlocal and controlled unitary operators of Schmidt rank three, arXiv:1403.5720, https://arxiv.org/a
[... 2522 more characters cut ...]
````

### TOOL CALL Read  2026-12-18T05:15:35

````
file_path:
/WORK/out/log.md
````

### TOOL RESULT  2026-12-18T05:15:35

````
1	# Log PC-90131 triage
2	
3	- 2026-12-18T04:26:35Z Read all inputs (problem.json, proposal_issue.md, related_issues.json = [], accepted_results.json = [], lessons.md). No earlier issues or accepted results.
4	- 2026-12-18T04:27:09Z Downloaded arXiv abstracts of the 5 arXiv sources and the HTML of 2612.09574v1 (Sawicki, Borowka, Zyczkowski). Read it in full. Prime-power proof is Evans-Lekili Ex. 7.2.3 plus Smith Thm 4.11 (HF over F_p nonzero), quoted as input. Theorem 4.2 there says HF vanishes over every field when d is not a prime power. Conjecture 7.1 (all d) and 7.2 (Hamiltonian) stated open. Concluding remarks report numerics for d<=100 supporting a positive answer. No treatment of controlled unitaries.
5	- 2026-12-18T04:28:16Z Read 2210.13307v2 (Brahmachari et al.) Sec. III.1, III.2, IV, VI. UBB stated as conjecture for d>2. Sec. III.2 proves UBB for diagonal unitaries up to local dressing, all d. Numerical Sinkhorn-like algorithm always found ME pairs (d=3,4 shown).
6	- 2026-12-18T04:28:23Z Read 1506.07709v3 (Puchala et al.) Prop. 1 and Sec. V. Two-qubit case proved. Conjecture for N>=3 posed via non-displaceability of U(N)/U(1) in CP^{N^2-1}.
7	- 2026-12-18T04:29:16Z No pdftotext here. Wrote scripts/pdftext.py (zlib stream decoder) and extracted text of 1905.04005 (Smith) and 1507.05842 (Evans-Lekili). Smith Thm 4.10: for n not a prime power the Amarzaya-Ohnita-Chiang PSU(n) in CP^{n^2-1} is narrow (HF=0) over every field, relative spin structure and flat line bundle. Smith credits Iriyeh (powers of 2) and Evans-Lekili Ex. 7.2.3 (powers of p, wide in char p). So prime-power non-displaceability was already a consequence of 2015-2019 work. Local systems do not rescue the Floer route at d=6.
8	- 2026-12-18T04:30:26Z Web searches (generic queries, no personal data). Found no follow-up to 2612.09574 that settles non-prime-power d. Found Cohen-Yu arXiv:1211.5201 (Schmidt-rank-2 unitaries are locally diagonal, hence covered by Brahmachari III.2) and Chen-Yu arXiv:1403.5720 (Schmidt rank 3 controlled only for d_A<=3). Found no published UBB proof for general controlled unitaries.
9	- 2026-12-18T04:32:09Z Wrote scripts/ubb_check.py (alternating polar projections, Brahmachari Sec. IV.1). Calibration gate of the problem confirmed: Fourier input residual 8.9e-16, identity input residual 1.0. d=6: 8 Haar U(36) gates gave residuals <= 2.3e-12 for 7 and 5.0e-08 for 1 (slow convergence, 3000 iterations cap). 8 random controlled gates all < 1e-12. Outputs in out/num/. Supports a positive answer, as SBZ report. Not a proof.
10	- 2026-12-18T04:32:21Z Opened arXiv abstracts 1211.5201 (Cohen-Yu: Schmidt-rank-2 unitaries are locally diagonal, any dimensions) and 1403.5720 (Chen-Yu: Schmidt rank 3 is controlled when d_A<=3). Sketched fallback 1 (controlled gates, all d): the orthonormal-frame locus F = Fl(d) in (CP^{d-1})^d is Lagrangian (central moment-map level), chi(Fl(d)) = d! != 0, so [F].[F] = +-d! and F meets V(F) for every product V. Dimension count: controlled gates form a 216-dim family at d=6, above the <=176-dim dressed diagonal and dressed Bell-diagonal families. Proof not yet written or checked.
11	- 2026-12-18T04:35:04Z Opened arXiv abstract 1408.5728 (Idel-Wolf, Sinkhorn normal form for unitaries, symplectic proof). It gives UBB for gates commuting with the torus {D (x) conj(D)} (U acts on span{|ii>} and diagonally elsewhere), a candidate piece of fallback 2. Considered a Entov-Polterovich stem route for the main target (all fibres of fixed non-uniform Schmidt spectrum displaceable implies L superheavy). Not checked. Product-state fibre is displaceable for d>=4 by a dimension count, which does not settle the other fibres. Writing plan.md.
12	- 2026-12-18T04:36:18Z Wrote plan.md (ATTEMPT, odds 3%, proof, light) and out/sources.md. Main deliverable expected: fallback F1 (controlled gates, all d).
13	
14	# Log PC-90131 work stage
15	
16	- 2026-12-18T04:40:26Z Work stage started (clock start 04:36:51Z, hard stop 05:56Z). Read pla
[... 5243 more characters cut ...]
````

### TOOL CALL Edit  2026-12-18T05:15:48

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
$$g_{ij}(A,\varepsilon)=\langle\alpha_j,E(\varepsilon\delta_{ij}H)\alpha_i\rangle\qquad(i<j).$$
This is smooth in $(A,\varepsilon)$. Under $A\mapsto DA$ it is multiplied by a phase, so $|g_{ij}|$ is a function on $F\times\mathbb R$. Since $\langle\alpha_j,\alpha_i\rangle=0$,
$$\langle V_j\alpha_j,V_i\alpha_i\rangle=\langle\alpha_j,e^{\mathrm i\varepsilon\delta_{ij}H}\alpha_i\rangle=\mathrm i\varepsilon\delta_{ij}\,g_{ij}(A,\varepsilon).$$

new_string:
$$g_{ij}(A,\varepsilon)=\langle\alpha_j,H\,E(\varepsilon\delta_{ij}H)\,\alpha_i\rangle\qquad(i<j).$$
This is smooth in $(A,\varepsilon)$. Under $A\mapsto DA$ it is multiplied by a phase, so $|g_{ij}|$ is a function on $F\times\mathbb R$. Since $V_j^\dagger V_i=e^{\mathrm i\varepsilon\delta_{ij}H}=I+\mathrm i\varepsilon\delta_{ij}H\,E(\varepsilon\delta_{ij}H)$ (the identity for $E$ with $Y=\varepsilon\delta_{ij}H$) and $\langle\alpha_j,\alpha_i\rangle=0$,
$$\langle V_j\alpha_j,V_i\alpha_i\rangle=\langle\alpha_j,e^{\mathrm i\varepsilon\delta_{ij}H}\alpha_i\rangle=\mathrm i\varepsilon\delta_{ij}\,g_{ij}(A,\varepsilon).$$
````

### TOOL RESULT  2026-12-18T05:15:48

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:15:55

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
The permutation matrices are zeros for every $\varepsilon$, because $V_ie_{\sigma(i)}$ is a multiple of $e_{\sigma(i)}$.

new_string:
The permutation matrices are zeros for every $\varepsilon$, because $H\,E(\varepsilon\delta_{ij}H)$ is diagonal, so it maps $e_{\sigma(i)}$ to a multiple of $e_{\sigma(i)}$, which is orthogonal to $e_{\sigma(j)}$.
````

### TOOL RESULT  2026-12-18T05:15:55

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:15:57

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
*At $\varepsilon=0$.* $g_{ij}(A,0)=\langle\alpha_j,H\alpha_i\rangle$.

new_string:
*At $\varepsilon=0$.* Since $E(0)=I$, $g_{ij}(A,0)=\langle\alpha_j,H\alpha_i\rangle$.
````

### TOOL RESULT  2026-12-18T05:15:57

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

## ASSISTANT  2026-12-18T05:16:00

Fix 1 (the Proposition D formula) is done in proof.md. Next I'm rewording the Claim 3 paragraph so it doesn't suggest a parity test.

### TOOL CALL Edit  2026-12-18T05:16:03

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
It certifies 8 distinct orbits at $d=3$ (at least $3!=6$, and of the parity of 6) and 40 distinct orbits at $d=4$ (at least $4!=24$, and of the parity of 24). These are lower bounds from a search, and the search does not claim to have found all orbits.

new_string:
It certifies 8 pairwise distinct orbits at $d=3$ (at least $3!=6$) and 40 pairwise distinct orbits at $d=4$ (at least $4!=24$). These are lower bounds on $N$ from a search, and the search does not claim to have found all orbits. So they illustrate $N\ge d!$ but cannot test the parity statement $N\equiv d!\pmod 2$, which rests on the proof alone.
````

### TOOL RESULT  2026-12-18T05:16:03

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T05:16:04

````
command:
cd /WORK/out && grep -n "chi\|180\|936\|parity\|def claim\|bookkeep" verify.py | head -60

description:
Find chi, dims and parity mentions in verify.py
````

### TOOL RESULT  2026-12-18T05:16:04

````
316:def claim1():
320:    Euler characteristic chi(F_d) = d * chi(F_{d-1}) = d! from the fibration F_d -> CP^{d-1}."""
379:    chi = [1]
381:        chi.append(d * chi[-1])
382:    ok = ok and chi == [math.factorial(d) for d in range(1, 7)]
383:    msg = "omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = %s; negative control omega != 0: %s" % (
384:        chi, neg_nonzero)
408:def claim2():
455:def claim3():
509:def claim4():
534:def claim5():
535:    """Size of the new classes at d = 6 (bookkeeping for the novelty statement).
539:    U(6) x U(30), of dimension 36 + 900 = 936.
541:    smooth images of manifolds of dimension d^2 + 4 d^2 = 180 < 216 < 936.
````

### TOOL CALL Read  2026-12-18T05:16:06

````
file_path:
/WORK/out/verify.py

offset:
310

limit:
300
````

### TOOL RESULT  2026-12-18T05:16:06

````
310	    return False
311	
312	
313	# ---------------------------------------------------------------- claims
314	
315	
316	def claim1():
317	    """F = orthonormal frames in (CP^{d-1})^d is isotropic: omega vanishes on the orbit tangent
318	    vectors, exactly, at exact rational frames, d = 2..6. Orbit tangent space has dimension d(d-1).
319	    Negative control: a non-orthogonal tuple (a non-central moment level) gives omega != 0.
320	    Euler characteristic chi(F_d) = d * chi(F_{d-1}) = d! from the fibration F_d -> CP^{d-1}."""
321	    with open(os.path.join(HERE, "certs", "frames.json")) as fh:
322	        data = json.load(fh)
323	    ok = True
324	    neg_nonzero = True
325	    for item in data:
326	        d = item["d"]
327	        Q = mat_from_cert(item["Q"], item["qQ"])
328	        X = mat_from_cert(item["X"], item["qX"])
329	        Y = mat_from_cert(item["Y"], item["qY"])
330	        if not is_exact_unitary(Q):
331	            return False, "frame not unitary"
332	        for M in (X, Y):  # anti-Hermitian
333	            if any(M[i][j] != (-M[j][i][0], M[j][i][1]) for i in range(d) for j in range(d)):
334	                return False, "X/Y not anti-Hermitian"
335	
336	        def omega(cols, XX, YY):
337	            tot = Fr(0)
338	            for a in cols:
339	                Xa = [csum((cmul(XX[i][t], a[t]) for t in range(d))) for i in range(d)]
340	                Ya = [csum((cmul(YY[i][t], a[t]) for t in range(d))) for i in range(d)]
341	                ip = lambda u, v: csum((cmul(cconj(u[t]), v[t]) for t in range(d)))
342	                ax, ay = ip(a, Xa), ip(a, Ya)
343	                xi = [csub(Xa[t], cmul(ax, a[t])) for t in range(d)]
344	                eta = [csub(Ya[t], cmul(ay, a[t])) for t in range(d)]
345	                tot += ip(xi, eta)[1]
346	            return tot
347	
348	        cols = [[Q[t][i] for t in range(d)] for i in range(d)]
349	        if omega(cols, X, Y) != 0:
350	            ok = False
351	        bad = [cols[0], cols[0]] + cols[2:]
352	        if omega(bad, X, Y) == 0:
353	            neg_nonzero = False
354	        # exact rank of X -> (P_i^perp X a_i)_i on a real basis of u(d)
355	        basis = []
356	        for j in range(d):
357	            for k in range(d):
358	                E = [[CZERO] * d for _ in range(d)]
359	                if j == k:
360	                    E[j][j] = (Fr(0), Fr(1))
361	                elif j < k:
362	                    E[j][k] = (Fr(1), Fr(0)); E[k][j] = (Fr(-1), Fr(0))
363	                else:
364	                    E[j][k] = (Fr(0), Fr(1)); E[k][j] = (Fr(0), Fr(1))
365	                basis.append(E)
366	        rows = []
367	        for E in basis:
368	            vec = []
369	            for a in cols:
370	                Ea = [csum((cmul(E[i][t], a[t]) for t in range(d))) for i in range(d)]
371	                ae = csum((cmul(cconj(a[t]), Ea[t]) for t in range(d)))
372	                xi = [csub(Ea[t], cmul(ae, a[t])) for t in range(d)]
373	                for z in xi:
374	                    vec += [z[0], z[1]]
375	            rows.append(vec)
376	        rank = exact_rank(rows)
377	        if rank != d * (d - 1):
378	            ok = False
379	    chi = [1]
380	    for d in range(2, 7):
381	        chi.append(d * chi[-1])
382	    ok = ok and chi == [math.factorial(d) for d in range(1, 7)]
383	    msg = "omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = %s; negative control omega != 0: %s" % (
384	        chi, neg_nonzero)
385	    return ok and neg_nonzero, msg
386	
387	
388	def exact_rank(rows):
389	    M = [r[:] for r in rows]
390	    rank, col = 0, 0
391	    ncol = len(M[0])
392	    while rank < len(M) and col < ncol:
393	        piv = next((i for i in range(rank, len(M)) if M[i][col] != 0), None)
394	        if piv is None:
395	            col += 1
396	            continue
397	        M[rank], M[piv] = M[piv], M[rank]
398	        p = M[rank][col]
399	        for i in range(len(M)):
400	            if i != ra
[... 10542 more characters cut ...]
````

### TOOL CALL Edit  2026-12-18T05:16:24

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
    Negative control: a non-orthogonal tuple (a non-central moment level) gives omega != 0.
    Euler characteristic chi(F_d) = d * chi(F_{d-1}) = d! from the fibration F_d -> CP^{d-1}."""

new_string:
    Negative control: a non-orthogonal tuple (a non-central moment level) gives omega != 0.
    Bookkeeping only (not a test): the values chi(F_d) = d * chi(F_{d-1}) = d! are printed from the
    recursion of proof.md Lemma 6. They are proved there and are not computed independently here."""
````

### TOOL RESULT  2026-12-18T05:16:24

````
The file /WORK/out/verify.py has been updated successfully.
````

### TOOL CALL Edit  2026-12-18T05:16:27

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
    chi = [1]
    for d in range(2, 7):
        chi.append(d * chi[-1])
    ok = ok and chi == [math.factorial(d) for d in range(1, 7)]
    msg = "omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; chi(F_d) = d! = %s; negative control omega != 0: %s" % (
        chi, neg_nonzero)

new_string:
    chi = [1]
    for d in range(2, 7):
        chi.append(d * chi[-1])  # bookkeeping: the recursion of Lemma 6, not a test
    msg = ("omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; negative control omega != 0: %s; "
           "[bookkeeping, not tested: chi(F_d) = d! = %s from the recursion proved in proof.md Lemma 6]") % (
        neg_nonzero, chi)
````

### TOOL RESULT  2026-12-18T05:16:27

````
The file /WORK/out/verify.py has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.
2	
3	Run from inside out/ as:  python3 -I verify.py
...
379	            ok = False
380	    chi = [1]
381	    for d in range(2, 7):
[your edit]
386	    return ok and neg_nonzero, msg
387	
388
````

### TOOL CALL Edit  2026-12-18T05:16:30

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
    """Theorem B instances: at least d! certified, pairwise distinct solution orbits for one exact
    rational controlled gate at d = 3 (>= 6) and d = 4 (>= 24)."""

new_string:
    """Theorem B instances: at least d! certified, pairwise distinct solution orbits for one exact
    rational controlled gate at d = 3 (>= 6) and d = 4 (>= 24). The orbits come from a search, so the
    count is a lower bound on N. It illustrates N >= d! and cannot test the parity N = d! mod 2.
    Proposition D instances: for an exact rational diagonal gate at d = 3 and 4 all d! permutation
    frames are exact nondegenerate zeros.
    Numerical sanity check of the identity <V_j a_j, V_i a_i> = i eps delta_ij g_ij used in the proof of
    Proposition D, with g_ij = <a_j, H E(eps delta_ij H) a_i>, at a random frame (d = 4, eps = 0.37).
    Negative control: the formula without the factor H must fail."""
````

### TOOL RESULT  2026-12-18T05:16:30

````
The file /WORK/out/verify.py has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.
2	
3	Run from inside out/ as:  python3 -I verify.py
...
455	
456	def claim3():
457	    """Theorem B instances: at least d! certified, pairwise distinct solution orbits for one exact
[your edit]
465	    with open(os.path.join(HERE, "certs", "controlled_many.json")) as fh:
466	        data = json.load(fh)
467	    ok = True
````

### TOOL CALL Edit  2026-12-18T05:16:32

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
        parts.append("d=%d: %d certified pairwise-distinct orbits (need >= %d)" % (d, len(good), need))

new_string:
        parts.append("d=%d: %d certified pairwise-distinct orbits (need >= %d, a lower bound from a search, "
                     "parity not tested)" % (d, len(good), need))
````

### TOOL RESULT  2026-12-18T05:16:32

````
The file /WORK/out/verify.py has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.
2	
3	Run from inside out/ as:  python3 -I verify.py
...
480	        need = math.factorial(d)
481	        this = distinct and len(good) >= need and len(good) == len(sols)
482	        ok = ok and this
[your edit]
485	    # Proposition D check: exact rational diagonal gate V_i = diag(z_ik), z = ((m^2-n^2) + 2mn i)/(m^2+n^2),
486	    # n_ik = c_i * lam_k. Each of the d! permutation frames is an exact zero, and the Newton-Kantorovich
487	    # test (||I - YJ|| < 1) shows the Jacobian is invertible there, i.e. a transverse intersection point.
````

### TOOL CALL Edit  2026-12-18T05:16:40

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
        ok = ok and cnt == math.factorial(d)
        parts.append("diagonal gate d=%d: %d of %d permutation frames are exact nondegenerate zeros" % (
            d, cnt, math.factorial(d)))
    return ok, "; ".join(parts)

new_string:
        ok = ok and cnt == math.factorial(d)
        parts.append("diagonal gate d=%d: %d of %d permutation frames are exact nondegenerate zeros" % (
            d, cnt, math.factorial(d)))
    # Proposition D identity (numerical sanity check, floating point, not part of any certificate).
    rng = np.random.default_rng(5)
    dd, eps = 4, 0.37
    z = (rng.standard_normal((dd, dd)) + 1j * rng.standard_normal((dd, dd))) / np.sqrt(2)
    Aq, Ar = np.linalg.qr(z)
    Aq = Aq * (np.diag(Ar) / np.abs(np.diag(Ar)))
    lamv = np.array([0.3, -1.1, 0.8, 2.0])
    cv = np.array([0.5, -0.7, 1.3, 0.2])
    Hm = np.diag(lamv).astype(complex)

    def expm_diag(theta):  # exp(i theta H) for diagonal H
        return np.diag(np.exp(1j * theta * lamv))

    def Eser(Ym, terms=60):  # E(Y) = sum_k (iY)^k / (k+1)!
        out = np.zeros_like(Ym)
        P = np.eye(len(Ym), dtype=complex)
        for k in range(terms):
            out = out + P / math.factorial(k + 1)
            P = P @ (1j * Ym)
        return out

    Vn = [expm_diag(eps * cv[i]) for i in range(dd)]
    err_fix, err_old = 0.0, 0.0
    for i in range(dd):
        for j in range(i + 1, dd):
            ai, aj = Aq[i, :], Aq[j, :]
            dl = cv[i] - cv[j]
            lhs = np.vdot(Vn[j] @ aj, Vn[i] @ ai)
            Ed = Eser(eps * dl * Hm)
            g_fix = np.vdot(aj, Hm @ Ed @ ai)
            g_old = np.vdot(aj, Ed @ ai)
            err_fix = max(err_fix, abs(lhs - 1j * eps * dl * g_fix))
            err_old = max(err_old, abs(lhs - 1j * eps * dl * g_old))
    idok = err_fix < 1e-12 and err_old > 1e-6
    ok = ok and idok
    parts.append("Prop D identity with g = <a_j, H E a_i> holds to %.1e (numerical); negative control: "
                 "the formula without H is off by %.1e" % (err_fix, err_old))
    return ok, "; ".join(parts)
````

### TOOL RESULT  2026-12-18T05:16:40

````
The file /WORK/out/verify.py has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.
2	
3	Run from inside out/ as:  python3 -I verify.py
...
511	        ok = ok and cnt == math.factorial(d)
512	        parts.append("diagonal gate d=%d: %d of %d permutation frames are exact nondegenerate zeros" % (
513	            d, cnt, math.factorial(d)))
[your edit]
551	    return ok, "; ".join(parts)
552	
553
````

### TOOL CALL Edit  2026-12-18T05:16:44

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
    """Size of the new classes at d = 6 (bookkeeping for the novelty statement).
    (a) The undressed controlled family {sum_i |i><i| (x) V_i} is an embedded copy of U(6)^6, of
    dimension 6^3 = 216. The Jacobian of this parametrisation has rank 216 (numerical, gap shown).
    (b) The family {W (+) U'} (W on span{|ii>}, U' on its complement) is an embedded copy of
    U(6) x U(30), of dimension 36 + 900 = 936.
    (c) The dressed diagonal and dressed generalized-Bell-diagonal families (the earlier classes) are
    smooth images of manifolds of dimension d^2 + 4 d^2 = 180 < 216 < 936.

new_string:
    """Size of the new classes at d = 6 (supports the novelty statement).
    (a) Computed: the undressed controlled family {sum_i |i><i| (x) V_i} is an embedded copy of U(6)^6,
    of dimension 6^3 = 216. The Jacobian of this parametrisation has rank 216 (numerical, gap shown).
    (b) Bookkeeping only (a formula, not computed): the family {W (+) U'} (W on span{|ii>}, U' on its
    complement) is an embedded copy of U(6) x U(30), of dimension 36 + 900 = 936.
    (c) Bookkeeping only (a formula, not computed): the dressed diagonal and dressed
    generalized-Bell-diagonal families (the earlier classes) are smooth images of manifolds of
    dimension d^2 + 4 d^2 = 180 < 216 < 936.
````

### TOOL RESULT  2026-12-18T05:16:44

````
The file /WORK/out/verify.py has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.
2	
3	Run from inside out/ as:  python3 -I verify.py
...
577	
578	
579	def claim5():
[your edit]
588	    (d) Operator Schmidt rank (rank of the realigned matrix): a controlled gate has rank <= d by
589	    construction, a random W (+) U' has full rank d^2 = 36 (numerical, gap shown).
590	    Negative control: the same tangent-rank test on the diagonal family gives d^2 = 36, not 216."""
````

### TOOL CALL Edit  2026-12-18T05:16:47

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
    return ok, ("controlled family dim %d (tangent rank, smallest sing. value %.3f); W(+)U' family dim %d; "
                "earlier families dim <= %d; operator Schmidt rank: controlled %d, W(+)U' %d (smallest sing. value %.3f); "
                "negative control: diagonal family tangent rank %d") % (
        rank, s[d ** 3 - 1], dimC, bound, rc, rg, sg[d * d - 1], rank2)

new_string:
    return ok, ("controlled family dim %d (computed tangent rank, smallest sing. value %.3f); "
                "operator Schmidt rank (computed): controlled %d, W(+)U' %d (smallest sing. value %.3f); "
                "negative control: diagonal family tangent rank %d; "
                "[bookkeeping, formulas not computed: W(+)U' family dim %d, earlier families dim <= %d]") % (
        rank, s[d ** 3 - 1], rc, rg, sg[d * d - 1], rank2, dimC, bound)
````

### TOOL RESULT  2026-12-18T05:16:47

````
The file /WORK/out/verify.py has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.
2	
3	Run from inside out/ as:  python3 -I verify.py
...
642	    dimC = d * d + (d * d - d) ** 2
643	    ok = (rank == d ** 3 and d ** 3 > bound and dimC > bound and rank2 == d * d and rc <= d
644	          and rg == d * d and unit_ok)
[your edit]
650	
651	
652	def main():
````

### TOOL CALL Read  2026-12-18T05:16:50

````
file_path:
/WORK/out/verify.py

limit:
40
````

### TOOL RESULT  2026-12-18T05:16:50

````
1	"""verify.py for PC-90131: UBB for controlled gates in every local dimension d.
2	
3	Run from inside out/ as:  python3 -I verify.py
4	Standard library + numpy only. All checks that are part of a proof use exact
5	rational (Gaussian-rational) arithmetic. Floating point is used only to produce
6	an approximate inverse Y of a Jacobian; every inequality is then checked exactly.
7	
8	Conventions. vec(A) = sum_ij A_ij |i>|j>. A controlled gate is
9	U = sum_i |i><i| (x) V_i. Then U vec(A) = vec(B) where row i of B is V_i applied to
10	row i of A (rows read as column vectors). A is unitary iff its rows are orthonormal.
11	
12	Certificates (files in certs/) contain exact unitaries V_i = N_i / q_i (N_i Gaussian
13	integers) and dyadic approximate solutions. Nothing here reruns a search.
14	"""
15	import json
16	import math
17	import os
18	import sys
19	from fractions import Fraction as Fr
20	
21	import numpy as np
22	
23	HERE = os.path.dirname(os.path.abspath(__file__))
24	
25	# ---------------------------------------------------------------- Gaussian rationals
26	# a complex number is a pair (re, im) of Fractions
27	
28	
29	def cadd(a, b):
30	    return (a[0] + b[0], a[1] + b[1])
31	
32	
33	def csub(a, b):
34	    return (a[0] - b[0], a[1] - b[1])
35	
36	
37	def cmul(a, b):
38	    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
39	
40
````

### TOOL CALL Edit  2026-12-18T05:16:53

````
replace_all:
False

file_path:
/WORK/out/verify.py

old_string:
Run from inside out/ as:  python3 -I verify.py
Standard library + numpy only.

new_string:
Run from inside the deliverable folder (out/ here, released as submission/) as:
    python3 -I verify.py
It finds certs/ relative to its own path, so it also runs from any other folder.
Standard library + numpy only.
````

### TOOL RESULT  2026-12-18T05:16:53

````
The file /WORK/out/verify.py has been updated successfully.
````

### TOOL CALL Bash  2026-12-18T05:16:54

````
command:
/usr/bin/time -f "%e s" python3 -I verify.py; echo "exit $?"

description:
Run the checker after the edits
````

### TOOL RESULT  2026-12-18T05:16:57

````
CLAIM 1: PASS  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; negative control omega != 0: True; [bookkeeping, not tested: chi(F_d) = d! = [1, 2, 6, 24, 120, 720] from the recursion proved in proof.md Lemma 6]
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r=3.9e-16; d=5 certified r=4.4e-16; d=6 certified r=1.0e-15; calibration Fourier input exact: True, identity input fails (output rank 3): True
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6, a lower bound from a search, parity not tested); d=4: 40 certified pairwise-distinct orbits (need >= 24, a lower bound from a search, parity not tested); diagonal gate d=3: 6 of 6 permutation frames are exact nondegenerate zeros; diagonal gate d=4: 24 of 24 permutation frames are exact nondegenerate zeros; Prop D identity with g = <a_j, H E a_i> holds to 2.0e-16 (numerical); negative control: the formula without H is off by 4.7e-01
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative control (W^T with the same z) rejected: True (residual image 3.10e+00)
CLAIM 5: PASS  controlled family dim 216 (computed tangent rank, smallest sing. value 1.000); operator Schmidt rank (computed): controlled 6, W(+)U' 36 (smallest sing. value 0.027); negative control: diagonal family tangent rank 36; [bookkeeping, formulas not computed: W(+)U' family dim 936, earlier families dim <= 180]
ALL PASS
2.93 s
exit 0
````

## ASSISTANT  2026-12-18T05:17:02

The checker passes after the changes (ALL PASS, 2.9 s). For item 5 I'll try to open the body of Bykov arXiv:1104.1419, so the citation rests on the paper itself and not on a search excerpt.

### TOOL CALL Bash  2026-12-18T05:17:04

````
command:
cd /WORK && ls dl dl/* scripts && date -u && mkdir -p dl/rev_bykov && curl -sS -L -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/rev_bykov/1104.1419.pdf https://arxiv.org/pdf/1104.1419 && ls -la dl/rev_bykov && file dl/rev_bykov/1104.1419.pdf

description:
Download the Bykov paper PDF into a new dl folder
````

### TOOL RESULT  2026-12-18T05:17:04

````
dl:
arxiv
web

dl/arxiv:
abs_1211.5201.html
abs_1403.5720.html
abs_1408.5728.html
abs_1506.07709.html
abs_1507.05842.html
abs_1905.04005.html
abs_2210.13307.html
abs_2612.09574.html
bra.txt
bra_html.html
el.pdf
el.txt
puc.txt
puc_html.html
sbz.pdf
sbz.txt
sbz_html.html
smith.pdf
smith.txt

dl/web:
abs_0812.0162.html
abs_1104.1419.html
abs_2212.03903.html
abs_2503.08646.html
abs_2608.21105.html

scripts:
html2txt.py
pdftext.py
ubb_check.py
Fri Dec 18 05:17:04 UTC 2026
total 324
drwxrwxr-x 2 user user   4096 Dec 18 05:17 .
drwxrwxr-x 5 user user   4096 Dec 18 05:17 ..
-rw-rw-r-- 1 user user 323156 Dec 18 05:17 1104.1419.pdf
dl/rev_bykov/1104.1419.pdf: PDF document, version 1.4, 29 pages
````

### TOOL CALL Bash  2026-12-18T05:17:07

````
command:
head -30 scripts/pdftext.py && python3 -I scripts/pdftext.py dl/rev_bykov/1104.1419.pdf dl/rev_bykov/1104.1419.txt 2>&1 | tail -3; ls -la dl/rev_bykov; wc -c dl/rev_bykov/*.txt

description:
Extract text from the Bykov PDF with the triage helper
````

### TOOL RESULT  2026-12-18T05:17:07

````
import sys, re, zlib
data = open(sys.argv[1], "rb").read()
out = []
for m in re.finditer(rb"stream\r?\n", data):
    try:
        s = zlib.decompressobj().decompress(data[m.end():m.end()+5000000])
    except Exception:
        continue
    if b"BT" not in s:
        continue
    page = []
    for bt in re.finditer(rb"BT(.*?)ET", s, re.S):
        blk = bt.group(1)
        for tok in re.finditer(rb"\[(.*?)\]\s*TJ|\((.*?)(?<!\\)\)\s*Tj|(T\*|Td|TD)", blk, re.S):
            if tok.group(1) is not None:
                parts = re.findall(rb"\(((?:\\.|[^\\)])*)\)|(-?\d+\.?\d*)", tok.group(1))
                w = b""
                for p, num in parts:
                    if p:
                        w += p
                    elif num and float(num) < -200:
                        w += b" "
                page.append(w)
            elif tok.group(2) is not None:
                page.append(tok.group(2))
            else:
                page.append(b"\n")
        page.append(b"\n")
    txt = b"".join(page)
    txt = txt.replace(rb"\(", b"(").replace(rb"\)", b")").replace(b"\\\\", b"\\")
30
total 392
drwxrwxr-x 2 user user   4096 Dec 18 05:17 .
drwxrwxr-x 5 user user   4096 Dec 18 05:17 ..
-rw-rw-r-- 1 user user 323156 Dec 18 05:17 1104.1419.pdf
-rw-rw-r-- 1 user user  69411 Dec 18 05:17 1104.1419.txt
69411 dl/rev_bykov/1104.1419.txt
````

### TOOL CALL Grep  2026-12-18T05:17:09

````
pattern:
(?i)lagrang|flag|CP|orthogonal|Euler

path:
/WORK/dl/rev_bykov/1104.1419.txt

output_mode:
content

head_limit:
60
````

### TOOL RESULT  2026-12-18T05:17:09

````
2:Haldane limits via Lagrangian embeddings
30:future applications of Lagrangian/isotropic embeddings i
134:fermion. The Lagrangian
353:as a Lagrangian submanifold.
1077:CP
2438:, and the equations of motion following from the Lagrangian (
2442:-axis (the one orthogonal to the plane of the
2444:h follow from the Lagrangian
2467:a particular choice of coordinates the Lagrangian (31) may b
2469:canonical Lagrangian of the harmonic oscillator, but this i
3787:Then the e.o.m., which follows from Lagrangian (47), is:
4327:), is Lagrangian.
4389:orthogonal to the
4898:any 3 neighboring sites are orthogonal to each other. First o
4976:(3). Flag manifolds
4995:n the discretized Lagrangian
5102:is Lagrangian.
5182:orthogonal. Now we need
7263:g for various Lagrangian em-
7781:is Lagrangian and isometric.
7804:cally and, moreover, as a Lagrangian submanifold.
7977:, orthogonal with respect to the scalar product (
7995:C.2 The embedding is Lagrangian.
8017:orthogonal lines. This means, in
8047:Our statement is as follows: this embedding is Lagrangian. T
8713:are orthogonal to each other,
9087:CP
````

### TOOL CALL Bash  2026-12-18T05:17:11

````
command:
sed -n '4970,5110p;7960,8060p' dl/rev_bykov/1104.1419.txt | tr -s '\n' | head -200

description:
Read the flag-manifold sections of the extracted text
````

### TOOL RESULT  2026-12-18T05:17:11

````
F
3
(The
index 3 points out that this manifold is a homogeneous space o
f
SU
(3). Flag manifolds
for the group
SU
(
N
) are introduced in Appendix C.). We're now going to elaborat
e on this
simplest nontrivial example.
6.2.1 The
SU
(3)
case.
Let us rst reexamine the l.h.s. of (43). It is clear that the d
ifferent continuum limit,
described by (59), will no longer produce the r.h.s. of (43).
Thus, the question is what will
arise in the continuum limit. The discussion above indicate
s that it is natural to rst fo-
cus on arbitrary 3 consecutive sites. Then the kinetic term i
n the discretized Lagrangian
is the pull-back
J
t
of the following 1-form (hereafter we employ the homogeneou
s coordi-
nates):
J
Æ
i
dz
1
±
¯
z
1
z
1
±
¯
z
1
Å
i
dz
2
±
¯
z
2
z
2
±
¯
z
2
Å
i
dz
3
±
¯
z
3
z
3
±
¯
z
3
(60)
This is the Kähler current on the product
C
P
2
£
C
P
2
£
C
P
2
, and its divergence gives the
Kähler (symplectic) form:
dJ
Æ
­
.
(61)
We claim that on the submanifold
F
3
, described by (59), this 2-form is zero. We may even
formulate a slightly more general
6
Here we use homogeneous coordinates.
15
=====PAGEBLOCK=====
Observation 2.
The embedding
F
3
,
!
(
C
P
2
)
£
3
and more generally
F
N
,
!
(
C
P
N
¡
1
)
£
N
is Lagrangian.
The proof of this statement for
N
Æ
3 is presented in Appendix C, and for the moment
let us focus on the consequences of this fact. It follows that
J
j
F
)/
B
.
In what follows we will view the space
U
(
N
)/
U
(1)
N
as the space of
N
ordered lines
in
C
N
, orthogonal with respect to the scalar product (
a
,
b
)
´
N
P
i
Æ
1
a
¤
i
b
i
. One can check that
this is equivalent to the denition given above.
C.2 The embedding is Lagrangian.
Let
y
be a point of the complete ag, that is
y
´
{
x
1
,...,
x
N
}
is a set of
N
complex vectors (in
C
N
, i.e. with
N
components each) representing the
N
orthogonal lines. This means, in
particular, that each of the vectors is dened up to multipli
cation by a complex number,
````

### TOOL CALL Bash  2026-12-18T05:17:15

````
command:
sed -n '8060,8200p' dl/rev_bykov/1104.1419.txt | tr -d '\n' | head -c 3000; echo; grep -n "PAGEBLOCK" dl/rev_bykov/1104.1419.txt | awk -F: '$1>4900 && $1<8300' 

description:
Read the rest of Appendix C.2 of the Bykov paper
````

### TOOL RESULT  2026-12-18T05:17:15

````
PN¡1)£N.Clearly, the second statement is easier to verify. Indeed, sinceFNÆU(N)/U(1)N, itsdimension over the real numbers is dimFNÆN2¡N, whereas dimRCPN¡1Æ2(N¡1),and it follows that dim[(CPN¡1)£N]Æ2(N¡1)NÆ2dimFN.Let us now prove the rst statement for the special case ofNÆ3. It is straightfor-wardly generalized to the case of arbitraryN. WhenNÆ3 we have three vectors, whichwe will calla,b,c. The orthonormality conditions for these vectors looks as follows:ai¯biÆ0,ai¯ciÆ0,bi¯ciÆ0.(86)The symplectic form on the ambient space (CP2)£3is­Æ!FS(a)Å!FS(b)Å!FS(c),(87)25=====PAGEBLOCK=====meaning that in each term the Fubini-Study form should be taken in thea,
5074:=====PAGEBLOCK=====
5225:=====PAGEBLOCK=====
5776:=====PAGEBLOCK=====
6573:=====PAGEBLOCK=====
6841:=====PAGEBLOCK=====
7038:=====PAGEBLOCK=====
7222:=====PAGEBLOCK=====
7366:=====PAGEBLOCK=====
7642:=====PAGEBLOCK=====
7833:=====PAGEBLOCK=====
8196:=====PAGEBLOCK=====
````

### TOOL CALL Bash  2026-12-18T05:17:23

````
command:
python3 -I -c "
for t in ['UBB holds for every locally controlled gate in every dimension d, with at least d! solution orbits for almost every one',
'UBB holds for every locally controlled gate in every dimension d, and almost every such gate has at least d! solution orbits',
'UBB holds for every locally controlled gate in every d, with at least d! solution orbits for almost every such gate']:
    print(len(t), t)"

description:
Measure candidate title lengths
````

### TOOL RESULT  2026-12-18T05:17:23

````
119 UBB holds for every locally controlled gate in every dimension d, with at least d! solution orbits for almost every one
124 UBB holds for every locally controlled gate in every dimension d, and almost every such gate has at least d! solution orbits
115 UBB holds for every locally controlled gate in every d, with at least d! solution orbits for almost every such gate
````

### TOOL CALL Bash  2026-12-18T05:17:26

````
command:
python3 -I -c "
for t in ['UBB holds for every locally controlled gate in every d, with at least d! solution orbits for almost all of them',
'UBB holds for all locally controlled gates in every dimension d, with >= d! solution orbits for almost every one',
'UBB holds for all locally controlled gates in every d, and almost every such gate has at least d! solution orbits']:
    print(len(t), t)"

description:
Measure shorter title candidates
````

### TOOL RESULT  2026-12-18T05:17:26

````
111 UBB holds for every locally controlled gate in every d, with at least d! solution orbits for almost all of them
112 UBB holds for all locally controlled gates in every dimension d, with >= d! solution orbits for almost every one
113 UBB holds for all locally controlled gates in every d, and almost every such gate has at least d! solution orbits
````

### TOOL CALL Bash  2026-12-18T05:17:28

````
command:
python3 -I -c "
for t in ['UBB holds for all locally controlled gates in every d, with at least d! solution orbits for almost every one',
'UBB holds for all locally controlled gates in every d, almost every one having at least d! solution orbits']:
    print(len(t), t)"

description:
Measure two more title candidates
````

### TOOL RESULT  2026-12-18T05:17:28

````
108 UBB holds for all locally controlled gates in every d, with at least d! solution orbits for almost every one
106 UBB holds for all locally controlled gates in every d, almost every one having at least d! solution orbits
````

### TOOL CALL Edit  2026-12-18T05:17:33

````
replace_all:
False

file_path:
/WORK/out/result.json

old_string:
 "title_result": "UBB holds for every locally controlled gate in every dimension d, with at least d! solution orbits (sharp)",

new_string:
 "title_result": "UBB holds for all locally controlled gates in every d, with at least d! solution orbits for almost every one",
````

### TOOL RESULT  2026-12-18T05:17:33

````
The file /WORK/out/result.json has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:17:37

````
replace_all:
False

file_path:
/WORK/out/result.json

old_string:
For Haar-almost every controlled gate the solutions form at least d! orbits of the row-phase torus, their number has the parity of d!, and d! is attained for small diagonal gates. Separately, by the Idel-Wolf Sinkhorn form, every gate mapping one product-diagonal subspace span$\\{e_i\\otimes f_i\\}$ onto another has the property. This contains the earlier dressed diagonal and dressed Bell-diagonal families and gates of full operator Schmidt rank.

new_string:
For Haar-almost every controlled gate (outside a closed null set) the solutions form at least d! orbits of the row-phase torus and their number has the parity of d!, and the value d! is attained for small diagonal gates. Separately, by the Idel-Wolf Sinkhorn form, every gate mapping one product-diagonal subspace span$\\{e_i\\otimes f_i\\}$ onto another has the property. This contains the earlier dressed diagonal, swap-times-diagonal and dressed Bell-diagonal families, and also gates of full operator Schmidt rank.
````

### TOOL RESULT  2026-12-18T05:17:37

````
The file /WORK/out/result.json has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:17:44

````
replace_all:
False

file_path:
/WORK/out/result.json

old_string:
 "checker_note": "Theorems A, B, C and Proposition D are proved in proof.md. verify.py (standard library and numpy, about 3 s) checks the Lagrangian identity exactly. It certifies exact solutions of exact rational controlled gates for d = 2 to 6 (and 8 and 40 distinct orbits at d = 3 and 4), and phase vectors at d = 6 and 10, by exact-rational Newton-Kantorovich bounds without rerunning any search. Negative controls are included.",

new_string:
 "checker_note": "Theorems A, B, C and Proposition D are proved in proof.md. verify.py (standard library and numpy, about 3 s, with negative controls) checks the Lagrangian identity exactly and certifies, by exact-rational Newton-Kantorovich bounds without rerunning any search, exact solutions of exact rational controlled gates for d = 2 to 6, at least 8 and 40 distinct orbits at d = 3 and 4 (lower bounds, so parity is not tested), and phase vectors at d = 6 and 10, while the Euler characteristic d! and two family dimensions are printed only as labelled bookkeeping.",
````

### TOOL RESULT  2026-12-18T05:17:44

````
The file /WORK/out/result.json has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:17:46

````
replace_all:
False

file_path:
/WORK/out/result.json

old_string:
  "D. Bykov, Haldane limits via Lagrangian embeddings, arXiv:1104.1419, https://arxiv.org/abs/1104.1419, the flag-manifold embedding in (CP^{N-1})^N is Lagrangian (known ingredient)",

new_string:
  "D. Bykov, Haldane limits via Lagrangian embeddings, arXiv:1104.1419, https://arxiv.org/pdf/1104.1419, Observation 2 (Sec. 6.2.1) and App. C.2: the embedding of the flag manifold F_N into (CP^{N-1})^N by N orthogonal lines is Lagrangian, proved there for N = 3 and stated to generalize (known ingredient, Lemma 5 is proved independently)",
````

### TOOL RESULT  2026-12-18T05:17:46

````
The file /WORK/out/result.json has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:17:50

````
replace_all:
False

file_path:
/WORK/out/result.json

old_string:
  "Closest earlier result: Brahmachari et al. arXiv:2210.13307 Sec. III.2 (dressed diagonal gates, i.e. controlled gates with commuting V_i) and SBZ Sec. 6.1 (dressed Bell-diagonal gates). New: arbitrary non-commuting V_i, the sharp count of d! orbits, and the larger Theorem C family (dimension 936 against at most 180 at d = 6).",
  "Known ingredients: the Lagrangian flag embedding (Bykov arXiv:1104.1419), classical intersection theory, and the Idel-Wolf theorem (Theorem C is a direct corollary of it).",

new_string:
  "Closest earlier result: Brahmachari et al. arXiv:2210.13307 Sec. III.2 (dressed diagonal gates, i.e. controlled gates with commuting V_i, and swap times diagonal) and SBZ Sec. 6.1 (dressed Bell-diagonal gates). New: arbitrary non-commuting V_i, the count of at least d! orbits for almost every controlled gate with d! attained, and the larger Theorem C family (dimension 936 against at most 180 at d = 6, by a dimension formula).",
  "Known ingredients: the Lagrangian flag embedding (Bykov arXiv:1104.1419, Observation 2 and App. C.2), classical intersection theory, and the Idel-Wolf theorem (Theorem C is a direct corollary of it).",
````

### TOOL RESULT  2026-12-18T05:17:50

````
The file /WORK/out/result.json has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T05:17:51

````
command:
cd /WORK/out && python3 -I -c "
import json,sys
r=json.load(open(sys.argv[1]))
print(len(r['title_result']))
print(sorted(r.keys()))
print(r['result'].count('. '))
" result.json

description:
Validate result.json syntax and title length
````

### TOOL RESULT  2026-12-18T05:17:51

````
108
['builds_on', 'checker_note', 'claim', 'hold_reason', 'notes', 'open_part', 'result', 'software', 'sources', 'title_result', 'verdict']
7
````

## ASSISTANT  2026-12-18T05:17:55

result.json is updated: the title is 108 characters, the JSON parses and the result has 8 sentences. Now the Bykov source entry, the README wording (items 4 to 6) and the matching places in proof.md.

### TOOL CALL Edit  2026-12-18T05:18:00

````
replace_all:
False

file_path:
/WORK/out/sources.md

old_string:
    URL: https://arxiv.org/abs/1104.1419 (abstract, and the search-result excerpt stating that the embedding of the complete flag manifold into (CP^{N-1})^N by N mutually orthogonal lines is Lagrangian).
    Used: earlier source of the Lagrangian property in Lemma 5. Our proof of Lemma 5 is self-contained. The paper concerns spin chains and sigma models, not maximally entangled states or Lagrangian intersections.

new_string:
    URL: https://arxiv.org/abs/1104.1419 (abstract, work stage) and https://arxiv.org/pdf/1104.1419 (full text, opened in the revision stage, saved as `dl/rev_bykov/1104.1419.pdf`, text extracted and read as data).
    Used: Observation 2 in Sec. 6.2.1 states that the embedding of the flag manifold F_3 into (CP^2)^3, and more generally of F_N into (CP^{N-1})^N, is Lagrangian. Appendix C.1 describes F_N = U(N)/U(1)^N as the space of N ordered orthogonal lines in C^N. Appendix C.2 ("The embedding is Lagrangian") gives the dimension count dim (CP^{N-1})^N = 2 dim F_N and proves isotropy for N = 3, with the remark that the argument generalizes directly to every N. So this is an earlier source of the Lagrangian property in Lemma 5. Our proof of Lemma 5 is self-contained and covers every d. The paper concerns spin chains and sigma models, not maximally entangled states or Lagrangian intersections.
````

### TOOL RESULT  2026-12-18T05:18:00

````
The file /WORK/out/sources.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T05:18:04

````
command:
cd /WORK && grep -n "^C\.[0-9]\|^C$\|Appendix C\|Flag manifolds\|ag manifolds" dl/rev_bykov/1104.1419.txt | head; sed -n '7900,7960p' dl/rev_bykov/1104.1419.txt | tr '\n' ' ' | head -c 1500

description:
Confirm the appendix section numbering in Bykov
````

### TOOL RESULT  2026-12-18T05:18:04

````
123:C
130:C
206:C
239:C
246:C
339:of the paper. Last but not least, in Appendix C we prove that th
345:C
363:C
482:C
487:C
GL ( m ), which brings one ag to the other one: F 2 Æ F 1 g . However, some of the matrices g preserve a given ag. After a moment's thought one realizes that these are the upper trian gular matrices g 2 B (where B stands for the Borel subgroup, which we identify with the upp er triangular matrices). Indeed, for upper triangular g the right action ( v 1 ,..., v m ) ± g multiplies v 1 by a scalar, thus preserving V 1 , produces a linear combination of v 1 and v 2 instead of the original v 2 , thus leaving V 2 unaltered, etc. This means that the ag space F is homeomorphic to GL ( m )/
````

### TOOL CALL Edit  2026-12-18T05:18:06

````
replace_all:
False

file_path:
/WORK/out/sources.md

old_string:
Appendix C.1 describes F_N = U(N)/U(1)^N as the space of N ordered orthogonal lines in C^N.

new_string:
Appendix C, just before C.2, describes F_N = U(N)/U(1)^N as the space of N ordered orthogonal lines in C^N.
````

### TOOL RESULT  2026-12-18T05:18:06

````
The file /WORK/out/sources.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:08

````
replace_all:
False

file_path:
/WORK/out/sources.md

old_string:
Every file was saved under `dl/arxiv/` (triage) or `dl/web/` (work stage) and read as data only.

new_string:
Every file was saved under `dl/arxiv/` (triage), `dl/web/` (work stage) or `dl/rev_bykov/` (revision stage) and read as data only.
````

### TOOL RESULT  2026-12-18T05:18:08

````
The file /WORK/out/sources.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:10

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
The Lagrangian property of $U(d)/T$ in a product of projective spaces (stated by Bykov, arXiv:1104.1419, and reviewed by Bykov and Kuzovchikov, arXiv:2503.08646)

new_string:
The Lagrangian property of $U(d)/T$ in a product of projective spaces (Bykov, arXiv:1104.1419, Observation 2 in Sec. 6.2.1 and Appendix C.2, with the proof written out there for $d=3$, and reviewed by Bykov and Kuzovchikov, arXiv:2503.08646)
````

### TOOL RESULT  2026-12-18T05:18:10

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:13

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
- *Diagonal gates.* A diagonal gate $\sum_{ij}e^{\mathrm i\theta_{ij}}|ij\rangle\langle ij|$ preserves $\Delta_0$. With local dressing (Lemma 1) this recovers Brahmachari et al., arXiv:2210.13307, Sec. III.2.

new_string:
- *Diagonal gates.* A diagonal gate $D=\sum_{ij}e^{\mathrm i\theta_{ij}}|ij\rangle\langle ij|$ preserves $\Delta_0$. So does $SD$, because $S|ii\rangle=|ii\rangle$. With local dressing (Lemma 1) this recovers both cases of Brahmachari et al., arXiv:2210.13307, Sec. III.2 (dressed diagonal gates and swap times diagonal).
````

### TOOL RESULT  2026-12-18T05:18:13

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T05:18:15

````
command:
grep -n -i "SWAP" dl/arxiv/bra.txt | head -20

description:
Check what Brahmachari say about swap times diagonal
````

### TOOL RESULT  2026-12-18T05:18:15

````
57:V.3 $K_{D}(U)$ for fractional powers of swap
169:The maximum value is attained when for all $k$ , $\lambda_{k}=1/d^{2}$ , and are the operator equivalents of Bell states. The swap operator $S$ ( $S\ket{kl}=\ket{lk}$ ) achieves this value and is an important example of a maximally entangled unitary operator. However, $S$ is by far not the only unitary operator to achieve this value. If an unitary $U$ is such that $E(U)=E(S)$ , this may also be taken as the definition of dual-unitary operators.
271:where $S$ is the swap operator and $0\leq e_{p}(U)\leq 1$ . If $U$ is dual-unitary, $E(U)=E(S)$ and hence $e_{p}(U)=E(US)/E(S)$ . This is maximum and is equal to $1$ iff $US$ is also dual-unitary. In general if $U$ is dual-unitary, $US$ is defined to be $\Gamma$ -dual (or T-dual), as the partial transpose of the unitary is also unitary [11]. As the swap does not create any entanglement $e_{p}(S)=e_{p}(I)=0$ , however $E(S)$ is the maximum possible, that is the swap is a very nonlocal gate. A complementary quantity, the so-called gate-typicality $g_{t}(U)$ is useful in separating the nonlocals from the swap and is defined by $g_{t}(U)=\left(E(U)-E(US)+E(S)\right)/(2E(S))$ . This vanishes for $U$ that is local or identity and is maximum $=1$ only for the swap.
274:Returning to Fig. (2), the dual unitary gates lie on the upper boundary line, while the $\Gamma$ -dual make up the lower-boundary. The left boundary is the parabola containing all the fractional powers of swap, while the vertical right boundary connects the CNOT gate with its “swap partner” obtained by multiplying it with the swap gate. It is interesting that the $K_{D}(U)$ strongly correlated with these invariants and the “hottest” regions are in the vicinity of the dual-unitary upper-boundary and the “cool” ones are in the vicinity of the $\Gamma$ -dual and the locals.
346:Note though that while $\mathcal{D}$ is not dual-unitary (it is $\Gamma$ -dual), $S\mathcal{D}$ is, dual, where $S$ is the swap operator. Such operators have been extensively used in the study of dual-unitary circuits as they provide a simple family [10], and in fact are self-dual: $(S\mathcal{D})^{R}=S\mathcal{D}$ [11]. The swap $S$ itself is a dual-unitary operator and the UBB property clearly hold in this case, as any maximally entangled states $\ket{\Phi_0}$ , remains maximally entangled.
503:V.3 $K_{D}(U)$ for fractional powers of swap
505:Another family of unitary gates in $d\geq 2$ for which the lower-bound $K_{D}^{*}(U)$ is tight is that of fractional powers of swap defined as $S^{\alpha}=\cos(\pi\alpha/2)\,\mathbb{I}_{d^{2}}+i\sin(\pi\alpha/2)\,S;\,\alpha\in[0,1]$ .
514:to the maximum $K^{*}_{D}$ when $\alpha=1$ and the swap gate is dual unitary. Although in the examples above $K_{D}(U)=K_{D}^{*}(U)$ , it is important to note that such an equality does not hold in general. This is shown for a class of unitaries in the Appendix C.2 where $K_{D}(U)$ can be calculated analytically and is strictly larger than $K_{D}^{*}(U)$ .
````

### TOOL CALL Bash  2026-12-18T05:18:17

````
command:
sed -n '330,350p' dl/arxiv/bra.txt | cut -c1-900

description:
Read Brahmachari Sec. III.2 near the S D remark
````

### TOOL RESULT  2026-12-18T05:18:17

````
(20)

That is, the standard maximally entangled state $\ket{\Phi^+}$ along with a phase-decorated state $\ket{\Phi_1}$ , which is also maximally entangled, is one such required pair. In fact this can be generalized to provide a maximally entangled basis that remains maximally entangled under $\mathcal{D}$ . Let

 $\ket{W_{mn}}=\frac{1}{\sqrt{d}}\sum_{\ell=1}^{d}e^{2\pi im\ell/d}\ket{\ell,\ell+n}.$ 

(21)

This is a maximally entangled state and is the vectorization of $W_{mn}=T_{1}^{m}T_{2}^{-n}/\sqrt{d}$ where $T_{1}\ket{\ell}=e^{2\pi i\ell/d}\ket{\ell}$ and $T_{2}\ket{\ell}=\ket{\ell+1}$ are the clock-and-shift operators or generalized Pauli matrices. However,

 $\mathcal{D}\ket{W_{mn}}=\frac{1}{\sqrt{d}}\sum_{\ell=1}^{d}e^{2\pi im\ell/d}e^{i\phi_{\ell,\ell+n}}\ket{\ell,\ell+n}$ 

(22)

is also a maximally entangled state. This is the vectorization of $T_{1}^{m}T_{2}^{-n}\mathcal{D}_{n}/\sqrt{d}$ , where $\mathcal{D}_{n}=\text{diag}\{e^{i\phi_{1,1+n}},\cdots,e^{i\phi_{d,d+n}}\}$ .

Note though that while $\mathcal{D}$ is not dual-unitary (it is $\Gamma$ -dual), $S\mathcal{D}$ is, dual, where $S$ is the swap operator. Such operators have been extensively used in the study of dual-unitary circuits as they provide a simple family [10], and in fact are self-dual: $(S\mathcal{D})^{R}=S\mathcal{D}$ [11]. The swap $S$ itself is a dual-unitary operator and the UBB property clearly hold in this case, as any maximally entangled states $\ket{\Phi_0}$ , remains maximally entangled.
Therefore we have at least $d^{2}$ orthonormal maximally entangled states $\ket{W_{mn}}$ that are such that
 $S\mathcal{D}\ket{W_{mn}}=\ket{W'_{mn}}$ ,
where
````

## ASSISTANT  2026-12-18T05:18:20

Brahmachari Sec. III.2 does treat $S\mathcal D$ (swap times diagonal), so item 6 is right. Now the README.

### TOOL CALL Edit  2026-12-18T05:18:22

````
replace_all:
False

file_path:
/WORK/out/README.md

old_string:
That class contains the dressed diagonal and dressed Bell-diagonal gates, the only families settled before for non-prime-power $d$.

new_string:
That class contains the dressed diagonal gates, swap times diagonal gates and dressed Bell-diagonal gates. These are the families settled for non-prime-power $d$ in the literature we found.
````

### TOOL RESULT  2026-12-18T05:18:22

````
The file /WORK/out/README.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:24

````
replace_all:
False

file_path:
/WORK/out/README.md

old_string:
```
cd out
python3 -I verify.py      # about 3 s, prints CLAIM 1..5: PASS, exits 0
```

`verify.py` uses only the standard library and numpy.

new_string:
From inside the deliverable folder (named `out/` in the working copy and `submission/` in the release):

```
python3 -I verify.py      # about 3 s, prints CLAIM 1..5: PASS, exits 0
```

`verify.py` finds `certs/` relative to its own path, so `python3 -I path/to/verify.py` also works from any other folder. It uses only the standard library and numpy.
````

### TOOL RESULT  2026-12-18T05:18:24

````
The file /WORK/out/README.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:29

````
replace_all:
False

file_path:
/WORK/out/README.md

old_string:
- Brahmachari et al. (arXiv:2210.13307, Sec. III.2) prove UBB for dressed diagonal gates, which are controlled gates with commuting $V_i$. Cohen–Yu (arXiv:1211.5201) put all Schmidt-rank-2 gates into that class. SBZ (arXiv:2612.09574, Sec. 6.1) cover dressed Bell-diagonal gates.
- Theorem A allows arbitrary, non-commuting $V_i$. Theorems B and D add the sharp orbit count.
- Theorem C contains both earlier families and is much larger. It is a direct corollary of Idel–Wolf and is listed as such.
- Known ingredients: the Lagrangian flag embedding (Bykov, arXiv:1104.1419), classical intersection theory, and Idel–Wolf.

new_string:
- Brahmachari et al. (arXiv:2210.13307, Sec. III.2) prove UBB for dressed diagonal gates, which are controlled gates with commuting $V_i$, and for swap times diagonal gates. Cohen–Yu (arXiv:1211.5201) put all Schmidt-rank-2 gates into the diagonal class. SBZ (arXiv:2612.09574, Sec. 6.1) cover dressed Bell-diagonal gates. These are the families settled for non-prime-power $d$ in the literature we found.
- Theorem A allows arbitrary, non-commuting $V_i$. Theorem B and Proposition D add the orbit count. It holds for almost every controlled gate (outside a closed Haar-null set), and the value $d!$ is attained. For degenerate gates (for example all $V_i$ equal) the solution set can be a continuum, and no count is claimed.
- Theorem C contains all three earlier families and is much larger. It is a direct corollary of Idel–Wolf and is listed as such.
- Known ingredients: the Lagrangian flag embedding (Bykov, arXiv:1104.1419, Observation 2 and Appendix C.2, proof written out there for $N=3$), classical intersection theory, and Idel–Wolf.
````

### TOOL RESULT  2026-12-18T05:18:29

````
The file /WORK/out/README.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:35

````
replace_all:
False

file_path:
/WORK/out/README.md

old_string:
(Proof: `proof.md` Lemmas 4–6. Exact rational check of $\omega|_{TF}=0$ and of $\dim TF=d(d-1)$ for $d=2,\dots,6$, with a negative control.)

new_string:
(Proof: `proof.md` Lemmas 4–6. Exact rational check of $\omega|_{TF}=0$ and of $\dim TF=d(d-1)$ for $d=2,\dots,6$, with a negative control. The value $\chi(F)=d!$ is proved in Lemma 6. The checker only prints the recursion, labelled as bookkeeping.)
````

### TOOL RESULT  2026-12-18T05:18:35

````
The file /WORK/out/README.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:38

````
replace_all:
False

file_path:
/WORK/out/README.md

old_string:
(Proof: `proof.md` Sec. 4. Check: 8 pairwise distinct certified orbits at $d=3$ and 40 at $d=4$ for exact rational gates. All $d!$ permutation frames are certified nondegenerate for exact diagonal gates at $d=3,4$.)

new_string:
(Proof: `proof.md` Sec. 4. Check: 8 pairwise distinct certified orbits at $d=3$ and 40 at $d=4$ for exact rational gates. These are lower bounds from a search, so they illustrate $N\ge d!$ but cannot test the parity. All $d!$ permutation frames are certified nondegenerate for exact diagonal gates at $d=3,4$. A numerical check confirms the identity used in the proof of Proposition D, and the uncorrected formula fails it as a negative control.)
````

### TOOL RESULT  2026-12-18T05:18:38

````
The file /WORK/out/README.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:39

````
replace_all:
False

file_path:
/WORK/out/README.md

old_string:
(Check: tangent ranks and Schmidt ranks, numerical with gaps shown.)

new_string:
(Check: tangent rank 216 and the Schmidt ranks are computed numerically, with gaps shown. The dimensions 936 and 180 are formulas, printed by the checker as bookkeeping and not computed.)
````

### TOOL RESULT  2026-12-18T05:18:39

````
The file /WORK/out/README.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T05:18:43

````
command:
cd /WORK/out && grep -n "two families\|both earlier\|5d\^2\|Claim 5\|Claim 1\|sharp" proof.md README.md

description:
Find remaining phrases to update in proof.md and README
````

### TOOL RESULT  2026-12-18T05:18:43

````
proof.md:7:- Theorem C (a short corollary of the Idel–Wolf Sinkhorn form) covers every gate that maps one product-diagonal subspace $\mathrm{span}\{e_i\otimes f_i\}$ onto another. This class contains the two families that were known before, the dressed diagonal gates and the dressed Bell-diagonal gates.
proof.md:52:(Equivalently, $F$ is the level set $\{\sum_iP_{\alpha_i}=I\}$ of the moment map of the diagonal $U(d)$ action at a central value. The direct computation above is all that is used. Claim 1 of `verify.py` checks the identity $\omega(\xi^X,\xi^Y)=0$ exactly in rational arithmetic for $d=2,\dots,6$, and checks that the tangent space has dimension $d(d-1)$. As a negative control it checks that $\omega\neq0$ at a tuple that is not orthogonal.)
proof.md:110:Claim 3 of `verify.py` illustrates Theorem B on exact rational gates. It certifies 8 pairwise distinct orbits at $d=3$ (at least $3!=6$) and 40 pairwise distinct orbits at $d=4$ (at least $4!=24$). These are lower bounds on $N$ from a search, and the search does not claim to have found all orbits. So they illustrate $N\ge d!$ but cannot test the parity statement $N\equiv d!\pmod 2$, which rests on the proof alone. For Proposition D, Claim 3 also certifies that, for an exact rational diagonal controlled gate at $d=3$ and $d=4$, the $d!$ permutation frames are nondegenerate zeros (transverse intersection points). As a numerical sanity check only (`src/sharp.py`, not part of the proof), random-start searches for $V_i=\exp(\mathrm i\varepsilon c_iH)$ found exactly $6$ orbits at $d=3$ for $\varepsilon\in\{0.05,0.3,1\}$ (600 starts) and exactly $24$ at $d=4$ for $\varepsilon=0.05$ (3000 starts), all of them permutation frames.
proof.md:124:- *Full operator Schmidt rank.* $U=W\oplus U'$, with $U'$ arbitrary on $\Delta_0^\perp$, can have full operator Schmidt rank $d^2$. Claim 5 finds rank 36 for a random example at $d=6$. Controlled gates have operator Schmidt rank at most $d$.
proof.md:147:- *New here.* Theorem A removes the commutativity: the $V_i$ are arbitrary. At $d=6$ the undressed controlled family has dimension $216$, and the earlier families are smooth images of manifolds of dimension $5d^2=180$ (Claim 5). So almost every controlled gate lies outside them.
proof.md:148:- *Also new.* Theorem B gives the count of at least $d!$ row-phase orbits for generic controlled gates, and Proposition D shows that $d!$ is attained. Theorem C extends both earlier families to the $936$-dimensional family $W\oplus U'$ at $d=6$, which also contains gates of full operator Schmidt rank.
README.md:15:5. **Size.** At $d=6$ the undressed controlled family has dimension $216$ and the family $W\oplus U'$ has dimension $936$. The earlier settled families are smooth images of manifolds of dimension $5d^2=180$. Controlled gates have operator Schmidt rank at most $d$, while $W\oplus U'$ reaches full rank $36$. (Check: tangent rank 216 and the Schmidt ranks are computed numerically, with gaps shown. The dimensions 936 and 180 are formulas, printed by the checker as bookkeeping and not computed.)
README.md:27:To regenerate the certificates (optional): `python3 -I src/search.py frames 1`, `... one 2`, `... phase 3`, `... many 11 3 400`, `... many 12 4 1500 120`. Then merge `runs/many_d3_seed11.json` and `runs/many_d4_seed12.json` into `certs/controlled_many.json` (a JSON list of the two). `src/sharp.py` is the numerical sanity test for Proposition D (not part of any proof).
````

### TOOL CALL Edit  2026-12-18T05:18:48

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
This class contains the two families that were known before, the dressed diagonal gates and the dressed Bell-diagonal gates.

new_string:
This class contains the three families settled before in the literature we found: the dressed diagonal gates, the swap times diagonal gates and the dressed Bell-diagonal gates.
````

### TOOL RESULT  2026-12-18T05:18:48

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:50

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
- *Closest earlier results.* Brahmachari et al. (arXiv:2210.13307, Sec. III.2) prove UBB for dressed diagonal gates in every $d$.

new_string:
- *Closest earlier results.* Brahmachari et al. (arXiv:2210.13307, Sec. III.2) prove UBB for dressed diagonal gates and for swap times diagonal gates in every $d$.
````

### TOOL RESULT  2026-12-18T05:18:50

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:52

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
and the earlier families are smooth images of manifolds of dimension $5d^2=180$ (Claim 5). So almost every controlled gate lies outside them.

new_string:
and the earlier families are smooth images of manifolds of dimension $5d^2=180$ (local unitaries $U(d)^4$ times a $d^2$-torus of phases). Claim 5 computes the rank $216$ and prints $180$ only as a formula. So almost every controlled gate lies outside the earlier families.
````

### TOOL RESULT  2026-12-18T05:18:52

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:54

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
- *Also new.* Theorem B gives the count of at least $d!$ row-phase orbits for generic controlled gates, and Proposition D shows that $d!$ is attained. Theorem C extends both earlier families to the $936$-dimensional family $W\oplus U'$ at $d=6$,

new_string:
- *Also new.* Theorem B gives the count of at least $d!$ row-phase orbits for controlled gates outside a closed Haar-null set, and Proposition D shows that $d!$ is attained. No count is claimed for the degenerate gates in that null set (for example, all $V_i$ equal gives a continuum of solutions). Theorem C extends all three earlier families to the $936$-dimensional family $W\oplus U'$ at $d=6$ (dimension $\dim U(6)+\dim U(30)=36+900$),
````

### TOOL RESULT  2026-12-18T05:18:54

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Edit  2026-12-18T05:18:57

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
the $d!$ permutation frames are nondegenerate zeros (transverse intersection points). As a numerical sanity check only

new_string:
the $d!$ permutation frames are nondegenerate zeros (transverse intersection points). It also checks numerically, at a random frame with $d=4$ and $\varepsilon=0.37$, the identity $\langle V_j\alpha_j,V_i\alpha_i\rangle=\mathrm i\varepsilon\delta_{ij}g_{ij}$ with $g_{ij}$ as defined above, and that the formula without the factor $H$ fails it (negative control). As a further numerical sanity check only
````

### TOOL RESULT  2026-12-18T05:18:57

````
The file /WORK/out/proof.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

## ASSISTANT  2026-12-18T05:19:01

The text edits are done. Next I'll rerun the checker, run one fresh prior-work search as the folder rules require before finishing, and update the log.

### TOOL CALL Bash  2026-12-18T05:19:02

````
command:
python3 -I verify.py > check_output.txt; echo "exit $?"; cat check_output.txt; find . -name __pycache__ -type d; date -u

description:
Rerun the checker and save its output
````

### TOOL RESULT  2026-12-18T05:19:05

````
exit 0
CLAIM 1: PASS  omega = 0 on T F exactly and dim T F = d(d-1) for d=2..6; negative control omega != 0: True; [bookkeeping, not tested: chi(F_d) = d! = [1, 2, 6, 24, 120, 720] from the recursion proved in proof.md Lemma 6]
CLAIM 2: PASS  d=2 certified r=8.1e-16; d=3 certified r=2.6e-16; d=4 certified r=3.9e-16; d=5 certified r=4.4e-16; d=6 certified r=1.0e-15; calibration Fourier input exact: True, identity input fails (output rank 3): True
CLAIM 3: PASS  d=3: 8 certified pairwise-distinct orbits (need >= 6, a lower bound from a search, parity not tested); d=4: 40 certified pairwise-distinct orbits (need >= 24, a lower bound from a search, parity not tested); diagonal gate d=3: 6 of 6 permutation frames are exact nondegenerate zeros; diagonal gate d=4: 24 of 24 permutation frames are exact nondegenerate zeros; Prop D identity with g = <a_j, H E a_i> holds to 2.0e-16 (numerical); negative control: the formula without H is off by 4.7e-01
CLAIM 4: PASS  d=6 certified r=5.2e-15; d=10 certified r=2.3e-15; negative control (W^T with the same z) rejected: True (residual image 3.10e+00)
CLAIM 5: PASS  controlled family dim 216 (computed tangent rank, smallest sing. value 1.000); operator Schmidt rank (computed): controlled 6, W(+)U' 36 (smallest sing. value 0.027); negative control: diagonal family tangent rank 36; [bookkeeping, formulas not computed: W(+)U' family dim 936, earlier families dim <= 180]
ALL PASS
Fri Dec 18 05:19:05 UTC 2026
````

### TOOL CALL WebSearch  2026-12-18T05:19:06

````
query:
controlled unitary maximally entangled input maximally entangled output every dimension UBB conjecture 2026

mode:
standard
````

### TOOL RESULT  2026-12-18T05:19:12

````
Web search results for query: "controlled unitary maximally entangled input maximally entangled output every dimension UBB conjecture 2026"

Links: [{"title":"Dual unitaries as maximizers of the distance to local product gates","url":"https://arxiv.org/pdf/2210.13307"},{"title":"Maximally entangled states are non-displaceable in prime-power local dimensions","url":"https://arxiv.org/pdf/2612.09574"},{"title":"Quantifying Entangling Power of Controlled Unitary Gates","url":"https://arxiv.org/pdf/2608.21105"},{"title":"Construction of perfect tensors using biunimodular vectors","url":"https://arxiv.org/pdf/2309.01504"},{"title":"Entanglement cost and entangling power of bipartite unitary and permutation operators","url":"https://arxiv.org/pdf/1507.05260"},{"title":"Entangling and assisted entangling power of bipartite unitary operations","url":"https://arxiv.org/pdf/1604.05788"},{"title":"Constructions of Unextendible Maximally Entangled Bases in ℂd ⊗ ℂd′","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5816675/"},{"title":"All maximally entangling unitary gates","url":"https://arxiv.org/pdf/1108.4073"},{"title":"Unextendible maximally entangled bases","url":"https://arxiv.org/pdf/0911.4090"},{"title":"Unextendible maximally entangled bases in dxd","url":"https://arxiv.org/pdf/1409.5019"}]

The UBB conjecture is still open for general dimensions, though a recent preprint reports a proof for prime-power dimensions.

- **The conjecture:** For a bipartite unitary on C^d ⊗ C^d, there should be a pair of maximally entangled states, one input and one output, with the unitary mapping one to the other. The UBB conjecture (UBB stands for U times Bell state is Bell state) states that for a bipartite unitary operator U on C^d ⊗ C^d, there always exists a pair of maximally entangled states.
- **Known cases:** For d=2, the UBB property is already proven valid in general. It is unsurprising that such a basic property as UBB has in fact been discussed earlier, however it is surprising that it remains, to the best of our knowledge, unproven (or contradicted) in general for d>2.
- **Recent result (arXiv 2612.09574):** The preprint argues that no bipartite unitary can create an entanglement ceiling in prime-power local dimension. The snippets I saw don't show the full proof, so treat this as a preprint claim until it is peer-reviewed or independently checked.
- **Controlled unitaries:** I found no direct link between the UBB conjecture and controlled-unitary results. The controlled-unitary papers I saw concern entangling power, for example one showing that there will always exist a |q_2⟩ that will lead to a maximally entangled state iff the unitary operator U is traceless for two-qubit controlled gates.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
````

## ASSISTANT  2026-12-18T05:19:21

The fresh search found nothing new on controlled gates. Its results were the known sources plus unrelated entangling-power papers. Now the log entries and the closing checks.

### TOOL CALL Bash  2026-12-18T05:19:22

````
command:
date -u +%Y-%m-%dT%H:%M:%SZ

description:
Get current UTC time for the log
````

### TOOL RESULT  2026-12-18T05:19:22

````
2026-12-18T05:19:22Z
````

### TOOL CALL Edit  2026-12-18T05:19:24

````
replace_all:
False

file_path:
/WORK/out/log.md

old_string:
Both counts are at least d! and have the parity of d!, as the intersection-number argument predicts.

new_string:
Both counts are at least d! and have the parity of d!, as the intersection-number argument predicts. [Correction added in the revision stage at 2026-12-18T05:19:22Z: these counts are lower bounds from a search, so they illustrate N >= d! but say nothing about the parity of N. See the revision log below.]
````

### TOOL RESULT  2026-12-18T05:19:24

````
The file /WORK/out/log.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T05:19:36

````
command:
cat >> log.md <<'EOF'

# Log PC-90131 revision stage

- 2026-12-18T05:14:40Z Read review.md (referee verdict CANDIDATE, partial result, no fatal problem, six minor problems to fix).
- 2026-12-18T05:17:04Z (time taken right after these edits) Item 1: fixed the definition in Proposition D of proof.md to g_ij = <alpha_j, H E(eps delta_ij H) alpha_i>, so that <V_j alpha_j, V_i alpha_i> = i eps delta_ij g_ij and g_ij(A,0) = <alpha_j, H alpha_i>. Spelled out the identity e^{iY} = I + iY E(Y) at that step, and why the permutation frames are zeros. Item 3: in verify.py the chi recursion of Claim 1 and the dimensions 936 and 180 of Claim 5 are now removed from the pass condition or labelled "bookkeeping, not tested" in the docstrings and in the printed lines. Claim 3 now prints that its counts are lower bounds and that parity is not tested. Added to Claim 3 a numerical check of the corrected Proposition D identity at a random frame (d = 4, eps = 0.37, error 2.0e-16), with the uncorrected formula as a negative control (error 4.7e-01). The verify.py header now says it runs from the deliverable folder (out/, released as submission/) or from anywhere. Reran verify.py: all 5 claims PASS in 2.9 s.
- 2026-12-18T05:17:04Z Item 5: downloaded the full text of Bykov arXiv:1104.1419 (PDF) into the new folder dl/rev_bykov/ with the generic User-Agent, extracted the text with scripts/pdftext.py and read it as data. Observation 2 (Sec. 6.2.1) states that F_N embedded in (CP^{N-1})^N by N orthogonal lines is Lagrangian. Appendix C.2 proves it for N = 3 and says it generalizes directly. The citation now rests on the paper body, and sources.md, proof.md, README.md and result.json cite these places. Checked Brahmachari Sec. III.2 again (dl/arxiv/bra.txt): it also treats S D (swap times diagonal).
- 2026-12-18T05:19:05Z Items 2, 4, 6 and follow-ups. result.json title is now "UBB holds for all locally controlled gates in every d, with at least d! solution orbits for almost every one" (108 characters), and the result, checker_note and notes say "outside a closed Haar-null set" and "lower bounds, parity not tested". README Reproduce now says to run from inside the deliverable folder (out/ here, submission/ in the release) and that verify.py also runs from anywhere. README and proof.md now say "the families settled for non-prime-power d in the literature we found" and list swap times diagonal (Brahmachari Sec. III.2, contained in Theorem C). proof.md Sec. 4 no longer suggests that the search counts test parity, and Sec. 7 says that no count is claimed for degenerate gates. Reran verify.py: exit 0, ALL PASS, saved check_output.txt.
- 2026-12-18T05:19:22Z Fresh prior-work web search (generic query on controlled unitaries and maximally entangled inputs and outputs in every dimension). It returned only known sources (2210.13307, 2612.09574, 2608.21105) and unrelated papers on entangling power and maximally entangled bases. No public proof of UBB for controlled gates. Verdict stays CANDIDATE (partial result).
EOF
grep -n ";" README.md proof.md sources.md log.md | grep -v '^\S*:[0-9]*:.*```' | head; python3 -I -c "
import json,sys
r=json.load(open(sys.argv[1]))
def walk(x):
    if isinstance(x,str):
        if ';' in x: print('SEMI', x[:80])
    elif isinstance(x,list):
        [walk(y) for y in x]
    elif isinstance(x,dict):
        [walk(y) for y in x.values()]
walk(r); print('json ok')
" result.json

description:
Append revision log entries and check for semicolons
````

### TOOL RESULT  2026-12-18T05:19:36

````
json ok
````

### TOOL CALL Edit  2026-12-18T05:19:41

````
replace_all:
False

file_path:
/WORK/out/sources.md

old_string:
None found a proof of UBB for controlled gates, for gates preserving a product-diagonal subspace, or for the non-prime-power case in general.

new_string:
None found a proof of UBB for controlled gates, for gates preserving a product-diagonal subspace, or for the non-prime-power case in general. One more generic web search in the revision stage (2026-12-18T05:19Z, controlled unitaries and maximally entangled inputs and outputs in every dimension) returned only sources already listed here and unrelated papers on entangling power and maximally entangled bases.
````

### TOOL RESULT  2026-12-18T05:19:41

````
The file /WORK/out/sources.md has been updated successfully. (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-18T05:19:43

````
command:
python3 -I -c "
import json,sys
r=json.load(open(sys.argv[1]))
s=r['result']
print('backslash-comma' , '\\\\,' in s, 'double-backslash', '\\\\\\\\' in s)
print(r['title_result'])
" result.json && grep -c ";" README.md proof.md sources.md log.md; find . -name __pycache__; ls -la; du -sh runs certs

description:
Check result text rules, semicolons and folder state
````

### TOOL RESULT  2026-12-18T05:19:43

````
backslash-comma False double-backslash False
UBB holds for all locally controlled gates in every d, with at least d! solution orbits for almost every one
README.md:0
proof.md:0
sources.md:0
log.md:0
total 124
drwxrwxr-x 6 user user  4096 Dec 18 05:19 .
drwxrwxr-x 6 user user  4096 Dec 18 05:14 ..
-rw-rw-r-- 1 user user  6280 Dec 18 05:18 README.md
drwxrwxr-x 2 user user  4096 Dec 18 04:48 certs
-rw-rw-r-- 1 user user  1425 Dec 18 05:19 check_output.txt
-rw-rw-r-- 1 user user 12385 Dec 18 05:19 log.md
drwxrwxr-x 2 user user  4096 Dec 18 04:30 num
-rw-rw-r-- 1 user user 27733 Dec 18 05:18 proof.md
-rw-rw-r-- 1 user user  6926 Dec 18 05:17 result.json
drwxrwxr-x 2 user user  4096 Dec 18 04:48 runs
-rw-rw-r-- 1 user user  7325 Dec 18 05:19 sources.md
drwxrwxr-x 2 user user  4096 Dec 18 05:02 src
-rw-rw-r-- 1 user user 26074 Dec 18 05:16 verify.py
40K	runs
68K	certs
````

### TOOL CALL Read  2026-12-18T05:19:46

````
file_path:
/WORK/out/proof.md

offset:
92

limit:
10
````

### TOOL RESULT  2026-12-18T05:19:46

````
92	**Proposition D (the bound $d!$ is attained).** Let $H=\mathrm{diag}(\lambda_1,\dots,\lambda_d)$ with distinct real $\lambda_k$, and let $c_0,\dots,c_{d-1}$ be distinct reals. Put $V_i(\varepsilon)=\exp(\mathrm i\varepsilon c_iH)$. There is $\varepsilon_0>0$ such that for $0<|\varepsilon|<\varepsilon_0$ the following holds. The solutions for $C_0(\varepsilon)=\sum_i|i\rangle\langle i|\otimes V_i(\varepsilon)$ are exactly the $d!$ row-phase orbits of the permutation matrices (rows $\alpha_i=e_{\sigma(i)}$), and $F$ meets $\phi_\varepsilon^{-1}(F)$ transversally. Hence, for every $d$, the minimum of $N$ over controlled gates with transverse intersection is exactly $d!$.
93	
94	*Proof.* Put $\delta_{ij}=c_i-c_j\neq0$ for $i\neq j$, and let $E(Y)=\sum_{k\ge0}(\mathrm iY)^k/(k+1)!$, an entire function of a matrix with $E(0)=I$ and $\mathrm i Y E(Y)=e^{\mathrm iY}-I$. For $A\in U(d)$ with rows $\alpha_i$ and $(A,\varepsilon)\in U(d)\times\mathbb R$, define
95	$$g_{ij}(A,\varepsilon)=\langle\alpha_j,H\,E(\varepsilon\delta_{ij}H)\,\alpha_i\rangle\qquad(i<j).$$
96	This is smooth in $(A,\varepsilon)$. Under $A\mapsto DA$ it is multiplied by a phase, so $|g_{ij}|$ is a function on $F\times\mathbb R$. Since $V_j^\dagger V_i=e^{\mathrm i\varepsilon\delta_{ij}H}=I+\mathrm i\varepsilon\delta_{ij}H\,E(\varepsilon\delta_{ij}H)$ (the identity for $E$ with $Y=\varepsilon\delta_{ij}H$) and $\langle\alpha_j,\alpha_i\rangle=0$,
97	$$\langle V_j\alpha_j,V_i\alpha_i\rangle=\langle\alpha_j,e^{\mathrm i\varepsilon\delta_{ij}H}\alpha_i\rangle=\mathrm i\varepsilon\delta_{ij}\,g_{ij}(A,\varepsilon).$$
98	So for $\varepsilon\neq0$ the solutions are exactly the zeros of $g(\cdot,\varepsilon)$ (Lemma 3). The permutation matrices are zeros for every $\varepsilon$, because $H\,E(\varepsilon\delta_{ij}H)$ is diagonal, so it maps $e_{\sigma(i)}$ to a multiple of $e_{\sigma(i)}$, which is orthogonal to $e_{\sigma(j)}$.
99	
100	*At $\varepsilon=0$.* Since $E(0)=I$, $g_{ij}(A,0)=\langle\alpha_j,H\alpha_i\rangle$. If all these vanish for $i\neq j$, then $H\alpha_i=\sum_j\langle\alpha_j,H\alpha_i\rangle\alpha_j=\langle\alpha_i,H\alpha_i\rangle\alpha_i$. So every $\alpha_i$ is an eigenvector of $H$, and since the eigenvalues are distinct, $\alpha_i\in\mathbb C e_{\sigma(i)}$ for a permutation $\sigma$. Hence the zeros of $g(\cdot,0)$ in $F$ are the $d!$ points $x_\sigma$ given by the permutation frames.
101
````

### TOOL CALL Edit  2026-12-18T05:19:49

````
replace_all:
False

file_path:
/WORK/out/proof.md

old_string:
If all these vanish for $i\neq j$, then

new_string:
If all these vanish for $i<j$, they vanish for all $i\neq j$, since $\langle\alpha_i,H\alpha_j\rangle=\overline{\langle\alpha_j,H\alpha_i\rangle}$ for Hermitian $H$. Then
````

### TOOL RESULT  2026-12-18T05:19:49

````
The file /WORK/out/proof.md has been updated successfully.
````

### TOOL CALL Bash  2026-12-18T05:19:50

````
command:
grep -c ";" proof.md; date -u +%Y-%m-%dT%H:%M:%SZ

description:
Recheck semicolons and get the time
````

### TOOL RESULT  2026-12-18T05:19:50

````
0
2026-12-18T05:19:50Z
````

### TOOL CALL Bash  2026-12-18T05:19:54

````
command:
cat >> log.md <<'EOF'
- 2026-12-18T05:19:50Z Proofread Proposition D once more. Added one justification step: g_ij is defined for i < j only, and vanishing for i > j follows by conjugation because H is Hermitian. Checked that no prose file contains a semicolon, that result.json parses and its title has 108 characters, and that no __pycache__ folder is left. check_output.txt is from the 05:19:05Z run (no code changed since). Final verdict CANDIDATE (partial result).
EOF
tail -3 log.md | cut -c1-120

description:
Append final revision log entry
````

### TOOL RESULT  2026-12-18T05:19:54

````
- 2026-12-18T05:19:05Z Items 2, 4, 6 and follow-ups. result.json title is now "UBB holds for all locally controlled gate
- 2026-12-18T05:19:22Z Fresh prior-work web search (generic query on controlled unitaries and maximally entangled inputs
- 2026-12-18T05:19:50Z Proofread Proposition D once more. Added one justification step: g_ij is defined for i < j only,
````

## ASSISTANT  2026-12-18T05:19:57

DONE CANDIDATE
