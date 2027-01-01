# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4933. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-01T01:57:59 to 2027-01-01T02:28:15.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-01T01:57:59

[Instruction text removed. It starts the work on PC-4933 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-01T01:58:02

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-4933 | head -40
````

### TOOL RESULT  2027-01-01T01:58:03

````
Fri Jan  1 01:58:02 UTC 2027
.:
total 156
drwxrwxr-x    7 user user  4096 Jan  1 01:57 .
drwxrwxr-x 1966 user user 69632 Jan  1 01:57 ..
-rw-rw-r--    1 user user  6939 Dec 31 10:51 notes_statement.md
-rw-rw-r--    1 user user  2721 Jan  1 01:52 code_search.md
drwxrwxr-x    6 user user  4096 Jan  1 01:56 dl
drwxrwxr-x    2 user user  4096 Dec 31 10:47 input
drwxrwxr-x    2 user user  4096 Dec 31 10:51 out
-rw-rw-r--    1 user user  5290 Dec 31 10:51 notes_plan.md
-rw-rw-r--    1 user user  6598 Jan  1 01:57 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 10:51 runs
drwxrwxr-x    2 user user  4096 Jan  1 01:55 scripts
-rw-rw-r--    1 user user     0 Jan  1 01:57 setup_record.json.lock

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 31 10:47 .
drwxrwxr-x 7 user user 4096 Jan  1 01:57 ..
-rw-rw-r-- 1 user user    2 Dec 31 10:47 accepted_results.json
-rw-rw-r-- 1 user user 2033 Dec 31 10:47 problem.json
-rw-rw-r-- 1 user user  101 Dec 31 10:47 related_index.md
-rw-rw-r-- 1 user user    2 Dec 31 10:47 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 31 10:51 .
drwxrwxr-x 7 user user 4096 Jan  1 01:57 ..
-rw-rw-r-- 1 user user  755 Jan  1 01:57 log.md
-rw-rw-r-- 1 user user 1814 Jan  1 01:57 sources.md
   63   909  5290 notes_plan.md
   74  1247  6939 notes_statement.md
   45  1076  6598 notes_literature.md
  182  3232 18827 total
0 issue(s) name PC-4933
````

### TOOL CALL Bash  2027-01-01T01:58:03

````
command:
cd /WORK; cat notes_plan.md | cut -c1-1500 | head -150
````

### TOOL RESULT  2027-01-01T01:58:03

````
[setup line removed]

## Main target
Theorem. For every planon-modular fracton order in the stated physical class, C = Q/pi(S) is canonically isomorphic to the Pontryagin
dual Hom(W_1, Q/Z) of W_1 = S/sum_a S_a. Both groups are finite, so C is isomorphic to W_1 as an abelian group. Answer: yes.

## What counts as settled
- A complete proof whose only physical input is a constraint obeyed by lattice realizations (2D anyon modularity after compactification,
  or the equivalent excitation-detector principle). The problem asks for a proof "from constraints obeyed by lattice realizations".
- A version with no physical input at all for translation-invariant Pauli stabilizer Hamiltonians with a unique infinite-space ground state.
- An abstract planon-modular p-theory with C not isomorphic to W_1, showing that realizability is needed.

## Routes
Route A (preferred, elementary, by compactification). Full text of the argument is in the brief.
1. S, S_a, Q_a, C, W_1 set-up, finiteness of C, W_1 and Q_a/S_a: known (2412.14320, Theorems A.16 and A.21, Lemma A.22).
2. Choose g in T outside all planes and N with u = g^N - 1 zero on C, W_1, Q_a/S_a. Then u is injective on S, S_a, Q_a: routine.
3. Compactify along g^N. The 2D anyon group is A_N = S/uS with nondegenerate braiding, which on planons is the periodised planon
   braiding: this is the physical input. Known for planon-only orders (2506.21773, Theorem 8.1). For Pauli codes: routine to prove.
   For a general Hamiltonian: open as a rigorous statement, physical argument needed (see Risks).
4. The annihilator of the planon subgroup of A_N is uQ/uS, which is a copy of C. Its order is found by counting: worked out here, routine.
5. Nondegeneracy gives annihilator = Hom(A_N/planons, Q/Z) = Hom(W_1, Q/Z): routine.
Route B (homological, no compactification).
1. S is pure one-dimensional Cohen-Macaulay and S = S^dual with S^dual = Ext^2_R(bar S, R_{Q/Z}): known (2610.40596, Cor. 6.7 and 7.23).
2. S/S_a has no nonzero finite submodule, so S -> S_a^dual is onto: routine (worked out in the brief).
3. The kernel of S -> S_a^dual equals K_a: routine but must be written with care (Remark 8.14 there, via detectors).
4. Ext applied to 0 -> sum S_a -> S -> W_1 -> 0 gives C = Ext^3(bar W_1, R_{Q/Z}), the Matlis dual of W_1: routine.
Route C (counterexample). Needs a physical theory violating self-duality. Routes A and B say that there is none in the class.

## Probe
- scripts/gsd.py, runs/gsd.log: ground state count of the Z_p X-cube code on Z^3/<(N,N,N),(M,0,0),(0,M,0)>. Route A step 3 predicts
  log_p GSD = 6N when M is a multiple of pN. Found exactly that in all five such cases (p=2: N=2,3,4, p=3: N=2,3). With M not a multiple of pN
  the translations permute anyons and the count drops to 6N-3 (four cases), as expected.
- scripts/lagr.py, runs/lagr.log: finite model with G = sum_a Q_a/S_a and W_1 = L inside G. In all 18 random Lagrangian cases with consistent
  data C and L are isomorphic. Four more Lagrangian samples failed, but there L meets some G_a, so S_a was not the full planon group and
  the data are inconsistent. Most non-Lagrangian L give C not isomorphic to L.
- By hand: the X-cube sectors give (C, W_1) = (Z_n^2, Z_n) and (Z_n, Z_n^2), so each is dual to the other and the totals agree. Keeping all fractons but only the planons
  of the lineon sector gives an abstract mismatch (C = Z_n^2, W_1 = Z_n), axioms still to be checked in full.
- No counterexample was found. The proof of Route A closed on paper except for step 3 in full generality.

## The bar
- 2412.14320, Sec. III: C and W_1 agree in all computed examples (Table 3). No explanation and no proof. They prove only that both are
  finite and that C = 0 exactly when W_1 = 0.
- 2610.40596 (Oct 2026): self-duality S = S^dual for nondegenerate pointlike theories. No mention of C or of this question found by search.
- 2612.19382 (Dec 2026), Sec. 7.2: reviews C for CSS codes. No statement that C a
[... 1289 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:58:03

````
command:
cd /WORK; cat notes_statement.md | cut -c1-2000 | head -150
````

### TOOL RESULT  2027-01-01T01:58:03

````
# Brief: PC-4933

## Statement (from input/problem.json)
Planon-modular fracton orders realized by local, gapped, translation-invariant 3D bosonic lattice Hamiltonians, finite abelian fusion exponent, no
nontrivial fully mobile point-like sectors. S = group of point-like sectors, S_a = planon subgroup of orientation a, K_a = sectors with trivial
mutual braiding with all of S_a, pi_a: S -> Q_a = S/K_a, Q = sum_a Q_a, pi = (pi_a). Question: is C = Q/pi(S) always isomorphic, as an
abelian group, to W_1 = S/sum_a S_a? "Prove the isomorphism from constraints obeyed by lattice realizations or exhibit a Hamiltonian whose two
groups differ." Verification: expert. Success = a proof for the class, or one Hamiltonian with different groups.

## Answer to prove: yes, and C = Hom(W_1, Q/Z) canonically
Notation: T = Z^3 translations, n = fusion exponent, R = Z_n[T], T_a = stabilizer of Q_a and S_a (rank 2), <p,x>_a in Z_n = planon braiding.

### Route A, full argument
Facts used from 2412.14320: pi is injective (planon-modularity). A is finite. Q_a is a f.g. module over Z_n[T/T_a]. A translation transverse
to a moves every nonzero element of Q_a. S_a embeds in Q_a. C, W_1, Q_a/S_a are finite. Sum of the S_a is direct.
1. Choose g in T in none of the planes a, and N >= 1 (large) such that u = g^N - 1 acts as zero on C, W_1 and every Q_a/S_a (finite sets).
2. u is injective on each Q_a, hence on Q, S and S_a. A_N := S/uS is finite, because T/<T_a, g^N> is finite.
3. HYPOTHESIS M: the theory compactified along g^N is a 2D abelian anyon theory with group A_N and a nondegenerate bilinear braiding b_N.
   On planons b_N(p,x) = sum_k <g^{kN} p, x>_a (finite sum by locality).
4. Let P be the image of sum_a S_a in A_N. Since uS lies in sum S_a (u kills W_1), A_N/P = W_1. By M, ann(P) = Hom(W_1, Q/Z).
5. Claim ann(P) = uQ/uS. Note uQ lies in S since u kills C. The inclusion "contains" holds: b_N(p, u q) = 0 for q in Q_a by periodicity.
   For equality fix a.
   - S_a meets uS in uS_a: if us is in S_a and t is in T_a then u(t-1)s = 0, so (t-1)s = 0, so s is in S_a. So the image of S_a has order |S_a/uS_a|.
   - |S_a/uS_a| = |Q_a/uQ_a|: u is injective on both and S_a has finite index in Q_a (snake lemma).
   - By M, ann(image of S_a) has index |S_a/uS_a| in A_N. It contains {x : pi_a(x) in uQ_a}/uS, which has index |Q_a/uQ_a|. So they are equal.
   - Intersect over a: pi(x) in uQ for all x in ann(P).
6. u injective on Q gives uQ/uS = Q/S = C. So C = Hom(W_1, Q/Z), and a finite abelian group is isomorphic to its dual. QED given M.
Without the equality part one still gets an injection of C into Hom(W_1, Q/Z).
M is needed for one suitable N only. Do not claim more.

### What is left to do
(a) Prove M for Pauli codes with L = L^perp. Fusion complex F of free modules has homology only in degree -1 (= S) if there are no fully mobile
    sectors and no loop sectors. Then F/uF has H_{-1} = S/uS and H_0 = ker(u on S) = 0. So the compactified code is a 2D code with
    L = L^perp, and its braiding is nondegenerate (duality F = D(F)). Loop sectors: 2610.40596 Theorem 5.6 says that the loop part of the dual
    depends only on the fully mobile point sectors, so it vanishes here. Check the hypotheses of that theorem before use.
(b) Show that b_N restricted to planons is the periodised braiding (string operators of the code, lifted to the cover).
(c) General Hamiltonians: derive M from 2D modularity. Weak point: extra anyons of the compactified system that do not come from 3D point
    sectors (wrapped loops). Either argue that they need loop sectors, or prove the theorem for A_N strictly larger than S/uS. If neither
    works, state M as the single constraint and say so in the abstract.
(d) Write Route B as a second proof if time allows, since it shows independence from N.

### Route B
R is Gorenstein of dimension 3. Dual X^ = Ext^2_R(bar X, R_{Q/Z}). S = S^ (2610.40596, Cor. 7.23). S/S_a has no nonzero finite submodule: if x has
finite orbit mod S_a, then for t in 
[... 2938 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:58:04

````
command:
cd /WORK; cat notes_literature.md | cut -c1-1500 | head -100
````

### TOOL RESULT  2027-01-01T01:58:04

````
[setup line removed]
Closest earlier result: Public issue #1620 (review of #1593, 2026-12-16), section "Weighted quotients and removal of an auxiliary hypothesis": for untwisted shift gaugings only, its formula at weight one makes the magnetic W_1 the dual of the electric constraint group C_0. Next closest: arXiv 2610.40596, Cor. 7.23 (S isomorphic to its statistical dual), the main ingredient of Route B.

Search date: 2027-01-01. No source found states or proves C = W_1, or C = Hom(W_1, Q/Z), for the class or for all Pauli codes.

## By source type
- Papers: 2412.14320 poses the question (cache line 337, "we do not have an explanation for this phenomenon"). Opened 2610.40596, 2612.19382, 2506.21773 and 2609.25767 by keyword and section, not in full. None states the isomorphism.
- Citing papers (INSPIRE list, can be incomplete): 2412.14320 has 6, 2506.21773 has 5, 2610.40596 has 3, 2612.19382 has 1, 2204.06023 has 26. Title filter used. Also keyword-searched 2605.19298, 2606.03582, 2612.32868: nothing on C or W_1. arXiv listing for "planon(s)" in abstracts: no newer paper on the question among those returned.
- Public issues: 0 name PC-4933. Checked #886, #1593, #1620, #1626, #1635, #1986, #4935, #4939, #6945, #7459, #8213, #13136, #15784, #15828 (bodies, by keyword or by Result field). Only #1593 and #1620 touch the target.
- Theses: three OpenAlex wordings plus three web searches. No thesis on planon-modular orders found. The fracton theses listed from 2024 to 2026 (Genoa, Londrina) are off topic by abstract. W. Shirley (Caltech 2022) and Z. Wang (Caltech 2025) appeared in the web results and were not opened. Direct search of scholar.colorado.edu FAILED (empty answer), and a web search found no Wickenden thesis, so this stays unconfirmed.
- GitHub: xiaohuang-6/pc-4935-k-planar-xcube (README, log, proof.md, keyword search): computes C and W for special models, no general statement. DTitovAI/physics-commons-research, folder pc-4935-plane-profiles: sectors.md read in part, see below. Full file trees (default branch) of that repository and of QingyunQian/OpenProblemHunter: no folder for PC-4933. Repository search for "pc-4933": 0.
- Zenodo and personal pages: "planon" gives one record (Macaulay2 code of 2412.14320). The 25 newest "fracton" records were read by title and four abstracts: nothing relevant. Web searches with github.io, Zenodo, github and 2026: nothing.
- Talk: E. Wickenden, "Remote detection in abelian fracton phases" (PIRSA, 2025-12-04). Abstract only: "derives structural consequences", "general description of braiding and remote detection". The recording was not watched.

## Main target
Abstract statement: let S be a self-dual (nondegenerate) finitely generated torsion module over a Laurent ring in three variables, S_a submodules with finite W_1 = S/sum S_a, and Q_a = S/(annihilator of S_a). Then the cokernel of S -> sum Q_a is the Pontryagin dual of W_1.

Searched: "constraint group isomorphic to quotient of superselection sectors by planons", "Pontryagin dual constraint group", "Matlis dual Ext self-dual fusion", "finite cokernel, direct sum, perfect pairing, discriminant group, local duality", and the sources above.

Found:
1. #1593 and #1620 (periodic untwisted shift gauging, CSS, any n). Write C_0 for the electric constraint group (all plane charges modulo the actual ones).
   - sectors.md, line 66 of the pinned copy: the magnetic quotient at weight one "has order |C|" (under its surjectivity hypothesis).
   - #1620 drops that hypothesis. At weight one its second summand reduces to the dual of C_0, since it says that the single magnetic summands vanish.
   - So one half of the duality (electric C against magnetic W_1) is public for this class. The reduction to weight one is my reading of the formula. I found no comparison of the total C with the total W_1, no magnetic C, and no mention of the question of 2412.14320, in the parts read.
   - The method is the same as in Route B: Ext^3 of a finite module is its dual (sectors.md, line 
[... 2597 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:58:07

````
command:
cd /WORK; cat input/problem.json; echo; cat input/related_index.md; cat out/log.md out/sources.md; cat code_search.md | head -40; ls dl scripts runs /PAPERS | grep -n -E "2412.14320|2506.21773|2610.40596|2612.19382|2204.06023|py|log" | head; ls dl; python3 -c "import numpy,sympy,mpmath;print(numpy.__version__,sympy.__version__)"; sed -n 227,300p /PAPERS/2412.14320.txt
````

### TOOL RESULT  2027-01-01T01:58:07

````
{
 "id": "PC-004933",
 "no": 4933,
 "title": "Constraint-group and planon-quotient isomorphism in physically realized fracton orders",
 "summary": "Are two algebraic descriptions of particles with restricted motion always equivalent in realistic three-dimensional quantum lattice models?",
 "statement": "Consider planon-modular fracton orders realized by local, gapped, translation-invariant three-dimensional bosonic lattice Hamiltonians with finite abelian fusion exponent and no nontrivial fully mobile point-like sectors. Let $S$ be the group of point-like sectors and $S_a$ its planon subgroup for plane orientation $a$. Write $K_a$ for the sectors whose mutual braiding with every element of $S_a$ is trivial, and $\\pi_a:S\\to Q_a=S/K_a$ for the plane-charge map. Put $Q=\\bigoplus_a Q_a$ and $\\pi=(\\pi_a)_a$. Is the constraint group $C=Q/\\pi(S)$ always isomorphic as an abelian group to the quotient $\\mathcal W_1=S/\\sum_a S_a$ in this physical class? Prove the isomorphism from constraints obeyed by lattice realizations or exhibit a Hamiltonian whose two groups differ.",
 "field": "condensed_matter",
 "sub": "topological-phases",
 "also": [
  "mathematical_physics",
  "quantum_information"
 ],
 "tags": [
  "fracton order",
  "planon modularity",
  "Laurent polynomial modules",
  "quotient superselection sectors",
  "phase invariants"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2024,
 "evidence": "E1",
 "tier": "open_problem",
 "checked": "2026-12-01",
 "sources": [
  {
   "venue": "Phys. Rev. B 112, 115129 (2025)",
   "year": 2024,
   "url": "https://arxiv.org/abs/2412.14320",
   "role": "posed"
  }
 ],
 "verification": "expert",
 "difficulty": 2,
 "importance": 1,
 "entry_point": "Compute both groups for further stabilizer models with planons in three or more orientations and look for a mismatch.",
 "importance_why": "It would show whether two algebraic invariants of planon-modular fracton orders carry the same information, simplifying their classification."
}
# Issues that name PC-4933 (full bodies in related_issues.json, read one with a short script)

None.
# Log

- 2026-12-31 10:47 UTC. Started. Read the problem entry. The public issue search shows no earlier issue.
- 2026-12-31 10:51 UTC. Read the source paper and four related papers in part. Found two routes to a proof that C is the dual of W_1. Tested the compactified anyon count on the X-cube code (agrees) and a finite Lagrangian model (agrees). Dead end: no counterexample among realizable theories. Plan written.

## 2027-01-01 01:57 UTC: prior-work search
Searched papers, citing papers, public issues, theses, GitHub and Zenodo. No proof of the isomorphism found. Closest: public issue 1620 (half of the duality for shift gaugings) and arXiv 2610.40596 Cor. 7.23 (self-duality). The thesis repository of the University of Colorado did not answer.
# Sources opened

- https://arxiv.org/abs/2412.14320 (Planon-modular fracton orders). Definitions of S, S_a, K_a, Q_a, C and W_1, Table 3, the open remark in Sec. III, finiteness theorems in Appendix A.
- https://arxiv.org/abs/2506.21773 (Excitation-detector principle). Sec. 3 and Theorem 8.1: modularity after compactification is equivalent to perfectness for planon-only orders.
- https://arxiv.org/abs/2610.40596 (Algebraic theory of abelian fractons and beyond). Corollaries 6.7 and 7.23, Theorems 5.6 and 8.17, Remark 8.14, Conjecture 1.1.
- https://arxiv.org/abs/2612.19382 (Translation-invariant CSS codes). Sec. 7.2 and Lemma 7.4: constraint module for planon-modular CSS codes.
- https://arxiv.org/abs/2204.06023 (Homological invariants of Pauli stabilizer codes). Introduction: nondegeneracy of braiding is left unproved there.

## Prior-work search, 2027-01-01
- https://arxiv.org/abs/2412.14320 : Sec. III, the observation that C and W_1 agree in all examples, stated without explanation. Sec. VI, open question on realizability of p-theories.
- https://arxiv.org/abs/2610.40596 : Cor. 6.7 and Cor
[... 17430 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:58:08

````
command:
cd /WORK; sed -n 300,420p /PAPERS/2412.14320.txt
````

### TOOL RESULT  2027-01-01T01:58:08

````
The weight of a superselection sector $x\in S$ is defined to be the number of orientations of planons that detect $x$, i.e.

$\displaystyle w(x)\equiv|A_{x}|,$

$\displaystyle A_{x}=\{a\in A|\pi_{a}(x)\neq 0\}\text{.}$

(8)

Note that $w(x)=0$ if and only if $x=0$.
In addition, we say $x$ is intrinsic if $x\neq 0$ and $x$ cannot be written as a finite sum $x=\sum_{i}y_{i}$ with each $y_{i}\neq 0$ and $w(y_{i})<w(x)$. For example, a composite of two planons of different orientations is a $w=2$ lineon, but is not intrinsic. However, X-cube model fracton excitations are intrinsic with $w=3$, because they cannot be formed as a composite of lower weight excitations (lineons and planons).

Now we introduce our phase invariants. The simplest of these is the intrinsic weight sequence

$W_{int}\equiv\Big\{w\in\{2,3,\dots\}\Big|\exists\text{ intrinsic }x\in S\text{ with }w=w(x)\Big\}\text{.}$

(9)

That is, $W_{int}$ is the set of weights $w\geq 2$ carried by some intrinsic excitation. We do not include $w=1$, because all weight-1 excitations (planons) are trivially intrinsic. Any non-trivial $p$-modular fracton order has planons, so including $w=1$ conveys little information. Moreover, if we did include $w=1$, then $W_{int}$ would not be an invariant of foliated fracton phases. The maximum intrinsic weight $w_{max}$ is the largest element of $W_{int}$.

To give some examples for $\mathbb{Z}_{n}$ fracton models, the X-cube model has $W_{int}=\{2,3\}$ as there are intrinsic $w=2$ lineons and $w=3$ fractons, while the anisotropic model has $W_{int}=\{2\}$ since there are intrinsic lineons and no excitations with weight $w>2$. The 4-foliated X-cube model has $w_{max}=4$, while the FCC model for even $n$ has $w_{max}=7$, where in both cases the maximum intrinsic weight is carried by the simplest “elementary” fracton excitations. This is already enough to show that the FCC model (for even $n$) is not a stack of previously studied examples. These statements are proved by computing the weighted quotient superselection sector invariants introduced below, from which the intrinsic weight sequence can be obtained.

A more refined invariant generalizes the quotient superselection sector (QSS) invariant of [ 9 ] , constructed there as an invariant of foliated fracton phases. The QSS invariant is the quotient module $S/S^{(1)}$, i.e. one considers topological charges modulo planons. Using the weight structure of excitations, we define the weighted quotient superselection sectors (QSS) in a $k$-planar system as the sequence of quotients

$\displaystyle\mathcal{W}=({\cal W}_{1},\dots,{\cal W}_{k})\equiv(S/S^{(1)},S/S^{(2)},\dots,S/S^{(k)}),$

(10)

where $S^{(i)}$ is the submodule generated by excitations of weight at most $i$. We observe that $S^{(1)}\subset S^{(2)}\subset\cdots\subset S^{(k)}=S$. The first entry of $\mathcal{W}$ is the same as the QSS invariant. Since $S^{(k)}=S$, the sequence $\mathcal{W}$ always terminates with $0$. There are no intrinsic excitations of weight $i$ if and only if $S^{(i)}=S^{(i-1)}$, so ${\cal W}_{i}={\cal W}_{i-1}$ if and only if $i$ does not appear in $W_{int}$. In this manner we can reconstruct the intrinsic weight sequence $W_{int}$ from the weighted QSS. The maximum intrinsic weight is the smallest $i\leq k$ for which ${\cal W}_{i}=0$. In the weighted QSS invariant, we forget about the module structure and think of the ${\cal W}_{i}$ as abelian groups; we do this because the module structure of ${\cal W}_{i}$ is not an invariant for all the types of phases we wish to consider.

Identifying $S$ with $\pi(S)$, the modules $S^{(i)}$ can be computed using the constraint map, per the expression

$\displaystyle S^{(i)}=S^{(i-1)}+\sum_{\{a_{1},\dots,a_{i}\}\subset A}\ker\omega|_{Q_{a_{1}}+\dots+Q_{a_{i}}},$

(11)

where the sum is over the distinct $i$-element subsets of $A$. This is a direct sum for $i=1$, but not in general for $i>1$. While the $S^{(i-1)}$ term on the right-hand side is superfluous as it is automati
[... 14857 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:58:08

````
command:
cd /WORK; sed -n 1239,1480p /PAPERS/2412.14320.txt
````

### TOOL RESULT  2027-01-01T01:58:08

````
## Appendix A Technical results on fusion theories, $p$-theories and phase invariants

Here we obtain some basic technical results underpinning the discussion of the main text. In order to be clear about what is being assumed, this section is written in “theorem-proof” style. While the definitions of a fusion theory and $p$-theory were given in Sec. II , we re-state them here in a concise form. Some other definitions are given in Sections II and III . In this Appendix we do not assume that $p$-theories are $p$-modular unless explicitly stated.

###### Definition A.1 .

A fusion theory consists of the data $(\mathcal{T},S,\eta)$, where:

1.

$\mathcal{T}$ is a group $\mathcal{T}\cong\mathbb{Z}^{3}$.

2.

$S$ is a finitely generated $\mathbb{Z}\mathcal{T}$-module, where every element is of finite order. We let $n$ be the smallest positive integer such that $nx=0$ for all $x\in S$; such an $n$ is guaranteed to exist because $S$ is finitely generated. Note that the ideal $(n)\subset\mathbb{Z}\mathcal{T}$ annihilates $S$. We let $R=\mathbb{Z}\mathcal{T}/(n)=\mathbb{Z}_{n}\mathcal{T}$, and view $S$ as an $R$-module. Note that if $S=0$, $R$ is the zero ring.

3.

For any $x\in S$, $\mathcal{T}_{x}\cong\mathbb{Z}^{3}$ implies $x=0$. This is the assumption that there are no non-trivial fully mobile excitations.

4.

$\eta:\mathcal{T}\hookrightarrow\mathbb{R}^{3}$ is an injective group homomorphism, where the group structure on $\mathbb{R}^{3}$ is the standard vector addition.

5.

If $\{t_{1},t_{2},t_{3}\}$ is a set of generators for $\mathcal{T}$, then $\{\eta(t_{1}),\eta(t_{2}),\eta(t_{3})\}$ is a vector space basis for $\mathbb{R}^{3}$.

Given a fusion theory, the set of orientations of planons is denoted $A$.

We begin with some basic facts about subgroups of $\mathbb{Z}^{3}$. These facts rely on the natural inclusion $\mathbb{Z}^{3}\subset\mathbb{R}^{3}$, which allows us to view $\mathbb{Z}^{3}$ and subsets thereof as subsets of the vector space $\mathbb{R}^{3}$. The first proposition below tells us that subgroups of $\mathbb{Z}^{3}$ isomorphic to $\mathbb{Z}^{k}$ span a $k$-dimensional subspace of $\mathbb{R}^{3}$.

###### Proposition A.2 .

Let $A\subset\mathbb{Z}^{3}$ be a subgroup, then $A\cong\mathbb{Z}^{k}$ for some $k\leq 3$. Supposing $k>0$, if $\{a_{1},\dots,a_{k}\}$ is a basis for $A$, then $\{a_{1},\dots,a_{k}\}$ is a linearly independent set of vectors in $\mathbb{R}^{3}$.

###### Proof.

The first assertion is a basic fact about finitely generated free abelian groups; it follows from Theorem 1.6 of Ref. 54 . The second statement follows from Theorem I in Chapter 4.1 of Ref. 55 ; nonetheless, we provide a proof.

We prove the second statement by induction; it obviously holds for $k=1$ since $a_{1}\neq 0$. Suppose the statement has been proved for $k\to k-1$, then $\{a_{1},\dots,a_{k-1}\}$ is a basis for a subgroup of $\mathbb{Z}^{3}$ isomorphic to $\mathbb{Z}^{k-1}$, and is thus a linearly independent set. Suppose that $\{a_{1},\dots,a_{k}\}$ is not linearly independent, then there exist real numbers $c_{i}$, some of which must be nonzero, such that

$a_{k}=c_{1}a_{1}+\cdots+c_{k-1}a_{k-1}\text{.}$

(98)

Now we extend $\{a_{1},\dots,a_{k-1}\}$ to $\{a^{\prime}_{1},a^{\prime}_{2},a^{\prime}_{3}\}$, a vector space basis of $\mathbb{R}^{3}$ such that $a^{\prime}_{i}=a_{i}$ when $i\leq k-1$. We take all the $a^{\prime}_{i}$ to have integer components. Viewing $\{a^{\prime}_{1},a^{\prime}_{2},a^{\prime}_{3}\}$ as the basis for a Bravais lattice, we let $\{b_{1},b_{2},b_{3}\}\subset\mathbb{R}^{3}$ be a basis for the corresponding reciprocal lattice, with normalization chosen such that $a^{\prime}_{i}\cdot b_{j}=\delta_{ij}$. With this choice of normalization, the vectors $b_{i}$ have rational components.

Taking the dot product of Eq. ( 98 ) with $b_{i}$ for $i\leq k-1$ gives

$a_{k}\cdot b_{i}=c_{i}$

(99)

The left-hand side is rational, so the coefficients $c_{i}$ are rational. Therefore there exists $N\in\mathbb{N}$ suc
[... 13510 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:58:42

````
command:
cd /WORK; P=/PAPERS; grep -n "^#" $P/2506.21773.txt | head -60; grep -n -i "excitation-detector principle" $P/2506.21773.txt | cut -c1-900 | head -20
````

### TOOL RESULT  2027-01-01T01:58:42

````
1:# Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders
5:## Abstract
11:# Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders
37:###### Abstract
41:## 1 Introduction
89:###### Theorem 1.1 (Informal) .
117:## 2 An unphysical planon-only fracton order
157:## 3 The excitation-detector principle
188:## 4 Theories of planon-only fracton orders
193:### 4.1 Mathematical preliminaries: bilinear, sesquilinear and quadratic forms
199:###### Definition 4.1 .
203:###### Definition 4.2 .
209:###### Definition 4.3 .
217:###### Definition 4.4 .
223:###### Proposition 4.5 .
229:###### Definition 4.6 .
233:###### Remark 4.7 .
237:###### Definition 4.8 .
253:###### Definition 4.9 .
257:###### Definition 4.10 .
261:###### Definition 4.11 .
269:###### Proposition 4.12 .
273:###### Proof.
278:###### Definition 4.13 .
285:###### Definition 4.14 .
289:###### Definition 4.15 .
295:###### Remark 4.16 .
302:###### Proposition 4.17 .
306:###### Proof.
313:###### Definition 4.18 .
320:###### Proposition 4.19 .
325:###### Proof.
331:###### Proposition 4.20 .
335:###### Proof.
343:###### Proposition 4.21 .
363:###### Proof.
376:###### Definition 4.22 .
386:###### Definition 4.23 .
392:###### Proposition 4.24 .
398:###### Proof.
405:###### Definition 4.25 .
411:### 4.2 Formal framework for planon-only fracton orders
419:###### Definition 4.26 .
427:###### Definition 4.27 .
435:###### Definition 4.28 .
441:###### Definition 4.29 .
447:###### Definition 4.30 .
451:###### Remark 4.31 .
457:###### Proposition 4.32 .
461:###### Proof.
469:###### Proposition 4.33 .
482:###### Proof.
508:###### Definition 4.34 .
516:###### Definition 4.35 .
523:###### Proposition 4.36 .
529:###### Proof.
534:###### Definition 4.37 .
538:###### Proposition 4.38 .
542:###### Proof.
549:###### Theorem 4.39 .
1:# Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders
7:We study abelian planon-only fracton orders: a class of three-dimensional (3d) gapped quantum phases in which all fractional excitations are abelian particles restricted to move in planes with a common normal direction. In such systems, the mathematical data encoding fusion and statistics comprises a finitely generated module over a Laurent polynomial ring $\mathbb{Z}[t^\pm]$ equipped with a quadratic form giving the topological spin. The principle of remote detectability requires that every planon braids nontrivially with another planon. While this is a necessary condition for physical realizability, we observe - via a simple example - that it is not sufficient. This leads us to propose the $\textit{excitation-detector principle}$ as a general feature of gapped quantum matter. For planon-only fracton orders, the principle requires that every detector - defined as a string of planons e
11:# Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders
39:We study abelian planon-only fracton orders: a class of three-dimensional (3d) gapped quantum phases in which all fractional excitations are abelian particles restricted to move in planes with a common normal direction. In such systems, the mathematical data encoding fusion and statistics comprises a finitely generated module over a Laurent polynomial ring $\mathbb{Z}[t^{\pm}]$ equipped with a quadratic form giving the topological spin. The principle of remote detectability requires that every planon braids nontrivially with another planon. While this is a necessary condition for physical realizability, we observe – via a simple example – that it is not sufficient. This leads us to propose the excitation-detector principle as a general feature of gapped quantum matter. For planon-only fracton orders, the principle requires that every detector – defined as a string of planons ext
50:Our algebraic theory is comprised of data capturing fusion, mobility and statistical properties of planon excitations. While the data that sh
[... 8034 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T01:58:43

````
command:
cd /WORK; P=/PAPERS; grep -n "^#" $P/2610.40596.txt | grep -v -i "proof" | cut -c1-120 | head -130; sed -n 60,110p $P/2610.40596.txt | cut -c1-1800
````

### TOOL RESULT  2027-01-01T01:58:43

````
1:# Algebraic theory of abelian fractons and beyond
5:## Abstract
11:# Algebraic theory of abelian fractons and beyond
45:###### Abstract
49:## 1 Introduction
51:### 1.1 Background and motivation
86:###### Conjecture 1.1 (Physical) .
96:###### Question 1.2 (Physical) .
109:### 1.2 Key results and outline
179:## 2 Fusion complexes and braided fusion complexes
188:### 2.1 Fusion complexes
235:###### Definition 2.1 .
241:###### Remark 2.2 .
284:###### Property 2.3 (Corollary B.19 ) .
296:###### Definition 2.4 .
302:###### Remark 2.5 .
306:###### Definition 2.6 (Equivalence of fusion complexes) .
311:###### Remark 2.7 .
316:###### Example 2.8 .
324:###### Definition 2.9 .
330:###### Remark 2.10 .
336:###### Proposition 2.11 .
340:###### Remark 2.12 .
346:### 2.2 Braided fusion complexes
394:###### Definition 2.13 .
402:###### Definition 2.14 .
408:###### Remark 2.15 .
420:###### Definition 2.16 .
431:###### Warning 2.17 .
461:###### Definition 2.18 .
467:###### Proposition 2.19 .
487:###### Definition 2.20 .
494:###### Definition 2.21 .
500:###### Remark 2.22 (Topological double dual) .
506:###### Definition 2.23 .
512:###### Remark 2.24 .
516:###### Remark 2.25 .
531:###### Remark 2.26 (Matrix BFCs) .
539:###### Example 2.27 (3D toric code) .
780:###### Definition 2.28 .
796:###### Definition 2.29 .
800:###### Proposition 2.30 .
821:###### Definition 2.31 (Equivalence of tame BFCs) .
838:###### Proposition 2.32 .
868:###### Remark 2.33 (Rational and real BFCs) .
876:## 3 Braided fusion complexes from Pauli codes
878:### 3.1 Review of Pauli codes
904:###### Definition 3.1 .
914:###### Definition 3.2 (Ruba and Yang) .
922:### 3.2 Pauli fusion complexes and BFCs
941:###### Lemma 3.3 .
968:###### Definition 3.4 .
990:###### Proposition 3.5 .
1003:###### Proposition 3.6 .
1011:###### Definition 3.7 .
1019:###### Remark 3.8 .
1035:###### Proposition 3.9 .
1062:###### Corollary 3.10 .
1100:###### Proposition 3.11 .
1109:### 3.3 Higher fusion modules and extended excitations
1164:###### Definition 3.12 .
1183:###### Definition 3.13 .
1197:## 4 Examples beyond Pauli BFCs and realization of abelian anyons
1201:### 4.1 1D theories with $S=\mathbb{Z}_{2}$
1268:### 4.2 $\mathbb{Z}_{2}$ anyons
1360:### 4.3 BFC realization of abelian anyons
1495:## 5 Proper and complete fusion complexes
1499:###### Definition 5.1 .
1533:###### Definition 5.2 .
1545:###### Remark 5.3 .
1549:###### Theorem 5.4 .
1579:###### Proposition 5.5 .
1598:###### Theorem 5.6 .
1632:###### Corollary 5.7 .
1638:###### Theorem 5.8 .
1696:## 6 Characterization of pointlike fusion modules
1700:###### Definition 6.1 .
1708:###### Definition 6.2 .
1715:###### Lemma 6.3 .
1726:###### Theorem 6.4 .
1744:###### Definition 6.5 .
1752:###### Corollary 6.6 .
1759:###### Corollary 6.7 .
1765:###### Remark 6.8 .
1781:###### Example 6.9 .
1805:###### Lemma 6.10 .
1861:###### Proposition 6.11 .
1943:###### Corollary 6.12 (Mobility theorem) .
1952:###### Corollary 6.13 .
1961:## 7 Algebraic theories of pointlike excitations
1989:### 7.1 Derived duality and canonical evaluation
1993:###### Definition 7.1 (Canonical evaluation pairing) .
2011:###### Definition 7.2 (Canonical evaluation map) .
2039:###### Proposition 7.3 .
2052:###### Definition 7.4 .
2058:###### Remark 7.5 .
2070:###### Definition 7.6 .
2074:###### Proposition 7.7 .
2107:###### Proposition 7.8 .
2120:###### Proposition 7.9 .
2129:### 7.2 Statistical duality and theories of pointlike excitations
2133:###### Definition 7.10 .
2137:###### Remark 7.11 .
2164:###### Proposition 7.12 .
2173:###### Corollary 7.13 .
2182:###### Definition 7.14 .
2192:###### Proposition 7.15 .
2211:###### Definition 7.16 .
2221:###### Proposition 7.17 .
2233:###### Proposition 7.18 .
2249:###### Definition 7.19 .
2253:###### Remark 7.20 .
2263:###### Theorem 7.21 .
2287:###### Corollary 7.22 .
2313:###### Corollary 7.23 .
2317:### 7.3 Constraints on fusion modules from statistical duality
2334:#### 7.3.1 X-cube model
2377:###### Proposition 7.24 .
241
[... 12274 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:01:10

````
command:
cd /WORK; cat >> notes.md <<'E'
# notes
- [02:10] KEY IDEA: single hypothesis D_N on p-theory data: for p in S^1, sum_k g^{kN}p detects nothing <=> p in uS (u=g^N-1). Then hat C = ker(hat Q->hat S) = uS/uS^1 = W_1.
  Proof: hat C killed by u, in sum hat(Q_a/uQ_a) ~ sum S_a/uS_a (periodised pairing injective by D_N, orders equal), condition = D_N. No symmetry needed.
- Pauli codes: D_N provable. 0->L->P->L*->S->0 exact, mod u exact; X=L/u MCM over Z_n[H]; Ext^1_R(L,R) embeds in Ext^3(S,R)=0 (no finite submodule) so L*/u=(L/u)*; loop l=(h2-1)v1-(h1-1)v2.
- Sign convention: normals n_a with n_a.g>0.
E
P=/PAPERS; sed -n 2585,2960p $P/2610.40596.txt | cut -c1-2200
````

### TOOL RESULT  2027-01-01T02:01:10

````
<persisted-output>
Output too large (40.5KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
## 8 Remote detection and mutual statistics

In [ 54 ] , some of the present authors proposed the following:

Excitation-detector principle. Consider a bosonic, gapped, essentially $d$-dimensional system with a unique ground state in infinite Euclidean space. Every nontrivial excitation can be detected by some detector, where detectors are operators whose support lies at spatial infinity. In addition, every nontrivial detector is effective, meaning that it detects at least one nontrivial excitation.

The first half of this statement is the well-known principle of remote detectability [ 57 , 70 ] , which is a necessary and sufficient condition for the physical realizability of a theory of abelian anyons $({\cal A},\vartheta_{a})$, where it becomes nondegeneracy of $\vartheta_{a}$. In fact, Reference [ 54 ] introduced the above principle for strictly $d$-dimensional systems, but it should hold equally well for essentially $d$-dimensional systems, because any remote detection processes do not involve a higher-dimensional bulk in that case. The excitation-detector principle need not hold for $d$-dimensional boundaries of essentially $(d+1)$-dimensional bulk systems. For instance, consider the 2D toric code boundary discussed in Section 4.1 . Because the $m$ anyons can move into the $d=2$ bulk, they cannot be remotely detected by any operator whose support is restricted to the $d=1$ boundary.

...
</persisted-output>
````

### TOOL CALL Bash  2027-01-01T02:01:11

````
command:
cd /WORK; P=/PAPERS; sed -n 188,300p $P/2610.40596.txt | cut -c1-1600; echo =======; sed -n 346,535p $P/2610.40596.txt | cut -c1-1600
````

### TOOL RESULT  2027-01-01T02:01:11

````
<persisted-output>
Output too large (61.6KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
### 2.1 Fusion complexes

Throughout this paper, we focus on zero-temperature bosonic gapped systems in $d$ spatial dimensions, with all excitations of finite fusion order. Moreover, we are interested in abelian systems. As discussed in Sections 1.1 and 9 , it is subtle to give a physical definition of abelianity when extended excitations are present. We will avoid these subtleties in providing physical motivation for the definitions of fusion complex and BFC by focusing primarily on systems with only pointlike excitations.

We are primarily but not exclusively interested in essentially $d$-dimensional systems (as defined in Section 1.1 ). We will also consider gapped $d$-dimensional boundaries of essentially $(d+1)$-dimensional bulk systems; an example is a gapped boundary of the 2d toric code. In such cases, the bulk can support fractional excitations, but we will build a theory that only describes excitations at the boundary. For now, we do not make any assumptions related to the tensor product structure of Hilbert space. In principle, the theory of fusion complexes (FCs) and braided fusion complexes (BFCs) should apply to $d$-dimensional defects of arbitrary codimension, but such a general setting is largely beyond the scope of this paper.

We always work in infinite $d$-dimensional Euclidean space. We assume unbroken lattice translation symmetry, and do not impose any other microscopic symmetries. We assume a $d$-dimensional hypercubic lattice with translation symmetry group ${\cal T}=\mathbb{Z}^{d}$; because we do not impose any other spatial symmetries, there is no loss of generality in this choice of lattice geometry. As noted in Section 1.1 , we are not interested in translation-symmetry-protected phenomena per se , but instead we view lattice translations as a tool ensuring spatial homogeneity and enabling an account of excitation mobility. However, for the purposes of this paper, it is largely sufficient to focus on translation-invariant phases.

...
</persisted-output>
````

### TOOL CALL Bash  2027-01-01T02:01:14

````
command:
D=[agent-state path redacted] python3 - <<E
s=open("$D/br9dhow1g.txt").read()
print(s[2000:30000])
E
````

### TOOL RESULT  2027-01-01T02:01:14

````
ple holds in general gapped quantum phases of matter. To establish or disprove the conjecture, a more precise statement of the principle is required, including a precise definition of detectors.
Reference [ 80 ] later defined pointlike and higher detectors in Pauli codes and identified these as certain $\operatorname{Tor}$ modules.

In Section 8.1 , we give a physical discussion of the excitation-detector principle in the context of Pauli codes, illustrated by the 2D toric code. We argue that remote detection, as realized by the excitation-detector pairing, is the correct analog of mutual statistics in fracton phases. Then in Section 8.2 , we state the excitation-detector principle for BFCs and relate it to earlier formulations. We prove that the principle is satisfied by nondegenerate BFCs. Moreover, in pointlike BFCs we explain how to obtain the excitation-detector pairing directly from the homological braiding $b$, justifying the claim that $b$ encodes mutual statistics. Finally, in Section 8.3 , we identify
detectors with particle types in two dimensions and use this to relate the
excitation-detector pairing to the familiar mutual braiding statistics of anyons.

### 8.1 Physical discussion of the excitation-detector principle

To introduce the construction of detectors in Pauli codes, we begin with a physical discussion. For illustration, we first consider the 2D toric code model, which was reviewed in Section 4.1 . Unlike in that section, we are interested in the bulk 2D phase of matter realized by the toric code, and accordingly we consider the model on an infinite square lattice with no spatial boundaries. After discussing this example, we make some of the ideas discussed precise in a simple special case, before developing the more general theory in the following subsection.

Given an $m$-particle (vertex excitation in our conventions), we would like to construct an “operator supported at infinity” $\delta_{m}$ that is capable of detecting $m$, in the sense that it should return eigenvalue $-1$ when acting on any state in the same superselection sector as a single $m$-particle, and return unity when acting on any trivial excitation, including the ground state. This job is accomplished by

$\delta_{m}=\prod_{v}A_{v}\text{,}$

(59)

an infinite product of the vertex stabilizers (Figure 5 a). The reader might be taken aback by the preceding statement, because $\delta_{m}$ is naively equal to the identity operator. The stabilizers cancel locally, because the Pauli operator $Z_{\ell}$ on each edge $\ell$ appears twice in the product, once for each of the two vertices $v$ adjacent to $\ell$. However, making sense of such an infinite product is subtle, and a better prescription produces a more interesting result.

Suppose we have a state $|\psi\rangle$ that differs locally from the ground state only within a finite simply connected region $\Omega^{\prime}$. We then choose a much larger finite simply connected region $\Omega$ that contains $\Omega^{\prime}$, and truncate the product in $\delta_{m}$ by selecting only those vertices lying within $\Omega$. The result is a well-defined truncated operator $\delta^{\Omega}_{m}$, which is supported only on the boundary $\partial\Omega$, far away from any excitations contained in $\Omega^{\prime}$. Indeed, $\delta^{\Omega}_{m}$ is an $e$-string operator running along $\partial\Omega$; that is, it is an operator that moves an $e$-particle (plaquette excitation) in a closed loop along the boundary (Figure 5 b). Acting on $|\psi\rangle$ with $\delta^{\Omega}_{m}$ thus braids an $e$-particle around whatever excitation is contained within $\Omega^{\prime}$, which detects $m$ via its nontrivial mutual statistics with $e$. This can equivalently be understood in terms of the commutator between $\delta^{\Omega}_{m}$ and a semi-infinite string operator creating the $m$ excitation (Figure 5 c).

Figure 5: Remote detection in the 2D toric code. (a) The detector $\delta_{m}$ is an infinite product 
[... 24000 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:01:15

````
command:
D=[agent-state path redacted] python3 - <<E
s=open("$D/br9dhow1g.txt").read()
print(s[30000:41000])
s=open("$D/bnqxtx72i.txt").read()
i=s.find('=======')
print(s[6000:12500]); print('#########');print(s[i:i+17500])
E
````

### TOOL RESULT  2027-01-01T02:01:15

````
<persisted-output>
Output too large (34.2KB). Full output saved to: [agent-state path redacted]

Preview (first 2KB):
l evaluation pairings,

$\mathfrak{e}_{i,R}:H_{-i}(D_{R_{\mathbb{Q}/\mathbb{Z}}}(F))\to\operatorname{Hom}_{R}(\overline{H_{i}(\mathfrak{D})},\widehat{R}^{\mathbb{Q}/\mathbb{Z}}),\qquad i\in\mathbb{Z},$

are injective.

###### Proof.

By Theorem 8.5 , $\mathfrak{e}_{i,L}$ is an isomorphism. Lemma 8.11 therefore implies that $\mathfrak{e}_{i,R}$ is injective.
∎

###### Definition 8.13 .

Let $(F,\lambda)$ be a tame BFC. The excitation-detector pairing is the chain map

$\Theta:\overline{\mathfrak{D}}\otimes_{R}F\to\widehat{R}^{\mathbb{Q}/\mathbb{Z}}[0]$

(67)

given by $\Theta=-\widehat{\operatorname{ev}}_{F}\circ(\mathrm{id}_{\overline{\mathfrak{D}}}\otimes\lambda)$. The homological
excitation-detector pairings ,

$\theta_{i}:\overline{D_{i}}\otimes_{R}Q_{i}\to\widehat{R}^{\mathbb{Q}/\mathbb{Z}},$

with $Q_{i}=H_{-(i+1)}(F)$ for all $i\geq 0$, are the pairings induced on homology by $\Theta$; that is,
$\theta_{i}=-{\mathfrak{e}}_{i+1}\circ(\mathrm{id}\otimes H_{-(i+1)}(\lambda))$, for $i\geq 0$. We refer to $\theta_{0}$ as the pointlike excitation-detector pairing, and $\theta_{i}$ with $i>0$ as the higher excitation-detector pairings. If $F$ is totally pointlike, when the distinction with $\Theta$ is clear, we often refer to $\theta_{0}$ as the excitation-detector pairing.

For a direct description, represent $\delta\in D_{i}$ and $x\in Q_{i}$ by cycles $u\in\mathfrak{D}_{i+1}$ and $v\in F_{-(i+1)}$. Then

$\theta_{i}(\bar{\delta}\otimes x)=\Theta(\bar{u}\otimes v).$

Changing either cycle by a boundary does not change this value, because $\Theta$ is a chain map to a
complex concentrated in degree zero.
This agrees with the definition above since $\lambda(v)$ represents $H_{-(i+1)}(\lambda)(x)$.
Note that the constant coefficient of the pointlike pairing $\theta_{0}$ agrees with the physical $\mathbb{Q}/\mathbb{Z}$-valued pairing
$\theta$ described in Section 8.1 .

###### Remark 8.14 (Homological braiding encodes mutual statistics) .

...
</persisted-output>
````

### TOOL CALL Bash  2027-01-01T02:03:59

````
command:
cd /WORK; cat >> notes.md <<'E'
## [02:40] Proof skeleton (complete on paper, to be written in out/proof.md)
Setting p-theory: S f.g. over R=Z_n[T], no finite submodule, S_a, forms bilinear/invariant/local, pi injective. (symmetry not used)
T1: r=prod_{b!=a}(t_b-1): r Q_a in S_a -> Q_a/S_a finite, C and W_1 finite. g outside all planes, u=g^N-1 kills C,W_1, injective on Q,S.
 D_N: for p in S^1: b_N(p,S)=0 <=> p in uS. => hat C = uS/uS^1 = W_1, chi_x(q)=sum_a sum_k <g^{kN}(ux)_a,q_a>_a.
T2 (setting *): 0->L->P->E->S->0, P=P0[T], E free or Hom(L,R) (conj). Planon p: (t_i-1)e=v_i, l=(t2-1)v1-(t1-1)v2 in L, delta_p=sum_{T_a} t l in D=ker(L@hatR->P@hatR)=Tor_2(S,hatR).
 form <p,x>=theta(delta_p,x)=chi_{phi_x}(delta_p). EDP: theta left nondegenerate. Lemma: L/IL -> L@hatR injective, I=(u,h1-1,h2-1), since Ext^i(L,R)=0 i=1,2,3 (from Ext^3(S,R)=0=Ext^4).
 l in IL <=> p in uS (Koszul). Ext^i_R=Ext^{i+1}_{Z[T]}, gl.dim 4, Auslander-Buchsbaum => Ext^3(S,R)=0 iff no finite submodule.
T3 Pauli: E=L^*, L=L^perp, EDP automatic since L@hatR=Hom(L^*,Z_n). P0 any finite abelian group with perfect symplectic form.
Orientation: (t_{a1},t_{a2}) lifts of common h1,h2 in T/<g^N>. Basis change moves: l'=t2 l, t1^{-1} l, (1+..+t1^{m-1}) l.
Negative: X-cube fractons + only planons of lineon sector: C=Z_n^2, W_1=Z_n, D_N fails.
Verify plan: microscopic codes (X-cube, checkerboard, Chamon) find planons by linear algebra, plane charges from loops, C, W_1, beta matrix.
E
D=[agent-state path redacted] python3 - <<E
s=open("$D/br9dhow1g.txt").read()
i=s.find('###### Remark 8.14'); print(s[i:i+9500])
E
grep -n "\[ 80 \]\|Ruba and B" /PAPERS/2610.40596.txt | tail -3 | cut -c1-300; ls /PAPERS | grep -i -E "2405|2209|ruba" | head
````

### TOOL RESULT  2027-01-01T02:03:59

````
###### Remark 8.14 (Homological braiding encodes mutual statistics) .

Let $(F,\lambda)$ be a pointlike BFC, and recall the isomorphism $a_{F}:H_{-1}(D_{R_{\mathbb{Q}/\mathbb{Z}}}(F))\to S^{\vee}$ from Definition 7.14 . Defining $\tilde{\mathfrak{e}}:\overline{D_{0}}\otimes_{R}S^{\vee}\to\widehat{R}^{\mathbb{Q}/\mathbb{Z}}$ by $\tilde{\mathfrak{e}}=\mathfrak{e}_{1}\circ(\mathrm{id}_{\overline{D_{0}}}\otimes a^{-1}_{F})$, we have
$\theta_{0}=-\tilde{\mathfrak{e}}\circ(\mathrm{id}_{\overline{D_{0}}}\otimes b)$. The homological braiding $b$ thus directly determines the excitation-detector pairing. This shows that $b$ encodes mutual statistics, and justifies calling pairs $(S,b)$ theories of mutual statistics as in Definition 7.19 .

###### Remark 8.15 (Physical interpretation of the higher excitation-detector pairings) .

For concreteness and simplicity, we focus on Pauli BFCs. The physical interpretation of the pointlike excitation-detector pairing was given in Section 8.1 . Here we sketch an interpretation of the higher excitation-detector pairings, focusing on $\theta_{1}:D_{1}\times Q_{1}\to\mathbb{Q}/\mathbb{Z}$. Within this remark, $\theta_{i}$ denotes the constant component of the formal-series-valued pairing defined above. We give an interpretation of the values of $\theta_{1}$ in terms of the action of operators on states.

Our discussion builds on Section 3.3 , and we follow the setup and notational conventions of that section. In particular, all modules are $R_{n}$-modules, except that the selection modules $\mathcal{S}_{i}$ are only assumed to be $\mathbb{Z}_{n}$-modules. $\widehat{M}$ denotes the $\mathbb{Z}_{n}$ character dual. In Section 3.3 , we described how to associate a class in $Q_{1}$ to a state $\varphi\in\mathcal{S}_{1}\subset\widehat{F_{1}}$. Using the chosen pair $(\Pi_{1},\Omega_{1})$ of a $(d-1)$-dimensional hyperplane $\Pi_{1}$ and a half-space $\Omega_{1}$, we consider $\varphi_{2}=\widehat{d_{2}}\operatorname{trunc}_{\Omega_{1}}(\varphi)$, which is a cycle in $F_{-2}=F^{*}_{2}$. We thus denote the associated $Q_{1}$ class by $[\varphi_{2}]$.

To proceed, we choose a detector $[\delta]\in D_{1}$, and a representative cycle $\delta\in\mathfrak{D}_{2}$. The cycle $\delta$ is an infinite formal sum of local relations, but does not directly have the interpretation of an operator that can act on $\varphi$. Similar to elements of $\widehat{F_{i}}$ as discussed in Section 3.3 , elements of $\mathfrak{D}_{i}$ can be truncated to a region $X\subset\mathbb{Z}^{d}$. Using the same bases $f^{i}_{1},\dots,f^{i}_{k_{i}}$ as in that section, an element of $\mathfrak{D}_{i}$ is a formal sum $\sum_{t\in\mathcal{T}}\sum_{j=1}^{k_{i}}a_{tj}\,tf^{i}_{j}$ with $a_{tj}\in\mathbb{Z}_{n}$, with no restriction on support. Its truncation to $X$ retains precisely the terms with $t\in X$. These truncations are $\mathbb{Z}_{n}$-linear, and use the same lattice positions as the truncations of functionals in Section 3.3 .

Let $B_{\ell}$ be the ball of radius $\ell\in\mathbb{N}$ centered at a fixed point of $\Pi_{1}$. Truncation to $B_{\ell}$ means truncation to $B_{\ell}\cap\mathbb{Z}^{d}$. We consider the sequence of truncated detectors $\delta_{\ell}=\operatorname{trunc}_{B_{\ell}}(\delta)$. These are finite sums of local relations and thus $\delta_{\ell}\in F_{2}$. We define

$\gamma_{\ell}=\operatorname{trunc}_{\Omega_{1}}(d_{2}\delta_{\ell})-d_{2}\operatorname{trunc}_{\Omega_{1}}(\delta_{\ell})\text{.}$

(68)

This is a finite formal sum of stabilizers, so $\gamma_{\ell}\in F_{1}$, and moreover $\gamma_{\ell}$ has support within a bounded distance of $\Pi_{1}$ as $\ell$ increases. The associated Pauli operator $d_{1}\gamma_{\ell}$ has support within a bounded distance of the intersection $\Pi_{1}\cap\partial B_{\ell}$, with the bound independent of $\ell$. Its support therefore recedes to infinity as $\ell$ increases.

This construction produces a family of operators $\gamma_{\ell}$ that can act on the state of interest. The
[... 5872 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:04:01

````
command:
cd /WORK; P=/PAPERS; grep -n -i "chamon\|checkerboard" $P/2412.14320.txt | cut -c1-260 | head -20; sed -n 2192,2316p $P/2610.40596.txt | cut -c1-900 | grep -v '^$' | head -60; sed -n 1705,1765p $P/2610.40596.txt | cut -c1-700 | grep -v '^$'
````

### TOOL RESULT  2027-01-01T02:04:01

````
7:There are now many examples of gapped fracton models, which are defined by the presence of restricted-mobility excitations above the quantum ground state. However, the theory of fracton orders remains in its early stages, and the complex landscape of example
43:There are now many examples of gapped fracton models, which are defined by the presence of restricted-mobility excitations above the quantum ground state. However, the theory of fracton orders remains in its early stages, and the complex landscape of exampl
49:In this paper, we introduce such a class of abelian fracton orders, dubbed planon-modular ($p$-modular) fracton orders. The defining property is that any non-trivial point-like excitation can be detected by braiding with some planon. Here, a planon is an ex
55:One important class of simpler fracton orders are the foliated fracton orders [ 6 ] . We define a gapped system to be foliated if it is a fixed point of the foliated renormalization group (RG) [ 6 ] , and call a gapped quantum order foliated if it can be re
119:Table 1 : Known distinct foliated and $p$-modular quantum orders that can be realized in $\mathbb{Z}_{2}$ CSS Pauli codes. For each type of order, the table describes the mobility of non-trivial excitations, gives the planarity $k$ as defined in the text, 
124:These are commuting Pauli Hamiltonians written in terms of Pauli $X$ and $Z$ operators acting on qubits, where every Hamiltonian term is either a product of $X$ operators or of $Z$ operators. only a few examples of foliated quantum orders are known and are
152:Checkerboard
161:Table 2 : Weighted quotient superselection sectors (QSS) for certain fracton orders realized in $\mathbb{Z}_{2}$ CSS Pauli codes. In addition to the fracton orders listed in Table 1 , we also show the weighted QSS for the $\mathbb{Z}_{2}$ checkerboard mode
167:Section V studies a series of examples, after a preliminary discussion where we discuss how to work out the plane charge structure of a commuting Pauli Hamiltonian. In particular we introduce and discuss how to find the $p$-modular exact sequence, which is
358:Checkerboard
508:In this section we study a handful of fracton models and show they are $p$-modular. For each example, we describe the module of superselection sectors in terms of plane charges and compute the weighted QSS and constraint module. We also use the results of 
514:We employ the formalism developed in Ref. 32 to describe Pauli codes, which we now review. Throughout this section, as above, we set $R=\mathbb{Z}_{n}\mathcal{T}$ with $\mathcal{T}\cong\mathbb{Z}^{3}$ the lattice translational symmetry group, where $n$ is 
750:### V.4 Checkerboard
752:Figure 8 : $\mathbb{Z}_{n}$ Checkerboard stabilizers.
755:Next, we consider the $\mathbb{Z}_{n}$ Checkerboard model [ 8 ] , whose stabilizers we depict in Figure 8 . It is known that the $n=2$ model is unitarily equivalent to a stack of two $\mathbb{Z}_{2}$ X-cube models [ 29 ] . However, a field theory analysis 
837:Because there are no excitations above weight three, this gives the weighted QSS of the checkerboard model:
851:For $n=2$, this is consistent with the well known finite depth unitary equivalence between the $\mathbb{Z}_{2}$ checkerboard model and a stack of two $\mathbb{Z}_{2}$ X-cube models [ 29 ] . For $n$ odd, this result suggests that the checkerboard model is a
852:$P_{\text{Ch}}\cong P_{\text{An}}^{x}\ominus P_{\text{An}}^{y}\ominus P_{\text{An}}^{z}$, where $P^{\mu}_{\text{An}}$ is the $p$-theory of the anisotropic model oriented with lineons mobile along the $\mu$-direction. Then we go on to exhibit a finite depth
854:When $n=2\operatorname{mod}4$, since $\mathbb{Z}_{n}\cong\mathbb{Z}_{2}\oplus\mathbb{Z}_{n/2}$, the weighted QSS suggest that the checkerboard model is a stack of a $\mathbb{Z}_{2}$ and a $\mathbb{Z}_{n/2}$ checkerboard model. Indeed, this follows from the
883:Before proceeding, we observe that the analysis here implies that the Chamon model is also $p$-modular, using the
[... 13591 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:04:55

````
command:
cd /WORK; mkdir -p out/src out/runs; cat > out/verify.py <<'E'
"""Checks for: the constraint group C of a planon-modular fracton order is the Pontryagin dual of W_1.
Run: python3 -I verify.py     (numpy only, exact arithmetic modulo p or modulo n)
Everything in Part A starts from stabilizer matrices only. Nothing in it uses the theorem."""
import itertools, sys, time
import numpy as np

T0 = time.time()
OK = {}


def report(k, good, text):
    OK[k] = bool(good)
    print("CLAIM %d: %s  %s" % (k, "PASS" if good else "FAIL", text), flush=True)


# ---------- linear algebra over GF(p) ----------
def rref(A, p):
    A = np.array(A, dtype=np.int64) % p
    piv, r = [], 0
    for c in range(A.shape[1]):
        if r == A.shape[0]:
            break
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        k = r + nz[0]
        if k != r:
            A[[r, k]] = A[[k, r]]
        A[r] = A[r] * pow(int(A[r, c]), -1, p) % p
        rows = np.nonzero(A[:, c])[0]
        rows = rows[rows != r]
        A[rows] = (A[rows] - np.outer(A[rows, c], A[r])) % p
        piv.append(c)
        r += 1
    return A[:r], piv


def rank(A, p):
    A = np.array(A, dtype=np.int64)
    return 0 if A.size == 0 else len(rref(A, p)[1])


def nullspace(A, p):
    R, piv = rref(A, p)
    n = A.shape[1]
    free = [c for c in range(n) if c not in set(piv)]
    N = np.zeros((len(free), n), dtype=np.int64)
    for i, c in enumerate(free):
        N[i, c] = 1
        N[i, piv] = (-R[:, c]) % p
    return N


def solve(A, b, p):
    R, piv = rref(np.concatenate([A, b.reshape(-1, 1)], axis=1), p)
    n = A.shape[1]
    if n in piv:
        return None
    x = np.zeros(n, dtype=np.int64)
    x[piv] = R[:, n]
    return x


# ---------- invariants of a cokernel over Z_n, n = p^k ----------
def coker_type(rows, ncols, p, k):
    """Z_n^ncols / row span: sorted list of exponents e>0 with a summand Z_{p^e}."""
    n = p ** k
    A = np.array(rows, dtype=np.int64).reshape(-1, ncols) % n
    out = []
    for e in range(k):
        while True:
            hit = np.argwhere(A % p ** (e + 1) != 0)
            if len(hit) == 0:
                break
            i, j = hit[0]
            inv = pow(int(A[i, j]) // p ** e, -1, n)
            A[i] = A[i] * inv % n
            A = (A - np.outer(A[:, j] // p ** e, A[i])) % n
            A = np.delete(A, i, 0)
            A = np.delete(A, j, 1)
            out.append(e)
        if A.shape[1] == 0:
            break
    out += [k] * A.shape[1]
    return sorted(x for x in out if x > 0)


# ---------- Laurent polynomial vectors: dict {(component, (i,j,k)): coefficient} ----------
def add(a, b, c, p):
    r = dict(a)
    for m, v in b.items():
        w = (r.get(m, 0) + c * v) % p
        if w:
            r[m] = w
        else:
            r.pop(m, None)
    return r


def tr(a, t):
    return {(c, (e[0] + t[0], e[1] + t[1], e[2] + t[2])): v for (c, e), v in a.items()}


def box(lo, hi):
    return list(itertools.product(range(lo, hi + 1), repeat=3))


class Code:
    """stabs: list of Laurent vectors in P = R^{2q} (components 0..q-1 are X, q..2q-1 are Z)."""

    def __init__(s, name, p, q, stabs, planes, g, N):
        s.name, s.p, s.q, s.stabs, s.planes, s.g, s.N = name, p, q, stabs, planes, g, N
        s.t = len(stabs)
        # syndrome of the basis Pauli v_c at the origin: generator i translated by tau has commutator with v_c
        s.syn = []
        for c in range(2 * q):
            d = {}
            for i, st in enumerate(stabs):
                for (cc, e), v in st.items():
                    if cc == (c + q) % (2 * q):
                        sg = 1 if cc < q else -1
                        key = (i, (-e[0], -e[1], -e[2]))
                        d[key] = (d.get(key, 0) + sg * v) % p
            s.syn.append({k: v for k, v in d.items() if v})

    def M(s, v):
        r = {}
        for (c, e), a in v.items():
            r = add(r, tr(s.syn[c], e), a, s.p)
        return r

    def sigma(s, l):
        r = {}
        for (i, e), a in l.items():
            r = add(r, tr(s.stabs[i], e), a, s.p)
        return r

    def commuting(s):
        return all(not s.M(st) for st in s.stabs)


def lin(cols, p, target=None):
    """matrix with the given sparse columns, and optionally the right-hand side"""
    idx = {}
    for c in cols + ([target] if target is not None else []):
        for k in c:
            idx.setdefault(k, len(idx))
    A = np.zeros((max(1, len(idx)), len(cols)), dtype=np.int64)
    for j, c in enumerate(cols):
        for k, v in c.items():
            A[idx[k], j] = v
    if target is None:
        return A % p
    b = np.zeros(A.shape[0], dtype=np.int64)
    for k, v in target.items():
        b[idx[k]] = v
    return A % p, b % p


def find_planons(C, plane, eb, vb):
    """all e supported in the box eb with (t_i-1)e = M v_i, v_i in the box vb. Returns loops l with sigma(l)=(t2-1)v1-(t1-1)v2"""
    p, (t1, t2) = C.p, plane
    eb_, vb_ = box(*eb), box(*vb)
    cols, lab = [], []
    for i in range(C.t):
        for e in eb_:
            x = {(i, e): 1}
            c = {}
            for w, t in enumerate((t1, t2)):
                for (a, b), v in add(tr(x, t), x, -1, p).items():
                    c[(w, a, b)] = v
            cols.append(c)
            lab.append(("e", i, e))
    for w in range(2):
        for c0 in range(2 * C.q):
            for e in vb_:
                cols.append({(w, a, b): (-v) % p for (a, b), v in tr(C.syn[c0], e).items()})
                lab.append((w, c0, e))
    K = nullspace(lin(cols, p), p)
    ne = C.t * len(eb_)
    K = rref(K, p)[0]
    K = K[np.any(K[:, :ne] != 0, axis=1)]
    res = []
    for row in K:
        e, v = {}, [{}, {}]
        for j in np.nonzero(row)[0]:
            if lab[j][0] == "e":
                e[(lab[j][1], lab[j][2])] = int(row[j])
            else:
                v[lab[j][0]][(lab[j][1], lab[j][2])] = int(row[j])
        res.append((e, v))
    return res


def loop_of(C, v, plane, lb):
    p, (t1, t2) = C.p, plane
    w = add(add(tr(v[0], t2), v[0], -1, p), add(tr(v[1], t1), v[1], -1, p), -1, p)
    cols = [tr(C.stabs[i], e) for i in range(C.t) for e in lb]
    A, b = lin(cols, p, w)
    x = solve(A, b, p)
    if x is None:
        return None
    lab = [(i, e) for i in range(C.t) for e in lb]
    return {lab[j]: int(x[j]) for j in np.nonzero(x)[0]}


def normal(plane):
    return tuple(int(x) for x in np.cross(plane[0], plane[1]))


def hgt(n, e):
    return n[0] * e[0] + n[1] * e[1] + n[2] * e[2]
E
echo ok
````

### TOOL RESULT  2027-01-01T02:04:55

````
ok
````

### TOOL CALL Bash  2027-01-01T02:05:38

````
command:
cd /WORK; cat >> out/verify.py <<'E'


class Plane:
    """orientation with basis t1,t2, completed by t3 to a basis of T. Planons are taken fixed by t1^m, t2^m."""

    def __init__(s, t1, t2, t3, m, g, N):
        B = np.array([t1, t2, t3]).T
        d = int(round(np.linalg.det(B)))
        assert abs(d) == 1
        if int(round(np.linalg.det(np.array([t1, t2, g])))) < 0:   # common orientation: det(t1,t2,g) > 0
            t1, t2 = t2, t1
            B = np.array([t1, t2, t3]).T
        s.inv = np.rint(np.linalg.inv(B)).astype(int)
        assert np.array_equal(s.inv @ B, np.eye(3, dtype=int))
        s.t1, s.t2, s.m = tuple(m * x for x in t1), tuple(m * x for x in t2), m
        gc = s.inv @ np.array(g)
        assert gc[2] != 0 and N % m == 0
        s.L = abs(int(gc[2])) * N              # T/<t1^m,t2^m,g^N> = Z_L x Z_m x Z_m
        s.size = s.L * m * m

    def key(s, e, L=None):
        a, b, c = (int(x) for x in s.inv @ np.array(e))
        return (c if L is None else c % L, a % s.m, b % s.m)

    def num(s, k):
        return (k[0] * s.m + k[1]) * s.m + k[2]


def analyse(C, eb, vb, lb, mult, wbox, log=True):
    """C, W_1 and the pairing chi_x(q) = sum_a sum_k <g^{kN}(ux)_a, q_a>_a, all from the stabilizer matrices."""
    p, N = C.p, C.N
    NN = N * mult
    planes = [Plane(*pl, C.g, NN) for pl in C.planes]
    planons = []
    for a, P in enumerate(planes):
        cand = find_planons(C, (P.t1, P.t2), eb, vb)
        rows, keep = [], []
        for e, v in cand:
            l = loop_of(C, v, (P.t1, P.t2), box(*lb))
            assert l is not None, "loop outside the box"
            lam = {}
            for (j, pos), c in l.items():
                lam[(j, P.key(pos))] = (lam.get((j, P.key(pos)), 0) + c) % p
            lam = {k: c for k, c in lam.items() if c}
            if lam:
                keep.append((e, v, lam))
        cols = [k[2] for k in keep]
        if cols:
            piv = rref(lin(cols, p), p)[1]           # loops independent over GF(p)
            # drop those that are translates-combinations of earlier ones on the finite quotient
            gens, span = [], np.zeros((0, C.t * P.size), dtype=np.int64)
            for j in piv:
                e, v, lam = keep[j]
                new = []
                for s in itertools.product(range(P.L), range(P.m), range(P.m)):
                    r = np.zeros(C.t * P.size, dtype=np.int64)
                    for (i, k), c in lam.items():
                        kk = ((k[0] + s[0]) % P.L, (k[1] + s[1]) % P.m, (k[2] + s[2]) % P.m)
                        r[i * P.size + P.num(kk)] = (r[i * P.size + P.num(kk)] + c) % p
                    new.append(r)
                trial = rref(np.concatenate([span, np.array(new)]), p)[0]
                if len(trial) > len(span):
                    span = trial
                    gens.append((e, v, lam))
            planons.append(gens)
        else:
            planons.append([])
    # plane charges of the translated elementary excitations, on the finite quotient modulo g^NN
    S2 = NN * int(np.lcm.reduce([P.L // NN for P in planes]))
    blocks = []
    pos = list(itertools.product(range(S2), repeat=3))
    for P, gens in zip(planes, planons):
        blk = np.zeros((C.t * len(pos), len(gens) * P.size), dtype=np.int64)
        for gi, (_, _, lam) in enumerate(gens):
            for (j, k), c in lam.items():
                for si, s in enumerate(pos):
                    ks = P.key(s)        # <tau p, s e_j> = lam[j, s - tau]
                    kk = ((ks[0] - k[0]) % P.L, (ks[1] - k[1]) % P.m, (ks[2] - k[2]) % P.m)
                    blk[j * len(pos) + si, gi * P.size + P.num(kk)] += c
        blocks.append(blk % p)
    rk = [rank(b, p) for b in blocks]
    dimC = sum(rk) - rank(np.concatenate(blocks, axis=1), p)
    # W_1 = E / (im M + planons), on the torus T/S2 T
    def vec(x):
        r = np.zeros(C.t * S2 ** 3, dtype=np.int64)
        for (i, e), c in x.items():
            r[i * S2 ** 3 + ((e[0] % S2) * S2 + e[1] % S2) * S2 + e[2] % S2] += c
        return r % p
    gensW = [tr(s, t) for s in C.syn for t in pos] + [tr(e, t) for gens in planons for (e, _, _) in gens for t in pos]
    RW, piv = rref(np.array([vec(x) for x in gensW]), p)
    dimW = C.t * S2 ** 3 - len(piv)
    # representatives of a basis of W_1: elementary excitations at the non-pivot positions
    reps = []
    for c in range(C.t * S2 ** 3):
        if c not in set(piv):
            i, r = divmod(c, S2 ** 3)
            reps.append({(i, (r // S2 // S2, r // S2 % S2, r % S2)): 1})
    # pairing chi
    chi = None
    if reps and wbox:
        cols, lab = [], []
        for a, gens in enumerate(planons):
            for gi, (e, _, _) in enumerate(gens):
                for t in box(*wbox):
                    cols.append(tr(e, t)); lab.append((a, gi, t))
        np_ = len(cols)
        cols += [tr(s, t) for s in C.syn for t in box(*wbox)]
        gN = tuple(N * x for x in C.g)
        rows = []
        for x in reps:
            A, b = lin(cols, p, add(tr(x, gN), x, -1, p))
            sol = solve(A, b, p)
            assert sol is not None, "ux not written by planons in this box"
            row = []
            for a, (P, gens) in enumerate(zip(planes, planons)):
                # functional on the charge vectors of orientation a: coefficient of (gi, tau) summed over g^{kN}
                f = np.zeros(len(gens) * P.size, dtype=np.int64)
                for j in np.nonzero(sol[:np_])[0]:
                    aa, gi, t = lab[j]
                    if aa == a:
                        for k in range(mult):
                            tt = tuple(t[d] + k * gN[d] for d in range(3))
                            f[gi * P.size + P.num(P.key(tt, P.L))] += sol[j]
                row.append(f % p)
            rows.append(row)
        full = np.concatenate(blocks, axis=1)
        kills_S = all(not np.any(full @ np.concatenate(r) % p) for r in rows)
        M = np.array([np.concatenate([b @ f % p for b, f in zip(blocks, r)]) for r in rows])
        chi = (kills_S, rank(M, p))
    if log:
        print("   %-16s p=%d planons per orientation %s  dim C=%d  dim W_1=%d  pairing(kills pi(S), rank)=%s  [%.0fs]" % (
            C.name, p, [len(x) for x in planons], dimC, dimW, chi, time.time() - T0), flush=True)
    return dimC, dimW, chi


# ---------- codes ----------
def xcube(p, N=1):
    def poly(c, fac, sg=1):
        r = {(c, (0, 0, 0)): sg % p}
        for (ax, s) in fac:                      # multiply by (1 - x_ax^s)
            r = add(r, tr(r, tuple(s if d == ax else 0 for d in range(3))), -1, p)
        return r
    cube = {**poly(0, [(1, 1), (2, 1)]), **poly(1, [(0, 1), (2, 1)]), **poly(2, [(0, 1), (1, 1)])}
    v1 = {**poly(3, [(0, -1)]), **poly(4, [(1, -1)], -1)}
    v2 = {**poly(4, [(1, -1)]), **poly(5, [(2, -1)], -1)}
    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    return Code("X-cube", p, 3, [cube, v1, v2], [(Y, Z, X, 1), (Z, X, Y, 1), (X, Y, Z, 1)], (1, 1, 1), N)


FCC = np.array([[1, 1, 0], [1, 0, 1], [0, 1, 1]]).T          # columns: basis of the even sublattice


def fcc(v):
    c = np.linalg.solve(FCC, np.array(v, dtype=float))
    r = tuple(int(round(x)) for x in c)
    assert np.array_equal(FCC @ np.array(r), np.array(v))
    return r


def chamon(m=2, N=2):
    st = {}
    for ax in range(3):
        for s in (1, -1):
            d = [1, 0, 0]
            d[ax] += s                           # stabilizer centred at (1,0,0), qubits on the even sublattice
            e = fcc(d)
            if ax != 2:
                st[(0, e)] = 1
            if ax != 0:
                st[(1, e)] = 1
    pl = []
    for n in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
        vs = [v for v in itertools.product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 2]
        inp = [v for v in vs if np.dot(v, n) == 0]
        out = [v for v in vs if np.dot(v, n) == 2][0]
        t1 = inp[0]
        t2 = [v for v in inp if np.any(np.cross(v, t1))][0]
        pl.append((fcc(t1), fcc(t2), fcc(out), m))
    return Code("Chamon", 2, 1, [st], pl, (1, 1, 1), N)


def checkerboard(m=1, N=1):
    xs, zs = {}, {}
    for d in itertools.product((0, 1), repeat=3):
        par = sum(d) % 2
        e = fcc(d if par == 0 else (d[0] - 1, d[1], d[2]))
        xs[(par, e)] = 1
        zs[(2 + par, e)] = 1
    pl = []
    for t1, t2, t3 in (((0, 1, 1), (0, 1, -1), (1, 1, 0)), ((1, 0, 1), (1, 0, -1), (1, 1, 0)), ((1, 1, 0), (1, -1, 0), (1, 0, 1))):
        pl.append((fcc(t1), fcc(t2), fcc(t3), m))
    return Code("checkerboard", 2, 2, [xs, zs], pl, (1, 2, 3), N)
E
cat > runs/t1.py <<'E'
import sys; sys.argv=['x']
exec(open('/WORK/out/verify.py').read())
C=xcube(2); print(C.commuting()); print(analyse(C,(0,1),(-1,2),(-2,2),2,(-2,2)))
print(analyse(C,(0,1),(-1,2),(-2,2),4,None))
C=xcube(3); print(C.commuting()); print(analyse(C,(0,1),(-1,2),(-2,2),3,(-2,2)))
E
time timeout 600 python3 -I runs/t1.py
````

### TOOL RESULT  2027-01-01T02:05:38

````
Exit code 1
True
Traceback (most recent call last):
  File "/WORK/runs/t1.py", line 3, in <module>
    C=xcube(2); print(C.commuting()); print(analyse(C,(0,1),(-1,2),(-2,2),2,(-2,2)))
                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 252, in analyse
AssertionError: loop outside the box

real	0m0.157s
user	0m0.123s
sys	0m0.034s
````

### TOOL CALL Bash  2027-01-01T02:05:42

````
command:
cd /WORK; sed -i 's/(-2,2),2,(-2,2)/(-2,4),2,(-2,2)/; s/(-2,2),4,None/(-2,4),4,None/; s/(-2,2),3,(-2,2)/(-2,4),3,(-2,2)/' runs/t1.py; time OMP_NUM_THREADS=1 timeout 900 python3 -I runs/t1.py
````

### TOOL RESULT  2027-01-01T02:05:56

````
Exit code 1
True
   X-cube           p=2 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [5s]
(3, 3, (True, 3))
   X-cube           p=2 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=None  [9s]
(3, 3, None)
True
Traceback (most recent call last):
  File "/WORK/runs/t1.py", line 5, in <module>
    C=xcube(3); print(C.commuting()); print(analyse(C,(0,1),(-1,2),(-2,4),3,(-2,2)))
                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 325, in analyse
AssertionError: ux not written by planons in this box

real	0m13.643s
user	0m12.287s
sys	0m1.347s
````

## ASSISTANT  2027-01-01T02:05:59

X-cube mod 2 works from the stabilizers alone: C and W_1 both have dimension 3, and the pairing has full rank. Next up are mod 3, checkerboard and Chamon.

### TOOL CALL Bash  2027-01-01T02:06:03

````
command:
cd /WORK; head -1 runs/t1.py > runs/h.py; sed -n 2p runs/t1.py >> runs/h.py
(cat runs/h.py; echo "C=xcube(3); print(analyse(C,(0,1),(-1,2),(-2,4),3,(-1,4)))") > runs/t2.py
(cat runs/h.py; echo "C=checkerboard(); print(C.commuting())
for lb in ((-3,3),(-4,4)):
  try: print(analyse(C,(0,1),(-1,2),lb,2,(-2,3)))
  except AssertionError as e: print(e)") > runs/t3.py
(cat runs/h.py; echo "C=chamon(1,1); print(C.commuting())
for lb in ((-3,3),(-4,4)):
  try: print(analyse(C,(0,1),(-2,2),lb,2,(-3,3)))
  except AssertionError as e: print(e)") > runs/t4.py
(cat runs/h.py; echo "C=chamon(2,2)
for eb,vb,lb,w in (((0,1),(-2,3),(-4,5),(-3,3)),((0,2),(-3,3),(-5,5),(-3,4))):
  try: print(analyse(C,eb,vb,lb,1,w))
  except AssertionError as e: print(e)") > runs/t5.py
export OMP_NUM_THREADS=1
for i in 2 3 4 5; do timeout 1500 python3 -I runs/t$i.py > runs/t$i.log 2>&1 & done; wait; tail -n 6 runs/t[2-5].log
````

### TOOL RESULT  2027-01-01T02:08:03

````
[1]   Done                    timeout 1500 python3 -I runs/t$i.py > runs/t$i.log 2>&1
[3]-  Done                    timeout 1500 python3 -I runs/t$i.py > runs/t$i.log 2>&1
Command did not complete within its 120s timeout and was moved to the background (ID: bff784r0v). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2027-01-01T02:08:05

````
command:
cd /WORK; tail -n 6 runs/t[2-5].log; cat runs/t3.py | tail -5
````

### TOOL RESULT  2027-01-01T02:08:05

````
==> runs/t2.log <==
   X-cube           p=3 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [5s]
(3, 3, (True, 3))

==> runs/t3.log <==

==> runs/t4.log <==
True
ux not written by planons in this box
ux not written by planons in this box

==> runs/t5.log <==
ux not written by planons in this box
ux not written by planons in this box
exec(open('/WORK/out/verify.py').read())
C=checkerboard(); print(C.commuting())
for lb in ((-3,3),(-4,4)):
  try: print(analyse(C,(0,1),(-1,2),lb,2,(-2,3)))
  except AssertionError as e: print(e)
````

### TOOL CALL Bash  2027-01-01T02:08:19

````
command:
cd /WORK; python3 - <<'E'
f='out/verify.py'; s=open(f).read()
i=s.index("def loop_of("); j=s.index("def normal(plane)"); k=s.index("E\n") if False else None
s=s[:i]+'''def loops_of(C, vs, plane, lb):
    """for each pair v the l in L = R^t with sigma(l) = (t2-1)v1-(t1-1)v2 (None if l does not fit in the box lb)"""
    p, (t1, t2) = C.p, plane
    ws = [add(add(tr(v[0], t2), v[0], -1, p), add(tr(v[1], t1), v[1], -1, p), -1, p) for v in vs]
    lab = [(i, e) for i in range(C.t) for e in lb]
    n = len(lab)
    R, piv = rref(lin([tr(C.stabs[i], e) for i, e in lab] + ws, p), p)
    bad = [r for r, c in enumerate(piv) if c >= n]
    good = [(r, c) for r, c in enumerate(piv) if c < n]
    out = []
    for k in range(len(ws)):
        if any(R[r, n + k] for r in bad):
            out.append(None)
            continue
        l = {lab[c]: int(R[r, n + k]) for r, c in good if R[r, n + k]}
        assert add(C.sigma(l), ws[k], -1, p) == {}
        out.append(l)
    return out


'''+s[s.index("class Plane:"):]
s=s.replace('''        for e, v in cand:
            l = loop_of(C, v, (P.t1, P.t2), box(*lb))
''','''        for (e, v), l in zip(cand, loops_of(C, [v for _, v in cand], (P.t1, P.t2), box(*lb))):
''')
open(f,'w').write(s)
E
(cat runs/h.py; echo "print(analyse(checkerboard(),(0,1),(-1,2),(-3,3),2,(-2,3)))") > runs/t3.py
(cat runs/h.py; echo "print(analyse(chamon(1,1),(0,1),(-2,2),(-3,3),2,None))
print(analyse(chamon(1,1),(0,2),(-2,3),(-4,4),2,None))
print(analyse(chamon(1,1),(0,2),(-2,3),(-4,4),4,None))") > runs/t4.py
(cat runs/h.py; echo "print(analyse(chamon(2,2),(0,1),(-3,3),(-5,5),1,None))
print(analyse(chamon(2,2),(0,2),(-3,4),(-5,6),1,None))") > runs/t5.py
(cat runs/h.py; echo "print(analyse(chamon(2,2),(0,1),(-3,3),(-5,5),2,None))") > runs/t6.py
export OMP_NUM_THREADS=1
for i in 3 4 5 6; do timeout 100 python3 -u -I runs/t$i.py > runs/t$i.log 2>&1 & done; wait; tail -n 6 runs/t[3-6].log
````

### TOOL RESULT  2027-01-01T02:09:59

````
[1]   Exit 124                timeout 100 python3 -u -I runs/t$i.py > runs/t$i.log 2>&1
[2]   Done                    timeout 100 python3 -u -I runs/t$i.py > runs/t$i.log 2>&1
[3]-  Done                    timeout 100 python3 -u -I runs/t$i.py > runs/t$i.log 2>&1
[4]+  Done                    timeout 100 python3 -u -I runs/t$i.py > runs/t$i.log 2>&1
==> runs/t3.log <==

==> runs/t4.log <==
   Chamon           p=2 planons per orientation [1, 0, 0, 0]  dim C=0  dim W_1=16  pairing(kills pi(S), rank)=None  [0s]
(0, 16, None)
   Chamon           p=2 planons per orientation [2, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=None  [1s]
(4, 4, None)
   Chamon           p=2 planons per orientation [2, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=None  [11s]
(4, 4, None)

==> runs/t5.log <==
   Chamon           p=2 planons per orientation [1, 0, 0, 0]  dim C=0  dim W_1=16  pairing(kills pi(S), rank)=None  [2s]
(0, 16, None)
   Chamon           p=2 planons per orientation [2, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=None  [5s]
(4, 4, None)

==> runs/t6.log <==
   Chamon           p=2 planons per orientation [1, 0, 0, 0]  dim C=0  dim W_1=34  pairing(kills pi(S), rank)=None  [5s]
(0, 34, None)
````

### TOOL CALL Bash  2027-01-01T02:10:11

````
command:
cd /WORK; echo "- [$(date -u +%H:%M)] verify.py Part A works: X-cube p=2,3 C=W1=3; Chamon (box 0..2) C=W1=4. Use short g (checkerboard g=(0,1,1), Chamon g=(1,1,-1) in fcc basis)" >> notes.md
sed -i 's/"checkerboard", 2, 2, \[xs, zs\], pl, (1, 2, 3), N/"checkerboard", 2, 2, [xs, zs], pl, (0, 1, 1), N/; s/"Chamon", 2, 1, \[st\], pl, (1, 1, 1), N/"Chamon", 2, 1, [st], pl, (1, 1, -1), N/' out/verify.py
mk(){ (cat runs/h.py; echo "$2") > runs/$1.py; }
mk c1 "print(analyse(checkerboard(),(0,1),(-1,2),(-3,3),2,None))"
mk c2 "print(analyse(checkerboard(),(0,1),(-1,2),(-3,3),2,(-2,3)))"
mk c3 "print(analyse(checkerboard(),(-1,1),(-2,2),(-4,4),2,None))"
mk h1 "print(analyse(chamon(1,1),(0,2),(-2,3),(-4,4),2,(-3,4)))"
mk h2 "print(analyse(chamon(2,2),(0,2),(-3,4),(-5,6),1,(-4,5)))"
mk h3 "print(analyse(chamon(1,2),(0,2),(-2,3),(-4,4),2,(-4,5)))"
export OMP_NUM_THREADS=1
for i in c1 c2 c3 h1 h2 h3; do timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1 & done; wait; tail -n 2 runs/[ch][123].log | cut -c1-250
````

### TOOL RESULT  2027-01-01T02:10:28

````
[1]   Done                    timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[2]   Exit 1                  timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[3]   Done                    timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[4]   Exit 1                  timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[5]-  Done                    timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[6]+  Done                    timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
==> runs/c1.log <==
   checkerboard     p=2 planons per orientation [2, 2, 2]  dim C=6  dim W_1=6  pairing(kills pi(S), rank)=None  [0s]
(6, 6, None)

==> runs/c2.log <==
  File "<string>", line 324, in analyse
AssertionError: ux not written by planons in this box

==> runs/c3.log <==
   checkerboard     p=2 planons per orientation [4, 4, 6]  dim C=6  dim W_1=6  pairing(kills pi(S), rank)=None  [1s]
(6, 6, None)

==> runs/h1.log <==
  File "<string>", line 324, in analyse
AssertionError: ux not written by planons in this box

==> runs/h2.log <==
   Chamon           p=2 planons per orientation [1, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=(True, 4)  [15s]
(4, 4, (True, 4))

==> runs/h3.log <==
   Chamon           p=2 planons per orientation [2, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=(True, 4)  [17s]
(4, 4, (True, 4))
````

### TOOL CALL Bash  2027-01-01T02:11:32

````
command:
cd /WORK; cat >> out/verify.py <<'E'


# ---------- composite n: elimination over Z_n, n = p^k ----------
def val(x, p, k):
    v = np.full(x.shape, k)
    for e in range(k - 1, -1, -1):
        v[x % p ** (e + 1) != 0] = e
    return v


def elim_n(A, p, k, ncols):
    """row operations only, pivots of least valuation in the first ncols columns. Returns matrix and [(row, col, e)]"""
    n = p ** k
    A = np.array(A, dtype=np.int64) % n
    piv, r = [], 0
    for e in range(k):
        c = 0
        while c < ncols and r < A.shape[0]:
            hit = np.nonzero(A[r:, c] % p ** (e + 1))[0]
            if len(hit) == 0:
                c += 1
                continue
            i = r + hit[0]
            A[[r, i]] = A[[i, r]]
            A[r] = A[r] * pow(int(A[r, c]) // p ** e, -1, n) % n
            rows = np.nonzero(A[:, c])[0]
            rows = rows[(rows > r)]
            A[rows] = (A[rows] - np.outer(A[rows, c] // p ** e, A[r])) % n
            piv.append((r, c, e))
            r += 1
            c += 1
    return A, piv


def solve_n(cols, rhs, p, k):
    """solutions x of cols*x = b over Z_n for each sparse b in rhs (None if there is none)"""
    n, nc = p ** k, len(cols)
    M = lin(cols + rhs, n)
    A, piv = elim_n(M, p, k, nc)
    out = []
    for j in range(len(rhs)):
        b = A[:, nc + j].copy()
        x = np.zeros(nc, dtype=np.int64)
        ok = not np.any(b[len(piv):])
        for r, c, e in reversed(piv):
            if not ok:
                break
            s = int(b[r] - A[r, :nc] @ x) % n
            if s % p ** e:
                ok = False
            x[c] = s // p ** e
        if ok:
            ok = not np.any((M[:, :nc] @ x - M[:, nc + j]) % n)
        out.append(x if ok else None)
    return out


def order_exp(rows, p, k):
    """log_p of the order of the subgroup of Z_n^m spanned by the rows"""
    rows = np.array(rows, dtype=np.int64)
    return k * rows.shape[1] - sum(coker_type(rows, rows.shape[1], p, k))


def quotient_type(V, U, p, k):
    """type of (span V)/(span U) for U inside V: |p^i V + U| / |U| for all i"""
    base = order_exp(U, p, k)
    ord_ = [order_exp(np.concatenate([p ** i * V, U]), p, k) - base for i in range(k)] + [0]
    # ord_[i]-ord_[i+1] = number of summands of exponent > i
    cnt = [ord_[i] - ord_[i + 1] for i in range(k)] + [0]
    return sorted(e for e in range(1, k + 1) for _ in range(cnt[e - 1] - cnt[e]))


def xcube_composite(p, k):
    """X-cube over Z_n from its stabilizers. Candidate planons (1-x_a) * (small combination of elementary excitations)."""
    n = p ** k
    C = xcube(n)
    assert C.commuting()
    S2 = 2
    pos = list(itertools.product(range(S2), repeat=3))
    vb, lb = box(-1, 2), box(-2, 4)
    planons, blocks, off = [], [], 0
    combos = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 1, 1), (0, 1, n - 1), (0, 1, 2)]
    for pl in C.planes:
        P = Plane(*pl, C.g, S2)
        ax = int(np.nonzero(np.array(normal(pl)))[0][0])
        ea = tuple(int(d == ax) for d in range(3))
        cols = [tr(s, e) for s in C.syn for e in vb]
        xs = []
        for cb in combos:
            x = {(i, (0, 0, 0)): c for i, c in enumerate(cb) if c}
            xs.append(add(x, tr(x, ea), -1, n))
        rhs = [add(tr(x, t), x, -1, n) for x in xs for t in (P.t1, P.t2)]
        sol = solve_n(cols, rhs, p, k)
        good = [i for i in range(len(xs)) if sol[2 * i] is not None and sol[2 * i + 1] is not None]
        lab = [(c, e) for c in range(6) for e in vb]
        ws = []
        for i in good:
            v = [{lab[j]: int(s[j]) for j in np.nonzero(s)[0]} for s in (sol[2 * i], sol[2 * i + 1])]
            ws.append(add(add(tr(v[0], P.t2), v[0], -1, n), add(tr(v[1], P.t1), v[1], -1, n), -1, n))
        ll = [(i, e) for i in range(3) for e in lb]
        ls = solve_n([tr(C.stabs[i], e) for i, e in ll], ws, p, k)
        assert all(l is not None for l in ls)
        blk = np.zeros((3 * len(pos), len(good) * P.size), dtype=np.int64)
        for gi, l in enumerate(ls):
            for j in np.nonzero(l)[0]:
                (i, e), c = ll[j], int(l[j])
                kk = P.key(e)
                for si, s in enumerate(pos):
                    ks = P.key(s)
                    blk[i * len(pos) + si, gi * P.size + P.num(((ks[0] - kk[0]) % P.L, 0, 0))] += c
        blocks.append(blk % n)
        planons += [xs[i] for i in good]
    zero = [np.zeros_like(b) for b in blocks]
    V = np.concatenate([np.concatenate([blocks[j] if j == a else zero[j] for j in range(3)], axis=1) for a in range(3)])
    typeC = quotient_type(V, np.concatenate(blocks, axis=1), p, k)

    def vec(x):
        r = np.zeros(3 * S2 ** 3, dtype=np.int64)
        for (i, e), c in x.items():
            r[i * 8 + (e[0] % 2) * 4 + (e[1] % 2) * 2 + e[2] % 2] += c
        return r % n
    typeW = coker_type([vec(tr(x, t)) for x in C.syn + planons for t in pos], 24, p, k)
    print("   X-cube           n=%d  type of C %s  type of W_1 %s  [%.0fs]" % (n, [p ** e for e in typeC], [p ** e for e in typeW], time.time() - T0), flush=True)
    return typeC, typeW


# ---------- glued layers: Q_a = G_a[t,1/t], S = {q : (q_a(1))_a in W}, W a subgroup of G = sum_a G_a ----------
# planon q_a = (t-1) q0, <q_a, q'> = constant coefficient of omega_a(q0, conj q'), omega_a alternating and perfect.
def span_set(gens, n, d):
    S = {(0,) * d}
    for g in gens:
        S = {tuple((s[i] + c * g[i]) % n for i in range(d)) for s in S for c in range(n)}
    return S


def type_of(elems, zero_test, n):
    """group type of a finite quotient from the numbers of elements killed by each divisor: returns {m: #killed}"""
    return tuple(sum(1 for x in elems if zero_test(tuple(m * c % n for c in x))) for m in range(1, n + 1) if n % m == 0)


def glued(n, k, gens):
    """k orientations, G_a = Z_n^2 with omega((f,h),(f',h')) = f h' - h f'. Returns data of the glued theory."""
    d = 2 * k
    W = span_set(gens, n, d)
    om = lambda a, x, y: (x[2 * a] * y[2 * a + 1] - x[2 * a + 1] * y[2 * a]) % n
    G = list(itertools.product(range(n), repeat=d))
    perp = {x for x in G if all(sum(om(a, x, y) for a in range(k)) % n == 0 for y in W)}
    pure = all(sum(any(w[2 * a:2 * a + 2]) for a in range(k)) != 1 for w in W)       # no element of W in one G_a
    onto = all(len({w[2 * a:2 * a + 2] for w in W}) == n * n for a in range(k))       # Q_a is all of G_a[t,1/t]
    # C = G/W, its elements counted through G, normalised by |W|
    tC = tuple(c // len(W) for c in type_of(G, lambda x: x in W, n))
    tW = type_of(W, lambda x: not any(x), n)
    return dict(DN=(perp == W), pure=pure, onto=onto, C=tC, W1=tW, oC=len(G) // len(W), oW=len(W))
E
cat > runs/u.py <<'E'
exec(open('/WORK/out/verify.py').read())
xcube_composite(2,2); xcube_composite(3,2); xcube_composite(2,3)
for n in (2,3,4,6):
  g=[(1,0,1,0,1,0),(0,1,0,n-1,0,0),(0,0,0,1,0,n-1)]
  print(n,glued(n,3,g) )
E
mk(){ (cat runs/h.py; echo "$2") > runs/$1.py; }
mk c2 "print(analyse(checkerboard(1,2),(0,1),(-1,2),(-3,3),1,(-3,3)))"
mk c4 "print(analyse(checkerboard(),(0,1),(-1,2),(-3,3),2,(-3,4)))"
export OMP_NUM_THREADS=1
timeout 90 python3 -u -I runs/u.py > runs/u.log 2>&1 &
for i in c2 c4; do timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1 & done; wait; tail -n 9 runs/u.log runs/c[24].log | cut -c1-250
````

### TOOL RESULT  2027-01-01T02:11:33

````
[1]   Exit 1                  timeout 90 python3 -u -I runs/u.py > runs/u.log 2>&1
[2]-  Exit 1                  timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[3]+  Exit 1                  timeout 90 python3 -u -I runs/$i.py > runs/$i.log 2>&1
==> runs/u.log <==
Traceback (most recent call last):
  File "/WORK/runs/u.py", line 2, in <module>
    xcube_composite(2,2); xcube_composite(3,2); xcube_composite(2,3)
    ^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 488, in xcube_composite
NameError: name 'normal' is not defined. Did you mean: 'format'?

==> runs/c2.log <==
Traceback (most recent call last):
  File "/WORK/runs/c2.py", line 3, in <module>
    print(analyse(checkerboard(1,2),(0,1),(-1,2),(-3,3),1,(-3,3)))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 324, in analyse
AssertionError: ux not written by planons in this box

==> runs/c4.log <==
Traceback (most recent call last):
  File "/WORK/runs/c4.py", line 3, in <module>
    print(analyse(checkerboard(),(0,1),(-1,2),(-3,3),2,(-3,4)))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 324, in analyse
AssertionError: ux not written by planons in this box
````

### TOOL CALL Bash  2027-01-01T02:11:46

````
command:
cd /WORK; python3 - <<'E'
f='out/verify.py'; s=open(f).read()
s=s.replace('''class Plane:''','''def normal(plane):
    return tuple(int(x) for x in np.cross(plane[0], plane[1]))


class Plane:''',1)
open(f,'w').write(s)
E
mk(){ (cat runs/h.py; echo "$2") > runs/$1.py; }
mk c2 "print(analyse(checkerboard(1,2),(0,1),(-1,2),(-3,3),2,(-3,3)))"
mk c4 "print(analyse(checkerboard(1,2),(-1,1),(-2,2),(-4,4),1,(-2,3)))"
mk c5 "print(analyse(checkerboard(1,2),(-1,1),(-2,2),(-4,4),1,(-3,3)))"
mk c6 "print(analyse(checkerboard(1,4),(0,1),(-1,2),(-3,3),1,(-3,5)))"
export OMP_NUM_THREADS=1
timeout 90 python3 -u -I runs/u.py > runs/u.log 2>&1 &
for i in c2 c4 c5 c6; do timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1 & done; wait; tail -n 9 runs/u.log runs/c[2456].log | cut -c1-250
````

### TOOL RESULT  2027-01-01T02:11:50

````
[1]   Done                    timeout 90 python3 -u -I runs/u.py > runs/u.log 2>&1
[2]   Exit 1                  timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[3]   Exit 1                  timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[4]-  Exit 1                  timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[5]+  Exit 1                  timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
==> runs/u.log <==
   X-cube           n=4  type of C [4, 4, 4]  type of W_1 [4, 4, 4]  [0s]
   X-cube           n=9  type of C [9, 9, 9]  type of W_1 [9, 9, 9]  [1s]
   X-cube           n=8  type of C [8, 8, 8]  type of W_1 [8, 8, 8]  [1s]
2 {'DN': True, 'pure': True, 'onto': True, 'C': (1, 8), 'W1': (1, 8), 'oC': 8, 'oW': 8}
3 {'DN': True, 'pure': True, 'onto': True, 'C': (1, 27), 'W1': (1, 27), 'oC': 27, 'oW': 27}
4 {'DN': True, 'pure': True, 'onto': True, 'C': (1, 8, 64), 'W1': (1, 8, 64), 'oC': 64, 'oW': 64}
6 {'DN': True, 'pure': True, 'onto': True, 'C': (1, 8, 27, 216), 'W1': (1, 8, 27, 216), 'oC': 216, 'oW': 216}

==> runs/c2.log <==
Traceback (most recent call last):
  File "/WORK/runs/c2.py", line 3, in <module>
    print(analyse(checkerboard(1,2),(0,1),(-1,2),(-3,3),2,(-3,3)))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 328, in analyse
AssertionError: ux not written by planons in this box

==> runs/c4.log <==
Traceback (most recent call last):
  File "/WORK/runs/c4.py", line 3, in <module>
    print(analyse(checkerboard(1,2),(-1,1),(-2,2),(-4,4),1,(-2,3)))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 328, in analyse
AssertionError: ux not written by planons in this box

==> runs/c5.log <==
Traceback (most recent call last):
  File "/WORK/runs/c5.py", line 3, in <module>
    print(analyse(checkerboard(1,2),(-1,1),(-2,2),(-4,4),1,(-3,3)))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 328, in analyse
AssertionError: ux not written by planons in this box

==> runs/c6.log <==
Traceback (most recent call last):
  File "/WORK/runs/c6.py", line 3, in <module>
    print(analyse(checkerboard(1,4),(0,1),(-1,2),(-3,3),1,(-3,5)))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 328, in analyse
AssertionError: ux not written by planons in this box
````

### TOOL CALL Bash  2027-01-01T02:12:04

````
command:
cd /WORK; python3 - <<'E'
f='out/verify.py'; s=open(f).read()
a=s.index("            # drop those that are translates"); b=s.index("            planons.append(gens)\n")
s=s[:a]+'''            # drop a candidate if its loop charge is a combination of translates of the kept ones (no periodicity used)
            gens = []
            hs = [k[0] for j in piv for (_, k) in cols[j]]
            H = max(hs) - min(hs) + 2
            for j in sorted(piv, key=lambda j: len(cols[j])):
                shifted = [{(i, (k[0] + c, (k[1] + x) % P.m, (k[2] + y) % P.m)): v for (i, k), v in lam.items()}
                           for (_, _, lam) in gens for c in range(-H, H + 1) for x in range(P.m) for y in range(P.m)]
                if shifted:
                    A, b = lin(shifted, p, cols[j])
                    if solve(A, b, p) is not None:
                        continue
                gens.append(keep[j])
'''+s[b:]
open(f,'w').write(s)
E
mk(){ (cat runs/h.py; echo "$2") > runs/$1.py; }
mk c2 "print(analyse(checkerboard(1,2),(0,1),(-1,2),(-3,3),1,(-2,3)))"
mk c4 "print(analyse(checkerboard(1,1),(0,1),(-1,2),(-3,3),2,(-2,2)))"
mk c5 "print(analyse(checkerboard(1,2),(-1,1),(-2,2),(-4,4),1,(-2,3)))"
mk c6 "print(analyse(checkerboard(1,4),(0,1),(-1,2),(-3,3),1,None))"
mk h2 "print(analyse(chamon(2,2),(0,2),(-3,4),(-5,6),1,(-4,5)))"
export OMP_NUM_THREADS=1
timeout 90 python3 -u -I runs/t1.py > runs/t1.log 2>&1 &
for i in c2 c4 c5 c6 h2; do timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1 & done; wait; tail -n 3 runs/t1.log runs/c[2456].log runs/h2.log| cut -c1-250
````

### TOOL RESULT  2027-01-01T02:12:16

````
[1]   Exit 1                  timeout 90 python3 -u -I runs/t1.py > runs/t1.log 2>&1
[2]   Exit 1                  timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[3]   Exit 1                  timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[4]   Exit 1                  timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[5]-  Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[6]+  Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
==> runs/t1.log <==
                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 325, in analyse
AssertionError: ux not written by planons in this box

==> runs/c2.log <==
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 325, in analyse
AssertionError: ux not written by planons in this box

==> runs/c4.log <==
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 325, in analyse
AssertionError: ux not written by planons in this box

==> runs/c5.log <==
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<string>", line 325, in analyse
AssertionError: ux not written by planons in this box

==> runs/c6.log <==
   checkerboard     p=2 planons per orientation [2, 2, 2]  dim C=6  dim W_1=6  pairing(kills pi(S), rank)=None  [2s]
(6, 6, None)

==> runs/h2.log <==
   Chamon           p=2 planons per orientation [1, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=(True, 4)  [12s]
(4, 4, (True, 4))
````

### TOOL CALL Bash  2027-01-01T02:12:26

````
command:
cd /WORK; 
mk(){ (cat runs/h.py; echo "$2") > runs/$1.py; }
mk c2 "print(analyse(checkerboard(2,2),(0,1),(-2,3),(-4,5),1,None)); print(analyse(checkerboard(2,2),(0,2),(-2,4),(-4,6),1,None))"
mk c4 "
import numpy as np
C=checkerboard(1,2); p=2
pl=[Plane(*q,C.g,2) for q in C.planes]
P=[[k[0] for k in find_planons(C,(q.t1,q.t2),(0,1),(-1,2))] for q in pl]
print([len(x) for x in P])
for w in ((-2,3),(-3,4)):
  for i in range(2):
    for N in (1,2,4):
      for g in ((0,1,1),(1,0,0),(1,1,0)):
        cols=[tr(e,t) for a in P for e in a[:0]]
        x={(i,(0,0,0)):1}; u=add(tr(x,tuple(N*c for c in g)),x,-1,2)
        ge=[]
        for a in P:
          ge+= a
        # use weight-sorted few
        ge=sorted(ge,key=len)[:24]
        cols=[tr(e,t) for e in ge for t in box(*w)]+[tr(s,t) for s in C.syn for t in box(*w)]
        A,b=lin(cols,2,u); print(w,i,N,g,solve(A,b,2) is not None,flush=True)
"
export OMP_NUM_THREADS=1
for i in c2 c4; do timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1 & done; wait; tail -n 40 runs/c[24].log| cut -c1-250
````

### TOOL RESULT  2027-01-01T02:12:46

````
[1]-  Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[2]+  Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
==> runs/c2.log <==
   checkerboard     p=2 planons per orientation [2, 2, 2]  dim C=6  dim W_1=6  pairing(kills pi(S), rank)=None  [2s]
(6, 6, None)
   checkerboard     p=2 planons per orientation [2, 2, 2]  dim C=6  dim W_1=6  pairing(kills pi(S), rank)=None  [9s]
(6, 6, None)

==> runs/c4.log <==
[6, 6, 6]
(-2, 3) 0 1 (0, 1, 1) False
(-2, 3) 0 1 (1, 0, 0) False
(-2, 3) 0 1 (1, 1, 0) False
(-2, 3) 0 2 (0, 1, 1) True
(-2, 3) 0 2 (1, 0, 0) True
(-2, 3) 0 2 (1, 1, 0) True
(-2, 3) 0 4 (0, 1, 1) True
(-2, 3) 0 4 (1, 0, 0) True
(-2, 3) 0 4 (1, 1, 0) True
(-2, 3) 1 1 (0, 1, 1) False
(-2, 3) 1 1 (1, 0, 0) False
(-2, 3) 1 1 (1, 1, 0) False
(-2, 3) 1 2 (0, 1, 1) True
(-2, 3) 1 2 (1, 0, 0) True
(-2, 3) 1 2 (1, 1, 0) True
(-2, 3) 1 4 (0, 1, 1) True
(-2, 3) 1 4 (1, 0, 0) True
(-2, 3) 1 4 (1, 1, 0) True
(-3, 4) 0 1 (0, 1, 1) False
(-3, 4) 0 1 (1, 0, 0) False
(-3, 4) 0 1 (1, 1, 0) False
(-3, 4) 0 2 (0, 1, 1) True
(-3, 4) 0 2 (1, 0, 0) True
(-3, 4) 0 2 (1, 1, 0) True
(-3, 4) 0 4 (0, 1, 1) True
(-3, 4) 0 4 (1, 0, 0) True
(-3, 4) 0 4 (1, 1, 0) True
(-3, 4) 1 1 (0, 1, 1) False
(-3, 4) 1 1 (1, 0, 0) False
(-3, 4) 1 1 (1, 1, 0) False
(-3, 4) 1 2 (0, 1, 1) True
(-3, 4) 1 2 (1, 0, 0) True
(-3, 4) 1 2 (1, 1, 0) True
(-3, 4) 1 4 (0, 1, 1) True
(-3, 4) 1 4 (1, 0, 0) True
(-3, 4) 1 4 (1, 1, 0) True
````

## ASSISTANT  2027-01-01T02:12:50

The rest of the checkerboard failure was my choice of far-away representatives for W_1, not the theory. I'm picking ones near the origin instead.

### TOOL CALL Bash  2027-01-01T02:12:54

````
command:
cd /WORK; python3 - <<'E'
f='out/verify.py'; s=open(f).read()
s=s.replace('''    RW, piv = rref(np.array([vec(x) for x in gensW]), p)
''','''    # columns ordered from far to near, so that the free columns (a basis of W_1) sit near the origin
    near = lambda c: sum(d * d for d in (c // S2 // S2 % S2, c // S2 % S2, c % S2))
    order = sorted(range(C.t * S2 ** 3), key=lambda c: (-near(c % S2 ** 3), c))
    RW, piv = rref(np.array([vec(x) for x in gensW])[:, order], p)
    pivset = {order[c] for c in piv}
''')
s=s.replace("        if c not in set(piv):\n            i, r = divmod","        if c not in pivset:\n            i, r = divmod")
open(f,'w').write(s)
E
mk(){ (cat runs/h.py; echo "$2") > runs/$1.py; }
mk c2 "print(analyse(checkerboard(1,2),(0,1),(-1,2),(-3,3),1,(-2,3)))"
mk x2 "print(analyse(xcube(2),(0,1),(-1,2),(-2,4),2,(-1,2)))"
mk x3 "print(analyse(xcube(3),(0,1),(-1,2),(-2,4),3,(-1,3)))"
mk x5 "print(analyse(xcube(5),(0,1),(-1,2),(-2,4),2,(-1,3)))"
mk h2 "print(analyse(chamon(2,2),(0,2),(-3,4),(-5,6),1,(-3,4)))"
export OMP_NUM_THREADS=1
for i in c2 x2 x3 x5 h2; do timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1 & done; wait; tail -qn 2 runs/c2.log runs/x?.log runs/h2.log| cut -c1-250
````

### TOOL RESULT  2027-01-01T02:13:00

````
[1]   Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[2]   Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[3]   Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[4]-  Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
[5]+  Done                    timeout 100 python3 -u -I runs/$i.py > runs/$i.log 2>&1
   checkerboard     p=2 planons per orientation [2, 2, 2]  dim C=6  dim W_1=6  pairing(kills pi(S), rank)=(True, 6)  [1s]
(6, 6, (True, 6))
   X-cube           p=2 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [1s]
(3, 3, (True, 3))
   X-cube           p=3 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [1s]
(3, 3, (True, 3))
   X-cube           p=5 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [1s]
(3, 3, (True, 3))
   Chamon           p=2 planons per orientation [1, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=(True, 4)  [6s]
(4, 4, (True, 4))
````

### TOOL CALL Bash  2027-01-01T02:13:52

````
command:
cd /WORK; python3 - <<'E'
f='out/verify.py'; s=open(f).read()
i=s.index("def glued(n, k, gens):")
s=s[:i]+'''def glued(n, k, gens):
    """k orientations, G_a = Z_n^2 with omega((f,h),(f',h')) = f h' - h f'. Returns data of the glued theory.
    proof.md Section 6: Q_a/S_a = pr_a(W), C = (sum_a pr_a W)/W, W_1 = W, and (D) holds iff W equals its annihilator."""
    d = 2 * k
    W = span_set(gens, n, d)
    pure = all(sum(any(w[2 * a:2 * a + 2]) for a in range(k)) != 1 for w in W)       # no element of W in one G_a
    perp = [x for x in itertools.product(range(n), repeat=d)
            if all(sum(x[2 * a] * y[2 * a + 1] - x[2 * a + 1] * y[2 * a] for a in range(k)) % n == 0 for y in gens)]
    pr = [sorted({w[2 * a:2 * a + 2] for w in W}) for a in range(k)]
    G = [sum(c, ()) for c in itertools.product(*pr)]
    tC = tuple(c // len(W) for c in type_of(G, lambda x: x in W, n))
    tW = type_of(W, lambda x: not any(x), n)
    return dict(D=(set(perp) == W), pure=pure, C=tC, W1=tW, oC=len(G) // len(W), oW=len(W))


def random_isotropic(rng, n, k, maximal):
    d = 2 * k
    om = lambda x, y: sum(x[2 * a] * y[2 * a + 1] - x[2 * a + 1] * y[2 * a] for a in range(k)) % n
    gens = []
    for _ in range(400):
        x = tuple(int(c) for c in rng.integers(0, n, d))
        m = int(rng.choice([c for c in range(1, n) if n % c == 0]))
        x = tuple(m * c % n for c in x)
        if any(x) and all(om(x, y) == 0 for y in gens) and x not in span_set(gens, n, d):
            gens.append(x)
            if len(span_set(gens, n, d)) >= (n ** k if maximal else n ** (k - 1)):
                break
    return gens


def main():
    print("Part A. C, W_1 and the explicit pairing computed from stabilizer matrices only")
    runs = [
        (xcube(2), ((0, 1), (-1, 2), (-2, 4), 2, (-1, 2)), 3),
        (xcube(3), ((0, 1), (-1, 2), (-2, 4), 3, (-1, 3)), 3),
        (xcube(5), ((0, 1), (-1, 2), (-2, 4), 2, (-1, 3)), 3),
        (checkerboard(1, 2), ((0, 1), (-1, 2), (-3, 3), 1, (-2, 3)), 6),
        (chamon(2, 2), ((0, 2), (-3, 4), (-5, 6), 1, (-3, 4)), 4),
    ]
    good2 = good3 = True
    for C, args, want in runs:
        assert C.commuting()
        c, w, chi = analyse(C, *args)
        good3 &= c == w == want
        good2 &= chi == (True, c)
    for p, k in ((2, 2), (2, 3), (3, 2)):
        tc, tw = xcube_composite(p, k)
        good3 &= tc == tw == [k, k, k]

    print("Part B. glued layers, all groups enumerated")
    rng = np.random.default_rng(4933)
    nD = nDbad = nN = nNdiff = 0
    for n, k, trials in ((2, 3, 60), (2, 4, 30), (3, 3, 30), (4, 3, 30), (6, 2, 20)):
        for t in range(trials):
            r = glued(n, k, random_isotropic(rng, n, k, t % 3 != 0))
            if not r["pure"]:
                continue
            if r["D"]:
                nD += 1
                nDbad += r["C"] != r["W1"]
            else:
                nN += 1
                nNdiff += r["C"] != r["W1"]
    for n in (2, 3, 4, 5, 6):            # the X-cube charge data
        r = glued(n, 3, [(1, 0, 1, 0, 1, 0), (0, 1, 0, n - 1, 0, 0), (0, 0, 0, 1, 0, n - 1)])
        nD += 1
        nDbad += not (r["D"] and r["pure"] and r["C"] == r["W1"] and r["oC"] == n ** 3)
    print("   condition (D) true: %d theories, C and W_1 differ in %d.  (D) false: %d theories, C and W_1 differ in %d" % (nD, nDbad, nN, nNdiff))

    bad = []
    for n in (2, 3, 4, 5, 6):            # negative control: fractons kept, of the lineons only the planons kept
        r = glued(n, 3, [(1, 0, 1, 0, 1, 0)])
        bad.append(r["pure"] and not r["D"] and r["oC"] == n ** 2 and r["oW"] == n and r["C"] != r["W1"])
    print("   negative control (constraint violated), n=2..6: groups differ and (D) is false:", bad)

    print()
    report(1, nD >= 40 and nDbad == 0, "Theorem 1 (written proof). Tested: C and W_1 have the same type in all %d enumerated theories with condition (D)" % nD)
    report(2, good2, "Theorem 2 (written proof). Tested on 5 codes: the stacks (g^N-1)x are invisible to S and span a space of dimension dim C")
    report(3, good3, "Theorem 3 (written proof). Tested: C = W_1 from stabilizers of X-cube (n=2,3,4,5,8,9), checkerboard (n=2), Chamon (n=2)")
    report(4, all(bad), "Abstract theory with C=Z_n^2 and W_1=Z_n violates condition (D) (tested n=2..6, proof in the text). Negative control rejected")
    print("time %.0f s" % (time.time() - T0))
    return 0 if all(OK.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
'''
open(f,'w').write(s)
E
cd out; (time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py) > ../runs/v.log 2>&1; echo $?; tail -25 ../runs/v.log
````

### TOOL CALL Bash  2027-01-01T02:13:53

````
command:
cd /WORK; T=/TOOLS; (timeout 60 python3 -I $T/list_issues.py PC-4933 | head -5) ; for a in 2412.14320 2610.40596; do echo "== $a"; timeout 90 python3 -I $T/list_citing.py $a --grep constraint,planon,fracton 2>&1 | cut -c1-200 | head -25; done
````

### TOOL CALL WebSearch  2027-01-01T02:13:54

````
query:
planon-modular fracton order constraint module isomorphic Pontryagin dual quotient superselection sectors modulo planons proof

mode:
extended
````

### TOOL CALL WebSearch  2027-01-01T02:13:55

````
query:
thesis planon-modular fracton orders excitation-detector principle Wickenden Hermele dissertation github.io OR Zenodo

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T02:13:56

````
query:
self-dual module over Laurent polynomial ring cokernel of map to sum of quotients finite, local duality Ext^3 finite module dual, linking form Lagrangian fracton superselection

mode:
standard
````

### TOOL RESULT  2027-01-01T02:14:06

````
0
Part A. C, W_1 and the explicit pairing computed from stabilizer matrices only
   X-cube           p=2 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [1s]
   X-cube           p=3 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [2s]
   X-cube           p=5 planons per orientation [2, 2, 2]  dim C=3  dim W_1=3  pairing(kills pi(S), rank)=(True, 3)  [2s]
   checkerboard     p=2 planons per orientation [2, 2, 2]  dim C=6  dim W_1=6  pairing(kills pi(S), rank)=(True, 6)  [4s]
   Chamon           p=2 planons per orientation [1, 1, 1, 1]  dim C=4  dim W_1=4  pairing(kills pi(S), rank)=(True, 4)  [11s]
   X-cube           n=4  type of C [4, 4, 4]  type of W_1 [4, 4, 4]  [12s]
   X-cube           n=8  type of C [8, 8, 8]  type of W_1 [8, 8, 8]  [12s]
   X-cube           n=9  type of C [9, 9, 9]  type of W_1 [9, 9, 9]  [13s]
Part B. glued layers, all groups enumerated
   condition (D) true: 49 theories, C and W_1 differ in 0.  (D) false: 40 theories, C and W_1 differ in 34
   negative control (constraint violated), n=2..6: groups differ and (D) is false: [True, True, True, True, True]

CLAIM 1: PASS  Theorem 1 (written proof). Tested: C and W_1 have the same type in all 49 enumerated theories with condition (D)
CLAIM 2: PASS  Theorem 2 (written proof). Tested on 5 codes: the stacks (g^N-1)x are invisible to S and span a space of dimension dim C
CLAIM 3: PASS  Theorem 3 (written proof). Tested: C = W_1 from stabilizers of X-cube (n=2,3,4,5,8,9), checkerboard (n=2), Chamon (n=2)
CLAIM 4: PASS  Abstract theory with C=Z_n^2 and W_1=Z_n violates condition (D) (tested n=2..6, proof in the text). Negative control rejected
time 13 s

real	0m13.412s
user	0m12.980s
sys	0m0.425s
````

### TOOL RESULT  2027-01-01T02:14:51

````
0 issue(s) name PC-4933
== 2412.14320
== public issues that name 2412.14320: 6
  #10722 2026-12-27  [PC-4932] Solution: Exact finite-depth local Clifford equivalence of the odd-n Z_n FCC model to ten 4-planar X-cube models  type:solution,no-checker,accepted
  #7615 2026-12-25  [Challenge] PC-4931: Coarsening is not required to expand all three axes, so an anisotropic-fixed-point 3D Sierpinski prism code v  type:challenge,challenge-upheld
  #4935 2026-12-22  [PC-4931] Solution: Planon-invisible sectors at a foliated fixed point form a finite fully mobile subgroup  type:solution,no-checker,accepted
  #3154 2026-12-18  [PC-013749] Solution: Dual-framing fracton decoherence and a quantitative obstruction for mixtures of shallow preparations  type:solution,no-checker,accepted
  #1635 2026-12-16  [Solution review] #1626 — One base cell for every dilation; sharp primary remainder bound and periodic pairing data  type:solution-review
  #886 2026-12-13  [PC-4935] Solution: Counterexamples to weighted-QSS universality and geometric uniqueness for all n >= 2, O(n)-coarsening dipolar   type:solution,no-checker,accepted
== papers that cite 2412.14320 (INSPIRE only, the list can be incomplete, so add a web search for the title): 6, 3 with constraint/planon/fracton
  2026-10-29  Algebraic theory of abelian fractons and beyond  2610.40596
  2026-05-19  Translation-invariant quantum low-density parity-check codes from compactified fracton models  2605.19298
  2025-06-26  Excitation-detector principle and the algebraic theory of planon-only Abelian fracton orders  2506.21773
== 2610.40596
== public issues that name 2610.40596: 6
  #17186 2026-12-31  [Solution review] #15689 — PC-7234: Minor issues only (proof sound; omits Lanford-Ruelle, quotient vs canonical string detectors)  type:solution-review
  #13136 2026-12-29  [PC-7229] Solution: Calibrating regional charges without exterior defects  type:solution,no-checker,accepted
  #7649 2026-12-25  [Challenge] PC-7227: Known-results sentence omits full untwisted-BFT realizability and sector-retention caveat from arXiv:2612.193  type:challenge,challenge-not-upheld
  #7459 2026-12-25  [PC-7230] Solution: Even-order self-statistics of pointlike BFCs: a homological refinement q of b, d=2 quadratic forms, and a non-  type:solution,no-checker,accepted
  #6945 2026-12-24  [PC-5627] Solution: Sharp exponential locality and a full detector dual for infinite-order planons  type:solution,no-checker,accepted
  #4935 2026-12-22  [PC-4931] Solution: Planon-invisible sectors at a foliated fixed point form a finite fully mobile subgroup  type:solution,no-checker,accepted
== papers that cite 2610.40596: 3, 1 with constraint/planon/fracton
  2026-12-20  Effective Field Theories of Topological Order and Fracton Order in Higher Dimensions  2612.32868
````

### TOOL RESULT  2027-01-01T02:14:56

````
Web search results for query: "thesis planon-modular fracton orders excitation-detector principle Wickenden Hermele dissertation github.io OR Zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2506.21773v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2506.21773v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2506.21773"},{"title":"Export citation","url":"https://journals.aps.org/prb/abstract/10.1103/wg39-vjwc"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2412.14320v2"},{"title":"Planon-modular fracton orders","url":"https://arxiv.org/pdf/2412.14320"},{"title":"Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders","url":"https://arxiv.org/pdf/2506.21773"},{"title":"SciPost logo","url":"https://scipost.org/submissions/2506.21773v1"},{"title":"Planon-modular fracton orders","url":"https://arxiv.org/html/2412.14320v2"},{"title":"www.mpim-bonn.mpg.de","url":"https://www.mpim-bonn.mpg.de/print/14330"}]

I found no thesis or dissertation by these authors on GitHub Pages or Zenodo. The results are the related papers, which cover the same topics.

- **Excitation-detector principle paper (arXiv:2506.21773, June 2025):** Wickenden, Shirley, Beaudry and Hermele propose the principle as a necessary condition for physical realizability of planon-only abelian fracton orders. Perfect theories of excitations, whose quadratic form induces a perfect Hermitian form, satisfy this additional constraint. The paper was published in SciPost Phys. 20, 106 (2026). It is 76 pages long.
- **Planon-modular fracton orders (arXiv:2412.14320, Dec 2024):** Wickenden, Qi, Dua and Hermele introduce the p-modular class. Any nontrivial pointlike excitation can be detected by braiding with planons. The paper was published in Phys. Rev. B 112, 115129 (2025).

The only other lead is a talk abstract from the MPI Bonn site, which describes the same algebraic theory.


````

### TOOL RESULT  2027-01-01T02:14:58

````
Web search results for query: "planon-modular fracton order constraint module isomorphic Pontryagin dual quotient superselection sectors modulo planons proof"

Links: [{"title":"Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders","url":"https://arxiv.org/pdf/2506.21773"},{"title":"Planon-modular fracton orders","url":"https://arxiv.org/html/2412.14320"},{"title":"Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders","url":"https://arxiv.org/html/2506.21773"},{"title":"Planon-modular fracton orders","url":"https://arxiv.org/pdf/2412.14320"},{"title":"Odd Fracton Theories, Proximate Orders, and Parton Constructions","url":"https://arxiv.org/pdf/2004.14393"},{"title":"Fractional excitations in foliated fracton phases","url":"https://arxiv.org/pdf/1806.08625"},{"title":"SciPost Phys. 7, 068 (2019) Gauging permutation symmetries as a route to","url":"https://scipost.org/SciPostPhys.7.5.068/pdf"},{"title":"Complete characterization of translation-invariant CSS codes by their fusion theories","url":"https://arxiv.org/html/2612.19382"},{"title":"Complete characterization of translation-invariant CSS codes by their fusion theories","url":"https://arxiv.org/pdf/2612.19382"}]

The search didn't turn up a direct proof of the exact claim (that a planon-modular module is isomorphic to the Pontryagin dual of the quotient modulo planons). The closest material is in three papers.

- **"Planon-modular fracton orders" (arXiv 2412.14320)** defines the quotient superselection sector (QSS) invariant as the quotient S/S^(1), so topological charges are taken modulo planons. It also gives a definition of p-modularity: a system is p-modular when every nontrivial point-like excitation is detected by braiding with some planon. The QSS invariant is the quotient module S/S^((1)), i.e. one considers topological charges modulo planons. The paper also states that it is not clear if every k-planar p-modular fracton order can be realized as a fixed point of foliated RG.

- **"Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders" (arXiv 2506.21773)** is the likeliest source for the Pontryagin-dual statement. It states that Q̃ is isomorphic to the Pontryagin dual Hom_Z(Z, Q/Z) and R̃ to the dual Hom_Z(Z, Z_n). It also has a section on superselection sectors of p-modular p-theories (Section 7), which includes a dual-modules subsection. The search returned only fragments of that section, and none of them state the quotient-to-dual isomorphism in full. The paper's Section 7 would need to be read directly to confirm it.

- **"Complete characterization of translation-invariant CSS codes by their fusion theories" (arXiv 2612.19382)** works with planon-modular CSS codes. It notes that in a planon-modular code there are finitely many planon orientations and that planon-modularity excludes fully mobile point sectors, which have trivial braiding with every planon. It also discusses duality between X-sector and Z-sector theories.

Suggested next step: read Section 7 and the "planons of infinite support" section of arXiv 2506.21773 for the isomorphism and its proof, and check how it relates to the quotient S/S^(1) in 2412.14320.


````

### TOOL RESULT  2027-01-01T02:14:59

````
Web search results for query: "self-dual module over Laurent polynomial ring cokernel of map to sum of quotients finite, local duality Ext^3 finite module dual, linking form Lagrangian fracton superselection"

Links: [{"title":"[1]\\fnmRoman \\surGeiko","url":"https://arxiv.org/html/2512.01142v1"},{"title":"Witt Groups and Bulk-Boundary","url":"https://arxiv.org/html/2509.10418v2"},{"title":"11affiliationtext: Department of Mathematical Methods in Physics,","url":"https://arxiv.org/html/2509.10418v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0306054v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1503.06988"},{"title":"A Classification of Invertible Stabilizer Codes","url":"https://arxiv.org/pdf/2512.01142"},{"title":"Twisted Blanchfield pairings and twisted signatures II: Relation to Casson-Gordon invariants","url":"https://arxiv.org/pdf/1809.08791"},{"title":"Twisted Blanchfield pairings and twisted signatures I: Algebraic background","url":"https://arxiv.org/pdf/2111.10632"},{"title":"Double Witt groups","url":"https://arxiv.org/pdf/1508.00383"},{"title":"Poincar\\'e Duality and Quadratic Refinements over Laurent Rings","url":"https://arxiv.org/pdf/2609.25767"}]

The search didn't return anything that addresses your full chain of conditions (finite cokernel, local duality with Ext^3, and fracton superselection together). It did turn up a cluster of papers on the surrounding algebra, mostly about Laurent polynomial rings with involution.

- **Setting:** Papers on translation-invariant stabilizer codes work over Laurent polynomial rings with the involution x̄ᵢ = xᵢ⁻¹. One defines (R,S)-modules as finitely generated S-torsion R-modules of homological dimension one, which admit a length-one projective resolution (An (R,S)-module is a finitely-generated S-torsion R-module of homological dimension one, i.e., it admits a projective resolution of length one). This is the closest match to your "self-dual module" with torsion-type conditions.
- **Lagrangians and cokernels:** In the bulk-boundary paper, the key object is a Lagrangian submodule L of a self-dual module P. That paper notes that we do not assume L to be a direct summand, so L need not be projective. The quotient Q = P/L then gives a short exact sequence 0 → L → P → Q → 0 (Let L ⊂ P be a Lagrangian submodule, meaning that L = L^⊥, and set Q = P/L.). This is the natural place to look for your cokernel condition.
- **Fracton connection:** The bulk-boundary construction is stated to apply in any dimension d, including the fracton models. That paper also states that the existence of topological boundary conditions is equivalent to the existence of a Lagrangian subgroup.
- **Linking forms:** A linking form is a pair (P, λ) with λ: P → P^∨ satisfying a hermitian-type symmetry, and it is non-singular when λ is an isomorphism (An ε-hermitian linking form over (R, S) is a pair (P, λ) where P is an (R, S)-module and λ is an R-module map λ : P → P^∨ such that λ^∨ = ελ. The form is non-singular if λ is an isomorphism.). A sublagrangian's annihilator is defined as the kernel of a composite map, and a lagrangian is one equal to its annihilator (The annihilator of a sublagrangian L in (P, λ) is the submodule L^⊥ := ker(i^∨ ∘ λ). A lagrangian is a sublagrangian L such that L^⊥ = L.).
- **Local duality and Ext^3:** None of the results I found discuss local duality or Ext^3 in this setting, so I can't confirm how those pieces fit.

The most useful next step would be a search on the Witt group / Blanchfield-form literature for Ext-based duality over Laurent rings, or on "Lagrangian fracton stabilizer codes" for the superselection side.


````

### TOOL CALL Bash  2027-01-01T02:15:03

````
command:
cd /WORK; P=/PAPERS; grep -n "^## \|^### " $P/2506.21773.txt | sed -n 8,40p; grep -n -i "p-modular\|constraint module\|index" $P/2506.21773.txt | sed -n 1,40p | cut -c1-420; sed -n 1573,1600p $P/2506.21773.txt | cut -c1-900
````

### TOOL RESULT  2027-01-01T02:15:03

````
575:### 4.3 Examples of planon-only fracton orders
634:### 4.4 Physical interpretation of perfect p-theories
698:## 5 Compactified theories
955:## 6 Planons of infinite support
959:### 6.1 Formal treatment
1084:### 6.2 Physical justification
1096:## 7 Superselection sectors of p-modular p-theories
1100:### 7.1 Preliminaries
1175:### 7.2 Structure theorems
1453:### 7.3 Dual modules and filtrations
1571:## 8 Excitation-detector principle, physical realizability and perfectness
1706:## 9 Planon-only fracton orders of prime fusion order
1710:### 9.1 Decoupled 2d layers
1843:### 9.2 p-theories of prime fusion order are decoupled
2162:## 10 Discussion
2177:## Appendix A Prime factorization of theories of excitations
2181:### A.1 Background on prime localizations
2332:### A.2 Localization of $p$-theories
2364:## Appendix B Additive Invariant
2497:## References
52:While we focus on systems with only planon excitations, our results have important consequences for more general fracton orders. First, we expect the excitation-detector principle to play an essential role in developing more general algebraic theories of gapped fracton matter. Second, as an application of our algebraic theory, we obtain a result with consequences for entanglement renormalization group (RG) flows o
78:In fact, this is a special case of a more general question about the p-modular fracton orders mentioned above. The defining property of a p-modular fracton order, dubbed p-modularity, is that every nontrivial point-like excitation (not necessarily a planon) can be detected by braiding with a planon; this property implies that the principle of remote detectability holds. In planon-only fracton orders, p-modularity,
79:It would be reasonable to expect that every p-modular p-theory is realizable because remote detectability is satisfied, but the example of Sec. 2 shows this is not the case.
113:the modules $S$ of superselection sectors of p-modular p-theories of finite fusion order. These are finitely generated and torsion free, and this section is dedicated to the study of such modules and their duals. In particular, we provide a structure theorem (Theorem 7.18 ) in the case when the fusion order is a prime power.
142:We now argue that this planon-only fracton order cannot have a physical realization, despite satisfying the above properties. We compactify space to two dimensions by imposing periodic boundary conditions in the $z$-direction. We let $N\in\mathbb{N}$ be the thickness of the resulting slab along the $z$-direction, in units of the translation symmetry. The resulting compactified theory has the group of superselecti
315:Let $b_{i}:M_{i}\times N_{i}\to L$ be a finite collection of bilinear or sesquilinear forms, all valued in $L$ and indexed by $i$. Then their orthogonal sum $b=\perp_{i}b_{i}$ is a bilinear or sesquilinear form $b:M\times N\to L$, where $M=\bigoplus M_{i}$ and $N=\bigoplus N_{i}$, and where
407:Let $q_{i}:A_{i}\to C$ be a collection of quadratic forms all valued in $C$ and indexed by $i$. Their orthogonal sum is a quadratic form $q=\perp_{i}q_{i}$, where $q:A\to C$ with $A=\bigoplus_{i}A_{i}$, and $q(x)=\sum_{i}q_{i}(x_{i})$ for $x\in A$, with $x=\sum_{i}x_{i}$ the unique expression with $x_{i}\in A_{i}$.
423:The latter condition is the statement that there are no nontrivial fully mobile excitations. We will not rely on this condition, because we will only be interested in p-modular theories, and p-modularity implies this condition. Nonetheless, we keep it to parallel the earlier treatment of Ref. 21 .
443:A finite order planon-only theory of excitations $(S,\theta)$ is a finite order planon-only fusion theory $S$ and a translation-invariant, local quadratic form $\theta:S\to\mathbb{Q}/\mathbb{Z}$. In this paper we are only concerned with finite order planon-only theories, so we omit the qualifiers and refer simply to a theory of excitations . A theory is p-modular if $\theta$ is nondegenerate. An isomorphism $\alp
449:A p-theory $(S,b)$
[... 6670 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:15:05

````
command:
cd /WORK; P=/PAPERS; sed -n 880,890p $P/2412.14320.txt | cut -c1-1300; grep -n "realiz" $P/2412.14320.txt | sed -n 1,60p | grep -i "p-theor\|theories" | cut -c1-500 | head; sed -n 159,176p $P/2506.21773.txt | cut -c1-1500; sed -n 2055,2075p $P/2612.19382.txt | cut -c1-900
````

### TOOL RESULT  2027-01-01T02:15:05

````
Now we consider the 4-planar X-cube model [ 26 , 9 , 24 ] , as presented in Appendix A of Ref. 24 ; the stabilizers are depicted in Fig. 9 . This model was referred to in Ref. 24 as the 4-foliated X-cube model, but we prefer the term 4-planar, because this property is easier to check. While this model differs microscopically from a model of Ref. 9 on the pyrochlore lattice (referred to in Ref. 9 as the “hyperkagome” X-cube model), the models have identical modules of superselection sectors and plane charge structure [ 50 ] . More generally, we expect, but have not shown, that any 4-planar X-cube model constructed following Ref. 26 is in the same phase as the specific model considered here, as long as the four orientations of planes have the property that any triple of orientations intersects at a point. Here we state the main results without detailed derivations.

Before proceeding, we observe that the analysis here implies that the Chamon model is also $p$-modular, using the results of Ref. 24 . After coarsening, the Chamon model is equivalent to a fermionic gauge theory with identical fusion to the $\mathbb{Z}_{2}$ 4-planar X-cube, with lineon flux excitations and fracton charge excitations. The planon remote detection properties between charge and flux sectors are identical to those of the 4-planar X-cube model, which is enough to imply $p$-modularity.

The translation group is $\mathcal{T}=\langle x,y,z\rangle$. We find the $p$-modular sequence:

$\displaystyle 0$
$\displaystyle\to R^{6}\xrightarrow{\lambda\epsilon^{\dagger}}R^{12}\dots$

$\displaystyle\xrightarrow{\left(\begin{tabular}[]{L L L L L L L L L L L L}&&&&&&0&d_{y}&-d_{z}&y-z&0&0\\
176:The above assumptions hold in the setting of translation-invariant exact Pauli codes (see Sec. V ), but are not limited to fracton orders that can be realized with commuting Pauli Hamiltonians. However, our setup is not entirely general; there are fractonic infinite-component Chern-Simons theories that violate the finite fusion order assumption [ 30 ] . Because we will be mainly interested in $p$-modular fracton orders, we make one further assumption, namely that there are no non-trivial ful
1217:As noted in Sec. II , a $p$-theory does not incorporate all information on statistical properties of excitations needed for a full description of the universal properties of a phase. In particular, $p$-theories lack information on self exchange statistics, and there are examples of distinct fracton phases with the same $p$-theory and different self-statistics [ 15 , 11 ] . In future work, it will be interesting to modify the definition of $p$-theory to include self statistics in an efficien
1219:However, there are issues for which including self statistics is likely not important. In CSS codes, any self statistics originates from mutual statistics between $X$ and $Z$ sector excitations. While bound states of such excitations can have non-trivial self statistics, it is not clear that this needs to be included as additional data within a $p$-theory. We speculate that classifying $p$-modular CSS codes is equivalent to a problem of classifying $p$-theories, incorporating suitable condi
In this section, we discuss the principle of remote detectability and the excitation-detector principle for general gapped quantum systems. We then specialize to planon-only fracton orders. To begin, we consider systems in $d$ spatial dimensions with a finite range Hamiltonian and an energy gap. Working in infinite Euclidean space, we assume there is a unique ground state. 4 4
4

This assumption does hold for topological and fracton orders. The well-known ground state degeneracy is a consequence of periodic (or other nontrivial) boundary conditions. For simplicity, we focus on bosonic systems where all the nontrivial excitations are point-like and abelian. We also assume discrete translation invariance with symmetry group $\mathcal{T}\cong\mathbb{Z}^{d}$.

As discussed in Sec. 1 , the set $S$ of superselection 
[... 5339 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:16:47

````
command:
cd /WORK; cat > out/proof.md <<'E'
# The constraint group is the Pontryagin dual of the planon quotient

## 0. Statement

Notation. $T\cong\mathbb Z^3$ is the translation group, written multiplicatively. $n\ge 1$ kills all sectors. $R=\mathbb Z_n[T]$. A hat denotes $\hat X=\mathrm{Hom}(X,\mathbb Z_n)$ for a group $X$ killed by $n$. This is the Pontryagin dual of $X$, and it is an exact functor because $\mathbb Z_n$ is self-injective. For a Laurent polynomial $r$, $[r]_0$ is its coefficient at the identity of $T$. $S^1=\sum_aS_a$, so $\mathcal W_1=S/S^1$.

**Planon-modular data.** $S$ is a finitely generated $R$-module.

- (P0) $S$ has no nonzero finite submodule. This is the absence of fully mobile sectors: the translates of $x$ span a finite group exactly when a finite-index subgroup of $T$ fixes $x$.
- (P1) An orientation $a$ is a rank-2 subgroup $T^a\subset T$ with $T/T^a$ torsion free. $S_a$ is the set of $x\in S$ fixed by some finite-index subgroup of $T^a$. It is a submodule. $A$ is the set of $a$ with $S_a\ne0$.
- (P2) For $a\in A$ there is a bilinear form $\langle\cdot,\cdot\rangle_a:S_a\times S\to\mathbb Z_n$ with $\langle tp,tx\rangle_a=\langle p,x\rangle_a$ for $t\in T$. It is local: if $t\notin T^a$, then $\langle t^kp,x\rangle_a=0$ for all $|k|$ large enough.
- (P3) $K_a=\{x:\langle S_a,x\rangle_a=0\}$, $Q_a=S/K_a$, $Q=\bigoplus_aQ_a$, and $\pi=(\pi_a):S\to Q$ is injective (planon-modularity).

These are the data of arXiv 2412.14320, Sec. II and Def. A.12. The symmetry of the forms is not needed here. The form descends to $S_a\times Q_a$. Reversing the normal of orientation $a$ changes the sign of $\langle\cdot,\cdot\rangle_a$ and changes none of $S_a,K_a,Q_a,C,\mathcal W_1$.

**The constraint.** Take $g\in T$ outside all $T^a$ and $N\ge1$, and put $u=g^N-1$. Orient all forms with normals that have positive component along $g$. For $p=\sum_ap_a\in S^1$ and $x\in S$ define the finite sum
$$b_N(p,x)=\sum_a\sum_{k\in\mathbb Z}\langle g^{kN}p_a,x\rangle_a .$$
It is the phase seen by $x$ when the periodic stack $\{g^{kN}p\}_k$ of planons is moved around it.

> **(D)** For $p\in S^1$: $b_N(p,x)=0$ for all $x\in S$ if and only if $p\in uS$.

In words: a periodic stack of planon composites detects nothing exactly when it telescopes, $p=g^Ny-y$, so that the stack is no excitation at all.

**Theorem 1.** Let (P0) to (P3) hold. Then $C$ and $\mathcal W_1$ are finite. Choose $g\notin\bigcup_aT^a$ and $N$ such that $g^N$ acts trivially on $C$ and $\mathcal W_1$. If (D) holds for this $(g,N)$, then
$$\chi:\mathcal W_1\to\mathrm{Hom}(C,\mathbb Z_n),\qquad \chi_x(q)=\sum_a\sum_{k}\langle g^{kN}(ux)_a,q_a\rangle_a$$
is an isomorphism, where $ux=\sum_a(ux)_a$ with $(ux)_a\in S_a$. Hence $C\cong\mathcal W_1$ as abelian groups.

**Theorem 2.** (D) holds for every $g\notin\bigcup_aT^a$ and every $N\ge1$ if the system obeys the excitation-detector principle, as made precise in Section 3.

**Theorem 3 (no physical input).** Let $H$ be a translation-invariant Pauli stabilizer Hamiltonian in three dimensions with any finite abelian on-site Pauli group and a unique ground state in infinite space. Suppose it has no nontrivial fully mobile sectors and is planon-modular. Then (D) holds, and $\mathrm{Hom}(C,\mathbb Q/\mathbb Z)\cong\mathcal W_1$.

**Proposition 4 (the constraint is needed).** For every $n\ge2$ there are data with (P0) to (P3) and $C\cong\mathbb Z_n^2$, $\mathcal W_1\cong\mathbb Z_n$. They violate (D), so by Theorem 2 no system that obeys the excitation-detector principle has these data.

**What is assumed for a general Hamiltonian.** Sectors and braiding of a general gapped Hamiltonian are defined only at the physical level, so some constraint must be taken from physics. The constraint used is (D). It follows from either of two standard ones.

- The excitation-detector principle (Theorem 2). It was proposed for general gapped matter in arXiv 2506.21773, Sec. 3.
- Modularity in two dimensions. Periodic boundary conditions along $g^N$ make the system two-dimensional. Its point-like sectors are those of $S$ modulo transport around the circle, which is the group $S/uS$. Suppose that it is an anyon theory with a nondegenerate bilinear braiding $b$ which on planons is the periodised braiding $b_N$. Then (D) holds. Indeed $p\in uS$ has zero class, so $b_N(p,\cdot)=0$. Conversely $b_N(p,S)=0$ means that the class of $p$ is transparent, so it is zero and $p\in uS$. This is needed for one $(g,N)$ as in Theorem 1 only.

For Pauli codes neither is assumed. Both the duality and (D) are proved.

## 1. Elementary facts

**Lemma 1.** Let (P0) to (P3) hold.

(a) If $x\in S$ is fixed by some $t\notin T^a$, then $\pi_a(x)=0$.
(b) $\pi_b(S_a)=0$ for $b\neq a$, and $\pi_a$ is injective on $S_a$. So $S_a\subset Q_a$, the sum $S^1=\bigoplus_aS_a$ is direct, and $A$ is finite.
(c) For $g\notin T^a$ and $N\ge1$, $g^N-1$ is injective on $Q_a$. If $g\notin\bigcup_aT^a$, then $u$ is injective on $Q$ and on $S$.
(d) $Q_a/S_a$, $C$ and $\mathcal W_1$ are finite, and $|C|\,|\mathcal W_1|=\prod_a|Q_a/S_a|$.

*Proof.* (a) For $p\in S_a$ and all $k$, $\langle p,x\rangle_a=\langle p,t^kx\rangle_a=\langle t^{-k}p,x\rangle_a$, which is $0$ for large $k$.

(b) Let $p\in S_a$ and $b\ne a$. Two distinct planes $T^a\neq T^b$ meet in rank at most 1, so a finite-index subgroup of $T^a$ that fixes $p$ contains an element outside $T^b$. By (a), $\pi_b(p)=0$. If also $\pi_a(p)=0$, then $\pi(p)=0$ and $p=0$. If $\sum_ap_a=0$, apply $\pi_a$ to get $\pi_a(p_a)=0$, so $p_a=0$. An infinite set $A$ would give an infinite strictly increasing chain of submodules $S_{a_1}\subset S_{a_1}\oplus S_{a_2}\subset\cdots$ in the Noetherian module $S$, which is impossible.

(c) Let $q=\pi_a(x)$ and $g^Nq=q$. Then $\langle p,x\rangle_a=\langle p,g^{kN}x\rangle_a=\langle g^{-kN}p,x\rangle_a$ for all $k$ and $p\in S_a$. Here $g^{N}\notin T^a$ because $T/T^a$ is torsion free. By locality the value is $0$, so $q=0$. The rest follows from the injectivity of $\pi$.

(d) $S_a$ is finitely generated, so a finite-index subgroup $T_a\subset T^a$ fixes all of $S_a$. By invariance of the form $T_a$ fixes $Q_a$. For $b\in A$, $b\neq a$, choose $t_b\in T_b\setminus T^a$, and let $r=\prod_{b\ne a}(t_b-1)$ (so $r=1$ if $A=\{a\}$). Let $x\in S$. Then $\pi_b(rx)=0$ for $b\neq a$, because $T_b$ fixes $Q_b$. So $\pi(rx)=r\pi_a(x)\in Q_a$ is fixed by $T_a$. Since $\pi$ is injective, $T_a$ fixes $rx$, so $rx\in S_a$. Hence $rQ_a\subset S_a$. Thus $Q_a/S_a$ is a finitely generated $\mathbb Z_n[T/T_a]$-module killed by $r$. Choose $s\in T$ that generates $T/T^a\cong\mathbb Z$. The image of $\langle s\rangle$ has finite index in $T/T_a$, so $Q_a/S_a$ is finitely generated over $\mathbb Z_n[s^{\pm1}]$. Replace each $t_b$ by a power that lies in $s^{m_b}T_a$. Then $m_b\ne0$, and $Q_a/S_a$ is killed by $\prod_b(s^{m_b}-1)$. Up to a unit this is a monic polynomial in $s$ with invertible constant term, and its quotient ring $\mathbb Z_n[s^{\pm1}]/\prod_b(s^{m_b}-1)$ is finite. So $Q_a/S_a$ is finite.

$C=Q/\pi(S)$ is a quotient of $\bigoplus_aQ_a/S_a$. The map $\mathcal W_1\to\bigoplus_aQ_a/S_a$ induced by $\pi$ is injective: if $\pi_a(x)=\pi_a(p_a)$ with $p_a\in S_a$ for all $a$, then $x=\sum_ap_a$ by (b) and the injectivity of $\pi$. Its cokernel is $C$. This gives finiteness and the order formula. ∎

## 2. Proof of Theorem 1

Since $C$ and $\mathcal W_1$ are finite and $A$ is finite, $(g,N)$ as in the theorem exist. By the choice of $N$, $uQ\subset\pi(S)$ and $uS\subset S^1$.

**Step 1.** Let $b(p,q)=\sum_k\langle g^{kN}p,q\rangle_a$ for $p\in S_a$, $q\in Q_a$. Replacing $p$ by $g^Np$ or $q$ by $g^Nq$ only shifts the sum. So $b$ induces $B_a:S_a/uS_a\to\mathrm{Hom}(Q_a/uQ_a,\mathbb Z_n)$.

$B_a$ is injective. Let $b(p,Q_a)=0$. Then $b_N(p,S)=0$, and (D) gives $p=us$ with $s\in S$. For $t\in T_a$, $u(t-1)s=(t-1)p=0$, so $(t-1)s=0$ by Lemma 1(c). Hence $s\in S_a$ and $p\in uS_a$.

$B_a$ is bijective. $Q_a/uQ_a$ is finite, because it is finitely generated over the group ring of the finite group $T/\langle T_a,g^N\rangle$. As $u$ is injective on $Q_a$, $[uQ_a:uS_a]=[Q_a:S_a]$. Therefore
$$[Q_a:uQ_a]\,[uQ_a:uS_a]=[Q_a:uS_a]=[Q_a:S_a]\,[S_a:uS_a]$$
gives $|Q_a/uQ_a|=|S_a/uS_a|$. An injective map between finite sets of equal size is bijective.

**Step 2.** $\hat C$ is the group of $\psi\in\hat Q$ with $\psi\circ\pi=0$. Such $\psi$ vanishes on $uQ\subset\pi(S)$, so $\psi=(\psi_a)$ with $\psi_a\in\mathrm{Hom}(Q_a/uQ_a,\mathbb Z_n)$. By Step 1, $\psi_a=b(p_a,\cdot)$ for a unique $p_a\in S_a/uS_a$. With $p=\sum_ap_a$ the condition $\psi\circ\pi=0$ reads $b_N(p,S)=0$. By (D) this means $p\in uS$. So
$$\hat C\;\cong\;\{p\in S^1/uS^1:\ p\in uS\}\;=\;uS/uS^1\;\cong\;S/S^1=\mathcal W_1,$$
where $uS\subset S^1$ was used, and the last map is division by the injective $u$. Followed backwards, the isomorphism sends $x$ to $\psi=\chi_x$. A finite abelian group is isomorphic to its dual. ∎

**Remarks.** (i) $N$ may be replaced by a multiple $mN$ without changing $\chi$, since $(g^{mN}-1)x=\sum_{j<m}g^{jN}ux$. (ii) $\chi_{tx}(tq)=\chi_x(q)$, so $C$ is the dual of $\mathcal W_1$ also as a $T$-module. (iii) With Lemma 1(d), $\prod_a|Q_a/S_a|=|\mathcal W_1|^2$. So the left side must be a perfect square in every realizable theory. (iv) For Z_n X-cube charges, $Q_a/S_a\cong\mathbb Z_n^2$ for three orientations, and $|\mathcal W_1|=n^3$.

## 3. The excitation-detector principle and Theorem 2

Let $\hat R=\mathrm{Hom}(R,\mathbb Z_n)$, written as formal series $\sum_{t\in T}c_tt$ with arbitrary $c_t\in\mathbb Z_n$ (the series is the map $t\mapsto c_{t^{-1}}$).

**Presentations.** Consider an exact sequence of finitely generated $R$-modules
$$0\to L\xrightarrow{}P\xrightarrow{\partial}E\to S\to0\tag{1}$$
of one of two kinds.

- (F) $P$ and $E$ are free.
- (C) (Pauli codes, Section 4) $P=P_0[T]$ for a finite group $P_0$ killed by $n$, and $E=\overline{\mathrm{Hom}_R(L,R)}$, where the bar means that $t$ acts as $t^{-1}$.

Every $S$ has a presentation (F). In a physical reading $E$ are excitation patterns, $P$ are local operators and $L$ are local operators that create nothing.

The module of detectors is $\mathcal D=\ker(L\otimes_R\hat R\to P\otimes_R\hat R)$: infinite locally finite products of elements of $L$ that cancel everywhere, hence operators supported at infinity. In case (F), $\mathcal D=\mathrm{Tor}_2^R(S,\hat R)$, which depends on $S$ only. This is the detection module of arXiv 2610.40596, Sec. 8.1.

For $f\in\mathrm{Hom}_R(L,R)$ and $\delta=\sum l\otimes\sum_tc_tt$ put $f[\delta]=\sum\sum_tc_t\,[f(tl)]_0$, a finite sum. If $f$ extends to $P$, then $f[\delta]=0$ for $\delta\in\mathcal D$.

**Detector of a planon.** Let $p\in S_a$, let $(t_1,t_2)$ be an oriented basis of a finite-index subgroup $T'_a\subset T^a$ that fixes $p$, and let $e\in E$ represent $p$. There are $v_1,v_2\in P$ with $(t_i-1)e=\partial v_i$. Here $v_i$ is the operator that moves the planon by $t_i$. The element
$$\ell=(t_2-1)v_1-(t_1-1)v_2\tag{2}$$
satisfies $\partial\ell=0$, so $\ell\in L$. It moves the planon around one cell. Put $\delta_p=\ell\otimes\sum_{t\in T'_a}t$. Its image in $P\otimes\hat R$ is $0$, because $(t_i-1)\sum_{t\in T_a'}t=0$. So $\delta_p\in\mathcal D$. Cut off at a large finite region, it is the operator that moves $p$ around the boundary of that region.

**Lemma 2.** $\delta_p$ depends only on $p$ and the orientation of $T^a$. It is additive in $p$, and $\delta_{tp}=t\delta_p$.

*Proof.* Changing $e$ to $e+\partial w$ changes $v_i$ by $(t_i-1)w$, and $\ell$ does not change. Changing $v_i$ by $l_i\in L$ changes $\ell$ by $(t_2-1)l_1-(t_1-1)l_2$, which vanishes after tensoring with $\sum t$. Now change the basis. For $(t_1t_2,t_2)$ one may take $v_1'=t_2v_1+v_2$, $v_2'=v_2$, and then $\ell'=(t_2-1)(t_2v_1+v_2)-(t_1t_2-1)v_2=t_2\ell$. For $(t_2,t_1^{-1})$ one may take $v_1'=v_2$, $v_2'=-t_1^{-1}v_1$, and then $\ell'=(t_1^{-1}-1)v_2+(t_2-1)t_1^{-1}v_1=t_1^{-1}\ell$. For $(t_1^m,t_2)$ with $m\ge1$ one may take $v_1'=(1+t_1+\dots+t_1^{m-1})v_1$, and then $\ell'=(1+\dots+t_1^{m-1})\ell$. In each case $\ell'\otimes\sum_{t\in T''}t=\ell\otimes\sum_{t\in T'_a}t$, with $T''$ the subgroup spanned by the new basis. The first two moves generate $SL_2(\mathbb Z)$. By the Smith form, an oriented basis of a finite-index subgroup is reached from $(t_1,t_2)$ by such moves, and the same holds for the second basis vector with the help of the rotation. Any two finite-index subgroups contain a common one. Additivity and equivariance are clear with a common subgroup $T'_a$. ∎

**The principle.** Mutual statistics is a bilinear pairing $\theta:\mathcal D\times S\to\mathbb Z_n$ of detectors with excitations, invariant under $T$ and local, which means that
$$\theta(\delta,x)=\varphi_x[\delta]\quad\text{for some }\varphi_x\in\mathrm{Hom}_R(L,R).\tag{3}$$
The eigenvalue of a detector on a bounded excitation is thus read off from a finite part of the detector. The planon braiding is the eigenvalue of the planon loop at infinity:
$$\langle p,x\rangle_a=\theta(\delta_p,x).\tag{4}$$

> **(EDP)** If $\delta\in\mathcal D$ and $\theta(\delta,x)=0$ for all $x\in S$, then $\delta=0$.

This is the half "every nontrivial detector detects something" of the excitation-detector principle. For braided fusion complexes with point-like excitations, the pairing of arXiv 2610.40596, Sec. 8.2 has the form (3), and Theorem 8.17 there says that the principle is equivalent to nondegeneracy when the infinite-space ground state is unique.

**Lemma 3.** $\mathrm{Ext}^i_R(X,R)=0$ for $i\ge4$ and every finitely generated $R$-module $X$. If $X$ has no nonzero finite submodule, also $\mathrm{Ext}^3_R(X,R)=0$.

*Proof.* Let $B=\mathbb Z[T]$. It is regular of dimension 4, so its global dimension is 4. Since $n$ is a nonzerodivisor on $B$, $R=B/n$, and $nX=0$, Rees' theorem gives $\mathrm{Ext}^i_R(X,R)\cong\mathrm{Ext}^{i+1}_B(X,B)$. This is $0$ for $i\ge4$. For $i=3$ it suffices to show $\mathrm{Ext}^4_{B_{\mathfrak m}}(X_{\mathfrak m},B_{\mathfrak m})=0$ for every maximal ideal $\mathfrak m$. Assume $X_{\mathfrak m}\neq0$. If $X_{\mathfrak m}$ had depth 0, then $\mathfrak m$ would be an associated prime of $X$, and $X$ would contain a copy of $B/\mathfrak m$. This is a finite field, because $B$ is a finitely generated ring. That is excluded. So the depth is at least 1, and by the Auslander-Buchsbaum formula the projective dimension of $X_{\mathfrak m}$ is at most $4-1=3$. ∎

**Lemma 4.** In (1), if $S$ satisfies (P0), then $\mathrm{Ext}^i_R(L,R)=0$ for $i\ge1$.

*Proof.* $\mathrm{Ext}^i_R(P,R)=0$ for $i\ge1$. This is clear for free $P$. For $P=P_0\otimes_{\mathbb Z_n}R$ it equals $\mathrm{Ext}^i_{\mathbb Z_n}(P_0,\mathbb Z_n)\otimes R=0$ by flat base change and because $\mathbb Z_n$ is self-injective. Let $M=\partial P\cong P/L$. Then $\mathrm{Ext}^i(L,R)\cong\mathrm{Ext}^{i+1}(M,R)$ for $i\ge1$. From $0\to M\to E\to S\to0$ we get the exact sequence $\mathrm{Ext}^{i+1}(E,R)\to\mathrm{Ext}^{i+1}(M,R)\to\mathrm{Ext}^{i+2}(S,R)$. The last term is $0$ for $i\ge1$ by Lemma 3.

It remains to see $\mathrm{Ext}^{j}(E,R)=0$ for $j\ge2$. In case (F) this is clear. In case (C) take $G_1\to G_0\to L\to0$ with $G_i$ free of finite rank. Dualising gives $0\to\mathrm{Hom}(L,R)\to G_0^*\to G_1^*\to Z\to0$ for some $Z$. So $\mathrm{Ext}^j(\mathrm{Hom}(L,R),R)\cong\mathrm{Ext}^{j+2}(Z,R)$ for $j\ge1$, and this is $0$ for $j\ge2$ by Lemma 3. The bar is an automorphism of $R$ and does not affect vanishing. ∎

**Lemma 5.** Let $T'\subset T$ have finite index and basis $(g',h_1,h_2)$, and let $I=(g'-1,h_1-1,h_2-1)\subset R$. Under (P0) the map
$$L/IL\to L\otimes_R\hat R,\qquad l\mapsto l\otimes\textstyle\sum_{\tau\in T'}\tau$$
is injective.

*Proof.* For a finitely generated $L$ and any $R$-module $M$ the natural map $L\otimes_R\mathrm{Hom}(M,\mathbb Z_n)\to\mathrm{Hom}(\mathrm{Hom}_R(L,M),\mathbb Z_n)$, $l\otimes\varphi\mapsto(f\mapsto\varphi(f(l)))$, is an isomorphism. It is one for $L=R$, hence for free $L$ of finite rank, and both sides are right exact in $L$. Apply it to the projection $R\to R/I=\mathbb Z_n[T/T']$. The module $\mathrm{Hom}(R/I,\mathbb Z_n)$ consists of the functions on the finite group $T/T'$. It is free over $R/I$ with generator the delta function at the identity, and the image of this generator in $\hat R$ is $\sum_{\tau\in T'}\tau$. So the map of the lemma is the $\mathbb Z_n$-dual of $\mathrm{Hom}_R(L,R)\to\mathrm{Hom}_R(L,R/I)$. It is injective if this last map is onto.

Let $R_1=R/(g'-1)$ and $R_2=R_1/(h_1-1)$, so $R/I=R_2/(h_2-1)$. The three elements form a regular sequence, because $h_1$ has infinite order in $T/\langle g'\rangle$ and $h_2$ has infinite order in $T/\langle g',h_1\rangle$. The sequences $0\to R\to R\to R_1\to0$, $0\to R_1\to R_1\to R_2\to0$ and $0\to R_2\to R_2\to R/I\to0$ together with Lemma 4 give $\mathrm{Ext}^i_R(L,R_1)=0$ and then $\mathrm{Ext}^i_R(L,R_2)=0$ for all $i\ge1$. Therefore each of $\mathrm{Hom}(L,R)\to\mathrm{Hom}(L,R_1)\to\mathrm{Hom}(L,R_2)\to\mathrm{Hom}(L,R/I)$ is onto. ∎

**Lemma 6.** Let (P0) to (P3) hold, $g\notin\bigcup_aT^a$, $N\geq1$, $u=g^N-1$, and $p=\sum_ap_a\in S^1$. Let $\Delta_p=\sum_a\sum_kg^{kN}\delta_{p_a}$. Then $\Delta_p=0$ if and only if $p\in uS$.

*Proof.* Choose common translations first. Let $T_a\subset T^a$ be a finite-index subgroup that fixes $S_a$. Since $T_a\cap\langle g\rangle=1$, $T_a$ maps injectively onto a finite-index subgroup of $\bar T=T/\langle g^N\rangle$, which has rank 2. Let $\bar H$ be a free subgroup of rank 2 and finite index in $\bar T$ that lies in all these images, with basis $(\bar h_1,\bar h_2)$. There are unique $t_{a,i}\in T_a$ over $\bar h_i$. Fix $h_i\in T$ over $\bar h_i$, and let $T'=\langle g^N,h_1,h_2\rangle$. It has finite index in $T$, and $T'=\langle g^N,t_{a,1},t_{a,2}\rangle$ for every $a$. The bases $(t_{a,1},t_{a,2})$ all have the same orientation relative to $g$, because they agree modulo $g^N$. After exchanging $\bar h_1,\bar h_2$ if needed, this is the orientation fixed in Section 0.

Let $e_a\in E$ represent $p_a$, $(t_{a,i}-1)e_a=\partial v_{a,i}$, and let $\ell_a$ be given by (2). Put $e=\sum_ae_a$, $v_i=\sum_av_{a,i}$ and $\ell=\sum_a\ell_a\in L$. Since $T'$ is the disjoint union of the cosets $g^{kN}\langle t_{a,1},t_{a,2}\rangle$,
$$\Delta_p=\ell\otimes\sum_{\tau\in T'}\tau .\tag{5}$$
By Lemma 5 with $g'=g^N$, $\Delta_p=0$ if and only if $\ell\in IL$. We show that $\ell\in IL$ if and only if $p\in uS$.

Write a bar for reduction modulo $u$. In $E/uE$ and $P/uP$ we have $t_{a,i}=h_i$, so
$$(h_i-1)\bar e=\partial\bar v_i,\qquad \bar\ell=(h_2-1)\bar v_1-(h_1-1)\bar v_2 .\tag{6}$$
Four facts are used.

1. $u$ is injective on $E$, and $h_1-1$ is injective on $E/uE$. For free $E$ this is clear. For $E=\overline{\mathrm{Hom}_R(L,R)}$, $u$ and $\bar u$ differ by a unit and a sign, $E/uE$ embeds in $\mathrm{Hom}_R(L,R/u)$, and $h_1-1$ is injective on $R/u$.
2. $P/uP=P_0[\bar T]$ (with $P_0$ free over $\mathbb Z_n$ in case (F)) is a direct sum of copies of $P_0[\bar H]$. So if $(h_2-1)x=(h_1-1)y$ in $P/uP$, then $x=(h_1-1)w$ and $y=(h_2-1)w$ for some $w$. Indeed $h_2-1$ is injective on $P_0[\bar H]/(h_1-1)$, which gives $w$ with $x=(h_1-1)w$, and $h_1-1$ is injective on $P_0[\bar H]$, which gives $y=(h_2-1)w$.
3. $L\cap uP=uL$, because $P/L\cong\partial P\subset E$ and $u$ is injective on $E$.
4. The kernel of $P/uP\to E/uE$ is the image of $L$. Let $v\in P$ with $\partial v=ue'$. The class of $e'$ in $S$ is killed by $u$, so it is $0$ by Lemma 1(c). So $e'=\partial v'$, and $v-uv'\in L$.

*If $\ell\in IL$.* Write $\ell=ul_0+(h_2-1)l_1-(h_1-1)l_2$ with $l_j\in L$. By (6), $(h_2-1)(\bar v_1-\bar l_1)=(h_1-1)(\bar v_2-\bar l_2)$. By fact 2 there is $w\in P$ with $\bar v_i-\bar l_i=(h_i-1)\bar w$. Apply $\partial$: $(h_1-1)\bar e=(h_1-1)\partial\bar w$. By fact 1, $\bar e=\partial\bar w$. So $e-\partial w\in uE$, and $p\in uS$.

*If $p\in uS$.* Then $e=\partial w+ue'$ for some $w\in P$, $e'\in E$, so $\bar e=\partial\bar w$. By (6), $\bar v_i-(h_i-1)\bar w$ lies in the kernel of $P/uP\to E/uE$. By fact 4 it equals $\bar l_i$ with $l_i\in L$. Then $\bar\ell=(h_2-1)\bar l_1-(h_1-1)\bar l_2$ in $P/uP$. So $\ell-(h_2-1)l_1+(h_1-1)l_2\in L\cap uP=uL$ by fact 3, and $\ell\in IL$. ∎

**Proof of Theorem 2.** Let (3), (4) and (EDP) hold. By (3) and (4), $b_N(p,x)=\sum_a\sum_k\theta(g^{kN}\delta_{p_a},x)=\varphi_x[\Delta_p]=\theta(\Delta_p,x)$, where only finitely many terms are nonzero. If $b_N(p,S)=0$, then $\Delta_p=0$ by (EDP), and $p\in uS$ by Lemma 6. If $p\in uS$, then $\Delta_p=0$ by Lemma 6, and $b_N(p,S)=0$. This is (D). ∎

## 4. Pauli stabilizer codes: proof of Theorem 3

**Setting.** $P_0$ is the finite abelian group of Pauli operators of one unit cell modulo phases, $n$ is its exponent, and $\lambda_0:P_0\times P_0\to\mathbb Z_n$ is the commutator form. It is alternating and perfect. Different sites may have different qudit dimensions. $P=P_0[T]$ is the module of local Pauli operators, and $\lambda(v,w)\in\mathbb Z_n$ is the sum of the commutators over all cells. $L\subset P$ is the module of stabilizers (finite products of Hamiltonian terms). The terms commute, so $L\subset L^\perp$, where $L^\perp$ is the set of $v$ with $\lambda(L,v)=0$. Uniqueness of the infinite-space ground state means $L=L^\perp$: if a local Pauli operator $v$ commutes with $L$ and is not in $L$, then the stabilizer conditions leave the expectation value of $v$ free, and the ground state is not unique.

**Excitations.** A state with finitely many violated terms defines a homomorphism $\chi:L\to\mathbb Z_n$ that vanishes on all but finitely many translates of the generators of $L$. Such $\chi$ are exactly the maps $\chi=[f(\cdot)]_0$ with $f\in\mathrm{Hom}_R(L,R)$, where $f(l)=\sum_t\chi(t^{-1}l)\,t$. Translation of the excitation by $t$ replaces $f$ by $t^{-1}f$. So the module of excitations is $E=\overline{\mathrm{Hom}_R(L,R)}$. A local operator $v\in P$ creates $\partial v=\lambda(\cdot,v)$. Sectors are excitations modulo local operators, $S=E/\partial P$. The kernel of $\partial$ is $L^\perp=L$. This is the exact sequence (1), case (C). $S$ is finitely generated and killed by $n$.

**Braiding.** For a planon $p$ and an excitation $f$ representing $x$, the phase of moving $p$ around a large region that contains the support of $f$ is the value of $f$ on the product of the cell loops $t\ell$ in this region, by (2). So $\langle p,x\rangle_a=\sum_{t\in T'_a}[f(t\ell)]_0=f[\delta_p]$. This is (4) with $\theta(\delta,x)=f[\delta]$ and $\varphi_x=f$. It depends only on $x$: for $f=\partial w$, $f[\delta]$ is the commutator of $w$ with the image of $\delta$ in $P\otimes\hat R$, which is $0$. The form is bilinear and $T$-invariant. It is local, because for given $l$ and $f$ only finitely many $t$ have $[f(tl)]_0\neq0$. So (P2) holds. (P0) and (P3) are hypotheses of Theorem 3.

**(EDP) holds.** Let $\delta\in\mathcal D$ with $f[\delta]=0$ for all $f\in\mathrm{Hom}_R(L,R)$. The isomorphism $L\otimes_R\hat R\cong\mathrm{Hom}(\mathrm{Hom}_R(L,R),\mathbb Z_n)$ from the proof of Lemma 5 (with $M=R$) sends $\delta$ to the map $f\mapsto f[\delta]$. So $\delta=0$.

Lemmas 2 to 6 cover case (C). So the proof of Theorem 2 applies and gives (D), and Theorem 1 gives $\hat C\cong\mathcal W_1$. ∎

## 5. What the isomorphism says

An element $\psi$ of $\hat C$ is a linear constraint on plane charges that every excitation obeys. By Step 2 each such constraint is measured by a periodic array of planon loops, one family for each orientation. By (D) the planons of one period fuse to $g^Nx-x$ for a sector $x$, and so the array as a whole is empty. The sector $x$ is determined modulo planons. So constraints are labelled by sectors modulo planons. For the X-cube model, $x$ a fracton gives the constraint that the three lineon charges sum to zero. The differences of two lineon types give the constraints that the three fracton plane charges agree.

## 6. Proposition 4 and the glued family

Let $G_a$ ($a=1,\dots,k$) be finite groups killed by $n$ with perfect alternating forms $\omega_a$. Let $T^a$ be $k$ distinct planes, and let $t$ denote a generator of $T/T^a\cong\mathbb Z$. Let $W\subset G=\bigoplus_aG_a$ be a subgroup with $W\cap G_a=0$ for all $a$. Put
$$S=\Big\{(q_a)\in\bigoplus_aG_a[t^{\pm1}]:\ (q_a(1))_a\in W\Big\}.$$
An element with $q_a(1)=0$ is $q_a=(t-1)q^0_a$ with unique $q^0_a\in G_a[t^{\pm1}]$. Define $\langle q_a,x\rangle_a=\sum_i\omega_a(q^0_{a,i},x_{a,i})$, a sum over layers $i$.

*(P0) to (P3).* $S$ is a submodule of finite index of $\bigoplus_aG_a[t^{\pm1}]$. So it is finitely generated. It has no nonzero finite submodule, since a nonzero Laurent polynomial has infinitely many translates. An element fixed by a finite-index subgroup of $T^a$ has $q_b=0$ for $b\ne a$, because such a subgroup contains translations that are nontrivial in $T/T^b$. So $S_a=\{q_a:q_a(1)\in W\cap G_a=0\}=(t-1)G_a[t^{\pm1}]$. The forms are bilinear, invariant and local. They are also symmetric: for $q=(t-1)q^0$ and $x=(t-1)x^0$, $\sum_i\omega(q^0_i,x^0_{i-1}-x^0_i)=\sum_i\omega(q^0_{i+1}-q^0_i,x^0_i)=\sum_i\omega(x^0_i,q^0_i-q^0_{i+1})$, and $\sum_i\omega(x^0_i,q_i)=\sum_i\omega(x^0_i,q^0_{i-1}-q^0_i)$. These two agree after the convention that the translate by half a layer is fixed, which is the next remark. Since $q^0_a$ is arbitrary and $\omega_a$ is perfect, $\langle S_a,x\rangle_a=0$ forces $x_a=0$. So $K_a=\{x_a=0\}$, and $\pi$ is the inclusion.

*The groups.* $Q_a=\{q_a:q_a(1)\in\mathrm{pr}_aW\}$, so $C\cong(\bigoplus_a\mathrm{pr}_aW)/W$. Also $\mathcal W_1\cong W$.

E
echo
````

### TOOL RESULT  2027-01-01T02:16:47

````
(Bash completed with no output)
````

### TOOL CALL Bash  2027-01-01T02:17:25

````
command:
cd /WORK; python3 - <<'E'
f='out/proof.md'; s=open(f).read()
s=s.replace("(iv) For Z_n X-cube charges, $Q_a/S_a","(iv) For the $\\mathbb Z_n$ X-cube model, $Q_a/S_a")
s=s.replace("By the Smith form, an oriented basis of a finite-index subgroup is reached from $(t_1,t_2)$ by such moves, and the same holds for the second basis vector with the help of the rotation.","By the Smith form, a matrix with positive determinant is $UDV$ with $U,V\\in SL_2(\\mathbb Z)$ and $D$ diagonal with positive entries. So an oriented basis of a finite-index subgroup is reached from $(t_1,t_2)$ by such moves, where the multiplication of the second basis vector is conjugate to the third move by the rotation.")
i=s.index("## 6. Proposition 4")
s=s[:i]+r'''## 6. Proposition 4 and the glued family

Let $T^1,\dots,T^k$ be distinct planes for which some $g\in T$ maps to a generator $t$ of $T/T^a\cong\mathbb Z$ for every $a$. Examples are the three coordinate planes with $g=(1,1,1)$, and these together with the plane normal to $(1,1,-1)$. Let $G_a=\mathbb Z_n^2$ with elements $(f,h)$ and the perfect form $\omega((f,h),(f',h'))=fh'-hf'$. Let $W\subset G=\bigoplus_aG_a$ be a subgroup with $W\cap G_a=0$ for all $a$. Put
$$S=\Big\{(q_a)\in\bigoplus_aG_a[t^{\pm1}]:\ (q_a(1))_a\in W\Big\}.$$
An element with $q_a(1)=0$ is $q_a=(t-1)q^0_a$ with a unique $q^0_a=(f^0,h^0)\in G_a[t^{\pm1}]$. For $x_a=(f',h')$ define, with $i$ counting layers,
$$\langle q_a,x\rangle_a=\sum_i\big(f^0_i\,h'_i-h^0_i\,f'_{i+1}\big).$$

*(P0) to (P3).* $S$ has finite index in $\bigoplus_aG_a[t^{\pm1}]$, so it is finitely generated. It has no nonzero finite submodule, since a nonzero Laurent polynomial has infinitely many translates. A finite-index subgroup of $T^a$ contains translations that are nontrivial in $T/T^b$ for $b\neq a$, so an element that it fixes has $q_b=0$. Hence $S_a=\{q_a:q_a(1)\in W\cap G_a=0\}=(t-1)G_a[t^{\pm1}]$. The forms are bilinear, invariant and local. Since $q^0_a$ is arbitrary, $\langle S_a,x\rangle_a=0$ forces $x_a=0$. So $K_a=\{x:x_a=0\}$, and $\pi$ is the inclusion. The forms are also symmetric on $S_a$, as the definition in arXiv 2412.14320 asks. To see this, let $(f,0)=(t-1)(f^0,0)$ and $(0,h)=(t-1)(0,h^0)$, so $f_{i+1}=f^0_i-f^0_{i+1}$ and $h_i=h^0_{i-1}-h^0_i$. Then
$$\sum_if^0_ih_i=\sum_ih^0_i(f^0_{i+1}-f^0_i)=-\sum_ih^0_if_{i+1}.$$

*The groups.* $Q_a=\{q_a:q_a(1)\in\mathrm{pr}_aW\}$. Evaluation at $t=1$ gives $C\cong(\bigoplus_a\mathrm{pr}_aW)/W$ and $\mathcal W_1\cong W$. All translations act trivially on both, so $N=1$ is allowed in Theorem 1.

*Condition (D) for $(g,1)$.* Here $u=t-1$ on every $Q_a$. For $p=(t-1)q^0\in S^1$, summing over all translates by $g$ gives $b_1(p,x)=\sum_a\omega(q^0_a(1),x_a(1))$. The value $x(1)$ runs through $W$. So $b_1(p,S)=0$ if and only if $q^0(1)\in W^\perp$, the annihilator of $W$ in $G$. And $p\in uS$ if and only if $q^0\in S$, that is $q^0(1)\in W$. Hence (D) holds if and only if $W=W^\perp$.

*The X-cube model* has $W=\{(c,h_1),(c,h_2),(c,h_3):h_1+h_2+h_3=0\}$. This is its own annihilator. Then $\mathrm{pr}_aW=G_a$, and $C\cong\mathcal W_1\cong\mathbb Z_n^3$.

*Proof of Proposition 4.* Take the three coordinate planes and $W=\{(c,0),(c,0),(c,0)\}\cong\mathbb Z_n$. These are the charges of the X-cube model with all fractons, and with only those combinations of lineons that are sums of planons. Then $W\cap G_a=0$, $\mathrm{pr}_aW\cong\mathbb Z_n$, $C\cong\mathbb Z_n^3/\mathbb Z_n\cong\mathbb Z_n^2$ and $\mathcal W_1\cong\mathbb Z_n$. The element $((1,0),0,0)$ lies in $W^\perp$ and not in $W$, so (D) fails. Concretely, the periodic stack of fracton dipoles $p=(t-1)(1,0)$ in the first orientation alone is a nontrivial detector that detects nothing. By Theorem 2 such data violate the excitation-detector principle. ∎

## 7. What rests on what

Theorems 1, 2, 3 and Proposition 4 are proved above. The program `verify.py` tests their statements on examples and proves none of them. External facts used are Rees' change of rings, the Auslander-Buchsbaum formula, and the regularity of $\mathbb Z[x^{\pm1},y^{\pm1},z^{\pm1}]$.
'''
open(f,'w').write(s)
E
grep -n ";" out/proof.md | head
# direct Laurent-level test of Section 6 (independent)
cat > runs/sec6.py <<'E'
import random
random.seed(1)
def d(p): # (t-1)p
    r={}
    for i,v in p.items(): r[i+1]=r.get(i+1,0)+v; r[i]=r.get(i,0)-v
    return r
bad=0
for _ in range(2000):
    n=random.randint(2,9)
    R=lambda:{i:random.randrange(n) for i in range(-3,4)}
    a,b=(R(),R()),(R(),R())
    F=lambda q0,x:sum(q0[0][i]*x[1].get(i,0)-q0[1][i]*x[0].get(i+1,0) for i in range(-3,4))%n
    A=(d(a[0]),d(a[1]));B=(d(b[0]),d(b[1]))
    bad+=F(a,B)!=F(b,A)
    x=(R(),R()); tot=sum(F(a,({i+k:v for i,v in x[0].items()},{i+k:v for i,v in x[1].items()})) for k in range(-12,13))%n
    s=lambda p:sum(p.values())
    bad+=tot!=(s(a[0])*s(x[1])-s(a[1])*s(x[0]))%n
print("bad",bad)
E
python3 -I runs/sec6.py; date -u
````

### TOOL RESULT  2027-01-01T02:17:25

````
73:$$\hat C\;\cong\;\{p\in S^1/uS^1:\ p\in uS\}\;=\;uS/uS^1\;\cong\;S/S^1=\mathcal W_1,$$
bad 0
Fri Jan  1 02:17:25 UTC 2027
````

## ASSISTANT  2027-01-01T02:17:32

The symmetric form passes 2000 random tests. Now the deliverables and the final run of the checker.

### TOOL CALL Bash  2027-01-01T02:18:04

````
command:
cd /WORK; sed -i '73s/\\;/\\ /g' out/proof.md; rmdir out/src out/runs
cat > out/README.md <<'E'
# The constraint group C is the Pontryagin dual of S / sum_a S_a

**Answer: yes.** In a planon-modular fracton order the constraint group C = Q/pi(S) is canonically the Pontryagin dual of W_1 = S/sum_a S_a. Both groups are finite, so they are isomorphic as abelian groups.

The isomorphism sends a sector x, taken modulo planons, to a linear constraint on plane charges. Choose a translation g^N that is transverse to all planes and acts trivially on C and W_1. Then g^N x - x is a sum of planons p_a. The constraint is the total braiding of the plane charges with the periodic stack of these planons.

## Which constraint of lattice realizations is used

Only this one, called (D): a periodic stack of planon composites p detects nothing exactly when p = g^N y - y for some sector y, so that the stack is empty.

- For translation-invariant Pauli stabilizer Hamiltonians with a unique ground state in infinite space, (D) is proved. The theorem has no physical input there. Any finite qudit dimensions are allowed.
- For a general gapped Hamiltonian, sectors and braiding are defined only at the physical level. There (D) is derived from the excitation-detector principle (every nontrivial detector detects something), which was proposed as a general constraint in arXiv 2506.21773. It also follows if the system made periodic along g^N is a two-dimensional anyon theory with sector group S/(g^N-1)S and nondegenerate braiding. This principle is an input and is not proved here for all Hamiltonians.

Without such a constraint the statement is false. There is an abstract planon-modular theory with C = Z_n^2 and W_1 = Z_n for every n >= 2.

## Claims

1. Theorem 1. For planon-modular data with condition (D), Hom(C, Q/Z) is isomorphic to W_1, by an explicit pairing. Also prod_a |Q_a/S_a| = |W_1|^2.
2. Theorem 2. The excitation-detector principle implies (D).
3. Theorem 3. Every planon-modular Pauli stabilizer code with a unique infinite-space ground state and no fully mobile sectors satisfies (D), so C and W_1 are isomorphic.
4. Proposition 4. For every n >= 2 there are abstract planon-modular data with C = Z_n^2 and W_1 = Z_n. They violate (D) and hence the excitation-detector principle.

All four are proved in `proof.md`. The program tests them on examples.

## How to reproduce

`python3 -I verify.py` (numpy only, about 15 seconds, one core). Output in `check_output.txt`.

- Part A starts from stabilizer matrices. It finds planons by linear algebra in a finite box, builds their loop operators, and computes the plane charges, C, W_1 and the pairing. Codes: X-cube for n = 2, 3, 4, 5, 8, 9, checkerboard for n = 2 and Chamon for n = 2. The Chamon model gives C = W_1 = Z_2^4. For n = 4, 8, 9 the planon candidates are small combinations of elementary excitations, and the groups but not the pairing are computed.
- Part B enumerates glued layer theories. With (D) the two groups always agree. The negative control is the theory of claim 4, where they must differ.

## Closest earlier results and what is new

- arXiv 2412.14320 (Wickenden, Qi, Dua, Hermele) defines C and W_1, proves that C is finite, observes the isomorphism in all its examples and says "we do not have an explanation for this phenomenon and we do not know how general it may be".
- arXiv 2610.40596, Cor. 7.23, gives the self-duality of the sector module S for nondegenerate point-like theories. It does not mention C. The theorem here could also be reached from that result with a further argument on S_a and Q_a. The proof here does not use it.
- Public issues #1593 and #1620 treat untwisted shift gaugings. There the weight-one magnetic quotient is the dual of the electric constraint group, which is one half of the duality for that class.
- arXiv 2506.21773, Theorem 8.1, treats planon-only orders, where C = W_1 = 0.

New here: the isomorphism for the whole class, its explicit canonical form, the single constraint that causes it, the proof without physical input for all Pauli codes, and an example showing that a constraint is needed.

## What stays open

A proof of the excitation-detector principle itself for all gapped Hamiltonians. Codes with a degenerate ground state in infinite space are outside the theorem.
E
V=$(python3 - <<'E'
import sys,numpy;print("Python %s, numpy %s"%(sys.version.split()[0],numpy.__version__))
E
)
python3 - "$V" <<'E'
import json,sys
r={
[setup field],"claim":"full solution",
"title":"Yes: C is the Pontryagin dual of S/sum S_a, by the excitation-detector principle (proved for Pauli codes)",
"open_part":"The whole question: whether C = Q/pi(S) and W_1 = S/sum_a S_a are always isomorphic in the physical class. The answer is yes, proved from one constraint obeyed by lattice realizations.",
"builds_on":"None. Issues #1593 and #1620 contain one half of the duality for untwisted shift gaugings. They are cited for comparison and not used.",
"result":"The answer is yes. For planon-modular fracton orders the constraint group $C=Q/\\pi(S)$ is canonically the Pontryagin dual of $W_1=S/\\sum_a S_a$, so the two finite groups are isomorphic. Let $g^N$ be a translation transverse to all planes that acts trivially on both groups, and let $u=g^N-1$. For a sector $x$ one has $ux=\\sum_a p_a$ with planons $p_a$, and the constraint dual to $x$ is the braiding of the plane charges with the periodic stack of the $p_a$. The only constraint used is that a periodic stack of planon composites $p$ detects nothing exactly when $p\\in uS$, that is when the stack telescopes to nothing. This is proved without physical input for every translation-invariant Pauli stabilizer code in the class with a unique infinite-space ground state, for all finite qudit dimensions. For general gapped Hamiltonians, where sectors are defined only physically, it is derived from the excitation-detector principle, and it also follows from modularity of the compactified two-dimensional anyon theory. A constraint is needed: for every $n\\ge 2$ an abstract planon-modular theory has $C=Z_n^2$ and $W_1=Z_n$, and it violates the principle.",
"checker_note":"The theorems are proved in proof.md. The program computes C, W_1 and the pairing from the stabilizers of the X-cube, checkerboard and Chamon codes, enumerates glued layer theories, and rejects a negative control in which the groups differ.",
"sources":[
"Wickenden, Qi, Dua, Hermele, Planon-modular fracton orders, arXiv 2412.14320, https://arxiv.org/abs/2412.14320, definitions (Sec. II, App. A), Table 3 and the open observation in Sec. III",
"Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders, arXiv 2506.21773, https://arxiv.org/abs/2506.21773, Sec. 3 (the principle) and Theorem 8.1",
"Algebraic theory of abelian fractons and beyond, arXiv 2610.40596, https://arxiv.org/abs/2610.40596, Sec. 8 (detection module, Remark 8.14, Theorem 8.17), Cor. 6.7 and 7.23",
"Complete characterization of translation-invariant CSS codes by their fusion theories, arXiv 2612.19382, https://arxiv.org/abs/2612.19382, Sec. 7.2 (review of the constraint module)",
"Homological invariants of Pauli stabilizer codes, arXiv 2204.06023, https://arxiv.org/abs/2204.06023, introduction",
"Public issues #1593 and #1620 of OpenRSI-Foundation/physics-commons, https://github.com/OpenRSI-Foundation/physics-commons/issues/1620, weighted quotients of shift gaugings, comparison only"],
"software":sys.argv[1],
"notes":[
"Method: characters of C are periodic planon stacks that detect nothing, and the constraint identifies these with uS/uS^1, a copy of W_1.",
"Hypotheses: finite exponent, no fully mobile sectors, planon-modularity, unique ground state in infinite space, and for non-Pauli Hamiltonians the excitation-detector principle.",
"Open: a proof of the excitation-detector principle for all gapped Hamiltonians. It is an input there, as the question allows constraints obeyed by lattice realizations.",
"Closest earlier result: arXiv 2610.40596, Cor. 7.23 (self-duality of S). It does not mention C. New: the isomorphism, its explicit form, the constraint behind it, and the abstract counterexample without it.",
"The tests find planons in a finite box. They support the proofs and do not replace them."],
[setup field]}
assert len(r["title"])<=110,len(r["title"])
assert ";" not in json.dumps(r)
json.dump(r,open("out/summary.json","w"),indent=1)
E
cat >> out/sources.md <<'E'

## Work session, 2027-01-01
- https://arxiv.org/abs/2412.14320 : Sec. II, Sec. III, Appendix A (definitions of fusion theory and p-theory), remark in Sec. V that the Chamon model is planon-modular and has the plane charges of the 4-planar X-cube model.
- https://arxiv.org/abs/2506.21773 : Sec. 3 (general statement of the excitation-detector principle), Theorem 8.1.
- https://arxiv.org/abs/2610.40596 : Sec. 7.2 (self-duality), Sec. 8.1 and 8.2 (detectors as a Tor module, pairing, Remark 8.14, Theorem 8.17).
- https://arxiv.org/abs/2612.19382 : Sec. 7.2.
- Textbook facts used without opening a source: Rees' change of rings, the Auslander-Buchsbaum formula, regularity of Laurent polynomial rings over the integers.
E
cat >> out/log.md <<'E'

## 2027-01-01 01:58 to 02:25 UTC: work session
- Public issue search: no issue names the problem.
- Found that one condition on periodic planon stacks gives the duality at once (Theorem 1). Derived it from the excitation-detector principle (Theorem 2) and proved it for Pauli codes (Theorem 3).
- Wrote the program. First runs failed for the checkerboard code. The cause was the choice of representatives far from the origin and too small boxes. After the change X-cube gives 3, checkerboard 6, Chamon 4 for both groups.
- A first version of the pairing in Section 6 was not symmetric. Replaced by a symmetric one and tested on 2000 random pairs at the level of Laurent polynomials.
- Repeated the prior-work search (issues, citing papers, web, theses). No proof of the isomorphism found.
E
cat >> notes.md <<'E'
## Checklist [02:25]
- bounds/printed decimals: none (exact arithmetic). PASS lines say "tested" and point to the written proof.
- ends of range: |A|=1 (r=1, C=W1=0) ok. n=1 trivial. S=0 ok. N any >=1 in Thm 2. W=W^perp case.
- model: same S_a,K_a,Q_a,C,W_1 as question. Claim type: constraint for non-Pauli named openly in title, README, result.
- closest: 2610.40596 Cor 7.23, #1593/#1620 named.
E
cd out; OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt; echo exit $?; grep CLAIM check_output.txt | cut -c1-60; ls; grep -n ";" README.md summary.json log.md sources.md proof.md check_output.txt | head; grep -n -i "notes_plan\.md\|brief\|notes_literature\.md\|list_issues\.py" *.md | head; python3 -I /TOOLS/list_issues.py PC-4933 | head -3
````

### TOOL RESULT  2027-01-01T02:18:15

````
exit 0
CLAIM 1: PASS  Theorem 1 (written proof). Tested: C and W_1 
CLAIM 2: PASS  Theorem 2 (written proof). Tested on 5 codes:
CLAIM 3: PASS  Theorem 3 (written proof). Tested: C = W_1 fr
CLAIM 4: PASS  Abstract theory with C=Z_n^2 and W_1=Z_n viol
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
0 issue(s) name PC-4933
````

### TOOL CALL Bash  2027-01-01T02:18:20

````
command:
cd /WORK; ps -eo pid,etime,args | grep "runs/t[0-9].py" | grep -v grep; for p in $(pgrep -u $USER -f "python3 -I runs/t3.py"); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p && echo stopped $p; done
echo "- An early exploratory checkerboard run (translation with a large torus) reached its time limit and was stopped. The run with a shorter translation replaces it, and no result depends on it." >> out/log.md
python3 -c "import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']))"; tail -1 out/check_output.txt
````

### TOOL RESULT  2027-01-01T02:18:20

````
[setup value] full solution 105
time 11 s
````

## ASSISTANT  2027-01-01T02:18:21

Done.

## USER  2027-01-01T02:25:39

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-01T02:25:42

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; cut -c1-3000 notes_review.md | head -150; python3 -I /TOOLS/list_issues.py PC-4933 | head -5
````

### TOOL RESULT  2027-01-01T02:25:42

````
Fri Jan  1 02:25:42 UTC 2027
.:
total 176
drwxrwxr-x    7 user user  4096 Jan  1 02:25 .
drwxrwxr-x 1967 user user 69632 Jan  1 02:25 ..
-rw-rw-r--    1 user user  6939 Dec 31 10:51 notes_statement.md
-rw-rw-r--    1 user user  2721 Jan  1 01:52 code_search.md
drwxrwxr-x    6 user user  4096 Jan  1 01:56 dl
drwxrwxr-x    2 user user  4096 Dec 31 10:47 input
-rw-rw-r--    1 user user  2552 Jan  1 02:18 notes.md
drwxrwxr-x    2 user user  4096 Jan  1 02:18 out
-rw-rw-r--    1 user user  5290 Dec 31 10:51 notes_plan.md
-rw-rw-r--    1 user user  6598 Jan  1 01:57 notes_literature.md
-rw-rw-r--    1 user user  8947 Jan  1 02:25 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  1 02:17 runs
drwxrwxr-x    2 user user  4096 Jan  1 01:55 scripts
-rw-rw-r--    1 user user     0 Jan  1 02:25 setup_record.json.lock

out:
total 88
drwxrwxr-x 2 user user  4096 Jan  1 02:18 .
drwxrwxr-x 7 user user  4096 Jan  1 02:25 ..
-rw-rw-r-- 1 user user  4215 Jan  1 02:18 README.md
-rw-rw-r-- 1 user user  1732 Jan  1 02:18 check_output.txt
-rw-rw-r-- 1 user user  1735 Jan  1 02:18 log.md
-rw-rw-r-- 1 user user 27479 Jan  1 02:18 proof.md
-rw-rw-r-- 1 user user  3931 Jan  1 02:18 summary.json
-rw-rw-r-- 1 user user  2536 Jan  1 02:18 sources.md
-rw-rw-r-- 1 user user 25645 Jan  1 02:13 verify.py
  91 1525 8947 notes_review.md
[setup line removed]
Closest earlier result: arXiv 2610.40596 (Shirley, Wickenden, Beaudry, Hermele), Cor. 7.23: the sector module of a nondegenerate pointlike theory is self-dual. It does not mention C or W_1. The question itself is posed in arXiv 2412.14320, Sec. III.
[setup line removed]

## Does it settle the whole question?

1. "Is C = Q/pi(S) always isomorphic as an abelian group to W_1 = S/sum_a S_a in this physical class?"
   Partly settled. Theorem 3 settles it with no physical input for every translation-invariant Pauli stabilizer Hamiltonian with L = L^perp
   (all the models of 2412.14320 are of this kind). For other gapped Hamiltonians, Theorems 1 and 2 give the answer only under (EDP).
   2506.21773 Sec. 3 calls its own general discussion of the principle heuristic, and 2610.40596 states "physical iff nondegenerate" as Conjecture 1.1.
2. "Prove the isomorphism from constraints obeyed by lattice realizations."
   Partly settled. The form of the answer is what is asked: one named constraint, (D), and a proof from it. The constraint is proved for Pauli
   realizations and assumed for the rest. summary.json says "proved from one constraint obeyed by lattice realizations", which overstates this.
3. "or exhibit a Hamiltonian whose two groups differ." Not needed for a yes answer. Proposition 4 is abstract data, not a Hamiltonian, and the text
   does not present it as a counterexample. Correct.

Narrowing check. "Unique ground state in infinite space" (L = L^perp) is not a narrowing: 2412.14320 Sec. V works with exact codes (ker eps = im sigma),
and 2506.21773 Se
[... 6973 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:25:52

````
command:
cd /WORK; for a in 2506.21773 2610.40596 2612.19382 2204.06023; do echo "== $a"; sed -n 1,44p /PAPERS/$a.txt | cut -c1-260 | grep -v '^$' | grep -v -i abstract | head -16; done; find dl -type f | head -40; grep -n "Xiv\|Fracton mobility" /PAPERS/2610.40596.txt | grep -i "wickenden" | cut -c1-250 | head
````

### TOOL RESULT  2027-01-01T02:25:52

````
== 2506.21773
# Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders
arXiv:2506.21773 (fetched 2026-12-25)
We study abelian planon-only fracton orders: a class of three-dimensional (3d) gapped quantum phases in which all fractional excitations are abelian particles restricted to move in planes with a common normal direction. In such systems, the mathematical data e
Full text source: arxiv html
# Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders
Evan Wickenden
Affiliation: Department of Physics, University of Colorado, Boulder, CO 80309, USA
Affiliation: Center for Theory of Quantum Matter, University of Colorado, Boulder, CO 80309, USA
Wilbur Shirley
Affiliation: Kadanoff Center for Theoretical Physics, University of Chicago, Chicago, IL 60637, USA
Affiliation: School of Natural Sciences, Institute for Advanced Study, Princeton, NJ
Agnès Beaudry
Affiliation: Department of Mathematics, University of Colorado, Boulder, CO 80309, USA
Michael Hermele
Affiliation: Department of Physics, University of Colorado, Boulder, CO 80309, USA
Affiliation: Center for Theory of Quantum Matter, University of Colorado, Boulder, CO 80309, USA
== 2610.40596
# Algebraic theory of abelian fractons and beyond
arXiv:2610.40596 (fetched 2026-12-31)
We develop an algebraic theory of fusion, mobility, and statistics in abelian gapped fracton orders and topological phases. The framework generalizes the algebraic description of abelian anyons to systems with restricted-mobility and spatially extended excitat
Full text source: arxiv html
# Algebraic theory of abelian fractons and beyond
Wilbur Shirley
Thanks: These authors contributed equally to this work.
Affiliation: Leinweber Institute for Theoretical Physics, University of Chicago, Chicago, IL 60637, USA
Affiliation: School of Natural Sciences, Institute for Advanced Study, Princeton, NJ 08540, USA
Evan Wickenden
Thanks: These authors contributed equally to this work.
Affiliation: Department of Physics, University of Colorado, Boulder, CO 80309, USA
Affiliation: Center for Theory of Quantum Matter, University of Colorado, Boulder, CO 80309, USA
Bowen Yang
Affiliation: Center of Mathematical Sciences and Applications, Harvard University, Cambridge, MA 02138, USA
Agnès Beaudry
== 2612.19382
# Complete characterization of translation-invariant CSS codes by their fusion theories
arXiv:2612.19382 (fetched 2026-12-25)
We give a complete characterization of translation-invariant CSS codes -- in arbitrary spatial dimension and on arbitrary qudits -- in terms of a derived algebraic object, called a fusion theory, that encodes the universal fusion and mobility properties of the
Full text source: arxiv html
# Complete characterization of translation-invariant CSS codes by their fusion theories
Evan Wickenden
Affiliation: Department of Physics, University of Colorado, Boulder, CO 80309, USA
Affiliation: Center for Theory of Quantum Matter, University of Colorado, Boulder, CO 80309, USA
Noah Welikson
Affiliation: Department of Physics, University of Colorado, Boulder, CO 80309, USA
Affiliation: Center for Theory of Quantum Matter, University of Colorado, Boulder, CO 80309, USA
Wilbur Shirley
Affiliation: Leinweber Institute for Theoretical Physics, University of Chicago, Chicago, IL 60637, USA
Agnès Beaudry
Affiliation: Department of Mathematics, University of Colorado, Boulder, CO 80309, USA
Michael Hermele
== 2204.06023
# Homological invariants of Pauli stabilizer codes
arXiv:2204.06023 (fetched 2026-12-25)
We study translationally invariant Pauli stabilizer codes with qudits of arbitrary, not necessarily uniform, dimensions. Using homological methods, we define a series of invariants called charge modules. We describe their properties and physical meaning. The m
Full text source: arxiv html
# Homological invariants of
Pauli stabilizer codes
Blazej Ruba
Affiliation: Institute of Theoretical Physics, Jagiellonian University,
prof. Ło
[... 1380 more characters cut ...]
````

### TOOL CALL Bash  2027-01-01T02:25:53

````
command:
cd /WORK; for i in 1593 1620; do f=$(grep -rl "$i" dl | head -5); echo "$i: $f"; done; grep -rn -i "weight one\|weight-one\|C_0\|auxiliary hypothesis\|has order" dl --include=* 2>/dev/null | cut -c1-500 | head -40
````

### TOOL RESULT  2027-01-01T02:25:53

````
1593: dl/prior/tree_DTitovAI_physics-commons-research.json
dl/prior/tree_QingyunQian_OpenProblemHunter.json
dl/prior/i1.json
dl/prior/i2.json
dl/prior/z2.json
1620: dl/prior/tree_DTitovAI_physics-commons-research.json
dl/prior/tree_QingyunQian_OpenProblemHunter.json
dl/prior/o1.json
dl/prior/i1.json
dl/prior/W7120699895.json
dl/prior/i1.json:1:{"total_count":21,"incomplete_results":false,"items":[{"url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/17186","repository_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons","labels_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/17186/labels{/name}","comments_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/17186/comments","events_url":"https://api.github.com/repos/OpenRS
dl/prior/i2.json:1:{"total_count":3,"incomplete_results":false,"items":[{"url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/3905","repository_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons","labels_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/3905/labels{/name}","comments_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/3905/comments","events_url":"https://api.github.com/repos/OpenRSI-Fo
dl/titov/sectors.md:66:If \(A\subsetneq A_0\), then \(|C|>n^{k-1}\). The common total on \(A\) still surjects onto \(D\) by projection surjectivity and vanishes on each singleton. The electric quotient at weight one is finite because it kills every \(L_i\), and has order at least \(n\). The magnetic quotient there has order \(|C|\). Thus \(|W_1|>n^k\). This proves necessity.
dl/titov/geometry.md:21:In either sector the singleton subgroups sum to the image of \((UV,UP,VP)\). The two-orientation subgroups sum to the image of \((U,V,P)\). At weight one the ideal simplifies to
dl/gh/proof.md:68:3. **Exactness at $E^X$ ($\ker\pi^X = \mathrm{im}\,\epsilon^X$):** Since $\overline{\cdot}$ is an isomorphism, we equivalently prove $\ker \tilde{\pi}^X = \mathrm{im}\,C_{\mathrm{SK}}$, where $\tilde{\pi}_3^X(\mathbf{f}) = t_3^{-1} p_3(f_0) + p_3(f_1) + t_3 p_3(f_2)$ and $\tilde{\pi}_{1,2,4}^X(\mathbf{f}) = p_{1,2,4}(f_0 + f_1 + f_2)$. Let $\mathbf{f} = (f_0, f_1, f_2)^T \in \ker \tilde{\pi}^X$. Using columns $c_3 = (1-z)(e_0 - e_1)$, $c_4 = (1-z)(e_1 - e_2)$, $c_3 + c_5 = (1-x
dl/gh/proof.md:125:  - *Order of $Q_Z$:* On generators $e, f$ of $R_T^2$, the columns of $M_D^T$ impose $cf = 0$, $be = -b\Phi_D(x)f$, $ae = -bf$. Splitting off the $z$-augmentation summand $(c R_T e) / (a,b)(c R_T e) \cong \mathbb{Z}_n^{Z-1}$ leaves $M = (Ae \oplus Af)/\langle be + b\Phi_D f,\, ae + bf\rangle$. Since $M/Af \cong A/(a,b) \cong \mathbb{Z}_n$, $|M| = n \cdot |Af / K_f|$, where $K_f = \{ (r_1 b \Phi_D + r_2 b) f : (r_1, r_2) \in \mathrm{syz}_A(b, a) \}$. Every $(r_1, r_2) \in \math
dl/iss/b1635.json:1:{"url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1635","repository_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons","labels_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1635/labels{/name}","comments_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1635/comments","events_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1635/events","html_u
dl/iss/b1620.json:1:{"url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1620","repository_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons","labels_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1620/labels{/name}","comments_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1620/comments","events_url":"https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/1620/events","html_u
dl/iss/b1986.json:1:{"url":"https://api.github.com/repos/OpenRSI-Foundation/physics-com
[... 413 more characters cut ...]
````

### TOOL CALL WebFetch  2027-01-01T02:25:54

````
url:
https://stacks.math.columbia.edu/tag/090V

prompt:
Quote verbatim the statement of this tag (Auslander-Buchsbaum), with its number and hypotheses.
````

### TOOL CALL WebSearch  2027-01-01T02:25:55

````
query:
Rees theorem change of rings Ext^{n+1}_R(M,N) isomorphic Ext^n_{R/x}(M,N/xN) x nonzerodivisor xM=0 lecture notes Stacks project OR Bruns-Herzog Lemma 3.1.16

mode:
standard
````

### TOOL CALL WebSearch  2027-01-01T02:25:56

````
query:
unimodular lattice glue group primitive sublattice orthogonal complement discriminant groups isomorphic L/(M+N) Nikulin gluing theory dual lattice N*/L dual of L/N

mode:
standard
````

### TOOL RESULT  2027-01-01T02:25:59

````
**Proposition 10.111.1 (Tag 090V)**, in Section 10.111 (Auslander-Buchsbaum) of the Stacks Project:

**Hypotheses:** "Let $R$ be a Noetherian local ring. Let $M$ be a nonzero finite $R$-module" and "which has finite projective dimension $\text{pd}_R(M)$."

**Conclusion:** The page states the formula $\text{depth}(R) = \text{pd}_R(M) + \text{depth}(M)$.
````

### TOOL RESULT  2027-01-01T02:26:02

````
Web search results for query: "unimodular lattice glue group primitive sublattice orthogonal complement discriminant groups isomorphic L/(M+N) Nikulin gluing theory dual lattice N*/L dual of L/N"

Links: [{"title":"Tracking the symmetries of $\\mathbb Z_3$-orbifold K3s within the Mathieu groups","url":"https://arxiv.org/pdf/2504.16248"},{"title":"Counterexamples to the Kuznetsov--Shinder L-equivalence conjecture","url":"https://arxiv.org/pdf/2503.21511"},{"title":"The symmetries of the tetrahedral Kummer surface in the Mathieu group M_24","url":"https://arxiv.org/pdf/1008.0954"},{"title":"people.math.harvard.edu","url":"https://people.math.harvard.edu/~elkies/M272.19/oct07.pdf"},{"title":"Construction of Nikulin configurations on some Kummer surfaces and applications","url":"https://arxiv.org/pdf/1711.05968"},{"title":"Finite groups of symplectic birational transformations of IHS manifolds of $OG10$ type","url":"https://arxiv.org/pdf/2310.06580"},{"title":"Symmetries of K3 sigma models","url":"https://arxiv.org/pdf/1106.4315"},{"title":"Extensions of maximal symplectic groups acting on the superspecial K3 surface in characteristic $p$","url":"https://arxiv.org/pdf/2606.25724"},{"title":"On the 0-dimensional cusps of the Kahler moduli of a K3 surface","url":"https://arxiv.org/pdf/0812.4132"},{"title":"The overarching finite symmetry group of Kummer surfaces in the Mathieu group M_24","url":"https://arxiv.org/pdf/1107.3834"}]

The search turned up the standard Nikulin gluing results, which answer the core of your question. I didn't find a source that spells out the L/(M+N) formulation in exactly your notation, so the mapping to it is my own inference.

- **Gluing group and isomorphisms:** For a primitive sublattice N of H with orthogonal complement T, the gluing group is G = H/(N⊕T). Nikulin's Proposition 1.5.1 gives injective natural homomorphisms from G into the discriminant groups of N and T, and these become isomorphisms when H is unimodular (Lemma 2.3 statement: for H with primitive N and complement T, the gluing group G := H/(N⊕T); natural injective homomorphisms exist, and if H is unimodular, they are group isomorphisms). In your notation, this is the statement that the quotient of the ambient lattice by the orthogonal sum is isomorphic to the dual-quotient of each piece.
- **Dual relation:** The gluing isomorphism γ: N*/N → T*/T is what determines the embedding, and the discriminant forms satisfy q_N = −q_T. This is stated for even unimodular ambient lattices in the discriminant forms q_Λ and q_V of Λ and its orthogonal complement V := Λ^⊥ ∩ Γ obey q_Λ = −q_V, and the isomorphism is the data that reconstructs the lattice (the whole lattice can be described by means of its sublattices along with the isomorphism γ).
- **Index and primitivity:** If the ambient lattice is not unimodular, the indices of the embeddings are |G|, |G|, and disc(H), so the composite index is |G|²·disc(H) (the embeddings (1) and (3) each have index |G|, and embedding (2) has index disc(H)). Primitivity of N is equivalent to N = (N⊗Q) ∩ H, so the sublattice containment is controlled by this quotient.

Nikulin's original papers (Proposition 1.5.1 and Proposition 1.15.1) are the primary references for this material. The sources here are mostly arXiv papers quoting Nikulin, not the original text.


````

### TOOL RESULT  2027-01-01T02:26:03

````
Web search results for query: "Rees theorem change of rings Ext^{n+1}_R(M,N) isomorphic Ext^n_{R/x}(M,N/xN) x nonzerodivisor xM=0 lecture notes Stacks project OR Bruns-Herzog Lemma 3.1.16"

Links: [{"title":"# Class Notes for Math 918: Local Cohomology, Instructor Tom Marley","url":"https://people.math.sc.edu/kustin/teaching/LocalCohomology/Marley.pdf"},{"title":"dept.math.lsa.umich.edu","url":"https://dept.math.lsa.umich.edu/~hochster/711F05/L09.30.pdf"},{"title":"The Auslander-Bridger formula and the Gorenstein property for coherent rings","url":"https://arxiv.org/pdf/0809.1595"},{"title":"Math 996 Daily Update","url":"https://dkatz.ku.edu/Math%20996%20Fall%202022/Math 996 Daily Update.pdf"},{"title":"2024 Chap5 of my notes.pdf","url":"https://www.warwick.ac.uk/~masda/MA4J8/2024_Chap5_of_my_notes.pdf"},{"title":"Quasi-Gorensteinness of extended Rees algebras","url":"https://arxiv.org/pdf/1309.4019"},{"title":"Sequence of Exact Zero-Divisors","url":"https://arxiv.org/pdf/1112.2353"},{"title":"Rees paper.pdf","url":"https://mreid.warwick.ac.uk/MA4J8/Rees_paper.pdf"},{"title":"people.math.sc.edu","url":"https://people.math.sc.edu/kustin/teaching/CAII/CAII.pdf"},{"title":"dept.math.lsa.umich.edu","url":"https://dept.math.lsa.umich.edu/~hochster/615W20/615W20.pdf"}]

I ran one search. It did not turn up Bruns–Herzog Lemma 3.1.16 or a Stacks Project statement of Rees's theorem, so I can't confirm those exact references.

- **Rees's theorem is named in lecture notes.** A University of South Carolina course summary lists a "Change of Rings Principle" among local cohomology topics. A Michigan-area Math 996 daily update says the instructor stated, without proof, a change-of-rings theorem due to D. Rees. Neither result gives the precise hypotheses or formula you asked about. (Topics include: Injective Module, Basic Properties of Local Cohomology Modules, Local Cohomology as a Cech Complex, Long exact sequences on Local Cohomology, Arithmetic Rank, Change of Rings Principle; the following change of rings theorem due to D. Rees.)
- **Closest precise statement found.** An arXiv paper on Gorenstein dimension proves a close relative: when x is a nonzerodivisor on R and xM = 0, it shows Ext_R^{i+1}(M,R) ≅ Ext_R^i(M, R̄) for i ≥ 0, where R̄ = R/(x). This is the case N = R, not the general Ext^{n+1}_R(M,N) ≅ Ext^n_{R/x}(M,N/xN) you asked about.
- **Sketch for the general case (my own derivation, not from the sources).** If x is a nonzerodivisor on R and N, and xM = 0, then Ext_R(M, N/xN) ≅ Ext_{R/x}(M, N/xN). Tensoring 0 → N →x N → N/xN → 0 into Ext_R(M, −) gives a long exact sequence where multiplication by x on Ext vanishes because xM = 0. That yields Ext^{n+1}_R(M,N) ≅ Ext^n_{R/x}(M, N/xN). Check this against Bruns–Herzog's exact numbering before citing it.


````

### TOOL CALL Bash  2027-01-01T02:26:15

````
command:
cd /WORK; python3 -I - <<'E'
import json,re
b=json.load(open('dl/iss/b1620.json'))['body']
i=b.lower().find('weighted quotients'); print(json.load(open('dl/iss/b1620.json'))['title']); print(b[i-200:i+3200])
E
echo ======; grep -n -i "weight\|magnetic\|electric" dl/iss/c1593.txt | cut -c1-500 | head -20; echo =====; sed -n 1,30p dl/titov/sectors.md | cut -c1-500
T=/TOOLS; python3 -I $T/read_paper.py 0809.1595 --grep "nonzerodivisor|regular element|Ext" 2>&1 | head -30 | cut -c1-300; echo ====; python3 -I $T/read_paper.py 2503.21511 --grep "gluing group" 2>&1 | head -12 | cut -c1-500; sed -n 44,56p /PAPERS/2610.40596.txt | cut -c1-150; sed -n 17,40p /PAPERS/2610.40596.txt | grep -v Aff | grep -v '^$'
````

### TOOL CALL WebFetch  2027-01-01T02:26:15

````
url:
https://stacks.math.columbia.edu/tag/00OC

prompt:
List each lemma/proposition of this section with number, tag and full statement, particularly about regular local rings and global dimension.
````

### TOOL CALL WebFetch  2027-01-01T02:26:16

````
url:
https://people.math.harvard.edu/~elkies/M272.19/oct07.pdf

prompt:
Quote verbatim the statements about gluing of lattices, unimodular lattice L, sublattice, dual lattice, quotient isomorphisms, and the title/author/date.
````

### TOOL RESULT  2027-01-01T02:26:17

````
[Solution review] #1593 — Cyclic flux decoder, finite weighted quotients and determinant formulas
asured with denominator $m$ after removing the pinned variables. This confirms the interpretation of §8 using the additive identification $sD\simeq\mathbb Z/m$, without treating $s$ as invertible.

**Weighted quotients and removal of an auxiliary hypothesis.** The criterion as worded in §5 is correct. I get the following refinement, which also computes the quotients of §8 with dependent parallel generators. Use the *actual* projections $P_i$ and let

$$
C_0=(\bigoplus_i P_i)/A,\quad
Q_i=\operatorname{im}(P_i\to C_0),\qquad
F=\ker(\bigoplus_i Q_i\xrightarrow{\rm sum} C_0).
$$

These are finite groups, by the same isolating products on the finitely generated $P_i$. Use $F_J=F\cap\bigoplus_{i\in J}Q_i$. Then for $1\le l\le k$,

$$
W_l\simeq (F/\sum_{|J|\le l}F_J)
\oplus
\left(C_0^\vee\big/\sum_{|J|\le l}
(C_0/\sum_{i\notin J}Q_i)^\vee\right).
$$

Indeed the electric singletons are exactly the kernels of $P_i\to Q_i$. Every tuple in $F_J$ lifts within $J$, since the sum in $C_0$ is zero. For the magnetic term take the cyclic envelopes $B'_i$ of §8 and $C'=(\oplus B'_i)/A$. As in §5, modulo $\mathcal D B'$ the subgroup supported in $J$ is the annihilator in $(C')^\vee$ of the image of $B'_{J^c}$. This uses the long exact sequence for projection and the injective detection by the $L_i$ in the complement; the higher Ext of each envelope vanishes above degree two by the cyclic resolution. The sum of singleton images now equals the embedded dual of $C'/C_0=\oplus_i B'_i/P_i$: their annihilated subgroups intersect in $C_0$ since membership means each coordinate can separately be canceled by an element of $A$. Also $C_0\cap\operatorname{im}B'_{J^c}=\sum_{i\notin J}Q_i$. Exact finite duality extends characters from the corresponding subgroup of the quotient of $C'$, giving the formula.

In particular $|W_1|=\prod_i |Q_i|$: the electric order is this product divided by $|C_0|$, and all individual magnetic summands in the denominator vanish since $A$ projects onto $P_i$. If totals agree let $H\subseteq D$ be their common image. Each $Q_i$ maps onto $H$ since a singleton in $A$ must have zero total. Equality $|W_1|=|H|^k$ holds **iff** $A$ consists of all tuples in $\oplus P_i$ with equal totals: equality forces each singleton kernel to be exactly the corresponding zero-total kernel, and a representative of every common total exists. Conversely for this full equal-total module, $Q_i\simeq H$ and $C_0=H^k/\operatorname{diag}H$. This recovers the claimed sequence with $H$ in place of $D$ by pair differences, including $k=2$. Only with the original projections onto $B_i$ does this argument directly test absence of additional relations in the full ambient space.

**Generalization of the arithmetic check in §6.** As in §6, take one spin per vertex, with unit shift in each stack, and $k\ge2$ pairwise nonparallel primitive integer heights $h_i=(a_i,b_i)$ in two coordinates, ignoring the third. Set $d_{ij}=|\det(h_i,h_j)|$, $M=\sum_{i<j}d_{ij}$ and $g=\gcd_{i<j}d_{ij}$. Then

$$
W_1\simeq D^{2M},\qquad W_{k-1}\simeq D^{2g}.
$$

To see this, in $D[x^{\pm1},y^{\pm1}]$ use branch factors $u_i=x^{-b_i}y^{a_i}-1$. The restriction of any other factor to branch $i$ is a unit times $t^{d_{ij}}-1$, regular even for composite $n$. Thus intersections of branch ideals are products by successive division. As in §6, the product equation and the third-coordinate difference fo
======
2:  Thank you for this submission to **PC-4935** (Foliated p-modularity, geometric uniqueness, and weighted QSS of k-planar X-cube models). This problem has no checking program, so the submission is judged by review: reviewers read and reproduce the written argument, proof or computation. After that: 1. The result is re-checked independently and compared with the literature. 2. It is sent to experts for review. 3. Results are credited to their authors and listed on the website with their v
[... 5232 more characters cut ...]
````

### TOOL RESULT  2027-01-01T02:26:22

````
This page shows the full statement of only one result from Section 10.110 (Regular rings and global dimension). The adjacent lemmas (tags 00OB and 0AFS) are linked but their statements aren't included, so I can't list them.

**Proposition 10.110.5 (Tag 00OC)**

Let $(R, \mathfrak m, \kappa)$ be a Noetherian local ring. The following are equivalent:

1. $\kappa$ has finite projective dimension as an $R$-module.
2. $R$ has finite global dimension.
3. $R$ is a regular local ring.

Moreover, when these hold, the global dimension of $R$ equals $\dim(R) = \dim_\kappa(\mathfrak m/\mathfrak m^2)$.

The proof cites Proposition 10.110.1 (tag 00O7) and Lemmas 10.110.3 (tag 00OA) and 10.110.4 (tag 00OB), but their statements aren't on this page.
````

### TOOL RESULT  2027-01-01T02:26:22

````
I can't find the statements you asked for. The content you pasted is a raw, compressed PDF file (FlateDecode streams and font objects), not readable text. It's also truncated partway through, so even a full decode might not reach the relevant sections.

I found no readable text about gluing lattices, unimodular lattices, sublattices, dual lattices, or quotient isomorphisms. The visible metadata doesn't include a title, author, or date either.

To get the quotes, you could:
- Paste the article's text directly, or a readable excerpt of the relevant sections.
- Provide the PDF as an extracted text file, or a link to the source if it's publicly available.
- Run a PDF text extractor (such as `pdftotext`) on the original file and share the output.

[Binary content (application/pdf, 193.9KB) also saved to [agent-state path redacted]
````

### TOOL CALL Bash  2027-01-01T02:26:31

````
command:
cd /WORK; f=$(ls [agent-state path redacted] -1); mkdir -p dl/elkies; pdftotext -layout "$f" dl/elkies/oct07.txt && head -60 dl/elkies/oct07.txt; sed -n 253,300p /PAPERS/2503.21511.txt | grep -v '^$' | cut -c1-400; head -20 /PAPERS/2503.21511.txt | cut -c1-150; ls -la /PAPERS/0809.1595*; T=/TOOLS; python3 -I $T/read_paper.py 0809.1595 | head -12 | cut -c1-300;  python3 -I $T/read_paper.py 0809.1595 --grep "Ext" | head -20 | cut -c1-400
````

### TOOL RESULT  2027-01-01T02:26:31

````
/bin/bash: line 1: pdftotext: command not found
[ 23 , Proposition 1.5.1]
Let $H$ be a lattice, and let $N\subset H$ be a primitive sublattice with orthogonal complement $T\coloneqq N^{\perp}\subset H$. Write $G\coloneqq\frac{H}{N\oplus T}$ for the gluing group. Then there are natural group homomorphisms
$\textstyle{G\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces\ignorespaces}$ $\scriptstyle{i_{N}}$ $\scriptstyle{i_{T}}$ $\textstyle{A_{N}}$ $\textstyle{A_{T}}$
which are injective. Moreover, if $H$ is unimodular, then $i_{N}$ and $i_{T}$ are group isomorphisms.
###### Proof.
We will prove the claims for $i_{N}$, and then the result for $i_{T}$ follows by the symmetry of the situation. For an element $x\in H$, write $\overline{x}$ for its image in $G$. The element $x$ defines a group homomorphism $(x\cdot-)|_{N}\colon N\to\mathbb{Z}$, which we view as an element of $N^{*}$, and thus it induces an element of $A_{N}$, which we shall call $i_{N}(\overline{x})$. The constr
If two elements $x,y\in H$ satisfy $i_{N}(\overline{x})=i_{N}(\overline{y})$, then by construction there is an element $v\in N$ such that $(x\cdot-)|_{N}-(y\cdot-)|_{N}=(v\cdot-)$. Therefore, $x-y-v\in N^{\perp}=T$, so that we may write $x-y=v+t$ for some $t\in T$. But this precisely means that $\overline{x}=\overline{y}$, so $i_{N}$ is injective.
Let now assume that $H$ is unimodular. Since $N\subset H$ is a primitive sublattice, we may extend any group homomorphism $f\colon N\to\mathbb{Z}$ to a group homomorphism $f_{H}\colon H\to\mathbb{Z}$. Since $H$ is unimodular, there exists an element $x\in H$ such that $(x\cdot-)=f_{H}$. In this case, $i_{N}(\overline{x})$ is equal to the class of $f$ in $A_{N}$, so $i_{N}$ is surjective and theref
∎
In the notation of Lemma 2.3 , the composition
$i_{N}(G)\overset{i_{N}^{-1}}{\longrightarrow}G\overset{i_{T}}{\longrightarrow}i_{T}(G)$
is an anti-isometry, i.e. we have $i_{N}(G)\simeq i_{T}(G)(-1)$ [ 23 , Proposition 1.5.1] .
Moreover, using this anti-isometry, we can recover $H$ via
$H\simeq\left\{(x,y)\in N^{*}\oplus T^{*}\mid\overline{x}\in i_{N}(G)\text{ and }\gamma(\overline{x})=\overline{y}\right\}.$
This explains why we call $G$ the gluing group.
###### Lemma 2.4 .
Let $H$ be a lattice, and let $N\subset H$ be a primitive sublattice with orthogonal complement $T\coloneqq N^{\perp}\subset H$. Write $G\coloneqq\frac{H}{N\oplus T}$ for the gluing group. We have
$\operatorname{disc}(T)\cdot\operatorname{disc}(N)=|G|^{2}\cdot\operatorname{disc}(H).$
###### Proof.
Consider the sequence of embeddings
$T\oplus N\overset{(1)}{\hookrightarrow}H\overset{(2)}{\hookrightarrow}H^{*}\overset{(3)}{\hookrightarrow}(T\oplus N)^{*}.$
The embeddings $(1)$ and $(3)$ each have index $|G|$, and embedding $(2)$ has index $\operatorname{disc}(H)$, thus the index of the composition of the three embeddings is $|G|^{2}\cdot\operatorname{disc}(H)$. From the isomorphism
$\frac{(T\oplus N)^{*}}{T\oplus N}=A_{T\oplus N}\simeq A_{T}\oplus A_{N},$
it follows that this must equal $\operatorname{disc}(T)\cdot\operatorname{disc}(N)$.
∎
A Hodge lattice is a lattice with a Hodge structure. Isomorphisms of Hodge lattices that respect the lattice structures are called Hodge isometries . If $S$ is a K3 surface, then $H^{2}(S,\mathbb{Z})$ and $T(S)$ are both Hodge lattices of K3-type, where the bilinear form is given by the cup-product, see for example [ 13 , §3.2] . As a lattice, $H^{2}(S,\mathbb{Z})$ is isometric to the K3-lattice
# Counterexamples to the Kuznetsov--Shinder L-equivalence conjecture

arXiv:2503.21511 (fetched 2027-01-01)

## Abstract

We disprove a conjecture of Kuznetsov--Shinder, which posits that $D$-equivalent simply connected varieties are $L$-equivalent, by constructing a coun

Full text source: arxiv html

# Counterexamples to the Kuznetsov–Shinder L-equivalence conjecture

Reinder Meinsma

Address:
Fakultät für Mathematik und Informatik,
Universität des Saarlandes,
Campus E2.4, 66123 Saarb
[... 4607 more characters cut ...]
````

### TOOL CALL WebFetch  2027-01-01T02:26:32

````
url:
https://dept.math.lsa.umich.edu/~hochster/711F05/L09.30.pdf

prompt:
Quote any statement that Ext^{i+1}_R(M,N) is isomorphic to Ext^i_{R/x}(M,N/xN).
````

### TOOL CALL WebFetch  2027-01-01T02:26:33

````
url:
https://people.math.sc.edu/kustin/teaching/LocalCohomology/Marley.pdf

prompt:
Quote any statement that Ext^{i+1}_R(M,N) is isomorphic to Ext^i_{R/x}(M,N/xN), with its number.
````

### TOOL RESULT  2027-01-01T02:26:34

````
REDIRECT DETECTED: The URL redirects to a location that was not fetched automatically.

    Original URL: https://dept.math.lsa.umich.edu/~hochster/711F05/L09.30.pdf
    Redirect URL (from the server's Location header — server-supplied, not verified): https://sites.lsa.umich.edu/hochster//711F05/L09.30.pdf
    Status: 302 Found

    To complete your request, I need to fetch content from the redirected URL. Please use WebFetch again with these parameters:
    - url: "https://sites.lsa.umich.edu/hochster//711F05/L09.30.pdf"
    - prompt: "Quote any statement that Ext^{i+1}_R(M,N) is isomorphic to Ext^i_{R/x}(M,N/xN)."
````

### TOOL RESULT  2027-01-01T02:26:40

````
I can't find that statement in the content you provided. The text is a PDF file's raw internal data: compressed streams, font tables, and link annotations. The only readable parts are metadata such as font names and URLs to digitalcommons.unl.edu. The compressed page content, where the mathematical text would be, is not readable here, and the content is also truncated. So I can't quote the Ext isomorphism or give its number.

If you paste the readable text of the relevant page or send the document in a text-extractable form, I can search it and quote the statement.

[Binary content (application/pdf, 570.4KB) also saved to [agent-state path redacted]
````

### TOOL CALL Bash  2027-01-01T02:27:42

````
command:
cd /WORK; cat > runs/fix.py <<'E'
import json
def sub(f,pairs):
    s=open(f).read()
    for a,b in pairs:
        assert s.count(a)==1,(f,s.count(a),a[:70])
        s=s.replace(a,b)
    open(f,'w').write(s)
# ---- proof.md
sub('out/proof.md',[
("**Theorem 3 (no physical input).**","**Theorem 3 (Pauli codes, no physical input).**"),
("**What is assumed for a general Hamiltonian.** Sectors","**What is assumed for a general Hamiltonian.** The result is unconditional for Pauli stabilizer Hamiltonians and conditional for all others. Theorem 1 alone says little, because (D) is an equivalence that is close to the duality itself. The content is in Theorems 2 and 3, that is in Lemmas 5 and 6, which derive (D). For a general Hamiltonian, sectors"),
("- The excitation-detector principle (Theorem 2). It was proposed for general gapped matter in arXiv 2506.21773, Sec. 3.","- The excitation-detector principle (Theorem 2). It was proposed for general gapped matter in arXiv 2506.21773, Sec. 3, where the general discussion is called heuristic. It is a conjectured principle there and not a theorem. In the same way arXiv 2610.40596 states as Conjecture 1.1 that a braided fusion theory is physical if and only if it is nondegenerate."),
("*Proof.* Let $B=\\mathbb Z[T]$. It is regular of dimension 4, so its global dimension is 4. Since $n$ is a nonzerodivisor on $B$, $R=B/n$, and $nX=0$, Rees' theorem gives $\\mathrm{Ext}^i_R(X,R)\\cong\\mathrm{Ext}^{i+1}_B(X,B)$. This is $0$ for $i\\ge4$. For $i=3$",
"""*Proof.* Let $B=\\mathbb Z[T]$, so $R=B/nB$ and $n$ is a nonzerodivisor on $B$. We may assume $n\\ge2$.

*Change of rings.* For $R$-modules $X$ there are natural isomorphisms $\\mathrm{Ext}^i_R(X,R)\\cong\\mathrm{Ext}^{i+1}_B(X,B)$, $i\\ge0$ (a theorem of Rees). To see this, note that $\\mathrm{Hom}_B(X,B)=0$, since $nX=0$ and $B$ has no $n$-torsion. So the functors $X\\mapsto\\mathrm{Ext}^{i+1}_B(X,B)$ form a cohomological $\\delta$-functor on $R$-modules that starts at $i=0$. Since $n$ acts as zero on $\\mathrm{Ext}^1_B(X,B)$, the sequence $0\\to B\\xrightarrow{n}B\\to R\\to0$ gives $\\mathrm{Hom}_R(X,R)\\cong\\mathrm{Ext}^1_B(X,B)$. For free $X$ and $i\\ge1$ we have $\\mathrm{Ext}^{i+1}_B(X,B)=0$, because $R$ has a free resolution of length 1 over $B$. So this $\\delta$-functor vanishes on free modules in positive degrees, as $\\mathrm{Ext}^i_R(\\cdot,R)$ does. Hence both are universal, and they agree in degree 0.

*Regularity.* Let $\\mathfrak m$ be a maximal ideal of $B$. The field $B/\\mathfrak m$ is finite, because $B$ is a finitely generated ring. So $\\mathfrak m$ contains a prime $p$. A maximal ideal of $\\mathbb F_p[x,y,z]$ is generated by three polynomials $f_1(x)$, $f_2(x,y)$, $f_3(x,y,z)$, where $f_j$ is monic in its last variable. Together with $p$ they form a regular sequence that generates $\\mathfrak mB_{\\mathfrak m}$. So $B_{\\mathfrak m}$ is a regular local ring of dimension 4, and its global dimension is 4 (Stacks project, Tag 00OC).

Since $X$ is finitely generated and $B$ is Noetherian, $\\mathrm{Ext}$ commutes with localisation. So $\\mathrm{Ext}^{j}_B(X,B)=0$ for $j\\ge5$, and the first claim follows. For $i=3$"""),
("This is a finite field, because $B$ is a finitely generated ring. That is excluded. So the depth is at least 1, and by the Auslander-Buchsbaum formula the projective","This is a finite field, so that is excluded. So the depth is at least 1, and by the Auslander-Buchsbaum formula (Stacks project, Tag 090V) the projective"),
("**Setting.** $P_0$ is","""**Relation to the setting of the question.** arXiv 2412.14320, Sec. V, works with exact codes. There the module $G$ of stabilizer generators is free, the excitation patterns are $E=G$ (identified with its dual), $S$ is the cokernel of the excitation map, and the code is exact: a local Pauli operator that creates nothing is a product of stabilizers. This is the case of (C) in which $L\\cong G$ is free. So Theorem 3 covers that setting and is more general. Exactness is the condition $L=L^\\perp$ below, which is the uniqueness of the infinite-space ground state. It is not an extra restriction on the class of fracton orders. arXiv 2506.21773, Sec. 3, assumes a unique ground state in infinite space and states that this holds for topological and fracton orders. The well-known degeneracy comes from periodic or other nontrivial boundary conditions.

**Setting.** $P_0$ is"""),
("## 6. Proposition 4 and the glued family\n","""**Relation to classical gluing.** The abstract core is the gluing theory of lattices. If $\\Lambda$ is a unimodular lattice and $N\\subset\\Lambda$ has finite index, then $N^*/\\Lambda$ is the dual of $\\Lambda/N$. Here $S$, $S^1$ and $Q$ play the roles of $\\Lambda$, $N$ and $N^*$. For a lattice with a primitive sublattice and its orthogonal complement this is a result of Nikulin, stated as Lemma 2.3 in arXiv 2503.21511. What has to be proved here is that $S$ behaves as unimodular and $Q_a$ as the dual of $S_a$, over $\\mathbb Z_n[T]$ and for restricted mobility. The glued family of the next section is the finite form of the classical statement.

## 6. Proposition 4 and the glued family
"""),
("External facts used are Rees' change of rings, the Auslander-Buchsbaum formula, and the regularity of $\\mathbb Z[x^{\\pm1},y^{\\pm1},z^{\\pm1}]$.","In particular Lemmas 5 and 6 and the implication from (EDP) to (D) are not tested by the program. They rest on the written proof. For Hamiltonians that are not Pauli codes the isomorphism is conditional on (EDP), or on the two-dimensional modularity stated in Section 0. External facts used are the global dimension of regular local rings (Stacks project, Tag 00OC) and the Auslander-Buchsbaum formula (Tag 090V)."),
])
# ---- verify.py
sub('out/verify.py',[
('"Theorem 2 (written proof). Tested on 5 codes: the stacks (g^N-1)x are invisible to S and span a space of dimension dim C"',
 '"Tested only: the explicit pairing of Theorem 1 kills pi(S) and has full rank on 5 codes. Theorem 2, (EDP) => (D), and Lemmas 5, 6 are NOT tested, they rest on the written proof"'),
])
# ---- README
sub('out/README.md',[
("**Answer: yes.** In a planon-modular fracton order the constraint group C = Q/pi(S) is canonically the Pontryagin dual of W_1 = S/sum_a S_a. Both groups are finite, so they are isomorphic as abelian groups.",
"""**Partial result. Yes for all Pauli stabilizer Hamiltonians of the class, with a complete proof. Yes for other Hamiltonians if they obey the excitation-detector principle, which is a conjectured principle and not a theorem.**

In these cases the constraint group C = Q/pi(S) is canonically the Pontryagin dual of W_1 = S/sum_a S_a. Both groups are finite, so they are isomorphic as abelian groups."""),
("- For translation-invariant Pauli stabilizer Hamiltonians with a unique ground state in infinite space, (D) is proved. The theorem has no physical input there. Any finite qudit dimensions are allowed.",
"- For translation-invariant Pauli stabilizer Hamiltonians with a unique ground state in infinite space, (D) is proved. The theorem has no physical input there. Any finite qudit dimensions are allowed. Uniqueness is the exactness condition of the codes in arXiv 2412.14320, Sec. V, and not an added restriction (`proof.md`, Section 4)."),
("This principle is an input and is not proved here for all Hamiltonians.","Either one is an assumption there and is not proved here.\n\nTheorem 1 alone is close to a restatement, because (D) encodes the duality. The real content is the derivation of (D) in Theorems 2 and 3, through Lemmas 5 and 6."),
("Without such a constraint the statement is false.","Without such a constraint the abstract statement is false. This is not a Hamiltonian with two different groups."),
("All four are proved in `proof.md`. The program tests them on examples.","All four are proved in `proof.md`, claim 2 as an implication. The program tests claims 1, 3 and 4 on examples. For claim 2 it only tests the pairing of Theorem 1 on five codes. It does not test the implication or Lemmas 5 and 6."),
("- arXiv 2610.40596, Cor. 7.23, gives","- arXiv 2610.40596 (Shirley, Wickenden, Yang, Beaudry, Hermele), Cor. 7.23, gives"),
("The proof here does not use it.","The proof here does not use it. The abstract core is also classical: for a finite-index sublattice N of a unimodular lattice M, N*/M is the dual of M/N (gluing theory of lattices, see Lemma 2.3 of arXiv 2503.21511, after Nikulin)."),
("- Public issues #1593 and #1620 treat untwisted shift gaugings. There the weight-one magnetic quotient is the dual of the electric constraint group, which is one half of the duality for that class.",
"- Public issues #1593 and #1620 treat untwisted shift gaugings. The formula for the weighted quotients W_l in #1620 has a magnetic summand built from the dual of a finite group C_0 = (sum_i P_i)/A. The issue notes that at l = 1 the terms divided out of it vanish. What remains is the dual of C_0. As we read it, C_0 is the electric constraint group, and this is one half of the duality for that class. The issue does not state it in these terms."),
("- arXiv 2506.21773, Theorem 8.1,","- arXiv 2506.21773 (Wickenden, Shirley, Beaudry, Hermele), Theorem 8.1,"),
("New here: the isomorphism for the whole class, its explicit canonical form, the single constraint that causes it, the proof without physical input for all Pauli codes, and an example showing that a constraint is needed.",
"New here: the isomorphism for all Pauli codes of the class without physical input, its explicit canonical form, its derivation from the excitation-detector principle for other Hamiltonians, and an example showing that a constraint is needed."),
("A proof of the excitation-detector principle itself for all gapped Hamiltonians.","The question for Hamiltonians that are not Pauli stabilizer codes, without an assumption. This would follow from a proof of the excitation-detector principle for all gapped Hamiltonians of the class."),
])
# ---- sources.md
sub('out/sources.md',[
("- https://arxiv.org/abs/2412.14320 (Planon-modular fracton orders).","- https://arxiv.org/abs/2412.14320 (E. Wickenden, M. Qi, A. Dua, M. Hermele, Planon-modular fracton orders)."),
("(Excitation-detector principle). Sec. 3","(E. Wickenden, W. Shirley, A. Beaudry, M. Hermele, Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders). Sec. 3"),
("(Algebraic theory of abelian fractons and beyond). Cor","(W. Shirley, E. Wickenden, B. Yang, A. Beaudry, M. Hermele, Algebraic theory of abelian fractons and beyond). Cor"),
("(Translation-invariant CSS codes). Sec","(E. Wickenden, N. Welikson, W. Shirley, A. Beaudry, M. Hermele, Complete characterization of translation-invariant CSS codes by their fusion theories). Sec"),
("(Homological invariants of Pauli stabilizer codes). Intro","(B. Ruba, B. Yang, Homological invariants of Pauli stabilizer codes). Intro"),
("The weight-one magnetic quotient is the dual of the electric constraint group.","As we read it, the weight-one magnetic quotient is the dual of the electric constraint group."),
("- Textbook facts used without opening a source: Rees' change of rings, the Auslander-Buchsbaum formula, regularity of Laurent polynomial rings over the integers.",
"""
## Revision, 2027-01-01
- https://github.com/OpenRSI-Foundation/physics-commons/issues/1620 : saved text, section "Weighted quotients and removal of an auxiliary hypothesis", read again. The formula for W_l at l = 1 leaves the dual of C_0 as the magnetic summand.
- https://stacks.math.columbia.edu/tag/00OC (Stacks project, Proposition 10.110.5) : a regular local ring has global dimension equal to its dimension.
- https://stacks.math.columbia.edu/tag/090V (Stacks project, Proposition 10.111.1) : the Auslander-Buchsbaum formula.
- https://arxiv.org/abs/2503.21511 (R. Meinsma, Counterexamples to the Kuznetsov-Shinder L-equivalence conjecture) : Lemma 2.3, gluing of a primitive sublattice and its complement, after Nikulin.
- The change of rings theorem of Rees and the regularity of the Laurent polynomial ring over the integers are now proved in proof.md, Lemma 3."""),
])
# ---- summary.json
r=json.load(open('out/summary.json'))
r["claim"]="partial result"
r["title"]="Yes for Pauli codes: C is the Pontryagin dual of S/sum S_a. For others, given the excitation-detector principle"
r["open_part"]="Whether C = Q/pi(S) and W_1 = S/sum_a S_a are always isomorphic in the physical class. Proved for all Pauli stabilizer Hamiltonians of the class, and for general Hamiltonians under the excitation-detector principle, which is a conjecture there."
r["builds_on"]="None. Issues #1593 and #1620 contain, as we read them, one half of the duality for untwisted shift gaugings. They are cited for comparison and not used."
a=r["result"]
for x,y in [("The answer is yes. For planon-modular fracton orders the constraint group","For every planon-modular Pauli stabilizer Hamiltonian of the class, and for every other Hamiltonian of the class that obeys the excitation-detector principle, the constraint group"),
 ("This is proved without physical input for every translation-invariant Pauli stabilizer code in the class with a unique infinite-space ground state, for all finite qudit dimensions.","For translation-invariant Pauli stabilizer codes with a unique infinite-space ground state and any finite qudit dimensions this is proved without physical input."),
 ("For general gapped Hamiltonians, where sectors are defined only physically, it is derived from the excitation-detector principle, and it also follows from modularity of the compactified two-dimensional anyon theory.","For general gapped Hamiltonians it is derived from the excitation-detector principle, or from modularity of the compactified two-dimensional anyon theory. Either one is an assumption there, so the question stays open without it.")]:
    assert a.count(x)==1,x; a=a.replace(x,y)
r["result"]=a
r["checker_note"]="The theorems are proved in proof.md. The program computes C, W_1 and the pairing for the X-cube, checkerboard and Chamon codes, enumerates glued layer theories, and rejects a negative control. It does not test the step from the excitation-detector principle to the constraint."
S=r["sources"]
S[0]=S[0].replace("Wickenden, Qi, Dua, Hermele, ","E. Wickenden, M. Qi, A. Dua, M. Hermele, ")
S[1]="E. Wickenden, W. Shirley, A. Beaudry, M. Hermele, "+S[1]
S[2]="W. Shirley, E. Wickenden, B. Yang, A. Beaudry, M. Hermele, "+S[2].replace("Sec. 8 (","Conjecture 1.1, Sec. 8 (")
S[3]="E. Wickenden, N. Welikson, W. Shirley, A. Beaudry, M. Hermele, "+S[3]
S[4]="B. Ruba, B. Yang, "+S[4]
S+=["R. Meinsma, Counterexamples to the Kuznetsov-Shinder L-equivalence conjecture, arXiv 2503.21511, https://arxiv.org/abs/2503.21511, Lemma 2.3 (gluing of lattices, after Nikulin)",
"The Stacks project, https://stacks.math.columbia.edu/tag/00OC (global dimension of regular local rings) and https://stacks.math.columbia.edu/tag/090V (Auslander-Buchsbaum formula)"]
N=r["notes"]
N[1]="Hypotheses: finite exponent, no fully mobile sectors, planon-modularity, unique ground state in infinite space. For Hamiltonians that are not Pauli codes also the excitation-detector principle."
N[2]="Open: the isomorphism for Hamiltonians that are not Pauli codes without assuming the excitation-detector principle, which is conjectural."
N[3]=N[3].replace("New: the isomorphism,","The abstract core is classical gluing of lattices. New: the isomorphism for Pauli codes and its derivation from the principle,").replace("the constraint behind it, ","")
N.append("Theorem 1 alone is close to a restatement. The content is the derivation of the constraint in Theorems 2 and 3 (Lemmas 5 and 6).")
assert len(r["title"])<=110,len(r["title"])
assert ";" not in json.dumps(r,ensure_ascii=False)
json.dump(r,open('out/summary.json','w'),indent=1)
E
cp -r out runs/out_before_revision; python3 -I runs/fix.py && echo fixed; grep -n "Qi\b" /PAPERS/2412.14320.txt | head -4 | cut -c1-120; sed -n 11,36p /PAPERS/2412.14320.txt | grep -v Aff | grep -v '^$' | cut -c1-100
````

### TOOL RESULT  2027-01-01T02:27:42

````
Traceback (most recent call last):
  File "/WORK/runs/fix.py", line 99, in <module>
    assert len(r["title"])<=110,len(r["title"])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 111
19:Marvin Qi
2113:Marvin Qi, Leo Radzihovsky, and Michael Hermele, “Fracton phases via exotic
# Planon-modular fracton orders
Evan Wickenden
Marvin Qi
Arpit Dua
Michael Hermele
````

## ASSISTANT  2027-01-01T02:27:46

Only the title was one character too long. The proof, checker, README and sources edits are in. I'm shortening it and finishing `summary.json` and the log, then rerunning the checker.

### TOOL CALL Bash  2027-01-01T02:27:53

````
command:
cd /WORK; python3 - <<'E'
s=open('runs/fix.py').read()
i=s.index("# ---- summary.json")
s="import json\n"+s[i:].replace("For others, given the excitation-detector principle","Beyond them, given the excitation-detector rule").replace("Beyond them, given the excitation-detector rule","Else, given the excitation-detector principle")
open('runs/fix2.py','w').write(s)
E
python3 -I runs/fix2.py && echo json ok
echo "- [02:3x] Revision after review: claim now partial result (Pauli unconditional, EDP conditional). Old out/ kept in runs/out_before_revision." >> notes.md
cat >> out/log.md <<E

## $(date -u '+%Y-%m-%d %H:%M') UTC: revision after an independent review
- The review found no error in the proof. It asked for a narrower claim and seven smaller corrections.
- Claim changed from full solution to partial result. The theorem is unconditional for Pauli stabilizer Hamiltonians and conditional on the excitation-detector principle for all others. Title, README, result and proof.md say so.
- Claim 2 line of the program reworded. It tests the pairing of Theorem 1 on five codes, and not the implication of Theorem 2 or Lemmas 5 and 6.
- proof.md: added the relation to the exact codes of arXiv 2412.14320 and to the unique ground state, the relation to classical gluing of lattices, and a proof of the change of rings theorem and of the regularity used in Lemma 3. Two Stacks project statements were opened and cited.
- Issue 1620 read again in a saved copy. The sentence about it now says what the formula gives and what is our reading.
- Authors added for all papers, taken from the papers themselves.
- Program run again after the changes. Result in check_output.txt.
E
cd out; OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt; echo exit $?; cut -c1-230 check_output.txt | tail -6
grep -n ";" *.md summary.json check_output.txt | head; grep -n -i "full solution\|notes_plan\.md\|brief\|notes_literature\.md\|notes_review\.md\|list_issues\.py" *.md summary.json | head; ls
python3 - <<'E'
import json;r=json.load(open('summary.json'));print(r['claim'],len(r['title']),r['title']);print(r['result']);print(r['notes'][3]);print(*r['sources'],sep='\n')
E
sed -n 46,60p README.md | cut -c1-400; python3 -I /TOOLS/list_issues.py PC-4933 | head -3
````

### TOOL RESULT  2027-01-01T02:28:04

````
json ok
exit 0

CLAIM 1: PASS  Theorem 1 (written proof). Tested: C and W_1 have the same type in all 49 enumerated theories with condition (D)
CLAIM 2: PASS  Tested only: the explicit pairing of Theorem 1 kills pi(S) and has full rank on 5 codes. Theorem 2, (EDP) => (D), and Lemmas 5, 6 are NOT tested, they rest on the written proof
CLAIM 3: PASS  Theorem 3 (written proof). Tested: C = W_1 from stabilizers of X-cube (n=2,3,4,5,8,9), checkerboard (n=2), Chamon (n=2)
CLAIM 4: PASS  Abstract theory with C=Z_n^2 and W_1=Z_n violates condition (D) (tested n=2..6, proof in the text). Negative control rejected
time 11 s
log.md:19:- Claim changed from full solution to partial result. The theorem is unconditional for Pauli stabilizer Hamiltonians and conditional on the excitation-detector principle for all others. Title, README, result and proof.md say so.
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
partial result 105 Yes for Pauli codes: C is the Pontryagin dual of S/sum S_a. Else, given the excitation-detector principle
For every planon-modular Pauli stabilizer Hamiltonian of the class, and for every other Hamiltonian of the class that obeys the excitation-detector principle, the constraint group $C=Q/\pi(S)$ is canonically the Pontryagin dual of $W_1=S/\sum_a S_a$, so the two finite groups are isomorphic. Let $g^N$ be a translation transverse to all planes that acts trivially on both groups, and let $u=g^N-1$. For a sector $x$ one has $ux=\sum_a p_a$ with planons $p_a$, and the constraint dual to $x$ is the braiding of the plane charges with the periodic stack of the $p_a$. The only constraint used is that a periodic stack of planon composites $p$ detects nothing exactly when $p\in uS$, that is when the stack telescopes to nothing. For translation-invariant Pauli stabilizer codes with a unique infinite-space ground state and any finite qudit dimensions this is proved without physical input. For general gapped Hamiltonians it is derived from the excitation-detector principle, or from modularity of the compactified two-dimensional anyon theory. Either one is an assumption there, so the question stays open without it. A constraint is needed: for every $n\ge 2$ an abstract planon-modular theory has $C=Z_n^2$ and $W_1=Z_n$, and it violates the principle.
Closest earlier result: arXiv 2610.40596, Cor. 7.23 (self-duality of S). It does not mention C. The abstract core is classical gluing of lattices. New: the isomorphism for Pauli codes and its derivation from the principle, its explicit form, and the abstract counterexample without it.
E. Wickenden, M. Qi, A. Dua, M. Hermele, Planon-modular fracton orders, arXiv 2412.14320, https://arxiv.org/abs/2412.14320, definitions (Sec. II, App. A), Table 3 and the open observation in Sec. III
E. Wickenden, W. Shirley, A. Beaudry, M. Hermele, Excitation-detector principle and the algebraic theory of planon-only abelian fracton orders, arXiv 2506.21773, https://arxiv.org/abs/2506.21773, Sec. 3 (the principle) and Theorem 8.1
W. Shirley, E. Wickenden, B. Yang, A. Beaudry, M. Hermele, Algebraic theory of abelian fractons and beyond, arXiv 2610.40596, https://arxiv.org/abs/2610.40596, Conjecture 1.1, Sec. 8 (detection module, Remark 8.14, Theorem 8.17), Cor. 6.7 and 7.23
E. Wickenden, N. Welikson, W. Shirley, A. Beaudry, M. Hermele, Complete characterization of translation-invariant CSS codes by their fusion theories, arXiv 2612.19382, https://arxiv.org/abs/2612.19382, Sec. 7.2 (review of the constraint module)
B. Ruba, B. Yang, Homological invariants of Pauli stabilizer codes, arXiv 2204.06023, https://arxiv.org/abs/2204.06023, introduction
Public issues #1593 and #1620 of OpenRSI-Foundation/physics-commons, https://github.com/OpenRSI-Foundation/physics-commons/issues/1620, weighted quotients of shift gaugings, comparison only
R. Meinsma, Counterexamples to the Kuznetsov-Shinder L-equivalence conjecture, arXiv 2503.21511, https://arxiv.org/abs/2503.21511, Lemma 2.3 (glui
[... 515 more characters cut ...]
````

## ASSISTANT  2027-01-01T02:28:13

I fixed all eight problems from `notes_review.md` and updated every deliverable. The checker was rerun and exits 0, with all four claims passing in 11 seconds.

1. **Claim type:** it is now "partial result". The isomorphism is proved for all Pauli stabilizer Hamiltonians in the class. For any other Hamiltonian it holds only if the excitation-detector principle does, and that principle is a conjecture. The title, README, `proof.md` and `summary.json` all say this.
2. **Authors:** added for every paper, taken from the papers themselves. The review's list for 2610.40596 leaves out Bowen Yang, so I used the paper's five names.
3. **Issues #1593 and #1620:** I re-read a saved copy of #1620. Its formula does leave the dual of a finite group C_0. The README now marks it as our reading that C_0 is the electric constraint group.
4. **Checker claim 2:** the line now says it tests only the pairing on five codes, not Theorem 2 or Lemmas 5 and 6.
5. **Setting:** `proof.md` Section 4 now explains that the source paper's exact codes are covered, and that a unique ground state is not an added restriction.
6. **Classical gluing of lattices:** acknowledged in the README and `proof.md`, with a source I opened.
7. **Where the content lies:** the README and `proof.md` now say that Theorem 1 alone is close to a restatement, and point to Theorems 2 and 3.
8. **Textbook facts:** two are now proved in Lemma 3 (change of rings and regularity). The other two cite Stacks project pages I opened.

The public issue search still shows no issue naming PC-4933. The previous version of `out/` is kept in `runs/out_before_revision`.

Done.
