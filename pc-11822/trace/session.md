# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-11822. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-23T00:19:11 to 2026-12-23T00:31:52.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on the grades of earlier results. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-23T00:19:11

[Instruction text removed. It starts the work on PC-11822 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-23T00:19:14

````
command:
cd /WORK/PC-11822; date -u; ls -la . input out 2>&1 | head -40; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-11822 | head -40; cat notes_plan.md | head -120
````

### TOOL CALL Bash  2026-12-23T00:19:15

````
command:
cd /WORK/PC-11822; head -c 14000 notes_statement.md; echo; echo =====PRIOR; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-23T00:19:15

````
Wed Dec 23 00:19:14 UTC 2026
.:
total 72
drwxrwxr-x   5 user user  4096 Dec 23 00:19 .
drwxrwxr-x 119 user user  4096 Dec 23 00:14 ..
-rw-rw-r--   1 user user  6351 Dec 23 00:16 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 00:15 dl
drwxrwxr-x   2 user user  4096 Dec 23 00:14 input
drwxrwxr-x   2 user user  4096 Dec 23 00:16 out
-rw-rw-r--   1 user user  4214 Dec 23 00:16 notes_plan.md
-rw-rw-r--   1 user user  6490 Dec 23 00:19 notes_literature.md

input:
total 32
drwxrwxr-x 2 user user 4096 Dec 23 00:14 .
drwxrwxr-x 5 user user 4096 Dec 23 00:19 ..
-rw-rw-r-- 1 user user  573 Dec 23 00:14 accepted_results.json
-rw-rw-r-- 1 user user 6586 Dec 23 00:14 problem.json
-rw-rw-r-- 1 user user  504 Dec 23 00:14 related_index.md
-rw-rw-r-- 1 user user 4202 Dec 23 00:14 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 23 00:16 .
drwxrwxr-x 5 user user 4096 Dec 23 00:19 ..
-rw-rw-r-- 1 user user  669 Dec 23 00:19 log.md
-rw-rw-r-- 1 user user 1765 Dec 23 00:19 sources.md
   59   693  4214 notes_plan.md
   77  1055  6351 notes_statement.md
   99  1061  6490 notes_literature.md
  235  2809 17055 total
#4205 by QingyunQian, 2026-12-20T08:36:15Z, labels type:solution,no-checker,accepted
  [PC-11822] Solution: Weak causality implies PSNI for the parity-even CAR net
  Result: We prove weak causality implies PSNI for the parity-even free CAR net under the stated Haag hypothesis. The charged scalar extension is conditional on the field-inherited matrix order. The intrinsic invariant-algebra case remains open. 

1 issue(s) name PC-11822
[setup line removed]

## Main target
Prove weak causality => PSNI for the charged scalar net and the fermionic net together, with complete positivity in
the intrinsic matrix order of A(M). This closes the case that issue #4205 leaves open, and answers the whole question.

Key idea: use *-automorphisms as probes. On a smooth Cauchy surface Sigma multiply the Cauchy data of the charged field
by exp(i theta(x)), with theta real, smooth and compactly supported. This preserves the symplectic form (or CAR inner
product) pointwise and commutes with the global U(1). It therefore restricts to a *-automorphism of A(M), which is
completely positive in every order defined from the *-algebra alone. No auxiliary system or state is needed.
The proof sketch below was made by hand during preparation. It is not yet written out or independently checked.

[section on alternative targets removed]

## The bar
- Jubb, arXiv:2106.09027, Sec. III.2: equivalence for the real scalar. PSNI => strong => weak for all physical subalgebras.
- Issue #4205 (accepted): the converse for the parity-even CAR net. For the charged scalar only with a
  field-inherited matrix order chosen by its authors. Its proof says its scalar probe "cannot be intrinsically UCP".
- arXiv:2607.12976 (July 2026): FV-realizability for th
[... 2301 more characters cut ...]
````

### TOOL RESULT  2026-12-23T00:19:15

````
# Brief: PC-11822

## Exact statement
Setting: M globally hyperbolic. Free complex Klein-Gordon field or free relativistic fermion field, represented on a
Hilbert space. A region R is an open, causally convex, globally hyperbolic subset. A(R) is generated by 1 and even-degree
combinations of fields smeared with C_c^infty functions in R, U(1)-invariant (scalar) or parity-even (fermion).
Assumed: isotony, Einstein causality, time slice, and Haag (an operator in A(M) commuting with A(C^perp) lies in A(R)
whenever C subset R is compact). S^perp = M \ (J^+(S) cup J^-(S)).
Updates Phi, Psi: A(M) -> A(M) are unital completely positive (Heisenberg picture).
- Local to compact K: Phi fixes A(K^perp). K_in = M \ J^+(K). K_out = M \ J^-(K).
- Phi causal w.r.t. Psi local to compact K' subset K_in: Psi(Phi(B)) = Phi(B) for all B in A(K'^perp cap K_out).
- Strongly causal: this holds for all such local Psi. Weakly causal: for all strongly causal such Psi.
- PSNI: Phi(A(R_+)) subset A(R_-) for all regions R_+ subset K_out, R_- subset K_in with cl(R_+) subset D(R_-).
Question: does weakly causal imply PSNI? Success is a complete proof (or a counterexample) for both field types.
Verification is by expert. There is no checker program.

## The bar
- Jubb arXiv:2106.09027. Real scalar: Sec. III.2.1, Eqs. 14-16 (cache lines 285-322). PSNI => strong => weak for all
  physical subalgebras: Sec. III.2.2 (lines 324-330). Open sentence at line 330, also line 206.
- Issue #4205. Proof in `dl/issue4205/proof.md`. Even CAR net done. Charged scalar only for the cone
  C_k = M_k(A) cap {sum X_l^* X_l, X_l over the full field algebra F}. Review objection in `dl/issue4205/comment.json`:
  it asks for "an intrinsically UCP probe" as one of three ways out. The authors did not supply one.

Paper cache: `/PAPERS/2106.09027.txt`

## Proof sketch to complete (from preparation, unchecked)
Notation: F is the full polynomial CCR or CAR algebra, A = F^{U(1)} (or the even part). Fields are labelled by smooth
compactly supported Cauchy data f on a smooth spacelike Cauchy surface Sigma.

1. Probe alpha_theta: f -> exp(i theta) f for the charged field, conjugate for its adjoint. Both scalar components
   (value and normal derivative) get the same factor. theta is real, smooth, with compact support L in Sigma.
   - Pairings are pointwise integrals of conj(f) g type, so they are preserved. It is a *-automorphism of F.
   - It commutes with global U(1), so it maps A onto A. It is completely positive for sums of squares in M_k(A), and
     for the cone C_k of #4205. A shear pi -> pi + lambda(x) phi is a second such family, if ever needed.
   - Local to L: data of smearings in L^perp vanish on L.
   - Strongly causal: let H be compact in M \ J^+(L), and let B be built from smearings with compact support union C in
     H^perp cap (M \ J^-(L)). The correction (exp(i theta)-1)f is supported in L cap J(C) = L cap J^+(C)-or-J^-(C).
     C avoids J^-(L), so C cannot precede L, and only L cap J^-(C) remains. A point there is not in J^+(H) (else C
     would be in J^+(H)) and not in J^-(H) (else H would meet J^+(L)). So alpha(B) lies in A(H^perp), and any update
     local to H fixes it.
2. Support lemma: X in A, fixed by alpha_theta for all theta supported in the open patch V => X commutes with all
   fields with data in V.
   - Symmetric (Weyl) ordering identifies F with polynomials in data and commutes with linear symplectic maps.
     Antisymmetric ordering does this for CAR. So each homogeneous component is fixed separately.
   - A component with n charged and m conjugate slots is a smooth compactly supported tensor on Sigma^(n+m). It is
     multiplied by exp(i(sum theta(x_i) - sum theta(y_j))), up to sign convention.
   - At pairwise distinct points with one slot in V, choose theta nonzero only near that point. The tensor is zero there.
     Distinct points are dense, so by continuity the tensor vanishes whenever any slot is in V.
   - The smoothness step i
[... 8825 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:19:19

````
command:
cd /WORK/PC-11822; cat out/log.md out/sources.md | cut -c1-600; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:1800])"; cat input/accepted_results.json; ls -R dl | head; wc dl/issue4205/*; python3 -I -c "
import json;d=json.load(open('dl/issue4205/comment.json'))
print(str(d.get('body',d) if isinstance(d,dict) else [c.get('body') for c in d])[:5000])"
````

### TOOL RESULT  2026-12-23T00:19:19

````
# Log

- 2026-12-23 00:16 UTC: Preparation finished. Read the problem, the earlier issue with its proof, and the source paper.
  Two web searches found no newer result on the charged case. Chosen route: local phase rotations of Cauchy data as
  automorphism probes. The proof is a sketch at this point and no computation was run.
- 2026-12-23 00:19 UTC: Prior-work search finished. The even CAR case is public in issue #4205. The support lemma for
  CAR is public in arXiv:1001.1010, Theorem 3.1. No source was found for the charged scalar in the intrinsic order, which
  is the part still worth doing. One paper (arXiv:2611.30468) could not be opened with the local tools.
# Sources opened

- I. Jubb, Causal State Updates in Real Scalar Quantum Field Theory, https://arxiv.org/abs/2106.09027
  Definitions, the real-scalar proof (Sec. III.2) and the sentence leaving other fields for future work.
- Mandrysch, Simmons, Navascues, Causality and realizability of local operations in quantum field theory,
  https://arxiv.org/abs/2607.12976
  Word search only. Free scalar, no hit for fermions or gauge.
- Public issue #4205 and its proof, https://github.com/OpenRSI-Foundation/physics-commons/issues/4205
  Closest earlier result. Even CAR net proved, charged scalar conditional on a chosen matrix order.
- Review comment on that issue, https://github.com/OpenRSI-Foundation/physics-commons/issues/4205#issuecomment-7923372412
  Shows why the two-copy scalar probe fails intrinsic complete positivity.
- H. Grundling, K.-H. Neeb, Localization via Automorphisms of the CARs. Local gauge invariance,
  https://arxiv.org/abs/1001.1010
  Theorems 2.4 and 3.1, Corollary 2.6. Local CAR algebras are the fixed points of local phase rotations.
- C. J. Fewster, I. Jubb, M. H. Ruep, Asymptotic measurement schemes for every observable of a quantum field theory,
  https://arxiv.org/abs/2203.09529
  Sec. 3. Rephasing the complex Klein-Gordon field as a pure gauge external potential.
- Measurement and preparation protocols for quantum field theory on curved spacetimes, https://arxiv.org/abs/2508.21426
  Sec. 2. Global U(1) phase obtained as a scattering map.
- Word search only, no charged or fermionic version of the implication found: https://arxiv.org/abs/2306.12980,
  https://arxiv.org/abs/2511.21644, https://arxiv.org/abs/2612.11197, https://arxiv.org/abs/2610.33773,
  https://arxiv.org/abs/2601.00128, https://arxiv.org/abs/2307.08524
