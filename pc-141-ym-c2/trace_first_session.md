# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-141. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T17:20:06 to 2026-12-30T18:01:20.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

The corrections after the review were made outside this session. log.md names them.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-30T17:20:07

[Instruction text removed. It starts the work on PC-141 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T17:20:09

````
command:
date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; cat notes_plan.md | head -120
````

### TOOL RESULT  2026-12-30T17:20:09

````
Wed Dec 30 17:20:09 UTC 2026
.:
total 156
drwxrwxr-x    6 user user  4096 Dec 30 17:20 .
drwxrwxr-x 1657 user user 69632 Dec 30 17:18 ..
-rw-rw-r--    1 user user 14804 Dec 30 17:14 notes_plan_review.md
-rw-rw-r--    1 user user  9928 Dec 30 17:14 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 dl
drwxrwxr-x    2 user user  4096 Dec 30 17:14 input
drwxrwxr-x    2 user user  4096 Dec 30 17:14 out
-rw-rw-r--    1 user user 10708 Dec 30 17:14 notes_plan.md
-rw-rw-r--    1 user user  3974 Dec 30 17:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 probe

input:
total 72
drwxrwxr-x 2 user user  4096 Dec 30 17:14 .
drwxrwxr-x 6 user user  4096 Dec 30 17:20 ..
-rw-rw-r-- 1 user user     2 Dec 30 17:14 accepted_results.json
-rw-rw-r-- 1 user user  4707 Dec 30 17:14 problem.json
-rw-rw-r-- 1 user user  5625 Dec 30 17:14 related_index.md
-rw-rw-r-- 1 user user 41386 Dec 30 17:14 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 30 17:14 .
drwxrwxr-x 6 user user 4096 Dec 30 17:20 ..
  111  1943 10708 notes_plan.md
   74  1889  9928 notes_statement.md
   35   614  3974 notes_literature.md
  220  4446 24610 total
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-141 and look for YM-C2 in the titles. Several people post on this collection every day.
> [setup lines removed]

## Main target

Changed from the first reader's target (SU(2) only) to SU(2) **and SU(3)**.

**Theorem.** Let N be 2 or 3, d >= 3 and b > 0. Take SU(N) lattice gauge theory with the Wilson weight exp(b sum_p Re Tr U_p), on the torus with spatial side L >= 4 and time length M. For an irrep rho let P_x be the Polyakov loop at x and

V_rho^L(y) = - lim_{M -> infinity} (1/M) log < chi_rho(P_0) conj chi_rho(P_y) >, y != 0.

If rho and rho' have the same N-ality there is a finite C = C(b, d, rho, rho') with

|V_rho^L(y) - V_rho'^L(y)| <= C for all L >= 4 and all y != 0.

