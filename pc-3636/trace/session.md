# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-3636. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T13:01:07 to 2026-12-25T13:49:43.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T13:01:07

[Instruction text removed. It starts the work on PC-3636 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T13:01:10

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-3636 | head -30
````

### TOOL RESULT  2026-12-25T13:01:10

````
Fri Dec 25 13:01:10 UTC 2026
.:
total 120
drwxrwxr-x   7 user user  4096 Dec 25 13:01 .
drwxrwxr-x 545 user user 24576 Dec 25 12:59 ..
-rw-rw-r--   1 user user  7457 Dec 25 07:52 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 12:58 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
drwxrwxr-x   2 user user  4096 Dec 25 07:52 out
-rw-rw-r--   1 user user  4803 Dec 25 07:52 notes_plan.md
-rw-rw-r--   1 user user  7084 Dec 25 13:01 notes_literature.md
drwxrwxr-x   2 user user 20480 Dec 25 13:00 runs
drwxrwxr-x   3 user user  4096 Dec 25 13:00 scripts

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 02:57 .
drwxrwxr-x 7 user user 4096 Dec 25 13:01 ..
-rw-rw-r-- 1 user user    2 Dec 25 12:57 accepted_results.json
-rw-rw-r-- 1 user user 2339 Dec 25 12:57 problem.json
-rw-rw-r-- 1 user user  101 Dec 25 12:57 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 12:57 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 07:52 .
drwxrwxr-x 7 user user 4096 Dec 25 13:01 ..
-rw-rw-r-- 1 user user 1852 Dec 25 13:01 log.md
-rw-rw-r-- 1 user user 1349 Dec 25 13:01 sources.md
   55   819  4803 notes_plan.md
   81  1311  7457 notes_statement.md
   67  1196  7084 notes_literature.md
  203  3326 19344 total
0 issue(s) name PC-3636
````

### TOOL CALL Bash  2026-12-25T13:01:10

````
command:
cd /WORK; head -c 14000 notes_plan.md; ls notes.md 2>/dev/null && tail -50 notes.md
````

### TOOL RESULT  2026-12-25T13:01:11

````
Exit code 2
[setup line removed]

## Main target
Theorem to prove. For generic real z the regular range-four Lax operator of the double golden chain, in the normalization of the perturbative ansatz (151) and (154) of arXiv:2405.15848, has entries A(u,z) + B(u,z) sqrt(D(u,z)). Here A and B are explicit rational functions and D is an explicit quartic in u with D(0)=1. The curve s^2 = D(u,z) has genus 1 for generic z. So the function class is elliptic: rational functions on an elliptic curve, or elliptic functions of a uniformizing parameter. The transfer matrices commute for every length L.

The probe already found the full closed form (see `notes_statement.md`). What is missing is the proof for all L and the write-up.

## What counts as settled
1. An explicit formula for all entries of L_{abc,j}(u), regular at u=0, with linear term h.
2. Agreement with the Taylor coefficients in the paper's normalization through u^10.
3. [t(u), t(v)] = 0 on the blockaded space, proved for all L.
4. The function class named and justified (genus 1 for generic z, with the exceptional z listed).

## Routes
Route A (best): intertwiner.
- Closed form from series and algebraic fitting. Done.
- Local relation R M(u,v) = M'(v,u) R on the 25-dimensional constrained double auxiliary space. Routine linear algebra. An invertible R was found numerically at one point.
- Invertible R gives [t(u),t(v)] = 0 for all L by cyclicity of the trace. Known argument.
- Extend from sample points to all generic (u,v,z). Routine but needs care: solve for R exactly over the function field Q(z,u,v)(s_u,s_v), or give an exact rank argument. This is the one real step left.

Route B: the five-site G operator of eq. (86). Solve the GLL relation for G with symbolic entries. Smaller blocks than R. Routine if route A is too bulky.

Route C: finite check of an algebraic identity. For fixed L it proves commutation at that L only. Useful as a second check, not as the proof.

## Probe
- Solved [Q2, t(u)] = 0 order by order modulo a 31-bit prime (`scripts/series2.py`). The nine-operator ansatz (154) has a unique solution at each order (rank 9 of 9).
- At order 330 for z=3, every entry satisfies a quadratic equation over Q(u).
- A first gauge gave a smooth plane quartic of genus 3. That was an effect of the gauge. The paper's normalization gives genus 1.
- D(u,z) and all A, B were reconstructed from z = 2..81 (`scripts/fitz.py`, `scripts/entries.py`, result in `runs/entries.json`).
- The discriminant of D in u vanishes at z^4-4z^2-1=0 and z^4+z^2-1=0. These are z = phi^(3/2) and z = phi^(-1/2), the two critical points reported in the paper.
- The k=2 coefficients equal eq. (155) symbolically in z, all nine (`scripts/taylor.py`).
- Fresh series at z = 5/7, -11/4, 13/9, 97/31 (not used in the fit) agree through u^40 with no mismatch (`scripts/taylor10.py`).
- Floating point: [t(u),t(v)] is about 1e-15 for z = 0.37, 0.61, 1.9, 2.7, 0.8+0.3i and L = 5, 6, 8, 9. A perturbed control gives about 1e-3 (`scripts/verify.py`).
- Not proved yet: commutation for all L. The intertwiner was tested at one numerical point only (z=1.9, u=0.03, v=-0.05).

## The bar
- arXiv:2405.15848, section 7.2: the Lax operator is known only as a series. The orders k=2..10 were computed, and only k=2 is printed (eq. 155).
- arXiv:2605.28946, section 5.3 (eq. 83): repeats the Hamiltonian and gives no Lax operator for it.
- Three web searches found no closed form.

## Open statement
arXiv:2405.15848, section 9: "While we computed the Lax operator of this model perturbatively, we were not able to compute it analytically to all orders in the spectral parameter. Identifying the function class which appears in the Lax operator would lead to a deeper understanding of the model."

## Risks
- The symbolic intertwiner may be large. Use exact arithmetic at fixed rational z first, or block structure, or route B.
- The intertwiner space has dimension 17 at the tested point, because inadmissible bl
[... 814 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:01:11

````
command:
cd /WORK; head -c 14000 notes_statement.md; echo; echo =====; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-25T13:01:11

````
# Brief: closed form of the double golden chain Lax operator

## Exact statement
- Periodic spin-1/2 chain, no two neighbouring down spins. P=(1+Z)/2 is up, N=(1-Z)/2 is down.
- Density: h_1234 = P1[(X2X3+Y2Y3)/2 + z(X2P3+P2X3) + a P2P3]P4 + P1[b X2 + (z^2-1)P2 + c N2]P3,
  with a=2z^2/(1-z^2), b=-(1+z^2)/z, c=(1-7z^4+2z^6)/(z^2(z^2-1)).
- Ansatz (151): L_{abcj}(u) = P_aj P_bj P_cj (1 + u h_abcj + sum_{k>=2} u^k O_k), where P_xy are permutations.
- Transfer matrix (152): t(u) = tr_abc[Lt_L(u) ... Lt_1(u)], with Lt = Pi_abc L and Pi_abc the open blockade projector.
- O_k is fixed by [Q2, t(u)] = 0 (eq. 153) and the nine-operator form (154).
- Success: closed form in u for generic real z, regular, linear term h, Taylor match through u^10, commuting t(u), and the function class named.

## The closed form found (from exact fitting, then tested, all-L proof still missing)
Write Lc = P_cj P_bj P_aj L (the checked operator). Entries are labelled `out<in` on the four sites (a b c j).
Sites 1 and 4 never change. s = sqrt(D(u,z)) with s(0)=1, and each entry below is A + B s.

D = (2uz^2 - z^2 + 1) (uz^6 - 3uz^4 - uz^2 + u + z^4 - z^2)
    (2u^2z^6 - 8u^2z^4 - 2u^2z^2 - uz^6 + 5uz^4 - 3uz^2 - u - z^4 + z^2) / (z^4 (z^2-1)^3)

disc_u D = 256 (z^2+1)^5 (z^4-4z^2-1) (z^4+z^2-1)^2 / (z^4 (z^2-1)^7)

Trivial entries:
- `PPPP<PPPP` = 1 + u(z^2-1+a), `PPPP<PPNP` = z u, `PPNP<PPNP` = 1, `PPNP<PNPP` = u.
- `NPPP`, `NPNP`, `NPPN` diagonal = 1. All other allowed entries are 0.

Nontrivial entries (machine copy in `runs/entries.json`, Python syntax):
- `PPNP<PPPP` (a1, P1 P2 sigma^-_3 P4)
  - A = `-(z - 1)*(z + 1)*(u*z**6 - 3*u*z**4 - u*z**2 + u + z**4 - z**2)/(2*z*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))`
  - B = `z*(z - 1)**2*(z + 1)**2/(2*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))`
- `PNPP<PPPP` (a2, P1 sigma^-_2 P3 P4)
  - A = `-(2*u*z**2 - z**2 + 1)*(u*z**6 - 3*u*z**4 - u*z**2 - u + z**4 - z**2)/(2*z*(z - 1)*(z + 1)*(z**2 + 1))`
  - B = `-z*(z - 1)*(z + 1)/(2*(z**2 + 1))`
- `PPPN<PPPN` (a3, P1 P2 P3 N4)
  - A = `-(u*z**4 - 4*u*z**2 + u + z**2 - 2)/2`
  - B = `-z**2*(z - 1)*(z + 1)/(2*(2*u*z**2 - z**2 + 1))`
- `PNPN<PPPN` (a4, P1 sigma^-_2 P3 N4)
  - A = `(-2*u**3*z**6 + 8*u**3*z**4 + 2*u**3*z**2 + u**2*z**10 - 5*u**2*z**8 + 6*u**2*z**6 - 4*u**2*z**4 + 5*u**2*z**2 + u**2 + 2*u*z**8 - 7*u*z**6 + 5*u*z**4 - u*z**2 + u + z**6 - 2*z**4 + z**2)/(2*z*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))`
  - B = `-z*(z - 1)*(z + 1)*(u*z**4 - 2*u*z**2 - u + z**2 - 1)/(2*(u**2*z**6 - 4*u**2*z**4 - u**2*z**2 - u*z**6 + 5*u*z**4 - 3*u*z**2 - u - z**4 + 2*z**2 - 1))`
- `PNPP<PPNP` (a5, P1 sigma^-_2 sigma^+_3 P4)
  - A = `(2*u*z**2 - z**2 + 1)*(u*z**6 - 3*u*z**4 - u*z**2 - u + z**4 - z**2)/(2*(z - 1)*(z + 1)*(z**2 + 1))`
  - B = `z**2*(z - 1)*(z + 1)/(2*(z**2 + 1))`
- `PPPP<PNPP` (a6, P1 sigma^+_2 P3 P4 (misprinted in the paper))
  - A = `-(2*u**2*z**8 - 8*u**2*z**6 - 2*u**2*z**4 - u*z**8 + 6*u*z**6 - 4*u*z**4 - u - z**6 + 2*z**4 - z**2)/(2*z*(z - 1)*(z + 1)*(z**2 + 1))`
  - B = `-z*(z - 1)*(z + 1)/(2*(z**2 + 1))`
- `PNPP<PNPP` (a7, P1 N2 P3 P4)
  - A = `(2*u*z**2 - z**2 + 1)*(u*z**6 - 4*u*z**4 - u*z**2 + z**4 - 2*z**2 - 1)*(u*z**6 - 3*u*z**4 - u*z**2 + u + z**4 - z**2)/(2*z**2*(z - 1)**2*(z + 1)**2*(z**2 + 1))`
  - B = `(u*z**8 - 3*u*z**6 - u*z**4 - u*z**2 + z**6 - z**4 + z**2 - 1)/(2*(z - 1)*(z + 1)*(z**2 + 1))`
- `PPPN<PNPN` (a8, P1 sigma^+_2 P3 N4)
  - A = `(u**2*z**10 - 6*u**2*z**8 + 6*u**2*z**6 + 6*u**2*z**4 + u**2*z**2 + 2*u*z**8 - 8*u*z**6 + 3*u*z**4 + 2*u*z**2 + u + z**6 - 2*z**4 + z**2)/(2*z*(z - 1)*(z + 1)*(z**2 + 1))`
  - B = `z*(z - 1)**2*(z + 1)**2*(u*z**2 + 1)/(2*(z**2 + 1)*(2*u*z**2 - z**2 + 1))`
- `PNPN<PNPN` (a9, P1 N2 P3 N4)
  - A = `(-4*u**2*z**8 + 14*u**2*z**6 - 2*u**2*z**2 + u*z**10 - 3*u*z**8 - 6*u*z**6 + 8*u*z**4 + u*z**2 - u + z**8 - z**6 - z**4 + z**2)/(2*z**2*(z - 1)**2*(z + 1)**2)`
  - B 
[... 10520 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:01:15

````
command:
cd /WORK; cat input/problem.json; cat out/log.md out/sources.md; ls scripts; ls runs | grep -v '^z' | head -40; head -c 600 runs/entries.json; /TOOLS/python3 -c "import sympy,numpy,mpmath,sys;print(sys.version,sympy.__version__,numpy.__version__,mpmath.__version__)"; python3 -c "import sympy" ; which magma sage gp Singular maple
````

### TOOL RESULT  2026-12-25T13:01:15

````
Exit code 1
{
 "id": "PC-003636",
 "no": 3636,
 "title": "Analytic Lax operator of the Rydberg-constrained double golden chain",
 "summary": "What exact formula gives the operator that generates the conserved quantities of a particular constrained spin chain related to Rydberg atoms?",
 "statement": "Restrict a periodic spin-½ chain to configurations with no two neighboring down spins. Write X, Y and Z for the Pauli matrices, P=(1+Z)/2 and N=(1−Z)/2. On a periodic chain the double golden Hamiltonian is the sum of translates of the density h₁₂₃₄(z)=P₁[(X₂X₃+Y₂Y₃)/2+z(X₂P₃+P₂X₃)+aP₂P₃]P₄+P₁[bX₂+(z²−1)P₂+cN₂]P₃, where a=2z²/(1−z²), b=−(1+z²)/z and c=(1−7z⁴+2z⁶)/(z²(z²−1)). For generic real z away from the poles of the density, find a closed expression in the spectral parameter u for its regular range-four Lax operator L_{abc,j}(u). The operator acts on three auxiliary spins a,b,c and the physical spin j. It is regular when its value at u=0 is the auxiliary permutation product, and its linear term generates h. With the blockade projection, the auxiliary trace of the ordered product of these Lax operators forms a transfer matrix t(u). In the normalization of the perturbative ansatz, the analytic expression should recover the known Taylor coefficients through u¹⁰ and supply commuting transfer matrices. What class of functions of u gives the all-orders solution?",
 "field": "mathematical_physics",
 "sub": "quantum-many-body-systems",
 "also": [
  "condensed_matter",
  "quantum_physics"
 ],
 "tags": [
  "Yang–Baxter integrability",
  "Lax operators",
  "Rydberg blockade",
  "transfer matrices"
 ],
 "type": "construction",
 "status": "open",
 "recently_solved": false,
 "year": 2024,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "venue": "SciPost Physics",
   "year": 2025,
   "url": "https://arxiv.org/abs/2405.15848",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 1,
 "importance": 1,
 "entry_point": "Generate the known series coefficients at several rational parameter values and fit matrix element ratios to rational, trigonometric or elliptic functions.",
 "importance_why": "It would complete the integrability description of a constrained spin chain relevant to Rydberg atom models."
}- Fri Dec 25 07:46:57 UTC 2026: read entry and source paper 2405.15848 sec 7.2 and 9. Lax operator known only as a series. Start series probe.
- Fri Dec 25 07:47:49 UTC 2026: 260-order series at z=3 mod p. Every Lax entry is algebraic over Q(u), degree 4. Next: genus.
- Fri Dec 25 07:49:11 UTC 2026: plane quartic in (u, entry PPNP->PPPP) at z=2,3 exact by CRT. Squarefree disc deg 11 plus infinity gives genus 3. Now gauge checks.
- Fri Dec 25 07:49:27 UTC 2026: the 9-operator ansatz (154) solved uniquely. k=2 coefficients at z=3 equal eq (155) exactly. L=5 transfer matrix ratios look rational in u. Testing L=6,7,8 and paper gauge.
- Fri Dec 25 07:50:08 UTC 2026: in the paper normalization all entries are quadratic over Q(u) (330-order series, z=3). Discriminant degree 4 suggests elliptic. Now general z.
- Fri Dec 25 07:50:29 UTC 2026: D(u,z) reconstructed from 80 z values. Quartic, squarefree for generic z, so genus 1. Degenerates exactly at the two known critical points. Now all nine entries.
- Fri Dec 25 07:51:01 UTC 2026: closed forms A+B*sqrt(D) reconstructed for all nine entries (fit only, no proof yet). Now independent tests.
- Fri Dec 25 07:52:16 UTC 2026: closed form passes all tests. Fresh series through order 40 at four unused z, k=2 equals (155) symbolically, transfer matrices commute to 1e-15 at L=5,6,8,9, invertible intertwiner at one numerical point. Commutation for all L is not proved yet. Three web searches found no earlier closed form. Decision: attempt.
- Fri Dec 25 13:01:04 UTC 2026: prior-work search. No public closed form found. Closest earlier model is the composite ABF model of arXiv:1110.0719. Numerical test: the r=5 ABF chain with alternating half-period shift has th
[... 3165 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:01:16

````
command:
cd /WORK; T="python3 -I /TOOLS/read_paper.py 2405.15848"; $T --lines 505-681; $T --lines 1410-1494
````

### TOOL RESULT  2026-12-25T13:01:16

````
505: ## 4 Constrained integrability
  506: 
  507: In this section we outline how to adapt the higher-range integrability formulation discussed in section 2 to include models with the Rydberg constraint. We first discuss the RLL formulation of integrability in this constrained setting. Then, we discuss a modified formulation of integrability based on the so-called GLL relation. This formulation makes manifest the connection between Rydberg constrained models and IRF models in statistical mechanics, which we discuss in more detail in section 5 . Finally, we will outline our approach for classifying integrable Rydberg-constrained models by range, according to the definition ( 45 ). In this section we focus on generalities, and give details for specific integrable constrained models in later sections.
  508: 
  509: ### 4.1 Constrained RLL
  510: 
  511: #### Lax operator.
  512: 
  513: Due to ( 45 ), a Rydberg-constrained model of range $r$ can be written as
  514: 
  515: $Q_{2}^{(\Pi)}=\Pi\left[\sum_{i=1}^{L}\mathcal{H}_{i,i+1,\dots,i+r-1}\right]\Pi,$
  516: 
  517: (46)
  518: 
  519: where $\mathcal{H}_{i,i+1,\dots,i+r-1}$ is a Hamiltonian density of range $r$ in the usual sense. 5 5
  520: 5
  521: 
  522: In general $\mathcal{H}_{i,i+1,\dots,i+r-1}$ can contain lower range parts. There is also a large gauge freedom in defining the density $\mathcal{H}$, due to periodicity and redundancies in the constrained Hilbert space. A possible way to define the integrability of the model ( 46 ) would be to apply the results of section 2 for the Hamiltonian density $\mathcal{H}_{12\dots r}$, modifying them slightly to account for the Rydberg constraint. In particular, we can require the existence of a Lax operator
  523: 
  524: $\mathcal{L}_{12\dots r}(u)=\mathcal{P}_{1r}\mathcal{P}_{2r}\cdots\mathcal{P}_{r-1,r}(1+u\mathcal{H}_{12\dots r}+O(u^{2})),$
  525: 
  526: (47)
  527: 
  528: such that the charges generated from the corresponding transfer matrix commute on the constrained subspace
  529: 
  530: $[Q_{i}^{(\Pi)},Q_{j}^{(\Pi)}]=0.$
  531: 
  532: (48)
  533: 
  534: The charges ( 48 ) are derived via logarithmic derivatives of the transfer matrix on the constrained subspace
  535: 
  536: $Q_{j}^{(\Pi)}=\frac{d^{j-1}}{du^{j-1}}\log t^{(\Pi)}(u)\Big|_{u=0},$
  537: 
  538: (49)
  539: 
  540: where
  541: 
  542: $t^{(\Pi)}(u)=\Pi\hskip 2.84544pt\text{tr}_{A}[\mathcal{L}_{AL}(u)\mathcal{L}_{A,L-1}(u)\cdots\mathcal{L}_{A1}(u)]\hskip 2.84544pt\Pi.$
  543: 
  544: (50)
  545: 
  546: In ( 50 ) we use the multi-index $A=(a_{1}a_{2}\cdots a_{r-1})$, which reflects the auxiliary space decomposition $V_{A}\simeq V_{a_{1}}\otimes V_{a_{2}}\otimes\cdots\otimes V_{a_{r-1}}$. The precise form of ( 47 ) ensures that the first charge $Q_{1}^{(\Pi)}$ is the momentum operator and the second charge $Q_{2}^{(\Pi)}$ coincides with ( 46 ). The higher charge $Q_{3}^{(\Pi)}$ can be constructed directly from the Hamiltonian density by applying a projection to ( 24 ):
  547: 
  548: $Q_{3}^{(\Pi)}=\Pi\left[\hskip 2.84544pt\sum_{i=1}^{L}\left([\mathcal{H}_{i,i+1,\dots,i+r-1},\mathcal{H}_{i+1,i+2\dots,i+r}+\cdots+\mathcal{H}_{i+r,i+r+1,\dots,i+2r-1}]+q_{i,i+1,\dots,i+r-1}\right)\hskip 2.84544pt\right]\Pi,$
  549: 
  550: (51)
  551: 
  552: where $q_{i,i+1,\dots,i+r-1}$ is some operator density of range $r$. Given a Lax operator ( 47 ), one would hope to prove the integrability condition ( 48 ) by establishing the commutation of transfer matrices at different values of the spectral parameter
  553: 
  554: $[t^{(\Pi)}(u),t^{(\Pi)}(v)]=0,$
  555: 
  556: (52)
  557: 
  558: which itself would follow from an RLL relation
  559: 
  560: $R_{AB}(u,v)\mathcal{L}_{Ai}(u)\mathcal{L}_{Bi}(v)=\mathcal{L}_{Bi}(v)\mathcal{L}_{Ai}(u)R_{AB}(u,v)$
  561: 
  562: (53)
  563: 
  564: for some $R$-matrix $R_{AB}(u,v)$. At this stage there is an issue, however, since $\mathcal{L}$ contains no information about the Rydberg constraint we are considering. Therefore any so
[... 12316 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:01:16

````
command:
cd /WORK; cat scripts/verify.py scripts/prior_abf.py | head -330
````

### TOOL RESULT  2026-12-25T13:01:16

````
# independent floating test of the closed form. dense numpy, no use of series code
import numpy as np,json,itertools,sys
R=json.load(open('runs/entries.json')); F={k:[eval('lambda u,z:'+s) for s in v] for k,v in R.items()}
def D(u,z): return (2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z*z-1)**3)
def Lc(u,z):
    s=np.sqrt(complex(D(u,z))); a=2*z*z/(1-z*z)
    d={k:A(u,z)+B(u,z)*s for k,(A,B) in F.items()}
    d.update({'PPPP<PPPP':1+u*(z*z-1+a),'PPPP<PPNP':z*u,'PPNP<PPNP':1,'PPNP<PNPP':u})
    for q in ('NPPP','NPNP','NPPN'): d[q+'<'+q]=1
    return d
def loc(u,z): # tensor [auxout,physout,auxin,physin] on 5-dim aux
    A3=[s for s in itertools.product('PN',repeat=3) if 'NN' not in ''.join(s)]; ai={''.join(s):n for n,s in enumerate(A3)}
    T=np.zeros((5,2,5,2),complex)
    for k,v in Lc(u,z).items():
        o,i=k.split('<'); T[ai[o[1:]],'PN'.index(o[0]),ai[i[:3]],'PN'.index(i[3])]+=v
    return T
def tm(u,z,L):
    T=loc(u,z); M=np.eye(5).reshape(5,1,5,1).astype(complex) # auxout,physout,auxin,physin
    for n in range(L):
        M=np.einsum('aibj,bkcl->akicjl' if False else 'aibj,bkcl->akicl j'.replace(' ',''),T,M); s=M.shape
        M=M.transpose(0,2,1,3,4,5).reshape(5,s[1]*s[2],5,s[4]*s[5]) if False else M.transpose(0,1,2,3,4,5).reshape(5,s[1]*s[2],5,s[4]*s[5])
    t=np.einsum('aiaj->ij',M)
    ok=[n for n in range(2**L) if not n&((n<<1|n>>(L-1))&(2**L-1))]
    return t[np.ix_(ok,ok)],np.abs(np.delete(t,ok,0)).max()
c=lambda A,B:np.abs(A@B-B@A).max()/(np.abs(A@B).max())
for z in (0.37,0.61,1.9,2.7,0.8+0.3j):
    for L in (5,6,8,9):
        u,v=0.013*abs(z),-0.021*abs(z)
        A,l=tm(u,z,L);B,_=tm(v,z,L); e=1e-4; t0,_=tm(0,z,L); H=(tm(e,z,L)[0]-tm(-e,z,L)[0])/(2*e)@np.linalg.inv(t0)
        print('z',z,'L',L,'dim',len(A),'leak %.1e [t,t] %.1e [H,t] %.1e perm %s'%(l,c(A,B),c(H,A),np.allclose(t0.sum(0),1)), 'control[t,t+rand] %.1e'%c(A,B+1e-3*np.random.rand(*B.shape)))
# RLL intertwiner nullspace
z=1.9;u,v=0.03,-0.05; X,Y=loc(u,z),loc(v,z)
M1=np.einsum('aibj,cjdk->acibdk',X,Y).reshape(25,2,25,2); M2=np.einsum('cidj,ajbk->acibdk',Y,X).reshape(25,2,25,2)
rows=[]
for i in range(2):
    for k in range(2): rows.append(np.kron(np.eye(25),M1[:,i,:,k].T)-np.kron(M2[:,i,:,k],np.eye(25)))
sv=np.linalg.svd(np.vstack(rows)); s=sv[1]; n=int((s<1e-10*s[0]).sum()); print('RLL nullity',n,'smallest sv',s[-n-2:][:6])
N=sv[2][-n:].conj(); r=np.random.randn(n) @ N if n else None
if n: print('rank of generic R in 25-dim:',np.linalg.matrix_rank(r.reshape(25,25),1e-9))
# Is the double golden Hamiltonian the elliptic ABF r=5 model with alternating half-period shift? Compare spectra.
import numpy as np, itertools
from scipy.optimize import minimize_scalar, brentq
pi=np.pi; lam=pi/5
def th(x,q):
    q=complex(q); return 2*sum((-1)**n*q**(n*(n+1))*np.sin((2*n+1)*x) for n in range(14))
def face(u,q):
    h=lambda x:th(x,q); H=lambda l:{0:{0:3,1:1},1:{0:2,1:4}}  # parity-> label->height ; label1=N
    ht={(0,0):3,(0,1):1,(1,0):2,(1,1):4}; W=np.zeros((2,2,2,2),complex) # a b c d, a,c parity 0, b,d parity 1
    for a,b,c,d in itertools.product((0,1),repeat=4):
        A,C=ht[0,a],ht[0,c];B,D=ht[1,b],ht[1,d]
        if any(abs(x-y)!=1 for x,y in((A,B),(B,C),(C,D),(D,A))): continue
        v=0
        if A!=C: v=h(lam-u)/h(lam)
        elif B==D: v=h(lam*A+(B-A)*u)/h(lam*A)
        else: v=h(u)/h(lam)*np.sqrt(h(lam*B)*h(lam*D))/h(lam*A)
        W[a,b,c,d]=v
    return W
def st(L): return [s for s in itertools.product((0,1),repeat=L) if not any(s[i]&s[i-1] for i in range(L))]
def T(u,s,q,L):
    S=st(L);Fs=[face(u,q),face(u+s,q)]; M=np.empty((len(S),)*2,complex)
    for i,x in enumerate(S):
        for j,y in enumerate(S):
            v=1
            for k in range(L):
                v*=Fs[k%2][x[k],x[(k+1)%L],y[(k+1)%L],y[k]]
                if v==0:break
            M[i,j]=v
    return M
def Hd(z,L):
    S=st(L);ix={s:i for i,s in enumerate(S)};M=np.zeros((len(
[... 1990 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:01:47

````
command:
cd /WORK; T="python3 -I /TOOLS/read_paper.py 2405.15848"; $T --lines 683-800; cat scripts/series2.py | head -60; cat scripts/taylor10.py | head -40
````

### TOOL RESULT  2026-12-25T13:01:47

````
683: ### 4.2 Constrained GLL
  684: 
  685: There is an alternative formulation of integrability for higher-range integrable models, in the special case where the checked Lax operator $\check{\mathcal{L}}(u)$ takes the form
  686: 
  687: $\check{\mathcal{L}}(u)\coloneqq\mathcal{P}_{r-1,r}\cdots\mathcal{P}_{1r}\mathcal{L}_{12\dots r}(u)=\sum_{j,k=\circ,\bullet}P_{1}^{j}\mathcal{O}^{jk}_{23\dots r-1}(u)P_{r}^{k},$
  688: 
  689: (71)
  690: 
  691: where $P^{\circ}=P$ and $P^{\bullet}=N$. In other words, the first and last operators in the checked Lax are control bits. In this formulation the $R$-matrix is replaced by the $G$-operator, which contains the same information as $R$ but acts on one less site. This formulation exposes the relation between these types of integrable models and IRF models in statistical mechanics. Since we can write the Hamiltonian of a constrained integrable model as a sum of operators of the form $P\mathcal{O}P$, the corresponding Lax matrix admits the decomposition ( 71 ) in a trivial way. Therefore this formalism can be adapted to integrable constrained models. We describe the derivation of the $G$ operator for range 3 and 4 integrable constrained models.
  692: 
  693: #### Range 3.
  694: 
  695: We begin with the projected RLL relation
  696: 
  697: $R_{AB}(u,v)\tilde{\mathcal{L}}_{Ai}(u)\tilde{\mathcal{L}}_{Bi}(v)=\tilde{\mathcal{L}}_{Bi}(v)\tilde{\mathcal{L}}_{Ai}(u)R_{AB}(u,v)$
  698: 
  699: (72)
  700: 
  701: for range 3 models. In this case the auxiliary space contains two copies of $\mathbb{C}^{2}$, so we write the multi-indices $A=(a_{1}a_{2})$ and $B=(b_{1}b_{2})$. We write everything in ‘checked’ form, i.e. we factor out permutation operators from $R_{AB}=\mathcal{P}_{AB}\check{R}_{AB}$ and $\tilde{\mathcal{L}}_{a_{1}a_{2}j}=\Pi_{a_{1}a_{2}}\mathcal{L}_{a_{1}a_{2}j}=\Pi_{a_{1}a_{2}}\mathcal{P}_{a_{1}j}\mathcal{P}_{a_{2}j}\check{\mathcal{L}}_{a_{1}a_{2}j}$. Due to the $P\mathcal{O}P$ structure, the Lax operator satisfies the relation
  702: 
  703: $[\check{\mathcal{L}}_{123}(u),\check{\mathcal{L}}_{345}(v)]=0.$
  704: 
  705: (73)
  706: 
  707: Ordering the spaces $(jAB)=(ja_{1}a_{2}b_{1}b_{2})=(12345)$ equation ( 72 ) can be rewritten
  708: 
  709: $\check{\mathcal{L}}_{345}(u)^{-1}\check{R}_{2345}(u,v)\check{\mathcal{L}}_{345}(v)\Pi_{23}\Pi_{45}=\Pi_{23}\Pi_{45}\check{\mathcal{L}}_{123}(v)\check{R}_{1234}(u,v)\check{\mathcal{L}}_{123}(u)^{-1}.$
  710: 
  711: (74)
  712: 
  713: Since the left hand side of ( 74 ) acts trivially on the first space, and the right hand side acts trivially on the fifth space, it implies that both sides of the equation are equal to
  714: 
  715: $\Pi_{23}\Pi_{45}\check{G}_{234}(u,v)\Pi_{23}\Pi_{45},$
  716: 
  717: (75)
  718: 
  719: for some range 3 operator $\check{G}_{234}(u,v)$. This implies two ways of writing the $R$ matrix in terms of the operator $\check{G}$, namely
  720: 
  721: $\displaystyle\check{R}_{2345}(u,v)\Pi_{23}\Pi_{45}=\Pi_{23}\Pi_{45}\check{\mathcal{L}}_{345}(u)\check{G}_{234}(u,v)\check{\mathcal{L}}^{-1}_{345}(v)\Pi_{23}\Pi_{45},$
  722: 
  723: (76)
  724: 
  725: $\displaystyle\Pi_{23}\Pi_{45}\check{R}_{1234}(u,v)=\Pi_{23}\Pi_{45}\check{\mathcal{L}}_{123}(v)^{-1}\check{G}_{234}(u,v)\check{\mathcal{L}}_{123}(u)\Pi_{23}\Pi_{45}.$
  726: 
  727: (77)
  728: 
  729: Relabelling the indices on the first of these equations and acting with appropriate projectors, we conclude the following GLL relation
  730: 
  731: $\check{G}_{234}(u,v)\check{\mathcal{L}}_{123}(u)\check{\mathcal{L}}_{234}(v)\Pi_{\text{open}}=\Pi_{\text{open}}\check{\mathcal{L}}_{123}(v)\check{\mathcal{L}}_{234}(u)\check{G}_{123}(u,v),$
  732: 
  733: (78)
  734: 
  735: where $\Pi_{\text{open}}\coloneqq\Pi_{12}\Pi_{23}\Pi_{34}\Pi_{45}$. The projectors in ( 78 ) imply that there are several undetermined entries in $\check{G}$. We can consistently set them to zero by defining
  736: 
  737: $\tilde{G}_{123}=\Pi_{12}\Pi_{23}\check{G}_{123}.$
  738: 
  739: (79)
  740:
[... 6882 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:01:48

````
command:
cd /WORK; T="python3 -I /TOOLS/read_paper.py 1110.0719"; $T --lines 400-500; $T --lines 1000-1104 | cut -c1-900
````

### TOOL RESULT  2026-12-25T13:01:48

````
400: &0&0\\
  401: &&&0&0\\
  402: &&&0&0\\
  403: &&&&&d^{-2}&d^{-2}&-d^{-\frac{5}{2}}\\
  404: &&&&&d^{-2}&d^{-2}&-d^{-\frac{5}{2}}\\
  405: &&&&&-d^{-\frac{5}{2}}&-d^{-\frac{5}{2}}&d^{-3}\end{pmatrix}$
  406: $\displaystyle P_{{\rm 3-body}}^{(\tau)}$
  407: $\displaystyle=\begin{pmatrix}0\\
  408: &1&0\\
  409: &0&1\\
  410: &&&1&0\\
  411: &&&0&1\\
  412: &&&&&d^{-1}&-d^{-2}&d^{-\frac{5}{2}}\\
  413: &&&&&-d^{-2}&d^{-1}&d^{-\frac{5}{2}}\\
  414: &&&&&d^{-\frac{5}{2}}&d^{-\frac{5}{2}}&2d^{-2}\end{pmatrix}\ .$
  415: 
  416: (3)
  417: 
  418: In terms of these projectors, the most general interaction we can
  419: write down takes the form
  420: 
  421: $H_{J_{2},J_{3}}=\sum_{i=1}^{L}\cos\theta P_{{\rm 2-body},i}^{(\tau)}+\sin\theta P_{{\rm 3-body},i}^{(\tau)}\ .$
  422: 
  423: (4)
  424: 
  425: In this equation, the three-body projectors act on the quadruples
  426: $(x_{i-1},x_{i},x_{i+1},x_{i+2})$, while the two-body projectors
  427: act on triples $(x_{i-1},x_{i},x_{i+1})$. Moreover, we assume periodic
  428: boundary conditions, $x_{i+L}=x_{i}$, and we introduced the couplings
  429: $J_{2}=\cos\theta$ and $J_{3}=\sin\theta$.
  430: 
  431: ### II.3 Phase diagram of the $J_{2}-J_{3}$ model
  432: 
  433: We now briefly describe the phase diagram of the $J_{2}-J_{3}$ model,
  434: as a function of the angle $\theta$. For more details, we refer to
  435: Refs. [ 3 , 24 ] . The phase diagram of this model is shown
  436: in figure 4 .
  437: 
  438: Figure 4: Phase diagram of the $J_{2}-J_{3}$ model; $J_{2}=\cos\theta$, $J_{3}=\sin\theta$.
  439: 
  440: The angle $\theta=0$ corresponds to the original, two-body golden
  441: chain model, which is critical and described by the tri-critical Ising
  442: model. For a finite range of both positive and negative angles, this
  443: behavior persists, so we have an extended range of critical behavior.
  444: At the angle given by $\tan\theta=1/\varphi$, with both the two-
  445: and three-body interactions antiferromagnetic, there is a phase transition
  446: to a gapped phase. In this gapped phase, the ground state is two-fold
  447: degenerate, with all the ground states occurring at zero momentum.
  448: It turns out that at the transition point, which is described by the
  449: $Z_{3}$ parafermion theory, a non-local symmetry, dubbed topological
  450: symmetry, is broken.
  451: 
  452: The critical phase around $\theta=0$ also gives way for a gapped
  453: phase if $\theta$ is decreased, namely around $\theta\approx-0.472\pi$.
  454: In the resulting gapped phase, both the spatial and topological symmetries
  455: are broken, giving rise to four (dimerized) ground states. This phase
  456: is the anyonic equivalent of the Majumdar-Ghosh phase in spin-1/2
  457: chains with a purely three-body interaction. The phase transition
  458: from the tri-critical Ising region to the MG-like phase is described
  459: by the tetra-critical Ising model.
  460: 
  461: The critical behavior at $\theta=\pi$, the original golden chain
  462: with ferromagnetic interactions is described in terms of the $Z_{3}$
  463: parafermions (the critical behavior of the 3-state Potts model). This
  464: point is part of an extended critical region, which extends all the
  465: way to the gapped phase in the region when both couplings are antiferromagnetic.
  466: This endpoint of that gapped phase is around $\theta\approx 0.316\pi$.
  467: 
  468: The other end point of the extended critical region containing the
  469: point $\theta=\pi$ is marked by a first order transition located
  470: at $\theta\approx 1.075\pi$ to a sliver of an incommensurate region,
  471: which quickly gives way to an extended critical region. This region
  472: has low-lying states at momenta $K=0,\pi/2,\pi,3\pi/2$, and was therefor
  473: dubbed the $Z_{4}$ phase. This phase has a transition to the MG phase
  474: around $\theta\approx 1.38\pi$.
  475: 
  476: We will close this quick walk through the phase diagram 
[... 7401 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:02:12

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > scripts/gll.py <<'E'
# GLL null space mod p. usage: gll.py
import json,itertools,random,sys
p=2**61-1
R=json.load(open('runs/entries.json'))
def ev(s,u,z):
    # expression evaluated mod p: numerator/denominator split at top-level '/('
    n,d=(s.rsplit('/(',1)[0],'('+s.rsplit('/(',1)[1]) if '/(' in s else (s.rsplit('/',1)[0],s.rsplit('/',1)[1])
    return eval(n,{'u':u,'z':z})%p*pow(eval(d,{'u':u,'z':z})%p,-1,p)%p
def D(u,z): return (2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)*pow(z**4*(z*z-1)**3,-1,p)%p
def sq(a):
    r=pow(a,(p+1)//4,p); return r if r*r%p==a%p else None
def Lc(u,z,s):
    a=2*z*z*pow(1-z*z,-1,p)
    d={k:(ev(A,u,z)+ev(B,u,z)*s)%p for k,(A,B) in R.items()}
    d.update({'PPPP<PPPP':(1+u*(z*z-1+a))%p,'PPPP<PPNP':z*u%p,'PPNP<PPNP':1,'PPNP<PNPP':u})
    for q in ('NPPP','NPNP','NPPN'): d[q+'<'+q]=1
    return {k:v for k,v in d.items() if v}
def strs(n): return [''.join(s) for s in itertools.product('PN',repeat=n) if 'NN' not in ''.join(s)]
S5=strs(5);S6=strs(6)
G=[(o,i) for i in S5 for o in S5 if o[0]==i[0] and o[4]==i[4]]; gi={g:n for n,g in enumerate(G)}
def by_in(d):
    r={}
    for k,v in d.items():
        o,i=k.split('<'); r.setdefault(i,[]).append((o,v))
    return r
def LL(A,B): # L_1234 from A times L_3456 from B, on 6-strings, matrix as dict in->{out:val}
    A,B=by_in(A),by_in(B); r={}
    for i in S6:
        w={}
        for o,v in B.get(i[2:],[]):
            m=i[:2]+o
            if 'NN' in m: raise Exception('leak')
            for o2,v2 in A.get(m[:4],[]):
                q=o2+m[4:]; w[q]=(w.get(q,0)+v*v2)%p
        r[i]=w
    return r
def system(Lu,Lv):
    X=LL(Lu,Lv);Y=LL(Lv,Lu); eq={}
    for i in S6:
        for m,v in X[i].items():       # G_{23456} X
            for o in S5:
                if (o,m[1:]) in gi and 'NN' not in m[0]+o:
                    e=eq.setdefault((m[0]+o,i),{}); k=gi[o,m[1:]]; e[k]=(e.get(k,0)+v)%p
        for o in S5:                   # Y G_{12345}
            if (o,i[:5]) in gi and 'NN' not in o+i[5]:
                for m,v in Y[o+i[5]].items():
                    e=eq.setdefault((m,i),{}); k=gi[o,i[:5]]; e[k]=(e.get(k,0)-v)%p
            # leakage terms (constraint at 1-2 or 5-6 broken) are dropped, need G to conserve controls
    return [e for e in eq.values() if any(e.values())]
def rref(rows,n):
    piv={}
    for e in rows:
        e={k:v for k,v in e.items() if v}
        while e:
            k=min(e)
            if k in piv:
                f=e[k]
                for j,w in piv[k].items():
                    x=(e.get(j,0)-f*w)%p
                    if x: e[j]=x
                    else: e.pop(j,None)
            else:
                iv=pow(e[k],-1,p); piv[k]={j:w*iv%p for j,w in e.items()}; break
    for k in sorted(piv,reverse=True):
        r=piv[k]
        for j in list(r):
            if j!=k and j in piv:
                f=r[j]
                for a,w in piv[j].items():
                    x=(r.get(a,0)-f*w)%p
                    if x: r[a]=x
                    else: r.pop(a,None)
    return piv
def solve(u,v,z,su,sv):
    pv=rref(system(Lc(u,z,su),Lc(v,z,sv)),len(G)); free=[k for k in range(len(G)) if k not in pv]
    return pv,free
if __name__=='__main__':
    for t in range(3):
        while 1:
            z,u,v=(random.randrange(2,p) for _ in range(3)); su,sv=sq(D(u,z)),sq(D(v,z))
            if su and sv: break
        pv,free=solve(u,v,z,su,sv)
        print('unknowns',len(G),'nullity',len(free),[ '<'.join(G[f]) for f in free])
    for f in free: print('<'.join(G[f]),'->',['<'.join(G[k]) for k in pv if pv[k].get(f)])
    print('zero:',['<'.join(G[k]) for k in pv if len(pv[k])==1])
E
python3 scripts/gll.py
````

### TOOL RESULT  2026-12-25T13:02:13

````
unknowns 47 nullity 1 ['NPNPN<NPNPN']
unknowns 47 nullity 1 ['NPNPN<NPNPN']
unknowns 47 nullity 1 ['NPNPN<NPNPN']
NPNPN<NPNPN -> ['PPPNP<PPPPP', 'PPPPP<PPPPP', 'PPNPP<PPPPP', 'PNPPP<PPPPP', 'PNPNP<PPPPP', 'PPPPP<PPPNP', 'PPPNP<PPPNP', 'PPNPP<PPPNP', 'PNPPP<PPPNP', 'PNPNP<PPPNP', 'PPPPN<PPPPN', 'PPNPN<PPPPN', 'PNPPN<PPPPN', 'PPPPP<PPNPP', 'PPPNP<PPNPP', 'PPNPP<PPNPP', 'PNPPP<PPNPP', 'PNPNP<PPNPP', 'PPPPN<PPNPN', 'PPNPN<PPNPN', 'PNPPN<PPNPN', 'PPPPP<PNPPP', 'PPPNP<PNPPP', 'PPNPP<PNPPP', 'PNPPP<PNPPP', 'PPPPP<PNPNP', 'PPPNP<PNPNP', 'PPNPP<PNPNP', 'PNPNP<PNPNP', 'PPPPN<PNPPN', 'PPNPN<PNPPN', 'PNPPN<PNPPN', 'NPPPP<NPPPP', 'NPPNP<NPPPP', 'NPNPP<NPPPP', 'NPPPN<NPPPN', 'NPNPN<NPPPN', 'NPPPP<NPPNP', 'NPPNP<NPPNP', 'NPNPP<NPPNP', 'NPPPP<NPNPP', 'NPPNP<NPNPP', 'NPNPP<NPNPP', 'NPPPN<NPNPN']
zero: ['PNPNP<PNPPP', 'PNPPP<PNPNP']
````

### TOOL CALL Bash  2026-12-25T13:02:27

````
command:
cd /WORK
cat > scripts/gdeg.py <<'E'
import sys,random,time
sys.path.insert(0,'scripts')
from gll import *
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def trim(a):
    while a and a[-1]==0:a.pop()
    return a
def ratrec(xs,ys):
    # minimal total degree rational function through points via EEA; returns (n,d) monic d
    M=[1];
    f=[0]
    # Newton interpolation
    c=list(ys);n=len(xs)
    for j in range(1,n):
        for i in range(n-1,j-1,-1): c[i]=(c[i]-c[i-1])*pow(xs[i]-xs[i-j],-1,p)%p
    f=[c[-1]]
    for i in range(n-2,-1,-1):
        f=pmul(f,[-xs[i]%p,1]); f[0]=(f[0]+c[i])%p
    for x in xs: M=pmul(M,[-x%p,1])
    r0,r1=M,trim(f[:]); t0,t1=[],[1]; best=(len(r1)-1,r1,t1) if r1 else (0,[],[1])
    if not r1: return [],[1]
    while r1:
        q=[];a=r0[:];iv=pow(r1[-1],-1,p);q=[0]*(len(a)-len(r1)+1)
        for k in range(len(a)-len(r1),-1,-1):
            f=a[k+len(r1)-1]*iv%p;q[k]=f
            if f:
                for i,y in enumerate(r1): a[k+i]=(a[k+i]-f*y)%p
        a=trim(a[:len(r1)-1])
        qt=pmul(q,t1); m=max(len(qt),len(t0)); t2=trim([((t0[i] if i<len(t0) else 0)-(qt[i] if i<len(qt) else 0))%p for i in range(m)])
        r0,r1,t0,t1=r1,a,t1,t2
        if r1 and len(r1)+len(t1)-2<best[0]: best=(len(r1)+len(t1)-2,r1,t1)
    iv=pow(best[2][-1],-1,p); return [x*iv%p for x in best[1]],[x*iv%p for x in best[2]]
def comps(u,v,z,norm=None):
    su,sv=sq(D(u,z)),sq(D(v,z))
    if su is None or sv is None: return None
    V={}
    for e in (1,-1):
        for f in (1,-1):
            pv,free=solve(u,v,z,e*su,f*sv); assert free==[gi['NPNPN','NPNPN']]
            V[e,f]=[1 if k in free else -pv[k].get(free[0],0)%p for k in range(len(G))]
            if norm: V[e,f]=norm(V[e,f],u,v,z,e*su,f*sv)
    i4=pow(4,-1,p);iu,iv=pow(su,-1,p),pow(sv,-1,p)
    out=[]
    for k in range(len(V[1,1])):
        a,b,c,d=V[1,1][k],V[1,-1][k],V[-1,1][k],V[-1,-1][k]
        out.append(((a+b+c+d)*i4%p,(a+b-c-d)*i4*iu%p,(a-b+c-d)*i4*iv%p,(a-b-c+d)*i4*iu*iv%p))
    return out
if __name__=='__main__':
    for var in 'uz':
        base=[random.randrange(p) for _ in range(3)]
        xs=[];ys=[];t=time.time()
        while len(xs)<(60 if var=='u' else 200):
            b=base[:]; 
            x=random.randrange(p); b[{'u':0,'v':1,'z':2}[var]]=x
            c=comps(*b)
            if c: xs.append(x);ys.append(c)
        print(var,time.time()-t)
        for k,g in enumerate(G):
            s=[]
            for j in range(4):
                n,d=ratrec(xs,[y[k][j] for y in ys]); s.append('%d/%d'%(len(n)-1,len(d)-1))
            print(var,'<'.join(g),*s)
E
time python3 scripts/gdeg.py
````

### TOOL RESULT  2026-12-25T13:04:27

````
Command did not complete within its 120s timeout and was moved to the background (ID: brsg0jod0). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-25T13:04:36

````
command:
cd /WORK
pgrep -u $USER -f 'python3 scripts/gdeg.py' | while read q; do [ "$(readlink /proc/$q/cwd)" = "$PWD" ] && kill $q; done
python3 - <<'E'
s=open('scripts/gdeg.py').read()
i=s.index("if __name__")
s=s[:i]+'''def pt(b):
    c=comps(*b); return (b,c)
def rr(a): return ratrec(*a)
if __name__=='__main__':
    from multiprocessing import Pool
    P=Pool(14)
    for var in sys.argv[1]:
        N={'u':40,'v':40,'z':150}[var]; base=[random.randrange(p) for _ in range(3)]; pts=[]
        j={'u':0,'v':1,'z':2}[var]; o=1-j if j<2 else None
        while var!='z' and sq(D(base[o],base[2])) is None: base[o]=random.randrange(p)
        while len(pts)<N*5:
            b=base[:]; b[j]=random.randrange(p); pts.append(b)
        t=time.time(); good=[]
        for b,c in P.imap_unordered(pt,pts,chunksize=2):
            if c: good.append((b[j],c))
            if len(good)>=N: break
        xs=[g[0] for g in good]; ys=[g[1] for g in good]; print(var,'points',len(xs),'%.1fs'%(time.time()-t),flush=True)
        res=P.map(rr,[(xs,[y[k][m] for y in ys]) for k in range(len(G)) for m in range(4)])
        for k,g in enumerate(G): print(var,'<'.join(g),*['%d/%d'%(len(n)-1,len(d)-1) for n,d in res[4*k:4*k+4]])
'''
open('scripts/gdeg.py','w').write(s)
E
(timeout 100 python3 scripts/gdeg.py u > runs/gdeg_u.log 2>&1 & timeout 100 python3 scripts/gdeg.py z > runs/gdeg_z.log 2>&1 & wait)
head -50 runs/gdeg_u.log; head -50 runs/gdeg_z.log
````

### TOOL RESULT  2026-12-25T13:04:38

````
u points 40 0.2s
u PPPPP<PPPPP 5/5 4/6 4/4 3/5
u PPPNP<PPPPP 6/7 5/8 5/6 4/7
u PPNPP<PPPPP 5/4 3/4 5/4 3/4
u PNPPP<PPPPP 4/4 2/4 4/4 2/4
u PNPNP<PPPPP 5/6 3/6 5/6 3/6
u PPPPN<PPPPN 4/4 3/5 4/4 3/5
u PPNPN<PPPPN 6/6 4/6 6/6 4/6
u PNPPN<PPPPN 4/4 2/4 4/4 2/4
u PPPPP<PPPNP 5/5 4/6 5/5 4/6
u PPPNP<PPPNP 6/7 5/8 6/7 5/8
u PPNPP<PPPNP 5/4 3/4 5/4 3/4
u PNPPP<PPPNP 4/4 2/4 4/4 2/4
u PNPNP<PPPNP 5/6 3/6 5/6 3/6
u PPPPP<PPNPP 5/5 3/5 4/4 2/4
u PPPNP<PPNPP 6/7 4/7 5/6 3/6
u PPNPP<PPNPP 5/4 3/4 5/4 3/4
u PNPPP<PPNPP 4/4 2/4 4/4 2/4
u PNPNP<PPNPP 5/6 3/6 5/6 3/6
u PPPPN<PPNPN 4/4 2/4 4/4 2/4
u PPNPN<PPNPN 6/6 4/6 6/6 4/6
u PNPPN<PPNPN 4/4 2/4 4/4 2/4
u PPPPP<PNPPP 6/5 5/6 5/4 4/5
u PPPNP<PNPPP 5/5 4/6 4/4 3/5
u PPNPP<PNPPP 6/4 4/4 6/4 4/4
u PNPPP<PNPPP 5/4 3/4 5/4 3/4
u PNPNP<PNPPP -1/0 -1/0 -1/0 -1/0
u PPPPN<PNPPN 5/4 4/5 5/4 4/5
u PPNPN<PNPPN 5/4 3/4 5/4 3/4
u PNPPN<PNPPN 5/4 3/4 5/4 3/4
u PPPPP<PNPNP 6/5 5/6 6/5 5/6
u PPPNP<PNPNP 5/5 4/6 5/5 4/6
u PPNPP<PNPNP 6/4 4/4 6/4 4/4
u PNPPP<PNPNP -1/0 -1/0 -1/0 -1/0
u PNPNP<PNPNP 0/0 -1/0 -1/0 -1/0
u NPPPP<NPPPP 5/6 4/7 4/5 3/6
u NPPNP<NPPPP 6/8 5/9 5/7 4/8
u NPNPP<NPPPP 4/4 2/4 4/4 2/4
u NPPPN<NPPPN 4/5 3/6 4/5 3/6
u NPNPN<NPPPN 5/6 3/6 5/6 3/6
u NPPPP<NPPNP 5/6 4/7 5/6 4/7
u NPPNP<NPPNP 6/8 5/9 6/8 5/9
u NPNPP<NPPNP 4/4 2/4 4/4 2/4
u NPPPP<NPNPP 6/6 5/7 5/5 4/6
u NPPNP<NPNPP 5/6 4/7 4/5 3/6
u NPNPP<NPNPP 5/4 3/4 5/4 3/4
u NPPPN<NPNPN 5/5 4/6 5/5 4/6
u NPNPN<NPNPN 0/0 -1/0 -1/0 -1/0
z points 150 0.5s
z PPPPP<PPPPP 42/42 38/42 34/38 34/40
z PPPNP<PPPPP 46/47 44/47 40/43 39/44
z PPNPP<PPPPP 36/33 33/32 35/34 33/34
z PNPPP<PPPPP 40/43 31/36 39/44 31/38
z PNPNP<PPPPP 46/48 36/40 44/48 36/42
z PPPPN<PPPPN 38/38 36/38 34/36 34/38
z PPNPN<PPPPN 40/39 37/38 37/38 35/38
z PNPPN<PPPPN 40/43 31/36 37/42 29/36
z PPPPP<PPPNP 42/41 41/42 41/42 41/44
z PPPNP<PPPNP 48/48 46/48 46/48 46/50
z PPNPP<PPPNP 36/32 34/32 36/34 34/34
z PNPPP<PPPNP 36/36 34/36 36/38 34/38
z PNPNP<PPPNP 42/43 39/42 41/44 39/44
z PPPPP<PPNPP 42/45 39/44 37/42 35/42
z PPPNP<PPNPP 46/50 42/48 40/46 38/46
z PPNPP<PPNPP 38/38 34/36 36/38 34/38
z PNPPP<PPNPP 44/48 34/40 42/48 34/42
z PNPNP<PPNPP 48/53 38/45 46/53 37/46
z PPPPN<PPNPN 40/41 37/40 39/42 37/42
z PPNPN<PPNPN 42/42 40/42 42/44 40/44
z PNPPN<PPNPN 36/40 34/40 36/42 34/42
z PPPPP<PNPPP 36/37 35/38 29/32 29/34
z PPPNP<PNPPP 36/38 34/38 28/32 28/34
z PPNPP<PNPPP 36/34 34/34 34/34 32/34
z PNPPP<PNPPP 38/38 30/32 36/38 28/32
z PNPNP<PNPPP -1/0 -1/0 -1/0 -1/0
z PPPPN<PNPPN 34/33 33/34 31/32 31/34
z PPNPN<PNPPN 34/32 32/32 32/32 30/32
z PNPPN<PNPPN 38/38 30/32 36/38 28/32
z PPPPP<PNPNP 38/36 38/38 36/36 36/38
z PPPNP<PNPNP 38/37 37/38 35/36 35/38
z PPNPP<PNPNP 39/34 37/34 37/34 35/34
z PNPPP<PNPNP -1/0 -1/0 -1/0 -1/0
z PNPNP<PNPNP 0/0 -1/0 -1/0 -1/0
z NPPPP<NPPPP 42/42 40/42 34/36 34/38
z NPPNP<NPPPP 50/49 48/49 42/43 41/44
z NPNPP<NPPPP 40/39 31/32 37/38 29/32
z NPPPN<NPPPN 36/36 34/36 32/34 32/36
z NPNPN<NPPPN 42/43 33/36 39/42 31/36
z NPPPP<NPPNP 44/43 43/44 41/42 41/44
z NPPNP<NPPNP 52/50 50/50 48/48 48/50
z NPNPP<NPPNP 34/32 32/32 32/32 30/32
z NPPPP<NPNPP 38/41 37/42 31/36 31/38
z NPPNP<NPNPP 40/42 38/42 32/36 32/38
z NPNPP<NPNPP 38/38 30/32 36/38 28/32
z NPPPN<NPNPN 38/37 37/38 35/36 35/38
z NPNPN<NPNPN 0/0 -1/0 -1/0 -1/0
````

### TOOL CALL Bash  2026-12-25T13:06:27

````
command:
cd /WORK
cat > notes.md <<'E'
# Notes PC-3636
- 2026-12-25 13:10 GLL (86) with 5-site G (13 states, 47 unknowns) has nullity exactly 1 at random exact points (scripts/gll.py). G normalized by NPNPN<NPNPN=1. Degrees: about 6 in u,v, 50 in z, 4 comps 1,su,sv,su*sv (runs/gdeg_*.log).
- GLL => RLL: R_{1..6}=L_{3456}(u)G_{12345}L_{3456}(v)^{-1}=L_{1234}(v)^{-1}G_{23456}L_{1234}(u), then R_{2..7}L_{1234}(u)L_{4567}(v)=L_{1234}(v)L_{4567}(u)R_{1..6}.
- ABF in Fibonacci form (no heights, any L): X(x), controls P.P: PP h(2l+x)/h2, NN h(2l-x)/h2, off h(x)/sqrt(h1h2); N.P,P.N: h(l-x)/h1; N.N: h(l+x)/h1. h=theta1, l=pi/5. YBE X2(a)X3(a+b)X2(b)=X3(b)X2(a+b)X3(a).
- Conjecture: Lc ~ X_2(s)X_3(x)X_2(x-s) up to B_3(x) . B_2(x)^-1, scalar. s half period.
E
cat > scripts/abf1.py <<'E'
import mpmath as mp, itertools
mp.mp.dps=30; pi=mp.pi; lam=pi/5
S4=[s for s in itertools.product('PN',repeat=4) if 'NN' not in ''.join(s)]; S4=[''.join(s) for s in S4]; ix={s:i for i,s in enumerate(S4)}
class ABF:
    def __init__(t,q): t.q=mp.mpc(q); t.h1=t.h(lam); t.h2=t.h(2*lam); t.r=mp.sqrt(t.h1*t.h2)
    def h(t,x): return mp.jtheta(1,x,t.q)
    def el(t,l,b,r,d,x):
        if l=='P'==r:
            if b!=d: return t.h(x)/t.r
            return t.h(2*lam+(x if b=='P' else -x))/t.h2
        if b!='P' or d!='P': return 0
        return t.h(lam+(x if l==r else -x))/t.h1
    def X(t,i,x,n=4): # acts on site i (1-based)
        S=S4 if n==4 else [w for w in map(''.join,itertools.product('PN',repeat=n)) if 'NN' not in w]
        J={s:k for k,s in enumerate(S)}
        M=mp.zeros(len(S))
        for s in S:
            for d in 'PN':
                o=s[:i-1]+d+s[i:]
                if o in J: M[J[o],J[s]]=t.el(s[i-2],s[i-1],s[i],d,x)
        return M
def show(M,tol=1e-12):
    for i,o in enumerate(S4):
        for j,k in enumerate(S4):
            if abs(M[i,j])>tol: print(o,'<',k,mp.nstr(M[i,j],10))
if __name__=='__main__':
    for q in (0.1,mp.mpc(0,0.2)):
        A=ABF(q); tau=mp.log(A.q)/(1j*pi)
        a,b=mp.mpf('.3'),mp.mpf('.45')
        print('ybe',mp.nstr(mp.norm(A.X(2,a)*A.X(3,a+b)*A.X(2,b)-A.X(3,b)*A.X(2,a+b)*A.X(3,a)),5))
        for s in (pi/2,pi*tau/2,pi*(1+tau)/2):
            f=lambda x:A.X(2,s)*A.X(3,x)*A.X(2,x-s)
            L0=f(0); H=(f(mp.mpf(10)**-10)-f(-mp.mpf(10)**-10))/(2*mp.mpf(10)**-10)/L0[0,0]
            hop=H[ix['PNPP'],ix['PPNP']]
            # flip amplitude on a site with contexts: collect Hsum elements
            def amp(l,r): # total amplitude flipping centre of window  ?? l P [.] P r ??  P->N, outer sites P
                w='PP'+l+'P'+'P'+'P'+r+'PP'; v='PP'+l+'P'+'N'+'P'+r+'PP'; t=0
                for k in range(len(w)-3):
                    i,o=w[k:k+4],v[k:k+4]
                    if i[:k and 0]==''and w[:k]==v[:k] and w[k+4:]==v[k+4:]: t+=H[ix[o],ix[i]]
                return t
            fr=[amp(*c)/hop for c in ('NN','NP','PN','PP')]
            z=-1/fr[1]; print('q',q,'hop',mp.nstr(hop,8),'z',mp.nstr(z,10),'check b',mp.nstr(fr[0],10),mp.nstr(-(1+z*z)/z,10),'NP,PN',mp.nstr(fr[1:3],8),'PP',mp.nstr(fr[3],10),mp.nstr((z*z-1)/z,10))
E
/TOOLS/python3 scripts/abf1.py
````

### TOOL RESULT  2026-12-25T13:06:27

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/scripts/abf1.py", line 1, in <module>
    import mpmath as mp, itertools
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2026-12-25T13:06:31

````
command:
cd /WORK; for p in other-env/bin/python3 python3 /usr/bin/python3 $(ls -d /WORK/*/bin/python3 ~/.venv/bin/python3 ~/miniconda3/bin/python3 ~/anaconda3/bin/python3 2>/dev/null); do echo $p; $p -c "
import sys
print(sys.version.split()[0])
for m in ('numpy','scipy','sympy','mpmath','flint'):
    try: print(m,__import__(m).__version__)
    except Exception as e: print(m,'-')" | tr '\n' ' '; done; ls other-env/lib/python3*/site-packages | grep -i -E 'sympy|mpmath|torch' | head; which -a python3 | head
````

### TOOL RESULT  2026-12-25T13:06:32

````
other-env/bin/python3
3.12.9 numpy 2.5.5 scipy 1.18.1 sympy - mpmath - flint - python3
3.12.9 numpy 2.3.4 scipy 1.16.3 sympy 1.14.0 mpmath 1.4.1 flint - /usr/bin/python3
3.10.12 numpy - scipy - sympy - mpmath - flint - /PYTHON/bin/python3
3.12.9 numpy 2.3.4 scipy 1.16.3 sympy 1.14.0 mpmath 1.4.1 flint - /TOOLS/python3
3.12.9 numpy 2.5.5 scipy 1.18.1 sympy - mpmath - flint - /PYTHON/bin/python3
/usr/bin/python3
/bin/python3
Shell cwd was reset to /WORK
````

### TOOL CALL Bash  2026-12-25T13:06:35

````
command:
cd /WORK; python3 scripts/abf1.py
````

### TOOL RESULT  2026-12-25T13:06:35

````
ybe 4.0168e-31
q 0.1 hop (-1.2703358 + 0.0j) z (-0.794857413 + 0.0j) check b (2.052944692 + 0.0j) (2.052944692 + 0.0j) NP,PN [(1.2580873 + 0.0j), (1.2580873 + 0.0j)] PP (0.463229866 + 0.0j) (0.463229866 + 0.0j)
q 0.1 hop (-0.69956659 + 0.50826488j) z (-0.2489323492 - 0.3109866626j) check b (0.7539879303 + 0.547804297j) (1.817701694 - 1.648848387j) NP,PN [(1.5687693 - 1.9598351j), (-1.3791375 + 2.0976106j)] PP (-0.5643560924 - 0.4100287021j) (1.319836996 - 2.270821713j)
q 0.1 hop (-0.92709697 + 0.67357538j) z (-0.4203425317 - 0.4577486735j) check b (0.5689423886 + 0.4133608413j) (1.50868775 - 0.7274480229j) NP,PN [(1.0883452 - 1.1851967j), (-0.79087187 + 1.4013237j)] PP (-0.2714690435 - 0.1972338051j) (0.6680026865 - 1.64294537j)
ybe 2.8855e-31
q (0.0 + 0.200000000000000011102230246252j) hop (-1.4106667 + 2.6539842e-33j) z (-0.7497172892 - 7.088170922e-27j) check b (2.083553409 + 2.946516675e-26j) (2.083553409 - 5.522527184e-27j) NP,PN [(1.3338361 - 1.2610698e-26j), (1.3338361 + 2.9465158e-26j)] PP (0.5841188306 - 1.261070706e-26j) (0.5841188306 - 1.969886903e-26j)
q (0.0 + 0.200000000000000011102230246252j) hop (-0.82206662 + 1.0034379j) z (-0.4675192284 - 0.2268602033j) check b (0.4437277881 + 0.5416267434j) (2.198816843 - 0.613238995j) NP,PN [(1.7312976 - 0.8400992j), (-1.4100962 + 0.90265196j)] PP (-0.1225263876 - 0.4790739855j) (1.263778387 - 1.066959402j)
q (0.0 + 0.200000000000000011102230246252j) hop (-1.2083587 + 0.47175246j) z (-0.1508050037 - 0.5779265814j) check b (0.6522370711 + 0.254638336j) (0.5735343345 - 1.042089407j) NP,PN [(0.42272933 - 1.620016j), (-0.26398143 + 1.9061668j)] PP (-0.4934891717 + 0.03151248376j) (0.2719243272 - 2.197942569j)
````

### TOOL CALL Bash  2026-12-25T13:07:23

````
command:
cd /WORK
cat >> notes.md <<'E'
- CONFIRMED numerically (scripts/abf1.py): Lc0(x)=X_2(s)X_3(x)X_2(x-s), s=pi/2, gives density = kappa*h(z) for all off-diagonal totals. For s=pi tau/2 etc. need exp(c x^2) gauge (modular image). z^2 looks like Hauptmodul of X_1(10): 8 exceptional values of t=z^2 (0,inf,1,-1,t^2-4t-1,t^2+t-1) = 8 cusps.
- Gauge: Lc = f B_3 Lc0 B_2^-1, B_i three-site, B(P.P) forced to ~X(-x) by NP?P block =1.
E
cat > scripts/abf2.py <<'E'
import sys; sys.path.insert(0,'scripts')
from abf1 import *
import json,random
R=json.load(open('runs/entries.json'))
def Dz(u,z): return (2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z*z-1)**3)
def paper(u,z,s):
    M=mp.zeros(len(S4)); a=2*z*z/(1-z*z)
    d={k:eval(A)+eval(B)*s for k,(A,B) in R.items()}
    d.update({'PPPP<PPPP':1+u*(z*z-1+a),'PPPP<PPNP':z*u,'PPNP<PPNP':1,'PPNP<PNPP':u})
    for q in ('NPPP','NPNP','NPPN'): d[q+'<'+q]=1
    for k,v in d.items(): o,i=k.split('<'); M[ix[o],ix[i]]=v
    return M
def zq(A,s):
    e=mp.mpf(10)**-10; f=lambda x:A.X(2,s)*A.X(3,x)*A.X(2,x-s); H=(f(e)-f(-e))/(2*e)
    hop=H[ix['PNPP'],ix['PPNP']]; np_=H[ix['NPNP'],ix['NPPP']]+H[ix['PNPP'],ix['PPPP']]*0
    return hop,H
def gauge(A,s,x,z):
    n=lambda e,x:A.h(lam+e*x)/A.h1
    M=lambda x:mp.matrix([[A.h(2*lam+x)/A.h2,A.h(x)/A.r],[A.h(x)/A.r,A.h(2*lam-x)/A.h2]])
    dg=lambda a,b:mp.matrix([[a,0],[0,b]])
    C=dg(1/n(-1,x-s),1/n(1,x-s))*M(x)**-1*dg(1/n(-1,s),1/n(1,s)); Ci=C**-1
    e=1/(n(-1,s)*n(-1,x)*n(-1,x-s))
    L0=A.X(2,s)*A.X(3,x)*A.X(2,x-s)
    def B3(Bm,bnp,bpn,bnn,pos):
        N=mp.zeros(8)
        for i in S4:
            l,b,r=i[pos-2],i[pos-1],i[pos]
            if l=='P'==r:
                for k,d in enumerate('PN'):
                    o=i[:pos-1]+d+i[pos:]
                    if o in ix: N[ix[o],ix[i]]=Bm[k,'PN'.index(b)]
            else: N[ix[i],ix[i]]={'NP':bnp,'PN':bpn,'NN':bnn}[l+r]
        return N
    T=B3(C,1,e,1,3)*L0*B3(C,1,e,1,2)**-1   # y=g=1
    al=T[ix['PPNP'],ix['PPNP']]*e; be=T[ix['PPPP'],ix['PPNP']]*e; ga=T[ix['PPNP'],ix['PNPP']]; de=T[ix['PPPP'],ix['PPPP']]
    zz=be/(ga*e); a=2*z*z/(1-z*z)
    y=(e/al)*(de-ga*(z*z-1+a)); g=y*al/e; u=ga/g
    Bm=g*dg(1,y)*C
    L=B3(Bm,1,g*e,y,3)*L0*B3(Bm,1,g*e,y,2)**-1/g
    return zz,y,g,u,L,dict(al=al,be=be,ga=ga,de=de,e=e,Bm=Bm)
if __name__=='__main__':
    z={'0.1':None}
    A=ABF(mp.mpf('0.1')); s=pi/2
    hop,H=zq(A,s); 
    x=mp.mpf('0.07')
    z0=None
    for x in (mp.mpf('0.07'),mp.mpf('0.2'),mp.mpc('.1','.3')):
        zz=gauge(A,s,x,mp.mpf('.79'))[0]; z0=z0 or zz
        zz,y,g,u,L,d=gauge(A,s,x,z0); print('x',x,'z(from ratio)',mp.nstr(zz,20),'u',mp.nstr(u,15),'y',mp.nstr(y,12),'g',mp.nstr(g,12))
        for sg in (1,-1):
            P=paper(u,z0,sg*mp.sqrt(Dz(u,z0))); E=L-P
            print('  diff',sg,mp.nstr(mp.norm(E),5), [(o+'<'+k,mp.nstr(E[i,j],4)) for i,o in enumerate(S4) for j,k in enumerate(S4) if abs(E[i,j])>1e-10][:12])
E
python3 scripts/abf2.py
````

### TOOL RESULT  2026-12-25T13:07:24

````
x 0.07 z(from ratio) (-0.68023879366573816608 + 0.0j) u (-0.0954508885242432 + 0.0j) y (0.958210582658 + 0.0j) g (-1.97046842404 + 0.0j)
  diff 1 0.20797 [('PPPP<PNPP', '(0.02409 + 0.0j)'), ('PPPN<PPPN', '(0.1698 + 0.0j)'), ('PPPN<PNPN', '(-0.01531 + 0.0j)'), ('PPNP<PPPP', '(0.01795 + 0.0j)'), ('PNPP<PPPP', '(-0.004288 + 0.0j)'), ('PNPP<PPNP', '(-0.008495 + 0.0j)'), ('PNPP<PNPP', '(0.1053 + 0.0j)'), ('PNPN<PPPN', '(0.01514 + 0.0j)'), ('PNPN<PNPN', '(-0.04322 + 0.0j)')]
  diff -1 2.1403 [('PPPP<PNPP', '(-0.251 + 0.0j)'), ('PPPN<PPPN', '(0.7796 + 0.0j)'), ('PPPN<PNPN', '(-0.33 + 0.0j)'), ('PPNP<PPPP', '(1.332 + 0.0j)'), ('PNPP<PPPP', '(-0.2794 + 0.0j)'), ('PNPP<PPNP', '(-0.1957 + 0.0j)'), ('PNPP<PNPP', '(0.8952 + 0.0j)'), ('PNPN<PPPN', '(-0.8993 + 0.0j)'), ('PNPN<PNPN', '(0.5484 + 0.0j)')]
x 0.2 z(from ratio) (-0.51816823807948689747 + 0.0j) u (-0.283646207720199 + 0.0j) y (0.970658219122 + 0.0j) g (-2.1656105321 + 0.0j)
  diff 1 0.65146 [('PPPP<PPNP', '(-0.04597 + 0.0j)'), ('PPPP<PNPP', '(0.07933 + 0.0j)'), ('PPPN<PPPN', '(0.573 + 0.0j)'), ('PPPN<PNPN', '(-0.1372 + 0.0j)'), ('PPNP<PPPP', '(0.1093 + 0.0j)'), ('PNPP<PPPP', '(-0.1041 + 0.0j)'), ('PNPP<PPNP', '(-0.04504 + 0.0j)'), ('PNPP<PNPP', '(0.1809 + 0.0j)'), ('PNPN<PPPN', '(0.06345 + 0.0j)'), ('PNPN<PNPN', '(-0.08501 + 0.0j)')]
  diff -1 12.686 [('PPPP<PPNP', '(-0.04597 + 0.0j)'), ('PPPP<PNPP', '(-0.1613 + 0.0j)'), ('PPPN<PPPN', '(1.445 + 0.0j)'), ('PPPN<PNPN', '(-0.546 + 0.0j)'), ('PPNP<PPPP', '(-12.49 + 0.0j)'), ('PNPP<PPPP', '(-0.3448 + 0.0j)'), ('PNPP<PPNP', '(-0.2088 + 0.0j)'), ('PNPP<PNPP', '(0.6577 + 0.0j)'), ('PNPN<PPPN', '(1.28 + 0.0j)'), ('PNPN<PNPN', '(0.4325 + 0.0j)')]
x (0.1 + 0.3j) z(from ratio) (-0.52937578796794785846 + 0.31363476611153439233j) u (-0.131372869123024 - 0.553559805585866j) y (0.720081605628 - 0.0409989928924j) g (-1.63368749824 - 0.252048993094j)
  diff 1 1.8846 [('PPPP<PPNP', '(0.1538 - 0.1247j)'), ('PPPP<PNPP', '(0.06839 + 0.221j)'), ('PPPN<PPPN', '(-0.07044 + 0.8809j)'), ('PPPN<PNPN', '(0.5499 - 0.6004j)'), ('PPNP<PPPP', '(-0.09472 + 0.07298j)'), ('PNPP<PPPP', '(0.4919 - 0.5275j)'), ('PNPP<PPNP', '(0.07318 - 0.2958j)'), ('PNPP<PNPP', '(1.016 + 0.4731j)'), ('PNPN<PPPN', '(-0.1115 + 0.2514j)'), ('PNPN<PNPN', '(-0.2342 - 0.03292j)')]
  diff -1 3.8276 [('PPPP<PPNP', '(0.1538 - 0.1247j)'), ('PPPP<PNPP', '(-0.5213 + 0.385j)'), ('PPPN<PPPN', '(0.6819 + 1.416j)'), ('PPPN<PNPN', '(0.09434 - 0.7676j)'), ('PPNP<PPPP', '(-0.1824 + 0.8005j)'), ('PNPP<PPPP', '(-0.09774 - 0.3636j)'), ('PNPP<PPNP', '(-0.3279 - 0.1843j)'), ('PNPP<PNPP', '(2.18 - 1.513j)'), ('PNPN<PPPN', '(-1.343 - 0.3264j)'), ('PNPN<PNPN', '(1.034 - 0.3855j)')]
````

### TOOL CALL Bash  2026-12-25T13:07:48

````
command:
cd /WORK
cat > scripts/abf3.py <<'E'
import sys; sys.path.insert(0,'scripts')
from abf2 import *
import numpy as np
from prior_abf import Hd,st
def tmat(M,L):
    N=np.array([[complex(M[i,j]) for j in range(8)] for i in range(8)]); 
    A3=[s for s in S4 if 0]; A3=[s for s in map(''.join,itertools.product('PN',repeat=3)) if 'NN' not in s]; ai={s:i for i,s in enumerate(A3)}
    T=np.zeros((5,2,5,2),complex)
    for i,o in enumerate(S4):
        for j,k in enumerate(S4): T[ai[o[1:]],'PN'.index(o[0]),ai[k[:3]],'PN'.index(k[3])]+=N[i,j]
    W=np.eye(5).reshape(5,1,5,1).astype(complex)
    for n in range(L):
        W=np.einsum('aibj,bkcl->akicjl',T,W); a,k,i,c,j,l=W.shape
        # sites ordered: new site last
        W=np.einsum('akicjl->akiclj',W).reshape(a,k*i,c,l*j)
    t=np.einsum('aiaj->ij',W); ok=[int(''.join(map(str,s)),2) for s in st(L)]
    return t[np.ix_(ok,ok)]
c=lambda A,B:np.abs(A@B-B@A).max()/np.abs(A@B).max()
if __name__=='__main__':
  A=ABF(mp.mpf('.1'))
  for s in (pi/2,mp.mpf('.8')):
    f=lambda x:A.X(2,s)*A.X(3,x)*A.X(2,x-s); g=lambda x:A.X(2,x-s)*A.X(3,x)*A.X(2,s)
    e=mp.mpf(10)**-6
    for L in (4,5,6,7):
        T0,T1,T2=[tmat(f(mp.mpf(x)),L) for x in ('.0','.07','.3')]; G1=tmat(g(mp.mpf('.07')),L)
        Hn=(tmat(f(e),L)-tmat(f(-e),L))/(2e-6)@np.linalg.inv(T0)
        z=-0.794857413; Hp=Hd(z,L); r=lambda M:M-np.trace(M)/len(M)*np.eye(len(M))
        a,b=r(Hn),r(Hp); k=np.vdot(b,a)/np.vdot(b,b)
        print('s',mp.nstr(s,4),L,'[t,t]',c(T1,T2),'[H,t]',c(Hn,T1),'[Hp,t]',c(Hp,T1),'mirror',c(G1,T2),'H-kHp',np.abs(a-k*b).max(),k)
E
python3 scripts/abf3.py
````

### TOOL RESULT  2026-12-25T13:07:49

````
s 1.571 4 [t,t] 0.0203808448442859 [H,t] 0.002124907210957568 [Hp,t] 0.000960989425884245 mirror 0.02127284093707235 H-kHp 1.1224194906844787e-09 (-1.2703358423209734+0j)
s 1.571 5 [t,t] 0.08026752552390314 [H,t] 0.010284937302635275 [Hp,t] 0.003732299920372793 mirror 0.08687060529729344 H-kHp 8.908100923576967e-10 (-1.2703358422093085+0j)
s 1.571 6 [t,t] 0.045103798299587536 [H,t] 0.006730503043385064 [Hp,t] 0.002220748903284397 mirror 0.05093894929428427 H-kHp 2.111356423029065e-09 (-1.2703358422137938+0j)
s 1.571 7 [t,t] 0.04335428302656378 [H,t] 0.007660698402976517 [Hp,t] 0.0024317989459158064 mirror 0.046704116725202326 H-kHp 1.3416583399816773e-09 (-1.27033584221469+0j)
s 0.8 4 [t,t] 0.04309952508037297 [H,t] 0.15867833551221908 [Hp,t] 0.15363712437616914 mirror 0.24651989331003504 H-kHp 3.1197533825013264 (-3.8408040008281312+0j)
s 0.8 5 [t,t] 0.12336732156878144 [H,t] 0.29041602375122494 [Hp,t] 0.2406822216681638 mirror 0.4776298733917749 H-kHp 7.370018478343807 (-3.724912919052002+0j)
s 0.8 6 [t,t] 0.07048149121464421 [H,t] 0.1419561632636232 [Hp,t] 0.11847755406979402 mirror 0.17369289599981774 H-kHp 7.013962727740298 (-4.00792647241075+0j)
s 0.8 7 [t,t] 0.05979668984493667 [H,t] 0.22393131049329584 [Hp,t] 0.10282094962267853 mirror 0.2111747318004089 H-kHp 7.048486616715311 (-3.9804849033636325+0j)
````

### TOOL CALL Bash  2026-12-25T13:08:11

````
command:
cd /WORK
sed -i "s/f=lambda x:A.X(2,s)\*A.X(3,x)\*A.X(2,x-s); g=lambda x:A.X(2,x-s)\*A.X(3,x)\*A.X(2,s)/g=lambda x:A.X(2,s)*A.X(3,x)*A.X(2,x-s); f=lambda x:A.X(2,x-s)*A.X(3,x)*A.X(2,s)/" scripts/abf3.py
python3 scripts/abf3.py
# gauge with the corrected order
python3 - <<'E'
s=open('scripts/abf2.py').read()
s=s.replace("C=dg(1/n(-1,x-s),1/n(1,x-s))*M(x)**-1*dg(1/n(-1,s),1/n(1,s))","C=dg(1/n(-1,s),1/n(1,s))*M(x)**-1*dg(1/n(-1,x-s),1/n(1,x-s))")
s=s.replace("L0=A.X(2,s)*A.X(3,x)*A.X(2,x-s)","L0=A.X(2,x-s)*A.X(3,x)*A.X(2,s)")
open('scripts/abf2.py','w').write(s)
E
python3 scripts/abf2.py
````

### TOOL RESULT  2026-12-25T13:08:12

````
s 1.571 4 [t,t] 1.3073715287241475e-16 [H,t] 1.7170426530638797e-11 [Hp,t] 5.90559322647352e-11 mirror 0.000791071906463585 H-kHp 1.1038787661732385e-09 (-1.270335842315644+0j)
s 1.571 5 [t,t] 2.9871488104156647e-16 [H,t] 1.6912961180487352e-11 [Hp,t] 1.866947051647332e-11 mirror 0.008897798841990413 H-kHp 8.956257957493108e-10 (-1.2703358422083717+0j)
s 1.571 6 [t,t] 4.833863352827162e-16 [H,t] 1.5500719377947003e-11 [Hp,t] 3.7006215692401583e-11 mirror 0.007491699305960024 H-kHp 2.112066965764825e-09 (-1.2703358422120314+0j)
s 1.571 7 [t,t] 4.453478735925242e-16 [H,t] 5.102331325227155e-11 [Hp,t] 3.7261499803191834e-11 mirror 0.0068053835503980005 H-kHp 1.307867592004186e-09 (-1.2703358422108924+0j)
s 0.8 4 [t,t] 0.08187064235864888 [H,t] 0.28176104829884147 [Hp,t] 0.04953513344751915 mirror 0.11932121290335954 H-kHp 3.119753382732657 (-3.8408040009137694+0j)
s 0.8 5 [t,t] 0.10957279253255521 [H,t] 0.5509383726600775 [Hp,t] 0.17403395541480793 mirror 0.0709101712034796 H-kHp 7.3700184783173865 (-3.724912919336509+0j)
s 0.8 6 [t,t] 0.11988069236150382 [H,t] 0.32162656743362733 [Hp,t] 0.05582619663778742 mirror 0.17349455888836973 H-kHp 7.013962728375043 (-4.00792647272764+0j)
s 0.8 7 [t,t] 0.06832456729812587 [H,t] 0.47937847764074815 [Hp,t] 0.06542936283456946 mirror 0.060388091620731735 H-kHp 7.048486619107397 (-3.9804849038004524+0j)
x 0.07 z(from ratio) (-0.79485741304908568964 + 0.0j) u (-0.0836788065160918 + 0.0j) y (1.14152225783 + 0.0j) g (-2.34890803482 + 0.0j)
  diff 1 1.5982e-30 []
  diff -1 2.2567 [('PPPP<PNPP', '(-0.1534 + 0.0j)'), ('PPPN<PPPN', '(0.7581 + 0.0j)'), ('PPPN<PNPN', '(-0.2038 + 0.0j)'), ('PPNP<PPPP', '(1.738 + 0.0j)'), ('PNPP<PPPP', '(-0.1534 + 0.0j)'), ('PNPP<PPNP', '(-0.1219 + 0.0j)'), ('PNPP<PNPP', '(0.5395 + 0.0j)'), ('PNPN<PPPN', '(-1.002 + 0.0j)'), ('PNPN<PNPN', '(0.315 + 0.0j)')]
x 0.2 z(from ratio) (-0.79485741304908568964 + 0.0j) u (-0.192953642405806 + 0.0j) y (1.53353973241 + 0.0j) g (-3.46365670559 + 0.0j)
  diff 1 6.6331e-31 []
  diff -1 4.0937 [('PPPP<PNPP', '(-0.08656 + 0.0j)'), ('PPPN<PPPN', '(0.9027 + 0.0j)'), ('PPPN<PNPN', '(-0.225 + 0.0j)'), ('PPNP<PPPP', '(-3.976 + 0.0j)'), ('PNPP<PPPP', '(-0.08656 + 0.0j)'), ('PNPP<PPNP', '(-0.06881 + 0.0j)'), ('PNPP<PNPP', '(0.1615 + 0.0j)'), ('PNPN<PPPN', '(0.09128 + 0.0j)'), ('PNPN<PNPN', '(0.1777 + 0.0j)')]
x (0.1 + 0.3j) z(from ratio) (-0.79485741304908568964 - 2.5166473164935366882e-32j) u (-0.317008557719483 - 0.197987564674719j) y (0.890136719479 + 1.00702955036j) g (-1.46647124258 - 2.54672316129j)
  diff 1 1.6053 [('PPPP<PNPP', '(0.02726 + 0.1478j)'), ('PPPN<PPPN', '(0.7717 - 0.04149j)'), ('PPPN<PNPN', '(-0.1737 + 0.03682j)'), ('PPNP<PPPP', '(-0.0003889 + 0.8192j)'), ('PNPP<PPPP', '(0.02726 + 0.1478j)'), ('PNPP<PPNP', '(0.02167 + 0.1175j)'), ('PNPP<PNPP', '(-0.4419 + 0.0829j)'), ('PNPN<PPPN', '(-0.8215 + 0.4954j)'), ('PNPN<PNPN', '(-0.05597 - 0.3035j)')]
  diff -1 1.4327e-30 []
````

### TOOL CALL Bash  2026-12-25T13:09:35

````
command:
cd /WORK
cat >> notes.md <<'E'
- 13:35 SOLVED structure. CORRECT Lc0(x)=X_2(x-s)X_3(x)X_2(s)=X_3(s)X_2(x)X_3(x-s), s=pi/2. scripts/abf2.py: gauge B gives closed form EXACTLY (1e-30), z const.
  B_i: NP:1, PN: g*e, NN: y, PP block g*diag(1,y)*C (see abf2.gauge). Lc = (1/g) B_3 Lc0 B_2^-1.
- PROOF of GLL for Lc0: G_{12345}=K_{234}(d), d=y-x, K_{234}(d)=X_3(d+s)X_2(d)X_4(d)X_3(d-s).
  YBE: K_345 X_2(x-s)X_3(x)X_4(y-s)X_5(y)=X_2(y-s)X_3(y)X_4(x-s)X_5(x)K_234. And X_2(s)X_4(s)K=Kt X_2(s)X_4(s), Kt=K with s->-s, =K since X(x+pi)=-X(x).
- PLAN for exact proof of closed form = gauge(ABF): work in function field Q(z)(u)[s], s^2=D, origin (0,1), P of order 10, theta quotients = functions with given divisor (Miller), normalized.
E
cat > scripts/tors.py <<'E'
import sys; sys.path.insert(0,'scripts')
from abf2 import *
s=pi/2
def K(A,d,p=3): return A.X(3,d+s,6)*A.X(2,d,6)*A.X(4,d,6)*A.X(3,d-s,6)
A=ABF(mp.mpf('.1'))
def L1(x): return A.X(2,x-s,6)*A.X(3,x,6)*A.X(2,s,6)
def L3(x): return A.X(4,x-s,6)*A.X(5,x,6)*A.X(4,s,6)
def K2(d): return A.X(4,d+s,6)*A.X(3,d,6)*A.X(5,d,6)*A.X(4,d-s,6)
x,y=mp.mpf('.13'),mp.mpf('.41'); d=y-x
E=K2(d)*L1(x)*L3(y)-L1(y)*L3(x)*K(A,d); print('GLL',mp.nstr(mp.norm(E),5),mp.nstr(mp.norm(L1(y)*L3(x)*K(A,d)),5))
for q in (0.1,0.03):
    A=ABF(mp.mpf(q)); z=gauge(A,s,mp.mpf('.07'),mp.mpf('.79'))[0]; print('q',q,'z',mp.nstr(z,15))
    for k in range(10):
        try:
            zz,y_,g,u,L,dd=gauge(A,s,k*pi/10+mp.mpf(10)**-14,z); P=[mp.norm(L-paper(u,z,sg*mp.sqrt(Dz(u,z)))) for sg in (1,-1)]
            print(k,'u',mp.nstr(u.real,12),'s',mp.nstr((mp.sqrt(Dz(u,z))*(1 if P[0]<P[1] else -1)).real,12),'y',mp.nstr(y_.real,8),'g',mp.nstr(g.real,8),mp.nstr(min(P),3))
        except ZeroDivisionError: print(k,'zde')
E
python3 scripts/tors.py
````

### TOOL RESULT  2026-12-25T13:09:36

````
GLL 37.553 43.933
q 0.1 z (-0.794857413049086 + 0.0j)
0 u -1.27033584202e-14 s 1.0 y 1.0 g -1.9423245 6.69e-31
1 u -0.246086979585 s 0.268384832826 y 1.9594612 g -4.7696353 3.55e-30
2 u -0.291391800829 s -4.10724999085e-10 y 3.3562898 g -10.550329 1.49e+13
3 u -0.246086979585 s -0.268384832826 y 6.5765196 g 2.2689172e+14 8.23e-30
4 u 1.27033584202e-14 s -1.0 y -2.6781366 g 3.1434498 5.6e-31
5 u -1.27033584202e-14 s 1.0 y -1.0 g 1.9423245 4.39e-31
6 u -0.246086979585 s 0.268384832826 y -1.9594612 g 4.7696353 2.1e-30
7 u -0.291391800829 s 0.0 y -3.3562898 g 10.550329 1.49e+13
8 u -0.246086979585 s -0.268384832826 y -6.5765196 g -2.2689172e+14 1.05e-17
9 u 1.27033584202e-14 s -1.0 y 2.6781366 g -3.1434498 1.51e-30
q 0.03 z (-0.786941756880808 + 0.0j)
0 u -1.29706088469e-14 s 1.0 y 1.0 g -1.8986506 5.97e-31
1 u -0.258234789471 s 0.283623359422 y 1.9299268 g -4.5349058 1.71e-30
2 u -0.307392708904 s 0.0 y 3.2466302 g -9.97393 1.51e+13
3 u -0.258234789471 s -0.283623359422 y 6.2657589 g 2.1564822e+14 3.45e-30
4 u 1.29706088469e-14 s -1.0 y -2.6233151 g 3.0720868 5.66e-31
5 u -1.29706088469e-14 s 1.0 y -1.0 g 1.8986506 7.66e-31
6 u -0.258234789471 s 0.283623359422 y -1.9299268 g 4.5349058 1.48e-30
7 u -0.307392708904 s 0.0 y -3.2466302 g 9.97393 1.51e+13
8 u -0.258234789471 s -0.283623359422 y -6.2657589 g -2.1564822e+14 1.51e-17
9 u 1.29706088469e-14 s -1.0 y 2.6233151 g -3.0720868 7.81e-31
````

### TOOL CALL Bash  2026-12-25T13:09:49

````
command:
cd /WORK
sed -i "s/^x,y=.*/x,y=mp.mpf('.13'),mp.mpf('.41'); d=x-y/" scripts/tors.py; python3 scripts/tors.py | head -1
cat >> notes.md <<'E'
- CORRECTION: d=x-y. G_{12345}(x,y)=K_{234}(x-y), K(d)=X_3(d-s)X_2(d)X_4(d)X_3(d+s) (param = left gap rapidity - right). GLL checked numerically (scripts/tors.py).
- On s^2=D: x->(u,s) has periods pi/2 and pi*tau. O:x=0 ->(0,1). x=pi/10 is a 5-torsion point, x=pi/5 has s=0 (u=(z^2-1)/(2z^2)?), x=2pi/5 ->(0,-1).
E
python3 - <<'E'
z=-0.794857413049086
print((z*z-1)/(2*z*z), -(z**4-z*z)/(z**6-3*z**4-z*z+1))
E
````

### TOOL RESULT  2026-12-25T13:09:49

````
GLL 1.2859e-29 18.346
-0.2913918008289512 -0.40309248397149194
````

### TOOL CALL Bash  2026-12-25T13:11:47

````
command:
cd /WORK
cat >> notes.md <<'E'
- Exact dictionary (14:00): Tate curve Y^2+(1-c)XY-bY=X^3-bX^2, P=(0,0) order 10, param d. H_k=h(x-k pi/10)=a b^k c^(k^2) h_k with elliptic net: h_0=h_1=1, h_{j+1}h_{j-1}=-h_j^2 x(Q-jP); c_k=h(k pi/10)=a0 c^(k^2) W_k, W_1=1,W_2=b,W_{j+1}W_{j-1}=-W_j^2 x(jP). h_{k+10}=h_k A B^k, c^20=1/B, b^10=-B^5/A.
  n-=-H_2/c_2,n+=H_-2/c_2,p=H_-4/c_4,m=-H_4/c_4,o=H_0/r, r^2=c2c4; X(x-s): n-=H_-3/c2,n+=H_3/c2,p=H_1/c4,m=H_-1/c4,o=H_5/r; X(s): n-=-c3/c2,n+=c3/c2,p=c1/c4,m=-c1/c4,o=c5/r
E
cat > scripts/net.py <<'E'
# mod p prototype: ABF Lax in algebraic form on Tate curve with 10-torsion point
import random,sys,json,itertools
sys.path.insert(0,'scripts')
from gll import p,sq,D,Lc
iv=lambda a:pow(a%p,-1,p)
def bc(d):
    q=(d-(d-1)**2)%p; c=(2*d**3-3*d*d+d)*iv(q)%p; return c*d*d*iv(q)%p,c
def add(P,Q,b,c):
    if P is None: return Q
    if Q is None: return P
    a1,a2,a3=1-c,-b,-b
    x1,y1=P;x2,y2=Q
    if (x1-x2)%p==0:
        if (y1+y2+a1*x2+a3)%p==0: return None
        l=(3*x1*x1+2*a2*x1-a1*y1)*iv(2*y1+a1*x1+a3)
    else: l=(y2-y1)*iv(x2-x1)
    x=(l*l+a1*l-a2-x1-x2)%p; y=(l*(x1-x)-y1-a1*x-a3)%p; return x,y
def neg(P,b,c): return None if P is None else (P[0],(-P[1]-(1-c)*P[0]+b)%p)
def net(d,Q):
    b,c=bc(d); O=(0,0); mP=neg(O,b,c)
    m=[None]
    for i in range(12): m.append(add(m[-1],O,b,c))
    assert m[10] is None and m[5] is not None and m[2] is not None
    W={0:0,1:1,2:b}
    for j in range(2,9): W[j+1]=-W[j]**2*m[j][0]*iv(W[j-1])%p
    W[11]=None
    h={0:1,1:1}; R=add(Q,mP,b,c)
    for j in range(1,13): h[j+1]=-h[j]**2*R[0]*iv(h[j-1])%p; R=add(R,mP,b,c)
    R=Q
    for j in range(0,-13,-1): h[j-1]=-h[j]**2*R[0]*iv(h[j+1])%p; R=add(R,O,b,c)
    A=h[10]; B=h[11]*iv(h[1]*A)%p
    for k in range(-12,3): assert (h[k+10]-h[k]*A*pow(B,k,p))%p==0,k
    for k in range(1,10): assert (pow(B,k-5,p)*W[10-k]-W[k])%p==0,('W',k)
    return h,W,A,B
class G: # graded element v * b^i c^j r^l (r^2=c2 c4 in terms of net)
    ctx=None
    def __init__(s,v,i=0,j=0): 
        A,B=G.ctx
        while i>=10: i-=10; v=v*-pow(B,5,p)*iv(A)
        while i<0: i+=10; v=v*-A*iv(pow(B,5,p))
        while j>=20: j-=20; v=v*iv(B)
        while j<0: j+=20; v=v*B
        s.v=v%p;s.i=i;s.j=j
        if s.v==0: s.i=s.j=0
    def __mul__(s,o): 
        if not isinstance(o,G): o=G(o)
        return G(s.v*o.v,s.i+o.i,s.j+o.j)
    __rmul__=__mul__
    def inv(s): return G(iv(s.v),-s.i,-s.j)
    def __truediv__(s,o): return s*(o if isinstance(o,G) else G(o)).inv()
    def __add__(s,o):
        if not isinstance(o,G): o=G(o)
        if s.v==0: return o
        if o.v==0: return s
        assert (s.i,s.j)==(o.i,o.j),('grade',s.i,s.j,o.i,o.j)
        return G(s.v+o.v,s.i,s.j)
    __radd__=__add__
    def __neg__(s): return G(-s.v,s.i,s.j)
    def __sub__(s,o): return s+(-(o if isinstance(o,G) else G(o)))
    def __repr__(s): return 'G(%d,b%d,c%d)'%(s.v,s.i,s.j)
if __name__=='__main__':
    d=random.randrange(p); b,c=bc(d)
    while 1:
        X=random.randrange(p); a1,a3=1-c,-b; f=(a1*X+a3)**2+4*(X**3-b*X*X); r=sq(f%p)
        if r: break
    Q=(X,(-(a1*X+a3)+r)*iv(2)%p); h,W,A,B=net(d,Q); print('net ok; B',B, 'B/(W2W4) square?',sq(B*iv(W[2]*W[4])%p))
E
python3 scripts/net.py
````

### TOOL RESULT  2026-12-25T13:11:47

````
net ok; B 1996320798788961972 B/(W2W4) square? None
````

### TOOL CALL Bash  2026-12-25T13:12:10

````
command:
cd /WORK
cat > scripts/net2.py <<'E'
import sys; sys.path.insert(0,'scripts')
from net import *
S4=[s for s in map(''.join,itertools.product('PN',repeat=4)) if 'NN' not in s]
def faces(h,W):
    H=lambda k:G(h[k],k,k*k)
    c=lambda k:G(W[k],0,k*k)
    r2=c(2)*c(4)
    Xx=dict(nm=-H(2)/c(2),np=H(-2)/c(2),M=[[H(-4)/c(4),H(0)/r2],[H(0),-H(4)/c(4)]])
    Xs=dict(nm=-H(-3)/c(2),np=H(3)/c(2),M=[[H(1)/c(4),H(5)/r2],[H(5),H(-1)/c(4)]])
    # X(x-s): p=-hbar(2l+x)/h2 ; H_1=h(x-pi/10)=h(x+2l-s)
    # n-(x-s)=h(l+s-x)/h1=-h(x-7pi/10)/h1=h(x+3pi/10)/h1
    Xs['nm']=H(-3)/c(2)
    X0=dict(nm=-c(3)/c(2),np=c(3)/c(2),M=[[c(1)/c(4),c(5)/r2],[c(5),-c(1)/c(4)]])
    return Xx,Xs,X0
def app(face,i,vec): # vec: dict string->G ; act on site i
    o={}
    for s,v in vec.items():
        l,b,r=s[i-2],s[i-1],s[i]
        if l=='P'==r:
            for k,d in enumerate('PN'):
                t=s[:i-1]+d+s[i:]; w=face['M'][k]['PN'.index(b)]
                if isinstance(w,int) and w==0: continue
                o[t]=o[t]+w*v if t in o else w*v
        else:
            w=face['pn'] if (l=='P' and 'pn' in face) else face['nm']
            if l==r: w=face['np']
            o[s]=w*v
    return o
def minv(M):
    dt=M[0][0]*M[1][1]-M[0][1]*M[1][0]; return [[M[1][1]/dt,-M[0][1]/dt],[-M[1][0]/dt,M[0][0]/dt]]
def lax(h,W):
    Xx,Xs,X0=faces(h,W); one=G(1); Z=G(0)
    Mi=minv(Xx['M'])
    C=[[Mi[a][b]/((X0['nm'],X0['np'])[a]*(Xs['nm'],Xs['np'])[b]) for b in range(2)] for a in range(2)]
    e=one/(X0['nm']*Xx['nm']*Xs['nm'])
    def full(Bm,bpn,bnn,g):
        B={'M':Bm,'nm':one,'pn':bpn,'np':bnn}; Bi={'M':minv(Bm),'nm':one,'pn':one/bpn,'np':one/bnn}
        return {s:{k:v/g for k,v in app(B,3,app(Xs,2,app(Xx,3,app(X0,2,app(Bi,2,{s:one}))))).items()} for s in S4}
    T=full(C,e,one,one)
    al=T['PPNP']['PPNP']*e; be=T['PPNP']['PPPP']*e; ga=T['PNPP']['PPNP']; de=T['PPPP']['PPPP']
    return al,be,ga,de,e,C,full
def rest(al,be,ga,de,e,C,full,r2):
    nu=be/(ga*e); t=nu*nu*r2; a=2*t/(1-t)
    y=(e/al)*(de-ga*(t-1+a)); g=y*al/e; u=ga/g
    Bm=[[g*C[0][0],g*C[0][1]],[g*y*C[1][0],g*y*C[1][1]]]
    return nu,t,y,g,u,full(Bm,g*e,y,g)
def rpt(b,c):
    a1,a3=1-c,-b
    while 1:
        X=random.randrange(p); r=sq(((a1*X+a3)**2+4*(X**3-b*X*X))%p)
        if r: return (X,(-(a1*X+a3)+r)*iv(2)%p)
if __name__=='__main__':
    d=random.randrange(p); b,c=bc(d)
    for tr in range(2):
        Q=rpt(b,c); h,W,A,B=net(d,Q); G.ctx=(A,B); r2=G(W[2],0,4)*G(W[4],0,16)
        q=lax(h,W); 
        nu,t,y,g,u,L=rest(*q,r2); print('nu',nu,'t',t,'u',u,'y',y.i,y.j,'g',g.i,g.j)
    # compare to paper: L[in][out]; N<P amplitudes: paper*z = L*nu ... need z=sqrt t
    z=sq(t.v)
    if z:
        for sg in (1,-1):
            s=sq(D(u.v,z)); 
            if s is None: print('D nonsquare'); break
            P=Lc(u.v,z,sg*s%p); bad=[]
            for i in S4:
                for o in S4:
                    if o[0]!=i[0] or o[3]!=i[3]: continue
                    v=L[i].get(o,G(0)); dn=o.count('N')-i.count('N')
                    assert v.v==0 or (v.i,v.j)==(0,0)
                    lhs=v.v*pow(nu.v,dn,p)%p; rhs=P.get(o+'<'+i,0)*pow(z,dn,p)%p
                    if lhs!=rhs: bad.append(o+'<'+i)
            print('sign',sg,'bad',bad)
    else: print('t nonsquare, rerun')
E
for i in 1 2 3; do python3 scripts/net2.py; done
````

### TOOL RESULT  2026-12-25T13:12:10

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/scripts/net2.py", line 57, in <module>
    nu,t,y,g,u,L=rest(*q,r2); print('nu',nu,'t',t,'u',u,'y',y.i,y.j,'g',g.i,g.j)
                 ^^^^^^^^^^^
  File "/WORK/scripts/net2.py", line 43, in rest
    nu=be/(ga*e); t=nu*nu*r2; a=2*t/(1-t)
                                     ~^~
TypeError: unsupported operand type(s) for -: 'int' and 'G'
Traceback (most recent call last):
  File "/WORK/scripts/net2.py", line 57, in <module>
    nu,t,y,g,u,L=rest(*q,r2); print('nu',nu,'t',t,'u',u,'y',y.i,y.j,'g',g.i,g.j)
                 ^^^^^^^^^^^
  File "/WORK/scripts/net2.py", line 43, in rest
    nu=be/(ga*e); t=nu*nu*r2; a=2*t/(1-t)
                                     ~^~
TypeError: unsupported operand type(s) for -: 'int' and 'G'
Traceback (most recent call last):
  File "/WORK/scripts/net2.py", line 57, in <module>
    nu,t,y,g,u,L=rest(*q,r2); print('nu',nu,'t',t,'u',u,'y',y.i,y.j,'g',g.i,g.j)
                 ^^^^^^^^^^^
  File "/WORK/scripts/net2.py", line 43, in rest
    nu=be/(ga*e); t=nu*nu*r2; a=2*t/(1-t)
                                     ~^~
TypeError: unsupported operand type(s) for -: 'int' and 'G'
````

### TOOL CALL Bash  2026-12-25T13:12:13

````
command:
cd /WORK
sed -i 's/^    def __repr__(s)/    def __rsub__(s,o): return (-s)+o\n    def __repr__(s)/' scripts/net.py
for i in 1 2 3 4; do python3 scripts/net2.py; done
````

### TOOL RESULT  2026-12-25T13:12:14

````
nu G(1064397505172813998,b0,c0) t G(1118423398179116230,b0,c0) u G(702758768382968507,b0,c0) y 4 0 g 7 10
nu G(1064397505172813998,b0,c0) t G(1118423398179116230,b0,c0) u G(1153415696159687468,b0,c0) y 4 0 g 7 10
sign 1 bad ['PPNP<PPPP', 'PNPP<PPPP', 'PPPN<PPPN', 'PNPN<PPPN', 'PNPP<PPNP', 'PPPP<PNPP', 'PNPP<PNPP', 'PPPN<PNPN', 'PNPN<PNPN']
sign -1 bad []
nu G(103471730394138677,b0,c0) t G(1577331096437259198,b0,c0) u G(2289104544447145837,b0,c0) y 4 0 g 7 10
nu G(103471730394138677,b0,c0) t G(1577331096437259198,b0,c0) u G(806055200935628374,b0,c0) y 4 0 g 7 10
sign 1 bad []
sign -1 bad ['PPNP<PPPP', 'PNPP<PPPP', 'PPPN<PPPN', 'PNPN<PPPN', 'PNPP<PPNP', 'PPPP<PNPP', 'PNPP<PNPP', 'PPPN<PNPN', 'PNPN<PNPN']
nu G(771652193542578242,b0,c0) t G(1257682094646153715,b0,c0) u G(1077423923533707075,b0,c0) y 4 0 g 7 10
nu G(771652193542578242,b0,c0) t G(1257682094646153715,b0,c0) u G(917996767918601077,b0,c0) y 4 0 g 7 10
t nonsquare, rerun
nu G(201559596828744097,b0,c0) t G(2111539601779560813,b0,c0) u G(1261435707417403615,b0,c0) y 4 0 g 7 10
nu G(201559596828744097,b0,c0) t G(2111539601779560813,b0,c0) u G(903380564880997443,b0,c0) y 4 0 g 7 10
t nonsquare, rerun
````

### TOOL CALL Bash  2026-12-25T13:12:31

````
command:
cd /WORK
cat >> notes.md <<'E'
- 14:20 WORKS exactly mod p (scripts/net.py, net2.py): closed form entries = gauge(ABF) in the Tate/net dictionary, t=z^2 function of d only, all 9 entries. Conjugation: paper(N<P)*z = L'(N<P)*nu, nu=z/r. y has b-grade 4, g grade b7 c10 (gauge only).
- Next: explicit t(d), nu(d), u(X,Y,d), s(X,Y,d), then symbolic identity over Q(d)(X)[Y].
E
cat > scripts/recon.py <<'E'
import sys; sys.path.insert(0,'scripts')
from net2 import *
from gdeg import ratrec
from multiprocessing import Pool
def D_t(u,t): return (2*u*t-t+1)*(u*t**3-3*u*t*t-u*t+u+t*t-t)*(2*u*u*t**3-8*u*u*t*t-2*u*u*t-u*t**3+5*u*t*t-3*u*t-u-t*t+t)*iv(t*t*(t-1)**3)%p
def spaper(L,nu,t,u): # s from a3 entry PPPN<PPPN = A+B s
    v=L['PPPN'].get('PPPN').v
    A=-(u*t*t-4*u*t+u+t-2)*iv(2); B=-t*(t-1)*iv(2*(2*u*t-t+1)); return (v-A)*iv(B)%p
def ev(d,X):
    b,c=bc(d); a1,a3=1-c,-b; r=sq(((a1*X+a3)**2+4*(X**3-b*X*X))%p)
    if not r: return None
    o=[]
    for e in (1,-1):
        Y=(-(a1*X+a3)+e*r)*iv(2)%p; h,W,A,B=net(d,(X,Y)); G.ctx=(A,B)
        nu,t,y,g,u,L=rest(*lax(h,W),G(W[2],0,4)*G(W[4],0,16)); s=spaper(L,nu.v,t.v,u.v)
        assert (s*s-D_t(u.v,t.v))%p==0; o.append((Y,u.v,s))
    (Y1,u1,s1),(Y2,u2,s2)=o; i=iv(Y1-Y2); ub=(u1-u2)*i%p; sb=(s1-s2)*i%p
    return nu.v,t.v,(u1-ub*Y1)%p,ub,(s1-sb*Y1)%p,sb
def rat(x):
    r0,r1,t0,t1=p,x%p,0,1
    while r1*r1*2>p: q=r0//r1; r0,r1,t0,t1=r1,r0-q*r1,t1,t0-q*t1
    if t1<0:r1,t1=-r1,-t1
    return (r1,t1)
def one(d):
    xs=[];V=[]; random.seed(d); r=None
    while len(xs)<30:
        X=random.randrange(p); r=ev(d,X)
        if r: xs.append(X); V.append(r)
    return d,V[0][0],V[0][1],[ratrec(xs,[v[k] for v in V]) for k in (2,3,4,5)]
if __name__=='__main__':
    ds=[random.randrange(p) for _ in range(90)]
    R=Pool(28).map(one,ds)
    f=lambda ys:tuple([ '%d/%d'%rat(c) if rat(c)[1]!=1 else str(rat(c)[0]) for c in q] for q in ratrec(ds,ys))
    print('nu',f([r[1] for r in R])); print('t',f([r[2] for r in R]))
    for k,n in enumerate(('ua','ub','sa','sb')):
        print(n,'Xdeg',len(R[0][3][k][0])-1,len(R[0][3][k][1])-1)
        for j in (0,1):
            for m in range(len(R[0][3][k][j])):
                q=f([r[3][k][j][m] for r in R]); print('  ','num den'.split()[j],'X^%d'%m,len(q[0])-1,len(q[1])-1,*(q if len(str(q))<300 else ('long',)))
E
time python3 scripts/recon.py
````

### TOOL RESULT  2026-12-25T13:12:33

````
nu (['0', '1', '-3', '2'], ['1', '-3', '1'])
t (['-1', '2'], ['1'])
ua Xdeg 3 4
   num X^0 15 12 ['0', '0', '0', '0', '0', '0', '0', '0', '1', '-10', '42', '-96', '129', '-102', '44', '-8'] ['1', '-18', '141', '-630', '1770', '-3258', '3989', '-3258', '1770', '-630', '141', '-18', '1']
   num X^1 12 10 ['0', '0', '0', '0', '0', '-3', '30', '-124', '274', '-349', '256', '-100', '16'] ['1', '-15', '95', '-330', '685', '-873', '685', '-330', '95', '-15', '1']
   num X^2 8 6 ['0', '0', '2', '-11', '16', '11', '-48', '42', '-12'] ['1', '-9', '30', '-45', '30', '-9', '1']
   num X^3 5 4 ['-2', '14', '-35', '38', '-17', '2'] ['1', '-6', '11', '-6', '1']
   den X^0 16 12 ['0', '0', '0', '0', '0', '0', '0', '0', '2', '-23', '113', '-309', '513', '-528', '328', '-112', '16'] ['1', '-18', '141', '-630', '1770', '-3258', '3989', '-3258', '1770', '-630', '141', '-18', '1']
   den X^1 11 8 ['0', '0', '0', '0', '0', '-6', '52', '-182', '328', '-320', '160', '-32'] ['1', '-12', '58', '-144', '195', '-144', '58', '-12', '1']
   den X^2 9 6 ['0', '0', '4', '-31', '83', '-70', '-62', '148', '-88', '16'] ['1', '-9', '30', '-45', '30', '-9', '1']
   den X^3 3 2 ['-2', '14', '-28', '16'] ['1', '-3', '1']
   den X^4 0 0 ['1'] ['1']
ub Xdeg 2 4
   num X^0 10 8 ['0', '0', '0', '0', '0', '-1', '7', '-19', '25', '-16', '4'] ['1', '-12', '58', '-144', '195', '-144', '58', '-12', '1']
   num X^1 6 4 ['0', '0', '0', '2', '-8', '10', '-4'] ['1', '-6', '11', '-6', '1']
   num X^2 2 2 ['-1', '3', '-2'] ['1', '-3', '1']
   den X^0 16 12 ['0', '0', '0', '0', '0', '0', '0', '0', '2', '-23', '113', '-309', '513', '-528', '328', '-112', '16'] ['1', '-18', '141', '-630', '1770', '-3258', '3989', '-3258', '1770', '-630', '141', '-18', '1']
   den X^1 11 8 ['0', '0', '0', '0', '0', '-6', '52', '-182', '328', '-320', '160', '-32'] ['1', '-12', '58', '-144', '195', '-144', '58', '-12', '1']
   den X^2 9 6 ['0', '0', '4', '-31', '83', '-70', '-62', '148', '-88', '16'] ['1', '-9', '30', '-45', '30', '-9', '1']
   den X^3 3 2 ['-2', '14', '-28', '16'] ['1', '-3', '1']
   den X^4 0 0 ['1'] ['1']
sa Xdeg 8 8
   num X^0 30 24 long
   num X^1 28 22 long
   num X^2 25 18 long
   num X^3 22 16 long
   num X^4 16 12 ['0', '0', '0', '0', '0', '16', '-216', '1264', '-4271', '9463', '-15003', '18161', '-17094', '11900', '-5500', '1424', '-144'] ['1', '-18', '141', '-630', '1770', '-3258', '3989', '-3258', '1770', '-630', '141', '-18', '1']
   num X^5 13 10 ['0', '0', '-4', '52', '-284', '886', '-1909', '3368', '-5055', '5700', '-4190', '1788', '-384', '32'] ['1', '-15', '95', '-330', '685', '-873', '685', '-330', '95', '-15', '1']
   num X^6 9 6 ['0', '0', '-16', '113', '-285', '300', '-92', '-52', '40', '-8'] ['1', '-9', '30', '-45', '30', '-9', '1']
   num X^7 6 4 ['4', '-32', '91', '-117', '78', '-28', '4'] ['1', '-6', '11', '-6', '1']
   num X^8 0 0 ['1'] ['1']
   den X^0 32 24 long
   den X^1 27 20 long
   den X^2 25 18 long
   den X^3 20 14 ['0', '0', '0', '0', '0', '0', '0', '-48', '780', '-5528', '22172', '-53892', '75056', '-32804', '-85256', '198368', '-212096', '135360', '-52352', '11264', '-1024'] ['1', '-21', '196', '-1071', '3801', '-9198', '15533', '-18483', '15533', '-9198', '3801', '-1071', '196', '-21', '1']
   den X^4 18 12 ['0', '0', '0', '0', '16', '-224', '1177', '-2034', '-6711', '46738', '-125310', '194934', '-184410', '95792', '-10624', '-18272', '11488', '-2816', '256'] ['1', '-18', '141', '-630', '1770', '-3258', '3989', '-3258', '1770', '-630', '141', '-18', '1']
   den X^5 12 8 ['0', '0', '-16', '236', '-1424', '4456', '-7248', '3884', '6384', '-13440', '10432', '-3776', '512'] ['1', '-12', '58', '-144', '195', '-144', '58', '-12', '1']
   den X^6 9 6 ['4', '-68', '488', '-1890', '4250', '-5580', '4052', '-1368', '80', '32'] ['1', '-9', '30', '-45', '30', '-9', '1']
   den X^7 3 2 ['-4', '28', '-56', '32'] ['1', '-3', '1']
   den X^8 0 0 ['1'] ['1']
sb Xdeg 6 8
   num X^0 27 20 long
   num X^1 23 16 long
   num X^2 19 14 ['0', '0', '0', '0', '0', '0', '
[... 1803 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:13:25

````
command:
cd /WORK
cat >> notes.md <<'E'
- 14:30 z^2 = 2d-1 !! nu=d(2d-1)(d-1)/(d^2-3d+1). (scripts/recon.py). x->(u,s) periods (pi/2, pi tau). Formula: (1-u/u0)/(1-u/u1)=[th1(2x-2pi/5)th4(2pi/5)/(th4(2x-2pi/5)th1(2pi/5))]^2 nome q^2, u0=(z^2-1)/(2z^2), u1=-(z^4-z^2)/(z^6-3z^4-z^2+1) (to check).
- Continuity in z extends commutation to all z with z(z^2-1)(z^2+1)!=0. Uniqueness: need rank 9 of O->[Q2,sum O_j] exact minors.
E
cat > scripts/sym.py <<'E'
# symbolic: closed form = gauge(ABF) over Q(d)(X)[Y]
import time,itertools,json,sys
from sympy import field,ZZ,QQ
T0=time.time()
K,d,X=field('d,X',ZZ)
q=d-(d-1)**2; c=(2*d**3-3*d**2+d)/q; b=c*d**2/q
a1,a2,a3=1-c,-b,-b      # Y^2+a1 X Y+a3 Y = X^3+a2 X^2
class F: # alpha+beta*Y
    __slots__='a','b'
    def __init__(s,a,b=None): s.a=K(a) if isinstance(a,int) else a; s.b=K(0) if b is None else b
    def __add__(s,o): o=o if isinstance(o,F) else F(o); return F(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return F(-s.a,-s.b)
    def __sub__(s,o): return s+(-(o if isinstance(o,F) else F(o)))
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,F): return F(s.a*o,s.b*o)
        m=s.b*o.b
        return F(s.a*o.a+m*(X**3+a2*X**2),s.a*o.b+s.b*o.a-m*(a1*X+a3))
    __rmul__=__mul__
    def inv(s): # conj Y -> -Y-a1X-a3
        if not s.b: return F(1/s.a)
        l=a1*X+a3; n=s.a*s.a-s.a*s.b*l-s.b*s.b*(X**3+a2*X**2); return F((s.a-s.b*l)/n,-s.b/n)
    def __truediv__(s,o): return s*(o.inv() if isinstance(o,F) else 1/K(o))
    def __rtruediv__(s,o): return s.inv()*o
    def zero(s): return not s.a and not s.b
    def deg(s): return max(max(sum(m) for m in w.numer.monoms() or [(0,)]) for w in (s.a,s.b))
Q=(F(X),F(0,K(1)))
def add(P,R):
    x1,y1=P;x2,y2=R; l=(y2-y1)/(x2-x1); x=l*l+l*a1-a2-x1-x2; return x,l*(x1-x)-y1-x*a1-a3
O=(F(0),F(0)); mO=(F(0),F(-a3))
# multiples of P over Q(d)
def addk(P,R):
    x1,y1=P;x2,y2=R
    if x1==x2: l=(3*x1**2+2*a2*x1-a1*y1)/(2*y1+a1*x1+a3)
    else: l=(y2-y1)/(x2-x1)
    x=l*l+a1*l-a2-x1-x2; return x,l*(x1-x)-y1-a1*x-a3
m=[None,(K(0),K(0))]
for i in range(8): m.append(addk(m[-1],m[1]))
assert m[9]==(K(0),-a3) , '9P=-P'
assert m[5][1]*2+a1*m[5][0]+a3==0
W={1:K(1),2:b}
for j in range(2,9): W[j+1]=-W[j]**2*m[j][0]/W[j-1]
h={0:F(1),1:F(1)}; R=add(Q,mO); h[2]=-1*R[0]
R=add(R,mO); h[3]=-1*h[2]*h[2]*R[0]
R=add(R,mO); h[4]=-1*h[3]*h[3]*R[0]/h[2]
R=add(R,mO); h[5]=-1*h[4]*h[4]*R[0]/h[3]
h[-1]=-1*Q[0]; R=add(Q,O); h[-2]=-1*h[-1]*h[-1]*R[0]
R=add(R,O); h[-3]=-1*h[-2]*h[-2]*R[0]/h[-1]
R=add(R,O); h[-4]=-1*h[-3]*h[-3]*R[0]/h[-2]
R=add(R,O); h[-5]=-1*h[-4]*h[-4]*R[0]/h[-3]
print('h built %.1f'%(time.time()-T0),{k:v.deg() for k,v in h.items()},flush=True)
for k,w in W.items(): print(k,w.as_expr().factor())
E
time timeout 110 python3 scripts/sym.py
````

### TOOL RESULT  2026-12-25T13:13:27

````
h built 0.9 {0: 0, 1: 0, 2: 11, 3: 21, 4: 37, 5: 55, -1: 1, -2: 5, -3: 17, -4: 32, -5: 50}
1 1
2 d**3*(d - 1)*(2*d - 1)/(d**2 - 3*d + 1)**2
3 -d**9*(d - 1)**3*(2*d - 1)**3/(d**2 - 3*d + 1)**6
4 d**16*(d - 1)**6*(2*d - 1)**6/(d**2 - 3*d + 1)**11
5 d**25*(d - 1)**10*(2*d - 1)**10/(d**2 - 3*d + 1)**18
6 d**37*(d - 1)**15*(2*d - 1)**14/(d**2 - 3*d + 1)**26
7 -d**51*(d - 1)**21*(2*d - 1)**19/(d**2 - 3*d + 1)**36
8 d**66*(d - 1)**28*(2*d - 1)**25/(d**2 - 3*d + 1)**47
9 d**84*(d - 1)**36*(2*d - 1)**32/(d**2 - 3*d + 1)**60

real	0m1.385s
user	0m1.348s
sys	0m0.036s
````

### TOOL CALL Bash  2026-12-25T13:13:38

````
command:
cd /WORK
cat > scripts/sym2.py <<'E'
import sys; sys.path.insert(0,'scripts')
from sym import *
B10=W[6]/W[4]; b10=-1*(h[-5]/h[5])       # c^20=1/B10 , b^10=b10
class G:
    __slots__='v','i','j'
    def __init__(s,v,i=0,j=0):
        if not isinstance(v,F): v=F(v)
        while i>=10: i-=10; v=v*b10
        while i<0: i+=10; v=v/b10
        while j>=20: j-=20; v=v/B10
        while j<0: j+=20; v=v*B10
        s.v,s.i,s.j=v,i,j
    def __mul__(s,o): o=o if isinstance(o,G) else G(o); return G(s.v*o.v,s.i+o.i,s.j+o.j)
    __rmul__=__mul__
    def inv(s): return G(s.v.inv(),-s.i,-s.j)
    def __truediv__(s,o): return s*(o if isinstance(o,G) else G(o)).inv()
    def __neg__(s): return G(-s.v,s.i,s.j)
    def __add__(s,o):
        o=o if isinstance(o,G) else G(o)
        if s.v.zero(): return o
        if o.v.zero(): return s
        assert (s.i,s.j)==(o.i,o.j); return G(s.v+o.v,s.i,s.j)
    __radd__=__add__
    def __sub__(s,o): return s+(-(o if isinstance(o,G) else G(o)))
    def __rsub__(s,o): return (-s)+o
import net2
net2.G=G
fW={k:F(v) for k,v in W.items()}
r2=G(fW[2],0,4)*G(fW[4],0,16)
t0=time.time()
al,be,ga,de,e,C,full=net2.lax(h,fW); print('lax %.1f'%(time.time()-t0),flush=True)
nu,t,y,g,u,L=net2.rest(al,be,ga,de,e,C,full,r2); print('rest %.1f'%(time.time()-t0),flush=True)
print('nu',nu.v.a,nu.v.b,'t',t.v.a,t.v.b)
print('u',u.v.a.as_expr().factor(),u.v.b.as_expr().factor())
E
time timeout 115 python3 scripts/sym2.py | tail -5
````

### TOOL RESULT  2026-12-25T13:14:55

````
9 d**84*(d - 1)**36*(2*d - 1)**32/(d**2 - 3*d + 1)**60
lax 4.5
rest 75.3
nu (2*d**3 - 3*d**2 + d)/(d**2 - 3*d + 1) 0 t 2*d - 1 0
u -(d - 1)**2*(2*d - 1)*(-X**3*d**10 + 18*X**3*d**9 - 132*X**3*d**8 + 516*X**3*d**7 - 1175*X**3*d**6 + 1602*X**3*d**5 - 1312*X**3*d**4 + 648*X**3*d**3 - 189*X**3*d**2 + 30*X**3*d - 2*X**3 + 6*X**2*d**11 - 60*X**2*d**10 + 231*X**2*d**9 - 421*X**2*d**8 + 342*X**2*d**7 - 39*X**2*d**6 - 120*X**2*d**5 + 81*X**2*d**4 - 21*X**2*d**3 + 2*X**2*d**2 - 8*X*d**11 + 54*X*d**10 - 135*X*d**9 + 159*X*d**8 - 94*X*d**7 + 27*X*d**6 - 3*X*d**5 + 4*d**12 - 12*d**11 + 13*d**10 - 6*d**9 + d**8)/(X**4*d**12 - 18*X**4*d**11 + 141*X**4*d**10 - 630*X**4*d**9 + 1770*X**4*d**8 - 3258*X**4*d**7 + 3989*X**4*d**6 - 3258*X**4*d**5 + 1770*X**4*d**4 - 630*X**4*d**3 + 141*X**4*d**2 - 18*X**4*d + X**4 + 16*X**3*d**13 - 268*X**3*d**12 + 1954*X**3*d**11 - 8152*X**3*d**10 + 21560*X**3*d**9 - 37958*X**3*d**8 + 45654*X**3*d**7 - 38052*X**3*d**6 + 22096*X**3*d**5 - 8890*X**3*d**4 + 2426*X**3*d**3 - 428*X**3*d**2 + 44*X**3*d - 2*X**3 + 16*X**2*d**15 - 232*X**2*d**14 + 1420*X**2*d**13 - 4754*X**2*d**12 + 9368*X**2*d**11 - 10591*X**2*d**10 + 5160*X**2*d**9 + 2643*X**2*d**8 - 6095*X**2*d**7 + 4573*X**2*d**6 - 1927*X**2*d**5 + 482*X**2*d**4 - 67*X**2*d**3 + 4*X**2*d**2 - 32*X*d**15 + 352*X*d**14 - 1632*X*d**13 + 4200*X*d**12 - 6662*X*d**11 + 6832*X*d**10 - 4608*X*d**9 + 2028*X*d**8 - 560*X*d**7 + 88*X*d**6 - 6*X*d**5 + 16*d**16 - 112*d**15 + 328*d**14 - 528*d**13 + 513*d**12 - 309*d**11 + 113*d**10 - 23*d**9 + 2*d**8) -(d - 1)*(2*d - 1)*(d**2 - 3*d + 1)**2*(X**2*d**6 - 9*X**2*d**5 + 30*X**2*d**4 - 45*X**2*d**3 + 30*X**2*d**2 - 9*X**2*d + X**2 + 2*X*d**8 - 14*X*d**7 + 34*X*d**6 - 34*X*d**5 + 14*X*d**4 - 2*X*d**3 - 2*d**8 + 5*d**7 - 4*d**6 + d**5)/(X**4*d**12 - 18*X**4*d**11 + 141*X**4*d**10 - 630*X**4*d**9 + 1770*X**4*d**8 - 3258*X**4*d**7 + 3989*X**4*d**6 - 3258*X**4*d**5 + 1770*X**4*d**4 - 630*X**4*d**3 + 141*X**4*d**2 - 18*X**4*d + X**4 + 16*X**3*d**13 - 268*X**3*d**12 + 1954*X**3*d**11 - 8152*X**3*d**10 + 21560*X**3*d**9 - 37958*X**3*d**8 + 45654*X**3*d**7 - 38052*X**3*d**6 + 22096*X**3*d**5 - 8890*X**3*d**4 + 2426*X**3*d**3 - 428*X**3*d**2 + 44*X**3*d - 2*X**3 + 16*X**2*d**15 - 232*X**2*d**14 + 1420*X**2*d**13 - 4754*X**2*d**12 + 9368*X**2*d**11 - 10591*X**2*d**10 + 5160*X**2*d**9 + 2643*X**2*d**8 - 6095*X**2*d**7 + 4573*X**2*d**6 - 1927*X**2*d**5 + 482*X**2*d**4 - 67*X**2*d**3 + 4*X**2*d**2 - 32*X*d**15 + 352*X*d**14 - 1632*X*d**13 + 4200*X*d**12 - 6662*X*d**11 + 6832*X*d**10 - 4608*X*d**9 + 2028*X*d**8 - 560*X*d**7 + 88*X*d**6 - 6*X*d**5 + 16*d**16 - 112*d**15 + 328*d**14 - 528*d**13 + 513*d**12 - 309*d**11 + 113*d**10 - 23*d**9 + 2*d**8)

real	1m16.869s
user	1m16.740s
sys	0m0.075s
````

### TOOL CALL Bash  2026-12-25T13:15:08

````
command:
cd /WORK
python3 - <<'E'
s=open('scripts/sym.py').read()
s=s.replace("a1,a2,a3=1-c,-b,-b      #","a1,a2,a3=K(1)*(q-d*(d-1)*(2*d-1)),-d**3*(d-1)*(2*d-1),-q*d**3*(d-1)*(2*d-1)      # scaled X=xi/q^2\nq=K(q); b=-a3 #")
s=s.replace("print(k,w.as_expr().factor())","pass")
open('scripts/sym_s.py','w').write(s)
s=open('scripts/sym2.py').read().replace('from sym import','from sym_s import')
s=s[:s.index("nu,t,y,g,u,L=")]+'''
nu=be/(ga*e); t=nu*nu*r2; print('nu',nu.v.a,nu.v.b,'t',t.v.a,t.v.b,'%.1f'%(time.time()-t0),flush=True)
a=2*t/(1-t); y=(e/al)*(de-ga*(t-1+a)); g=y*al/e; print('y,g %.1f'%(time.time()-t0),flush=True); u=ga/g
print('u %.1f'%(time.time()-t0),'deg',u.v.deg(),y.v.deg(),g.v.deg(),flush=True)
print(u.v.a.as_expr().factor()); print(u.v.b.as_expr().factor())
'''
open('scripts/sym3.py','w').write(s)
E
time timeout 115 python3 scripts/sym3.py | cut -c1-1500
````

### TOOL RESULT  2026-12-25T13:15:11

````
h built 0.3 {0: 0, 1: 0, 2: 14, 3: 28, 4: 47, 5: 71, -1: 1, -2: 7, -3: 21, -4: 40, -5: 64}
lax 1.4
nu -2*d**3 + 3*d**2 - d 0 t 2*d - 1 0 1.5
y,g 1.9
u 2.2 deg 19 29 55
-(d - 1)**2*(2*d - 1)*(-X**3*d**2 + 6*X**3*d - 2*X**3 + 6*X**2*d**7 - 24*X**2*d**6 + 21*X**2*d**5 + 5*X**2*d**4 - 9*X**2*d**3 + 2*X**2*d**2 - 8*X*d**11 + 54*X*d**10 - 135*X*d**9 + 159*X*d**8 - 94*X*d**7 + 27*X*d**6 - 3*X*d**5 + 4*d**16 - 36*d**15 + 129*d**14 - 240*d**13 + 256*d**12 - 162*d**11 + 60*d**10 - 12*d**9 + d**8)/(X**4 + 16*X**3*d**5 - 76*X**3*d**4 + 114*X**3*d**3 - 72*X**3*d**2 + 20*X**3*d - 2*X**3 + 16*X**2*d**11 - 136*X**2*d**10 + 428*X**2*d**9 - 594*X**2*d**8 + 264*X**2*d**7 + 231*X**2*d**6 - 350*X**2*d**5 + 180*X**2*d**4 - 43*X**2*d**3 + 4*X**2*d**2 - 32*X*d**15 + 352*X*d**14 - 1632*X*d**13 + 4200*X*d**12 - 6662*X*d**11 + 6832*X*d**10 - 4608*X*d**9 + 2028*X*d**8 - 560*X*d**7 + 88*X*d**6 - 6*X*d**5 + 16*d**20 - 208*d**19 + 1176*d**18 - 3824*d**17 + 7977*d**16 - 11275*d**15 + 11106*d**14 - 7706*d**13 + 3750*d**12 - 1252*d**11 + 273*d**10 - 35*d**9 + 2*d**8)
-(d - 1)*(2*d - 1)*(-X**2 - 2*X*d**6 + 8*X*d**5 - 8*X*d**4 + 2*X*d**3 + 2*d**10 - 11*d**9 + 21*d**8 - 18*d**7 + 7*d**6 - d**5)/(X**4 + 16*X**3*d**5 - 76*X**3*d**4 + 114*X**3*d**3 - 72*X**3*d**2 + 20*X**3*d - 2*X**3 + 16*X**2*d**11 - 136*X**2*d**10 + 428*X**2*d**9 - 594*X**2*d**8 + 264*X**2*d**7 + 231*X**2*d**6 - 350*X**2*d**5 + 180*X**2*d**4 - 43*X**2*d**3 + 4*X**2*d**2 - 32*X*d**15 + 352*X*d**14 - 1632*X*d**13 + 4200*X*d**12 - 6662*X*d**11 + 6832*X*d**10 - 4608*X*d**9 + 2028*X*d**8 - 560*X*d**7 + 88*X*d**6 - 6*X*d**5 + 16*d**20 - 208*d**19 + 1176*d**18 - 3824*d**17 + 7977*d**16 - 11275*d**15 + 11106*d**14 - 7706*d**13 + 3750*d**12 - 1252*d**11 + 273*d**10 - 35*d**9 + 2*d**8)

real	0m2.980s
user	0m2.910s
sys	0m0.070s
````

### TOOL CALL Bash  2026-12-25T13:16:18

````
command:
cd /WORK
cat >> notes.md <<'E'
- 14:50 scripts/sym_s.py+sym3.py: symbolic in 3 s with scaled curve X=xi/q^2 (q=d-(d-1)^2). Proofs (hand):
  YBE: difference is order-2 theta in a, zero at a=0,-b, same in b => C h(a)h(b)h(a+b); C=0 by checking a=b=l (free symbol kappa=sqrt(h1/h2)). Twist table F=(A^2+C^2-B^2-D^2)/4+1/2 mod 5 telescopes.
  Inversion: X(a)X(-a)=rho(a), even order-2, check a=0,l. Dictionary: h(u+v)h(u-v)h'(0)^2=h(u)^2h(v)^2(wp(v)-wp(u)).
  All generic complex z covered: d=(z^2+1)/2, basis with P=omega1/10. b^10=-h_-5/h_5, c^20=W4/W6. conj by w^{#N}, w^2=W2W4 c^20, z=nu w.
  RLL on V6 (21-dim 6-strings): trace restricted since L zero on NN strings.
- TODO: rank 9 minors, Taylor table k<=10, theta formula for u, degenerate points, verify.py, write-up.
E
cat > scripts/uniq.py <<'E'
import itertools
from sympy import symbols,Matrix,factor,Poly,gcd,ZZ,together,cancel
from sympy.polys.matrices import DomainMatrix
z=symbols('z')
NINE=['PPNP<PPPP','PNPP<PPPP','PPPN<PPPN','PNPN<PPPN','PNPP<PPNP','PPPP<PNPP','PNPP<PNPP','PPPN<PNPN','PNPN<PNPN']
def ring(L): return [s for s in map(''.join,itertools.product('PN',repeat=L)) if all(not(s[i]=='N'==s[i-1]) for i in range(L))]
den=z**2*(z**2-1)
a=2*z**2/(1-z**2); b=-(1+z**2)/z; c=(1-7*z**4+2*z**6)/(z**2*(z**2-1))
h={'PPPP<PPPP':z*z-1+a,'PPPP<PPNP':z,'PPNP<PPPP':z,'PNPP<PPPP':b+z,'PPPP<PNPP':b+z,'PPNP<PNPP':1,'PNPP<PPNP':1,'PNPP<PNPP':c,'PPPN<PPPN':z*z-1,'PNPN<PPPN':b,'PPPN<PNPN':b,'PNPN<PNPN':c}
def tot(op,S,ix,L):
    M={}
    for s in S:
        for j in range(L):
            for k,v in op.items():
                o,i=k.split('<')
                if all(s[(j+m)%L]==i[m] for m in range(4)):
                    t=list(s)
                    for m in range(4): t[(j+m)%L]=o[m]
                    t=''.join(t); assert t in ix; M[ix[t],ix[s]]=M.get((ix[t],ix[s]),0)+v
    return M
def rows(L):
    S=ring(L);ix={s:i for i,s in enumerate(S)}; H=tot({k:cancel(v*den) for k,v in h.items()},S,ix,L)
    bycol={};byrow={}
    for (i,j),v in H.items(): bycol.setdefault(j,[]).append((i,v)); byrow.setdefault(i,[]).append((j,v))
    R={}
    for n,k in enumerate(NINE):
        for (i,j),v in tot({k:1},S,ix,L).items():
            for m,w in bycol.get(i,[]): e=R.setdefault((m,j),[0]*9); e[n]+=v*w
            for m,w in byrow.get(j,[]): e=R.setdefault((i,m),[0]*9); e[n]-=v*w
    out={tuple(Poly(x,z) for x in e) for e in R.values()}
    return [r for r in out if any(not x.is_zero for x in r)]
if __name__=='__main__':
    import random
    for L in (4,5,6,7):
        R=rows(L); g=None; import numpy as np
        print(L,'distinct rows',len(R),'rank at z=1.7,.6:',[np.linalg.matrix_rank(np.array([[float(x.eval(v)) for x in r] for r in R])) for v in (1.7,.6)])
        random.seed(1)
        for tr in range(40):
            sub=random.sample(R,min(9,len(R)))
            if len(sub)<9: break
            dt=DomainMatrix([[ZZ.poly_ring(z).from_sympy(x.as_expr()) for x in r] for r in sub],(9,9),ZZ.poly_ring(z)).charpoly()[-1] if 0 else Matrix([[x.as_expr() for x in r] for r in sub]).to_DM().det()
            dt=Poly(dt.as_expr() if hasattr(dt,'as_expr') else dt,z)
            if not dt.is_zero: g=dt if g is None else gcd(g,dt)
        print('  gcd of minors',factor(g.as_expr()) if g is not None else None)
E
timeout 100 python3 scripts/uniq.py
````

### TOOL CALL Bash  2026-12-25T13:16:23

````
command:
cd /WORK
cat > scripts/tay.py <<'E'
import json
from sympy import symbols,sympify,cancel,factor,together,fraction,Poly,field,ZZ
R=json.load(open('runs/entries.json')); K=10
F,z=field('z',ZZ); u=symbols('u'); zz=symbols('z')
def ser(e):
    n,d=fraction(together(sympify(e))); P=lambda q:[F(c) if c.is_number else F.field_new(c.as_expr()) if 0 else F.from_expr(c) for c in Poly(q,u).all_coeffs()[::-1]]+[F(0)]*(K+3)
    a,b=P(n),P(d); r=[]
    for k in range(K+1): r.append((a[k]-sum((b[j]*r[k-j] for j in range(1,k+1)),F(0)))/b[0])
    return r
D='(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z**2-1)**3)'
d=ser(D); s=[F(1)]; assert d[0]==1
for n in range(1,K+1): s.append((d[n]-sum((s[k]*s[n-k] for k in range(1,n)),F(0)))/2)
out={}
for k,(A,B) in R.items():
    a,b=ser(A),ser(B); y=[a[n]+sum((b[i]*s[n-i] for i in range(n+1)),F(0)) for n in range(K+1)]
    out[k]=[str(factor(v.as_expr())) for v in y]
    print(k,out[k][:4], len(out[k][10]))
json.dump(out,open('runs/taylor_coeffs.json','w'),indent=1)
E
timeout 100 python3 scripts/tay.py
````

### TOOL RESULT  2026-12-25T13:16:24

````
4 distinct rows 12 rank at z=1.7,.6: [np.int64(6), np.int64(6)]
  gcd of minors None
5 distinct rows 22 rank at z=1.7,.6: [np.int64(8), np.int64(8)]
  gcd of minors None
6 distinct rows 37 rank at z=1.7,.6: [np.int64(9), np.int64(9)]
  gcd of minors 4*z**11*(z - 1)**9*(z + 1)**9
7 distinct rows 48 rank at z=1.7,.6: [np.int64(9), np.int64(9)]
  gcd of minors 2*z**11*(z - 1)**7*(z + 1)**7
````

### TOOL RESULT  2026-12-25T13:16:25

````
PPPN<PPPN ['1', '(z - 1)*(z + 1)', 'z**2*(z**2 + 1)/((z - 1)*(z + 1))', '(z**2 + 1)*(2*z**2 + 1)/((z - 1)*(z + 1))'] 267
PNPN<PPPN ['0', '-(z**2 + 1)/z', '-z*(z**2 - 2)*(z**2 + 1)/((z - 1)*(z + 1))', '-(z**2 + 1)*(z**4 - 2*z**2 - 1)/(z*(z - 1)*(z + 1))'] 254
PPPN<PNPN ['0', '-(z**2 + 1)/z', '-z*(z**2 - 2)*(z**2 + 1)/((z - 1)*(z + 1))', '-(z**2 + 1)**2/z'] 233
PNPP<PNPP ['1', '(2*z**6 - 7*z**4 + 1)/(z**2*(z - 1)*(z + 1))', '(z**8 - 8*z**6 + 15*z**4 - 4)/((z - 1)**2*(z + 1)**2)', '-(z**10 - 5*z**8 + 6*z**6 + 4*z**4 + z**2 + 1)/(z**2*(z - 1)**2*(z + 1)**2)'] 214
PNPN<PNPN ['1', '(2*z**6 - 7*z**4 + 1)/(z**2*(z - 1)*(z + 1))', '(z**2 - 3)*(z**6 - 4*z**4 + 1)/((z - 1)**2*(z + 1)**2)', '(z**2 + 1)**2/(z**2*(z - 1)*(z + 1))'] 226
PNPP<PPPP ['0', '-1/z', '-z*(z**2 - 3)/((z - 1)*(z + 1))', '(z**2 + 1)/(z*(z - 1)*(z + 1))'] 223
PPPP<PNPP ['0', '-1/z', '2*z/((z - 1)*(z + 1))', '(z**2 + 1)/(z*(z - 1)*(z + 1))'] 223
PPNP<PPPP ['0', 'z', 'z', '(z**4 - 2*z**2 - 1)/(z*(z - 1)*(z + 1))'] 282
PNPP<PPNP ['0', '1', 'z**2*(z**2 - 3)/((z - 1)*(z + 1))', '-(z**2 + 1)/((z - 1)*(z + 1))'] 224
````

### TOOL CALL Bash  2026-12-25T13:16:28

````
command:
cd /WORK
cat > scripts/theta.py <<'E'
import sys; sys.path.insert(0,'scripts')
from abf2 import *
s=pi/2
import itertools
for q in (mp.mpf('.1'),mp.mpc('.2','.3')):
    A=ABF(q); z=gauge(A,s,mp.mpf('.07'),mp.mpf('.79'))[0]; t=z*z
    u0=(t-1)/(2*t); u1=-(t*t-t)/(t**3-3*t*t-t+1); th=lambda n,y:mp.jtheta(n,y,A.q**2)
    for x in (mp.mpf('.07'),mp.mpc('.3','.2')):
        u=gauge(A,s,x,z)[3]
        print('u formula',mp.nstr((1-u/u0)/(1-u/u1)-(th(1,2*x-2*pi/5)*th(4,2*pi/5)/(th(4,2*x-2*pi/5)*th(1,2*pi/5)))**2,5))
    c=[None]+[A.h(k*pi/10) for k in range(1,6)]
    hit=[]
    for e in itertools.product(range(-4,5),repeat=4):
        e5=-sum(e); 
        if abs(e5)>4 or sum(k*k*a for k,a in zip((1,2,3,4,5),e+(e5,)))%20: continue
        v=mp.mpf(1)
        for k,a in zip((1,2,3,4,5),e+(e5,)): v*=c[k]**a
        if abs(v-t)<1e-12 or abs(v+t)<1e-12: hit.append((e+(e5,),mp.nstr(v/t,5)))
    print('q',q,'t',mp.nstr(t,10),'t as theta product:',hit[:6]); 
    # du/dx at 0
    e=mp.mpf(10)**-12; k=(gauge(A,s,e,z)[3]-gauge(A,s,-e,z)[3])/(2*e); print('  du/dx(0)',mp.nstr(k,10),' -sigma h1prime/(r k1)=',mp.nstr(-c[5]*mp.jtheta(1,0,A.q,1)/(c[2]*c[4])/(c[3]/c[2]),10))
E
timeout 110 python3 scripts/theta.py
````

### TOOL RESULT  2026-12-25T13:16:29

````
u formula (-9.8608e-32 + 0.0j)
u formula (-1.9722e-31 - 1.4791e-31j)
q 0.1 t (0.6317983071 + 0.0j) t as theta product: [((2, -3, -2, 3, 0), '(1.0 + 0.0j)')]
  du/dx(0) (-1.270335842 + 0.0j)  -sigma h1prime/(r k1)= (-1.270335842 + 0.0j)
u formula (2.9582e-31 - 2.4652e-31j)
u formula (1.4791e-31 + 7.3956e-32j)
q (0.2 + 0.3j) t (0.5498639316 + 0.1744159365j) t as theta product: [((2, -3, -2, 3, 0), '(1.0 - 1.8836e-32j)')]
  du/dx(0) (-1.498844463 + 0.322481706j)  -sigma h1prime/(r k1)= (-1.498844463 + 0.322481706j)
````

### TOOL CALL Bash  2026-12-25T13:19:25

````
command:
cd /WORK; date -u
python3 -I /TOOLS/list_issues.py PC-3636 | head
cat >> notes.md <<'E'
- 15:00 z^2=c1^2c4^3/(c2^3c3^2), c_k=th1(k pi/10,q). kappa=du/dx(0)=-c5 th1'(0)/(c3c4). s(x)=u'(x)/u'(0) => u'^2=kappa^2 D(u). Rank 9: gcd of minors L=6: z^11(z^2-1)^9 -> unique for all z!=0,+-1.
- Claims planned: 1 closed form/Taylor/uniqueness, 2 commutation tests, 3 YBE+GLL, 4 exact identity, 5 genus/function class, 6 theta formulas. Writing out/verify.py.
E
cp runs/entries.json out/lax_entries.json; cp runs/taylor_coeffs.json out/taylor_coefficients.json
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checker for the closed-form Lax operator of the double golden chain.
Run: python3 -I verify.py   (needs sympy and mpmath). Prints one line CLAIM n: PASS/FAIL per claim.
Strings: P = up, N = down. An entry "out<in" of the checked Lax operator acts on the four sites (a b c j)."""
import itertools, random, sys, time
from fractions import Fraction
import mpmath as mp
import sympy as sp
from sympy import ZZ, field
T0 = time.time(); RES = {}
random.seed(20241225)

# ---------------------------------------------------------------- the closed form
E = {
 'PPNP<PPPP': ("-(z**2-1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)/(2*z*q)", "z*(z**2-1)**2/(2*q)"),
 'PNPP<PPPP': ("-(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2-u+z**4-z**2)/(2*z*(z**2-1)*(z**2+1))", "-z*(z**2-1)/(2*(z**2+1))"),
 'PPPN<PPPN': ("-(u*z**4-4*u*z**2+u+z**2-2)/2", "-z**2*(z**2-1)/(2*(2*u*z**2-z**2+1))"),
 'PNPN<PPPN': ("(-2*u**3*z**6+8*u**3*z**4+2*u**3*z**2+u**2*z**10-5*u**2*z**8+6*u**2*z**6-4*u**2*z**4+5*u**2*z**2+u**2+2*u*z**8-7*u*z**6+5*u*z**4-u*z**2+u+z**6-2*z**4+z**2)/(2*z*q)",
               "-z*(z**2-1)*(u*z**4-2*u*z**2-u+z**2-1)/(2*q)"),
 'PNPP<PPNP': ("(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2-u+z**4-z**2)/(2*(z**2-1)*(z**2+1))", "z**2*(z**2-1)/(2*(z**2+1))"),
 'PPPP<PNPP': ("-(2*u**2*z**8-8*u**2*z**6-2*u**2*z**4-u*z**8+6*u*z**6-4*u*z**4-u-z**6+2*z**4-z**2)/(2*z*(z**2-1)*(z**2+1))", "-z*(z**2-1)/(2*(z**2+1))"),
 'PNPP<PNPP': ("(2*u*z**2-z**2+1)*(u*z**6-4*u*z**4-u*z**2+z**4-2*z**2-1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)/(2*z**2*(z**2-1)**2*(z**2+1))",
               "(u*z**8-3*u*z**6-u*z**4-u*z**2+z**6-z**4+z**2-1)/(2*(z**2-1)*(z**2+1))"),
 'PPPN<PNPN': ("(u**2*z**10-6*u**2*z**8+6*u**2*z**6+6*u**2*z**4+u**2*z**2+2*u*z**8-8*u*z**6+3*u*z**4+2*u*z**2+u+z**6-2*z**4+z**2)/(2*z*(z**2-1)*(z**2+1))",
               "z*(z**2-1)**2*(u*z**2+1)/(2*(z**2+1)*(2*u*z**2-z**2+1))"),
 'PNPN<PNPN': ("(-4*u**2*z**8+14*u**2*z**6-2*u**2*z**2+u*z**10-3*u*z**8-6*u*z**6+8*u*z**4+u*z**2-u+z**8-z**6-z**4+z**2)/(2*z**2*(z**2-1)**2)", "-(z**2-1)/2"),
}
QDEN = "(u**2*z**6-4*u**2*z**4-u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+2*z**2-1)"
E = {k: (a.replace('q', QDEN), b.replace('q', QDEN)) for k, (a, b) in E.items()}
TRIV = {'PPPP<PPPP': "1+u*(z**2-1+2*z**2/(1-z**2))", 'PPPP<PPNP': "z*u", 'PPNP<PPNP': "u*0+1", 'PPNP<PNPP': "u",
        'NPPP<NPPP': "u*0+1", 'NPNP<NPNP': "u*0+1", 'NPPN<NPPN': "u*0+1"}
DS = "(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z**2-1)**3)"
code = {k: tuple(compile(x, k, 'eval') for x in v) for k, v in E.items()}
tcode = {k: compile(v, k, 'eval') for k, v in TRIV.items()}; dcode = compile(DS, 'D', 'eval')
def strs(n): return [s for s in map(''.join, itertools.product('PN', repeat=n)) if 'NN' not in s]
def ringS(n): return [s for s in strs(n) if not s[0] == 'N' == s[-1]]
S4 = strs(4); NINE = list(E)

# ---------------------------------------------------------------- finite field class and exact point evaluation
p = 2**61 - 1
class M:                                   # integers mod p
    __slots__ = 'v'
    def __init__(s, v): s.v = v % p
    def __add__(s, o): return M(s.v + (o.v if isinstance(o, M) else o))
    __radd__ = __add__
    def __neg__(s): return M(-s.v)
    def __sub__(s, o): return M(s.v - (o.v if isinstance(o, M) else o))
    def __rsub__(s, o): return M(o - s.v)
    def __mul__(s, o): return M(s.v * (o.v if isinstance(o, M) else o))
    __rmul__ = __mul__
    def __pow__(s, n): return M(pow(s.v, n, p))
    def __truediv__(s, o): return M(s.v * pow(o.v if isinstance(o, M) else o, -1, p))
    def __rtruediv__(s, o): return M(o * pow(s.v, -1, p))
def sqrtp(a): r = pow(a.v, (p + 1) // 4, p); return M(r) if r * r % p == a.v else None
def lax_at(u, z, s):
    env = {'u': u, 'z': z}; d = {k: eval(c, env) for k, c in tcode.items()}
    d.update({k: eval(a, env) + eval(b, env) * s for k, (a, b) in code.items()}); return d
def rndpoint(z=None):
    """random z,u,v mod p with D(u), D(v) squares and a random choice of each root"""
    while 1:
        zz = z or M(random.randrange(2, p)); u, v = M(random.randrange(p)), M(random.randrange(p))
        su, sv = (sqrtp(eval(dcode, {'u': w, 'z': zz})) for w in (u, v))
        if su and sv: return zz, u, v, su * random.choice((1, -1)), sv * random.choice((1, -1))
A3 = strs(3)
def tmatrix(L4, n):
    """transfer matrix tr_abc[L_n ... L_1] mod p, as dict in -> {out: value}, all inputs of n spins"""
    step = {}
    for k, v in L4.items():
        o, i = k.split('<'); step.setdefault((i[:3], i[3]), []).append((o[1:], o[0], v.v))
    T = {}
    for s in ringS(n):
        tot = {}
        for a0 in A3:
            cur = {(a0, ''): 1}
            for ch in s:
                nxt = {}
                for (a, out), w in cur.items():
                    for a2, o, v in step.get((a, ch), ()):
                        nxt[a2, out + o] = (nxt.get((a2, out + o), 0) + w * v) % p
                cur = nxt
            for (a, out), w in cur.items():
                if a == a0: tot[out] = (tot.get(out, 0) + w) % p
        T[s] = {o: w for o, w in tot.items() if w}
    return T
def mul(A, B):                              # A after B
    R = {}
    for i, c in B.items():
        r = {}
        for m, w in c.items():
            for o, v in A[m].items(): r[o] = (r.get(o, 0) + v * w) % p
        R[i] = {o: v for o, v in r.items() if v}
    return R

# ================================================================ CLAIM 1: ansatz, Taylor data, uniqueness
def claim1():
    ok = True
    F, Z = field('z', ZZ); u, z = sp.symbols('u z'); KMAX = 10
    def ser(e):
        n, d = sp.fraction(sp.together(sp.sympify(e))); P = lambda q: [F.from_expr(c) for c in sp.Poly(q, u).all_coeffs()[::-1]] + [F(0)] * (KMAX + 3)
        a, b = P(n), P(d); r = []
        for k in range(KMAX + 1): r.append((a[k] - sum((b[j] * r[k - j] for j in range(1, k + 1)), F(0))) / b[0])
        return r
    d = ser(DS); ok &= d[0] == 1; s = [F(1)]
    for n in range(1, KMAX + 1): s.append((d[n] - sum((s[k] * s[n - k] for k in range(1, n)), F(0))) / 2)
    C = {k: ser(v) for k, v in TRIV.items()}
    for k, (A, B) in E.items():
        a, b = ser(A), ser(B); C[k] = [a[n] + sum((b[i] * s[n - i] for i in range(n + 1)), F(0)) for n in range(KMAX + 1)]
    # density h of the problem, as entries
    a, b, c = 2*Z**2/(1-Z**2), -(1+Z**2)/Z, (1-7*Z**4+2*Z**6)/(Z**2*(Z**2-1)); one = F(1)
    h = {'PPPP<PPPP': Z**2-1+a, 'PPPP<PPNP': Z, 'PPNP<PPPP': Z, 'PNPP<PPPP': b+Z, 'PPPP<PNPP': b+Z, 'PPNP<PNPP': one, 'PNPP<PPNP': one,
         'PNPP<PNPP': c, 'PPPN<PPPN': Z**2-1, 'PNPN<PPPN': b, 'PPPN<PNPN': b, 'PNPN<PNPN': c}
    ok &= all(C[k][0] == (1 if k.split('<')[0] == k.split('<')[1] else 0) for k in C)
    ok &= all(C[k][1] == h.get(k, F(0)) for k in C) and set(h) <= set(C)
    ok &= all(C[k][n] == 0 for k in TRIV for n in range(2, KMAX + 1))
    w = Z**2 - 1
    e155 = {'PPNP<PPPP': Z, 'PNPP<PPPP': -Z*(Z**2-3)/w, 'PPPN<PPPN': (Z**4+Z**2)/w, 'PNPN<PPPN': (-Z**5+Z**3+2*Z)/w, 'PNPP<PPNP': Z**2*(Z**2-3)/w,
            'PPPP<PNPP': 2*Z/w, 'PNPP<PNPP': (Z**8-8*Z**6+15*Z**4-4)/w**2, 'PPPN<PNPN': (-Z**5+Z**3+2*Z)/w, 'PNPN<PNPN': (Z**2-3)*(Z**6-4*Z**4+1)/w**2}
    ok &= all(C[k][2] == e155[k] for k in NINE)
    print('  regular, linear term h, trivial entries linear, k=2 equals the published coefficients:', ok)
    # uniqueness: O -> [Q2, sum_j O_j] is injective on the nine operators, ring of 6 sites
    n = 6; S = ringS(n); den = Z**2*(Z**2-1)
    def tot(op, one):
        R = {}
        for s_ in S:
            for j in range(n):
                i = ''.join(s_[(j+m) % n] for m in range(4))
                for k, v in op.items():
                    o, ii = k.split('<')
                    if ii == i:
                        t = list(s_)
                        for m in range(4): t[(j+m) % n] = o[m]
                        t = ''.join(t); R[t, s_] = R.get((t, s_), 0*one) + v
        return R
    H = tot({k: v*den for k, v in h.items()}, F(1)); byc, byr = {}, {}
    for (i, j), v in H.items(): byc.setdefault(j, []).append((i, v)); byr.setdefault(i, []).append((j, v))
    rows = {}
    for q, k in enumerate(NINE):
        for (i, j), v in tot({k: 1}, 1).items():
            for m, x in byc.get(i, []): rows.setdefault((m, j), [F(0)]*9)[q] += x*v
            for m, x in byr.get(j, []): rows.setdefault((i, m), [F(0)]*9)[q] -= x*v
    rows = sorted({tuple(r) for r in rows.values() if any(r)}, key=str); g = None; rng = random.Random(1)
    def det(m):
        m = [list(r) for r in m]; D_ = F(1)
        for i in range(9):
            piv = next((r for r in range(i, 9) if m[r][i]), None)
            if piv is None: return F(0)
            if piv != i: m[i], m[piv] = m[piv], m[i]; D_ = -D_
            D_ *= m[i][i]
            for r in range(i+1, 9):
                if m[r][i]:
                    f = m[r][i]/m[i][i]; m[r] = [x - f*y if y else x for x, y in zip(m[r], m[i])]
        return D_
    for _ in range(60):
        dt = det(rng.sample(rows, 9))
        if dt: assert dt.denom.is_ground; g = dt.numer if g is None else g.gcd(dt.numer)
    fac = {str(f.as_expr()) for f, _ in g.factor_list()[1]}; ok2 = fac <= {'z', 'z - 1', 'z + 1'}
    print('  gcd of 9x9 minors (6 sites) has only the factors', sorted(fac), '-> unique for every z except 0, 1, -1:', ok2)
    # the order-by-order conditions through u^10 at exact rational z
    ok3 = True
    def cond(z0, bump):
        n = 6; ev = lambda f: Fraction(int(f.numer.evaluate(0, sp.QQ(z0.numerator, z0.denominator)).numerator), int(f.numer.evaluate(0, sp.QQ(z0.numerator, z0.denominator)).denominator)) / Fraction(int(f.denom.evaluate(0, sp.QQ(z0.numerator, z0.denominator)).numerator), int(f.denom.evaluate(0, sp.QQ(z0.numerator, z0.denominator)).denominator))
        c = {k: [ev(x) for x in C[k]] for k in C}
        if bump: c['PNPN<PNPN'][7] += 1
        st = {}
        for k, v in c.items(): o, i = k.split('<'); st.setdefault((i[:3], i[3]), []).append((o[1:], o[0], v))
        t = {}
        for s_ in ringS(n):
            for a0 in A3:
                cur = {(a0, ''): [Fraction(1)] + [Fraction(0)]*KMAX}
                for ch in s_:
                    nx = {}
                    for (a_, out), w_ in cur.items():
                        for a2, o, v in st.get((a_, ch), ()):
                            r = nx.setdefault((a2, out+o), [Fraction(0)]*(KMAX+1))
                            for i_, x in enumerate(w_):
                                if x:
                                    for j_ in range(KMAX+1-i_):
                                        if v[j_]: r[i_+j_] += x*v[j_]
                    cur = nx
                for (a_, out), w_ in cur.items():
                    if a_ == a0: r = t.setdefault((out, s_), [Fraction(0)]*(KMAX+1)); t[out, s_] = [x+y for x, y in zip(r, w_)]
        H = tot({k: ev(v) for k, v in h.items()}, Fraction(1)); bad = {}
        hc, hr = {}, {}
        for (i, j), v in H.items(): hc.setdefault(j, []).append((i, v)); hr.setdefault(i, []).append((j, v))
        for (i, j), w_ in t.items():
            for m, x in hc.get(i, []): bad[m, j] = [q+x*y for q, y in zip(bad.get((m, j), [0]*(KMAX+1)), w_)]
            for m, x in hr.get(j, []): bad[i, m] = [q-x*y for q, y in zip(bad.get((i, m), [0]*(KMAX+1)), w_)]
        return [k for k in range(KMAX+1) if any(v[k] for v in bad.values())]
    for z0 in (Fraction(3), Fraction(5, 7), Fraction(-11, 4)): ok3 &= cond(z0, False) == []
    ctl = cond(Fraction(3), True); print('  [Q2,t] vanishes exactly through u^10 at z=3, 5/7, -11/4:', ok3, '| control with one coefficient of u^7 changed fails first at order', ctl[:1])
    return ok and ok2 and ok3 and ctl[:1] == [7]

# ================================================================ CLAIM 2: commutation tests, exact mod p
def claim2():
    ok = True
    for n in (4, 5, 6, 7, 8, 9):
        for _ in range(2 if n < 9 else 1):
            z, u, v, su, sv = rndpoint(); A, B = tmatrix(lax_at(u, z, su), n), tmatrix(lax_at(v, z, sv), n)
            ok &= all(o in A for T in (A, B) for c in T.values() for o in c) and mul(A, B) == mul(B, A)
    z, u, v, su, sv = rndpoint(); L_ = lax_at(v, z, sv); L_['PNPP<PNPP'] = L_['PNPP<PNPP'] + 1
    A, B = tmatrix(lax_at(u, z, su), 6), tmatrix(L_, 6); ctl = mul(A, B) != mul(B, A)
    print('  [t(u),t(v)]=0 exactly mod 2^61-1 at random (u,v,z), 4 to 9 sites:', ok, '| control with one wrong entry does not commute:', ctl)
    return ok and ctl

# ================================================================ CLAIM 3: ABF operators, Yang-Baxter, GLL with explicit G
class ABF:
    def __init__(s, q): s.q = mp.mpc(q); s.l = mp.pi/5; s.h1, s.h2 = s.h(s.l), s.h(2*s.l); s.r = mp.sqrt(s.h1*s.h2)
    def h(s, x): return mp.jtheta(1, x, s.q)
    def el(s, l, b, r, d, x):
        if l == 'P' == r: return s.h(x)/s.r if b != d else s.h(2*s.l+(x if b == 'P' else -x))/s.h2
        return 0 if 'N' in (b, d) else s.h(s.l+(x if l == r else -x))/s.h1
    def X(s, i, x, n):
        S = strs(n); J = {t: k for k, t in enumerate(S)}; R = mp.zeros(len(S))
        for t in S:
            for d in 'PN':
                o = t[:i-1]+d+t[i:]
                if o in J: R[J[o], J[t]] = s.el(t[i-2], t[i-1], t[i], d, x)
        return R
def claim3():
    mp.mp.dps = 40; ok = True; eps = mp.mpf(10)**-30; rc = lambda: mp.mpc(random.uniform(-1, 1), random.uniform(-.5, .5)); worst = 0
    # constant check in the proof of Yang-Baxter: a=b=pi/5, k^2=h(pi/5)/h(2pi/5) a free symbol
    k = sp.symbols('k', positive=True)
    val = {1: dict(m=0, n=1/k**2, M=[[1, k], [k, k**2]]), 2: dict(m=-1, n=1/k**2, M=[[k**2, 1/k], [1/k, 0]])}
    def Xk(i, j):
        R = sp.zeros(8)
        for t in S4:
            l, b, r = t[i-2:i+1]
            for e, d in enumerate('PN'):
                o = t[:i-1]+d+t[i:]
                if o in S4: R[S4.index(o), S4.index(t)] = val[j]['M'][e]['PN'.index(b)] if l == 'P' == r else (0 if 'N' in (b, d) else val[j]['n' if l == r else 'm'])
        return R
    ybe0 = sp.simplify(Xk(2, 1)*Xk(3, 2)*Xk(2, 1)-Xk(3, 1)*Xk(2, 2)*Xk(3, 1)) == sp.zeros(8)
    for q in (mp.mpf('0.1'), mp.mpc('.2', '.3'), mp.mpc('-.35', '.1')):
        A = ABF(q); s = mp.pi/2; a, b, x, y = rc(), rc(), rc(), rc(); X = lambda i, w, n=4: A.X(i, w, n)
        rho = A.h(A.l-a)*A.h(A.l+a)/A.h1**2
        e = [X(2, a)*X(3, a+b)*X(2, b)-X(3, b)*X(2, a+b)*X(3, a), X(2, a)*X(2, -a)-rho*mp.eye(8), X(2, a+mp.pi)+X(2, a)]
        Y = lambda i, w: A.X(i, w, 6); L1 = lambda i, w: Y(i, w-s)*Y(i+1, w)*Y(i, s); K = lambda i, w: Y(i, w-s)*Y(i-1, w)*Y(i+1, w)*Y(i, w+s)
        e.append(K(4, x-y)*L1(2, x)*L1(4, y)-L1(2, y)*L1(4, x)*K(3, x-y)); worst = max([worst]+[mp.norm(m) for m in e])
        bad = mp.norm(K(4, x-y+mp.mpf('.01'))*L1(2, x)*L1(4, y)-L1(2, y)*L1(4, x)*K(3, x-y))
        s = mp.mpf('1.2'); bad2 = mp.norm(K(4, x-y)*L1(2, x)*L1(4, y)-L1(2, y)*L1(4, x)*K(3, x-y)); ok &= bad > 1e-4 and bad2 > 1e-4
    ok &= worst < eps and ybe0
    print('  constant in the Yang-Baxter proof vanishes for free k:', ybe0, '| Yang-Baxter, inversion, antiperiodicity, GLL: largest residual', mp.nstr(worst, 3), '| controls (wrong G, shift not a half period) fail')
    # the paper-gauge GLL system has a one-dimensional solution space at random exact points
    S5, S6 = strs(5), strs(6); G = {g: n for n, g in enumerate([(o, i) for i in S5 for o in S5 if o[0] == i[0] and o[4] == i[4]])}
    def LL(A, B):
        ai, bi = {}, {}
        for D_, R in ((A, ai), (B, bi)):
            for kk, v in D_.items(): o, i = kk.split('<'); R.setdefault(i, []).append((o, v.v))
        out = {}
        for i in S6:
            w = {}
            for o, v in bi.get(i[2:], []):
                m = i[:2]+o
                for o2, v2 in ai.get(m[:4], []): w[o2+m[4:]] = (w.get(o2+m[4:], 0)+v*v2) % p
            out[i] = w
        return out
    def nullity(perturb):
        z, u, v, su, sv = rndpoint(); Lu, Lv = lax_at(u, z, su), lax_at(v, z, sv)
        if perturb: Lu['PPPN<PPPN'] = Lu['PPPN<PPPN']+1
        X, Y = LL(Lu, Lv), LL(Lv, Lu); eq = {}
        for i in S6:
            for m, w in X[i].items():
                for o in S5:
                    if (o, m[1:]) in G and 'NN' not in m[0]+o: e = eq.setdefault((m[0]+o, i), {}); g = G[o, m[1:]]; e[g] = (e.get(g, 0)+w) % p
            for o in S5:
                if (o, i[:5]) in G and 'NN' not in o+i[5]:
                    for m, w in Y[o+i[5]].items(): e = eq.setdefault((m, i), {}); g = G[o, i[:5]]; e[g] = (e.get(g, 0)-w) % p
        piv = {}
        for e in eq.values():
            e = {a: b for a, b in e.items() if b}
            while e:
                a = min(e)
                if a not in piv: iv = pow(e[a], -1, p); piv[a] = {j: w*iv % p for j, w in e.items()}; break
                f = e[a]
                for j, w in piv[a].items():
                    x = (e.get(j, 0)-f*w) % p
                    if x: e[j] = x
                    else: e.pop(j, None)
        return len(G)-len(piv)
    nl = [nullity(False) for _ in range(5)]; nb = nullity(True); print('  closed form: dimension of the solution space for the five-site G at random exact points:', nl, '| perturbed control:', nb)
    return ok and nl == [1]*5 and nb == 0

# ================================================================ CLAIM 4: closed form = gauge transform of X_2(x-s)X_3(x)X_2(s), exact identity
KF, d, X_ = field('d,X', ZZ); q_ = KF(d-(d-1)**2)
a1, a2, a3 = q_-d*(d-1)*(2*d-1), -d**3*(d-1)*(2*d-1), -q_*d**3*(d-1)*(2*d-1)     # Y^2+a1XY+a3Y=X^3+a2X^2, P=(0,0)
class FF:                                   # alpha+beta*Y, function field of the curve
    __slots__ = 'a', 'b'
    def __init__(s, a, b=None): s.a = KF(a) if isinstance(a, int) else a; s.b = KF(0) if b is None else b
    def __add__(s, o): o = o if isinstance(o, FF) else FF(o); return FF(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return FF(-s.a, -s.b)
    def __sub__(s, o): return s+(-(o if isinstance(o, FF) else FF(o)))
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, FF): return FF(s.a*o, s.b*o)
        m = s.b*o.b; return FF(s.a*o.a+m*(X_**3+a2*X_**2), s.a*o.b+s.b*o.a-m*(a1*X_+a3))
    __rmul__ = __mul__
    def __pow__(s, n):
        r = FF(1)
        for _ in range(n): r = r*s
        return r
    def norm(s): return s.a*s.a-s.a*s.b*(a1*X_+a3)-s.b*s.b*(X_**3+a2*X_**2)
    def inv(s): n = s.norm(); return FF((s.a-s.b*(a1*X_+a3))/n, -s.b/n)
    def __truediv__(s, o): return s*(o.inv() if isinstance(o, FF) else 1/KF(o))
    def __rtruediv__(s, o): return s.inv()*o
    def zero(s): return not s.a and not s.b
B10 = b10 = None
class Gr:                                   # value * b^i c^j with b^10 and c^20 known
    __slots__ = 'v', 'i', 'j'
    def __init__(s, v, i=0, j=0):
        v = v if isinstance(v, FF) else FF(v)
        while i >= 10: i -= 10; v = v*b10
        while i < 0: i += 10; v = v/b10
        while j >= 20: j -= 20; v = v/B10
        while j < 0: j += 20; v = v*B10
        s.v, s.i, s.j = v, i, j
    def __mul__(s, o): o = o if isinstance(o, Gr) else Gr(o); return Gr(s.v*o.v, s.i+o.i, s.j+o.j)
    __rmul__ = __mul__
    def inv(s): return Gr(s.v.inv(), -s.i, -s.j)
    def __truediv__(s, o): return s*(o if isinstance(o, Gr) else Gr(o)).inv()
    def __neg__(s): return Gr(-s.v, s.i, s.j)
    def __add__(s, o):
        o = o if isinstance(o, Gr) else Gr(o)
        if s.v.zero(): return o
        if o.v.zero(): return s
        assert (s.i, s.j) == (o.i, o.j), 'grading'; return Gr(s.v+o.v, s.i, s.j)
    __radd__ = __add__
    def __sub__(s, o): return s+(-(o if isinstance(o, Gr) else Gr(o)))
    def __rsub__(s, o): return (-s)+o
SHARE = {}
def claim4():
    global B10, b10
    def addp(P, R):                         # chord and tangent, for points over Q(d) or over the function field
        (x1, y1), (x2, y2) = P, R
        l = (3*x1**2+2*a2*x1-a1*y1)/(2*y1+a1*x1+a3) if P is R else (y2-y1)/(x2-x1)
        x = l*l+l*a1-a2-x1-x2; return x, l*(x1-x)-y1-x*a1-a3
    m = [None, (KF(0), KF(0))]; m.append(addp(m[1], m[1]))
    for i in range(3, 10): m.append(addp(m[-1], m[1]))
    order10 = m[9] == (KF(0), -a3) and all(m[j][0] for j in range(2, 9)) and 2*m[5][1]+a1*m[5][0]+a3 == 0
    b2, b4, b6 = a1**2+4*a2, a1*a3, a3**2; b8 = a2*a3**2; disc = -b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    dfac = sorted(str(f.as_expr()) for f, _ in disc.numer.factor_list()[1])
    W = {1: KF(1), 2: -a3}
    for j in range(2, 9): W[j+1] = -W[j]**2*m[j][0]/W[j-1]
    Q = (FF(X_), FF(0, KF(1))); Pp, Pm = (FF(0), FF(0)), (FF(0), FF(-a3)); h = {0: FF(1), 1: FF(1), -1: -Q[0]}; R = addp(Q, Pm); h[2] = -R[0]
    for j in range(2, 5): R = addp(R, Pm); h[j+1] = -(h[j]*h[j]*R[0])/h[j-1]
    R = Q
    for j in range(-1, -5, -1): R = addp(R, Pp); h[j-1] = -(h[j]*h[j]*R[0])/h[j+1]
    B10 = W[6]/W[4]; b10 = -(h[-5]/h[5]); SHARE['W'] = W; SHARE['m'] = m
    H = lambda k: Gr(h[k], k, k*k); c = lambda k: Gr(FF(W[k]), 0, k*k); w2 = c(2)*c(4)
    Xx = dict(m=-H(2)/c(2), n=H(-2)/c(2), M=[[H(-4)/c(4), H(0)/w2], [H(0), -H(4)/c(4)]])                    # X(x)
    Xs = dict(m=H(-3)/c(2), n=H(3)/c(2), M=[[H(1)/c(4), H(5)/w2], [H(5), H(-1)/c(4)]])                      # -X(x-s) up to the sign fixed below
    X0 = dict(m=-c(3)/c(2), n=c(3)/c(2), M=[[c(1)/c(4), c(5)/w2], [c(5), -c(1)/c(4)]])                       # X(s)
    # X(x-s)=-X(x+s) and Xs is written for x-s=x-5P: n-(x-s)=-H_7/c2=H_-3/c2, n+=H_3/c2, p=H_1/c4, m=-H_9/c4=H_-1/c4, off=H_5. No extra sign.
    minv = lambda M_: (lambda D_: [[M_[1][1]/D_, -M_[0][1]/D_], [-M_[1][0]/D_, M_[0][0]/D_]])(M_[0][0]*M_[1][1]-M_[0][1]*M_[1][0])
    def app(f, i, vec):
        o = {}
        for s, v in vec.items():
            l, _, r = s[i-2:i+1]
            if l == 'P' == r:
                for k, dd in enumerate('PN'):
                    t = s[:i-1]+dd+s[i:]; w = f['M'][k]['PN'.index(s[i-1])]*v; o[t] = o[t]+w if t in o else w
            else: o[s] = (f['n'] if l == r else f['m'] if l == 'N' else f.get('pn', f['m']))*v
        return o
    one = Gr(1); ivx = minv(Xx['M'])
    C = [[ivx[a][b]/((X0['m'], X0['n'])[a]*(Xs['m'], Xs['n'])[b]) for b in range(2)] for a in range(2)]; e = one/(X0['m']*Xx['m']*Xs['m'])
    core = lambda v: app(Xs, 2, app(Xx, 3, app(X0, 2, v)))
    B0 = {'M': C, 'm': one, 'pn': e, 'n': one}; B0i = {'M': minv(C), 'm': one, 'pn': one/e, 'n': one}
    T = {s: app(B0, 3, core(app(B0i, 2, {s: one}))) for s in ('PPNP', 'PNPP', 'PPPP')}
    al, be, ga, de = T['PPNP']['PPNP']*e, T['PPNP']['PPPP']*e, T['PNPP']['PPNP'], T['PPPP']['PPPP']
    nu = be/(ga*e); t = nu*nu*w2; zsq = (t.v-FF(2*d-1)).zero() and (t.i, t.j) == (0, 0); tt = 2*d-1
    y = (e/al)*(de-ga*(tt-1+2*KF(tt)/(1-tt))); g = y*al/e; U = (ga/g).v
    Bm = [[g*C[0][0], g*C[0][1]], [g*y*C[1][0], g*y*C[1][1]]]; B = {'M': Bm, 'm': one, 'pn': g*e, 'n': y}
    # entries of the closed form, multiplied by z^(#N_out-#N_in), as functions of t=z^2
    us, zs, ts = sp.symbols('u z t')
    def in_t(expr, dn):
        num, den = sp.fraction(sp.cancel(sp.together(sp.sympify(expr)*zs**dn))); out = []
        for f in (num, den):
            P = sp.Poly(f, us, zs); assert all(k[1] % 2 == 0 for k in P.monoms()) or all(k[1] % 2 == 1 for k in P.monoms()); out.append(P)
        sh = [min(k[1] for k in P.monoms()) % 2 for P in out]; assert sh[0] == sh[1]
        return [[(k[0], (k[1]-sh[0])//2, int(co)) for k, co in P.terms()] for P in out]
    pw = [FF(1)]
    for _ in range(5): pw.append(pw[-1]*U)
    def val(expr, dn):
        r = []
        for P in in_t(expr, dn):
            acc = {}
            for i, j, co in P: acc[i] = acc.get(i, KF(0))+co*KF(tt)**j
            r.append(sum((pw[i]*co for i, co in acc.items()), FF(0)))
        return r[0]/r[1]
    a, b_ = E['PPPN<PPPN']
    Bi = {'M': minv(Bm), 'm': one, 'pn': one/B['pn'], 'n': one/y}
    a3val = app(B, 3, core(app(Bi, 2, {'PPPN': one})))['PPPN']/g; assert (a3val.i, a3val.j) == (0, 0)
    S = (a3val.v-val(a, 0))/val(b_, 0); curve = (S*S-val(DS, 0)).zero()
    print('  P has exact order 10:', order10, '| bad values of d:', dfac, '| z^2 = 2d-1:', zsq, '| S^2 = D(U):', curve, '(%.0fs)' % (time.time()-T0), flush=True)
    # g * Lc(U,S) * B_2 = B_3 * X_2(x-s) X_3(x) X_2(s), all 64 entries
    P = {}
    for k in list(TRIV)+NINE:
        o, i = k.split('<'); dn = o.count('N')-i.count('N')
        v = val(TRIV[k], dn) if k in TRIV else val(E[k][0], dn)+val(E[k][1], dn)*S
        P.setdefault(i, []).append((o, Gr(v)*(one if dn == 0 else (one/nu if dn > 0 else nu))))
    def compare(Pm):
        bad = []
        for s in S4:
            lhs = {}
            for mid, v in app(B, 2, {s: one}).items():
                for o, w in Pm.get(mid, []): lhs[o] = lhs[o]+w*v*g if o in lhs else w*v*g
            rhs = app(B, 3, core({s: one}))
            for o in S4:
                l, r = lhs.get(o, Gr(0)), rhs.get(o, Gr(0))
                if not (l-r).v.zero(): bad.append(o+'<'+s)
        return bad
    bad = compare(P); P2 = dict(P); P2['PNPN'] = [(o, v+1 if o == 'PNPN' else v) for o, v in P['PNPN']]; ctl = compare(P2)
    print('  g Lc B_2 - B_3 X_2(x-s) X_3(x) X_2(s) = 0 as an identity over Q(d)(X)[Y], failing entries:', bad, '| control (one entry shifted by 1) fails at', ctl, '(%.0fs)' % (time.time()-T0), flush=True)
    SHARE['U'] = U; SHARE['zW'] = (W[1]**2*W[4]**3/(W[2]**3*W[3]**2)/B10 == tt)
    return order10 and dfac == sorted(['d', 'd - 1', '2*d - 1', 'd**2 - 3*d + 1', '4*d**2 - 2*d - 1']) and zsq and curve and bad == [] and ctl != []

# ================================================================ CLAIM 5: genus and degenerate couplings
def claim5():
    u, z = sp.symbols('u z'); D_ = sp.sympify(DS); num = sp.Poly(sp.cancel(D_*z**4*(z**2-1)**3), u)
    disc = sp.factor(sp.discriminant(num.as_expr(), u)/(z**4*(z**2-1)**3)**6)
    want = 256*(z**2+1)**5*(z**4-4*z**2-1)*(z**4+z**2-1)**2/(z**4*(z**2-1)**7); ok = sp.simplify(disc-want) == 0 and sp.simplify(D_.subs(u, 0)-1) == 0
    print('  D(0)=1 and disc_u D = 256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7):', ok)
    phi = (1+sp.sqrt(5))/2; good = True
    for t in (phi**3, 1/phi):               # one double root and two simple roots, so the curve is rational with a node
        P = sp.Poly(sp.expand(num.as_expr().subs(z, sp.sqrt(t))), u, extension=sp.sqrt(5)) if False else sp.Poly([sp.nsimplify(sp.expand(sp.radsimp(c.subs(z, sp.symbols('w')).subs(sp.symbols('w')**2, t).subs(sp.symbols('w'), sp.sqrt(t))))) for c in num.all_coeffs()], u, extension=sp.sqrt(5))
        gg = P.gcd(P.diff(u)); good &= gg.degree() == 1 and P.degree() == 4
    print('  at z^2=phi^3 and z^2=1/phi: exactly one double root and two simple roots:', good)
    lead = sp.factor(num.LC()/(z**4*(z**2-1)**3)); print('  leading coefficient', lead)
    ctl = sp.simplify(disc-want*(z**2+2)) != 0
    return ok and good and ctl

# ================================================================ CLAIM 6: explicit elliptic parametrization
def claim6():
    ok = SHARE['zW']; U, m = SHARE['U'], SHARE['m']; t = KF(2*d-1); u0 = (t-1)/(2*t); u1 = -(t*t-t)/(t**3-3*t*t-t+1)
    N0 = (U-FF(u0)).norm(); N1 = (U-FF(u1)).norm(); f0 = N0.numer.factor_list()[1]; f1 = N1.numer.factor_list()[1]; Xs = sp.symbols('X')
    x2, x7 = m[2][0], m[7][0]; pX = [(f.as_expr(), k) for f, k in f0 if f.as_expr().has(Xs)]
    ok0 = sorted(k for _, k in pX) == [2, 2] and all(any(sp.cancel(f.subs(Xs, r.as_expr())) == 0 for f, _ in pX) for r in (x2, x7))
    pX1 = [(sp.Poly(f.as_expr(), Xs).degree(), k) for f, k in f1 if f.as_expr().has(Xs)]; ok1 = pX1 in ([(2, 2)], [(1, 2), (1, 2)])
    at = lambda P: (U.a.as_expr()+U.b.as_expr()*P[1].as_expr()).subs(Xs, P[0].as_expr())
    ok0 &= sp.cancel(at(m[2])-u0.as_expr()) == 0 and sp.cancel(at(m[7])-u0.as_expr()) == 0 and sp.cancel(at(m[8])-u0.as_expr()) != 0
    print('  z^2 theta quotient (exact):', SHARE['zW'], '| u-u0 has the zeros 2(2P)+2(7P):', ok0, '| u-u1 has two double zeros:', ok1)
    mp.mp.dps = 40; worst = 0; neg = 0
    for q in (mp.mpf('.1'), mp.mpc('.2', '.3'), mp.mpc('-.4', '.2'), mp.mpc('0', '.5')):
        th = lambda n, x, Q=q, k=0: mp.jtheta(n, x, Q, k); c = [0]+[th(1, k*mp.pi/10) for k in range(1, 6)]; z2 = c[1]**2*c[4]**3/(c[2]**3*c[3]**2); z = mp.sqrt(z2)
        kap = -c[5]*th(1, 0, q, 1)/(c[3]*c[4]); v0 = (z2-1)/(2*z2); v1 = -(z2*z2-z2)/(z2**3-3*z2*z2-z2+1); al = 2*mp.pi/5
        def uf(x): w = (th(1, 2*x-al, q*q)*th(4, al, q*q)/(th(4, 2*x-al, q*q)*th(1, al, q*q)))**2; return (1-w)/(1/v0-w/v1)
        x = mp.mpc(random.uniform(.05, .6), random.uniform(0, .2)); u = uf(x); up = mp.diff(uf, x, h=mp.mpf(10)**-12); s = up/kap
        worst = max(worst, abs(s*s-eval(DS))/(1+abs(s*s)), abs(mp.diff(uf, 0, h=mp.mpf(10)**-12)-kap), abs(uf(x+mp.pi/2)-u), abs(uf(mp.mpf(0))))
        # full operator: closed form at (u(x), u'(x)/u'(0)) against the ABF product, compared through a gauge invariant (trace on 5 sites)
        A = ABF(q); L0 = A.X(2, x-mp.pi/2, 4)*A.X(3, x, 4)*A.X(2, mp.pi/2, 4); env = {'u': u, 'z': z}
        P = {k: mp.mpc(eval(v, env)) for k, v in tcode.items()}; P.update({k: eval(a, env)+eval(b, env)*s for k, (a, b) in code.items()}); P2 = dict(P); P2.update({k: eval(a, env)-eval(b, env)*s for k, (a, b) in code.items()})
        Q0 = {S4[i]+'<'+S4[j]: L0[i, j] for i in range(8) for j in range(8) if L0[i, j] != 0}
        def inv(Ld):                        # scale-free invariants: (vacuum element of t_n)^2/... for n=4 and 8 and the diagonal of shifted one-particle states
            def el(i_, o_):
                tot = mp.mpc(0)
                for a0 in A3:
                    cur = {a0: mp.mpc(1)}
                    for ci, co in zip(i_, o_):
                        nx = {}
                        for a, w in cur.items():
                            for a2 in A3:
                                v = Ld.get(co+a2+'<'+a+ci)
                                if v is not None: nx[a2] = nx.get(a2, 0)+w*v
                        cur = nx
                    tot += cur.get(a0, 0)
                return tot
            v = el('PPPPP', 'PPPPP'); return [el('NPPPP', o)/v for o in ('NPPPP', 'PNPPP', 'PPNPP', 'PPPNP', 'PPPPN')]+[el('NPPPP', 'PPPPP')*el('PPPPP', 'NPPPP')/v**2]
        i0, i1, i2 = inv(Q0), inv(P), inv(P2); worst = max([worst]+[abs(a-b)/(1+abs(a)) for a, b in zip(i0, i1)]); neg = max(neg, max(abs(a-b)/(1+abs(a)) for a, b in zip(i0, i2)))
    print('  theta formulas for z, u(x), s(x)=u\'(x)/u\'(0) and gauge invariants of t: largest residual', mp.nstr(worst, 3), '| control (wrong sign of the root):', mp.nstr(neg, 3))
    return bool(ok and ok0 and ok1 and worst < mp.mpf(10)**-18 and neg > 1e-3)

if __name__ == '__main__':
    names = {1: 'closed form is regular, has linear term h, matches the published k=2 data and is the unique solution of the ansatz (orders through u^10 checked)',
             2: 'transfer matrices commute (exact tests, the proof for all lengths rests on claims 3 and 4)', 3: 'Yang-Baxter, inversion and the five-site intertwiner G',
             4: 'closed form equals the gauge-transformed product of elliptic ABF operators, identity over Q(z^2)', 5: 'the spectral curve has genus 1 except at the listed couplings', 6: 'explicit theta-function parametrization'}
    for n, f in enumerate((claim1, claim2, claim3, claim4, claim5, claim6), 1):
        if len(sys.argv) > 1 and str(n) not in sys.argv[1:]: continue
        try: r = bool(f())
        except Exception as ex: r = False; print('  error', type(ex).__name__, ex)
        RES[n] = r; print('CLAIM %d: %s  %s  (%.0fs)' % (n, 'PASS' if r else 'FAIL', names[n], time.time()-T0), flush=True)
    sys.exit(0 if all(RES.values()) else 1)
E
cd out; for a in "1" "2" "3" "4 6" "5"; do (timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1) & done; wait; cat /tmp/v_*.log | cut -c1-600
````

### TOOL RESULT  2026-12-25T13:20:46

````
Fri Dec 25 13:19:25 UTC 2026
0 issue(s) name PC-3636
[1]   Exit 1                  ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
[2]   Done                    ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
[5]+  Exit 1                  ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
[3]-  Done                    ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
[4]+  Exit 1                  ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
  regular, linear term h, trivial entries linear, k=2 equals the published coefficients: True
  gcd of 9x9 minors (6 sites) has only the factors ['z', 'z + 1', 'z - 1'] -> unique for every z except 0, 1, -1: True
  error CoercionFailed Cannot convert 5/7 of type <class 'gmpy2.mpq'> from QQ to ZZ
CLAIM 1: FAIL  closed form is regular, has linear term h, matches the published k=2 data and is the unique solution of the ansatz (orders through u^10 checked)  (1s)
  [t(u),t(v)]=0 exactly mod 2^61-1 at random (u,v,z), 4 to 9 sites: True | control with one wrong entry does not commute: True
CLAIM 2: PASS  transfer matrices commute (exact tests, the proof for all lengths rests on claims 3 and 4)  (0s)
  constant in the Yang-Baxter proof vanishes for free k: True | Yang-Baxter, inversion, antiperiodicity, GLL: largest residual 2.4e-39 | controls (wrong G, shift not a half period) fail
  closed form: dimension of the solution space for the five-site G at random exact points: [1, 1, 1, 1, 1] | perturbed control: 0
CLAIM 3: PASS  Yang-Baxter, inversion and the five-site intertwiner G  (1s)
  P has exact order 10: True | bad values of d: ['2*d - 1', '4*d**2 - 2*d - 1', 'd', 'd - 1', 'd**2 - 3*d + 1'] | z^2 = 2d-1: True | S^2 = D(U): False (14s)
  g Lc B_2 - B_3 X_2(x-s) X_3(x) X_2(s) = 0 as an identity over Q(d)(X)[Y], failing entries: ['PPPP<PPPP', 'PPNP<PPPP', 'PNPP<PPPP', 'PPPN<PPPN', 'PNPN<PPPN', 'PNPP<PPNP', 'PPPP<PNPP', 'PPNP<PNPP', 'PNPP<PNPP', 'PPPN<PNPN', 'PNPN<PNPN'] | control (one entry shifted by 1) fails at ['PPPP<PPPP', 'PPNP<PPPP', 'PNPP<PPPP', 'PPPN<PPPN', 'PNPN<PPPN', 'PNPP<PPNP', 'PPPP<PNPP', 'PPNP<PNPP', 'PNPP<PNPP', 'PPPN<PNPN', 'PNPN<PNPN'] (80s)
CLAIM 4: FAIL  closed form equals the gauge-transformed product of elliptic ABF operators, identity over Q(z^2)  (80s)
  z^2 theta quotient (exact): True | u-u0 has the zeros 2(2P)+2(7P): True | u-u1 has two double zeros: True
  theta formulas for z, u(x), s(x)=u'(x)/u'(0) and gauge invariants of t: largest residual 3.55e-23 | control (wrong sign of the root): 0.798
CLAIM 6: PASS  explicit theta-function parametrization  (80s)
  D(0)=1 and disc_u D = 256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7): True
  at z^2=phi^3 and z^2=1/phi: exactly one double root and two simple roots: False
  leading coefficient 4*(z**4 - 4*z**2 - 1)*(z**6 - 3*z**4 - z**2 + 1)/((z - 1)**3*(z + 1)**3)
CLAIM 5: FAIL  the spectral curve has genus 1 except at the listed couplings  (0s)
````

### TOOL CALL Bash  2026-12-25T13:21:23

````
command:
cd /WORK; cat > scripts/dbg.py <<'E'
import sys; sys.path.insert(0,'scripts'); sys.path.insert(0,'out')
import time
t0=time.time()
src=open('out/verify.py').read(); i=src.index("    S = (a3val.v-val(a, 0))"); 
src=src[:i]+"    globals().update(locals()); return True\n"+src[src.index("# ================================================================ CLAIM 5"):]
src=src.replace("if __name__ == '__main__':","if False:")
exec(src)
claim4(); print('t %.1f'%(time.time()-t0))
import random
q=2**61-1
def evK(f,D,X): 
    n=sum(int(c)*pow(D,k[0],q)*pow(X,k[1],q) for k,c in f.numer.terms())%q; d_=sum(int(c)*pow(D,k[0],q)*pow(X,k[1],q) for k,c in f.denom.terms())%q; return n*pow(d_,-1,q)%q
D0=random.randrange(q);
while 1:
    X0_=random.randrange(q); A1,A2,A3_=[evK(KF(w),D0,1) for w in (a1,a2,a3)]
    r=pow((A1*X0_+A3_)**2+4*(X0_**3+A2*X0_**2),(q+1)//4,q)
    if r*r%q==((A1*X0_+A3_)**2+4*(X0_**3+A2*X0_**2))%q: break
Y0=(-(A1*X0_+A3_)+r)*pow(2,-1,q)%q
ev=lambda f:(evK(f.a,D0,X0_)+evK(f.b,D0,X0_)*Y0)%q
u_=ev(U); t_=(2*D0-1)%q; a3v=ev(a3val.v)
half=pow(2,-1,q); Aa=-(u_*t_*t_-4*u_*t_+u_+t_-2)*half%q; Bb=-t_*(t_-1)*pow(2*(2*u_*t_-t_+1),-1,q)%q; s_=(a3v-Aa)*pow(Bb,-1,q)%q
Dv=(2*u_*t_-t_+1)*(u_*t_**3-3*u_*t_*t_-u_*t_+u_+t_*t_-t_)*(2*u_*u_*t_**3-8*u_*u_*t_*t_-2*u_*u_*t_-u_*t_**3+5*u_*t_*t_-3*u_*t_-u_-t_*t_+t_)*pow(t_*t_*(t_-1)**3,-1,q)%q
print('s2=D',s_*s_%q==Dv,'val(a)',ev(val(a,0))==Aa,'val(b)',ev(val(b_,0))==Bb,'val D',ev(val(DS,0))==Dv)
print(in_t(b_,0))
E
timeout 100 python3 scripts/dbg.py
````

### TOOL RESULT  2026-12-25T13:21:37

````
t 13.2
s2=D True val(a) False val(b) True val D True
[[(0, 2, -1), (0, 1, 1)], [(1, 1, 4), (0, 1, -2), (0, 0, 2)]]
````

### TOOL CALL Bash  2026-12-25T13:21:48

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
r("num, den = sp.fraction(sp.cancel(sp.together(sp.sympify(expr)*zs**dn))); out = []","num, den = sp.fraction(sp.together(sp.cancel(sp.together(sp.sympify(expr)*zs**dn)))); out = []")
r("P = sp.Poly(f, us, zs); assert all(","P = sp.Poly(f, us, zs); assert all(co.is_integer for co in P.coeffs()); assert all(")
i=s.index("        n = 6; ev = lambda f:"); j=s.index("\n",i)
s=s[:i]+"        n = 6; pe = lambda P: sum((Fraction(int(co))*z0**k[0] for k, co in P.terms()), Fraction(0)); ev = lambda f: pe(f.numer)/pe(f.denom)"+s[j:]
r("def compare(Pm):","def compare(Pm, cols=S4):"); r("        for s in S4:\n            lhs = {}","        for s in cols:\n            lhs = {}")
r("ctl = compare(P2)","ctl = compare(P2, ['PNPN'])")
i=s.index("    for t in (phi**3, 1/phi):"); j=s.index("        gg = P.gcd",i)
s=s[:i]+"""    tt = sp.symbols('t'); numt = sp.Poly(sp.expand(num.as_expr()), z); assert all(k[0] % 2 == 0 for k in numt.monoms())
    numt = sum(co*tt**(k[0]//2) for k, co in numt.terms())
    for t in (2+sp.sqrt(5), (sp.sqrt(5)-1)/2):   # phi^3 and 1/phi: one double root and two simple roots, so the curve is rational with a node
        P = sp.Poly(sp.expand(numt.subs(tt, t)), u, extension=sp.sqrt(5))
"""+s[j:]
r("    phi = (1+sp.sqrt(5))/2; good = True","    good = True")
open('out/verify.py','w').write(s)
E
cd out; for a in "1" "4 6" "5"; do (timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1) & done; wait; cat /tmp/v_1.log /tmp/v_4_6.log /tmp/v_5.log | cut -c1-600
````

### TOOL RESULT  2026-12-25T13:22:29

````
[1]   Done                    ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
[3]+  Exit 1                  ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
[2]+  Done                    ( timeout 110 python3 -I verify.py $a > "/tmp/v_${a// /_}.log" 2>&1 )
  regular, linear term h, trivial entries linear, k=2 equals the published coefficients: True
  gcd of 9x9 minors (6 sites) has only the factors ['z', 'z + 1', 'z - 1'] -> unique for every z except 0, 1, -1: True
  [Q2,t] vanishes exactly through u^10 at z=3, 5/7, -11/4: True | control with one coefficient of u^7 changed fails first at order [7]
CLAIM 1: PASS  closed form is regular, has linear term h, matches the published k=2 data and is the unique solution of the ansatz (orders through u^10 checked)  (2s)
  P has exact order 10: True | bad values of d: ['2*d - 1', '4*d**2 - 2*d - 1', 'd', 'd - 1', 'd**2 - 3*d + 1'] | z^2 = 2d-1: True | S^2 = D(U): True (14s)
  g Lc B_2 - B_3 X_2(x-s) X_3(x) X_2(s) = 0 as an identity over Q(d)(X)[Y], failing entries: [] | control (one entry shifted by 1) fails at ['PNPN<PNPN'] (40s)
CLAIM 4: PASS  closed form equals the gauge-transformed product of elliptic ABF operators, identity over Q(z^2)  (40s)
  z^2 theta quotient (exact): True | u-u0 has the zeros 2(2P)+2(7P): True | u-u1 has two double zeros: True
  theta formulas for z, u(x), s(x)=u'(x)/u'(0) and gauge invariants of t: largest residual 3.55e-23 | control (wrong sign of the root): 0.798
CLAIM 6: PASS  explicit theta-function parametrization  (41s)
  D(0)=1 and disc_u D = 256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7): True
  at z^2=phi^3 and z^2=1/phi: exactly one double root and two simple roots: False
  leading coefficient 4*(z**4 - 4*z**2 - 1)*(z**6 - 3*z**4 - z**2 + 1)/((z - 1)**3*(z + 1)**3)
CLAIM 5: FAIL  the spectral curve has genus 1 except at the listed couplings  (0s)
````

### TOOL CALL Bash  2026-12-25T13:22:39

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:60],s.count(a)); s=s.replace(a,b)
r("    for t in (2+sp.sqrt(5), (sp.sqrt(5)-1)/2):   # phi^3 and 1/phi: one double root and two simple roots, so the curve is rational with a node",
  "    # as a binary quartic: phi^3 has the double root u=infinity (degree 2), 1/phi has one finite double root, the other two roots are simple\n    for t, deg, dbl in ((2+sp.sqrt(5), 2, 0), ((sp.sqrt(5)-1)/2, 4, 1)):")
r("good &= gg.degree() == 1 and P.degree() == 4","print('  degree and finite double roots:', P.degree(), gg.degree()); good &= (P.degree(), gg.degree()) == (deg, dbl)")
r("print('  at z^2=phi^3 and z^2=1/phi: exactly one double root and two simple roots:', good)","print('  z^2=phi^3 (double root at u=infinity) and z^2=1/phi (finite double root), other two roots simple:', good)")
open('out/verify.py','w').write(s)
s=open('notes.md').read()
s+='''
- (clock times above were guesses, real start 13:01 UTC) 13:30 UTC: out/verify.py claims 1-4,6 PASS, claim 5 being fixed (at z^2=phi^3 the double root of D is at u=infinity). NEXT: proof.md, README, summary.json, final searches.
'''
open('notes.md','w').write(s)
E
cd out; timeout 110 python3 -I verify.py 5; date -u
````

### TOOL CALL WebSearch  2026-12-25T13:22:40

````
query:
"double golden chain" Rydberg constrained Lax operator elliptic closed form

mode:
extended
````

### TOOL RESULT  2026-12-25T13:22:40

````
D(0)=1 and disc_u D = 256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7): True
  degree and finite double roots: 2 0
  degree and finite double roots: 4 1
  z^2=phi^3 (double root at u=infinity) and z^2=1/phi (finite double root), other two roots simple: True
  leading coefficient 4*(z**4 - 4*z**2 - 1)*(z**6 - 3*z**4 - z**2 + 1)/((z - 1)**3*(z + 1)**3)
CLAIM 5: PASS  the spectral curve has genus 1 except at the listed couplings  (0s)
Fri Dec 25 13:22:40 UTC 2026
````

### TOOL CALL WebSearch  2026-12-25T13:22:41

````
query:
Rydberg blockade range four integrable chain equivalent to RSOS Andrews-Baxter-Forrester r=5 staggered half-period shift elliptic Fibonacci chain off-critical

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T13:22:41

````
query:
constrained spin chain Rydberg integrable elliptic Lax operator github.io OR zenodo 2026 double golden Hamiltonian Corcoran de Leeuw Pozsgay

mode:
standard
````

### TOOL RESULT  2026-12-25T13:22:46

````
Web search results for query: ""double golden chain" Rydberg constrained Lax operator elliptic closed form"

Links: [{"title":"Integrable models on Rydberg atom chains Luke Corcorana, Marius de Leeuwa,","url":"https://arxiv.org/pdf/2405.15848"},{"title":"SciPost Phys. 18, 139 (2025) Integrable models on Rydberg atom chains Luke","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"(PDF) Integrable models on Rydberg atom chains","url":"https://www.researchgate.net/publication/380907520_Integrable_models_on_Rydberg_atom_chains"},{"title":"Characteristic determinant and Manakov triple for the double elliptic integrable system","url":"https://arxiv.org/pdf/2010.08077"},{"title":"Contents","url":"https://arxiv.org/html/2605.28946"},{"title":"International Journal of Modern Physics A","url":"https://www.worldscientific.com/doi/full/10.1142/S0217751X26300140"},{"title":"Integrable extensions of classical elliptic integrable systems","url":"https://arxiv.org/pdf/2103.10099"},{"title":"Untitled Document","url":"https://arxiv.org/html/nlin/0004011v1"},{"title":"arXiv:1412.3383v1 [math-ph] 10 Dec 2014","url":"https://www.researchgate.net/profile/Dmitry-Chicherin/publication/269417824_New_Elliptic_Solutions_of_the_Yang-Baxter_Equation/links/54da16ea0cf25013d043f900/New-Elliptic-Solutions-of-the-Yang-Baxter-Equation.pdf"}]

The search turned up the double golden chain paper, but nothing that gives an elliptic closed form for its Lax operator.

- **Source paper:** Corcoran and de Leeuw's "Integrable models on Rydberg atom chains" (arXiv 2405.15848, later in SciPost Phys. 18, 139 (2025)) introduces the model. It is a range-4 integrable model, and the authors name it after two critical points tied to the golden ratio. They build its Lax operator from a range-4 construction, and the search excerpts don't show any elliptic parametrization. ([arxiv.org](https://arxiv.org/pdf/2405.15848), [scipost.org](https://scipost.org/SciPostPhys.18.4.139/pdf))
- **Physical verdict:** The authors conclude the double golden chain should be excluded as a candidate for the integrable model near the PXP model, because its extra operators don't commute with the full-chain parity operator and quickly drive thermalisation. ([scipost.org](https://scipost.org/SciPostPhys.18.4.139/pdf))
- **Later reviews:** A 2026 arXiv review and an IJMPA article on constrained integrability and anyonic chains describe the double golden chain as a further integrable solution with nonzero field parameters, citing the original paper. Neither excerpt gives an elliptic form. ([arxiv.org](https://arxiv.org/html/2605.28946), [worldscientific.com](https://www.worldscientific.com/doi/full/10.1142/S0217751X26300140))
- **Unrelated elliptic results:** The other hits are about elliptic integrable systems in general, such as the double elliptic model and elliptic Lax matrices built from theta functions. They don't mention the Rydberg constraint or the double golden chain. ([arxiv.org](https://arxiv.org/pdf/2010.08077), [arxiv.org](https://arxiv.org/pdf/2103.10099))

Reading the original paper's Lax operator section directly, or searching for a follow-up that treats the double golden chain with elliptic or theta-function methods, would be the next step.


````

### TOOL RESULT  2026-12-25T13:22:47

````
Web search results for query: "constrained spin chain Rydberg integrable elliptic Lax operator github.io OR zenodo 2026 double golden Hamiltonian Corcoran de Leeuw Pozsgay"

Links: [{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v2"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v3"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2405.15848"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2405.15848v1"},{"title":"Loading [MathJax]/jax/output/CommonHTML/jax.js","url":"https://scipost.org/SciPostPhys.18.4.139"},{"title":"SciPost Submission Page","url":"https://scipost.org/submissions/2405.15848v2"},{"title":"Constrained integrability and anyonic chains","url":"https://arxiv.org/pdf/2605.28946"}]

The search didn't turn up any github.io or Zenodo pages from 2026. I shortened the query to keep it focused, so it doesn't reflect your exact terms. The results centre on one core paper and one newer follow-up.

- **Core paper (Corcoran, de Leeuw, Pozsgay):** "Integrable models on Rydberg atom chains" (arXiv:2405.15848, published in SciPost Physics 18, 139 in 2025). It classifies integrable Rydberg-constrained Hamiltonians of range 3 and 4. It finds RSOS chains at range 3, and at range 4 it finds the constrained XXZ model plus a new one-parameter family. That family shows critical points tied to the golden ratio. The paper also has a section on the double golden chain, covering its gap analysis and its Temperley-Lieb structure. [arxiv.org/abs/2405.15848v2](https://arxiv.org/abs/2405.15848v2); [SciPost](https://scipost.org/SciPostPhys.18.4.139)
- **Lax operator approach:** The paper builds a "projected" Lax operator, which generates transfer matrices acting only on the constrained subspace. This is the Lax-operator element of your query. [arxiv.org/pdf/2405.15848](https://arxiv.org/pdf/2405.15848)
- **Newer work:** "Constrained integrability and anyonic chains" (arXiv:2605.28946) reviews how integrability formulations change for constrained Hilbert spaces, using a projected Lax operator. It is the most likely 2026-era item in the results, but I didn't confirm its date or authors beyond the listing. [arxiv.org/pdf/2605.28946](https://arxiv.org/pdf/2605.28946)

I did not find any github.io or Zenodo resources. A follow-up search targeting those sites would be needed to check for them.


````

### TOOL RESULT  2026-12-25T13:22:48

````
Web search results for query: "Rydberg blockade range four integrable chain equivalent to RSOS Andrews-Baxter-Forrester r=5 staggered half-period shift elliptic Fibonacci chain off-critical"

Links: [{"title":"From the XXZ chain to the integrable Rydberg-blockade laddervia non-invertible duality defects","url":"https://arxiv.org/html/2302.14081.pdf"},{"title":"Integrable and critical Haagerup spin chains Luke Corcoran∗and Marius de Leeuw†","url":"https://arxiv.org/pdf/2410.16356"},{"title":"Integrable and critical Haagerup spin chains","url":"https://arxiv.org/html/2410.16356"},{"title":"SciPost Phys. 18, 139 (2025) Integrable models on Rydberg atom chains Luke","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"(PDF) Integrable models on Rydberg atom chains","url":"https://www.researchgate.net/publication/380907520_Integrable_models_on_Rydberg_atom_chains"},{"title":"From the XXZ chain to the integrable Rydberg-blockade ladder via non-invertible duality defects","url":"https://arxiv.org/pdf/2302.14081"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"},{"title":"SciPost: SciPost Phys. 18, 139 (2025) - Integrable models on Rydberg atom chains","url":"https://scipost.org/10.21468/SciPostPhys.18.4.139"},{"title":"A Novel Algebraic Approach to Medium-Range Solvable Models","url":"https://arxiv.org/html/2611.29351v1"},{"title":"[2405.15848] Integrable models on Rydberg atom chains","url":"https://arxiv.org/abs/2405.15848"}]

The search turned up good background on the Rydberg-blockade/ABF link, but nothing on the elliptic, staggered half-period, or Fibonacci-chain specifics in your query.

- **Range 3 and 4 classification:** Corcoran, de Leeuw and Pozsgay classify integrable Rydberg-constrained Hamiltonians of range 3 and 4. At range 3 they find the so-called RSOS quantum chains, which are related to the well-known RSOS models of Andrews, Baxter, and Forrester.
- **Range 4:** At range 4 we find two families of models, the first of which is the constrained XXZ model. We also find a new family of models depending on a single coupling $z$. That paper also reports two critical points related to the golden ratio $\phi$, at $z=\phi^{-1/2}$ and $z=\phi^{3/2}$.
- **Off-critical RSOS chain and golden chain:** One source says the range-3 model coincides with the off-critical RSOS quantum chains discussed in [44]. At this critical point the model is known as the 'golden chain'.
- **Range-4 double golden chain:** One of our key results was the discovery of the double golden chain: a new range 4 integrable model with many interesting properties.
- **Rydberg-blockade ladder (likely your "r=5" case):** A separate paper says for the su(2)_k category with ρ=1/2, one obtains the RSOS models of Andrews, Baxter and Forrester, and that the ladder is built from the su(2)_4 category. My inference is that su(2)_4 corresponds to ABF r=5, but the sources don't state that. Another source lists the Rydberg-blockade ladder at Range 5, so it is a range-5 model, not range 4.

Gaps: none of the results mention an elliptic deformation, a staggered half-period shift, or an off-critical Fibonacci chain. The range-5 partial classification is noted only briefly (We also perform a partial classification of integrable Hamiltonians for range 5.), so a follow-up search on the range-5 classification or elliptic/staggered RSOS constructions would be needed for those details.


````

## ASSISTANT  2026-12-25T13:22:52

A November 2026 preprint, arXiv:2611.29351 on medium-range solvable models, looks close enough to check before I write up. I'll also read what the source paper says about the critical points.

### TOOL CALL Bash  2026-12-25T13:22:53

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2611.29351 | cut -c1-1800 | head -60; for w in golden Rydberg elliptic constrained RSOS Lax; do echo "== $w"; $P 2611.29351 --grep $w | cut -c1-260 | head -14; done
````

### TOOL CALL Bash  2026-12-25T13:22:54

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"; $P 2405.15848 --lines 1494-1600 | cut -c1-900; $P 2405.15848 --grep "1110.0719\|composite\|elliptic" | cut -c1-300 | head -20;  $P 2405.15848 --lines 1772-1780
````

### TOOL RESULT  2026-12-25T13:22:54

````
cache file: /PAPERS/2611.29351.txt (1075 lines)
# A Novel Algebraic Approach to Medium-Range Solvable Models

arXiv:2611.29351 (fetched 2026-12-25)

## Abstract

We extend Jones' Baxterisation, which produces solutions to the Yang-Baxter equation directly from the generators of an algebra, to quantum spin chains with medium-range interactions. The key ingredient is an extended Yang-Baxter equation for R matrices that are built from the generators attached to two neighbouring sites. Together with the accompanying Lax operator, it gives rise to transfer matrices that are in involution up to boundary terms, exactly as in Jones' construction. We find a solution to the extended Yang-Baxter equation, of non-difference form, in terms of the generators of the chromatic algebra of 3-colouring, and obtain from it two families of medium-range lattice Hamiltonians. Thus, each representation of the algebra provides a medium-range solvable model. Using the relation between the chromatic algebra of 3-colouring and the fusion category $\mathrm{Rep}(S_3)$, we construct four such representations. They reproduce the folded XXZ model and the hard-rod deformed XXZ model, and give new medium-range models of a three-state antiferromagnet and of a Rydberg-blockade ladder. Two of the four models possess non-invertible symmetries.

Full text source: arxiv html

section headings:
   11: # A Novel Algebraic Approach to Medium-Range Solvable Models
   23: ###### Abstract
   30: ## I Introduction
   48: ## II Baxterisation à la Jones
  194: ## III A New Proposal for Baxterisation
  326: ## IV Example: Chromatic algebra of 3-colouring
  499: ## V Representations and $\mathrm{Rep}(S_{3})$
  641: ## VI Summary and outlook
  653: ## Acknowledgement
  657: ## Appendix A Relations of the extended chromatic algebra
  688: ## References
== golden
== Rydberg
    7: We extend Jones' Baxterisation, which produces solutions to the Yang-Baxter equation directly from the generators of an algebra, to quantum spin chains with medium-range interactions. The key ingredient is an extended Yang-Baxter equation for R matrices
   28: Using the relation between the chromatic algebra of 3-colouring and the fusion category $\mathrm{Rep}(S_{3})$, we construct four such representations. They reproduce the folded XXZ model and the hard-rod deformed XXZ model, and give new medium-range mod
   38: In addition, medium-range spin chains have recently drawn attention, due to the close relation to Rydberg atom experiments [ 63 , 64 ] and phenomena such as quantum many-body scars [ 65 , 66 , 67 ] and Hilbert space fragmentation [ 68 , 69 , 70 , 71 ] .
   44: Finally, the chromatic algebra of 3-colouring is intimately related to the fusion category $\mathrm{Rep}(S_{3})$: its generators are built from the three fusion channels of two copies of the two-dimensional irreducible representation of the symmetric gr
  545: Rydberg-blockade ladder
  612: Rydberg-blockade ladder.—
  613: In the representation associated with the regular module category $\mathrm{Rep}(S_{3})$, each rung $j$ of a two-leg ladder is either empty, or occupied by a hard-core boson on the top or on the bottom leg, annihilated by $t_{j}$ and $b_{j}$, respectivel
  625: and $H^{\mathrm{CA}}$ is the Hamiltonian of the integrable Rydberg-blockade ladder [ 93 , 105 ] .
  645: We have found a solution in the chromatic algebra of 3-colouring, given by the Lax operator ( 47 ) and the R matrix of non-difference form ( 51 ). The relation between the chromatic algebra of 3-colouring and $\mathrm{Rep}(S_{3})$ yields four representa
== elliptic
== constrained
   38: In addition, medium-range spin chains have recently drawn attention, due to the close relation to Rydberg atom experiments [ 63 , 64 ] and phenomena such as quantum many-body scars [ 65 , 66 , 67 ] and Hilbert space fragmentation [ 68 , 69 , 70 , 71 ] .
  967: Constrained XXZ Chain,” (1999), arXiv:cond-mat/9904042 .
== RSOS
   36: Since the R matrix is the bas
[... 2989 more characters cut ...]
````

### TOOL RESULT  2026-12-25T13:22:54

````
1494: These Lax coefficients encode the information of the operator $Q_{3}^{(\Pi)}$, which commutes with $Q_{2}^{(\Pi)}$. In general, the coefficients $a_{i,k}$ encode the information of the higher commuting charge $Q_{k-1}^{(\Pi)}$.
 1495: 
 1496: ## 8 Properties of the double golden chain
 1497: 
 1498: In this section we will discuss some of the properties of the double golden chain. In particular, we highlight its relation to the golden chain, its critical points and some of its symmetries. We also discuss this model in the context of a deformation from the PXP model. To this end, we renormalise our Hamiltonian density ( 148 )
 1499: 
 1500: $\displaystyle\mathcal{H}^{\prime}_{1234}=A\Big[P_{1}\left(z^{2}(z^{2}-1)\frac{X_{2}X_{3}+Y_{2}Y_{3}}{2}+z^{3}(z^{2}-1)(X_{2}P_{3}+P_{2}X_{3})-2z^{4}P_{2}P_{3}\right)P_{4}$
 1501: 
 1502: (156)
 1503: 
 1504: $\displaystyle+P_{1}\left(-z(z^{2}-1)(z^{2}+1)X_{2}+(z^{2}-1)^{2}z^{2}P_{2}+(1-7z^{4}+2z^{6})N_{2}\right)P_{3}\Big].$
 1505: 
 1506: with
 1507: 
 1508: $\displaystyle A^{-1}=\sqrt{2}\sqrt{5z^{12}-32z^{10}+60z^{8}-4z^{6}-14z^{4}+2z^{2}+1},$
 1509: 
 1510: (157)
 1511: 
 1512: so that $\mathcal{H}^{\prime}_{1234}$ has standard norm 1. This will provide a convenient normalisation when we will study the spectrum and gap in the remainder of this section.
 1513: 
 1514: ### 8.1 Gap analysis
 1515: 
 1516: #### Diagonal points.
 1517: 
 1518: We first note that there are three special points where the Hamiltonian becomes diagonal. It is useful to study these
 1519: simple points in parameter space, in order to get an idea about the nature of the various phases of the model. We will
 1520: see that the three diagonal points have quite different properties, including a spatial periodicity going from $\mathbb{Z}_{2}$
 1521: through $\mathbb{Z}_{4}$ to $\mathbb{Z}_{3}$ order. This phenomenon already suggests the existence of phase transitions between the different
 1522: phases (for a similar phenomenon in the changes in the spatial periodicity see [ 51 ] ).
 1523: 
 1524: We find the following diagonal points:
 1525: 
 1526: •
 1527: 
 1528: At $z=0$ the Hamiltonian reduces to
 1529: 
 1530: $\displaystyle\mathcal{H}^{\prime}_{1234}=\sqrt{2}P_{1}N_{2}P_{3}.$
 1531: 
 1532: (158)
 1533: 
 1534: which is proportional to the number operator that counts the number of excitations in a state. Because of the constraint, we see that this is different for odd- and even-length states. We find that the spectrum is of the form $E=\sqrt{2}n$, where
 1535: 
 1536: $\displaystyle n\in\{0,\ldots,L/2\},$
 1537: $\displaystyle L\text{ even},$
 1538: 
 1539: $\displaystyle n\in\{0,\ldots,(1-L)/2\},$
 1540: $\displaystyle L\text{ odd}.$
 1541: 
 1542: In both cases the ground state is simply given by the ferromagnetic state with all spins up.
 1543: For even $L$, the anti-ground state is two-fold degenerate and is given by a linear combination of the two states $|\!\!\uparrow\downarrow\uparrow\ldots\rangle$ and $|\!\!\downarrow\uparrow\downarrow\ldots\rangle$. For odd $L$ there is an $L$-fold degeneracy and the anti-ground state is given by $|\!\!\uparrow\uparrow\downarrow\uparrow\downarrow\uparrow\ldots\rangle$, and the remaining states are obtained by acting on this state with the shift operator.
 1544: 
 1545: •
 1546: 
 1547: At $z=1$ the Hamiltonian takes a more complicated form
 1548: 
 1549: $\displaystyle\mathcal{H}^{\prime}_{1234}=-\frac{1}{3}P_{1}P_{2}P_{3}P_{4}-\frac{2}{3}P_{1}N_{2}P_{3}.$
 1550: 
 1551: (159)
 1552: 
 1553: At this point, the Hamiltonian density is of range 4, and the nature of the spectrum depends on $a\equiv L\text{ mod }4$. We write $L=4k+a$. We can write the eigenvalues at this point as $E=n/6$ with
 1554: 
 1555: $\displaystyle n=\{L,\ldots,2L\},$
 1556: $\displaystyle a=0,$
 1557: 
 1558: $\displaystyle n=\{L+1,\ldots,2L\},$
 1559: $\displaystyle a=1,$
 1560: 
 1561: $\displaystyle n=\{L+2,\ldots,2L\},$
 1562: $\displaystyle a=2,$
 1563: 
 1564: $\displaystyle n=\{L+1,\ldots
[... 5391 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:24:08

````
command:
cd /WORK; python3 - <<'E'
s=open('out/verify.py').read()
a="    ok &= all(C[k][0] == (1 if"
assert s.count(a)==1
s=s.replace(a,"""    # the same density built from the Pauli matrices of the problem statement, exact at z=3 and z=5/7, compared on allowed strings
    for z0 in (sp.Integer(3), sp.Rational(5, 7)):
        Xp, Yp, Pp, Np, I2 = sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, 0), sp.diag(0, 1), sp.eye(2); kr = lambda *m: sp.kronecker_product(*m)
        A0, B0, C0 = 2*z0**2/(1-z0**2), -(1+z0**2)/z0, (1-7*z0**4+2*z0**6)/(z0**2*(z0**2-1))
        full = kr(Pp, Xp, Xp, Pp)/2+kr(Pp, Yp, Yp, Pp)/2+z0*(kr(Pp, Xp, Pp, Pp)+kr(Pp, Pp, Xp, Pp))+A0*kr(Pp, Pp, Pp, Pp)+kr(Pp, B0*Xp+(z0**2-1)*Pp+C0*Np, Pp, I2)
        ps = list(map(''.join, itertools.product('PN', repeat=4)))
        for i, o in enumerate(ps):
            for j, t in enumerate(ps):
                if o in S4 and t in S4: ok &= sp.simplify(full[i, j]-(h[o+'<'+t].as_expr().subs(z, z0) if o+'<'+t in h else 0)) == 0
                elif t in S4: ok &= sp.simplify(full[i, j]) == 0
"""+a)
open('out/verify.py','w').write(s)
E
cat > scripts/indep.py <<'E'
# independent dense test: operators built as 16x16 matrices and permutations, formula (151),(152) literally, with projector Pi_abc
import numpy as np, json, itertools
R=json.load(open('out/lax_entries.json')); D=lambda u,z:(2*u*z**2-z**2+1)*(u*z**6-3*u*z**4-u*z**2+u+z**4-z**2)*(2*u**2*z**6-8*u**2*z**4-2*u**2*z**2-u*z**6+5*u*z**4-3*u*z**2-u-z**4+z**2)/(z**4*(z*z-1)**3)
P=np.diag([1.,0]);N=np.diag([0.,1]);sm=np.array([[0,0],[1.,0]]);sp=sm.T;I=np.eye(2);X=sm+sp;Y=np.array([[0,-1j],[1j,0]])
def kr(*m):
    r=np.eye(1)
    for x in m: r=np.kron(r,x)
    return r
OPS={'PPNP<PPPP':kr(P,P,sm,P),'PNPP<PPPP':kr(P,sm,P,P),'PPPN<PPPN':kr(P,P,P,N),'PNPN<PPPN':kr(P,sm,P,N),'PNPP<PPNP':kr(P,sm,sp,P),'PPPP<PNPP':kr(P,sp,P,P),'PNPP<PNPP':kr(P,N,P,P),'PPPN<PNPN':kr(P,sp,P,N),'PNPN<PNPN':kr(P,N,P,N)}
def h(z):
    a=2*z*z/(1-z*z);b=-(1+z*z)/z;c=(1-7*z**4+2*z**6)/(z*z*(z*z-1))
    return kr(P,X,X,P)/2+kr(P,Y,Y,P)/2+z*(kr(P,X,P,P)+kr(P,P,X,P))+a*kr(P,P,P,P)+kr(P,b*X+(z*z-1)*P+c*N,P,I)
def Lax(u,z):
    s=np.sqrt(complex(D(u,z))); O=np.zeros((16,16),complex); H=h(z)
    base=np.eye(16)+u*H
    for k,(A,B) in R.items():   # O_total = 1+u h + sum_k: replace the nine entries by closed form minus zeroth and first order
        o,i=[int(x.replace('P','0').replace('N','1'),2) for x in k.split('<')]
        O=O+OPS[k]*(eval(A)+eval(B)*s-base[o,i])
    def perm(p,q):
        M=np.zeros((16,16))
        for n in range(16):
            b=[n>>3&1,n>>2&1,n>>1&1,n&1]; b[p],b[q]=b[q],b[p]; M[b[0]*8+b[1]*4+b[2]*2+b[3],n]=1
        return M
    Pi=np.diag([0. if (n>>3&1 and n>>2&1) or (n>>2&1 and n>>1&1) else 1. for n in range(16)])
    return Pi@perm(0,3)@perm(1,3)@perm(2,3)@(base+O)
def t(u,z,L):
    T=Lax(u,z).reshape(8,2,8,2); W=np.eye(8).reshape(8,1,8,1)
    for _ in range(L):
        W=np.einsum('aibj,bkcl->akicjl',T,W); a,k,i,c,j,l=W.shape; W=W.transpose(0,1,2,3,5,4).reshape(a,k*i,c,l*j)
    m=np.einsum('aiaj->ij',W); ok=[n for n in range(2**L) if not n&((n<<1|n>>(L-1))&(2**L-1))]
    lk=np.abs(np.delete(m,ok,0)[:,ok]).max(); return m[np.ix_(ok,ok)],lk
def Q2(z,L):
    H=np.zeros((2**L,)*2,complex); H1=np.kron(h(z),np.eye(2**(L-4)))
    S=np.zeros((2**L,)*2)
    for n in range(2**L): S[(n<<1|n>>(L-1))&(2**L-1),n]=1
    for _ in range(L): H+=H1; H1=S@H1@S.T
    ok=[n for n in range(2**L) if not n&((n<<1|n>>(L-1))&(2**L-1))]; return H[np.ix_(ok,ok)]
c=lambda A,B:np.abs(A@B-B@A).max()/np.abs(A@B).max()
g=(1+5**.5)/2; rng=np.random.default_rng(5); bad=0
for z in (g**1.5,g**-.5,-1.37,0.45,3.3,0.7j,complex(*rng.normal(size=2)),complex(*rng.normal(size=2))):
    for L in (4,5,8,9):
        r=.05*min(abs(z)**2,abs(z*z-1),1); u,v=r*rng.normal(),r*rng.normal()*(1+.5j); A,l1=t(u,z,L);B,l2=t(v,z,L); t0=t(0,z,L)[0]; e=1e-5*r; H=np.linalg.inv(t0)@(t(e,z,L)[0]-t(-e,z,L)[0])/(2*e); q=Q2(z,L)
        x=(c(A,B),c(q,A),np.abs(H-q).max()/np.abs(q).max(),max(l1,l2)); bad=max(bad,x[0],x[1],x[3]); print('z=%s L=%d [t,t] %.0e [Q2,t] %.0e |t0^-1 t0prime-Q2| %.0e leak %.0e'%((np.round(z,4),L)+x))
print('worst commutator',bad)
E
timeout 100 python3 scripts/indep.py | tail -34
cd out; (time timeout 600 python3 -I verify.py > check_output.txt 2>&1) 2> /tmp/tm & 
cd /WORK; wait; cut -c1-330 out/check_output.txt; cat /tmp/tm
````

### TOOL RESULT  2026-12-25T13:25:21

````
z=2.0582 L=4 [t,t] 2e-16 [Q2,t] 6e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=2.0582 L=5 [t,t] 3e-16 [Q2,t] 9e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=2.0582 L=8 [t,t] 6e-16 [Q2,t] 6e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=2.0582 L=9 [t,t] 1e-15 [Q2,t] 7e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=0.7862 L=4 [t,t] 2e-16 [Q2,t] 3e-16 |t0^-1 t0prime-Q2| 9e-11 leak 0e+00
z=0.7862 L=5 [t,t] 6e-16 [Q2,t] 1e-16 |t0^-1 t0prime-Q2| 5e-11 leak 0e+00
z=0.7862 L=8 [t,t] 7e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=0.7862 L=9 [t,t] 6e-16 [Q2,t] 3e-16 |t0^-1 t0prime-Q2| 8e-11 leak 0e+00
z=-1.37 L=4 [t,t] 2e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 2e-11 leak 0e+00
z=-1.37 L=5 [t,t] 3e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 3e-11 leak 0e+00
z=-1.37 L=8 [t,t] 5e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 3e-11 leak 0e+00
z=-1.37 L=9 [t,t] 5e-16 [Q2,t] 1e-16 |t0^-1 t0prime-Q2| 3e-11 leak 0e+00
z=0.45 L=4 [t,t] 2e-17 [Q2,t] 9e-17 |t0^-1 t0prime-Q2| 2e-10 leak 0e+00
z=0.45 L=5 [t,t] 2e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 2e-10 leak 0e+00
z=0.45 L=8 [t,t] 1e-15 [Q2,t] 1e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=0.45 L=9 [t,t] 1e-15 [Q2,t] 3e-16 |t0^-1 t0prime-Q2| 2e-10 leak 0e+00
z=3.3 L=4 [t,t] 1e-15 [Q2,t] 5e-16 |t0^-1 t0prime-Q2| 8e-11 leak 0e+00
z=3.3 L=5 [t,t] 5e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 5e-11 leak 0e+00
z=3.3 L=8 [t,t] 1e-15 [Q2,t] 3e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=3.3 L=9 [t,t] 1e-15 [Q2,t] 6e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=0.7j L=4 [t,t] 2e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 6e-11 leak 0e+00
z=0.7j L=5 [t,t] 4e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 9e-11 leak 0e+00
z=0.7j L=8 [t,t] 7e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=0.7j L=9 [t,t] 1e-15 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=(-0.8019-1.3244j) L=4 [t,t] 4e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 4e-11 leak 0e+00
z=(-0.8019-1.3244j) L=5 [t,t] 2e-16 [Q2,t] 1e-16 |t0^-1 t0prime-Q2| 3e-11 leak 0e+00
z=(-0.8019-1.3244j) L=8 [t,t] 6e-16 [Q2,t] 4e-16 |t0^-1 t0prime-Q2| 5e-11 leak 0e+00
z=(-0.8019-1.3244j) L=9 [t,t] 7e-16 [Q2,t] 3e-16 |t0^-1 t0prime-Q2| 6e-11 leak 0e+00
z=(-0.2484+0.4204j) L=4 [t,t] 2e-16 [Q2,t] 3e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=(-0.2484+0.4204j) L=5 [t,t] 2e-16 [Q2,t] 1e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=(-0.2484+0.4204j) L=8 [t,t] 8e-16 [Q2,t] 2e-16 |t0^-1 t0prime-Q2| 1e-10 leak 0e+00
z=(-0.2484+0.4204j) L=9 [t,t] 1e-15 [Q2,t] 3e-16 |t0^-1 t0prime-Q2| 2e-10 leak 0e+00
worst commutator 1.4152811721584078e-15
[1]+  Done                    ( time timeout 600 python3 -I verify.py > check_output.txt 2>&1 ) 2> /tmp/tm  (wd: /WORK/out)
(wd now: /WORK)
  regular, linear term h, trivial entries linear, k=2 equals the published coefficients: True
  gcd of 9x9 minors (6 sites) has only the factors ['z', 'z + 1', 'z - 1'] -> unique for every z except 0, 1, -1: True
  [Q2,t] vanishes exactly through u^10 at z=3, 5/7, -11/4: True | control with one coefficient of u^7 changed fails first at order [7]
CLAIM 1: PASS  closed form is regular, has linear term h, matches the published k=2 data and is the unique solution of the ansatz (orders through u^10 checked)  (2s)
  [t(u),t(v)]=0 exactly mod 2^61-1 at random (u,v,z), 4 to 9 sites: True | control with one wrong entry does not commute: True
CLAIM 2: PASS  transfer matrices commute (exact tests, the proof for all lengths rests on claims 3 and 4)  (2s)
  constant in the Yang-Baxter proof vanishes for free k: True | Yang-Baxter, inversion, antiperiodicity, GLL: largest residual 3.36e-39 | controls (wrong G, shift not a half period) fail
  closed form: dimension of the solution space for the five-site G at random exact points: [1, 1, 1, 1, 1] | perturbed control: 0
CLAIM 3: PASS  Yang-Baxter, inversion and the five-site intertwiner G  (4s)
  P has exact order 10: True | bad values of d: ['2*d - 1', '4*d**2 - 2*d - 1', 'd', 'd - 1', 'd**2 - 3*d + 1'] | z^2 = 2d-1: True | S^2 = D(U): True (18s)
  g Lc B_2 - B_3 X_2(x-s) X_3(x) X_2(s) = 0 as an identi
[... 1021 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:27:31

````
command:
cd /WORK; date -u; python3 - <<'E'
s=open('out/verify.py').read()
a="    Q = (FF(X_), FF(0, KF(1))); Pp"
assert s.count(a)==1
s=s.replace(a,"""    units = all({str(f.as_expr()) for f, _ in part.factor_list()[1]} <= {'d', 'd - 1', '2*d - 1', 'd**2 - 3*d + 1'} for w in W.values() for part in (w.numer, w.denom)); order10 &= units
"""+a)
s=s.replace("print('  P has exact order 10:', order10,","print('  P has exact order 10 and the net values W_1..W_9 vanish only at bad d:', order10,")
open('out/verify.py','w').write(s)
E
cp scripts/{series2,fitz,entries,gll,gdeg,net,net2,recon,abf2,tors,uniq,indep}.py scripts/abf1.py out/src/
python3 scripts/indep.py > out/runs/independent_dense_test.log
grep -n "notes_plan.md\|brief\|prior\|notes_review.md\|list_issues.py\|[setup file]\|user" -r out/src out/runs out/*.py | head
cat > out/proof.md <<'E'
# Closed-form Lax operator of the double golden chain: statement and proof

Reference for the model: arXiv:2405.15848, Section 7.2, called [CLP] below. Reference for the elliptic face weights: arXiv:1110.0719, eq. (18), called [KATLT] below (the weights go back to Andrews, Baxter and Forrester, "ABF").

## 0. Conventions

- P is an up spin, N is a down spin. A string is *allowed* if it has no two adjacent N. $V_n$ is the span of the allowed open strings of length $n$. The periodic space with $L$ sites is spanned by allowed strings whose last and first letters are not both N.
- The checked Lax operator is $\check L_{1234}=\mathcal P_{34}\mathcal P_{24}\mathcal P_{14}\,L_{123,4}$, so $L_{abc,j}=\mathcal P_{aj}\mathcal P_{bj}\mathcal P_{cj}\check L_{abcj}$. It acts on $V_4$. The entry `out<in` is its matrix element. Letters 1 and 4 never change.
- $t(u)=\mathrm{tr}_{abc}[\Pi L_{abc,L}(u)\cdots\Pi L_{abc,1}(u)]$, where $\Pi=\Pi_{ab}\Pi_{bc}$ is the open blockade projector.
- $h(x)=\vartheta_1(x,q)$ with nome $q=e^{i\pi\tau}$, $\mathrm{Im}\,\tau>0$. $\lambda=\pi/5$, $\sigma=\pi/2$, $\alpha=\pi/10$, $h_1=h(\lambda)$, $h_2=h(2\lambda)$, $c_k=h(k\alpha)$.
- Facts used: $h$ is odd, $h(x+\pi)=-h(x)$, $h(x+\pi\tau)=-q^{-1}e^{-2ix}h(x)$, and $h$ vanishes exactly on $\pi\mathbb Z+\pi\tau\mathbb Z$, with simple zeros. Hence $h(3\lambda)=h(2\lambda)$ and $h(4\lambda)=h(\lambda)$.

**How $t(u)$ reduces to $\check L$ on allowed strings.** $L$ maps $(a,b,c,j)$ to auxiliary output $(b',c',j)$ and physical output $a$. The input auxiliary string of each factor is allowed, because the previous factor ends with $\Pi$ (cyclically for the first one). If $c=j=N$ then the output contains $c'=N$ next to $j=N$ (in the ansatz below $c$ is not changed when $j=N$), and $\Pi$ kills it. So only allowed inputs $(a,b,c,j)$ contribute, and on them $\check L$ gives allowed outputs. In particular $t(u)$ maps the periodic blockade space to itself.

## 1. The result

Let
$$D(u,z)=\frac{(2uz^2-z^2+1)(uz^6-3uz^4-uz^2+u+z^4-z^2)(2u^2z^6-8u^2z^4-2u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+z^2)}{z^4(z^2-1)^3},$$
and $s=\sqrt{D(u,z)}$ with $s=1$ at $u=0$ (note $D(0,z)=1$). Put $Q=u^2z^6-4u^2z^4-u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+2z^2-1$.

The non-zero entries of $\check L(u)$ are:

| entry | value |
|---|---|
| `PPPP<PPPP` | $1+u\left(z^2-1+\frac{2z^2}{1-z^2}\right)$ |
| `PPPP<PPNP` | $zu$ |
| `PPNP<PNPP` | $u$ |
| `PPNP<PPNP`, `NPPP<NPPP`, `NPNP<NPNP`, `NPPN<NPPN` | $1$ |
| `PPNP<PPPP` | $\dfrac{-(z^2-1)(uz^6-3uz^4-uz^2+u+z^4-z^2)+z^2(z^2-1)^2s}{2zQ}$ |
| `PNPP<PPPP` | $\dfrac{-(2uz^2-z^2+1)(uz^6-3uz^4-uz^2-u+z^4-z^2)-z^2(z^2-1)^2s}{2z(z^4-1)}$ |
| `PNPP<PPNP` | $\dfrac{(2uz^2-z^2+1)(uz^6-3uz^4-uz^2-u+z^4-z^2)+z^2(z^2-1)^2s}{2(z^4-1)}$ |
| `PPPP<PNPP` | $\dfrac{-(2u^2z^8-8u^2z^6-2u^2z^4-uz^8+6uz^6-4uz^4-u-z^6+2z^4-z^2)-z^2(z^2-1)^2s}{2z(z^4-1)}$ |
| `PNPP<PNPP` | $\dfrac{(2uz^2-z^2+1)(uz^6-4uz^4-uz^2+z^4-2z^2-1)(uz^6-3uz^4-uz^2+u+z^4-z^2)}{2z^2(z^2-1)^2(z^2+1)}+\dfrac{uz^8-3uz^6-uz^4-uz^2+z^6-z^4+z^2-1}{2(z^4-1)}\,s$ |
| `PPPN<PPPN` | $-\dfrac{uz^4-4uz^2+u+z^2-2}{2}-\dfrac{z^2(z^2-1)}{2(2uz^2-z^2+1)}\,s$ |
| `PNPN<PPPN` | $\dfrac{A_4-z^2(z^2-1)(uz^4-2uz^2-u+z^2-1)s}{2zQ}$ |
| `PPPN<PNPN` | $\dfrac{A_8}{2z(z^4-1)}+\dfrac{z(z^2-1)^2(uz^2+1)}{2(z^2+1)(2uz^2-z^2+1)}\,s$ |
| `PNPN<PNPN` | $\dfrac{A_9}{2z^2(z^2-1)^2}-\dfrac{z^2-1}{2}\,s$ |

with
- $A_4=-2u^3z^6+8u^3z^4+2u^3z^2+u^2z^{10}-5u^2z^8+6u^2z^6-4u^2z^4+5u^2z^2+u^2+2uz^8-7uz^6+5uz^4-uz^2+u+z^6-2z^4+z^2$,
- $A_8=u^2z^{10}-6u^2z^8+6u^2z^6+6u^2z^4+u^2z^2+2uz^8-8uz^6+3uz^4+2uz^2+u+z^6-2z^4+z^2$,
- $A_9=-4u^2z^8+14u^2z^6-2u^2z^2+uz^{10}-3uz^8-6uz^6+8uz^4+uz^2-u+z^8-z^6-z^4+z^2$.

A machine-readable copy is `lax_entries.json` (pairs $A,B$ with entry $A+Bs$).

**Theorem.** Let $z\in\mathbb C$ with $z(z^4-1)\neq0$. (For real $z$ this only excludes $0,\pm1$, the poles of the density.)

1. $\check L(0)=1$, $\check L'(0)=h$, and $\check L-1-uh$ is a combination of the nine operators of the ansatz [CLP, (154)]. The coefficients of $u^k$ are the unique solution of the linear conditions [CLP, (153)] at every order. In particular they are the coefficients for $k=2,\dots,10$ of that paper.
2. $[t(u),t(v)]=0$ on the periodic blockade space for every length $L\ge1$ and all $u,v$ where the entries are finite, with any choice of the two square roots.
3. Assume also $(z^4-4z^2-1)(z^4+z^2-1)\ne0$. Then $\mathcal C_z:\ s^2=D(u,z)$ has genus 1, and the entries of $L$ are elliptic functions of the uniformizing variable $x$ of $\mathcal C_z$. With $X_i(x)$ the ABF face operators for $r=5$ (Section 2) there is an explicit gauge transformation with
$$\check L(u(x))=\frac1g\,B_3\,X_2(x-\tfrac\pi2)X_3(x)X_2(\tfrac\pi2)\,B_2^{-1}.$$
4. The parametrization is explicit:
$$z^2=\frac{c_1^2c_4^3}{c_2^3c_3^2},\qquad \frac{1-u/u_0}{1-u/u_1}=\left[\frac{\vartheta_1(2x-\frac{2\pi}5,q^2)\,\vartheta_4(\frac{2\pi}5,q^2)}{\vartheta_4(2x-\frac{2\pi}5,q^2)\,\vartheta_1(\frac{2\pi}5,q^2)}\right]^2,\qquad s=\frac{u'(x)}{u'(0)},$$
with $u_0=\frac{z^2-1}{2z^2}$, $u_1=\frac{z^2-z^4}{z^6-3z^4-z^2+1}$ and $u'(0)=-\frac{c_5\,\vartheta_1'(0,q)}{c_3c_4}$. So $u(x)$ is the inverse of the elliptic integral $\int_0^u du/\sqrt{D(u,z)}=u'(0)\,x$.

So the answer to the question "what class of functions" is: algebraic functions of $u$ in $\mathbb Q(z)(u)[\sqrt{D}]$ with $D$ quartic in $u$, that is, elliptic functions. They degenerate to trigonometric functions at the critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$ (Section 7).

## 2. The face operators

For an interior site $i$ of an open allowed string let $X_i(x)$ act on letter $i$, with letters $i\pm1$ as controls:

- controls P,P: matrix $\begin{pmatrix}h(2\lambda+x)/h_2& h(x)/\sqrt{h_1h_2}\\ h(x)/\sqrt{h_1h_2}&h(2\lambda-x)/h_2\end{pmatrix}$ in the basis (P,N),
- controls N,P or P,N (letter $i$ is P): the scalar $h(\lambda-x)/h_1$,
- controls N,N (letter $i$ is P): the scalar $h(\lambda+x)/h_1$.

These are the ABF weights [KATLT, (18)] for heights $1,2,3,4$ with 1, 4 read as N and 2, 3 read as P. The weights are invariant under height reflection, so no heights are needed, and chains of odd length are covered.

**Lemma 1.** (a) $X_i(0)=1$, $X_i(x+\pi)=-X_i(x)$, and $X_i(a)X_i(-a)=\rho(a)$ with $\rho(a)=h(\lambda-a)h(\lambda+a)/h_1^2$. (b) $X_i(a)X_{i+1}(a+b)X_i(b)=X_{i+1}(b)X_i(a+b)X_{i+1}(a)$. (c) $X_i(a)X_j(b)=X_j(b)X_i(a)$ for $|i-j|\ge2$.

*Proof.* (c) is clear, since each operator reads only the neighbours of its site. The first two statements of (a) follow from $h(x+\pi)=-h(x)$. The inversion is immediate for N,P and N,N controls. For P,P controls the off-diagonal entries of the product cancel. The diagonal entries are $f(a)=h(2\lambda+a)h(2\lambda-a)/h_2^2-h(a)^2/(h_1h_2)$. The functions $f$, $\rho$ and $h(a)^2$ are entire, even, and have the same multipliers ($1$ under $a\to a+\pi$ and $q^{-2}e^{-4ia}$ under $a\to a+\pi\tau$). So $f-\rho$ has two zeros modulo periods. It is even and $f(0)=\rho(0)=1$, so it has a double zero at $0$ and $f-\rho=C\,h(a)^2$. At $a=\lambda$ we have $f(\lambda)=h_2h_1/h_2^2-h_1/h_2=0=\rho(\lambda)$, so $C=0$.

(b) It is enough to consider $V_4$ and $i=2$. Let $\omega=e^{2\pi i/5}$. Under $a\to a+\pi\tau$ an entry of $X(a)$ is multiplied by $-q^{-1}e^{-2ia}\omega^F$ with $F=-2$ for P→P and $F=2$ for N→N (controls P,P), $F=0$ for a flip, $F=1$ for controls N,P or P,N, and $F=-1$ for controls N,N. Lift an allowed string to heights with neighbours differing by one. Then $F\equiv\frac14(A^2+C^2-B^2-B'^2)+\frac12 \pmod 5$, where $A,C$ are the control heights and $B\to B'$ is the change of the middle height. (Check: $A=C=2$ gives $-2,2,0$ for $B=B'=3$, $B=B'=1$, $B\ne B'$. $A=C=1,B=2$ gives $-1$. $\{A,C\}=\{1,3\},B=2$ gives $1$. The reflected heights $5-A$ give the same values modulo 5.) On the left side of (b), for a path $(x_1,x_2,x_3,x_4)\to(x_1,x_2'',x_3',x_4)$ with intermediate $x_2'$, only $X_2(a)$ and $X_3(a+b)$ depend on $a$. Their exponents add up to $\frac14(x_1^2+x_4^2-x_3^2-x_2''^2)+1$. On the right side only $X_3(a)$ and $X_2(a+b)$ depend on $a$, with intermediate $x_3'$, and the sum is again $\frac14(x_1^2+x_4^2-x_3^2-x_2''^2)+1$. So every term of a fixed entry of the difference $\Delta(a,b)$ of the two sides has the same multipliers in $a$, namely $1$ and $q^{-2}e^{-2ia-2i(a+b)}\omega^{F}$ with $F$ depending on the entry only. A non-zero entire function with these multipliers has two zeros modulo periods, and their sum is fixed by the multiplier. Now $\Delta(0,b)=0$ because $X(0)=1$, and $\Delta(-b,b)=0$ because both sides equal $\rho(b)$. For generic $b$ these are two different zeros, so $\Delta$ is a multiple of $h(a)h(a+b)$ (if $\omega^F\neq1$ the sum of the zeros does not fit and $\Delta=0$). The same argument in $b$ gives a multiple of $h(b)h(a+b)$. Hence $\Delta=C\,h(a)h(b)h(a+b)$ with a constant matrix $C$. Put $a=b=\lambda$. The entries of $X(\lambda)$ and $X(2\lambda)$ depend only on $\kappa=\sqrt{h_1/h_2}$: for $X(\lambda)$ they are $\begin{pmatrix}1&\kappa\\\kappa&\kappa^2\end{pmatrix}$, $0$ and $\kappa^{-2}$, and for $X(2\lambda)$ they are $\begin{pmatrix}\kappa^2&\kappa^{-1}\\\kappa^{-1}&0\end{pmatrix}$, $-1$ and $\kappa^{-2}$. Multiplying the $8\times8$ matrices gives $\Delta(\lambda,\lambda)=0$ for every $\kappa$ (done with a free symbol in `verify.py`, claim 3). Since $h_1^2h_2\ne0$, $C=0$. ∎

## 3. Commuting transfer matrices for every length

Let $\Lambda_i(x)=X_i(x-\sigma)X_{i+1}(x)X_i(\sigma)$ with $\sigma=\pi/2$. It changes letters $i,i+1$ and has controls $i-1,i+2$. Write $\Lambda_{1234}=\Lambda_2$, $\Lambda_{3456}=\Lambda_4$, $\Lambda_{4567}=\Lambda_5$. Let
$$K_i(d)=X_i(d-\sigma)X_{i-1}(d)X_{i+1}(d)X_i(d+\sigma).$$

**Lemma 2 (GLL relation with explicit G).** On $V_6$, with $d=x-y$: $\ K_4(d)\,\Lambda_{1234}(x)\Lambda_{3456}(y)=\Lambda_{1234}(y)\Lambda_{3456}(x)\,K_3(d)$.

*Proof.* This is [CLP, (86)] with $\check G_{12345}=K_3$. Step 1:
$$K_4(d)X_2(x-\sigma)X_3(x)X_4(y-\sigma)X_5(y)=X_2(y-\sigma)X_3(y)X_4(x-\sigma)X_5(x)K_3(d).\quad(*)$$
Use Lemma 1 (b), (c) in this order. $X_4(d+\sigma)$ passes $X_2(x-\sigma)$, and $X_4(d+\sigma)X_3(x)X_4(y-\sigma)=X_3(y-\sigma)X_4(x)X_3(d+\sigma)$. After commuting distant factors the left side is
$$X_4(d-\sigma)\,[X_3(d)X_2(x-\sigma)X_3(y-\sigma)]\,[X_5(d)X_4(x)X_5(y)]\,X_3(d+\sigma).$$
The brackets equal $X_2(y-\sigma)X_3(x-\sigma)X_2(d)$ and $X_4(y)X_5(x)X_4(d)$. $X_2(d)$ passes $X_4(y)X_5(x)$, and $X_4(d-\sigma)$ passes $X_2(y-\sigma)$. Then $X_4(d-\sigma)X_3(x-\sigma)X_4(y)=X_3(y)X_4(x-\sigma)X_3(d-\sigma)$, and $X_3(d-\sigma)$ passes $X_5(x)$. The result is the right side of $(*)$.

Step 2: $S K_3(d)=K_3(d)S$ for $S=X_2(\sigma)X_4(\sigma)$. Here $2\sigma=\pi$, so $X(w+2\sigma)=-X(w)$. Then
$$\begin{aligned}
SK_3(d)&=-X_4(\sigma)[X_2(\sigma)X_3(d+\sigma)X_2(d)]X_4(d)X_3(d+\sigma)\\
&=-X_4(\sigma)X_3(d)X_2(d+\sigma)X_3(\sigma)X_4(d)X_3(d+\sigma)\\
&=X_4(\sigma)X_3(d)X_2(d+\sigma)[X_3(\sigma)X_4(d+2\sigma)X_3(d+\sigma)]\\
&=X_4(\sigma)X_3(d)X_2(d+\sigma)X_4(d+\sigma)X_3(d+2\sigma)X_4(\sigma)\\
&=[X_4(\sigma)X_3(d+2\sigma)X_4(d+\sigma)]X_2(d+\sigma)X_3(d)X_4(\sigma)\\
&=X_3(d+\sigma)X_4(d+2\sigma)[X_3(\sigma)X_2(d+\sigma)X_3(d)]X_4(\sigma)\\
&=X_3(d+\sigma)X_4(d+2\sigma)X_2(d)X_3(d+\sigma)X_2(\sigma)X_4(\sigma)\\
&=X_3(d-\sigma)X_4(d)X_2(d)X_3(d+\sigma)\,S=K_3(d)S .
\end{aligned}$$
Step 3: since $X_2(\sigma)$ commutes with $X_4,X_5$, the product $\Lambda_{1234}(x)\Lambda_{3456}(y)$ equals $X_2(x-\sigma)X_3(x)X_4(y-\sigma)X_5(y)S$. Multiply $(*)$ by $S$ from the right and use step 2. ∎

**Proposition 3.** Let $t_0(x)$ be the transfer matrix built from $\Lambda_{1234}(x)$. Then $[t_0(x),t_0(y)]=0$ for all $x,y$ and all $L\ge1$.

*Proof.* Take $x,y$ generic. Then $\Lambda(x),\Lambda(y),K_3(d)$ are invertible by Lemma 1 (a), since $\rho(\sigma)=-(c_3/c_2)^2\ne0$. Define on $V_6$
$$R_{123456}=\Lambda_{3456}(x)K_3(d)\Lambda_{3456}(y)^{-1}=\Lambda_{1234}(y)^{-1}K_4(d)\Lambda_{1234}(x),$$
where the two forms agree by Lemma 2. $R$ is invertible and does not change letters 1 and 6. On $V_7$ use the second form for $R_{1\ldots6}$ and the first form for the shifted operator $R_{2\ldots7}=\Lambda_{4567}(x)K_4(d)\Lambda_{4567}(y)^{-1}$. Since $\Lambda_{1234}$ and $\Lambda_{4567}$ share only the control letter 4, they commute, and
$$R_{2\ldots7}\Lambda_{1234}(x)\Lambda_{4567}(y)=\Lambda_{4567}(x)K_4(d)\Lambda_{1234}(x)=\Lambda_{1234}(y)\Lambda_{4567}(x)R_{1\ldots6}.\quad(**)$$
Consider $t_0(x)t_0(y)$. The pair of auxiliary strings $(A,B)$ and the incoming physical letter $k$ form a string $A_1A_2A_3B_1B_2B_3k$. One lattice step applies $\Lambda_{4567}(y)$ and then $\Lambda_{1234}(x)$, emits letter 1 as physical output, and keeps letters 2 to 7 as the new pair. This is a matrix $M^{o,k}(x,y)$. Strings with $A_3=B_1=N$ or $B_3=k=N$ have weight zero, so the trace can be taken over $V_6$. In the same way $t_0(y)t_0(x)$ is the trace of the product of the matrices $M^{o,k}(y,x)$. Since $R$ does not change its first and last letters, $(**)$ says $R\,M^{o,k}(x,y)=M^{o,k}(y,x)\,R$ on $V_6$ for all letters $o,k$. So $\mathrm{tr}\prod M^{o_n,k_n}(x,y)=\mathrm{tr}\prod M^{o_n,k_n}(y,x)$ by cyclicity. Both sides are continuous in $x,y$, so the statement holds for all $x,y$. ∎

If $\sigma$ is not a half period, step 2 fails and the $t_0$ do not commute in general (negative control in claim 3).

## 4. From theta quotients to the curve $\mathcal C_z$

Let $d$ be a parameter, $\kappa_d=d-(d-1)^2=-(d^2-3d+1)$, and
$$E_d:\ Y^2+a_1XY+a_3Y=X^3+a_2X^2,$$
$$a_1=\kappa_d-d(d-1)(2d-1),\quad a_2=-d^3(d-1)(2d-1),\quad a_3=\kappa_da_2 .$$
This is a rescaling of the Tate normal form of a curve with a point of order 10. `verify.py` checks with exact algebra that $P=(0,0)$ satisfies $9P=-P$, and that the discriminant of $E_d$ has only the factors $d,\ d-1,\ 2d-1,\ d^2-3d+1,\ 4d^2-2d-1$. Call $d$ *good* if none of these vanishes. Let $m_j=X(jP)$. Define
- $W_1=1$, $W_2=-a_3$, $W_{j+1}W_{j-1}=-W_j^2m_j$,
- for a point $Q=(X,Y)$ of $E_d$: $h_0=h_1=1$ and $h_{j+1}h_{j-1}=-h_j^2\,X(Q-jP)$ for all $j\in\mathbb Z$.

The $W_j$, $1\le j\le9$, have no zeros or poles at good $d$ (checked). $W_j$ is the $j$-th division value of $P$, so $P$ has exact order 10 for every good $d$.

**Lemma 4 (dictionary).** Let $d$ be good. There are $\tau$ with $\mathrm{Im}\,\tau>0$ and an isomorphism $\mathbb C/(\pi\mathbb Z+\pi\tau\mathbb Z)\to E_d(\mathbb C)$ with $\alpha=\pi/10\mapsto P$. If $x\mapsto Q$ then for all $k$
$$h(x-k\alpha)=a\,b^k\,c^{k^2}h_k(Q),\qquad c_k=h(k\alpha)=a_0\,c^{k^2}W_k\ (1\le k\le9),$$
where $c$ and $a_0$ do not depend on $x$, and $a,b$ do not depend on $k$. Moreover $c^{20}=W_4/W_6$ and $b^{10}=-h_{-5}/h_5$.

*Proof.* Write $E_d(\mathbb C)=\mathbb C/\Lambda$ and $P=\omega/10$ with $\omega\in\Lambda$. Because $P$ has exact order 10, $\omega$ can be changed by an element of $10\Lambda$ so that it is primitive. (Its coordinates $(m,n)$ satisfy $\gcd(m,n,10)=1$, and such a pair is congruent modulo 10 to a coprime pair.) Complete $\omega$ to a basis and rescale it to $\pi$. The second basis vector is $\pi\tau$, and its sign can be chosen so that $\mathrm{Im}\,\tau>0$. The classical identities
$$h(u+v)h(u-v)h'(0)^2=h(u)^2h(v)^2(\wp(v)-\wp(u)),\qquad h(2u)h'(0)^3=-\wp'(u)h(u)^4$$
hold for $h=\vartheta_1$, because the Gaussian factors between $\vartheta_1$ and the Weierstrass $\sigma$-function cancel. There is a constant $\mu$ with $\wp=\mu^2X+\mathrm{const}$ and $\wp'=\mu^3(2Y+a_1X+a_3)$. Put $c=c_1\mu/h'(0)$. The first identity with $u=x-j\alpha$, $v=\alpha$ and $X(P)=0$ gives $H_{j+1}H_{j-1}=-c^2H_j^2X(Q-jP)$ for $H_j=h(x-j\alpha)$. The sequence $a\,b^kc^{k^2}h_k$ satisfies the same recursion, and $a,b$ are fixed by $k=0,1$. The same identity gives $c_{j+1}c_{j-1}=-c^2c_j^2m_j$. The second identity at $u=\alpha$ gives $c_2=-a_3c_1c^3$. With $a_0=c_1/c$ this is $c_k=a_0c^{k^2}W_k$. Finally $c_6=c_4$ gives $c^{20}=W_4/W_6$, and $h(x-5\alpha)=-h(x+5\alpha)$ gives $b^{10}=-h_{-5}/h_5$. ∎

By $h(x+\pi)=-h(x)$ all entries of $X(x),X(x-\sigma),X(\sigma)$ are expressed by $H_k$ with $-5\le k\le5$ and $c_k$, for example $h(\lambda-x)/h_1=-H_2/c_2$ and $h(\lambda-(x-\sigma))/h_1=H_{-3}/c_2$. Only the flips contain a square root. Put $w=\sqrt{h_1h_2}/a_0$, so $w^2=c^{20}W_2W_4=W_2W_4^2/W_6$. After conjugation with $w^{\#N}$ and division by the common factor $a/a_0$, every entry is (rational function on $E_d$)$\,\cdot b^ic^j$. Such expressions can be added when $i\equiv i'\pmod{10}$ and $j\equiv j'\pmod{20}$. The program keeps track of $(i,j)$ and stops if this is violated.

## 5. The gauge transformation

Write $n_-(x)=h(\lambda-x)/h_1$, $n_+(x)=h(\lambda+x)/h_1$, let $M(x)$ be the $2\times2$ block of $X(x)$, and let
$$C(x)=\begin{pmatrix}n_-(\sigma)^{-1}&\\&n_+(\sigma)^{-1}\end{pmatrix}M(x)^{-1}\begin{pmatrix}n_-(x-\sigma)^{-1}&\\&n_+(x-\sigma)^{-1}\end{pmatrix},\qquad e(x)=\frac1{n_-(\sigma)n_-(x)n_-(x-\sigma)} .$$
(The rows and columns of $M$ and $C$ are in the order P, N.) For functions $y,g$ of $x$ let $B_i$ be the operator that acts on letter $i$ with controls $i\pm1$ by
- $g\,\mathrm{diag}(1,y)\,C$ for controls P,P,
- $1$ for (N,P), $\ g\,e$ for (P,N), $\ y$ for (N,N).

Let $T$ be the matrix $B_3\Lambda_{1234}(x)B_2^{-1}$ for $y=g=1$. Denote $\beta_1=e\,T_{PPNP,PPNP}$, $\beta_2=e\,T_{PPPP,PPNP}$, $\beta_3=T_{PPNP,PNPP}$, $\beta_4=T_{PPPP,PPPP}$ (first index out, second index in), and set
$$y=\frac e{\beta_1}\Big(\beta_4-\beta_3\big(z^2-1+\tfrac{2z^2}{1-z^2}\big)\Big),\qquad g=\frac{y\beta_1}e,\qquad u=\frac{\beta_3}g .$$
At $x=0$ one has $\Lambda_{1234}(0)=X_2(-\sigma)X_2(\sigma)=\rho(\sigma)$, $C(0)=e(0)=1/\rho(\sigma)$, hence $\beta_1=1$, $\beta_3=0$, $\beta_4=\rho(\sigma)$, $y=1$, $g=\rho(\sigma)$, $u=0$. So $\beta_1,y,g$ are not identically zero, for every $\tau$.

**Proposition 5.** Let $d$ be good and $z^2=2d-1$. For a suitable choice of the sign of $\sqrt{h_1h_2}$,
$$\check L\big(u(x)\big)=\tfrac1g\,B_3\,\Lambda_{1234}(x)\,B_2^{-1},$$
where $\check L$ is the closed form of Section 1 and $s=s(x)$ is a meromorphic function with $s^2=D(u(x),z)$ and $s(0)=1$.

*Proof.* By Lemma 4 this is an identity between rational functions on $E_d$ over $\mathbb Q(d)$. `verify.py` (claim 4) carries it out in the field $\mathbb Q(d)(X)[Y]$ with exact arithmetic:
1. $\nu=\beta_2/(\beta_3e)$, computed in the gauge conjugated by $w^{\#N}$, is a function of $d$ only, and $\nu^2w^2=2d-1$. So $z=\nu w$ for one choice of the sign of $w$.
2. $s$ is defined by the entry `PPPN<PPPN` of the claimed identity. Then $s^2=D(u,z)$ is checked.
3. All 64 entries of $g\,\check L(u,s)\,B_2=B_3\Lambda_{1234}(x)$ are checked, with $\check L$ conjugated by $(z/\nu)^{\#N}=w^{\#N}$.

The identities hold over $\mathbb Q(d)$. For a fixed good $d$ both sides are meromorphic in $(x,\tau)$, and no denominator vanishes identically in $x$ by the values at $x=0$. So the identities hold for every good $d$. At $x=0$ the right side is $1$, and the entry `PPPN<PPPN` at $u=0$ is $1-\frac{z^2}2+\frac{z^2}2s$, so $s(0)=1$. ∎

In terms of $t=z^2$ the bad values of $d$ are $t=-1,\ 1,\ 0$, $t^2-4t-1=0$ and $t^2+t-1=0$, together with $t=\infty$. So every $z$ allowed in part 3 of the Theorem is covered. (These are the eight cusps of the modular curve $X_1(10)$, and $z^2$ is a coordinate on that curve.)

**Proof of part 2 of the Theorem.** Regard $B$ as a matrix on the five allowed auxiliary strings. $B_2$ acts on the auxiliary input (letters 1,2,3) and $B_3$ on the auxiliary output (letters 2,3,4). So Proposition 5 is a similarity transformation in the auxiliary space, and $t(u(x))=g(x)^{-L}t_0(x)$. By Proposition 3 the $t(u(x))$ commute. The map $x\mapsto(u(x),s(x))$ is a non-constant holomorphic map between compact Riemann surfaces, so it is onto $\mathcal C_z$, and all $u,v$ and both signs of each root are reached. This proves the claim for $z$ as in part 3. The entries of $t(u)$ are continuous in $(z,u,s)$ where they are finite, so the claim extends to the points with $(z^4-4z^2-1)(z^4+z^2-1)=0$. ∎

## 6. Ansatz, Taylor coefficients, uniqueness

Expanding the closed form at $u=0$ (claim 1) gives $\check L(0)=1$ and $\check L'(0)=h$. The entries outside the nine operators of [CLP, (154)] are exactly linear in $u$. The $u^2$ coefficients agree with [CLP, (155)] as rational functions of $z$. (In (154) the operator of $a_6$ is printed equal to that of $a_2$. The values in (155) fit $a_6$ on $P_1\sigma^+_2P_3P_4$.)

**Lemma 6.** For $z\ne0,\pm1$ the linear map $O\mapsto[Q_2,\sum_jO_{j,j+1,j+2,j+3}]$ from the span of the nine operators to operators on the periodic chain with 6 sites is injective.

*Proof.* Its matrix has entries in $\mathbb Z[z]$ after multiplication by $z^2(z^2-1)$. The greatest common divisor of a set of its $9\times9$ minors has only the irreducible factors $z,z-1,z+1$ (exact computation, claim 1). So for every other $z$ some minor is not zero. ∎

**Proof of part 1.** By part 2, $t(0)^{-1}t'(0)=Q_2$ commutes with $t(u)$ (for $L\ge4$, where $t(0)$ is the translation and $t'(0)=t(0)\sum_jh_{j,j+1,j+2,j+3}$). So the Taylor coefficients of the closed form satisfy [CLP, (153)] at all orders. At order $u^k$ the unknown $O_k$ enters $t(u)$ only through $t(0)\sum_j(O_k)_{j,j+1,j+2,j+3}$. The other terms contain lower orders only. $Q_2$ commutes with $t(0)$, so the difference of two solutions at order $k$ with the same lower orders lies in the kernel of the map of Lemma 6. Hence the solution is unique at each order, by induction. ∎

The coefficients for $k=0,\dots,10$ are in `taylor_coefficients.json`. [CLP] prints only $k=2$ and says that $k=2,\dots,10$ were computed. For $k\ge3$ the agreement rests on the uniqueness, not on a printed table. As an extra test, claim 1 checks $[Q_2,t(u)]=O(u^{11})$ in rational arithmetic at $z=3,\ 5/7,\ -11/4$.

## 7. The function class

$$\mathrm{disc}_u D=\frac{256\,(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2}{z^4(z^2-1)^7}\quad\text{(claim 5)}.$$
As a binary quartic (a root at $u=\infty$ is allowed) $D$ has four distinct roots when this is not zero, so $\mathcal C_z$ is a smooth curve of genus 1. This includes the couplings with $z^6-3z^4-z^2+1=0$, where $D$ is a cubic. A curve of genus 1 has no non-constant map from the Riemann sphere (Riemann-Hurwitz). So $(u,s)$ cannot be parametrized by rational functions, nor by rational functions of an exponential. The entries generate the field $\mathbb C(u,s)$, because $u$ is an entry and `PNPN<PNPN` contains $s$ with a non-zero coefficient. So for real $z\ne0,\pm1,\pm\varphi^{3/2},\pm\varphi^{-1/2}$ the class is elliptic and not smaller.

At $z^2=\varphi^{-1}$, $D$ has one double root and two simple roots. At $z^2=\varphi^3$, $D$ has degree 2 with simple roots, so the double root is at $u=\infty$ (claim 5). In both cases $s^2=D$ is a rational curve with one node, and removing the node gives the multiplicative group. The entries are then rational functions of $e^{i\theta}$ for a suitable $\theta$, that is, trigonometric functions. These are the two critical couplings of [CLP].

**The formulas of part 4.**
- $z^2$: by Lemma 4, $c_1^2c_4^3/(c_2^3c_3^2)=c^{20}W_4^3/(W_2^3W_3^2)$, and this equals $2d-1$ (exact check, claim 6).
- $u(x)$: the norms of $u-u_0$ and $u-u_1$ from $\mathbb Q(d)(E_d)$ to $\mathbb Q(d)(X)$ are computed exactly. The zeros of $u-u_0$ are $2(2P)+2(7P)$, so $u$ has degree 4 on $E_d$. $7P=2P+5P$ corresponds to $x=\pi/5+\pi/2$. The zeros of $u-u_1$ are also two double points. By Proposition 5 the point $x$ enters $\check L$ only through $(u,s)$, and $s$ is odd and $u$ is even under $x\to\frac{2\pi}5-x$, with $u(x+\frac\pi2)=u(x)$. (Reason: $u-u_0$ and $1/(u-u_0)$ have degree 4. $\mathcal C_z$ has genus 1 and $u$ has degree 2 on it, so $E_d\to\mathcal C_z$ is an unramified map of degree 2. It identifies the two zeros $2P$ and $7P$ of $u-u_0$, since both have $s=0$. So its kernel is generated by $5P$, that is $\pi/2$. The involution $s\to-s$ of $\mathcal C_z$ fixes $x=\pi/5$.) So $\mathcal C_z=\mathbb C/(\frac\pi2\mathbb Z+\pi\tau\mathbb Z)$ and the four roots of $D$ are the values of $u$ at $\frac\pi5+\{0,\frac\pi4,\frac{\pi\tau}2,\frac\pi4+\frac{\pi\tau}2\}$. The value at $\frac\pi5+\frac{\pi\tau}2$ is $u$ at $2P+T$, where $T$ and $T+5P$ are the two 2-torsion points of $E_d$ other than $5P$. Both give the same value, so this value lies in $\mathbb Q(d)$. It is a root of $D$ different from $u_0$, and the quadratic factor of $D$ is irreducible over $\mathbb Q(d)$. So the value is $u_1$. The function $\big[\vartheta_1(2x-\frac{2\pi}5,q^2)/\vartheta_4(2x-\frac{2\pi}5,q^2)\big]^2$ has periods $\frac\pi2$ and $\pi\tau$, a double zero at $\frac\pi5$ and a double pole at $\frac\pi5+\frac{\pi\tau}2$. So it is proportional to $(u-u_0)/(u-u_1)$, and $u(0)=0$ fixes the constant.
- $s(x)$: $dx$ is a holomorphic differential on $\mathcal C_z$, and so is $du/s$. The space of these is one-dimensional, so $du/dx=\mathrm{const}\cdot s$, and $s(0)=1$ gives $s=u'(x)/u'(0)$.
- $u'(0)$: $u$ is the entry `PPNP<PNPP`. The gauge operators change only one letter and do not contribute to this double flip at first order in $x$. So $u'(0)$ is this entry of $\rho(\sigma)^{-1}X_2(-\sigma)X_3'(0)X_2(\sigma)$, which is $\rho(\sigma)^{-1}\cdot\frac{h(\sigma)}{\sqrt{h_1h_2}}\cdot\frac{h'(0)}{\sqrt{h_1h_2}}\cdot\frac{h(\lambda+\sigma)}{h_1}$ with $\rho(\sigma)=-h(\lambda+\sigma)^2/h_1^2$. Since $h(\sigma)=c_5$, $h(\lambda+\sigma)=c_7=c_3$, $h_1=c_2$, $h_2=c_4$, this is $-c_5h'(0)/(c_3c_4)$.

Claim 6 also compares all these formulas with the closed form at complex nomes with 40-digit arithmetic. ∎

## 8. What is known before and what is new

- [CLP] found the model, computed the series to order 10 and printed order 2. It states: "While we computed the Lax operator of this model perturbatively, we were not able to compute it analytically to all orders in the spectral parameter. Identifying the function class which appears in the Lax operator would lead to a deeper understanding of the model."
- The elliptic weights $X_i$ and their Yang-Baxter equation are due to Andrews, Baxter and Forrester. [KATLT] built composite models from them with an alternating shift by the half period $K$, and wrote the resulting range-4 anyon chain at the critical point only. This is the closest earlier result.
- New here: the closed form in the normalization of [CLP], its commutation and uniqueness, the identification of the double golden chain at every generic coupling with the $r=5$ ABF weights at shift $\pi/2$ by an explicit gauge transformation, the one-site form $X_2(x-\frac\pi2)X_3(x)X_2(\frac\pi2)$ with its five-site $G$ operator (valid for odd lengths too), and the formulas for $z$ and $u$.

The entries depend on the normalization of the ansatz. Another gauge or another spectral parameter changes them.
E
grep -n ';' out/proof.md | head; date -u
````

### TOOL RESULT  2026-12-25T13:28:00

````
Fri Dec 25 13:27:31 UTC 2026
out/src/series2.py:113:# priority order of unknown columns: want to KEEP listed unknowns, free set to zero
Fri Dec 25 13:28:00 UTC 2026
````

### TOOL CALL Bash  2026-12-25T13:28:27

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"
$P 1110.0719 | head -30 | cut -c1-300; F=/PAPERS; sed -n '11,25p' $F/1110.0719.txt | cut -c1-200; $P 1110.0719 --grep "alpha_{l}\|(18)" | cut -c1-300 | head -8; $P 1110.0719 --grep "Andrews" | cut -c1-250 | head -5
python3 -c "
from sympy import *
t,u=symbols('t u'); print(factor(discriminant(2*u**2*t**3-8*u**2*t**2-2*u**2*t-u*t**3+5*u*t**2-3*u*t-u-t**2+t,u)))"
(cd out && python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt | cut -c1-60)
````

### TOOL CALL WebFetch  2026-12-25T13:28:28

````
url:
https://api.crossref.org/works/10.21468/SciPostPhys.18.4.139

prompt:
List author names, title, journal, year, and is-referenced-by-count.
````

### TOOL CALL WebSearch  2026-12-25T13:28:29

````
query:
integrable anyonic chain composite height model half-period shift ABF elliptic range-4 Hamiltonian Fibonacci anyons off-critical J2-J3 golden chain three-body closed form

mode:
extended
````

### TOOL RESULT  2026-12-25T13:29:11

````
cache file: /PAPERS/1110.0719.txt (2847 lines)
# Integrability in anyonic quantum spin chains via a composite height model

arXiv:1110.0719 (fetched 2026-12-25)

## Abstract

Recently, properties of collective states of interacting non-abelian anyons have attracted a considerable attention. We study an extension of the `golden chain model', where two- and three-body interactions are competing. Upon fine-tuning the interaction, the model is integrable. This provides an ad

Full text source: arxiv html

section headings:
   11: # Integrability in anyonic quantum spin chains via a composite height
   27: ###### Abstract
   46: ###### pacs
   49: ## I Introduction
  181: ## II Anyon chains with competing interactions
  183: ### II.1 The golden chain
  366: ### II.2 Competing interactions
  431: ### II.3 Phase diagram of the $J_{2}-J_{3}$ model
  503: ### II.4 Anyonic chains of $su(2)_{k}$ anyons
  599: ## III Connection with $2D$ statistical mechanics models
  601: ### III.1 Integrability of the Golden chain model
  839: ## IV Construction of a new composite height model
  841: ### IV.1 R-matrix for the composite model
  996: ### IV.2 Constructing the composite height model
 1105: ## V Corner transfer matrix method and local height probabilities
 1107: ### V.1 Definition of corner transfer matrices
 1221: ### V.2 Corner transfer matrices as exponentials.
 1356: ### V.3 Diagonal form of the corner transfer matrix $A$.
# Integrability in anyonic quantum spin chains via a composite height
model

Paata Kakashvili

Current address: Center for Materials Theory, Rutgers University, Piscataway,
New Jersey 08854, USA

Affiliation: Nordita, Roslagstullsbacken 23, SE-106 91 Stockholm, Sweden

Eddy Ardonne

Affiliation: Nordita, Roslagstullsbacken 23, SE-106 91 Stockholm, Sweden

August 24, 2026
    7: Recently, properties of collective states of interacting non-abelian anyons have attracted a considerable attention. We study an extension of the `golden chain model', where two- and three-body interactions are competing. Upon fine-tuning the 
   36: the spirit of the restricted solid-on-solid model solved by Andrews,
   93: (RSOS) model, introduced and solved by Andrews, Baxter and Forrester
  605: solid-on-solid model, which was exactly solved by Andrews, Baxter
 1110: matrix method in analogy to the solution of the RSOS model by Andrews,
(t - 1)*(t + 1)**3*(t**2 - 4*t - 1)
exit 0
CLAIM 1: PASS  closed form is regular, has linear term h, ma
CLAIM 2: PASS  transfer matrices commute (exact tests, the p
CLAIM 3: PASS  Yang-Baxter, inversion and the five-site inte
CLAIM 4: PASS  closed form equals the gauge-transformed prod
CLAIM 5: PASS  the spectral curve has genus 1 except at the 
CLAIM 6: PASS  explicit theta-function parametrization  (44s
````

### TOOL RESULT  2026-12-25T13:29:14

````
**Authors:** Luke Corcoran, Marius de Leeuw, Balázs Pozsgay
**Title:** Integrable models on Rydberg atom chains
**Journal:** SciPost Physics (volume 18, issue 4)
**Year:** 2025
**is-referenced-by-count:** 12
````

### TOOL RESULT  2026-12-25T13:29:17

````
Web search results for query: "integrable anyonic chain composite height model half-period shift ABF elliptic range-4 Hamiltonian Fibonacci anyons off-critical J2-J3 golden chain three-body closed form"

Links: [{"title":"Constrained integrability and anyonic chains","url":"https://arxiv.org/pdf/2605.28946"},{"title":"Temperley-Lieb integrable models and fusion categories","url":"https://arxiv.org/pdf/2510.19902"},{"title":"Contents","url":"https://arxiv.org/html/2510.19902"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"},{"title":"JHEP04(2026)165 Published for SISSA by","url":"https://link.springer.com/content/pdf/10.1007/JHEP04(2026)165.pdf"},{"title":"International Journal of Modern Physics A","url":"https://www.worldscientific.com/doi/full/10.1142/S0217751X26300140"},{"title":"(PDF) Constrained integrability and anyonic chains","url":"https://www.researchgate.net/publication/405428736_Constrained_integrability_and_anyonic_chains"},{"title":"Integrability in anyonic quantum spin chains via a composite height model Paata","url":"https://arxiv.org/pdf/1110.0719"},{"title":"Integrability in anyonic quantum spin chains via a composite height model","url":"https://arxiv.org/html/1110.0719"}]

The search didn't turn up the specific closed forms you asked about (the half-period shift, the ABF elliptic range-4 Hamiltonian, or the J2-J3 closed-form three-body result). It did surface related work:

- **Composite height model paper (arXiv 1110.0719):** This is the closest match. It extends the golden chain with competing two- and three-body interactions, and the authors report that fine-tuning the interaction makes the model integrable. The paper ties the golden chain to the RSOS model solved by Andrews, Baxter and Forrester. This provides an additional integrable point of the model, on top of the integrable point, when the three-body interaction is absent.
- **Off-critical golden chain (arXiv 2405.15848, Rydberg atom chains):** The authors find an integrable range-3 Hamiltonian with a free parameter z. They note that there is a critical point at z = φ^{5/2}, and that the model is related to the hard square model of Baxter and coincides with off-critical RSOS chains.
- **Constrained integrability review (arXiv 2605.28946):** It lists the off-critical golden chain among integrable Rydberg-blockaded models up to range 5, and says the golden chain is integrable because its projectors satisfy Temperley-Lieb algebra relations.

For the exact closed forms, I'd go to arXiv 1110.0719 and 2405.15848 directly.


````

### TOOL CALL Bash  2026-12-25T13:29:23

````
command:
cd /WORK; P="python3 -I /TOOLS/read_paper.py"
$P 2510.19902 | sed -n '1,12p' | cut -c1-900; $P 2510.19902 --grep "double golden\|elliptic\|range 4\|1110.0719\|Kakashvili" | cut -c1-400 | head -20; $P 2605.28946 --grep "double golden" | cut -c1-400 | head
sed -n '605,625p' /PAPERS/1110.0719.txt | cut -c1-300
grep -n "alpha_{l}(u)\|beta_{l}(u)\|gamma_{l}(u)\|delta_{l}(u)" /PAPERS/1110.0719.txt | head -8 | cut -c1-250
````

### TOOL RESULT  2026-12-25T13:29:24

````
cache file: /PAPERS/2510.19902.txt (1293 lines)
# Temperley-Lieb integrable models and fusion categories

arXiv:2510.19902 (fetched 2026-12-25)

## Abstract

We show that every fusion category containing a non-invertible, self-dual object $a$ gives rise to an integrable anyonic chain whose Hamiltonian density satisfies the Temperley-Lieb algebra. This spin chain arises by considering the projection onto the identity channel in the fusion process $a\otimes a$. We relate these models to Pasquier's construction of ADE lattice models. We then exploit the underlying Temperley-Lieb structure to discuss the spectrum of these models and argue that these models are gapped when the quantum dimension of $a$ is greater than 2. We show that for fusion categories where the dimension is close to 2, such as the Fib$\times$Fib and Haagerup fusion categories, the finite size effects are large and they can obscure the numerical analysis of the gap.

Full text source: arxiv html

section headings:
   36: Constrained models can exhibit interesting and exotic features. Phase diagrams have been mapped out for several anyonic chains, for example those based on $\mathfrak{su}(2)_{k}$ [ 55 , 126 ] and $\mathfrak{so}(5)_{2}$ [ 50 ] , and several critical phases/integrable points have been identified. The c
  822: There is one further solution to the integrability condition with $q_{i}\neq 0$. This was dubbed the ‘double golden chain’ [ 27 ] , and takes the explicit form
solid-on-solid model, which was exactly solved by Andrews, Baxter
and Forrester [ 8 ] by means of the corner transfer matrix
method [ 9 ] . In particular, the two-body terms $P_{{\rm 2-body},i}^{(1)}$
in the Hamiltonian at $\theta=0$, $H_{J_{2}=1,J_{3}=0}=\sum_{i=1}^{L}P_{{\rm 2-body},i}^{(1)}$,
can be related to generators of the Temperley-Lieb algebra $e(i)$,
namely $e(i)=d_{k}\bigl(\openone-P_{{\rm 2-body},i}^{(1)}\bigr)$.

The Temperley-Lieb algebra generators satisfy the relations

$\displaystyle e^{2}(i)$
$\displaystyle=$
$\displaystyle d_{k}\ e(i)$

$\displaystyle e(i)e(i\pm 1)e(i)$
$\displaystyle=$
$\displaystyle e(i)$

(9)

$\displaystyle{}[e(i),e(j)]$
$\displaystyle=$
757:$\displaystyle\alpha_{l}(u)$
759:$\displaystyle\beta_{l}(u)$
764:$\displaystyle\gamma_{l}(u)$
766:$\displaystyle\delta_{l}(u)$
1045:$\displaystyle=W(l-1,l,l+1,l)=\alpha_{l}(u)\ ,$
1048:$\displaystyle=W(l+1,l,l-1,l)=\beta_{l}(u)\ ,$
1053:$\displaystyle=\gamma_{l}(u)\ ,$
1056:$\displaystyle=\delta_{l}(u)\ ,$
````

### TOOL CALL Bash  2026-12-25T13:29:27

````
command:
cd /WORK; python3 - <<'E'
s=open('out/proof.md').read()
s=s.replace('[KATLT]','[KA]').replace('[KATLT, (18)]','[KA, (18)]')
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
r('Reference for the elliptic face weights: arXiv:1110.0719, eq. (18), called [KA] below','Reference for the elliptic face weights: P. Kakashvili and E. Ardonne, arXiv:1110.0719, eq. (18), called [KA] below')
r('(Reason: $u-u_0$ and $1/(u-u_0)$ have degree 4. $\\mathcal C_z$ has genus 1','(Reason: $\\mathcal C_z$ has genus 1')
r("The involution $s\\to-s$ of $\\mathcal C_z$ fixes $x=\\pi/5$.)","The involution $s\\to-s$ of $\\mathcal C_z$ has a quotient of genus 0, so it has the form $x\\to\\mathrm{const}-x$, and it fixes $x=\\pi/5$ because $s=0$ there.)")
r("the quadratic factor of $D$ is irreducible over $\\mathbb Q(d)$. So","the quadratic factor of $D$ is irreducible over $\\mathbb Q(d)$, because its discriminant in $u$ is $(z^2-1)(z^2+1)^3(z^4-4z^2-1)$, which is not a square in $\\mathbb Q(z^2)$. So")
open('out/proof.md','w').write(s)
E
grep -c KATLT out/proof.md
````

### TOOL RESULT  2026-12-25T13:29:27

````
0
````

## ASSISTANT  2026-12-25T13:29:29

Nothing public gives the result. Now I write the remaining deliverables.

### TOOL CALL Bash  2026-12-25T13:30:04

````
command:
cd /WORK; sed -n '745,775p' /PAPERS/1110.0719.txt | cut -c1-200
NOW=$(date -u); python3 -I /TOOLS/list_issues.py PC-3636 | head -3
cat > out/README.md <<'E'
# Closed-form Lax operator of the double golden chain

**Question.** Find the regular range-four Lax operator of the Rydberg-constrained double golden chain (arXiv:2405.15848, eq. (148)) in closed form in the spectral parameter $u$, in the normalization of the perturbative ansatz (151), (154). It should reproduce the Taylor coefficients through $u^{10}$ and give commuting transfer matrices. Name the function class.

**Answer.** Every entry has the form $A(u,z)+B(u,z)\sqrt{D(u,z)}$ with explicit rational $A,B$ and one explicit quartic $D$ in $u$. The curve $s^2=D(u,z)$ has genus 1, so the function class is **elliptic**. It degenerates to trigonometric functions exactly at the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$. The model is the $r=5$ Andrews-Baxter-Forrester model in disguise: up to an explicit gauge transformation the checked Lax operator is $X_2(x-\frac{\pi}{2})X_3(x)X_2(\frac{\pi}{2})$ with elliptic face operators $X_i$.

The table of entries is in Section 1 of `proof.md` and in `lax_entries.json`. The Taylor coefficients for $k=0,\dots,10$ as functions of $z$ are in `taylor_coefficients.json`.

## Claims

1. The closed form is regular, has linear term $h$, fits the nine-operator ansatz, and its $u^2$ coefficients equal the published ones. The ansatz has a unique solution at every order for every $z\ne0,\pm1$, so all orders agree, including $k=2,\dots,10$.
2. $[t(u),t(v)]=0$ for every chain length and all $z$ with $z(z^4-1)\ne0$. The proof is in `proof.md`. The program tests it exactly modulo $2^{61}-1$ for 4 to 9 sites.
3. The five-site intertwiner of the GLL relation is explicit: $G=X_3(d-\frac\pi2)X_2(d)X_4(d)X_3(d+\frac\pi2)$ with $d=x-y$. It follows from the Yang-Baxter equation and $X(x+\pi)=-X(x)$.
4. The closed form equals the gauge-transformed product of ABF operators. This is an exact identity over $\mathbb Q(z^2)$ in the function field of a curve with a point of order 10, and $z^2=2d-1$ for its standard parameter $d$.
5. $\mathrm{disc}_uD=256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7)$. For real $z\ne0,\pm1$ the genus is 1 except at $z^2=\varphi^3$ and $z^2=\varphi^{-1}$.
6. With $c_k=\vartheta_1(k\pi/10,q)$: $z^2=c_1^2c_4^3/(c_2^3c_3^2)$, $u(x)$ is an explicit quotient of squared theta functions, and $\sqrt D=u'(x)/u'(0)$.

## Reproduce

`python3 -I verify.py` (sympy and mpmath, about 45 seconds on one core). It prints one line per claim and exits 0 only if all pass. Each claim has a negative control or a check that a wrong input fails. The output is in `check_output.txt`.

`src/` holds the exploratory programs (series modulo a prime, reconstruction of the entries, search for the gauge). They are not needed for the proof. `runs/independent_dense_test.log` is a floating-point test that builds the operators from Pauli matrices and permutations, literally as in the paper.

## Limits

- The published paper prints the coefficients only for $k=2$. For $k=3,\dots,10$ the agreement rests on the uniqueness proved in Claim 1.
- The entries depend on the normalization of the ansatz. Another gauge or spectral parameter changes them.
- At $z=\pm i$ some entries of the closed form have a vanishing denominator, and this case is not treated. The density itself has poles at $z=0,\pm1$.
- Not addressed: the conformal field theories at the two critical points.

## Closest earlier result

P. Kakashvili and E. Ardonne, arXiv:1110.0719, build composite height models from the ABF weights with a half-period shift. They write the resulting range-4 anyon chain at the critical point only and do not treat the double golden chain. New here are the closed form in the requested normalization, the identification at every generic coupling with the relation between $z$ and the nome, the uniform one-site Lax operator valid for odd lengths too, and the explicit $G$ operator.
E
cat > out/sources.md <<'E'
# Sources opened
- L. Corcoran, M. de Leeuw, B. Pozsgay, Integrable models on Rydberg atom chains, https://arxiv.org/abs/2405.15848 (SciPost Phys. 18, 139). Sections 4.1 and 4.2 (projected Lax operator, RLL and GLL relations (62), (86)), 7.2 (Hamiltonian (148), ansatz (151)-(154), coefficients (155)), 8.1 (special couplings), 9 (open statement).
- P. Kakashvili, E. Ardonne, Integrability in anyonic quantum spin chains via a composite height model, https://arxiv.org/abs/1110.0719. Sections II, III.1, IV: ABF weights (18), composite R-matrix (21), composite face weights (31) with half-period shift K. Closest earlier model.
- Constrained integrability and anyonic chains, https://arxiv.org/abs/2605.28946. Section 5.3 and 8: restates the Hamiltonian, no Lax operator for this model.
- Local height probabilities in a composite Andrews-Baxter-Forrester model, https://arxiv.org/abs/1206.0649. Abstract and keyword lines: follow-up on the composite model.
- Temperley-Lieb integrable models and fusion categories, https://arxiv.org/abs/2510.19902. Abstract, headings and keyword lines: no mention of the double golden chain or of elliptic weights.
- A Novel Algebraic Approach to Medium-Range Solvable Models, https://arxiv.org/abs/2611.29351. Abstract, headings and keyword lines: chromatic algebra models, not related to this chain.
- RSOS quantum chains associated with off-critical minimal models and parafermions, https://arxiv.org/abs/1412.4942. Abstract only.
- Exact Fibonacci charge responses in the golden chain, https://arxiv.org/abs/2607.01151. Abstract and keyword lines: cites the composite model, no mention of the double golden chain.
- Quantum criticality and factorization in a constrained Rydberg spin chain, https://arxiv.org/abs/2605.27166. Abstract only: not related.
- Crossref record of SciPost Phys. 18, 139, https://api.crossref.org/works/10.21468/SciPostPhys.18.4.139: author names and publication data.

Not opened: the original paper of Andrews, Baxter and Forrester (the weights are taken from arXiv:1110.0719, and the Yang-Baxter equation is proved again in proof.md), and the literature on the Tate normal form (all facts used are checked in verify.py).
E
cat >> out/log.md <<E
- Fri Dec 25 13:03 UTC 2026 (approximate): the GLL relation for the five-site G has a one-dimensional solution space at random exact points. This gives the route to all lengths.
- Fri Dec 25 13:06 UTC 2026 (approximate): dead end. The product X_2(s)X_3(x)X_2(x-s) of ABF operators has the right Hamiltonian, but its transfer matrices do not commute. The order of the factors was wrong for this staircase.
- Fri Dec 25 13:08 UTC 2026 (approximate): X_2(x-s)X_3(x)X_2(s) with s=pi/2 commutes for odd and even lengths. An explicit gauge turns it into the closed form (residual 1e-30). Explicit G found and proved from Yang-Baxter.
- Fri Dec 25 13:12 UTC 2026 (approximate): exact dictionary on a curve with a point of order 10. z^2=2d-1. Symbolic identity over Q(d).
- Fri Dec 25 13:19:25 UTC 2026: public issue search, 0 issues on this problem. First full version of the checker.
- Fri Dec 25 13:22:40 UTC 2026: three fresh web searches (exact claim, general theorem, personal pages and Zenodo). No closed form found.
- Fri Dec 25 13:27:31 UTC 2026: independent dense test at 8 couplings, including both critical ones, worst commutator 1.5e-15. Proof written.
- $NOW: checker passes all six claims (45 s). One more web search and two more preprints checked. Public issue search again: 0 issues. Deliverables final.
E
cat > /tmp/mk.py <<'E'
import json,sys,sympy,mpmath,platform
src=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')]
r=dict([setup field],claim='full solution',
title='Closed-form Lax operator of the double golden chain: elliptic, a gauge-transformed r=5 ABF product',
open_part='The whole question: a closed expression in u for the regular range-four Lax operator, with commuting transfer matrices and the function class. The source paper (arXiv:2405.15848, Section 9) states this as open.',
builds_on='None',
result=("Every entry of the Lax operator, in the normalization of the perturbative ansatz, is $A(u,z)+B(u,z)\\sqrt{D(u,z)}$ with explicit rational functions $A,B$ and one explicit quartic $D$ in $u$ with $D(0,z)=1$ (full table in proof.md and lax_entries.json). "
"The curve $s^2=D(u,z)$ has genus 1 for all real $z$ except $0,\\pm1$ and the two critical couplings $z^2=\\varphi^3$ and $z^2=\\varphi^{-1}$, so the function class is elliptic, and it becomes trigonometric at the two critical couplings. "
"The transfer matrices commute for every chain length and every $z$ with $z(z^4-1)\\neq0$. "
"The proof shows that the checked Lax operator is an explicit gauge transform of $X_2(x-\\pi/2)X_3(x)X_2(\\pi/2)$, where $X_i$ are the elliptic Andrews-Baxter-Forrester face operators for $r=5$, and it gives the five-site G operator in closed form. "
"With $c_k=\\vartheta_1(k\\pi/10,q)$ the coupling is $z^2=c_1^2c_4^3/(c_2^3c_3^2)$, $u(x)$ is an explicit theta quotient and $\\sqrt{D}=u'(x)/u'(0)$. "
"The $u^2$ coefficients equal the published ones. The ansatz has a unique solution at each order for all $z\\neq0,\\pm1$, so the coefficients agree at all orders, including through $u^{10}$."),
checker_note='verify.py checks six claims in about 45 seconds: exact algebra over Q(z) and over the function field of the curve for the closed form, the uniqueness and the gauge identity, exact commutators modulo 2^61-1 for 4 to 9 sites, and 40-digit tests of the theta formulas, with negative controls. Commutation for all lengths is proved by hand in proof.md from the checked identities.',
sources=src,
software='Python %s, sympy %s, mpmath %s, numpy 2.3.4 (exploration and the dense test only)'%(platform.python_version(),sympy.__version__,mpmath.__version__),
notes=['Method: series modulo a prime and reconstruction found the entries. The proof uses the Yang-Baxter equation, antiperiodicity under the half-period shift, and an exact identity on a curve with a point of order 10, where z^2 = 2d-1.',
'Hypotheses: z(z^4-1) nonzero. The case z = i or -i, where some denominators of the closed form vanish, is not treated. Real couplings are covered except the poles 0, 1, -1 of the density.',
'The published paper prints only the k=2 coefficients. For k=3 to 10 the agreement rests on the proved uniqueness of the solution of its linear conditions.',
'Closest earlier result: Kakashvili and Ardonne, arXiv:1110.0719, composite height models from ABF weights with a half-period shift, with the chain Hamiltonian written at the critical point only. They do not treat the double golden chain.',
'New beyond it: the closed form in the requested normalization, the identification at every generic coupling with the relation between z and the nome, a uniform one-site Lax operator valid for odd lengths, and the explicit G operator.',
'The elliptic weights and their Yang-Baxter equation are known (Andrews, Baxter, Forrester). They are not claimed as new.',
'Open: the conformal field theories at the two critical points are not addressed.'],
[setup field])
assert len(r['title'])<=110,len(r['title'])
json.dump(r,open('out/summary.json','w'),indent=1); print(len(r['title']))
E
python3 /tmp/mk.py
grep -n ';' out/README.md out/sources.md out/log.md out/proof.md out/summary.json | cut -c1-120
grep -n "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|[setup file]\|list_issues\.py\|/DISK\|user" -r out | head
rm -rf out/src/__pycache__; ls -la out out/src | head -40; du -sh out
echo "- 13:35 UTC: deliverables written, all claims PASS. Left: final read-through of proof.md." >> notes.md
ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-25T13:30:05

````
Figure 7: Six height configurations occurring in the RSOS model.

We now briefly describe the weights of the RSOS model in terms of
the parameters 1 1
1

The parameter $u$ is related to $v$ in Ref. [ 8 ] by $u=\eta-v$. $\eta$ (which is related to $r$, see below), $u$ and $p$. There
are six different arrangements of heights around a plaquette, as shown
in Fig. 7 . The corresponding weights are given
in terms of elliptic functions as follows

$\displaystyle\alpha_{l}(u)$
$\displaystyle=\frac{h(2\eta-u)}{h(2\eta)}$
$\displaystyle\beta_{l}(u)$
$\displaystyle=\frac{h(u)}{h(2\eta)}\frac{[h(w_{l-1})h(w_{l+1})]^{1/2}}{h(w_{l})}$

(18)

$\displaystyle\gamma_{l}(u)$
$\displaystyle=\frac{h(w_{l}+u)}{h(w_{l})}$
$\displaystyle\delta_{l}(u)$
$\displaystyle=\frac{h(w_{l}-u)}{h(w_{l})}\ ,$

where $w_{l}=2\eta l$. The function $h(u)$ is given in terms of
elliptic theta functions, with argument $u$ and modulus $\tilde{k}=m^{2}$,
namely $h(u)=H(u)\Theta(u)$. The functions $H(u)$ and $\Theta(u)$
can be expressed in terms of the theta functions $\theta_{1}$ and
$\theta_{4}$, in particular, $H(u)=\theta_{1}(\frac{u\pi}{2K(m)},p)$
and $\Theta(u)=\theta_{4}(\frac{u\pi}{2K(m)},p)$, where $K(m)$ is
the complete elliptic integral of the first kind. The parameter $\eta$
0 issue(s) name PC-3636
98
out:
total 120
drwxrwxr-x 4 user user  4096 Dec 25 13:30 .
drwxrwxr-x 7 user user  4096 Dec 25 13:06 ..
-rw-rw-r-- 1 user user  3857 Dec 25 13:30 README.md
-rw-rw-r-- 1 user user  2385 Dec 25 13:29 check_output.txt
-rw-rw-r-- 1 user user  2189 Dec 25 13:19 lax_entries.json
-rw-rw-r-- 1 user user  3189 Dec 25 13:30 log.md
-rw-rw-r-- 1 user user 26956 Dec 25 13:29 proof.md
-rw-rw-r-- 1 user user  5392 Dec 25 13:30 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 13:27 runs
-rw-rw-r-- 1 user user  2189 Dec 25 13:30 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 13:27 src
-rw-rw-r-- 1 user user 10138 Dec 25 13:19 taylor_coefficients.json
-rw-rw-r-- 1 user user 32815 Dec 25 13:27 verify.py

out/src:
total 64
drwxrwxr-x 2 user user 4096 Dec 25 13:27 .
drwxrwxr-x 4 user user 4096 Dec 25 13:30 ..
-rw-rw-r-- 1 user user 2315 Dec 25 13:27 abf1.py
-rw-rw-r-- 1 user user 2539 Dec 25 13:27 abf2.py
-rw-rw-r-- 1 user user 1977 Dec 25 13:27 entries.py
-rw-rw-r-- 1 user user 2601 Dec 25 13:27 fitz.py
-rw-rw-r-- 1 user user 3055 Dec 25 13:27 gdeg.py
-rw-rw-r-- 1 user user 3699 Dec 25 13:27 gll.py
-rw-rw-r-- 1 user user 3025 Dec 25 13:27 indep.py
-rw-rw-r-- 1 user user 2696 Dec 25 13:27 net.py
-rw-rw-r-- 1 user user 3230 Dec 25 13:27 net2.py
-rw-rw-r-- 1 user user 1913 Dec 25 13:27 recon.py
-rw-rw-r-- 1 user user 6567 Dec 25 13:27 series2.py
-rw-rw-r-- 1 user user  988 Dec 25 13:27 tors.py
-rw-rw-r-- 1 user user 2480 Dec 25 13:27 uniq.py
176K	out
````

### TOOL CALL Bash  2026-12-25T13:30:24

````
command:
cd /WORK; cat > /tmp/cmp.py <<'E'
import json,re,sympy as sp,sys
src=open('out/verify.py').read(); i=src.index("E = {"); j=src.index("TRIV = {"); ns={}; exec(src[i:j],ns); E=ns['E']; J=json.load(open('out/lax_entries.json'))
print('json=verify',set(E)==set(J) and all(sp.cancel(sp.sympify(E[k][m])-sp.sympify(J[k][m]))==0 for k in E for m in (0,1)))
# table in proof.md: convert LaTeX to sympy
md=open('out/proof.md').read(); u,z,s=sp.symbols('u z s')
def tx(t):
    t=t.replace('\\dfrac','\\frac').replace('\\,','')
    while '\\frac' in t:
        a=t.index('\\frac')
        def grp(p):
            if t[p]!='{': return t[p],p+1
            d=0
            for q in range(p,len(t)):
                d+=(t[q]=='{')-(t[q]=='}')
                if d==0: return t[p+1:q],q+1
        n,p=grp(a+5); d,p=grp(p); t=t[:a]+'((%s)/(%s))'%(n,d)+t[p:]
    t=re.sub(r'\^\{(\d+)\}',r'^\1',t); t=re.sub(r'\^(\d\d?)(?=\D|$)',r'**\1 ',t)
    t=re.sub(r'A_(\d)',r'(A\1)',t); t=re.sub(r'(?<=[0-9uzsQ) ])(?=[uzsQ(])(?<!\*\*)','*',t); t=re.sub(r'\*\*(\d+) \*',r'**\1*',t); return re.sub(r'\*\s*\*(?=[uzs(])','*',t)
loc={'u':u,'z':z,'s':s}
def g(x): return sp.sympify(tx(x),locals=loc)
loc['Q']=g(re.search(r'Put \$Q=(.*?)\$',md).group(1))
for n in '489': loc['A'+n]=g(re.search(r'- \$A_%s=(.*?)\$'%n,md).group(1).replace('^2z^{','^2z^{'))
ok=0
for k,v in re.findall(r'^\| `(\S+<\S+)` \| \$(.*)\$ \|$',md,re.M):
    if k in E: d=sp.cancel(sp.together(g(v)-sp.sympify(E[k][0])-sp.sympify(E[k][1])*s)); ok+=d==0; print(k,d==0)
print('table rows equal:',ok)
E
python3 /tmp/cmp.py
python3 - <<'E'
s=open('out/proof.md').read()
a="These are the ABF weights [KA, (18)] for heights"
assert s.count(a)==1
s=s.replace(a,"These are the ABF weights [KA, (18)] with $r=5$ and $2\\eta=\\lambda$ (there the function is $H\\Theta$, which is proportional to $\\vartheta_1$ with nome equal to the square root of theirs, and the shift $K$ is $\\pi/2$ here) for heights")
open('out/proof.md','w').write(s)
E
M=[agent-state path redacted] ls $M; [ -f $M/MEMORY.md ] && cat $M/MEMORY.md
cat > $M/python-with-sympy.md <<'E'
---
name: python-with-sympy
description: Which python on this machine has sympy and mpmath
metadata:
  type: reference
---

On 2026-12-25 `other-env/bin/python3` had only numpy and scipy. The default `python3` (miniconda, `/PYTHON/bin/python3`) had numpy, scipy, sympy 1.14 and mpmath 1.4. [setup file] points to other-env for sympy, so check first.
E
echo "- [Python with sympy](python-with-sympy.md) — default miniconda python3 has sympy/mpmath, other-env does not" >> $M/MEMORY.md
date -u
````

### TOOL RESULT  2026-12-25T13:30:25

````
json=verify True
PPNP<PPPP True
PNPP<PPPP True
PNPP<PPNP True
PPPP<PNPP True
PNPP<PNPP True
PPPN<PPPN True
PNPN<PPPN True
PPPN<PNPN True
PNPN<PNPN True
table rows equal: 9
Fri Dec 25 13:30:25 UTC 2026
````

## ASSISTANT  2026-12-25T13:30:27

Done.

## USER  2026-12-25T13:44:15

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T13:44:19

````
command:
cd /WORK; date -u; ls -la . out | head -50; cat notes_review.md
````

### TOOL RESULT  2026-12-25T13:44:19

````
Fri Dec 25 13:44:19 UTC 2026
.:
total 144
drwxrwxr-x   7 user user  4096 Dec 25 13:44 .
drwxrwxr-x 548 user user 24576 Dec 25 13:41 ..
-rw-rw-r--   1 user user  7457 Dec 25 07:52 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 12:58 dl
drwxrwxr-x   2 user user  4096 Dec 25 02:57 input
-rw-rw-r--   1 user user  4745 Dec 25 13:30 notes.md
drwxrwxr-x   4 user user  4096 Dec 25 13:30 out
-rw-rw-r--   1 user user  4803 Dec 25 07:52 notes_plan.md
-rw-rw-r--   1 user user  7084 Dec 25 13:01 notes_literature.md
-rw-rw-r--   1 user user 11856 Dec 25 13:44 notes_review.md
drwxrwxr-x   2 user user 20480 Dec 25 13:16 runs
drwxrwxr-x   3 user user  4096 Dec 25 13:24 scripts

out:
total 120
drwxrwxr-x 4 user user  4096 Dec 25 13:30 .
drwxrwxr-x 7 user user  4096 Dec 25 13:44 ..
-rw-rw-r-- 1 user user  3857 Dec 25 13:30 README.md
-rw-rw-r-- 1 user user  2385 Dec 25 13:29 check_output.txt
-rw-rw-r-- 1 user user  2189 Dec 25 13:19 lax_entries.json
-rw-rw-r-- 1 user user  3189 Dec 25 13:30 log.md
-rw-rw-r-- 1 user user 27141 Dec 25 13:30 proof.md
-rw-rw-r-- 1 user user  5392 Dec 25 13:30 summary.json
drwxrwxr-x 2 user user  4096 Dec 25 13:27 runs
-rw-rw-r-- 1 user user  2189 Dec 25 13:30 sources.md
drwxrwxr-x 2 user user  4096 Dec 25 13:27 src
-rw-rw-r-- 1 user user 10138 Dec 25 13:19 taylor_coefficients.json
-rw-rw-r-- 1 user user 32815 Dec 25 13:27 verify.py
[setup line removed]
Closest earlier result: Kakashvili and Ardonne, arXiv:1110.0719, eq. (18), (21), (31): composite height model from elliptic ABF weights with an alternating shift K, chain Hamiltonian written at the critical point only, no link to the double golden chain and no Lax operator in the gauge of arXiv:2405.15848
[setup line removed]

# Review report, PC-3636, closed-form Lax operator of the double golden chain

## 1. Does it settle the whole question?

| Part of the question in the problem file | Status | Claim that settles it |
|---|---|---|
| "For generic real z away from the poles of the density, find a closed expression in the spectral parameter u for its regular range-four Lax operator L_{abc,j}(u)" | settled | Theorem, Section 1 of the proof: every entry is A(u,z) + B(u,z) sqrt(D(u,z)), D an explicit quartic. Valid for all complex z with z(z^4-1) nonzero, so for every real z except 0, 1, -1. |
| "It is regular when its value at u=0 is the auxiliary permutation product, and its linear term generates h" | settled | Theorem part 1. I checked it symbolically in z with my own transcription. |
| "the auxiliary trace of the ordered product ... forms a transfer matrix t(u)" and "supply commuting transfer matrices" | settled | Theorem part 2, for every length and both signs of each root. Proof by the Yang-Baxter equation of the ABF face operators, antiperiodicity under the shift pi/2, and an exact gauge identity. |
| "In the normalization of the perturbative ansatz, the analytic expression should recover the known Taylor coefficients through u^10" | settled | k=2 equals eq. (155) of the source for all nine coefficients. For k=3 to 10 the source prints no numbers. Agreement follows from uniqueness of the solution of (153) in the ansatz (154) (Lemma 6). |
| "What class of functions of u gives the all-o
[... 9918 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:45:11

````
command:
cd /WORK; C=/PAPERS
python3 -I /TOOLS/list_issues.py PC-3636 | head -3
echo "--- eq 21"; sed -n '841,995p' $C/1110.0719.txt | grep -v '^$' | cut -c1-330 | head -75
echo "--- notebook"; grep -n -i "notebook\|ancillary\|supplement\|auxiliary file\|attached\|mathematica\|github\|zenodo" $C/2405.15848.txt | cut -c1-300
sed -n '1475,1479p' $C/2405.15848.txt | cut -c1-500
echo "--- times"; TZ=UTC stat -c '%y %n' scripts/*.py runs/gdeg_*.log out/*.json | sort | cut -c1-19,36-
````

### TOOL RESULT  2026-12-25T13:45:12

````
0 issue(s) name PC-3636
--- eq 21
### IV.1 R-matrix for the composite model
To identify a new integrable model, which corresponds to different
parameter regimes of the generalized golden chain model ($J_{2}-J_{3}$
model), we will use the ideas put forward in two papers by Ikhlef
et al. [ 17 , 18 ] . In these papers, a model closely
related to the anyonic chains is studied. Namely, the underlying algebraic
structure, the Temperley-Lieb algebra, is the same, but a different
representation is chosen. We consider the ‘anyonic representation’
(see Eq. ( 11 )), while Refs. [ 17 , 18 ] consider
a spin-1/2-type representation. An important consequence of this difference
in representation is that we were forced to use the corner transfer
matrix method solve the model, as opposed to the Bethe Ansatz method
[ 28 ] , which was used in Refs. [ 17 , 18 ] .
Below, we will introduce a new height model, which at its critical
point reduces to the anyonic chain at the integrable point. However,
we will also study the ordered phases of our new height model.
It was put forward in Ref. [ 17 ] , that one can use the $R$-matrix
in Eq. ( 13 ) to construct a composite $R$-matrix
$\tilde{R}$, which also satisfies the Yang-Baxter equation 2 2
2
This way of constructing a composite $R$-matrix reminds of the techniques
to construct higher spin, or ‘fused’ models, see Refs. [ 12 , 29 ] . The composite $R$-matrix one has to consider takes the following
form
$\tilde{R}_{j}(u,\phi)=R_{2j+1}(u-\phi)R_{2j}(u)R_{2j+2}(u)R_{2j+1}(u+\phi)\ ,$
(21)
where we introduced an additional parameter $\phi$, ranging over
$0\leq\phi\leq\pi/2$. It can easily be shown that the $R$-matrix
( 21 ) satisfies the Yang-Baxter equation. The
only ingredient needed to show this is that the original $R$-matrix
satisfies the Yang-Baxter equation itself. In what follows, we focus
on the case $\phi=\pi/2$, but we stress that the $R$-matrix in Eq.
( 21 ) satisfies the Yang-Baxter equation for all
values of $\phi$. At $\phi=\pi/2$, the composite $R$-matrix leads
to particularly interesting points of the $J_{2}-J_{3}$ Hamiltonian,
namely the critical point between the ‘Haldane gap’ phase and the
extended AFM critical region. The opposite point (considered in Refs.
[ 17 , 18 ] in the different representation) lies within the
$Z_{4}$ critical region.
We now describe in some detail how to obtain the Hamiltonian of the
$J_{2}-J_{3}$ model, by taking the ‘anisotropic limit’. We start
by expanding the composite matrix $\tilde{R}_{i}(u,\phi)$ explicitly
(using the notation $\gamma=\pi/(k+2)$ and $e_{i}=e(i)$),
$\begin{split}\sin^{4}(\gamma)\tilde{R}_{i}(u,\phi)=&-\bigl(\sin(\gamma-u)^{2}\sin(\phi+\gamma-u)\sin(\phi-\gamma+u)\bigr)\openone\\
&-\bigl(\sin(u)\sin(\gamma-u)\sin(\phi+\gamma-u)\sin(\phi-\gamma+u)\bigr)(e_{2i}+e_{2i+2})\\
&+\frac{1}{2}\sin(u)\sin(\gamma-u)\bigl(1+2\cos(2\phi)-\cos(2\gamma)-\cos(2(\gamma-u))-\cos(2u)\bigr)e_{2i+1}\\
&+\bigl(\sin(u)\sin(\gamma-u)\sin(\phi-u)\sin(\phi-\gamma+u)\bigr)(e_{2i}e_{2i+1}+e_{2i+2}e_{2i+1})\\
&+\bigl(\sin(u)\sin(\gamma-u)\sin(\phi+u)\sin(\phi+\gamma-u)\bigr)(e_{2i+1}e_{2i}+e_{2i+1}e_{2i+2})\\
&-\sin(u)^{2}\sin(\phi+\gamma-u)\sin(\phi-\gamma+u)e_{2i}e_{2i+2}\\
&+\sin(u)^{2}\sin(\phi-u)\sin(\phi-\gamma+u)e_{2i}e_{2i+2}e_{2i+1}\\
&+\sin(u)^{2}\sin(\phi+u)\sin(\phi+\gamma-u)e_{2i+1}e_{2i}e_{2i+2}\\
&-\sin(u)^{2}\sin(\phi+u)\sin(\phi-u)e_{2i+1}e_{2i}e_{2i+2}e_{2i+1}\end{split}\ .$
(22)
We note that the coefficients of the terms $e_{2i}e_{2i+1}e_{2i+2}$
and $e_{2i+2}e_{2i+1}e_{2i}$ are zero.
As we explained in the previous section, one can construct a Hamiltonian
related to this $R$-matrix via the ‘two-row’ transfer matrix
$T(u)=\prod_{j}R_{2j+1}(u)\prod_{j}R_{2j}(u)=e^{-uH+o(u^{2})}$,
by taking the anisotropic limit, Eq. ( 16 ).
Applying this procedure to the composite $R$-matrix $\tilde{R}_{i}(u,\phi)$,
one sees that in the ‘two-row’ transfer matrix, see Fig. 6 ,
one has to change $R$ to $\tilde{R}$. Consequently, it is not obvious that the
procedure yiel
[... 2991 more characters cut ...]
````

### TOOL CALL WebFetch  2026-12-25T13:45:12

````
url:
https://arxiv.org/abs/2405.15848

prompt:
Does this abstract page list ancillary files (names)? Any code or data links, comments field? Quote them.
````

### TOOL CALL WebFetch  2026-12-25T13:45:13

````
url:
https://scipost.org/SciPostPhys.18.4.139

prompt:
Does the page list supplementary material, notebook, code repository or data for this article? Quote any links.
````

### TOOL RESULT  2026-12-25T13:45:15

````
**Ancillary files:** The page does not list any ancillary files by name. The only file-related links are the paper formats: "View PDF", "HTML (experimental)", and "TeX Source".

**Code or data links:** None specific to this paper. The "Code, Data, Media" section contains only generic tool links, such as "CatalyzeX Code Finder for Papers" and "Hugging Face," with no link to a repository for this work.

**Comments field:** Yes. It reads: "40 pages, 11 figures. v2: added references. v3: fixed typos"
````

### TOOL RESULT  2026-12-25T13:45:16

````
No. The page lists no supplementary material, notebook, code repository, or data for this article. The article's links are the PDF, BibTeX, RIS, and "Submissions/Reports," which is the editorial record. The only repository link is "Git Repository" in the site footer, which points to SciPost's own server software, not to this article's materials.
````

### TOOL CALL WebFetch  2026-12-25T13:45:56

````
url:
https://scipost.org/submissions/2405.15848v3/

prompt:
Does this submission page or its reports mention an auxiliary notebook, ancillary files, supplementary files or a code repository? Quote any mention and link.
````

### TOOL CALL Bash  2026-12-25T13:45:57

````
command:
cd /WORK; date -u; sed -n '1,200p' notes_review.md | cut -c1-900 | head -60; echo ======; cat out/README.md | cut -c1-900; echo =====; tail -45 out/log.md | cut -c1-500
````

### TOOL RESULT  2026-12-25T13:45:57

````
Fri Dec 25 13:45:57 UTC 2026
[setup line removed]
Closest earlier result: Kakashvili and Ardonne, arXiv:1110.0719, eq. (18), (21), (31): composite height model from elliptic ABF weights with an alternating shift K, chain Hamiltonian written at the critical point only, no link to the double golden chain and no Lax operator in the gauge of arXiv:2405.15848
[setup line removed]

# Review report, PC-3636, closed-form Lax operator of the double golden chain

## 1. Does it settle the whole question?

| Part of the question in the problem file | Status | Claim that settles it |
|---|---|---|
| "For generic real z away from the poles of the density, find a closed expression in the spectral parameter u for its regular range-four Lax operator L_{abc,j}(u)" | settled | Theorem, Section 1 of the proof: every entry is A(u,z) + B(u,z) sqrt(D(u,z)), D an explicit quartic. Valid for all complex z with z(z^4-1) nonzero, so for every real z except 0, 1, -1. |
| "It is regular when its value at u=0 is the auxiliary permutation product, and its linear term generates h" | settled | Theorem part 1. I checked it symbolically in z with my own transcription. |
| "the auxiliary trace of the ordered product ... forms a transfer matrix t(u)" and "supply commuting transfer matrices" | settled | Theorem part 2, for every length and both signs of each root. Proof by the Yang-Baxter equation of the ABF face operators, antiperiodicity under the shift pi/2, and an exact gauge identity. |
| "In the normalization of the perturbative ansatz, the analytic expression should recover the known Taylor coefficients through u^10" | settled | k=2 equals eq. (155) of the source for all nine coefficients. For k=3 to 10 the source prints no numbers. Agreement follows from uniqueness of the solution of (153) in the ansatz (154) (Lemma 6). |
| "What class of functions of u gives the all-orders solution?" | settled | Rational functions on the curve s^2 = D(u,z), of genus 1 for real z outside 0, +-1, +-phi^(3/2), +-phi^(-1/2). Elliptic functions of the uniformizing variable, with explicit theta formulas. |

No word of the question was narrowed. The parameter range is wider than asked (complex z). No hypothesis was added. The normalization is the one of eq. (151) and (154) of arXiv:2405.15848. "Full solution" is the right claim type.

## 2. What I checked and how (my own code in `ref/`, logs in `runs/`)

Statement and conventions.
- I typed the table of Section 1 of the proof into my own module and compared it with `lax_entries.json`: 9 of 9 entries agree symbolically.
- I built the density h from Pauli matrices as in eq. (148). Result: L(0) = 1 and L'(0) = h on all 8 allowed strings, as identities in z. No entry outside the nine operators has a u^2 term.
- The u^2 coefficients equal eq. (155), which I typed from the source text, for all nine entries, as rational functions of z. The source prints the operator of a_6 equal to that of a_2. The values fit a_6 on P1 sigma^+_2 P3 P4, as the submission says.
- D(0) = 1 and disc_u D = 256 (z^2+1)^5 (z^4-4z^2-1) (z^4+z^2-1)^2 / (z^4 (z^2-1)^7): confirmed with sympy.
- At z^2 = phi^3 the polynomial D has degree 2 with simple roots -0.7236068 and 0.3819660. At z^2 = 1/phi it has degree 4 with a double root at -0.4472136 and simple roots -0.3090170 and 0.1381966. This agrees with claim 5.
- `taylor_coefficients.json`: 99 coefficients (9 entries, k = 0 to 10) agree with my own series at z = 3/2 and at z = -7/5, in exact arithmetic.

Commutation, direct test without the ABF route.
- I built t(u) literally (permutations, projector, trace over three auxiliary spins, full space of dimension 2^(L+3)) for L = 3 to 7 and z = 0.37, 0.61, 0.9, 1.3, 1.9, 2.7, -1.6, 0.5+0.4i, with random complex u, v of size 0.05 and the sign pairs (+,+), (+,-), (-,-) of the roots.
- Largest relative value of [t(u),t(v)], of the leak out of the blockade space and of [Q2,t(u)
[... 12223 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:45:59

````
command:
cd /WORK; grep -n -i "disguise\|trigonometric\|X_1(10)\|cusp\|G operator\|\$G\$\|five-site\|1110.0719\|nome\|imaginary\|printed table\|Taylor" out/proof.md out/sources.md | cut -c1-420; python3 -I - <<'E'
import json
d=json.load(open('out/summary.json'))
for k in d:
    if k!='sources': print(k,':',json.dumps(d[k],indent=1)[:3000])
E
ls -la /tmp/mk.py scripts/theta.py scripts/abf*.py
````

### TOOL RESULT  2026-12-25T13:45:59

````
The submission page and its reports don't mention an auxiliary notebook, ancillary files, supplementary files, or a code repository for this paper.

The only repository link is a site-wide footer item, "Git Repository" (https://git.scipost.org), which points to SciPost's own server code, not to materials for this submission. The preprint link (https://arxiv.org/abs/2405.15848v3) is the paper itself.
````

### TOOL RESULT  2026-12-25T13:45:59

````
out/proof.md:3:Reference for the model: arXiv:2405.15848, Section 7.2, called [CLP] below. Reference for the elliptic face weights: P. Kakashvili and E. Ardonne, arXiv:1110.0719, eq. (18), called [KA] below (the weights go back to Andrews, Baxter and Forrester, "ABF").
out/proof.md:10:- $h(x)=\vartheta_1(x,q)$ with nome $q=e^{i\pi\tau}$, $\mathrm{Im}\,\tau>0$. $\lambda=\pi/5$, $\sigma=\pi/2$, $\alpha=\pi/10$, $h_1=h(\lambda)$, $h_2=h(2\lambda)$, $c_k=h(k\alpha)$.
out/proof.md:56:So the answer to the question "what class of functions" is: algebraic functions of $u$ in $\mathbb Q(z)(u)[\sqrt{D}]$ with $D$ quartic in $u$, that is, elliptic functions. They degenerate to trigonometric functions at the critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$ (Section 7).
out/proof.md:66:These are the ABF weights [KA, (18)] with $r=5$ and $2\eta=\lambda$ (there the function is $H\Theta$, which is proportional to $\vartheta_1$ with nome equal to the square root of theirs, and the shift $K$ is $\pi/2$ here) for heights $1,2,3,4$ with 1, 4 read as N and 2, 3 read as P. The weights are invariant under height reflection, so no heights are needed, and chains of odd length are covered.
out/proof.md:154:In terms of $t=z^2$ the bad values of $d$ are $t=-1,\ 1,\ 0$, $t^2-4t-1=0$ and $t^2+t-1=0$, together with $t=\infty$. So every $z$ allowed in part 3 of the Theorem is covered. (These are the eight cusps of the modular curve $X_1(10)$, and $z^2$ is a coordinate on that curve.)
out/proof.md:158:## 6. Ansatz, Taylor coefficients, uniqueness
out/proof.md:166:**Proof of part 1.** By part 2, $t(0)^{-1}t'(0)=Q_2$ commutes with $t(u)$ (for $L\ge4$, where $t(0)$ is the translation and $t'(0)=t(0)\sum_jh_{j,j+1,j+2,j+3}$). So the Taylor coefficients of the closed form satisfy [CLP, (153)] at all orders. At order $u^k$ the unknown $O_k$ enters $t(u)$ only through $t(0)\sum_j(O_k)_{j,j+1,j+2,j+3}$. The other terms contain lower orders only. $Q_2$ commutes with $
out/proof.md:168:The coefficients for $k=0,\dots,10$ are in `taylor_coefficients.json`. [CLP] prints only $k=2$ and says that $k=2,\dots,10$ were computed. For $k\ge3$ the agreement rests on the uniqueness, not on a printed table. As an extra test, claim 1 checks $[Q_2,t(u)]=O(u^{11})$ in rational arithmetic at $z=3,\ 5/7,\ -11/4$.
out/proof.md:175:At $z^2=\varphi^{-1}$, $D$ has one double root and two simple roots. At $z^2=\varphi^3$, $D$ has degree 2 with simple roots, so the double root is at $u=\infty$ (claim 5). In both cases $s^2=D$ is a rational curve with one node, and removing the node gives the multiplicative group. The entries are then rational functions of $e^{i\theta}$ for a suitable $\theta$, that is, trigonometric functions. Thes
out/proof.md:183:Claim 6 also compares all these formulas with the closed form at complex nomes with 40-digit arithmetic. ∎
out/proof.md:189:- New here: the closed form in the normalization of [CLP], its commutation and uniqueness, the identification of the double golden chain at every generic coupling with the $r=5$ ABF weights at shift $\pi/2$ by an explicit gauge transformation, the one-site form $X_2(x-\frac\pi2)X_3(x)X_2(\frac\pi2)$ with its five-site $G$ operator (valid for odd lengths too), and the formulas for $z$ and $u$.
out/sources.md:3:- P. Kakashvili, E. Ardonne, Integrability in anyonic quantum spin chains via a composite height model, https://arxiv.org/abs/1110.0719. Sections II, III.1, IV: ABF weights (18), composite R-matrix (21), composite face weights (31) with half-period shift K. Closest earlier model.
out/sources.md:13:Not opened: the original paper of Andrews, Baxter and Forrester (the weights are taken from arXiv:1110.0719, and the Yang-Baxter equation is proved again in proof.md), and the literature on the Tate normal form (all facts used are checked in verify.py).
verdict : "[setup value]"
claim : "full solution"
title : "Closed-form Lax operator of the double golden chain: elliptic, a gauge-transformed r=5 ABF product"
open_p
[... 3520 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:46:38

````
command:
cd /WORK; cat > scripts/range.py <<'E'
from mpmath import mp, mpf, mpc, jtheta, pi, exp, cos, sin, sqrt
from math import gcd
mp.dps=30
def z2(tau):
    q=exp(1j*pi*tau); c=[jtheta(1,k*pi/10,q) for k in range(6)]
    return c[1]**2*c[4]**3/(c[2]**3*c[3]**2)
def zq(q):
    c=[jtheta(1,k*pi/10,mpc(q)) for k in range(6)]
    return c[1]**2*c[4]**3/(c[2]**3*c[3]**2)
s=lambda v: mp.nstr(v,9)
print('real q',[s(zq(q).real) for q in (0.001,.3,.6,.9)],'imag q',[s(zq(1j*q).real) for q in (.001,.3,.6,.9)])
print('reviewer taus',[s(z2(mpc(a,b))) for a,b in ((.17572318,.01482779),(.18613986,.05079296))])
# point P=(c*tau+d)/10 on C/(Z+tau Z), tau=i t or 1/2+i t : move P to 1/10 by (a tau+b)/(c tau+d)
def move(c,d,tau):
    for a in range(-40,41):
        if (a*d-1)%c==0 if c else a==d:
            b=(a*d-1)//c if c else 0
            return (a*tau+b)/(c*tau+d)
for lam,d0 in (('pi/5',1),('2pi/5',3)):
  # P has 2P=lam/pi, 5P=shift
  for name,(c,d) in {'shift pi/2':(0,d0),'shift pi(1+tau)/2':(5,d0),'shift pi tau/2':(5,d0+5)}.items():
    if c==0 and d0==3: 
        continue
    d_=d
    while gcd(c,d_)!=1: d_+=10
    out=[]
    for re in (0,mpf(1)/2):
      for t in (.15,.4,.8,1.5): 
        out.append(s(z2(move(c,d_,mpc(re,t))).real)+('' if abs(z2(move(c,d_,mpc(re,t))).imag)<1e-15 else '*cplx'))
    print(lam,name,'| Re tau=0:',out[:4],'| 1/2:',out[4:])
E
python3 -I scripts/range.py; sed -n '118,157p' out/proof.md | cut -c1-900; echo ====; sed -n '170,195p' out/proof.md
````

### TOOL RESULT  2026-12-25T13:46:38

````
real q ['0.618035371', '0.736333762', '0.959763783', '0.999999985'] imag q ['0.618032607', '0.491268691', '0.161927131', '8.54674651e-5']
reviewer taus ['(6.9521228 - 2.1750583e-7j)', '(2.82516574 + 6.22848385e-8j)']
pi/5 shift pi/2 | Re tau=0: ['0.970576781', '0.725193508', '0.6270782', '0.618145509'] | 1/2: ['0.135989711', '0.504003713', '0.608944329', '0.617922461']
pi/5 shift pi(1+tau)/2 | Re tau=0: ['1.03126316', '1.62661561', '3.03228825', '4.07071941'] | 1/2: ['-0.950454494*cplx', '1.06509776*cplx', '3.84962322*cplx', '4.23112316*cplx']
pi/5 shift pi tau/2 | Re tau=0: ['4349.47512', '24.2290684', '6.27784843', '4.41131603'] | 1/2: ['-0.950454494*cplx', '1.06509776*cplx', '3.84962322*cplx', '4.23112316*cplx']
2pi/5 shift pi(1+tau)/2 | Re tau=0: ['-0.969684599', '-0.614773395', '-0.329783952', '-0.245656824'] | 1/2: ['0.549819782*cplx', '-0.115837321*cplx', '-0.227411995*cplx', '-0.235962654*cplx']
2pi/5 shift pi tau/2 | Re tau=0: ['-0.000229912799', '-0.0412727382', '-0.159290243', '-0.226689721'] | 1/2: ['0.549819782*cplx', '-0.115837321*cplx', '-0.227411995*cplx', '-0.235962654*cplx']

The $W_j$, $1\le j\le9$, have no zeros or poles at good $d$ (checked). $W_j$ is the $j$-th division value of $P$, so $P$ has exact order 10 for every good $d$.

**Lemma 4 (dictionary).** Let $d$ be good. There are $\tau$ with $\mathrm{Im}\,\tau>0$ and an isomorphism $\mathbb C/(\pi\mathbb Z+\pi\tau\mathbb Z)\to E_d(\mathbb C)$ with $\alpha=\pi/10\mapsto P$. If $x\mapsto Q$ then for all $k$
$$h(x-k\alpha)=a\,b^k\,c^{k^2}h_k(Q),\qquad c_k=h(k\alpha)=a_0\,c^{k^2}W_k\ (1\le k\le9),$$
where $c$ and $a_0$ do not depend on $x$, and $a,b$ do not depend on $k$. Moreover $c^{20}=W_4/W_6$ and $b^{10}=-h_{-5}/h_5$.

*Proof.* Write $E_d(\mathbb C)=\mathbb C/\Lambda$ and $P=\omega/10$ with $\omega\in\Lambda$. Because $P$ has exact order 10, $\omega$ can be changed by an element of $10\Lambda$ so that it is primitive. (Its coordinates $(m,n)$ satisfy $\gcd(m,n,10)=1$, and such a pair is congruent modulo 10 to a coprime pair.) Complete $\omega$ to a basis and rescale it to $\pi$. The second basis vector is $\pi\tau$, and its sign can be chosen so that $\mathrm{Im}\,\tau>0$. The classical identities
$$h(u+v)h(u-v)h'(0)^2=h(u)^2h(v)^2(\wp(v)-\wp(u)),\qquad h(2u)h'(0)^3=-\wp'(u)h(u)^4$$
hold for $h=\vartheta_1$, because the Gaussian factors between $\vartheta_1$ and the Weierstrass $\sigma$-function cancel. There is a constant $\mu$ with $\wp=\mu^2X+\mathrm{const}$ and $\wp'=\mu^3(2Y+a_1X+a_3)$. Put $c=c_1\mu/h'(0)$. The first identity with $u=x-j\alpha$, $v=\alpha$ and $X(P)=0$ gives $H_{j+1}H_{j-1}=-c^2H_j^2X(Q-jP)$ for $H_j=h(x-j\alpha)$. The sequence $a\,b^kc^{k^2}h_k$ satisfies the same recursion, and $a,b$ are fixed by $k=0,1$. The same identity gives $c_{j+1}c_{j-1}=-c^2c_j^2m_j$. The second identity at $u=\alpha$ gives $c_2=-a_3c_1c^3$. With $a_0=c_1/c$ this is $c_k=a_0c^{k^2}W_k$. Finally $c_6=c_4$ gives $c^{20}=W_4/W_6$, and $h(x-5\alpha)=-h(x+5\alpha)$ gives $b^{10}=-h_{-5}/h_5$. ∎

By $h(x+\pi)=-h(x)$ all entries of $X(x),X(x-\sigma),X(\sigma)$ are expressed by $H_k$ with $-5\le k\le5$ and $c_k$, for example $h(\lambda-x)/h_1=-H_2/c_2$ and $h(\lambda-(x-\sigma))/h_1=H_{-3}/c_2$. Only the flips contain a square root. Put $w=\sqrt{h_1h_2}/a_0$, so $w^2=c^{20}W_2W_4=W_2W_4^2/W_6$. After conjugation with $w^{\#N}$ and division by the common factor $a/a_0$, every entry is (rational function on $E_d$)$\,\cdot b^ic^j$. Such expressions can be added when $i\equiv i'\pmod{10}$ and $j\equiv j'\pmod{20}$. The program keeps track of $(i,j)$ and stops if this is violated.

## 5. The gauge transformation

Write $n_-(x)=h(\lambda-x)/h_1$, $n_+(x)=h(\lambda+x)/h_1$, let $M(x)$ be the $2\times2$ block of $X(x)$, and let
$$C(x)=\begin{pmatrix}n_-(\sigma)^{-1}&\\&n_+(\sigma)^{-1}\end{pmatrix}M(x)^{-1}\begin{pmatrix}n_-(x-\sigma)^{-1}&\\&n_+(x-\sigma)^{-1}\end{pmatrix},\qquad e(x)=\frac1{n_-(\sigma)n_-(x)n_-(x-\sigma)} .$$
(The rows and columns of $M$ and $C$ are 
[... 8212 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:46:39

````
command:
cd /WORK; sed -n '40,58p;68,100p' out/proof.md | cut -c1-900; grep -n "def \|CLAIM\|claim6\|jtheta" out/verify.py | tail -40; cat /tmp/mk.py | head -20 | cut -c1-200
````

### TOOL RESULT  2026-12-25T13:46:39

````
- $A_4=-2u^3z^6+8u^3z^4+2u^3z^2+u^2z^{10}-5u^2z^8+6u^2z^6-4u^2z^4+5u^2z^2+u^2+2uz^8-7uz^6+5uz^4-uz^2+u+z^6-2z^4+z^2$,
- $A_8=u^2z^{10}-6u^2z^8+6u^2z^6+6u^2z^4+u^2z^2+2uz^8-8uz^6+3uz^4+2uz^2+u+z^6-2z^4+z^2$,
- $A_9=-4u^2z^8+14u^2z^6-2u^2z^2+uz^{10}-3uz^8-6uz^6+8uz^4+uz^2-u+z^8-z^6-z^4+z^2$.

A machine-readable copy is `lax_entries.json` (pairs $A,B$ with entry $A+Bs$).

**Theorem.** Let $z\in\mathbb C$ with $z(z^4-1)\neq0$. (For real $z$ this only excludes $0,\pm1$, the poles of the density.)

1. $\check L(0)=1$, $\check L'(0)=h$, and $\check L-1-uh$ is a combination of the nine operators of the ansatz [CLP, (154)]. The coefficients of $u^k$ are the unique solution of the linear conditions [CLP, (153)] at every order. In particular they are the coefficients for $k=2,\dots,10$ of that paper.
2. $[t(u),t(v)]=0$ on the periodic blockade space for every length $L\ge1$ and all $u,v$ where the entries are finite, with any choice of the two square roots.
3. Assume also $(z^4-4z^2-1)(z^4+z^2-1)\ne0$. Then $\mathcal C_z:\ s^2=D(u,z)$ has genus 1, and the entries of $L$ are elliptic functions of the uniformizing variable $x$ of $\mathcal C_z$. With $X_i(x)$ the ABF face operators for $r=5$ (Section 2) there is an explicit gauge transformation with
$$\check L(u(x))=\frac1g\,B_3\,X_2(x-\tfrac\pi2)X_3(x)X_2(\tfrac\pi2)\,B_2^{-1}.$$
4. The parametrization is explicit:
$$z^2=\frac{c_1^2c_4^3}{c_2^3c_3^2},\qquad \frac{1-u/u_0}{1-u/u_1}=\left[\frac{\vartheta_1(2x-\frac{2\pi}5,q^2)\,\vartheta_4(\frac{2\pi}5,q^2)}{\vartheta_4(2x-\frac{2\pi}5,q^2)\,\vartheta_1(\frac{2\pi}5,q^2)}\right]^2,\qquad s=\frac{u'(x)}{u'(0)},$$
with $u_0=\frac{z^2-1}{2z^2}$, $u_1=\frac{z^2-z^4}{z^6-3z^4-z^2+1}$ and $u'(0)=-\frac{c_5\,\vartheta_1'(0,q)}{c_3c_4}$. So $u(x)$ is the inverse of the elliptic integral $\int_0^u du/\sqrt{D(u,z)}=u'(0)\,x$.

So the answer to the question "what class of functions" is: algebraic functions of $u$ in $\mathbb Q(z)(u)[\sqrt{D}]$ with $D$ quartic in $u$, that is, elliptic functions. They degenerate to trigonometric functions at the critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$ (Section 7).

## 2. The face operators
**Lemma 1.** (a) $X_i(0)=1$, $X_i(x+\pi)=-X_i(x)$, and $X_i(a)X_i(-a)=\rho(a)$ with $\rho(a)=h(\lambda-a)h(\lambda+a)/h_1^2$. (b) $X_i(a)X_{i+1}(a+b)X_i(b)=X_{i+1}(b)X_i(a+b)X_{i+1}(a)$. (c) $X_i(a)X_j(b)=X_j(b)X_i(a)$ for $|i-j|\ge2$.

*Proof.* (c) is clear, since each operator reads only the neighbours of its site. The first two statements of (a) follow from $h(x+\pi)=-h(x)$. The inversion is immediate for N,P and N,N controls. For P,P controls the off-diagonal entries of the product cancel. The diagonal entries are $f(a)=h(2\lambda+a)h(2\lambda-a)/h_2^2-h(a)^2/(h_1h_2)$. The functions $f$, $\rho$ and $h(a)^2$ are entire, even, and have the same multipliers ($1$ under $a\to a+\pi$ and $q^{-2}e^{-4ia}$ under $a\to a+\pi\tau$). So $f-\rho$ has two zeros modulo periods. It is even and $f(0)=\rho(0)=1$, so it has a double zero at $0$ and $f-\rho=C\,h(a)^2$. At $a=\lambda$ we have $f(\lambda)=h_2h_1/h_2^2-h_1/h_2=0=\rho(\lambda)$, so $C=0$.

(b) It is enough to consider $V_4$ and $i=2$. Let $\omega=e^{2\pi i/5}$. Under $a\to a+\pi\tau$ an entry of $X(a)$ is multiplied by $-q^{-1}e^{-2ia}\omega^F$ with $F=-2$ for P→P and $F=2$ for N→N (controls P,P), $F=0$ for a flip, $F=1$ for controls N,P or P,N, and $F=-1$ for controls N,N. Lift an allowed string to heights with neighbours differing by one. Then $F\equiv\frac14(A^2+C^2-B^2-B'^2)+\frac12 \pmod 5$, where $A,C$ are the control heights and $B\to B'$ is the change of the middle height. (Check: $A=C=2$ gives $-2,2,0$ for $B=B'=3$, $B=B'=1$, $B\ne B'$. $A=C=1,B=2$ gives $-1$. $\{A,C\}=\{1,3\},B=2$ gives $1$. The reflected heights $5-A$ give the same values modulo 5.) On the left side of (b), for a path $(x_1,x_2,x_3,x_4)\to(x_1,x_2'',x_3',x_4)$ with intermediate $x_2'$, only $X_2(a)$ and $X_3(a+b)$ depend on $a$. Their exponents add up to $\frac14(x_1^2+x_4^2-x_3^2-x_2''^2
[... 7860 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:47:08

````
command:
cd /WORK; sed -n 428,502p out/verify.py | cut -c1-420; grep -n "D_\|^D\|Dpoly\|def D" out/verify.py | head; python3 -I - <<'E'
import re
s=open('out/verify.py').read()
i=s.find('names'); print(s[i-50:i+1500])
E
````

### TOOL RESULT  2026-12-25T13:47:08

````
# ================================================================ CLAIM 5: genus and degenerate couplings
def claim5():
    u, z = sp.symbols('u z'); D_ = sp.sympify(DS); num = sp.Poly(sp.cancel(D_*z**4*(z**2-1)**3), u)
    disc = sp.factor(sp.discriminant(num.as_expr(), u)/(z**4*(z**2-1)**3)**6)
    want = 256*(z**2+1)**5*(z**4-4*z**2-1)*(z**4+z**2-1)**2/(z**4*(z**2-1)**7); ok = sp.simplify(disc-want) == 0 and sp.simplify(D_.subs(u, 0)-1) == 0
    print('  D(0)=1 and disc_u D = 256(z^2+1)^5(z^4-4z^2-1)(z^4+z^2-1)^2/(z^4(z^2-1)^7):', ok)
    good = True
    tt = sp.symbols('t'); numt = sp.Poly(sp.expand(num.as_expr()), z); assert all(k[0] % 2 == 0 for k in numt.monoms())
    numt = sum(co*tt**(k[0]//2) for k, co in numt.terms())
    # as a binary quartic: phi^3 has the double root u=infinity (degree 2), 1/phi has one finite double root, the other two roots are simple
    for t, deg, dbl in ((2+sp.sqrt(5), 2, 0), ((sp.sqrt(5)-1)/2, 4, 1)):
        P = sp.Poly(sp.expand(numt.subs(tt, t)), u, extension=sp.sqrt(5))
        gg = P.gcd(P.diff(u)); print('  degree and finite double roots:', P.degree(), gg.degree()); good &= (P.degree(), gg.degree()) == (deg, dbl)
    print('  z^2=phi^3 (double root at u=infinity) and z^2=1/phi (finite double root), other two roots simple:', good)
    lead = sp.factor(num.LC()/(z**4*(z**2-1)**3)); print('  leading coefficient', lead)
    ctl = sp.simplify(disc-want*(z**2+2)) != 0
    return ok and good and ctl

# ================================================================ CLAIM 6: explicit elliptic parametrization
def claim6():
    ok = SHARE['zW']; U, m = SHARE['U'], SHARE['m']; t = KF(2*d-1); u0 = (t-1)/(2*t); u1 = -(t*t-t)/(t**3-3*t*t-t+1)
    N0 = (U-FF(u0)).norm(); N1 = (U-FF(u1)).norm(); f0 = N0.numer.factor_list()[1]; f1 = N1.numer.factor_list()[1]; Xs = sp.symbols('X')
    x2, x7 = m[2][0], m[7][0]; pX = [(f.as_expr(), k) for f, k in f0 if f.as_expr().has(Xs)]
    ok0 = sorted(k for _, k in pX) == [2, 2] and all(any(sp.cancel(f.subs(Xs, r.as_expr())) == 0 for f, _ in pX) for r in (x2, x7))
    pX1 = [(sp.Poly(f.as_expr(), Xs).degree(), k) for f, k in f1 if f.as_expr().has(Xs)]; ok1 = pX1 in ([(2, 2)], [(1, 2), (1, 2)])
    at = lambda P: (U.a.as_expr()+U.b.as_expr()*P[1].as_expr()).subs(Xs, P[0].as_expr())
    ok0 &= sp.cancel(at(m[2])-u0.as_expr()) == 0 and sp.cancel(at(m[7])-u0.as_expr()) == 0 and sp.cancel(at(m[8])-u0.as_expr()) != 0
    print('  z^2 theta quotient (exact):', SHARE['zW'], '| u-u0 has the zeros 2(2P)+2(7P):', ok0, '| u-u1 has two double zeros:', ok1)
    mp.mp.dps = 40; worst = 0; neg = 0
    for q in (mp.mpf('.1'), mp.mpc('.2', '.3'), mp.mpc('-.4', '.2'), mp.mpc('0', '.5')):
        th = lambda n, x, Q=q, k=0: mp.jtheta(n, x, Q, k); c = [0]+[th(1, k*mp.pi/10) for k in range(1, 6)]; z2 = c[1]**2*c[4]**3/(c[2]**3*c[3]**2); z = mp.sqrt(z2)
        kap = -c[5]*th(1, 0, q, 1)/(c[3]*c[4]); v0 = (z2-1)/(2*z2); v1 = -(z2*z2-z2)/(z2**3-3*z2*z2-z2+1); al = 2*mp.pi/5
        def uf(x): w = (th(1, 2*x-al, q*q)*th(4, al, q*q)/(th(4, 2*x-al, q*q)*th(1, al, q*q)))**2; return (1-w)/(1/v0-w/v1)
        x = mp.mpc(random.uniform(.05, .6), random.uniform(0, .2)); u = uf(x); up = mp.diff(uf, x, h=mp.mpf(10)**-12); s = up/kap
        worst = max(worst, abs(s*s-eval(DS))/(1+abs(s*s)), abs(mp.diff(uf, 0, h=mp.mpf(10)**-12)-kap), abs(uf(x+mp.pi/2)-u), abs(uf(mp.mpf(0))))
        # full operator: closed form at (u(x), u'(x)/u'(0)) against the ABF product, compared through a gauge invariant (trace on 5 sites)
        A = ABF(q); L0 = A.X(2, x-mp.pi/2, 4)*A.X(3, x, 4)*A.X(2, mp.pi/2, 4); env = {'u': u, 'z': z}
        P = {k: mp.mpc(eval(v, env)) for k, v in tcode.items()}; P.update({k: eval(a, env)+eval(b, env)*s for k, (a, b) in code.items()}); P2 = dict(P); P2.update({k: eval(a, env)-eval(b, env)*s for k, (a, b) in code.items()})
        Q0 = {S4[i]+'<'+S4[j]: L0[i, j] for i in range(8) for j in range(8) if L0[i, j] != 0}
        def inv(Ld):                        # scale-free invariants: (
[... 4163 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:47:09

````
command:
cd /WORK; C=/PAPERS; grep -n -i "nome\|half period\|modulus\|shift" $C/1110.0719.txt | cut -c1-260 | head -40; sed -n 1285,1290p $C/2405.15848.txt; sed -n 1404,1409p $C/2405.15848.txt | cut -c1-400
````

### TOOL RESULT  2026-12-25T13:47:09

````
132:and shift two of the plaquette weights, to obtain a non-trivial generalization.
723:which is, up to a positive scale factor and an overall shift,
770:elliptic theta functions, with argument $u$ and modulus $\tilde{k}=m^{2}$,
1016:but two of the plaquettes have an appropriate ‘shift’, as in the construction
1039:where $W^{\pm}(u)=W(u\pm K)$ are the weights of the shifted plaquettes
1062:chosen the shift $\phi$ to equal $K$. Again, similar to the RSOS
1129:be confused with the $m$ related to the modulus $m^{2}=\tilde{k}$
1241:product $B(u)C(v)$ depends only on the difference $u-v$ (modulus
1372:the ‘conjugate-modulus’ (or modular) transformation, the dust settles,
1464:II. The naming of the regimes follows the nomenclature of ABF. We
2244:The RSOS wights with shifted fugacities, $\phi=K=\eta r$, have the
2316:matrices $B$ and $D$ are diagonal. For unshifted weights of the
2337:The shifted weights take the form
2414:the conjugate modulus transformation, the function $h(u)$ can be
2488:In this limit the weights of the RSOS model (unshifted as well as
2489:shifted) can be written as
$\displaystyle+c(u,v,z)P_{1}P_{2}P_{3}+d(u,v,z)N_{1}P_{2}N_{3}.$

(131)

We give the full expression for this operator in an auxiliary notebook.

$\tilde{G}_{1234}(u,v)\coloneqq\Pi_{12}\Pi_{23}\Pi_{34}\check{G}_{1234}(u,v).$

(147)

We give the full expression for $\tilde{G}_{1234}(u,v)$ in the auxiliary notebook.
````

### TOOL CALL Bash  2026-12-25T13:47:16

````
command:
C=/PAPERS; sed -n '764,800p;1125,1135p' $C/1110.0719.txt | grep -v '^$' | cut -c1-300; grep -n "< *p *<\|-1<p\|0<p\|p<0\|p>0\|regime" $C/1110.0719.txt | cut -c1-220 | head -14
python3 -I - <<'E'
import sympy as sp
u,S,Z=sp.symbols('u S Z'); r=sp.sqrt(5)
D=lambda t:sp.factor((2*u*t-t+1)*(u*t**3-3*u*t**2-u*t+u+t**2-t)*(2*u**2*t**3-8*u**2*t**2-2*u**2*t-u*t**3+5*u*t**2-3*u*t-u-t**2+t)/(t**2*(t-1)**3))
D3=sp.simplify(sp.expand(D(2+r)));print(D3, sp.simplify(sp.expand(D3-(1-(r-1)*u-(5+r)/2*u**2))))
m=(5-3*r)/10;A=1-r/5;c=(5+r)/2
print(sp.simplify(sp.expand(D3.subs(u,m+A*Z)-c*A**2*(1-Z**2))), sp.nsimplify(sp.simplify(-m/A)), sp.N(sp.sqrt(c)*A))
D1=D((r-1)/2); den=1+r-r*S; U=(S-1)/den; a2=(5+r)/8
print(sp.simplify(sp.expand(sp.numer(sp.together(D1.subs(u,U)-S*(1-S*a2)/(1-a2)/den**4)))))
E
````

### TOOL RESULT  2026-12-25T13:47:17

````
$\displaystyle\gamma_{l}(u)$
$\displaystyle=\frac{h(w_{l}+u)}{h(w_{l})}$
$\displaystyle\delta_{l}(u)$
$\displaystyle=\frac{h(w_{l}-u)}{h(w_{l})}\ ,$
where $w_{l}=2\eta l$. The function $h(u)$ is given in terms of
elliptic theta functions, with argument $u$ and modulus $\tilde{k}=m^{2}$,
namely $h(u)=H(u)\Theta(u)$. The functions $H(u)$ and $\Theta(u)$
can be expressed in terms of the theta functions $\theta_{1}$ and
$\theta_{4}$, in particular, $H(u)=\theta_{1}(\frac{u\pi}{2K(m)},p)$
and $\Theta(u)=\theta_{4}(\frac{u\pi}{2K(m)},p)$, where $K(m)$ is
the complete elliptic integral of the first kind. The parameter $\eta$
is given in terms of $K$ and $r$, namely $\eta=K/r$. Furthermore,
$p$ can be expressed in terms of $m$ as $p=\exp\left[-\pi K^{\prime}(m)/K(m)\right]$,
where $K^{\prime}(m)=K(1-m)$. Using the product expansions of the elliptic
theta functions, one can write
$h(u)=2p^{1/4}\sin\left(\frac{\pi u}{2K(m)}\right)\prod_{n=1}^{\infty}(1-2p^{n}\cos\left(\frac{\pi u}{K(m)}\right)+p^{2n})(1-p^{2n})^{2}\ .$
(19)
Note that we suppressed the dependence of the weights in Eq. ( 18 )
on $p$. We refer to chapter 15 of the book [ 9 ] , where
the properties of the elliptic functions used in this paper are analyzed.
It was shown in Ref. [ 8 ] that the weights given in Eq. ( 18 )
satisfy the Yang-Baxter equation for all $u$ and $p$.
Two phase transitions (in different regimes for $u$) occur for $p=0$,
which implies that $m=0$. These two critical points correspond to
the integrable point of the golden chain model with $\tan\theta=0$
( i.e. the angles $\theta=0,\pi$ of the $J_{2}-J_{3}$ model).
Thus, to relate the weights in Eq. ( 18 ) at the
critical point to the plaquette weights obtained from the golden chain
model, we take the limit $\lim_{p\rightarrow 0}h(u_{1})/h(u_{2})=\sin(u_{1})/\sin(u_{2})$,
where we used that $K(0)=\pi/2$.
Using this limit, one finds, at the critical point, that
(36)
The size of the system is parametrized by $m$, which should not
be confused with the $m$ related to the modulus $m^{2}=\tilde{k}$
of the theta-functions which appeared in section III .
The meaning of the indices ${\bf l},{\bf l}^{\prime}$ of the matrix $S$ will become
clear shortly.
The partition function $Z$, which is given by
7:Recently, properties of collective states of interacting non-abelian anyons have attracted a considerable attention. We study an extension of the `golden chain model', where two- and three-body interactions are competi
42:regime, the criticality is described by the $Z_{k}$ parafermion conformal
44:coset conformal field theory describes the ferromagnetic regime.
791:Two phase transitions (in different regimes for $u$) occur for $p=0$,
844:parameter regimes of the generalized golden chain model ($J_{2}-J_{3}$
1082:and antiferromagnetic (${\cal D}_{2}$) regimes, which in the anisotropic
1459:as was the case in the RSOS model. We consider the regime $0\leq p\leq 1$,
1463:either $u>0$, which we call regime III, or $u<0$, called regime
1464:II. The naming of the regimes follows the nomenclature of ABF. We
1480:For $0<p<1$, the height probabilities are proportional to $X_{m}(a;b,c,d,e;x^{t})$,
1489:instead. As long as $0<p<1$, one finds that the arguments about the
1519:$0<p<1$, $u>0$ takes the form (we show the case $r=7$)
1627:regime, namely for $0<p<1$, by minimizing or maximizing the function $\phi({\bf l})$,
1634:identify the critical behavior of the model, for both regimes $u>0$
-5*u**2/2 - sqrt(5)*u**2/2 - sqrt(5)*u + u + 1 0
0 -1/4 + sqrt(5)/4 1.05146222423827
0
````

### TOOL CALL Bash  2026-12-25T13:47:38

````
command:
cd /WORK; python3 -I - <<'E'
import json
p='[agent-state path redacted]'
import re
for l in open(p):
    try: r=json.loads(l)
    except: continue
    t=r.get('timestamp','')
    if not ('2026-12-25T13:00'<=t<='2026-12-25T13:17'): continue
    c=(r.get('message') or {}).get('content')
    if not isinstance(c,list): continue
    for b in c:
        if b.get('type')=='tool_use':
            print(t[11:19],'CALL',(b['input'].get('description') or '')[:90])
        elif b.get('type')=='tool_result':
            x=b.get('content'); x=x if isinstance(x,str) else ' '.join(y.get('text','') for y in x if isinstance(y,dict))
            print(t[11:19],'  RES',re.sub(r'\s+',' ',x)[:170])
E
````

### TOOL RESULT  2026-12-25T13:47:38

````
13:01:10 CALL 
13:01:10   RES Fri Dec 25 13:01:10 UTC 2026 .: total 120 drwxrwxr-x 7 user user 4096 Dec 25 13:01 . drwxrwxr-x 545 user user 24576 Dec 25 12:59 .. -rw-rw-r-- 1 user user 122
13:01:10 CALL 
13:01:11   RES Exit code 2 [setup line removed] ## Main target Theorem to prove. For generic real z the regular range-four Lax operator of t
13:01:11 CALL 
13:01:11   RES # Brief: closed form of the double golden chain Lax operator ## Exact statement - Periodic spin-1/2 chain, no two neighbouring down spins. P=(1+Z)/2 is up, N=(1-Z)/2 is d
13:01:15 CALL 
13:01:15   RES Exit code 1 { "id": "PC-003636", "no": 3636, "title": "Analytic Lax operator of the Rydberg-constrained double golden chain", "summary": "What exact formula gives the ope
13:01:16 CALL 
13:01:16   RES  505: ## 4 Constrained integrability 506: 507: In this section we outline how to adapt the higher-range integrability formulation discussed in section 2 to include models
13:01:16 CALL 
13:01:16   RES # independent floating test of the closed form. dense numpy, no use of series code import numpy as np,json,itertools,sys R=json.load(open('runs/entries.json')); F={k:[eva
13:01:47 CALL 
13:01:47   RES  683: ### 4.2 Constrained GLL 684: 685: There is an alternative formulation of integrability for higher-range integrable models, in the special case where the checked Lax
13:01:48 CALL 
13:01:48   RES  400: &0&0\\ 401: &&&0&0\\ 402: &&&0&0\\ 403: &&&&&d^{-2}&d^{-2}&-d^{-\frac{5}{2}}\\ 404: &&&&&d^{-2}&d^{-2}&-d^{-\frac{5}{2}}\\ 405: &&&&&-d^{-\frac{5}{2}}&-d^{-\frac{5}
13:02:12 CALL 
13:02:13   RES unknowns 47 nullity 1 ['NPNPN<NPNPN'] unknowns 47 nullity 1 ['NPNPN<NPNPN'] unknowns 47 nullity 1 ['NPNPN<NPNPN'] NPNPN<NPNPN -> ['PPPNP<PPPPP', 'PPPPP<PPPPP', 'PPNPP<PPP
13:02:27 CALL 
13:04:27   RES Command did not complete within its 120s timeout and was moved to the background (ID: brsg0jod0). Output is being written to: /SCRATCH/task-output
13:04:36 CALL 
13:04:38   RES u points 40 0.2s u PPPPP<PPPPP 5/5 4/6 4/4 3/5 u PPPNP<PPPPP 6/7 5/8 5/6 4/7 u PPNPP<PPPPP 5/4 3/4 5/4 3/4 u PNPPP<PPPPP 4/4 2/4 4/4 2/4 u PNPNP<PPPPP 5/6 3/6 5/6 3/6 u P
13:06:27 CALL 
13:06:27   RES Exit code 1 Traceback (most recent call last): File "/WORK/scripts/abf1.py", line 1, in <module> import mpmath as mp, iterto
13:06:31 CALL 
13:06:32   RES other-env/bin/python3 3.12.9 numpy 2.5.5 scipy 1.18.1 sympy - mpmath - flint - python3 3.12.9 numpy 2.3.4 scipy 1.16.3 sympy 1.14.0 mpmath 1.4.1 flint - /usr/bin/python3 3.1
13:06:35 CALL 
13:06:35   RES ybe 4.0168e-31 q 0.1 hop (-1.2703358 + 0.0j) z (-0.794857413 + 0.0j) check b (2.052944692 + 0.0j) (2.052944692 + 0.0j) NP,PN [(1.2580873 + 0.0j), (1.2580873 + 0.0j)] PP (
13:07:23 CALL 
13:07:24   RES x 0.07 z(from ratio) (-0.68023879366573816608 + 0.0j) u (-0.0954508885242432 + 0.0j) y (0.958210582658 + 0.0j) g (-1.97046842404 + 0.0j) diff 1 0.20797 [('PPPP<PNPP', '(0
13:07:48 CALL 
13:07:49   RES s 1.571 4 [t,t] 0.0203808448442859 [H,t] 0.002124907210957568 [Hp,t] 0.000960989425884245 mirror 0.02127284093707235 H-kHp 1.1224194906844787e-09 (-1.2703358423209734+0j)
13:08:11 CALL 
13:08:12   RES s 1.571 4 [t,t] 1.3073715287241475e-16 [H,t] 1.7170426530638797e-11 [Hp,t] 5.90559322647352e-11 mirror 0.000791071906463585 H-kHp 1.1038787661732385e-09 (-1.2703358423156
13:09:35 CALL 
13:09:36   RES GLL 37.553 43.933 q 0.1 z (-0.794857413049086 + 0.0j) 0 u -1.27033584202e-14 s 1.0 y 1.0 g -1.9423245 6.69e-31 1 u -0.246086979585 s 0.268384832826 y 1.9594612 g -4.76963
13:09:49 CALL 
13:09:49   RES GLL 1.2859e-29 18.346 -0.2913918008289512 -0.40309248397149194
13:11:47 CALL 
13:11:47   RES net ok; B 1996320798788961972 B/(W2W4) square? None
13:12:10 CALL 
13:12:10   RES Exit code 1 Traceback (most recent call last): File "/WORK/scripts/net2.py", line 57, in <module> nu,t,y,g,u,L=rest(*q,r2); 
13:12:13 CALL 
13:12:14   RES nu G(1064397505172813998,b0,c0) t G(111842339817911623
[... 1523 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T13:48:25

````
command:
cd /WORK; mkdir -p runs/backup_r1 && cp out/README.md out/proof.md out/verify.py out/log.md out/summary.json out/check_output.txt out/sources.md runs/backup_r1/
cat > scripts/revise.py <<'E'
import json
def sub(f,prs):
    s=open(f).read()
    for a,b in prs:
        assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(f,'w').write(s)
CR=(r"By eq. (21) of arXiv:1110.0719 this operator has the form of the composite R-matrix used there at $\phi=\frac\pi2$, so the operator itself is not new. New is its role as intertwiner of a one-site Lax operator.")
sub('out/README.md',[
(r"It degenerates to trigonometric functions exactly at the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$. The model is the $r=5$ Andrews-Baxter-Forrester model in disguise: up to an explicit gauge transformation the checked Lax operator is $X_2(x-\frac{\pi}{2})X_3(x)X_2(\frac{\pi}{2})$ with elliptic face operators $X_i$.",
r"Exactly at the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$ the curve degenerates, and $u$ and $\sqrt D$ become rational functions of an exponential of the uniformizing variable. Explicit parametrizations are in Section 7 of `proof.md`. The model is an $r=5$ Andrews-Baxter-Forrester (ABF) model with a half-period shift: up to an explicit gauge transformation the checked Lax operator is $X_2(x-\frac{\pi}{2})X_3(x)X_2(\frac{\pi}{2})$ with elliptic face operators $X_i$."
"\n\n"
r"**Which nome.** With crossing $\frac\pi5$ and shift $\frac\pi2$, a real or imaginary nome $q$ gives only $0<z^2<1$. For real $z^2>1$ the modular parameter $\tau$ in these formulas is complex and can be close to the real axis (for example $\tau\approx0.18614+0.05079i$ for $z\approx1.68082$). Equivalently, the nome is real and the shift is one of the other two half periods: $\frac{\pi(1+\tau)}2$ for $1<z^2<\varphi^3$ and $\frac{\pi\tau}2$ for $z^2>\varphi^3$."),
(r"It follows from the Yang-Baxter equation and $X(x+\pi)=-X(x)$.", r"It follows from the Yang-Baxter equation and $X(x+\pi)=-X(x)$. "+CR),
(r"the genus is 1 except at $z^2=\varphi^3$ and $z^2=\varphi^{-1}$.", r"the genus is 1 except at $z^2=\varphi^3$ and $z^2=\varphi^{-1}$, where explicit trigonometric parametrizations of $s^2=D$ are given."),
(r"For $k=3,\dots,10$ the agreement rests on the uniqueness proved in Claim 1.", r"For $k=3,\dots,10$ the agreement rests on the uniqueness proved in Claim 1. No numbers were compared for these orders. The paper mentions an auxiliary notebook for the operators of two other sections. It is not listed on the arXiv abstract page or on the journal page, so it was not used."),
(r"build composite height models from the ABF weights with a half-period shift. They write", r"build composite height models from the ABF weights with a shift by the half period $K$ (here $\frac\pi2$) and a real nome. In the relation of Claim 6 their range $0\le p\le1$, $p=q^2$, corresponds to $\varphi^{-1}\le z^2<1$ only. Their composite R-matrix, eq. (21), at $\phi=\frac\pi2$ is the operator $G$ of Claim 3. They write"),
(r"the uniform one-site Lax operator valid for odd lengths too, and the explicit $G$ operator.", r"the one-site Lax operator valid for odd lengths too, and the proof that the known composite R-matrix is its intertwiner."),
])
sub('out/proof.md',[
(r"They degenerate to trigonometric functions at the critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$ (Section 7).",
r"At the critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$ they degenerate to rational functions of an exponential of the uniformizing variable (explicit formulas in Section 7). For real $z^2>1$ the $\tau$ in parts 3 and 4 is not purely imaginary. Section 7 gives the equivalent picture with a real nome and another half-period shift."),
(r"*Proof.* This is [CLP, (86)] with $\check G_{12345}=K_3$. Step 1:",
r"The operator $K_i(d)$ has the form of the composite R-matrix [KA, (21)] at $\phi=\pi/2$, with elliptic weights. It is not new. New is that it intertwines the one-site operator $\Lambda_i$, which needs step 2 below."
"\n\n"
r"*Proof.* This is [CLP, (86)] with $\check G_{12345}=K_3$. Step 1:"),
(r" (These are the eight cusps of the modular curve $X_1(10)$, and $z^2$ is a coordinate on that curve.)", ""),
(r"For $k\ge3$ the agreement rests on the uniqueness, not on a printed table.", r"For $k\ge3$ the agreement rests on the uniqueness, not on a comparison of numbers."),
(r"The entries are then rational functions of $e^{i\theta}$ for a suitable $\theta$, that is, trigonometric functions.",
r"The entries are then rational functions of an exponential of the uniformizing variable $\int du/s$. Explicitly:"
"\n"
r"- At $z^2=\varphi^3$: $D=1-(\sqrt5-1)u-\frac{5+\sqrt5}2u^2$, and $u=\big(1-\tfrac1{\sqrt5}\big)\big(\sin\theta-\sin\tfrac\pi{10}\big)$, $s=\cos\theta/\cos\tfrac\pi{10}$. The point $u=0$, $s=1$ is $\theta=\frac\pi{10}$."
"\n"
r"- At $z^2=\varphi^{-1}$: with $S=\sin^2v/\sin^2\frac{2\pi}5$, $\ u=\dfrac{S-1}{1+\sqrt5-\sqrt5\,S}$, $\ s=-\dfrac{\sin2v}{\sin\frac{4\pi}5\,(1+\sqrt5-\sqrt5\,S)^2}$. The point $u=0$, $s=1$ is $v=-\frac{2\pi}5$. This is the limit $q\to0$ of part 4 of the Theorem with $v=2x-\frac{2\pi}5$."
"\n\n"
r"In both cases $s^2=D(u,z)$ is an identity over $\mathbb Q(\sqrt5)$ (claim 5)."),
("Claim 6 also compares all these formulas",
r"**Range of the nome for real $z$.** This paragraph is not used in the Theorem. It uses the standard fact that every pair $(\mathbb C/\Lambda,P)$ with $P$ of exact order 10 has the form $(E_d,P)$ of Section 4 for exactly one good $d$. Let $\tau=it$ with $t>0$ and $\Lambda=\pi\mathbb Z+\pi\tau\mathbb Z$, so the nome is real. The following points satisfy $2P\equiv\lambda=\frac\pi5$ and $5P\equiv\sigma'$, where $\sigma'$ is one of the three half periods:"
"\n\n"
r"| $P$ | shift $\sigma'$ | range of $z^2=2d-1$ |" "\n|---|---|---|\n"
r"| $\frac\pi{10}$ | $\frac\pi2$ | in $(\varphi^{-1},1)$ |" "\n"
r"| $\frac\pi{10}+\frac{\pi\tau}2$ | $\frac{\pi(1+\tau)}2$ | in $(1,\varphi^3)$ |" "\n"
r"| $\frac\pi{10}+\frac{\pi(1+\tau)}2$ | $\frac{\pi\tau}2$ | in $(\varphi^3,\infty)$ |" "\n\n"
r"For $\tau=\frac12+it$, that is imaginary $q$, and $P=\frac\pi{10}$ the value lies in $(0,\varphi^{-1})$. Reason: in all four cases complex conjugation maps $\Lambda$ to itself and $P$ to $P$ modulo $\Lambda$. So $d$ is real. It depends continuously on $t$ and is never bad, so $z^2$ stays between two neighbouring bad values $0,\varphi^{-1},1,\varphi^3,\infty$. One sample value in each case decides which interval it is. The program computes four samples per case (claim 6), and they are monotone in $t$ and approach the ends of the intervals. That each interval is filled is seen numerically here and is not proved."
"\n\n"
r"So with the shift $\frac\pi2$ of the Theorem, real and imaginary $q$ give only $0<z^2<1$. For $z^2>1$ the $\tau$ of the Theorem is the modular image that moves $P$ to $\frac\pi{10}$: $\tau'=\frac{\tau}{5\tau+1}$ in the second row and $\tau'=\frac{\tau+1}{5\tau+6}$ in the third. It is complex and can be close to the real axis. Two examples are $\tau\approx0.18614+0.05079i$ for $z\approx1.68082$ and $\tau\approx0.17572+0.01483i$ for $z\approx2.63669$ (other representatives of the same couplings exist)."
"\n\nClaim 6 also compares all these formulas"),
(r"[KA] built composite models from them with an alternating shift by the half period $K$, and wrote",
r"[KA] built composite models from them with an alternating shift by the half period $K$ (here $\frac\pi2$) and a real nome $0\le p\le1$, $p=q^2$. In our relation between $z$ and $q$ this range corresponds to $\varphi^{-1}\le z^2<1$ only. Their composite R-matrix [KA, (21)] at $\phi=\pi/2$ is our operator $G=K_3$. They wrote"),
(r"with its five-site $G$ operator (valid for odd lengths too), and the formulas", r"(valid for odd lengths too) together with the proof that the known composite R-matrix is its intertwiner, and the formulas"),
])
sub('out/verify.py',[
("    lead = sp.factor(num.LC()",
"""    # explicit trigonometric parametrizations at the two critical couplings, identities over Q(sqrt 5)
    r5 = sp.sqrt(5); Z, S = sp.symbols('Z S'); zero = lambda e: sp.simplify(sp.expand(e)) == 0
    Dt = lambda t: numt.subs(tt, t)/(t**2*(t-1)**3); D3 = Dt(2+r5); D1 = Dt((r5-1)/2)
    # sin(pi/10) = (sqrt5-1)/4, sin^2(2pi/5) = (5+sqrt5)/8. Z = sin(theta), S = sin^2(v)/sin^2(2pi/5), s^2 is written in Z or S
    s10 = (r5-1)/4; a2 = (5+r5)/8; den = 1+r5-r5*S
    tr = zero(D3.subs(u, (1-1/r5)*(Z-s10))-(1-Z**2)/(1-s10**2)) and zero(sp.numer(sp.together(D1.subs(u, (S-1)/den)-S*(1-S*a2)/((1-a2)*den**4))))
    ctr = not zero(D3.subs(u, (1-1/r5)*(Z+s10))-(1-Z**2)/(1-s10**2)); good &= bool(tr and ctr)
    print('  trigonometric parametrizations at z^2=phi^3 and z^2=1/phi:', tr, '| control (wrong offset fails):', ctr)
    lead = sp.factor(num.LC()"""),
("    return bool(ok and ok0 and ok1 and worst",
"""    # range of z^2 for a real or imaginary nome. The point P is moved to pi/10 by a modular map. Four samples per case
    mp.mp.dps = 25; ph = (1+mp.sqrt(5))/2; T = [mp.mpf(v) for v in ('.15', '.4', '.8', '1.5')]; rng = True
    def z2of(tau): cc = [mp.jtheta(1, k*mp.pi/10, mp.exp(1j*mp.pi*tau)) for k in range(5)]; return cc[1]**2*cc[4]**3/(cc[2]**3*cc[3]**2)
    for name, f, lo, hi in (('real q, shift pi/2', lambda t: 1j*t, 1/ph, 1), ('imaginary q, shift pi/2', lambda t: mp.mpf(1)/2+1j*t, 0, 1/ph),
                            ('real q, shift pi(1+tau)/2', lambda t: 1j*t/(5j*t+1), 1, ph**3), ('real q, shift pi tau/2', lambda t: (1j*t+1)/(5j*t+6), ph**3, mp.inf)):
        v = [z2of(f(t)) for t in T]; rng &= all(abs(w.imag) < 1e-15*(1+abs(w)) and lo < w.real < hi for w in v); print('  z^2 for', name+':', ' '.join(mp.nstr(w.real, 8) for w in v))
    ex = [mp.sqrt(z2of(mp.mpc(*w))) for w in (('.18613986', '.05079296'), ('.17572318', '.01482779'))]; rng &= abs(abs(ex[0])-mp.mpf('1.68082')) < 1e-5 and abs(abs(ex[1])-mp.mpf('2.63669')) < 1e-5
    print('  each sample lies in its interval between 0, 1/phi, 1, phi^3, infinity, and the two quoted tau values:', bool(rng))
    ok = ok and rng
    return bool(ok and ok0 and ok1 and worst"""),
])
sub('out/log.md',[
("Fri Dec 25 13:03 UTC 2026 (approximate)","Fri Dec 25 13:02:13 UTC 2026"),
("Fri Dec 25 13:06 UTC 2026 (approximate)","Fri Dec 25 13:07:49 UTC 2026"),
("Fri Dec 25 13:08 UTC 2026 (approximate)","Fri Dec 25 13:09:49 UTC 2026"),
("Fri Dec 25 13:12 UTC 2026 (approximate)","Fri Dec 25 13:14:55 UTC 2026"),
])
r=json.load(open('out/summary.json'))
def rs(k,prs):
    s=r[k]
    for a,b in prs: assert s.count(a)==1,(k,a); s=s.replace(a,b)
    r[k]=s
rs('result',[
("so the function class is elliptic, and it becomes trigonometric at the two critical couplings.","so the function class is elliptic. At the two critical couplings it degenerates to rational functions of an exponential of the uniformizing variable."),
("for $r=5$, and it gives the five-site G operator in closed form.","for $r=5$. Its five-site intertwiner G is the known composite R-matrix of arXiv:1110.0719, eq. (21), at $\\phi=\\pi/2$, and the new point is its role for this one-site Lax operator."),
("and $\\sqrt{D}=u'(x)/u'(0)$.","and $\\sqrt{D}=u'(x)/u'(0)$, where real or imaginary $q$ covers $0<z^2<1$ and real $z^2>1$ needs complex $\\tau$ (or a real nome with another half-period shift)."),
])
n=r['notes']
i=[k for k,x in enumerate(n) if x.startswith('New beyond it')][0]
n[i]="New beyond it: the closed form in the requested normalization, the identification at every generic coupling with the relation between z and the nome, a one-site Lax operator valid for odd lengths, and the proof that their composite R-matrix (21) at phi = pi/2 is its intertwiner G. The operator G itself is not claimed as new."
j=[k for k,x in enumerate(n) if x.startswith('Closest earlier')][0]
n[j]="Closest earlier result: Kakashvili and Ardonne, arXiv:1110.0719, composite height models from ABF weights with shift K and a real nome, with the chain Hamiltonian written at the critical point only. In our relation their nome range corresponds to 1/phi <= z^2 < 1 only (phi is the golden ratio). They do not treat the double golden chain."
k=[k for k,x in enumerate(n) if x.startswith('The published paper prints')][0]
n[k]+=" No numbers were compared for these orders."
n.insert(i+1,"Nome: with shift pi/2, real or imaginary q gives 0 < z^2 < 1. For z^2 > 1 tau is complex, or equivalently the nome is real and the shift is pi(1+tau)/2 (1 < z^2 < phi^3) or pi tau/2 (z^2 > phi^3).")
rs('checker_note',[("40-digit tests of the theta formulas","40-digit tests of the theta formulas and sampled nome ranges")])
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
import re
print(len(re.findall(r'\.\s+[A-Z]',r['result']))+1,'sentences')
E
python3 -I scripts/revise.py && cd out && date -u && (time python3 -I verify.py) > /tmp/co.txt 2>/tmp/ti.txt; echo exit $?; grep -n CLAIM /tmp/co.txt; grep -A3 "trigono\|z^2 for\|each sample" /tmp/co.txt | cut -c1-200; grep real /tmp/ti.txt; date -u
````

### TOOL CALL WebSearch  2026-12-25T13:48:25

````
query:
double golden chain Rydberg constrained Lax operator closed form elliptic all orders spectral parameter RSOS ABF composite R-matrix

mode:
standard
````

### TOOL RESULT  2026-12-25T13:49:09

````
9 sentences
Fri Dec 25 13:48:25 UTC 2026
exit 0
4:CLAIM 1: PASS  closed form is regular, has linear term h, matches the published k=2 data and is the unique solution of the ansatz (orders through u^10 checked)  (2s)
6:CLAIM 2: PASS  transfer matrices commute (exact tests, the proof for all lengths rests on claims 3 and 4)  (2s)
9:CLAIM 3: PASS  Yang-Baxter, inversion and the five-site intertwiner G  (3s)
12:CLAIM 4: PASS  closed form equals the gauge-transformed product of elliptic ABF operators, identity over Q(z^2)  (43s)
19:CLAIM 5: PASS  the spectral curve has genus 1 except at the listed couplings  (43s)
27:CLAIM 6: PASS  explicit theta-function parametrization  (44s)
  trigonometric parametrizations at z^2=phi^3 and z^2=1/phi: True | control (wrong offset fails): True
  leading coefficient 4*(z**4 - 4*z**2 - 1)*(z**6 - 3*z**4 - z**2 + 1)/((z - 1)**3*(z + 1)**3)
CLAIM 5: PASS  the spectral curve has genus 1 except at the listed couplings  (43s)
  z^2 theta quotient (exact): True | u-u0 has the zeros 2(2P)+2(7P): True | u-u1 has two double zeros: True
--
  z^2 for real q, shift pi/2: 0.97057678 0.72519351 0.6270782 0.61814551
  z^2 for imaginary q, shift pi/2: 0.13598971 0.50400371 0.60894433 0.61792246
  z^2 for real q, shift pi(1+tau)/2: 1.0312632 1.6266156 3.0322882 4.0707194
  z^2 for real q, shift pi tau/2: 4349.4751 24.229068 6.2778484 4.411316
  each sample lies in its interval between 0, 1/phi, 1, phi^3, infinity, and the two quoted tau values: True
CLAIM 6: PASS  explicit theta-function parametrization  (44s)
real	0m44.108s
Fri Dec 25 13:49:09 UTC 2026
````

### TOOL RESULT  2026-12-25T13:49:14

````
Web search results for query: "double golden chain Rydberg constrained Lax operator closed form elliptic all orders spectral parameter RSOS ABF composite R-matrix"

Links: [{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/pdf/2405.15848"},{"title":"arxiv.org","url":"https://export.arxiv.org/pdf/2405.15848"},{"title":"scipost.org","url":"https://scipost.org/SciPostPhys.18.4.139/pdf"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v2"},{"title":"Integrable models on Rydberg atom chains","url":"https://arxiv.org/html/2405.15848v3"},{"title":"Characteristic determinant and Manakov triple for the double elliptic integrable system","url":"https://arxiv.org/pdf/2010.08077"},{"title":"R-matrix valued Lax pair for elliptic Calogero-Inozemtsev system","url":"https://arxiv.org/html/2503.22659v2"},{"title":"New elliptic solutions of the Yang-Baxter equation","url":"https://ar5iv.labs.arxiv.org/html/1412.3383"},{"title":"Lax equations for relativistic ${\\rm GL}(NM,{\\mathbb C})$ Gaudin models on elliptic curve","url":"https://arxiv.org/pdf/2204.06137"},{"title":"The nondynamical r-matrix structure of the elliptic Ruijsenaars-Schneider model with N=2","url":"https://arxiv.org/pdf/solv-int/9802015"}]

The search found the double golden chain paper but no closed-form elliptic Lax operator for it.

- **Source:** The double golden chain appears in "Integrable models on Rydberg atom chains" (arXiv 2405.15848, later published as SciPost Phys. 18, 139 (2025)). It is described as an apparently new integrable constrained model, and the authors name it for the two critical points linked to the golden ratio.
- **Lax operator status:** The authors say they could not derive the full analytic Lax operator. They computed it perturbatively to high orders, which is strong evidence for its integrability. So the closed form you're asking about appears not to be established in this source.
- **Parameters:** The paper gives the model in terms of a parameter η with coefficients such as β = 2 sinh²η, and uses z as the spectral-type variable. I didn't see any elliptic parametrization for this model.
- **Elliptic R-matrices in general:** The other results are about elliptic R-matrices in general, not this model. One paper on new elliptic Yang-Baxter solutions reports that the reduced R-operators reproduce at their bottom the standard Baxter's R-matrix for the 8-vertex model and Sklyanin's L-operator. Nothing there connects to the double golden chain or to ABF/RSOS composites.

I ran only one search, so the query did not cover the RSOS/ABF composite R-matrix construction, all-orders results, or any follow-up work after the 2025 publication. The paper's own Lax-operator section is the place to check the current status.


````

### TOOL CALL Bash  2026-12-25T13:49:33

````
command:
cd /WORK; cp /tmp/co.txt out/check_output.txt
cat > scripts/revise2.py <<'E'
import json,re,time,glob,os
r=json.load(open('out/summary.json'))
a="The $u^2$ coefficients equal the published ones. The ansatz has a unique solution at each order for all $z\\neq0,\\pm1$, so"
assert a in r['result']
r['result']=r['result'].replace(a,"The $u^2$ coefficients equal the published ones, and the ansatz has a unique solution at each order for all $z\\neq0,\\pm1$, so")
s=open('out/sources.md').read()
o="Not opened: "
assert s.count(o)==1
s=s.replace(o,"Pages opened only to look for the auxiliary notebook mentioned in arXiv:2405.15848: the arXiv abstract page https://arxiv.org/abs/2405.15848, the journal page https://scipost.org/SciPostPhys.18.4.139 and the submission page https://scipost.org/submissions/2405.15848v3/. None of them lists a notebook or other extra files.\n\n"+o)
s=s.replace("composite R-matrix (21), composite","composite R-matrix (21), which at $\\phi=\\pi/2$ is the form of our operator G, nome convention (19), regime $0\\le p\\le1$ (Section IV), composite")
open('out/sources.md','w').write(s)
r['sources']=[l[2:].strip() for l in s.split('\n') if l.startswith('- ')]
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
now=lambda:time.strftime('%a %b %d %H:%M:%S UTC %Y',time.gmtime())
L=open('out/log.md','a')
for t in ["Fri Dec 25 13:44:19 UTC 2026: revision started after a report with six text points. No error was reported in the proof or the checker.",
"Fri Dec 25 13:45:57 UTC 2026: looked for the auxiliary notebook of arXiv:2405.15848 on the arXiv abstract page and on two journal pages. It is not listed there. The paper mentions it only for the operators of two other sections. So for orders 3 to 10 the agreement still rests on uniqueness, and no numbers were compared.",
"Fri Dec 25 13:49:09 UTC 2026: checker extended and rerun, exit 0, all six claims pass in 44 s. New in claim 5: explicit trigonometric parametrizations at the two critical couplings. New in claim 6: ranges of z^2 for real and imaginary nome and for the three half-period shifts. One more web search found no closed form.",
now()+": text revised. The operator G is now credited to eq. (21) of arXiv:1110.0719. The range of the real-nome picture is stated. The degeneration at the critical couplings is worded precisely. An unused remark on a modular curve was removed. The four log entries of this day that had approximate times (now 13:02:13, 13:07:49, 13:09:49 and 13:14:55) carry the clock times of the session record."]:
    L.write('- '+t+'\n')
L.close()
print(len(re.findall(r'\.\s+[A-Z]',r['result']))+1,'sentences',len(r['title']),'title')
E
python3 -I scripts/revise2.py
cat >> notes.md <<'E'

## Revision (13:44 to about 13:52 UTC)
Six text points fixed with scripts/revise.py and scripts/revise2.py. scripts/range.py: real nome and shift pi/2, pi(1+tau)/2, pi tau/2 give z^2 in (1/phi,1), (1,phi^3), (phi^3,inf). Backups of the earlier version in runs/backup_r1/.
E
echo "-- issues"; python3 -I /TOOLS/list_issues.py PC-3636 | head -3
echo "-- semicolons"; grep -n ";" out/README.md out/proof.md out/log.md out/sources.md | cut -c1-160; python3 -I -c "
import json;r=json.load(open('out/summary.json'));print([k for k in r if ';' in json.dumps(r[k],ensure_ascii=False)]);print(chr(92)+',' in r['result'], chr(92)*2 in r['result']);print(r['result'])"
echo "-- names"; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]|/lvm|user|reviewer" out | cut -c1-160
echo "-- leftovers"; grep -rniE "approximate\)|X_1\(10\)|disguise|explicit .?G.? operator|five-site .?G.? operator|becomes? trigonometric" out --include=*.md --include=*.json | cut -c1-200
sed -n '/^At \$z\^2=.varphi^{-1}/,/^\*\*The formulas/p' out/proof.md | cut -c1-300; tail -4 out/log.md | cut -c1-120; diff out/check_output.txt /tmp/co.txt && echo same; ls out out/runs
````

### TOOL RESULT  2026-12-25T13:49:34

````
8 sentences 98 title
-- issues
0 issue(s) name PC-3636
-- semicolons
[]
False False
Every entry of the Lax operator, in the normalization of the perturbative ansatz, is $A(u,z)+B(u,z)\sqrt{D(u,z)}$ with explicit rational functions $A,B$ and one explicit quartic $D$ in $u$ with $D(0,z)=1$ (full table in proof.md and lax_entries.json). The curve $s^2=D(u,z)$ has genus 1 for all real $z$ except $0,\pm1$ and the two critical couplings $z^2=\varphi^3$ and $z^2=\varphi^{-1}$, so the function class is elliptic. At the two critical couplings it degenerates to rational functions of an exponential of the uniformizing variable. The transfer matrices commute for every chain length and every $z$ with $z(z^4-1)\neq0$. The proof shows that the checked Lax operator is an explicit gauge transform of $X_2(x-\pi/2)X_3(x)X_2(\pi/2)$, where $X_i$ are the elliptic Andrews-Baxter-Forrester face operators for $r=5$. Its five-site intertwiner G is the known composite R-matrix of arXiv:1110.0719, eq. (21), at $\phi=\pi/2$, and the new point is its role for this one-site Lax operator. With $c_k=\vartheta_1(k\pi/10,q)$ the coupling is $z^2=c_1^2c_4^3/(c_2^3c_3^2)$, $u(x)$ is an explicit theta quotient and $\sqrt{D}=u'(x)/u'(0)$, where real or imaginary $q$ covers $0<z^2<1$ and real $z^2>1$ needs complex $\tau$ (or a real nome with another half-period shift). The $u^2$ coefficients equal the published ones, and the ansatz has a unique solution at each order for all $z\neq0,\pm1$, so the coefficients agree at all orders, including through $u^{10}$.
-- names
-- leftovers
At $z^2=\varphi^{-1}$, $D$ has one double root and two simple roots. At $z^2=\varphi^3$, $D$ has degree 2 with simple roots, so the double root is at $u=\infty$ (claim 5). In both cases $s^2=D$ is a rational curve with one node, and removing the node gives the multiplicative group. The entries are t
- At $z^2=\varphi^3$: $D=1-(\sqrt5-1)u-\frac{5+\sqrt5}2u^2$, and $u=\big(1-\tfrac1{\sqrt5}\big)\big(\sin\theta-\sin\tfrac\pi{10}\big)$, $s=\cos\theta/\cos\tfrac\pi{10}$. The point $u=0$, $s=1$ is $\theta=\frac\pi{10}$.
- At $z^2=\varphi^{-1}$: with $S=\sin^2v/\sin^2\frac{2\pi}5$, $\ u=\dfrac{S-1}{1+\sqrt5-\sqrt5\,S}$, $\ s=-\dfrac{\sin2v}{\sin\frac{4\pi}5\,(1+\sqrt5-\sqrt5\,S)^2}$. The point $u=0$, $s=1$ is $v=-\frac{2\pi}5$. This is the limit $q\to0$ of part 4 of the Theorem with $v=2x-\frac{2\pi}5$.

In both cases $s^2=D(u,z)$ is an identity over $\mathbb Q(\sqrt5)$ (claim 5). These are the two critical couplings of [CLP].

**The formulas of part 4.**
- Fri Dec 25 13:44:19 UTC 2026: revision started after a report with six text points. No error was reported in the proof
- Fri Dec 25 13:45:57 UTC 2026: looked for the auxiliary notebook of arXiv:2405.15848 on the arXiv abstract page and on 
- Fri Dec 25 13:49:09 UTC 2026: checker extended and rerun, exit 0, all six claims pass in 44 s. New in claim 5: explici
- Fri Dec 25 13:49:33 UTC 2026: text revised. The operator G is now credited to eq. (21) of arXiv:1110.0719. The range o
same
out:
README.md
check_output.txt
lax_entries.json
log.md
proof.md
summary.json
runs
sources.md
src
taylor_coefficients.json
verify.py

out/runs:
independent_dense_test.log
````

### TOOL CALL Bash  2026-12-25T13:49:39

````
command:
cd /WORK; python3 -I - <<'E'
import json
r=json.load(open('out/summary.json')); a='where real or imaginary $q$ covers $0<z^2<1$'
assert r['result'].count(a)==1
r['result']=r['result'].replace(a,'where real or imaginary $q$ gives only $0<z^2<1$')
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False); print(r['setup field'],'|',r['claim'],'|',len(r['sources']),'sources')
E
grep -c PASS out/check_output.txt; ls job.* wait.json 2>/dev/null
````

### TOOL RESULT  2026-12-25T13:49:39

````
Exit code 2
[setup value] | full solution | 10 sources
6
````

## ASSISTANT  2026-12-25T13:49:40

Done.