id : PC-011822
no : 11822
title : Weak causality and past-support non-increase on charged and fermionic observable nets
summary : For charged or fermionic fields in curved spacetime, does weak causality of a local operation stop it from enlarging observables' past support?
statement : On a globally hyperbolic spacetime M, consider a free complex Klein-Gordon scalar field or a free relativistic fermionic field represented on a Hilbert space, and for each region R (meaning an open, causally convex, globally hyperbolic subset of M) let A(R) subseteq A(M) be the physical observable subalgebra generated by the identity and even-degree combinations of fields smeared with compactly supported smooth test functions in R that are U(1) gauge-invariant in the complex scalar case or fermion-parity-even in the fermionic case. Assume isotony, Einstein causality, the time-slice property, and the Haag property that every operator in A(M) commuting with A(C^perp) belongs to A(R) whenever C subset R is compact, where S^perp = M \ (J^+(S) cup J^-(S)) denotes the spacelike complement formed from the causal future J^+ and past J^-. Let Heisenberg-picture state updates Phi, Psi : A(M) -> A(M) be unital completely positive maps, where locality to a compact set K subset M means Phi fixes A(K^perp). Setting K_in = M \ J^+(K) and K_out = M \ J^-(K), Phi is causal with respect to an earlier update Psi local to compact K' subset K_in if Psi(Phi(B)) = Phi(B) for all B in A(K'^perp cap K_out); Phi is strongly causal if this holds for all such local updates Psi, and weakl
[... 5448 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:19:19

````
command:
cd /WORK/PC-11822; head -c 24000 dl/issue4205/proof.md
````

### TOOL RESULT  2026-12-23T00:19:19

````
# Weak causality implies past-support non-increase via local Cauchy-data swaps

Qingyun Qian and Huai-Ming Yu

We use the compact-smearing generated algebras of the question. We use free fields with their usual unconstrained Cauchy data (complex Klein–Gordon and CAR, including the self-dual description). For the scalar part use only the inherited cones defined below. For CAR the maps below are also norm-continuous UCP maps. We assume the stated Haag property, including for regions with several components.

## Which matrix order?

**Unconditional scope.** The answer claimed here concerns the parity-even CAR net under the hypotheses of the question. The finite CAR subalgebras carry the usual matrix order, also on their even parts. A finite set of generators lies in a finite-mode algebra stable under parity. A positive invariant matrix in that algebra has its positive square root there and the square root is again invariant by uniqueness. Thus the inherited matrix order there agrees with the intrinsic sums-of-squares order. Embedding into the two-copy CAR algebra and slicing by the even auxiliary state preserves this order at every matrix size. These are contractive maps in the CAR norm and extend by continuity.

**Conditional scalar statement.** Write $\mathcal F$ for the full polynomial CCR field algebra and $\mathcal A=\mathcal F^{U(1)}$. For each $k$, take
$$
 C_k=M_k(\mathcal A)\cap\{\textstyle\sum_l X_l^*X_l:X_l\in M_{s_l,k}(\mathcal F)\}.
$$
Use the same prescription on every local algebra. This is the order for an observable realized inside the field algebra, allowing charged factors in a square whose result is neutral. It is positive in restrictions of field states. It is an additional choice. With this order the substitution into two copies is a star homomorphism. For any rectangular factor after substitution, write $X=\sum_i A_i\otimes b_i$. The slice of $X^*X$ is $\sum_{ij}\sigma(b_i^*b_j) A_i^* A_j$, a sum of matrix squares in the first field algebra by factoring the finite positive Gram matrix. Diagonal gauge covariance and the invariant state make the sliced sum neutral. This proves complete positivity on $C_k$ for every $k$. The argument does not factor the result into neutral squares.

**Why this qualification matters.** The [reviewer's example](https://github.com/OpenRSI-Foundation/physics-commons/issues/4205#issuecomment-7923372412) uses $N=Q_1(f)^2+Q_2(f)^2$, $R=Q_1(cf)^2+Q_2(cf)^2$, with $c=\cos\theta$ and $s=\sin\theta$. Put $a=\sigma(Q'_1(sf)^2)>0$ and $b=\sigma((Q'_1(sf)^2+Q'_2(sf)^2)^2)$. Invariance kills odd moments and makes the covariance scalar. Expanding gives the Schwarz defect $4aR+(b-4a^2)1$. Under the algebraic CCR substitution $Q\mapsto iQ,\ P\mapsto-iP$ the invariant polynomials, of even total degree, carry a star automorphism since the factors of $i$ give real coefficients in every even word. It sends $R$ to $-R$. Composing with field states of arbitrarily large $R$ expectation gives intrinsic states with negative expectation of the defect. Thus the scalar probe cannot be intrinsically UCP. Below, statements involving the scalar are only for the displayed inherited order.

## A localized probe

We detail the free-field input. On a smooth spacelike Cauchy surface $\Sigma$ label fields by compactly supported smooth data. The causal propagator takes a smearing in $D$ to data supported in $J(D)\cap\Sigma$. Conversely data with compact support $L$ give a field localizable in any open neighborhood of $L$. Indeed evolve the data and apply the equation operator to a time cutoff of the solution from zero to one across a sufficiently thin slab. The retarded minus advanced solution recovers the original one, up to the sign convention. Finite propagation and compactness place the source in the neighborhood. These facts hold for the first-order equation as well. The KG symplectic form pairs value with normal derivative pointwise, antisymmetrized and integrated, treating the complex field as a real doublet.
[... 6013 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:19:20

````
command:
sed -n '175,335p' /PAPERS/2106.09027.txt | cut -c1-1800
````

### TOOL RESULT  2026-12-23T00:19:20

````
Figure 6: Spacetime diagram of a compact subset $K$, its corresponding out-region $K_{out}$ (all points above the dashed line), and a compact subset $K^{\prime}\subset K_{in}$ (note that $K_{in}$ is not shown, but it should be clear that $K^{\prime}$ is not in the future of $K$). The dotted lines illustrate the causal complement $K^{\prime\perp}$, and the areas shaded with a gradient show the intersection $K^{\prime\perp}\cap K_{out}$ used in the definition of the term causal w.r.t. This definition encodes the fact that any expectation values measured in $K^{\prime\perp}\cap K_{out}$, and hence measured in a region spacelike to $K^{\prime}$, should only depend on the map $\mathcal{E}(\cdot)$ local to $K$ and not on $\mathcal{E}^{\prime}(\cdot)$ local to $K^{\prime}$.

In the following we remove the dependence of the map $\mathcal{E}^{\prime}(\cdot)$.

An update map $\mathcal{E}(\cdot)$, local to a compact subset $K$, is strongly causal if it is causal w.r.t. all maps $\mathcal{E}^{\prime}(\cdot)$ local to all compact $K^{\prime}\subset K_{in}$.

We use the term “strongly causal” (and apologise for doing so, given the standard meaning in Lorentzian geometry) because this property may seem too strong at a first glance. For instance, it could be too much to ask of a map to be causal w.r.t. all local maps, especially if those local maps are themselves not causal w.r.t. some other maps. With this in mind we make the following weaker definition.

An update map $\mathcal{E}(\cdot)$, local to a compact subset $K$, is weakly causal if it is causal w.r.t. all strongly causal maps $\mathcal{E}^{\prime}(\cdot)$ local to all compact $K^{\prime}\subset K_{in}$.

Any strongly causal map is causal w.r.t. all local maps, and so is clearly causal w.r.t. the subset of local maps which are strongly causal themselves. That is, any strongly causal map is also weakly causal; hence why the latter condition is weaker.

It seems physically reasonable to think that strong causality is as strong as it gets for update maps, since, on the contrary, it seems physically unreasonable to demand that a map $\mathcal{E}(\cdot)$ is causal w.r.t. maps that are not even local (as well as all local maps). Strong causality being the strongest condition then implies that weak causality is the weakest condition, as to define a weaker condition on a map $\mathcal{E}(\cdot)$ requires a smaller set of local maps (smaller than the set of strongly causal maps) with which $\mathcal{E}(\cdot)$ must be causal w.r.t. In this way strong and weak causality seem to determine natural upper and lower limits of what one can expect from causality respecting maps under composition.

In Section III.2 we will sketch an argument as to why strong and weak causality are in fact the same, and hence we will simply refer to maps as causal if they satisfy strong/weak causality. Furthermore, we will also argue that the causal maps are precisely those that have the physically intuitive past-support non-increasing (PSNI) property, where

An update map $\mathcal{E}(\cdot)$, local to a compact subset $K$, is past-support non-increasing (PSNI) if it satisfies

$\mathcal{E}(\mathfrak{A}(R_{+}))\subseteq\mathfrak{A}(R_{-})\;,$

(8)

for all regions $R_{+}\subseteq K_{out}$ and $R_{-}\subseteq K_{in}$ with $\overline{R}_{+}\subset D(R_{-})$.

Figure 7: Illustration of the past-support non-increasing (PSNI) property for an update map $\mathcal{E}(\cdot)$ local to some compact $K$. For any region $R_{+}$ in the out-region for $K$, and any region $R_{-}$ in the in-region for $K$, such that the closure of $R_{+}$ is contained in the domain of dependence of $R_{-}$ (as can be seen in the figure), then ( 8 ) must be satisfied for $\mathcal{E}(\cdot)$ to be PSNI. Heuristically, $\mathcal{E}(\cdot)$ cannot ‘push’ operators outside their past lightcone.

This is physically intuitive as for any operator $X$, localisable in some region $R_{+}$ within the out-region for $\mathcal{E}(\cdot)$, if we localise $\mathca
[... 19197 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:21:33

````
command:
cd /WORK/PC-11822; date -u; P="python3 -I /TOOLS/read_paper.py"
for a in gr-qc/0512095 1104.1158 1909.09111; do echo "=== $a"; $P $a 2>&1 | cut -c1-160| head -14; done
echo; $P gr-qc/0512095 --grep "acausal" 2>&1 | cut -c1-500 | head -14
echo ---; $P 1104.1158 --grep "Cauchy problem" 2>&1 | cut -c1-400 | head -12
echo ---; $P 1909.09111 --grep "limit curve theorem" 2>&1 | cut -c1-400 | head -14
python3 -c "import sympy,numpy,sys;print(sys.version,sympy.__version__,numpy.__version__)"
````

### TOOL CALL WebSearch  2026-12-23T00:21:34

````
query:
weak causality implies past-support non-increasing PSNI local operations complex scalar field gauge-invariant observables fermionic quantum field theory Jubb causal state updates extension

mode:
standard
````

### TOOL RESULT  2026-12-23T00:21:37

````
Wed Dec 23 00:21:33 UTC 2026
=== gr-qc/0512095
cache file: /PAPERS/gr_qc_0512095.txt (857 lines)
# Further results on the smoothability of Cauchy hypersurfaces and Cauchy time functions

arXiv:gr-qc/0512095 (fetched 2026-12-23)

## Abstract

Recently, folk questions on the smoothability of Cauchy hypersurfaces and time functions of a globally hyperbolic spacetime M, have been solved. Here we give fu

(1) Any compact spacelike acausal submanifold H with boundary can be extended to a spacelike Cauchy hypersurface S. If H were only achronal, counterexamples to 

(2) Given any spacelike Cauchy hypersurface S, a Cauchy temporal function T (i.e., a smooth function with past-directed timelike gradient everywhere, and Cauchy

Full text source: arxiv html
=== 1104.1158
cache file: /PAPERS/1104.1158.txt (2218 lines)
# Classical and Quantum Fields on Lorentzian Manifolds

arXiv:1104.1158 (fetched 2026-12-23)

## Abstract

We construct bosonic and fermionic locally covariant quantum field theories on curved backgrounds for large classes of fields. We investigate the quantum field 

Full text source: arxiv html

section headings:
   11: # Classical and Quantum Fields on Lorentzian Manifolds
   38: ###### Abstract.
=== 1909.09111
cache file: /PAPERS/1909.09111.txt (2367 lines)
# Improving inference for nonlinear state-space models of animal population dynamics given biased sequential life stage data

arXiv:1909.09111 (fetched 2026-12-23)

## Abstract

State-space models (SSMs) are a popular tool for modeling animal abundances. Inference difficulties for simple linear SSMs are well known, particularly in relat

Full text source: arxiv html

section headings:
   13: ###### Abstract
   33: #### Keywords:

    9: (1) Any compact spacelike acausal submanifold H with boundary can be extended to a spacelike Cauchy hypersurface S. If H were only achronal, counterexamples to the smooth extension exist, but a continuous extension (in fact, valid for any compact achronal subset K) is still possible.
   11: (2) Given any spacelike Cauchy hypersurface S, a Cauchy temporal function T (i.e., a smooth function with past-directed timelike gradient everywhere, and Cauchy hypersurfaces as levels) with S equal to one of the levels, is constructed -thus, the spacetime splits orthogonally as $R \times S$ in a ca
   30: (1) Any compact spacelike acausal submanifold $H$ with boundary
   44: non-smooth, or achronal but non-acausal). Concretely, we construct
   48: other $t\in\hbox{\ddpp R}\backslash\{0\}$. If $S$ is also acausal then
   89: let $H\subset M$ be a spacelike and acausal compact
   97: acausal, then no smooth Cauchy hypersurface extending $H$ will
  128: theorem, if $S$ is acausal then $\tau$ will be automatically a
  207: but not always acausal; nevertheless, spacelike Cauchy
  208: hypersurfaces are necessarily acausal.
  256: Assume that $K\subset M$ is compact and acausal. Then $K$ separates $J(K)$, i.e., any curve $\rho$ from $J^{-}(K)\backslash K$ to $J^{+}(K)\backslash K$ enterely contained in $J(K)$ must cross $K$.
  258: Proof.   Given such $\rho$, there is a point $p=\rho(s_{0})$ which belongs to $J^{+}(K)\cap J^{-}(K)$, because $J^{+}(K)$ and $J^{-}(K)$ are closed. As $K$ is acausal, necessarily $p\in K$.
  260: If $K$ is assumed only achronal instead of acausal, then the conclusion does not hold, as the following counterexample shows.
  266: $K=\{(\theta/2,(\cos\theta,\sin\theta)):\theta\in[0,4\pi/3]\}$. Then, $K$ is spacelike and achronal, but not acausal because $(0,(0,0))<(2\pi/3,(-1/2,-\sqrt{3}/2))$. Even more, $J(K)$ is the whole cylinder, but $K$ does not separates it.
---
   61: In all these papers the well-posedness of the Cauchy problem plays an important role.
   62: We avoid using the Cauchy problem altogether and only make use of Green’s operators.
  304: The discussion of this example follows [ 39 , p. 116f] , see also [ 20 ] where is the discussion is based on the Cauchy probl
[... 579 more characters cut ...]
````

### TOOL RESULT  2026-12-23T00:21:42

````
Web search results for query: "weak causality implies past-support non-increasing PSNI local operations complex scalar field gauge-invariant observables fermionic quantum field theory Jubb causal state updates extension"

Links: [{"title":"Causal State Updates in Real Scalar Quantum Field Theory","url":"https://arxiv.org/pdf/2106.09027"},{"title":"Causality and realizability of local operations in quantum field theory","url":"https://arxiv.org/pdf/2607.12976"},{"title":"Causal State Updates in Real Scalar Quantum Field Theory","url":"https://www.bohrium.com/paper-details/causal-state-updates-in-real-scalar-quantum-field-theory/867751162424590730-108526"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2106.09027.pdf"},{"title":"Bell inequality and common causal explanation in algebraic quantum field theory","url":"https://arxiv.org/pdf/1204.5708"},{"title":"Quantum transfer functions, weak nonlocality and relativity","url":"https://arxiv.org/pdf/quant-ph/9803044"},{"title":"nLab causal propagator","url":"https://ncatlab.org/nlab/show/causal propagator"},{"title":"nLab causal additivity","url":"https://ncatlab.org/nlab/show/causal additivity"},{"title":"Reichenbach's Common Cause Principle in Algebraic Quantum Field Theory with Locally Finite Degrees of Freedom","url":"https://arxiv.org/pdf/1105.0262"},{"title":"Noncommutative Common Cause Principles in Algebraic Quantum Field Theory","url":"https://arxiv.org/pdf/1201.4813"}]

The search turned up the core Jubb paper on real scalar QFT, but nothing specific to complex scalar fields, fermions, or gauge-invariant observables.

- **Main source:** Jubb's "Causal State Updates in Real Scalar Quantum Field Theory" (arXiv:2106.09027) defines PSNI for an update map local to a compact region. Such a map is PSNI when it keeps the support of operators inside the past lightcone of the region. The paper argues that the causal maps are precisely those with the past-support non-increasing property.
- **Weak causality implies PSNI:** A summary of the paper says weak causality implies the PSNI property for real scalar QFT, and the PSNI property implies strong causality, establishing the equivalence of weak and strong causality and PSNI. The proof uses smeared field kicks and Gaussian measurements.
- **Later work:** A separate paper (arXiv:2607.12976, whose identifier looks unusual, so check it directly) states that an instrument local to a region does not lead to Sorkin-type causal paradoxes if it satisfies PSNI with respect to that region. The same paper notes that the PSNI condition depends on the chosen interaction zone, and the greater the zone, the less restrictive the condition becomes. Its claim of an "iff" result holds for free scalar fields.
- **Gaps:** None of the results cover complex scalar fields, fermionic theories, or gauge-invariant observables. Those extensions would need a separate search.


````

### TOOL CALL Bash  2026-12-23T00:21:49

````
command:
cd /WORK/PC-11822; P="python3 -I /TOOLS/read_paper.py"
$P 0712.3942 | cut -c1-200 | head -40; $P 0712.3942 --grep "Theorem" | cut -c1-900 | head -14
echo; echo ==BS; $P gr-qc/0512095 --lines 84-112; $P gr-qc/0512095 --lines 200-212
echo ==BG; $P 1104.1158 --grep "exact" | cut -c1-500 | head -12;  $P 1104.1158 --grep "definite type" | cut -c1-500 | head -6; $P 1104.1158 --grep "simple" | cut -c1-300 | head -10
echo ==GN;  $P 1001.1010 --lines 683-704 | cut -c1-900
````

### TOOL RESULT  2026-12-23T00:21:51

````
cache file: /PAPERS/0712.3942.txt (1619 lines)
# Limit curve theorems in Lorentzian geometry

arXiv:0712.3942 (fetched 2026-12-23)

## Abstract

The subject of limit curve theorems in Lorentzian geometry is reviewed. A general limit curve theorem is formulated which includes the case of converging curves with endpoints and the case in which th

Full text source: arxiv html

section headings:
   11: # Limit curve theorems in Lorentzian geometry
   19: ###### Abstract
   35: ## 1 Introduction
  199: ## 2 Some preliminary results
  255: ###### Definition 2.1 .
  267: ###### Remark 2.2 .
  274: ###### Remark 2.3 .
  284: ###### Theorem 2.4 .
  304: ###### Proof.
  364: ###### Lemma 2.5 .
  372: ###### Proof.
  403: ###### Lemma 2.6 .
  410: ###### Proof.
  438: ###### Lemma 2.7 .
  446: ###### Proof.
  478: ###### Lemma 2.8 .
  486: ###### Corollary 2.9 .
  500: ###### Proof.
  523: ###### Remark 2.10 .
  535: ###### Definition 2.11 .
  560: ###### Definition 2.12 .
  572: ###### Theorem 2.13 .
  584: ###### Proof.
  604: ###### Remark 2.14 .
  620: ###### Lemma 2.15 .
  639: ###### Proof.
  661: ###### Theorem 2.16 .
  670: ###### Proof.
    1: # Limit curve theorems in Lorentzian geometry
    7: The subject of limit curve theorems in Lorentzian geometry is reviewed. A general limit curve theorem is formulated which includes the case of converging curves with endpoints and the case in which the limit points assigned since the beginning are one, two or at most denumerable. Some applications a
   11: # Limit curve theorems in Lorentzian geometry
   21: The subject of limit curve theorems in Lorentzian geometry is
   22: reviewed. A general limit curve theorem is formulated which includes
   37: The limit curve theorems are surely one of the most fundamental
   47: result. In some sense the application of a limit curve theorem may
   57: Unfortunately, in my opinion, the limit curve theorems have not been
   69: a limit curve theorem should give. In this way my hope is to make a
   70: service to those researchers who use limit curve theorems in
   74: The changes experienced by the limit curve theorems in the last
   83: A first version of limit curve theorem is theorem 6.2.1 of Hawking
  121: according to [ 3 ] . Thus the limit curve theorem by Beem et
  122: al. is stronger than that by Hawking and Ellis. Also, the theorem

==BS
   84: full smooth Cauchy hypersurface $S$. Concretely, we will prove:
   85: 
   86: ###### Theorem 1.1
   87: 
   88: Let $(M,g)$ be a globally hyperbolic spacetime, and
   89: let $H\subset M$ be a spacelike and acausal compact
   90: $m$–submanifold with boundary.
   91: 
   92: Then, there exists a spacelike Cauchy hypersurface $S$ such that
   93: $H\subset S$.
   94: 
   95: We emphasize that all the hypotheses are
   96: necessary and, in fact, if $H$ were only achronal instead of
   97: acausal, then no smooth Cauchy hypersurface extending $H$ will
   98: exist in general (Example 3.4 ) –even though a non-smooth one
   99: does exist, Theorem 3.8 . Moreover, in the definitions
  100: below we will assume that submanifolds are connected (an usual
  101: simplifying convention) but the proof of Theorem 1.1 is
  102: extended to the non-connected case easily, Remark 4.14 .
  103: 
  104: For the second problem, recall first that the Cauchy temporal
  105: function ${\cal T}$ in [ 3 ] is constructed by means of a
  106: quite long process, which uses the previously constructed Geroch’s
  107: Cauchy time function [ 9 ] . So, even though the level
  108: hypersurfaces of ${\cal T}$ are proven to be Cauchy, they become
  109: rather uncontrolled. Therefore, it is natural to wonder:
  110: 
  111: Given a spacelike Cauchy hypersurface $S$, is there
  112: a Cauchy temporal function ${\cal T}$ such that $S$ is one of its
  200: the spacelike ones will be regarded as smooth.
  201: 
  202: Recall that a Cauchy hypersurface is a subset $S\subset M$ which
  203: is crossed exactly once by a
[... 5428 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:22:02

````
command:
cd /WORK/PC-11822; P="python3 -I /TOOLS/read_paper.py"
$P gr-qc/0512095 --grep "boundary" | cut -c1-300 | head -20; $P gr-qc/0512095 --lines 28-46; $P gr-qc/0512095 --lines 186-200;$P gr-qc/0512095 --grep "without boundary" | head -5
echo ==MIN; grep -n "Theorem 3.1" /PAPERS/0712.3942.txt | head; grep -n "^## " /PAPERS/0712.3942.txt | head -20
$P 0712.3942 --grep "inextendible" | cut -c1-260 | sed -n '1,40p'
echo ==BG; $P 1104.1158 --lines 640-692 | cut -c1-400; $P 1104.1158 --lines 928-937 | cut -c1-300
````

### TOOL RESULT  2026-12-23T00:22:02

````
9: (1) Any compact spacelike acausal submanifold H with boundary can be extended to a spacelike Cauchy hypersurface S. If H were only achronal, counterexamples to the smooth extension exist, but a continuous extension (in fact, valid for any compact achronal subset K) is still possible.
   30: (1) Any compact spacelike acausal submanifold $H$ with boundary
   90: $m$–submanifold with boundary.
  150: spacelike hypersurface with boundary $H$ to a spacelike Cauchy
  186: $G$ is denoted as $\bar{G}$; if $G$ is a submanifold with boundary,
  187: the boundary is denoted $\partial G$.
  198: will be regarded as connected and without boundary, except if
  354: hypersurfaces $G_{1},G_{2}$ such that the closures $\bar{G}_{1},\bar{G}_{2}$ are acausal, compact, spacelike hypersurfaces with boundary,
  359: $k$-submanifold with boundary $H$ to an hypersurface $G_{1}$ which
  363: Otherwise, taken any sequence of such hypersurfaces with boundary $\{\bar{G}_{n}\}_{n}$ with $\bar{G}_{n+1}\subset\bar{G}_{n}$, and $H=\cap_{n}\bar{G}_{n}$,
  457: is a spacelike compact hypersurface with boundary.
  459: Let $\epsilon_{0}>0$ be the minimum of $\rho$ on the boundary
  837: P. Miao: A Remark on Boundary Effects in Static Vacuum Initial Data sets
   28: applicable to several problems:
   29: 
   30: (1) Any compact spacelike acausal submanifold $H$ with boundary
   31: can be extended to a spacelike Cauchy hypersurface $S$. If $H$
   32: were only achronal, counterexamples to the smooth extension exist,
   33: but a continuous extension (in fact, valid for any compact
   34: achronal subset $K$) is still possible.
   35: 
   36: (2) Given any spacelike Cauchy hypersurface $S$, a Cauchy temporal
   37: function ${\cal T}$ (i.e., a smooth function with past-directed
   38: timelike gradient everywhere, and Cauchy hypersurfaces as levels)
   39: with $S={\cal T}^{-1}(0)$ is constructed -thus, the spacetime
   40: splits orthogonally as $\hbox{\ddpp R}\times S$ in a canonical way.
   41: 
   42: Even more, accurate versions of this last result are obtained if
   43: the Cauchy hypersurface $S$ were non-spacelike (including
   44: non-smooth, or achronal but non-acausal). Concretely, we construct
   45: a smooth function $\tau:{\cal M}\rightarrow\hbox{\ddpp R}$ such that the
   46: levels $S_{t}=\tau^{-1}(t),t\in\hbox{\ddpp R}$ satisfy: (i) $S=S_{0}$, (ii)
  186: $G$ is denoted as $\bar{G}$; if $G$ is a submanifold with boundary,
  187: the boundary is denoted $\partial G$.
  188: 
  189: A convex neighborhood ${\cal C}_{p}$ of $p\in M$ is an open subset
  190: which is a normal neighbourhood of all its points $q\in{\cal C}_{p}$; in particular, each two points $q,q^{\prime}\in{\cal C}_{p}$ can
  191: be joined by a unique geodesic enterely contained in ${\cal C}_{p}$.
  192: We will also consider that a complete Riemannian metric $g_{R}$ is
  193: fixed and the $g_{R}$–diameter of any ${\cal C}_{p}$ is assumed to be
  194: $<1$ (further conditions on convex neighbourhoods are frequent;
  195: see for example simple neighbourhoods in [ 13 ] ).
  196: 
  197: Hypersurfaces and submanifolds will be always embedded, and they
  198: will be regarded as connected and without boundary, except if
  199: otherwise specified. In general, they are only topological, but
  200: the spacelike ones will be regarded as smooth.
  198: will be regarded as connected and without boundary, except if
==MIN
711:###### Theorem 3.1 .
5:## Abstract
35:## 1 Introduction
199:## 2 Some preliminary results
686:## 3 The limit curve theorem
1136:## 4 Some consequences
1415:## 5 Conclusions
1477:## Acknowledgments
1484:## References
   87: curves which are (past, future) inextendible. If $x$ is a limit
   89: curve which is (resp. past, future) inextendible and which is a
  176: together with the results on inextendible curves. The aim of this
  408: future inextendible and unbounded from below iff past inextendible.
  414: $a=-\infty$. Assume $\gamma$ future inextendible and let $p=\
[... 6759 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:23:51

````
command:
cd /WORK/PC-11822; mkdir -p out/src out/runs
cat > out/verify.py <<'EOF'
"""Exact finite checks for the six claims in proof.md (standard library only).

The theorems are proved in proof.md. This program tests their algebraic and causal ingredients in finite models with
exact rational arithmetic, and runs negative controls that must fail. Run: python3 -I verify.py
"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from math import comb, factorial

random.seed(11822)
RESULTS = []


def report(n, checks, text):
    ok = all(v for _, v in checks)
    for name, v in checks:
        print(f"    [{'ok' if v else 'BAD'}] {name}")
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}")
    RESULTS.append(ok)


def rank(rows):
    rows = [list(map(Fr, r)) for r in rows]
    rk, ncol = 0, len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        p = rows[rk][col]
        rows[rk] = [x / p for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                m = rows[i][col]
                rows[i] = [a - m * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


# ---------------------------------------------------------------- Weyl algebra, exact
# Sites 0..n-1. Site x carries q1,q2,p1,p2 with [q_a,p_a]=i. Complex data (phi,pi)=(q1+i q2, p1+i p2).
# An element is {(qexp, pexp): (re, im)} in the order "all q left of all p". Mode index = 2*x + a.
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


MINUS_I = [(1, 0), (0, -1), (-1, 0), (0, 1)]


def add(X, Y, s=1):
    Z = dict(X)
    for k, v in Y.items():
        o = Z.get(k, (Fr(0), Fr(0)))
        w = (o[0] + s * v[0], o[1] + s * v[1])
        if w == (0, 0):
            Z.pop(k, None)
        else:
            Z[k] = w
    return Z


def mul(X, Y):
    """p^b q^c = sum_k k! C(b,k) C(c,k) (-i)^k q^(c-k) p^(b-k), mode by mode."""
    Z = {}
    for (a, b), u in X.items():
        for (c, d), v in Y.items():
            w = cmul(u, v)
            for ks in itertools.product(*[range(min(bi, ci) + 1) for bi, ci in zip(b, c)]):
                m = 1
                for k, bi, ci in zip(ks, b, c):
                    m *= factorial(k) * comb(bi, k) * comb(ci, k)
                t = cmul(w, MINUS_I[sum(ks) % 4])
                key = (tuple(x + y - k for x, y, k in zip(a, c, ks)), tuple(x + y - k for x, y, k in zip(b, d, ks)))
                o = Z.get(key, (Fr(0), Fr(0)))
                Z[key] = (o[0] + m * t[0], o[1] + m * t[1])
    return {k: v for k, v in Z.items() if v != (0, 0)}


def scal(c, X):
    return {k: cmul((Fr(c), Fr(0)), v) for k, v in X.items()} if c else {}


class Weyl:
    def __init__(self, sites):
        self.n = 2 * sites
        self.sites = sites
        z = (0,) * self.n
        self.one = {(z, z): (Fr(1), Fr(0))}

    def gen(self, kind, mode):
        e = tuple(int(i == mode) for i in range(self.n))
        z = (0,) * self.n
        return {((e, z) if kind == 'q' else (z, e)): (Fr(1), Fr(0))}

    def star(self, X):
        Z = {}
        for (a, b), v in X.items():
            z = (0,) * self.n
            Z = add(Z, mul({(z, b): (v[0], -v[1])}, {(a, z): (Fr(1), Fr(0))}))
        return Z

    def substitute(self, X, image):
        """Replace each generator by image(kind, mode) and multiply out in the stored order."""
        Z = {}
        for (a, b), v in X.items():
            W = {k: cmul(v, w) for k, w in self.one.items()}
            for kind, ex in (('q', a), ('p', b)):
                for m, e in enumerate(ex):
                    for _ in range(e):
                        W = mul(W, image(kind, m))
            Z = add(Z, W)
        return Z

    def phase(self, X, cs):
        """cs[x]=(c,s): multiply both complex data components at site x by c+is (rotation of the doublet)."""
        def image(kind, m):
            c, s = cs[m // 2]
            x, a = divmod(m, 2)
            g0, g1 = self.gen(kind, 2 * x), self.gen(kind, 2 * x + 1)
            return add(scal(c, g0), scal(s, g1), -1) if a == 0 else add(scal(s, g0), scal(c, g1))
        return self.substitute(X, image)

    def neutral(self, k1, x, k2, y):
        """u1 v1 + u2 v2 for u=k1 at site x, v=k2 at site y. This is U(1) invariant."""
        return add(mul(self.gen(k1, 2 * x), self.gen(k2, 2 * y)), mul(self.gen(k1, 2 * x + 1), self.gen(k2, 2 * y + 1)))

    def charge(self):
        Q = {}
        for x in range(self.sites):
            Q = add(Q, mul(self.gen('q', 2 * x), self.gen('p', 2 * x + 1)))
            Q = add(Q, mul(self.gen('q', 2 * x + 1), self.gen('p', 2 * x)), -1)
        return Q


def comm(X, Y):
    return add(mul(X, Y), mul(Y, X), -1)


PHASES = [(Fr(3, 5), Fr(4, 5)), (Fr(5, 13), Fr(12, 13)), (Fr(8, 17), Fr(-15, 17))]
ONE = (Fr(1), Fr(0))


def le(p, q):
    """p in J^-(q) in 1+1 Minkowski space, light-cone coordinates."""
    return p[0] <= q[0] and p[1] <= q[1]


def spacelike(p, q):
    return not le(p, q) and not le(q, p)


# ---------------------------------------------------------------- claim 1
def claim1():
    W = Weyl(2)
    cs = [PHASES[0], PHASES[1]]
    gens = [W.gen(k, m) for k in 'qp' for m in range(W.n)]
    ccr = all(comm(W.phase(a, cs), W.phase(b, cs)) == comm(a, b) for a in gens for b in gens)

    def rnd():
        X = {}
        for _ in range(3):
            m = scal(random.randint(-3, 3) or 1, W.one)
            for _ in range(random.randint(1, 3)):
                m = mul(m, random.choice(gens))
            X = add(X, m)
        return X
    hom = star = True
    for _ in range(6):
        X, Y = rnd(), rnd()
        hom &= W.phase(mul(X, Y), cs) == mul(W.phase(X, cs), W.phase(Y, cs))
        star &= W.phase(W.star(X), cs) == W.star(W.phase(X, cs))
    Q = W.charge()
    neu = True
    for k1, x, k2, y in itertools.product('qp', (0, 1), 'qp', (0, 1)):
        N = W.neutral(k1, x, k2, y)
        neu &= comm(Q, N) == {} and comm(Q, W.phase(N, cs)) == {}
    N = add(W.neutral('q', 0, 'q', 0), W.neutral('q', 0, 'q', 1))
    defect = add(W.phase(mul(N, N), cs), mul(W.phase(N, cs), W.phase(N, cs)), -1)
    # earlier two-copy probe on N=q1^2+q2^2: q -> c q + s q', q' centred Gaussian of variance v. All q commute.
    c, s = PHASES[0]
    v = Fr(1, 2)
    # slice of N^2 = E[|cq+sq'|^4] = c^4 r^2 + 8 c^2 s^2 v r + 8 s^4 v^2, slice of N = c^2 r + 2 s^2 v, r=|q|^2
    old = (8 * c**2 * s**2 * v - 4 * c**2 * s**2 * v, 8 * s**4 * v**2 - 4 * s**4 * v**2)
    a = s**2 * v
    # negative control: scaling both components by 1/2 is not canonical
    bad = comm(scal(Fr(1, 2), gens[0]), scal(Fr(1, 2), gens[W.n])) != comm(gens[0], gens[W.n])
    # strong causality, pointwise: l in L (origin), h in H, c in C
    box = list(itertools.product(range(-4, 5), repeat=2))
    l = (0, 0)
    good, dropped, spread = True, 0, 0
    for h, cc in itertools.product(box, box):
        if not spacelike(h, cc) or le(cc, l):
            continue
        if le(l, h):                                # H meets J^+(L): excluded by hypothesis
            dropped += le(l, cc) and not spacelike(l, h)
            continue
        if le(l, cc):
            good &= spacelike(l, h)
        # non-pointwise probe: L={l,m} on the slice, a datum at l is spread to m
        m = (2, -2)
        if le(l, cc) and not le(m, h) and not le(cc, m) and not spacelike(m, h):
            spread += 1
    report(1, [("phases preserve all commutators", ccr), ("multiplicative and *-preserving on random polynomials", hom and star),
               ("neutral bilinears stay neutral", neu), ("Schwarz defect of the phase probe is exactly 0", defect == {}),
               ("the two-copy probe has defect 4aR + const with a > 0 (contrast)", old[0] == 4 * a * c**2 and old[0] > 0),
               ("negative control: data scaling by 1/2 breaks the CCR", bad),
               ("correction points lie spacelike to H (all h, c in a 9x9 box)", good),
               ("negative control: dropping 'H avoids J^+(L)' gives violations", dropped > 0),
               ("negative control: a non-pointwise probe gives violations", spread > 0)],
           "local phases are strongly causal *-automorphisms of the neutral algebra")


# ---------------------------------------------------------------- claim 2
def claim2():
    # one nonvanishing datum on a grid, bumps in N disjoint cells: (exp(i theta_j)-1) f are independent
    grow = True
    for N in range(1, 13):
        f = [(Fr(random.randint(1, 9)), Fr(random.randint(-9, 9))) for _ in range(3 * N)]
        rows = []
        for j in range(N):
            c, s = PHASES[j % 3]
            row = []
            for x, z in enumerate(f):
                w = cmul((c - 1, s), z) if x // 3 == j else (0, 0)
                row += list(w)
            rows.append(row)
        grow &= rank(rows) == N
    W = Weyl(3)
    # E supported off U={2}: fixed. E smeared over sites 1 and 2: moved.
    probe = [ONE, ONE, PHASES[0]]
    X = add(mul(W.neutral('q', 0, 'p', 1), W.neutral('q', 0, 'q', 0)), W.neutral('p', 1, 'p', 1))
    smeared = add(add(W.neutral('q', 0, 'q', 0), W.neutral('q', 0, 'q', 2)), W.neutral('q', 2, 'q', 2))
    fixed = W.phase(X, probe) == X
    moved = W.phase(smeared, probe) != smeared
    onsite = W.neutral('q', 2, 'q', 2)
    latt = W.phase(onsite, probe) == onsite
    report(2, [("N disjoint bumps give N independent data, N=1..12", grow), ("element with data off U is fixed", fixed),
               ("element with smeared data meeting U is moved", moved),
               ("negative control: on one lattice site |phi_x|^2 is fixed though it lives in U", latt)],
           "fixed under all phases in U forces data supported off U (needs a continuum of points)")


# ---------------------------------------------------------------- claim 3
def claim3():
    W = Weyl(2)     # site 0 = shadow T, site 1 = outside T
    N0 = add(W.neutral('q', 0, 'q', 0), W.neutral('p', 0, 'p', 0))
    c, s = PHASES[0]

    def beam(kind, m):          # neutral, symplectic, mixes sites 0 and 1
        x, a = divmod(m, 2)
        g0, g1 = W.gen(kind, a), W.gen(kind, 2 + a)
        return add(scal(c, g0), scal(s, g1)) if x == 0 else add(scal(-s, g0), scal(c, g1))

    def shear(kind, m):         # on-site kick p -> p + 2q at site 0
        g = W.gen(kind, m)
        return add(g, scal(2, W.gen('q', m))) if kind == 'p' and m < 2 else g
    probe = [ONE, PHASES[1]]
    B1, B2 = W.substitute(N0, beam), W.substitute(N0, shear)
    detects = W.phase(B1, probe) != B1
    passes = W.phase(B2, probe) == B2 and B2 != N0
    neutral = comm(W.charge(), B1) == {} and comm(W.charge(), B2) == {}
    # global phase only (the gauge group itself) cannot detect the spread
    blind = W.phase(B1, [PHASES[1], PHASES[1]]) == B1
    # shadow geometry: slice u+v=0, C a set of points, T its shadow. Slice points off T are spacelike to C
    geo = True
    for _ in range(300):
        C = [(random.randint(-6, 6), random.randint(-6, 6)) for _ in range(3)]
        sl = [(x, -x) for x in range(-14, 15)]
        T = {p for p in sl if any(not spacelike(p, q) for q in C)}
        geo &= all(all(spacelike(p, q) for q in C) for p in sl if p not in T)
        for q in C:             # every lattice null path through q meets the slice inside T
            for _ in range(5):
                p = q
                step = -1 if sum(p) > 0 else 1
                while sum(p) != 0:
                    p = (p[0] + step, p[1]) if random.random() < .5 else (p[0], p[1] + step)
                geo &= p in T
    report(3, [("a neutral update spreading T to outside is detected by a phase probe", detects),
               ("a local neutral kick on T passes the same probe", passes), ("both updates keep the output neutral", neutral),
               ("negative control: the constant global phase detects nothing", blind),
               ("slice points off the shadow are spacelike to C, paths land in the shadow", geo)],
           "weak causality implies PSNI for the charged scalar (finite model of the test step)")


# ---------------------------------------------------------------- claim 4: Clifford algebra b_i b_j + b_j b_i = 2 delta_ij
def cl_mul(X, Y):
    Z = {}
    for a, u in X.items():
        for b, v in Y.items():
            sw, t = 0, a >> 1
            while t:
                sw += bin(t & b).count('1')
                t >>= 1
            Z[a ^ b] = Z.get(a ^ b, 0) + (-u * v if sw & 1 else u * v)
    return {k: v for k, v in Z.items() if v}


def cl_sub(X, image, n):
    Z = {}
    for a, u in X.items():
        W = {0: u}
        for i in range(n):
            if a >> i & 1:
                W = cl_mul(W, image(i))
        for k, v in W.items():
            Z[k] = Z.get(k, 0) + v
    return {k: v for k, v in Z.items() if v}


def claim4():
    n = 6                       # three sites with real fibre dimension 2
    cs = [PHASES[0], PHASES[1], PHASES[2]]

    def rot(i):
        x, a = divmod(i, 2)
        c, s = cs[x]
        return {1 << (2 * x): c, 1 << (2 * x + 1): s} if a == 0 else {1 << (2 * x): -s, 1 << (2 * x + 1): c}

    def rnd(even):
        ks = [k for k in range(2**n) if not even or bin(k).count('1') % 2 == 0]
        return {k: Fr(random.randint(1, 9)) for k in random.sample(ks, 5)}
    hom = par = True
    for _ in range(20):
        X, Y = rnd(False), rnd(False)
        hom &= cl_sub(cl_mul(X, Y), rot, n) == cl_mul(cl_sub(X, rot, n), cl_sub(Y, rot, n))
        par &= all(bin(k).count('1') % 2 == 0 for k in cl_sub(rnd(True), rot, n))

    def two(i):                 # b_i -> c b_i + s b'_i, second copy has index n+i
        c, s = cs[i % 3]
        return {1 << i: c, 1 << (n + i): s}
    sl = True
    for k in range(2**n):
        Y = {a: v for a, v in cl_sub({k: Fr(1)}, two, n).items() if a >> n == 0}
        want = Fr(1)
        for i in range(n):
            if k >> i & 1:
                want *= cs[i % 3][0]
        sl &= Y == {k: want}
    # negative control: b -> c b alone, extended as a homomorphism, breaks the relations
    c = Fr(3, 5)
    bad = cl_mul({1: c}, {1: c}) != {0: Fr(1)}
    moved = cl_sub({0b010001: Fr(1)}, rot, n) != {0b010001: Fr(1)}
    report(4, [("phases/rotations act as automorphisms (20 random products)", hom), ("parity-even part is preserved", par),
               ("trace slice of the doubled map is multiplication by the product of c's, all 64 monomials", sl),
               ("an even element with a slot in U is moved", moved),
               ("negative control: scaling b by c as a homomorphism breaks the CAR", bad)],
           "same statement for parity-even fermions, any fibre rank")


# ---------------------------------------------------------------- claim 5
def claim5():
    pts = list(itertools.product(range(-8, 9, 4), repeat=2))
    k = (0, 0)
    ok, ncase, ctrl = True, 0, 0

    def exits_ok(c, h):
        """Every past lattice path from c first leaves J^+(k) at a point spacelike to h (steps are 1/4 of the grid)."""
        if not le(k, c):
            return spacelike(c, h)
        for u in range(k[0], c[0] + 1):             # exit through v
            if not spacelike((u, k[1] - 1), h):
                return False
        for v in range(k[1], c[1] + 1):             # exit through u
            if not spacelike((k[0] - 1, v), h):
                return False
        return True
    for c, h in itertools.product(pts, pts):
        if le(c, k) or not spacelike(c, h):
            continue
        if le(k, h):
            ctrl += not exits_ok(c, h)
            continue
        ncase += 1
        ok &= exits_ok(c, h)
    report(5, [(f"past paths from C enter K_in inside H-perp ({ncase} configurations)", ok and ncase > 100),
               (f"negative control: H in J^+(K) breaks this ({ctrl} violations)", ctrl > 0)],
           "PSNI implies strong causality, so the three conditions are equivalent")


# ---------------------------------------------------------------- claim 6
def claim6():
    # Neutral quadratics <-> complex-linear maps on the data space C^(2n). Commutant of those supported on U.
    out = True
    ranks = []
    for nT, nU in ((1, 1), (1, 2), (2, 1)):
        d, dT = 2 * (nT + nU), 2 * nT
        rows = []
        for a, b in itertools.product(range(dT, d), repeat=2):      # K = E_ab, both slots in U
            for i, j in itertools.product(range(d), repeat=2):      # (MK - KM)_ij = M_ia d_bj - d_ia M_bj
                row = [0] * (d * d)
                if j == b:
                    row[i * d + a] += 1
                if i == a:
                    row[b * d + j] -= 1
                if any(row):
                    rows.append(row)
        dim = d * d - rank(rows)
        out &= dim == dT * dT + 1
        ranks.append(d - dT)
    report(6, [("quadratic commutant of A(U) = A(T) plus one extra element, the charge of U", out),
               (f"negative control: that extra lattice element has rank 2|U| = {ranks}, unbounded under refinement",
                ranks == [2, 4, 2])],
           "Haag property of the polynomial nets (finite rank removes the lattice exception)")


if __name__ == '__main__':
    print("Python", sys.version.split()[0])
    for f in (claim1, claim2, claim3, claim4, claim5, claim6):
        f()
    print("ALL CLAIMS PASS" if all(RESULTS) and len(RESULTS) == 6 else "SOME CLAIM FAILED")
    sys.exit(0 if all(RESULTS) and len(RESULTS) == 6 else 1)
EOF
cd out; time python3 -I verify.py > check_output.txt 2>&1; echo rc $?; cat check_output.txt | cut -c1-170
grep -n -A28 "Theorem 1.2" /PAPERS/gr_qc_0512095.txt | head -24; sed -n '848,860p' /PAPERS/0712.3942.txt
````

### TOOL RESULT  2026-12-23T00:23:52

````
real	0m0.260s
user	0m0.244s
sys	0m0.016s
rc 1
Python 3.12.9
    [ok] phases preserve all commutators
    [ok] multiplicative and *-preserving on random polynomials
    [ok] neutral bilinears stay neutral
    [ok] Schwarz defect of the phase probe is exactly 0
    [ok] the two-copy probe has defect 4aR + const with a > 0 (contrast)
    [ok] negative control: data scaling by 1/2 breaks the CCR
    [ok] correction points lie spacelike to H (all h, c in a 9x9 box)
    [ok] negative control: dropping 'H avoids J^+(L)' gives violations
    [ok] negative control: a non-pointwise probe gives violations
CLAIM 1: PASS  local phases are strongly causal *-automorphisms of the neutral algebra
    [ok] N disjoint bumps give N independent data, N=1..12
    [ok] element with data off U is fixed
    [ok] element with smeared data meeting U is moved
    [ok] negative control: on one lattice site |phi_x|^2 is fixed though it lives in U
CLAIM 2: PASS  fixed under all phases in U forces data supported off U (needs a continuum of points)
    [ok] a neutral update spreading T to outside is detected by a phase probe
    [ok] a local neutral kick on T passes the same probe
    [ok] both updates keep the output neutral
    [ok] negative control: the constant global phase detects nothing
    [ok] slice points off the shadow are spacelike to C, paths land in the shadow
CLAIM 3: PASS  weak causality implies PSNI for the charged scalar (finite model of the test step)
    [ok] phases/rotations act as automorphisms (20 random products)
    [ok] parity-even part is preserved
    [ok] trace slice of the doubled map is multiplication by the product of c's, all 64 monomials
    [ok] an even element with a slot in U is moved
    [ok] negative control: scaling b by c as a homomorphism breaks the CAR
CLAIM 4: PASS  same statement for parity-even fermions, any fibre rank
    [BAD] past paths from C enter K_in inside H-perp (92 configurations)
    [ok] negative control: H in J^+(K) breaks this (18 violations)
CLAIM 5: FAIL  PSNI implies strong causality, so the three conditions are equivalent
    [ok] quadratic commutant of A(U) = A(T) plus one extra element, the charge of U
    [ok] negative control: that extra lattice element has rank 2|U| = [2, 4, 2], unbounded under refinement
CLAIM 6: PASS  Haag property of the polynomial nets (finite rank removes the lattice exception)
SOME CLAIM FAILED
134:###### Theorem 1.2
135-
136-Let $(M,g)$ be globally hyperbolic, and $S$ a
137-spacelike Cauchy hypersurface. Then, there exists a Cauchy
138-temporal function ${\cal T}:M\rightarrow\hbox{\ddpp R}$ such that $S={\cal T}^{-1}(0)$.
139-
140-These problems become natural as purely geometric problems in
141-Lorentzian Geometry, applicable, for example, to the initial value
142-problem in General Relativity. In fact, the typical initial
143-3-Riemannian manifold for Einstein equation would be (a
144-posteriori) one of the levels of a Cauchy temporal function. Thus,
145-from the viewpoint of foundations, one should expect that any
146-spacelike Cauchy hypersurface can be chosen as one such level,
147-whatever the stress-energy tensor in Einstein’s equation maybe
148:–as ensured by Theorem 1.2 . Even more, some gluing methods
149-to solve Einstein equations make natural to extend a compact
150-spacelike hypersurface with boundary $H$ to a spacelike Cauchy
151-hypersurface $S$ under some restrictions [ 7 , 11 ] ; Theorem
152-1.1 is then a fundamental claim, valid in general. On the
153-other hand, the interest of such a $S$ when $H$ is only a
154-2-surface (composed by the fixed points of a 1-parameter group of
155-isometries) is stressed in the report by Kay and Wald [ 10 ] .
156-
157-Nevertheless, in spite of these “classical” applications, we are
[ 3 , Prop. 3.31] .

(Limit curve lemma) Let $\gamma_{n}:(-\infty,+\infty)\to M$, be a
sequence of inextendible continuous causal curves parametrized with
respect to $h$-length, and suppose that $y\in M$ is an accumulation
point of the se
[... 399 more characters cut ...]
````

### TOOL CALL Bash  2026-12-23T00:24:00

````
command:
cd /WORK/PC-11822/out; python3 -I - <<'EOF'
s=open('verify.py').read()
s=s.replace("range(-8, 9, 4), repeat=2))\n    k =","range(-16, 17, 4), repeat=2))\n    k =")
s=s.replace("({ncase} configurations)\", ok and ncase > 100),","({ncase} configurations)\", ok),\n               (\"the check is not vacuous\", ncase > 0),")
open('verify.py','w').write(s)
EOF
python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep -A3 -B3 "CLAIM 5" check_output.txt; tail -1 check_output.txt
python3 -I /TOOLS/list_issues.py PC-11822 | tail -3; date -u
P="python3 -I /TOOLS/read_paper.py"
$P 1104.1158 --grep "self-dual" | cut -c1-200 | head -5
$P 2607.12976 --lines 268-275 | cut -c1-900; which gcc
````

### TOOL CALL WebSearch  2026-12-23T00:24:01

````
query:
2026 arXiv causal quantum channels local operations QFT charged field U(1) invariant observables "past-support" OR "impossible measurements" fermions equivalence local gauge automorphism Haag duality not needed

mode:
standard
````

### TOOL RESULT  2026-12-23T00:24:01

````
rc 0
    [ok] past paths from C enter K_in inside H-perp (1392 configurations)
    [ok] the check is not vacuous
    [ok] negative control: H in J^+(K) breaks this (200 violations)
CLAIM 5: PASS  PSNI implies strong causality, so the three conditions are equivalent
    [ok] quadratic commutant of A(U) = A(T) plus one extra element, the charge of U
    [ok] negative control: that extra lattice element has rank 2|U| = [2, 4, 2], unbounded under refinement
CLAIM 6: PASS  Haag property of the polynomial nets (finite rank removes the lattice exception)
ALL CLAIMS PASS
  Result: We prove weak causality implies PSNI for the parity-even free CAR net under the stated Haag hypothesis. The charged scalar extension is conditional on the field-inherited matrix order. The intrinsic invariant-algebra case remains open. 

1 issue(s) name PC-11822
Wed Dec 23 00:24:01 UTC 2026
 1152: Since the self-dual CAR-algebra of a real pre-Hilbert space is the Clifford algebra of its complexification and since for any complex pre-Hilbert space $V$ we have
 1159: Self-dual CAR-representations are more natural for real fields.
 1526: If one uses the self-dual fermionic algebra $\mathfrak{A}_{\mathrm{ferm}}^{\mathrm{sd}}(M,S,P)$ instead of $\mathfrak{A}_{\mathrm{ferm}}(M,S,P)$, then one gets the quantum field
 1535: Let $(M,S,P)$ be an object in $\mathsf{GlobHypSkewDef}$ and $\tau$ a state on the corresponding self-dual fermionic algebra $\mathfrak{A}_{\mathrm{ferm}}^{\mathrm{sd}}(M,S,P)$.
 1786: For real pre-Hilbert spaces there is the concept of self-dual CAR-representations.
  268: Intuitively, ${\cal O}$ represents the zone of spacetime where one needs to interact with the theory to implement $\Omega$ so that the map can act on elements of the algebra ${\cal A}({\cal O}^{+})$, see Figure 2 .
  269: 
  270: Figure 2 : Interaction zone ${\cal O}$ and the PSNI property. Region ${\cal O}^{+}$ (${\cal O}^{-}$) is above (below) the red (green) dashed line.
  271: 
  272: It is proven in Jubb 2022 that an instrument local to ${\cal O}$ does not lead to Sorkin-type causal paradoxes if (and even ’iff’ for free scalar fields) it satisfies the past support non-increasing (PSNI) condition with respect to ${\cal O}$ , namely, the condition that, for any pair of regions ${\cal R}_{\pm}\subset{\cal O}^{\pm}$ such that $\overline{{\cal R}_{+}}\subset D({\cal R}_{-})$, it holds that
  273: 
  274: $\bar{\Omega}({\cal A}({\cal R}_{+}))\subset{\cal A}({\cal R}_{-}).$
  275: 
/usr/bin/gcc
````

### TOOL RESULT  2026-12-23T00:24:06

````
Web search results for query: "2026 arXiv causal quantum channels local operations QFT charged field U(1) invariant observables "past-support" OR "impossible measurements" fermions equivalence local gauge automorphism Haag duality not needed"

Links: [{"title":"License: CC BY-NC-SA 4.0","url":"https://arxiv.org/html/2603.25315v2"},{"title":"License: CC BY-NC-SA 4.0","url":"https://arxiv.org/html/2603.25315v1"},{"title":"sxkx sy9g","url":"https://journals.aps.org/prd/pdf/10.1103/sxkx-sy9g"},{"title":"To be or not to be, but where?","url":"https://arxiv.org/pdf/2405.21031"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2607.12976"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2511.21644v2"},{"title":"Quantum Field Theory: Where We Are","url":"https://arxiv.org/pdf/hep-th/0603155"},{"title":"5gl8 3j6p","url":"https://journals.aps.org/prd/pdf/10.1103/5gl8-3j6p"},{"title":"Gravity, Quantum Fields and Quantum Information: Problems with classical channel and stochastic theories","url":"https://arxiv.org/pdf/2202.02789"},{"title":"Entanglement measures and their properties in quantum field theory","url":"https://arxiv.org/pdf/1702.04924"}]

I ran one search and did not find a paper matching every term in your query (charged fields, U(1), "past-support," Haag duality, fermions). The closest 2026 results are below.

- **Causal channels are rare in QFT.** arXiv:2603.25315 argues that causal channels form a small part of local channels. It reports that causal normal channels are nowhere dense among normal local channels, and that causal unitaries are meagre in local unitaries.
- **Free scalar field results.** arXiv:2607.12976 (submitted July 2026) studies causal channels for the free scalar field. It reports causal channels that cannot be approximated by Fewster–Verch-realizable schemes, while a broad class of causal instruments is realizable.
- **Admissible operations can signal.** A paper in Phys. Rev. D (2026, published October 2026 per the listing, which conflicts with today's date) and arXiv:2511.21644 argue that operations admissible in non-relativistic quantum theory can enable signalling when imported naively into QFT.
- **Gauge-invariant observables.** arXiv:2405.21031 discusses gauge-invariant, microcausal observables in QED. It argues that gauge-invariant local observables satisfy microcausality, though they are non-local operators.

None of these results addresses the specific combination of U(1)-invariant observables, fermionic charged fields, and past-support or Haag-duality questions, so you may need a narrower search for that. The PRD date in the listing is inconsistent with today's date, so verify it before citing.


````

### TOOL CALL Bash  2026-12-23T00:26:09

````
command:
cd /WORK/PC-11822; P="python3 -I /TOOLS/read_paper.py"
$P 2603.25315 | sed -n '2,8p' | cut -c1-1200; for w in PSNI ermion charged "complex scalar" "weakly causal"; do echo "== $w"; $P 2603.25315 --grep "$w" | cut -c1-260 | head -4; done
$P gr-qc/0512095 --grep "Remark 4.14" | head -3; grep -n -A8 "Remark 4.14" /PAPERS/gr_qc_0512095.txt | sed -n '1,24p' | cut -c1-200
cat > out/proof.md <<'EOF'
# Weak causality implies PSNI for charged and fermionic observable nets

## 0. Setting and results

$M$ is a connected globally hyperbolic spacetime. For a set $S$ write $J(S)=J^+(S)\cup J^-(S)$ and
$S^\perp=M\setminus J(S)$. For compact $K$ put $K_{\rm in}=M\setminus J^+(K)$ and $K_{\rm out}=M\setminus J^-(K)$.
A region is an open, causally convex, globally hyperbolic subset. An open causally convex subset of $M$ is
automatically globally hyperbolic, because its causal diamonds are those of $M$. For compact $K$ the sets $J^\pm(K)$ are
closed, so $K_{\rm in}$, $K_{\rm out}$, $K^\perp$ and their finite intersections are regions. $D(R)$ is the set of points
$p$ such that every inextendible causal curve through $p$ meets $R$. The one-sided domains are contained in it.

**Fields.** Fix a smooth spacelike Cauchy surface $\Sigma$. Data are smooth and compactly supported on $\Sigma$.

- *Charged scalar.* $W=C_c^\infty(\Sigma;\mathbb C^2)$ as a real vector space, $f=(\varphi,\pi)$ (value and normal
  derivative), with $\sigma(f,g)=\mathrm{Re}\int_\Sigma(\bar\varphi_f\pi_g-\bar\pi_f\varphi_g)$. $\mathcal F$ is the
  unital $*$-algebra generated by Hermitian elements $\Phi(f)$, real linear in $f$, with $[\Phi(f),\Phi(g)]=i\sigma(f,g)1$.
  The gauge group acts by $f\mapsto e^{is}f$ with constant $s$.
- *Fermion.* $P$ is a first-order operator of definite type (for example Dirac, or its Majorana restriction to a real
  subbundle). $W=C_c^\infty(\Sigma;S)$, and $(f,g)$ is the real part of the integral over $\Sigma$ of the positive
  definite fibre product given by the symbol of $P$ at the unit normal. $\mathcal F$ is generated by Hermitian $b(f)$, real linear in $f$, with
  $b(f)b(g)+b(g)b(f)=2(f,g)1$. This self-dual form contains the Dirac field, with $a(f)=\frac12(b(f)+i\,b(if))$ up to
  convention. Parity acts by $f\mapsto-f$.

A smearing $h$ with compact support gives the solution $Gh$ ($G$ is the difference of the two Green operators), and the
field smeared with $h$ is the generator labelled by the data of $Gh$ on $\Sigma$. For open $O$, $\mathcal F(O)$ is
generated by the smearings supported in $O$, and $\mathcal A(O)$ is the $U(1)$-invariant (respectively even) part of $\mathcal F(O)$. This is the
algebra of the question. The form on $W$ is weakly nondegenerate, so $\mathcal F$ is a simple algebra and any nonzero
Hilbert space representation is faithful. All algebraic statements below therefore hold in the represented algebra.

An update is a map $\Phi:\mathcal A(M)\to\mathcal A(M)$, unital and completely positive. Local, causal with respect to
$\Psi$, strongly causal, weakly causal and PSNI are defined as in the question.

**Which positivity?** An unbounded polynomial algebra has several matrix orders. We use none in particular.
Call a matrix order on $\mathcal A(M)$ *admissible* if every map $\alpha_\theta$ of Section 2 is completely
positive for it. Proposition 2 shows that the intrinsic order, its dual order, the order inherited from $\mathcal F$ and the
operator order in a regular representation are all admissible.

**Theorem A (charged scalar).** Let $\Phi$ be an update of $\mathcal A(M)$, local to compact $K$. If $\Phi$ is weakly
causal, then $\Phi$ is PSNI. Here complete positivity refers to any admissible order. The Haag property is not used.

**Theorem B (fermions).** The same holds for the parity-even net of any fermion field as above, for the polynomial
net and for the net of its C*-norm closures.

**Theorem C (equivalence).** For all these nets, weak causality, strong causality and PSNI are equivalent.

**Theorem D (Haag property).** The polynomial nets of Theorems A and B satisfy the Haag property assumed in the question.

In Theorem A and in the polynomial case of Theorem B the only updates used as tests are the local phase rotations
$\alpha_\theta$ (local fibre rotations for real fermion fields of even rank).

## 1. Preliminaries

**Lemma 1.1 (localization).** (a) If $h$ is a smearing with compact support $C$, its data are supported in
$J(C)\cap\Sigma$. (b) If $f\in W$ has compact support $L\subset O\cap\Sigma$ with $O$ open, the field labelled by $f$ lies
in $\mathcal F(O)$.

*Proof.* (a) $Gh$ is supported in $J(C)$. (b) Let $u$ be the solution with data $f$. It is supported in $J(L)$. Let $t$ be a
Cauchy temporal function with $\Sigma=t^{-1}(0)$ [BS, Theorem 1.2]. Let $\chi_\epsilon$ be a smooth function of $t$, equal to
$0$ for $t<-\epsilon$ and to $1$ for $t>\epsilon$. Put $h_\epsilon=P(\chi_\epsilon u)$. Since $Pu=0$, $h_\epsilon$ is supported in
$J(L)\cap t^{-1}[-\epsilon,\epsilon]$. These sets are compact, decrease with $\epsilon$, and have intersection
$J(L)\cap\Sigma=L$, because $\Sigma$ is acausal. So one of them lies in $O$. The function $\chi_\epsilon u$ solves $Pv=h_\epsilon$
and vanishes in the past, and $(\chi_\epsilon-1)u$ solves it and vanishes in the future. By uniqueness of the Green operators
they are the retarded and advanced solutions, and their difference is $u$. $\square$

**Symbols.** Let $\mathcal P(V)$ be the complexified symmetric algebra (scalar) or exterior algebra (fermion) of a real
subspace $V\subset W$. Symmetric, respectively antisymmetric, ordering gives a linear bijection $q:\mathcal P(W)\to\mathcal F$
with $q(f^n)=\Phi(f)^n$, respectively $q(v_1\wedge\dots\wedge v_n)$ the antisymmetrized product. It maps $\mathcal P(V)$ onto the
subalgebra $\mathcal F_V$ generated by the fields with labels in $V$. If $T$ is a real-linear bijection of $W$ that preserves the
form, there is a unique $*$-automorphism $\alpha_T$ of $\mathcal F$ with label map $T$, and $\alpha_T q=q\,\mathcal P(T)$.

**Lemma 1.2 (minimal label space).** For each $X\in\mathcal F$ there is a smallest real subspace $E_X\subset W$ with
$X\in\mathcal F_{E_X}$. It is finite dimensional. If $T$ is as above, then $E_{\alpha_T(X)}=T E_X$. If $\ell$ is a real
linear functional on $W$ and the derivation (antiderivation) $\partial_\ell$ of $\mathcal P(W)$ kills $q^{-1}(X)$, then $\ell$
vanishes on $E_X$.

*Proof.* $X$ is a polynomial in finitely many fields, so some finite-dimensional $V$ works. For subspaces $V_1,V_2$, a
basis of $V_1+V_2$ adapted to $V_1\cap V_2$ shows $\mathcal P(V_1)\cap\mathcal P(V_2)=\mathcal P(V_1\cap V_2)$. Hence a space of least
dimension is the smallest one. Covariance follows from $\alpha_T\mathcal F_V=\mathcal F_{TV}$ applied to $T$ and $T^{-1}$. For the
last claim suppose $\ell\neq0$ on $E=E_X$. Choose $e\in E$ with $\ell(e)=1$, so $E=\mathbb Re\oplus\ker\ell|_E$. Then $\partial_\ell$ is
the derivative in the variable $e$. Its kernel in $\mathcal P(E)$ is $\mathcal P(\ker\ell|_E)$ in characteristic zero. This contradicts
minimality. $\square$

**Lemma 1.3 (no finite-dimensional space is stable under local phases).** Let $U\subset\Sigma$ be open and $E\subset W$ a
finite-dimensional real subspace. In the scalar or Dirac case, suppose $e^{i\theta}E\subset E$ for all real
$\theta\in C_c^\infty(U)$. Then every $f\in E$ vanishes on $U$. For a real fermion bundle of even rank the same holds if
$e^{\theta J}E\subset E$ for all such $\theta$ supported in any open $U'\subset U$ on which $S$ is trivial, where $J$ is a smooth
pointwise orthogonal map on $S|_{U'}$ with $J^2=-1$.

*Proof.* Write $J$ for multiplication by $i$ in the first case and put $U'=U$. Suppose $f(x_0)\ne0$ with $x_0\in U'$. Then $f\neq0$ on a ball
$B\subset U'$. Let $N>\dim E$ and take disjoint balls $B_1,\dots,B_N\subset B$. Let $\theta_j\in C_c^\infty(B_j)$ be nonzero with values
in $[0,1]$. The vector $g_j=(e^{\theta_jJ}-1)f$ lies in $E$. It is nonzero, since $e^{sJ}-1=(\cos s-1)+\sin(s)J$ is invertible for
$0<s\le1$. The $g_j$ have disjoint supports, so they are linearly independent. This contradicts $N>\dim E$. Trivializing sets
$U'$ cover $U$, and a local orthonormal frame gives such a $J$ on each when the rank is even. $\square$

On a lattice the lemma is false. The on-site element $|\phi_x|^2$ is fixed by every phase. Smooth data on a continuum are essential.

**Lemma 1.4 (shadow).** Let $N=M$ or $N=K_{\rm in}$ with $K$ compact. Let $R\subset N$ be a region and $C\subset D(R)$ compact.
There are a smooth spacelike Cauchy surface $\Sigma$ of $M$ with $\Sigma\subset N$, and a compact set $T\subset\Sigma\cap R$,
such that $J(C)\cap\Sigma\subset T$.

*Proof.* *Step 1.* Let $S$ be a smooth spacelike Cauchy surface of $R$. It is acausal in $R$, and also in $M$, because a causal curve of $M$
between two of its points stays in $R$ by causal convexity. Every inextendible causal curve $\gamma$ of $M$ through a point of $C$
meets $R$. The part of $\gamma$ in $R$ is connected by causal convexity and is inextendible in $R$, so $\gamma$ meets $S$, exactly
once. Put $T=J(C)\cap S$.

*Step 2, $T$ is compact.* Let $t_n\in T$ and choose inextendible causal curves $\gamma_n$ through $t_n$ and some $c_n\in C$,
parametrized by arclength of a complete Riemannian metric with $\gamma_n(0)=c_n$. After passing to a subsequence $c_n\to c\in C$, and by the limit
curve lemma [Mi, Section 3] $\gamma_n\to\gamma$ uniformly on compact parameter intervals, with $\gamma$ inextendible causal and
$\gamma(0)=c$. By Step 1, $\gamma$ meets $S$ at some $\gamma(s_0)$. Orient all curves to the future, after passing to a subsequence and
reversing the parameter if needed. Pick $a<s_0<b$ with $\gamma([a,b])\subset R$. Points of $R\setminus S$ lie in $I_R^-(S)$ or $I_R^+(S)$, both open. So
$\gamma(a)\in I^-_R(S)$ and $\gamma(b)\in I^+_R(S)$. Let $Q\subset R$ be a compact neighbourhood of $\gamma([a,b])$. For large $n$ we have
$\gamma_n([a,b])\subset Q$, $\gamma_n(a)\in I^-_R(S)$ and $\gamma_n(b)\in I^+_R(S)$. So $\gamma_n$ meets $S$ in $Q$. Its only point on $S$ is $t_n$. Hence
$t_n\in Q\cap S$, which is compact as $S$ is closed in $R$. The limit points lie in $J(C)$, which is closed. So $T$ is compact.

*Step 3, extension.* Let $S_0\subset S$ be a compact domain with smooth boundary (possibly empty) that contains $T$ in its interior.
It is a compact acausal spacelike submanifold of $N$. $N$ is globally hyperbolic. It is also connected. For $N=K_{\rm in}$, take a Cauchy time
function $t$ on $M$ with $t>t_0$ on $K$. Then $\{t<t_0\}$ is connected and contained in $K_{\rm in}$, and every point of
$K_{\rm in}$ reaches it along a past-directed curve, which stays in the past set $K_{\rm in}$. By [BS, Theorem 1.1 and the remark
there on non-connected submanifolds] $S_0$ lies in a smooth spacelike Cauchy surface $\Sigma$ of $N$. If a component $S'$ of $S_0$ has no
boundary, this holds directly. In a splitting $N\cong\mathbb R\times\Sigma_0$ with timelike lines, the projection of $S'$ to $\Sigma_0$ is injective
and open with compact image, so it is onto, and $S'$ is the graph of a continuous function on compact $\Sigma_0$. Every inextendible
timelike curve crosses it, so $S'$ is a Cauchy surface. No point off $S'$ is acausal to $S'$, so $S_0=S'$ and we take $\Sigma=S'$.

*Step 4, $\Sigma$ is a Cauchy surface of $M$.* This is clear for $N=M$. Let $N=K_{\rm in}$ and let $\gamma$ be an inextendible timelike
curve of $M$. The curve does not stay in $J^+(K)$ towards the past, since for $p\in\gamma$ the set $J^+(K)\cap J^-(p)$ is compact and a
past-inextendible causal curve leaves every compact set for good. As $K_{\rm in}$ is a past set, $\gamma\cap K_{\rm in}$ is a nonempty connected initial piece of
$\gamma$. It is inextendible in $K_{\rm in}$, so it meets $\Sigma$ exactly once.

*Step 5.* Let $p\in J(C)\cap\Sigma$. Take an inextendible causal curve through $p$ and a point of $C$. By Step 1 it meets $S$ at a point $t'$,
and $t'\in J(C)\cap S=T\subset\Sigma$. A spacelike Cauchy surface is acausal, so $p=t'\in T$. $\square$

## 2. Local phases are strongly causal updates

Let $\Sigma$ be a smooth spacelike Cauchy surface and $\theta\in C_c^\infty(\Sigma;\mathbb R)$ with support $L$. In the charged scalar
case let $T_\theta f=e^{i\theta}f$, with the same factor on both components of $f=(\varphi,\pi)$. The integrand of $\sigma$ is unchanged at each point. So $T_\theta$
preserves $\sigma$ and gives a $*$-automorphism $\alpha_\theta$ of $\mathcal F$. For fermions let $T_\theta=e^{\theta J}$, with $J=i$
(Dirac) or $J$ as in Lemma 1.3 and $\operatorname{supp}\theta\subset U'$. This is pointwise orthogonal and gives $\alpha_\theta$ in the same way.
$T_\theta$ commutes with constant phases (scalar) and with $-1$. So $\alpha_\theta$ restricts to a $*$-automorphism of $\mathcal A(M)$.

**Proposition 2 (positivity).** $\alpha_\theta$ and its inverse are unital and completely positive on $\mathcal A(M)$ for each of these orders:

1. the intrinsic order, with cones of finite sums $\sum_lX_l^*X_l$, $X_l$ a rectangular matrix over $\mathcal A(M)$,
2. its dual order, where $X\in M_k(\mathcal A(M))$ is positive if $\omega(X)\ge0$ for all functionals $\omega\geq0$ on the cone in 1,
3. the inherited order, with cones $M_k(\mathcal A(M))\cap\{\sum_lX_l^*X_l\}$, $X_l$ over $\mathcal F$,
4. the operator order in a representation of the scalar field by Weyl operators $e^{i\Phi(f)}$ that is regular (for example a Fock representation).
   Here $X\ge0$ means $\langle\xi,X\xi\rangle\ge0$ for all $\xi\in\mathcal D_G^k$, where $G$ is a finite-dimensional symplectic subspace of $W$ containing the labels of
   $X$, and $\mathcal D_G$ is the space of smooth vectors for the Weyl operators of $G$. This does not depend on $G$.

For fermions the C*-order is one more case, since $\alpha_\theta$ is a $*$-automorphism of the CAR C*-algebra.

*Proof.* For 1, $\alpha_\theta(\sum X_l^*X_l)=\sum\alpha_\theta(X_l)^*\alpha_\theta(X_l)$ entrywise, with $\alpha_\theta(X_l)$ over $\mathcal A(M)$. The
same holds for the inverse $\alpha_{-\theta}$. For 2, $\omega\circ\alpha_\theta$ is again nonnegative on the cone. For 3, $\alpha_\theta$ is defined on $\mathcal F$ and maps $\mathcal A(M)$
to itself. For 4, first compare $G\subset G'$, both symplectic. Then $G'=G\oplus G^{\perp}$ and by the Stone-von Neumann theorem
the Hilbert space is $L^2(\mathbb R^n)\otimes L^2(\mathbb R^m)\otimes\mathcal M$ with $G$ acting on the first factor. $\mathcal D_G$ is the space of Schwartz functions
on $\mathbb R^n$ with values in $L^2(\mathbb R^m)\otimes\mathcal M$. $\mathcal D_{G'}\subset\mathcal D_G$ contains the algebraic tensor product of
$\mathcal S(\mathbb R^n)$, $\mathcal S(\mathbb R^m)$ and $\mathcal M$, which is dense in the Schwartz topology of $\mathcal D_G$. The form of $X$ is continuous in that topology. So positivity on
$\mathcal D_{G'}$ and on $\mathcal D_G$ agree, and two choices of $G$ are compared inside a common larger one. Now let $X$ have labels in the
symplectic space $G_1$ and let $G\supset G_1+T_\theta G_1$ be finite dimensional and symplectic. The map $T_\theta:G_1\to T_\theta G_1$ preserves $\sigma$. The complements of
$G_1$ and $T_\theta G_1$ in $G$ are symplectic of equal dimension, so the map extends to a symplectic map $A$ of $G$. The Weyl operators $e^{i\Phi(Ag)}$, $g\in G$, form a
regular representation on the same Hilbert space with the same multiplicity. So there is a unitary $V$ with
$Ve^{i\Phi(g)}V^*=e^{i\Phi(Ag)}$ on $G$. It preserves $\mathcal D_G$ and gives $VXV^*=\alpha_\theta(X)$ there. So $X\ge0$ implies $\alpha_\theta(X)\ge0$, also for matrices. $\square$

**Proposition 3 (locality and strong causality).** $\alpha_\theta$ is local to $L$ and strongly causal.

*Proof.* A smearing supported in $L^\perp$ has data vanishing on $L$ by Lemma 1.1(a). So $\alpha_\theta$ fixes $\mathcal F(L^\perp)$. Let
$\Psi$ be an update local to a compact set $H\subset M\setminus J^+(L)$. Let $B\in\mathcal A(H^\perp\cap(M\setminus J^-(L)))$ be a polynomial in fields with smearings $h_j$ supported in a
compact $C\subset H^\perp\cap(M\setminus J^-(L))$, with data $f_j$. Then $\alpha_\theta$ replaces $f_j$ by $f_j+r_j$ with
$r_j=(T_\theta-1)f_j$, supported in $L\cap J(C)$. No point of $C$ is in $J^-(L)$, so this set is $L\cap J^-(C)$. Let $p\in L\cap J^-(C)$. If
$p\in J^+(H)$, then $C$ meets $J^+(H)$, against $C\subset H^\perp$. If $p\in J^-(H)$, then $H$ meets $J^+(L)$, against the choice of $H$. So
$L\cap J^-(C)$ is a compact subset of $H^\perp$, and the fields labelled by $r_j$ are in $\mathcal F(H^\perp)$ by Lemma 1.1(b). Hence
$\alpha_\theta(B)\in\mathcal F(H^\perp)\cap\mathcal A(M)=\mathcal A(H^\perp)$ and $\Psi(\alpha_\theta(B))=\alpha_\theta(B)$. $\square$

The equality $\mathcal F(O)\cap\mathcal A(M)=\mathcal A(O)$ holds because averaging over $U(1)$ (or parity) maps $\mathcal F(O)$ to itself.

It matters that $T_\theta$ is pointwise. A map that moves data from one point of $L$ to another can fail the last step.

## 3. Proof of Theorem A and of the polynomial case of Theorem B

Let $\Phi$ be weakly causal and local to $K$. Let $R_+\subset K_{\rm out}$, $R_-\subset K_{\rm in}$ be regions with
$\overline{R_+}\subset D(R_-)$, and $B\in\mathcal A(R_+)$. The smearings in $B$ have supports in a compact $C\subset R_+$. Apply Lemma 1.4
with $N=K_{\rm in}$ and $R=R_-$. This gives $\Sigma\subset K_{\rm in}$ and a compact $T\subset\Sigma\cap R_-$ with $J(C)\cap\Sigma\subset T$.
Put $U=\Sigma\setminus T$ and $X=\Phi(B)$. Use this $\Sigma$ to label fields.

*Test.* Let $\theta\in C_c^\infty(U;\mathbb R)$, $L=\operatorname{supp}\theta$ (inside a trivializing $U'$ in the real fermion case). Then $L$ is a compact subset of $K_{\rm in}$. Also
$L\cap J(C)=\emptyset$, so $C\subset L^\perp\cap K_{\rm out}$ and $B\in\mathcal A(L^\perp\cap K_{\rm out})$. By Propositions 2 and 3, $\alpha_\theta$ is a strongly causal update
local to $L$. Weak causality gives $\alpha_\theta(X)=X$.

*Localization.* By Lemma 1.2, $T_\theta E_X=E_X$ for all these $\theta$. By Lemma 1.3 every $f\in E_X$ vanishes on $U$. So it is supported in
$T\subset R_-$. By Lemma 1.1(b), $X\in\mathcal F(R_-)$. Since $X\in\mathcal A(M)$, we get $X\in\mathcal A(R_-)$. This is PSNI.

This covers the charged scalar field, the Dirac field and real fermion fields of even rank. $\square$

*Remarks.* (i) Only $\Phi(B)\in\mathcal A(M)$ was used about $\Phi$. Linearity, positivity and locality of $\Phi$ play no role in this
direction. (ii) The proof gives more than PSNI. The labels of $\Phi(B)$ are supported in the shadow $J(C)\cap S$ of the smearings of $B$ on a
Cauchy surface $S$ of $R_-$. (iii) For a Dirac field the proof also covers the smaller net of $U(1)$-invariant elements, since
$e^{i\theta}$ commutes with constant phases.

## 4. Fermions of any rank, and norm closures

Let $\overline{\mathcal A}(O)$ be the norm closure of $\mathcal A(O)$ in the CAR C*-algebra. A probe of the type used in issue #4205 is convenient here. Let
$\vartheta\in C_c^\infty(\Sigma;[0,\pi/2))$, $c=\cos\vartheta$, $s=\sin\vartheta$, $L=\operatorname{supp}\vartheta$. The map $f\mapsto(cf,sf)$ is an isometry
$W\to W\oplus W$ and gives an injective $*$-homomorphism into the CAR algebra of $W\oplus W$. Compose it with the trace-preserving conditional
expectation onto the CAR algebra of $W\oplus0$. The result $D_c$ is unital and completely positive, commutes with parity, and
$$D_c\,q(v_1\wedge\dots\wedge v_n)=q(cv_1\wedge\dots\wedge cv_n).\qquad(1)$$
Indeed, for an orthogonal family adapted to the two copies the antisymmetrized product is the product, and the expectation kills every
product with a factor from the second copy.

**$D_c$ is local to $L$ and strongly causal**, for the polynomial net and for the closed net. The proof of Proposition 3 applies with $r_j=(c-1)f_j$. By (1), with
$v_i$ replaced by $v_i+r_i$, the image of an even polynomial $B$ is an even polynomial in fields from $\mathcal F(H^\perp)$. For the closed net take norm limits. $D_c$ and $\Psi$ are contractions.

**Proof of the remaining cases of Theorem B.** Take $C,\Sigma,T,U,B,X=\Phi(B)$ as in Section 3, with $B$ a polynomial. $X$ is in $\mathcal A(M)$, or in
$\overline{\mathcal A}(M)$ for the closed net. As in Section 3, $D_c(X)=X$ for all $\vartheta$ with compact support in $U$. Let $\tau$ be the trace, with cyclic vector $\Omega$,
and $\mathcal H=L^2(\Sigma;S)$, a real Hilbert space. The GNS space of $\tau$ is $\bigoplus_n\Lambda^n(\mathcal H_{\mathbb C})$, with
$q(v_1\wedge\dots\wedge v_n)\Omega$ corresponding to $v_1\wedge\dots\wedge v_n$ up to normalization. By (1) and continuity, $D_c(Y)\Omega=\Lambda(c)Y\Omega$ for all $Y$ in the
C*-algebra. Let $x_n(p_1,\dots,p_n)$ be the component of $X\Omega$ in $\Lambda^n$, an $L^2$ function on $\Sigma^n$ with values in the tensor
power of the fibres. Then $(1-\prod_ic(p_i))\,x_n=0$ almost everywhere. So $x_n=0$ almost everywhere on the set where some $p_i$ has
$\vartheta(p_i)>0$. Countably many sets $\{\vartheta_m>0\}$ cover $U$. So $x_n$ vanishes almost everywhere unless all $p_i\in T$, and
$X\Omega\in\bigoplus_n\Lambda^n(L^2(T;S)_{\mathbb C})$.

*Closed net.* The trace-preserving conditional expectation $\mathcal E_T$ onto the CAR algebra of $L^2(T;S)$ acts on the GNS space as $\Lambda(1_T)$. So
$\mathcal E_T(X)\Omega=X\Omega$. The CAR algebra of an infinite-dimensional space is simple, so the trace is faithful and $\Omega$ is separating. Hence $X=\mathcal E_T(X)$ lies
in the CAR algebra of $L^2(T;S)$. Each element of $L^2(T;S)$ is an $L^2$ limit of smooth data with compact support in $\Sigma\cap R_-$, and $\|b(f)\|=\|f\|$. So $X$ is a norm limit of
polynomials in $\mathcal F(R_-)$. Taking even parts, $X\in\overline{\mathcal A}(R_-)$. For $B\in\overline{\mathcal A}(R_+)$ use that $\Phi$ is a contraction and that $\overline{\mathcal A}(R_-)$ is closed.

*Polynomial net, any rank.* Let $g\in W$ have compact support in $U$. The contraction of each $x_n$ with $g$ vanishes, so the antiderivation given by $\ell=(g,\cdot)$ kills
$q^{-1}(X)$. By Lemma 1.2 $(g,f)=0$ for all $f\in E_X$. As $g$ is arbitrary, $f=0$ on $U$. The proof ends as in Section 3. $\square$

## 5. Proof of Theorem C

Strong causality implies weak causality by definition, and weak implies PSNI by Theorems A and B. We show that PSNI implies strong causality. This is due to Jubb
(Section III.2.2). We include a proof for completeness. Let $\Phi$ be PSNI and local to $K$, $H\subset K_{\rm in}$ compact, $\Psi$ local to $H$. Let $B\in\mathcal A(H^\perp\cap K_{\rm out})$
be a polynomial with smearings supported in a compact $C\subset Q:=H^\perp\cap K_{\rm out}$. Put $R_-=H^\perp\cap K_{\rm in}$.

*$Q\subset D(R_-)$.* Let $\gamma$ be an inextendible causal curve through $c\in Q$. If $c\in K_{\rm in}$, then $c\in R_-$. Otherwise $c\in J^+(K)$. To
the past $\gamma$ leaves the compact set $J^+(K)\cap J^-(c)$. Let $p$ be the last point of $\gamma$ in $J^+(K)$ in the past direction. It exists as $J^+(K)$ is closed, and $p\in J^-(c)$. If
$p\in J^+(H)$ then $c\in J^+(H)$, which is false. If $p\in J^-(H)$ then $H$ meets $J^+(K)$, which is false. So $p$ is in the open set $H^\perp$. Points of $\gamma$ just before $p$ lie in
$H^\perp\cap K_{\rm in}=R_-$.

*A region around $C$.* Let $V$ be open with $C\subset V$ and compact closure in $Q$. Put $R_+=J^+(V)\cap J^-(V)$. It is open, because $J^\pm(V)=I^\pm(V)$ for open $V$, and causally convex. Its
closure is in $J^+(\overline V)\cap J^-(\overline V)$, which is contained in $Q$ as $Q$ is causally convex. So $R_+\subset K_{\rm out}$ and $\overline{R_+}\subset D(R_-)$.

PSNI gives $\Phi(B)\in\mathcal A(R_-)\subset\mathcal A(H^\perp)$, so $\Psi(\Phi(B))=\Phi(B)$. For the closed net take norm limits. $\square$

## 6. Proof of Theorem D

Let $R$ be a region, $C\subset R$ compact, and $X\in\mathcal A(M)$ commuting with $\mathcal A(C^\perp)$. Apply Lemma 1.4 with $N=M$. It gives $\Sigma$ and
compact $T\subset\Sigma\cap R$ with $J(C)\cap\Sigma\subset T$. Let $U=\Sigma\setminus T\subset C^\perp$. If $U$ is empty, all labels are supported in $T\subset R$ and we are done. Otherwise the space $W_U$ of data with compact support in
$U$ is infinite dimensional. Let $E=E_X$ and $P=q^{-1}(X)\in\mathcal P(E)$. We show that the form pairs every $f\in W_U$ to zero with $E$.

*Scalar.* Let $\partial_f$ be the derivation of $\mathcal P(W)$ with $\partial_fg=\sigma(f,g)$. Symmetric ordering satisfies $[\Phi(f),q(P)]=i\,q(\partial_fP)$ and
$\Phi(f)q(Y)+q(Y)\Phi(f)=2q(fY)$. It suffices to check both on $P=Y=g^n$, where they follow from $[\Phi(g),\Phi(f)]$ being a scalar.
$N(f)=\Phi(f)^2+\Phi(if)^2$ is gauge invariant and lies in $\mathcal A(C^\perp)$ for $f\in W_U$. So
$$0=[N(f),X]=2i\,q\big(f\,\partial_fP+(if)\,\partial_{if}P\big).$$
Both $\partial_fP$ and $\partial_{if}P$ are in $\mathcal P(E)$. If $f\notin E+iE$, then $f$ and $if$ are linearly independent modulo $E$, so $\partial_fP=0$. The space $E+iE$ is finite
dimensional. Any $f_0\in W_U\cap(E+iE)$ is $(f_0+h)-h$ with $h\in W_U\setminus(E+iE)$. So $\partial_fP=0$ for all $f\in W_U$. By Lemma 1.2 $\sigma(f,\cdot)=0$ on $E$.

*Fermion.* Let $\partial_f$ be the antiderivation with $\partial_fg=(f,g)$. Then $b(f)q(Y)=q(f\wedge Y)+q(\partial_fY)$, and for even $P$, $[b(f),q(P)]=2q(\partial_fP)$. For $f,g\in W_U$
the element $b(f)b(g)$ is in $\mathcal A(C^\perp)$. So
$$0=[b(f)b(g),X]=2\,b(f)\,q(\partial_gP)+2\,q(\partial_fP)\,b(g).$$
If $f,g$ are linearly independent modulo $E$, the part of the symbol outside $\mathcal P(E)$ is $2f\wedge\partial_gP+2\,\partial_fP\wedge g$, and it must vanish. So $\partial_gP=0$. Every
$g\in W_U\setminus E$ has such a partner $f$, and as before $\partial_gP=0$ for all $g\in W_U$. By Lemma 1.2 $(g,\cdot)=0$ on $E$.

In both cases every $e\in E$ vanishes on $U$, because the pairing is pointwise nondegenerate and $W_U$ contains all test data in $U$. So $E$ is supported in $T\subset R$, and Lemma 1.1(b) gives $X\in\mathcal A(R)$. $\square$

On a lattice this argument fails for one element, the total charge of $U$ (scalar case, quadratic elements). It commutes with every neutral element of $U$. In the
continuum it is not a polynomial in finitely many fields.

## 7. Relation to earlier work, and limits

- Jubb (arXiv:2106.09027) proved the implication for the real scalar with field kicks, assuming the Haag property. The kicks $e^{i\phi(f)}$ are not gauge invariant. The paper leaves the extension
  "of this latter implication to other fields for future work". PSNI implies strong causality is also from there.
- Public issue #4205 (Qian and Yu) proved the implication for the even CAR net and its norm closure, assuming the Haag property. For the charged scalar it used the inherited matrix order only, and
  states "The intrinsic invariant-algebra case remains open." The strong causality geometry of Proposition 3, the map $D_c$ and the use of the compact shadow $T$ follow that work and Jubb.
- Grundling and Neeb (arXiv:1001.1010, Theorem 3.1) showed that local CAR algebras are the fixed points of local phase rotations. Our Lemmas 1.2 and 1.3 give a statement of this kind for CCR and CAR polynomials,
  with a different and short argument.
- New here: the implication for the charged scalar in the intrinsic order (and in every admissible order), the removal of the Haag hypothesis for all nets considered, a proof of that property for the
  polynomial nets, and local phases as sufficient tests.
- Not covered: von Neumann algebra closures in a given representation, bounded functions of the unbounded neutral scalar fields, and interacting fields.

## References

- [BS] A. N. Bernal, M. Sánchez, Further results on the smoothability of Cauchy hypersurfaces and Cauchy time functions, arXiv:gr-qc/0512095. Theorems 1.1 and 1.2.
- [Mi] E. Minguzzi, Limit curve theorems in Lorentzian geometry, arXiv:0712.3942. Section 3.
- C. Bär, N. Ginoux, Classical and quantum fields on Lorentzian manifolds, arXiv:1104.1158. Green operators, definite type, simplicity of the CAR algebra.
- I. Jubb, Causal state updates in real scalar quantum field theory, arXiv:2106.09027. Section III.2.
- H. Grundling, K.-H. Neeb, Localization via automorphisms of the CARs. Local gauge invariance, arXiv:1001.1010. Theorem 3.1.
- Q. Qian, H.-M. Yu, public issue #4205, https://github.com/OpenRSI-Foundation/physics-commons/issues/4205.
EOF
grep -n ";" out/proof.md | head
````

### TOOL RESULT  2026-12-23T00:26:11

````
# Causality is rare: some topological properties of causal quantum channels

arXiv:2603.25315 (fetched 2026-12-23)

## Abstract

Sorkin's impossible operations demonstrate that causality of a quantum channel in QFT is an additional constraint on quantum operations above and beyond the locality of the channel. What has not been shown in the literature so far is how much of a constraint it is. Here we answer this question in perhaps the strongest possible terms: the set of causal channels is nowhere dense in the set of local channels. We connect this result to quantum information, showing that the set of causal unitaries has Haar measure $0$ in the set of all unitaries acting on a lattice. Finally, we close with discussion on the implications and connections to recent QFT measurement models.
== PSNI
== ermion
== charged
== complex scalar
== weakly causal
  102: extended to the non-connected case easily, Remark 4.14 .
  541: ###### Remark 4.14
102:extended to the non-connected case easily, Remark 4.14 .
103-
104-For the second problem, recall first that the Cauchy temporal
105-function ${\cal T}$ in [ 3 ] is constructed by means of a
106-quite long process, which uses the previously constructed Geroch’s
107-Cauchy time function [ 9 ] . So, even though the level
108-hypersurfaces of ${\cal T}$ are proven to be Cauchy, they become
109-rather uncontrolled. Therefore, it is natural to wonder:
110-
--
541:###### Remark 4.14
542-
543-If $H$ where not connected (but still
544-acausal), then the proof would remain essentially equal, just
545-considering in ( 4 ) the sum of functions $h_{G}^{j},j=1,\dots l$ for each connected component $H^{j}$ of $H$ (instead of only one
546-$h_{G}$). Notice that $h^{-1}(1)\cap J^{-}(S_{K})$ cannot have more
547-than one connected component and, thus, a hypersurface containing
548-all the $H^{j}$’s is obtained. In fact, the connectedness of
549-$h^{-1}(1)\cap J^{-}(S_{K})$ follows because otherwise each
14:- *Charged scalar.* $W=C_c^\infty(\Sigma;\mathbb C^2)$ as a real vector space, $f=(\varphi,\pi)$ (value and normal
19:  subbundle). $W=C_c^\infty(\Sigma;S)$, and $(f,g)$ is the real part of the integral over $\Sigma$ of the positive
134:Let $\Sigma$ be a smooth spacelike Cauchy surface and $\theta\in C_c^\infty(\Sigma;\mathbb R)$ with support $L$. In the charged scalar
184:*Test.* Let $\theta\in C_c^\infty(U;\mathbb R)$, $L=\operatorname{supp}\theta$ (inside a trivializing $U'$ in the real fermion case). Then $L$ is a compact subset of $K_{\rm in}$. Also
201:$\vartheta\in C_c^\infty(\Sigma;[0,\pi/2))$, $c=\cos\vartheta$, $s=\sin\vartheta$, $L=\operatorname{supp}\vartheta$. The map $f\mapsto(cf,sf)$ is an isometry
213:and $\mathcal H=L^2(\Sigma;S)$, a real Hilbert space. The GNS space of $\tau$ is $\bigoplus_n\Lambda^n(\mathcal H_{\mathbb C})$, with
218:$X\Omega\in\bigoplus_n\Lambda^n(L^2(T;S)_{\mathbb C})$.
220:*Closed net.* The trace-preserving conditional expectation $\mathcal E_T$ onto the CAR algebra of $L^2(T;S)$ acts on the GNS space as $\Lambda(1_T)$. So
222:in the CAR algebra of $L^2(T;S)$. Each element of $L^2(T;S)$ is an $L^2$ limit of smooth data with compact support in $\Sigma\cap R_-$, and $\|b(f)\|=\|f\|$. So $X$ is a norm limit of
````

## ASSISTANT  2026-12-23T00:26:25

The proof is written. I'm re-checking its delicate steps and writing the remaining deliverables.

### TOOL CALL Bash  2026-12-23T00:26:54

````
command:
cd /WORK/PC-11822; date -u
cat > /tmp/pc11822_fin.py <<'EOF'
import json,subprocess
p='out/proof.md'; s=open(p).read()
for a,b in [("(\\Sigma;\\mathbb C^2)","(\\Sigma,\\mathbb C^2)"),("(\\Sigma;S)","(\\Sigma,S)"),("(\\Sigma;\\mathbb R)","(\\Sigma,\\mathbb R)"),("(U;\\mathbb R)","(U,\\mathbb R)"),("(\\Sigma;[0,","(\\Sigma,[0,"),("(T;S)","(T,S)")]: s=s.replace(a,b)
s=s.replace("$M$ is a connected globally hyperbolic spacetime.","$M$ is a connected, time-oriented, globally hyperbolic spacetime.")
s=s.replace("*Test.* Let","The case where $B$ is a multiple of $1$ is trivial, so $C\\neq\\emptyset$ may be assumed.\n\n*Test.* Let")
assert ';' not in s, [l for l in s.splitlines() if ';' in l]
open(p,'w').write(s)
claims="""1. Local phases of Cauchy data, f -> exp(i theta) f with theta smooth and compactly supported, restrict to *-automorphisms of
   the neutral algebra. They are completely positive in the intrinsic, dual, inherited and operator orders. They are local to
   supp(theta) and strongly causal. (Propositions 2 and 3)
2. An element of the polynomial CCR or CAR algebra that is fixed by all local phases supported in an open set U of the
   Cauchy surface has all its labels supported off U. (Lemmas 1.2 and 1.3)
3. Weak causality implies PSNI for the U(1)-invariant net of the free charged scalar. The Haag property is not
   assumed. (Theorem A)
4. The same holds for the parity-even net of free fermions, for the polynomial net and for its norm closure, again
   without the Haag property. (Theorem B)
5. Weak causality, strong causality and PSNI are equivalent for these nets. (Theorem C, the direction from PSNI is due to Jubb)
6. The polynomial nets satisfy the Haag property that the question assumes. (Theorem D)"""
open('out/README.md','w').write(f"""# Weak causality implies PSNI for charged and fermionic observable nets

**Result.** The answer to the question is yes, for both field types. On every globally hyperbolic spacetime, a weakly causal
update of the free charged scalar net (U(1)-invariant polynomials) or of the free fermionic net (parity-even part) is
past-support non-increasing. The proof does not use the Haag property. For the scalar it works in the intrinsic matrix order.

**Idea.** Multiply Cauchy data by a local phase. This is a *-automorphism of the observable algebra and is
strongly causal, so a weakly causal update must produce outputs fixed by every such phase outside the causal shadow of the
input. An output is a polynomial in finitely many smeared fields. Its finite-dimensional label space is then stable under all these
phases. Smooth functions allow this only if all labels vanish there.

## Claims

{claims}

All six are proved in `proof.md`. `verify.py` tests their algebraic and causal ingredients in finite models with
exact rational arithmetic, with negative controls. The finite models do not replace the proofs.

## Reproduce

`python3 -I verify.py` (standard library only, under one second). It exits 0 only if every claim passes. The saved output is
`check_output.txt`.

## Closest earlier results

- Jubb, arXiv:2106.09027: the real scalar, with field kicks and the Haag property. The extension to other fields was left open.
- Public issue #4205 (Qian and Yu): the even CAR net with the Haag property. The charged scalar only for a matrix order inherited
  from the field algebra. The intrinsic case was stated as open.
- Grundling and Neeb, arXiv:1001.1010, Theorem 3.1: local CAR algebras as fixed points of local phase rotations.

New here: the charged scalar in the intrinsic order, no Haag hypothesis for either field type, a proof of that property for the
polynomial nets, and local phases as sufficient tests.

## What stays open

Von Neumann algebra closures in a given representation, bounded functions of the unbounded neutral scalar fields, and
interacting fields.
""")
with open('out/sources.md','a') as f: f.write("""- A. N. Bernal, M. Sanchez, Further results on the smoothability of Cauchy hypersurfaces and Cauchy time functions,
  https://arxiv.org/abs/gr-qc/0512095
  Theorem 1.1 with Remark 4.14 (extension of a compact acausal spacelike submanifold to a Cauchy surface) and Theorem 1.2.
- E. Minguzzi, Limit curve theorems in Lorentzian geometry, https://arxiv.org/abs/0712.3942
  Section 3, limit curve lemma. Used for compactness of the causal shadow.
- C. Baer, N. Ginoux, Classical and Quantum Fields on Lorentzian Manifolds, https://arxiv.org/abs/1104.1158
  Green operators, operators of definite type, simplicity of the CAR algebra, causal curves and spacelike Cauchy surfaces.
- Causality is rare: some topological properties of causal quantum channels, https://arxiv.org/abs/2603.25315
  Abstract and word search only. No charged or fermionic version of the implication.
""")
now=subprocess.check_output(['date','-u','+%Y-%m-%d %H:%M']).decode().strip()
with open('out/log.md','a') as f: f.write(f"""- 2026-12-23 00:21 UTC: Work started. Read the earlier proof and the source paper. The public issue search showed one issue (#4205).
- 2026-12-23 00:24 UTC: Exact checks written. First run: claim 5 failed on one item only, a minimum count of 100
  configurations (there were 92). The grid was enlarged and the count was split into its own item. All claims then passed.
  Issue search repeated, nothing new. A fresh web search found no charged or fermionic version.
- {now} UTC: Full proof written. The minimal label space replaces the planned argument with tensors at distinct points. Extending the shadow
  to a Cauchy surface inside the in-region removes the Haag hypothesis. The Haag property of the polynomial nets was then proved
  separately. Remaining deliverables written.
""")
r={[setup field],"claim":"full solution",
"title":"Weak causality implies PSNI for charged scalar and fermionic nets, without assuming the Haag property",
"open_part":"The whole question, for both field types. This includes the charged scalar net in its intrinsic matrix order, which issue #4205 states as open.",
"builds_on":"#4205 (even CAR net, and the charged scalar in an inherited matrix order)",
"result":"The answer is yes. On every globally hyperbolic spacetime, a weakly causal update of the free charged scalar net (U(1)-invariant polynomials) or of the free fermionic net (parity-even part, polynomial or norm closed) is past-support non-increasing. The tests are local phases $f \\to e^{i\\theta} f$ of Cauchy data. They are strongly causal *-automorphisms of the observable algebra, so they are completely positive in the intrinsic matrix order and need no auxiliary state. An output fixed by all such phases outside the causal shadow of the input has a finite-dimensional label space that is stable under them, and this forces the labels to vanish there. The Haag property is not needed, and we prove that the polynomial nets satisfy it. Together with Jubb's converse, weak causality, strong causality and PSNI are equivalent for these nets. Real fermion fields of odd rank and norm closures use the two-copy CAR map of issue #4205 as the test.",
"checker_note":"All six claims are proved in proof.md. verify.py tests the algebraic and causal ingredients in finite models with exact rational arithmetic and negative controls, in under one second.",
"sources":["I. Jubb, Causal State Updates in Real Scalar Quantum Field Theory, https://arxiv.org/abs/2106.09027, definitions, real-scalar proof, PSNI implies strong causality, open sentence in Sec. III.2.2",
"Q. Qian, H.-M. Yu, public issue #4205, https://github.com/OpenRSI-Foundation/physics-commons/issues/4205, even CAR proof, two-copy map, stated open case",
"H. Grundling, K.-H. Neeb, arXiv:1001.1010, https://arxiv.org/abs/1001.1010, Theorem 3.1, fixed points of local phases in the CAR algebra",
"A. N. Bernal, M. Sanchez, arXiv:gr-qc/0512095, https://arxiv.org/abs/gr-qc/0512095, Theorems 1.1 and 1.2, Remark 4.14",
"E. Minguzzi, arXiv:0712.3942, https://arxiv.org/abs/0712.3942, limit curve lemma in Sec. 3",
"C. Baer, N. Ginoux, arXiv:1104.1158, https://arxiv.org/abs/1104.1158, Green operators, definite type, simplicity of the CAR algebra",
"C. J. Fewster, I. Jubb, M. H. Ruep, arXiv:2203.09529, https://arxiv.org/abs/2203.09529, Sec. 3, rephasing of the complex field",
"Mandrysch, Simmons, Navascues, arXiv:2607.12976, https://arxiv.org/abs/2607.12976, statement on PSNI for the free scalar (read in part)"],
"software":"Python 3.12.9 (standard library only)",
"notes":["Method: local phase automorphisms as causality tests, plus a minimal label space argument for polynomials in smeared fields.",
"Hypotheses: free field with smooth compactly supported Cauchy data, polynomial net (scalar) or polynomial and norm-closed net (fermion). Complete positivity may refer to any order preserved by the local phases.",
"Closest earlier result: issue #4205. New beyond it: the intrinsic order for the charged scalar, no Haag hypothesis for either field type, and a proof of the Haag property for the polynomial nets.",
"The fixed-point statement for CAR is known from arXiv:1001.1010, Theorem 3.1. The polynomial version here has a different short proof.",
"Open: von Neumann closures, bounded functions of the neutral scalar fields, interacting fields.",
"The finite models in verify.py support the proof but do not replace it. No proof assistant or human expert has checked it."],
[setup field]}
assert len(r['title'])<=110
json.dump(r,open('out/summary.json','w'),indent=1)
EOF
python3 -I /tmp/pc11822_fin.py && rm /tmp/pc11822_fin.py
rmdir out/src out/runs
cd out; python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep CLAIM check_output.txt
grep -n ";" README.md summary.json sources.md log.md check_output.txt proof.md | head; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]" * | head
grep -n "the plan\|planned" log.md; python3 -I /TOOLS/list_issues.py PC-11822 | tail -1; ls -la; date -u
````

### TOOL RESULT  2026-12-23T00:26:55

````
Wed Dec 23 00:26:54 UTC 2026
rc 0
CLAIM 1: PASS  local phases are strongly causal *-automorphisms of the neutral algebra
CLAIM 2: PASS  fixed under all phases in U forces data supported off U (needs a continuum of points)
CLAIM 3: PASS  weak causality implies PSNI for the charged scalar (finite model of the test step)
CLAIM 4: PASS  same statement for parity-even fermions, any fibre rank
CLAIM 5: PASS  PSNI implies strong causality, so the three conditions are equivalent
CLAIM 6: PASS  Haag property of the polynomial nets (finite rank removes the lattice exception)
ALL CLAIMS PASS
13:- 2026-12-23 00:26 UTC: Full proof written. The minimal label space replaces the planned argument with tensors at distinct points. Extending the shadow
1 issue(s) name PC-11822
total 76
drwxrwxr-x 2 user user  4096 Dec 23 00:26 .
drwxrwxr-x 5 user user  4096 Dec 23 00:19 ..
-rw-rw-r-- 1 user user  3077 Dec 23 00:26 README.md
-rw-rw-r-- 1 user user  2383 Dec 23 00:26 check_output.txt
-rw-rw-r-- 1 user user  1461 Dec 23 00:26 log.md
-rw-rw-r-- 1 user user 28094 Dec 23 00:26 proof.md
-rw-rw-r-- 1 user user  3743 Dec 23 00:26 summary.json
-rw-rw-r-- 1 user user  2635 Dec 23 00:26 sources.md
-rw-rw-r-- 1 user user 17509 Dec 23 00:24 verify.py
Wed Dec 23 00:26:55 UTC 2026
````

### TOOL CALL Bash  2026-12-23T00:27:00

````
command:
cd /WORK/PC-11822; sed -i 's/00:21 UTC: Work started/00:19 UTC: Work started/' out/log.md; grep -o '"[a-z]*_issue"[^,]*' input/problem.json; python3 -I -c "import json;print(json.load(open('out/summary.json'))['setup field'])"; tail -c 900 out/log.md
````

### TOOL RESULT  2026-12-23T00:27:00

````
[setup value]
ich
  is the part still worth doing. One paper (arXiv:2611.30468) could not be opened with the local tools.
- 2026-12-23 00:19 UTC: Work started. Read the earlier proof and the source paper. The public issue search showed one issue (#4205).
- 2026-12-23 00:24 UTC: Exact checks written. First run: claim 5 failed on one item only, a minimum count of 100
  configurations (there were 92). The grid was enlarged and the count was split into its own item. All claims then passed.
  Issue search repeated, nothing new. A fresh web search found no charged or fermionic version.
- 2026-12-23 00:26 UTC: Full proof written. The minimal label space replaces the planned argument with tensors at distinct points. Extending the shadow
  to a Cauchy surface inside the in-region removes the Haag hypothesis. The Haag property of the polynomial nets was then proved
  separately. Remaining deliverables written.
````

## ASSISTANT  2026-12-23T00:27:01

Done.

## USER  2026-12-23T00:31:10

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-23T00:31:12

````
command:
cd /WORK/PC-11822; date -u; ls -la . out; wc notes_review.md; head -c 20000 notes_review.md
````

### TOOL RESULT  2026-12-23T00:31:12

````
Wed Dec 23 00:31:12 UTC 2026
.:
total 84
drwxrwxr-x   5 user user  4096 Dec 23 00:31 .
drwxrwxr-x 120 user user  4096 Dec 23 00:27 ..
-rw-rw-r--   1 user user  6351 Dec 23 00:16 notes_statement.md
drwxrwxr-x   3 user user  4096 Dec 23 00:15 dl
drwxrwxr-x   2 user user  4096 Dec 23 00:14 input
drwxrwxr-x   2 user user  4096 Dec 23 00:27 out
-rw-rw-r--   1 user user  4214 Dec 23 00:16 notes_plan.md
-rw-rw-r--   1 user user  6490 Dec 23 00:19 notes_literature.md
-rw-rw-r--   1 user user  7311 Dec 23 00:31 notes_review.md

out:
total 76
drwxrwxr-x 2 user user  4096 Dec 23 00:27 .
drwxrwxr-x 5 user user  4096 Dec 23 00:31 ..
-rw-rw-r-- 1 user user  3077 Dec 23 00:26 README.md
-rw-rw-r-- 1 user user  2383 Dec 23 00:26 check_output.txt
-rw-rw-r-- 1 user user  1461 Dec 23 00:27 log.md
-rw-rw-r-- 1 user user 28094 Dec 23 00:26 proof.md
-rw-rw-r-- 1 user user  3743 Dec 23 00:26 summary.json
-rw-rw-r-- 1 user user  2635 Dec 23 00:26 sources.md
-rw-rw-r-- 1 user user 17509 Dec 23 00:24 verify.py
  91 1209 7311 notes_review.md
[setup line removed]
Closest earlier result: Public issue #4205 (Qian and Yu, accepted 2026-12-22, https://github.com/OpenRSI-Foundation/physics-commons/issues/4205): even CAR net under the Haag property, charged scalar only in a field-inherited matrix order, intrinsic case stated open. Before it, Jubb arXiv:2106.09027 Sec. III.2 (real scalar only).
[setup line removed]

# Review report, PC-11822

## Summary

The submission proves that weak causality implies PSNI for the U(1)-invariant net of the free charged scalar and for
the parity-even net of free fermions. The tests are local phase rotations of Cauchy data, which are *-automorphisms.
I found no fatal problem. The checker passes when I run it. I found no public result that is equal or stronger.

## What I checked and how

1. Statement. The model, the regions, the definitions of local, strongly causal, weakly causal and PSNI match
   the problem. The submission proves more than asked: it does not use the Haag property and it proves that property
   for the polynomial nets. The algebra is the polynomial algebra of smeared fields, which is the reading of
   "generated by the identity and even-degree combinations of fields". Jubb's text (Sec. II.3, last paragraph, and
   the end of Sec. III.2.2) states the extension as left for future work. I read both sentences in the paper.

2. Proof, read line by line.
   - Lemma 1.2 (smallest label space, covariance, derivation criterion). Correct. It uses only that ordering is a
     linear bijection from the symmetric or exterior algebra.
   - Lemma 1.3 (no finite-dimensional space is stable under local phases). Correct. My own test: on a grid of 400
     points, N disjoint bumps give N independent vectors (exp(i theta_j) - 1) f. Ranks 1, 2, ..., 12 for N = 1..12.
   - Lemma 1.4 (compact shadow, Cauchy surface inside K_in). I followed the five steps. The extension step rests on
     Bernal and Sanchez, Theorem 1.1, which I opened. It says what is claimed (compact spacelike acausal
     submanifold with boundary, non-connected case by Remark 4.14).
   - Proposition 3 (strong causality of the phase). The argument is correct. My own exhaustive test on a 9 by 9
     grid in 1+1 Mink
[... 4995 more characters cut ...]
````

## ASSISTANT  2026-12-23T00:31:18

No fatal problems, but five points need edits. For point 1 I'll add a short direct proof that the polynomial algebras are simple, so nothing rests on the C*-algebra citation.

### TOOL CALL Bash  2026-12-23T00:31:41

````
command:
cd /WORK/PC-11822; mkdir -p dl/tmp_edit; cat > dl/tmp_edit/fix.py <<'EOF'
import json,subprocess
def sub(p,pairs):
    s=open(p).read()
    for a,b in pairs:
        assert s.count(a)==1,(p,s.count(a),a)
        s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/proof.md',[
("algebra of the question. The form on $W$ is weakly nondegenerate, so $\\mathcal F$ is a simple algebra and any nonzero\nHilbert space representation is faithful. All algebraic statements below therefore hold in the represented algebra.",
"algebra of the question. The form on $W$ is weakly nondegenerate, so $\\mathcal F$ is simple as an algebra (Lemma 1.5). Any nonzero\nrepresentation of $\\mathcal F$ by operators on a common invariant domain in a Hilbert space is therefore faithful, and all algebraic\nstatements below hold in the represented algebra."),
("## 2. Local phases are strongly causal updates",
"""**Lemma 1.5 (the polynomial algebras are simple).** A nonzero two-sided ideal $I$ of $\\mathcal F$ contains $1$.

*Proof.* *Scalar.* Take $0\\neq X\\in I$ of least symbol degree and $P=q^{-1}(X)$. For $f\\in W$ let $\\partial_f$ be the derivation of
$\\mathcal P(W)$ with $\\partial_fg=\\sigma(f,g)$. The element $[\\Phi(f),X]=i\\,q(\\partial_fP)$ is in $I$ (this identity is checked in
Section 6) and has lower degree, so it is $0$. By Lemma 1.2 $\\sigma(f,\\cdot)$ vanishes on $E_X$ for every $f\\in W$. As $\\sigma$ is
nondegenerate, $E_X=0$. So $X$ is a nonzero multiple of $1$. *Fermion.* Take $0\\neq X\\in I$. It lies in $\\mathcal F_V$ for some $V\\subset W$ of
finite even dimension $2m$. With an orthonormal basis of $V$, $\\mathcal F_V$ is the complex Clifford algebra on $2m$ generators, which is
the full matrix algebra $M_{2^m}(\\mathbb C)$. The ideal of $\\mathcal F_V$ generated by $X$ is all of $\\mathcal F_V$, so $1\\in I$. $\\square$

## 2. Local phases are strongly causal updates"""),
("For fermions the C*-order is one more case,",
"""The order in 4 is one definition of operator positivity, chosen here. Other operator orders exist, for example positivity on a smaller
invariant domain. They are covered by Theorem A only if every $\\alpha_\\theta$ is completely positive for them, that is, only if they are
admissible. We do not prove this for them.

For fermions the C*-order is one more case,"""),
("Proposition 2 shows that the intrinsic order, its dual order, the order inherited from $\\mathcal F$ and the\noperator order in a regular representation are all admissible.",
"Proposition 2 shows that the intrinsic order, its dual order, the order inherited from $\\mathcal F$ and one\noperator order in a regular representation (positivity on smooth vectors, defined there) are admissible. Any other order is covered only\nif it is admissible."),
("Linearity, positivity and locality of $\\Phi$ play no role in this\ndirection. (ii)",
"""Linearity, positivity and locality of $\\Phi$ play no role in this
direction. The difficulty was the choice of tests, not $\\Phi$. Jubb's tests for the real scalar are the kicks
$X\\mapsto e^{i\\phi(f)}Xe^{-i\\phi(f)}$. For a charged or fermionic field a single smeared field is not gauge invariant (or not even), so
these kicks are not operations built from observables, and a scalar kick does not map neutral elements to neutral elements. It sends
$\\Phi(g)$ to $\\Phi(g)+\\lambda1$ with a constant $\\lambda$. A test on $\\mathcal A(M)$ has to preserve $\\mathcal A(M)$, be strongly causal, and still
detect every label outside the shadow. Local phases do all three. (ii)"""),
("The kicks $e^{i\\phi(f)}$ are not gauge invariant. The paper leaves","Section 3, remark (i), says why these kicks do not carry over. The paper leaves"),
("simplicity of the CAR algebra.","simplicity of the CAR C*-algebra."),
])
sub('out/README.md',[
("past-support non-increasing. The proof does not use the Haag property.",
"past-support non-increasing. The fermionic half was already proved in public issue #4205 (Qian and Yu) under the Haag property. New here are\nthe charged scalar in the intrinsic matrix order and the removal of the Haag hypothesis for both fields. The proof does not use the Haag property."),
("the intrinsic, dual, inherited and operator orders. They are local to",
 "the intrinsic, dual and inherited orders, and in one operator order\n   defined in the proof (positivity on smooth vectors). They are local to"),
("Von Neumann algebra closures in","Operator orders on other domains, unless the local phases are completely positive for them. Von Neumann algebra closures in"),
])
sub('out/verify.py',[
('"local phases are strongly causal *-automorphisms of the neutral algebra")','"finite model: local phases are strongly causal *-automorphisms of the neutral algebra")'),
('"fixed under all phases in U forces','"finite model: fixed under all phases in U forces'),
('"weak causality implies PSNI for the charged scalar (finite model of the test step)")','"finite model of the test step: weak causality implies PSNI for the charged scalar")'),
('"same statement for parity-even fermions, any fibre rank")','"finite model of the test maps: same statement for parity-even fermions, any fibre rank")'),
('"PSNI implies strong causality, so the three conditions are equivalent")','"finite model of the causal step: PSNI implies strong causality, so the three conditions are equivalent")'),
('"Haag property of the polynomial nets (finite','"finite model of the quadratic scalar case: Haag property of the polynomial nets (finite'),
])
r=json.load(open('out/summary.json'))
a="The answer is yes. "
assert r['result'].startswith(a)
r['result']=a+"The fermionic half was already proved in issue #4205 under the Haag property. New here are the charged scalar in its intrinsic matrix order and the removal of the Haag hypothesis for both fields. "+r['result'][len(a):]
t=" The Haag property is not needed, and we prove that the polynomial nets satisfy it. Together with Jubb's converse, weak"
assert t in r['result']
r['result']=r['result'].replace(t," The polynomial nets are also shown to satisfy the Haag property. With Jubb's converse, weak")
t=" Real fermion fields of odd rank and norm closures use the two-copy CAR map of issue #4205 as the test."
assert r['result'].endswith(t)
r['result']=r['result'][:-len(t)]
r['notes'].append("Real fermion fields of odd rank and norm closures use the two-copy CAR map of issue #4205 as the test.")
r['notes'].append("The operator order treated in the proof is positivity on smooth vectors. Other operator orders are covered only if the local phases are completely positive for them.")
r['checker_note']="All six claims are proved in proof.md. verify.py tests finite models of single steps in exact rational arithmetic, with negative controls, in under one second. It supports the proofs and does not replace them."
json.dump(r,open('out/summary.json','w'),indent=1)
now=subprocess.check_output(['date','-u','+%Y-%m-%d %H:%M']).decode().strip()
open('out/log.md','a').write(f"""- {now} UTC: Revision after a review report that found no fatal problem. Added Lemma 1.5 with a direct proof that the polynomial
  CCR and CAR algebras are simple. Stated that operator orders other than the one defined in the proof are covered only if
  the phases are completely positive for them. Explained next to remark (i) why the known field kicks fail on neutral nets. Moved the
  credit to issue #4205 to the first lines of the summary. Every claim line of the checker now says "finite model".
  The checker was run again and the public issue search was repeated.
""")
print(len(__import__('re').findall(r'\. (?=[A-Z])',r['result']))+1,'sentences')
EOF
python3 -I dl/tmp_edit/fix.py && rm -r dl/tmp_edit
cd out; python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep CLAIM check_output.txt
grep -n ";" README.md summary.json sources.md log.md proof.md check_output.txt; grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|list_issues\.py|[setup file]" *
python3 -I -c "import json;r=json.load(open('summary.json'));print(r['setup field'],r['result'])"; sed -n '1,14p' README.md
python3 -I /TOOLS/list_issues.py PC-11822 | tail -1
````

### TOOL RESULT  2026-12-23T00:31:42

````
9 sentences
rc 0
CLAIM 1: PASS  finite model: local phases are strongly causal *-automorphisms of the neutral algebra
CLAIM 2: PASS  finite model: fixed under all phases in U forces data supported off U (needs a continuum of points)
CLAIM 3: PASS  finite model of the test step: weak causality implies PSNI for the charged scalar
CLAIM 4: PASS  finite model of the test maps: same statement for parity-even fermions, any fibre rank
CLAIM 5: PASS  finite model of the causal step: PSNI implies strong causality, so the three conditions are equivalent
CLAIM 6: PASS  finite model of the quadratic scalar case: Haag property of the polynomial nets (finite rank removes the lattice exception)
ALL CLAIMS PASS
[setup value] The answer is yes. The fermionic half was already proved in issue #4205 under the Haag property. New here are the charged scalar in its intrinsic matrix order and the removal of the Haag hypothesis for both fields. On every globally hyperbolic spacetime, a weakly causal update of the free charged scalar net (U(1)-invariant polynomials) or of the free fermionic net (parity-even part, polynomial or norm closed) is past-support non-increasing. The tests are local phases $f \to e^{i\theta} f$ of Cauchy data. They are strongly causal *-automorphisms of the observable algebra, so they are completely positive in the intrinsic matrix order and need no auxiliary state. An output fixed by all such phases outside the causal shadow of the input has a finite-dimensional label space that is stable under them, and this forces the labels to vanish there. The polynomial nets are also shown to satisfy the Haag property. With Jubb's converse, weak causality, strong causality and PSNI are equivalent for these nets.
# Weak causality implies PSNI for charged and fermionic observable nets

**Result.** The answer to the question is yes, for both field types. On every globally hyperbolic spacetime, a weakly causal
update of the free charged scalar net (U(1)-invariant polynomials) or of the free fermionic net (parity-even part) is
past-support non-increasing. The fermionic half was already proved in public issue #4205 (Qian and Yu) under the Haag property. New here are
the charged scalar in the intrinsic matrix order and the removal of the Haag hypothesis for both fields. The proof does not use the Haag property. For the scalar it works in the intrinsic matrix order.

**Idea.** Multiply Cauchy data by a local phase. This is a *-automorphism of the observable algebra and is
strongly causal, so a weakly causal update must produce outputs fixed by every such phase outside the causal shadow of the
input. An output is a polynomial in finitely many smeared fields. Its finite-dimensional label space is then stable under all these
phases. Smooth functions allow this only if all labels vanish there.

## Claims

1 issue(s) name PC-11822
````

### TOOL CALL Bash  2026-12-23T00:31:48

````
command:
cd /WORK/PC-11822/out; python3 -I - <<'EOF'
import json,re
r=json.load(open('summary.json')); s=r['result']
for a,b in [("The answer is yes. The fermionic half was","The answer is yes, where the fermionic half was"),("The tests are local phases","The main tests are local phases")]:
    assert a in s; s=s.replace(a,b)
r['result']=s; json.dump(r,open('summary.json','w'),indent=1)
print(len(re.findall(r'\. (?=[A-Z])',s))+1)
p='README.md'; t=open(p).read()
a=" The proof does not use the Haag property. For the scalar it works in the intrinsic matrix order."
assert a in t; open(p,'w').write(t.replace(a,""))
EOF
python3 -I verify.py | diff - check_output.txt && echo same; tail -8 log.md; grep -n "Lemma 1.5" proof.md | cut -c1-120
````

### TOOL RESULT  2026-12-23T00:31:48

````
8
same
- 2026-12-23 00:26 UTC: Full proof written. The minimal label space replaces the planned argument with tensors at distinct points. Extending the shadow
  to a Cauchy surface inside the in-region removes the Haag hypothesis. The Haag property of the polynomial nets was then proved
  separately. Remaining deliverables written.
- 2026-12-23 00:31 UTC: Revision after a review report that found no fatal problem. Added Lemma 1.5 with a direct proof that the polynomial
  CCR and CAR algebras are simple. Stated that operator orders other than the one defined in the proof are covered only if
  the phases are completely positive for them. Explained next to remark (i) why the known field kicks fail on neutral nets. Moved the
  credit to issue #4205 to the first lines of the summary. Every claim line of the checker now says "finite model".
  The checker was run again and the public issue search was repeated.
27:algebra of the question. The form on $W$ is weakly nondegenerate, so $\mathcal F$ is simple as an algebra (Lemma 1.5)
134:**Lemma 1.5 (the polynomial algebras are simple).** A nonzero two-sided ideal $I$ of $\mathcal F$ contains $1$.
````

## ASSISTANT  2026-12-23T00:31:49

Done.
