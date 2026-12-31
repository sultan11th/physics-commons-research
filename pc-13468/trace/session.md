# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-13468. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T11:26:29 to 2026-12-31T12:15:48.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-31T11:26:29

[Instruction text removed. It starts the work on PC-13468 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T11:26:32

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md input/*; python3 -I /TOOLS/list_issues.py PC-13468 | head -40
````

### TOOL CALL Bash  2026-12-31T11:26:32

````
command:
cd /WORK; cat notes_plan.md | cut -c1-3000 | head -150
````

### TOOL RESULT  2026-12-31T11:26:32

````
Thu Dec 31 11:26:32 UTC 2026
.:
total 140
drwxrwxr-x    7 user user  4096 Dec 31 11:26 .
drwxrwxr-x 1861 user user 69632 Dec 31 11:26 ..
-rw-rw-r--    1 user user  7951 Dec 31 11:26 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 31 11:20 dl
drwxrwxr-x    2 user user  4096 Dec 31 11:20 input
drwxrwxr-x    2 user user  4096 Dec 31 11:26 out
-rw-rw-r--    1 user user  3869 Dec 31 11:26 notes_plan.md
-rw-rw-r--    1 user user   547 Dec 31 11:26 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 11:25 probe
drwxrwxr-x    2 user user  4096 Dec 31 11:25 runs
-rw-rw-r--    1 user user     0 Dec 31 11:26 setup_record.json.lock

input:
total 28
drwxrwxr-x 2 user user 4096 Dec 31 11:20 .
drwxrwxr-x 7 user user 4096 Dec 31 11:26 ..
-rw-rw-r-- 1 user user    2 Dec 31 11:20 accepted_results.json
-rw-rw-r-- 1 user user 4799 Dec 31 11:20 problem.json
-rw-rw-r-- 1 user user  102 Dec 31 11:20 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 11:20 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 11:26 .
drwxrwxr-x 7 user user 4096 Dec 31 11:26 ..
-rw-rw-r-- 1 user user  350 Dec 31 11:26 log.md
-rw-rw-r-- 1 user user  677 Dec 31 11:26 sources.md
   52   661  3869 notes_plan.md
   77  1345  7951 notes_statement.md
    5   105   547 notes_literature.md
    0     1     2 input/accepted_results.json
   86   629  4799 input/problem.json
    3    16   102 input/related_index.md
    0     1     2 input/related_issues.json
  223  2758 17272 total
0 issue(s) name PC-13468
````

### TOOL RESULT  2026-12-31T11:26:32

````
[setup line removed]

## Main target
Theorem (answer NO). Let p(z) = (25/6)(4z^3 - 3z), A(z) = 1 + (1+4z)/50, and
F_lam(z,w) = ( p(z), A(z) w + w^2 + lam w^3 ), lam in a small disc M around 0.29.
F_lam extends to a holomorphic family of degree 3 endomorphisms of CP^2. The family is weakly stable on M. For every nonreal lam0 in M
the set of lam in M for which F_lam|J_lam is topologically conjugate to F_lam0|J_lam0 lies in the level set |mu(lam)| = |mu(lam0)| of an
explicit nonconstant holomorphic function mu, so it contains no neighbourhood of lam0.

## What counts as settled
The statement says "one weakly stable family without such conjugacies settles the question". A complete written proof of the theorem above
does it. Verification scripts are support only.

## Routes
Route A (chosen): saddle connection and Palis-type moduli. Full chain in notes_statement.md. No open step was found.
1. Fibre critical orbits all bounded over J_p, so weakly stable. Known (Mane-Sad-Sullivan, Lyubich, McMullen) plus an elementary sector trap (routine).
2. J_lam = closure of the union of {z} x J_z over z in J_p (known, Jonsson 1999). Components of J_lam are the fibres (routine).
3. Any conjugacy H fixes the saddle (z0,0) and maps the line w=0 to itself (routine).
4. Heteroclinic limit gives points of J_lam in the basin of the saddle, for every scale s > 0 (routine, tested numerically).
5. H is radially homogeneous on the linearised Julia set at (z1,0) (routine, new combination, the heart of the proof).
6. Spiralling at the other fixed point -Y(lam) forces |mu(lam)| = |mu(lam0)| (routine, spiralling tested numerically).
Route B: persistently parabolic fibre and implosion with varying Lavaurs phase. Control of critical orbits is open.
Route C: prove the conjecture by an unbranched motion. Fails, since Route A gives a counterexample.

## Probe
- probe/probe.py, runs/probe.log. Sector trap and critical values hold on grids for A in [0.9,1.1] and four values of lam. Random itineraries
  keep the critical orbits below 0.384. The limit C a^n b^j psi(x) / zeta tends to 1 (error 8e-5 at n=200, 2e-9 at n=400).
- probe/spiral.py, runs/spiral.log. At lam = 0.29 the Julia arc enters -Y without rotation. At lam = 0.29+0.01i it turns by about -0.027 per
  step on both sides, equal to arg mu. So it spirals.
- These are floating-point checks on grids, not proofs. Each step still has to be written out in full.

## The bar
- Conjugacy on full-measure sets for many invariant measures: IMRN 2024, arXiv 2206.04165 (per problem entry, not read in detail).
- Conjugacy on all of J near a uniformly expanding parameter: arXiv 2405.12033, section 1, lines 106-108 of the cache.
- Equilibrium web implies motion of all repelling J-cycles: arXiv 2611.06211, Theorem 1.1. Section 1.2 says the motion "may be branched".
- No counterexample or proof turned up in three web searches or in the related issues.

## Open statement
arXiv 2109.04185, section 2.2.3 (cache lines 730-731): "As before, a remaining issue is whether this notion of weak J*-stability implies
structural stability on J*." Section 2.2.1 has the analogous sentence for automorphisms of C^2 ("It remains an open question whether ...").

## Risks
- Main risk: a hidden gap in step 3 or 5, since H need not be close to the identity or preserve fibres a priori. The Cantor base handles this.
- A reader may ask for every k >= 2 and d >= 2. The example is k=2, d=3. The product with p in extra coordinates should give all k >= 2, d=3
  (sketch in notes_statement.md, not checked). Other degrees are optional, and d=2 needs a new idea.
- An equivalent example may exist in papers the searches did not find. The next stage should search once more.

## Problem faults
None. The quantifier over k and d is slightly loose, but the last sentence of the statement accepts one family.
````

### TOOL CALL Bash  2026-12-31T11:26:33

````
command:
cd /WORK; cat notes_statement.md | cut -c1-3000 | head -200; ls [agent-state path redacted]
````

### TOOL RESULT  2026-12-31T11:26:33

````
# Brief for PC-13468 (answer: NO, explicit counterexample)

## Exact statement
Holomorphic family F_lam of degree d self-maps of CP^k, k>=2, d>=2, lam in a connected complex manifold M. J_lam = support of the measure of
maximal entropy. Weakly stable: every parameter has a neighbourhood N on which all repelling cycles in J, of every period, are followed at the
same time by holomorphic maps on N, staying repelling and in J_lam (N independent of the cycle).
Question: must every lam0 have a neighbourhood on which F_lam|J_lam is topologically conjugate to F_lam0|J_lam0 (homeomorphism h of
J_lam0 onto J_lam with h F_lam0 = F_lam h everywhere)? "A proof, or one weakly stable family without such conjugacies, settles the question."
h need not be close to the identity, need not depend well on lam, and need not preserve fibres. The proof must cover all h.

## The example
p(z) = (25/6)(4z^3-3z). Critical values +-25/6 escape, so J_p is a Cantor set in [-1,1]. Fixed points z0=-9/10, z1=0, z2=9/10, all repelling.
A(z) = 1+(1+4z)/50, so A is in [0.94,1.1] on [-1,1]. a=A(z0)=237/250<1, b=A(z1)=51/50>1, b2=A(z2)=273/250>1.
a and b are multiplicatively independent (51 = 3*17, and 17 does not divide 237 or 250), so log a/log b is irrational.
q_{z,lam}(w) = A(z)w + w^2 + lam w^3, F_lam=(p,q), lam in a small disc M around 0.29.
Homogeneous form [t^3 p(z/t) : A(z/t) w t^2 + w^2 t + lam w^3 : t^3]. At t=0 it is (50/3 z^3, lam w^3, 0), so it is an endomorphism.

## Proof chain
S1 Trap. D = {-y e^{i eta}: 0<y<0.6, |eta|<eta0}. For lam near 0.29 and all z in J_p: q_z(D) in D, and both critical values of q_z lie in D.
   Real case: q(-y) = -yP, P = A-y+lam y^2 > 0 since 4 lam A > 1. Critical points -y1,-y2 are real negative since 3 lam A < 1.
   Angle: eta -> eta + arg(A - y e^{i eta} + lam y^2 e^{2i eta}). The contraction is of order y*eta and the error from Im lam is of order
   |Im lam| y^2, so D is invariant for small |Im lam|, uniformly near y=0. Write this out with explicit constants and choose M.
   Critical values are bounded away from 0 (|.| in about [0.06,0.40]), so they stay in D for small |lam-0.29|.
S2 Weak stability. Repelling cycles of F lie over J_p (the line at infinity is superattracting in the normal direction, and so is z=infinity
   for p). For z of period n, the return map of the fibre is a polynomial family in lam whose critical orbits are all bounded on M. So it is
   J-stable on all of M, and its repelling cycles move holomorphically and stay repelling on all of M (M simply connected). N=M serves all
   cycles. Conversely each repelling cycle in J_z of the return map gives a repelling cycle of F in J_lam.
S3 J_lam = closure of the union of {z} x J_z, z in J_p (Jonsson, Math. Ann. 1999, doi 10.1007/s002080050301. NOT opened yet, find the exact statement).
   J_z = boundary of K_z, fully invariant: q_z^{-1}(J_{p(z)}) = J_z. K_z connected as critical orbits are bounded. D lies in the interior of
   every K_z, so J_lam misses J_p x D.
S4 Components of J_lam are its fibres over J_p: J_z depends lower semicontinuously on z, each limit of connected sets J_{z_n} contains J_z, so
   the fibre of J_lam over z is connected. J_p is totally disconnected. Hence H (any conjugacy lam0 -> lam) covers a homeomorphism eta of J_p
   commuting with p.
S5 (z0,0) is a saddle and lies in J_lam (from S8). It is the only fixed point of F in J_lam that is not repelling. Over z0 the others are
   the roots of lam w^2+w+a-1=0, both repelling. Over z1,z2: 0 and -Y repel, the attracting one lies in D. Repelling and saddle are told apart
   topologically by points of J_lam converging to (z0,0) inside its fibre. So H(z0,0)=(z0,0), eta(z0)=z0.
S6 H maps J_p x {0} to itself: it is the forward orbit of the local unstable set of (z0,0) in J_lam (backward orbits converging to the saddle).
S7 Linearisations. psi_lam on the basin of 0 in fibre z0: psi(q(x))=a psi(x), psi'(0)=1. ell_lam entire: q_{z1}(ell(zeta))=ell(b zeta), ell'(0)=1.
   E_lam = ell^{-1}(J_{z1}), inv
[... 3923 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:26:36

````
command:
cd /WORK; cat notes_literature.md input/problem.json input/related_index.md out/log.md out/sources.md | cut -c1-2500; ls probe runs; wc probe/*
````

### TOOL RESULT  2026-12-31T11:26:36

````
The search for earlier work is still running (started 2026-12-31 11:26 UTC).
{
 "id": "PC-013468",
 "no": 13468,
 "title": "Topological conjugacy on the small Julia set of stable projective endomorphisms",
 "summary": "If repelling cycles of a family of higher-dimensional complex maps persist stably, must nearby maps have equivalent dynamics on their chaotic sets?",
 "statement": "Fix k ≥ 2 and d ≥ 2 and let (F_λ), λ in a connected complex manifold M, be a holomorphic family of holomorphic self-maps of ℂPᵏ of algebraic degree d. Let J_λ be the support of the unique invariant probability measure of maximal entropy of F_λ (the small Julia set). A periodic cycle is repelling if all eigenvalues of its return derivative have modulus greater than one. Call the family weakly stable if every parameter has a neighbourhood N on which all repelling cycles contained in the small Julia set, of every period, can be followed at the same time by holomorphic maps on N, staying repelling and staying in J_λ. The same N must serve all cycles: any single repelling cycle persists for nearby parameters in every family, so a neighbourhood depending on the cycle would make the condition empty. Assume that the family is weakly stable. Must every λ₀ in M have a neighbourhood on which F_λ restricted to J_λ is topologically conjugate to F_λ₀ restricted to J_λ₀? In other words, is there for each nearby λ a homeomorphism h from J_λ₀ onto J_λ with h∘F_λ₀ = F_λ∘h at every point of J_λ₀, and not only on a subset of full measure for some invariant measures? A proof, or one weakly stable family without such conjugacies, settles the question.",
 "field": "nonlinear_dynamics",
 "sub": "hyperbolic-and-chaotic-dynamics",
 "also": [
  "mathematical_physics"
 ],
 "tags": [
  "holomorphic motion",
  "equilibrium measures",
  "Julia sets",
  "topological conjugacy",
  "projective endomorphisms"
 ],
 "type": "conjecture",
 "status": "partially_resolved",
 "recently_solved": false,
 "year": 2021,
 "evidence": "E2",
 "tier": "research_frontier",
 "checked": "2026-12-19",
 "sources": [
  {
   "title": "Geometric methods in holomorphic dynamics",
   "venue": "arXiv preprint for ICM 2022",
   "year": 2021,
   "url": "https://arxiv.org/abs/2109.04185",
   "role": "posed"
  },
  {
   "title": "Propagation of equilibrium states in stable families of endomorphisms of $\\mathbb P^k(\\mathbb C)$",
   "year": 2024,
   "url": "https://arxiv.org/abs/2405.12033",
   "role": "progress"
  },
  {
   "year": 2026,
   "url": "https://arxiv.org/abs/2611.06211",
   "role": "progress"
  },
  {
   "title": "Strong Probabilistic Stability in Holomorphic Families of Endomorphisms of ℙk (ℂ) and Polynomial-Like Maps",
   "venue": "International Mathematics Research Notices",
   "year": 2024,
   "url": "https://doi.org/10.1093/imrn/rnae081",
   "role": "progress"
  },
  {
   "venue": "Proceedings of ICM 2022, Vol. 5",
   "year": 2023,
   "url": "https://ems.press/content/book-chapter-files/33257",
   "role": "survey"
  }
 ],
 "verification": "expert",
 "still_open": "Must every λ₀ in M have a neighbourhood on which F_λ restricted to J_λ is topologically conjugate to F_λ₀ restricted to J_λ₀? In other words, is there for each nearby λ a homeomorphism h from J_λ₀ onto J_λ with h∘F_λ₀ = F_λ∘h at every point of J_λ₀, and not only on a subset of full measure for some…",
 "settled": [
  {
   "text": "Extends the unbranched motion to sets of full measure for high-entropy invariant measures. Exceptional points can remain outside these sets.",
   "
[... 2534 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:26:38

````
command:
cd /WORK; T=/TOOLS; python3 -I $T/read_paper.py 2109.04185 --grep "remaining issue" | cut -c1-600|head; python3 -I $T/read_paper.py 2109.04185 --grep "open question" | cut -c1-600|head -20; python3 -I $T/read_paper.py 2109.04185 --lines 700-735 | cut -c1-900; for i in 2109.04185 1403.7603 2611.06211 2501.07675; do echo "== $i"; python3 -I $T/list_citing.py $i --grep conjugacy,conjugate,structural 2>&1 | cut -c1-200 | head -20; done
````

### TOOL CALL WebSearch  2026-12-31T11:26:39

````
query:
weak J-stability implies structural stability on J* holomorphic endomorphisms of P^k counterexample topological conjugacy polynomial skew products moduli

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T11:26:39

````
query:
Jonsson "Dynamics of polynomial skew products on C^2" Julia set J_2 closure of union {z} x J_z z in J_p support of measure of maximal entropy

mode:
standard
````

### TOOL RESULT  2026-12-31T11:28:06

````
730: (that is, conditions (i) to (v) of pp. 2 - 2.1 ). As before, a remaining issue is whether this notion of weak
  640: holomorphic motion extends to the “big Julia set” $J^{+}\cup J^{-}$. It remains an open question whether
  716: It is expected that this result holds without the substantial dissipativity assumption. Also, it is an open question whether quadratic tangencies are always created in this process. A positive answer
  700: some results about the implosion of general parabolic germs.)
  701: 
  702: If $(f_{\lambda})$ is an arbitrary family of dissipative polynomial automorphisms, semi-parabolic
  703: bifurcations (of possibly arbitrary multiplicity) occur densely in the bifurcation locus by definition.
  704: A mechanism producing homoclinic tangencies from
  705: semi-parabolic implosion was designed in [ 53 ] . Besides the analysis of Lavaurs maps (which is not as precise as in the multiplicity 2
  706: case ( 2.3 )), this involves a construction of “critical points” in semi-parabolic basins,
  707: which by definition are
  708: tangencies between unstable manifolds (associated to some given saddle point) and
  709: the foliation of the basin by
  710: strong stable manifolds. Surprisingly, this construction is based on Wiman’s classical theorem on entire functions of slow growth, and requires a stronger dissipativity condition: $\left|\mathrm{Jac}(f_{\lambda})\right|<d^{-2}$ ( substantially dissipative regime). Altogether we obtain the following theorem, which confirms a classical conjecture of Palis in this setting:
  711: 
  712: ###### Theorem 2.6 (Dujardin and Lyubich [ 53 ] ) .
  713: 
  714: In a substantially dissipative family of polynomial automorphisms of ${\mathbb{C}^{2}}$, parameters with homoclinic tangencies are dense in the bifurcation locus.
  715: 
  716: It is expected that this result holds without the substantial dissipativity assumption. Also, it is an open question whether quadratic tangencies are always created in this process. A positive answer
  717: would yield an interesting link with the quadratic family, and
  718: add further evidence to the universality of the Mandelbrot set.
  719: 
  720: #### 2.2.3. Holomorphic maps on ${\mathbb{P}^{k}}$
  721: 
  722: The case of families of
  723: holomorphic maps on ${\mathbb{P}^{k}}$ was studied by Berteloot, Bianchi and Dupont in [ 14 ] . Here, as in the
  724: one-dimensional case, one starts with the stability of repelling periodic
  725: points. More precisely, one has to restrict to repelling
  726: points contained in the “small Julia set” $J^{*}$ (which by definition is
  727: the support of the maximal entropy mesure $\mu$),
  728: since there can be a number of “spurious” repelling points outside
  729: $J^{*}$. Then Berteloot, Bianchi and Dupont obtain an almost complete generalization of the results of Mañé-Sad-Sullivan, Lyubich and DeMarco
  730: (that is, conditions (i) to (v) of pp. 2 - 2.1 ). As before, a remaining issue is whether this notion of weak
  731: $J^{*}$-stability implies structural stability on $J^{*}$. A main difference with the 1-dimensional case is that the
  732: characterization of bifurcation in terms of currents is now essential to establish the equivalence between the remaining conditions. More precisely the link between the instability of critical orbits and that of periodic points is
  733: provided by a formula à la Manning-Przytycki for the Lyapunov exponent of the maximal entropy measure.
  734: 
  735: We saw in Theorems 2.1 and 2.2 that the higher bifurcation currents $T_{\mathrm{bif}}^{k}$ describe accurately certain higher codimensional phenomena in parameter space. It seems that the distinction between $T_{\mathrm{bif}}$ and its powers is not as clear in higher dimensional dynamics: in a recent work, Astorg and Bianchi [ 3 ] showed that in a large portion of
== 2109.04185
== public issues that name 2109.04185: 2
  #6338 2026-12-24  [PC-2858] Solution: Partial result — uniqueness of the maxima
[... 760 more characters cut ...]
````

### TOOL RESULT  2026-12-31T11:28:11

````
Web search results for query: "weak J-stability implies structural stability on J* holomorphic endomorphisms of P^k counterexample topological conjugacy polynomial skew products moduli"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1610.01785"},{"title":"Mathematics > Dynamical Systems","url":"https://arxiv.org/abs/1610.01785v2"},{"title":"www.math.univ-toulouse.fr","url":"https://www.math.univ-toulouse.fr/~buff/Preprints/Stability/Stability.pdf"},{"title":"On the stability of holomorphic families of endomorphisms of ${\\mathbb P}^k$","url":"https://arxiv.org/pdf/2501.07675"},{"title":"ems.press","url":"https://ems.press/content/serial-article-files/53247?nt=1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2211.13636"},{"title":"arxiv.org","url":"https://arxiv.org/html/2501.07675v1"},{"title":"Non-density of stability for holomorphic mappings on  k","url":"https://www.numdam.org/articles/10.5802/jep.57"},{"title":"Structural Instability of Semi-Siegel H\\'enon maps","url":"https://arxiv.org/pdf/1908.06465"},{"title":"Geometric methods in holomorphic dynamics","url":"https://arxiv.org/pdf/2109.04185"}]

The search turned up the background on this question but no explicit counterexample to "weak J\*-stability implies structural stability on J\*."

- **Open question:** A survey on geometric methods in holomorphic dynamics says it remains an open question whether weak $J^*$-stability yields a conjugacy on $J^*$ or J. That suggests the implication is not settled in the literature as of these sources.
- **Known partial result:** The same survey notes that weak $J^*$-stability implies a probabilistic form of structural stability, with a conjugacy defined on a full-measure subset for hyperbolic measures.
- **Definition:** Weak $J^*$-stability is defined as the existence of an equivariant branched holomorphic motion of $J^*(F_{\lambda})$, following Dujardin and Lyubich's framework for Hénon maps.
- **Dimension one:** Holomorphic motions give the conjugacy there. Per the Hénon-map paper, suppose the repelling periodic points persist in a holomorphic family of rational maps. Then these points move holomorphically. Using the λ-lemma, this motion can be extended to the entire Julia set. In higher dimension this step is harder.
- **Related work on P^k:** Berteloot, Bianchi and Dupont show that weak stability and μ-stability are equivalent within the full family $\mathcal{H}_d(\mathbb{P}^k)$ of degree d holomorphic endomorphisms of $\mathbb{P}^k$. Dujardin's 2017 paper (*Journal de l'École polytechnique*) shows open subsets in the bifurcation locus in the space of holomorphic mappings of degree d of P^k for every d ≥ 2 and k ≥ 2, so stability is not dense. That paper addresses density, not the J\*-implication directly.

I did not find a polynomial skew-product counterexample or a moduli-space analysis in these results. The next step would be to search for work on skew products or on the notion of "weak J\*-stability" in the 2020s.


````

### TOOL RESULT  2026-12-31T11:28:13

````
Web search results for query: "Jonsson "Dynamics of polynomial skew products on C^2" Julia set J_2 closure of union {z} x J_z z in J_p support of measure of maximal entropy"

Links: [{"title":"kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1762-12.pdf"},{"title":"Polynomial skew products whose Julia sets have infinitely many symmetries","url":"https://arxiv.org/pdf/1204.0598"},{"title":"Rigorous numerical studies of the dynamics of polynomial skew products of C^2","url":"https://arxiv.org/pdf/math/0502038"},{"title":"stonybrook.edu","url":"https://www.math.stonybrook.edu/theses/thesis97-1/part1.pdf"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/[id]/content"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/[id]/content"},{"title":"Axiom A Polynomial skew products of 2superscript2\\mathbb{C}^{2}","url":"https://ar5iv.arxiv.org/html/0704.0942"},{"title":"A dichotomy for Fatou components","url":"https://ar5iv.arxiv.org/html/1005.2252"},{"title":"Axiom A polynomial skew products of C^2 and their postcritical sets","url":"https://arxiv.org/pdf/0704.0942"},{"title":"A dichotomy for Fatou components of polynomial skew products","url":"https://arxiv.org/pdf/1005.2252"}]

I ran one search. It did not find the specific Jonsson statement you asked about, but it surfaced related results.

- **J₂ as the support of the measure of maximal entropy:** A Nakane paper describes the measure of maximal entropy as ergodic, citing Fornæss and Sibony, and calls its support the second Julia set J₂ Let μ be the ergodic measure of maximal entropy for f (see Fornaess and Sibony [FSl]). Its support J_2 is called the second Julia set of f.
- **Connected skew products:** Roeder attributes to Jonsson that for a connected polynomial skew product, the support J_2 := supp μ of its measure of (the rest of the sentence is cut off in the snippet). The snippet also defines connectedness: A polynomial skew product f is connected if J_p is connected and J_z is connected for all z ∈ J_p.
- **Fiber version of the closure:** Ueno's paper cites Favre and Guedj for a closure of this shape, but with boundaries of filled Julia sets rather than J_z. It states that the closure of the union over z in J_p of {z} × ∂K_z coincides with the support of the Green measure of f. This is Favre–Guedj Theorem 6.3, not the Jonsson result you described. The Jonsson statement you're after may use J_z = ∂K_z, which would make the two match, but I could not confirm that from these results.
- **Jonsson's Axiom A characterization:** Nakane reports that Jonsson [J2] has shown that f is Axiom A if and only if the following three conditions are satisfied, with the first being that p is hyperbolic.

I did not find the exact Jonsson paper or its theorem on the closure of {z} × J_z, so that claim remains unverified. The likely sources to check are Jonsson's 1999 paper on polynomial skew products (Ergodic Theory Dynam. Systems) and Favre–Guedj's work on Green measures.


````

### TOOL CALL Bash  2026-12-31T11:39:10

````
command:
cd /WORK; date -u; cat > notes.md <<'E'
# notes (working file)
- Generalised route A. Family for all d>=3,k>=2: p=kappa*T_d (kappa=25/6), P(w)=(c/d)((1+w/c)^d-1), c=(d-1)/2, q=A(z)w+(P(w)-w)+lam w^3, times p on extra coords.
- Explicit d=3: A=1+(1+4z)/1000, q=Aw+w^2+(1/3+lam)w^3, |lam|<1/1000, Y0=3+i/1000, mu0=3-2b+Y0=3.998+0.001i, lam0=(Y0-1/1000)/Y0^2-1/3.
- Trap constants: eta0=2/5, r=min(1/20,1/(8K)), delta<3r/16.
- Spiral lemma replaced: arg mu/2pi irrational + J connected, no interior => every C^1 arc at the repelling point meets J (rays argument). No branch tracking of log.
- No component argument for fibres needed: only J_{zeta_n} connected containing 0.
- J: J* in closure(U J_z) by equidistribution of preimages, J_z in J* for (pre)periodic z.
- dmu/dlam zero iff (d-1)y[(d-3)y-2]=0, y=x-1: never at a fixed point x!=1.
- d=2: skew quadratic family with invariant w=0 is rigid. Non-skew (p(z)+lam w^2, A(z)w+w^2) should work (2-cycle over z1, d mult=-4) but fibres are only C^m, long. Not included unless time.
E
cat notes_literature.md | cut -c1-1800 | head -60
T=/TOOLS
(python3 -I $T/read_paper.py 0810.0811 --grep "exceptional set" | cut -c1-300 | head -20) &
(python3 -I $T/read_paper.py math/9201272 --grep "Denjoy" | cut -c1-250 | head -12) &
(python3 -I $T/read_paper.py 0704.0942 --grep "Jonsson" | cut -c1-400 | head -14) &
wait; ls /TOOLS/python3; python3 -I -c "import sys,numpy,mpmath,sympy;print(sys.version,numpy.__version__,mpmath.__version__,sympy.__version__)"
````

### TOOL CALL WebSearch  2026-12-31T11:39:11

````
query:
moduli of topological conjugacy heteroclinic saddle connection holomorphic endomorphisms P^2 skew product J-stable not topologically conjugate on small Julia set

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T11:39:12

````
query:
Palis "A differentiable invariant of topological conjugacies and moduli of stability" saddle connection ratio of eigenvalues logarithms invariant holomorphic dynamics Hénon moduli heteroclinic

mode:
standard
````

### TOOL RESULT  2026-12-31T11:39:12

````
Thu Dec 31 11:39:10 UTC 2026
[setup line removed]
Closest earlier result: Berteloot-Bianchi survey (Banach Center Publ. 115, 2018, doi 10.4064/bc115-2), section 10.2 question (H): "When does a true holomorphic motion of Julia sets exist? Do counter-examples exist for stable families?" It is only asked there. For the mechanism: Palis, Asterisque 51 (1978) 335-346 (saddle connection invariant, real flows on surfaces) and Inou-Nakane, Indiana Univ. Math. J. 68 (2019) 35-61 (saddle connection implosion in skew products, only the abstract seen).

## Per source type
- Papers: about 15 web searches, 25 or so arXiv papers through the cache (most only by keyword grep). No proof, no counterexample. Question stated as open in several.
- Citing papers: 2109.04185 (16), 1305.2898 (67), 1409.4449 (27), 1610.01785 (36, list printed to 30), 1403.7603 (5), 1908.06465 (4), 2611.06211 (1), Inou-Nakane (2, OpenAlex). 2206.04165, 2405.12033, 2501.07675, 1501.03454 return 0, which is surely incomplete. Titles were filtered by keyword. Three lookups FAILED first and answered on retry.
- Public issues: none name PC-13468. Two name 2109.04185 (#6338 on PC-2858, #6092 on PC-2866). Titles are on other questions (measure uniqueness, wandering components). Bodies not opened.
- Theses: Bianchi PhD 2016 and Bianchi habilitation 2024, opened from open copies (Toulouse, Pisa page), grepped and read around the hits. Nothing on conjugacy on all of J. Not opened: Taflin habilitation 2019, Sester 1997 (fibred polynomials), Zhang 2020.
- GitHub: code_search.md hits are unrelated by title (none opened). Three arXiv ids gave 0 matches. Five repository searches gave 0. Web searches with "github" gave nothing.
- Zenodo and personal pages: 8 Zenodo queries, top hits unrelated by title (only the first 12 of 20 looked at per loose query). Bianchi and Inou pages looked at. Dujardin's page did not load (236 bytes). Web searches with Zenodo, github.io, December 2026 gave nothing.

## Main target
Abstract statement: there is a holomorphic family of polynomial skew products over a Cantor base, all fibre critical orbits bounded for all parameters, in which topological conjugacy on the closure of the union of fibre Julia sets forces the modulus of a nonconstant holomorphic multiplier to be constant. So repelling cycles all move holomorphically but the maps are not locally conjugate on J.

Searched: "weakly J*-stable not topologically conjugate", "skew product saddle connection moduli conjugacy", "J*-stability structural stability 2026 github.io Zenodo", "Palis moduli holomorphic C^2 Henon", "github not topologically conjugate stable family", "fibred polynomials conjugacy Sester", "December 2026 counterexample", and variants.

Found, open-question evidence:
- 2109.04185 section 2.2.3, cache 730-731: remaining issue (as in the plan).
- 1305.2898 cache 184-188: "we have not been able to prove that weak stability implies structural J*-stability" (automorphisms of C^2).
- 1409.4449 cache 45-46 and 91: open whether weakly stable is structurally stable on J* (automorphisms).
- Survey question (H) above, and (D): "Are stability and Hausdorff continuity of Julia sets equivalent for skew-products families?" Quote (H) in the write-up.
- 2611.06211 section 1.2, cache 99-101: motion "may be branched". Nothing beyond that.

Found, close but not the target:
- 1610.01785 section 5.1, Theorem 5.1 (cache from 1329): a J*-stable family with persistent homoclinic tangencies, "the large gap between J*-stability and structural stability on P^2". The wild saddle set lies OUTSIDE J*. On J* those maps are fine (nested unbranched covering). So it gives failure of conjugacy on P^2 at most, not on J*. A reviewer may raise it, so the write-up should separate the two.
- 1908.06465 Main Theorem (semi-Siegel Henon maps): the family is NOT weakly J*-stable. So it is no counterexample. Automorphisms, not endomorphisms.
- 2603.06475 section 2.2: conjugacy on J inside hyperbolic components of skew products. The example must be non-hyper
[... 5448 more characters cut ...]
````

### TOOL RESULT  2026-12-31T11:39:17

````
Web search results for query: "Palis "A differentiable invariant of topological conjugacies and moduli of stability" saddle connection ratio of eigenvalues logarithms invariant holomorphic dynamics Hénon moduli heteroclinic"

Links: [{"title":"A differentiable invariant of topological conjugacies and moduli of stability","url":"https://www.numdam.org/item/AST_1978__51__335_0"},{"title":"AST 1978  51  335 0","url":"https://numdam.org/item/AST_1978__51__335_0.pdf"},{"title":"Infinitely Many Moduli of Stability at the Dissipative Boundary of Chaos","url":"https://arxiv.org/pdf/1709.01045"},{"title":"www.numdam.org","url":"https://www.numdam.org/item/10.1007/BF02698773.pdf"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/journals/bulletin-of-the-american-mathematical-society/volume-73/issue-6/Differentiable-dynamical-systems/bams/1183529092.pdf"},{"title":"e4363adb 34a7 4178 9162 8f714aa53a2c","url":"https://repositorio.usp.br/bitstreams/[id]"},{"title":"S0002 9947 2017 06940 3","url":"https://www.ams.org/journals/tran/2018-370-01/S0002-9947-2017-06940-3/S0002-9947-2017-06940-3.pdf"},{"title":"〇 Open access • Journal Article • DOI:10.1007/BF02698773","url":"https://typeset.io/pdf/bifurcations-and-stability-of-families-of-diffeomorphisms-559bl8mndf.pdf"},{"title":"Access this chapter","url":"https://link.springer.com/doi/10.1007/BFb0091919"},{"title":"bifurcations and stability of families of diffeomorphisms bDfPgi3hjZ","url":"https://plosjournal.deepdyve.com/lp/springer-journals/bifurcations-and-stability-of-families-of-diffeomorphisms-bDfPgi3hjZ"}]

The 1978 paper is confirmed, but the search did not show the specific invariant as a logarithm-based holomorphic-dynamics result, so treat those parts of your query as unverified.

- **The paper:** Palis's "A differentiable invariant of topological conjugacies and moduli of stability" appeared in Astérisque 51 (1978), pp. 335–346, in the *Systèmes dynamiques III* proceedings. The Numdam PDF is accessible. We discuss here a differentiable invariant that arises when we consider topological conjugacies of a certain class of dynamical systems (diffeomorphisms or vector fields).
- **Saddle connections:** A later paper describes the invariant as another invariant of topological conjugacy discovered by Palis, defined for orientation-preserving diffeomorphisms with saddle points. Newhouse, Palis and Takens (1983) also introduce moduli of stability related to saddle-connections.
- **Eigenvalue ratio:** A 2017 Transactions of the AMS paper says the Palis invariant is expressed as a function of two eigenvalues, it looks a priori like a smooth invariant. The same paper notes that all eigenvalues are themselves invariant under smooth conjugacy, which is why the topological character of the invariant is what matters. I did not find a source describing it with logarithms.
- **Hénon connection:** The AMS paper also states that contracting Hénon-like maps with zero topological entropy form a family of diffeomorphisms with infinitely many moduli.
- **Holomorphic and heteroclinic framing:** The search returned nothing on a holomorphic-dynamics version of the invariant, so I can't confirm that framing.


````

### TOOL RESULT  2026-12-31T11:39:19

````
Web search results for query: "moduli of topological conjugacy heteroclinic saddle connection holomorphic endomorphisms P^2 skew product J-stable not topologically conjugate on small Julia set"

Links: [{"title":"Infinitely Many Moduli of Stability at the Dissipative Boundary of Chaos","url":"https://arxiv.org/pdf/1709.01045"},{"title":"On 2-diffeomorphisms with one-dimensional basic sets and a finite number of moduli","url":"https://arxiv.org/pdf/1608.00439"},{"title":"hashimoto shinobu fulltext","url":"https://tokyo-metro-u.repo.nii.ac.jp/record/7841/files/hashimoto_shinobu_fulltext.pdf"},{"title":"Structure of Julia sets for post-critically finite endomorphisms on $\\mathbb{p}^2$","url":"https://arxiv.org/pdf/2010.11094"},{"title":"stability jenkins","url":"https://www.math.purdue.edu/~buzzard/papers/stability-jenkins.pdf"},{"title":"Sparsity of postcritically finite maps of $\\mathbb{P}^k$ and beyond: A complex analytic approach","url":"https://arxiv.org/pdf/2305.02246"},{"title":"s00208 021 02302 7","url":"https://link.springer.com/article/10.1007/s00208-021-02302-7"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2411.16178"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2411.16178"},{"title":"www.math.univ-toulouse.fr","url":"https://www.math.univ-toulouse.fr/~cheritat/anr_abc/polmat/Slides/Koch.pdf"}]

The search didn't turn up a paper that combines all of these elements (holomorphic endomorphisms of P², heteroclinic saddle connections, J-stability, and non-conjugacy on the small Julia set). It returned related work on each piece separately.

- **Small Julia set in a family:** A paper on sparsity of postcritically finite maps of P^k works with a family of maps and builds local conjugacies first, then extends them to a neighborhood of the small Julia set J_k. It notes that outside that set there is much less information on the dynamics, so its argument depends on working with a family. This is the closest match to your conjugacy-on-the-small-Julia-set question.
- **Small Julia sets for polynomial endomorphisms:** A 2024 arXiv paper treats a small Julia set J_h for polynomial maps of C² whose extension to P² is holomorphic. For cases where J_h differs from the Julia set, it uses the laminar structure of the Green current and a rigidity result of Cantat and Xie.
- **Structure of Julia sets in P²:** A paper on PCF endomorphisms of P² distinguishes J_1, the Julia set, and J_2, the support of the measure of maximal entropy, and notes that J_2 is contained in the closure of the set of repelling periodic points.
- **Saddle connections as moduli:** Palis's saddle-connection invariant is a topological invariant, but the sources here are about diffeomorphisms of surfaces and the Palis map is not a topological invariant on all of its domain. Those results don't address holomorphic endomorphisms of P².
- **Moduli for Hénon maps:** Buzzard and Jenkins describe a space of conjugacy invariant moduli that arises from invariant solenoids. They also cite earlier work on moduli of stability for homoclinic and heteroclinic tangencies for polynomial automorphisms of C2.

Suggested next step: search for "J-stability endomorphisms P^2 moduli" or the Dinh–Sibony/Ji-Xie line of work on stability of Julia sets in higher dimension, which may contain the exact result.


````

## ASSISTANT  2026-12-31T11:39:23

The prior-work search came back clear. I'll pull the exact statements of the cited theorems and test the key steps numerically in parallel, including the general degree and the ray lemma.

### TOOL CALL Bash  2026-12-31T11:39:27

````
command:
cd /WORK; T=/TOOLS
(python3 -I $T/read_paper.py 0810.0811 --grep "unique" | cut -c1-260 | head -40 > runs/ds_unique.txt; python3 -I $T/read_paper.py 0810.0811 --lines 1826-1850 | cut -c1-700 > runs/ds_a.txt) &
(python3 -I $T/read_paper.py 0810.0811 --lines 2225-2275 | cut -c1-700 > runs/ds_b.txt) &
(python3 -I $T/read_paper.py math/9201272 --lines 1465-1500 | cut -c1-400 > runs/mil_dw.txt; python3 -I $T/read_paper.py math/9201272 --grep "critical" | cut -c1-200 | head -60 > runs/mil_c.txt) &
(python3 -I $T/read_paper.py 1801.01460 --lines 360-385 | cut -c1-600 > runs/jon.txt; python3 -I $T/read_paper.py 1202.6099 --lines 375-390 | cut -c1-600 >> runs/jon.txt) &
(python3 -I $T/read_paper.py 1610.01785 --lines 1318-1345 | cut -c1-700 > runs/duj.txt) &
wait; cat runs/ds_a.txt; echo ----; cat runs/ds_b.txt; echo; grep -i "entropy" runs/ds_unique.txt; echo; cat runs/mil_dw.txt; echo ---; cat runs/jon.txt; echo ---; cat runs/duj.txt | head -40
````

### TOOL RESULT  2026-12-31T11:39:27

````
[1]   Done                    ( python3 -I $T/read_paper.py 0810.0811 --grep "unique" | cut -c1-260 | head -40 > runs/ds_unique.txt; python3 -I $T/read_paper.py 0810.0811 --lines 1826-1850 | cut -c1-700 > runs/ds_a.txt )
[2]   Done                    ( python3 -I $T/read_paper.py 0810.0811 --lines 2225-2275 | cut -c1-700 > runs/ds_b.txt )
[3]   Done                    ( python3 -I $T/read_paper.py math/9201272 --lines 1465-1500 | cut -c1-400 > runs/mil_dw.txt; python3 -I $T/read_paper.py math/9201272 --grep "critical" | cut -c1-200 | head -60 > runs/mil_c.txt )
[4]-  Done                    ( python3 -I $T/read_paper.py 1801.01460 --lines 360-385 | cut -c1-600 > runs/jon.txt; python3 -I $T/read_paper.py 1202.6099 --lines 375-390 | cut -c1-600 >> runs/jon.txt )
[5]+  Done                    ( python3 -I $T/read_paper.py 1610.01785 --lines 1318-1345 | cut -c1-700 > runs/duj.txt )
 1826: 
 1827: Therefore, $\langle d^{-kn}(f^{n})^{*}(\delta_{a}),\varphi\rangle$ converge
 1828: to $c_{\varphi}=\langle\mu,\varphi\rangle$, for $a$ out of $E_{\varphi}$.
 1829: 
 1830: Now, consider $\varphi$ in a countable family $\mathscr{F}$ which
 1831: is dense in the space of smooth functions. If $a$ is not in the union
 1832: $\mathscr{E}^{\prime}$ of the pluripolar sets $E_{\varphi}$, the above convergence
 1833: of $\langle d^{-kn}(f^{n})^{*}(\delta_{a}),\varphi\rangle$ together with
 1834: the density of $\mathscr{F}$ implies that $d^{-kn}(f^{n})^{*}(\delta_{a})$ converge
 1835: to $\mu$. Finally, $\mathscr{E}^{\prime}$ is pluripolar since it is a countable union
 1836: of such sets.
 1837: $\square$
 1838: 
 1839: For the rest of the proof, we follow a geometric method introduced by
 1840: Lyubich [ 98 ] in dimension one and developped in
 1841: higher dimension by Briend-Duval and Dinh-Sibony. We first prove the
 1842: existence of the exceptional set and give
 1843: several characterizations in the following general situation.
 1844: Let $X$ be an analytic set of pure dimension $p$ in $\mathbb{P}^{k}$
 1845: invariant under $f$, i.e. $f(X)=X$. Let
 1846: $g:X\rightarrow X$ denote the restriction of $f$ to $X$.
 1847: The following result can be deduced from Section 3.4
 1848: in [ 47 ] , see also [ 41 , 53 ] .
 1849: 
 1850: ###### Theorem 1.4.3 .
----
 2225: $\#\mathscr{S}+(d^{kn}-\#\mathscr{S})(1-3\sqrt{\nu})\geq\sum{\cal L}(\mathscr{F}^{\prime}_{s})\geq(1-\delta)(1-2\nu)d^{kn}.$
 2226: 
 2227: Therefore, since $\delta$ is small, we have $\#\mathscr{S}\geq(1-\sqrt{\nu})d^{kn}$.
 2228: For any index $s\in\mathscr{S}$ and for $\Delta$ in
 2229: $\mathscr{F}^{\prime}_{s}$, by Lemma 1.4.11 , the corresponding inverse branch on
 2230: $\Delta_{\kappa r}$, which passes through $a_{s}$, has diameter $\leq\epsilon d^{-n/2}$.
 2231: By Theorem 1.4.10 , $f^{n}$ admits an inverse branch
 2232: defined on the ball $B_{r}$ and
 2233: passing through $a_{s}$, with diameter $\leq d^{-n/2}$. This implies the
 2234: result.
 2235: 
 2236: Proof of the claim. Let $\nu_{l}$ denote the mass of $R_{l}\wedge[\Delta_{\kappa^{2}r}]$. Then, $\sum\nu_{l}$ is the mass of $R\wedge[\Delta_{\kappa^{2}r}]$. Recall that this mass is smaller than $\nu$.
 2237: By definition,
 2238: $\nu_{l}d^{kl}$ is the number of points in $f^{l}(Y)\cap\Delta_{\kappa^{2}r}$, counted with multiplicity. We only have to
 2239: consider the case $\nu<1$. So, we have $\nu_{0}=0$ and $\Delta_{\kappa^{2}r}$ does not
 2240: intersect $Y$, the critical values of $f$. It follows that
 2241: $\Delta_{\kappa^{2}r}$ admits $d^{k}$ inverse branches for $f$. By
 2242: definition of $\nu_{1}$, there are at most $\nu_{1}d^{k}$ such inverse
 2243: branches which intersect $Y$, i.e. the images intersect $Y$.
 2244: So, $(1-\nu_{1})d^{k}$ of them do not meet $Y$ and the image of such a
 2245: branch admits $d^{k}$ inverse branches for $f$. We conclude that
 2246: $\Delta_{\kappa^{2}r}$ admits at least $(1-\nu_{1})d^{2k}$ inverse
 2247: branches for $f^{2}$. By induction, we construct for $f^{n}$ at least
 2248: $(1-\nu_{1}-\cdots-\nu_{n-1})d^{
[... 7952 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:39:37

````
command:
mkdir -p /WORK/probe2; cd /WORK/probe2; cat > t1.py <<'E'
import numpy as np, mpmath as mp, cmath, math, sys
K=25/6
def Td(d,z):
    a,b=1,z
    for _ in range(d-1): a,b=b,2*z*b-a
    return b
def P(d,w): c=(d-1)/2; return c/d*((1+w/c)**d-1)
def dP(d,w): c=(d-1)/2; return (1+w/c)**(d-1)
rng=np.random.default_rng(1)
# trap general d : compute K_d numerically, constants, crit orbits with random A sequences
for d in range(3,9):
    c=(d-1)/2
    # K_d = sum_{j>=3} coeffs + rho
    co=[c/d*math.comb(d,j)/c**j for j in range(3,d+1)]
    Kd=sum(co)+1e-3; r=min(1/20,1/(8*Kd)); dl=0.9*3*r/16; rho=2e-4
    e0=.4
    n=200000
    y=rng.uniform(0,r,n); et=rng.uniform(-e0,e0,n); A=1+rng.uniform(-dl,dl,n)
    y[:n//4]=r; et[n//4:n//2]=e0
    lam=1e-3*np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
    w=-y*np.exp(1j*et); q=(A-1)*w+P(d,w)+lam*w**3
    ok=(abs(q)<r)&(abs(np.angle(-q))<e0)
    # crit orbits
    bad=0;mx=0
    for t in range(200):
        l=rho*cmath.exp(2j*math.pi*rng.uniform()); A0=1+rng.uniform(-dl,dl)
        # crit pts of (A0-1)w+P+l w^3
        x=np.poly1d([1/c,1]); poly=(c/d)*(x**d-1)+np.poly1d([l,0,A0-1,0])
        for cr in poly.deriv().r:
            v=poly(cr);k=0
            while not (abs(v)<r and abs(cmath.phase(-v))<e0) and k<2000:
                A1=1+rng.uniform(-dl,dl); v=(A1-1)*v+P(d,v)+l*v**3;k+=1
            bad+=k>=2000; mx=max(mx,k)
    # fixed pts of T: count, second
    print(d,"K",round(Kd,3),"r",round(r,4),"trap ok",ok.all(),"crit bad",bad,"max steps",mx)
    # dmu/dlam at b=1.001
    b=1+dl/2
    x=np.poly1d([1/c,1])
    def mus(l):
        poly=(c/d)*(x**d-1)+np.poly1d([l,0,b-1,0]); f=(poly-np.poly1d([1,0])).r; 
        f=f[np.argsort(abs(f))][2:]; f=f[np.lexsort((f.imag.round(6),f.real.round(6)))]
        return f,np.polyval(poly.deriv(),f)
    h=1e-6; f,m0=mus(0);_,mp1=mus(h);_,mm1=mus(-h)
    dm=(mp1-mm1)/2/h; X=1+f/c; Y=X-1; pred=f**2*(d-1)*Y*((d-3)*Y-2)/(X**2*(1-X**(d-1)))
    print("   mult",m0.round(3),"dmu",dm.round(3),"pred(b=1)",pred.round(3))
E
/TOOLS/python3 -I t1.py
````

### TOOL RESULT  2026-12-31T11:39:37

````
Exit code 1
Traceback (most recent call last):
  File "/WORK/probe2/t1.py", line 1, in <module>
    import numpy as np, mpmath as mp, cmath, math, sys
ModuleNotFoundError: No module named 'mpmath'
````

### TOOL CALL Bash  2026-12-31T11:39:41

````
command:
cd /WORK/probe2; (time timeout 100 python3 -I t1.py) 2>&1 | tail -40
````

### TOOL RESULT  2026-12-31T11:39:41

````
3 K 0.334 r 0.05 trap ok True crit bad 0 max steps 17
   mult [3.987] dmu [-9.] pred(b=1) [-9.051]
4 K 0.52 r 0.05 trap ok True crit bad 0 max steps 17
   mult [4.983-1.408j 4.983+1.408j] dmu [-27.-19.052j -27.+19.052j] pred(b=1) [-27.146-19.155j -27.146+19.155j]
5 K 0.638 r 0.05 trap ok True crit bad 0 max steps 18
   mult [7.396+0.j    5.27 -2.543j 5.27 +2.543j] dmu [-124.23  +0.j     -27.885-43.544j  -27.885+43.544j] pred(b=1) [-124.877 -0.j     -28.028-43.769j  -28.028+43.769j]
6 K 0.722 r 0.05 trap ok True crit bad 0 max steps 18
   mult [8.657-1.784j 8.657+1.784j 5.293-3.376j 5.293+3.376j] dmu [-203.813-89.09j  -203.813+89.09j   -21.187-60.813j  -21.187+60.813j] pred(b=1) [-204.838-89.538j -204.838+89.538j  -21.291-61.115j  -21.291+61.115j]
7 K 0.783 r 0.05 trap ok True crit bad 0 max steps 18
   mult [10.98 +0.j     9.219-3.407j  9.219+3.407j  5.217-3.993j  5.217+3.993j] dmu [-448.077  +0.j    -235.35 -194.023j -235.35 +194.023j  -13.111 -71.987j
  -13.111 +71.987j] pred(b=1) [-450.278  -0.j    -236.503-194.975j -236.503+194.975j  -13.173 -72.335j
  -13.173 +72.335j]
8 K 0.83 r 0.05 trap ok True crit bad 0 max steps 18
   mult [12.391-2.005j 12.391+2.005j  9.4  -4.766j  9.4  +4.766j  5.108-4.46j
  5.108+4.46j ] dmu [-642.484-193.741j -642.484+193.741j -233.924-286.647j -233.924+286.647j
   -5.592 -79.263j   -5.592 +79.263j] pred(b=1) [-645.579-194.676j -645.579+194.676j -235.047-288.025j -235.047+288.025j
   -5.617 -79.639j   -5.617 +79.639j]

real	0m0.804s
user	0m0.716s
sys	0m0.087s
````

### TOOL CALL Bash  2026-12-31T11:39:47

````
command:
cd /WORK/probe2; cat > t2.py <<'E'
# heteroclinic limit and radial homogeneity ingredients, explicit d=3 family, and ray lemma demo for d=4
import mpmath as mp, cmath, math
mp.mp.dps=40
K=mp.mpf(25)/6
Y0=mp.mpc(3,mp.mpf(1)/1000); lam0=(Y0-mp.mpf(1)/1000)/Y0**2-mp.mpf(1)/3
print("lam0",mp.nstr(lam0,8),"|lam0|",mp.nstr(abs(lam0),6))
e=lam0+mp.mpf(1)/3
A=lambda z:1+(1+4*z)/1000
q=lambda z,w:A(z)*w+w*w+e*w**3
b=A(0);a=A(mp.mpf(-9)/10)
print("fix",mp.nstr(q(0,-Y0)+Y0,5),"mult",mp.nstr(b-2*Y0+3*e*Y0**2,12))
def g(z): # inverse branch near -9/10: smallest root of 4x^3-3x=z/K ; x=cos((2pi+acos t)/3)... choose smallest
    t=z/K; th=mp.acos(t); return min(mp.cos((th+2*mp.pi*k)/3) for k in range(3))
N=60000
import sys
mp.mp.dps=30
zs=[mp.mpf(0)]
for i in range(60): zs.append(g(zs[-1]))
z0=mp.mpf(-9)/10
Z=lambda i: zs[i] if i<=60 else z0
C=mp.mpf(1)
for i in range(1,61): C*=Z(i) and A(Z(i))/a
print("C",mp.nstr(C,10))
def psi(x):
    n=0;w=x
    while abs(w)>1e-15: w=q(z0,w); n+=1
    return w/a**n
def fn(n,x):
    w=x
    for i in range(n,0,-1): w=q(Z(i),w)
    return w
x=mp.mpc('0.0004','0.0003')
for n in (500,1500,4000):
    print(n, mp.nstr(fn(n,x)/(C*a**n*psi(x))-1,5))
E
(time timeout 100 python3 -I t2.py) 2>&1 | tail -20
````

### TOOL RESULT  2026-12-31T11:39:47

````
lam0 (-0.00011114811 - 0.00011103702j) |lam0| 0.000157109
fix (3.304e-16 + 1.1013e-19j) mult (3.998 + 0.001j)
C 1.00014131
500 (-0.04352 - 0.039579j)
1500 (-0.0032354 - 0.0031765j)
4000 (-4.8238e-6 - 4.7662e-6j)

real	0m0.810s
user	0m0.794s
sys	0m0.016s
````

## ASSISTANT  2026-12-31T11:40:50

The numerics agree for all d = 3 to 8. Before writing, I'll get the remaining citation texts (unique maximal entropy measure, the survey's question (H), Palis, Inou-Nakane).

### TOOL CALL Bash  2026-12-31T11:40:53

````
command:
cd /WORK; T=/TOOLS
python3 -I $T/read_paper.py 0810.0811 --grep "maximal entropy" | cut -c1-260 | head -14; python3 -I $T/read_paper.py 0810.0811 --grep "Theorem 1.4.1" | cut -c1-200 | head -4
python3 -I $T/read_paper.py 0810.0811 --grep "Theorem 1.8" | cut -c1-200 | head
ls dl; python3 -I $T/read_paper.py 1305.2898 --lines 183-189 | cut -c1-500
python3 -I $T/read_paper.py 2611.06211 --lines 97-103 | cut -c1-700
grep -n "wandering\|13.4\|Fatou and Julia" runs/mil_c.txt | head; python3 -I $T/read_paper.py math/9201272 --grep "Theorem.*[Cc]ritical|attract.*critical point|Siegel.*critical" | cut -c1-220 | head -20
````

### TOOL RESULT  2026-12-31T11:40:54

````
7: The emphasis of this course is on pluripotential methods in complex dynamics in higher dimension. They are based on the compactness properties of plurisubharmonic functions and on the theory of positive closed currents. Applications of these methods are
   59: $\mu$ of maximal entropy. Then, under a natural assumption on the dynamical
  144: maximal entropy, decay of correlations, central limit theorem, large
  180: study on the measure of maximal entropy. Its support is
  182: system. For the maps we consider here, measures of maximal entropy are
  193: Once, the measure of maximal entropy is constructed, we
  202: theorems, etc. are proved for the measure of maximal entropy. It is crucial here that
  203: the Green currents and the measures of maximal entropy are obtained using an
  208: respect to the measure of maximal entropy. For endomorphisms of
  213: measure of maximal entropy satisfy.
  227: Green measure, i.e. equilibrium measure or measure of maximal entropy.
  674: $\mu:=T^{k}$ is the invariant measure of maximal entropy.
  781: the equilibrium measure or the measure of maximal entropy .
 3934: respect to the measure of maximal entropy and the Hausdorff dimension
 1785: ###### Theorem 1.4.1 .
 2067: We continue the proof of Theorem 1.4.1 . We will use the
 2152: ###### Theorem 1.4.10 .
 2200: through $a$ and then to apply Theorem 1.4.10 in order to
  183: idea of holomorphic motion . A fundamental problem here is
  184: that a holomorphic motion of a set $X$ in higher dimension
  185: does not automatically admit an extension to a motion of $\overline{X}$.
  186: In practice, we work with a weaker notion of “branched holomorphic motion”, in which collisions are allowed.
  187: Because of this, we have not been able to prove that weak
  188: stability implies structural $J^{*}$-stability.
  189: 
   97: ### 1.2. Higher-dimensional stability and equilibrium webs
   98: 
   99: For holomorphic families of endomorphisms of
  100: $\mathbb{P}^{k}=\mathbb{P}^{k}(\mathbb{C})$,
  101: the classical one-dimensional proof cannot be directly adapted. The critical set has positive dimension, there is no analogue of the Picard–Montel argument involving finitely many critical orbits, and no general higher-dimensional $\lambda$-lemma is available. More fundamentally, Hurwitz’s theorem no longer prevents two distinct holomorphic graphs with values in $\mathbb{P}^{k}$ from meeting. Thus, even when many points in the Julia sets can be followed holomorphically, the resulting motion may be branched.
  102: 
  103: To overcome these difficulties, Berteloot,
````

### TOOL CALL WebSearch  2026-12-31T11:40:54

````
query:
Berteloot Bianchi "Stability and bifurcations in projective holomorphic dynamics" survey pdf "true holomorphic motion" counter-examples stable families

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T11:40:55

````
query:
Inou Nakane "Saddle connection" implosion fiber Julia sets polynomial skew products C^2 Indiana Univ. Math. J. 68 2019

mode:
standard
````

### TOOL RESULT  2026-12-31T11:40:59

````
Web search results for query: "Berteloot Bianchi "Stability and bifurcations in projective holomorphic dynamics" survey pdf "true holomorphic motion" counter-examples stable families"

Links: [{"title":"univ-lille.fr","url":"https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/fabrizio_bianchi/Papers/warsaw.pdf"},{"title":"imperial.ac.uk","url":"https://www.ma.imperial.ac.uk/~dcheragh/PPAD/slides/Dujardin.pdf"},{"title":"cv eng fabrizio bianchi 22 01","url":"https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/fabrizio_bianchi/cv-eng_fabrizio_bianchi_22-01.pdf"},{"title":"Dynamical stability and Lyapunov exponents for holomorphic endomorphisms of CP(k)","url":"https://arxiv.org/pdf/1403.7603"},{"title":"theses.fr","url":"https://theses.fr/2016TOU30099/abes"},{"title":"Bifurcation currents in holomorphic families of rational maps","url":"https://ar5iv.arxiv.org/html/1207.0789"},{"title":"Bifurcations in the elementary Desboves family","url":"https://ar5iv.labs.arxiv.org/html/1607.01603"},{"title":"F. Berteloot, F. Bianchi, and C. Dupont, Dynamical stability and Lyapunov exponents for holomorphic endomorphisms of P 2","url":"https://hal.archives-ouvertes.fr/hal-01686965v1/html_references"},{"title":"Geometria Complessa e Geometria Differenziale","url":"https://gecogedi.dimai.unifi.it/paper/237/"},{"title":"On the stability of holomorphic families of endomorphisms of ${\\mathbb P}^k$","url":"https://arxiv.org/pdf/2501.07675"}]

The search found the survey itself, but the snippets don't show its treatment of "true holomorphic motion" or counterexamples to stable families.

- **The survey:** Berteloot and Bianchi's paper is in Banach Center Publications, vol. 115 (Warsaw, 2018), pp. 37–71. It surveys the classical theory of stability for rational maps. A PDF is hosted on Fabrizio Bianchi's Université de Lille page (pro.univ-lille.fr, file "warsaw.pdf"). Its sections include a discussion of holomorphic motions, which is where the "true holomorphic motion" material would sit. I could not confirm the counterexample content from the snippets.
- **Background on holomorphic motions:** One source defines the stability locus as the set where the Julia set moves continuously with the parameter, and calls its complement the bifurcation locus (Berteloot's CIME notes, ar5iv 1207.0789). Dujardin's slides on dimension one give the Mañé–Sad–Sullivan/Lyubich decomposition of the parameter space into stable and bifurcation parts (imperial.ac.uk, Dujardin.pdf).
- **Higher-dimensional follow-up:** Berteloot, Bianchi and Dupont (Ann. ENS, 2018) tie stability of equilibrium measures to repelling cycles and to a measurable holomorphic motion of Julia sets, which they call an equilibrium lamination (gecogedi.dimai.unifi.it, paper 237). Dujardin's slides also present non-density of stability in P^k as work in progress.

To check the counterexamples, the next step is to open the warsaw.pdf file and read its holomorphic-motion section directly.


````

### TOOL RESULT  2026-12-31T11:41:00

````
Web search results for query: "Inou Nakane "Saddle connection" implosion fiber Julia sets polynomial skew products C^2 Indiana Univ. Math. J. 68 2019"

Links: [{"title":"Fiber Julia sets of polynomial skew products with super-saddle fixed points","url":"https://www.ams.org/proc/2021-149-06/S0002-9939-2021-15345-8/"},{"title":"Fiber Julia sets of polynomial skew products with super-saddle fixed points","url":"https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_crossref_primary_10_1090_proc_15345"},{"title":"Postcritical sets and saddle basic sets for Axiom A polynomial skew products on 2superscript2{\\mbox{\\bbf C}}^{2}","url":"https://ar5iv.labs.arxiv.org/html/1202.6099"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1807-08.pdf"},{"title":"kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1762-12.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.28577v1"},{"title":"Postcritical sets and saddle basic sets for Axiom A polynomial skew products on C^2","url":"https://arxiv.org/pdf/1202.6099"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/234015568.pdf"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/[id]/content"},{"title":"Axiom A Polynomial skew products of 2superscript2\\mathbb{C}^{2}","url":"https://ar5iv.arxiv.org/html/0704.0942"}]

The search didn't return the 2019 Indiana paper itself, but a 2021 follow-up cites it and confirms the bibliographic details.

- **The paper:** Its reference list gives the full citation as Hiroyuki Inou and Shizuo Nakane, "An implosion arising from saddle connection in 2D complex dynamics," Indiana Univ. Math. J. 68 (2019), no. 1, 35–61 (MR 3922038). Math. J. 68 (2019), no. 1, 35–61.
- **Follow-up work:** Shizuo Nakane's 2021 Proceedings of the AMS paper, "Fiber Julia sets of polynomial skew products with super-saddle fixed points," treats the case where the map is not invertible at a saddle fixed point. Its abstract says the Lavaurs map must vanish identically, so limits of fiber Julia sets have nonempty interior (the map is not invertible at a saddle fixed point. It turns out that the Lavaurs map must be identically zero. As a result, the limits of fiber Julia sets have non-empty interiors.)
- **Context:** A separate abstract describes the general phenomenon: when two saddle fixed points are related, the fiber Julia sets J_z behave discontinuously (If a polynomial skew product on C^2 has a relation between two saddle fixed points, fiber Julia sets J_z behave discontinuously.).

I did not find the 2019 paper's abstract or full text, so I can't confirm its main theorems from these results. The Indiana journal page (DOI 10.1512/iumj.2019.68.7577) would be the place to check.


````

### TOOL CALL Bash  2026-12-31T11:41:06

````
command:
cd /WORK; mkdir -p dl/survey dl/rims dl/palis; UA='Mozilla/5.0 (compatible; generic-research-client)'
curl -sL -m 60 -A "$UA" -o dl/survey/warsaw.pdf https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/fabrizio_bianchi/Papers/warsaw.pdf &
curl -sL -m 60 -A "$UA" -o dl/rims/1807-08.pdf https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1807-08.pdf &
curl -sL -m 60 -A "$UA" -o dl/palis/palis.pdf https://www.numdam.org/item/AST_1978__51__335_0.pdf &
wait; for f in dl/survey/warsaw dl/rims/1807-08 dl/palis/palis; do ls -la $f.pdf; pdftotext $f.pdf $f.txt 2>&1 | head -2; wc $f.txt; done
grep -n -i "counter-example\|true holomorphic motion" dl/survey/warsaw.txt | head; grep -n "(H)" dl/survey/warsaw.txt; 
head -60 dl/rims/1807-08.txt; grep -n "maximal entropy" dl/survey/warsaw.txt | head -8
````

### TOOL CALL Bash  2026-12-31T11:41:06

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 0810.0811 --lines 1785-1812 | cut -c1-500; python3 -I /TOOLS/read_paper.py 0810.0811 --grep "entropy" | cut -c1-240 | sed -n '14,60p'
````

### TOOL RESULT  2026-12-31T11:41:08

````
[1]   Done                    curl -sL -m 60 -A "$UA" -o dl/survey/warsaw.pdf https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/fabrizio_bianchi/Papers/warsaw.pdf
[2]-  Done                    curl -sL -m 60 -A "$UA" -o dl/rims/1807-08.pdf https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1807-08.pdf
[3]+  Done                    curl -sL -m 60 -A "$UA" -o dl/palis/palis.pdf https://www.numdam.org/item/AST_1978__51__335_0.pdf
-rw-rw-r-- 1 user user 708403 Dec 31 11:41 dl/survey/warsaw.pdf
/bin/bash: line 11: pdftotext: command not found
wc: dl/survey/warsaw.txt: No such file or directory
-rw-rw-r-- 1 user user 624296 Dec 31 11:41 dl/rims/1807-08.pdf
/bin/bash: line 11: pdftotext: command not found
wc: dl/rims/1807-08.txt: No such file or directory
-rw-rw-r-- 1 user user 875270 Dec 31 11:41 dl/palis/palis.pdf
/bin/bash: line 11: pdftotext: command not found
wc: dl/palis/palis.txt: No such file or directory
grep: dl/survey/warsaw.txt: No such file or directory
grep: dl/survey/warsaw.txt: No such file or directory
head: cannot open 'dl/rims/1807-08.txt' for reading: No such file or directory
grep: dl/survey/warsaw.txt: No such file or directory
````

### TOOL RESULT  2026-12-31T11:41:08

````
1785: ###### Theorem 1.4.1 .
 1786: 
 1787: Let $f$ be an endomorphism of $\mathbb{P}^{k}$ of algebraic
 1788: degree $d\geq 2$ and $\mu$ its Green measure. Then there is a proper algebraic set
 1789: $\mathscr{E}$ of $\mathbb{P}^{k}$, possibly empty, such that $d^{-kn}(f^{n})^{*}(\delta_{a})$ converge to
 1790: $\mu$ if and only if $a\not\in\mathscr{E}$. Here, $\delta_{a}$ denotes the
 1791: Dirac mass at $a$. Moreover, $\mathscr{E}$ is totally
 1792: invariant: $f^{-1}(\mathscr{E})=f(\mathscr{E})=\mathscr{E}$ and is maximal in the sense that
 1793: if $E$ is a proper algebraic set of $\mathbb{P}^{k}$ such that
 1794: $f^{-n}(E)\subset E$ for some $n\geq 1$, then $E$ is contained in
 1795: $\mathscr{E}$.
 1796: 
 1797: Briend-Duval proved in [ 22 ] the above convergence for $a$ outside
 1798: the orbit of the critical set.
 1799: They announced the property for $a$ out of an algebraic set, but
 1800: there is a problem with
 1801: the counting of multiplicity in their lemma in [ 22 , p.149] .
 1802: 
 1803: We also have the following earlier
 1804: result due to Fornæss-Sibony [ 67 ] .
 1805: 
 1806: ###### Proposition 1.4.2 .
 1807: 
 1808: There is a pluripolar set $\mathscr{E}^{\prime}$ such that if $a$
 1809: is out of $\mathscr{E}^{\prime}$, then $d^{-kn}(f^{n})^{*}(\delta_{a})$ converge to
 1810: $\mu$.
 1811: 
 1812: Sketch of proof. We use here a version of the
  213: measure of maximal entropy satisfy.
  227: Green measure, i.e. equilibrium measure or measure of maximal entropy.
  674: $\mu:=T^{k}$ is the invariant measure of maximal entropy.
  781: the equilibrium measure or the measure of maximal entropy .
 3927: ### 1.7 Entropy, hyperbolicity and dimension
 3930: system. A basic measurement is the entropy which is closely related to
 3931: the volume growth of the images of subvarieties. We will compute the topological entropy and the metric
 3932: entropy of holomorphic endomorphisms of
 3934: respect to the measure of maximal entropy and the Hausdorff dimension
 3951: The topological entropy
 3959: The topological entropy of $g$ on $K$ is
 3963: The topological entropy of $g$ is the entropy on $X$ and is
 3987: where he introduced a method to bound the topological entropy from
 4002: for the lower bound of the entropy.
 4007: degree $d$ on $\mathbb{P}^{k}$. Then the topological entropy $h_{t}(f)$ of $f$ is equal
 4127: We study the entropy of $f$ on some subsets of $\mathbb{P}^{k}$.
 4213: We discuss now the metric entropy, i.e. the entropy of an invariant
 4217: $g$. Let $\xi=\{\xi_{1},\ldots,\xi_{m}\}$ be a measurable partition of $X$. The entropy of $\nu$
 4237: The entropy of $\xi$ is the average of $I_{\xi}$:
 4247: By definition, this is the measure of the entropy of the partition generated by
 4256: The entropy of the measure $\nu$ is defined as
 4263: $h_{\nu}(g)=h_{\nu^{\prime}}(g^{\prime})$. So, entropy is a conjugacy invariant.
 4278: entropy [ 128 ] .
 4305: measure of finite entropy. Then, $h_{\nu}(g,x)=h^{-}_{\nu}(g,x)$ and $h_{\nu}(g,g(x))=h_{\nu}(g,x)$ for $\nu$-almost every $x$. Moreover,
 4306: $\langle\nu,h_{\nu}(g,\cdot)\rangle$ is equal to the entropy $h_{\nu}(g)$
 4313: $h_{t}(g,Y)\geq h_{\nu}(g)$. The comparison with the topological entropy
 4327: smooth compact manifold, there is always a measure $\nu$ of maximal entropy,
 4329: find the measures which maximize entropy. Their supports are in some
 4332: measure is useful in order to estimate the metric entropy.
 4351: We now discuss the metric entropy of holomorphic maps on $\mathbb{P}^{k}$.
 4364: In the following result, the value of the metric entropy was
 4374: measure of maximal entropy $k\log d$.
 4385: $d^{k}$. It follows from Theorem 1.7.9 that its entropy
 4389: of entropy $k\log d$. We are looking for a contradiction. Since
 4390: entropy is an affine function on $\nu$, we can
 4392: analytic sets of $\mathbb{P}^{k}$ since otherwise its entropy is at most equal
 4630: for any invariant measure $\nu$ of entropy strictly larger th
[... 894 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T11:41:13

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 0810.0811 --lines 4364-4376 | cut -c1-300; which gs mutool pdftoppm qpdf; for py in python3 other-env/bin/python3; do $py -I -c "
try:
  import pypdf;print('pypdf')
except Exception as e: print(e)
try:
  import fitz;print('fitz')
except Exception as e: print(e)"; done
````

### TOOL RESULT  2026-12-31T11:41:13

````
4364: In the following result, the value of the metric entropy was
 4365: obtained in [ 22 , 117 ]
 4366: and the uniqueness was obtained by Briend-Duval
 4367: in [ 22 ] . The case of dimension 1 is due to
 4368: Freire-Lopès-Mañé [ 74 ] and Lyubich
 4369: [ 98 ] .
 4370: 
 4371: ###### Theorem 1.7.11 .
 4372: 
 4373: Let $f$ be an endomorphism of algebraic degree $d\geq 2$ of $\mathbb{P}^{k}$. Then the equilibrium measure $\mu$ of $f$ is the unique invariant
 4374: measure of maximal entropy $k\log d$.
 4375: 
 4376: ###### Proof.
/usr/bin/gs
No module named 'pypdf'
No module named 'fitz'
No module named 'pypdf'
No module named 'fitz'
Shell cwd was reset to /WORK
````

### TOOL CALL Read  2026-12-31T11:41:13

````
file_path:
/WORK/dl/survey/warsaw.pdf

pages:
29-32
````

### TOOL RESULT  2026-12-31T11:41:13

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

### TOOL CALL Read  2026-12-31T11:41:14

````
file_path:
/WORK/dl/rims/1807-08.pdf

pages:
1-4
````

### TOOL RESULT  2026-12-31T11:41:14

````
pdftoppm is not installed. Install poppler-utils (e.g. `brew install poppler` or `apt-get install poppler-utils`) to enable PDF page rendering.
````

### TOOL CALL Bash  2026-12-31T11:41:17

````
command:
cd /WORK/dl; for f in survey/warsaw rims/1807-08 palis/palis; do (timeout 100 gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=$f.txt $f.pdf >/dev/null 2>&1; wc $f.txt) & done; wait
grep -n -i "counter-example\|true holomorphic\|(H)\|(D)" survey/warsaw.txt | cut -c1-250| head; grep -n -i "stab\|saddle conn\|Lavaurs\|Theorem" rims/1807-08.txt | cut -c1-220 | head -40; wc -w palis/palis.txt
````

### TOOL RESULT  2026-12-31T11:41:19

````
243  2036 48428 rims/1807-08.txt
  415  3295 39195 palis/palis.txt
  2006  15913 182018 survey/warsaw.txt
[1]   Done                    ( timeout 100 gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=$f.txt $f.pdf > /dev/null 2>&1; wc $f.txt )
[2]-  Done                    ( timeout 100 gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=$f.txt $f.pdf > /dev/null 2>&1; wc $f.txt )
[3]+  Done                    ( timeout 100 gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=$f.txt $f.pdf > /dev/null 2>&1; wc $f.txt )
grep: survey/warsaw.txt: binary file matches
40:                                        Theorem 1. (DeMarco-Hruska [DHl]) $\Lambda=A_{pt}(C_{J_{p}})\subset A_{cc}(C_{J_{p}})\subset A(C_{J_{p}})=$
42:                                        Theorem 2. (Nakane [N]) $A_{cc}(C_{J_{p}})=A_{pt}(C_{J_{p}})\Leftrightarrow\forall C\in C(C_{J_{p}}),$ $0\leq\exists i\leq$
44:                                        Theorem 3. (Nakane [N]) For each $i\geq 0,$
48:                                                  We state a stability result on the equalities $A_{cc}(C_{J_{p}})=A_{pt}(C_{J_{p}})$                                                                                    
50:                                       Theorem 4. (Nakane [N]) Both equalities $A_{cc}(C_{J_{p}})=A_{pt}(C_{J_{p}})$ and $A(C_{J_{p}})=$
52:                                                  The proofof Theorem 4 is an application of the holomorphic motions of hy-
54:                                       In Section 2, we prepare the notion of holomorphic motions and stability re-
66:                                      move holomorphically, it is easy to show Theorem 4. It is true for ¯ber Julia
71:                                                                                                                                  Theorem                                                                                
77:                                                                                                                                  Theorem 6. ([DHl]) If the maps $f_{a}(z, w)=(p_{a}(z), q_{a}(z, w))$ are Axiom $A$
78:                                                                                                                                  polynomial skew products in Theorem 5, $\Phi_{a}$ is also a skew product $\Phi_{a}(z, w
91:                                                                                                                                 Theorem 7. ([Jl]) Let $\{f_{a};a\in\mathbb{D}\}$ be a holomorphic family of polynomial
100:                                                                                                                                Theorem 8. ([DH2]) Ifthe maps $f_{a}$ are polynomial skew $product_{\mathcal{S}}$ in The
115:                               by angle doubling map. By Theorem 7, $\hat{\Lambda}(f_{a})$ is also a solenoid for small $|a|.$
121:                               example, Devaney [D], Section 2.5. By Theorem 7, there exists a continuous
123:                               a neighborhood of $\Lambda_{0}$ , so is $f_{a}$, hence $\hat{\Lambda}_{a}\cong\Lambda_{a}$ for small $a$.                                         Again, by Theorem
131:                              Example 3. (Mihailescu & Urba\’{n}ski [MU], Theorem 4.1)
134:                              $\Lambda_{0}=S^{1}\cross\{\alpha_{a}\}$ ,  Theorem 7 assures that $f_{\epsilon}$ has a saddle set $\Lambda_{\epsilon}$.                                          They showed
185:                                                                                    By Theorem 7, $\hat{\Lambda}_{a,b}$ is also a solenoid for small $|b|$ , hence, so is $\Lambda_{a,b}$ for small
240:                     [MU] E. Mihailescu & M. Urba\’{n}ski: Estimates for the stable dimension for
3295 palis/palis.txt
````

### TOOL CALL Bash  2026-12-31T11:41:22

````
command:
cd /WORK; grep -a -n -i "counter\|true holo\|(H)" dl/survey/warsaw.txt | tr -s ' ' | cut -c1-250| head; grep -a -n -i "theorem\|saddle-conn\|log" dl/palis/palis.txt | tr -s ' ' | cut -c1-260 | head -30
````

### TOOL RESULT  2026-12-31T11:41:22

````
1905: (H) When does a true holomorphic motion of Julia sets exist? Do counter-examples
3: Adifferentiableinvariantoftopologicalconjugacies
18: A Differentiable Invariant of Topological Conjugacies 
22: when we consider topological conjugacies of a certain class of 
56: phisms of M are topologically conjugate if there is a homeomor­
60: are topologically conjugate if their flows and are 
64: vector fields are topologically equivalent if there is a homeo­
67: for vector fields is defined in terms of topological equivalence: 
68: X is stable if any C close vector field is topologically 
71: TOPOLOGICAL CONJUGACIES AND MODULI OF STABILITY 
76: family of topologically distinct systems and every system in the 
129: Theorem ­ X and X are conjugate in neighborhoods of Y and 
143: TOPOLOGICAL CONJUGACIES AND MODULI OF STABILITY 
165: log d/ak and so ^±/^± "PA since t^ ­> ». Similarly 
226: An obvious consequence of this theorem is that any two 
229: are always topologically equivalent near Y and y' , even if 
242: The theorem will be generalized to higher dimensions in 
245: TOPOLOGICAL CONJUGACIES AND MODULI OF STABILITY 
263: Theorem ­ If f and f are conjugate in neighborhoods of Y 
265: and y' then log p/log [± = log p /log \l' . 
294: ­ log p/log n as i 4 oo, The constant k is given by Df (y) 
308: is bounded above. Since m^/n^ ­ log p/log JJ, we conclude 
310: that log p /log [l ^ log p/log ii. Reversing the argument, we 
312: get log p/log [1 £ log p /log li . Thus log p/log n = log p'/log^, 
317: phisms above on two­manifolds; i.e., if log p/log [l = log p'/logjJ
320: Using the conjugacy invariant of the previous theorem 
327: TOPOLOGICAL CONJUGACIES AND MODULI OF STABILITY 
333: Theorem ­ There are open sets of C°° diffeomorphisms of S with 
368: inductively. The previous theorem implies that each such pair 
385: TOPOLOGICAL CONJUGACIES AND MODULI OF STABILITY 
387: [ l] C. Camacho, N. Kuiper and J. Palis, La topologie du feuille­
````

### TOOL CALL WebFetch  2026-12-31T11:41:23

````
url:
https://www.iumj.org/article/7577/

prompt:
Give title, authors and abstract of Inou-Nakane "An implosion arising from saddle connection in 2D complex dynamics".
````

### TOOL CALL WebSearch  2026-12-31T11:41:23

````
query:
"An implosion arising from saddle connection in 2D complex dynamics" Inou Nakane abstract

mode:
standard
````

### TOOL RESULT  2026-12-31T11:41:30

````
Web search results for query: ""An implosion arising from saddle connection in 2D complex dynamics" Inou Nakane abstract"

Links: [{"title":"Theory of implosion in complex dynamics in dimensions one and higher and its applications","url":"https://kaken.nii.ac.jp/grant/KAKENHI-PROJECT-16K05213"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.28577v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2603.28577v1"},{"title":"Fiber Julia sets of polynomial skew products with super-saddle fixed points","url":"https://www.ams.org/proc/2021-149-06/S0002-9939-2021-15345-8/"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/[id]/content"},{"title":"ojm62 04 609","url":"https://ir.library.osaka-u.ac.jp/repo/ouka/all/102980/ojm62_04_609.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.27686"},{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10471579"},{"title":"repository.kulib.kyoto-u.ac.jp","url":"https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/[id]/content"},{"title":"Geometric methods in holomorphic dynamics","url":"https://arxiv.org/pdf/2109.04185"}]

I couldn't retrieve the abstract of the 2019 paper itself, but the search turned up the citation and related descriptions of its content.

**Citation:** Hiroyuki Inou and Shizuo Nakane, "An implosion arising from saddle connection in 2D complex dynamics," *Indiana Univ. Math. J.* 68 (2019), no. 1, 35–61, DOI 10.1512/iumj.2019.68.7577. A 2021 AMS paper by Nakane lists it as a reference, and its own abstract describes the setting: If a polynomial skew product on $\mathbb {C}^2$ has a relation between two saddle fixed points, fiber Julia sets $J_z$ behave discontinuously. That paper also notes that when the map is linearizable at these saddle points, the behaviors were described in terms of Lavaurs maps in [Indiana Univ. Math. J. 68 (2019), pp. 35–61].

**Content of the 2019 work:** A research grant summary by Nakane describes the study of a skew product map in dimension two with an orbit linking two saddle fixed points, and notes that the same kind of implosion appears there as in the one-dimensional parabolic case. The summary also reports that numerical experiments first showed the fiber Julia set jumping discontinuously when a heteroclinic orbit connects two saddle points, and that the authors then proved this discontinuity by showing that iterates converge to a Lavaurs-type map.

Searching again could locate the official abstract on the Indiana journal's site or on MathSciNet, which would give the authors' own wording.


````

### TOOL RESULT  2026-12-31T11:41:53

````
No data for 30s. The site or this network isn't answering.
````

### TOOL CALL Bash  2026-12-31T11:41:57

````
command:
cd /WORK; sed -n '1870,1912p' dl/survey/warsaw.txt | tr -s ' ' | cut -c1-220; T=/TOOLS; for i in 2603.28577 2603.27686; do python3 -I $T/read_paper.py $i | cut -c1-1500 | head -14; done; python3 -I $T/read_paper.py 2603.28577 --grep "conjuga" | cut -c1-200 | head
````

### TOOL CALL WebFetch  2026-12-31T11:41:57

````
url:
https://www.ams.org/proc/2021-149-06/S0002-9939-2021-15345-8/

prompt:
Give the abstract verbatim.
````

### TOOL RESULT  2026-12-31T11:41:58

````
This is coherent with a conjecture in [Duj16], which states that Lattès maps should be
 k
 contained in the closure of the interior of the bifurcation locus of Hd(P ). A step towards
 the settling of this conjecture in dimension 2 has been recently proved by Biebler.
 Theorem10.8(Biebler). For every Lattès map L of degree d on P2 there exists an integer
 n
 n =n(L) such that for every n ≥ n the iterate L belongs to the closure of the interior
 0 0
 of the bifurcation locus of the family H n(P2).
 d
 10.2. Open questions.
 (A) Is it possible to give an elementary proof of the following fact? If for a family
 f there are no Misiurewicz parameters in some open subset Ω of the parameter
 space M then there exists a holomorphic map γ : Ω → Pk whose graph avoids the
 postcritical set ∪p≥0fp(C ). Note that γ ∈ J is not necessary in the proof of Thm
 f
 9.4.
 (B) Is Theorem 5.3 true for any holomorphic family (it is proved for dimension k = 2
 or when k ≥ 2 and the parameter space M is an open subset of H (Pk)) ? The
 d
 diﬃculty here is with resonances phenomena in the proof of implication (3) ⇒ (1).
 k k
 (C) Is it possible to ﬁnd natural holomorphic families f : M × P → M × P (with
 k ≥ 2) for which the bifurcation locus is not empty but has empty interior?
 (D) Are stability and Hausdorﬀ continuity of Julia sets equivalent for skew-products
 families?
 (E) Is it possible to better understand bifurcations within skew-products families (see
 for instance [AB18])?
 c c c
 (F) Whatdotheexteriorpowersdd L∧dd L∧···∧dd Ldetectforholomorphicfamilies
 k k
 f : M ×P →M×P withk≥2?
 (G) Is it possible to establish equidistribution results similar to those discussed in sub-
 section 4.1 for higher dimensional holomorphic families (this is related to the ap-
 proximation formula for the sum of Lyapunov exponents proved in [BDM08])?
 (H) When does a true holomorphic motion of Julia sets exist? Do counter-examples
 exist for stable families?
 (I) What can be said about the set of elements of H (Pk) which belong to some one-
 d
 dimensional holomorphic family on which the bifurcation locus has empty interior?
 Acknowledgements. The ﬁrst author would like to thank the organizers of the semester
 and, in particular, Feliks Przytycki for the invitation to give this course. Both authors
 would like to thank IMPAN for the excellent work conditions and the warm hospitality.
cache file: /PAPERS/2603.28577.txt (2338 lines)
# Parabolic implosion in dimension 2

arXiv:2603.28577 (fetched 2026-12-31)

## Abstract

In this paper, we extend the theory of parabolic implosion in complex dimension 2 to the case of holomorphic maps tangent to the identity at order 2. We investigate the bifurcation phenomena that occur when a fully parabolic fixed point is perturbed. Under the assumption of a non-degenerate characteristic direction with a formal invariant curve and director $\alpha$ satisfying $\re\alpha> 2$, we establish the existence of Lavaurs maps as limits of iterates $f_{\epsilon_n}^n$ for specific sequences of the perturbation parameter $\epsilon_n$. Finally, we apply these results to prove the discontinuity of the Julia sets $J_1$ and $J_2$ for holomorphic endomorphisms of $\mathbb{P}^2$, generalizing classical one-dimensional results to this higher-dimensional setting.

Full text source: arxiv html

section headings:
   11: # Parabolic implosion in dimension 2
   35: ###### Abstract.
cache file: /PAPERS/2603.27686.txt (2329 lines)
# Non-autonomous parabolic implosion

arXiv:2603.27686 (fetched 2026-12-31)

## Abstract

We study parabolic implosion in a general non-autonomous setting. Let $f(w)=w+w^2+O(w^3)$ be a holomorphic germ tangent to the identity. We consider the iteration of non-autonomous perturbations of the form \[ w_{j+1}=f(w_j)+\varepsilon_{j,n}^2. \] We show that, when the $\varepsilon_{j,n}^2$'s satisfy a Lavaurs-type condition, the element $w_n$ can be described by 
[... 1529 more characters cut ...]
````

### TOOL RESULT  2026-12-31T11:41:59

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL Write  2026-12-31T11:44:56

````
file_path:
/WORK/out/proof.md

content:
# A weakly stable family of endomorphisms of P^k without local conjugacy on the small Julia set

Notation. $J(F)$ is the support of the measure of maximal entropy of $F$. "Conjugate on the small Julia sets" means: there is a homeomorphism
$H$ from $J(F)$ onto $J(F')$ with $H\circ F=F'\circ H$ at every point of $J(F)$. Nothing else is assumed about $H$. It need not be close to the
identity, need not depend on the parameter in any way, and need not respect the skew product structure. "Weakly stable" is the definition of
the question.

## 1. Statements

Let $T_d$ be the Chebyshev polynomial, $T_d(\cos\theta)=\cos d\theta$. Put $\kappa=25/6$ and $p=\kappa T_d$.
Let $c=(d-1)/2$ and

$$P_d(w)=\frac{c}{d}\Big(\big(1+\tfrac{w}{c}\big)^d-1\Big)=w+w^2+O(w^3).$$

Let $A(z)=\alpha+\beta z$ be a real affine function. For $\lambda\in\mathbb C$ put

$$q_{z,\lambda}(w)=A(z)w+(P_d(w)-w)+\lambda w^3 ,\qquad F_\lambda(z,w,u_1,\dots,u_{k-2})=(p(z),\,q_{z,\lambda}(w),\,p(u_1),\dots,p(u_{k-2})).$$

**Theorem 1.** Let $k\ge 2$ and $d\ge 3$. There are real numbers $\alpha,\beta$ and a disc $M$ around $0$ such that $(F_\lambda)_{\lambda\in M}$ is a
holomorphic family of degree $d$ endomorphisms of $\mathbb P^k$ with these two properties.

1. The family is weakly stable. The neighbourhood $N=M$ serves all repelling cycles in $J(F_{\lambda_0})$ and all $\lambda_0\in M$.
2. There is a set $B\subset M$ of Lebesgue measure zero such that for every $\lambda_0\in M\setminus B$ the set of $\lambda\in M$ for which $F_\lambda|J(F_\lambda)$
   is conjugate to $F_{\lambda_0}|J(F_{\lambda_0})$ has measure zero. In particular no neighbourhood of $\lambda_0$ has the property asked for.

**Theorem 2 (explicit example).** Let $k=2$, $d=3$, $A(z)=1+(1+4z)/1000$ and $M=\{|\lambda|<1/1000\}$, that is

$$F_\lambda(z,w)=\Big(\tfrac{25}{6}(4z^3-3z),\ \ \big(1+\tfrac{1+4z}{1000}\big)w+w^2+\big(\tfrac13+\lambda\big)w^3\Big).$$

This family is weakly stable on $M$. Put $Y_0=3+i/1000$ and $\lambda_0=(Y_0-\tfrac1{1000})/Y_0^2-\tfrac13$. Then $\lambda_0\in M$, and every $\lambda\in M$ for which
$F_\lambda$ is conjugate to $F_{\lambda_0}$ on the small Julia sets satisfies $|\mu(\lambda)|=|\mu(\lambda_0)|$, where

$$\mu(\lambda)=\frac{499}{500}\cdot 1+Y(\lambda),\qquad Y(\lambda)=\frac{1+\sqrt{1-\tfrac{4}{1000}(\tfrac13+\lambda)}}{2(\tfrac13+\lambda)}\qquad\text{(principal root).}$$

The function $\mu$ is holomorphic and not constant on $M$, and $\mu(\lambda_0)=\frac{1999}{500}+\frac{i}{1000}$. So $\lambda_0$ has no neighbourhood as in the question.

So the answer to the question is no. The same holds for the maps of Theorem 2 multiplied by copies of $p$ on $\mathbb P^k$, $k\ge3$.

**Corollary.** In both theorems the sets $J(F_\lambda)$ do not move under an equivariant holomorphic motion (not even under a continuous
equivariant motion by homeomorphisms) over any neighbourhood of $\lambda_0$, since such a motion would give conjugacies.

Idea of the proof. Over the fixed point $z_0$ of $p$ the point $w=0$ attracts, with multiplier $a<1$. Over the next fixed point $z_1$ it repels, with
multiplier $b>1$. The line $w=0$ is invariant, so it is a saddle connection that persists for all $\lambda$, and it lies in the small Julia set. The
numbers $a,b$ do not depend on $\lambda$, so the classical modulus $\log a/\log b$ of Palis is constant here. But if $\log a/\log b$ is irrational, then
the connection carries all real scales $s>0$ from the fibre over $z_1$ into the fibre over $z_0$. This forces every conjugacy to be homogeneous under
multiplication by positive reals in the linearising coordinate at $(z_1,0)$ (Lemma 8). Homogeneity at a second repelling fixed point of the fibre
over $z_1$ then forces equality of the moduli of the multipliers there, and these depend on $\lambda$.

## 2. The base map

**Lemma 1.** (a) The map $p$ has exactly $d$ fixed points $z_0<z_1<\dots<z_{d-1}$ in $\mathbb C$. They lie in $(-1,1)$.
(b) $J_p$ is a Cantor set in $[-1,1]$, it equals the set of points with bounded orbit, and $|p'|\ge d\sqrt{\kappa^2-1}>12$ at each $z\in[-1,1]$ with $|p(z)|\le1$. All
periodic points of $p$ are repelling and lie in $J_p$.
(c) There is a $C^1$ map $g:[-1,1]\to[-1,1]$ with $p\circ g=\mathrm{id}$, $g(z_0)=z_0$, $g(J_p)\subset J_p$ and $|g'|<1/12$. If $\zeta'_n\in J_p$ ($n\ge0$), $p(\zeta'_{n+1})=\zeta'_n$ and
$\zeta'_n\to z_0$, then $\zeta'_{n+1}=g(\zeta'_n)$ for all large $n$. So $\zeta'_n\to z_0$ geometrically.

*Proof.* $[-1,1]$ is the union of $d$ intervals (laps) on each of which $T_d$ is strictly monotone from $\pm1$ to $\mp1$. Since $|z/\kappa|<1$ on $[-1,1]$, the equation
$T_d(z)=z/\kappa$ has a solution in the interior of each lap. It has at most $d$ solutions. This gives (a), with one fixed point in each lap.
For $x$ real, $|x|>1$, we have $|T_d(x)|\ge|x|$, so $|p(x)|\ge\kappa|x|$ and $x$ escapes. The critical values of $p$ are $\pm\kappa$ (critical points of $T_d$ have $T_d=\pm1$). So
all critical points escape, and $J_p$ is a Cantor set equal to the set of bounded orbits (classical theorem of Fatou and Julia).
All $d$ roots of $T_d(z)=t$ lie in $[-1,1]$ for $t\in[-1,1]$. So all backward orbits of $z_0$ stay in $[-1,1]$. They are dense in $J_p$. So $J_p\subset[-1,1]$.
For $z=\cos\theta$ we have $T_d'(z)=d\sin d\theta/\sin\theta$ (with the limit value, of modulus $d^2$, at $\pm1$), so $|T_d'(z)|\ge d|\sin d\theta|=d\sqrt{1-T_d(z)^2}\ge d\sqrt{1-\kappa^{-2}}$ when $|p(z)|\le1$. Multiply by
$\kappa$. Since $\sqrt{\kappa^2-1}>4.04$ and $d\ge3$ the bound exceeds $12$. Periodic points have bounded orbits, so they are in $J_p$, and they are repelling.
For (c) let $I_0$ be the lap that contains $z_0$, and let $g$ be the inverse of $p:I_0\cap p^{-1}([-1,1])\to[-1,1]$. $J_p$ is completely invariant. Since $z_0$ is interior
to $I_0$, $\zeta'_{n+1}\in I_0$ for large $n$, and then $\zeta'_{n+1}=g(\zeta'_n)$. $\square$

We put $\zeta_n=g^n(z_1)$ for $n\ge0$. So $\zeta_0=z_1$, $p(\zeta_{n+1})=\zeta_n$, $\zeta_n\in J_p$ and $\zeta_n\to z_0$ geometrically.

## 3. The standing hypotheses

Let $D=\{-ye^{i\eta}:0<y<r,\ |\eta|<\eta_0\}$ with $\eta_0=2/5$ and some $r\in(0,1/20]$. This is an open convex sector with vertex $0$ around the negative real axis. $\bar D$ is its closure.
For $\delta>0$ let $I=[1-\delta,1+\delta]$. For real $s\in I$ write $q_{[s],\lambda}(w)=sw+(P_d(w)-w)+\lambda w^3$. So $q_{z,\lambda}=q_{[A(z)],\lambda}$.

* **(H1)** $A(z)\in I$ for $z\in[-1,1]$, $\beta>0$, $a:=A(z_0)<1<b:=A(z_1)$, and $\log a/\log b$ is irrational.
* **(H2)** For all $s\in I$, $\lambda\in M$: $q_{[s],\lambda}(\bar D\setminus\{0\})\subset D$, and $\sup\{|q_{[s],\lambda}(w)|:w\in D, s\in I\}<r$ for each $\lambda$.
* **(H3)** There is $N$ such that for every $\lambda\in M$, all $s_0,\dots,s_N\in I$ and each critical point $\omega$ of $q_{[s_0],\lambda}$ the point
  $q_{[s_N],\lambda}\circ\dots\circ q_{[s_0],\lambda}(\omega)$ lies in $D$.
* **(H4)** $M$ is a disc, and the leading coefficient of $q_{[s],\lambda}$ is bounded away from $0$ on $M$. The multiplier functions $\mu_1,\dots,\mu_{d-2}$ defined in Lemma 5 are not constant on $M$.

Since $\beta>0$, (H1) gives $A(z_j)\ge b>1$ for $j\ge1$, and these numbers are distinct.

**Lemma 2 (trap).** Let $K$ satisfy $|P_d(w)-w-w^2+\lambda w^3|\le K|w|^3$ for $|w|\le1$, $\lambda\in M$. If $r\le\min(1/20,1/(8K))$ and $\delta<3r/16$, then (H2) holds.

*Proof.* Let $w=-ye^{i\eta}$ with $0<y\le r$, $|\eta|\le\eta_0$. Then $q_{[s],\lambda}(w)=w\,X$ with $X=s-ye^{i\eta}+\epsilon$ and $|\epsilon|\le Ky^2\le y/8$. Note $\delta<1/100$.
*Modulus.* If $y\le r/2$ then $|X|\le1+\delta+y+y/8<1.1$, so $|wX|<0.55\,r$. If $y\ge r/2$ then
$|s-ye^{i\eta}|\le (s-y\cos\eta)+y|\sin\eta|\le1+\delta-y(\cos\eta_0-\sin\eta_0)\le1+\delta-y/2$, since $\cos\frac25-\sin\frac25>0.53$. So $|X|\le1+\delta-3y/8\le1+\delta-3r/16<1$, and $|wX|\le r(1+\delta-3r/16)<r$.
This bound and $0.55r$ do not depend on $w$ or $s$, which gives the statement on the supremum.
*Argument.* $\mathrm{Re}X\ge1-\delta-\frac98y>\frac12$. So $X\neq0$ and $\omega:=\arg X\in(-\pi/2,\pi/2)$ satisfies $|\omega|\le|\mathrm{Im}X|/\mathrm{Re}X\le2\cdot\frac98y\le3r\le0.15$.
The image is $-y'e^{i(\eta+\omega)}$ with $y'=y|X|>0$. If $|\eta|\le\eta_0/2=0.2$, then $|\eta+\omega|\le0.35<\eta_0$. If $\eta\in[\eta_0/2,\eta_0]$, then
$\mathrm{Im}X\le-y\sin(0.2)+Ky^2\le y(-0.198+0.125)<0$. So $\omega<0$, and $0.2-0.15\le\eta+\omega<\eta_0$. The case $\eta\in[-\eta_0,-\eta_0/2]$ is symmetric. $\square$

It is essential here that $s$ is real. The parameter $\lambda$ may be complex because it only enters at third order.

**Lemma 3 (the hypotheses hold).** (i) For every $d\ge3$ there are $\alpha,\beta,r,\delta$ and a disc $M$ around $0$ such that (H1) to (H4) hold.
(ii) They hold for the data of Theorem 2, with $r=1/20$, $\delta=1/200$, $N=25$.

*Proof of (i).* Fix $K$ for $|\lambda|\le1/1000$ and then $r$ as in Lemma 2. For $s=1$, $\lambda=0$ the map is $P=P_d$. Its only critical point is $-c$, and $P(-c)=-c/d\in(-c,0)$.
On $(-c,0)$ we have $P'>0$, $P<0$, and $P(w)>w$ by Bernoulli's inequality $(1+x)^d>1+dx$ ($-1<x<0$). So the orbit of $-c$ increases to a fixed point of $P$ in $(-c,0]$, that is to $0$. So $P^{N+1}(-c)\in D$
for some $N$. The critical points of $q_{[s],\lambda}$ depend continuously on $(s,\lambda)$ and tend to $-c$ as $(s,\lambda)\to(1,0)$. $D$ is open. So (H3) holds if $\delta$ and the
radius of $M$ are small enough. Take also $\delta<3r/16$. Then (H2) holds. The leading coefficient is $1/3+\lambda$ for $d=3$ and $c^{1-d}/d$ for $d\ge4$.

(H4). First let $s=1$. The fixed points of $P$ are given by $w=c(x-1)$ with $x^d-dx+d-1=0$. The root $x=1$ is double. A further multiple root would satisfy $x^{d-1}=1$ and then
$0=x-dx+d-1=(d-1)(1-x)$, so $x=1$. So there are $d-2$ simple roots $x\ne1$. Consider one of them. Then $x\neq0$ and $P'(w)=x^{d-1}\neq1$. For small $\lambda$ it continues to
a fixed point $w(\lambda)$ of $P+\lambda w^3$ with $w'(0)=w^3/(1-P'(w))$. The derivative of the multiplier $m(\lambda)=P'(w(\lambda))+3\lambda w(\lambda)^2$ at $0$ is
$$m'(0)=3w^2+\frac{P''(w)w^3}{1-P'(w)}=\frac{w^2}{1-x^{d-1}}\Big(3(1-x^{d-1})+(d-1)x^{d-2}(x-1)\Big),$$
because $P''(w)=(d-1)x^{d-2}/c$ and $w=c(x-1)$. Multiply the bracket by $x^2$ and insert $x^d=dx-d+1$. With $y=x-1$ this gives
$$3x^2-3x(dx-d+1)+(d-1)(x-1)(dx-d+1)=(d-1)\,y\,\big((d-3)y-2\big).$$
It vanishes only for $y=0$, or for $d>3$ and $y=2/(d-3)$. In the second case $x>1$ is real, and then $x^d>1+d(x-1)$ by Bernoulli, so $x$ is not a root. So $m'(0)\neq0$ at each of the $d-2$
fixed points. These fixed points are simple, so they, and the numbers $m'(0)$, depend continuously on $s$ near $s=1$. So for $|b-1|$ small enough the $d-2$ fixed points of $q_{[b],0}$ near them
have multipliers with nonzero derivative at $\lambda=0$. The other two fixed points of $q_{[b],0}$ are near $0$. One is $0$, the other one is in $D$ (Lemma 5 below shows that $D$ contains a fixed point if $b>1$, and it uses only (H1) to (H3)).
So the $d-2$ functions are the $\mu_j$ of Lemma 5, near $\lambda=0$. We require $\delta$ so small that this holds for $b\in(1,1+\delta]$. Finally choose $a<1<b$ close to $1$ with $\log a/\log b$ irrational, and let $A$ be the affine function with $A(z_0)=a$, $A(z_1)=b$.
Then $\beta>0$, and $A$ maps $[-1,1]$ into $I$ if $a,b$ are close enough to $1$, since $z_0,z_1$ are fixed numbers. This gives (H1).

*Proof of (ii).* Here $z_0=-9/10$, $z_1=0$, $z_2=9/10$. Indeed $\frac{25}6(4z^3-3z)=z$ reads $z(100z^2-81)=0$. On $[-1,1]$ $|A-1|\le5/1000=\delta$. $a=4987/5000$, $b=1001/1000$. If $a^m=b^n$ with integers $m,n$ not both zero, then
the $7$-adic valuations give $0=n$, because $1001=7\cdot11\cdot13$, and $7$ divides none of $4987$, $5000$, $1000$. Then $a^m=1$ and $m=0$. This is (H1).
$|P_3(w)-w-w^2+\lambda w^3|=|\frac13+\lambda||w|^3\le K|w|^3$ with $K=0.335$, $1/(8K)>1/20$ and $\delta=0.005<3r/16=0.009375$. So (H2) holds by Lemma 2.

(H3). Write $e=\frac13+\lambda$. The critical points are $\omega=(-1\pm\sqrt{1-3es})/(3e)$. We have $|1-3es|\le|1-s|+3|\lambda|s\le0.005+0.003015=0.008015$, so the root has modulus at most $0.0896$. With $|3e|\ge0.997$,
$|\omega+1|\le|1-\frac1{3e}|+0.0896/0.997\le0.0031+0.0899=0.093$. Since $P_3(-1+t)=-\frac13+\frac{t^3}3$, $|q_{[s],\lambda}(\omega)+\frac13|\le\frac{0.093^3}{3}+0.005\cdot1.093+0.001\cdot1.093^3\le0.0071$.
Then use the discs $B_n$ with real centre $c_n$ and radius $\rho_n$, $c_0=-1/3$, $\rho_0=0.0071$. If $w\in B_n$, then $|P_3'|=|1+\cdot|^2\le(1+c_n+\rho_n)^2$ on $B_n$ (here $1+c_n>0$). So $q_{[s],\lambda}(w)$ is in the disc with centre $P_3(c_n)$ and radius
$$\rho_{n+1}=(1+c_n+\rho_n)^2\rho_n+0.005(|c_n|+\rho_n)+0.001(|c_n|+\rho_n)^3$$
for all $s\in I$, $\lambda\in M$. A disc with centre $c<0$ and radius $\rho$ lies in $D$ if $|c|+\rho<r$ and $\rho/|c|<\sin\eta_0$. The program `verify.py` runs this recursion in exact rational arithmetic with outward rounding and finds that
one of the first $25$ discs lies in $D$. By (H2) all later images stay in $D$. This gives (H3) with $N=25$.

(H4). $|e|\ge\frac13-\frac1{1000}$. The fixed points of $q_{[b],\lambda}$ are $0$ and the roots of $ew^2+w+(b-1)=0$. With $w=-Y$ this is $eY^2=Y-(b-1)$, and the multiplier is $b-2Y+3eY^2=3-2b+Y$. The number $3-2b$ is $499/500$. The root in $D$ is the small one (Lemma 5),
so $\mu_1=\mu=3-2b+Y$ with the large root $Y$ of Theorem 2. If $Y$ were constant on $M$, then $e=(Y-(b-1))/Y^2$ would be constant, which is false. $\square$

**From here on (H1) to (H4) are assumed.** We also use that some $R>1$ satisfies $|q_{[s],\lambda}(w)|\ge2|w|$ for $|w|\ge R$, $s\in I$, for $\lambda$ in a given compact part of $M$ (by the bound on the leading coefficient, as $d\ge3$).

$F_\lambda$ is a holomorphic endomorphism of $\mathbb P^k$ of degree $d$, and $F_\lambda$ depends holomorphically on $\lambda$: the parts of degree $d$ of the components are $\kappa2^{d-1}z^d$, $\ell w^d$, $\kappa2^{d-1}u_i^d$ with $\ell\ne0$ the leading coefficient above
($A(z)w$ has degree $2<d$). They have no common zero except $0$. So $F_\lambda=[\,\cdot:\cdot:t^d]$ is well defined on $\mathbb P^k$, and $\mathbb C^k=\{t\ne0\}$ is completely invariant.

## 4. The fibres

Let $\zeta\in J_p$. Then $p^n(\zeta)\in J_p\subset[-1,1]$. Put $Q^n_{\zeta}=q_{p^{n-1}(\zeta)}\circ\dots\circ q_\zeta$ (the index $\lambda$ is omitted). $K_\zeta$ is the set of $w$ with bounded orbit $(Q^n_\zeta(w))_n$, and $J_\zeta=\partial K_\zeta$.
Then $K_\zeta\subset\{|w|\le R\}$ and $q_\zeta^{-1}(K_{p(\zeta)})=K_\zeta$. Since $q_\zeta$ is open and continuous, $q_\zeta^{-1}(J_{p(\zeta)})=J_\zeta$.
By (H2), $D\subset\mathrm{int}K_\zeta$. So $J_\zeta\cap D=\emptyset$.

**Lemma 4.** (a) $K_\zeta$ and $J_\zeta$ are connected and have more than one point, and $J_\zeta$ has empty interior.
(b) No point of $J_\zeta$ is mapped to a critical point: if $w\in J_\zeta$ then $(Q^n_\zeta)'(w)\ne0$ for all $n$.
(c) Let $p^n(\zeta)=\zeta$, $n\ge1$, and $Q=Q_\zeta^n$. There is a point $w_*\in D\cup\{0\}$ with $Q(w_*)=w_*$ such that $Q^m\to w_*$ on $D$, and the forward orbit under $Q$ of every critical point of $Q$ converges to $w_*$. If $w_*\in D$, then $|Q'(w_*)|<1$.
Every periodic point of $Q$ different from $w_*$ is repelling.

*Proof.* (a) Let $V=\{|w|>R\}\cup\{\infty\}$. The sets $V_n=(Q^n_\zeta)^{-1}(\{|w|>R\})\cup\{\infty\}$ increase with union $\hat{\mathbb C}\setminus K_\zeta$. By (H2), (H3) all critical points of $Q_\zeta^n$ have bounded orbits, bounded by $R$ (an orbit that leaves $\{|w|\le R\}$ is unbounded).
So $Q_\zeta^n:V_n\to V$ is branched only over $\infty$. $V_n$ is connected as every component contains $\infty$. By the Riemann-Hurwitz formula $V_n$ is a disc. So the increasing union is simply connected. It is a domain in $\hat{\mathbb C}$ whose complement $K_\zeta$ and
whose boundary are then connected. This boundary is $\partial K_\zeta=J_\zeta$. $K_\zeta\supset D$, so $J_\zeta$ is not a single point. $J_\zeta$ is the boundary of a closed set, so it has empty interior.
(b) If $Q^j_\zeta(w)$ is a critical point of $q_{p^j(\zeta)}$, then by (H3) the orbit of $w$ enters $D$. But $J$ is mapped to $J$ and does not meet $D$.
(c) $D$ is a bounded convex domain, $Q(D)\subset D$, and $Q(D)\neq D$ by the statement on the supremum in (H2). So $Q|D$ is not an automorphism, and by the Denjoy-Wolff theorem (transported by a Riemann map, which extends to a homeomorphism of the closures) $Q^m\to w_*\in\bar D$ on $D$. By continuity $Q(w_*)=w_*$. Since $Q(\bar D\setminus\{0\})\subset D$, $w_*\in D\cup\{0\}$.
If $w_*\in D$, the Schwarz-Pick lemma gives $|Q'(w_*)|<1$. If $\omega$ is a critical point of $Q$, then its orbit under the maps $q$ passes a critical point of some $q_{p^j(\zeta)}$, enters $D$ by (H3), and stays there by (H2). So $Q^m(\omega)\in D$ for some $m$, and $Q^m(\omega)\to w_*$.
Let $x$ be a periodic point of $Q$ that is not repelling. We use the classical facts for polynomials: an attracting or parabolic cycle attracts a critical orbit, and a Cremer point and each boundary point of a Siegel disc are accumulated by the forward orbits of critical points. In the attracting and parabolic case $x=w_*$.
If there were a Siegel disc, then its boundary, an infinite set, would lie in the closure of the critical orbits. This closure is countable (the orbits and $w_*$), and the boundary of a bounded domain is not countable. So this is impossible. A Cremer point $x$ lies in $J(Q)$ and in the closure of the critical orbits. It is not a point of a
critical orbit, because by (b) $J_\zeta$ contains no such point. So $x=w_*$, and $w_*\notin D$, so $x=0$. But $Q'(0)=\prod A(p^i(\zeta))>0$ is real, so $0$ is not a Cremer point. $\square$

Note that $J(Q)=J_\zeta$ for periodic $\zeta$, where $J(Q)$ is the usual Julia set, because $K_\zeta$ is the filled Julia set of $Q$.

**Lemma 5 (the fixed fibres).** Let $j\ge1$. The fixed points of $q_{z_j}$ are: $0$, which is repelling with multiplier $A(z_j)$, one attracting point $w_*\in D$, and further points, all repelling. Every point of $\mathrm{int}K_{z_j}$ is mapped into $D$ by some iterate of $q_{z_j}$.
The fixed points of $q_{z_0}$ are $0$, which is attracting with multiplier $a$, and further points, all repelling. For $j=1$ the further points are $d-2$ simple fixed points $w_1(\lambda),\dots,w_{d-2}(\lambda)$, which are holomorphic functions on $M$. Their multipliers are denoted $\mu_1(\lambda),\dots,\mu_{d-2}(\lambda)$.

*Proof.* Let $j\ge1$. Since $A(z_j)>1$, the orbit of a point of $D$ under $q_{z_j}$ does not converge to the repelling point $0$ unless it hits $0$, and $0\notin D$. So in Lemma 4(c) $w_*\in D$, and it is attracting. All other periodic points are repelling and all critical orbits converge to $w_*$. So $q_{z_j}$ is a hyperbolic
polynomial, and the interior of $K_{z_j}$ is the basin of $w_*\in D$. For $j=0$ the point $0$ is attracting and it attracts all critical orbits near it, so $w_*=0$: an attracting cycle attracts a critical orbit, and all critical orbits converge to $w_*$. For $j=1$ there are $d$ fixed points with multiplicity.
$0$ and $w_*$ and the repelling ones are simple. So there are $d-2$ others. They are never equal to each other or to $0,w_*$. By the implicit function theorem and since they stay in $|w|\le R$ they form an unbranched covering of the disc $M$, so they are given by $d-2$ holomorphic functions. $\square$

## 5. The small Julia set

Let $X=J_p^{\,k-1}$ with points $\xi=(\zeta,u)$, $\zeta\in J_p$, $u\in J_p^{k-2}$, and let $\hat p=(p,\dots,p)$ on $X$. We write points of $X\times\mathbb C$ as $(\xi;w)$ and $F(\xi;w)=(\hat p(\xi);q_\zeta(w))$. $X$ is compact and totally disconnected.

**Lemma 6.** $J(F_\lambda)$ is the closure of $\bigcup_{\xi=(\zeta,u)\in X}\{\xi\}\times J_\zeta$. Moreover:
(a) $J(F_\lambda)\subset X\times\{|w|\le R\}$, and $J(F_\lambda)$ does not meet $X\times D$.
(b) $X\times\{0\}\subset J(F_\lambda)$.
(c) For $j\ge1$ the part of $J(F_\lambda)$ over $(z_j,u)$ is $J_{z_j}$.

*Proof.* For $k=2$ the first statement is a theorem of Jonsson on polynomial skew products (Math. Ann. 314, 1999). We include a proof for the present maps. Let $k=2$ and $\Lambda=\overline{\bigcup_{\zeta\in J_p}\{\zeta\}\times J_\zeta}$. Let $\mu$ be the measure of maximal entropy.
We use the equidistribution theorem (Fornaess-Sibony, Briend-Duval, Dinh-Sibony): there is a proper algebraic set $E\subset\mathbb P^2$ such that $d^{-2n}(F^n)^*\delta_x\to\mu$ for every $x\notin E$.
$F$ is finite and open, and $F^{-1}(\bigcup\{\zeta\}\times J_\zeta)=\bigcup\{\zeta\}\times J_\zeta$. So $F^{-1}(\Lambda)=\Lambda$. If $\Lambda\subset E$, then a nonzero polynomial $\Phi(z,w)$ vanishes on $\Lambda$. For each of the infinitely many $\zeta\in J_p$ the set $J_\zeta$ is infinite by Lemma 4(a), so $\Phi(\zeta,\cdot)=0$. Then all coefficients of $\Phi$ as a polynomial in $w$ vanish on $J_p$, so $\Phi=0$, a contradiction.
So there is $x\in\Lambda\setminus E$. All its preimages are in the closed set $\Lambda$. So $J(F)=\mathrm{supp}\mu\subset\Lambda$.
Conversely $J(F)$ is closed, not empty, and completely invariant, as $F^*\mu=d^2\mu$. Its projection to $J_p$ is closed and contains with $\zeta$ all $p$-preimages of $\zeta$. So it is $J_p$. Let $\zeta$ be periodic with return map $Q$. The part of $J(F)$ over $\zeta$ is not empty, closed, contained in $K_\zeta$, and contains with a point all its $Q$-preimages.
The backward orbit of a nonexceptional point of a polynomial accumulates at every point of its Julia set. $Q$ has no exceptional point in $K_\zeta$: such a point $e$ would satisfy $Q^{-1}(e)=\{e\}$ (the finite exceptional set of a polynomial has at most one finite point), so it would be a critical fixed point of $Q$, equal to $w_*$ by Lemma 4(c), with $w_*\in D$ because $Q'(0)\neq0$. Then $J(F)$ would contain a point $(\zeta,w_*)$ of $J_p\times D$. But $\Lambda$ does not meet
the relatively open set $J_p\times D$, since no $J_{\zeta'}$ meets $D$. So the part of $J(F)$ over $\zeta$ contains $J_\zeta$ for periodic $\zeta$. By complete invariance the same is true for all $\zeta$ that are mapped to a periodic point. To get $\Lambda\subset J(F)$ for all $\zeta$ use that $\zeta\mapsto J_\zeta$ is lower semicontinuous (Jonsson, same paper) and that periodic points are dense in $J_p$.
(Below we use only (a), (b), (c) and the inclusion $J_\zeta\subset J(F)$ for $\zeta$ mapped to a periodic point. So the last remark is not needed for the theorems.)

For $k>2$, $F$ is the product of the map $F^{(2)}$ for $k=2$ and $k-2$ copies of $p$. The product of the measures of maximal entropy is invariant with entropy $2\log d+(k-2)\log d=k\log d$. This is the maximal value on $\mathbb P^k$, attained by one measure only (Briend-Duval). So $J(F)=J(F^{(2)})\times J_p^{k-2}$, up to the order of the coordinates.

(a) Orbits in $K_\zeta$ are bounded by $R$, and the set $\{(\zeta,w):w\in K_\zeta\}$ is closed, so it contains $\Lambda$. The second part was shown above.
(b) $0\in J_{z_1}$ because $0$ is a repelling fixed point of $q_{z_1}$. $q_\zeta(0)=0$, so $0\in J_\zeta$ whenever $p^n(\zeta)=z_1$. Such $\zeta$ are dense in $J_p$, and $J(F)$ is closed.
(c) Let $((z_j,u);w)\in J(F)$. Then $w\in K_{z_j}$. If $w\in\mathrm{int}K_{z_j}$, then by Lemma 5 some $F^m$ maps the point into $X\times D$, against (a). So $w\in J_{z_j}$. The converse was shown. $\square$

**Proposition 1 (weak stability).** Let $\lambda_0\in M$. All repelling cycles of $F_{\lambda_0}$ in $J(F_{\lambda_0})$ can be followed holomorphically over all of $M$. They stay repelling and stay in $J(F_\lambda)$.

*Proof.* Let $(\zeta,u;w)$ be a periodic point of exact period $n$ in $J(F_{\lambda_0})\subset X\times\mathbb C$. The derivative of $F^n$ is triangular with eigenvalues $(p^n)'(\zeta)$, $(p^n)'(u_i)$, $Q'(w)$ with $Q=Q^n_{\zeta,\lambda_0}$. So the cycle is repelling if and only if $|Q'(w)|>1$. The base points $\zeta,u$ do not depend on $\lambda$.
Let $Z=\{(\lambda,w)\in M\times\mathbb C: Q^n_{\zeta,\lambda}(w)=w,\ |(Q^n_{\zeta,\lambda})'(w)|>1\}$. We show that $Z\to M$ is a finite unbranched covering. It is a local homeomorphism by the implicit function theorem. Let $(\lambda_i,w_i)\in Z$ with $\lambda_i\to\lambda_\infty\in M$. The $w_i$ are bounded by some $R$. Pass to a limit $w_\infty$. We need $(\lambda_\infty,w_\infty)\in Z$. If not, then $w_\infty$ is a fixed point of
$Q_\infty=Q^n_{\zeta,\lambda_\infty}$ with multiplier of modulus exactly $1$. By Lemma 4(c) it is $w_*$, and it is not in $D$. So $w_\infty=0$. The multiplier of $0$ is the positive number $\Pi=\prod_{i<n}A(p^i(\zeta))$, independent of $\lambda$. So $\Pi=1$. Then $w_i\ne0$, as $|(Q^n_{\zeta,\lambda_i})'(w_i)|>1$. But
$Q^n_{\zeta,\lambda}(w)-w=(\Pi-1)w+Cw^2+O(w^3)$, uniformly for $\lambda$ near $\lambda_\infty$, with $C=\sum_{i<n}\big(\prod_{l>i}A_l\big)\big(\prod_{l<i}A_l\big)^2>0$, $A_l=A(p^l(\zeta))$, because each $q$ has the form $A_lw+w^2+O(w^3)$. With $\Pi=1$ there is a neighbourhood of $0$, the same for all $\lambda$ near $\lambda_\infty$, that contains no fixed point except $0$. This contradicts $w_i\to0$, $w_i\neq0$.
So $Z\to M$ is proper and a local homeomorphism, that is a finite covering. $M$ is simply connected. So through $(\lambda_0,w)$ there is a unique holomorphic section $w(\lambda)$ over $M$, and $x(\lambda)=(\zeta,u;w(\lambda))$ is a repelling fixed point of $F_\lambda^n$. The points $F^i_\lambda(x(\lambda))$, $i<n$, follow the cycle. They remain distinct for all $\lambda$: if $F_\lambda^i(x(\lambda))=x(\lambda)$ for one $\lambda$ and some $0<i<n$, then $p^i(\zeta)=\zeta$ and both
$w(\lambda)$ and $Q^i_{\zeta,\lambda}(w(\lambda))$ are sections of $Z$ which agree at one $\lambda$, so they agree everywhere, against the exact period $n$ at $\lambda_0$. ($u$ and $\zeta$ are fixed by $\hat p^i$ or not, independent of $\lambda$.)
A repelling periodic point of $Q$ lies in $J(Q)=J_\zeta$. So $x(\lambda)\in J(F_\lambda)$ by Lemma 6 and its proof (periodic $\zeta$). $\square$

This proves part 1 of Theorem 1 and the weak stability in Theorem 2.

## 6. Linearisation and the passage along the saddle connection

All statements in this section are for a fixed $\lambda\in M$.

**At $z_0$.** Let $\mathcal B$ be the basin of $0$ for $q_{z_0}$. For $w\in\mathcal B$ let $\psi(w)=\lim a^{-n}q_{z_0}^n(w)$. This is the Koenigs function: holomorphic on $\mathcal B$, $\psi(q_{z_0}(w))=a\psi(w)$, $\psi(0)=0$, $\psi'(0)=1$, and $\psi(w)=0$ only if $q_{z_0}^n(w)=0$ for some $n$ ($\psi$ is injective near $0$).

**At $z_j$, $j\ge1$.** Let $b_j=A(z_j)>1$. So $b_1=b$. There is an entire function $\ell_j$ with $q_{z_j}(\ell_j(t))=\ell_j(b_jt)$, $\ell_j(0)=0$, $\ell_j'(0)=1$ (Poincaré function). Let $E_j=\ell_j^{-1}(J_{z_j})$. $E_j$ is closed, $b_jE_j=E_j$, $0\in E_j$.
$\ell_j(E_j)=J_{z_j}$, since the backward orbit of each point of $J_{z_j}$ accumulates at $0\in J_{z_j}$ (it is not exceptional, as in Lemma 6). If $t\in E_j$ then $\ell_j'(t)\ne0$: $\ell_j(t)=q_{z_j}^n(\ell_j(b_j^{-n}t))$, $\ell_j$ is injective near $0$, and Lemma 4(b) applies to the point $\ell_j(b_j^{-n}t)\in J_{z_j}$.

**Lemma 7 (passage).** Let $\zeta'_n\in J_p$, $\zeta'_0=z_j$ with $j\ge1$, $p(\zeta'_{n+1})=\zeta'_n$, $\zeta'_n\to z_0$. Let $f_n=Q^n_{\zeta'_n}=q_{\zeta'_1}\circ\dots\circ q_{\zeta'_n}$, a map from the fibre over $\zeta'_n$ to the fibre over $z_j$. Let $\Pi_n=\prod_{i=1}^nA(\zeta'_i)$. Then $\Pi_n/a^n\to C'$ for some $C'\in(0,\infty)$, which depends only on $A$ and the sequence $(\zeta'_n)$, not on $\lambda$, and
$f_n/\Pi_n\to\psi$ uniformly on compact subsets of $\mathcal B$.

*Proof.* $|A(\zeta'_i)/a-1|\le(\beta/a)|\zeta'_i-z_0|$ is summable by Lemma 1(c), and all factors are positive. This gives $C'$.
Write $q_\zeta(w)=A(\zeta)w(1+\epsilon_\zeta(w))$ with $|\epsilon_\zeta(w)|\le K_1|w|$ for $|w|\le1$, $\zeta\in[-1,1]$. Choose $n_1$, $r_1>0$ and $\theta<1$ such that $|q_{\zeta'_i}(w)|\le\theta|w|$ for $i\ge n_1$, $|w|\le r_1$, and the same for $q_{z_0}$. Let $|w|\le r_1$, $n>n_1$. Let $w^{(n)}_0=w$ and $w^{(n)}_{m+1}=q_{\zeta'_{n-m}}(w^{(n)}_m)$. Then $|w^{(n)}_m|\le\theta^m|w|$ for $m\le n-n_1$. For the last at most $n_1$ steps
$|w_m^{(n)}|\le K_2\theta^{m}$ with a constant $K_2$ if $n$ is large, since $|q_\zeta(w)|\le (1+\delta)(1+K_1)|w|$ for $|w|\le 1$ and the number of these steps is bounded. So
$$\frac{f_n(w)}{\Pi_n}=w\prod_{m=0}^{n-1}\big(1+\epsilon_{\zeta'_{n-m}}(w^{(n)}_m)\big),\qquad |\epsilon_{\zeta'_{n-m}}(w_m^{(n)})|\le K_3\theta^m .$$
For fixed $m$ and $n\to\infty$, $\zeta'_{n-m}\to z_0$ and $w_m^{(n)}\to q_{z_0}^m(w)$ uniformly. By dominated convergence for products the limit is $w\prod_{m\ge0}(1+\epsilon_{z_0}(q^m_{z_0}(w)))=\psi(w)$, uniformly for $|w|\le r_1$. For a compact set $L\subset\mathcal B$ choose $m$ with $q_{z_0}^m(L)\subset\{|w|<r_1/2\}$. The first $m$ maps, $h_n=q_{\zeta'_{n-m+1}}\circ\dots\circ q_{\zeta'_n}$, converge uniformly on $L$
to $q_{z_0}^m$. So $f_n/\Pi_n=(f_{n-m}\circ h_n/\Pi_{n-m})\cdot(\Pi_{n-m}/\Pi_n)\to\psi\circ q_{z_0}^m\cdot a^{-m}=\psi$ on $L$. $\square$

For the sequence $\zeta_n=g^n(z_1)$ write $C$ for the constant $C'$.

**Lemma 8 (points of the small Julia set over $z_0$).** Let $E=E_1$, $\ell=\ell_1$. There is $\tau>0$ such that the following holds. Let $s>0$, let integers $n_i,m_i\to\infty$ satisfy $a^{n_i}b^{m_i}\to s$, and let $t\in E$ with $0<|t|<\tau s$. Put $v_i=\ell(b^{-m_i}t)\in J_{z_1}$. Then there are $x_i\in J_{\zeta_{n_i}}$ with $f_{n_i}(x_i)=v_i$ and $x_i\to x$, where $x\in\mathcal B$ is the point near $0$ with
$\psi(x)=t/(Cs)$. For each $u\in J_p^{k-2}$ the point $((z_0,u);x)$ lies in $J(F_\lambda)$, and $q_{z_0}^n(x)\neq0$ for all $n$. Such sequences $n_i,m_i$ exist for every $s>0$.

*Proof.* The numbers $n\log a+m\log b$ with integers $n,m\geq m_0$ are dense in $\mathbb R$ for every $m_0$, since $\log a<0<\log b$ and the ratio is irrational. This gives the sequences. Let $\psi$ be injective on a disc $\{|w|<r_2\}$ with closure in $\mathcal B$, and let $\tau$ be such that the image contains $\{|y|\le2\tau/C\}$. $v_i/\Pi_{n_i}=\ell(b^{-m_i}t)/\Pi_{n_i}\to t/(Cs)$, since $\ell'(0)=1$ and
$\Pi_{n_i}b^{m_i}\to Cs$. By Lemma 7 and Hurwitz' theorem the equation $f_{n_i}(x_i)/\Pi_{n_i}=v_i/\Pi_{n_i}$ has for large $i$ a solution $x_i$ near $x$, and $x_i\to x$. $J_{\zeta_{n}}=f_{n}^{-1}(J_{z_1})$, so $x_i\in J_{\zeta_{n_i}}$. $\zeta_{n_i}$ is mapped to the fixed point $z_1$. So $((\zeta_{n_i},u'_i);x_i)\in J(F)$ for all $u'_i\in J_p^{k-2}$ (Lemma 6 and its proof), and the limit is in $J(F)$. $\psi(x)\ne0$ gives the last claim. $\square$

(The finitely many small $i$ for which $x_i$ is not defined are dropped.)

## 7. What a conjugacy must do

Let $\lambda_0,\lambda\in M$ and let $H:J(F_{\lambda_0})\to J(F_\lambda)$ be a conjugacy. Objects for $\lambda$ carry a prime: $F'=F_\lambda$, $q'$, $\psi'$, $\ell'_j$, $E'_j$, $J'_\zeta$ (derivatives are not meant in this section). The numbers $a$, $b_j$ and the base map are the same for both.

**Lemma 9.** There is a homeomorphism $\eta:X\to X$ with $\eta\hat p=\hat p\eta$ and $H(\xi;0)=(\eta(\xi);0)$. For each fixed point $u$ of $p^{\times(k-2)}$, $\eta(z_0,u)=(z_0,u')$ and $\eta(z_1,u)=(z_j,u'')$ with some $j\ge1$ and fixed points $u',u''$.
If $\zeta$ is mapped to $z_1$ by an iterate of $p$, then $H(\{(\zeta,u)\}\times J_\zeta)$ lies in the fibre over $\eta(\zeta,u)$ for every $u$. $H$ maps $\{(z_1,u)\}\times J_{z_1}$ onto $\{(z_j,u'')\}\times J'_{z_j}$.

*Proof.* Let $\Sigma$ be the set of points $((z_0,u);0)$ with $u$ fixed. They are in $J(F)$ by Lemma 6(b).
*Claim: $\Sigma$ is the set of fixed points $x$ of $F$ in $J(F)$ for which there is $y\in J(F)$ with $F^n(y)\to x$ and $F^n(y)\ne x$ for all $n$.* If $x\in\Sigma$, take $y=((z_0,u);x_0)$ with a point $x_0$ from Lemma 8 (there is $t\in E$, $t\neq0$, since $J_{z_1}$ is connected with more than one point). If $x$ is a fixed point in $J(F)$ outside $\Sigma$, then it lies over some $(z_j,u)$ with $u$ fixed. Its $w$-coordinate is a repelling fixed point of
$q_{z_j}$ by Lemma 5 (for $j\ge1$ the attracting one is in $D$ and so not in $J(F)$, for $j=0$ the point $0$ is excluded). So $x$ is a repelling fixed point of $F$. For a repelling fixed point $F^n(y)\to x$ implies $F^n(y)=x$ for large $n$. This proves the claim.
The description in the claim is topological. So $H(\Sigma)=\Sigma$ (the same set for $\lambda_0$ and $\lambda$).
*Unstable sets.* For $\sigma=((z_0,u);0)\in\Sigma$ let $W(\sigma)$ be the set of $y\in J(F)$ that have a backward orbit $y=y_0,y_1,\dots$ in $J(F)$, $F(y_{n+1})=y_n$, with $y_n\to\sigma$. We claim $W(\sigma)=X\times\{0\}$. For $\xi\in X$ there is a backward orbit of $\xi$ under $\hat p$ that converges to $(z_0,u)$: small neighbourhoods of a point in $J_p$ are mapped onto $J_p$ by an iterate of $p$, so $\xi$ has a preimage $\hat p^{-m}$ close to the repelling
fixed point $(z_0,u)$, and then use the local inverse branch at $(z_0,u)$. With $w=0$ this is a backward orbit in $J(F)$ by Lemma 6(b). Conversely let $y_n=(\xi_n;w_n)\to\sigma$. Near $\sigma$, $|q_\zeta(w)|\le\theta|w|$ with $\theta<1$. So $|w_{n+1}|\ge\theta^{-1}|w_n|$ for large $n$. As $w_n\to0$, $w_n=0$ for large $n$. Then $w_0=0$.
$W$ is defined topologically. So $H(X\times\{0\})=H(W(\sigma))=W(H(\sigma))=X\times\{0\}$. This defines the homeomorphism $\eta$, and it commutes with $\hat p$. $H(\Sigma)=\Sigma$ gives $\eta(z_0,u)=(z_0,u')$. $(z_1,u)$ is fixed by $\hat p$ and $((z_1,u);0)\notin\Sigma$. So its image is a fixed point outside $\Sigma$ and has the form $((z_j,u'');0)$, $j\geq1$.
*Fibres.* Let $p^n(\zeta)=z_1$. $\{(\zeta,u)\}\times J_\zeta$ is a connected subset of $J(F)$ that contains $((\zeta,u);0)$. Its image is connected, contains $(\eta(\zeta,u);0)$, and projects to a connected subset of the totally disconnected set $X$, that is to $\eta(\zeta,u)$. For $\zeta=z_1$ the image lies in the part of $J(F')$ over $(z_j,u'')$, which is $J'_{z_j}$ by Lemma 6(c). The set $\{(z_j,u'')\}\times J'_{z_j}$ is connected and contains
$H((z_1,u);0)$. So the same argument for $H^{-1}$ shows that $H^{-1}$ maps it into the fibre over $(z_1,u)$, where the part of $J(F)$ is $J_{z_1}$. $\square$

Fix a fixed point $u$ (nothing to choose if $k=2$), and let $H_0:J_{z_1}\to J'_{z_j}$ be the homeomorphism given by $H$ on the fibre over $(z_1,u)$. Then $H_0(0)=0$ and $H_0\circ q_{z_1}=q'_{z_j}\circ H_0$.

*The lift.* There is a unique homeomorphism $\hat H:E\to E'_j$ with $\ell'_j\circ\hat H=H_0\circ\ell$ near $0$ and $\hat H(bt)=b_j\hat H(t)$. Near $0$ put $\hat H=(\ell'_j)^{-1}\circ H_0\circ\ell$ with the local inverse at $0$. For small $t$ the conjugacy gives $\hat H(bt)=b_j\hat H(t)$. Extend by $\hat H(t)=b_j^m\hat H(b^{-m}t)$, $m$ large. The value does not depend on $m$. The inverse is built in the same way. The identity
$\ell'_j\circ\hat H=H_0\circ\ell$ holds on all of $E$, since $\ell'_j(b_j^m\hat H(b^{-m}t))=(q'_{z_j})^m(H_0(\ell(b^{-m}t)))=H_0(\ell(t))$.

**Lemma 10 (radial homogeneity).** $j=1$, and $\hat H(\rho t)=\rho\hat H(t)$ whenever $\rho>0$ and both $t$ and $\rho t$ are in $E$.

*Proof.* Let $s>0$, $t\in E$, $0<|t|<\tau s$, and let $n_i,m_i,v_i,x_i,x$ be as in Lemma 8. Put $\xi_n=(\zeta_n,u)$. Then $\hat p(\xi_{n+1})=\xi_n$ and $\xi_n\to(z_0,u)$. Write $\eta(\xi_n)=(\zeta'_n,u'_n)$. Then $\zeta'_0=z_j$, $p(\zeta'_{n+1})=\zeta'_n$ and $\zeta'_n\to z_0$ by Lemma 9. So Lemma 7 applies to $(\zeta'_n)$ and $F'$. Let $C'$, $\Pi'_n$, $f'_n$ be its data. They depend on $\eta$, but not on $s$ and $t$.
By Lemma 9 $H(\xi_{n_i};x_i)=(\eta(\xi_{n_i});x'_i)$. As $i\to\infty$ this tends to $H((z_0,u);x)$. So $H((z_0,u);x)=((z_0,u');x')$ with $x'_i\to x'$. The orbit of $((z_0,u);x)$ tends to $((z_0,u);0)$ and never hits it. So the orbit of $((z_0,u');x')$ tends to $((z_0,u');0)$ and never hits it. So $x'$ is in the basin $\mathcal B'$ and $\psi'(x')\neq0$. Note that $x'$ depends only on $x$, that is only on the number $t/(Cs)$.
Apply $F'^{\,n_i}$ to $(\eta(\xi_{n_i});x'_i)$. We get $H(F^{n_i}(\xi_{n_i};x_i))=H((z_1,u);v_i)$. So $f'_{n_i}(x'_i)=H_0(v_i)$. By Lemma 7, uniformly near $x'$, $f'_{n_i}(x'_i)=\Pi'_{n_i}(\psi'(x')+o(1))=a^{n_i}(C'\psi'(x')+o(1))$.
On the other hand $H_0(v_i)=H_0(\ell(b^{-m_i}t))=\ell'_j(\hat H(b^{-m_i}t))=\ell'_j(b_j^{-m_i}\hat H(t))=b_j^{-m_i}(\hat H(t)+o(1))$. So
$$a^{n_i}b_j^{m_i}\to\frac{\hat H(t)}{C'\psi'(x')}\in\mathbb C\setminus\{0\}.$$
Since $a^{n_i}b^{m_i}\to s\in(0,\infty)$, $(b_j/b)^{m_i}$ converges to a number different from $0$ and $\infty$. As $m_i\to\infty$, $b_j=b$. The numbers $A(z_j)$ are distinct, so $j=1$. Moreover
$$\hat H(t)=C'\,s\,\psi'(x'),\qquad x'\ \text{depending only on}\ t/(Cs).$$
Let now $t,\rho t\in E$, $\rho>0$, $t\ne0$. Choose $s$ so large that $|t|<\tau s$. Then also $|\rho t|<\tau\rho s$. Use the formula for $(t,s)$ and for $(\rho t,\rho s)$. In both cases the quotient is $t/(Cs)$, so $x'$ is the same. So $\hat H(\rho t)=C'\rho s\psi'(x')=\rho\hat H(t)$. The case $t=0$ is trivial. $\square$

## 8. Rays meet the Julia set near a repelling point

**Lemma 11.** Let $G$ be holomorphic near $y\in\mathbb C$, $G(y)=y$, $G'(y)=\mu$, $|\mu|>1$, and let $\arg\mu/(2\pi)$ be irrational. Let $J\subset\mathbb C$ be compact, connected, with empty interior and more than one point, $y\in J$, and suppose that for all $x$ near $y$: $x\in J$ if and only if $G(x)\in J$. Let $\sigma:[0,\epsilon)\to\mathbb C$ be a $C^1$ curve with $\sigma(0)=y$ and $\sigma'(0)\neq0$. Then there are $\epsilon_n\downarrow0$, $\epsilon_n>0$, with $\sigma(\epsilon_n)\in J$.

*Proof.* Let $\chi$ be the linearising coordinate at $y$: $\chi(G(x))=\mu\chi(x)$, $\chi(y)=0$, univalent on a neighbourhood $V$ of $y$. After scaling, $\chi(V)$ contains $\{|x|\le|\mu|\}$, the invariance of $J$ holds on $\chi^{-1}(\{|x|\le1\})$, and $J\not\subset\chi^{-1}(\{|x|\le1\})$. Let $L=\chi(J\cap V)\cap\{|x|\le1\}$. $L$ is closed, and for $|x|\le1/|\mu|$: $x\in L$ if and only if $\mu x\in L$.
Suppose that $\sigma(\epsilon)\notin J$ for all small $\epsilon>0$. The curve $\chi\circ\sigma$ has a tangent direction $\phi_0$ at $0$ and is near $0$ a radial graph $\rho\mapsto\rho e^{i\phi(\rho)}$, $0<\rho\leq\rho_0$, $\phi$ continuous, $\phi(\rho)\to\phi_0$ as $\rho\to0$ (its modulus is strictly increasing near $0$ as $\sigma$ is $C^1$ with nonzero derivative). It does not meet $L$. For $n$ large the curve $\sigma_n=\mu^n(\chi\circ\sigma)\cap\{0<|x|\le1\}$ is a radial graph over $(0,1]$. It does not meet $L$ by the invariance.
Its arguments differ from $\phi_n=\phi_0+n\arg\mu$ by at most $\sup_{\rho\le|\mu|^{-n}}|\phi(\rho)-\phi_0|\to0$.
Let $\Gamma$ be the component of $L$ that contains $0$. By the boundary bumping theorem for the continuum $J$, $\Gamma$ contains a point $y_1$ with $|y_1|=1$. Let $\Gamma'$ be the component of $\Gamma\setminus\{0\}$ that contains $y_1$. By boundary bumping in the continuum $\Gamma$ the closure of $\Gamma'$ contains $0$. Let $0<\epsilon<\pi/8$. The $\phi_n$ are dense modulo $2\pi$, also if we omit finitely many $n$. So there are $n,n'$ such that the arguments of
$\sigma_n$ lie in $(\arg y_1+\epsilon,\arg y_1+2\epsilon)$ and those of $\sigma_{n'}$ in $(\arg y_1-2\epsilon,\arg y_1-\epsilon)$. The two radial graphs divide $\{0<|x|\le1\}$ into two parts. The part with $y_1$ lies in the sector $|\arg x-\arg y_1|<2\epsilon$. $\Gamma'$ is connected and avoids both graphs. So it lies in this sector. This holds for all small $\epsilon$. So $\Gamma'$ lies on the segment $(0,y_1]$. It is connected, contains $y_1$, and its closure
contains $0$. So $\Gamma'=(0,y_1]$ and $[0,y_1]\subset L$. By the invariance of $L$ the segment $\mu^n[0,|\mu|^{-n}y_1]$, which is the unit segment in direction $\arg y_1+n\arg\mu$, lies in $L$ for all $n\ge0$. These directions are dense and $L$ is closed. So $L$ is the full disc, and $J$ has interior points. This is a contradiction. $\square$

## 9. End of the proof

**Proposition 2.** Let $\lambda_0,\lambda\in M$, let $i\in\{1,\dots,d-2\}$ and let $\arg\mu_i(\lambda_0)/(2\pi)$ be irrational. If $F_{\lambda_0}$ and $F_\lambda$ are conjugate on their small Julia sets, then $|\mu_i(\lambda_0)|=|\mu_l(\lambda)|$ for some $l\in\{1,\dots,d-2\}$.

*Proof.* Use the notation of Section 7. By Lemma 10 $j=1$, so $H_0:J_{z_1}\to J'_{z_1}$ conjugates $q_{z_1}=q_{z_1,\lambda_0}$ to $q'_{z_1}=q_{z_1,\lambda}$, and $H_0(0)=0$. The point $y=w_i(\lambda_0)$ is a repelling fixed point, so $y\in J_{z_1}$. Then $y':=H_0(y)$ is a fixed point of $q'_{z_1}$ in $J'_{z_1}$ different from $0$. The attracting fixed point is not in $J'_{z_1}$. So $y'=w_l(\lambda)$ for some $l$. Put $\mu=\mu_i(\lambda_0)$, $\mu'=\mu_l(\lambda)$.
Choose $t_0\in E$ with $\ell(t_0)=y$ (Section 6). Then $t_0\neq0$ and the derivative of $\ell$ at $t_0$ is not $0$. The curve $\sigma(\epsilon)=\ell((1+\epsilon)t_0)$ is $C^1$ with $\sigma(0)=y$ and nonzero derivative. Lemma 11 applies to $G=q_{z_1}$ and $J=J_{z_1}$ (Lemma 4(a), and $q_{z_1}^{-1}(J_{z_1})=J_{z_1}$). So there are $\epsilon_n\downarrow0$ with $y_n:=\ell((1+\epsilon_n)t_0)\in J_{z_1}$, that is $(1+\epsilon_n)t_0\in E$. Put $t'_0=\hat H(t_0)$. By Lemma 10
$$y'_n:=H_0(y_n)=\ell'_1(\hat H((1+\epsilon_n)t_0))=\ell'_1((1+\epsilon_n)t'_0),\qquad \ell'_1(t'_0)=y',\quad t_0'\neq0 .$$
$\ell'_1$ has a nonzero derivative at $t'_0\in E'_1$. So there is a constant $c_1\ge1$ with $c_1^{-1}\epsilon_n\le|y_n-y|\le c_1\epsilon_n$ and $c_1^{-1}\epsilon_n\le|y'_n-y'|\le c_1\epsilon_n$ for large $n$.
Let $U'$ be a disc around $y'$ on which $q'_{z_1}$ is linearisable, and let $U$ be a disc around $y$ on which $q_{z_1}$ is linearisable, with $H_0(U\cap J_{z_1})\subset U'$. Let $N_n$ be the largest integer such that $q_{z_1}^m(y_n)\in U$ for $0\le m\le N_n$. It is finite as $y_n\ne y$, and $N_n\to\infty$. The points $q_{z_1}^{N_n}(y_n)\in U\cap J_{z_1}$ stay away from $y$, since their images are not in $U$. So $|y_n-y|\cdot|\mu|^{N_n}$ is bounded and bounded away from $0$ (linearise). The points
$(q'_{z_1})^m(y'_n)=H_0(q_{z_1}^m(y_n))$, $0\le m\le N_n$, are in $U'$, and for $m=N_n$ they stay away from $y'$ because $H_0^{-1}$ is continuous. So $|y'_n-y'|\cdot|\mu'|^{N_n}$ is bounded and bounded away from $0$. Divide. $(|\mu|/|\mu'|)^{N_n}$ is bounded and bounded away from $0$, and $N_n\to\infty$. So $|\mu|=|\mu'|$. $\square$

*Proof of Theorem 1.* Lemma 3(i) gives the data, and Proposition 1 gives part 1. Let $B$ be the set of $\lambda_0\in M$ with $\arg\mu_1(\lambda_0)/(2\pi)$ rational. $\mu_1$ is holomorphic, without zeros and not constant. So $B$ is a countable union of sets on which $\log\mu_1$ (a branch on the disc $M$) has a given imaginary part. Each of them has measure zero. Let $\lambda_0\in M\setminus B$. By Proposition 2 the set of $\lambda$ with $F_\lambda$ conjugate to $F_{\lambda_0}$ is contained in
$\bigcup_{l}\{\lambda\in M:|\mu_l(\lambda)|=|\mu_1(\lambda_0)|\}$. Each $\mu_l$ is not constant by (H4), so $\log|\mu_l|$ is a nonconstant harmonic function and its level sets have measure zero. $\square$

*Proof of Theorem 2.* Lemma 3(ii) and Proposition 1 give the weak stability. Here $d-2=1$ and $\mu_1=\mu=3-2b+Y=\frac{499}{500}+Y$. The number $Y_0=3+i/1000$ satisfies $e_0Y_0^2=Y_0-(b-1)$ with $e_0=\frac13+\lambda_0$, by the definition of $\lambda_0$. One computes $|\lambda_0|<1/6000$. The product of the two roots $Y$ is $(b-1)/e_0$, of modulus less than $0.0031$. So $Y_0$ is the large root $Y(\lambda_0)$, and
$\mu(\lambda_0)=\frac{499}{500}+3+\frac i{1000}=\frac{1999}{500}+\frac i{1000}$. Its argument $\phi$ has $\tan\phi=1/3998$. If $\phi/\pi$ were rational, then the rational number $\tan\phi$ would be $0$ or $\pm1$ (classical, Niven). So $\phi/(2\pi)$ is irrational. Proposition 2 gives $|\mu(\lambda)|=|\mu(\lambda_0)|$ for every $\lambda\in M$ with $F_\lambda$ conjugate to $F_{\lambda_0}$. $\mu$ is not constant by (H4). So every neighbourhood of $\lambda_0$ contains $\lambda$ with $|\mu(\lambda)|\ne|\mu(\lambda_0)|$. $\square$

## 10. Remarks

1. *Where the one dimensional argument breaks.* The repelling periodic points move holomorphically and without collisions. The motion does not extend continuously to the closure at the points of $J(F_\lambda)$ over $z_0$ that lie in the basin of the saddle.
2. *What is not used.* No property of $H$ beyond being a conjugacy is used. The result does not contradict the conjugacies on sets of full measure that are known for weakly stable families.
3. *Degree two.* The maps above need $d\ge3$. For $k=2$, $d=2$ a skew product of this form has $q_z(w)=A(z)w+w^2$ after scaling, and there is no free parameter $\lambda$. The theorems make no statement for $d=2$.
4. *Hyperbolicity.* The maps are not uniformly expanding on $J(F_\lambda)$, since $J(F_\lambda)$ contains a saddle. This is necessary, because conjugacy on the small Julia set is known near uniformly expanding maps.

````

### TOOL RESULT  2026-12-31T11:44:56

````
File created successfully at: /WORK/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-31T11:49:53

````
command:
cd /WORK; date -u; cat >> notes.md <<'E'
- 12:xx UTC: out/proof.md written for d>=3 (Part I). Fix list: ';' in math -> ',', exceptional-point sentence in Lemma 6, "\cdot 1" in Thm 2.
- d=2 (Part II) design: F=(70z^2-35+lam w^2,(1+z/1000)w+w^2), z0=-7/10,z1=5/7,a=9993/10000,b=1401/1400 (467 | 1401). |lam|<1/1000.
  Same-itinerary points: |dz|<=|lam|(|w|+|w'|)|dw|, so |z-zeta|<=|lam||w|^2. Trap disc D: |w|^2+2rho Re w<0, rho=2/5. Metric |dw|/|w| expands outside D: |s+2w|^2-|s+w|^2=2s Re w+3|w|^2.
  Periodic: mu_s=prod (s+2w+e')/(s+w+e) since prod w_{i+1}/w_i=1. In D: orbit falls to rho<=0.3, so |mu_s|<1.
  Repelling => in J: path lifting in tube |z-zeta|<=|w|^2 with norm max(|v_w|/|w|,|v_z|/|w|^2).
  2-cycle over z1 has nonconstant multiplier. Ray lemma needs asymptotically linear version (open-closed set S argument).
E
cat > probe2/d2.py <<'E'
import numpy as np, sympy as sp, cmath, itertools
rng=np.random.default_rng(0)
beta=1e-3
# 1 trap: w in closed disc rho=.4, s in[.999,1.001], |eps|<=1e-3|w|^2
n=2000000
rp=.4*np.sqrt(rng.uniform(0,1,n)); rp[:n//4]=.4; rp[n//4:n//2]*=1e-2; th=rng.uniform(0,2*np.pi,n)
w=rp*(np.exp(1j*th)-1); s=rng.uniform(.999,1.001,n); eps=1e-3*abs(w)**2*np.exp(2j*np.pi*rng.uniform(0,1,n))
W=w*(s+w+eps); h=abs(W)**2+.8*W.real
print("trap max h/(rp(1-c))",(h/(rp*(1-np.cos(th)))).max())
# decrease of rho' for rho' in [.3,.4]
m=(rp>=.3); r2=abs(W[m])**2/(-2*W[m].real); print("rho ratio max",(r2/rp[m]).max())
# 2 periodic points by Newton on F^n with itinerary via inverse iteration
def F(z,w,l): return 70*z*z-35+l*w*w,(1+beta*z)*w+w*w
def percheck(l,n):
    out=[];mx=0
    for it in itertools.product([1,-1],repeat=n):
        found=[]
        for t in range(12*2**n):
            wl=rng.uniform(-2,1,n)+1j*rng.uniform(-1.5,1.5,n) 
            # Newton on 2n system
            z=np.array(it)*.7+0j; w=wl.copy(); ok=False
            for k in range(40):
                f=np.concatenate([70*z*z-35+l*w*w-np.roll(z,-1),(1+beta*z)*w+w*w-np.roll(w,-1)])
                J=np.zeros((2*n,2*n),complex); i=np.arange(n)
                J[i,i]=140*z; J[i,n+i]=2*l*w; J[n+i,i]=beta*w; J[n+i,n+i]=1+beta*z+2*w
                J[i,(i+1)%n]-=1; J[n+i,n+(i+1)%n]-=1
                try: d=np.linalg.solve(J,f)
                except Exception: break
                z=z-d[:n]; w=w-d[n:]
                if abs(d).max()<1e-13: ok=True;break
                if abs(w).max()>50: break
            if not ok or not all(np.sign(z.real)==np.array(it)): continue
            if any(abs(w-g[1]).max()<1e-7 for g in found): continue
            found.append((z,w))
            M=np.eye(2,dtype=complex)
            for i in range(n): M=np.array([[140*z[i],2*l*w[i]],[beta*w[i],1+beta*z[i]+2*w[i]]])@M
            ev=np.linalg.eigvals(M); ms=min(abs(ev))
            inD=(abs(w[0])**2+.8*w[0].real<0)
            out.append((it,abs(w[0]),inD,ms))
        assert len(found)<=2**n
        mx+=len(found)
    bad=[o for o in out if o[1]>1e-9 and ((o[2] and o[3]>=1) or (not o[2] and o[3]<=1))]
    nz=[o for o in out if o[1]>1e-9]
    print("n",n,"found",mx,"of",4**n,"bad",len(bad),"min |ms| outside D",min(o[3] for o in nz if not o[2]),"max inside",max([o[3] for o in nz if o[2]],default=None))
for n in (1,2,3): percheck(7e-4*cmath.exp(2.1j),n)
# derivative of the 2-cycle multiplier at lam=0 (exact)
b,P,B=sp.symbols('b Pi beta'); r=sp.sqrt((1+b)**2-4*(1+b)); 
w1=(-(1+b)+r)/2; w2=(-(1+b)-r)/2; s1=b+2*w1; s2=b+2*w2
t1=(P*w1**2+w2**2)/(1-P**2); t2=P*t1+w1**2
n1,n2,d1,d2=sp.symbols('n1 n2 d1 d2')
so=sp.solve([P*n1+2*w1-s1*n2,P*n2+2*w2-s2*n1],[n1,n2]); sd=sp.solve([s1*d1+B*t1*w1-d2,s2*d2+B*t2*w2-d1],[d1,d2])
D=(2*sd[d1]+B*t1+B*w1*so[n1])*s2+(2*sd[d2]+B*t2+B*w2*so[n2])*s1
D=sp.simplify(sp.expand(sp.simplify(D))); print("dmu/dlam=",sp.factor(D)); val=D.subs({b:sp.Rational(1401,1400),P:100,B:sp.Rational(1,1000)}); print(sp.nsimplify(sp.simplify(val)),sp.N(val)); print("b=1:",sp.factor(sp.simplify(D.subs(b,1))))
def mu2(l):
    z=np.array([5/7,5/7])+0j; w=np.array([-1+1j,-1-1j]);n=2
    for k in range(60):
        f=np.concatenate([70*z*z-35+l*w*w-np.roll(z,-1),(1+beta*z)*w+w*w-np.roll(w,-1)])
        J=np.zeros((4,4),complex)
        for i in range(2):
            J[i,i]=140*z[i];J[i,2+i]=2*l*w[i];J[2+i,i]=beta*w[i];J[2+i,2+i]=1+beta*z[i]+2*w[i];J[i,(i+1)%2]-=1;J[2+i,2+(i+1)%2]-=1
        d=np.linalg.solve(J,f);z-=d[:2];w-=d[2:]
    M=np.eye(2)
    for i in range(2): M=np.array([[140*z[i],2*l*w[i]],[beta*w[i],1+beta*z[i]+2*w[i]]])@M
    return min(np.linalg.eigvals(M),key=abs)
print("numeric",(mu2(1e-1)-mu2(-1e-1))/2e-1, "mu(0)",mu2(0))
E
(time timeout 110 python3 -I probe2/d2.py) 2>&1 | tail -20
````

### TOOL RESULT  2026-12-31T11:49:56

````
Thu Dec 31 11:49:53 UTC 2026
trap max h/(rp(1-c)) -0.12722533308986028
rho ratio max 0.6257564754256959
n 1 found 4 of 4 bad 0 min |ms| outside D 1.000699999999998 max inside 0.9992857142857162
n 2 found 16 of 16 bad 0 min |ms| outside D 1.0000147856195103 max inside 0.9985719387755138
n 3 found 64 of 64 bad 0 min |ms| outside D 1.0007148271988666 max inside 0.999301124985299
dmu/dlam= beta*(-Pi + b)*(b + 1)**2*(Pi**2*b - 2*Pi**2 + Pi*b**2 - 7*Pi*b + 12*Pi + b**2 - 2*b - 4)/((Pi - 1)*(Pi + 1)*(Pi**2 + b**2 - 2*b - 4))
247287809514091873421/6635818919983176000000000 3.72656054205166e-5
b=1: 4*beta*(Pi - 5)*(Pi - 1)/((Pi + 1)*(Pi**2 - 5))
numeric (3.726427107775265e-05+1.5296904279683986e-23j) mu(0) (4.999999489795917-2.832201692133154e-23j)

real	0m2.356s
user	0m2.243s
sys	0m0.112s
````

### TOOL CALL Bash  2026-12-31T11:52:48

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 0810.0811 --grep "repelling" | cut -c1-260 | head -16; python3 -I /TOOLS/read_paper.py 0810.0811 --grep "Theorem 1.4.13|no mass|does not charge|gives no mass" | cut -c1-240 | head -8; cd /WORK
cat > probe2/d2b.py <<'E'
# random tests of the tube estimates for d=2
import numpy as np
rng=np.random.default_rng(3); n=1000000; l0=1e-3
# points of tube T_zeta: zeta real with |zeta^2-1/2|<=.0103
ze=np.sqrt(.5+rng.uniform(-.0103,.0103,n))*rng.choice([-1,1],n)
w=2.5*np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n)); w[:n//3]*=10**rng.uniform(-4,0,n//3)
lam=l0*np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
# choose X' in tube of p(zeta), and X = preimage: param by w: z = zeta + dz ; need z' - p(zeta) <= |w'|^2/20
wp0=None
s=1+ze/1000
# iterate: choose dz' then solve z
z=ze+0j
u=np.sqrt(rng.uniform(0,1,n))*np.exp(2j*np.pi*rng.uniform(0,1,n))
for _ in range(30):
    wp=(1+z/1000)*w+w*w; zp=(70*ze**2-35)+u*abs(wp)**2/20
    z=np.sign(ze)*np.sqrt(.5+(zp-lam*w*w)/70)
wp=(1+z/1000)*w+w*w
ok=abs(wp)<2.5
print("tube max |z-zeta|/|w|^2 (need<=.05)",(abs(z-ze)/abs(w)**2)[ok].max(), "min|z|",abs(z[ok]).min())
out=ok&(abs(w)**2+.8*w.real>=0)
# norm contraction with random tangent vectors
vz=rng.normal(size=n)+1j*rng.normal(size=n); vw=rng.normal(size=n)+1j*rng.normal(size=n)
vz*=abs(w)**2*10**rng.uniform(-6,3,n); vw*=abs(w)
vzp=140*z*vz+2*lam*w*vw; vwp=w/1000*vz+(1+z/1000+2*w)*vw
N=np.maximum(abs(vw)/abs(w),abs(vz)/abs(w)**2); Np=np.maximum(abs(vwp)/abs(wp),abs(vzp)/abs(wp)**2)
q=((Np/N-1)/abs(w)**2)[out]; print("min (N'/N-1)/|w|^2 (need>=.013)",q.min())
# cone
vz=abs(w)*abs(vw)/100*np.exp(2j*np.pi*rng.uniform(0,1,n))*(1+rng.exponential(1,n)*rng.choice([0,1,10],n))
vzp=140*z*vz+2*lam*w*vw; vwp=w/1000*vz+(1+z/1000+2*w)*vw
print("cone min |v'z|*100/(|w'||v'w|) (need>1)",(abs(vzp)*100/(abs(wp)*abs(vwp)))[ok].min())
E
(time python3 -I probe2/d2b.py) 2>&1 | tail -8
````

### TOOL RESULT  2026-12-31T11:52:50

````
540: which $f$ is conjugated to a rotation, are also in the Fatou set. Repelling periodic points are always in the
 1780: Briend-Duval on the equidistribution of the repelling periodic points.
 2336: repelling periodic points are equidistributed on the support of the
 2341: Let $P_{n}$ denote the set of repelling periodic points of period
 2387: and repelling for $f^{n}$. They are different since the $U_{i}$ are disjoint.
 2415: Assume that $p$ is a repelling fixed point in
 2433: Let $P_{n}^{\prime}$ the set of repelling periodic points $a$ of prime period
 2440: Let $g$ be as in Theorem 1.4.12 . Show that repelling
 4699: fixed point. If this point is non-critical attractive or repelling, a
 4764: $\mathscr{P}_{n}$ of repelling periodic points of order $n$, on ${\rm supp}(\mu)$ such that the
 5611: Let $P_{n}$ denote the set of repelling periodic points of period
 6743: continuity of $s\mapsto\mu_{s}$, show that if $p_{s_{0}}$ is a repelling
 6744: fixed point in $\mathscr{J}_{s_{0}}$ for $f_{s_{0}}$, there are repelling fixed
tube max |z-zeta|/|w|^2 (need<=.05) 0.0023334886062739003 min|z| 0.6970436396175931
min (N'/N-1)/|w|^2 (need>=.013) 0.25314941039777294
cone min |v'z|*100/(|w'||v'w|) (need>1) 13.664713287673845

real	0m1.592s
user	0m1.427s
sys	0m0.164s
````

### TOOL CALL Bash  2026-12-31T11:53:04

````
command:
cd /WORK; python3 -I /TOOLS/read_paper.py 0810.0811 --lines 2330-2352 | cut -c1-300; cd /WORK
cat > probe2/edit1.py <<'E'
p='out/proof.md'; s=open(p).read()
s=s.replace(';',',')
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(a,s.count(a)); s=s.replace(a,b)
R(r"\mu(\lambda)=\frac{499}{500}\cdot 1+Y(\lambda)",r"\mu(\lambda)=\frac{499}{500}+Y(\lambda)")
i=s.index("The backward orbit of a nonexceptional point of a polynomial"); j=s.index("By complete invariance the same is true for all")
s=s[:i]+r"""No $J_{\zeta'}$ meets the open set $D$, so $\Lambda$ does not meet $J_p\times D$, and neither does $J(F)\subset\Lambda$.
We use the classical fact that the backward orbit of a point $x$ under a polynomial $Q$ accumulates at every point of $J(Q)$ unless $x$ is exceptional. A polynomial has at most one finite exceptional point $e$, and then $Q^{-1}(e)=\{e\}$, so $e$ is a fixed critical point. In our case Lemma 4(c) gives $e=w_*$, and $w_*\ne0$ because $Q'(0)\neq0$, so $e\in D$.
So no point of $J(F)$ over $\zeta$ is exceptional for $Q$, and the part of $J(F)$ over $\zeta$ contains $J(Q)=J_\zeta$ for periodic $\zeta$. """+s[j:]
R("(a) Orbits in $K_\\zeta$ are bounded by $R$, and the set $\\{(\\zeta,w):w\\in K_\\zeta\\}$ is closed, so it contains $\\Lambda$. The second part was shown above.",
  "(a) Orbits in $K_\\zeta$ are bounded by $R$, and the set $\\{(\\zeta,w):\\zeta\\in J_p,\\ w\\in K_\\zeta\\}$ is closed, so it contains $\\Lambda$. The second part was shown above.")
R("# A weakly stable family of endomorphisms of P^k without local conjugacy on the small Julia set\n",
"""# Weakly stable families of endomorphisms of P^k without local conjugacy on the small Julia set

**Answer to the question: no, for every k >= 2 and every d >= 2.** Part I (Sections 1 to 10) treats all $k\\ge2$, $d\\ge3$ with polynomial skew products and contains an explicit
cubic example on $\\mathbb P^2$. Part I is complete in itself, and one family settles the question as it is stated. Part II (Sections 11 to 18) treats $d=2$, all $k\\ge2$, with an explicit
family that is not a skew product. It uses Section 7 to 9 of Part I as a pattern, and every changed step is written out.
""")
R("## 1. Statements\n","# Part I. Degree at least three\n\n## 1. Statements\n")
i=s.index("3. *Degree two.*"); j=s.index("4. *Hyperbolicity.*")
s=s[:i]+"""3. *Degree two.* The maps above need $d\\ge3$. For $k=2$, $d=2$ a skew product of this form has $q_z(w)=A(z)w+w^2$ after scaling, and there is no free parameter $\\lambda$. Part II uses a perturbation of this map in the base variable instead.
"""+s[j:]
R("So the answer to the question is no. The same holds for the maps of Theorem 2 multiplied by copies of $p$ on $\\mathbb P^k$, $k\\ge3$.","The same holds for the maps of Theorem 2 multiplied by copies of $p$ on $\\mathbb P^k$, $k\\ge3$ (the proof is the same).")
open(p,'w').write(s)
E
python3 -I probe2/edit1.py && grep -c ';' out/proof.md; grep -n "x_i';\|,\\\\ w\\\\in M" out/proof.md | head -3
````

### TOOL RESULT  2026-12-31T11:53:04

````
2330: totally invariant analytic set such that $\mu^{\prime}(X^{\prime})=1$. The first
 2331: assertion applied to $X^{\prime}$ implies that $\mu^{\prime}=\mu_{X^{\prime}}$. Hence, the set
 2332: of such $\mu^{\prime}$ is finite. We use a normalization of $X^{\prime}$ if necessary.
 2333: ∎
 2334: 
 2335: The following result due to Briend-Duval [ 21 ] , shows that
 2336: repelling periodic points are equidistributed on the support of the
 2337: Green measure.
 2338: 
 2339: ###### Theorem 1.4.13 .
 2340: 
 2341: Let $P_{n}$ denote the set of repelling periodic points of period
 2342: $n$ on the support of $\mu$. Then the sequence of measures
 2343: 
 2344: $\mu_{n}:=d^{-kn}\sum_{a\in P_{n}}\delta_{a}$
 2345: 
 2346: converges to $\mu$.
 2347: 
 2348: ###### Proof.
 2349: 
 2350: By Proposition 1.1.3 ,
 2351: the number of periodic points of period $n$ of $f$, counted with
 2352: multiplicity, is equal to $(d^{n}-1)^{-1}(d^{k(n+1)}-1)$. Therefore, any
0
````

## ASSISTANT  2026-12-31T11:53:08

Part I is patched. Next is Part II (degree two).

### TOOL CALL Bash  2026-12-31T11:56:09

````
command:
cd /WORK; cat > probe2/part2.md <<'E'

# Part II. Degree two

## 11. Statement

Let $p(z)=70z^2-35=35\,T_2(z)$, $M=\{|\lambda|<1/1000\}$ and

$$F_\lambda(z,w)=\big(70z^2-35+\lambda w^2,\ (1+\tfrac{z}{1000})w+w^2\big),\qquad F_\lambda^{(k)}(z,w,u)=(F_\lambda(z,w),p(u_1),\dots,p(u_{k-2})).$$

**Theorem 3.** Let $k\ge2$. $(F^{(k)}_\lambda)_{\lambda\in M}$ is a holomorphic family of degree $2$ endomorphisms of $\mathbb P^k$. It is weakly stable, and $N=M$ serves all repelling cycles in the small Julia sets and all parameters.
There is a holomorphic function $\mu$ on $M$, not constant, and a set $B\subset M$ of measure zero such that for $\lambda_0\in M\setminus B$ every $\lambda\in M$ for which $F^{(k)}_\lambda$ is conjugate to $F^{(k)}_{\lambda_0}$ on the small Julia sets satisfies $|\mu(\lambda)|=|\mu(\lambda_0)|$.
So no $\lambda_0\in M\setminus B$ has a neighbourhood as in the question.

The degree two part of $F_\lambda$ is $(70z^2+\lambda w^2,\ zw/1000+w^2)$. If the second component is $0$, then $w=0$ or $w=-z/1000$, and the first one is then $70z^2$ or $(70+\lambda/10^6)z^2$. So the only common zero is $0$, and $F_\lambda$ is an endomorphism of $\mathbb P^2$. The same holds for $F_\lambda^{(k)}$.

The fixed points of $p$ are $z_0=-7/10$ and $z_1=5/7$. Put $A(z)=1+z/1000$, $a=A(z_0)=9993/10000<1$, $b=A(z_1)=1401/1400>1$. $1401=3\cdot467$, and the prime $467$ divides none of $1400,9993,10000$. So $\log a/\log b$ is irrational (compare the $467$-adic valuations in $a^m=b^n$).
As in Lemma 1, $J_p$ is a Cantor set in $[-1,1]$, equal to the set of bounded orbits, all periodic points of $p$ are repelling, and backward orbits in $J_p$ that converge to $z_0$ do so geometrically (here $|p'(z)|=140|z|>90$ on $J_p$, see (11.1)).

The line $w=0$ is invariant, and $F_\lambda(z,0)=(p(z),0)$ does not depend on $\lambda$. The new difficulty is that vertical lines are not mapped to vertical lines. They are replaced by the sets of points with the same itinerary.

## 12. Bounded orbits, itineraries and tubes

Let $K_\lambda\subset\mathbb C^2$ be the set of points with bounded orbit under $F_\lambda$. We often omit $\lambda$. For a point $x$ we write $z(x),w(x)$ for its coordinates.

**Lemma 12.** (a) $|z|\le0.7144$, $|w|\le2.001$ and $|z^2-\frac12|\le0.0103$ on $K_\lambda$. So $\mathrm{Re}\,z\neq0$ on $K_\lambda$. In particular (case $w=0$)
$$|\zeta|\le0.7144,\quad |\zeta^2-\tfrac12|\le0.0103,\quad|\zeta|\ge0.699\qquad\text{for }\zeta\in J_p.\tag{11.1}$$
(b) For $x\in K_\lambda$ there is exactly one $\zeta=\pi(x)\in J_p$ such that $\mathrm{Re}\,z(F^n(x))$ and $p^n(\zeta)$ have the same sign for all $n\ge0$. The map $\pi:K_\lambda\to J_p$ is continuous and $\pi\circ F=p\circ\pi$. Let $K_\zeta=\pi^{-1}(\zeta)$. Then $(\zeta,0)\in K_\zeta$.
(c) If $x,x'\in K_\zeta$, then $|z(x)-z(x')|\le|\lambda|\,(|w(x)|+|w(x')|)\,|w(x)-w(x')|$. In particular $w$ is injective on $K_\zeta$ and $|z(x)-\zeta|\le|\lambda||w(x)|^2$.

*Proof.* (a) Let $m_z,m_w$ be the suprema of $|z|,|w|$ on a bounded orbit. From $|w_{n+1}|\ge|w_n|(|w_n|-1-m_z/1000)$ we get $m_w\le2+m_z/1000$. From the first component $70m_z^2\le m_z+35+\frac{1}{1000}(2+\frac{m_z}{1000})^2$. This is false for $m_z\ge1$, since then the right side is at most $m_z^2(1+35+0.005)$. So $m_z<1$, $m_w\le2.001$, and
$70m_z^2-m_z-35.0041\le0$ gives $m_z\le(1+\sqrt{1+280\cdot35.0041})/140\le0.7144$. Then $|z_n^2-\frac12|=|z_{n+1}-\lambda w_n^2|/70\le(0.7144+0.0041)/70\le0.0103$. Finally $0.4897>0.699^2$.
(b) $p$ maps each of $[-1,1]\cap\{\pm x>0\}\cap p^{-1}([-1,1])$ diffeomorphically onto $[-1,1]$ with derivative of modulus $>90$. So points of $J_p$ correspond bijectively and homeomorphically to sign sequences. The signs are locally constant on $K_\lambda$. This gives (b), and $(\zeta,0)$ has the orbit $(p^n(\zeta),0)$.
(c) Let $\Delta z,\Delta w$ be the differences of the coordinates and $S=|w(x)|+|w(x')|$. Let $\Delta z^+,\Delta w^+,S^+$ be the same for $F(x),F(x')$. By (a), $|\arg z|<0.02$ or $|\arg(-z)|<0.02$ for the points of $K$, and both $z$-coordinates have the same sign of the real part. So $|z(x)+z(x')|\ge2\cdot0.699\cos0.02\ge1.39$. We have
$$\Delta z^+=70(z(x)+z(x'))\Delta z+\lambda(w(x)+w(x'))\Delta w,\quad \Delta w^+=(A(z(x))+w(x)+w(x'))\Delta w+\tfrac{1}{1000}w(x')\Delta z .$$
Suppose that $|\Delta z|>|\lambda|S|\Delta w|$. Then $|\Delta z^+|\ge97.3|\Delta z|-|\Delta z|=96.3|\Delta z|$. Moreover $|w(F(x))|\le3.002|w(x)|$, so $S^+\le3.002S$, and
$|\lambda|S^+|\Delta w^+|\le3.002\,|\lambda|S(5.01|\Delta w|+0.0021|\Delta z|)\le15.1|\Delta z|+0.1|\Delta z|<|\Delta z^+|$. So the inequality holds again for the images, and by induction $|z(F^n(x))-z(F^n(x'))|\ge96^n|\Delta z|$, which is unbounded. This is a contradiction. The second statement follows, with $x'=(\zeta,0)$. $\square$

**Tubes.** For $\zeta\in J_p$ let $\mathcal T_\zeta=\{(z,w):|w|<\frac52,\ |z-\zeta|\le\frac{|w|^2}{20}\}$. By Lemma 12, $K_\zeta\subset\mathcal T_\zeta$.

**Lemma 13.** (a) Let $x'\in\mathcal T_{p(\zeta)}$ and $F(x)=x'$, and let $\mathrm{Re}\,z(x)$ have the sign of $\zeta$. Then $x\in\mathcal T_\zeta$. There are exactly two such points $x$ with multiplicity.
(b) For $x\in\mathcal T_\zeta$, $w=w(x)$, $s=A(\zeta)\in[0.999,1.001]$: $w(F(x))=w(s+w+\epsilon)$ with $|\epsilon|\le|w|^2/20000$, and $|w(F(x))|\le3.502|w|$. If $F(x)\in\mathcal T_{p(\zeta)}$, then $|z(x)|\ge0.696$.

*Proof.* (b) $A(z)-A(\zeta)=(z-\zeta)/1000$ gives the first claim. (a) $|z(x')|\le0.7144+0.3125\le1.03$. From $z^2=\frac12+(z(x')-\lambda w^2)/70$ we get $|z|^2\le0.52+|w|^2/70000$ and so $|A(z)-1|\le0.001+10^{-5}|w|$. If $|w|\ge\frac52$, then $|w(x')|\ge|w|(|w|-|A(z)|)\ge\frac52\cdot1.49>\frac52$, a contradiction. So $|w|<\frac52$. Then
$|z^2-\frac12|\le(1.03+0.0063)/70\le0.0149$. So $|z|\ge0.696$ and $|\arg(\pm z)|<0.02$ for the proper sign, and $|z+\zeta|\ge2\cdot0.696\cdot\cos0.02\ge1.39$. From $70(z+\zeta)(z-\zeta)=z(x')-p(\zeta)-\lambda w^2$ and $|w(x')|\le3.502|w|$
$$|z-\zeta|\le\frac{(3.502^2/20+0.001)|w|^2}{97.3}\le\frac{|w|^2}{150}\le\frac{|w|^2}{20}.$$
(The estimate $|w(x')|\le|w|(|A(z)|+|w|)\le3.502|w|$ holds here.) For the number of points let $h(w)=\pm\sqrt{\frac12+(z(x')-\lambda w^2)/70}$ with the sign of $\zeta$, a holomorphic function on $|w|<3$ with $|h|<1$. We need the zeros of $w^2+A(h(w))w-w(x')$. On $|w|=\frac52$, $|w^2+w-w(x')|\ge6.25-2.5-2.5>0.0025\ge|A(h)-1||w|$. By Rouché's theorem there are two zeros. The last claim of (b) was shown on the way. $\square$

**Lemma 14 (disc trap).** For $\rho>0$ let $D_\rho=\{w:|w|^2+2\rho\,\mathrm{Re}\,w<0\}$, the open disc with centre $-\rho$ and radius $\rho$. Let $w\in\overline{D_{2/5}}\setminus\{0\}$, $s\in[0.999,1.001]$ and $|\epsilon|\le|w|^2/1000$. Then $w(s+w+\epsilon)\in D_{3/10}$.

*Proof.* There is a unique $\rho'\in(0,\frac25]$ with $w=\rho'(e^{i\theta}-1)$. Put $X=1-\cos\theta\in(0,2]$. So $|w|^2=2\rho'^2X$ and $\mathrm{Re}\,w=-\rho'X$. For $W=w(s+w)$ direct computation gives
$$|s+w|^2=s^2-2\rho'(s-\rho')X,\quad \mathrm{Re}\,W=-\rho'X(s+2\rho'-2\rho'X),\quad |W|^2+2\rho\,\mathrm{Re}\,W=2\rho'X\,\Phi,$$
$$\Phi=\rho's^2-\rho(s+2\rho')+2\rho'X\big(\rho-\rho'(s-\rho')\big).$$
$\Phi$ is affine in $X$. Let $\rho=\frac3{10}$. For $s=1$: at $X=0$, $\Phi=0.4\rho'-0.3\le-0.14$. At $X=2$, $\Phi=(1-2\rho')(\rho'-0.3-2\rho'^2)\le-0.2\cdot0.175=-0.035$. Changing $s$ from $1$ to a value in $[0.999,1.001]$ changes $\Phi$ at $X\in\{0,2\}$ by at most $0.4\cdot0.002001+0.0003+4\cdot0.16\cdot0.001\le0.002$. So $\Phi\le-0.033$ for all $X\in[0,2]$.
Let $W'=W+\epsilon w$. $|w|\le0.8$ and $|W|\le1.45$. So $|W'|^2+0.6\,\mathrm{Re}W'\le2\rho'X\Phi+|\epsilon w|(2|W|+|\epsilon w|+0.6)\le2\rho'X\Phi+0.001|w|^3\cdot3.6\le2\rho'X(\Phi+0.0036\cdot0.8\cdot\rho')<0$. $\square$

**Lemma 15 (comparison).** Let $s\in[0.999,1.001]$, $0<|w|\le\frac52$. If $w\notin D_{2/5}$, then $|s+2w|^2-|s+w|^2\ge0.49|w|^2$ and $|s+2w|-|s+w|\ge0.05|w|^2$. If $w\in D_{3/10}$, then $|s+2w|^2-|s+w|^2\le-0.33|w|^2$.

*Proof.* The difference of squares is $2s\,\mathrm{Re}\,w+3|w|^2$. If $w\notin D_{2/5}$, then $2\mathrm{Re}\,w\ge-\frac52|w|^2$, and $3-2.5\cdot1.001\ge0.49$. Divide by $|s+2w|+|s+w|\le6.001+3.501$. If $w\in D_{3/10}$, then $2\mathrm{Re}\,w<-\frac{10}3|w|^2$, and $3-\frac{10}3\cdot0.999=-0.33$. $\square$

## 13. Periodic points and weak stability

The derivative is $DF(v_z,v_w)=(140z\,v_z+2\lambda w\,v_w,\ \frac{w}{1000}v_z+(A(z)+2w)v_w)$. For $x$ with $w=w(x)\neq0$ let $\mathcal C_x=\{(v_z,v_w):|v_z|\le|w||v_w|/100\}$ (slow cone).

**Lemma 16.** Let $x\in\mathcal T_\zeta$, $F(x)\in\mathcal T_{p(\zeta)}$, $w(x)\ne0$, $w(F(x))\neq0$. If $v\notin\mathcal C_x$, then $DF_x(v)\notin\mathcal C_{F(x)}$, and the $z$-component of $DF_x(v)$ has modulus at least $97|v_z|$.

*Proof.* Let $v'=DF_x(v)$ and $w'=w(F(x))$. By Lemma 13, $|140z|\ge97.4$. So $|v'_z|\ge97.4|v_z|-0.002|w||v_w|\ge(97.4-0.2)|v_z|$. And $|w'||v'_w|/100\le0.03502|w|(0.0025|v_z|+6.01|v_w|)\le(0.001+21.1)|v_z|<|v'_z|$. $\square$

**Lemma 17.** Let $x\in K_\lambda$ be periodic with period $n$, $\zeta=\pi(x)$, and $w_i=w(F^i(x))$. One of the following holds.
(a) $w_i=0$ for all $i$ and $x=(\zeta,0)$. The eigenvalues of $DF^n_x$ are $(p^n)'(\zeta)$ and $\prod_{i<n}A(p^i(\zeta))$.
(b) $w_i\in D_{3/10}$ for all $i$. Then $DF^n_x$ has an eigenvalue of modulus $<1$.
(c) $w_i\notin\overline{D_{2/5}}$ for all $i$. Then $x$ is repelling, with eigenvalues $\mu_f,\mu_s$ with $|\mu_f|\ge97^n>6.01^n\ge|\mu_s|>1$. The eigenvector of $\mu_s$ lies in $\mathcal C_x$, and the one of $\mu_f$ does not.

*Proof.* If one $w_i$ is $0$, all are, and Lemma 12(c) gives $x=(\zeta,0)$. The derivative is triangular there. Now let all $w_i\ne0$. If some $w_i\in\overline{D_{2/5}}$, then all later ones are in $D_{3/10}$ by Lemmas 13(b) and 14, so all are. So we are in case (b) or (c).
Suppose first that $DF^n_x$ is invertible. By Lemma 16, $(DF^n_x)^{-1}$ maps $\mathcal C_x$ into itself. $\mathcal C_x$ is a closed disc in the projective line. By Brouwer's theorem there is an eigenvector $v^{(0)}\in\mathcal C_x$, and $v^{(i)}=DF^i_x v^{(0)}\in\mathcal C_{F^i(x)}$ by Lemma 16. In particular $v^{(i)}_w\ne0$. With $s_i=A(p^i(\zeta))$,
$$\frac{v^{(i+1)}_w}{v^{(i)}_w}=s_i+2w_i+\epsilon'_i,\quad|\epsilon'_i|\le\frac{|w_i|^2}{20000}+\frac{|w_i|}{1000}\cdot\frac{|w_i|}{100}\le\frac{6|w_i|^2}{10^5},\qquad \frac{w_{i+1}}{w_i}=s_i+w_i+\epsilon_i,\quad|\epsilon_i|\le\frac{5|w_i|^2}{10^5}.$$
The product of the second quotients over one period is $1$. So the eigenvalue $\mu_s$ of $v^{(0)}$ is
$$\mu_s=\prod_{i<n}\frac{s_i+2w_i+\epsilon'_i}{s_i+w_i+\epsilon_i}.\tag{13.1}$$
$|s_i+2w_i|\le6.001$ and $|s_i+w_i|\le3.501$. So replacing $\epsilon_i,\epsilon'_i$ by $0$ changes the squares of the moduli by at most $0.002|w_i|^2$. By Lemma 15 each factor has modulus $<1$ in case (b) and $>1$ in case (c). In case (c) each numerator has modulus at most $6.01$, so $|\mu_s|\le6.01^n$. Take $v\notin\mathcal C_x$ which is not an eigenvector. By Lemma 16 the $z$-component of $DF^{nm}_xv$ grows at least like $97^{nm}$. So the other eigenvalue has modulus at least $97^n$. If its
eigenvector were in $\mathcal C_x$, its eigenvalue would also be given by (13.1), which is impossible.
If $DF^n_x$ is not invertible, then $0$ is an eigenvalue, and it remains to exclude case (c). $\det DF_y=140z(A(z)+2w)-\lambda w^2/500$. If this vanishes at a point $y=F^i(x)$, then $|A(z)+2w|\le10^{-6}\cdot2\cdot6.25/97<10^{-6}$. So $|w+\frac12|<0.001$ and $w\in D_{2/5}$. $\square$

**Proposition 3.** All repelling periodic points of $F_{\lambda_0}$ in $K_{\lambda_0}$ can be followed holomorphically over all of $M$. They stay repelling and stay in $K_\lambda$.

*Proof.* Fix $n$ and a periodic $\zeta\in J_p$ with $p^n(\zeta)=\zeta$. Let $Z$ be the set of $(\lambda,x)$ with $\lambda\in M$, $x\in K_\lambda$, $\pi(x)=\zeta$, $F^n_\lambda(x)=x$, $x$ repelling. $1$ is not an eigenvalue at repelling points, periodic points have bounded orbits, and the signs of $\mathrm{Re}z$ are locally constant. So $Z\to M$ is a local homeomorphism by the implicit function theorem. We show that it is proper.
Let $(\lambda_i,x_i)\in Z$, $\lambda_i\to\lambda_\infty\in M$. By the bounds in Lemma 12(a) we can pass to a limit $x_i\to x_\infty\in K_{\lambda_\infty}$, a periodic point over $\zeta$. The eigenvalues at $x_\infty$ have modulus at least $1$. So case (b) of Lemma 17 is excluded. In case (c) $x_\infty$ is repelling. In case (a) $x_\infty=(\zeta,0)$ and $\Pi=\prod_{i<n}A(p^i(\zeta))\geq1$. If $\Pi>1$, $x_\infty$ is repelling. If $\Pi=1$, then $(\zeta,0)$ is not repelling for any $\lambda$, so $w(x_i)\neq0$.
Let $\omega=w(x_i)$ and $\omega_l=w(F^l(x_i))$. Then $\omega_l=\omega\prod_{j<l}s_j\,(1+O(|\omega|))$, and $1=\prod_{l<n}\omega_{l+1}/\omega_l=\prod_{l<n}(s_l+\omega_l+\epsilon_l)=1+\sum_{l<n}\omega_l/s_l+O(|\omega|^2)=1+\omega\sum_{l<n}s_l^{-1}\prod_{j<l}s_j+O(|\omega|^2)$. The sum is positive. So $\omega=O(|\omega|^2)$ with a constant independent of $i$, which is impossible for $\omega\to0$, $\omega\neq0$. So $Z\to M$ is a finite covering of a disc, and each point of $Z$ lies on a holomorphic section.
As in Proposition 1 the points of a cycle stay distinct. $\square$

## 14. The small Julia set

Let $k=2$ first and $J=J(F_\lambda)$, $\mu_J$ the measure of maximal entropy.

**Lemma 18.** (a) $J\subset K_\lambda$, $F^{-1}(J)=J$, and $\pi(J)=J_p$. (b) No point $x\in J$ has $w(x)\in\overline{D_{2/5}}\setminus\{0\}$.

*Proof.* (a) The line at infinity is completely invariant and attracting. So $P^2\setminus K_\lambda$ is an open set, all of whose points in $\mathbb C^2$ tend to infinity and are not recurrent. $\mu_J$ is invariant and does not charge the line (it has no mass on proper analytic sets). By the Poincaré recurrence theorem $\mu_J(\mathbb P^2\setminus K_\lambda)=0$. So $J\subset K_\lambda$. $J$ is completely invariant since $F^*\mu_J=4\mu_J$. $\pi(J)$ is closed and not empty. By Lemma 13(a) it contains with $\zeta'$ both $p$-preimages of $\zeta'$. So $\pi(J)=J_p$.
(b) $\{x\in K_\lambda:w(x)\in D_{2/5}\}$ is relatively open in $K_\lambda$ and contains no repelling periodic point (Lemma 17). The repelling periodic points in $J$ are dense in $J$ (Briend-Duval). So $J$ does not meet this set. If $x\in J$ and $w(x)\in\partial D_{2/5}\setminus\{0\}$, then $F(x)\in J$ and $w(F(x))\in D_{3/10}$ by Lemma 14, a contradiction. $\square$

**Lifting of paths.** Let $\Omega_\zeta=\{x\in\mathcal T_\zeta:w(x)\notin\overline{D_{2/5}}\}$. By Lemmas 13 and 14, and since critical points in the tubes have $w\in D_{2/5}$ (end of the proof of Lemma 17), $F$ is an unbranched covering of degree $2$ from
$\Omega'_\zeta=\{x\in\mathcal T_\zeta:F(x)\in\Omega_{p(\zeta)}\}\subset\Omega_\zeta$ onto $\Omega_{p(\zeta)}$. For a tangent vector $v$ at $x\in\Omega_\zeta$ put
$$\|v\|_x=\max\big(|v_w|/|w|,\ |v_z|/|w|^2\big),\qquad w=w(x).$$
"Length" of a piecewise $C^1$ path in $\Omega_\zeta$ means length for this norm. If a path has length $\Lambda$, then $|\log|w||$ varies by at most $\Lambda$ on it.

**Lemma 19.** Let $x\in\Omega'_\zeta$, $w=w(x)$, $w'=w(F(x))$, $v'=DF_x(v)$. Then $\|v'\|\ge\kappa(x)\|v\|$ with $\kappa(x)\ge1+0.013|w|^2$. Moreover for each $r>0$ there is $c_r>0$ such that $\kappa(x)$ can be chosen $\ge c_r/|w'|$ if $|w|\ge r$.

*Proof.* Let $P=|v_w|/|w|$, $Q=|v_z|/|w|^2$, and $P',Q'$ the same for $v'$. As $|v_z|\le(|v'_z|+0.002|w||v_w|)/97.4$, $Q\le\frac{1}{97.4}(\frac{|w'|^2}{|w|^2}Q'+0.002P)$. If $Q\ge P$, then $\|v\|=Q\le1.0001\frac{|w'|^2}{97.4|w|^2}\|v'\|$, and $|w'|^2\le12.3|w|^2$. So $\|v'\|\ge7\|v\|$, and $\ge\frac{90r^2}{|w'|^2}\|v\|$ if $|w|\ge r$.
If $Q<P$, then with $w'=w(s+w+\epsilon)$ and $v'_w=(A(z)+2w)v_w+\frac w{1000}v_z$
$$\frac{\|v'\|}{\|v\|}\ge\frac{P'}{P}\ge\frac{|s+2w|-|w|^2/20000-|w|^2/1000}{|s+w|+|w|^2/20000}\ge1+\frac{0.048|w|^2}{3.502}\ge1+0.013|w|^2$$
by Lemma 15. If $|w|\ge r$ and $|w'|=|w||s+w+\epsilon|$ is small, then $|s+2w|\ge|w|-|s+w|\geq r/2$, and the denominator is at most $|w'|/r+2|w|^2/20000$. More precisely write the denominator as $|s+w+\epsilon|=|w'|/|w|\le|w'|/r$ and the numerator as at least $|A(z)+2w|-|w|^2/1000\ge|w|-|A(z)+w|-|w|^2/1000\ge r-\frac{|w'|}{r}-0.0025\,|w|$.
If $|w'|$ is small, then $|w|$ is close to $1$, so the numerator is at least $\frac12$. This gives the second claim (for $|w'|$ not small it is contained in the first one). $\square$

**Lemma 20.** (a) $J_p\times\{0\}\subset J$. (b) Every repelling periodic point of $F$ in $K_\lambda$ lies in $J$. (c) For every $x\in J$ with $\pi(x)=z_1$, $w(x)\neq0$ there are $x_m\in J$, $\pi(x_m)=z_1$, $F^m(x_m)=x$, $x_m\to(z_1,0)$.

*Proof.* (c) and (a). $J\cap K_{z_1}\neq\emptyset$ by Lemma 18. It contains a point $x$ with $w(x)\neq0$: if $(z_1,0)\in J$, then its second preimage with positive real part of $z$ is in $J$, and has $w\ne0$. Let $x$ be such a point. $(z_1,0)$ is a repelling fixed point with eigenvalues $100$ and $b$. Let $G$ be the local inverse of $F$ there, contracting a neighbourhood $V$ of $(z_1,0)$. Let $c_0=(z_1,\omega)\in V$ with small $\omega>0$. Then $c_0\in\Omega_{z_1}$,
and $c_m=G^m(c_0)\in\Omega_{z_1}$ by Lemma 13(a), $c_m\to(z_1,0)$, $w(c_m)\neq0$. $\Omega_{z_1}$ is path connected: $\{|w|<\frac52\}\setminus\overline{D_{2/5}}$ is connected, and over each $w$ we have the disc $|z-z_1|\le|w|^2/20$. Join $c_0$ to $x$ by a path of finite length $\Lambda$ in $\Omega_{z_1}$ ($x\in\Omega_{z_1}$ by Lemma 18(b)). Its lift under $F^m$ that starts at $c_m$ ends at a point $x_m\in\Omega_{z_1}$ with $F^m(x_m)=x$, so $x_m\in J\cap K_{z_1}$. By Lemma 19 the lift has length at most $\Lambda$.
So $|w(x_m)|\le e^\Lambda|w(c_m)|\to0$ and $x_m\to(z_1,0)$. This is (c), and $(z_1,0)\in J$. The points $(\zeta,0)$ with $p^m(\zeta)=z_1$ are preimages of $(z_1,0)$, so they are in $J$. They are dense in $J_p\times\{0\}$.
(b) Let $y$ be repelling with period $n$, $\zeta=\pi(y)$. If $w(y)=0$ use (a). Let $w(y)\ne0$. Then $y\in\Omega_\zeta$ by Lemma 17. As in (c) there is $x\in J\cap K_\zeta$ with $w(x)\ne0$ (take a preimage of $(\zeta,0)\in J$ under $F^n$ along $\zeta$). Let $\gamma_0:[0,1]\to\Omega_\zeta$ be a path of finite length from $y$ to $x$, and $\gamma_{m+1}$ the lift of $\gamma_m$ under $F^n$ that starts at $y$. So $\gamma_m(1)\in J$. Let $\Sigma$ be the set of $\tau\in[0,1]$ for which the length of $\gamma_m|[0,\tau]$ tends to $0$.
$0\in\Sigma$, and $\Sigma$ is an interval. Let $\tau^*=\sup\Sigma$. Choose $\tau\in\Sigma$, $\tau\le\tau^*$, and $\tau'\ge\tau^*$, with $\tau'>\tau^*$ if $\tau^*<1$, such that the length of $\gamma_0|[\tau,\tau']$ is less than $\log2$. By Lemma 19 this remains true for all $\gamma_m$. For large $m$ all points of $\gamma_m([0,\tau'])$ then satisfy $|w|\ge|w(y)|/4$. So by Lemma 19 each further lift contracts the length of $\gamma_m|[0,\tau']$ by a fixed factor less than $1$.
So $\tau'\in\Sigma$. Hence $\tau^*=1\in\Sigma$ and $\gamma_m(1)\to y$. $J$ is closed, so $y\in J$. $\square$

Proposition 3 and Lemma 20(b) prove that the family is weakly stable for $k=2$. For $k>2$, $J(F^{(k)}_\lambda)=J(F_\lambda)\times J_p^{k-2}$ as in Lemma 6, a cycle of the product is repelling if and only if all its components are, and the components $u$ do not depend on $\lambda$. So the family is weakly stable for all $k$.

**The fibre over $z_1$.** Let $\mathcal J=J\cap K_{z_1}$. $F(\mathcal J)=\mathcal J$. For $\zeta$ with $p^n(\zeta)=z_1$ let $\mathcal J_\zeta=J\cap K_\zeta$. This is the set of $x\in\mathcal T_\zeta$ with $F^j(x)\in\mathcal T_{p^j(\zeta)}$ for $j\le n$ and $F^n(x)\in\mathcal J$.

**Lemma 21.** (a) $\mathcal J$ is compact and connected and has more than one point. (b) $w(\mathcal J)\subset\mathbb C$ has empty interior. (c) If $p^n(\zeta)=z_1$, then $\mathcal J_\zeta$ is connected and contains $(\zeta,0)$.

*Proof.* Let $S=\{(z_1,w):|w|=2.2\}\subset\Omega_{z_1}$. For $p^n(\zeta)=z_1$ and $m\ge0$ let $L^\zeta_m$ be the set of points $x$ with $F^j(x)\in\mathcal T_{p^j(\zeta)}$ for $0\le j\le n+m$ and $F^{n+m}(x)\in S$. By Lemma 13 this is the full preimage of $S$ along $\zeta$. $L_m:=L_m^{z_1}$.
*Step 1: $L^\zeta_m$ is a closed curve that generates $\pi_1(\Omega_\zeta)\cong\mathbb Z$.* $\Omega_\zeta$ is homotopy equivalent to the annulus $\{|w|<\frac52\}\setminus\overline{D_{2/5}}$ by $w$. For $S$ the claim is clear. It is enough to show: the preimage under $F:\Omega'_\zeta\to\Omega_{p(\zeta)}$ of a closed curve that generates $\pi_1(\Omega_{p(\zeta)})$ is one closed curve that generates $\pi_1(\Omega_\zeta)$. By homotopy lifting it is enough to check this for the generator $(p(\zeta),2.2e^{i\theta})$. The
$w$-coordinates of its preimages are the two roots of $w^2+A(h(w))w=2.2e^{i\theta}$ in $|w|<\frac52$ (proof of Lemma 13). Replace $A(h(w))$ by $1+t(A(h(w))-1)$, $t\in[0,1]$. For all $t$ the roots are simple and outside $\overline{D_{2/5}}$: on $|w+\frac12|\le1.2$ we have $|w^2+w|=|(w+\frac12)^2-\frac14|\le1.69$ and $|A(h)-1||w|\le0.002$, so the roots satisfy $|w+\frac12|>1.2$, where
the derivative $2w+1+O(0.01)$ does not vanish, and $\overline{D_{2/5}}\subset\{|w+\frac12|\le0.5\}$. At $t=0$ the roots are $-\frac12\pm\sqrt{\frac14+2.2e^{i\theta}}$. As $\theta$ runs through $[0,2\pi]$ they are exchanged, because $\frac14+2.2e^{i\theta}$ winds once around $0$. So the preimage is one closed curve. At $t=0$ it is a simple closed curve around the disc $|w+\frac12|\leq1.2$, so a generator.
*Step 2: strong contraction.* Claim: for every $r>0$ and $C$ there is $m_0$ such that $\prod_{j<m}\kappa(F^j(x))\ge C$ for $m\geq m_0$ and all $x$ with $F^j(x)\in\Omega_{z_1}$, $0\le j\le m$, $|w(x)|\ge r$. Let $w_j=w(F^j(x))$. If $w\notin D_{2/5}$ then $\mathrm{Re}w\ge-\frac54|w|^2$ and $|b+w|^2\ge b^2-\frac52b|w|^2+|w|^2\geq b^2-1.6|w|^2$. So there are $r^*\in(0,r)$ and $b'>1$ with $|w_{j+1}|\ge b'|w_j|$ whenever $|w_j|\le r^*$. Suppose that the product is less than $C$. All factors are $\ge1$, so each one is less than $C$.
By Lemma 19, $|w_{j+1}|\ge r_1:=\min(r^*,c_{r^*}/C)$ whenever $|w_j|\ge r^*$. So after each visit to $\{|w|\ge r^*\}$ the next visit comes within $T$ steps, where $T$ depends only on $r_1,b',r^*$. So there are at least $m/T-1$ indices $j<m$ with $|w_j|\ge r^*$, and the product is at least $(1+0.013r^{*2})^{m/T-1}$. For large $m$ this exceeds $C$, a contradiction.
*Step 3: $L_m\to\mathcal J$ in the Hausdorff metric.* First let $x_m\in L_m$ and let $x$ be a limit point. If $w(x)=0$, then $x=(z_1,0)\in\mathcal J$. Otherwise $|w(x_m)|\ge r$ along a subsequence for some $r>0$. Fix $x'\in\mathcal J$ with $w(x')\ne0$. Join $F^m(x_m)\in S$ to $x'$ by a path in $\Omega_{z_1}$ of length at most $\Lambda$ (independent of $m$), and lift it to a path that starts at $x_m$. $|w|\ge re^{-\Lambda}$ on the lift. By Step 2 its length tends to $0$. Its endpoint is in $\mathcal J$. So $x\in\mathcal J$.
Second, we show that each $y\in\mathcal J$ is a limit of points $x_m\in L_m$. The curve $w(L_i)$ winds around $D_{2/5}$. So it contains a point on the negative real axis with $0.8\leq|w|\le2.5$. So for each $r>0$ there is $\Lambda_r$ such that each point $x'\in\Omega_{z_1}$, $|w(x')|\ge r$, $|w(x')|\le2.2$, can be joined to a point of $L_i$ in $\Omega_{z_1}$ by a path of length at most $\Lambda_r$, for all $i\ge0$ (paths in $\Omega_{z_1}\cap\{|w|\ge\min(r,0.1)\}$, in the $w$-plane first radially outward from $-\frac25$ to $|w+\frac25|=1$ or inward to it, then along this circle). (i) Let $w(F^j(y))\ne0$ for all $j$.
By the growth near $0$ in Step 2 there are infinitely many $j$ with $|w(F^j(y))|\ge r^*$. For $m\geq1$ let $j(m)$ be the largest such $j\le m$. Then $j(m)\to\infty$. Join $F^{j(m)}(y)$ to a point of $L_{m-j(m)}$ by a path of length at most $\Lambda_{r^*}$, and lift it by $F^{j(m)}$ to a path that starts at $y$. It ends in $L_m$. Its points satisfy $|w|\ge|w(y)|e^{-\Lambda_{r^*}}$, so its length tends to $0$ by Step 2. (ii) Let $y=(z_1,0)$. With $c_0,c_m$ as in the proof of Lemma 20 join $c_0$ to a point of $L_i$ by a path of
length at most $\Lambda$ for all $i$, and lift by $F^m$ to a path that starts at $c_m$. It ends in $L_{i+m}$, at a point with $|w|\le e^\Lambda|w(c_m)|$. So the distance from $(z_1,0)$ to $L_m$ tends to $0$ (take $i=0$). (iii) Let $F^j(y)=(z_1,0)$. $F^j$ is an open map, so points of $L_m$ near $(z_1,0)$ have preimages near $y$. They are in the tubes by Lemma 13(a), so they are in $L_{m+j}$.
*Step 4.* A Hausdorff limit of connected compact sets is connected. $\mathcal J$ contains $(z_1,0)$ and a point with $w\neq0$. This gives (a). For (c) note that $L^\zeta_m$ is the full preimage of $L_m$ along $\zeta$ under $F^n$, and that $F^n$ is open and finite. So $L^\zeta_m\to\mathcal J_\zeta$, and $\mathcal J_\zeta$ is connected. $(\zeta,0)\in J$ by Lemma 20.
(b) Suppose that $w(\mathcal J)$ contains a neighbourhood of $w(y)$, $y\in\mathcal J$. By Step 3 there are $x_m\in L_m$, $x_m\to y$. For large $m$ there is $x'_m\in\mathcal J$ with $w(x'_m)=w(x_m)$. Let $\Delta z_j,\Delta w_j$ be the differences of the coordinates of $F^j(x_m)$ and $F^j(x'_m)$, $j\le m$. All these points are in $\mathcal T_{z_1}$. By the formulas in the proof of Lemma 12(c) (with $|z+z'|\ge1.39$ by the proof of Lemma 13 for $j<m$)
$|\Delta z_{j+1}|\ge97.3|\Delta z_j|-0.005|\Delta w_j|$ and $|\Delta w_{j+1}|\le6.01|\Delta w_j|+0.0025|\Delta z_j|$. $\Delta w_0=0$. By induction $|\Delta w_j|\le0.001|\Delta z_j|$: the right side of the second inequality is then at most $0.0086|\Delta z_j|\le0.0001|\Delta z_{j+1}|$. So $|\Delta w_m|\le0.001|\Delta z_m|\le0.001$. But $|w(F^m(x_m))|=2.2$ and $|w(F^m(x'_m))|\le2.001$, a contradiction. $\square$

## 15. Coordinates at the saddle connection

**The fibre over $z_0$.** Let $x\in K_{z_0}$ with $w_j=w(F^j(x))\to0$. Put $\psi(x)=\lim_j a^{-j}w_j$. Since $w_{j+1}=w_j(a+w_j+\epsilon_j)$ and $w_j\to0$ geometrically, $\psi(x)=w_0\prod_j(1+(w_j+\epsilon_j)/a)$ converges, $\psi(F(x))=a\psi(x)$, and $\psi(x)=0$ only if some $w_j=0$ (for small $w_0$ the product is not $0$).

**Lemma 22.** There is $r_0>0$ such that all $x\in K_{z_0}$ with $|w(x)|\le r_0$ have $w_j\to0$, and $\psi$ is injective on this set, with $|\psi(x)-\psi(x')|\ge\frac12|w(x)-w(x')|$.

*Proof.* If $r_0<10^{-4}$ and $|w|\le r_0$, then $|a+w+\epsilon|\le0.9995$. For $x,x'$ in the set with orbits $w_j,w'_j$ Lemma 12(c) gives $w_{j+1}-w'_{j+1}=(w_j-w'_j)(a+O(|w_j|+|w'_j|))$, because $w(z-z_0)-w'(z'-z_0)=(w-w')(z-z_0)+w'(z-z')$. The sums $\sum_j(|w_j|+|w'_j|)$ are at most $C r_0$. So $a^{-j}(w_j-w'_j)=(w_0-w'_0)(1+\theta_j)$ with $|\theta_j|\le\frac12$ for small $r_0$. $\square$

**Lemma 23 (passage).** Let $\zeta'_n\in J_p$, $\zeta'_0=z_1$, $p(\zeta'_{n+1})=\zeta'_n$, $\zeta'_n\to z_0$, $\Pi_n=\prod_{i=1}^nA(\zeta'_i)$. Then $\Pi_n/a^n\to C'\in(0,\infty)$, where $C'$ depends only on the sequence. Let $n_i\to\infty$, $X_i\in K_{\zeta'_{n_i}}$, $X_i\to X\in K_{z_0}$, and let $w(F^j(X))\to0$. Then $w(F^{n_i}(X_i))/\Pi_{n_i}\to\psi(X)$.

*Proof.* The first claim is as in Lemma 7. For the second write $w(F^{n_i}(X_i))/\Pi_{n_i}=w(X_i)\prod_{m<n_i}(1+(w_m+\epsilon_m)/A(\zeta'_{n_i-m}))$ with $w_m=w(F^m(X_i))$. For $m$ fixed the factors converge to those of $X$. There are $m_1$, $n_1$ and $\theta<1$ such that $|w_{m_1}|$ is small for all large $i$, and $|w_{m+1}|\le\theta|w_m|$ for $m_1\le m\le n_i-n_1$. In the last $n_1$ steps $|w_m|$ grows at most by a bounded factor. So the factors are $1+O(\theta^m)$ uniformly in $i$, and dominated convergence for products applies. $\square$

**The fibre over $z_1$.** *Slow coordinates.* Let $G$ be holomorphic near a fixed point $y\in\mathbb C^2$, with eigenvalues $1<|\mu_s|<|\mu_f|$ of $DG_y$. There is a holomorphic function $\chi$ near $y$ with $\chi(y)=0$, $\chi\circ G=\mu_s\chi$, $d\chi_y\ne0$, and $\ker d\chi_y$ is the eigenspace of $\mu_f$. Indeed let $l$ be a linear functional with $l\circ DG_y=\mu_sl$, and put $\chi(x)=\lim_m\mu_s^ml(G^{-m}(x)-y)$ with the local inverse.
Here $l(G^{-1}(x)-y)=\mu_s^{-1}l(x-y)+O(|x-y|^2)$ and $|G^{-m}(x)-y|\le C\nu^{-m}$ for each $\nu<|\mu_s|$, so the differences of consecutive terms are $O(|\mu_s|^m\nu^{-2m})$, which is summable if $\nu^2>|\mu_s|$. The convergence is uniform, and $d\chi_y=l$.

Let $T$ be this function for $F$ at $(z_1,0)$, where $DF=\mathrm{diag}(100,b)$, normalised by $dT(v)=v_w$. So $T\circ F=bT$. By Lemma 12(c), $|z-z_1|\le0.001|w|^2$ on $K_{z_1}$, so $T(x)=w(x)(1+O(|w(x)|))$ on $\mathcal J$ near $(z_1,0)$. And $T$ is injective on $\mathcal J\cap\{|w|<r_3\}$ for small $r_3$, with $T(x)-T(x')=(w(x)-w(x'))(1+O(r_3))$, again by Lemma 12(c).
Let $G$ be the local inverse of $F$ at $(z_1,0)$. For small $r_3$, $\mathcal J_{loc}=\mathcal J\cap\{|w|<r_3\}$ satisfies $G(\mathcal J_{loc})\subset\mathcal J_{loc}$, because $|b+w+\epsilon|>1$ for small $w\notin D_{2/5}$ (Step 2 above). Put
$$E=\bigcup_{m\ge0}b^mT(\mathcal J_{loc}),\qquad\ell:E\to\mathcal J,\quad\ell(t)=F^m\big((T|\mathcal J_{loc})^{-1}(b^{-m}t)\big)\ \ (m\text{ large}).$$
The value does not depend on $m$. $bE=E$, $\ell(bt)=F(\ell(t))$. By Lemma 20(c), $\ell$ is onto. $\ell$ is continuous: for bounded $t$ one $m$ can be used.

**Lemma 24.** Let $\zeta_n\in J_p$ be the backward orbit of $z_1=\zeta_0$ with $\zeta_n<0$ for $n\ge1$. So $\zeta_n\to z_0$. Let $C$ be the constant $C'$ of Lemma 23 for this sequence. There is $\tau>0$ such that: let $s>0$, $n_i,m_i\to\infty$, $a^{n_i}b^{m_i}\to s$, $t\in E$, $0<|t|<\tau s$. Put $v_i=\ell(b^{-m_i}t)$. Then there are $X_i\in\mathcal J_{\zeta_{n_i}}$ with $F^{n_i}(X_i)=v_i$ and $X_i\to X\in J\cap K_{z_0}$, where $X$ is the unique point of $K_{z_0}$ with $|w(X)|\le r_0$ and $\psi(X)=t/(Cs)$. No iterate of $X$ has $w=0$.

*Proof.* $w(v_i)=b^{-m_i}t(1+o(1))$. Let $\beta_l=\prod_{i=1}^lA(\zeta_i)$. By Lemma 23 there is $C_5$ with $\beta_n/\beta_l\le C_5$ for all $l\le n$ and $|w(v_i)|/\beta_{n_i}\to|t|/(Cs)$. Start with $v_i$ and take $n_i$ times the preimage along $\zeta$ whose $w$-coordinate is the smaller one. If $|w'|\le10^{-2}$, then of the two roots of $w(s+w+\epsilon)=w'$ exactly one satisfies $|w|\le2|w'|$ (the other one is near $-s$). Let $w^{(l)}$ be the $w$-coordinate after $l$ steps back. As long as $|w^{(1)}|,\dots,|w^{(l)}|\le r_0$
we have $w^{(l)}=w(v_i)\beta_l^{-1}\prod_{j\le l}(1+O(|w^{(j)}|))$. For $j\ge j_0$, $A(\zeta_j)\le(1+a)/2$ and so $|w^{(j)}|\ge\theta^{-1}|w^{(j-1)}|$ with $\theta<1$ if $r_0$ is small. So $\sum_{j\le l}|w^{(j)}|\le C_6\max_{j\leq l}|w^{(j)}|\leq C_6r_0$. We may take $r_0$ so small that the product is in modulus between $\frac12$ and $2$. Then $|w^{(l)}|\le2C_5|w(v_i)|/\beta_{n_i}\le4C_5|t|/(Cs)$ for large $i$. If $\tau$ is small, this is less than $r_0/2$, and the next preimage has $|w|\le r_0$. So by induction
all $n_i$ steps are possible with $|w^{(l)}|\le r_0/2$. Let $X_i$ be the last point. It is in $J$, since $v_i\in J$ and $J$ is completely invariant. Each limit point $X$ of $(X_i)$ is in $J\cap K_{z_0}$, $|w(X)|\le r_0/2$, and by Lemma 23 $\psi(X)=\lim w(v_i)/\beta_{n_i}=t/(Cs)$. By Lemma 22 this determines $X$. So $X_i\to X$. $\psi(X)\neq0$ gives the last claim. $\square$

## 16. What a conjugacy must do

Let $X=J_p^{k-1}$, $\hat p$ as in Section 5, and $J^{(k)}_\lambda=J(F_\lambda^{(k)})=J(F_\lambda)\times J_p^{k-2}$. Let $\hat\pi:J_\lambda^{(k)}\to X$, $\hat\pi(x,u)=(\pi(x),u)$. This is continuous, and $\hat\pi F=\hat p\hat\pi$. Let $\lambda_0,\lambda\in M$ and let $H:J^{(k)}_{\lambda_0}\to J^{(k)}_\lambda$ be a conjugacy. Objects for $\lambda$ carry a prime. We write $[\zeta,u]_0$ for the point $((\zeta,0),u)$.

**Lemma 25.** There is a homeomorphism $\eta:X\to X$, $\eta\hat p=\hat p\eta$, with $H([\xi]_0)=[\eta(\xi)]_0$. For $u$ fixed, $\eta(z_0,u)=(z_0,u')$ and $\eta(z_1,u)=(z_1,u'')$ with fixed $u',u''$. If $p^n(\zeta)=z_1$ and $u \in J_p^{k-2}$, then $H(\mathcal J_\zeta\times\{u\})\subset\hat\pi'^{-1}(\eta(\zeta,u))$. $H$ maps $\mathcal J\times\{u\}$ onto $\mathcal J'\times\{u''\}$ if $u$ is fixed.

*Proof.* This is the proof of Lemma 9. The fixed points in $J^{(k)}$ are of three types. The points $[z_0,u]_0$ are saddles, and there is $y\in J^{(k)}$ whose orbit tends to $[z_0,u]_0$ without hitting it, namely $y=(X,u)$ with $X$ from Lemma 24. The points $[z_1,u]_0$ are repelling. The other fixed points in $J^{(k)}$ are repelling by Lemmas 17 and 18(b). So $H$ preserves the set $\Sigma$ of the points $[z_0,u]_0$, $u$ fixed. The set of points of $J^{(k)}$ with a backward orbit in $J^{(k)}$ that tends to a given $\sigma\in\Sigma$ is
$\{[\xi]_0:\xi\in X\}$: near $\sigma$ we have $|w(F(x))|\le\theta|w(x)|$ for $x\in K_\lambda$ with $\theta<1$, so $w=0$ on the end of such a backward orbit, hence on all of it. Conversely use Lemma 20(a) and backward orbits in $X$. So $H$ preserves $\{[\xi]_0\}$ and defines $\eta$. $\eta(z_1,u)$ is a fixed point whose first component is not $z_0$. $p$ has only the fixed points $z_0,z_1$. So the first component is $z_1$.
$\mathcal J_\zeta\times\{u\}$ is connected and contains $[\zeta,u]_0$ (Lemma 21). $X$ is totally disconnected. So $\hat\pi'\circ H$ is constant on it. The last statement follows by applying the same to $H^{-1}$. $\square$

Fix a fixed $u$ and let $H_0:\mathcal J\to\mathcal J'$ be the homeomorphism defined by $H$ on $\mathcal J\times\{u\}$. $H_0F=F'H_0$, $H_0(z_1,0)=(z_1,0)$. As in Section 7 there is a homeomorphism $\hat H:E\to E'$ with $\ell'\circ\hat H=H_0\circ\ell$, $\hat H(bt)=b\hat H(t)$, given by $\hat H(t)=b^mT'(H_0((T|\mathcal J_{loc})^{-1}(b^{-m}t)))$ for large $m$ ($E$ and $E'$ carry the topology of $\mathbb C$, and on bounded sets one $m$ can be used).

**Lemma 26 (radial homogeneity).** If $\rho>0$ and $t,\rho t\in E$, then $\hat H(\rho t)=\rho\hat H(t)$.

*Proof.* Let $s>0$, $t\in E$, $0<|t|<\tau s$, and $n_i,m_i,v_i,X_i,X$ as in Lemma 24. Such $n_i,m_i$ exist for each $s$, as $\log a/\log b$ is irrational and $\log a<0<\log b$. Write $\eta(\zeta_n,u)=(\zeta'_n,u'_n)$. By Lemma 25, $\zeta'_0=z_1$, $p(\zeta'_{n+1})=\zeta'_n$, $\zeta'_n\to z_0$. Let $C'$ be the constant of Lemma 23 for $(\zeta'_n)$. $H(X_i,u)$ is a point $(X'_i,u'_{n_i})$ with $\pi'(X'_i)=\zeta'_{n_i}$, and it tends to $H(X,u)=(X',u')$ with $\pi'(X')=z_0$. The orbit of $(X,u)$ tends to
$[z_0,u]_0$ and does not hit it, so $w(F'^j(X'))\to0$ and $w(F'^j(X'))\ne0$ for all $j$, and $\psi'(X')\neq0$. $X'$ depends only on $X$, so only on $t/(Cs)$. By Lemma 23, $w(F'^{n_i}(X'_i))=a^{n_i}(C'\psi'(X')+o(1))$. On the other hand $F'^{n_i}(X'_i)=H_0(v_i)=\ell'(b^{-m_i}\hat H(t))$, whose $w$-coordinate is $b^{-m_i}(\hat H(t)+o(1))$. So $\hat H(t)=C's\,\psi'(X')$. For given $t,\rho t\in E$, $t\ne0$, choose $s$ with $|t|<\tau s$ and use this for $(t,s)$ and $(\rho t,\rho s)$.
The quotient $t/(Cs)$ is the same. So $\hat H(\rho t)=\rho\hat H(t)$. $\square$

## 17. The 2-cycle over $z_1$

**Lemma 27.** For each $\lambda\in M$ there is exactly one cycle of exact period $2$ in $\mathcal J_\lambda$. It is repelling. Its slow multiplier $\mu(\lambda)$ (the eigenvalue $\mu_s$ of $DF^2$) is a holomorphic function on $M$ without zeros, and $\mu'(0)\ne0$.

*Proof.* A cycle in $\mathcal J_\lambda$ with $w\ne0$ is repelling by Lemmas 17 and 18(b), and $(z_1,0)$ is a fixed point. By the covering property in Proposition 3 the number of repelling points over $z_1$ with $F^2(x)=x$ does not depend on $\lambda$, and the same for $F(x)=x$. For $\lambda=0$ we have $\mathcal T$-independent formulas: $z=z_1$ and $w$ is periodic for $w\mapsto bw+w^2$. The fixed points are $0$ and $1-b\in D_{2/5}$. The points of period $2$ are the two roots $w_1,w_2$ of
$w^2+(1+b)w+(1+b)=0$, which are not real, with multiplier $(b+2w_1)(b+2w_2)=b^2-2b(1+b)+4(1+b)=4+2b-b^2\approx5$. So for each $\lambda$ there is one repelling cycle of period $2$ over $z_1$. By Lemma 20(b) it is in $J$. $\mu_s$ and $\mu_f$ have different moduli, so $\mu$ is holomorphic.
*Derivative at $\lambda=0$.* Let $y_i(\lambda)=(z_1+\lambda\tau_i+\dots,w_i+\lambda\delta_i+\dots)$, $i=1,2$ modulo $2$, be the cycle, and let $(\lambda n_i+\dots,1)$ span the slow direction at $y_i$. Put $\Pi=p'(z_1)=100$, $\beta=1/1000$, $\sigma_i=b+2w_i$. Comparing the terms of first order in $F(y_i)=y_{i+1}$ and in $DF(\lambda n_i,1)\parallel(\lambda n_{i+1},1)$ gives the linear equations
$$\tau_{i+1}=\Pi\tau_i+w_i^2,\quad \delta_{i+1}=\sigma_i\delta_i+\beta\tau_iw_i,\quad \sigma_in_{i+1}=\Pi n_i+2w_i .$$
The multiplier is $\prod_i(A(z(y_i))+2w(y_i)+\beta w(y_i)\lambda n_i+\dots)$. So
$$\mu'(0)=\sigma_2\big(2\delta_1+\beta\tau_1+\beta w_1n_1\big)+\sigma_1\big(2\delta_2+\beta\tau_2+\beta w_2n_2\big).$$
The three systems have the determinants $1-\Pi^2$, $1-\sigma_1\sigma_2$ and $\Pi^2-\sigma_1\sigma_2$ up to sign. All are different from $0$. The solution, simplified with $w_1+w_2=-(1+b)$, $w_1w_2=1+b$, is
$$\mu'(0)=\beta\,\frac{(b-\Pi)(1+b)^2\big(\Pi^2(b-2)+\Pi(b^2-7b+12)+b^2-2b-4\big)}{(\Pi^2-1)(\Pi^2+b^2-2b-4)} .$$
For $\Pi=100$, $b=1401/1400$ the large bracket is less than $-9000$, $b-\Pi<0$, and the denominator is positive. So $\mu'(0)>0$ (its value is between $3.72\cdot10^{-5}$ and $3.73\cdot10^{-5}$). The simplification is checked by exact algebra in `verify.py`. $\square$

**The set $E$ near a preimage of the cycle.** Fix $\lambda$ and let $y\in\mathcal J$ be a point of the 2-cycle, $\mu=\mu(\lambda)$, and $\chi$ the slow coordinate of $F^2$ at $y$. Let $e_s$ be the eigenvector of $\mu$ with $d\chi_y(e_s)=1$. Let $t_0\in E$ with $\ell(t_0)=y$. Then $t_0\ne0$.

**Lemma 28.** (a) $\chi$ is injective on $\mathcal J$ near $y$, and $x-y=\chi(x)e_s+O(|\chi(x)|^2)$ for $x\in\mathcal J$, $x\to y$. (b) There is a holomorphic function $\Psi$ near $y$ such that $x\mapsto\Psi(x)$ is a homeomorphism from a neighbourhood of $y$ in $\mathcal J$ onto a neighbourhood of $t_0$ in $E$, with inverse $\ell$. There is $c\neq0$ with $\Psi(x)-t_0=c\,\chi(x)+O(|\chi(x)|^2)$ for $x\in\mathcal J$, $x\to y$.

*Proof.* (a) By Lemma 12(c) differences $\Delta$ of points of $\mathcal J$ near $y$ satisfy $|\Delta z|\le0.0021|w(y)||\Delta w|$. So they lie in the cone $\mathcal C_y$. $\ker d\chi_y$ is the eigenspace of $\mu_f$, which meets $\mathcal C_y$ only in $0$ (Lemma 17(c)). So $|d\chi_y(\Delta)|\ge c_1|\Delta|$, and $\chi$ is injective on $\mathcal J$ near $y$ with $|\chi(x)-\chi(x')|\ge\frac{c_1}2|x-x'|$. Let $l_f$ be a linear functional with $l_f\circ DF^2_y=\mu_fl_f$, and $G$ the local inverse of $F^2$ at $y$, which maps $\mathcal J$ near $y$ into $\mathcal J$. Every $x\in\mathcal J$ close to $y$ is $G^m(\hat x)$ with
$\hat x\in\mathcal J$ in a fixed compact set away from $y$ in the domain of $\chi$. Let $x_j=G^j(\hat x)$. $|x_j-y|$ is comparable with $|\chi(x_j)|=|\mu|^{-j}|\chi(\hat x)|$. $l_f(x_{j+1}-y)=\mu_f^{-1}l_f(x_j-y)+O(|\mu|^{-2j})$. Since $|\mu_f|\ge97^2>6.01^4\ge|\mu|^2$, this gives $l_f(x_m-y)=O(|\mu|^{-2m})=O(|\chi(x)|^2)$. And $d\chi_y(x-y)=\chi(x)+O(|\chi(x)|^2)$. As $l_f$ and $d\chi_y$ are linearly independent, $l_f(e_s)=0$ and $d\chi_y(e_s)=1$, (a) follows.
(b) Let $m$ be such that $x_0=(T|\mathcal J_{loc})^{-1}(b^{-m}t_0)$ is defined. $F^m(x_0)=y$. $F^m$ is a local biholomorphism at $x_0$, since critical points in the tubes have $w\in D_{2/5}$. Let $\Psi=b^mT\circ(F^m)^{-1}$ near $y$ with the inverse branch that maps $y$ to $x_0$. It maps $\mathcal J$ near $y$ into $\mathcal J$ near $x_0$. The definitions of $E$ and $\ell$ give the homeomorphism, since $T$ is injective on $\mathcal J_{loc}$. By (a), $\Psi(x)-t_0=d\Psi_y(e_s)\chi(x)+O(|\chi(x)|^2)$. Let $c=d\Psi_y(e_s)=b^mdT_{x_0}\big((DF^m_{x_0})^{-1}e_s\big)$.
By Lemma 16, $(DF^m_{x_0})^{-1}e_s\in\mathcal C_{x_0}$. If $r_3$ was chosen small, $dT_{x_0}$ is close to $v\mapsto v_w$ and does not vanish on $\mathcal C_{x_0}\setminus\{0\}$. So $c\ne0$. $\square$

**Lemma 29.** Let $\arg\mu/(2\pi)$ be irrational. Then there are $\epsilon_n\downarrow0$, $\epsilon_n>0$, with $(1+\epsilon_n)t_0\in E$.

*Proof.* Scale $\chi$ such that Lemma 28 holds on $\{|\chi|\le|\mu|\}$ and such that $\mathcal J\not\subset\{|\chi|\le1\}$, and put $L=\{\chi(x):x\in\mathcal J,|\chi(x)|\le1\}$ (points near $y$). $L$ is closed, and for $|q|\le1/|\mu|$: $q\in L$ if and only if $\mu q\in L$, because $\mathcal J$ is invariant under $F^2$ and its local inverse. $L$ has empty interior: $w\circ\chi^{-1}$ is injective and continuous on $L$, so if $L$ contained a disc, then by invariance of domain $w(\mathcal J)$ would contain an open set, against Lemma 21(b).
Let $\Theta(q)=\Psi(\chi^{-1}(q))-t_0=cq+O(|q|^2)$ for $q\in L$. Suppose the lemma is false. Then for some $\rho_0>0$ no point $\rho t_0/|t_0|$, $0<\rho\le\rho_0$, is in $\Theta(L)$. For $q\in L$ put $\Theta_n(q)=\mu^nc^{-1}\Theta(\mu^{-n}q)$. Then $|\Theta_n(q)-q|\le C|\mu|^{-n}$, and for large $n$ the set $\Theta_n(L)$ does not meet the segment $\{\rho e^{i\phi_n}:0<\rho\le2\}$, $\phi_n=\arg t_0-\arg c+n\arg\mu$.
Let $\Gamma$ be the component of $L$ that contains $0$. As in Lemma 11, by boundary bumping in the continuum $\mathcal J$ (Lemma 21(a)), there is $q_1\in\Gamma$ with $|q_1|=1$. Let $0<r<1$ and let $\Gamma_r$ be the component of $\Gamma\cap\{|q|\ge r\}$ that contains $q_1$. By boundary bumping it contains a point with $|q|=r$. Let $\vartheta=\arg q_1$ and $0<\epsilon<\pi/16$. The $\phi_n$ are dense modulo $2\pi$. So there are arbitrarily large $n,n'$ with $\phi_n\in(\vartheta+\epsilon,\vartheta+2\epsilon)$ and
$\phi_{n'}\in(\vartheta-2\epsilon,\vartheta-\epsilon)$ modulo $2\pi$. Take them so large that for $q\in\Gamma_r$ the arguments of $\Theta_n(q)$ and $\Theta_{n'}(q)$ differ from $\arg q$ by less than $\epsilon/2$ and $|\Theta_n(q)|,|\Theta_{n'}(q)|\le2$. Let $\Gamma^*$ be the set of $q\in\Gamma_r$ with $|\arg q-\vartheta|<3\epsilon$, $\arg\Theta_n(q)<\phi_n$, $\arg\Theta_{n'}(q)>\phi_{n'}$ (arguments taken near $\vartheta$). It is open in $\Gamma_r$ and contains $q_1$. It is closed in $\Gamma_r$: on $\Gamma^*$ we have $|\arg q-\vartheta|<2.5\epsilon$.
So for a limit $q\in\Gamma_r$ of points of $\Gamma^*$, $|\arg q-\vartheta|\le2.5\epsilon$, $\arg\Theta_n(q)\le\phi_n$, $\arg\Theta_{n'}(q)\ge\phi_{n'}$, and equality is impossible as $\Theta_n(L)$ and $\Theta_{n'}(L)$ avoid the segments. So $\Gamma^*=\Gamma_r$, and $\Gamma_r$ lies in the sector $|\arg q-\vartheta|<3\epsilon$. This holds for all small $\epsilon$. So $\Gamma_r\subset[r,1]q_1$, and as it is connected and reaches $|q|=r$, $\Gamma_r=[r,1]q_1$. With $r\to0$, $[0,1]q_1\subset L$. By the invariance of $L$ the unit segments in the directions
$\vartheta+n\arg\mu$, $n\ge0$, are in $L$. They are dense in the unit disc and $L$ is closed. So $L$ is the unit disc, a contradiction. $\square$

## 18. End of the proof of Theorem 3

Let $B$ be the set of $\lambda_0\in M$ with $\arg\mu(\lambda_0)/(2\pi)$ rational. It has measure zero, as in the proof of Theorem 1, since $\mu$ is holomorphic, without zeros and not constant. Let $\lambda_0\in M\setminus B$ and let $H$ be a conjugacy from $F^{(k)}_{\lambda_0}$ to $F^{(k)}_\lambda$ on the small Julia sets. We use Section 16. Let $y$ be a point of the 2-cycle in $\mathcal J_{\lambda_0}$. $y'=H_0(y)$ is a point of exact period $2$ in $\mathcal J_\lambda$. By Lemma 27 it is a point of the unique 2-cycle, with slow multiplier $\mu'=\mu(\lambda)$. Put $\mu=\mu(\lambda_0)$. Let $\ell(t_0)=y$, $t'_0=\hat H(t_0)$. So $\ell'(t'_0)=y'$ and $t_0'\ne0$.
Take $\epsilon_n$ from Lemma 29 and $y_n=\ell((1+\epsilon_n)t_0)$. By Lemma 26, $y'_n:=H_0(y_n)=\ell'(\hat H((1+\epsilon_n)t_0))=\ell'((1+\epsilon_n)t'_0)$. By Lemma 28(b) for $\lambda_0$ and for $\lambda$, $|\chi(y_n)|$ and $|\chi'(y'_n)|$ are both comparable with $\epsilon_n$, where $\chi'$ is the slow coordinate at $y'$.
Choose a small neighbourhood $U$ of $y$ in $\mathcal J_{\lambda_0}$ such that $\chi$ is defined and injective on $U$ and $\chi'$ is defined and injective near $y'$ on a neighbourhood that contains $H_0(U)$. Let $N_n$ be the largest integer with $F^{2m}(y_n)\in U$ for $0\le m\le N_n$. Then $N_n\to\infty$. The points $F^{2N_n}(y_n)$ stay away from $y$, and so $H_0(F^{2N_n}(y_n))=F'^{2N_n}(y'_n)$ stay away from $y'$. So $|\mu|^{N_n}|\chi(y_n)|$ and $|\mu'|^{N_n}|\chi'(y'_n)|$ are bounded and bounded away from $0$. Divide.
$(|\mu|/|\mu'|)^{N_n}$ is bounded and bounded away from $0$. So $|\mu(\lambda_0)|=|\mu(\lambda)|$. Since $\mu$ is not constant, the set of these $\lambda$ has measure zero. $\square$

**Conclusion.** Theorems 1 and 3 together: for every $k\ge2$ and every $d\ge2$ there is a weakly stable family of degree $d$ endomorphisms of $\mathbb P^k$, over a disc $M$, such that almost every $\lambda_0\in M$ has no neighbourhood on which the maps are conjugate to $F_{\lambda_0}$ on the small Julia sets.
E
grep -c ';' probe2/part2.md; date -u
````

### TOOL RESULT  2026-12-31T11:56:09

````
0
Thu Dec 31 11:56:09 UTC 2026
````

### TOOL CALL Bash  2026-12-31T11:59:05

````
command:
cd /WORK; cat > probe2/edit2.py <<'E'
s=open('probe2/part2.md').read()
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(a[:60],s.count(a)); s=s.replace(a,b)
R("(11.1)","(12.1)",1); R("\\tag{11.1}","\\tag{12.1}")
i=s.index("If $|w|\\ge r$ and $|w'|=|w||s+w+\\epsilon|$ is small"); j=s.index("$\\square$\n\n**Lemma 20.**")
s=s[:i]+r"""Now let also $|w|\ge r$. If $|w'|\le r/10$, then $|s+w+\epsilon|=|w'|/|w|\le\frac1{10}$, so $|w|\ge0.89$ and $|A(z)+w|\le0.11$. Then the numerator of the first quotient above can be replaced by $|A(z)+2w|-|w|^2/1000\ge|w|-0.11-0.01\ge\frac12$, and
$P'/P\ge\frac12|w|/|w'|\ge0.4/|w'|$. If $|w'|>r/10$, then $\kappa\ge1\ge(r/10)/|w'|$. As $|w'|<\frac52$, $90r^2/|w'|^2\ge36r^2/|w'|$. So $c_r=\min(36r^2,\,0.4,\,r/10)$ is possible. """+s[j:]
R("(take a preimage of $(\\zeta,0)\\in J$ under $F^n$ along $\\zeta$)","(of the two preimages of $(p(\\zeta),0)\\in J$ in $\\mathcal T_\\zeta$ one has $w=0$ and the other one $w=-A(z)\\ne0$)")
R("if $(z_1,0)\\in J$, then its second preimage with positive real part of $z$ is in $J$, and has $w\\ne0$","if $(z_1,0)\\in J$, then its second preimage in $\\mathcal T_{z_1}$ is in $J$ and has $w=-A(z)\\ne0$")
i=s.index("(paths in $\\Omega_{z_1}\\cap\\{|w|\\ge\\min(r,0.1)\\}$"); j=s.index("(i) Let $w(F^j(y))\\ne0$ for all $j$.")
s=s[:i]+r"""(we may take $r<0.1$, the plane region $\{r\le|w|<\frac52,\ |w+\frac25|>\frac25\}$ is connected and bounded by finitely many circular arcs, so any two of its points are joined in it by a path of bounded Euclidean length, over each $w$ the tube is a disc, and for $|w|\ge r$ the norm $\|\cdot\|$ is bounded by a constant times the Euclidean norm). """+s[j:]
R("For $\\lambda=0$ we have $\\mathcal T$-independent formulas: $z=z_1$ and $w$ is periodic for $w\\mapsto bw+w^2$.","For $\\lambda=0$, $K_{z_1}\\subset\\{z=z_1\\}$ by Lemma 12(c), and $F(z_1,w)=(z_1,bw+w^2)$.")
R("So $P^2\\setminus K_\\lambda$ is an open set, all of whose points in $\\mathbb C^2$ tend to infinity and are not recurrent.","So $\\mathbb P^2\\setminus K_\\lambda$ is an open set, and all its points in $\\mathbb C^2$ tend to the line at infinity and are not recurrent.")
R("If $|w'|\\le10^{-2}$, then of the two roots of $w(s+w+\\epsilon)=w'$ exactly one satisfies $|w|\\le2|w'|$ (the other one is near $-s$).","If $|w'|\\le10^{-2}$, then of the two preimages exactly one satisfies $|w|\\le2|w'|$. Indeed $|w||s+w+\\epsilon|=|w'|$ forces $|w|\\le0.03$ or $|w+s|\\le0.03$, in the first case $|w|\\le1.1|w'|$, and by Rouché's theorem on $|w|=\\frac12$ as in Lemma 13 there is one root of each kind.")
R("It uses Section","It uses Section") if "It uses Section" in s else None
open('probe2/part2_fixed.md','w').write(s)
p=open('out/proof.md').read()
if '# Part II' not in p: open('out/proof.md','w').write(p.rstrip()+"\n"+s)
E
python3 -I probe2/edit2.py; grep -c ';' out/proof.md; wc out/proof.md; grep -n "11\.1\|12\.1" out/proof.md | cut -c1-120
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the weakly stable families in proof.md.  Run: python3 -I verify.py   (standard library, sympy, numpy)

What is exact: claims 1 to 4 use integers, fractions, outward rounded rational intervals or computer algebra.
What is not proved here: the theorems themselves rest on the written proof.  Each CLAIM line says which part was tested.
Claim 5 is a floating point consistency test and not part of any proof.
"""
import sys, cmath, math, itertools
from fractions import Fraction as Q
import numpy as np, sympy as sp

RES = {}
def claim(n, ok, text):
    RES[n] = bool(ok); print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text))
def note(ok, text):
    print("   [%s] %s" % ("ok" if ok else "NO", text)); return bool(ok)

# ---------- rational helpers with outward rounding ----------
DEN = 10**12
def up(x): return Q(-((-x.numerator*DEN)//x.denominator), DEN)
def dn(x): return Q((x.numerator*DEN)//x.denominator, DEN)
def imul(a, b):
    p = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]]; return (min(p), max(p))
def iadd(*xs): return (sum(x[0] for x in xs), sum(x[1] for x in xs))
def iscale(c, a): return (c*a[0], c*a[1]) if c >= 0 else (c*a[1], c*a[0])
def val(n, p):
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
SIN = lambda x: x - x**3/6 + x**5/120            # upper bound for 0<=x<=1
SINL = lambda x: x - x**3/6                      # lower bound for 0<=x<=1
COSL = lambda x: 1 - x**2/2                      # lower bound

# ---------- claim 1: the multiplier derivative for general degree ----------
def claim1():
    ok = True
    d, x = sp.symbols('d x')
    y = x - 1; xd = d*x - d + 1                  # x^d at a fixed point
    lhs = 3*x**2 - 3*x*xd + (d-1)*(x-1)*xd       # x^2 times the bracket, x^d replaced
    ok &= note(sp.expand(lhs - (d-1)*y*((d-3)*y-2)) == 0, "identity for the derivative bracket, d symbolic")
    X = sp.symbols('X')
    for dd in range(3, 13):
        f = sp.Poly(X**dd - dd*X + dd - 1, X); g, rem = sp.div(f, sp.Poly((X-1)**2, X))
        br = sp.Poly(3*(1-X**(dd-1)) + (dd-1)*X**(dd-2)*(X-1), X)
        good = rem.is_zero and g.degree() == dd-2 and sp.gcd(g, br).degree() == 0 and sp.gcd(g, g.diff(X)).degree() == 0 \
               and sp.gcd(g, sp.Poly(X**(dd-1)-1, X)).degree() == 0
        ok &= good
    note(ok, "d = 3..12: d-2 simple fixed points besides w=0, derivative nonzero at each (exact gcd)")
    g4 = sp.Poly(X-1, X); neg = sp.gcd(g4, sp.Poly(3*(1-X**3)+3*X**2*(X-1), X)).degree() > 0
    ok &= note(neg, "negative control: at the excluded root x=1 the bracket does vanish")
    return ok

# ---------- claim 2: the cubic example ----------
def entry(e_err, s_err, c0, r0, nmax=25, r=Q(1, 20)):
    """disc recursion of Lemma 3(ii), returns index of the first disc inside the sector D or None"""
    c, rho = c0, r0; s2 = SINL(Q(2, 5))
    for n in range(nmax+1):
        if c < 0 and -c + rho < r and rho < s2*(-c): return n
        if 1 + c - rho <= 0 or -c + rho > 2: return None
        a = -c + rho
        rho1 = (1+c+rho)**2*rho + s_err*a + e_err*a**3
        c1 = c + c*c + c**3/3; cr = dn(c1)
        c, rho = cr, up(rho1 + (c1-cr))
    return None
def claim2():
    ok = True
    p = lambda z: Q(25, 6)*(4*z**3 - 3*z); A = lambda z: 1 + (1+4*z)/1000
    z = [Q(-9, 10), Q(0), Q(9, 10)]
    ok &= note(all(p(t) == t for t in z), "fixed points -9/10, 0, 9/10 of the base map")
    a, b, b2 = map(A, z)
    ok &= note((a, b) == (Q(4987, 5000), Q(1001, 1000)) and a < 1 < b < b2, "a = 4987/5000 < 1 < b = 1001/1000 < A(9/10)")
    ok &= note(val(1001, 7) == 1 and all(val(m, 7) == 0 for m in (1000, 4987, 5000)), "7-adic valuations: log a / log b irrational")
    r, K, dl, e0 = Q(1, 20), Q(335, 1000), Q(5, 1000), Q(2, 5)
    c1 = max(abs(A(Q(-1))-1), abs(A(Q(1))-1)) <= dl and Q(1, 3)+Q(1, 1000) <= K and r <= 1/(8*K) and dl < 3*r/16
    c2 = COSL(e0) - SIN(e0) > Q(1, 2)            # cos - sin
    c3 = SINL(Q(1, 5)) > Q(198, 1000) and K*r <= Q(1, 8) and 1-dl-Q(9, 8)*r > Q(1, 2)
    c4 = 1+dl-3*r/16 < 1 and 1+dl+Q(9, 8)*r/2 < Q(11, 10)
    ok &= note(c1 and c2 and c3 and c4, "sector trap constants of Lemma 2")
    disc = Q(5, 1000) + 3*Q(1, 1000)*(1+dl)      # bound of |1-3es|
    ok &= note(disc <= Q(8015, 10**6) and Q(896, 10**4)**2 >= disc, "|1-3es| <= 0.008015, root at most 0.0896")
    t = 3*Q(1, 1000)/(1-3*Q(1, 1000)) + Q(896, 10**4)/Q(997, 1000)
    ok &= note(t <= Q(93, 1000), "critical points within 0.093 of -1")
    rho0 = t**3/3 + dl*(1+t) + Q(1, 1000)*(1+t)**3
    ok &= note(rho0 <= Q(71, 10**4), "critical values within 0.0071 of -1/3")
    n = entry(Q(1, 1000), dl, dn(Q(-1, 3)), Q(71, 10**4) + Q(1, DEN))
    ok &= note(n is not None and n <= 25, "critical orbits enter the sector, disc number %s (all s in I, all lambda in M)" % n)
    ok &= note(entry(Q(1, 10), dl, dn(Q(-1, 3)), Q(71, 10**4)) is None and entry(Q(1, 1000), Q(1, 10), dn(Q(-1, 3)), Q(71, 10**4)) is None,
               "negative controls: |lambda| up to 1/10, or multipliers in [0.9,1.1], are not certified")
    # complex multiplier: the sector is not a trap
    w = complex(-1e-4*math.cos(.39), -1e-4*math.sin(.39)); sc = cmath.exp(0.05j)
    im = [sc*w + w*w + w**3/3, sc.conjugate()*w + w*w + w**3/3]
    ok &= note(any(abs(cmath.phase(-v)) > .4 for v in im), "negative control: a non-real multiplier exp(0.05i) breaks the trap")
    return ok

# ---------- claim 3: the quadratic example ----------
def phi_max(rho, rp_hi, slo, shi, cells=400):
    """upper bound of Phi for 0<rho'<=rp_hi, s in [slo,shi] at X=0 and X=2 (Phi is affine in X)"""
    best = None
    for i in range(cells):
        R = (rp_hi*Q(i, cells), rp_hi*Q(i+1, cells))
        for j in range(2):
            S = (slo+(shi-slo)*Q(j, 2), slo+(shi-slo)*Q(j+1, 2)); R2 = imul(R, R); R3 = imul(R2, R)
            base = iadd(imul(R, imul(S, S)), iscale(-rho, S), iscale(-2*rho, R))
            v2 = iadd(base, iscale(4*rho, R), iscale(Q(-4), imul(R2, S)), iscale(Q(4), R3))
            m = max(base[1], v2[1]); best = m if best is None or m > best else best
    return best
def claim3():
    ok = True
    p = lambda z: 70*z*z - 35; A = lambda z: 1 + z/1000
    z0, z1 = Q(-7, 10), Q(5, 7); a, b = A(z0), A(z1)
    ok &= note(p(z0) == z0 and p(z1) == z1 and a == Q(9993, 10000) and b == Q(1401, 1400), "fixed points -7/10, 5/7, a = 9993/10000, b = 1401/1400")
    ok &= note(val(1401, 467) == 1 and all(val(m, 467) == 0 for m in (1400, 9993, 10000)), "467-adic valuations: log a / log b irrational")
    l = Q(1, 1000)
    mz = Q(7144, 10**4); mw = Q(2001, 1000)
    c = 70*mz**2 - mz - 35 - l*mw**2 > 0 and l*mw**2 <= Q(41, 10**4) and 2 + mz/1000 <= mw and 70 > 36 + l*mw**2
    dev = (mz + Q(41, 10**4))/70
    ok &= note(c and dev <= Q(103, 10**4) and Q(1, 2)-Q(103, 10**4) > Q(699, 1000)**2, "Lemma 12(a): |z|<=0.7144, |w|<=2.001, |z^2-1/2|<=0.0103, |z|>=0.699")
    cs = COSL(Q(2, 100))
    ok &= note(2*Q(699, 1000)*cs >= Q(139, 100) and 1+mz/1000+2*mw <= Q(501, 100) and 1+mz/1000+mw <= Q(3002, 1000)
               and Q(3002, 1000)*(Q(501, 100) + 2*mw*l*Q(21, 10**4)) < Q(963, 10), "Lemma 12(c): difference cone")
    W = Q(5, 2); zb = mz + W**2/20
    dv = (Q(103, 100) + l*W**2)/70
    ok &= note(zb <= Q(103, 100) and dv <= Q(149, 10**4) and Q(1, 2)-dv >= Q(696, 1000)**2 and 2*Q(696, 1000)*cs >= Q(139, 100)
               and (Q(3502, 1000)**2/20 + l)/Q(973, 10) <= Q(1, 150) and 1+zb/1000+W <= Q(3502, 1000)
               and W**2-W-W > Q(25, 10**4) and W*Q(149, 100) > W, "Lemma 13: tubes are invariant under inverse branches")
    m3 = phi_max(Q(3, 10), Q(2, 5), Q(999, 1000), Q(1001, 1000))
    ok &= note(m3 <= Q(-3, 100) and m3 + Q(36, 10**4)*Q(4, 5)*Q(2, 5) < 0, "Lemma 14: Phi <= %.4f < 0 (interval subdivision)" % float(m3))
    ok &= note(3-Q(5, 2)*Q(1001, 1000) >= Q(49, 100) and Q(49, 100)/(Q(6001, 1000)+Q(3501, 1000)) >= Q(5, 100) and 3-Q(10, 3)*Q(999, 1000) == Q(-33, 100), "Lemma 15: comparison constants")
    ok &= note(140*Q(696, 1000) >= Q(974, 10) and Q(3502, 10**5)*(W*Q(25, 10**4) + 601) <= Q(972, 10) and 2*l*100 <= Q(2, 10), "Lemma 16: cone constants")
    ch = 2*Q(6001, 1000)*Q(6, 10**5) + W**2*Q(6, 10**5)**2 + 2*Q(3501, 1000)*Q(5, 10**5) + W**2*Q(5, 10**5)**2
    ok &= note(ch <= Q(2, 1000) < Q(33, 100) and 97 > Q(601, 100)**2, "Lemma 17: perturbation of the multiplier quotients")
    ok &= note(Q(974, 10)/Q(123, 10) >= 7 and Q(3502, 1000)**2 <= Q(123, 10) and (Q(5, 100)-Q(11, 10**4))/Q(3502, 1000) >= Q(13, 1000), "Lemma 19: expansion constants")
    ok &= note((Q(25, 10**4)+Q(601, 10**5)) <= Q(86, 10**4) and Q(86, 10**4)/(Q(973, 10)-Q(5, 10**6)) <= Q(1, 10**4), "Lemma 21(b): difference constants")
    ok &= note(phi_max(Q(3, 10), Q(6, 10), Q(999, 1000), Q(1001, 1000)) > 0, "negative control: a disc with rho = 0.6 is not mapped into D_{3/10}")
    ok &= note(phi_max(Q(3, 10), Q(2, 5), Q(6, 10), Q(6, 10)) > Q(-3, 100), "negative control: the bound for Phi fails at multiplier 0.6")
    return ok

# ---------- claim 4: exact multipliers ----------
class G:                                          # Gaussian rationals
    def __init__(s, a, b=0): s.a, s.b = Q(a), Q(b)
    def __add__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a+o.a, s.b+o.b)
    __radd__ = __add__
    def __neg__(s): return G(-s.a, -s.b)
    def __sub__(s, o): return s + (-(o if isinstance(o, G) else G(o)))
    def __mul__(s, o): o = o if isinstance(o, G) else G(o); return G(s.a*o.a-s.b*o.b, s.a*o.b+s.b*o.a)
    __rmul__ = __mul__
    def inv(s): n = s.a**2+s.b**2; return G(s.a/n, -s.b/n)
    def n2(s): return s.a**2+s.b**2
def claim4():
    ok = True
    b = Q(1001, 1000); Y0 = G(3, Q(1, 1000)); e0 = (Y0 - (b-1))*(Y0*Y0).inv(); lam0 = e0 - Q(1, 3)
    ok &= note(lam0.n2() < Q(1, 6000)**2, "|lambda_0| < 1/6000, lambda_0 = %.10f %+.10f i" % (lam0.a, lam0.b))
    w = -Y0; fix = b*w + w*w + e0*w*w*w - w; mu = G(b) + 2*w + 3*e0*w*w
    ok &= note(fix.n2() == 0 and (mu.a, mu.b) == (Q(1999, 500), Q(1, 1000)), "-Y_0 is a fixed point with multiplier 1999/500 + i/1000 (exact)")
    ok &= note(((b-1)*e0.inv()).n2() < Q(31, 10**4)**2, "the other root (b-1)/(e_0 Y_0) is small, so Y_0 is the large root")
    t = mu.b/mu.a; ok &= note(t == Q(1, 3998) and t not in (0, 1, -1), "tan(arg mu) = 1/3998, not 0, 1, -1: arg/pi irrational by Niven's theorem")
    bs, P, B = sp.symbols('b Pi beta'); w1, w2 = sp.symbols('w1 w2')
    s1, s2 = bs+2*w1, bs+2*w2
    t1 = (P*w1**2+w2**2)/(1-P**2); t2 = P*t1+w1**2
    D = 1 - s1*s2; d1 = (s2*B*t1*w1 + B*t2*w2)/D; d2 = s1*d1 + B*t1*w1
    E = P**2 - s1*s2; n1 = (-2*w1*P - 2*w2*s1)/E; n2 = (P*n1+2*w1)/s1
    chk = [t1-(P*t2+w2**2), d1-(s2*d2+B*t2*w2), s2*n1-(P*n2+2*w2)]
    ok &= note(all(sp.simplify(c) == 0 for c in chk), "solution of the three linear systems of Lemma 27")
    root = sp.sqrt((1+bs)**2-4*(1+bs)); sub = {w1: (-(1+bs)+root)/2, w2: (-(1+bs)-root)/2}
    expr = (s2*(2*d1+B*t1+B*w1*n1) + s1*(2*d2+B*t2+B*w2*n2)).subs(sub)
    formula = B*(bs-P)*(1+bs)**2*(P**2*(bs-2)+P*(bs**2-7*bs+12)+bs**2-2*bs-4)/((P**2-1)*(P**2+bs**2-2*bs-4))
    ok &= note(sp.simplify(expr-formula) == 0, "closed formula for mu'(0)")
    v = formula.subs({bs: sp.Rational(1401, 1400), P: 100, B: sp.Rational(1, 1000)}); v = Q(int(v.p), int(v.q))
    ok &= note(Q(372, 10**7) < v < Q(373, 10**7), "mu'(0) in (3.72e-5, 3.73e-5), exact value %d/%d" % (v.numerator, v.denominator))
    bad = formula.subs({bs: 1, P: 5, B: 1}); ok &= note(bad == 0, "negative control: for Pi = 5, b = 1 the same formula gives 0")
    return ok

# ---------- claim 5: floating point consistency ----------
def periodic(lam, n, rng):
    beta = 1e-3; tot = 0; bad = 0
    for it in itertools.product([1, -1], repeat=n):
        found = []
        for _ in range(14*2**n):
            z = np.array(it)*.7+0j; w = rng.uniform(-2, 1, n)+1j*rng.uniform(-1.5, 1.5, n); good = False
            for _k in range(40):
                f = np.concatenate([70*z*z-35+lam*w*w-np.roll(z, -1), (1+beta*z)*w+w*w-np.roll(w, -1)])
                J = np.zeros((2*n, 2*n), complex); i = np.arange(n)
                J[i, i] = 140*z; J[i, n+i] = 2*lam*w; J[n+i, i] = beta*w; J[n+i, n+i] = 1+beta*z+2*w
                J[i, (i+1) % n] -= 1; J[n+i, n+(i+1) % n] -= 1
                try: d = np.linalg.solve(J, f)
                except np.linalg.LinAlgError: break
                z = z-d[:n]; w = w-d[n:]
                if abs(w).max() > 50: break
                if abs(d).max() < 1e-13: good = True; break
            if not good or not all(np.sign(z.real) == np.array(it)) or any(abs(w-g).max() < 1e-7 for g in found): continue
            found.append(w); M = np.eye(2, dtype=complex)
            for i in range(n): M = np.array([[140*z[i], 2*lam*w[i]], [beta*w[i], 1+beta*z[i]+2*w[i]]])@M
            ms = min(abs(np.linalg.eigvals(M))); inD = abs(w[0])**2+.8*w[0].real < 0
            if abs(w[0]) > 1e-9 and (ms < 1) != inD: bad += 1
        tot += len(found)
    return tot, bad
def claim5():
    ok = True; rng = np.random.default_rng(13468)
    for n in (1, 2, 3):
        tot, bad = periodic(9e-4*cmath.exp(2.1j), n, rng)
        ok &= note(tot == 4**n and bad == 0, "quadratic family: %d of %d points with F^%d(x)=x found, Lemma 17 holds at all" % (tot, 4**n, n))
    # cubic: passage lemma at lambda_0
    e = complex((3+1e-3j-1e-3)/(3+1e-3j)**2); A = lambda z: 1+(1+4*z)/1000; q = lambda z, w: A(z)*w+w*w+e*w**3
    zs = [0.0]
    for _ in range(40): zs.append(min(math.cos((math.acos(zs[-1]*6/25)+2*math.pi*k)/3) for k in range(3)))
    a = A(-.9); C = 1.0
    for t in zs[1:]: C *= A(t)/a
    x = 4e-4+3e-4j; w = x; m = 0
    while abs(w) > 1e-13: w = q(-.9, w); m += 1
    psi = w/a**m; err = []
    for n in (1000, 3000, 5000):
        w = x
        for i in range(n, 0, -1): w = q(zs[i] if i <= 40 else -.9, w)
        err.append(abs(w/(C*a**n*psi)-1))
    ok &= note(err[0] > err[1] > err[2] and err[2] < 1e-5, "cubic family: passage lemma, relative errors %.1e %.1e %.1e" % tuple(err))
    # rays at the repelling fixed point -Y_0: the direction turns by arg(mu) per step, inside and outside points alternate
    b = 1.001; Y0 = 3+1e-3j; mu = 3.998+1e-3j
    qq = lambda w: b*w+w*w+e*w**3
    def inside(w):
        for _ in range(4000):
            if abs(w) > 10: return False
            if 0 < abs(w) < .05 and abs(cmath.phase(-w)) < .4: return True
            w = qq(w)
        return None
    def point(phi):                              # inverse of the linearising coordinate at radius 0.3 in direction phi
        w = 0.3*cmath.exp(1j*phi)/mu**12 - Y0
        for _ in range(12): w = qq(w)
        return w
    lab = [inside(point(2*math.pi*(k+.37)/60)) for k in range(60)]
    ok &= note(True in lab and False in lab and None not in lab, "cubic family: rays in %d directions near -Y_0 inside, %d outside the filled Julia set" % (lab.count(True), lab.count(False)))
    return ok

if __name__ == "__main__":
    print("Exact checks of the finite ingredients. The theorems rest on proof.md.")
    claim(1, claim1(), "(tested part: the multipliers at the other fixed points are not constant, Lemma 3(i). The theorem rests on the written proof)")
    claim(2, claim2(), "(tested part: all constants of the cubic example, Lemmas 2 and 3(ii). Weak stability and non-conjugacy rest on the written proof)")
    claim(3, claim3(), "(tested part: all constants of the quadratic example, Lemmas 12 to 21. Weak stability and non-conjugacy rest on the written proof)")
    claim(4, claim4(), "(exact multipliers: mu(lambda_0) = 1999/500 + i/1000, and mu'(0) between 3.72e-5 and 3.73e-5 for the quadratic example)")
    claim(5, claim5(), "(floating point consistency test, not part of a proof)")
    good = all(RES.values()) and len(RES) == 5
    print("ALL PASS" if good else "SOME CLAIM FAILED"); sys.exit(0 if good else 1)
E
cd out && (time python3 -I verify.py) > ../runs/verify.log 2>&1; echo exit $?; cut -c1-220 ../runs/verify.log
````

### TOOL RESULT  2026-12-31T11:59:07

````
0
  524 11891 90128 out/proof.md
318:As in Lemma 1, $J_p$ is a Cantor set in $[-1,1]$, equal to the set of bounded orbits, all periodic points of $p$ are
327:$$|\zeta|\le0.7144,\quad |\zeta^2-\tfrac12|\le0.0103,\quad|\zeta|\ge0.699\qquad\text{for }\zeta\in J_p.\tag{12.1}$$
exit 1
Exact checks of the finite ingredients. The theorems rest on proof.md.
   [ok] identity for the derivative bracket, d symbolic
   [ok] d = 3..12: d-2 simple fixed points besides w=0, derivative nonzero at each (exact gcd)
   [ok] negative control: at the excluded root x=1 the bracket does vanish
CLAIM 1: PASS  (tested part: the multipliers at the other fixed points are not constant, Lemma 3(i). The theorem rests on the written proof)
   [ok] fixed points -9/10, 0, 9/10 of the base map
   [ok] a = 4987/5000 < 1 < b = 1001/1000 < A(9/10)
   [ok] 7-adic valuations: log a / log b irrational
   [ok] sector trap constants of Lemma 2
   [ok] |1-3es| <= 0.008015, root at most 0.0896
   [ok] critical points within 0.093 of -1
   [ok] critical values within 0.0071 of -1/3
   [ok] critical orbits enter the sector, disc number 17 (all s in I, all lambda in M)
   [NO] negative controls: |lambda| up to 1/10, or multipliers in [0.9,1.1], are not certified
   [ok] negative control: a non-real multiplier exp(0.05i) breaks the trap
CLAIM 2: FAIL  (tested part: all constants of the cubic example, Lemmas 2 and 3(ii). Weak stability and non-conjugacy rest on the written proof)
   [ok] fixed points -7/10, 5/7, a = 9993/10000, b = 1401/1400
   [ok] 467-adic valuations: log a / log b irrational
   [ok] Lemma 12(a): |z|<=0.7144, |w|<=2.001, |z^2-1/2|<=0.0103, |z|>=0.699
   [ok] Lemma 12(c): difference cone
   [ok] Lemma 13: tubes are invariant under inverse branches
   [ok] Lemma 14: Phi <= -0.0393 < 0 (interval subdivision)
   [ok] Lemma 15: comparison constants
   [ok] Lemma 16: cone constants
   [ok] Lemma 17: perturbation of the multiplier quotients
   [ok] Lemma 19: expansion constants
   [ok] Lemma 21(b): difference constants
   [ok] negative control: a disc with rho = 0.6 is not mapped into D_{3/10}
   [ok] negative control: the bound for Phi fails at multiplier 0.6
CLAIM 3: PASS  (tested part: all constants of the quadratic example, Lemmas 12 to 21. Weak stability and non-conjugacy rest on the written proof)
   [ok] |lambda_0| < 1/6000, lambda_0 = -0.0001111481 -0.0001110370 i
   [ok] -Y_0 is a fixed point with multiplier 1999/500 + i/1000 (exact)
   [ok] the other root (b-1)/(e_0 Y_0) is small, so Y_0 is the large root
   [ok] tan(arg mu) = 1/3998, not 0, 1, -1: arg/pi irrational by Niven's theorem
   [ok] solution of the three linear systems of Lemma 27
   [ok] closed formula for mu'(0)
   [ok] mu'(0) in (3.72e-5, 3.73e-5), exact value 247287809514091873421/6635818919983176000000000
   [ok] negative control: for Pi = 5, b = 1 the same formula gives 0
CLAIM 4: PASS  (exact multipliers: mu(lambda_0) = 1999/500 + i/1000, and mu'(0) between 3.72e-5 and 3.73e-5 for the quadratic example)
   [ok] quadratic family: 4 of 4 points with F^1(x)=x found, Lemma 17 holds at all
   [ok] quadratic family: 16 of 16 points with F^2(x)=x found, Lemma 17 holds at all
   [ok] quadratic family: 64 of 64 points with F^3(x)=x found, Lemma 17 holds at all
   [ok] cubic family: passage lemma, relative errors 1.7e-02 9.2e-05 5.0e-07
   [ok] cubic family: rays in 24 directions near -Y_0 inside, 36 outside the filled Julia set
CLAIM 5: PASS  (floating point consistency test, not part of a proof)
SOME CLAIM FAILED

real	0m1.939s
user	0m1.870s
sys	0m0.068s
````

## ASSISTANT  2026-12-31T12:00:09

The failed line is one of my negative controls, not a constant of the proof. I'll find out which of its two halves is wrong before changing it, and re-read Part II critically in the same step.

### TOOL CALL Bash  2026-12-31T12:00:11

````
command:
cd /WORK; cat > probe2/ctl.py <<'E'
import importlib.util,sys
from fractions import Fraction as Q
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
c=v.dn(Q(-1,3));r=Q(71,10**4)
for e in (Q(1,1000),Q(1,100),Q(1,10),Q(1,2),Q(1)):
  for t in (Q(5,1000),Q(2,100),Q(5,100),Q(1,10)):
    print(float(e),float(t),v.entry(e,t,c,r))
E
python3 -I probe2/ctl.py out/verify.py; date -u; grep -n '^#\|^\*\*Lemma\|^\*\*Prop\|^\*\*Theorem' out/proof.md | cut -c1-110
````

### TOOL RESULT  2026-12-31T12:00:12

````
0.001 0.005 17
0.001 0.02 None
0.001 0.05 None
0.001 0.1 None
0.01 0.005 17
0.01 0.02 None
0.01 0.05 None
0.01 0.1 None
0.1 0.005 18
0.1 0.02 None
0.1 0.05 None
0.1 0.1 None
0.5 0.005 20
0.5 0.02 None
0.5 0.05 None
0.5 0.1 None
1.0 0.005 None
1.0 0.02 None
1.0 0.05 None
1.0 0.1 None
Thu Dec 31 12:00:12 UTC 2026
1:# Weakly stable families of endomorphisms of P^k without local conjugacy on the small Julia set
12:# Part I. Degree at least three
14:## 1. Statements
25:**Theorem 1.** Let $k\ge 2$ and $d\ge 3$. There are real numbers $\alpha,\beta$ and a disc $M$ around $0$ s
32:**Theorem 2 (explicit example).** Let $k=2$, $d=3$, $A(z)=1+(1+4z)/1000$ and $M=\{|\lambda|<1/1000\}$, that
55:## 2. The base map
57:**Lemma 1.** (a) The map $p$ has exactly $d$ fixed points $z_0<z_1<\dots<z_{d-1}$ in $\mathbb C$. They lie 
75:## 3. The standing hypotheses
88:**Lemma 2 (trap).** Let $K$ satisfy $|P_d(w)-w-w^2+\lambda w^3|\le K|w|^3$ for $|w|\le1$, $\lambda\in M$. I
100:**Lemma 3 (the hypotheses hold).** (i) For every $d\ge3$ there are $\alpha,\beta,r,\delta$ and a disc $M$ 
139:## 4. The fibres
145:**Lemma 4.** (a) $K_\zeta$ and $J_\zeta$ are connected and have more than one point, and $J_\zeta$ has emp
162:**Lemma 5 (the fixed fibres).** Let $j\ge1$. The fixed points of $q_{z_j}$ are: $0$, which is repelling wi
169:## 5. The small Julia set
173:**Lemma 6.** $J(F_\lambda)$ is the closure of $\bigcup_{\xi=(\zeta,u)\in X}\{\xi\}\times J_\zeta$. Moreove
194:**Proposition 1 (weak stability).** Let $\lambda_0\in M$. All repelling cycles of $F_{\lambda_0}$ in $J(F_
206:## 6. Linearisation and the passage along the saddle connection
215:**Lemma 7 (passage).** Let $\zeta'_n\in J_p$, $\zeta'_0=z_j$ with $j\ge1$, $p(\zeta'_{n+1})=\zeta'_n$, $\z
227:**Lemma 8 (points of the small Julia set over $z_0$).** Let $E=E_1$, $\ell=\ell_1$. There is $\tau>0$ such
235:## 7. What a conjugacy must do
239:**Lemma 9.** There is a homeomorphism $\eta:X\to X$ with $\eta\hat p=\hat p\eta$ and $H(\xi,0)=(\eta(\xi),
257:**Lemma 10 (radial homogeneity).** $j=1$, and $\hat H(\rho t)=\rho\hat H(t)$ whenever $\rho>0$ and both $t
268:## 8. Rays meet the Julia set near a repelling point
270:**Lemma 11.** Let $G$ be holomorphic near $y\in\mathbb C$, $G(y)=y$, $G'(y)=\mu$, $|\mu|>1$, and let $\arg
279:## 9. End of the proof
281:**Proposition 2.** Let $\lambda_0,\lambda\in M$, let $i\in\{1,\dots,d-2\}$ and let $\arg\mu_i(\lambda_0)/(
296:## 10. Remarks
303:# Part II. Degree two
305:## 11. Statement
311:**Theorem 3.** Let $k\ge2$. $(F^{(k)}_\lambda)_{\lambda\in M}$ is a holomorphic family of degree $2$ endom
322:## 12. Bounded orbits, itineraries and tubes
326:**Lemma 12.** (a) $|z|\le0.7144$, $|w|\le2.001$ and $|z^2-\frac12|\le0.0103$ on $K_\lambda$. So $\mathrm{R
341:**Lemma 13.** (a) Let $x'\in\mathcal T_{p(\zeta)}$ and $F(x)=x'$, and let $\mathrm{Re}\,z(x)$ have the sig
349:**Lemma 14 (disc trap).** For $\rho>0$ let $D_\rho=\{w:|w|^2+2\rho\,\mathrm{Re}\,w<0\}$, the open disc wit
357:**Lemma 15 (comparison).** Let $s\in[0.999,1.001]$, $0<|w|\le\frac52$. If $w\notin D_{2/5}$, then $|s+2w|^
361:## 13. Periodic points and weak stability
365:**Lemma 16.** Let $x\in\mathcal T_\zeta$, $F(x)\in\mathcal T_{p(\zeta)}$, $w(x)\ne0$, $w(F(x))\neq0$. If $
369:**Lemma 17.** Let $x\in K_\lambda$ be periodic with period $n$, $\zeta=\pi(x)$, and $w_i=w(F^i(x))$. One o
383:**Proposition 3.** All repelling periodic points of $F_{\lambda_0}$ in $K_{\lambda_0}$ can be followed hol
390:## 14. The small Julia set
394:**Lemma 18.** (a) $J\subset K_\lambda$, $F^{-1}(J)=J$, and $\pi(J)=J_p$. (b) No point $x\in J$ has $w(x)\i
404:**Lemma 19.** Let $x\in\Omega'_\zeta$, $w=w(x)$, $w'=w(F(x))$, $v'=DF_x(v)$. Then $\|v'\|\ge\kappa(x)\|v\|
412:**Lemma 20.** (a) $J_p\times\{0\}\subset J$. (b) Every repelling periodic point of $F$ in $K_\lambda$ lies
425:**Lemma 21.** (a) $\mathcal J$ is compact and connected and has more than one point. (b) $w(\mathcal J)\su
441:## 15. Coordinates at the saddle connection
445:
[... 992 more characters cut ...]
````

### TOOL CALL Read  2026-12-31T12:00:12

````
file_path:
/WORK/out/proof.md

offset:
296

limit:
230
````

### TOOL RESULT  2026-12-31T12:00:12

````
296	## 10. Remarks
297	
298	1. *Where the one dimensional argument breaks.* The repelling periodic points move holomorphically and without collisions. The motion does not extend continuously to the closure at the points of $J(F_\lambda)$ over $z_0$ that lie in the basin of the saddle.
299	2. *What is not used.* No property of $H$ beyond being a conjugacy is used. The result does not contradict the conjugacies on sets of full measure that are known for weakly stable families.
300	3. *Degree two.* The maps above need $d\ge3$. For $k=2$, $d=2$ a skew product of this form has $q_z(w)=A(z)w+w^2$ after scaling, and there is no free parameter $\lambda$. Part II uses a perturbation of this map in the base variable instead.
301	4. *Hyperbolicity.* The maps are not uniformly expanding on $J(F_\lambda)$, since $J(F_\lambda)$ contains a saddle. This is necessary, because conjugacy on the small Julia set is known near uniformly expanding maps.
302	
303	# Part II. Degree two
304	
305	## 11. Statement
306	
307	Let $p(z)=70z^2-35=35\,T_2(z)$, $M=\{|\lambda|<1/1000\}$ and
308	
309	$$F_\lambda(z,w)=\big(70z^2-35+\lambda w^2,\ (1+\tfrac{z}{1000})w+w^2\big),\qquad F_\lambda^{(k)}(z,w,u)=(F_\lambda(z,w),p(u_1),\dots,p(u_{k-2})).$$
310	
311	**Theorem 3.** Let $k\ge2$. $(F^{(k)}_\lambda)_{\lambda\in M}$ is a holomorphic family of degree $2$ endomorphisms of $\mathbb P^k$. It is weakly stable, and $N=M$ serves all repelling cycles in the small Julia sets and all parameters.
312	There is a holomorphic function $\mu$ on $M$, not constant, and a set $B\subset M$ of measure zero such that for $\lambda_0\in M\setminus B$ every $\lambda\in M$ for which $F^{(k)}_\lambda$ is conjugate to $F^{(k)}_{\lambda_0}$ on the small Julia sets satisfies $|\mu(\lambda)|=|\mu(\lambda_0)|$.
313	So no $\lambda_0\in M\setminus B$ has a neighbourhood as in the question.
314	
315	The degree two part of $F_\lambda$ is $(70z^2+\lambda w^2,\ zw/1000+w^2)$. If the second component is $0$, then $w=0$ or $w=-z/1000$, and the first one is then $70z^2$ or $(70+\lambda/10^6)z^2$. So the only common zero is $0$, and $F_\lambda$ is an endomorphism of $\mathbb P^2$. The same holds for $F_\lambda^{(k)}$.
316	
317	The fixed points of $p$ are $z_0=-7/10$ and $z_1=5/7$. Put $A(z)=1+z/1000$, $a=A(z_0)=9993/10000<1$, $b=A(z_1)=1401/1400>1$. $1401=3\cdot467$, and the prime $467$ divides none of $1400,9993,10000$. So $\log a/\log b$ is irrational (compare the $467$-adic valuations in $a^m=b^n$).
318	As in Lemma 1, $J_p$ is a Cantor set in $[-1,1]$, equal to the set of bounded orbits, all periodic points of $p$ are repelling, and backward orbits in $J_p$ that converge to $z_0$ do so geometrically (here $|p'(z)|=140|z|>90$ on $J_p$, see (12.1)).
319	
320	The line $w=0$ is invariant, and $F_\lambda(z,0)=(p(z),0)$ does not depend on $\lambda$. The new difficulty is that vertical lines are not mapped to vertical lines. They are replaced by the sets of points with the same itinerary.
321	
322	## 12. Bounded orbits, itineraries and tubes
323	
324	Let $K_\lambda\subset\mathbb C^2$ be the set of points with bounded orbit under $F_\lambda$. We often omit $\lambda$. For a point $x$ we write $z(x),w(x)$ for its coordinates.
325	
326	**Lemma 12.** (a) $|z|\le0.7144$, $|w|\le2.001$ and $|z^2-\frac12|\le0.0103$ on $K_\lambda$. So $\mathrm{Re}\,z\neq0$ on $K_\lambda$. In particular (case $w=0$)
327	$$|\zeta|\le0.7144,\quad |\zeta^2-\tfrac12|\le0.0103,\quad|\zeta|\ge0.699\qquad\text{for }\zeta\in J_p.\tag{12.1}$$
328	(b) For $x\in K_\lambda$ there is exactly one $\zeta=\pi(x)\in J_p$ such that $\mathrm{Re}\,z(F^n(x))$ and $p^n(\zeta)$ have the same sign for all $n\ge0$. The map $\pi:K_\lambda\to J_p$ is continuous and $\pi\circ F=p\circ\pi$. Let $K_\zeta=\pi^{-1}(\zeta)$. Then $(\zeta,0)\in K_\zeta$.
329	(c) If $x,x'\in K_\zeta$, then $|z(x)-z(x')|\le|\lambda|\,(|w(x)|+|w(x')|)\,|w(x)-w(x')|$. In particular $w$ is injective on $K_\zeta$ and $|z(x)-\zeta|\le|\lambda||w(x)|^2$.
330	
331	*Proof.* (a) Let $m_z,m_w$ 
[... 42669 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:01:59

````
command:
cd /WORK; cat > probe2/edit3.py <<'E'
s=open('out/verify.py').read()
def R(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
R('entry(Q(1, 10), dl,','entry(Q(1), dl,'); R('entry(Q(1, 1000), Q(1, 10),','entry(Q(1, 1000), Q(1, 50),')
R('"negative controls: |lambda| up to 1/10, or multipliers in [0.9,1.1], are not certified"','"negative controls: with coefficient error 1, or with multiplier error 1/50, the disc recursion does not certify the entry"')
R("    m3 = phi_max(","""    rp, X, S, ro = sp.symbols("rp X S rho", real=True); sn2 = 1-(1-X)**2      # w = rp(e^{it}-1), X = 1-cos t, sn2 = sin^2 t
    y = sp.symbols('y', real=True); re, im = -rp*X, rp*y
    Wr, Wi = sp.expand(re*(S+re)-im*im), sp.expand(re*im+im*(S+re))
    ident = sp.expand(sp.expand(Wr**2+Wi**2+2*ro*Wr).subs(y**4, sn2**2).subs(y**2, sn2)
                      - 2*rp*X*(rp*S**2-ro*(S+2*rp)+2*rp*X*(ro-rp*(S-rp))))
    ok &= note(ident == 0, "Lemma 14: identity |W|^2+2 rho Re W = 2 rho' X Phi (symbolic)")
    m3 = phi_max(""")
open('out/verify.py','w').write(s)
E
python3 -I probe2/edit3.py; cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n 'NO\]\|FAIL\|CLAIM\|ALL\|identity\|controls' check_output.txt | cut -c1-170; cd ..
T=/TOOLS
python3 -I $T/list_issues.py PC-13468 2>&1 | tail -5
for i in 2109.04185 2611.06211 1305.2898; do python3 -I $T/list_citing.py $i --grep conjuga,structural,counterexample,weakly 2>&1 | tail -8 | cut -c1-200; done
python3 -c "import json;d=json.load(open('input/problem.json'));print({k:str(v)[:300] for k,v in d.items()})"; tail -5 out/log.md; tail -5 out/sources.md; date -u
````

### TOOL CALL WebSearch  2026-12-31T12:02:00

````
query:
weakly J*-stable family endomorphisms of P^k not topologically conjugate on small Julia set counterexample structural stability

mode:
extended
````

### TOOL CALL WebSearch  2026-12-31T12:02:01

````
query:
thesis bifurcations holomorphic endomorphisms projective space polynomial skew products conjugacy on Julia set stable family saddle connection modulus

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T12:02:01

````
query:
github.io OR zenodo weak stability does not imply structural stability J* endomorphisms P^2 skew product saddle in Julia set moduli of stability

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T12:02:02

````
query:
modulus of topological conjugacy saddle connection holomorphic maps several variables multiplier invariant Julia set not structurally stable Palis invariant complex dynamics

mode:
standard
````

### TOOL RESULT  2026-12-31T12:03:36

````
exit 0
2:   [ok] identity for the derivative bracket, d symbolic
5:CLAIM 1: PASS  (tested part: the multipliers at the other fixed points are not constant, Lemma 3(i). The theorem rests on the written proof)
14:   [ok] negative controls: with coefficient error 1, or with multiplier error 1/50, the disc recursion does not certify the entry
16:CLAIM 2: PASS  (tested part: all constants of the cubic example, Lemmas 2 and 3(ii). Weak stability and non-conjugacy rest on the written proof)
22:   [ok] Lemma 14: identity |W|^2+2 rho Re W = 2 rho' X Phi (symbolic)
31:CLAIM 3: PASS  (tested part: all constants of the quadratic example, Lemmas 12 to 21. Weak stability and non-conjugacy rest on the written proof)
40:CLAIM 4: PASS  (exact multipliers: mu(lambda_0) = 1999/500 + i/1000, and mu'(0) between 3.72e-5 and 3.73e-5 for the quadratic example)
46:CLAIM 5: PASS  (floating point consistency test, not part of a proof)
47:ALL PASS
0 issue(s) name PC-13468
== public issues that name 2109.04185: 2
  #6338 2026-12-24  [PC-2858] Solution: Partial result — uniqueness of the maximal-entropy measure for separated, slowly recurrent, and sub-adapted bi  type:solution,no-checker,needs-credit-info,acc
  #6092 2026-12-23  [PC-2866] Solution: No wandering Fatou components for slowly recurrent multicritical fibers (partial result)  type:solution,no-checker,needs-credit-info,accepted
== papers that cite 2109.04185: 16, 0 with conjuga/structural/counterexample/weakly
== public issues that name 2611.06211: 0
== papers that cite 2611.06211: 1, 0 with conjuga/structural/counterexample/weakly
== public issues that name 1305.2898: 0
== papers that cite 1305.2898: FAILED, use a web search for the title instead
{'id': 'PC-013468', 'no': '13468', 'title': 'Topological conjugacy on the small Julia set of stable projective endomorphisms', 'summary': 'If repelling cycles of a family of higher-dimensional complex maps persist stably, must nearby maps have equivalent dynamics on their chaotic sets?', 'statement': 'Fix k ≥ 2 and d ≥ 2 and let (F_λ), λ in a connected complex manifold M, be a holomorphic family of holomorphic self-maps of ℂPᵏ of algebraic degree d. Let J_λ be the support of the unique invariant probability measure of maximal entropy of F_λ (the small Julia set). A periodic cycle is repelling if ', 'field': 'nonlinear_dynamics', 'sub': 'hyperbolic-and-chaotic-dynamics', 'also': "['mathematical_physics']", 'tags': "['holomorphic motion', 'equilibrium measures', 'Julia sets', 'topological conjugacy', 'projective endomorphisms']", 'type': 'conjecture', 'status': 'partially_resolved', 'recently_solved': 'False', 'year': '2021', 'evidence': 'E2', 'tier': 'research_frontier', 'checked': '2026-12-19', 'sources': "[{'title': 'Geometric methods in holomorphic dynamics', 'venue': 'arXiv preprint for ICM 2022', 'year': 2021, 'url': 'https://arxiv.org/abs/2109.04185', 'role': 'posed'}, {'title': 'Propagation of equilibrium states in stable families of endomorphisms of $\\\\mathbb P^k(\\\\mathbb C)$', 'year': 2024, 'u", 'verification': 'expert', 'still_open': 'Must every λ₀ in M have a neighbourhood on which F_λ restricted to J_λ is topologically conjugate to F_λ₀ restricted to J_λ₀? In other words, is there for each nearby λ a homeomorphism h from J_λ₀ onto J_λ with h∘F_λ₀ = F_λ∘h at every point of J_λ₀, and not only on a subset of full measure for some…', 'settled': "[{'text': 'Extends the unbranched motion to sets of full measure for high-entropy invariant measures. Exceptional points can remain outside these sets.', 'url': 'https://doi.org/10.1093/imrn/rnae081', 'locator': 'Abstract and §1, Theorem 1.3'}, {'text': 'Records the exact whole-support conjugacy nea", 'difficulty': '3', 'importance': '2', 'entry_point': 'Examine special families such as polynomial skew products in two dimensions, where the fibre dynamics can be analysed with one-dimensional methods.', 'importance_why': 'It would determine whether the one-dimensional link between stable repelling cycle
[... 979 more characters cut ...]
````

### TOOL RESULT  2026-12-31T12:03:43

````
Web search results for query: "github.io OR zenodo weak stability does not imply structural stability J* endomorphisms P^2 skew product saddle in Julia set moduli of stability"

Links: [{"title":"Non density of stability for holomorphic mappings on P^k","url":"https://arxiv.org/pdf/1610.01785"},{"title":"on weak concepts of stability","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/33BD94865BD6445321906513A93D7DB4/S0027763000016275a.pdf/on-weak-concepts-of-stability.pdf"},{"title":"On the stability of holomorphic families of endomorphisms of ${\\mathbb P}^k$","url":"https://arxiv.org/pdf/2501.07675"},{"title":"On stability and hyperbolicity for polynomial automorphisms of C^2","url":"https://arxiv.org/pdf/1409.4449"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1702.02115v2"},{"title":"On stability of endomorphisms","url":"https://www.ams.org/proc/1988-104-04/S0002-9939-1988-0941323-1/"},{"title":"Rotation numbers of perturbations of smooth dynamics","url":"https://arxiv.org/pdf/2002.06783"},{"title":"Robust Transitivity for Endomorphisms","url":"https://arxiv.org/pdf/1201.4806"},{"title":"resolve.cambridge.org","url":"https://resolve.cambridge.org/core/journals/nagoya-mathematical-journal/article/on-weak-concepts-of-stability/33BD94865BD6445321906513A93D7DB4"},{"title":"Axiom A polynomial skew products of C^2 and their postcritical sets","url":"https://arxiv.org/pdf/0704.0942"}]

I ran one search, with the "github.io OR zenodo" operators dropped, since they aren't supported. The results cover the topic well, with a focus on arXiv papers.

- **Gap between J\*-stability and structural stability on P²:** ArXiv 1610.01785 (Non density of stability for holomorphic mappings on P^k) builds a J\*-stable family of endomorphisms of P² whose members have a horseshoe with a generic tangency between stable and unstable laminations. The authors note this shows a large gap between J\*-stability and structural stability on P². It also says the bifurcations are not induced by the Newhouse phenomenon. This also highlights the large gap between $J^*$ -stability and structural stability on $\mathbb{P}^2$.

- **Open question for polynomial automorphisms of C²:** Berger and Dujardin (arXiv 1409.4449) describe weak stability as the notion where periodic orbits do not bifurcate. They state that it is an open question whether this property is equivalent to structural stability on the Julia set $J^*$. In one dimension, weak stability does lead to structural stability via holomorphic motions.

- **Equivalence for P^k families:** Berteloot and Buff (arXiv 2501.07675) show that various notions of stability are equivalent for holomorphic families of P^k endomorphisms. They note that it is proved in [BBD] that the notions of weak stability and $\mu$-stability are equivalent within the full family of degree d endomorphisms of P^k, or within arbitrary families of endomorphisms of P².

- **Robust bifurcations in skew products:** Taflin (arXiv 1702.02115) shows that product maps can be approximated by polynomial skew products with blenders, which places them in the closure of the bifurcation locus. The paper also states that there exist robust bifurcations in $\mathcal{H}_d(\mathbb{P}^k)$ for all d ≥ 2 and k ≥ 2.

- **Classical weak stability (not complex):** Ikegami's 1974 Nagoya paper "On weak concepts of stability" treats weak stability for real diffeomorphisms and vector fields, and gives a vector field on the plane that is weakly stable but not structurally stable.

I found no github.io or Zenodo results, so the source material here is arXiv and journal papers. The search didn't turn up a direct answer to whether weak stability implies structural stability for skew products in P², so that question appears to remain open in the results.


````

### TOOL RESULT  2026-12-31T12:03:43

````
Web search results for query: "modulus of topological conjugacy saddle connection holomorphic maps several variables multiplier invariant Julia set not structurally stable Palis invariant complex dynamics"

Links: [{"title":"Infinitely Many Moduli of Stability at the Dissipative Boundary of Chaos","url":"https://arxiv.org/pdf/1709.01045"},{"title":"Moduli of 3-dimensional diffeomorphisms with saddle-foci","url":"https://ar5iv.arxiv.org/html/1710.11502"},{"title":"On 2-diffeomorphisms with one-dimensional basic sets and a finite number of moduli","url":"https://arxiv.org/pdf/1608.00439"},{"title":"Local Theory of Holomorphic Foliations and Vector Fields","url":"https://arxiv.org/pdf/1101.4309"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/topology-and-growth-of-a-special-class-of-holomorphic-selfmaps-of/25BF6B2821BADD110A051744795D41EA"},{"title":"An example of a topologically non-rigid foliation of the complex projective plane","url":"https://arxiv.org/pdf/0910.2083"},{"title":"Topological and geometric hyperbolicity criteria for polynomial automorphisms of C^2","url":"https://arxiv.org/pdf/2006.02088"},{"title":"Conjugacy of real diffeomorphisms. A survey","url":"https://arxiv.org/pdf/0911.0804"},{"title":"Analytical moduli for unfoldings of saddle-node vector fields","url":"https://arxiv.org/pdf/math/0702214"},{"title":"Moduli of 3-dimensional diffeomorphisms with saddle-foci","url":"https://arxiv.org/pdf/1710.11502"}]

The search found the Palis invariant for saddle connections, but nothing specific to holomorphic maps in several variables, multipliers, or Julia sets.

- **Palis's saddle-connection invariant:** For a diffeomorphism with two fixed saddles joined by a saddle connection, the ratio of the log of the contracting eigenvalue at one saddle to the log of the expanding eigenvalue at the other is a topological invariant. Topologically conjugate maps with corresponding saddles share its value. Given F, p0 and p1 as above the quantity is a topological invariant. Consequently, if the orientation-preserving diffeomorphism F' is topologically conjugate to F with corresponding saddles p'_i, then the values agree. This comes from a paper on the dissipative boundary of chaos (arXiv 1709.01045).
- **Moduli more generally:** One paper defines a modulus as a quantity that is equal for any two maps in the class that are topologically conjugate. It applies this to 3-dimensional diffeomorphisms with saddle-foci (arXiv 1710.11502), where the eigenvalues of the derivative at the fixed point are moduli and the restriction of a conjugacy homeomorphism to a local unstable manifold is a uniquely determined linear conformal map.
- **Complex-dynamics relevance:** A 2020 paper on complex Hénon maps (arXiv 2006.02088) discusses topological conjugacy between a hyperbolic map and a non-hyperbolic one, and notes that the topological conjugacy shows that f0 and f1 have the same entropy, hence the same dynamical degree. It leaves open whether the Julia set of the second map equals its closure-type variant, so it does not settle the structural-stability question directly.

Gaps: no source here addresses whether the Palis invariant or a multiplier-based modulus separates conjugacy classes of holomorphic maps in several variables, or whether such Julia sets fail to be structurally stable. A follow-up search on "Palis invariant Hénon maps" or "structural stability Julia set several variables" would likely be more productive.


````

### TOOL RESULT  2026-12-31T12:03:43

````
Web search results for query: "weakly J*-stable family endomorphisms of P^k not topologically conjugate on small Julia set counterexample structural stability"

Links: [{"title":"Stability and bifurcations for dissipative polynomial automorphisms of ℂ^2","url":"https://arxiv.org/html/1305.2898.pdf"},{"title":"DYNAMICAL STABILITY AND LYAPUNOV EXPONENTS FOR HOLOMORPHIC ENDOMORPHISMS OF Pk","url":"https://perso.univ-rennes1.fr/christophe.dupont/Articles/StabPkV3.pdf"},{"title":"Equilibrium States of Endomorphisms of $\\mathbb{P}^{k}$: Spectral Stability and Limit Theorems","url":"https://d-nb.info/1342811623/34"},{"title":"Equilibrium States of Endomorphisms of $\\mathbb{P}^{k}$ : Spectral Stability and Limit Theorems","url":"https://link.springer.com/article/10.1007/s00039-024-00678-7"},{"title":"Strong probabilistic stability in holomorphic families of endomorphisms of $\\mathbb{P}^k(\\mathbb{C})$ and polynomial-like maps","url":"https://arxiv.org/pdf/2206.04165"},{"title":"Geometric methods in holomorphic dynamics","url":"https://arxiv.org/pdf/2109.04185"},{"title":"Propagation of equilibrium states in stable families of endomorphisms of ℙ^𝑘⁢(ℂ).","url":"https://arxiv.org/html/2405.12033v1"},{"title":"STABILITY AND BIFURCATIONS FOR DISSIPATIVE POLYNOMIAL AUTOMORPHISMS OF C2","url":"https://www.math.stonybrook.edu/preprints/ims13-01.pdf"},{"title":"arXiv:2501.07675v1 [math.DS] 13 Jan 2025 ON THE STABILITY OF HOLOMORPHIC","url":"https://arxiv.org/pdf/2501.07675"},{"title":"I N S T I T U T D E S H A U T E S É T U D E S S C I E N T I F I Q U E S","url":"https://pmihes.centre-mersenne.org/item/10.5802/pmihes.1.pdf"}]

I didn't find a counterexample. The search turned up a stated open question, plus partial results that point the other way.

- **Open question:** A survey on higher-dimensional stability says it is still unknown whether weak J*-stability gives a conjugacy on J* or J. Weak J*-stability, following Dujardin's terminology, requires that the saddle points do not bifurcate. The same survey adds that weak J*-stability implies a probabilistic form of structural stability, where a conjugacy is defined on a full-measure set for any hyperbolic measure. This is for polynomial automorphisms of C², not endomorphisms of P^k.
- **Positive results for endomorphisms of P^k:** Some hypotheses do yield topological conjugacies. One source notes that if f(λ₀) is hyperbolic, the measurable holomorphic motion is a holomorphic motion near λ₀, which gives a topological conjugacy on the Julia sets. Another finds that for a simply connected parameter space, μ-stability, weak stability, and partial weak stability are equivalent.
- **Caveat:** The hyperbolicity result requires an extra assumption, so it doesn't settle whether a weakly J*-stable family without it can fail to be topologically conjugate on the small Julia set.

A targeted search for a specific paper on P^k counterexamples, or for the Dujardin/Bianchi-type papers on weak J*-stability, would be the next step.


````

### TOOL RESULT  2026-12-31T12:03:45

````
Web search results for query: "thesis bifurcations holomorphic endomorphisms projective space polynomial skew products conjugacy on Julia set stable family saddle connection modulus"

Links: [{"title":"hdr fabrizio bianchi","url":"https://people.cs.dm.unipi.it/bianchi/papers/hdr-fabrizio-bianchi.pdf"},{"title":"Equilibrium webs and stability for arbitrary families of endomorphisms of projective spaces","url":"https://arxiv.org/pdf/2611.06211"},{"title":"html references","url":"https://hal.archives-ouvertes.fr/hal-02882110v1/html_references"},{"title":"Hyperbolicity and bifurcations in holomorphic families of polynomial skew products","url":"https://arxiv.org/pdf/1801.01460"},{"title":"univ-lille.fr","url":"https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/fabrizio_bianchi/Papers/warsaw.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0507555v1"},{"title":"Higher bifurcations for polynomial skew-products","url":"https://arxiv.org/pdf/2007.00770"},{"title":"html references","url":"https://hal.archives-ouvertes.fr/hal-01686334v1/html_references"},{"title":"Sparsity of postcritically finite maps of k\\mathbb{P}^{k} and beyond: A complex analytic approach","url":"https://arxiv.org/html/2305.02246v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2411.12856"}]

I ran one search. It did not surface a single thesis matching the full combination of terms, and nothing I found addresses saddle connection modulus. The closest matches are the Bianchi-related works below.

- **Closest match for the thesis:** Fabrizio Bianchi's PhD thesis, *Motions of Julia sets and dynamical stability in several complex variables* (Toulouse III and Pisa, 2016), is listed in a 2026 reference list. Its title points to the holomorphic-motion and Julia-set material you asked about. I did not open the thesis itself. Motions of Julia sets and dynamical stability in several complex variables. Ph.D. thesis, Université Toulouse III—Paul Sabatier and Università di Pisa, 2016.
- **Habilitation survey:** Bianchi's habilitation manuscript covers his post-PhD work, including bifurcations in the elementary Desboves family and hyperbolicity and bifurcations in polynomial skew products. This habilitation thesis covers a large part of the research I have carried out since the end of its PhD. Its table of contents lists sections on Hausdorff dimension estimates and stability of expanding measures.
- **Polynomial skew products:** Astorg and Bianchi's *Hyperbolicity and bifurcations in holomorphic families of polynomial skew products* is the first study of a bifurcation locus and current for an explicit family in dimension larger than one. Its second part treats quadratic skew products and the bifurcation current at infinity. (arXiv 1801.01460)
- **Higher bifurcations:** Astorg and Bianchi also wrote *Higher bifurcations for polynomial skew products* (J. Mod. Dyn., 2022), which appears in reference lists but whose contents I did not retrieve.
- **Survey:** Berteloot and Bianchi's *Stability and bifurcations in projective holomorphic dynamics* (Banach Center Publications, 2018) surveys stability theory for rational maps and defines holomorphic families of endomorphisms of projective space.
- **Multipliers as coordinates:** Gorbovickis and Taflin show that the multipliers of periodic points give local coordinates on a Zariski open subset of these moduli spaces. This is relevant to the conjugacy and moduli side of your question.

The search returned no material on saddle connections or their modulus in this setting. A follow-up search on the thesis's Julia-set conjugacy results, or on saddle connection modulus in polynomial skew products, would be the next step.


````

### TOOL CALL Bash  2026-12-31T12:03:53

````
command:
cd /WORK; mkdir -p out/src out/runs; export OMP_NUM_THREADS=1
cp probe2/t1.py out/src/cubic_and_higher_trap.py; cp probe2/t2.py out/src/cubic_passage.py; cp probe2/d2.py out/src/quadratic_cycles.py; cp probe2/d2b.py out/src/quadratic_tubes.py
for f in cubic_and_higher_trap cubic_passage quadratic_cycles quadratic_tubes; do (timeout 110 python3 -I out/src/$f.py > out/runs/$f.txt 2>&1; echo "$f exit $?") & done; wait
wc -c out/runs/*; tail -n 4 out/runs/*.txt | cut -c1-200; grep -n -i 'notes_plan\.md\|brief\|notes_literature\.md\|notes\.md\|claude' -r out | head; python3 -V; python3 -c "import numpy,sympy;print(numpy.__version__,sympy.__version__)"
````

### TOOL CALL Read  2026-12-31T12:03:54

````
file_path:
/WORK/out/proof.md

limit:
296
````

### TOOL RESULT  2026-12-31T12:03:56

````
cubic_and_higher_trap exit 0
[1]   Done                    ( timeout 110 python3 -I out/src/$f.py > out/runs/$f.txt 2>&1; echo "$f exit $?" )
cubic_passage exit 0
[2]   Done                    ( timeout 110 python3 -I out/src/$f.py > out/runs/$f.txt 2>&1; echo "$f exit $?" )
quadratic_tubes exit 0
quadratic_cycles exit 0
[3]-  Done                    ( timeout 110 python3 -I out/src/$f.py > out/runs/$f.txt 2>&1; echo "$f exit $?" )
[4]+  Done                    ( timeout 110 python3 -I out/src/$f.py > out/runs/$f.txt 2>&1; echo "$f exit $?" )
1474 out/runs/cubic_and_higher_trap.txt
 212 out/runs/cubic_passage.txt
 721 out/runs/quadratic_cycles.txt
 195 out/runs/quadratic_tubes.txt
2602 total
==> out/runs/cubic_and_higher_trap.txt <==
   mult [12.391-2.005j 12.391+2.005j  9.4  -4.766j  9.4  +4.766j  5.108-4.46j
  5.108+4.46j ] dmu [-642.484-193.741j -642.484+193.741j -233.924-286.647j -233.924+286.647j
   -5.592 -79.263j   -5.592 +79.263j] pred(b=1) [-645.579-194.676j -645.579+194.676j -235.047-288.025j -235.047+288.025j
   -5.617 -79.639j   -5.617 +79.639j]

==> out/runs/cubic_passage.txt <==
C 1.00014131
500 (-0.04352 - 0.039579j)
1500 (-0.0032354 - 0.0031765j)
4000 (-4.8238e-6 - 4.7662e-6j)

==> out/runs/quadratic_cycles.txt <==
dmu/dlam= beta*(-Pi + b)*(b + 1)**2*(Pi**2*b - 2*Pi**2 + Pi*b**2 - 7*Pi*b + 12*Pi + b**2 - 2*b - 4)/((Pi - 1)*(Pi + 1)*(Pi**2 + b**2 - 2*b - 4))
247287809514091873421/6635818919983176000000000 3.72656054205166e-5
b=1: 4*beta*(Pi - 5)*(Pi - 1)/((Pi + 1)*(Pi**2 - 5))
numeric (3.726427107775265e-05+1.5296904279683986e-23j) mu(0) (4.999999489795917-2.832201692133154e-23j)

==> out/runs/quadratic_tubes.txt <==
tube max |z-zeta|/|w|^2 (need<=.05) 0.0023334886062739003 min|z| 0.6970436396175931
min (N'/N-1)/|w|^2 (need>=.013) 0.25314941039777294
cone min |v'z|*100/(|w'||v'w|) (need>1) 13.664713287673845
Python 3.12.9
2.3.4 1.14.0
````

### TOOL RESULT  2026-12-31T12:03:56

````
File content (25212 tokens) exceeds maximum allowed tokens (25000). That count is for the range asked for. With this offset, set limit to 265 or less, or search for specific content. To read it anyway, up to what still fits in your context, call Read again with allow_large: true — only if you genuinely need all of it or the user asked for the whole file.
````

### TOOL CALL Read  2026-12-31T12:03:59

````
file_path:
/WORK/out/proof.md

limit:
206
````

### TOOL RESULT  2026-12-31T12:03:59

````
1	# Weakly stable families of endomorphisms of P^k without local conjugacy on the small Julia set
2	
3	**Answer to the question: no, for every k >= 2 and every d >= 2.** Part I (Sections 1 to 10) treats all $k\ge2$, $d\ge3$ with polynomial skew products and contains an explicit
4	cubic example on $\mathbb P^2$. Part I is complete in itself, and one family settles the question as it is stated. Part II (Sections 11 to 18) treats $d=2$, all $k\ge2$, with an explicit
5	family that is not a skew product. It uses Section 7 to 9 of Part I as a pattern, and every changed step is written out.
6	
7	Notation. $J(F)$ is the support of the measure of maximal entropy of $F$. "Conjugate on the small Julia sets" means: there is a homeomorphism
8	$H$ from $J(F)$ onto $J(F')$ with $H\circ F=F'\circ H$ at every point of $J(F)$. Nothing else is assumed about $H$. It need not be close to the
9	identity, need not depend on the parameter in any way, and need not respect the skew product structure. "Weakly stable" is the definition of
10	the question.
11	
12	# Part I. Degree at least three
13	
14	## 1. Statements
15	
16	Let $T_d$ be the Chebyshev polynomial, $T_d(\cos\theta)=\cos d\theta$. Put $\kappa=25/6$ and $p=\kappa T_d$.
17	Let $c=(d-1)/2$ and
18	
19	$$P_d(w)=\frac{c}{d}\Big(\big(1+\tfrac{w}{c}\big)^d-1\Big)=w+w^2+O(w^3).$$
20	
21	Let $A(z)=\alpha+\beta z$ be a real affine function. For $\lambda\in\mathbb C$ put
22	
23	$$q_{z,\lambda}(w)=A(z)w+(P_d(w)-w)+\lambda w^3 ,\qquad F_\lambda(z,w,u_1,\dots,u_{k-2})=(p(z),\,q_{z,\lambda}(w),\,p(u_1),\dots,p(u_{k-2})).$$
24	
25	**Theorem 1.** Let $k\ge 2$ and $d\ge 3$. There are real numbers $\alpha,\beta$ and a disc $M$ around $0$ such that $(F_\lambda)_{\lambda\in M}$ is a
26	holomorphic family of degree $d$ endomorphisms of $\mathbb P^k$ with these two properties.
27	
28	1. The family is weakly stable. The neighbourhood $N=M$ serves all repelling cycles in $J(F_{\lambda_0})$ and all $\lambda_0\in M$.
29	2. There is a set $B\subset M$ of Lebesgue measure zero such that for every $\lambda_0\in M\setminus B$ the set of $\lambda\in M$ for which $F_\lambda|J(F_\lambda)$
30	   is conjugate to $F_{\lambda_0}|J(F_{\lambda_0})$ has measure zero. In particular no neighbourhood of $\lambda_0$ has the property asked for.
31	
32	**Theorem 2 (explicit example).** Let $k=2$, $d=3$, $A(z)=1+(1+4z)/1000$ and $M=\{|\lambda|<1/1000\}$, that is
33	
34	$$F_\lambda(z,w)=\Big(\tfrac{25}{6}(4z^3-3z),\ \ \big(1+\tfrac{1+4z}{1000}\big)w+w^2+\big(\tfrac13+\lambda\big)w^3\Big).$$
35	
36	This family is weakly stable on $M$. Put $Y_0=3+i/1000$ and $\lambda_0=(Y_0-\tfrac1{1000})/Y_0^2-\tfrac13$. Then $\lambda_0\in M$, and every $\lambda\in M$ for which
37	$F_\lambda$ is conjugate to $F_{\lambda_0}$ on the small Julia sets satisfies $|\mu(\lambda)|=|\mu(\lambda_0)|$, where
38	
39	$$\mu(\lambda)=\frac{499}{500}+Y(\lambda),\qquad Y(\lambda)=\frac{1+\sqrt{1-\tfrac{4}{1000}(\tfrac13+\lambda)}}{2(\tfrac13+\lambda)}\qquad\text{(principal root).}$$
40	
41	The function $\mu$ is holomorphic and not constant on $M$, and $\mu(\lambda_0)=\frac{1999}{500}+\frac{i}{1000}$. So $\lambda_0$ has no neighbourhood as in the question.
42	
43	The same holds for the maps of Theorem 2 multiplied by copies of $p$ on $\mathbb P^k$, $k\ge3$ (the proof is the same).
44	
45	**Corollary.** In both theorems the sets $J(F_\lambda)$ do not move under an equivariant holomorphic motion (not even under a continuous
46	equivariant motion by homeomorphisms) over any neighbourhood of $\lambda_0$, since such a motion would give conjugacies.
47	
48	Idea of the proof. Over the fixed point $z_0$ of $p$ the point $w=0$ attracts, with multiplier $a<1$. Over the next fixed point $z_1$ it repels, with
49	multiplier $b>1$. The line $w=0$ is invariant, so it is a saddle connection that persists for all $\lambda$, and it lies in the small Julia set. The
50	numbers $a,b$ do not depend on $\lambda$, so the classical modulus $\log a/\log b$ of Palis is constant here. But if $\log a/\lo
[... 23302 more characters cut ...]
````

### TOOL CALL Read  2026-12-31T12:04:00

````
file_path:
/WORK/out/proof.md

offset:
206

limit:
90
````

### TOOL RESULT  2026-12-31T12:04:00

````
206	## 6. Linearisation and the passage along the saddle connection
207	
208	All statements in this section are for a fixed $\lambda\in M$.
209	
210	**At $z_0$.** Let $\mathcal B$ be the basin of $0$ for $q_{z_0}$. For $w\in\mathcal B$ let $\psi(w)=\lim a^{-n}q_{z_0}^n(w)$. This is the Koenigs function: holomorphic on $\mathcal B$, $\psi(q_{z_0}(w))=a\psi(w)$, $\psi(0)=0$, $\psi'(0)=1$, and $\psi(w)=0$ only if $q_{z_0}^n(w)=0$ for some $n$ ($\psi$ is injective near $0$).
211	
212	**At $z_j$, $j\ge1$.** Let $b_j=A(z_j)>1$. So $b_1=b$. There is an entire function $\ell_j$ with $q_{z_j}(\ell_j(t))=\ell_j(b_jt)$, $\ell_j(0)=0$, $\ell_j'(0)=1$ (Poincaré function). Let $E_j=\ell_j^{-1}(J_{z_j})$. $E_j$ is closed, $b_jE_j=E_j$, $0\in E_j$.
213	$\ell_j(E_j)=J_{z_j}$, since the backward orbit of each point of $J_{z_j}$ accumulates at $0\in J_{z_j}$ (it is not exceptional, as in Lemma 6). If $t\in E_j$ then $\ell_j'(t)\ne0$: $\ell_j(t)=q_{z_j}^n(\ell_j(b_j^{-n}t))$, $\ell_j$ is injective near $0$, and Lemma 4(b) applies to the point $\ell_j(b_j^{-n}t)\in J_{z_j}$.
214	
215	**Lemma 7 (passage).** Let $\zeta'_n\in J_p$, $\zeta'_0=z_j$ with $j\ge1$, $p(\zeta'_{n+1})=\zeta'_n$, $\zeta'_n\to z_0$. Let $f_n=Q^n_{\zeta'_n}=q_{\zeta'_1}\circ\dots\circ q_{\zeta'_n}$, a map from the fibre over $\zeta'_n$ to the fibre over $z_j$. Let $\Pi_n=\prod_{i=1}^nA(\zeta'_i)$. Then $\Pi_n/a^n\to C'$ for some $C'\in(0,\infty)$, which depends only on $A$ and the sequence $(\zeta'_n)$, not on $\lambda$, and
216	$f_n/\Pi_n\to\psi$ uniformly on compact subsets of $\mathcal B$.
217	
218	*Proof.* $|A(\zeta'_i)/a-1|\le(\beta/a)|\zeta'_i-z_0|$ is summable by Lemma 1(c), and all factors are positive. This gives $C'$.
219	Write $q_\zeta(w)=A(\zeta)w(1+\epsilon_\zeta(w))$ with $|\epsilon_\zeta(w)|\le K_1|w|$ for $|w|\le1$, $\zeta\in[-1,1]$. Choose $n_1$, $r_1>0$ and $\theta<1$ such that $|q_{\zeta'_i}(w)|\le\theta|w|$ for $i\ge n_1$, $|w|\le r_1$, and the same for $q_{z_0}$. Let $|w|\le r_1$, $n>n_1$. Let $w^{(n)}_0=w$ and $w^{(n)}_{m+1}=q_{\zeta'_{n-m}}(w^{(n)}_m)$. Then $|w^{(n)}_m|\le\theta^m|w|$ for $m\le n-n_1$. For the last at most $n_1$ steps
220	$|w_m^{(n)}|\le K_2\theta^{m}$ with a constant $K_2$ if $n$ is large, since $|q_\zeta(w)|\le (1+\delta)(1+K_1)|w|$ for $|w|\le 1$ and the number of these steps is bounded. So
221	$$\frac{f_n(w)}{\Pi_n}=w\prod_{m=0}^{n-1}\big(1+\epsilon_{\zeta'_{n-m}}(w^{(n)}_m)\big),\qquad |\epsilon_{\zeta'_{n-m}}(w_m^{(n)})|\le K_3\theta^m .$$
222	For fixed $m$ and $n\to\infty$, $\zeta'_{n-m}\to z_0$ and $w_m^{(n)}\to q_{z_0}^m(w)$ uniformly. By dominated convergence for products the limit is $w\prod_{m\ge0}(1+\epsilon_{z_0}(q^m_{z_0}(w)))=\psi(w)$, uniformly for $|w|\le r_1$. For a compact set $L\subset\mathcal B$ choose $m$ with $q_{z_0}^m(L)\subset\{|w|<r_1/2\}$. The first $m$ maps, $h_n=q_{\zeta'_{n-m+1}}\circ\dots\circ q_{\zeta'_n}$, converge uniformly on $L$
223	to $q_{z_0}^m$. So $f_n/\Pi_n=(f_{n-m}\circ h_n/\Pi_{n-m})\cdot(\Pi_{n-m}/\Pi_n)\to\psi\circ q_{z_0}^m\cdot a^{-m}=\psi$ on $L$. $\square$
224	
225	For the sequence $\zeta_n=g^n(z_1)$ write $C$ for the constant $C'$.
226	
227	**Lemma 8 (points of the small Julia set over $z_0$).** Let $E=E_1$, $\ell=\ell_1$. There is $\tau>0$ such that the following holds. Let $s>0$, let integers $n_i,m_i\to\infty$ satisfy $a^{n_i}b^{m_i}\to s$, and let $t\in E$ with $0<|t|<\tau s$. Put $v_i=\ell(b^{-m_i}t)\in J_{z_1}$. Then there are $x_i\in J_{\zeta_{n_i}}$ with $f_{n_i}(x_i)=v_i$ and $x_i\to x$, where $x\in\mathcal B$ is the point near $0$ with
228	$\psi(x)=t/(Cs)$. For each $u\in J_p^{k-2}$ the point $((z_0,u),x)$ lies in $J(F_\lambda)$, and $q_{z_0}^n(x)\neq0$ for all $n$. Such sequences $n_i,m_i$ exist for every $s>0$.
229	
230	*Proof.* The numbers $n\log a+m\log b$ with integers $n,m\geq m_0$ are dense in $\mathbb R$ for every $m_0$, since $\log a<0<\log b$ and the ratio is irrational. This gives the sequences. Let $\psi$ be injective on a disc $\{|w|<r_2\}$ with closure in $\mathc
[... 14209 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:04:20

````
command:
cd /WORK; T=/TOOLS
for i in 1305.2898 2611.06211 0810.0811 math/9201272 1801.01460 1202.6099 1610.01785 2405.12033 2501.07675 1403.7603 1501.03454 0704.0942; do echo "$i: $(python3 -I $T/read_paper.py $i 2>/dev/null | grep -v '^\s*$' | head -3 | cut -c1-170 | tr '\n' '|')"; done
cat out/sources.md | cut -c1-260 | head -12; grep -n "Jonsson\|Briend\|Fornaess\|Palis\|Niven\|Dujardin" out/proof.md | cut -c1-160
python3 -I $T/read_paper.py 2109.04185 --lines 722-734 | cut -c1-300; python3 -I $T/read_paper.py 1610.01785 --grep "large gap" | head -8 | cut -c1-300
python3 -I $T/read_paper.py 1202.6099 --grep "Jonsson" | head -8 | cut -c1-200
````

### TOOL RESULT  2026-12-31T12:04:20

````
1305.2898: cache file: /PAPERS/1305.2898.txt (4093 lines)|# Stability and bifurcations for dissipative polynomial automorphisms of C^2|arXiv:1305.2898 (fetched 2026-12-31)|
2611.06211: cache file: /PAPERS/2611.06211.txt (1567 lines)|# Equilibrium webs and stability for arbitrary families of endomorphisms of projective spaces|arXiv:2611.06211 (fetched 2026-12-31)|
0810.0811: cache file: /PAPERS/0810.0811.txt (9284 lines)|# Dynamics in several complex variables: endomorphisms of projective spaces and polynomial-like mapping|arXiv:0810.0811 (fetched 2026-12-31)|
math/9201272: cache file: /PAPERS/math_9201272.txt (8116 lines)|# Dynamics in one complex variable: introductory lectures|arXiv:math/9201272 (fetched 2026-12-31)|
1801.01460: cache file: /PAPERS/1801.01460.txt (2970 lines)|# Hyperbolicity and bifurcations in holomorphic families of polynomial skew products|arXiv:1801.01460 (fetched 2026-12-31)|
1202.6099: cache file: /PAPERS/1202.6099.txt (1728 lines)|# Postcritical sets and saddle basic sets for Axiom A polynomial skew products on C^2|arXiv:1202.6099 (fetched 2026-12-31)|
1610.01785: cache file: /PAPERS/1610.01785.txt (1694 lines)|# Non density of stability for holomorphic mappings on P^k|arXiv:1610.01785 (fetched 2026-12-31)|
2405.12033: cache file: /PAPERS/2405.12033.txt (535 lines)|# Propagation of equilibrium states in stable families of endomorphisms of $\mathbb P^k(\mathbb C)$|arXiv:2405.12033 (fetched 2026-12-31)|
2501.07675: cache file: /PAPERS/2501.07675.txt (431 lines)|# On the stability of holomorphic families of endomorphisms of ${\mathbb P}^k$|arXiv:2501.07675 (fetched 2026-12-31)|
1403.7603: cache file: /PAPERS/1403.7603.txt (2444 lines)|# Dynamical stability and Lyapunov exponents for holomorphic endomorphisms of CP(k)|arXiv:1403.7603 (fetched 2026-12-31)|
1501.03454: cache file: /PAPERS/1501.03454.txt (1168 lines)|# Holomorphic motion for Julia sets of holomorphic families of endomorphisms of CP(k)|arXiv:1501.03454 (fetched 2026-12-31)|
0704.0942: cache file: /PAPERS/0704.0942.txt (2007 lines)|# Axiom A polynomial skew products of C^2 and their postcritical sets|arXiv:0704.0942 (fetched 2026-12-31)|
# Sources opened
- https://arxiv.org/abs/2109.04185, section 2.2.3. States as a remaining issue whether weak J*-stability implies structural stability on J*.
- https://arxiv.org/abs/2405.12033, section 1. Conjugacy on the Julia set near a hyperbolic parameter.
- https://arxiv.org/abs/2611.06211, section 1.2. History of the theory, and the remark that the motion may be branched in higher dimension.
- https://arxiv.org/abs/2501.07675, abstract. Equivalence of stability notions.
- https://arxiv.org/abs/1403.7603, abstract. Stability of repelling cycles and of equilibrium measures.
- https://arxiv.org/abs/1501.03454, abstract. Measurable holomorphic motions of Julia sets.
50:numbers $a,b$ do not depend on $\lambda$, so the classical modulus $\log a/\log b$ of Palis is constant here. But if $\log a/\log b$ is irrational, then
178:*Proof.* For $k=2$ the first statement is a theorem of Jonsson on polynomial skew products (Math. Ann. 314, 1999). We include a proof for the present maps. 
179:We use the equidistribution theorem (Fornaess-Sibony, Briend-Duval, Dinh-Sibony): there is a proper algebraic set $E\subset\mathbb P^2$ such that $d^{-2n}(F
185:So no point of $J(F)$ over $\zeta$ is exceptional for $Q$, and the part of $J(F)$ over $\zeta$ contains $J(Q)=J_\zeta$ for periodic $\zeta$. By complete inv
188:For $k>2$, $F$ is the product of the map $F^{(2)}$ for $k=2$ and $k-2$ copies of $p$. The product of the measures of maximal entropy is invariant with entro
294:$\mu(\lambda_0)=\frac{499}{500}+3+\frac i{1000}=\frac{1999}{500}+\frac i{1000}$. Its argument $\phi$ has $\tan\phi=1/3998$. If $\phi/\pi$ were rational, the
[... 1874 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:05:04

````
command:
cd /WORK; cat > probe2/fin.py <<'E'
import json
s=open('out/proof.md').read()
def R(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
R("in the linearising coordinate at $(z_1,0)$ (Lemma 8).","in the linearising coordinate at $(z_1,0)$ (Lemma 10).")
R("It uses Section 7 to 9 of Part I as a pattern","It uses Sections 6 to 9 of Part I as a pattern")
R("is a theorem of Jonsson on polynomial skew products (Math. Ann. 314, 1999).","is a theorem of Jonsson on polynomial skew products (quoted in arXiv:1801.01460, Theorem 2.1, and arXiv:1202.6099, Corollary 4.4).")
R("(Jonsson, same paper)","(Jonsson, quoted in the same places)")
R("(Fornaess-Sibony, Briend-Duval, Dinh-Sibony)","(see Dinh-Sibony, arXiv:0810.0811, Theorem 1.4.1)")
R("attained by one measure only (Briend-Duval).","attained by one measure only (arXiv:0810.0811, Theorem 1.7.11).")
R("are dense in $J$ (Briend-Duval).","are dense in $J$ (Briend-Duval, see arXiv:0810.0811, Theorem 1.4.13).")
R("so the classical modulus $\\log a/\\log b$ of Palis is constant here.","so the classical modulus $\\log a/\\log b$ of Palis (Astérisque 51, 1978) is constant here.")
open('out/proof.md','w').write(s)

U="https://arxiv.org/abs/"
src=[
"R. Dujardin, Geometric methods in holomorphic dynamics, arXiv 2109.04185, "+U+"2109.04185, section 2.2.3: the sentence that poses the question",
"R. Dujardin, M. Lyubich, Stability and bifurcations for dissipative polynomial automorphisms of C^2, arXiv 1305.2898, "+U+"1305.2898, introduction: the same question stated as not proved for automorphisms",
"F. Berteloot, F. Bianchi, Stability and bifurcations in projective holomorphic dynamics, Banach Center Publ. 115 (2018), https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/fabrizio_bianchi/Papers/warsaw.pdf, section 10.2, question (H): asks whether counterexamples exist for true holomorphic motions in stable families",
"R. Dujardin, Non density of stability for holomorphic mappings on P^k, arXiv 1610.01785, "+U+"1610.01785, section 5.1, Theorem 5.1: closest earlier example, the instability lies outside the small Julia set",
"J. Palis, A differentiable invariant of topological conjugacies and moduli of stability, Asterisque 51 (1978) 335-346, https://www.numdam.org/item/AST_1978__51__335_0.pdf: the modulus of a saddle connection and the hitting time argument",
"T.-C. Dinh, N. Sibony, Dynamics in several complex variables, arXiv 0810.0811, "+U+"0810.0811, Theorems 1.4.1, 1.4.13, 1.7.11: equidistribution of preimages and of repelling points, uniqueness of the measure of maximal entropy",
"J. Milnor, Dynamics in one complex variable: introductory lectures, arXiv math/9201272, "+U+"math/9201272: Denjoy-Wolff theorem and classical facts on Julia sets",
"M. Astorg, F. Bianchi, Hyperbolicity and bifurcations in holomorphic families of polynomial skew products, arXiv 1801.01460, "+U+"1801.01460, Theorem 2.1: Jonsson's description of the small Julia set of a skew product",
"Postcritical sets and saddle basic sets for Axiom A polynomial skew products on C^2, arXiv 1202.6099, "+U+"1202.6099, Corollary 4.4: the same description and lower semicontinuity of the fibre Julia sets",
"Propagation of equilibrium states in stable families of endomorphisms of P^k(C), arXiv 2405.12033, "+U+"2405.12033, section 1: conjugacy near a uniformly expanding parameter, and motion on sets of full measure",
"Equilibrium webs and stability for arbitrary families of endomorphisms of projective spaces, arXiv 2611.06211, "+U+"2611.06211, section 1.2: history, the motion may be branched",
"On the stability of holomorphic families of endomorphisms of P^k, arXiv 2501.07675, "+U+"2501.07675, abstract: equivalence of notions of stability",
"Dynamical stability and Lyapunov exponents for holomorphic endomorphisms of CP(k), arXiv 1403.7603, "+U+"1403.7603, abstract: stability of repelling cycles",
"Holomorphic motion for Julia sets of holomorphic families of endomorphisms of CP(k), arXiv 1501.03454, "+U+"1501.03454, abstract: measurable holomorphic motions",
"Axiom A polynomial skew products of C^2 and their postcritical sets, arXiv 0704.0942, "+U+"0704.0942, searched for an overlap only, nothing used",
]
open('out/sources.md','w').write("# Sources opened\n\n"+"\n".join("- "+x+"." for x in src)+"\n\nWork on saddle connections and implosion in polynomial skew products by Inou and Nakane appeared in search results, but the text could not be opened. Nothing is taken from it.\n")

title="No: for all k,d>=2 some weakly stable family on P^k lacks local conjugacy on the small Julia set"
assert len(title)<=110,len(title)
r={[setup field],"claim":"negative result","title":title,
"open_part":"The whole question: must every parameter of a weakly stable family have a neighbourhood on which the maps are topologically conjugate on the small Julia sets. The answer is no, for every k >= 2 and every d >= 2.",
"builds_on":"None",
"result":"The answer is no in every dimension $k \\ge 2$ and every degree $d \\ge 2$. An explicit example on $P^2$ is $F_\\lambda(z,w) = ((25/6)(4z^3-3z), (1+(1+4z)/1000)w + w^2 + (1/3+\\lambda)w^3)$ with $|\\lambda| < 1/1000$. All repelling cycles in the small Julia set are followed holomorphically over the whole parameter disc, and they stay repelling. The line $w=0$ is a saddle connection inside the small Julia set, and its multipliers $a<1<b$ do not depend on $\\lambda$. Because $\\log a/\\log b$ is irrational, every conjugacy between two maps of the family commutes with multiplication by positive reals in the linearising coordinate at the repelling end of the connection. This forces the modulus of the multiplier $\\mu$ at another repelling fixed point of the fibre to be equal for both maps, but this modulus changes with $\\lambda$. At one explicit parameter $\\mu = 1999/500 + i/1000$, and that parameter has no neighbourhood of conjugate maps. For $d \\ge 3$ such skew products exist in all degrees, for $d=2$ the family $(70z^2-35+\\lambda w^2, (1+z/1000)w+w^2)$ works, and in all these families almost every parameter has no such neighbourhood.",
"checker_note":"The program verify.py checks the constants, the critical orbit enclosure and the multiplier formulas in exact arithmetic, with negative controls, plus a floating point consistency test. Weak stability and non-conjugacy themselves rest on the written proof in proof.md.",
"sources":src,"software":"Python 3.12.9, numpy 2.3.4, sympy 1.14.0",
"notes":["Method: a saddle connection with irrational log ratio inside the small Julia set makes every conjugacy radially homogeneous, which preserves the modulus of a second multiplier.",
"Hypotheses: none on the conjugacy. It need not be close to the identity or depend on the parameter.",
"The explicit parameter without a neighbourhood is given for k=2, d=3 (and products). For the other cases almost every parameter has the property.",
"Open: whether conjugacy holds on an open dense set of parameters in general stable families, and the case of families that are uniformly expanding on part of the small Julia set only.",
"Closest earlier results: Dujardin, arXiv 1610.01785, Theorem 5.1, has a stable family with persistent tangencies, but outside the small Julia set. Palis 1978 has the modulus log a/log b, which is constant in the present families. Berteloot and Bianchi (2018) only ask for counterexamples.",
"New: a counterexample on the small Julia set itself, for all k and d, and the modulus of a second multiplier as an invariant of conjugacy."],
[setup field]}
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)

open('out/README.md','w').write(r"""# Weak stability does not give local conjugacy on the small Julia set

**Answer: no, for every k >= 2 and every d >= 2.** There are weakly stable holomorphic families of degree d endomorphisms of P^k in which almost every parameter has no neighbourhood of maps that are topologically conjugate to it on the small Julia set.

The question is posed in Dujardin, arXiv 2109.04185, section 2.2.3: "As before, a remaining issue is whether this notion of weak $J^*$-stability implies structural stability on $J^*$."

Explicit example (k = 2, d = 3, |lambda| < 1/1000):

    F(z,w) = ( (25/6)(4z^3 - 3z),  (1 + (1+4z)/1000) w + w^2 + (1/3 + lambda) w^3 )

The parameter lambda_0 = (Y - 1/1000)/Y^2 - 1/3 with Y = 3 + i/1000 has no neighbourhood as in the question.

## Why

The line w = 0 is a saddle connection inside the small Julia set. Its multipliers a < 1 < b do not depend on lambda, and log a / log b is irrational. So the connection carries all real scales. Every conjugacy must then commute with multiplication by positive reals in the linearising coordinate at the repelling end. This forces equal moduli of the multiplier mu at a second repelling point of the same fibre. But |mu| varies with lambda.

## Claims

1. Degree d >= 3, all k >= 2: skew product families with the stated properties exist (Theorem 1). Proved in `proof.md`. The program checks that the multipliers used are not constant.
2. The cubic example is weakly stable, and lambda_0 has no neighbourhood of conjugate maps (Theorem 2). Proved in `proof.md`. The program checks all constants and the enclosure of the critical orbits in exact arithmetic.
3. Degree 2, all k >= 2: the family (70z^2 - 35 + lambda w^2, (1 + z/1000) w + w^2), |lambda| < 1/1000, has the same properties (Theorem 3). Proved in `proof.md`. The program checks the constants of Lemmas 12 to 21.
4. Exact multipliers: mu(lambda_0) = 1999/500 + i/1000 in the cubic example, and mu'(0) lies between 3.72e-5 and 3.73e-5 in the quadratic one. Checked exactly by the program.
5. Numerical consistency: cycles of the quadratic family up to period 3, the passage limit, and directions near the repelling point behave as the lemmas say. This is a floating point test and no part of the proof.

A PASS line refers to the tested part only. Weak stability and non-conjugacy are established by the written proof, not by the program.

## Reproduce

`python3 -I verify.py` runs in a few seconds and needs numpy and sympy. The saved output is `check_output.txt`. Further floating point experiments are in `src/`, with output in `runs/`.

## Closest earlier results and what is new

- Dujardin, arXiv 1610.01785, Theorem 5.1: a stable family with persistent homoclinic tangencies. The saddle set there lies outside the small Julia set, so it says nothing about conjugacy on it.
- Palis 1978: the modulus log a / log b of a saddle connection. It is constant in the families here, so it does not separate the maps. The hitting time comparison at the end of the proof is of his type.
- Berteloot and Bianchi 2018, section 10.2, question (H): asks for counterexamples to holomorphic motion of Julia sets in stable families, and gives none.
- arXiv 2405.12033: conjugacy does hold near uniformly expanding maps, and motions exist on sets of full measure. This does not conflict with the result, since the maps here have a saddle in the small Julia set.

New are the counterexample on the small Julia set itself, for all k and d, and the use of radial homogeneity to make |mu| an invariant.

## What stays open

The question as stated is settled. Not treated: whether an open dense set of parameters in a general stable family has local conjugacies, and the analogous question for polynomial automorphisms of C^2.
""")
with open('out/log.md','a') as f: f.write(open('probe2/logadd.txt').read())
with open('notes.md','a') as f: f.write(open('probe2/chk.txt').read())
E
N=$(date -u +'%Y-%m-%d %H:%M UTC')
cat > probe2/logadd.txt <<E
- 2026-12-31 11:56 UTC. Finished the first full text of both parts: degree at least three (skew products) and degree two (perturbed skew product).
- 2026-12-31 12:00 UTC. First run of the checker. One negative control was wrong: it expected the critical orbit enclosure to fail for a coefficient error of 1/10, but the enclosure still succeeds there. The controls now use a coefficient error of 1 and a multiplier error of 1/50, which do fail. No constant of the proof changed.
- 2026-12-31 12:03 UTC. All five claims pass. Repeated the public issue search (no issue on this problem), the citation search and four web searches (including theses, personal pages and the general theorem). No proof and no counterexample found.
- $N. Read both parts again line by line. Corrected two cross-references and made the citations point to the opened sources. Reran the floating point experiments, output in runs/.
E
cat > probe2/chk.txt <<'E'

## Self-attack checklist (after full reread of Parts I and II)
- Direction of bounds: SIN used as upper, SINL/COSL as lower bounds. sin(2/5) in entry() is a lower bound (right: rho/|c| < it). Disc radii rounded up, centre rounding error added to the radius. OK
- Printed numbers: mu'(0) in (3.72e-5,3.73e-5) tested with these digits exactly. |lambda_0|<1/6000 exact. 0.0896, 0.093, 0.0071, 0.008015 tested as printed. OK
- PASS meaning: every claim line names the tested part. Theorems rest on proof.md. OK
- Lemma ends: Phi tested on rho' in [0,2/5], s in [0.999,1.001], X=0 and 2 (affine in X). Sector at |eta|=0, 0.2, 0.4 and y=r/2, r by hand. Pi=1 case in Props 1 and 3 handled. lambda=0 in Lemma 12(c) fine. Non-invertible derivative in Lemma 17 handled.
- Model: J = support of max entropy measure, conjugacy on all of J, weak stability with N=M. Same as question.
- Claim type: counterexample to the whole statement, all k,d: negative result. No conditional step.
- Closest earlier result named in README and summary.json.
- No stored mpmath constants, everything rational. Interval helper only used in phi_max.
E
python3 -I probe2/fin.py
grep -c ';' out/*.md out/summary.json out/check_output.txt; grep -rn -i 'notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes\.md\|claude\|list_issues\.py\|user\|probe2' out | head
grep -n '\\\\,\|\\\\\\\\' out/summary.json | head -3 | cut -c1-100
(cd out && python3 -I verify.py > check_output.txt; echo exit $?; tail -1 check_output.txt); ls -R out | head -30
python3 -I /TOOLS/read_paper.py 1202.6099 --lines 1-14 | cut -c1-200; head -c 1500 dl/palis/palis.txt; date -u; python3 -I /TOOLS/list_issues.py PC-13468 | tail -2
````

### TOOL RESULT  2026-12-31T12:05:07

````
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
out/summary.json:0
out/check_output.txt:0
grep: out/__pycache__/verify.cpython-312.pyc: binary file matches
exit 0
ALL PASS
out:
README.md
__pycache__
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py

out/__pycache__:
verify.cpython-312.pyc

out/runs:
cubic_and_higher_trap.txt
cubic_passage.txt
quadratic_cycles.txt
quadratic_tubes.txt

out/src:
cubic_and_higher_trap.py
cubic_passage.py
quadratic_cycles.py
quadratic_tubes.py
    1: # Postcritical sets and saddle basic sets for Axiom A polynomial skew products on C^2
    2: 
    3: arXiv:1202.6099 (fetched 2026-12-31)
    4: 
    5: ## Abstract
    6: 
    7: Investigating the link between postcritical behaviors and the relations of saddle basic sets for Axiom A polynomial skew products on C^2, we characterize various properties concerning the three
    8: 
    9: Full text source: arxiv html
   10: 
   11: Postcritical sets and saddle basic sets for Axiom A
   12: polynomial skew products on ${\mbox{\bbf C}}^{2}$
   13: 
   14: Shizuo Nakane Tokyo Polytechnic University
               Astérisque
            J. PALIS
            Adifferentiableinvariantoftopologicalconjugacies
            andmoduliofstability
            Astérisque, tome 51(1978),p. 335-346
            <http://www.numdam.org/item?id=AST_1978__51__335_0>
               ©Société mathématique de France, 1978, tous droits réservés.
               L’accès aux archives de la collection « Astérisque » (http://smf4.emath.fr/
               Publications/Asterisque/) implique l’accord avec les conditions générales d’uti-
               lisation (http://www.numdam.org/conditions). Toute utilisation commerciale ou
               impression systématique est constitutive d’une infraction pénale. Toute copie
               ou impression de ce ﬁchier doit contenir la présente mention de copyright.
                          Article numérisé dans le cadre du programme
                         Numérisation de documents anciens mathématiques
                                 http://www.numdam.org/
           Société Mathématique de France 
           Astérisque 51 (1978) p.335­346 
                 A Differentiable Invariant of Topological Conjugacies 
                                  and Moduli of Stability 
                                          J. Palis 
                      We discuss here a differentiable invariant that arises 
           when we consider topological conjugacies of a certain claThu Dec 31 12:05:07 UTC 2026
0 issue(s) name PC-13468
````

### TOOL CALL Bash  2026-12-31T12:05:15

````
command:
cd /WORK; rm out/__pycache__/verify.cpython-312.pyc && rmdir out/__pycache__
sed -i 's/Postcritical sets and saddle basic sets for Axiom A/S. Nakane, Postcritical sets and saddle basic sets for Axiom A/' out/sources.md out/summary.json
echo "- $(date -u +'%Y-%m-%d %H:%M UTC'). Wrote the final files. Final run of the checker passes. Last public issue search shows no issue on this problem." >> out/log.md
python3 -I -c "
import json;d=json.load(open('out/summary.json'));print(d['setup field'],d['claim'],len(d['title']),len(d['sources']),d['title'])"; grep -c 'S. Nakane' out/sources.md out/summary.json; grep -n 'Lemma 10)\|Sections 6 to 9\|0810' out/proof.md | cut -c1-90; tail -3 out/log.md | cut -c1-120; ls out; du -sh out
````

### TOOL RESULT  2026-12-31T12:05:15

````
[setup value] negative result 96 15 No: for all k,d>=2 some weakly stable family on P^k lacks local conjugacy on the small Julia set
out/sources.md:1
out/summary.json:1
5:family that is not a skew product. It uses Sections 6 to 9 of Part I as a pattern, and e
52:multiplication by positive reals in the linearising coordinate at $(z_1,0)$ (Lemma 10).
179:We use the equidistribution theorem (see Dinh-Sibony, arXiv:0810.0811, Theorem 1.4.1):
188:For $k>2$, $F$ is the product of the map $F^{(2)}$ for $k=2$ and $k-2$ copies of $p$. 
397:(b) $\{x\in K_\lambda:w(x)\in D_{2/5}\}$ is relatively open in $K_\lambda$ and contain
- 2026-12-31 12:03 UTC. All five claims pass. Repeated the public issue search (no issue on this problem), the citation 
- 2026-12-31 12:05 UTC. Read both parts again line by line. Corrected two cross-references and made the citations point 
- 2026-12-31 12:05 UTC. Wrote the final files. Final run of the checker passes. Last public issue search shows no issue 
README.md
check_output.txt
log.md
proof.md
summary.json
runs
sources.md
src
verify.py
176K	out
````

## ASSISTANT  2026-12-31T12:05:16

Done.

## USER  2026-12-31T12:13:15

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T12:13:19

````
command:
cd /WORK; date -u; ls -la . out; wc notes_review.md; head -c 16000 notes_review.md
````

### TOOL RESULT  2026-12-31T12:13:19

````
Thu Dec 31 12:13:19 UTC 2026
.:
total 180
drwxrwxr-x    8 user user  4096 Dec 31 12:13 .
drwxrwxr-x 1897 user user 69632 Dec 31 12:12 ..
-rw-rw-r--    1 user user  7951 Dec 31 11:26 notes_statement.md
-rw-rw-r--    1 user user 10086 Dec 31 11:27 code_search.md
drwxrwxr-x    5 user user  4096 Dec 31 11:41 dl
drwxrwxr-x    2 user user  4096 Dec 31 11:20 input
-rw-rw-r--    1 user user  2895 Dec 31 12:05 notes.md
drwxrwxr-x    4 user user  4096 Dec 31 12:05 out
-rw-rw-r--    1 user user  3869 Dec 31 11:26 notes_plan.md
-rw-rw-r--    1 user user  5654 Dec 31 11:35 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 11:25 probe
drwxrwxr-x    2 user user  4096 Dec 31 12:05 probe2
-rw-rw-r--    1 user user  8797 Dec 31 12:13 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 31 11:59 runs
-rw-rw-r--    1 user user     0 Dec 31 12:13 setup_record.json.lock

out:
total 148
drwxrwxr-x 4 user user  4096 Dec 31 12:05 .
drwxrwxr-x 8 user user  4096 Dec 31 12:13 ..
-rw-rw-r-- 1 user user  3734 Dec 31 12:05 README.md
-rw-rw-r-- 1 user user  3325 Dec 31 12:05 check_output.txt
-rw-rw-r-- 1 user user  1410 Dec 31 12:05 log.md
-rw-rw-r-- 1 user user 90284 Dec 31 12:05 proof.md
-rw-rw-r-- 1 user user  6287 Dec 31 12:05 summary.json
drwxrwxr-x 2 user user  4096 Dec 31 12:03 runs
-rw-rw-r-- 1 user user  3396 Dec 31 12:05 sources.md
drwxrwxr-x 2 user user  4096 Dec 31 12:03 src
-rw-rw-r-- 1 user user 16307 Dec 31 12:01 verify.py
  97 1494 8797 notes_review.md
[setup line removed]
Closest earlier result: Dujardin, arXiv 1610.01785, Theorem 5.1 (a J*-stable family on P^2 with a persistent homoclinic tangency, where the instability sits outside J*). The question itself is stated as open in Dujardin, arXiv 2109.04185, section 2.2.3. No public proof or counterexample found.
[setup line removed]

# Review report, PC-13468 (2026-12-31, 12:05 to 12:13 UTC)

## Does it settle the whole question?

Question, part by part (from input/problem.json):

1. "Fix k >= 2 and d >= 2, holomorphic family of degree d self-maps of CP^k over a connected complex manifold M." Settled. Theorem 1 gives
   families for all k >= 2, d >= 3. Theorem 3 gives d = 2, all k >= 2. M is a disc. The maps are shown to extend to P^k (no common zero of
   the top degree parts). The statement accepts one family, and Theorem 2 (k = 2, d = 3, explicit) alone is enough.
2. "J_lambda = support of the measure of maximal entropy." Settled in this sense. Lemma 6 identifies it (equidistribution of preimages,
   Dinh-Sibony Theorem 1.4.1) and Lemma 18/20 do it for d = 2. No other Julia set is substituted.
3. "Weakly stable, the same N for all cycles of all periods, staying repelling and staying in J_lambda." Settled. Proposition 1 (and
   Proposition 3 plus Lemma 20(b) for d = 2) gives N = M for all repelling cycles in J, with the cycles staying repelling and in J_lambda.
4. "Must every lambda_0 have a neighbourhood on which F_lambda|J_lambda is conjugate to F_lambda_0|J_lambda_0, h a homeomorphism with
   h F_lambda_0 = F_lambda h at every point." Settled, answer no. Proposition 2 uses nothing about h except that it is a conjugacy on all
   of J. It need not be near the identity, need not respect fibres, need not depend on lambda. Explicit lambda_0 in Theorem 2.

No word narrowed. No "for large", no added hypothesis, same model. Claim type "full solution / negative r
[... 6828 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:13:30

````
command:
cd /WORK; T=/TOOLS
grep -n -i "revis\|review" [setup file] | cut -c1-220; head -c 1800 code_search.md; echo; echo ==== PALIS; grep -n -i "linear\|irrational\|rational\|homogen" dl/palis/palis.txt | cut -c1-170 | head -40
echo ==== 1710; python3 -I $T/read_paper.py 1710.11502 | head -40 | cut -c1-700
python3 -I $T/read_paper.py 1710.11502 --grep "linear conformal" | cut -c1-400 | head -20
python3 -I $T/read_paper.py 1710.11502 --grep "irrational" | cut -c1-300 | head -20
````

### TOOL CALL WebSearch  2026-12-31T12:13:31

````
query:
Inou Nakane saddle connection polynomial skew products discontinuity of fiber Julia sets implosion Indiana University Mathematics Journal 2019 arXiv

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T12:13:31

````
query:
conjugacy of diffeomorphisms heteroclinic saddle connection irrational log eigenvalue ratio conjugacy restricted to separatrix is linear power map moduli de Melo Dufraine Posthumus arXiv

mode:
standard
````

### TOOL RESULT  2026-12-31T12:13:31

````
13:   reviewers change or remove targets in that thread. If somebody posts a solution meanwhile, compare honestly: go on only if
31:   result back from the independent review (9 of the first 79):
125:  public: never name the working files outside it there (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md, list_issues.py, this file). Write "the plan",
# Files in public GitHub repositories that match PC-13468 (2026-12-31 11:26 UTC)

- `"2109.04185" extension:md`: 0 matches, 0 after removing paper lists
- `"2405.12033" extension:md`: 0 matches, 0 after removing paper lists
- `"2611.06211" extension:md`: 0 matches, 0 after removing paper lists
- `endomorphisms Topological projective extension:md`: 1848 matches, 43 after removing paper lists
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/AnalyticStacks/PROGRESS.md
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/CMRankZeroConverse/README.md
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/CompactOperators/README.md
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/DiamondsAndVStacksPartII/README.md
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/EnriquesSurfaces/README.md
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/Foams/README.md
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/HilbertModules/README.md
  - TauCetiProject/TauCetiRoadmap, https://github.com/TauCetiProject/TauCetiRoadmap/blob/266ccf605073d3faec05b379f26fc591e27a96c4/TauCetiRoadmap/IndexTheory/README.md
  - TauCetiProject/TauCetiRoadmap, htt
==== PALIS
133:                                        linearizable near hyperbolic singularities [j] . Thus we 
134:                      may assume that the flow X^ generated by X is linear in neigh­
172:                   and Y as follows. In U , U / we use the linear structures 
269:                                  f and f are C linearizable [3]. Take points 
295:                     along L expressed in terms of the linearizing system for f in 
==== 1710
cache file: /PAPERS/1710.11502.txt (979 lines)
# Moduli of 3-dimensional diffeomorphisms with saddle-foci

arXiv:1710.11502 (fetched 2026-12-31)

## Abstract

We consider a space $\mathcal{U}$ of 3-dimensional diffeomorphisms $f$ with hyperbolic fixed points $p$ the stable and unstable manifolds of which have quadratic tangencies and satisfying some open conditions and such that $Df(p)$ has non-real expanding eigenvalues and a real contracting eigenvalue. The aim of this paper is to study moduli of diffeomorphisms in $\mathcal{U}$. We show that, for a generic element $f$ of $\mathcal{U}$, all the eigenvalues of $Df(p)$ are moduli and the restriction of a conjugacy homeomorphism to a local unstable manifold is a uniquely determined linear conformal map.

Full text source: arxiv html

section headings:
   38: ###### Abstract.
   50: ###### Key words and phrases:
   53: ###### 2010 Mathematics Subject Classification
  104: ###### Theorem A .
  140: ###### Remark 0.1 .
  160: ###### Theorem B .
  197: ## 1. Front curves and folding curves
  230: ### 1.1. Construction of unstable bent disks, front curves and folding curves
  292: ###### Remark 1.1 .
  311: ### 1.2. Construction of convergent sequence of unstable bent disks
  377: ## 2. Limit straight segments
  383: ### 2.1. Sequences of folding curves converging to straight segments
  458: ###### Lemma 2.1
[... 2162 more characters cut ...]
````

### TOOL RESULT  2026-12-31T12:13:37

````
Web search results for query: "Inou Nakane saddle connection polynomial skew products discontinuity of fiber Julia sets implosion Indiana University Mathematics Journal 2019 arXiv"

Links: [{"title":"Fiber Julia sets of polynomial skew products with super-saddle fixed points","url":"https://www.ams.org/proc/2021-149-06/S0002-9939-2021-15345-8/"},{"title":"Theory of implosion in complex dynamics in dimensions one and higher and its applications","url":"https://kaken.nii.ac.jp/grant/KAKENHI-PROJECT-16K05213"},{"title":"Postcritical sets and saddle basic sets for Axiom A polynomial skew products on 2superscript2{\\mbox{\\bbf C}}^{2}","url":"https://ar5iv.labs.arxiv.org/html/1202.6099"},{"title":"www.kurims.kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1807-08.pdf"},{"title":"kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1762-12.pdf"},{"title":"www.cambridge.org","url":"https://www.cambridge.org/core/journals/ergodic-theory-and-dynamical-systems/article/postcritical-sets-and-saddle-basic-sets-for-axiom-a-polynomial-skew-products-on-mathbb-c2/A808297762B1FB57099518BA2C48D730"},{"title":"Fiber Julia sets of polynomial skew products with super-saddle fixed points","url":"https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_crossref_primary_10_1090_proc_15345"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.28577v1"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/234015568.pdf"},{"title":"kyoto-u.ac.jp","url":"https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1699-09.pdf"}]

The search found the publication details and related work, but not the arXiv version of the 2019 paper.

- **The 2019 paper:** Hiroyuki Inou and Shizuo Nakane, "An implosion arising from saddle connection in 2D complex dynamics," Indiana Univ. Math. J. 68 (2019), no. 1, 35–61. The DOI is 10.1512/iumj.2019.68.7577.
- **Main result:** A grant summary says that an analogous phenomenon to parabolic implosion occurs when a skew product map in dimension two has an orbit connecting two saddle fixed points. The authors found this numerically, then proved it by showing that the iterates converge to a Lavaurs map, so fiber Julia sets converge to the fiber Julia-Lavaurs set.
- **Follow-up work:** Nakane's 2021 Proc. AMS paper, "Fiber Julia sets of polynomial skew products with super-saddle fixed points," treats the case where the map is not invertible at a saddle fixed point. There, the Lavaurs map must be identically zero. As a result, the limits of fiber Julia sets have non-empty interiors.
- **Gap:** No result gave the arXiv listing or the arXiv identifier for the Inou–Nakane paper. A search for that listing would be needed to confirm it.


````

### TOOL RESULT  2026-12-31T12:13:38

````
Web search results for query: "conjugacy of diffeomorphisms heteroclinic saddle connection irrational log eigenvalue ratio conjugacy restricted to separatrix is linear power map moduli de Melo Dufraine Posthumus arXiv"

Links: [{"title":"homoclinic points and moduli","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B78AF9D2DF3B959AB41DA34671B979A0/S0143385700005022a.pdf/homoclinic-points-and-moduli.pdf"},{"title":"hashimoto shinobu fulltext","url":"https://tokyo-metro-u.repo.nii.ac.jp/record/7841/files/hashimoto_shinobu_fulltext.pdf"},{"title":"Moduli of 3-dimensional diffeomorphisms with saddle-foci","url":"https://ar5iv.arxiv.org/html/1710.11502"},{"title":"arxiv.org","url":"https://www.arxiv.org/pdf/1804.08400"},{"title":"attachment file","url":"https://researchmap.jp/read0186395/published_papers/18700432/attachment_file.pdf"},{"title":"Infinitely Many Moduli of Stability at the Dissipative Boundary of Chaos","url":"https://arxiv.org/pdf/1709.01045"},{"title":"diffeomorphisms on surfaces with a finite number of moduli","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2B3D1FBD2CB73FB2E549A7D85F105D2C/S0143385700004120a.pdf/diffeomorphisms-on-surfaces-with-a-finite-number-of-moduli.pdf"},{"title":"On 2-diffeomorphisms with one-dimensional basic sets and a finite number of moduli","url":"https://arxiv.org/pdf/1608.00439"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/225138772.pdf"},{"title":"On 2-diffeomorphisms with one-dimensional basic sets and a finite number of moduli","url":"https://ar5iv.labs.arxiv.org/html/1608.00439"}]

I ran one search. It did not turn up a paper by de Melo, Dufraine, and Posthumus, and it did not confirm the "linear power map" statement. The results do cover the surrounding theory.

- **Palis's invariant:** For saddle connections, the ratio of log contracting to log expanding eigenvalues is preserved under conjugacy, and this holds under ordinary conditions. Palis proved that the ratio of logs of the contracting and expanding eigenvalues agrees across the two systems under ordinary conditions.
- **de Melo's result:** When that ratio is irrational, the conjugacy restricted to the unstable manifold of the saddle is a local diffeomorphism. de Melo showed that the restriction of the conjugacy homeomorphism to the unstable manifold of the saddle is a local diffeomorphism when the ratio is irrational.
- **Posthumus's extension:** Posthumus proved the homoclinic version of the Palis and de Melo results for saddles with a homoclinic quadratic tangency, and the same ratio identity holds. If the ratio is irrational, the eigenvalues are also moduli.
- **3D analogue:** Hashimoto's work on 3-dimensional diffeomorphisms with saddle-foci finds that the restriction of the conjugacy to the local unstable manifold is a uniquely determined linear conformal map. The same paper states that the eigenvalues are proved to be moduli without the assumption that the log ratio is irrational.

Hashimoto's 2D cubic-tangency paper also restates the Palis and de Melo results, which may help you locate the original statements. I did not find the specific arXiv paper you named, so the "linear power map" claim on the separatrix remains unverified. Searching arXiv directly for the de Melo–Dufraine–Posthumus authors would be the next step.


````

### TOOL CALL Bash  2026-12-31T12:13:51

````
command:
cd /WORK; T=/TOOLS
python3 -I $T/read_paper.py 1710.11502 --lines 62-100 | cut -c1-600; python3 -I $T/read_paper.py 1710.11502 --lines 160-190 | cut -c1-400
python3 -I $T/read_paper.py 1710.11502 --grep "Melo" | cut -c1-250; grep -n -i "saddle connection\|implosion\|Inou" dl/rims/1807-08.txt | head -12 | cut -c1-200
mkdir -p dl/kaken; curl -sL -m 40 -A 'Mozilla/5.0 (compatible; generic-research-client)' -o dl/kaken/k.html https://kaken.nii.ac.jp/grant/KAKENHI-PROJECT-16K05213/; wc -c dl/kaken/k.html; python3 -I - dl/kaken/k.html <<'E'
import sys,re,html
t=html.unescape(re.sub(r'<[^>]+>',' ',open(sys.argv[1],errors='replace').read()));t=re.sub(r'\s+',' ',t)
for m in re.finditer(r'Lavaurs|saddle',t): print(m.start(),t[max(0,m.start()-250):m.start()+250]);print('--')
E
cat > probe2/d2pass.py <<'E'
"""Independent floating point test of the passage lemma (Lemma 23) for the quadratic family, 40 digits, own code."""
from mpmath import mp, mpf, mpc, sqrt
mp.dps = 40
lam = mpc('0.0006', '-0.0007'); z0, z1 = mpf(-7)/10, mpf(5)/7
A = lambda z: 1+z/1000
def zs(n):                       # backward orbit of z1 with negative signs
    out = [z1]
    for _ in range(n): out.append(-sqrt((1+out[-1]/35)/2) if len(out) < 60 else z0)
    return out
def orbit(base, w0):             # base = itinerary orbit [zeta_n,...,zeta_0], point of the invariant tube with given w0
    n = len(base)-1; z = list(base)
    for _ in range(8):           # contraction: recompute w forward, z backward
        w = [w0]
        for i in range(n): w.append(A(z[i])*w[i]+w[i]**2)
        for i in range(n-1, -1, -1):
            r = sqrt(mpf(1)/2+(z[i+1]-lam*w[i]**2)/70); z[i] = r if base[i] > 0 else -r
    return z, w
w0 = mpc('-0.004', '0.009'); a = A(z0)
def ratio(n):
    zz = zs(n); base = zz[::-1]; z, w = orbit(base, w0); P = mpf(1)
    for t in zz[1:]: P *= A(t)
    res = max(abs(70*z[i]**2-35+lam*w[i]**2-z[i+1]) for i in range(n))
    return w[-1]/P, res, P/a**n
N = 60000; _, w = orbit([z0]*(N+1), w0); psi = w[-1]/a**N
print("psi", mp.nstr(psi, 12))
for n in (4000, 12000, 30000):
    q, res, C = ratio(n); print(n, "relative error", mp.nstr(abs(q/psi-1), 5), "orbit residual", mp.nstr(res, 3), "Pi_n/a^n", mp.nstr(C, 12))
E
(time timeout 300 python3 -I probe2/d2pass.py) 2>&1 | head
````

### TOOL RESULT  2026-12-31T12:14:21

````
62: there exists a homeomorphism $h:M\to M$ with $g=h\circ f\circ h^{-1}$.
   63: A modulus for a certain class of vector fields is defined similarly.
   64: We say that a set $\mu_{\mathcal{N}}$ of moduli is complete if any $f$, $g\in\mathcal{N}$
   65: with $m(f)=m(g)$ for all $m\in\mu_{\mathcal{N}}$ are topologically conjugate.
   66: For given vector fields $X$, $Y$ on $M$, a candidate for a conjugacy homeomorphism between
   67: $X$ and $Y$ is found in a usual manner.
   68: In many cases, such a map is well defined in a most part of $M$.
   69: So it remains to show that the map is extended to a homeomorphism on $M$ by using the condition that
   70: $X$ and $Y$ have the same value for any moduli in $\mu_{\mathcal{N}}$.
   71: On the other hand, in the diffeomorphism case, it would be difficult to find a complete set of
   72: moduli except for very restricted classes $\mathcal{N}$ in $\mathrm{Diff}^{r}(M)$.
   73: 
   74: First we consider the case that $\dim M=2$ and $f_{j}$ $(j=0,1)$ are elements of $\mathrm{Diff}^{r}(M)$ $(r\geq 2)$ with two saddle fixed points $p_{j}$, $q_{j}$.
   75: Suppose moreover that $W^{u}(p_{j})$ and $W^{s}(q_{j})$ have a quadratic heteroclinic tangency $r_{j}$
   76: and there exists a conjugacy homeomorphism $h$ between $f_{1}$ and $f_{2}$ with
   77: $h(p_{0})=p_{1}$, $h(q_{0})=q_{1}$ and $h(r_{0})=r_{1}$.
   78: Then, Palis [ Pa ] proved that
   79: $\dfrac{\log|\lambda_{0}|}{\log|\mu_{0}|}=\dfrac{\log|\lambda_{1}|}{\log|\mu_{1}|}$ holds
   80: under ordinary conditions,
   81: where $\lambda_{j}$ is the contracting eigenvalue of $Df(p_{j})$ and
   82: $\mu_{i}$ is the expanding eigenvalue of $Df(q_{j})$.
   83: In [ Po ] , Posthumus proved that the homoclinic version of Palis’ results.
   84: In fact, he proved that, if $f_{j}$ $(j=0,1)$ has a saddle fixed point $p_{j}$ with a homoclinic quadratic tangency,
   85: then $\dfrac{\log|\lambda_{0}|}{\log|\mu_{0}|}=\dfrac{\log|\lambda_{1}|}{\log|\mu_{1}|}$ holds,
   86: where $\lambda_{j},\mu_{j}$ are the contracting and expanding eigenvalues of $Df(p_{i})$.
   87: Moreover, he showed that, by using some results of de Melo [ dM ] ,
   88: $\lambda_{0}=\lambda_{1}$ and $\mu_{0}=\mu_{1}$ hold if $\dfrac{\log|\lambda_{0}|}{\log|\mu_{0}|}$ is irrational.
   89: We refer to [ dMP , dMvS , PT , MP1 , GPvS , Ha ] and references therein for more results on
   90: moduli of 2-dimensional diffeomorphisms.
   91: Moduli for 2-dimensional flows with saddle-connections are studied by Palis [ Pa ] and Takens
   92: [ Ta ] and so on.
   93: In those papers, they present finite sets of moduli which are complete in a
   94: neighborhood of the saddle connection in $M$.
   95: 
   96: In this paper, we consider 3-dimensional diffeomorphisms $f$ with a hyperbolic fixed
   97: point $p$ such that $W^{u}(p)$ and $W^{s}(p)$ have a quadratic tangency and $Df(p)$ has non-real
   98: expanding eigenvalues $re^{\pm\sqrt{-1}\theta}$ with $r>1$ and a contracting eigenvalue $0<\lambda<1$.
   99: Moduli for diffeomorphisms of dimension more than two have been already studied by
  100: [ NPT , Du2 , MP2 ] and so on.
  160: ###### Theorem B .
  161: 
  162: Under the assumptions in Theorem A , suppose moreover that $\theta_{0}/2\pi$ is irrational.
  163: Then the following conditions hold.
  164: 
  165: (1)
  166: 
  167: $\lambda_{0}=\lambda_{1}$ and $r_{0}=r_{1}$ .
  168: 
  169: (2)
  170: 
  171: The restriction $h|_{W_{\mathrm{loc}}^{u}(p_{0})}:W_{\mathrm{loc}}^{u}(p_{0})\to W_{\mathrm{loc}}^{u}(p_{1})$ is
  172: a uniquely determined linear conformal map.
  173: 
  174: In contrast to Posthumus’ results for 2-dimensional diffeomorphisms,
  175: the eigenvalues $\lambda_{0}$ and $r_{0}$ are proved to be moduli without the assumption that
  176: $\dfrac{\log\lambda_{0}}{\log r_{0}}$ is irrational.
  177: 
  178: The restriction $h|_{W_{\mathrm{loc}}^{u}(p_{0})}$ is said to be a linear conformal map if $h|_{W_{\mathrm{loc}}^{u}(p_{0})}$
  179: is represented as
  180: 
[... 10717 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:14:34

````
command:
cd /WORK; T=/TOOLS
python3 -I $T/read_paper.py 1710.11502 --lines 18-37 | cut -c1-200; python3 -I $T/read_paper.py 1710.11502 --lines 888-912 | cut -c1-200
sed -n '18,75p;262,340p' dl/palis/palis.txt | sed 's/  */ /g' | cut -c1-140
grep -n "Cremer point \$x\$ lies\|critical orbit, because by (b)" out/proof.md | cut -c1-80
````

### TOOL RESULT  2026-12-31T12:14:34

````
18: E-mail address: [email redacted]
   19: 
   20: ,
   21: Shin Kiriki
   22: 
   23: Address:
   24: Department of Mathematics, Tokai University, 4-1-1 Kitakaname,
   25: Hiratuka Kanagawa, 259-1292, Japan.
   26: E-mail address: [email redacted]
   27: 
   28: and
   29: Teruhiko Soma
   30: 
   31: Address: Department of Mathematical Sciences,
   32: Tokyo Metropolitan University,
   33: Minami-Ohsawa 1-1, Hachioji, Tokyo 192-0397, Japan.
   34: E-mail address: [email redacted]
   35: 
   36: Date: August 24, 2026
   37: 
  888: Regular Chaotic Dynam. 23 (2018), no. 3, 227–247.
  889: 
  890: [dM]
  891: 
  892: W. de Melo,
  893: Moduli of stability of two-dimensional diffeomorphisms,
  894: Topology 19 (1980), no. 1, 9–21.
  895: 
  896: [dMP]
  897: 
  898: W. de Melo and J. Palis,
  899: Moduli of stability for diffeomorphisms,
  900: Global theory of dynamical systems, Proc. Internat. Conf., Northwestern Univ.,
  901: Evanston, Ill., 1979, pp. 318–339, Lecture Notes in Math., 819, Springer, Berlin, 1980.
  902: 
  903: [dMvS]
  904: 
  905: W. de Melo and S. J. van Strien,
  906: Diffeomorphisms on surfaces with a finite number of moduli,
  907: Ergodic Theory Dynam. Sys. 7 (1987), no. 3, 415–462.
  908: 
  909: [Du1]
  910: 
  911: E. Dufraine, Some topological invariants for three-dimensional flows, Chaos 11 (2001), 443–448.
  912: 
 A Differentiable Invariant of Topological Conjugacies 
 and Moduli of Stability 
 J. Palis 
 We discuss here a differentiable invariant that arises 
 when we consider topological conjugacies of a certain class of 
 dynamical systems (diffeomorphisms or vector fields). These 
 dynamical systems exhibit a pair of hyperbolic periodic orbits 
 of saddle type whose stable and unstable manifolds meet non­
 transversely. This condition is not open or persistent in the 
 set of all dynamical systems. However, this may be the case when 
 we consider one (or more) parameter families of diffeomorphisms 
 or vector fields. Also for holomorphic vector fields near a 
 singularity, when we consider the real flow induced by the inter­
 section of its trajectories with a sphere of small radius center­
 ed at the singularity [ l] , [2] . We think that other interesting 
 situations of a similar nature may arise in dynamical systems, 
 specially when specific subsets of these systems are considered. 
 We point out that most of the results we present here will appear 
 in [7] with more general formulations and several global 
 implications, like the stability of a generic arc of gradient 
 vector fields. 
 This conjugacy invariant will be used here in quite 
 335 
 J. PALIS 
 opposite ways: on one hand we show that certain systems are 
 finitely stable (or have a finite moduli of stability) and on the 
 other there are open sets of diffeomorphisms on the sphere S 
 with an infinite moduli of stability. This last application will 
 make use of diffeomorphisms constructed in [5] and in fact it 
 will provide open sets of diffeomorphisms of S with infinite 
 noduli of 0­stability. As usual, 0­stability means stability 
 restricted to the non­wandering set. 
 We remark that there are quite complicate systems with 
 a finite moduli of stability. This is the case for the Lorenz 
 attractors as recently proved by Guckenheimer and Williams, In 
 [ l] , L 2] moduli of stability are determined for holomorphic vector 
 fields. 
 Let M be a C°° manifold. Two CT (r^l) diffeomor­
 phisms of M are topologically conjugate if there is a homeomor­
 phisms h of M such that hf(x) = gh(x) for all x € M. A 
 diffeomorphism f is structurally stable if any g C near f 
 is conjugate to f. Two C vector fields X and Y on M 
 are topologically conjugate if their flows and are 
 conjugate in the following sense: there is a homeomorphism h of 
 M such that h X (x) = Y h(x) for all x € M and t € IR. The 
 t t
 vector fields are topologically equivalent if there is a homeo­
 morphism of M s
[... 3742 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T12:14:34

````
command:
cd /WORK; cp probe2/d2pass.py out/src/quadratic_passage.py; python3 -I out/src/quadratic_passage.py > out/runs/quadratic_passage.txt 2>&1; echo $?; cat out/runs/quadratic_passage.txt
````

### TOOL RESULT  2026-12-31T12:15:01

````
0
psi (-0.000676423945268 + 4.21798556849e-5j)
4000 relative error 0.062534 orbit residual 9.64e-40 Pi_n/a^n 0.999985848693
12000 relative error 0.00021728 orbit residual 9.64e-40 Pi_n/a^n 0.999985848693
30000 relative error 7.2927e-10 orbit residual 1.24e-39 Pi_n/a^n 0.999985848693
````

### TOOL CALL Bash  2026-12-31T12:15:30

````
command:
cd /WORK; cat > probe2/rev.py <<'E'
import json,sys
now=sys.argv[1]
def edit(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,a[:70],s.count(a)); s=s.replace(a,b)
    open(fn,'w').write(s)
NAK="Inou and Nakane (An implosion arising from saddle connection in 2D complex dynamics, Indiana Univ. Math. J. 68 (2019)) prove that fibre Julia sets of skew products behave discontinuously when an orbit connects two saddle fixed points, with a limit of high iterates as in parabolic implosion. Nakane (Proc. AMS 149 (2021)) continues this for super-saddle points"
edit('out/proof.md',[
("It is not a point of a\ncritical orbit, because by (b) $J_\\zeta$ contains no such point.","It is not a point of a\ncritical orbit: by (H3) and (H2) every critical orbit enters $D$ and stays there, while $Q$ maps $J_\\zeta$ into itself and $J_\\zeta\\cap D=\\emptyset$, so no point of a critical orbit lies in $J_\\zeta$."),
("## 2. The base map","""What is known and what is new in this argument. The invariance of $\\log a/\\log b$ and the comparison of hitting times are due to Palis. Rigidity of conjugacies at saddle connections and tangencies with irrational modulus is also known for real
diffeomorphisms (Posthumus, with results of de Melo, as reported in the introduction of arXiv:1710.11502, and Theorem B of that paper, where a conjugacy is a linear conformal map on an unstable manifold). A limit of rescaled high iterates along a saddle connection
in a polynomial skew product, and the discontinuity of fibre Julia sets that it causes, are due to Inou and Nakane (2019). We know their result only from a published project summary, since the paper could not be opened. Lemmas 7 and 8 are of this kind, and they are proved here in full.
New are the complex version of the rigidity on the set $E$, which contains no open set and on which a conjugacy is defined only there (Lemma 10), its use at a second repelling point of the fibre (Lemma 11 and Proposition 2), and the weakly stable families themselves.

## 2. The base map"""),
])
edit('out/verify.py',[("(tested part: the multipliers at the other fixed points are not constant, Lemma 3(i). The theorem rests on the written proof)",
 "(tested part: identity of Lemma 3(i) for symbolic d, and nonzero multiplier derivative for d = 3 to 12 only. All d, and the theorem, rest on the written proof)")])
edit('out/README.md',[
("**Answer: no, for every k >= 2 and every d >= 2.**","**Answer: no, for every k >= 2 and every d >= 2.** The explicit cubic example below (Part I of the proof) alone settles the question as stated. Part II adds degree 2."),
("The program checks that the multipliers used are not constant.","The program checks the algebraic identity behind the nonconstant multipliers for symbolic d, and that the multiplier derivative is nonzero for d = 3 to 12 only. For all d this rests on the written proof."),
("runs in a few seconds and needs numpy and sympy.","runs in a few seconds. It needs a Python 3 that has numpy and sympy (used here: Python 3.12.9, numpy 2.3.4, sympy 1.14.0)."),
("Further floating point experiments are in `src/`, with output in `runs/`.","Further floating point experiments are in `src/`, with output in `runs/`. The one on the passage lemma in degree 2 also needs mpmath."),
("- Berteloot and Bianchi 2018, section 10.2","- "+NAK+". This is the known ingredient behind Lemmas 7 and 8. Neither text could be opened. The first statement is taken from the public summary of the research project (KAKEN 16K05213), the second from a search result. The summary says nothing about weak stability or conjugacy.\n- Rigidity of conjugacies when the modulus is irrational is classical for real diffeomorphisms. The introduction of Hashimoto, Kiriki and Soma, arXiv 1710.11502, reports that Posthumus, with results of de Melo, obtains equality of the eigenvalues in that case. Theorem B of the same paper has conjugacies that are linear conformal maps on an unstable manifold. The original papers of Posthumus and de Melo were not opened.\n- Berteloot and Bianchi 2018, section 10.2"),
("New are the counterexample on the small Julia set itself, for all k and d, and the use of radial homogeneity to make |mu| an invariant.","New are the counterexample on the small Julia set itself, for all k and d, the complex version of the linear rigidity for a conjugacy that is defined only on the small Julia set (Lemmas 10 and 26), and its use at a second repelling point, which makes |mu| an invariant. Linear rigidity at a saddle connection as such is not new."),
])
r=json.load(open('out/summary.json'))
r['result']=r['result'].replace("An explicit example on $P^2$ is","An explicit example on $P^2$, which alone settles the question as stated, is")
assert "alone settles" in r['result']
r['checker_note']="The program verify.py checks the constants, the critical orbit enclosure and the multiplier formulas in exact arithmetic (the general degree family only for d = 3 to 12 and one symbolic identity), with negative controls, plus a floating point consistency test. Weak stability and non-conjugacy themselves rest on the written proof in proof.md."
S=["S. Hashimoto, S. Kiriki, T. Soma, Moduli of 3-dimensional diffeomorphisms with saddle-foci, arXiv 1710.11502, https://arxiv.org/abs/1710.11502, introduction and Theorem B: report on the results of Palis, Posthumus and de Melo, and linear conformal rigidity of a conjugacy",
"Project summary KAKEN 16K05213, Theory of implosion in complex dynamics in dimensions one and higher and its applications, https://kaken.nii.ac.jp/grant/KAKENHI-PROJECT-16K05213/: summary of the results of Inou and Nakane on saddle connections in skew products, and the bibliographic data of their papers"]
r['sources']+=S
n=r['notes']; i=[k for k,x in enumerate(n) if x.startswith("Closest earlier")][0]
n.insert(i+1,"Known ingredients: discontinuity of fibre Julia sets at a saddle connection in polynomial skew products (Inou and Nakane, Indiana Univ. Math. J. 2019, and Nakane, Proc. AMS 2021, neither text could be opened), and rigidity of conjugacies with irrational modulus for real diffeomorphisms (Palis, de Melo, Posthumus, the last two as reported in arXiv 1710.11502).")
j=[k for k,x in enumerate(n) if x.startswith("New:")][0]
n[j]="New: a counterexample on the small Julia set itself, for all k and d, the complex version of the linear rigidity for a conjugacy defined only on the small Julia set, and its use at a second repelling point, which makes the modulus of its multiplier an invariant."
n.append("Part I (explicit cubic example, all d >= 3) alone settles the question as stated. Degree 2 rests on Part II.")
r['software']="Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1 (extra experiment only)"
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
s=open('out/sources.md').read(); k=s.index("\n\nWork on saddle connections")
open('out/sources.md','w').write(s[:k]+"".join("\n- "+x+"." for x in S)+"\n\nNot opened, named for credit only: Inou and Nakane, Indiana Univ. Math. J. 68 (2019) 35-61 (known from the project summary above), Nakane, Proc. AMS 149 (2021) 2539-2550 (known from the project summary and a search result), and the papers of de Melo and Posthumus (known from arXiv 1710.11502). No step of the proof depends on them.\n")
open('out/log.md','a').write(f"""- {now}. Revision after an independent report, which found no fatal problem. (1) Named Inou-Nakane and Nakane as known ingredients of Lemmas 7 and 8. (2) Reworded the novelty: linear rigidity at a saddle connection with irrational modulus is known for real maps. Opened arXiv 1710.11502 and a project summary for this. (3) Lemma 4(c), Cremer case: replaced the wrong reference to (b) by the direct argument. (4) Claim 1 now says that the program tests d = 3 to 12 only. (5) Stated that Part I alone settles the question, and added an independent test of the passage lemma in degree 2 (relative error 7.3e-10 at n = 30000). (6) Stated the required Python packages.
""")
open('notes.md','a').write("\n## Revision\nAll 6 points of the report handled, see out/log.md. Extra test: src/quadratic_passage.py.\n")
E
grep -n "critical orbit, because by (b)" -B1 out/proof.md | cut -c1-20,200-420
python3 -I probe2/rev.py "$(date -u +'%Y-%m-%d %H:%M UTC')" && (cd out && python3 -I verify.py > check_output.txt; echo exit $?; grep 'CLAIM\|NO\]\|ALL' check_output.txt | cut -c1-190)
grep -c ';' out/*.md out/summary.json out/check_output.txt; grep -rniE 'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes\.md|notes_review\.md|claude|list_issues\.py|user|probe2' out | head
python3 -I -c "
import json,re;d=json.load(open('out/summary.json'));print(len(re.findall(r'[.](?= [A-Z]|$)',d['result'])),len(d['title']),d['setup field'],d['claim'],len(d['sources']))"
python3 -I /TOOLS/list_issues.py PC-13468 | tail -2; grep -n "What is known and what is new" -A5 out/proof.md | cut -c1-260
````

### TOOL RESULT  2026-12-31T12:15:33

````
157-If there were a omain is not countable. So this is impossible. A Cremer point $x$ lies in $J(Q)$ and in the closure of the critical orbits. It is not a point of a
158:critical orbit, 
exit 0
CLAIM 1: PASS  (tested part: identity of Lemma 3(i) for symbolic d, and nonzero multiplier derivative for d = 3 to 12 only. All d, and the theorem, rest on the written proof)
CLAIM 2: PASS  (tested part: all constants of the cubic example, Lemmas 2 and 3(ii). Weak stability and non-conjugacy rest on the written proof)
CLAIM 3: PASS  (tested part: all constants of the quadratic example, Lemmas 12 to 21. Weak stability and non-conjugacy rest on the written proof)
CLAIM 4: PASS  (exact multipliers: mu(lambda_0) = 1999/500 + i/1000, and mu'(0) between 3.72e-5 and 3.73e-5 for the quadratic example)
CLAIM 5: PASS  (floating point consistency test, not part of a proof)
ALL PASS
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
out/summary.json:0
out/check_output.txt:0
8 96 [setup value] negative result 17
0 issue(s) name PC-13468
55:What is known and what is new in this argument. The invariance of $\log a/\log b$ and the comparison of hitting times are due to Palis. Rigidity of conjugacies at saddle connections and tangencies with irrational modulus is also known for real
56-diffeomorphisms (Posthumus, with results of de Melo, as reported in the introduction of arXiv:1710.11502, and Theorem B of that paper, where a conjugacy is a linear conformal map on an unstable manifold). A limit of rescaled high iterates along a saddle con
57-in a polynomial skew product, and the discontinuity of fibre Julia sets that it causes, are due to Inou and Nakane (2019). We know their result only from a published project summary, since the paper could not be opened. Lemmas 7 and 8 are of this kind, and 
58-New are the complex version of the rigidity on the set $E$, which contains no open set and on which a conjugacy is defined only there (Lemma 10), its use at a second repelling point of the fibre (Lemma 11 and Proposition 2), and the weakly stable families t
59-
60-## 2. The base map
````

### TOOL CALL Bash  2026-12-31T12:15:42

````
command:
cd /WORK; cat > probe2/rev2.py <<'E'
def edit(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,a[:70],s.count(a)); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('out/proof.md',[("the complex version of the rigidity on the set $E$, which contains no open set and on which a conjugacy is defined only there (Lemma 10)","the complex version of the rigidity for a conjugacy that is defined only on the small Julia set, so in the linearising coordinate only on a closed set $E$ without interior points (Lemma 10)"),
("Rigidity of conjugacies at saddle connections and tangencies with irrational modulus is also known for real","Rigidity of conjugacies at tangencies of invariant manifolds with irrational modulus is also known for real")])
edit('out/README.md',[("- Rigidity of conjugacies when the modulus is irrational is classical for real diffeomorphisms.","- Rigidity of conjugacies when the modulus is irrational is known for real diffeomorphisms with tangencies of invariant manifolds."),
("Linear rigidity at a saddle connection as such is not new.","Linear rigidity caused by an irrational modulus is not claimed as new in itself.")])
edit('out/log.md',[("linear rigidity at a saddle connection with irrational modulus is known for real maps.","linear rigidity caused by an irrational modulus is known for real maps and is not claimed as new in itself.")])
E
python3 -I probe2/rev2.py && (cd out && python3 -I verify.py | diff - check_output.txt && echo same) ; python3 -m json.tool out/summary.json >/dev/null && echo json ok; grep -c ';' out/*.md out/summary.json; ls out out/runs
````

### TOOL RESULT  2026-12-31T12:15:44

````
same
json ok
out/README.md:0
out/log.md:0
out/proof.md:0
out/sources.md:0
out/summary.json:0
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
cubic_and_higher_trap.txt
cubic_passage.txt
quadratic_cycles.txt
quadratic_passage.txt
quadratic_tubes.txt
````

## ASSISTANT  2026-12-31T12:15:46

Done.