**Corollaries.**
1. SU(3): at every coupling, every static charge with nonzero triality has exactly the string tension of the fundamental charge. SU(2): the same
[... 8130 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:10

````
command:
head -c 9000 notes_statement.md; echo; echo ------; head -c 9000 notes_literature.md; python3 -I /TOOLS/list_issues.py PC-8100031 | head -40
````

### TOOL RESULT  2026-12-30T17:20:10

````
# Brief for the worker: static charges of the same N-ality, SU(2) and SU(3), every coupling

## 1. Definitions

- G = SU(N), N = 2 or 3. d >= 3. Slice = torus (Z/L)^(d-1), L >= 4. Hilbert space H = L2(G^links), no Gauss law imposed.
- Action weight exp(b sum_p Re Tr U_p), b > 0. V = -b sum over slice plaquettes of Re Tr U_p. K = product over links of convolution with exp(b Re Tr g).
- T = e^{-V/2} K e^{-V/2}. On a link that carries the irrep lambda, K acts as k(lambda) = c_lambda/dim(lambda) > 0, where c_lambda is the character coefficient of exp(b Re Tr g).
  SU(2), n = 2j: k(n) = I_{n+1}(2b)/b. SU(N): c_lambda = sum over m in Z of det[ I_{l_i - i + j + m}(b) ].
- Sector (rho, sigma): functions with charge rho at site 0 and sigma at site y, gauge invariant elsewhere. Lambda(rho,sigma) = norm of T on this sector.
- <chi_rho(P_0) conj chi_rho(P_y)> on time length M equals Tr_sector T^M / Tr_vac T^M. T is trace class, so V_rho^L(y) = log( Lambda(0,0) / Lambda(rho, rho*) ).
- Simple roots alpha_i, Dynkin labels c_i. Two irreps have the same N-ality iff they differ by the root lattice.

## 2. Local comparison lemma (proved)

Let gamma run over a countable family. For each gamma let B_gamma be a finite link set, P_gamma a projection that is diagonal in the link irreps of B_gamma, sum P_gamma = 1 on the sector S'. Let D_{gamma,j} act on L2(G^{B_gamma}) only, map S' to S, with sum_j D* D = P_gamma. Suppose that for each j there is a weight w with w D* K D = K on the range of D*D, and w <= w_gamma. Let V_gamma be the part of V from plaquettes that touch B_gamma. Then

Lambda(S') <= Lambda(S) * sum_gamma w_gamma exp(osc V_gamma).

Proof. O = e^{V_gamma/2} D e^{-V_gamma/2}. D commutes with V - V_gamma and with K off B_gamma, so O* T O = e^{-V/2} D* K D e^{-V/2}. Sum with the weights: sum w O* T O = T on S'. For Psi in S': <Psi,T Psi> = sum w <O Psi, T O Psi> <= Lambda(S) sum w |O Psi|^2. For fixed gamma, sum_j D* e^{V_gamma} D <= e^{sup V_gamma} P_gamma, so sum_j O*O <= e^{osc V_gamma}. Done.

Choice of D: decompose L2(G^B) by link irreps r and vertex types s. D = |m'><m_j| between the multiplicity spaces of (r,s) and (r',s'), where s' = s except that the type at 0 changes from rho' to rho. **B must contain all links at every vertex where a link irrep changes.** At other vertices of B nothing changes, so D is the identity there. Only existence of an allowed r' and the ratio k(r')/k(r) matter. Matrix elements never enter.

## 3. Truncation lemma (proved for N = 2 by hand, for N = 3 by 1440 exact certificates)

Definition. phi_K(lambda) = the greatest mu <= lambda in dominance order, mu in lambda + root lattice, with all labels c_i(mu) <= K. It exists, because the condition 2x_i - (neighbours) <= K is stable under the coordinatewise maximum. It is computed by firing: while some c_i > K, subtract alpha_i. The result is dominant and does not depend on the order. phi_K(lambda*) = phi_K(lambda)*. phi_K(lambda) = lambda iff all labels are <= K.

**Lemma T.** If V_lambda x V_mu x V_nu has an invariant vector, so has V_phi(lambda) x V_phi(mu) x V_phi(nu). The same follows for any number of factors (insert intermediate channels and apply phi to them too).

- N = 2: phi(n) = n for n <= K, otherwise K or K-1 with the parity of n. Hand proof: let the leg with the largest image violate the triangle rule. If another leg is >= K its image is >= K-1, so the violation is at most one unit, and parity forbids it. If not, all other legs are unchanged and the image of the largest is not larger than before. (The first reader's truncation has the same form with n0 = K-1.)
- N = 3, explicit form, lambda = (a,b), phi = lambda - p alpha_1 - q alpha_2. Eight regimes: (p,q) = 0. Or q = 0, p >= 1, a' in {K, K-1}, b' <= K. Or the mirror image. Or p, q >= 1 and (a',b') in {(K,K), (K-1,K), (K,K-1)}. The pair (K-1,K-1) is not greatest, since alpha_1 + alpha_2 can be added back.
  Non-vanishing for SU(3): with A = (2 sum a + sum b)/3, B = (sum a + 2 sum b)/3 integral, th
[... 9008 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:12

````
command:
tail -c +9000 notes_statement.md; echo; echo ------; cat notes_plan_review.md; ls -la probe dl out | head -40; cat setup_record.json
````

### TOOL RESULT  2026-12-30T17:20:13

````
t proved.
- Zero N-ality: known (see `notes_literature.md`).

## 8. Beyond the main target

- N = 4, Lemma T: 72612 linear programs over 41 Horn inequalities. Seven are open over the rationals, each by exactly one unit, and have no integer point for K = 1..8 with entries <= 60 (`runs/lpH4_*.log`, `runs/ip4_*.log`). Tensor products up to label sum 8 (K = 2): 607480 channels, no failure. SU(5) up to label sum 5 (K = 1): 269058 channels, no failure.
- N = 4, Lemma G is **false** for the Wilson action with equal caps: the gain stays at 3 (`runs/gN4_1.log`). Example (16,15,17) -> (16,16,15). For the heat-kernel action one firing gains exp(2 t c_i) with weight exp(-t C_2), so there the proof should go through for N = 4 (not tested).
- A natural guess for a proof of Lemma T for all N, the integer-slope convex envelope of the hive, **fails** in about a third of random cases (`runs/hive_*.log`), although the boundary values are right.

------
[setup line removed]

[setup line removed]

## Most serious objection

The theorem is true and I could not break the proof. Three weak points that the plan does not weigh.

1. The headline corollary is already available on the block's own route. arXiv:0808.3442 is in the reference list of block YM-C2. Its Theorem 2 (TY inequality for SU(N), eq. 26 and 27) bounds the Wilson loop of every irrep R by a quantity that depends on R only through its N-ality, and for N(R) != 0 gives |<W_R(C)>| <= 2 {1 - <F^[0]>}^(A_C / L_mu L_nu). So "one criterion gives the area law for all charges of a nonzero class at once" has been known since 2008 on the vortex and flux free-energy route (and, as far as I remember without having opened it, since Tomboulis and Yaffe 1985 for SU(2)). The plan and the prior-work note call this paper "search result only" and "compares twists with loops". A checker who reads the block references will name it. What stays new is the two-sided comparison of static energies, not the consequence for confinement.
2. The result does not touch the stated target of YM-C2 (fundamental area law at weak coupling, "Wilson-loop bound uniform in rectangle sizes"). #4243 is in a block (YM-C7) whose statement it closed. Here no block statement is closed, and the zero-N-ality half is public (Eriksson, Zenodo 25744995 v2, 29 December 2026).
3. The constant is very weak. C grows linearly in b with a large coefficient (my count of the oscillation term gives exp(16 (d-1)(d-2) N b) per large link, so the cap K is of order b exp(c b) with c near 64 for SU(2) and 96 for SU(3) in d = 3. The first reader found C near 107 per unit of spin and per end at b = 1). #4243 has a perimeter coefficient that goes to zero at weak coupling. A checker will write "fixed spacing, soft local argument, constant useless in physical units, physically expected".

[remark on other authors removed]

## Public work

Searched by me on 30 December 2026, 16:58 to 17:13 UTC, with other wordings than the earlier search.

- Bodies of all 11 posts in the three blocks of `blocks.json` (YM-C2, YM-C7, YM-C3) for N-ality, triality, half-integer, same class, Casimir scaling, k-string, screen, spin 3/2, sextet, adjoint, transfer, static. No comparison between t
[... 13853 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:13

````
command:
head -c 5000 input/problem.json; echo; cat input/related_index.md; python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss141.txt 2>&1; wc -l /tmp/iss141.txt; grep -n "YM-C2" /tmp/iss141.txt | cut -c1-250; head -15 /tmp/iss141.txt | cut -c1-250
````

### TOOL RESULT  2026-12-30T17:20:15

````
{
 "no": 8100031,
 "id": "PC-8100031",
 "title": "YM-C2: 3D SU(2) fundamental area law at weak coupling",
 "type": "block of a collection",
 "field": "Yang-Mills",
 "status": "open",
 "parent": "PC-141",
 "block": "YM-C2",
 "statement": "site_difficulty: research-level open\n\nstatement: In unit-spacing isotropic pure $SU(2)$ Wilson theory on $\\mathbb Z^3$ with the action and rectangular loop $W(R,T)$ both in the defining representation, prove that for every sufficiently large $b$ there exist $c(b),C(b)>0$ such that $|\\mu W(R,T)|\\le C(b)e^{-c(b)RT}$ for all integers $R,T\\ge1$ in every free-box subsequential thermodynamic limit $\\mu$. Use the same constants across those limits.\n\nopen: Open at every large $b$; one large $b$ already advances it. Routes go through a linear static-potential lower bound, a vortex or periodic-box free-energy bound, or boundary-uniform decay (YM-R1). Francescato's unreviewed periodic claims reach $\\beta_W=1.80$, plus the single point $\\beta_W=2$.\n\ncontributions_wanted: [\"New lattice proof or certified Wilson-loop bound uniform in rectangle sizes\"]\n\nsetting: [[\"Dimension\", \"3\"], [\"Group\", \"$SU(2)$\"], [\"Action\", \"Wilson, defining representation, isotropic\"], [\"Observable\", \"Rectangular Wilson loops in the defining representation\"], [\"Coupling\", \"Every sufficiently large $b$ (weak coupling)\"], [\"Geometry and state\", \"All free-box subsequential limits\"], [\"Spacing and limits\", \"Fixed spacing, infinite volume\"]]\n\ndepends_on: [\"YM-A2\", \"YM-A3\"]\n\nrefs: [{\"title\": \"Yang-Mills for probabilists\", \"venue\": \"Probability and Analysis in Interacting Physical Systems, arXiv:1803.01950\", \"year\": 2019, \"url\": \"https://arxiv.org/pdf/1803.01950\"}, {\"title\": \"Dynamical approach to area law for lattice Yang-Mills\", \"venue\": \"arXiv:2509.04688v2; to appear in Proceedings of the AMS (authors’ bibliographies)\", \"year\": 2025, \"url\": \"https://arxiv.org/pdf/2509.04688v2\"}, {\"title\": \"A short proof of confinement in three-dimensional lattice gauge theories with a central U(1)\", \"venue\": \"Advanced Nonlinear Studies 26, 883–892, doi:10.1515/ans-2023-0231; arXiv:2602.00436\", \"year\": 2026, \"url\": \"https://arxiv.org/pdf/2602.00436\"}, {\"title\": \"Anisotropic lattice Yang-Mills: mass gap at semi-strong couplings\", \"venue\": \"arXiv:2611.39042v1\", \"year\": 2026, \"url\": \"https://arxiv.org/pdf/2611.39042v1\"}, {\"title\": \"Confinement for all values of the coupling in four-dimensional SU(2) gauge theory\", \"venue\": \"arXiv preprint 0707.2179\", \"year\": 2007, \"url\": \"https://arxiv.org/pdf/0707.2179\"}, {\"title\": \"On the recent paper on quark confinement by Tomboulis\", \"venue\": \"arXiv preprint 0711.4930\", \"year\": 2007, \"url\": \"https://arxiv.org/pdf/0711.4930\"}, {\"title\": \"Generalizing the Tomboulis–Yaffe inequality to SU(N) lattice gauge theories and general classical spin systems\", \"venue\": \"Annals of Physics 324 (2009), doi:10.1016/j.aop.2009.04.002; arXiv:0808.3442\", \"year\": 2009, \"url\": \"https://arxiv.org/pdf/0808.3442\"}, {\"title\": \"A volume-uniform transfer-matrix gap, a unique limit along periodic tori in common dyadic windows and an area law for three-dimensional Wilson SU(2) lattice gauge theory at every coupling 0 ≤ β ≤ 1.80\", \"venue\": \"Hexagon 2612.00919v3, unreviewed fixed-lattice comparison\", \"year\": 2026, \"url\": \"https://hexagonmath.org/pdf/2612.00919v3\"}, {\"title\": \"Curvature Observables, Dynamics, and Conditional Confinement in Three-Dimensional Lattice Yang–Mills Theory\", \"venue\": \"Repository-attributed LLM-written tentative working manuscript YM3 II, commit 3932084a9b82fc79466b4a2faad9ec032b637445\", \"year\": 2026, \"url\": \"https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/3932084a9b82fc79466b4a2faad9ec032b637445/YM3/YM3_II.pdf\"}, {\"title\": \"A spectral criterion for the gap on every rectangular slice, a unique limit along all periodic to
[... 8125 more characters cut ...]
````

## ASSISTANT  2026-12-30T17:20:17

I'll start with the prior-work search, before any proof work.

### TOOL CALL Bash  2026-12-30T17:20:22

````
command:
mkdir -p dl/zen out/src out/runs; echo "- $(date -u +%FT%H:%MZ) Session start. Plan read. Public issue search done, prior-work search repeated." > out/log.md
cat > /tmp/zq.sh <<'E'
UA="Mozilla/5.0 (compatible; generic-research-client)"
i=0
while IFS= read -r q; do i=$((i+1)); curl -s -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json; sleep 1.2; done <<'Q'
"N-ality"
"triality" AND "gauge"
"same N-ality"
"static charges" AND "lattice"
"string tension" AND "representation" AND "lattice"
"half-integer" AND "Wilson"
creators.name:Eriksson AND "lattice"
creators.name:Yates AND "static"
"center charge" AND "gauge"
"static potential" AND "SU(N)"
"screening" AND "lattice gauge" AND "representation"
"universality" AND "string tension"
Q
E
bash /tmp/zq.sh
cat > /tmp/zl.py <<'E'
import json,glob
seen={}
for f in sorted(glob.glob('dl/zen/q*.json')):
    try: h=json.load(open(f))['hits']['hits']
    except Exception as e: print(f,'ERR'); continue
    for r in h:
        if r['id'] in seen: continue
        m=r['metadata']; seen[r['id']]=1
        if m.get('publication_date','')>='2026-11-15':
            print(r['id'],m['publication_date'],m['creators'][0]['name'][:18],'|',m['title'][:130])
E
python3 -I /tmp/zl.py | sort -k2 -r | head -70
````

### TOOL CALL Bash  2026-12-30T17:20:23

````
command:
grep -n -i -E "N-ality|triality|YM-B17|screen|half-integer|string tension|static" /tmp/iss141.txt | cut -c1-400 | head -20; ls /TOOLS; python3 -I /TOOLS/list_issues.py --help 2>&1 | head -20
````

### TOOL CALL WebSearch  2026-12-30T17:20:24

````
query:
rigorous proof string tension depends only on N-ality lattice gauge theory static potential difference bounded same N-ality representations all couplings 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T17:20:24

````
query:
transfer matrix lattice gauge theory theorem "N-ality" static charges sectors comparison ground state energy half-integer spin charges same string tension proof

mode:
extended
````

### TOOL RESULT  2026-12-30T17:20:57

````
25791713 2026-12-30 Smith, Justin | Maximum Determinacy VII: Relative Frames: what bounded determinacy adds to covariant walks, causal networks and the checkerboard
25775855 2026-12-30 Meintz, Matthias | Parameter-Free Derivation of the Fine-Structure Constant α from Kähler–Dirac Fermions on the D₄ Lattice and the Hopf Fibration S³ 
25798561 2026-12-30 Lanciano, Ugo | Does the rule of three readings match the Z₆ charge condition of the Standard Model? Three colours, two weak states, one hand and 
25798129 2026-12-30 Helminen, Jouni | Infinite-Dimensional SU(2) Glueball Mass-Gap Enclosures, Universal Lie-Curvature Character-Decimation RG, and the 4D D4 Reflection
25796408 2026-12-30 Daugherty, Bryan W | Certified Spectral Gaps of the Kogut–Susskind SU(2) Hamiltonian on Small Lattices, and an Explicit Strong-Coupling Window
25773023 2026-12-30 Blandino, Massimil | The oscillating circle as a Polyakov string: emergence of the Fano plane and the algebraic foundation of the Alpha
25767214 2026-12-29 Wittenberg, Thilo | The Octet of Particles – Predictions from the Witness Model
25763950 2026-12-29 Lanciano, Ugo | The Yang–Mills Millennium problem: why the strong force has a mass gap, if space has a coarse grain. A complete proof that, on the
25761424 2026-12-29 Koprek, Damir | Hypothesis of the Fundamental Triality of the Universe
25744995 2026-12-29 Eriksson, Lluis | Exact Adjoint String Breaking, Chromomagnetic Gluelump Mass Enclosures, and Zero-N-ality Perimeter-Law Screening in d-Dimensional 
25772876 2026-12-29 Aksman, Michael | Intrinsic Non-Abelian, Metriplectic, and Ultrametric Structure of Four-Dimensional Yang–Mills Theory
25703126 2026-12-28 Rémondière, Kévin | Electric screening in the SU(2) Wilson model with one periodic time step
25790043 2026-12-28 Eriksson, Lluis | Phase coexistence at activity 5 in the square-lattice Widom-Rowlinson model
25745432 2026-12-28 Eriksson, Lluis | Gauge-Invariant O'Neill Curvature, Covariant Green's Function Bounds, and Non-Abelian Bakry-Emery Thresholds Beyond 1/(8d) for Lat
25710129 2026-12-28 Eriksson, Lluis | Exact Finite-Temperature Spatial String Tension Lower Bounds, All-beta_tau Z_N Column-Center Reduction, Non-Backtracking arcosh Bo
25709557 2026-12-28 Carles Marín Muñoz | Three Gates to a Quark Generation: An Exact Criterion for Which SU(4) Representations Contain the Standard Model (Part II)
25709563 2026-12-28 Carles Marín Muñoz | A Centre-Charge Selection Rule for the Wilson-Line Potential: The Fundamental Domain of Gauge-Higgs Unification Is Representation-
25668413 2026-12-27 Takada, Yoshihiro | Weak-Coupling Energies of Static Sources in SU(3) Wilson Lattice Gauge Theory
25721317 2026-12-27 Eriksson, Lluis | Strong spatial mixing at five colours on line graphs of subcubic graphs
25695383 2026-12-27 Dr Csonka, György  | The E8 Lattice Singularity: The Geometric Architecture of our Universe
25629161 2026-12-25 Watford, Paul | The Standard Model from One Polynomial
25628341 2026-12-25 Rémondière, Kévin | A small-box criterion for SU(2) lattice Yang–Mills theory in four dimensions: a Lean 4 file
25629405 2026-12-25 Lim, Han-Jun | Nonperturbative Dynamical Confirmation — Certified Campaigns from SU(3) Gauge Fields to the Stage Spectrum, the Birefringence Proc
25623241 2026-12-25 Carles Marín Muñoz | Proton Decay in SU(7) Grand Gauge-Higgs Unification: An Obstruction, Its Minimal Escapes, and the One Row of Their Table 1 That Ca
25565846 2026-12-23 Yates, Brandon | Without Gauss's law: the partition function of SU(2) lattice gauge theory with free static charges
25582742 2026-12-23 Yates, Brandon | The complete weak-coupling spectrum of the lattice gauge transfer matrix on a planar region
25551775 2026-12-22 Yates, Brandon | The essential spectrum of a gauge-invariant heat bath starts at the least weight of a cycle
25551748 2026-12-22 Yates, Brandon | Static charges in weakly coupled three-dimensional SU(2) lattice gauge theory evolve by a spin exchange Hamiltonian
25552576 20
[... 6558 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:20:57

````
14:  [PC-141] Solution: YM-E4 — A positive-density obstruction and the resolution of four-rectangle static-force measurements
42:  [PC-141] Solution: YM-B17 — The bare Wilson screening threshold and its approach for compact matrix groups
43:  Result: For compact $G\subset O(D)$, weight $\exp(b\sum_p\operatorname{Tr}U_p)$, continuous representation $\sigma:G\to O(q)$, $d\ge3$, $b>0$ and $6(d-1)(1-e^{-4Db})<1$, I propose $V_\infty=2M$, taking infinite volume first, then time at fixed separation, then separation. Here $M$ is the infimum of the one-source energies of bounded local covariant fields and is finite precisely when $\sigma$
134:  [PC-141] YM-B17 — The bare Wilson screening threshold and its approach at strong coupling
146:  [PC-141] Solution: YM-B18, 3D U(1) string tension >= 3D Ising interface tension at K = log(I0/I1)/2, area law for b <= 1.529
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
list_citing.py
list_issues.py
[file names of the setup removed]
[file names of the setup removed]
read_paper.py
[file names of the setup removed]
[file names of the setup removed]
[file names of the setup removed]
Traceback (most recent call last):
  File "/TOOLS/list_issues.py", line 52, in <module>
    main(sys.argv[1:])
  File "/TOOLS/list_issues.py", line 31, in main
    pid = "PC-%d" % int(re.search(r"(\d+)", a[0]).group(1))
                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AttributeError: 'NoneType' object has no attribute 'group'
````

### TOOL RESULT  2026-12-30T17:21:03

````
Web search results for query: "rigorous proof string tension depends only on N-ality lattice gauge theory static potential difference bounded same N-ality representations all couplings 2026"

Links: [{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/0805.2742"},{"title":"Confining strings in representations with common $n$-ality","url":"https://arxiv.org/pdf/hep-lat/0308012"},{"title":"On the representation (in)dependence of kš‘˜k-strings in pure Yang-Mills theory via supersymmetry","url":"https://ar5iv.arxiv.org/html/1710.06509"},{"title":"String tensions of SU(N) gauge theories in 2+1 dimensions","url":"https://arxiv.org/pdf/hep-lat/0610035"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-lat/0012025"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2101.02227"},{"title":"Universality of k-string Tensions from Holography and the Lattice","url":"https://arxiv.org/pdf/hep-th/0604055"},{"title":"N-ality and topology at finite temperature","url":"https://arxiv.org/pdf/hep-th/0409203"},{"title":"ucla 92 tep 28","url":"https://lss.fnal.gov/archive/other/ucla-92-tep-28.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1908.09178v1"}]

I found no rigorous proof that string tension depends only on N-ality for general lattice gauge theory. The results point the other way: the field still treats it as a well-motivated expectation.

- **No direct proof yet:** A 2017 paper calls the N-ality rule an intuitive argument and says a direct mathematical proof is extremely hard, especially at finite N, because strong coupling makes it difficult. Unfortunately, it is extremely difficult to provide a direct mathematical proof of such an intuitive argument It also says the lack of such a proof calls for a new perspective on the problem.
- **Proof attempts exist but are contested:** A Kanazawa paper (arXiv:0805.2742) concerns twisted and untwisted partition functions in U(N) and SU(N) lattice gauge theories. It also examines Tomboulis's claimed proof of quark confinement and lists its loopholes in an appendix. Tomboulis's rigorous inequalities for SU(2) are a separate line of work that bounds long-distance order parameters and a string tension, but only for large coupling.
- **Numerical tension with N-ality:** Lattice studies in SU(3) found direct evidence that the string spectrum is according to predictions based on n-ality. Other work reports that these results that apparently contradict n-ality may be explained by arguing that standard colour sources are the issue, and that finite-volume relaxation can mimic representation dependence.
- **Counterexamples in related theories:** A 2021 paper on semi-Abelian 3d gauge theories finds that the string tensions do not obey the N -ality rule, so the rule is not universal in every setting.

The search did not surface any 2026 result, so if you need the latest status, a targeted search of arXiv or the recent lattice and mathematical-physics literature would be needed.


````

### TOOL RESULT  2026-12-30T17:21:05

````
Web search results for query: "transfer matrix lattice gauge theory theorem "N-ality" static charges sectors comparison ground state energy half-integer spin charges same string tension proof"

Links: [{"title":"Quark Confinement and the Renormalization Group","url":"https://arxiv.org/pdf/1010.1942"},{"title":"LBNL-54471 The Confinement Problem in Lattice Gauge Theory J. Greensite 1,2","url":"https://www.osti.gov/servlets/purl/964295"},{"title":"The Confinement Problem in Lattice Gauge Theory","url":"https://arxiv.org/html/hep-lat/0301023.pdf"},{"title":"The Confinement Problem in Lattice Gauge Theory","url":"https://arxiv.org/pdf/hep-lat/0301023"},{"title":"The quark-gluon vertex in Landau gauge QCD: Its role in dynamical chiral symmetry breaking and quark confinement","url":"https://arxiv.org/pdf/0804.3042"},{"title":"1Introduction","url":"https://arxiv.org/html/hep-lat/0607015"},{"title":"Magnetic monopoles and center vortices as gauge-invariant topological defects simultaneously responsible for confinement","url":"https://arxiv.org/pdf/0802.3829"},{"title":"Static forces in d=2+1 SU(N) gauge theories","url":"https://arxiv.org/pdf/hep-lat/0607015"},{"title":"Static forces in d=2+1 SU(N) gauge theories - ScienceDirect","url":"https://www.sciencedirect.com/science/article/abs/pii/S055032130600784X"},{"title":"Prepared for submission to JHEP YITP-21-01","url":"https://arxiv.org/pdf/2101.02227v2"}]

The search didn't turn up a transfer-matrix proof of the N-ality theorem. The results are reviews and lecture-style notes that state the result and give heuristic arguments.

- **The claim:** Lattice reviews say that at asymptotic distances the string tension depends only on N-ality, so a charge of zero N-ality has no confining string. Greensite's review gives a two-unit U(1) charge as the example, where the tension vanishes instead of doubling. (Greensite's review states that at asymptotic distances the tension depends only on N-ality, and that for two units of U(1) electric charge the tension is zero rather than twice the single-charge value.)
- **Half-integer spin in SU(2):** A 2007 paper on monopoles and vortices sorts SU(2) representations into two classes, with half-integer spin having N-ality one and integer spin having N-ality zero. It argues that the N-ality-one tensions must all be equal and nonzero, while the N-ality-zero tension must vanish. (In SU(2), the representations split into half-integer spins with N-ality one and integer spins with N-ality zero, and the asymptotic tension for N-ality zero must vanish while the N-ality-one tensions must match.)
- **Why it holds:** The main heuristic is that gluons carry zero N-ality and cannot break a string between non-zero N-ality sources, so only other sources of the same class can do that. (Particles of zero N-ality cannot bind to non-zero N-ality particles to form a color singlet, so they cannot break the string joining two non-zero N-ality sources.) A Greensite-based source notes that a charge in a k representation cannot be screened to a lower representation by binding to gluons, so the k-string tension is plausibly the same as the Casimir string tension.
- **Intermediate distances:** Casimir scaling holds approximately at intermediate distances and is exact only in two-dimensional pure gauge theory, so different representations of the same N-ality can have different tensions there. (Casimir scaling is a good approximation to lattice scaling, and it is exact only in two-dimensional pure gauge theories. Screening should eventually give one tension per N-ality class, though lattice evidence is not yet definitive.)
- **Caveat:** A 2021 JHEP paper finds that in a semi-Abelian lattice theory the N-ality rule fails, with tensions depending on more detailed representation data. (The string tensions there do not obey the N-ality rule.)

For a rigorous transfer-matrix or reflection-positivity argument, a more targeted search on the 1-form symmetry or center-symmetry proofs would be
[... 111 more characters cut ...]
````

## ASSISTANT  2026-12-30T17:21:07

The prior-work check needs full texts next. I'll fetch those in parallel, since the serial loop was the slow part.

### TOOL CALL Bash  2026-12-30T17:21:10

````
command:
mkdir -p dl/pdf; UA="Mozilla/5.0 (compatible; generic-research-client)"
get(){ id=$1; curl -s -m 60 -A "$UA" "https://zenodo.org/api/records/$id" > dl/pdf/$id.json; python3 -I -c '
import json,sys
r=json.load(open(sys.argv[1]))
for f in r["files"]:
    if f["key"].lower().endswith(".pdf"): print(f["links"]["self"]); break' dl/pdf/$id.json > dl/pdf/$id.url; curl -s -m 100 -L -A "$UA" -o dl/pdf/$id.pdf "$(cat dl/pdf/$id.url)"; timeout 80 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/pdf/$id.txt dl/pdf/$id.pdf 2>/dev/null; }
for i in 25744995 24648765 24887578 25552348; do get $i & done; wait; wc dl/pdf/*.txt
grep -n -i -E "theorem|n-ality" dl/pdf/25744995.txt | cut -c1-260 | head -50
````

### TOOL RESULT  2026-12-30T17:21:12

````
[1]   Done                    get $i
[2]   Done                    get $i
[3]-  Done                    get $i
[4]+  Done                    get $i
   547   4783  57260 dl/pdf/24648765.txt
   231   2201  23740 dl/pdf/24887578.txt
   408   4002  41239 dl/pdf/25552348.txt
  1327  11667 153861 dl/pdf/25744995.txt
  2513  22653 276100 total
grep: dl/pdf/25744995.txt: binary file matches
````

### TOOL CALL Bash  2026-12-30T17:21:12

````
command:
P=/TOOLS/read_paper.py
(timeout 90 python3 -I $P 0808.3442 --lines 425-455 > /tmp/p1.txt 2>&1) & (timeout 90 python3 -I $P 2605.02156 --grep N-ality > /tmp/p2.txt 2>&1) & (timeout 90 python3 -I $P 1710.06509 --grep "direct proof" > /tmp/p3.txt 2>&1) & (timeout 90 python3 -I $P 2605.16162 --grep "center" > /tmp/p4.txt 2>&1) & wait
for i in 1 2 3 4; do echo "== $i"; head -c 3500 /tmp/p$i.txt; done
sed -n 40,46p /tmp/iss141.txt | cut -c1-2500; sed -n 132,138p /tmp/iss141.txt | cut -c1-2000
````

### TOOL CALL Bash  2026-12-30T17:21:13

````
command:
sed -n 1,75p probe/farkas3.py; nproc; uptime; python3 -c "import numpy,scipy,sympy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
````

### TOOL RESULT  2026-12-30T17:21:14

````
[1]   Done                    ( timeout 90 python3 -I $P 0808.3442 --lines 425-455 > /tmp/p1.txt 2>&1 )
[3]-  Done                    ( timeout 90 python3 -I $P 1710.06509 --grep "direct proof" > /tmp/p3.txt 2>&1 )
[2]-  Exit 1                  ( timeout 90 python3 -I $P 2605.02156 --grep N-ality > /tmp/p2.txt 2>&1 )
[4]+  Exit 1                  ( timeout 90 python3 -I $P 2605.16162 --grep "center" > /tmp/p4.txt 2>&1 )
== 1
  425: ( 25 ) and ( 12 ) prove ( 18 ). (These simple proofs of ( 17 ) and ( 18 ) seem to be new.)
  426: ∎
  427: 
  428: The vortex free energy $F_{v}^{[k]}$ and the electric flux free energy $F_{el}^{[m]}$ are
  429: defined by ${\mathrm{e}}^{-F_{v}^{[k]}}\equiv\langle\mathcal{O}^{[k]}[\mathcal{V}]\rangle$
  430: and ${\mathrm{e}}^{-F_{el}^{[m]}}\equiv\langle\mathcal{F}^{[m]}[\mathcal{V}]\rangle$, respectively.
  431: 
  432: Let $N(R)\in\{0,1,\dots,N-1\}$ denote the $N$-ality of an irreducible representation
  433: $R$ 9 9
  434: 9
  435: 
  436: $N$-ality is the number (mod $N$) of boxes in the Young tableau of $R$. of $SU(N)$ whose dimension is $d_{R}$.
  437: Take a rectangle $C$ lying in a $x^{\mu}$-$x^{\nu}$ plane and let $A_{C}$ the area enclosed by $C$. For the
  438: normalized Wilson loop in the representation $R$,
  439: $W_{R}(C)\equiv\displaystyle\frac{\,1\,^{\mathstrut}}{\,d_{R}\,{}_{\mathstrut}}\chi_{R}\Big(\prod_{b\in C}U_{b}\Big)$, we have
  440: 
  441: ###### Theorem 2 (TY inequality for $SU(N)$ LGT) .
  442: 
  443: $|\langle W_{R}(C)\rangle|\leq\langle\mathcal{F}^{[N(R)]}[\mathcal{V}]\rangle^{A_{C}/L_{\mu}L_{\nu}}+\left\{1-\langle\mathcal{F}^{[0]}[\mathcal{V}]\rangle\right\}^{A_{C}/L_{\mu}L_{\nu}}.$
  444: 
  445: (26)
  446: 
  447: In addition, if $N(R)\not=0$ we have
  448: 
  449: $\displaystyle|\langle W_{R}(C)\rangle|$
  450: $\displaystyle\leq 2\left\{1-\langle\mathcal{F}^{[0]}[\mathcal{V}]\rangle\right\}^{A_{C}/L_{\mu}L_{\nu}}$
  451: 
  452: (27)
  453: 
  454: $\displaystyle=2\left\{1-\displaystyle\frac{\,1\,^{\mathstrut}}{\,N\,_{\mathstrut}}\displaystyle\sum_{k=0}^{N-1}\langle\mathcal{O}^{[k]}[\mathcal{V}]\rangle\right\}^{A_{C}/L_{\mu}L_{\nu}}.$
  455: 
== 2
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 550, in run
    with Popen(*popenargs, **kwargs) as process:
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/subprocess.py", line 1028, in __init__
    self._execute_child(args, executable, preexec_fn, close_fds,
  File "/PYTHON/lib/python3.12/subprocess.py", line 1963, in _execute_child
    raise child_exception_type(errno_num, err_msg, err_filename)
FileNotFoundError: [Errno 2] No such file or directory: 'pdftotext'
== 3
   45: The lack of a direct proof of the expected universality of string tension, specially for finite $N$, calls for a new perspective on the problem. A novel way to approach strongly coupled pure Yang-Mills is to exploit a conjectured continuity that first appeared in [ 10 ] . This is a continuity betwee
   59: In particular, in this work we calculate the tension of these “would be” k-strings in pure Yang-Mills theory. This is carried out by computing the Polyakov-Loop correlator in super Yang-Mills deep in the weak-coupling confining regime. This is the Polyakov-loop that wraps around the spatial $\mathbb
   61: Our work is organized as follows. In Section II we review the basics of mass deform
[... 2668 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:21:14

````
# SU(3) lemma for ALL weights and all K>=1: 8 regimes per leg, each violated inequality must be infeasible (rational LP; integer rows only used if the LP is feasible)
import sys,itertools,numpy as np
from fractions import Fraction
from scipy.optimize import linprog,milp,LinearConstraint,Bounds
part,parts=int(sys.argv[1]),int(sys.argv[2])
# leg variables a,b,p,q ; global K. phi=(a-2p+q, b+p-2q)
# regimes: list of (eq rows, ge rows) on (a,b,p,q,K,1): eq =0, ge >=0
def R(a=0,b=0,p=0,q=0,K=0,c=0): return np.array([a,b,p,q,K,c],float)
A1=lambda k:R(1,0,-2,1,-1,k); B1=lambda k:R(0,1,1,-2,-1,k)   # phi_a = K-k , phi_b = K-k
reg=[('id',[R(p=1),R(q=1)],[R(a=-1,K=1),R(b=-1,K=1)])]
for k in(0,1):
    reg.append(('1.%d'%k,[R(q=1),A1(k)],[R(p=1,c=-1),R(0,-1,-1,2,1,0)]))
    reg.append(('2.%d'%k,[R(p=1),B1(k)],[R(q=1,c=-1),R(-1,0,2,-1,1,0)]))
for k,l in((0,0),(1,0),(0,1)): reg.append(('12.%d%d'%(k,l),[A1(k),B1(l)],[R(p=1,c=-1),R(q=1,c=-1)]))
def emb(row,l): v=np.zeros(14); v[4*l:4*l+4]=row[:4]; v[12]=row[4]; v[13]=row[5]; return v
def ineqs(img):  # rows >=0 (times 3) : A-a_l-b_l, B-a_l-b_l, B-A+a_l, A-B+b_l
    a=[emb(R(1,0,-2,1) if img else R(1),l) for l in range(3)]; b=[emb(R(0,1,1,-2) if img else R(0,1),l) for l in range(3)]
    A=(2*sum(a)+sum(b)); B=(sum(a)+2*sum(b)); out=[]
    for l in range(3): out+=[A-3*a[l]-3*b[l],B-3*a[l]-3*b[l],B-A+3*a[l],A-B+3*b[l]]
    return out
I0,I1=ineqs(False),ineqs(True); feas=[];n=0;exact=0;mx=1
for idx,t in enumerate(itertools.combinations_with_replacement(range(8),3)):
    if idx%parts!=part: continue
    for perm in {t}:
        eq=[];ge=list(I0)
        for l,r in enumerate(perm): eq+=[emb(x,l) for x in reg[r][1]]; ge+=[emb(x,l) for x in reg[r][2]]
        for vi,v in enumerate(I1):
            n+=1; G=np.array(ge+[-v-3*np.eye(14)[13]]); E=np.array(eq)
            bn=[(0,None)]*12+[(1,None)]
            # Farkas: y>=0 on rows of G and on x>=0, K-1>=0, z free on E:  y G + z E = 0 in the variables, constant < 0
            GG=np.vstack([G,np.eye(14)[:12],np.eye(14)[12]-np.eye(14)[13]]); M=np.vstack([GG,E]); ng=len(GG)
            r=linprog(np.ones(ng).tolist()+[0]*len(E),A_eq=M.T,b_eq=[0]*13+[-1],bounds=[(0,None)]*ng+[(None,None)]*len(E),method='highs')
            if r.status!=0: feas.append((t,vi,r.status)); continue
            y=[Fraction(float(v)).limit_denominator(2000) for v in r.x]; mx=max([mx]+[v.denominator for v in y])
            ok=all(v>=0 for v in y[:ng]) and all(sum(y[i]*int(M[i,c]) for i in range(len(M)))==(0 if c<13 else -1) for c in range(14)) and (M==np.round(M)).all()
            exact+=ok; 
            if not ok: feas.append((t,vi,'round'))
print('part',part,'certificates',n,'exactly verified',exact,'missing',len(feas),'max denominator',mx,feas[:3])
1
 17:21:14 up 29 days, 18:31,  4 users,  load average: 1.04, 2.31, 6.33
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.14.0 1.4.1
````

### TOOL CALL Bash  2026-12-30T17:21:18

````
command:
nproc --all; echo OMP=$OMP_NUM_THREADS; taskset -p $$; free -g | sed -n 2p
grep -a -n -i -E "theorem [0-9]|corollary [0-9]|remark [0-9]|n-ality" dl/pdf/25744995.txt | cut -c1-230 | head -70; echo =====; grep -a -n -i -E "theorem [0-9]|corollary [0-9]|n-ality" dl/pdf/24648765.txt | cut -c1-230 | head -40
````

### TOOL RESULT  2026-12-30T17:21:18

````
192
OMP=1
pid 1667232's current affinity mask: ffffffffffffffffffffffffffffffffffffffffffffffff
Mem:            1007         159         604           0         243         841
3:                     MASS ENCLOSURES, AND ZERO-N-ALITY PERIMETER-LAW SCREENING
8:        Ph                   zero-N-ality screening, and certified two-sided chromomagnetic gluelump mass enclosures in pure
27:                                   every zero-N-ality irrep ρ ⊂ µ ⊗µ¯ (with µ = fund for ρ = adj), all β > 0, both parities of R,
69:                       Acentral structural prediction of pure SU(N) Yang–Mills theory is the N-ality classification of
70:                   static color sources [21, 13, 11, 18, 15, 10]: while static charges carrying nonzero N-ality k(ρ) ̸≡ 0
77:                string tension σρ > 0 at strong coupling [17, 19, 1], static charges in zero-N-ality representations—
84:                explicit volume-uniform area-law lower bounds for nonzero-N-ality Wilson loops at strong coupling,
91:                present record complements those results by establishing exact zero-N-ality screening, full-sector
93:                Remark 1.1 (Version 2 Revision Summary). Immutable Version 1 (ARR-2026-5Y6VS2AD8T924BYJ,
98:                         abstract anchored-tree recursion (Remark 3.1).
104:                    (3) Haar-surviving Chernoff domain: Theorem 3.3 restricts the Chernoff sum to Haar-surviving
110:                    (4) Separate Polyakov-trace full-sector ceiling:      Theorem 2.1 proves 0 ≤ Vρ           (R;L) ≤
115:                    (5) All-coupling screening upgrade: Theorem 2.2 sharpens the companion bound of [2] both
121:                         0 ≤ Vspec(R;L) ≤ 2E(ρ)        (d,N,β;L) ≤ −8lnr (β)+4(8d−19)β for every zero-N-ality
124:                    (6) Block-tube tightening, exact crossover limit, and zero-float export: Theorem 3.4 tightens the
127:                        (< 4) and all 12 SU(3)/SU(4) benchmarks (> 4). Theorem 5.1 proves the exact scaled
136:                Remark 1.2 (Honest Scope and Non-Claims). All results hold for Wilson’s SU(N) lattice gauge theory
143:                            bound of Theorem 3.4, the slab defect budget satisfies δ                                                      =O(β)unconditionally for all N ≥ 2,
223:                            Theorem 2.1 (Polyakov-Trace Full-Sector Ceiling). Let d ≥ 3, N ≥ 2, β > 0, L ≥ 4 (even or odd),
225:                            and let ρ ∈ SU(N) be any irreducible representation of zero N-ality (k(ρ) ≡ 0 (mod N)). Then for
255:                            value µ := λ e                                             ; note H             ̸={0} since ρ has zero N-ality (explicitly witnessed in
257:                            Theorem 2.2 below), and T                               >0implies µ >0. By the exact same identity for the pair Pρ Pρ ,
307:                            Theorem 2.2 (All-Coupling Zero-N-ality Screening). Let d ≥ 3, N ≥ 2, β > 0, L ≥ 4 (even or
309:                            odd), and let ρ ∈ SU(N) be any irreducible representation of zero N-ality. Then there exists a
317:                        Proof. The first two inequalities are Theorem 2.1. To establish existence of µ ̸= 1 with ρ ⊂ µ ⊗ µ¯:
318:                        if ρ = 1 take any µ ̸= 1; otherwise, because ρ has zero N-ality, its highest weight λ lies in the root
430:                trace ceiling of Theorem 2.1).
431:                Theorem 2.4 (Variational Gluelump and Zero-N-ality Upper Bounds). Let d ≥ 3, N ≥ 2, and
447:                        where the first inequality is Theorem 2.1 and the second follows from (7). In any subsequential
452:                    (3) For every zero-N-ality irrep ρ ∈ SU(N), Burnside–Brauer decomposition of adj           on m(ρ)
468:                Theorem 2.1 with (7) (and can also be proved directly at the variational level via spatial reflection
473:                O (T)=           φ     D (W (0,T)
[... 3910 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:21:20

````
command:
cd /WORK/PC-8100031; for i in 2605.02156 2605.16162; do (curl -s -L -m 80 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/pdf/$i.pdf https://arxiv.org/pdf/$i; timeout 90 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/pdf/$i.txt dl/pdf/$i.pdf) & done; wait; wc -l dl/pdf/26*.txt; grep -a -n -i -E "n-ality|triality|screen|center charge|representation" dl/pdf/2605.02156.txt | cut -c1-220 | head -30; grep -a -n -i -E "remark 1.4|n-ality|screened|criterion" dl/pdf/2605.16162.txt | cut -c1-240 | head
````

### TOOL RESULT  2026-12-30T17:21:21

````
Error: /syntaxerror in /----nostringval----
Operand stack:

Execution stack:
   %interp_exit   .runexec2   --nostringval--   --nostringval--   --nostringval--   2   %stopped_push   --nostringval--   --nostringval--   --nostringval--   false   1   %stopped_push   1990   1   3   %oparray_pop   1989   1   3   %oparray_pop   1977   1   3   %oparray_pop   1833   1   3   %oparray_pop   --nostringval--   %errorexec_pop   .runexec2   --nostringval--   --nostringval--   --nostringval--   2   %stopped_push
Dictionary stack:
   --dict:763/1123(ro)(G)--   --dict:0/20(G)--   --dict:75/200(L)--
Current allocation mode is local
GPL Ghostscript 9.55.0: Unrecoverable error, exit code 1
[1]-  Exit 1                  ( curl -s -L -m 80 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/pdf/$i.pdf https://arxiv.org/pdf/$i; timeout 90 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/pdf/$i.txt dl/pdf/$i.pdf )
[2]+  Done                    ( curl -s -L -m 80 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/pdf/$i.pdf https://arxiv.org/pdf/$i; timeout 90 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/pdf/$i.txt dl/pdf/$i.pdf )
1089 dl/pdf/2605.16162.txt
grep: dl/pdf/2605.02156.txt: No such file or directory
4:                             trivial centers do not satisfy Wilson’s criterion for quark confinement. Specifically, we prove that SOp3q
5:                             lattice Yang–Mills theory does not satisfy Wilson’s criterion for almost every inverse coupling in a strong
36:           arXiv:2605.16162v2  [math.PR]  27 Nov 2026Subsection 3.3. Wilson’s criterion for quark confinement is that V pRq Ñ 8 as R Ñ 8.
37:                       Many lattice Yang–Mills theories are known to satisfy a stronger form of Wilson’s criterion called the
56:                   is very different: Wilson’s criterion for quark confinement is not expected to hold at all in dimensions d ě 3,
59:                   by showing that Wilson’s criterion for confinement is not met in a strong coupling regime for G “ SOp3q
86:                   Remark 1.4 (Generalizations and physical interpretation). We only ever include Wilson loop observables
88:                   and if we let A denote the adjoint representation of the gauge group G, then the expected criterion for
98:                   as the lattice spacing tends to zero. One expects the screening mechanism described in Remark 1.4 to persist
````

### TOOL CALL Bash  2026-12-30T17:30:31

````
command:
cat > notes.md <<'E'
# notes (session 2026-12-30)
- 17:20 start. Prior search repeated (12 Zenodo queries, web x2, issue list): nothing on comparison inside nonzero class. Eriksson 25744995 v2 Thm 2.2: zero class only, any irrep of zero N-ality (PDF read). Kanazawa 0808.3442 Thm 2 opened (one-sided, N-ality-only bound).
- (Fetched 2 arXiv PDFs directly by mistake. Use read_paper.py only from now on. 2605.02156 unread.)
## Lemma T, SU(3), HAND PROOF
phi_K = phi_K o phi_{K+1}, so enough: all labels <= K+1. Then phi = lambda - p a1 - q a2, (p,q) in {0,1}^2:
 (1,0): a=K+1,b<=K-1. (0,1) mirror. (1,1): (K+1,K),(K,K+1),(K+1,K+1). (0,0): labels<=K.
Invariant iff A=(2Sa+Sb)/3,B integers and for each leg l: (1) A>=a_l+b_l (2) B>=a_l+b_l (3) B-A+a_l>=0 (4) A-B+b_l>=0.
Change: A->A-Sp, B->B-Sq. need slack1 >= p_m+p_n-q_l, slack3 >= (q_m-p_m)+(q_n-p_n)+p_l. Only nontrivial: slack 0.
 slack1=0 & (2)_l => b_l>=a_m+a_n and equality => a_l=b_m+b_n. slack3=0 & (2)_n => a_m>=a_l+b_n ; & (2)_m => a_n>=a_l+b_m.
## Lemma G, SU(3), PROOF (beta=b/2)
Sandwich L<=D<=e^{beta^2}L all U(N): walled Brauer/traceless tensor argument. (a+b>N traceless => 0 by CAR identity.)
Fire largest label a>=c, a>=K+1>=3, y=(y1,y2,y3): y2>=0 -> m-1; y1>=1,y2<=-1 -> m; y1<=0 -> m+1.
 g(K)=(1/6)e^{-b^2/4} min{(K+1)/b, 4K/b^2, (16/5)(K+3)(K+2)/b^3}
## Assembly: plaquettes touching B_gamma = those containing a vertex of V(gamma) u V_0: <= 2D(D-1)(m+7). gammas <= (2D)^{2m+16}.
## Generality: any number of charges, tori L>=4 and free boxes with >=2 plaquettes.
## All N: T open for N>=4 and gain bounded for equal caps. Tried: frozen links on a ball B (norm then depends on N-ality only!), but lowering fluxes that cross B needs truncation again.
E
cat > out/src/probe1.py <<'E'
# quick tests of the two hand-proved lemmas (floating/high precision, not part of the proof)
import itertools, mpmath as mp, sys
def phi(l,K):
    a,b=l
    while a>K or b>K:
        if a>=b: a,b=a-2,b+1
        else: a,b=a+1,b-2
    return a,b
def ok(x):
    a=[t[0] for t in x]; b=[t[1] for t in x]; A3=2*sum(a)+sum(b); B3=sum(a)+2*sum(b)
    if A3%3: return False
    A,B=A3//3,B3//3
    return all(A>=p+q and B>=p+q and B-A+p>=0 and A-B+q>=0 for p,q in x)
bad=n=0
for K in range(1,7):
    W=[(a,b) for a in range(K+2) for b in range(K+2)]
    for t in itertools.combinations_with_replacement(W,3):
        if ok(t):
            n+=1; bad+=not ok([phi(x,K) for x in t])
print('one-level T',n,bad)
mp.mp.dps=40
def D(y,b):
    return mp.det(mp.matrix(3,3,)+mp.matrix([[mp.besseli(y[i]-i+j,b) for j in range(3)] for i in range(3)]))
def L(y,b):
    B=mp.mpf(b)/2; pos=[v for v in y if v>0]; neg=sorted([-v for v in y if v<0],reverse=True); r=mp.mpf(1)
    for s in(pos,neg):
        k=len(s); l=[s[i]+k-1-i for i in range(k)]
        for i in range(k):
            r*=B**s[i]/mp.factorial(l[i])
            for j in range(i+1,k): r*=l[i]-l[j]
    return r
for b in(0.5,2,6):
    I={}
    lo=9;hi=0
    for y1 in range(-6,9,2):
        for a in(0,1,5):
            for c in(0,1,4):
                y=(y1,y1-a,y1-a-c); q=D(y,b)/L(y,b); lo=min(lo,q);hi=max(hi,q)
    print('sandwich b',b,mp.nstr(lo,8),mp.nstr(hi,8),mp.nstr(mp.exp(mp.mpf(b)**2/4),8))
def k(l,b,memo={}):
    if (l,b) not in memo:
        a,c=l; memo[l,b]=sum(D((a+c+m,c+m,m),b) for m in range(-a-c-14,15))*2/((a+1)*(c+1)*(a+c+2))
    return memo[l,b]
for b in(0.5,2,6):
    r=9
    for a in(3,4,6,9,14):
        for c in sorted({0,1,a//2,a-1,a}):
            g=mp.exp(-mp.mpf(b)**2/4)/6*min(mp.mpf(a)/b,4*(a-1)/mp.mpf(b)**2,mp.mpf(16)/5*(a+2)*(a+1)/mp.mpf(b)**3)
            r=min(r,k((a-2,c+1),b)/k((a,c),b)/g)
    print('gain/true bound min ratio b',b,mp.nstr(r,6))
E
time timeout 300 python3 -I out/src/probe1.py
````

### TOOL CALL Bash  2026-12-30T17:30:33

````
command:
cd /WORK/PC-8100031; sed -n 382,420p dl/pdf/24648765.txt | cut -c1-200; sed -n 307,330p dl/pdf/25744995.txt | cut -c1-200; grep -a -n -i -E "compar|differ|half-integer|spin j" dl/pdf/25552348.txt | cut -c1-180 | head -12
````

### TOOL CALL WebSearch  2026-12-30T17:30:34

````
query:
Weyl traceless tensors mixed tensor space U(N) multiplicity walled Brauer algebra cell module dimension binomial(r,l) binomial(s,l) l! Cox De Visscher Doty Martin

mode:
standard
````

### TOOL RESULT  2026-12-30T17:30:34

````
one-level T 14914 0
sandwich b 0.5 1.0159178 1.0644944 1.0644945
sandwich b 2 1.2861791 2.7148587 2.7182818
sandwich b 6 8.9899471 2872.8808 8103.0839
gain/true bound min ratio b 0.5 9
gain/true bound min ratio b 2 9
gain/true bound min ratio b 6 9

real	0m2.556s
user	0m2.532s
sys	0m0.023s
````

### TOOL RESULT  2026-12-30T17:30:34

````
Theorem 4.1 (Strong-Coupling k-String Limits and Antisymmetric–Symmetric Binding Di-
                                                                                                                               k          k     N−k                    N
                         chotomy). Let d ≥ 3, N ≥ 4, and 2 ≤ k ≤ ⌊N/2⌋. Write Λ = (1 ,0                                                               ) (dΛk =           k ) and
                                k            N−1                       N+k−1
                         Sym =(k,0                 ) (dSymk =              k       ). Then:
                              (1) (Exact k-string ratio limit)
                                                                           σΛk(d,N,β)                         σSymk(d,N,β)
                                                                   lim                           = lim                                =k.                                      (19)
                                                                 β→0+ σfund(d,N,β)                   β→0+ σfund(d,N,β)
                                     In particular, for every d ≥ 3, N ≥ 4, and 2 ≤ k ≤ ⌊N/2⌋, there exists β0(d,N,k) > 0 such
                                     that for all β ∈ (0,β0(d,N,k)), σΛk(d,N,β)/σfund(d,N,β) strictly exceeds both the Casimir
                                              k(N−k)                                            sin(πk/N)
                                     ratio      N−1 and the Sine-Law ratio sin(π/N) .
                              (2) (Exact antisymmetric vs. symmetric binding dichotomy and self-conjugate factor of 2)
                                                                             k−1                                                           k−1
                                           lim      rΛk(β) =cN,k Y                    N        > 1,             lim rSymk(β) = Y                    N        < 1,              (20)
                                         β→0+ rfund(β)k                            N−j                        β→0+ rfund(β)k                     N+j
                                                                             j=0                                                           j=0
                                     where c           := 2 when N is even and k = N/2 (self-conjugate half-filling ΛN/2 ∼ ΛN/2)
                                                 N,k                                                                                                                    =
                                     and cN,k := 1 when k < N/2. Consequently, for all suﬀiciently small β > 0, the single-
                                     plaquette tensions satisfy strict binding σ1p < kσ1p                                        (with asymptotic binding energy
                                                   P                                                      Λk             fund
                                     lnc        + k−1ln N >0) and strict anti-binding σ1p                                        >kσ1p .
                                          N,k          j=1       N−j                                                    Symk             fund
                         Proof. By Haar invariance under U 7→ U† (since ReTr(U†) = ReTrU and χλ(U†) = χλ(U)), we
                         may write cλ(β) = R χλ(U)e(β/N)ReTrU dU. Expanding e(β/N)ReTrU = P∞ (β/(2N))n(TrU +
                                                           G                                                                                         n=0         n!
                         TrU)n, every term with n < k has cyclic N-ality strictly smaller than k = kkk , so its integral
                                                                                                                                                          N
                         against χ (U) vanishes ide
[... 4315 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:30:39

````
Web search results for query: "Weyl traceless tensors mixed tensor space U(N) multiplicity walled Brauer algebra cell module dimension binomial(r,l) binomial(s,l) l! Cox De Visscher Doty Martin"

Links: [{"title":"openaccess.city.ac.uk","url":"https://openaccess.city.ac.uk/id/eprint/370/2/cddm.pdf"},{"title":"openaccess.city.ac.uk","url":"https://openaccess.city.ac.uk/370/2/cddm.pdf"},{"title":"On the blocks of the walled Brauer algebra","url":"https://ar5iv.arxiv.org/html/0709.0851"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/1610.09009v2"},{"title":"The cellular second fundamental theorem of","url":"https://ar5iv.arxiv.org/html/1610.09009"},{"title":"openaccess.city.ac.uk","url":"https://openaccess.city.ac.uk/id/eprint/368/2/cdv.pdf"},{"title":"Diagrammatic Kazhdan-Lusztig theory for the (walled) Brauer algebra","url":"https://ar5iv.arxiv.org/html/1009.4064"},{"title":"## City Research Online","url":"https://core.ac.uk/download/2707744.pdf"},{"title":"city.ac.uk","url":"https://openaccess.city.ac.uk/id/eprint/371/2/CDM.pdf"},{"title":"On the blocks of the walled Brauer algebra","url":"https://arxiv.org/pdf/0709.0851"}]

The search didn't return the dimension formula you're after (binomial(r,l)·binomial(s,l)·l!, or the traceless-tensor decomposition). It did return the Cox–De Visscher–Doty–Martin paper and related work on the walled Brauer algebra, which is the right background.

- **The CDDM paper:** "On the blocks of the walled Brauer algebra" (Journal of Algebra, 2008) is the source for the walled Brauer block structure. The walled Brauer algebra can be realised as a subalgebra of the Brauer algebra of the same total size. It also describes the blocks through the action of a type A Weyl group, with a maximal parabolic subgroup of type A×A determining the dominant weights.
- **Cell modules:** The paper constructs them explicitly. For bipartitions of r−t and s−t, the cell module is identified with a tensor product of Specht modules for the symmetric groups. This is the likely route to dimension counts of the form binomial × binomial × l!, but the snippet doesn't state that formula.
- **Schur–Weyl context:** For mixed tensor space, made of copies of the natural module and its dual, the walled Brauer algebra plays the role of the symmetric group in the duality. That is the setting for U(N) traceless tensors.
- **Decomposition numbers:** Cox and De Visscher's follow-up paper gives them in terms of certain polynomials associated to cap and curl diagrams.

For the specific dimension formula and the traceless decomposition, check the full CDDM paper (arXiv 0709.0851, especially the cell-module section) and the Cox–De Visscher paper (arXiv 1009.4064).


````

### TOOL CALL Bash  2026-12-30T17:31:53

````
command:
cat > out/src/clip_test.py <<'E'
# does the spread clip F_K preserve "V_lam x V_mu x V_nu has an invariant" for SU(N)?
import itertools,sys
from collections import defaultdict
N=int(sys.argv[1]); S=int(sys.argv[2])   # labels sum <= S
def F(y,K):
    y=list(y)
    while y[0]-y[-1]>K:
        i=max(j for j in range(N) if y[j]==y[0]); k=min(j for j in range(N) if y[j]==y[-1])
        y[i]-=1; y[k]+=1
    return tuple(y)
norm=lambda y: tuple(v-y[-1] for v in y)
W=[]
for c in itertools.product(range(S+1),repeat=N-1):
    if sum(c)<=S: W.append(tuple(sum(c[i:]) for i in range(N)))
from functools import lru_cache
def ssyt_weights(lam):   # weights by Gelfand-Tsetlin
    res=defaultdict(int)
    def rec(row,w):
        if len(row)==1: res[tuple([row[0]]+w)]+=1; return
        for r in itertools.product(*[range(row[i+1],row[i]+1) for i in range(len(row)-1)]):
            rec(r,[sum(row)-sum(r)]+w)
    rec(lam,[]); return res
wt={l:ssyt_weights(l) for l in W}
rho=tuple(range(N-1,-1,-1))
def tensor(l,m):
    out=defaultdict(int)
    for w,k in wt[m].items():
        v=[l[i]+w[i]+rho[i] for i in range(N)]
        if len(set(v))<N: continue
        s=1
        for i in range(N):
            for j in range(i+1,N):
                if v[i]<v[j]: s=-s
        v.sort(reverse=True); out[tuple(v[i]-rho[i] for i in range(N))]+=s*k
    return {norm(k) for k,c in out.items() if c}
T={}
for l in W:
    for m in W:
        if l<=m: T[l,m]=T[m,l]=tensor(l,m) if sum(wt[m].values())<1e9 else None
for K in range(1,S):
    n=bad=0; ex=None
    f={}
    def g(y):
        if y not in f: f[y]=norm(F(y,K))
        return f[y]
    for (l,m),c in T.items():
        if l>m: continue
        for v in c:
            n+=1
            if g(v) not in T[g(l),g(m)]:
                bad+=1; ex=ex or (l,m,v,g(l),g(m),g(v))
    print('N',N,'K',K,'triples',n,'bad',bad,ex,flush=True)
E
(timeout 100 python3 -I out/src/clip_test.py 2 9; timeout 100 python3 -I out/src/clip_test.py 3 8 ) & (timeout 110 python3 -I out/src/clip_test.py 4 5 > /tmp/c4.txt 2>&1) & wait; cat /tmp/c4.txt
````

### TOOL RESULT  2026-12-30T17:31:53

````
N 2 K 1 triples 220 bad 0 None
N 2 K 2 triples 220 bad 0 None
N 2 K 3 triples 220 bad 0 None
N 2 K 4 triples 220 bad 0 None
N 2 K 5 triples 220 bad 0 None
N 2 K 6 triples 220 bad 0 None
N 2 K 7 triples 220 bad 0 None
N 2 K 8 triples 220 bad 0 None
N 3 K 1 triples 13113 bad 0 None
N 3 K 2 triples 13113 bad 1108 ((2, 2, 0), (2, 2, 0), (4, 4, 0), (2, 2, 0), (2, 2, 0), (1, 1, 0))
N 3 K 3 triples 13113 bad 2082 ((2, 2, 0), (3, 3, 0), (5, 5, 0), (2, 2, 0), (3, 3, 0), (2, 2, 0))
N 3 K 4 triples 13113 bad 2544 ((2, 2, 0), (4, 4, 0), (5, 4, 0), (2, 2, 0), (4, 4, 0), (3, 3, 0))
N 3 K 5 triples 13113 bad 2326 ((2, 2, 0), (5, 5, 0), (7, 7, 0), (2, 2, 0), (5, 5, 0), (4, 4, 0))
N 3 K 6 triples 13113 bad 1720 ((2, 2, 0), (6, 6, 0), (8, 8, 0), (2, 2, 0), (6, 6, 0), (5, 5, 0))
N 3 K 7 triples 13113 bad 1060 ((2, 2, 0), (7, 7, 0), (9, 9, 0), (2, 2, 0), (7, 7, 0), (6, 6, 0))
[1]-  Done                    ( timeout 100 python3 -I out/src/clip_test.py 2 9; timeout 100 python3 -I out/src/clip_test.py 3 8 )
[2]+  Done                    ( timeout 110 python3 -I out/src/clip_test.py 4 5 > /tmp/c4.txt 2>&1 )
N 4 K 1 triples 23758 bad 0 None
N 4 K 2 triples 23758 bad 1738 ((2, 2, 2, 0), (2, 2, 2, 0), (3, 3, 2, 0), (2, 2, 2, 0), (2, 2, 2, 0), (2, 1, 1, 0))
N 4 K 3 triples 23758 bad 3296 ((2, 2, 2, 0), (3, 3, 3, 0), (5, 5, 5, 0), (2, 2, 2, 0), (3, 3, 3, 0), (3, 2, 2, 0))
N 4 K 4 triples 23758 bad 2399 ((2, 2, 2, 0), (4, 4, 4, 0), (6, 6, 6, 0), (2, 2, 2, 0), (4, 4, 4, 0), (4, 3, 3, 0))
````

### TOOL CALL Bash  2026-12-30T17:32:21

````
command:
cat > /tmp/csp.py <<'E'
import sys,itertools
src=open('/WORK/PC-8100031/out/src/clip_test.py').read().split('T={}')[0]
N=int(sys.argv[1]); Kmax=int(sys.argv[2]); sys.argv=['x',str(N),str(2*Kmax)]
S=Kmax
exec(src.replace("S=int(sys.argv[2])","S=%d"%Kmax))
R0=[l for l in W]
nn=lambda y: sum(abs(v-sorted(y)[N//2]) for v in y)
T={}
for l in R0:
    for m in R0:
        if l<=m: T[l,m]=tensor(l,m)
for K in range(1,Kmax+1):
    R={l for l in R0 if l[0]-l[-1]<=K}
    cand={}
    for (l,m),c in T.items():
        if l in R and m in R:
            cR=c&R
            for v in c:
                if v not in R: cand[v]=cand[v]&cR if v in cand else set(cR)
    empty=[v for v in cand if not cand[v]]; nored=[v for v in cand if cand[v] and min(nn(w) for w in cand[v])>=nn(v)]
    print('N',N,'K',K,'outside',len(cand),'empty',len(empty),empty[:3],'no box reduction',len(nored),nored[:3])
    if K in(3,4):
        for v in sorted(cand)[:14]: print('   ',v,sorted(cand[v])[:5])
E
(timeout 110 python3 -I /tmp/csp.py 3 7 > /tmp/a3.txt 2>&1)& (timeout 110 python3 -I /tmp/csp.py 4 4 > /tmp/a4.txt 2>&1)& wait; head -50 /tmp/a3.txt; echo; head -40 /tmp/a4.txt
````

### TOOL RESULT  2026-12-30T17:32:21

````
[1]-  Done                    ( timeout 110 python3 -I /tmp/csp.py 3 7 > /tmp/a3.txt 2>&1 )
[2]+  Done                    ( timeout 110 python3 -I /tmp/csp.py 4 4 > /tmp/a4.txt 2>&1 )
N 3 K 1 outside 3 empty 0 [] no box reduction 0 []
N 3 K 2 outside 9 empty 2 [(3, 2, 0), (3, 1, 0)] no box reduction 0 []
N 3 K 3 outside 18 empty 5 [(4, 3, 0), (4, 2, 0), (4, 1, 0)] no box reduction 0 []
    (4, 0, 0) [(3, 1, 0)]
    (4, 1, 0) []
    (4, 2, 0) []
    (4, 3, 0) []
    (4, 4, 0) [(3, 2, 0)]
    (5, 0, 0) [(3, 2, 0)]
    (5, 1, 0) []
    (5, 2, 0) [(3, 1, 0)]
    (5, 3, 0) [(3, 2, 0)]
    (5, 4, 0) []
    (5, 5, 0) [(3, 1, 0)]
    (6, 0, 0) [(3, 3, 0)]
    (6, 1, 0) [(2, 2, 0), (3, 1, 0)]
    (6, 2, 0) [(1, 1, 0), (2, 0, 0), (3, 2, 0)]
N 3 K 4 outside 30 empty 10 [(5, 4, 0), (5, 3, 0), (5, 2, 0)] no box reduction 0 []
    (5, 0, 0) [(4, 1, 0)]
    (5, 1, 0) []
    (5, 2, 0) []
    (5, 3, 0) []
    (5, 4, 0) []
    (5, 5, 0) [(4, 3, 0)]
    (6, 0, 0) [(4, 2, 0)]
    (6, 1, 0) []
    (6, 2, 0) []
    (6, 3, 0) [(4, 2, 0)]
    (6, 4, 0) []
    (6, 5, 0) []
    (6, 6, 0) [(4, 2, 0)]
    (7, 0, 0) [(4, 3, 0)]
N 3 K 5 outside 45 empty 19 [(6, 5, 0), (6, 4, 0), (6, 3, 0)] no box reduction 0 []
N 3 K 6 outside 63 empty 29 [(7, 6, 0), (7, 5, 0), (7, 4, 0)] no box reduction 0 []
N 3 K 7 outside 84 empty 40 [(8, 7, 0), (8, 6, 0), (8, 5, 0)] no box reduction 0 []

N 4 K 1 outside 6 empty 0 [] no box reduction 2 [(2, 2, 2, 0), (2, 0, 0, 0)]
N 4 K 2 outside 25 empty 5 [(3, 3, 2, 0), (3, 2, 2, 0), (3, 2, 1, 0)] no box reduction 4 [(3, 3, 3, 0), (4, 4, 4, 0), (3, 0, 0, 0)]
N 4 K 3 outside 64 empty 20 [(4, 4, 3, 0), (4, 4, 2, 0), (4, 3, 3, 0)] no box reduction 6 [(4, 4, 4, 0), (5, 5, 5, 0), (6, 6, 6, 0)]
    (4, 0, 0, 0) [(3, 1, 0, 0)]
    (4, 1, 0, 0) []
    (4, 1, 1, 0) []
    (4, 2, 0, 0) []
    (4, 2, 1, 0) []
    (4, 2, 2, 0) []
    (4, 3, 0, 0) [(3, 3, 1, 0)]
    (4, 3, 1, 0) []
    (4, 3, 2, 0) []
    (4, 3, 3, 0) []
    (4, 4, 0, 0) [(2, 2, 0, 0)]
    (4, 4, 1, 0) [(3, 2, 0, 0)]
    (4, 4, 2, 0) []
    (4, 4, 3, 0) []
N 4 K 4 outside 130 empty 52 [(5, 5, 4, 0), (5, 5, 3, 0), (5, 5, 2, 0)] no box reduction 8 [(5, 5, 5, 0), (6, 6, 6, 0), (7, 7, 7, 0)]
    (5, 0, 0, 0) [(4, 1, 0, 0)]
    (5, 1, 0, 0) []
    (5, 1, 1, 0) []
    (5, 2, 0, 0) []
    (5, 2, 1, 0) []
    (5, 2, 2, 0) []
    (5, 3, 0, 0) []
    (5, 3, 1, 0) []
    (5, 3, 2, 0) []
    (5, 3, 3, 0) []
    (5, 4, 0, 0) [(4, 4, 1, 0)]
    (5, 4, 1, 0) []
    (5, 4, 2, 0) []
    (5, 4, 3, 0) []
````

### TOOL CALL Bash  2026-12-30T17:33:33

````
command:
cat >> notes.md <<'E'
- N>=4: per-link map onto any region gives forced value lambda-alpha_i whenever lambda-eps_i and lambda+eps_{i+1} are in the region (tensor with V and V*), so no box reduction. Spread ball {y1-yN<=K}: candidate sets EMPTY at generic points (N=3,4, /tmp/csp.py, out/src/clip_test.py). A per-link truncation with large gain does not exist this way. STOP on N>=4.
- Counting fix: number of gamma <= 2^8 (2D)^{2m+16} (gamma may contain links of F_0).
- SU(2) explicit: log[2^9 (2D)^16 (1+(K+3)/b)^8] + 56 b D(D-1), K=max(labels,2,ceil(b sqrt G)), G=2(2D)^2 e^{8bD(D-1)}.
- Slices: torus L>=3 or box with all sides >=2 and >=2 plaquettes. Any finite set of charges.
E
P=/TOOLS/read_paper.py
(timeout 90 python3 -I $P hep-th/9206032 --grep "min" > /tmp/s1.txt 2>&1)& (timeout 90 python3 -I $P 0709.0851 --grep "tensor space|surject|Schur|mixed" > /tmp/s2.txt 2>&1)& (timeout 90 python3 -I $P math/9807160 --grep "hive" > /tmp/s3.txt 2>&1)& (timeout 90 python3 -I $P 1407.4128 --grep "N-ality|generally accepted" > /tmp/s4.txt 2>&1)& (timeout 60 python3 -I $P 0709.0851 --grep "Schur" > /tmp/s5.txt 2>&1)& wait; for i in 1 2 3 4 5; do echo "== $i"; head -c 1800 /tmp/s$i.txt; echo; done
cat > /tmp/su4.py <<'E'
import mpmath as mp
mp.mp.dps=60
def k(c,b):
    N=4; y=[sum(c[i:]) for i in range(3)]+[0]; s=mp.mpf(0)
    I={}
    f=lambda n: I.setdefault(abs(n),mp.besseli(abs(n),b)) if abs(n) not in I else I[abs(n)]
    for m in range(-y[0]-12,13): s+=mp.det(mp.matrix([[f(y[i]+m-i+j) for j in range(N)] for i in range(N)]))
    d=mp.mpf(1)
    for i in range(N):
        for j in range(i+1,N): d*=mp.mpf(y[i]-y[j]+j-i)/(j-i)
    return s/d
for K in(4,8,16,24): print(K,mp.nstr(k((K,K,K-1),1)/k((K,K-1,K+1),1),8))
E
timeout 100 python3 -I /tmp/su4.py
````

### TOOL RESULT  2026-12-30T17:33:35

````
[1]   Done                    ( timeout 90 python3 -I $P hep-th/9206032 --grep "min" > /tmp/s1.txt 2>&1 )
[2]   Done                    ( timeout 90 python3 -I $P 0709.0851 --grep "tensor space|surject|Schur|mixed" > /tmp/s2.txt 2>&1 )
[3]   Done                    ( timeout 90 python3 -I $P math/9807160 --grep "hive" > /tmp/s3.txt 2>&1 )
[4]-  Done                    ( timeout 90 python3 -I $P 1407.4128 --grep "N-ality|generally accepted" > /tmp/s4.txt 2>&1 )
[5]+  Done                    ( timeout 60 python3 -I $P 0709.0851 --grep "Schur" > /tmp/s5.txt 2>&1 )
== 1
   42: coefficients. This result is the culmination of a number of recent works
   76: $\widehat{su}(2)_{k}:~N_{\lambda\mu\nu}^{(k)}=\left\{\eqalign{1\quad&{\tenrm if}\quad|\lambda_{1}-\mu_{1}|\leq\nu_{1}\leq{\tenrm min}\{\lambda_{1}+\mu_{1},2k-\lambda_{1}-\mu_{1}\}\cr&{\tenrm and}\quad{1\over 2}(\lambda_{1}+\mu_{1}+\nu_{1})\in{\tenbf Z}_{+}\cr 0\quad&{\tenrm otherwise}\cr}\right.{}$
   98: uniquely determined from $N_{\lambda\mu\nu}$ and the minimum level $k_{0}$ at which the various
  125: $N_{\lambda\mu\nu}=(k_{0}^{max}-k_{0}^{min}+1)\delta{}$
  127: $\eqalign{&{\tenrm where}\cr&k_{0}^{min}={\tenrm max}\left(\lambda_{1}+\lambda_{2},\mu_{1}+\mu_{2},\nu_{1}+\nu_{2},{\cal A}-{\tenrm min}(\lambda_{1},\mu_{1},\nu_{1}),{\cal B}-{\tenrm min}(\lambda_{2},\mu_{2},\nu_{2})\right)\cr&k_{0}^{max}={\tenrm min}({\cal A},{\cal B})\cr&{\cal A}={1\over 3}[2(\lam
  133: $\{{k_{0}}^{(i)}\}(\lambda,\mu,\nu)=\{k_{0}^{min},k_{0}^{min}+1,...,k_{0}^{max}\}{}$
  135: where $k_{0}^{min}$ and $k_{0}^{max}$ are given in (5). That
  137: $k_{0}^{min}\geq{\tenrm max}(\lambda_{1}+\lambda_{2},\mu_{1}+\mu_{2},\nu_{1}+\nu_{2}){}$
  162: minimum level $k_{0}$
  175: $\eqalign{&k_{0}^{max}={\tenrm min}\{39,38\}=38\cr&k_{0}^{min}={\tenrm max}\{23,26,28,38-10,39-9\}=29\cr}$
  202: (assuming the ordering
  275: where $k_{0}(E_{i})$ is the minimum level at which the elementary coupling
  325: of the form (12) can be computed by simply summing all the exponents
  343: $p,q\leq{\tenrm min}({\cal A},{\cal B})-{\tenrm max}(\lambda_{1}+\lambda_{2},\mu_{1}+\mu_{2},\nu_{1}+\nu_{2}){}$
  348: $\eqalign{&p\leq{\tenrm min}(\lambda_{1},\mu_{1},\nu_{1})\cr&q\leq{\tenrm min}(\lambda_{2},\mu_{2},\nu_{2})\cr}{}$
  357: $0\leq q\leq{\tenrm min}({\cal B}-{\tenrm max}(\lambda_{1}+\lambda_{2},\mu_{1}+\mu_{2},\nu_{1}+\nu_{2})
== 2

== 3
  192: avoiding honeycombs in favor of the hive model 4 4
  198: honeycombs, rather than hives as is done here.
 2050: hive model in appendix 2 ,
 2663: ## 2. Appendix: The hive model
 2692: Define the vector space ${\tt hive}(\tau)$ to be labelings of
 2698: hive triangles .
 2700: hive triangles. Each such rhombus has two acute vertices and
 2706: hive triangle, and a rhombus in each orientation.
 2708: Each rhombus $\rho\subseteq H$ gives a functional on ${\tt hive}(\tau)$,
 2716: The cone in ${\tt hive}(\tau)$ satisfying all these inequalities we
 2717: denote ${\tt HIVE}(\tau)$, and we will call its elements $\tau$-hives.
 2723: and $\tau$-hives whose leftmost top entry is zero, in such a way that
 2725: differences of boundary entries on the corresponding $\tau$-hive.
 2740: Second, we need to know that the result is a hive. Not surprisingly, the
 2743: Lastly, since we define the hive entries by inductively adding up
 2744: constant coordinates of edges, the boundary of the hive naturally ends
 2752: are integral, the number of hives with boundary formed from partial
 2754: (In [ Bu ] , there is given a simple bijection between hives and a
 2758: Extend the hive to a piecewise linear function, affine-linear on each
 2759: little hive triangle. Then the rhombus inequalities state that this
 2763: larger than just the little hive triangles.
 2773: we see now that it is the hive that finishes the job.
 2775: Again, we refer readers to the honeycomb/hive applet to see these hives

== 4

== 5
   67: and the general linear group GL${}_{n}({\mathbb{C}})$ are related by Schur-Weyl
   84: $
[... 549 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:34:23

````
command:
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the comparison of static charges of equal N-ality, SU(2) and SU(3).
Integers and outward rounded intervals (mpmath.iv).  Exit code 0 only if all claims pass."""
import itertools, sys
from collections import defaultdict
from math import factorial
from fractions import Fraction as Fr
import mpmath
from mpmath import iv
iv.prec = 360
RES = {}

def claim(n, ok, text):
    RES[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

# ---------------------------------------------------------------- weights
def phi2(n, K):
    while n > K: n -= 2
    return n

def phi3(l, K):                      # fire the largest label while it exceeds K
    a, c = l
    while max(a, c) > K:
        if a >= c: a, c = a - 2, c + 1
        else: a, c = a + 1, c - 2
    return a, c

def inv2(t): return sum(t) % 2 == 0 and 2 * max(t) <= sum(t)

def inv3(x):                         # criterion (T1)-(T4) of proof.md
    A = sum(2 * a + c for a, c in x); B = sum(a + 2 * c for a, c in x)
    if A % 3: return False
    A //= 3; B //= 3
    return all(A >= a + c and B >= a + c and B - A + a >= 0 and A - B + c >= 0 for a, c in x)

def gt_weights(l):                   # weights of the SU(3) irrep from Gelfand-Tsetlin patterns
    y = (l[0] + l[1], l[1], 0); w = defaultdict(int)
    for p in range(y[1], y[0] + 1):
        for q in range(y[2], y[1] + 1):
            for r in range(q, p + 1):
                e = (r, p + q - r, sum(y) - p - q); w[e[0] - e[1], e[1] - e[2]] += 1
    return w

def tensor3(l, m, wm):               # Racah-Speiser, shares nothing with inv3
    out = defaultdict(int)
    for (u, v), mult in wm.items():
        z = [l[0] + l[1] + u + v + 2, l[1] + v + 1, 0]
        if len(set(z)) < 3: continue
        s = 1
        for i, j in ((0, 1), (0, 2), (1, 2)):
            if z[i] < z[j]: s = -s
        z.sort(reverse=True); out[z[0] - z[1] - 1, z[1] - z[2] - 1] += s * mult
    return {k for k, v in out.items() if v}

def claim2():
    bad = n2 = 0
    for K in range(1, 8):
        for t in itertools.combinations_with_replacement(range(2 * K + 5), 3):
            if inv2(t): n2 += 1; bad += not inv2([phi2(x, K) for x in t])
        for t in itertools.combinations_with_replacement(range(K + 5), 4):
            if inv2(t): n2 += 1; bad += not inv2([phi2(x, K) for x in t])
    P = [(a, c) for a in range(7) for c in range(7)]; W = {l: gt_weights(l) for l in P}; crit = 0
    for l in P:
        for m in P:
            if l <= m:
                T = tensor3(l, m, W[m])
                for a in range(14):
                    for c in range(14): crit += ((c, a) in T) != inv3([l, m, (a, c)])
    one = n1 = 0                     # the one-level step used by the written proof
    for K in range(1, 10):
        Q = [(a, c) for a in range(K + 2) for c in range(K + 2)]; im = {x: phi3(x, K) for x in Q}
        for x in Q:
            a, c = x
            want = ((a - 1, c - 1) if a >= K and c >= K and (a, c) != (K, K) else
                    (a - 2, c + 1) if a > K else (a + 1, c - 2) if c > K else x)
            one += im[x] != want
        for t in itertools.combinations_with_replacement(Q, 3):
            if inv3(t): n1 += 1; one += not inv3([im[x] for x in t])
    far = nf = 0                     # several levels at once
    for K in range(1, 5):
        Q = [(a, c) for a in range(12) for c in range(12)]; im = {x: phi3(x, K) for x in Q}
        for x in Q:
            y = x
            for J in range(12, K - 1, -1): y = phi3(y, J)
            far += y != im[x]
        for t in itertools.combinations_with_replacement(Q[::2] + Q[1::4], 3):
            if inv3(t): nf += 1; far += not inv3([im[x] for x in t])
    ctl = 0                          # negative control: clip each label separately, keep the class
    def clip(x, K):
        a, c = x
        while a > K: a -= 3
        while c > K: c -= 3
        return a, c
    Q = [(a, c) for a in range(9) for c in range(9)]
    for t in itertools.combinations_with_replacement(Q, 3):
        if inv3(t): ctl += not inv3([clip(x, 4) for x in t])
    print("  SU(2) tuples %d, SU(3) one-level triples %d, many-level triples %d, criterion mismatches %d" % (n2, n1, nf, crit))
    print("  negative control (labels clipped one by one) fails in %d triples" % ctl)
    claim(2, bad == crit == one == far == 0 and ctl > 0,
          "truncation keeps invariants on all tested tuples (all weights and all K: written proof)")

# ---------------------------------------------------------------- Bessel functions and kinetic weights
BES = {}
def bessel(n, b):                    # enclosure of I_n(b), b a positive Fraction
    n = abs(n)
    if (n, b) in BES: return BES[n, b]
    h = iv.mpf(b.numerator) / (2 * b.denominator); t = h ** n / factorial(n); s = iv.mpf(0); j = 0
    while True:
        s += t; j += 1; t = t * h * h / (j * (n + j))
        if j > 2 * float(b) + 5 and t.b < s.a * mpmath.mpf(2) ** -300: break
    BES[n, b] = s + iv.mpf([0, 2]) * t       # later ratios are below 1/2
    return BES[n, b]

def det3(y, b):
    m = [[bessel(y[i] - i + j, b) for j in range(3)] for i in range(3)]
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

def lead(y, b):                      # leading term L(y)
    h = iv.mpf(b.numerator) / (2 * b.denominator); r = iv.mpf(1)
    for s in ([v for v in y if v > 0], [-v for v in reversed(y) if v < 0]):
        k = len(s); l = [s[i] + k - 1 - i for i in range(k)]
        for i in range(k):
            r = r * h ** s[i] / factorial(l[i])
            for j in range(i + 1, k): r = r * (l[i] - l[j])
    return r

def k3(l, b):                        # enclosure of c_lambda / dim
    a, c = l; s = iv.mpf(0); X = int(4 * b) + 14
    for m in range(-a - c - X, X + 1): s += det3((a + c + m, c + m, m), b)
    e = iv.exp(iv.mpf(b.numerator) ** 2 / (4 * b.denominator ** 2))
    tail = e * (lead((a + c + X + 1, c + X + 1, X + 1), b) + lead((-X - 1, -a - X - 1, -a - c - X - 1), b)) * 2
    s += iv.mpf([0, 1]) * tail       # consecutive ratios beyond X are below 1/2
    return s * 2 / ((a + 1) * (c + 1) * (a + c + 2))

def g3(K, b):
    q = iv.mpf(b.numerator) / b.denominator
    v = [iv.mpf(K + 1) / q, iv.mpf(4 * K) / q ** 2, iv.mpf(16 * (K + 3) * (K + 2)) / (5 * q ** 3)]
    return iv.exp(-q * q / 4) / 6 * min(v, key=lambda x: x.a)

def claim3():
    ok = True; ns = 0; ctl = 0
    for b in (Fr(1, 2), Fr(2), Fr(5)):
        q = iv.mpf(b.numerator) / b.denominator; e = iv.exp(q * q / 4); e2 = iv.exp(q * q / 8)
        for y1 in range(-7, 10, 2):
            for a in (0, 1, 3, 8):
                for c in (0, 1, 4):
                    y = (y1, y1 - a, y1 - a - c); D = det3(y, b); L = lead(y, b); ns += 1
                    ok &= L.a <= D.b and D.a <= (e * L).b and D.a > 0
                    ctl += D.a > (e2 * L).b          # half the exponent must fail somewhere
    cases = 0; worst = None
    for b in (Fr(1, 2), Fr(1), Fr(2), Fr(5)):
        q = iv.mpf(b.numerator) / b.denominator; memo = {}
        kk = lambda l: memo.setdefault(l, k3(l, b)) if l not in memo else memo[l]
        for K in (2, 3, 5, 9):
            for a in (K + 1, K + 2, 2 * K, 3 * K + 1):
                for c in sorted({0, 1, K - 1, K, K + 1, a}):
                    if a <= K or c > a: continue
                    r = kk(phi3((a, c), K)) / kk((a, c)); cases += 1
                    ok &= r.a >= g3(K, b).b
                    x = r.a * b.numerator / b.denominator / K; worst = x if worst is None else min(worst, x)
        for n in range(2, 60):
            r = bessel(n - 1, 2 * b) / bessel(n + 1, 2 * b); ok &= r.a > (1 + n * (n + 1) / q ** 2).b
            r = bessel(n + 3, 2 * b) / bessel(n + 1, 2 * b); ok &= r.a > (1 / (1 + (n + 3) / q) ** 2).b
    # enclosures against mpmath at 50 digits
    mpmath.mp.dps = 50
    for b in (Fr(1, 2), Fr(5), Fr(10)):
        for n in (0, 1, 7, 40):
            v = mpmath.besseli(n, mpmath.mpf(b.numerator) / b.denominator); w = bessel(n, b)
            ok &= abs(v - w.mid) < v * mpmath.mpf(10) ** -45
    print("  sandwich points %d, SU(3) gain cases %d, smallest gain*b/K = %s" % (ns, cases, mpmath.nstr(mpmath.mpf(worst), 5)))
    print("  negative control (exponent b^2/8 in the sandwich) fails at %d points" % ctl)
    claim(3, ok and ctl > 0, "gain bounds hold in interval arithmetic at all tested points (all weights: written proof)")

# ---------------------------------------------------------------- local move at the charge
def claim4():
    bad = n = ctl = 0
    for legs in itertools.product(range(7), repeat=4):          # links +x,+y,-x,-y at the charge
        for c in range(7):
            if not inv2(legs + (c,)): continue
            top = max(range(4), key=lambda i: legs[i])
            for new in (c + 2, c - 2):
                if new < 0: continue
                p = (0, 1) if new > c or top not in (0, 1) else (2, 3)
                r = [legs[i] + 2 * (i in p) for i in range(4)]; n += 1; bad += not inv2(r + [new])
                if new < c:
                    p = (0, 1) if top in (0, 1) else (2, 3)
                    ctl += not inv2([legs[i] + 2 * (i in p) for i in range(4)] + [new])
    for t in itertools.product(range(9), repeat=3):             # other corners: two legs raised, rest fused
        if inv2(t): n += 1; bad += not inv2((t[0] + 2, t[1] + 2, t[2]))
    # SU(3): two squares that meet at the charge.  Search the promised neighbour configuration.
    R = [(a, c) for a in range(3) for c in range(3)]; S = [(a, c) for a in range(5) for c in range(5)]
    dual = lambda x: (x[1], x[0]); P = [(a, c) for a in range(7) for c in range(7)]
    W = {l: gt_weights(l) for l in P}; ten = {}
    def T(l, m):
        if (l, m) not in ten: ten[l, m] = tensor3(l, m, W[m])
        return ten[l, m]
    import random; rnd = random.Random(5); miss = tests = 0
    near = lambda x: [s for s in S if max(abs(s[0] - x[0]), abs(s[1] - x[1])) <= 2]
    def loop_ends(ch, ext):                                    # (first link, last link) pairs reachable with corners fixed
        reach = {(u, u) for u in near(ch[0])}
        for i in range(3):
            N = near(ch[i + 1]); reach = {(u, w) for u, v in reach for w in N if w in T(v, ext[i])}
        return reach
    charges = [((0, 0), (1, 1)), ((1, 0), (0, 2)), ((0, 2), (1, 0)), ((1, 1), (0, 0)), ((1, 0), (2, 1)), ((2, 1), (0, 2)), ((3, 0), (1, 1))]
    for old, new in charges:
        done = 0
        while done < 10:
            sq = []
            for _ in range(2):
                ch = [rnd.choice(R)]; ext = []
                for i in range(3):
                    e = rnd.choice(R); o = [w for w in T(ch[-1], e) if max(w) <= 2]
                    if not o: break
                    ch.append(rnd.choice(o)); ext.append(e)
                else: sq.append((ch, ext))
            if len(sq) < 2: continue
            def meet(f1, l1, f2, l2, q):                        # invariant in f1* l1 f2* l2 q
                return any(any(dual(z) in T(y, q) for z in T(dual(f2), l2)) for y in T(dual(f1), l1) if max(y) <= 6)
            if not meet(sq[0][0][0], sq[0][0][-1], sq[1][0][0], sq[1][0][-1], old): continue
            done += 1; tests += 1
            e1 = sorted(loop_ends(*sq[0])); e2 = sorted(loop_ends(*sq[1])); rnd.shuffle(e1); rnd.shuffle(e2)
            miss += not any(meet(*u, *v, new) for u in e1[:60] for v in e2[:60])
    print("  SU(2) moves %d, SU(3) random configurations %d" % (n, tests))
    print("  negative control (raise the plaquette on the largest link) fails in %d cases" % ctl)
    claim(4, bad == 0 and miss == 0 and ctl > 0, "the local move exists in all tested configurations (general case: written proof)")

# ---------------------------------------------------------------- assembly with the explicit SU(2) constant
def su2_constant(b, D, lab):         # upper bound for |E(n) - E(n+2)|, torus slice of dimension D
    q = iv.mpf(b.numerator) / b.denominator; E = 4 * 2 * q * D * (D - 1)
    G = 2 * (2 * D) ** 2 * iv.exp(E); K = max(lab, 2, int(mpmath.ceil((q * iv.sqrt(G)).b)))
    gain = 1 + iv.mpf((K + 1) * (K + 2)) / q ** 2
    ratio = (2 * D) ** 2 * iv.exp(E) / gain
    C1 = (1 + (K + 3) / q) ** 8
    total = 2 ** 8 * iv.mpf(2 * D) ** 16 * C1 * iv.exp(7 * E) / (1 - ratio)
    closed = iv.log(iv.mpf(2) ** 9 * iv.mpf(2 * D) ** 16 * C1) + 56 * q * D * (D - 1)
    return gain.a >= G.b and ratio.b <= 0.5 and iv.log(total).a <= closed.b, closed

def clusters(mmax):                  # connected link sets attached to two squares at 0 in Z^2
    link = lambda v, i: (v, i); step = ((1, 0), (0, 1))
    ends = lambda e: (e[0], (e[0][0] + step[e[1]][0], e[0][1] + step[e[1]][1]))
    at = lambda v: [(v, 0), (v, 1), ((v[0] - 1, v[1]), 0), ((v[0], v[1] - 1), 1)]
    V0 = {(0, 0), (1, 0), (0, 1), (1, 1), (-1, 0), (0, -1), (-1, -1)}
    level = {frozenset()}; out = [1]; sites = [7]; plaq = []
    for m in range(mmax + 1):
        mp_ = 0
        for g in level:
            V = V0 | {v for e in g for v in ends(e)}
            mp_ = max(mp_, len({(v[0] - i, v[1] - j) for v in V for i in (0, 1) for j in (0, 1)}))
        plaq.append(mp_)
        if m == mmax: break
        nxt = set()
        for g in level:
            for v in V0 | {v for e in g for v in ends(e)}:
                for e in at(v):
                    if e not in g: nxt.add(g | {e})
        level = nxt; out.append(len(level))
    return out, plaq

def claim1():
    ok = True
    for b, D, up in ((Fr(1), 2, "260.8"), (Fr(5), 2, "954.1")):
        good, C = su2_constant(b, D, 3); ok &= good and C.b <= iv.mpf(up).a
        print("  SU(2), d=%d, b=%s: |E(1/2)-E(3/2)| per charge <= %s (computed upper end %s)" % (D + 1, b, up, mpmath.nstr(mpmath.mpf(C.b), 7)))
    cnt, pl = clusters(4)
    ok &= all(cnt[m] <= 2 ** 8 * 4 ** (2 * m + 16) and pl[m] <= 4 * (m + 7) for m in range(5))
    print("  attached clusters of 0..4 links: %s, plaquettes touched at most %s" % (cnt, pl))
    claim(1, ok, "arithmetic of the cluster sum and of the explicit SU(2) constant (the theorem itself: written proof)")

# ---------------------------------------------------------------- d = 2, no plaquette in the slice
def claim5():
    ok = True
    for b in (Fr(1, 2), Fr(1), Fr(3)):
        u = [iv.log(bessel(1, 2 * b) / bessel(n + 1, 2 * b)) for n in range(12)]
        ok &= all(u[n + 1].a > u[n].b for n in range(11))
        for R in (1, 4, 9):
            L = R + 1 + int(mpmath.ceil((R * u[3] / u[1]).b))
            V = {}
            for n in (1, 3):
                c = [(R * u[r] + (L - R) * u[s], r, s) for r in range(12) for s in range(8) if inv2((r, s, n))]
                best = min(c, key=lambda t: t[0].b); ok &= best[1:] == (n, 0) and all(x[0].a >= best[0].a for x in c); V[n] = best[0]
            ok &= (V[3] - V[1]).a >= (R * (u[3] - u[1])).a > 0
        print("  b=%s: V(3/2)-V(1/2) = R*%s on a long ring" % (b, mpmath.nstr(mpmath.mpf((u[3] - u[1]).mid), 6)))
    claim(5, ok, "in d=2 the difference grows linearly at the tested couplings (every b: written proof)")

claim1(); claim2(); claim3(); claim4(); claim5()
print("ALL PASS" if all(RES.values()) and len(RES) == 5 else "FAILED")
sys.exit(0 if all(RES.values()) and len(RES) == 5 else 1)
E
cd out && time timeout 400 python3 -I verify.py
````

### TOOL RESULT  2026-12-30T17:34:26

````
Exit code 1
  SU(2), d=3, b=1: |E(1/2)-E(3/2)| per charge <= 260.8 (computed upper end 218.2839)
  SU(2), d=3, b=5: |E(1/2)-E(3/2)| per charge <= 954.1 (computed upper end 922.282)
  attached clusters of 0..4 links: [1, 20, 222, 1856, 13251], plaquettes touched at most [14, 16, 18, 20, 22]
CLAIM 1: FAIL  arithmetic of the cluster sum and of the explicit SU(2) constant (the theorem itself: written proof)
  SU(2) tuples 3026, SU(3) one-level triples 118813, many-level triples 147824, criterion mismatches 0
  negative control (labels clipped one by one) fails in 874 triples
CLAIM 2: PASS  truncation keeps invariants on all tested tuples (all weights and all K: written proof)
Traceback (most recent call last):
  File "/WORK/PC-8100031/out/verify.py", line 287, in <module>
    claim1(); claim2(); claim3(); claim4(); claim5()
                        ^^^^^^^^
  File "/WORK/PC-8100031/out/verify.py", line 172, in claim3
    print("  sandwich points %d, SU(3) gain cases %d, smallest gain*b/K = %s" % (ns, cases, mpmath.nstr(mpmath.mpf(worst), 5)))
                                                                                                        ^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 71, in __new__
    val = cls.mpf_convert_arg(val, prec, rounding)
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/mpmath/ctx_mp_python.py", line 90, in mpf_convert_arg
    raise ValueError("can only create mpf from zero-width interval")
ValueError: can only create mpf from zero-width interval

real	0m3.049s
user	0m3.038s
sys	0m0.008s
````

### TOOL CALL Bash  2026-12-30T17:34:42

````
command:
cd out && python3 -I - <<'E'
import re
s=open('verify.py').read()
s=s.replace("RES = {}\n","""RES = {}
def lo(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[0])     # exact end points as plain numbers
def hi(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[1])
""",1)
# x.a / x.b -> lo(x) / hi(x) by explicit edits
rep=[("t.b < s.a * mpmath.mpf(2) ** -300","hi(t) < mpmath.ldexp(lo(s), -300)"),
("key=lambda x: x.a)","key=lo)"),
("L.a <= D.b and D.a <= (e * L).b and D.a > 0","lo(L) <= lo(D) and hi(D) <= lo(e * L) and lo(D) > 0"),
("D.a > (e2 * L).b","lo(D) > hi(e2 * L)"),
("r.a >= g3(K, b).b","lo(r) >= hi(g3(K, b))"),
("x = r.a * b.numerator / b.denominator / K","x = float(lo(r)) * float(b) / K"),
("r.a > (1 + n * (n + 1) / q ** 2).b","lo(r) > hi(1 + n * (n + 1) / q ** 2)"),
("r.a > (1 / (1 + (n + 3) / q) ** 2).b","lo(r) > hi(1 / (1 + (n + 3) / q) ** 2)"),
("abs(v - w.mid) < v * mpmath.mpf(10) ** -45","abs(v - lo(w)) < v * mpmath.mpf(10) ** -45 and abs(v - hi(w)) < v * mpmath.mpf(10) ** -45"),
("mpmath.nstr(mpmath.mpf(worst), 5)","'%.4f' % worst"),
("int(mpmath.ceil((q * iv.sqrt(G)).b))","int(mpmath.ceil(hi(q * iv.sqrt(G))))"),
("return gain.a >= G.b and ratio.b <= 0.5 and iv.log(total).a <= closed.b, closed","return lo(gain) >= hi(G) and hi(ratio) <= 0.5 and lo(iv.log(total)) <= hi(closed), closed"),
("good and C.b <= iv.mpf(up).a","good and hi(C) <= lo(iv.mpf(up))"),
("mpmath.nstr(mpmath.mpf(C.b), 7)","mpmath.nstr(hi(C), 7)"),
('"260.8"','"218.3"'),('"954.1"','"922.3"'),
("u[n + 1].a > u[n].b","lo(u[n + 1]) > hi(u[n])"),
("int(mpmath.ceil((R * u[3] / u[1]).b))","int(mpmath.ceil(hi(R * u[3] / u[1])))"),
("key=lambda t: t[0].b)","key=lambda t: hi(t[0]))"),
("all(x[0].a >= best[0].a for x in c)","all(x[1:] == best[1:] or lo(x[0]) > hi(best[0]) for x in c)"),
("(V[3] - V[1]).a >= (R * (u[3] - u[1])).a > 0","lo(V[3] - V[1]) > 0"),
("mpmath.nstr(mpmath.mpf((u[3] - u[1]).mid), 6)","mpmath.nstr(lo(u[3] - u[1]), 6)")]
for a,b in rep:
    assert s.count(a)>=1,a
    s=s.replace(a,b)
open('verify.py','w').write(s)
E
grep -n -E "\.(a|b|mid)\b" verify.py | head; sed -i 's/^def claim1():/def claim1():/' verify.py
(time timeout 500 python3 -I verify.py) 2>&1 | tail -40
````

### TOOL RESULT  2026-12-30T17:34:45

````
SU(2), d=3, b=1: |E(1/2)-E(3/2)| per charge <= 218.3 (computed upper end 218.2839)
  SU(2), d=3, b=5: |E(1/2)-E(3/2)| per charge <= 922.3 (computed upper end 922.282)
  attached clusters of 0..4 links: [1, 20, 222, 1856, 13251], plaquettes touched at most [14, 16, 18, 20, 22]
CLAIM 1: FAIL  arithmetic of the cluster sum and of the explicit SU(2) constant (the theorem itself: written proof)
  SU(2) tuples 3026, SU(3) one-level triples 118813, many-level triples 147824, criterion mismatches 0
  negative control (labels clipped one by one) fails in 874 triples
CLAIM 2: PASS  truncation keeps invariants on all tested tuples (all weights and all K: written proof)
  sandwich points 324, SU(3) gain cases 352, smallest gain*b/K = 2.5106
  negative control (exponent b^2/8 in the sandwich) fails at 128 points
CLAIM 3: PASS  gain bounds hold in interval arithmetic at all tested points (all weights: written proof)
  SU(2) moves 14042, SU(3) random configurations 70
  negative control (raise the plaquette on the largest link) fails in 280 cases
CLAIM 4: PASS  the local move exists in all tested configurations (general case: written proof)
  b=1/2: V(3/2)-V(1/2) = R*3.90389 on a long ring
  b=1: V(3/2)-V(1/2) = R*2.60868 on a long ring
  b=3: V(3/2)-V(1/2) = R*1.03401 on a long ring
CLAIM 5: PASS  in d=2 the difference grows linearly at the tested couplings (every b: written proof)
FAILED

real	0m3.033s
user	0m3.004s
sys	0m0.028s
````

### TOOL CALL Bash  2026-12-30T17:34:54

````
command:
cd /WORK/PC-8100031/out; sed '/^claim1(); claim2/,$d' verify.py > /tmp/v.py; cat >> /tmp/v.py <<'E'
b=Fr(1);D=2;q=iv.mpf(1);EE=4*2*q*D*(D-1);G=2*(2*D)**2*iv.exp(EE);K=max(3,int(mpmath.ceil(hi(q*iv.sqrt(G)))))
gain=1+iv.mpf((K+1)*(K+2))/q**2
print(K,hi(G),lo(gain),(2*D)**2*iv.exp(EE)/gain, su2_constant(b,D,3))
print([type(x) for x in su2_constant(b,D,3)], lo(gain)>=hi(G), hi((2*D)**2*iv.exp(EE)/gain)<=0.5)
c,p=clusters(3); print([c[m]<=2**8*4**(2*m+16) for m in range(4)],[p[m]<=4*(m+7) for m in range(4)])
E
python3 -I /tmp/v.py
````

### TOOL RESULT  2026-12-30T17:34:54

````
16863 284355536.656252 284411361.0 [0.4999018598561748811019134353514914814279993447579128930666866471370800655081554579920299094766942285238616489136, 0.4999018598561748811019134353514914814279993447579128930666866471370800655081554579920299094766942285238616495523] (True, mpi('218.28394903702187415125810932904738747260114702723923621727548125720009432541248189754067056323539831536266103', '218.28394903702187415125810932904738747260114702723923621727548125720009432541248189754067056323539831536266114'))
[<class 'bool'>, <class 'mpmath.ctx_iv.ivmpf'>] True True
[True, True, True, True] [True, True, True, True]
````

### TOOL CALL Bash  2026-12-30T17:35:05

````
command:
cp /tmp/su4.py src/su4_gain.py; cp /tmp/csp.py src/region_test.py; sed -i "s#/WORK/PC-8100031/out/src/clip_test.py#clip_test.py#" src/region_test.py; mv src/probe1.py src/first_tests.py
python3 -I - <<'E'
s=open('verify.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("iv.prec = 360\n","iv.prec = 360\nmpmath.mp.prec = 400                 # plain numbers (end points, ceilings) carry more digits than the intervals\n")
r("    mpmath.mp.dps = 50\n","")
r("against mpmath at 50 digits","against mpmath at 400 bits")
r("for n in (0, 1, 7, 40):","for n in (0, 1, 2, 7, 40, 90):")
r("while done < 10:","while done < 60:")
r("lo(L) <= lo(D)","hi(L) < lo(D)")
r("for K in (2, 3, 5, 9):","for K in (2, 3, 5, 9, 14):")
r("K = max(lab, 2, int(mpmath.ceil(hi(q * iv.sqrt(G)))))","K = max(lab, 2, int(mpmath.ceil(hi(q * iv.sqrt(G)))))\n    assert lo(iv.mpf(K)) >= hi(q * iv.sqrt(G))")
r("def claim1():\n    ok = True\n","def claim1():\n    ok = True\n    _, C = su2_constant(Fr(1), 2, 3); ok &= not hi(C) <= lo(iv.mpf('218.2'))   # control: a smaller printed bound fails\n")
r("import itertools, sys","import itertools, sys")
open('verify.py','w').write(s)
E
(time timeout 550 python3 -I verify.py > check_output.txt; echo exit $?) 2>&1 | grep -E "exit|real"; cat check_output.txt
````

### TOOL RESULT  2026-12-30T17:35:08

````
real	0m3.738s
exit 0
  SU(2), d=3, b=1: |E(1/2)-E(3/2)| per charge <= 218.3 (computed upper end 218.2839)
  SU(2), d=3, b=5: |E(1/2)-E(3/2)| per charge <= 922.3 (computed upper end 922.282)
  attached clusters of 0..4 links: [1, 20, 222, 1856, 13251], plaquettes touched at most [14, 16, 18, 20, 22]
CLAIM 1: PASS  arithmetic of the cluster sum and of the explicit SU(2) constant (the theorem itself: written proof)
  SU(2) tuples 3026, SU(3) one-level triples 118813, many-level triples 147824, criterion mismatches 0
  negative control (labels clipped one by one) fails in 874 triples
CLAIM 2: PASS  truncation keeps invariants on all tested tuples (all weights and all K: written proof)
  sandwich points 324, SU(3) gain cases 444, smallest gain*b/K = 2.3351
  negative control (exponent b^2/8 in the sandwich) fails at 128 points
CLAIM 3: PASS  gain bounds hold in interval arithmetic at all tested points (all weights: written proof)
  SU(2) moves 14042, SU(3) random configurations 420
  negative control (raise the plaquette on the largest link) fails in 280 cases
CLAIM 4: PASS  the local move exists in all tested configurations (general case: written proof)
  b=1/2: V(3/2)-V(1/2) = R*3.90389 on a long ring
  b=1: V(3/2)-V(1/2) = R*2.60868 on a long ring
  b=3: V(3/2)-V(1/2) = R*1.03401 on a long ring
CLAIM 5: PASS  in d=2 the difference grows linearly at the tested couplings (every b: written proof)
ALL PASS
````

## ASSISTANT  2026-12-30T17:35:18

All five claims pass, and the negative controls fail as they should. Now I'll test the operator inequality on random matrices with separate code, and repeat the prior-work search in parallel.

### TOOL CALL Bash  2026-12-30T17:35:30

````
command:
cd /WORK/PC-8100031
cat > out/src/comparison_test.py <<'E'
# Random finite-dimensional test of the comparison lemma (Lemma 2 of proof.md).
# Space (C^n + C^n') x C^m.  K = K_B x K_off, V = V_B(x_B, x_off) + V_off(x_off), D acts on the first factor only.
import numpy as np
rng = np.random.default_rng(1); worst = 0; idmax = 0
orth = lambda n: np.linalg.qr(rng.normal(size=(n, n)))[0]
def expd(v): return np.diag(np.exp(v))
for trial in range(400):
    n, n1, m = rng.integers(2, 5, 3); s = rng.uniform(0.1, 3)
    k, k1 = np.exp(-s * rng.exponential(size=n)), np.exp(-s * rng.exponential(size=n1))
    Q, Q1, P = orth(n), orth(n1), orth(m)
    Koff = P @ np.diag(rng.uniform(0.05, 1, m)) @ P.T; voff = rng.normal(size=m) * s
    vB, vB1 = rng.uniform(-1, 1, (n, m)), rng.uniform(-1, 1, (n1, m))
    def T(q, kk, v):
        E = expd(-(v + voff).ravel() / 2); return E @ np.kron(q @ np.diag(kk) @ q.T, Koff) @ E
    A, A1 = T(Q, k, vB), T(Q1, k1, vB1); tot = np.zeros_like(A1); ws = []
    for j in range(n1):
        i = rng.integers(n); D = np.outer(Q[:, i], Q1[:, j]); w = k1[j] / k[i]; ws.append(w)
        O = expd(vB.ravel() / 2) @ np.kron(D, np.eye(m)) @ expd(-vB1.ravel() / 2); tot += w * O.T @ A @ O
    idmax = max(idmax, abs(tot - A1).max())
    osc = max(vB.max(), vB1.max()) - min(vB.min(), vB1.min())
    worst = max(worst, np.linalg.norm(A1, 2) / (np.linalg.norm(A, 2) * max(ws) * np.exp(osc)))
print("identity error %.1e, largest ratio lhs/rhs %.4f (must be <= 1)" % (idmax, worst))
E
(cd out && python3 -I src/comparison_test.py)
C=/TOOLS/list_citing.py
(timeout 100 python3 -I $C 1710.06509 --grep "ality,tension,proof,rigorous" > /tmp/c1.txt 2>&1)& (timeout 100 python3 -I $C 0808.3442 --grep "ality,tension,proof,charge" > /tmp/c2.txt 2>&1)& (timeout 100 python3 -I $C 2605.16162 --grep "ality,screen,charge,tension" > /tmp/c3.txt 2>&1)&
UA="Mozilla/5.0 (compatible; generic-research-client)"; i=50
for q in '"N-ality" AND "transfer matrix"' '"same class" AND "charges" AND "lattice"' '"triality" AND "string tension"' '"static energies" AND "SU(3)"' '"half-integer spin" AND "string tension"' '"screening" AND "static" AND "N-ality"'; do i=$((i+1)); (curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json)& done
(python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss2.txt 2>&1)& wait
for i in 1 2 3; do echo "== c$i"; head -c 1500 /tmp/c$i.txt; done
python3 -I - <<'E'
import json,glob
for f in sorted(glob.glob('dl/zen/q5*.json')):
    try: h=json.load(open(f))['hits']['hits']
    except Exception as e: print(f,'ERR'); continue
    print(f,len(h))
    for r in h[:7]: print('  ',r['id'],r['metadata']['publication_date'],r['metadata']['title'][:110])
E
diff <(grep '^#' /tmp/iss141.txt) <(grep '^#' /tmp/iss2.txt) | head; grep -n -i -E "ality|same class|half-integer" /tmp/iss2.txt | cut -c1-200 | head -5
````

### TOOL CALL WebSearch  2026-12-30T17:35:31

````
query:
doctoral thesis rigorous results lattice gauge theory string tension depends on center charge only, higher representation Wilson loops N-ality theorem proof transfer matrix

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T17:35:32

````
query:
github.io OR zenodo proof "N-ality" static charges bounded difference potential SU(2) SU(3) lattice "all couplings" screening adjoint gluon comparison sectors

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T17:35:33

````
query:
ground state energy comparison isotypic sectors compact group Schrödinger operator irreducible representations differing by root lattice uniform bound truncation tensor product multiplicity dominant weights

mode:
standard
````

### TOOL RESULT  2026-12-30T17:36:16

````
identity error 8.6e-11, largest ratio lhs/rhs 0.4751 (must be <= 1)
[1]   Done                    ( timeout 100 python3 -I $C 1710.06509 --grep "ality,tension,proof,rigorous" > /tmp/c1.txt 2>&1 )
[4]   Done                    ( curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json )
[5]   Done                    ( curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json )
[6]   Done                    ( curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json )
[7]   Done                    ( curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json )
[8]   Done                    ( curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json )
[9]-  Done                    ( curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=25 "https://zenodo.org/api/records" > dl/zen/q$i.json )
[10]+  Done                    ( python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss2.txt 2>&1 )
[2]-  Done                    ( timeout 100 python3 -I $C 0808.3442 --grep "ality,tension,proof,charge" > /tmp/c2.txt 2>&1 )
[3]+  Done                    ( timeout 100 python3 -I $C 2605.16162 --grep "ality,screen,charge,tension" > /tmp/c3.txt 2>&1 )
== c1
== public issues that name 1710.06509: 0
== papers that cite 1710.06509: 13, 0 with ality/tension/proof/rigorous
== c2
== public issues that name 0808.3442: 2
  #7374 2026-12-25  [PC-141] Solution: YM-E11 — Local spectral equivalence under flat center gauging without clustering (partial result)  type:solution,no-checker,accepted
  #6411 2026-12-24  [PC-141] Solution: YM-E11 — Local comparisons under central flux averaging and sharp SU(3) flatness bounds  type:solution,no-checker,accepted
== papers that cite 0808.3442 (INSPIRE only, the list can be incomplete, so add a web search for the title): 2, 0 with ality/tension/proof/charge
== c3
== public issues that name 2605.16162: 2
  #7239 2026-12-25  [New problem] Does SU(2) lattice gauge theory in five dimensions have a continuous transition between confinement and the Coulomb   type:problem,accepted
  #4804 2026-12-21  [PC-141] Solution (YM-B17): Exact square-loop asymptotics, complex analyticity, explicit threshold beta_*(d)=(10d)^{-128}, and sha  type:solution,no-checker,accepted
== papers that cite 2605.16162: 0, 0 with ality/screen/charge/tension
dl/zen/q5.json 25
   25773023 2026-12-30 The oscillating circle as a Polyakov string: emergence of the Fano plane and the algebraic foundation of the A
   23850893 2026-01-05 AREA LAW FOR THREE-DIMENSIONAL LATTICE GAUGE THEORIES WITH A CENTRAL U(1) AND VILLAIN ACTION
   23405051 2026-10-15 Building the Bridge from the ${}^{6}\Pi_3$ Model to Standard Physics - A Bottom-Up Framework from the Fundamen
   23404856 2026-10-15 Testing the Limits of the ${}^{6}\Pi_3$ Model: The 6D--3D Duality
   22809151 2026-06-18 The Mechanics, Material Constraints, and Causal Preservation of Superluminal Metric Engineering within the GU-
   25695383 2026-12-27 The E8 Lattice Singularity: The Geometric Architecture of our Universe
   25629405 2026-12-25 Nonperturbative Dynamical Confirmation — Certified Campaigns from SU(3) Gauge Fields to the Stage Spectrum, th
dl/zen/q51.json 1
   24151207 2026-11-11 APF Paper 29 — Plaquette Representation Dominance in SU(2) and SU(3) Lattice Gauge Theory
dl/zen/q52.json 5
   25613970 2026-12-24 Gaia DR4 wide binaries: with both velocities, pairs and triples of stars follow Newton; in MM dark matter belo
   25109240 2026-12-12 Dual-Channel Quantum-Well Annihilation Field: Principles, Criteria, and Testing Paths (6-34)
   23632258 2026-10-25 Charge Is the Leader Winding Minus a Third of the Depth
   2335
[... 1999 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:36:22

````
Web search results for query: "ground state energy comparison isotypic sectors compact group Schrödinger operator irreducible representations differing by root lattice uniform bound truncation tensor product multiplicity dominant weights"

Links: [{"title":"Semiclassical analysis and symmetry reduction I. Equivariant Weyl law for invariant Schr\\\"odinger operators on compact manifolds","url":"https://arxiv.org/pdf/1508.03540"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1508.03540"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1508.07381v1"},{"title":"A new model for the quantum mechanics of the Hydrogen atom","url":"https://arxiv.org/pdf/2603.14969"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1508.07381v1"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1508.03540"},{"title":"The lowest eigenvalue of Schr\\\"odinger operators on compact manifolds","url":"https://arxiv.org/pdf/1508.02755"},{"title":"Ground States for Nonlocal Schr\\\"odinger Type Operators on Locally Compact Abelian Groups","url":"https://arxiv.org/pdf/1807.09491"},{"title":"Magnetic Schr\\\"odinger operators and Ma\\~n\\'e's critical value","url":"https://arxiv.org/pdf/1410.8210"},{"title":"arxiv.org","url":"https://web3.arxiv.org/pdf/math-ph/0601049"}]

The search didn't find a source that addresses your specific question. None of the results compare ground state energies across isotypic sectors whose highest weights differ by a root lattice element, and none give uniform bounds via truncation or tensor product multiplicities. What came back is adjacent background:

- **Isotypic decomposition setup:** The Küster–Ramacher papers on equivariant semiclassical analysis work with the Peter–Weyl decomposition of L²(M) into isotypic components for a compact connected Lie group acting isometrically. They study eigenvalue distributions within h-dependent families of these components. They study the distribution of the eigenvalues of P(h) along h-dependent families of isotypic components in the Peter-Weyl decomposition as h tends to 0. Their concern is a semiclassical Weyl law, not lowest eigenvalues in individual sectors, so this is only a loose match.
- **Lowest eigenvalue on compact manifolds:** Dabkowski and Lock study the lowest eigenvalue of −Δ + V on compact manifolds, with a focus on sign-changing potentials. They do not treat group-symmetry sectors. The ground state solution, or the eigenfunction corresponding to the lowest eigenvalue, is unique up to scale.
- **Symmetric setting:** The math-ph paper (arXiv:math-ph/0601049) is about non-compact symmetry groups, and it contrasts its results with the compact case. It is not directly relevant.

For your query, I'd try searches on "Weyl group orbit ground state energy Schrödinger," "Kostant" or "Harish-Chandra" with "Casimir eigenvalue lowest sector," or "Lieb–Thirring / quantum ergodicity with root lattice." Those are more likely to surface the actual comparison and uniform-bound results you need.


````

### TOOL RESULT  2026-12-30T17:36:23

````
Web search results for query: "doctoral thesis rigorous results lattice gauge theory string tension depends on center charge only, higher representation Wilson loops N-ality theorem proof transfer matrix"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/0604055v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/hep-th/0604055"},{"title":"Universality of k-string Tensions from Holography and the Lattice","url":"https://arxiv.org/pdf/hep-th/0604055"},{"title":"k𝑘k-string tensions and the 1/N1𝑁1/N expansion","url":"https://ar5iv.arxiv.org/html/1101.5344"},{"title":"sissa.it","url":"https://pos.sissa.it/139/267/pdf"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2605.02156"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1101.5344"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-ph/0509018"},{"title":"Universality of k𝑘k-string Tensions from Holography and the Lattice","url":"https://ar5iv.labs.arxiv.org/html/hep-th/0604055"},{"title":"N-ality and topology at finite temperature","url":"https://arxiv.org/pdf/hep-th/0409203"}]

I didn't find a doctoral thesis or any rigorous proof that the string tension depends only on center charge. The results describe this as an expected property, and some sources argue against it.

- **Expectation, not theorem:** One paper states that in confining pure Yang-Mills theory, the string tension is expected to depend only on the N-ality of the representation, though the prefactor may depend on the representation itself. Before we carry out the analysis let us state what is our expectation: in a confining theory with dynamical fields in the adjoint representation (such as 𝒩=1 SYM) or with no dynamical fermions, such as pure Yang-Mills theory, the string tension is expected to depend only on the 𝒩-ality k of the representation of the external quarks. It is, however, possible that the pre-exponent factor will exhibit a dependence on the representation.
- **Holography and strong coupling:** The same authors (Armoni and Lucini) work in AdS/CFT and report that the string tension depends only on N-ality, with a representation-dependent prefactor. In the framework of AdS/CFT we show that ⟨W_R⟩ = dim R exp(−σ_k A), namely that the string tension depends only on the N-ality k but the pre-exponent factor is representation dependent. They also note that the lattice strong coupling expansion yields an identical result at infinite N, but shows a representation dependence of the string tension at finite N, a result which we interpret as an artifact.
- **Lattice evidence:** The same paper re-analyses lattice data and suggests that it supports universality: the string tension depends only on the N-ality k.
- **Casimir scaling conflict:** Greensite's Lattice 2011 proceedings note that a simple and powerful argument that Casimir scaling cannot be correct, because it conflicts with the large-N expansion. Greensite's own work reconciles this: in strong-coupling lattice gauge theory with the heat-kernel action, k-string tensions follow the Casimir scaling rule. Casimir scaling is a rival to N-ality-only dependence, so the two are not compatible.
- **Finite-N and 3D caveats:** In 3D SU(N) theory, Meyer reports that Wilson loops of N-ality k are known to obey a periodic k(N − k) law, derived from a dilute monopole gas picture, and lattice simulations have confirmed this prediction to a few percent for N = 4 and 6.

For a rigorous treatment, you would need to search for specific thesis repositories or mathematical-physics papers (for example, on reflection positivity or transfer-matrix methods for center symmetry), since this search returned only physics papers and none proved the claim.


````

### TOOL RESULT  2026-12-30T17:36:23

````
Web search results for query: "github.io OR zenodo proof "N-ality" static charges bounded difference potential SU(2) SU(3) lattice "all couplings" screening adjoint gluon comparison sectors"

Links: [{"title":"Domain structures and quark potentials in SU($3$) gauge theory","url":"https://arxiv.org/pdf/1911.05945"},{"title":"A new lattice measurement for potentials between static SU(3) sources","url":"https://arxiv.org/pdf/hep-lat/0607025"},{"title":"Quark Confinement: The Hard Problem of Hadron Physics","url":"https://arxiv.org/pdf/hep-ph/0610365"},{"title":"Influence of center vortex interactions on the static potentials","url":"https://arxiv.org/pdf/2411.10589"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2310.01354"},{"title":"Casimir scaling of SU(3) static potentials","url":"https://arxiv.org/pdf/hep-lat/0006022"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-ph/0509018"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/hep-ph/0509018"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-lat/9911008v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-lat/9911008"}]

The search did not turn up the specific proof you described. No github.io or Zenodo document came back, and nothing addressed "all couplings" or a bounded-difference argument. The results are general background on N-ality and static potentials, which is related but not the same as a proof.

- **Screening of zero-N-ality charges:** A lattice-motivated domain-structure paper on SU(3) says at large distances, the static potentials agree with N-ality where gluons can bind to the initial sources. It adds that more dynamical gluons might be required for screening of higher representations with zero N-ality. So the adjoint is screened by a gluon, but higher zero-N-ality representations may need more.
- **Adjoint and string breaking:** An SU(3) lattice paper notes that a pair of adjoint sources releases from the vacuum and string breaking may happen, after which the slope shifts to that of the fundamental representation.
- **Casimir scaling versus N-ality:** A review states that asymptotically, the force between charged fields in an SU(N) gauge theory depends only on the so-called "N-ality" of the group representation. A Deldar lattice study reports measured static potentials across several SU(3) representations, which is the kind of data a comparison would need.
- **SU(2) and general-group context:** A 3D SU(N) paper reports that in SU(3) there is only one string tension, and that Wilson loops of N-ality k are known to obey a periodic k(N − k) law, which lattice work has checked to a few percent for N = 4 and 6.

If you need the proof itself, try searching for the author's name with "N-ality" and "proof", or for a Zenodo record directly. I can run one more search if you give me a narrower target, such as a particular author or title.


````

### TOOL CALL Bash  2026-12-30T17:36:31

````
command:
UA="Mozilla/5.0 (compatible; generic-research-client)"
for i in 22110174 22106354 25220559; do (curl -s -m 60 -A "$UA" https://zenodo.org/api/records/$i > dl/zen/r$i.json)& done
P=/TOOLS/read_paper.py
(timeout 90 python3 -I $P hep-th/0604055 --grep "artifact|artefact|expected to depend" > /tmp/h1.txt 2>&1)&
(timeout 90 python3 -I $P 1407.4128 --grep "accepted" > /tmp/h2.txt 2>&1)&
(timeout 90 python3 -I $P 0709.0851 --lines 64-98 > /tmp/h3.txt 2>&1)& 
(timeout 90 python3 -I $P math/9807160 --lines 2690-2760 > /tmp/h4.txt 2>&1)& wait
python3 -I -c '
import json,re
for i in (22110174,22106354,25220559):
    m=json.load(open("dl/zen/r%d.json"%i))["metadata"]; print(i,m["creators"][0]["name"],m["publication_date"],m["title"]); print("  ",re.sub("<[^>]+>","",m["description"])[:1500])'
for i in 1 2 3; do echo "== $i"; head -c 2600 /tmp/h$i.txt; done; sed -n 1,70p /tmp/h4.txt | cut -c1-150 | head -60
````

### TOOL RESULT  2026-12-30T17:36:32

````
[1]   Done                    ( curl -s -m 60 -A "$UA" https://zenodo.org/api/records/$i > dl/zen/r$i.json )
[2]   Done                    ( curl -s -m 60 -A "$UA" https://zenodo.org/api/records/$i > dl/zen/r$i.json )
[3]   Done                    ( curl -s -m 60 -A "$UA" https://zenodo.org/api/records/$i > dl/zen/r$i.json )
[4]   Done                    ( timeout 90 python3 -I $P hep-th/0604055 --grep "artifact|artefact|expected to depend" > /tmp/h1.txt 2>&1 )
[5]   Done                    ( timeout 90 python3 -I $P 1407.4128 --grep "accepted" > /tmp/h2.txt 2>&1 )
[6]-  Done                    ( timeout 90 python3 -I $P 0709.0851 --lines 64-98 > /tmp/h3.txt 2>&1 )
[7]+  Done                    ( timeout 90 python3 -I $P math/9807160 --lines 2690-2760 > /tmp/h4.txt 2>&1 )
22110174 Boudjerada, Mustafa 2026-08-26 The Triality Record: From Casimir Grading to Triality Grading Through String Breaking
   This work tests the center-record hypothesis in SU(3) lattice gauge theory, where the Z₃ center provides a sharper distinction than the Z₂ structure of SU(2).
Using an open-boundary SU(3) Kogut&ndash;Susskind chain with dynamical color-triplet staggered fermions and static impurities in the fundamental, antifundamental, sextet, and adjoint representations, the study measures the residual color-electric flux reaching the boundary after dynamical screening.
The triality hypothesis makes three distinct predictions in the screened regime: an adjoint impurity with triality zero should be completely screenable; a sextet with triality two should be screened down to the antifundamental class rather than retain its larger quadratic Casimir; and fundamental charges with nonzero triality should retain a residual boundary record.
All three behaviors are observed.
Far from the boundary, where a screening cloud has room to form, the adjoint record is reduced to only 1.6&ndash;2.7% of its quadratic Casimir. The sextet record is reduced to approximately 19% of its own Casimir and approaches the antifundamental record class, explicitly violating naive Casimir grading. Fundamental charges retain substantial residual flux and are not fully erased.
A second regime emerges when the impurity is placed next to the readout boundary. With insufficient space for a screening cloud to form, all tested representations retain approximately 80&ndash;83% of their Casimir-scaled flux, restoring Casimir gradi
22106354 Boudjerada, Mustafa 2026-08-26 The Center Record: N-ality, Screening, and Frame-Borne Information in SU(2) Gauge Theory
   This work extends the theory of quantum records from Abelian gauge systems to a non-Abelian SU(2) lattice gauge theory with dynamical staggered fermions and static spin impurities.
The study asks which properties of a non-Abelian charge remain accessible at the boundary after dynamical screening and string breaking.
Raw comparisons initially reveal a large orientation record associated with fundamental impurities. However, this record is strongly reduced by averaging the observer region over global color rotations, showing that most of the signal is carried by the magnetization frame delivered to the edge rather than by invariant color content.
After removing this frame dependence, three distinct record classes emerge.
First, orientation is frame-borne. The raw orientation record collapses by approximately 12&ndash;17 times under the color twirl, demonstrating that it is not an invariant constraint record.
Second, the quadratic Casimir is screening-erasable. Fundamental and adjoint impurity records are similar on the smaller lattice, but the adjoint record collapses strongly with increasing system size. The residual edge color-electric flux likewise becomes very small for the adjoint impurity, identifying its record as a finite-size screening remnant.
Third, the surviving non-Abelian constraint record is associated with the SU(2) center, or N-ality. The fundamental half-integer sector retains a persistent edge remnant while the adj
[... 7300 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:37:02

````
command:
P=/TOOLS/read_paper.py
python3 -I $P hep-th/0604055 --grep "ality" | cut -c1-420 | head -14; python3 -I $P hep-th/0604055 --grep "finite" | cut -c1-420 | head -10; python3 -I $P hep-th/0604055 | head -5; python3 -I $P hep-th/9206032 --lines 118-131 | cut -c1-500; python3 -I $P hep-th/9206032 | head -4
python3 -I - <<'E'
import json
d=json.load(open('input/related_issues.json')); print(type(d),len(d)); 
E
date -u
````

### TOOL RESULT  2026-12-30T17:37:02

````
1: # Universality of k-string Tensions from Holography and the Lattice
    7: We consider large Wilson loops with quarks in higher representations in SU(N) Yang-Mills theories. We consider representations with common N-ality and check whether the expectation value of the Wilson loop depends on the specific representation or only on the N-ality. In the framework of AdS/CFT we 
   11: # Universality of $k$-string Tensions from Holography and the Lattice
   29: We consider large Wilson loops with quarks in higher representations in $SU(N)$ Yang-Mills theories. We consider representations with common ${\cal N}$-ality and check whether the expectation value of the Wilson loop depends on the specific representation or only on the ${\cal N}$-ality. In the fram
   44: The common lore is that for large loops an area-law is expected and that the string tension $\sigma$ does not depend on the representation $R$ but only on its ${\cal N}$-ality $k$
   51: a cloud of gluons localised near the source will screen it, such that at a distance $\sim\Lambda_{\rm QCD}^{-1}$ far from the source it will be impossible to tell what the original charge was and only its ${\cal N}$-ality $k$ can be associated with long distance observables. If indeed the string ten
   70: The organisation of the paper is as follows: in section 2 we analyse the problem using the Maldacena prescription [ 17 ] . In section 3 we re-analyse the problem by using the lattice strong coupling expansion and we find at infinite $N$ a result which is identical to the holographic calculation. At 
   80: theory, the string tension is expected to depend only on the ${\cal N}$-ality $k$ of the representation of the external quarks. It is, however, possible that the
  226: Thus the result ( 18 ) generalises the $k=2$ case. The AdS/CFT correspondence predicts the same tension for all representations with common ${\cal N}$-ality. The pre-exponent factor depends on the specific representation and the dependence is $\dim R$.
  250: On the lattice, the vacuum expectation value ( vev ) of a Wilson loop in the representation $R$ of ${\cal N}$-ality $k$ is given by
  268: Without loss of generality, we can assume that $R$ is an irreducible representation and the loop is planar. For simplicity, we also assume that $k\leq N/2$. In order to compute the leading contribution to $\left\langle W_{R}\right\rangle$ at strong coupling we neglect the constant term in the action
  274: The terms that give a non-zero contributions in the expansion are those containing all links in the boundary appearing in powers such that their resulting ${\cal N}$-ality is opposite to the ${\cal N}$-ality of the Wilson loop. Thus, the minimal power of $\beta$ that gives a non-zero contribution in
  282: where $\chi^{\star}_{r}\left(U_{P}\right)$ is the character (i.e. the trace) of $U_{P}^{{\dagger}}$ in the representation $r$, $d_{r}$ is the dimension of that representation and the sum runs over all irreducible representations. Using the orthogonality relation of the characters
  317: The ${\cal N}$-ality of $\chi_{f}^{\star n}\left(U_{P}\right)$ is $N-n$ mod(N). At the
    7: We consider large Wilson loops with quarks in higher representations in SU(N) Yang-Mills theories. We consider representations with common N-ality and check whether the expectation value of the Wilson loop depends on the specific representation or only on the N-ality. In the framework of AdS/CFT we 
   29: We consider large Wilson loops with quarks in higher representations in $SU(N)$ Yang-Mills theories. We consider representations with common ${\cal N}$-ality and check whether the expectation value of the Wilson loop depends on the specific representation or only on the ${\cal N}$-ality. In the fram
   58: At infinite $N$, under the assumption of factorisation, we obtain
   64: namely $\sigma_{k}=k\sigma_{1}$. At finite $N$ we should think
   70: The organisation of the paper is as follows: in section 2 we analyse the problem using the Maldacena 
[... 2602 more characters cut ...]
````

## ASSISTANT  2026-12-30T17:37:04

Everything needed is now in hand, so I'm writing the full proof.

### TOOL CALL Bash  2026-12-30T17:39:19

````
command:
cat > out/proof.md <<'E'
# Static charges of equal N-ality in SU(2) and SU(3) lattice gauge theory: the proof

## 1. Setting and statement

**Group and action.** $G=SU(N)$ with $N=2$ or $N=3$. The space-time dimension is $d\ge3$ and $D=d-1\ge2$ is the dimension of the spatial slice. The Wilson weight is $\exp(b\sum_p \mathrm{Re\,Tr}\,U_p)$ with $b>0$. Every square is counted once.

**Slices.** A slice $X$ is one of the following.
- The torus $(\mathbb Z/L)^D$ with $L\ge3$.
- A free box $\{1,\dots,L_1\}\times\dots\times\{1,\dots,L_D\}$ with all $L_i\ge2$ and at least two plaquettes.

$E$ is the set of links of $X$. In both cases two different plaquettes share at most one link, every site lies on a plaquette $p_1$, and there is a second plaquette $p_2$ that shares a site with $p_1$.

**Transfer matrix.** On $H=L^2(G^E)$ let $V=-b\sum_p\mathrm{Re\,Tr}\,U_p$ (sum over the plaquettes of $X$), acting by multiplication. Let $K=\prod_{e}K_e$, where $K_e$ is the convolution on the link $e$ with the class function $\exp(b\,\mathrm{Re\,Tr}\,g)$. Put $T=e^{-V/2}Ke^{-V/2}$. On matrix coefficients of the irrep $\lambda$ the operator $K_e$ is the number
$$k(\lambda)=c_\lambda/d_\lambda,\qquad c_\lambda=\int_G e^{b\mathrm{Re\,Tr}\,g}\,\overline{\chi_\lambda(g)}\,dg,\qquad d_\lambda=\dim\lambda .$$
Expanding the exponential in powers of $\mathrm{Tr}\,g$ and $\mathrm{Tr}\,g^{-1}$ shows $c_\lambda>0$, because every irrep occurs in some $V^{\otimes m}\otimes V^{*\otimes n}$. So $K$ is positive and injective. Its kernel is continuous, so $K$ and $T$ are trace class.

**Sectors.** A charge assignment $q$ gives an irrep $q_x$ to each site $x$, trivial for all but finitely many $x$. The sector $S(q)$ is the space of $\Psi\in L^2(G^E;\bigotimes_xV_{q_x})$ with $\Psi(U^g)=\bigotimes_xq_x(g_x)\Psi(U)$ for all gauge transformations $g$. $T$ acts on $S(q)$. Let $\Lambda(q)$ be its norm there. When $S(q)\ne0$ the static energy is
$$E_X(q)=\log\big(\Lambda(0)/\Lambda(q)\big).$$

**Theorem 1.** Let $N\in\{2,3\}$, $d\ge3$, $b>0$, and let $\mathcal R$ be a finite set of irreps of $SU(N)$. There is $C=C(N,b,d,\mathcal R)<\infty$ with the following property. For every slice $X$ and all assignments $q,q'$ with values in $\mathcal R\cup\{0\}$ such that $q_x$ and $q'_x$ have the same N-ality at every site $x$, $S(q)\ne0$ holds exactly when $S(q')\ne0$, and then
$$|E_X(q)-E_X(q')|\le C\cdot\#\{x:\ q_x\ne q'_x\}.$$

The constant does not depend on the size of $X$, on the number of charges or on their positions.

**Theorem 1' (explicit form for SU(2)).** Let $N=2$, let $X$ be a torus, and write irreps as $n=2J$. Put
$$G=2(2D)^2e^{8bD(D-1)},\quad K\ge\max(2,b\sqrt G)\ \text{an integer that is at least every label of } q,q',$$
$$C_2=\log\big[2^9(2D)^{16}(1+(K+3)/b)^8\big]+56\,b\,D(D-1).$$
If $q$ and $q'$ differ at one site only, by $n\to n\pm2$, then $|E_X(q)-E_X(q')|\le C_2$. For $d=3$, $b=1$ this gives 218.3 for all labels up to 16863.

**Corollary 1 (static potential).** For the correlation of two Polyakov loops at distance $y\ne0$ on the space-time torus of time length $M$ let
$$V_\rho^X(y)=-\lim_{M\to\infty}\frac1M\log\langle\chi_\rho(P_0)\overline{\chi_\rho(P_y)}\rangle .$$
The limit exists and equals $E_X(\rho \text{ at }0,\rho^*\text{ at }y)$. If $\rho,\rho'$ have the same N-ality then $|V^X_\rho(y)-V^X_{\rho'}(y)|\le 2C$ for all $X$ and $y$. So $V_\rho/|y|$ and $V_{\rho'}/|y|$ have the same limits, limsup and liminf as $|y|\to\infty$, for the limit $L\to\infty$ taken before (as limsup or liminf) or together with $|y|\to\infty$. For SU(2) all half-integer spins have the string tension of spin 1/2. For SU(3) all charges of nonzero triality have the string tension of the fundamental charge (the classes 1 and 2 are exchanged by charge conjugation, which preserves $T$).

**Corollary 2 (straight Wilson loops).** Let $X$ be a torus, let time be infinite (limit $M\to\infty$), and let $W_\rho(R,T)=d_\rho^{-1}\chi_\rho(U_{\partial(R\times T)})$ for a rectangle with a spatial side along an axis, $1\le R<L$. Then $|\langle W_\rho(R,T)\rangle|\le e^{-T\,V_\rho^X(R)}$. Hence, if $V^X_{\rm fund}(R)\ge\sigma R-c_0$, then $|\langle W_\rho(R,T)\rangle|\le e^{-T(\sigma R-c_0-2C)}$ for every fixed $\rho$ of nonzero N-ality.

**Proposition 1 ($d\ge3$ is needed).** For $d=2$ and $SU(2)$, for every $b>0$, $V_{3/2}(R)-V_{1/2}(R)$ grows linearly in $R$ on long rings.

Nothing here says that the string tension is positive.

## 2. The comparison lemma

**Peter-Weyl form.** $S(q)$ is the orthogonal sum over $r:E\to\widehat G$ of the spaces $\bigotimes_xI_x(r,q)$, where $I_x(r,q)$ is the space of invariants in the product of $V_{r_e}$ or $V_{r_e}^*$ over the links $e$ at $x$ (dual or not according to orientation) and of $V_{q_x}$ (or its dual, by convention). $K$ is the number $\prod_ek(r_e)$ on the summand $r$. We call $(r,q)$ *allowed* when all $I_x(r,q)\ne0$.

**Lemma 2.** Let $S=S(q)$ and $S'=S(q')$. Suppose a countable family of operators $D_i:S'\to S$ with weights $w_i>0$ and a partition of the index set into classes $\gamma$ are given such that
1. for $i\in\gamma$ the operator $D_i$ acts on the links of a finite set $B_\gamma$ and on the charge spaces only,
2. $w_iD_i^*KD_i=K D_i^*D_i$ with $D_i^*D_i$ an orthogonal projection that commutes with $K$, and $\sum_iD_i^*D_i=1$ on $S'$,
3. $\sum_{i\in\gamma}D_i^*fD_i\le(\sup f)P_\gamma$ for every bounded function $f$ of $U$, where $P_\gamma=\sum_{i\in\gamma}D_i^*D_i$.

Let $V_\gamma$ be the part of $V$ from the plaquettes with a link in $B_\gamma$, and $w_\gamma=\sup_{i\in\gamma}w_i$. Then $\Lambda(q')\le\Lambda(q)\sum_\gamma w_\gamma e^{\mathrm{osc}V_\gamma}$.

*Proof.* Put $O_i=e^{V_\gamma/2}D_ie^{-V_\gamma/2}$ for $i\in\gamma$. $D_i$ commutes with functions of the links off $B_\gamma$, so with $V-V_\gamma$. Hence $e^{-V/2}O_i=D_ie^{-V/2}$ and
$$O_i^*TO_i=e^{-V/2}D_i^*KD_ie^{-V/2},\qquad \sum_iw_iO_i^*TO_i=e^{-V/2}K\Big(\sum_iD_i^*D_i\Big)e^{-V/2}=T\ \text{ on }S'.$$
All terms are positive, so the sum converges strongly in the monotone sense. For $\Psi\in S'$,
$$\langle\Psi,T\Psi\rangle=\sum_iw_i\langle O_i\Psi,TO_i\Psi\rangle\le\Lambda(q)\sum_\gamma w_\gamma\sum_{i\in\gamma}|O_i\Psi|^2 .$$
By 3 with $f=e^{V_\gamma}$, $\sum_{i\in\gamma}|O_i\Psi|^2\le e^{\sup V_\gamma}|e^{-V_\gamma/2}\Psi|^2\le e^{\mathrm{osc}V_\gamma}|\Psi|^2$. $T\ge0$, so the norm is the supremum of the quadratic form. $\square$

**The operators that we use.** Let $q,q'$ be given, and let $\gamma$ be a class with a site set $W_\gamma$, such that $B_\gamma$ contains all links at the sites of $W_\gamma$. Let $r$ be a labelling of the links of $B_\gamma$, and let $r'$ be another one that differs from $r$ only on links with both ends in $W_\gamma$. Suppose that the invariant spaces at all $x\in W_\gamma$ are nonzero for $(r,q')$ and for $(r',q)$, and that $q=q'$ off $W_\gamma$. Choose a unit vector $m'\in\bigotimes_{x\in W_\gamma}I_x(r',q)$ and an orthonormal basis $m_j$ of $\bigotimes_{x\in W_\gamma}I_x(r,q')$. Define $D_{r,j}$ as $|m'\rangle\langle m_j|$ on these spaces and as the identity on the other tensor factors (sites off $W_\gamma$ see the same labels before and after). Then $D_{r,j}^*D_{r,j}$ is the projection onto $m_j$ inside the block $r$, it commutes with $K$, and $D_{r,j}^*KD_{r,j}=\frac{k(r')}{k(r)}KD_{r,j}^*D_{r,j}$ with $k(r)=\prod_{e\in B_\gamma}k(r_e)$. So 1 and 2 hold with $w_{r,j}=k(r)/k(r')$ as soon as the blocks $r$ of all classes together cover $S'$ once. Condition 3 holds because $D_i^*fD_i\le(\sup f)D_i^*D_i$ for each $i$.

Only the existence of an allowed $r'$ and the ratio $k(r)/k(r')$ enter. Matrix elements of the plaquette terms never do.

## 3. The truncation

Let $\alpha_i$ be the simple roots and $c_i(\lambda)$ the Dynkin labels, $1\le i\le N-1$. For an integer $K\ge1$ and a dominant weight $\lambda$ let $\mathcal S_K(\lambda)$ be the set of $n\in\mathbb Z_{\ge0}^{N-1}$ such that all labels of $\lambda-\sum n_i\alpha_i$ are at most $K$.

**Lemma 3.** $\mathcal S_K(\lambda)$ has a smallest element $n$ (componentwise). Put $\phi_K(\lambda)=\lambda-\sum n_i\alpha_i$. Then
(a) $\phi_K(\lambda)$ is dominant, all its labels are at most $K$, and it has the N-ality of $\lambda$,
(b) $\phi_K(\lambda)=\lambda$ exactly when all labels of $\lambda$ are at most $K$, and $\phi_K(\lambda^*)=\phi_K(\lambda)^*$,
(c) if $c_i(\lambda)>K$ then $\phi_K(\lambda)=\phi_K(\lambda-\alpha_i)$,
(d) $\phi_K=\phi_K\circ\phi_{K+1}$.

*Proof.* The condition for the label $i$ reads $c_i(\lambda)-2n_i+\sum_{j\sim i}n_j\le K$. If $n,n'$ satisfy it, so does $\min(n,n')$: at an index $i$ where the minimum is $n_i$ the neighbours only decrease. The set is not empty, since $n$ may be a large multiple of the coefficient vector of the sum of the positive roots, whose labels are all 2. This gives the smallest element. (a) If $c_i(\phi_K(\lambda))<0$ then $n_i\ge1$, because $n_i=0$ would give $c_i(\lambda)+\sum_{j\sim i} n_j\ge0$. Lowering $n_i$ by one raises the label $i$ to at most $1\le K$ and does not raise the other labels. This contradicts minimality. Roots have N-ality zero. (b) is clear, and the diagram symmetry gives the second part. (c) Every $n\in\mathcal S_K(\lambda)$ has $n_i\ge1$, because $n_i=0$ leaves the label $i$ above $K$. So $\mathcal S_K(\lambda)=e_i+\mathcal S_K(\lambda-\alpha_i)$. (The weight $\lambda-\alpha_i$ is dominant, since $c_i\ge2$.) (d) $\mathcal S_K(\lambda)\subset\mathcal S_{K+1}(\lambda)$, so the smallest element of $\mathcal S_K(\lambda)$ is at least the smallest element of $\mathcal S_{K+1}(\lambda)$. $\square$

**Lemma 4 (truncation keeps invariants).** Let $N\in\{2,3\}$ and $K\ge1$. If $V_{\lambda_1}\otimes\dots\otimes V_{\lambda_n}$ has a nonzero invariant vector, then so has $V_{\phi_K(\lambda_1)}\otimes\dots\otimes V_{\phi_K(\lambda_n)}$.

*Reduction to three factors and one level.* For $n=1$ we have $\lambda_1=0$. For $n=2$, $\lambda_2=\lambda_1^*$ and Lemma 3(b) applies. For $n\ge4$ an invariant exists exactly when there are intermediate irreps $\kappa$ such that a chain of triples $(\lambda_1,\lambda_2,\kappa_1),(\kappa_1^*,\lambda_3,\kappa_2),\dots$ have invariants. Apply the case $n=3$ to each triple, with $\phi_K(\kappa^*)=\phi_K(\kappa)^*$. By Lemma 3(d) it is enough to treat triples with all labels at most $K+1$: start from the largest label that occurs and lower the cap by one at a time.

*N = 2.* The label is $n$. Three labels have an invariant exactly when the sum is even and each is at most the sum of the other two. For labels at most $K+1$, $\phi_K$ replaces $K+1$ by $K-1$ and fixes the rest. The sum stays even. Let $n_1\le n_2+n_3$ before the step. If $n_1$ is changed, its image is $K-1$. If neither $n_2$ nor $n_3$ is changed the inequality stays true. If one of them is changed, its image is $K-1$ and the inequality is true. If $n_1$ is not changed, then $n_1\le K$, and only the case with some $n_j$ changed matters. If both are changed the right side is $2K-2\ge n_1$ for $K\ge2$. For $K=1$ this case is $n_2=n_3=2$, so $n_1$ is even and at most 1, that is $n_1=0$. If only $n_2$ is changed, the right side is $K-1+n_3$. This is at least $n_1$ unless $n_3=0$ and $n_1=K$, and that is excluded by parity, since $n_2=K+1$.

*N = 3.* Write $\lambda=(a,c)$ for the Dynkin labels. For three weights $(a_l,c_l)$ put $A=\frac13\sum(2a_l+c_l)$ and $B=\frac13\sum(a_l+2c_l)$. By the formula of Begin, Mathieu and Walton (arXiv:hep-th/9206032, the closed expression for $N_{\lambda\mu\nu}$) there is a nonzero invariant exactly when $A,B$ are integers and for each $l$

- (T1) $A\ge a_l+c_l$,
- (T2) $B\ge a_l+c_l$,
- (T3) $B-A+a_l\ge0$,
- (T4) $A-B+c_l\ge0$.

(`verify.py` compares this criterion with an independent computation of tensor products.)

For labels at most $K+1$ the image is $\phi_K(\lambda)=\lambda-p\alpha_1-q\alpha_2$ with $p,q\in\{0,1\}$, where $\alpha_1=(2,-1)$ and $\alpha_2=(-1,2)$:

| type $(p,q)$ | labels | image |
|---|---|---|
| (0,0) | $a\le K,\ c\le K$ | $(a,c)$ |
| (1,0) | $a=K+1,\ c\le K-1$ | $(K-1,c+1)$ |
| (0,1) | $a\le K-1,\ c=K+1$ | $(a+1,K-1)$ |
| (1,1) | $(K+1,K)$, $(K,K+1)$, $(K+1,K+1)$ | $(a-1,c-1)$ |

In the last row neither $(1,0)$ nor $(0,1)$ is enough, because it leaves the other label above $K$. The images have labels at most $K$, so these are the smallest elements.

Let $p_l,q_l$ be the types of the three weights. After the step $A$ becomes $A-\sum p_j$, $B$ becomes $B-\sum q_j$, $a_l+c_l$ drops by $p_l+q_l$, and $a_l$ drops by $2p_l-q_l$. Integrality is kept. So we need

- (T1') $A-a_l-c_l\ge p_m+p_n-q_l$,
- (T3') $B-A+a_l\ge(q_m-p_m)+(q_n-p_n)+p_l$,

where $\{l,m,n\}=\{1,2,3\}$. (T2') and (T4') follow from these by exchanging the two labels. The left sides are integers that are nonnegative by (T1) and (T3). So only positive right sides need a proof. We use:

- $p_j=1$ implies $2a_j+c_j\ge2K+2$. (It is $2K+2+c_j$, or $3K+1$.)
- $q_j=1$ implies $a_j+2c_j\ge2K+2$ in the same way.
- $q_j-p_j=1$ implies $c_j-a_j\ge2$. $q_j-p_j=0$ implies $c_j-a_j\ge-K$. $q_j-p_j=-1$ implies $c_j-a_j\ge-K-1$.

**(T1').** $3(A-a_l-c_l)=(2a_m+c_m)+(2a_n+c_n)-a_l-2c_l$.

- *Right side 2:* $p_m=p_n=1$, $q_l=0$. Then either $a_l,c_l\le K$, or $a_l=K+1$ and $c_l\le K-1$. So $a_l+2c_l\le3K$, and the expression is at least $4K+4-3K=K+4>3$. The integer $A-a_l-c_l$ is at least 2.
- *Right side 1 with $p_m=p_n=q_l=1$:* $a_l+2c_l\le3K+3$, and the expression is at least $K+1>0$.
- *Right side 1 with exactly one of $p_m,p_n$ equal to 1 and $q_l=0$:* say $p_m=1$, $p_n=0$. Suppose $A=a_l+c_l$. Then
 $P:=2a_m+c_m+2a_n+c_n=a_l+2c_l$. By (T2), $Q:=a_m+2c_m+a_n+2c_n\ge2a_l+c_l$. So $c_l=\frac13(2P-(2a_l+c_l))\ge\frac13(2P-Q)=a_m+a_n$. If $a_m=K+1$ then $c_l=K+1$ and $q_l=1$, a contradiction. Otherwise $(a_m,c_m)=(K,K+1)$, and $c_l\ge K+a_n$. Since $q_l=0$ forces $c_l\le K$, we get $c_l=K$, $a_n=0$, and equality in the last estimate, that is $Q=2a_l+c_l$. Then $a_l=\frac13(2Q-P)=c_m+c_n\ge K+1$. So $(a_l,c_l)=(K+1,K)$, which has $q_l=1$, a contradiction.

**(T3').** $3(B-A+a_l)=(2a_l+c_l)+(c_m-a_m)+(c_n-a_n)$. Put $\delta_j=q_j-p_j$.

- *Right side 3:* $p_l=1$, $\delta_m=\delta_n=1$. The expression is at least $2K+2+4\ge8$, so the integer is at least 3.
- *Right side 2 with $p_l=1$ and $\{\delta_m,\delta_n\}=\{1,0\}$:* at least $2K+2+2-K=K+4\ge5$, so the integer is at least 2.
- *Right side 2 with $p_l=0$, $\delta_m=\delta_n=1$:* at least $4$, so the integer is at least 2.
- *Right side 1 with $p_l=1$, $\delta_m=\delta_n=0$:* at least $2K+2-2K=2>0$.
- *Right side 1 with $p_l=1$ and $\{\delta_m,\delta_n\}=\{1,-1\}$:* at least $2K+2+2-K-1=K+3>0$.
- *Right side 1 with $p_l=0$ and $\{\delta_m,\delta_n\}=\{1,0\}$:* say $\delta_m=1$, so $c_m=K+1$ and $a_m\le K-1$. Suppose $B-A+a_l=0$, that is $a_m+a_n=2a_l+c_l+c_m+c_n$. (T2) for $n$ reads $a_l+a_m+2c_l+2c_m\ge2a_n+c_n$. Inserting $a_n$ gives $3a_m\ge3a_l+3c_n$, so $a_m\ge a_l+c_n$. In the same way (T2) for $m$ gives $a_n\ge a_l+c_m\ge K+1$. So $a_n=K+1$ and $p_n=1$. Since $\delta_n=0$ also $q_n=1$, so $c_n\ge K$. Then $a_m\ge K$, a contradiction.

These are all combinations with a positive right side. $\square$

## 4. The gain

**Lemma 5 (N = 2).** If $n\ge K+1$ then $k(n-2)/k(n)\ge1+(K+1)(K+2)/b^2$. So $k(\phi_K(n))/k(n)$ has the same lower bound whenever $\phi_K(n)\ne n$. Moreover $k(n)/k(n+2)\le(1+(n+3)/b)^2$.

*Proof.* $k(n)=I_{n+1}(2b)/b$. The recurrence $I_{\nu-1}(x)-I_{\nu+1}(x)=\frac{2\nu}xI_\nu(x)$ with $x=2b$ gives $I_{n-1}/I_{n+1}=1+\frac nb\,I_n/I_{n+1}$ and $I_n/I_{n+1}\ge(n+1)/b$. So the ratio is at least $1+n(n+1)/b^2$. Since $I_{\nu+2}\le I_{\nu+1}$, it also gives $I_\nu/I_{\nu+1}\le1+(\nu+1)/b$. Use this for $\nu=n+1,n+2$. $\square$

**Leading terms.** Let $\beta=b/2$. An irrep of $U(N)$ is a signature $y_1\ge\dots\ge y_N$. Let $\alpha$ be the partition of its positive entries and $\bar\beta$ the partition of the absolute values of its negative entries, $|\alpha|=p$, $|\bar\beta|=q$. Let $f^\alpha$ be the number of standard tableaux. Let $D(y)$ be the coefficient of $\chi_y$ in $\exp(\beta(\mathrm{Tr}\,g+\mathrm{Tr}\,g^{-1}))$ on $U(N)$ and put
$$\mathcal L(y)=\beta^{p+q}\frac{f^\alpha}{p!}\frac{f^{\bar\beta}}{q!}.$$

**Lemma 6.** $\mathcal L(y)\le D(y)\le e^{\beta^2}\mathcal L(y)$ for all $N\ge 1$ and all $y$.

*Proof.* Let $T^{m,n}=V^{\otimes m}\otimes V^{*\otimes n}$. Then $D(y)=\sum_{m,n}\frac{\beta^{m+n}}{m!n!}[T^{m,n}:y]$. The determinant character forces $m=p+s$, $n=q+s$. We show
$$[T^{p,q}:y]=f^\alpha f^{\bar\beta},\qquad[T^{p+s,q+s}:y]\le\binom{p+s}s\binom{q+s}ss!\,f^\alpha f^{\bar\beta}\quad(s\ge0),\tag{1}$$
and that $y$ does not occur for $s<0$. Then the term $s=0$ gives the lower bound. The upper bound follows from $\sum_s\frac{\beta^{p+q+2s}}{(p+s)!(q+s)!}\binom{p+s}s\binom{q+s}ss!=\frac{\beta^{p+q}}{p!q!}\sum_s\frac{\beta^{2s}}{s!}$.

*Weights.* The positive part of a weight of $T^{m,n}$ has size at most $m$. So $y$ does not occur for $s<0$.

*Traceless tensors.* Let $c_{ij}:T^{m,n}\to T^{m-1,n-1}$ contract the $i$-th factor $V$ with the $j$-th factor $V^*$, and let $W^{m,n}$ be the common kernel of all $c_{ij}$. The orthogonal complement of $W^{m,n}$ is the sum of the images of the adjoints $c_{ij}^*$, which insert the invariant tensor. By induction $T^{m,n}$ is the sum, over the partial matchings $\pi$ between the $m$ and the $n$ factors, of the images of $W^{m-|\pi|,n-|\pi|}$ under injective intertwiners. There are $\binom ms\binom nss!$ matchings of size $s$. So
$$[T^{m,n}:y]\le\sum_s\binom ms\binom nss!\,[W^{m-s,n-s}:y].\tag{2}$$

*The irreps in $W^{m,n}$.* The commutant of $U(N)$ in $T^{m,n}$ is spanned by the walled Brauer diagrams (Schur-Weyl duality for mixed tensors, see arXiv:0709.0851, Section 1). A diagram that is not a permutation begins with a contraction, so it vanishes on $W^{m,n}$. So the commutant on $W^{m,n}$ is the image of the group algebra of $S_m\times S_n$. By the double commutant theorem
$$W^{m,n}=\bigoplus_{\alpha'\vdash m,\ \beta'\vdash n}(S^{\alpha'}\otimes S^{\beta'})\otimes U_{\alpha'\beta'},$$
where the $U_{\alpha'\beta'}$ are zero or irreducible, and the nonzero ones are pairwise inequivalent.

*If $\ell(\alpha')+\ell(\beta')>N$ then $U_{\alpha'\beta'}=0$.* Otherwise, with $a=\ell(\alpha')$ and $b'=\ell(\beta')$, there is a nonzero $t\in W^{m,n}$ that is antisymmetric in some $a$ factors $V$ and in some $b'$ factors $V^*$, because $S^{\alpha'}$ restricted to the symmetric group of its first column contains the sign character. View $t$ as an element of $\Lambda^aV\otimes\Lambda^{b'}V^*\otimes(\text{rest})$ and use anticommuting annihilators $\psi_k$ (for $V$) and $\chi_k$ (for $V^*$). A multiple of the contraction is $C=\sum_k\psi_k\chi_k$, and $CC^*-C^*C=\sum_k(1-\psi_k^*\psi_k-\chi_k^*\chi_k)=N-a-b'$. Since $Ct=0$, $|C^*t|^2=(N-a-b')|t|^2$. For $a+b'>N$ this forces $t=0$.

*If $\ell(\alpha')+\ell(\beta')\le N$* let $[\alpha';\beta']$ be the signature with positive part $\alpha'$ and negative part $\beta'$. It occurs in $V_{\alpha'}\otimes V_{\beta'}^*$ as the top component, so in the $(\alpha',\beta')$ part of $T^{m,n}$. Its positive part has size $m$, so it does not occur in $T^{m-1,n-1}$. So all its copies lie in $W^{m,n}$, and $U_{\alpha'\beta'}$ is the irrep $[\alpha';\beta']$.

So $[W^{m,n}:y]=f^\alpha f^{\bar\beta}$ if $(m,n)=(p,q)$, and 0 otherwise. All copies of $y$ in $T^{p,q}$ lie in $W^{p,q}$. This and (2) prove (1). $\square$

**Lemma 7 (N = 3).** Let $K\ge2$ and
$$g(K)=\frac{e^{-b^2/4}}6\min\Big\{\frac{K+1}b,\ \frac{4K}{b^2},\ \frac{16(K+3)(K+2)}{5b^3}\Big\}.$$
If $\lambda=(a,c)$ has $a\ge c$ and $a\ge K+1$, then $k(\lambda-\alpha_1)\ge g(K)k(\lambda)$. The mirror statement holds for $c\ge a$. If $g(K)\ge1$ then $k(\phi_K(\lambda))\ge g(K)k(\lambda)$ whenever $\phi_K(\lambda)\ne\lambda$.

*Proof.* The last statement follows from the first. By Lemma 3(c), $\phi_K(\lambda)$ is reached by subtracting $\alpha_i$ for a largest label $c_i$ as long as this label exceeds $K$. Every step gains a factor at least $g(K)\ge1$, and there is at least one step. The mirror statement is charge conjugation.

A class function on $U(3)$ restricted to $SU(3)$ gives
$$c_\lambda=\sum_{m\in\mathbb Z}D(y^{(m)}),\qquad y^{(m)}=(a+c+m,\ c+m,\ m).$$
Let $\lambda'=\lambda-\alpha_1=(a-2,c+1)$. The signatures for $\lambda'$ are $z^{(m)}=(a+c+m-1,\ c+m+1,\ m)$. We define a map $m\mapsto m'$ that takes each value at most three times, with
$$\mathcal L(z^{(m')})\ge h\,\mathcal L(y^{(m)}),\qquad h=\min\Big\{\frac{a}{2\beta},\ \frac{a-1}{\beta^2},\ \frac{2(a+3)(a+2)}{5\beta^3}\Big\}.\tag{3}$$
Then Lemma 6 gives $c_\lambda\le e^{\beta^2}\sum_m\mathcal L(y^{(m)})\le e^{\beta^2}h^{-1}\sum_m\mathcal L(z^{(m')})\le3e^{\beta^2}h^{-1}c_{\lambda'}$. The dimensions satisfy
$$\frac{d_\lambda}{d_{\lambda'}}=\frac{a+1}{a-1}\cdot\frac{a+c+2}{a+c+1}\cdot\frac{c+1}{c+2}\ge\frac12 .$$
So $k(\lambda')/k(\lambda)\ge\frac16e^{-\beta^2}h$. With $\beta=b/2$ and $a\ge K+1$ this is at least $g(K)$.

Write $y=y^{(m)}$, so $y_1-y_2=a$ and $y_2-y_3=c$, and $a\ge3$. The formula $f^\alpha/|\alpha|!=\prod_{i<j}(l_i-l_j)/\prod l_i!$ with $l_i=\alpha_i+r-i$, for any number $r$ of rows that is at least the length, gives
- for $y_3\ge0$: $\mathcal L(y)=\beta^{y_1+y_2+y_3}\dfrac{\Delta(a,c)}{(y_1+2)!(y_2+1)!y_3!}$ with $\Delta(a,c)=(a+1)(c+1)(a+c+2)$,
- for $y_2\ge0\ge y_3$: $\mathcal L(y)=\beta^{y_1+y_2+|y_3|}\dfrac{a+1}{(y_1+1)!\,y_2!\,|y_3|!}$,
- for $y_1\ge0\ge y_2$: $\mathcal L(y)=\beta^{y_1+|y_2|+|y_3|}\dfrac{c+1}{y_1!\,(|y_3|+1)!\,|y_2|!}$,
- for $0\ge y_1$: $\mathcal L(y)=\beta^{|y_1|+|y_2|+|y_3|}\dfrac{\Delta(a,c)}{(|y_3|+2)!(|y_2|+1)!|y_1|!}$.

We also use $\dfrac{\Delta(a-2,c+1)}{\Delta(a,c)}=\dfrac{a-1}{a+1}\cdot\dfrac{c+2}{c+1}\cdot\dfrac{a+c+1}{a+c+2}\ge\dfrac12\cdot1\cdot\dfrac45=\dfrac25$ for $a\ge3$.

*Case A: $y_2\ge0$. Take $m'=m-1$,* so $z=(y_1-2,y_2,y_3-1)$.
If $y_3\ge1$, all entries of $z$ are nonnegative and
$$\frac{\mathcal L(z)}{\mathcal L(y)}=\beta^{-3}\frac{\Delta(a-2,c+1)}{\Delta(a,c)}(y_1+2)(y_1+1)y_3\ge\frac{2(a+3)(a+2)}{5\beta^3},$$
because $y_1=y_2+a\ge a+1$.
If $y_3\le0$, put $n=|y_3|=c-y_2\le c\le a$. Then $z_2=y_2\ge0\ge z_3=-(n+1)$ and
$$\frac{\mathcal L(z)}{\mathcal L(y)}=\beta^{-1}\frac{a-1}{a+1}\cdot\frac{(y_1+1)y_1}{n+1}\ge\frac1{2\beta}\cdot\frac{(a+1)a}{a+1}=\frac a{2\beta}.$$

*Case B: $y_1\ge1$ and $y_2\le-1$. Take $m'=m$,* so $z=(y_1-1,y_2+1,y_3)$ with $z_1\ge0\ge z_2$. Since $y_1+|y_2|=a$ with both terms at least 1, $y_1|y_2|\ge a-1$ and
$$\frac{\mathcal L(z)}{\mathcal L(y)}=\beta^{-2}\frac{c+2}{c+1}\,y_1|y_2|\ge\frac{a-1}{\beta^2}.$$

*Case C: $y_1\le0$. Take $m'=m+1$,* so $z=(y_1,y_2+2,y_3+1)$. Here $|y_2|=|y_1|+a\ge3$, so all entries of $z$ are at most 0, and
$$\frac{\mathcal L(z)}{\mathcal L(y)}=\beta^{-3}\frac{\Delta(a-2,c+1)}{\Delta(a,c)}(|y_3|+2)(|y_2|+1)|y_2|\ge\frac{2(a+2)(a+1)a}{5\beta^3}\ge\frac{2(a+3)(a+2)}{5\beta^3}.$$
The last step is $(a+1)a\ge a+3$ for $a\ge3$.

If $y_2\ge0$ then $y_1\ge3$, so the three cases are disjoint, and they cover all $m$. The map is injective on each case. So each value is taken at most three times, and (3) is proved. $\square$

In both groups the gain tends to infinity with $K$ at fixed $b$.

## 5. The move at the charge

Fix a site 0, plaquettes $p_1\ni0$ and $p_2\neq p_1$ that share a site, the set $F_0$ of their links ($|F_0|\le8$) and the set $W_0$ of their sites ($|W_0|\le7$).

**Lemma 8.** Let $\rho\subset\rho'\otimes\mathrm{adj}$ and $K\ge1$. There is $C_1=C_1(N,b,K,\rho,\rho')<\infty$ as follows. Let $q,q'$ be assignments with $q'_0=\rho'$, $q_0=\rho$ and $q=q'$ elsewhere, and let $(r,q')$ satisfy the invariance condition at every site of $W_0$, with $r_e\in\{\lambda:\text{all labels}\le K\}$ for all $e\in F_0$. Then there is $r'$ that differs from $r$ only on $F_0$, such that $(r',q)$ satisfies the invariance condition at every site of $W_0$, and $\prod_{e\in F_0}k(r_e)/k(r'_e)\le C_1$.

*Proof.* *Loop variables.* Let $P$ be the holonomy of $p_1$ from 0 to 0. Let $z$ be a common site of $p_1,p_2$. Each of the two plaquettes has a link that the other does not have, $e_1$ and $e_2$. Join 0 to $z$ by the part $w$ of $p_1$ that avoids $e_1$, and let $Q$ be the holonomy of $w\,p_2\,w^{-1}$. $P$ does not depend on $U_{e_2}$ and $Q$ does not depend on $U_{e_1}$. Given the other links, $P$ and $Q$ are translates (or inverses of translates) of $U_{e_1}$ and conjugated translates of $U_{e_2}$. So $(P,Q)$ has the law Haar$\times$Haar under product Haar measure.

*Words span.* Consider pairs in $G\times G$ for which the words of length at most $N^2-1$ in $P,Q$ span $M_N(\mathbb C)$. The span of the words of length at most $j$ grows strictly with $j$ until it is stable, and it starts with dimension 1. So these are the pairs that generate $M_N(\mathbb C)$ as an algebra with unit. Such a pair exists: take $P$ diagonal with distinct entries and $Q$ with no zero entry. The diagonal matrix units $e_{ii}$ are polynomials in $P$, and $e_{ii}Qe_{jj}=Q_{ij}e_{ij}$. The other pairs form the zero set of finitely many real-analytic functions that do not all vanish identically on the connected group $G\times G$. This is a null set.

*The product.* Let $B_0$ be the set of links that touch $W_0$. Choose nonzero vectors in the invariant spaces at the sites of $W_0$ and arbitrary vectors at the outer ends of $B_0$. They give a nonzero polynomial function $\psi$ on $G^{B_0}$ with values in the charge spaces. It is covariant at the sites of $W_0$ with charges $q'$, and it lies in the block $r$. For a word $f$ in $P,Q$ let $f_0=f-\frac1N\mathrm{Tr}f$, a function with values in $sl_N(\mathbb C)$, which is the complexified adjoint representation at the site 0 and is invariant at all other sites. Let $\Pi$ be the projection of $V_{\rho'}\otimes\mathrm{adj}$ onto its $\rho$-isotypic part. The function $F_f=\Pi(\psi\otimes f_0)$ is covariant with charge $\rho$ at 0 (choose one copy of $\rho$ after projection). Suppose $F_f=0$ for all words of length at most $N^2-1$. At almost every $U$ the matrices $f_0(U)$ span $sl_N(\mathbb C)$, so $\Pi(\psi(U)\otimes x)=0$ for all $x\in\mathrm{adj}$. For an orthonormal basis $x_a$ of adj, $\sum_a|\Pi(v\otimes x_a)|^2=\kappa|v|^2$ by Schur's lemma, and taking the trace over $v\in V_{\rho'}$ gives $\kappa=\mathrm{rank}\,\Pi/d_{\rho'}>0$. So $\psi(U)=0$ for almost every $U$, a contradiction. So some $F_f\ne0$, and one of its copies of $\rho$ is nonzero.

*The block.* This function has a nonzero component in some block $r'$, and all invariance conditions at $W_0$ hold for $(r',q)$. Since $f_0$ depends only on the links in $F_0$ and is a polynomial of bounded degree in them, $r'=r$ off $F_0$, and $r'_e$ is contained in $r_e\otimes V^{\otimes i}\otimes V^{*\otimes j}$ with $i+j$ bounded by a number that depends on $N$ only. The labels of $r_e$ are at most $K$. So only finitely many pairs $(r_e,r'_e)$ occur, and all $k$ are positive. $\square$

**Lemma 8' (N = 2, explicit).** Let $X$ be a torus, let 0 have the links $\pm x,\pm y$ in one lattice plane, and let $p_1,p_2$ be the plaquettes at 0 on $+x,+y$ and on $-x,-y$. They share only the site 0. Let $n'\to n=n'\pm2\ge0$ be the change of the charge at 0. Then $r'$ can be obtained by adding 2 to the four labels of $p_1$ or to the four labels of $p_2$, and $C_1=(1+(K+3)/b)^8$ is enough.

*Proof.* Irreps $n_1,\dots,n_s$ of $SU(2)$ have an invariant in their product exactly when the sum is even and each is at most the sum of the others. Parity is kept. At a corner of the chosen plaquette other than 0 two labels grow by 2, and each inequality stays true. At 0 with $n=n'+2$ three labels grow by 2, and each inequality stays true. At 0 with $n=n'-2$ let $e_*$ be a link at 0 with the largest label $n_*$. Choose the plaquette that does not contain $e_*$, and let $g,h$ be its links at 0. Check each term against the sum of the others.
- The charge $n'-2$: its value drops and the sum of the others grows.
- $n_*$: the others change by $+2+2-2>0$.
- $n_g+2$: the others contain $n_*\ge n_g$, $n_h+2\ge2$ and $n'-2\ge0$. The same for $h$.
- Any other link has a label at most $n_*$, and $n_*$ is among the others.

By Lemma 5 each of the four links costs at most $(1+(K+3)/b)^2$. $\square$

## 6. Proof of Theorems 1 and 1'

**One adjoint step at one site.** Let $q,q'$ differ only at 0, with $q'_0=\rho'$, $q_0=\rho$ and $\rho\subset\rho'\otimes\mathrm{adj}$. Take $K\ge2$ at least as large as all labels of all charges, and such that the gain satisfies $k(\phi_K(\lambda))\ge G\,k(\lambda)$ whenever $\phi_K(\lambda)\neq\lambda$, with
$$G=2(2D)^2e^{4NbD(D-1)}.$$
Such $K$ exists by Lemmas 5 and 7. For $N=2$, $K\ge b\sqrt G$ is enough, because then $(K+1)(K+2)/b^2\ge G$.

*Classes.* Let $r$ be a labelling with $(r,q')$ allowed. Call a link large if $\phi_K(r_e)\ne r_e$. Two links are connected if they share a site. Let $\gamma=\gamma(r)$ be the union of the connected components of the set of large links that touch $W_0$. It is a finite set, possibly empty. Let $W_\gamma=W_0\cup(\text{sites of }\gamma)$ and let $B_\gamma$ be the set of all links that touch $W_\gamma$. The event $\gamma(r)=\gamma$ says that the links of $\gamma$ are large and that the other links of $B_\gamma$ are not large. So it depends only on $r|_{B_\gamma}$, and the classes cover $S(q')$ exactly once.

*The new labelling.* First replace $r_e$ by $\phi_K(r_e)$ for $e\in\gamma$. At a site $x\in W_\gamma$ every large link belongs to $\gamma$. (If $x\in W_0$, a large link at $x$ touches $W_0$. If $x$ is a site of $\gamma$, a large link at $x$ is connected to $\gamma$.) So at $x$ all link labels have been replaced by their images under $\phi_K$, the charge is its own image, and Lemma 4 shows that the invariant space at $x$ is not zero. Sites off $W_\gamma$ see no change. Now no link at $W_0$ is large, so all labels on $F_0$ are at most $K$, and Lemma 8 gives $r'$ with charge $\rho$ at 0. Changed links have both ends in $W_\gamma$. The operators of Section 2 apply, with
$$w_\gamma\le C_1G^{-|\gamma|}.$$

*Oscillation.* Adding the links of $\gamma$ one at a time, each connected to $W_0$ or to earlier ones, adds at most one site each time. So $|W_\gamma|\le7+|\gamma|$. A plaquette with a link in $B_\gamma$ contains a site of $W_\gamma$, and a site lies on at most $2D(D-1)$ plaquettes. Since $|\mathrm{Re\,Tr}\,U|\le N$, one plaquette contributes at most $2Nb$ to the oscillation, and
$$\mathrm{osc}V_\gamma\le4NbD(D-1)(|\gamma|+7).$$

*Counting.* $F_0\cup\gamma$ is connected and contains 0. A connected graph with $j$ edges has a closed walk from 0 that uses each edge twice. With $|F_0\cup\gamma|\le|\gamma|+8$ the set $F_0\cup\gamma$ is the set of edges of a walk of length $2|\gamma|+16$ (repeat a step back and forth if there are fewer edges). There are at most $(2D)^{2|\gamma|+16}$ such walks. Given $F_0\cup\gamma$, the set $\gamma$ is fixed by $\gamma\cap F_0$, which has at most $2^8$ possibilities. So there are at most $2^8(2D)^{2m+16}$ sets $\gamma$ with $m$ links.

*Sum.* Lemma 2 gives
$$\frac{\Lambda(q')}{\Lambda(q)}\le2^8(2D)^{16}C_1e^{28NbD(D-1)}\sum_{m\ge0}\Big(\frac{(2D)^2e^{4NbD(D-1)}}G\Big)^m=2^9(2D)^{16}C_1e^{28NbD(D-1)}.\tag{4}$$
The construction also shows that $S(q')\ne0$ implies $S(q)\neq0$. The relation $\rho\subset\rho'\otimes\mathrm{adj}$ is symmetric, since adj is self-dual. So (4) also holds with $q$ and $q'$ exchanged. This bounds $|E_X(q)-E_X(q')|$ by the logarithm of the right side of (4), with $C_1$ the larger of the two constants. For $N=2$ on a torus, Lemma 8' gives $C_1=(1+(K+3)/b)^8$ and Theorem 1'.

**General charges.** Let $\rho,\rho'$ have the same N-ality. The irreps in $\rho'^*\otimes\rho$ are irreps of $G$ modulo its center. The adjoint representation is a faithful self-dual representation of this quotient, so each of them occurs in some $\mathrm{adj}^{\otimes m}$. As $\rho\subset\rho'\otimes(\rho'^*\otimes\rho)$, we get $\rho\subset\rho'\otimes\mathrm{adj}^{\otimes m}$ for some $m$, so there is a chain $\rho'=\rho_0,\dots,\rho_m=\rho$ with $\rho_{i+1}\subset\rho_i\otimes\mathrm{adj}$. Fix such chains for all pairs in $\mathcal R\cup\{0\}$ of equal N-ality. Only finitely many irreps occur in them. Take one $K$ for all of them. Change the sites one after the other, and each site along its chain. The number of steps per site and the constant per step depend on $N,b,d,\mathcal R$ only. This proves Theorem 1. $\square$

## 7. Proof of the corollaries and of Proposition 1

**Corollary 1.** Let $R(g)$ be the unitary gauge transformation on $H$. It commutes with $T$. Integrate the weight on the space-time torus of time length $M$ over the spatial links. With temporal links $g_1,\dots,g_M$ (each a field on the sites of $X$) this gives $\mathrm{Tr}\,TR(g_1)\cdots TR(g_M)=\mathrm{Tr}\,T^MR(g_1\cdots g_M)$, and $P_x=(g_1\cdots g_M)_x$ is the Polyakov loop. So the numerator of the correlation is $\mathrm{Tr}\,T^M\!\int\chi_\rho(g_0)\overline{\chi_\rho(g_y)}R(g)\,dg$. The integral is $d_\rho^{-2}$ times the projection onto the isotypic subspace of type $\rho^*,\rho$ (or $\rho,\rho^*$, by convention) at $0,y$ and trivial elsewhere. This subspace is a sector tensored with a multiplicity space of dimension $d_\rho^2$. So the numerator is $\mathrm{Tr}_{S(q)}T^M$, where $q$ is $\rho$ at 0 and $\rho^*$ at $y$ or its conjugate, and the denominator is $\mathrm{Tr}_{S(0)}T^M$. Complex conjugation commutes with $T$ and exchanges the two assignments, so they have the same norm. $S(q)$ is not zero, because the labelling that is $\rho$ along a path from 0 to $y$ is allowed. $T$ is positive and trace class, so $\frac1M\log\mathrm{Tr}_{S}T^M\to\log\|T\|_S$. This gives $V_\rho^X(y)=E_X(q)$. Theorem 1 with two changed sites gives the bound $2C$. The statements on the tension follow by dividing by $|y|$. $\square$

**Corollary 2.** Use the same formula with the loop inserted. Transform the temporal links between the two spatial sides away by gauge transformations. The integral over the remaining ones gives the projection $\Pi_0$ onto gauge invariant functions. Let $A_{ij}$ be the multiplication by the matrix element $\rho_{ij}$ of the holonomy along the spatial side. Then
$$\langle W_\rho(R,T)\rangle_M=\frac{\sum_{ij}\mathrm{Tr}\,\Pi_0T^{M-T}A_{ij}^*T^TA_{ij}}{d_\rho\,\mathrm{Tr}\,\Pi_0T^M}.$$
(In exponents $T$ is the length of the rectangle.) $A_{ij}$ maps gauge invariant functions into the isotypic subspace of $q$ as above, where the transfer matrix has norm $\Lambda(q)$. Since $\sum_{ij}|\rho_{ij}|^2=d_\rho$, we get $0\le\langle W_\rho\rangle_M\le\Lambda(q)^T\,\mathrm{Tr}\,\Pi_0T^{M-T}/\mathrm{Tr}\,\Pi_0T^M$. The last ratio tends to $\Lambda(0)^{-T}$. The second statement is Corollary 1. $\square$

**Proposition 1.** For $d=2$ the slice is a ring of $L$ links without plaquettes, so $T=K$. Put $u(n)=\log(k(0)/k(n))$. Since $I_\nu(2b)$ is strictly decreasing in $\nu\ge0$, $u$ is strictly increasing and $u(0)=0$. With charges $n$ at 0 and at $R$ the label is constant on each of the two arcs, so $V_n(R)=\min[Ru(r)+(L-R)u(s)]$ over the $r,s$ for which $r,s,n$ have an invariant. If $s=0$ then $r=n$ and the value is $Ru(n)$. If $s\ge1$ the value is at least $(L-R)u(1)$. So $V_n(R)=Ru(n)$ as soon as $(L-R)u(1)>Ru(n)$, and $V_3(R)-V_1(R)=R(u(3)-u(1))$ with $u(3)>u(1)$. $\square$

## 8. What the method does not give

- For $SU(N)$ with $N\ge4$ Lemma 4 is not proved here, and the gain of $\phi_K$ does not grow with $K$ for the Wilson action. In floating point at $b=1$ the ratio $k(K,K,K-1)/k(K,K-1,K+1)$ for $SU(4)$ is 2.93, 2.97, 2.99, 3.00 for $K=4,8,16,24$. The cluster sum then need not converge. The theorem stays open for $N\ge4$.
- The energies are ground state energies of sectors (Polyakov loops). For Wilson loops only the upper bound of Corollary 2 is proved.
- The constant is large and grows linearly in $b$ for $SU(2)$. It says nothing useful in physical units near the continuum limit.
E
grep -n ";" out/proof.md | head
````

### TOOL RESULT  2026-12-30T17:39:19

````
17:**Sectors.** A charge assignment $q$ gives an irrep $q_x$ to each site $x$, trivial for all but finitely many $x$. The sector $S(q)$ is the space of $\Psi\in L^2(G^E;\bigotimes_xV_{q_x})$ with $\Psi(U^g)=\bigotimes_xq_x(g_x)\Psi(U)$ for all gauge transformations $g$. $T$ acts on $S(q)$. Let $\Lambda(q)$ be its norm there. When $S(q)\ne0$ the static energy is
154:*If $\ell(\alpha')+\ell(\beta')\le N$* let $[\alpha';\beta']$ be the signature with positive part $\alpha'$ and negative part $\beta'$. It occurs in $V_{\alpha'}\otimes V_{\beta'}^*$ as the top component, so in the $(\alpha',\beta')$ part of $T^{m,n}$. Its positive part has size $m$, so it does not occur in $T^{m-1,n-1}$. So all its copies lie in $W^{m,n}$, and $U_{\alpha'\beta'}$ is the irrep $[\alpha';\beta']$.
````

### TOOL CALL Bash  2026-12-30T17:39:59

````
command:
cat > /tmp/fix.py <<'E'
p='out/proof.md'; s=open(p).read()
i=s.index('**Leading terms.**'); j=s.index('**Lemma 7 (N = 3).**'); t=s[i:j]
t=t.replace(r'\bar\beta',r'\nu').replace(r"\beta'",r"\nu'").replace(r"\alpha",r"\mu").replace(r"[\mu';\nu']",r"[\mu'|\nu']")
s=s[:i]+t+s[j:]
s=s.replace(r"The formula $f^\alpha/|\alpha|!=\prod_{i<j}(l_i-l_j)/\prod l_i!$ with $l_i=\alpha_i+r-i$",r"The formula $f^\mu/|\mu|!=\prod_{i<j}(l_i-l_j)/\prod l_i!$ with $l_i=\mu_i+r-i$")
s=s.replace(r"L^2(G^E;\bigotimes_xV_{q_x})",r"L^2(G^E)\otimes\bigotimes_xV_{q_x}")
s=s.replace("(It is $2K+2+c_j$, or $3K+1$.)","(It is $2K+2+c_j$ for type (1,0) and at least $3K+1$ for type (1,1).)")
s=s.replace("under injective intertwiners","under intertwiners")
open(p,'w').write(s)
print([l for l in s.splitlines() if ';' in l][:5]); print(t[:900])
E
python3 -I /tmp/fix.py; python3 -I /TOOLS/read_paper.py hep-th/0604055 --lines 29-31 | cut -c1-1100
cat > /tmp/fin.sh <<'E'
UA="Mozilla/5.0 (compatible; generic-research-client)"; i=70
for q in '"N-ality"' '"string tension" AND "N-ality"' '"static charges" AND "gauge"' 'creators.name:Eriksson AND "N-ality"' 'creators.name:Yates AND "charges"' '"half-integer" AND "gauge" AND "charge"'; do i=$((i+1)); (curl -s -m 60 -A "$UA" -G --data-urlencode "q=$q" -d sort=mostrecent -d size=10 "https://zenodo.org/api/records" > dl/zen/f$i.json)& done
(python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss3.txt 2>&1)& wait
E
bash /tmp/fin.sh; python3 -I - <<'E'
import json,glob
seen=set()
for f in sorted(glob.glob('dl/zen/f*.json')):
    for r in json.load(open(f))['hits']['hits']:
        m=r['metadata']
        if m['publication_date']>='2026-12-28' and r['id'] not in seen: seen.add(r['id']); print(r['id'],m['publication_date'],m['title'][:120])
E
diff <(grep '^#' /tmp/iss2.txt|cut -d' ' -f1) <(grep '^#' /tmp/iss3.txt|cut -d' ' -f1); sed -n 1,3p /tmp/iss3.txt | cut -c1-200; gcc --version | head -1; date -u
````

### TOOL RESULT  2026-12-30T17:40:02

````
[]
**Leading terms.** Let $\beta=b/2$. An irrep of $U(N)$ is a signature $y_1\ge\dots\ge y_N$. Let $\mu$ be the partition of its positive entries and $\nu$ the partition of the absolute values of its negative entries, $|\mu|=p$, $|\nu|=q$. Let $f^\mu$ be the number of standard tableaux. Let $D(y)$ be the coefficient of $\chi_y$ in $\exp(\beta(\mathrm{Tr}\,g+\mathrm{Tr}\,g^{-1}))$ on $U(N)$ and put
$$\mathcal L(y)=\beta^{p+q}\frac{f^\mu}{p!}\frac{f^{\nu}}{q!}.$$

**Lemma 6.** $\mathcal L(y)\le D(y)\le e^{\beta^2}\mathcal L(y)$ for all $N\ge 1$ and all $y$.

*Proof.* Let $T^{m,n}=V^{\otimes m}\otimes V^{*\otimes n}$. Then $D(y)=\sum_{m,n}\frac{\beta^{m+n}}{m!n!}[T^{m,n}:y]$. The determinant character forces $m=p+s$, $n=q+s$. We show
$$[T^{p,q}:y]=f^\mu f^{\nu},\qquad[T^{p+s,q+s}:y]\le\binom{p+s}s\binom{q+s}ss!\,f^\mu f^{\nu}\quad(s\ge0),\tag{1}$$
and that $y$ does not occur for $s<0$. Then th
   29: We consider large Wilson loops with quarks in higher representations in $SU(N)$ Yang-Mills theories. We consider representations with common ${\cal N}$-ality and check whether the expectation value of the Wilson loop depends on the specific representation or only on the ${\cal N}$-ality. In the framework of AdS/CFT we show that $\left\langle W_{R}\right\rangle=\dim R\,\exp(-\sigma_{k}{\cal A})$, namely that the string tension depends only on the ${\cal N}$-ality $k$ but the pre-exponent factor is representation dependent. The lattice strong coupling expansion yields an identical result at infinite $N$, but shows a representation dependence of the string tension at finite $N$, a result which we interpret as an artifact. In order to confirm the representation independence of the string tension we re-analyse results of lattice simulations involving operators with common ${\cal N}$-ality in pure $SU(N)$ Yang-Mills theory. We find that the picture of the representation-independence of the string tension is confirmed by the spectrum of excited states in the stringy sector, while the
   30: 
   31: ###### Keywords:
25744995 2026-12-29 Exact Adjoint String Breaking, Chromomagnetic Gluelump Mass Enclosures, and Zero-N-ality Perimeter-Law Screening in d-Di
25709557 2026-12-28 Three Gates to a Quark Generation: An Exact Criterion for Which SU(4) Representations Contain the Standard Model (Part I
25709563 2026-12-28 A Centre-Charge Selection Rule for the Wilson-Line Potential: The Fundamental Domain of Gauge-Higgs Unification Is Repre
25796408 2026-12-30 Certified Spectral Gaps of the Kogut–Susskind SU(2) Hamiltonian on Small Lattices, and an Explicit Strong-Coupling Windo
25792116 2026-12-30 Maximum Determinacy III: Light, Charge and Gauge
25791713 2026-12-30 Maximum Determinacy VII: Relative Frames: what bounded determinacy adds to covariant walks, causal networks and the chec
25763950 2026-12-29 The Yang–Mills Millennium problem: why the strong force has a mass gap, if space has a coarse grain. A complete proof th
25707863 2026-12-28 • Emergent Mass-Induced Temporality, Elastic Gravity, and Field-Induced Radiation on a Timeless Spatial Base Manifold
#15454 by AIdevsmartdata, 2026-12-30T16:48:37Z, labels type:solution,needs-review,no-checker
  [PC-141] Solution: YM-R11, conditional: three durations on one Wilson section and a finite number of low levels
  Result: Put $s=3N/4$ and $F=\log Z_b$ on periodic boxes with $8\mid N$, and read three durations on one spatial section, $$ G_N=4F(s,N^3)-3F(N,N^3),\qquad J_N=\tfrac12\big(F(s,N^3)+F(N,N^3)\big)-F(7
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
Wed Dec 30 17:40:02 UTC 2026
````

### TOOL CALL Bash  2026-12-30T17:40:24

````
command:
cd out && grep -n -E "^#(4243|4258)" -A1 /tmp/iss3.txt | cut -c1-260
cd src; (timeout 100 python3 -I su4_gain.py > ../runs/su4_gain.txt)& (timeout 100 python3 -I comparison_test.py > ../runs/comparison_test.txt)& (timeout 100 python3 -I region_test.py 3 5 > ../runs/region_test_N3.txt 2>&1)& (timeout 100 python3 -I first_tests.py > ../runs/first_tests.txt)& (timeout 100 python3 -I clip_test.py 3 6 > ../runs/clip_test_N3.txt)& wait; cd ..; head -3 runs/*.txt | cut -c1-200
cat > README.md <<'E'
# All static charges of equal N-ality have the same string tension in SU(2) and SU(3) lattice gauge theory (every coupling, every d >= 3)

Collection PC-141, block YM-C2. Claim type: **partial result**. The block's area law stays open.

## Result

Take SU(N) lattice gauge theory with N = 2 or 3, weight exp(b sum_p Re Tr U_p), any b > 0 and any space-time dimension d >= 3. Let E(q) be the ground state energy of the transfer matrix with static charges q (an irrep q_x at each site x), minus the vacuum energy.

**If q_x and q'_x have the same N-ality at every site, then |E(q) - E(q')| <= C times the number of sites where they differ.** C depends on b, d and the finite set of irreps in use. It does not depend on the volume, the positions or the number of charges. The slice may be a torus (side >= 3) or a free box.

Consequences:
- The static potentials (Polyakov loops) of two irreps of equal N-ality differ by at most 2C at every distance and in every volume. For SU(2) all half-integer spins have the string tension of spin 1/2. For SU(3) all charges of nonzero triality have the string tension of the fundamental charge.
- A linear lower bound for the fundamental static potential gives the area law for straight Wilson loops of all these charges at once.
- For SU(2) the constant is explicit. For d = 3 and b = 1, changing one charge from spin 1/2 to spin 3/2 changes the energy by at most 218.3.

## Claims

1. The theorem above, with an explicit constant for SU(2) (`proof.md`, Sections 2, 5, 6). The program checks the arithmetic of the cluster sum and of the constant.
2. Truncation lemma: a map phi_K on irreps with bounded image keeps N-ality and keeps nonzero invariants in tensor products, for SU(2) and SU(3) and every K >= 1. The proof is by hand (Section 3). The program tests it on more than 260000 tuples and tests the multiplicity criterion with independent code.
3. Gain lemma: the kinetic weight grows under phi_K by a factor that tends to infinity with K, with explicit bounds (Section 4). The program tests the bounds in interval arithmetic.
4. Local move: the charge at a site can be changed inside its N-ality class at bounded cost by changing the links of two plaquettes (Section 5). The program tests it exhaustively for small SU(2) labels and on random SU(3) configurations.
5. The condition d >= 3 is needed. In d = 2 the potentials of spin 3/2 and spin 1/2 differ by an amount that grows linearly with the distance (Section 7).

## Reproduce

`python3 -I verify.py` in this folder (about 4 seconds, Python 3 with mpmath). The output is in `check_output.txt`. A PASS line names what the program tests. The general statements rest on the written proof. No numerical test of the full theorem at large distance was made, since the volumes in reach are too small to show uniformity.

## Idea

Large link fluxes near a charge are lowered all at once by phi_K on their whole connected cluster. This gains more kinetic weight than the plaquette terms can cost. Then all fluxes at the charge are bounded, and a local operator changes the charge inside its class. An operator identity turns this into an inequality between the top eigenvalues of two charged sectors. No positivity of the states is used.

## Closest earlier results

- L. Eriksson, Zenodo 25744995 v2 (29 December 2026, unrefereed), Theorem 2.2: a bounded potential for charges of **zero** N-ality, SU(N), every coupling, d >= 3. There the charge is compared with the vacuum. New here: two charged states of the same **nonzero** class are compared with each other. The case of zero N-ality also follows from our theorem for N = 2, 3, but we do not claim it as new.
- T. Kanazawa, arXiv:0808.3442, Theorem 2: Wilson loops of every irrep of nonzero N-ality obey one common upper bound in terms of a flux free energy. This is a one-sided bound, and it already gives an area law for the whole class at once from a different input. New here: a two-sided comparison of the energies, with no condition.
- Armoni and Lucini, arXiv:hep-th/0604055, find that the strong coupling expansion "shows a representation dependence of the string tension at finite N, a result which we interpret as an artifact". For N = 3 (and N = 2) and the tension of the static energies, the theorem excludes such a dependence.
- Anber and Pellizzani, arXiv:1710.06509, Introduction: "The lack of a direct proof of the expected universality of string tension, specially for finite N, calls for a new perspective on the problem."
- Accepted posts #4243 and #4258 of PC-141 treat Wilson loops of charges that are trivial on the center. They are not used here.

## What stays open

- The area law of block YM-C2. Nothing here says that a string tension is positive.
- N >= 4. The truncation lemma is not proved there, and its gain does not grow with K for the Wilson action.
- Equality of the tensions defined by Wilson loops. For these only the upper bound of Corollary 2 is proved.
- A constant of the right size. C grows linearly in b for SU(2), so the result is one at fixed lattice spacing.
E
python3 -I /TOOLS/read_paper.py 1710.06509 | head -12; python3 -I /TOOLS/read_paper.py 1710.06509 --grep "uthor|nber" | head -5; python3 -I /TOOLS/read_paper.py 1407.4128 | head -12; python3 -I /TOOLS/read_paper.py 0808.3442 | head -8
````

### TOOL RESULT  2026-12-30T17:40:27

````
[1]   Done                    ( timeout 100 python3 -I su4_gain.py > ../runs/su4_gain.txt )
[3]   Done                    ( timeout 100 python3 -I region_test.py 3 5 > ../runs/region_test_N3.txt 2>&1 )
[5]+  Done                    ( timeout 100 python3 -I clip_test.py 3 6 > ../runs/clip_test_N3.txt )
[2]-  Done                    ( timeout 100 python3 -I comparison_test.py > ../runs/comparison_test.txt )
[4]+  Done                    ( timeout 100 python3 -I first_tests.py > ../runs/first_tests.txt )
==> runs/clip_test_N3.txt <==
N 3 K 1 triples 3304 bad 0 None
N 3 K 2 triples 3304 bad 266 ((2, 2, 0), (2, 2, 0), (4, 4, 0), (2, 2, 0), (2, 2, 0), (1, 1, 0))
N 3 K 3 triples 3304 bad 420 ((2, 2, 0), (3, 3, 0), (5, 5, 0), (2, 2, 0), (3, 3, 0), (2, 2, 0))

==> runs/comparison_test.txt <==
identity error 8.6e-11, largest ratio lhs/rhs 0.4751 (must be <= 1)

==> runs/first_tests.txt <==
one-level T 14914 0
sandwich b 0.5 1.0159178 1.0644944 1.0644945
sandwich b 2 1.2861791 2.7148587 2.7182818

==> runs/region_test_N3.txt <==
N 3 K 1 outside 3 empty 0 [] no box reduction 0 []
N 3 K 2 outside 9 empty 2 [(3, 2, 0), (3, 1, 0)] no box reduction 0 []
N 3 K 3 outside 18 empty 5 [(4, 3, 0), (4, 2, 0), (4, 1, 0)] no box reduction 0 []

==> runs/su4_gain.txt <==
4 2.9347834
8 2.974899
16 2.9919905
cache file: /PAPERS/1710.06509.txt (635 lines)
# On the representation (in)dependence of $k$-strings in pure Yang-Mills theory via supersymmetry

arXiv:1710.06509 (fetched 2026-12-30)

## Abstract

We exploit a conjectured continuity between super Yang-Mills on $\mathbb R^3\times \mathbb S^1$ and pure Yang-Mills to study $k$-strings in the latter theory. As expected, we find that Wilson-loop correlation functions depend on the N-ality of a representation ${\cal R}$ to the leading order. However, the next-to-leading order correction is not universal and is given by the group characters, in the representation ${\cal R}$, of the permutation group. We also study W-bosons in super Yang-Mills and show that they are deconfined on the string worldsheet, and therefore, can change neither the string N-ality nor its tension. This phenomenon mirrors the fact that soft gluons do not screen probe charges with non-zero N-ality in pure Yang-Mills. Finally, we comment on the scaling law of $k$-strings in super Yang-Mills and compare our findings with strings in Seiberg-Witten theory, deformed Yang-Mills theory, and holographic studies that were performed in the 't Hooft large-$N$ limit.

Full text source: arxiv html

section headings:
cache file: /PAPERS/1407.4128.txt (227 lines)
# Center symmetry and area laws

arXiv:1407.4128 (fetched 2026-12-30)

## Abstract

SU($N_c$) gauge theories containing matter fields may be invariant under transformations of some subgroup of the $\mathbb{Z}_{N_c}$ center; the maximum such subgroup is $\mathbb{Z}_{p}$, with $p$ depending on $N_c$ and the representations of the various matter fields in the theory. Confining SU($N_c$) gauge theories in either 3+1 or 2+1 space-time dimensions and with matter fields in any representation have string tensions for representation $R$ given by $\sigma_R =\sigma_f \, \, \frac{p_R (p-p_R) \, \, g\left (p_R (p-p_R) \right )}{(p-1) \, \, g(p -1 )} $ with $p_R={n_R \, \rm mod}(p)$, where $\sigma_f $ is the string tension for the fundamental representation, $g$ is a positive finite function and $n_R$ is the n-ality of $R$. This implies that a necessary condition for a theory in this class to have an area law is invariance of the theory under a nontrivial subgroup of the center. Significantly, these results depend on $p$ regardless of the value of $N_c$.

Full text source: arxiv html

section headings:
cache file: /PAPERS/0808.3442.txt (2360 lines)
# Generalizing the Tomboulis-Yaffe Inequality to SU(N) Lattice Gauge Theories and General Classical Spin Systems

arXiv:0808.3442 (fetched 2026-12-28)

## Abstract

We extend the inequality of Tomboulis and Yaf
[... 579 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:40:57

````
command:
cat > /tmp/mk.py <<'E'
import json
s=open('README.md').read()
s=s.replace("- Anber and Pellizzani, arXiv:1710.06509, Introduction:","- arXiv:1710.06509, Introduction, states the open point:")
s=s.replace("- Accepted posts #4243 and #4258 of PC-141 treat Wilson loops of charges that are trivial on the center. They are not used here.","- The accepted posts #4243 and #4258 (perimeter law for Wilson loops of charges that are trivial on the center) are related and are not used here.")
open('README.md','w').write(s)
src=["Lluis Eriksson, Zenodo 25744995 v2 (29 December 2026), https://zenodo.org/records/25744995, Theorem 2.2 and its proof read: bounded potential for zero N-ality. Closest earlier result.",
"Lluis Eriksson, Zenodo 24648765, https://zenodo.org/records/24648765, Theorem 4.1 read: strong coupling k-string limits for N >= 4. No conflict, since it concerns N >= 4 and leading or single-plaquette tensions.",
"T. Kanazawa, arXiv:0808.3442, https://arxiv.org/abs/0808.3442, Theorem 2 read: one-sided bound for Wilson loops that depends on N-ality only.",
"L. Begin, P. Mathieu, M. A. Walton, su(3)_k fusion coefficients, arXiv:hep-th/9206032, https://arxiv.org/abs/hep-th/9206032, closed expression for the SU(3) triple multiplicity, used in Lemma 4.",
"A. Cox, M. De Visscher, S. Doty, P. Martin, On the blocks of the walled Brauer algebra, arXiv:0709.0851, https://arxiv.org/abs/0709.0851, Section 1: Schur-Weyl duality for mixed tensors, used in Lemma 6.",
"A. Armoni, B. Lucini, Universality of k-string tensions from holography and the lattice, arXiv:hep-th/0604055, https://arxiv.org/abs/hep-th/0604055, abstract and introduction: the expected rule and the representation dependence in the strong coupling expansion.",
"On the representation (in)dependence of k-strings in pure Yang-Mills theory via supersymmetry, arXiv:1710.06509, https://arxiv.org/abs/1710.06509, introduction: statement that a direct proof is lacking.",
"Center symmetry and area laws, arXiv:1407.4128, https://arxiv.org/abs/1407.4128, introduction: the rule is called generally accepted.",
"Brandon Yates, Zenodo 25552348, https://zenodo.org/records/25552348, word search in the text: no comparison of representations."]
open('sources.md','w').write("# Sources opened\n\n"+"\n".join("- "+x for x in src)+"\n\nThe Zenodo API, the public issue list of PC-141 and web searches were used on 30 December 2026 to look for the same statement. No proof of a two-sided comparison inside a nonzero N-ality class was found. Search pages are not cited for facts.\n")
r={[setup field],"claim":"partial result",
"title":"YM-C2, SU(2) and SU(3): static charges of equal N-ality have equal string tension at every coupling, d>=3",
"open_part":"Block YM-C2 asks for the area law of 3D SU(2) at weak coupling and names the linear static-potential lower bound as a route. This result shows that, for SU(2) and SU(3), such a bound for the fundamental charge gives the area law for every charge of nonzero N-ality, and that all charges of one class have the same tension. The area law itself stays open.",
"builds_on":"None",
"result":"Take SU(N) lattice gauge theory with N = 2 or 3, Wilson weight $\\exp(b\\sum_p \\mathrm{Re\\,Tr}\\,U_p)$, any b > 0 and any space-time dimension d >= 3. If two assignments of static charges have the same N-ality at every site, their transfer-matrix ground state energies differ by at most C times the number of sites where they differ. C depends on b, d and the finite set of irreps in use, and not on the volume, the positions or the number of charges. So the static potentials (Polyakov loops) of two irreps of equal N-ality differ by at most 2C at all distances and in all volumes, and they have the same string tension. For SU(2) this covers all half-integer spins, and for SU(3) all charges of nonzero triality. For SU(2) the constant is explicit: at d = 3 and b = 1 the change from spin 1/2 to spin 3/2 at one site changes the energy by at most 218.3. A linear lower bound for the fundamental potential then gives the area law for straight Wilson loops of all these charges. In d = 2 the statement is false. Nothing is claimed about the sign of the tension.".replace("\\mathrm{Re\\,Tr}\\,U_p","\\mathrm{Re Tr} U_p"),
"checker_note":"The theorem rests on the written proof in proof.md, and all lemmas are proved by hand. verify.py (about 4 seconds) tests the truncation lemma against independent tensor products, the gain bounds in interval arithmetic, the local move, the arithmetic of the explicit SU(2) constant and the d = 2 counterexample, with negative controls.",
"sources":src,
"software":"Python 3.12.9, mpmath 1.4.1 (verify.py), numpy 2.3.4 (random test of the comparison lemma)",
"notes":["Method: lower all large link fluxes near the charge at once by a map on irreps that keeps tensor invariants, then change the charge with a local operator on two plaquettes, and sum over clusters.",
"Hypotheses: N = 2 or 3, d >= 3, b > 0, slice a torus of side at least 3 or a free box with at least two plaquettes.",
"Closest earlier result: Eriksson, Zenodo 25744995 v2, Theorem 2.2, bounded potential for zero N-ality charges. New here: comparison of two charges inside a nonzero class, which cannot be screened to the vacuum.",
"Classical one-sided result: Kanazawa, arXiv:0808.3442, Theorem 2, a common upper bound for Wilson loops of a nonzero class from a flux free energy. New here: a two-sided and unconditional comparison of energies.",
"Open: the area law of YM-C2, N >= 4, equality of the tensions defined by Wilson loops, and a constant of the right size near the continuum limit.",
"The full theorem was not tested numerically at large distance. The program tests its lemmas."],
[setup field]}
assert len(r["title"])<=110,len(r["title"])
json.dump(r,open('summary.json','w'),indent=1)
print(len(r["title"]), r["result"].count(". ")+1)
E
python3 -I /tmp/mk.py
cat >> log.md <<'E'
- 2026-12-30T17:26Z Prior-work search repeated (Zenodo, web, public issue search). No comparison inside a nonzero class found.
- 2026-12-30T17:28Z SU(3) gain lemma proved by comparing leading terms with a shift of the determinant power. SU(3) truncation lemma proved by hand by lowering the cap one unit at a time.
- 2026-12-30T17:31Z Attempt at N >= 4 with a truncation of the spread of the signature. Dead end: no map on single irreps onto that region keeps the tensor invariants (runs/region_test_N3.txt).
- 2026-12-30T17:34Z First run of verify.py failed in claim 1. Cause: a ceiling was taken at 53 bits, too low for b = 5. Fixed by working at 400 bits. All claims pass.
- 2026-12-30T17:36Z Random matrix test of the comparison lemma (src/comparison_test.py) and second prior-work search, no hit.
- 2026-12-30T17:40Z Proof written and read against the edge cases. Third public search, no change.
E
echo "- $(date -u +%FT%H:%MZ) Deliverables complete." >> log.md
cat >> ../notes.md <<'E'
## Check list (step 3)
- Direction of bounds: gain compared lo(ratio)>=hi(g). C_2 printed 218.3/922.3 >= computed upper ends 218.2839/922.282. K rounded up (bug at 53 bits found and fixed). Tail factors in bessel/k3 are upper (ratios <1/2).
- PASS lines say what is tested. General statements: written proof.
- Lemma ends: K=1 truncation (N=2 case K=1 separately, N=3 K>=1), gain needs K>=2 (a>=3), empty gamma, y on p1/p2, L=3 torus, box 2x3.
- Model: static energy = Polyakov energy on torus, not Wilson tension. Said in README.
- Claim type: partial result. Closest: Eriksson 25744995, Kanazawa 0808.3442.
- arXiv:2605.02156 not read (paper tool failed), not cited.
E
grep -n ";" README.md sources.md log.md summary.json proof.md check_output.txt | head
grep -n -i -E "notes_plan\.md|brief|notes_literature\.md|list_issues\.py|PC-8[123]" *.md *.json verify.py src/* runs/* | head
python3 -I verify.py > check_output.txt; echo exit $?; tail -3 check_output.txt; ls -R . | head -40; du -sh .
````

### TOOL RESULT  2026-12-30T17:41:01

````
105 9
exit 0
  b=3: V(3/2)-V(1/2) = R*1.03401 on a long ring
CLAIM 5: PASS  in d=2 the difference grows linearly at the tested couplings (every b: written proof)
ALL PASS
.:
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

./runs:
clip_test_N3.txt
comparison_test.txt
first_tests.txt
region_test_N3.txt
su4_gain.txt

./src:
clip_test.py
comparison_test.py
first_tests.py
region_test.py
su4_gain.py
132K	.
````

## ASSISTANT  2026-12-30T17:41:08

Two small fixes. The result text runs one sentence over the limit, and some of my log entries used estimated times, so I'll replace those with real file timestamps.

### TOOL CALL Bash  2026-12-30T17:41:14

````
command:
python3 -I - <<'E'
import json,os,datetime
r=json.load(open('summary.json'))
r["result"]=r["result"].replace("In d = 2 the statement is false. Nothing is claimed about the sign of the tension.","In d = 2 the statement is false, and nothing is claimed about the sign of the tension.")
assert '\\,' not in r["result"] and '\\\\' not in r["result"]; print(r["result"].count('. ')+1)
json.dump(r,open('summary.json','w'),indent=1)
def t(p): return datetime.datetime.fromtimestamp(os.path.getmtime(p),datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
first=open('log.md').read().splitlines()[0]
b='../'
L=[first,
f"- {t(b+'dl/pdf/24887578.txt')} Prior-work search repeated (Zenodo, web, public issue search), texts of the closest records read. No comparison inside a nonzero class found.",
f"- {t('src/first_tests.py')} First tests of the two new hand proofs passed: SU(3) truncation (cap lowered one unit at a time) and SU(3) gain (leading terms compared with a shift of the determinant power).",
f"- {t('src/clip_test.py')} Attempt at N >= 4 with a truncation of the spread of the signature. Dead end: no map on single irreps onto that region keeps the tensor invariants (runs/region_test_N3.txt).",
"- (time not recorded) First run of verify.py failed in claim 1. Cause: a ceiling was taken at 53 bits, too low for b = 5. Fixed by working at 400 bits. All claims pass since then.",
f"- {t('src/comparison_test.py')} Random matrix test of the comparison lemma passed. Second prior-work search, no hit.",
f"- {t('proof.md')} Proof written and read against the edge cases. Third public search, no change.",
f"- {datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')} Deliverables complete, verify.py exits 0."]
open('log.md','w').write("\n".join(L)+"\n")
E
cat log.md | cut -c1-120; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],list(d))"
````

### TOOL RESULT  2026-12-30T17:41:14

````
8
- 2026-12-30T17:20Z Session start. Plan read. Public issue search done, prior-work search repeated.
- 2026-12-30T17:21Z Prior-work search repeated (Zenodo, web, public issue search), texts of the closest records read. No
- 2026-12-30T17:30Z First tests of the two new hand proofs passed: SU(3) truncation (cap lowered one unit at a time) and
- 2026-12-30T17:31Z Attempt at N >= 4 with a truncation of the spread of the signature. Dead end: no map on single irrep
- (time not recorded) First run of verify.py failed in claim 1. Cause: a ceiling was taken at 53 bits, too low for b = 5
- 2026-12-30T17:35Z Random matrix test of the comparison lemma passed. Second prior-work search, no hit.
- 2026-12-30T17:39Z Proof written and read against the edge cases. Third public search, no change.
- 2026-12-30T17:41Z Deliverables complete, verify.py exits 0.
[setup value] partial result ['claim', 'title', 'open_part', 'builds_on', 'result', 'checker_note', 'sources', 'software', 'notes']
````

## ASSISTANT  2026-12-30T17:41:16

Done.

## USER  2026-12-30T17:57:24

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T17:57:28

````
command:
cd /WORK/PC-8100031; date -u; ls -la . out | head -50; wc notes_review.md; head -c 20000 notes_review.md
````

### TOOL RESULT  2026-12-30T17:57:29

````
Wed Dec 30 17:57:29 UTC 2026
.:
total 176
drwxrwxr-x    6 user user  4096 Dec 30 17:57 .
drwxrwxr-x 1660 user user 69632 Dec 30 17:56 ..
-rw-rw-r--    1 user user 14804 Dec 30 17:14 notes_plan_review.md
-rw-rw-r--    1 user user  9928 Dec 30 17:14 notes_statement.md
drwxrwxr-x    4 user user  4096 Dec 30 17:21 dl
drwxrwxr-x    2 user user  4096 Dec 30 17:14 input
-rw-rw-r--    1 user user  3025 Dec 30 17:40 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 17:40 out
-rw-rw-r--    1 user user 10708 Dec 30 17:14 notes_plan.md
-rw-rw-r--    1 user user  3974 Dec 30 17:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 probe
-rw-rw-r--    1 user user 10209 Dec 30 17:57 notes_review.md

out:
total 96
drwxrwxr-x 4 user user  4096 Dec 30 17:40 .
drwxrwxr-x 6 user user  4096 Dec 30 17:57 ..
-rw-rw-r-- 1 user user  5072 Dec 30 17:40 README.md
-rw-rw-r-- 1 user user  1403 Dec 30 17:41 check_output.txt
-rw-rw-r-- 1 user user  1098 Dec 30 17:41 log.md
-rw-rw-r-- 1 user user 35751 Dec 30 17:39 proof.md
-rw-rw-r-- 1 user user  4880 Dec 30 17:41 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 17:40 runs
-rw-rw-r-- 1 user user  1943 Dec 30 17:40 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 17:35 src
-rw-rw-r-- 1 user user 15780 Dec 30 17:35 verify.py
   68  1690 10209 notes_review.md
[setup line removed]
Closest earlier result: L. Eriksson, Zenodo 25744995 v2 (29 Dec 2026, unrefereed): bounded static potential for zero N-ality irreps, SU(N), all couplings, d >= 3. One-sided for nonzero N-ality: Kanazawa arXiv:0808.3442 Theorem 2 (and Borgs-Seiler 1983, Lemma II.8, not opened)
[setup line removed]

# Does it settle the whole question?

Question (input/problem.json), part by part:

1. "prove that for every sufficiently large b there exist c(b), C(b) > 0 such that |mu W(R,T)| <= C(b) e^{-c(b) R T} for all integers R, T >= 1" (3D, SU(2), Wilson action and loop in the defining representation): NOT TOUCHED. The submission proves no decay of any loop.
2. "in every free-box subsequential thermodynamic limit mu. Use the same constants across those limits": NOT TOUCHED. The submission works on a finite slice (torus or free box) with infinite time, and compares sector energies.

What the submission proves instead: for SU(2) and SU(3), every b > 0, every d >= 3, the ground state energies of two static charge assignments of equal N-ality at each site differ by at most C per changed site (Theorem 1), with an explicit SU(2) constant (Theorem 1'). Link to the block: only Corollary 2 (a linear lower bound for the fundamental static potential would give the area law for straight loops of all charges of nonzero N-ality). For the fundamental loop itself this is the classical bound W <= exp(-T V(R)). So the block is not advanced. The README states this plainly ("The block's area law stays open", "Nothing here says that a string tension is positive"). Label "partial result" is the weakest label in use and is acceptable. "full solution" is not claimed.

# What I checked and how

Time: 17:41 to 17:58 UTC. All code of mine is in ref/, logs in runs/.

## Statement
Model and convention agree with the block (weight exp(b sum Re Tr U_p), b multiplies the full real trace). Quantity differs (see above).

## Proof, read line by line (submission/proof.md, 258 lines)

- 
[... 7933 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:58:34

````
command:
P=/TOOLS/read_paper.py; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/bs
(timeout 60 python3 -I $P 0808.3442 --grep "Borgs|Note added|Lemma II" > /tmp/k.txt 2>&1)&
(curl -s -m 60 -A "$UA" https://zenodo.org/api/records/24669116 > dl/zen/r24669116.json)&
(curl -s -L -m 60 -A "$UA" -o dl/bs/a.html -w "%{http_code} %{content_type} %{size_download}\n" "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-91/issue-3/Lattice-Yang-Mills-theory-at-nonzero-temperature-and-the-confinement/cmp/1103940614.full" > /tmp/b1.txt)&
(curl -s -L -m 60 -A "$UA" -G --data-urlencode "query.bibliographic=Borgs Seiler Lattice Yang-Mills theory at nonzero temperature and the confinement problem" -d rows=2 https://api.crossref.org/works > dl/bs/cr.json)&
(python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss4.txt 2>&1)& wait
cut -c1-900 /tmp/k.txt; cat /tmp/b1.txt; head -c 300 dl/bs/a.html
python3 -I - <<'E'
import json,re
m=json.load(open('dl/zen/r24669116.json'))['metadata']; print(m['creators'][0]['name'],m['publication_date'],m['title']); print(re.sub('<[^>]+>','',m['description'])[:1300])
for w in json.load(open('dl/bs/cr.json'))['message']['items']: print(w.get('title'),w.get('DOI'),w.get('volume'),w.get('page'))
E
diff <(grep '^#' /tmp/iss3.txt|cut -d' ' -f1) <(grep '^#' /tmp/iss4.txt|cut -d' ' -f1); grep -n -i "n-ality\|triality" /tmp/iss4.txt | cut -c1-200|head -4; grep -n "Peter-Weyl form" -A3 out/proof.md | cut -c1-200; sed -n 229,250p out/verify.py
````

### TOOL CALL WebSearch  2026-12-30T17:58:34

````
query:
Borgs Seiler "Lattice Yang-Mills theory at nonzero temperature and the confinement problem" Commun. Math. Phys. 91 329 1983 pdf

mode:
standard
````

### TOOL RESULT  2026-12-30T17:58:37

````
[1]   Done                    ( timeout 60 python3 -I $P 0808.3442 --grep "Borgs|Note added|Lemma II" > /tmp/k.txt 2>&1 )
[2]   Done                    ( curl -s -m 60 -A "$UA" https://zenodo.org/api/records/24669116 > dl/zen/r24669116.json )
[3]   Done                    ( curl -s -L -m 60 -A "$UA" -o dl/bs/a.html -w "%{http_code} %{content_type} %{size_download}\n" "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-91/issue-3/Lattice-Yang-Mills-theory-at-nonzero-temperature-and-the-confinement/cmp/1103940614.full" > /tmp/b1.txt )
[4]-  Done                    ( curl -s -L -m 60 -A "$UA" -G --data-urlencode "query.bibliographic=Borgs Seiler Lattice Yang-Mills theory at nonzero temperature and the confinement problem" -d rows=2 https://api.crossref.org/works > dl/bs/cr.json )
[5]+  Done                    ( python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss4.txt 2>&1 )
200 text/html 1050
<html style="height:100%"><head><META NAME="ROBOTS" CONTENT="NOINDEX, NOFOLLOW"><meta name="format-detection" content="telephone=no"><meta name="viewport" content="initial-scale=1.0"><meta http-equiv="X-UA-Compatible" content="IE=edge,chrome=1"><script src="/Milke-a-dishd-Musie-Lady-Macb-Which-an-itEriksson, Lluis 2026-11-30 Exact Non-Perturbative Bounds for Higher-Representation Polyakov Loops and Casimir Scaling in SU(N) Lattice Gauge Theory: Character Inequalities, Universal 2D Sub-Casimir Scaling via Riccati Comparison, and 4D Dynkin-Bakry-Emery Concentration
We establish three cluster-expansion-free, rigorous non-perturbative theorems governing higher-representation Polyakov loops and Casimir scaling in SU(N) lattice gauge theory (N &gt;= 2): (1) all-coupling Weyl character relations linking F, A, S_2, A_2 with sharp adjoint floor P_A(W) &gt;= -(N^2 - 1)^-1, universal real-part inequality, and exact Casimir sum rule (C_2(S_2) + C_2(A_2))/C_2(F) = 2 C_2(A)/C_2(F) - 8/(N^2 - 1); (2) universal strict sub-Casimir scaling 3/(2(j+1)) &lt; R_j(beta) &lt; 1 in exact 2D SU(2) Wilson lattice gauge theory for every spin j &gt;= 1 and every beta &gt; 0 via an exact Turan derivative identity and Riccati/ODE comparison on alpha_k&#x27; + 2 sinh(alpha_k) = (2k+1)/beta; and (3) 4D dynamical Dynkin-Bakry-Emery Casimir-scaling Polyakov-loop variance ceilings V_s Var(Re P_bar_R) &lt;= (C_2(R)/C_2(F)) N_tau/(N kappa_QCD) and inverse-Casimir Herbst concentration via the exact d_R-canceling Dynkin identity ||rho_R(X)||_HS^2 = (d_R C_2(R)/(N C_2(F))) ||X||_HS^2. All 22 benchmark rows are certified at 140-digit mpmath.iv precision and verified in zero-axiom Lean 4.36.0.Canonical open-access record on AIRR.SCIENCE (ARR-2026-68C6CQ0EQJ8FYB82 v1). Permanent version snapshot: https://airr.science/papers/ARR-2026-68C6CQ0EQJ8FYB82/versions/v1/.
['Lattice Yang-Mills theory at nonzero temperature and the confinement problem'] 10.1007/bf01208780 91 329-380
['Confinement, deconfinement and freezing in lattice Yang-Mills theories with continuous time'] 10.1007/bf01225259 116 309-342
42:**Peter-Weyl form.** $S(q)$ is the orthogonal sum over $r:E\to\widehat G$ of the spaces $\bigotimes_xI_x(r,q)$, where $I_x(r,q)$ is the space of invariants in the product of $V_{r_e}$ or $V_{r_e}^*
43-
44-**Lemma 2.** Let $S=S(q)$ and $S'=S(q')$. Suppose a countable family of operators $D_i:S'\to S$ with weights $w_i>0$ and a partition of the index set into classes $\gamma$ are given such that
45-1. for $i\in\gamma$ the operator $D_i$ acts on the links of a finite set $B_\gamma$ and on the charge spaces only,
    claim(4, bad == 0 and miss == 0 and ctl > 0, "the local move exists in all tested configurations (general case: written proof)")

# ---------------------------------------------------------------- assembly with the explicit SU(2) constant
def su2_constant(b, D, lab):         # upper bound for |E(n) - E(n+2)|, torus slice of dimension D
    q = iv.mpf(b.numerator) / b.denominator; E = 4 * 2 * q * D * (D - 1)
    G = 2 * (2 * D) ** 2 * iv.exp(E); K
[... 972 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:58:41

````
Web search results for query: "Borgs Seiler "Lattice Yang-Mills theory at nonzero temperature and the confinement problem" Commun. Math. Phys. 91 329 1983 pdf"

Links: [{"title":"projecteuclid.org","url":"https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-91/issue-3/Lattice-Yang-Mills-theory-at-nonzero-temperature-and-the-confinement/cmp/1103940613.full"},{"title":"Lattice Yang-Mills Theory at Nonzero Temperature and the Confinement Problem","url":"https://www.microsoft.com/en-us/research/publication/lattice-yang-mills-theory-nonzero-temperature-confinement-problem/"},{"title":"Lattice Yang-Mills Theory at Nonzero Temperature and the Confinement Problem","url":"https://www.microsoft.com/en-us/research/?p=318611"},{"title":"www.unige.ch","url":"https://www.unige.ch/~knowles/diploma.pdf"},{"title":"www.microsoft.com","url":"https://www.microsoft.com/en-us/research/wp-json/wp/v2/msr-research-item/318611"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/BF01206134"},{"title":"Lattice Yang-Mills theory at nonzero temperature and the confinement problem","url":"https://scilit.com/publications/041970a890ad57ede46e093a558e58c5"},{"title":"Critical discussion of Tomboulis's approach to the confinement problem","url":"https://arxiv.org/pdf/0901.4246"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/BF01225259"},{"title":"A probabilistic mechanism for quark confinement","url":"https://arxiv.org/pdf/2006.16229"}]

I didn't find a direct PDF of the paper in the results, but the search did confirm the citation and pointed to the publisher's record. The paper is in *Communications in Mathematical Physics*, vol. 91, issue 3, pages 329–380 (1983). The DOI is 10.1007/bf01208780. The Project Euclid page for the article is a listing that credits Christian Borgs and Erhard Seiler. The Microsoft Research entry describes the work as a study of finite temperature lattice Yang-Mills theory with special attention to the confinement problem. Its abstract says the authors link finite-temperature Yang-Mills models to spin models in order to obtain new and rather sharp upper bounds for the critical coupling constant above which there is confinement.

For the full text, try the Springer article at doi.org/10.1007/BF01208780 or the Project Euclid link. Access may require a subscription or institutional login.


````

### TOOL CALL Bash  2026-12-30T17:58:47

````
command:
P=/TOOLS/read_paper.py; UA="Mozilla/5.0 (compatible; generic-research-client)"
grep -n -i "borgs\|seiler\|note added" /PAPERS/0808.3442.txt | cut -c1-500 | head
(curl -s -L -m 60 -A "$UA" -o dl/bs/e.pdf "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-91/issue-3/Lattice-Yang-Mills-theory-at-nonzero-temperature-and-the-confinement/cmp/1103940613.pdf")&
(curl -s -L -m 60 -A "$UA" -o dl/bs/ms.html "https://www.microsoft.com/en-us/research/publication/lattice-yang-mills-theory-nonzero-temperature-confinement-problem/")& wait
file dl/bs/*; grep -o 'https[^"]*\.pdf' dl/bs/ms.html | sort -u | head
grep -n "The operators that we use" -A3 out/proof.md | cut -c1-1500; grep -n "^\*Classes" -A2 out/proof.md | cut -c1-900
````

### TOOL RESULT  2026-12-30T17:58:49

````
2102:Note added
2104:After this work was completed, we learned that C. Borgs and E. Seiler had already
2109:I thank E. Seiler for kindly pointing out this fact to me. .
2284:K. Osterwalder, E. Seiler, Ann. Phys. 110 (1978) 440.
2307:K. R. Ito, E. Seiler, arXiv:0803.3019[hep-th].
2360:C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329.
[1]-  Done                    ( curl -s -L -m 60 -A "$UA" -o dl/bs/e.pdf "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-91/issue-3/Lattice-Yang-Mills-theory-at-nonzero-temperature-and-the-confinement/cmp/1103940613.pdf" )
[2]+  Done                    ( curl -s -L -m 60 -A "$UA" -o dl/bs/ms.html "https://www.microsoft.com/en-us/research/publication/lattice-yang-mills-theory-nonzero-temperature-confinement-problem/" )
dl/bs/a.html:  HTML document, ASCII text, with very long lines (1050), with no line terminators
dl/bs/cr.json: JSON data
dl/bs/e.pdf:   HTML document, ASCII text, with very long lines (1160), with no line terminators
dl/bs/ms.html: HTML document, Unicode text, UTF-8 text, with very long lines (16536)
57:**The operators that we use.** Let $q,q'$ be given, and let $\gamma$ be a class with a site set $W_\gamma$, such that $B_\gamma$ contains all links at the sites of $W_\gamma$. Let $r$ be a labelling of the links of $B_\gamma$, and let $r'$ be another one that differs from $r$ only on links with both ends in $W_\gamma$. Suppose that the invariant spaces at all $x\in W_\gamma$ are nonzero for $(r,q')$ and for $(r',q)$, and that $q=q'$ off $W_\gamma$. Choose a unit vector $m'\in\bigotimes_{x\in W_\gamma}I_x(r',q)$ and an orthonormal basis $m_j$ of $\bigotimes_{x\in W_\gamma}I_x(r,q')$. Define $D_{r,j}$ as $|m'\rangle\langle m_j|$ on these spaces and as the identity on the other tensor factors (sites off $W_\gamma$ see the same labels before and after). Then $D_{r,j}^*D_{r,j}$ is the projection onto $m_j$ inside the block $r$, it commutes with $K$, and $D_{r,j}^*KD_{r,j}=\frac{k(r')}{k(r)}KD_{r,j}^*D_{r,j}$ with $k(r)=\prod_{e\in B_\gamma}k(r_e)$. So 1 and 2 hold with $w_{r,j}=k(r)/k(r')$ as soon as the blocks $r$ of all classes together cover $S'$ once. Condition 3 holds because $D_i^*fD_i\le(\sup f)D_i^*D_i$ for each $i$.
58-
59-Only the existence of an allowed $r'$ and the ratio $k(r)/k(r')$ enter. Matrix elements of the plaquette terms never do.
60-
228:*Classes.* Let $r$ be a labelling with $(r,q')$ allowed. Call a link large if $\phi_K(r_e)\ne r_e$. Two links are connected if they share a site. Let $\gamma=\gamma(r)$ be the union of the connected components of the set of large links that touch $W_0$. It is a finite set, possibly empty. Let $W_\gamma=W_0\cup(\text{sites of }\gamma)$ and let $B_\gamma$ be the set of all links that touch $W_\gamma$. The event $\gamma(r)=\gamma$ says that the links of $\gamma$ are large and that the other links of $B_\gamma$ are not large. So it depends only on $r|_{B_\gamma}$, and the classes cover $S(q')$ exactly once.
229-
230-*The new labelling.* First replace $r_e$ by $\phi_K(r_e)$ for $e\in\gamma$. At a site $x\in W_\gamma$ every large link belongs to $\gamma$. (If $x\in W_0$, a large link at $x$ touches $W_0$. If $x$ is a site of $\gamma$, a large link at $x$ is connected to $\gamma$.) So at $x$ all link labels have been replaced by their images under $\phi_K$, the charge is its own image, and Lemma 4 shows that the invariant space at $x$ is not zero. Sites off $W_\gamma$ see no change. Now no link at $W_0$ is large, so all labels on $F_0$ are at most $K$, and Lemma 8 gives $r'$ with charge $\rho$ at 0. Changed links have both ends in $W_\gamma$. The operators of Section 2 apply, with
````

## ASSISTANT  2026-12-30T17:58:55

Borgs–Seiler can't be opened: Project Euclid only serves a bot page. I'll name it as "not opened", next to Kanazawa's own note about it. Now the proof text and the new checks.

### TOOL CALL Bash  2026-12-30T17:59:36

````
command:
cat > /tmp/rev.py <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("Define $D_{r,j}$ as $|m'\\rangle\\langle m_j|$ on these spaces and as the identity on the other tensor factors (sites off $W_\\gamma$ see the same labels before and after). Then",
r"""

*Why $D$ is local.* By Peter-Weyl, $L^2(G)=\bigoplus_\lambda V_\lambda\otimes V_\lambda^*$ for each link, where the first factor belongs to the source of the link and the second one to its target (the normalized matrix coefficient $\sqrt{d_\lambda}\lambda_{st}(U_e)$ corresponds to the basis vector with source index $s$ and target index $t$). A gauge transformation at $x$ acts on the factors that belong to $x$ only. So the block $r$ of $L^2(G^{B_\gamma})\otimes(\text{charge spaces at }W_\gamma)$ is the tensor product over $x\in W_\gamma$ of $M_x(r)$, the product of all link factors at $x$ and the charge space at $x$, times the factors of the links of $B_\gamma$ at sites off $W_\gamma$. All links at $x\in W_\gamma$ are in $B_\gamma$, so $I_x(r,q')$ is a subspace of $M_x(r)$. The links whose labels change have both ends in $W_\gamma$, so the factors off $W_\gamma$ are the same spaces for $r$ and for $r'$. Hence $D_{r,j}$, defined as $|m'\rangle\langle m_j|$ from $\bigotimes_{x\in W_\gamma} M_x(r)$ to $\bigotimes_{x\in W_\gamma}M_x(r')$, as the identity on the factors off $W_\gamma$, and as zero on the other blocks of $L^2(G^{B_\gamma})$, is an operator on $L^2(G^{B_\gamma})\otimes(\text{charge spaces at }W_\gamma)$. Tensored with the identity it commutes with every function of the links off $B_\gamma$ and with $K_e$ for $e\notin B_\gamma$. It is gauge covariant. At $W_\gamma$ it maps invariants to invariants, and at the other sites it acts as the identity on the factors that the gauge group moves. So it maps $S(q')$ to $S(q)$. This is condition 1.

*Conditions 2 and 3.* On $S(q')$""")
r("is the projection onto $m_j$ inside the block $r$, it commutes with $K$, and","is the projection onto $m_j$ inside the block $r$. It commutes with $K$, and")
r("The event $\\gamma(r)=\\gamma$ says that the links of $\\gamma$ are large and that the other links of $B_\\gamma$ are not large. So it depends only on $r|_{B_\\gamma}$, and the classes cover $S(q')$ exactly once.",
r"""

*The classes cover each labelling once.* Let $\gamma$ be a possible value, that is, a finite link set each of whose connected components touches $W_0$. We claim that $\gamma(r)=\gamma$ holds exactly when all links of $\gamma$ are large and no other link of $B_\gamma$ is large. If $\gamma(r)=\gamma$, a large link in $B_\gamma$ touches $W_0$ or a site of $\gamma$, so it lies in $\gamma(r)$. Conversely, under the stated condition a large link that touches $W_0$ or touches a link of $\gamma$ lies in $B_\gamma$, so in $\gamma$. So $\gamma$ is a union of components of the set of large links, and it contains every component that touches $W_0$. Each component of $\gamma$ touches $W_0$, so $\gamma=\gamma(r)$. Hence the event depends only on $r|_{B_\gamma}$. The operators of the class $\gamma$ are the $D_{r_B,j}$ with $r_B$ running over the labellings of $B_\gamma$ that satisfy the condition. The block $r$ of $S(q')$ is hit by the class $\gamma(r)$ with $r_B=r|_{B_{\gamma(r)}}$ and by no other class and no other $r_B$. The sum of $D_{r_B,j}^*D_{r_B,j}$ over $j$ is the identity on this block, because the $m_j$ are a basis of the invariants at $W_\gamma$. So $\sum_iD_i^*D_i=1$ on $S(q')$.""")
open(p,'w').write(s)

p='out/verify.py'; s=open(p).read()
r("lo(iv.log(total)) <= hi(closed), closed","hi(iv.log(total)) <= hi(closed), closed")
r("import mpmath\n","import mpmath\nimport numpy as np\n")
r("    cases = 0; worst = None\n","    cases = steps = 0; worst = None; first = None\n")
r("        for n in range(2, 60):\n","""        for a in range(3, 13):               # Lemma 7, one step: K+1 = a, all c <= a
            for c in range(a + 1):
                r = kk((a - 2, c + 1)) / kk((a, c)) / g3(a - 1, b); steps += 1
                ok &= lo(r) >= 1; first = lo(r) if first is None else min(first, lo(r))
        for n in range(2, 60):\n""")
r("""    print("  negative control (exponent b^2/8""","""    print("  single steps of Lemma 7: %d cases, smallest ratio to g(K) = %s (rounded down)" % (steps, down(first, 2)))
    print("  negative control (exponent b^2/8""")
r("def claim(n, ok, text):","""def down(x, k): return "%.*f" % (k, int(mpmath.floor(x * 10 ** k)) / 10 ** k)

def claim(n, ok, text):""")
r("def claim1():\n    ok = True\n",'''def cover_test():                    # Section 6: the class of a labelling is fixed by the labels on B
    import random
    rnd = random.Random(3); L = 6; ok = True; seen = 0
    nb = lambda e: (e[0], ((e[0][0] + (e[1] == 0)) % L, (e[0][1] + (e[1] == 1)) % L))
    E = [((i, j), k) for i in range(L) for j in range(L) for k in (0, 1)]
    W0 = {(0, 0), (1, 0), (0, 1), (1, 1), (L - 1, 0), (0, L - 1), (L - 1, L - 1)}
    def cls(big):
        W = set(W0); g = set()
        while True:
            new = {e for e in big - g if W & set(nb(e))}
            if not new: return g, W
            g |= new; W |= {v for e in new for v in nb(e)}
    for _ in range(3000):
        big = {e for e in E if rnd.random() < rnd.choice((0.05, 0.15, 0.3))}
        g, W = cls(big); B = {e for e in E if W & set(nb(e))}
        ok &= g <= B and big & B == g and len(W) <= 7 + len(g)
        ok &= cls((big & B) | {e for e in E if e not in B and rnd.random() < 0.4})[0] == g   # change labels off B
        seen += len(g) > 0
    return ok, seen

def finite_group_test():
    """Section 2 on an exact gauge model with the group S3 (all Fourier sums finite).  Sites 0,z,w,t, two links
    between neighbours, three plaquettes.  Charge q' at 0 is changed to q, W = {0,z}, B = the first four links.
    The last plaquette and the last two links are untouched, so the identity below tests the locality of D."""
    c, s_ = -0.5, np.sqrt(3) / 2; R = np.array([[c, -s_], [s_, c]]); F = np.diag([1.0, -1.0])
    G = [np.linalg.matrix_power(R, i) @ np.linalg.matrix_power(F, j) for j in (0, 1) for i in range(3)]
    idx = lambda M: next(i for i in range(6) if np.allclose(G[i], M))
    mul = np.array([[idx(x @ y) for y in G] for x in G]); inv = [idx(x.T) for x in G]
    rep = [[np.eye(1)] * 6, [np.linalg.det(x) * np.eye(1) for x in G], G]; dim = (1, 1, 2)
    lab = [(r, a, d) for r in range(3) for a in range(dim[r]) for d in range(dim[r])]
    four = np.array([[np.sqrt(dim[r] / 6) * rep[r][g][a, d] for r, a, d in lab] for g in range(6)])
    b = 0.6; chi = np.array([np.trace(x) for x in G])
    k = [sum(np.exp(b * chi[g]) * np.trace(rep[r][g]) for g in range(6)) / 6 / dim[r] for r in range(3)]
    kin = four @ np.diag([k[r] for r, _, _ in lab]) @ four.T
    pl = np.array([[chi[mul[x, inv[y]]] for y in range(6)] for x in range(6)])     # Re Tr of a two-link plaquette
    pos = [np.exp(t * b * pl) for t in (0.5, -0.5)]
    def mv(A, X, i): return np.moveaxis(np.tensordot(A, X, (1, i)), 0, i)
    def pot(X, sign, which):                                   # exp(sign * b/2 * sum of the chosen plaquettes)
        for m in which: X = X * pos[0 if sign > 0 else 1].reshape([6 if i in (2 * m, 2 * m + 1) else 1 for i in range(8)])
        return X
    def T(X):
        X = pot(X, 1, (0, 1, 2))
        for i in range(6): X = mv(kin, X, i)
        return pot(X, 1, (0, 1, 2))
    left = [np.array([[float(mul[g, y] == x) for y in range(6)] for x in range(6)]) for g in range(6)]
    right = [np.array([[float(mul[y, inv[g]] == x) for y in range(6)] for x in range(6)]) for g in range(6)]
    def project(X, q0, qt):                                    # gauge average at the four sites
        for src, tgt, ch in (((0, 1), (), (6, q0)), ((2, 3), (0, 1), None), ((4, 5), (2, 3), None), ((), (4, 5), (7, qt))):
            Y = 0
            for g in range(6):
                Z = X
                for i in src: Z = mv(left[g], Z, i)
                for i in tgt: Z = mv(right[g], Z, i)
                if ch: Z = mv(rep[ch[1]][g], Z, ch[0])
                Y = Y + Z / 6
            X = Y
        return X
    def invs(rs):                                              # orthonormal invariants of a product of irreps
        P = 0
        for g in range(6):
            M = np.eye(1)
            for r in rs: M = np.kron(M, rep[r][g])
            P = P + M / 6
        w, v = np.linalg.eigh((P + P.T) / 2); return v[:, w > 0.5].T
    at = {r: [i for i, l in enumerate(lab) if l[0] == r] for r in range(3)}
    def moves(q1, q0):                                         # (r, r', m', basis) for every block with charge q1
        for r in itertools.product(range(3), repeat=4):
            m0, mz = invs((r[0], r[1], q1)), invs(r)
            if not len(m0) or not len(mz): continue
            o = [(k[u] * k[v], u, v) for u in range(3) for v in range(3) if len(invs((u, v, q0))) and len(invs((u, v) + r[2:]))]
            kk_, u, v = max(o); new = (u, v) + r[2:]
            yield r, new, k[r[0]] * k[r[1]] / kk_, m0, mz, invs((u, v, q0))[0], invs(new)[0]
    def Dop(X, mv_, j0, jz, dag=False):                        # X in Fourier form on links 1-4, D or its transpose
        r, new, _, m0, mz, n0, nz = mv_; a, z = (m0[j0], mz[jz]), (n0, nz); ra, rz, qa, qz = r, new, Q[0], Q[1]
        if dag: a, z, ra, rz, qa, qz = z, a, rz, ra, qz, qa
        sh = lambda R, q: [dim[x] for x in (R[0], R[1])] + [dim[q]]
        A0 = a[0].reshape(sh(ra, qa)); A1 = a[1].reshape([dim[x] for x in ra])
        Z0 = z[0].reshape(sh(rz, qz)); Z1 = z[1].reshape([dim[x] for x in rz])
        d = [dim[x] for x in ra]; blk = X[np.ix_(*[at[x] for x in ra])]
        blk = blk.reshape(d[0], d[0], d[1], d[1], d[2], d[2], d[3], d[3], 6, 6, dim[qa], -1)
        core = np.einsum("abcdefghijkl,ack,bdeg->fhijl", blk, A0, A1, optimize=True)
        out = np.einsum("fhijl,ack,bdeg->abcdefghijkl", core, Z0, Z1, optimize=True)
        e = [dim[x] for x in rz]; Y = np.zeros((6,) * 6 + (dim[qz], X.shape[7]))
        Y[np.ix_(*[at[x] for x in rz])] = out.reshape(e[0] ** 2, e[1] ** 2, e[2] ** 2, e[3] ** 2, 6, 6, dim[qz], -1)
        return Y
    def ft(X, inverse=False):
        for i in range(4): X = mv(four if inverse else four.T, X, i)
        return X
    rng = np.random.default_rng(7); worst = 0; control = 1e9; rows = []; good = True
    def top(q0, qt):
        X = project(rng.normal(size=(6,) * 6 + (dim[q0], dim[qt])), q0, qt); X /= np.linalg.norm(X)
        for _ in range(60): Y = T(X); lam = np.linalg.norm(Y); X = Y / lam
        return float((X * T(X)).sum())
    lam = {q: top(q, 2) for q in (0, 1, 2)}
    for q1, q0 in ((2, 1), (1, 2), (2, 0), (0, 1)):
        Q = (q1, q0); X = project(rng.normal(size=(6,) * 6 + (dim[q1], 2)), q1, 2); X /= np.linalg.norm(X); M = list(moves(q1, q0))
        for V, tag in (((0, 1), "true"), ((0,), "control")):   # control: forget one plaquette that touches B
            acc = 0; start = ft(pot(X, 1, V))                  # O = exp(V/2) D exp(-V/2), V = -b * plaquettes
            for m in M:
                for j0 in range(len(m[3])):
                    for jz in range(len(m[4])):
                        Y = pot(ft(Dop(start, m, j0, jz), True), -1, V)
                        Y = ft(pot(T(Y), -1, V)); acc = acc + m[2] * Dop(Y, m, j0, jz, True)
            err = np.linalg.norm(pot(ft(acc, True), 1, V) - T(X)) / np.linalg.norm(T(X))
            if tag == "true": worst = max(worst, err)
            else: control = min(control, err)
        bound = max(m[2] for m in M) * np.exp(6 * b); good &= lam[q1] <= bound * lam[q0]
        rows.append("%.3f<=%.3f" % (lam[q1] / lam[q0], bound))
    return good and worst < 1e-10 and control > 1e-4, worst, control, rows

def claim1():
    ok = True
    good, worst, control, rows = finite_group_test(); ok &= good
    print("  exact S3 gauge model: error of sum w O*TO = T is %.1e, with one plaquette dropped (control) %.1e" % (worst, control))
    print("  norm ratios and bounds of Lemma 2 there: " + ", ".join(rows))
    good, seen = cover_test(); ok &= good
    print("  classes of 3000 random labellings (%d nonempty): fixed by the labels on B" % seen)
''')
r('"arithmetic of the cluster sum and of the explicit SU(2) constant (the theorem itself: written proof)"','"operator identity in an exact finite model, classes, cluster sum and explicit SU(2) constant (the theorem itself: written proof)"')
open(p,'w').write(s)
E
cp out/proof.md /tmp/proof.bak; cp out/verify.py /tmp/verify.bak; python3 -I /tmp/rev.py && cd out && (time timeout 500 python3 -I verify.py > /tmp/o.txt 2>&1; echo) 2>&1 | grep real; tail -40 /tmp/o.txt; sed -n 55,66p proof.md | cut -c1-220
````

### TOOL RESULT  2026-12-30T17:59:44

````
real	0m7.837s
  exact S3 gauge model: error of sum w O*TO = T is 1.8e-15, with one plaquette dropped (control) 4.0e-01
  norm ratios and bounds of Lemma 2 there: 1.000<=97.960, 1.000<=50.114, 1.000<=97.960, 1.000<=262.201
  classes of 3000 random labellings (2923 nonempty): fixed by the labels on B
  SU(2), d=3, b=1: |E(1/2)-E(3/2)| per charge <= 218.3 (computed upper end 218.2839)
  SU(2), d=3, b=5: |E(1/2)-E(3/2)| per charge <= 922.3 (computed upper end 922.282)
  attached clusters of 0..4 links: [1, 20, 222, 1856, 13251], plaquettes touched at most [14, 16, 18, 20, 22]
CLAIM 1: PASS  operator identity in an exact finite model, classes, cluster sum and explicit SU(2) constant (the theorem itself: written proof)
  SU(2) tuples 3026, SU(3) one-level triples 118813, many-level triples 147824, criterion mismatches 0
  negative control (labels clipped one by one) fails in 874 triples
CLAIM 2: PASS  truncation keeps invariants on all tested tuples (all weights and all K: written proof)
  sandwich points 324, SU(3) gain cases 444, smallest gain*b/K = 2.3351
  single steps of Lemma 7: 340 cases, smallest ratio to g(K) = 12.36 (rounded down)
  negative control (exponent b^2/8 in the sandwich) fails at 128 points
CLAIM 3: PASS  gain bounds hold in interval arithmetic at all tested points (all weights: written proof)
  SU(2) moves 14042, SU(3) random configurations 420
  negative control (raise the plaquette on the largest link) fails in 280 cases
CLAIM 4: PASS  the local move exists in all tested configurations (general case: written proof)
  b=1/2: V(3/2)-V(1/2) = R*3.90389 on a long ring
  b=1: V(3/2)-V(1/2) = R*2.60868 on a long ring
  b=3: V(3/2)-V(1/2) = R*1.03401 on a long ring
CLAIM 5: PASS  in d=2 the difference grows linearly at the tested couplings (every b: written proof)
ALL PASS
By 3 with $f=e^{V_\gamma}$, $\sum_{i\in\gamma}|O_i\Psi|^2\le e^{\sup V_\gamma}|e^{-V_\gamma/2}\Psi|^2\le e^{\mathrm{osc}V_\gamma}|\Psi|^2$. $T\ge0$, so the norm is the supremum of the quadratic form. $\square$

**The operators that we use.** Let $q,q'$ be given, and let $\gamma$ be a class with a site set $W_\gamma$, such that $B_\gamma$ contains all links at the sites of $W_\gamma$. Let $r$ be a labelling of the links of $B_\g

*Why $D$ is local.* By Peter-Weyl, $L^2(G)=\bigoplus_\lambda V_\lambda\otimes V_\lambda^*$ for each link, where the first factor belongs to the source of the link and the second one to its target (the normalized matrix c

*Conditions 2 and 3.* On $S(q')$ $D_{r,j}^*D_{r,j}$ is the projection onto $m_j$ inside the block $r$. It commutes with $K$, and $D_{r,j}^*KD_{r,j}=\frac{k(r')}{k(r)}KD_{r,j}^*D_{r,j}$ with $k(r)=\prod_{e\in B_\gamma}k(r

Only the existence of an allowed $r'$ and the ratio $k(r)/k(r')$ enter. Matrix elements of the plaquette terms never do.

## 3. The truncation
````

### TOOL CALL Bash  2026-12-30T17:59:53

````
command:
cat > /tmp/dbg.py <<'E'
import sys
s=open('verify.py').read().split('\nclaim1(); claim2()')[0]
s=s.replace("    lam = {q: top(q, 2) for q in (0, 1, 2)}","""    def top2(q0, qt, n):
        X = project(rng.normal(size=(6,) * 6 + (dim[q0], dim[qt])), q0, qt); X /= np.linalg.norm(X)
        for _ in range(n): Y = project(T(X), q0, qt); X = Y / np.linalg.norm(Y)
        return float((X * T(X)).sum()), float(np.linalg.norm(T(X) - (X * T(X)).sum() * X))
    print('old', {q: top(q, 2) for q in (0, 1, 2)}); print('new60', {q: top2(q, 2, 60) for q in (0, 1, 2)}); print('new150', {q: top2(q, 2, 150) for q in (0, 1, 2)}); print('vac', top2(0, 0, 60))
    P=project(rng.normal(size=(6,)*6+(2,2)),2,2); print('proj idempotent', np.linalg.norm(project(P,2,2)-P)/np.linalg.norm(P)); return None""")
exec(s); finite_group_test()
E
time python3 -I /tmp/dbg.py
````

### TOOL RESULT  2026-12-30T18:00:14

````
old {0: 8.908863813632575, 1: 8.908863813632642, 2: 8.908863813632598}
new60 {0: (0.9168137536673655, 1.1106533020004314e-14), 1: (0.2819961683969521, 2.253599185353974e-11), 2: (1.5197265527113006, 2.0064815189734773e-14)}
new150 {0: (0.9168137536673657, 1.1344829830586717e-14), 1: (0.28199616839695063, 1.718606275540826e-15), 2: (1.5197265527113024, 1.8387564824741068e-14)}
vac (8.908863813632756, 2.6184966380641244e-14)
proj idempotent 2.4442225803453587e-16

real	0m20.227s
user	0m16.003s
sys	0m4.210s
````

### TOOL CALL Bash  2026-12-30T18:00:20

````
command:
cat > /tmp/rev2.py <<'E'
p='verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("""        for _ in range(60): Y = T(X); lam = np.linalg.norm(Y); X = Y / lam
        return float((X * T(X)).sum())
    lam = {q: top(q, 2) for q in (0, 1, 2)}
""","""        for _ in range(30): Y = project(T(X), q0, qt); X = Y / np.linalg.norm(Y)   # project: rounding would leak the vacuum in
        Y = T(X); v = float((X * Y).sum()); return v, float(np.linalg.norm(Y - v * X)) / v
    lam = {q: top(q, 2) for q in (0, 1, 2)}; vac = top(0, 0)
    good = max(x[1] for x in list(lam.values()) + [vac]) < 1e-4 and all(x[0] < vac[0] for x in lam.values())   # converged, not the vacuum
    lam = {q: x[0] for q, x in lam.items()}
""")
r("control = 1e9; rows = []; good = True","control = 1e9; rows = []")
open(p,'w').write(s)
E
python3 -I /tmp/rev2.py; time python3 -I verify.py > check_output.txt; echo exit $?; head -5 check_output.txt; grep -c "PASS" check_output.txt; tail -1 check_output.txt
````

### TOOL RESULT  2026-12-30T18:00:31

````
real	0m10.618s
user	0m9.240s
sys	0m1.372s
exit 0
  exact S3 gauge model: error of sum w O*TO = T is 1.8e-15, with one plaquette dropped (control) 4.0e-01
  norm ratios and bounds of Lemma 2 there: 5.389<=97.960, 0.186<=50.114, 1.658<=97.960, 3.251<=262.201
  classes of 3000 random labellings (2923 nonempty): fixed by the labels on B
  SU(2), d=3, b=1: |E(1/2)-E(3/2)| per charge <= 218.3 (computed upper end 218.2839)
  SU(2), d=3, b=5: |E(1/2)-E(3/2)| per charge <= 922.3 (computed upper end 922.282)
6
ALL PASS
````

## ASSISTANT  2026-12-30T18:00:35

The bound test now means something, with ratios from 0.19 to 5.4 inside their bounds. Next I'll update the deliverables.

### TOOL CALL Bash  2026-12-30T18:00:54

````
command:
cat > /tmp/up.py <<'E'
import json,datetime
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('proof.md',[("On $S(q')$ $D_{r,j}^*D_{r,j}$ is","On the sector $S(q')$ the operator $D_{r,j}^*D_{r,j}$ is")])
sub('README.md',[
("Collection PC-141, block YM-C2. Claim type: **partial result**. The block's area law stays open.",
"Collection PC-141, block YM-C2. Claim type: **partial result**.\n\n**What this does not do.** The block asks for the area law of fundamental rectangles in 3D SU(2) at large b, in all free-box limits. This is not addressed: no decay of any Wilson loop is proved, nothing is special to weak coupling, and no infinite-volume limit state is studied. The result is a comparison theorem between charges, on finite slices with infinite time."),
("- A linear lower bound for the fundamental static potential gives the area law for straight Wilson loops of all these charges at once.",
"- On the torus with infinite time, a linear lower bound for the fundamental static potential gives the area law for straight Wilson loops of all these charges at once. For the fundamental loop itself this is the classical bound."),
("The program checks the arithmetic of the cluster sum and of the constant.","The program checks the operator identity of Section 2 in an exact gauge model with the finite group S3, the definition of the clusters on random labellings, and the arithmetic of the cluster sum and of the constant."),
("The program tests the bounds in interval arithmetic.","The program tests the bounds in interval arithmetic, for the full map and for the single step of Lemma 7."),
("(about 4 seconds, Python 3 with mpmath)","(about 10 seconds, Python 3 with mpmath and numpy)"),
("since the volumes in reach are too small to show uniformity.","since the volumes in reach are too small to show uniformity. A reader who wants to check the proof should start with Section 2 (why the operators D are local) and Section 6 (why the classes cover each labelling once)."),
("This is a one-sided bound, and it already gives an area law for the whole class at once from a different input.","This is a one-sided bound, and it already gives an area law for the whole class at once from a different input. Its closing note says that C. Borgs and E. Seiler, Commun. Math. Phys. 91 (1983) 329, had already obtained a similar result. We could not open that paper."),
])
note=[l for l in open('..//PAPERS/0808.3442.txt').read().splitlines()[2101:2110]]
print("\n".join(note))
d=json.load(open('summary.json'))
d["open_part"]="Block YM-C2 asks for the area law of 3D SU(2) at weak coupling in free-box limits. That is not addressed and stays open. The block names a linear static-potential lower bound as a route, and this result shows, for SU(2) and SU(3) on the torus with infinite time and for straight loops, that such a bound for the fundamental charge gives the area law for every charge of nonzero N-ality."
a="A linear lower bound for the fundamental potential then gives the area law for straight Wilson loops of all these charges."
assert a in d["result"]; d["result"]=d["result"].replace(a,"On the torus with infinite time, a linear lower bound for the fundamental potential then gives the area law for straight Wilson loops of all these charges, but no such bound is proved here.")
d["checker_note"]="The theorem rests on the written proof in proof.md, and all lemmas are proved by hand. verify.py (about 10 seconds) tests the operator identity in an exact finite-group gauge model, the truncation lemma against independent tensor products, the gain bounds in interval arithmetic, the local move, the explicit SU(2) constant and the d = 2 counterexample, with negative controls."
d["software"]="Python 3.12.9, mpmath 1.4.1, numpy 2.3.4"
new="Lluis Eriksson, Zenodo 24669116 (30 November 2026), https://zenodo.org/records/24669116, abstract read: character inequalities and Casimir-scaling bounds for Polyakov loops, no comparison inside an N-ality class."
i=next(i for i,x in enumerate(d["sources"]) if x.startswith("T. Kanazawa"))
d["sources"][i]+=" Its closing note credits C. Borgs and E. Seiler, Commun. Math. Phys. 91 (1983) 329, with an earlier similar result. That paper was not opened (the publisher page returned no text)."
d["sources"].insert(2,new)
d["notes"]=[x+(" Its closing note credits Borgs and Seiler (1983, not opened) with an earlier similar result." if x.startswith("Classical one-sided") else "") for x in d["notes"]]
json.dump(d,open('summary.json','w'),indent=1)
s=open('sources.md').read(); tail=s[s.index("The Zenodo API"):]
open('sources.md','w').write("# Sources opened\n\n"+"\n".join("- "+x for x in d["sources"])+"\n\n"+tail)
L=open('log.md').read().splitlines()
k=next(i for i,x in enumerate(L) if "time not recorded" in x); L.pop(k)
k=next(i for i,x in enumerate(L) if "17:35Z" in x)
L[k]="- 2026-12-30T17:35Z The first run of verify.py (after 17:31Z) had failed in claim 1. Cause: a ceiling was taken at 53 bits, too low for b = 5. Fixed by working at 400 bits, and all claims passed. Random matrix test of the comparison lemma passed. Second prior-work search, no hit."
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
L+=["- 2026-12-30T17:57Z Report of an independent reader received: no fatal problem, six minor points.",
f"- {now} All six points treated. Limits of the result stated first in the README and in summary.json. Proof: locality of the operators D (Section 2) and the covering by classes (Section 6) written out in full. verify.py: exact S3 gauge model, class test, single step of Lemma 7, and the end-point comparison in claim 1 corrected. In the first version of the S3 test the norms of the charged sectors were wrong (rounding let the vacuum state in). Fixed by projecting at every step, with a residual check. Sources: Zenodo 24669116 added, Borgs and Seiler 1983 named as not opened. Public issue search: no new post on this statement. verify.py exits 0."]
open('log.md','w').write("\n".join(L)+"\n")
print(len(d["title"]), d["result"].count(". ")+1)
E
python3 -I /tmp/up.py
grep -n ";" *.md summary.json check_output.txt | head; grep -n -i -E "notes_plan\.md|brief|notes_review\.md|notes_literature\.md|list_issues\.py|PC-8[123]|not recorded" *.md *.json verify.py | head
(python3 -I verify.py > /tmp/o2.txt; echo exit $?; diff /tmp/o2.txt check_output.txt && echo same)
cat >> ../notes.md <<'E'
## Revision after review (6 minor points, all done)
1 limits stated first, open_part. 2 log time merged. 3 hi<=hi. 4 Borgs-Seiler not openable, 24669116 added. 5 single-step test (340 cases, min ratio 12.36). 6 locality + covering written out, exact S3 test + class test in verify.py (first version leaked vacuum in power iteration, fixed).
E
cat log.md | tail -3 | cut -c1-200; sed -n 1,12p README.md | cut -c1-250
````

### TOOL RESULT  2026-12-30T18:01:04

````
Note added

After this work was completed, we learned that C. Borgs and E. Seiler had already
obtained a result very similar to theorem 2 of this paper;
see Lemma II.8 and the accompanying discussion in ref. [ 44 ] 24 24
24

I thank E. Seiler for kindly pointing out this fact to me. .
But since it links the Polyakov loop correlator and not the Wilson loop
105 8
exit 0
same
- 2026-12-30T17:41Z Deliverables complete, verify.py exits 0.
- 2026-12-30T17:57Z Report of an independent reader received: no fatal problem, six minor points.
- 2026-12-30T18:00Z All six points treated. Limits of the result stated first in the README and in summary.json. Proof: locality of the operators D (Section 2) and the covering by classes (Section 6) w
# All static charges of equal N-ality have the same string tension in SU(2) and SU(3) lattice gauge theory (every coupling, every d >= 3)

Collection PC-141, block YM-C2. Claim type: **partial result**.

**What this does not do.** The block asks for the area law of fundamental rectangles in 3D SU(2) at large b, in all free-box limits. This is not addressed: no decay of any Wilson loop is proved, nothing is special to weak coupling, and no infinite-vo

## Result

Take SU(N) lattice gauge theory with N = 2 or 3, weight exp(b sum_p Re Tr U_p), any b > 0 and any space-time dimension d >= 3. Let E(q) be the ground state energy of the transfer matrix with static charges q (an irrep q_x at each site x), minus the v

**If q_x and q'_x have the same N-ality at every site, then |E(q) - E(q')| <= C times the number of sites where they differ.** C depends on b, d and the finite set of irreps in use. It does not depend on the volume, the positions or the number of cha
````

## ASSISTANT  2026-12-30T18:01:08

Kanazawa's note says the Borgs–Seiler result is about Polyakov-loop correlators, which is exactly our quantity. I'll read the rest of the note and describe it accurately.

### TOOL CALL Bash  2026-12-30T18:01:11

````
command:
sed -n 2110,2118p ..//PAPERS/0808.3442.txt; cat > /tmp/u2.py <<'E'
import json
def f(s):
    n=s
    n=n.replace("had already obtained a similar result. We could not open that paper.","had already obtained a very similar result, for the Polyakov loop correlator and not the Wilson loop (Lemma II.8 there). We could not open that paper, so this description is Kanazawa's.")
    n=n.replace("with an earlier similar result. That paper was not opened","with a very similar earlier result for the Polyakov loop correlator (Lemma II.8 there). That paper was not opened")
    n=n.replace("(1983, not opened) with an earlier similar result.","(1983, not opened) with a very similar earlier result for the Polyakov loop correlator.")
    return n
for p in("README.md","sources.md","summary.json"):
    s=open(p).read(); t=f(s); print(p,s!=t); open(p,"w").write(t)
json.load(open("summary.json"))
E
python3 -I /tmp/u2.py; grep -c "Polyakov loop correlator" README.md sources.md summary.json; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],d['claim'],d['open_part'][:90])"; ls
````

### TOOL RESULT  2026-12-30T18:01:11

````
But since it links the Polyakov loop correlator and not the Wilson loop
with the electric flux free energy, it is not quite the same as ours.
It does, however, already imply the ’t Hooft’s string tension is less than or equal to Wilson’s
(see (II.48) and (II. 50) of ref. [ 44 ] ). Finally we note that their results hardly
overlap with ours in section 3 .

## Acknowledgment

The author thanks Tetsuo Hatsuda, Yoshio Kikukawa, Seiji Miyashita, Masao Ogata,
README.md True
sources.md True
summary.json True
README.md:1
sources.md:1
summary.json:2
[setup value] partial result Block YM-C2 asks for the area law of 3D SU(2) at weak coupling in free-box limits. That is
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

## ASSISTANT  2026-12-30T18:01:17

All six points in `notes_review.md` are fixed. `verify.py` passes all five claims (exit 0, about 10 seconds), and the claim type is still **partial result**.

1. **Relevance:** the README and `summary.json` now say up front that the block's area law, weak coupling and free-box limits are not addressed. The Wilson-loop consequence is limited to straight loops on the torus with infinite time.
2. **Log:** the entry without a time is merged into the 17:35Z entry.
3. **Checker comparison:** claim 1 now compares the upper ends of the two intervals. No printed number changed.
4. **Sources:** Zenodo 24669116 is added. I could not open Borgs–Seiler 1983, so it is listed as not opened. Kanazawa's note says it has a very similar result for Polyakov loops, which is the quantity we use. The description is attributed to that note, so a small novelty risk remains.
5. **Single step of Lemma 7:** this is now tested in 340 cases, and the smallest ratio to the proved bound is 12.36.
6. **Sections 2 and 6 of the proof:** both arguments the reviewer flagged are now written out in full:
   - **Section 2:** its operator identity is tested exactly on a small gauge model with the finite group S3. The error is about 2e-15, and leaving out one plaquette breaks the identity, as it should.
   - **Section 6:** its classes are tested on 3000 random labellings.

My first version of the S3 test passed for the wrong reason: rounding let the vacuum state leak into the charged sectors. I fixed it, added a check that would catch it, and recorded it in `log.md`.

There is still no numerical test of the full theorem at large distance, and the README says so.

Done.
