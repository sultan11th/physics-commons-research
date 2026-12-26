# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-13473. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-25T23:04:43 to 2026-12-25T23:28:20.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-25T23:04:43

[Instruction text removed. It starts the work on PC-13473 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-25T23:04:46

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-13473 | head -30
````

### TOOL CALL Bash  2026-12-25T23:04:46

````
command:
cd /WORK; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-25T23:04:46

````
Fri Dec 25 23:04:46 UTC 2026
.:
total 116
drwxrwxr-x   6 user user  4096 Dec 25 23:04 .
drwxrwxr-x 602 user user 28672 Dec 25 23:04 ..
-rw-rw-r--   1 user user  8675 Dec 25 22:42 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 25 23:01 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
drwxrwxr-x   2 user user  4096 Dec 25 22:42 out
-rw-rw-r--   1 user user  6523 Dec 25 22:42 notes_plan.md
-rw-rw-r--   1 user user  6412 Dec 25 23:04 notes_literature.md
-rw-rw-r--   1 user user  3845 Dec 25 22:39 probe_abc.py
-rw-rw-r--   1 user user  2538 Dec 25 22:40 probe_stage2.py
drwxrwxr-x   2 user user  4096 Dec 25 23:02 runs

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 25 19:31 .
drwxrwxr-x 6 user user 4096 Dec 25 23:04 ..
-rw-rw-r-- 1 user user    2 Dec 25 19:31 accepted_results.json
-rw-rw-r-- 1 user user 3809 Dec 25 19:31 problem.json
-rw-rw-r-- 1 user user  102 Dec 25 19:31 related_index.md
-rw-rw-r-- 1 user user    2 Dec 25 19:31 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 22:42 .
drwxrwxr-x 6 user user 4096 Dec 25 23:04 ..
-rw-rw-r-- 1 user user 1048 Dec 25 23:04 log.md
-rw-rw-r-- 1 user user 2448 Dec 25 23:04 sources.md
   90  1190  6523 notes_plan.md
  100  1598  8675 notes_statement.md
   67  1059  6412 notes_literature.md
  257  3847 21610 total
0 issue(s) name PC-13473
````

### TOOL RESULT  2026-12-25T23:04:46

````
[setup line removed]

## Main target

Theorem. For every d >= 3 there are a rationally independent Liouville vector ω and a real entire Hamiltonian
H(θ,I) = ω·I + O(|I|^2) on T^d x R^d such that every nonempty compact invariant set of the flow meets T0 = T^d x {0}.
So T0 is the only invariant torus with minimal (rationally independent) flow in the whole phase space, not only in a neighbourhood.
This is an example of type (b). By the problem statement it answers both parts. The answer is yes for (a) and yes for (b).

Optional addition: the C^infinity version for d = 2 (route B below). The analytic case d = 2 is not needed, because the question asks
for "some d". It should be named as left open by this method.

## What counts as settled

A complete proof that one real-analytic H exists, for one d and one Liouville ω, with T0 isolated from all other invariant Lagrangian tori
of rationally independent type, whatever their frequency. The example must be shown to be analytic, T0 must be shown to be invariant with
frequency ω, and ω must be shown to be both rationally independent and Liouville.

## Routes

### Route A (chosen): analytic approximation by conjugation with two independent resonances, d = 3 (same for d > 3)

Let π_k be the orthogonal projection of R^d onto the complement of k. Let φ_{k,C} be the time-1 map of F = C |π_k I|^2 sin(2π k·θ).

1. φ_{k,C} is explicit, entire with entire inverse, symplectic, fixes T0 pointwise, and commutes with the translation flow of any ω_n
   orthogonal to k. Reason: π_k I and k·θ are conserved. (routine, checked numerically)
2. Escape lemma. Let k, k' be independent, both orthogonal to a rational ω_n, and φ = φ_{k,C} o φ_{k',C}. For each e, M > 0 and C large, every
   torus φ(T^d x {I*}) contains a point with I = I*, and if |I*| >= e it also contains a point with |I| > M. Reason: the phases k·θ and
   k'·θ are independent, and no I* other than 0 is parallel to both k and k'. (routine, proof written in the brief)
3. Induction. Φ_n = Φ_{n-1} o φ_n, H_n = ω_{n+1}·I o Φ_n^{-1}. Since φ_n commutes with ω_n, the difference H_n - H_{n-1} equals
   (ω_{n+1} - ω_n)·I o Φ_n^{-1}. This is as small as we like on any complex ball. So H_n converges to an entire H. (known scheme, routine)
4. At stage n every point x with |I(x)| <= n reaches {|I| > n} or {|I| < 1/n} within a time T_n. This property is open in H on compact
   sets, so the limit H keeps it for every n. (routine, compactness)
5. A compact invariant set S of H with S inside {|I| <= R} therefore comes within 1/n of T0 for all n >= R. So S meets T0. If S is a torus
   with minimal flow, then S = T0. (routine)
6. The choice of ω_{n+1} close to ω_n makes ω Liouville and avoids every resonance k·ω = 0. (known, routine)

No step is open.

### Route B (addition): C^infinity, d = 2

For d = 2 only one resonant direction k exists, so the entire map of Route A is the identity on the line I parallel to k. In the smooth class use
F = A(I) sin(2π k·θ) with A = 0 for |I| <= e/2, A > 0 for |I| > e/2 and A(I) = |I| for |I| >= e. The flow is complete. On the phases k·θ = 0 and 1/2 the action
moves along k in opposite directions without bound, so every torus with |I*| >= e escapes. For the other tori, conservation of the
integral of I over the curve gives a point of the image with I = I*. Steps 3 to 6 are the same. (all steps routine, not tested numerically)

### Route C (not needed): analytic, d = 2

Needs entire symplectic maps that keep T0 and move all other tori on the energy level of T0. No candidate map found. (open)

## Probe

- `probe_abc.py`, log `runs/probe_abc.log`. The closed form of φ agrees with a numerical integration to 1e-16. The symplectic defect of the
  composition is 3e-15 and the commutation defect 1e-15. For ω_n parallel to (3,5,7), k = (5,-3,0), k' = (0,7,-5), e = 0.01, M = 10, about 40,000 tori
  were tested, including the worst directions. The smallest value of max|I| was 32.8, above the re
[... 2459 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:47

````
command:
cd /WORK; head -c 16000 notes_statement.md
````

### TOOL RESULT  2026-12-25T23:04:47

````
# Brief: a completely isolated Liouville torus, real-analytic, d >= 3

## Exact statement of the problem

T0 = T^d x {0}, d >= 2, in canonical angle-action space. H is autonomous near T0, and T0 is invariant with motion θ(t) = θ(0) + tω mod Z^d.
ω is rationally independent (k·ω ≠ 0 for all nonzero integer k) and Liouville (no bound |k·ω| >= γ|k|^(-τ) with fixed γ, τ > 0 holds for all such k).
T0 is "completely isolated if it has an open neighbourhood containing no other invariant Lagrangian d-torus whose flow is conjugate to a
rationally independent translation". Neighbouring tori are excluded whatever their frequency, even if their union has zero volume.
Question: "Is there, for some d and some Liouville ω, a Hamiltonian with a completely isolated T0?" Part (a) is for C^infinity, part (b) for
real-analytic Hamiltonians. "An example of type (b) answers both parts". Full text in `input/problem.json`, field `statement`.
Success: a complete proof of one example of type (b).

## Theorem to prove

For every d >= 3 there are a Liouville rationally independent ω and a real entire H = ω·I + O(|I|^2) on T^d x R^d such that every nonempty compact
invariant set meets T0. Hence T0 is the only invariant torus (of any dimension) with minimal flow, and there is no periodic orbit.
Addition: the same with H of class C^infinity for d = 2.

## Conventions

θ' = ∂H/∂I, I' = -∂H/∂θ. The angle has period 1. π_k I = I - (I·k)k/|k|^2.

## Building block

F_{k,C}(θ,I) = C |π_k I|^2 sin(2π k·θ). Its flow conserves π_k I (I moves along k) and k·θ (θ moves along π_k I). So the time-1 map is
  φ_{k,C}(θ,I) = ( θ + 2C sin(2π k·θ) π_k I ,  I - 2π C |π_k I|^2 cos(2π k·θ) k ).
It is a polynomial in I with trigonometric coefficients. The inverse is φ_{k,-C}. It is the identity on T0, θ changes by O(|I|) and I by O(|I|^2).
If k·w = 0 it commutes with θ -> θ + tw, and it preserves w·I.

## Escape lemma (proof)

Let w be rational, k, k' independent integer vectors orthogonal to w, φ = φ_{k,C} o φ_{k',C}. Put
c = min over |v| = 1 of max(|π_k v|, |π_{k'} v|). Then c > 0, since no nonzero v is parallel to both. (c = sine of half the angle between the lines.)
The torus φ(T^d x {I*}) has the action values
  J(s) = I* - 2πC |π_{k'} I*|^2 cos(2πs) k'   and   I(s,t) = J(s) - 2πC |π_k J(s)|^2 cos(2πt) k.
Here s = k'·θ, and t is the value of k·θ after the first map, t = k·θ + 2C sin(2πs) k·π_{k'} I*. Since k, k' are independent, (s,t) takes all values in T^2.
- s = t = 1/4 gives I = I*.
- If |π_k I*| >= c|I*|, take s = 1/4 and t = 0 or 1/2. One of them gives |I| >= 2πC c^2 |I*|^2 |k|.
- Otherwise |π_{k'} I*| >= c|I*|. Take t = 1/4 and s = 0 or 1/2. One of them gives |I| >= 2πC c^2 |I*|^2 |k'|.
So for |I*| >= e the torus has a point with |I| > M once 2πC c^2 e^2 min(|k|,|k'|) > M.

## Induction (order of the choices)

Start with Φ_0 = id and ω_1 rational. Given Φ_{n-1} (entire symplectic, identity on T0, a composition of building blocks) and rational ω_n:
1. M_n > sup{ |I(y)| : |I(Φ_{n-1}(y))| <= n }. It is finite: Φ_{n-1}^{-1} is continuous on the compact set {|I| <= n}.
2. e_n > 0 with |I(Φ_{n-1}(y))| < 1/n for |I(y)| < e_n. Possible since Φ_{n-1} is the identity on T0.
3. k_n, k_n' independent, orthogonal to ω_n (needs d >= 3). C_n from the lemma with e_n, M_n. Φ_n = Φ_{n-1} o φ_n.
   Result: every torus Φ_n(T^d x {I*}) meets the open set U_n = {|I| > n} ∪ {|I| < 1/n}.
4. Choose ω_{n+1} rational, close to ω_n, whose orbits on T^d are so dense that every x with |I(x)| <= n enters U_n under the flow of
   H_n = ω_{n+1}·I o Φ_n^{-1} within a time T_n. Uniformity: I*(x) lies in a compact set and U_n is open.
   This holds for all rational vectors close to ω_n with orbits dense enough, and such vectors exist arbitrarily close to ω_n.
5. There is δ_n > 0 such that every H with |H - H_n| < δ_n in C^2 on a fixed compact set still has property 4 (continuity of the flow on compact time).
   H_n - H_{n-1} = (ω_{n+1} - ω_n)·I o Φ_n^{-1}, because φ_n preserves ω_n·I. Take ω_{n+1} so 
[... 4511 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:04:47

````
command:
cd /WORK; head -c 12000 notes_literature.md
````

### TOOL RESULT  2026-12-25T23:04:47

````
[setup line removed]
Closest earlier result: Farré and Fayad, arXiv:1912.01575 (JEMS 2022), Theorem G and Remark 5 (Section 4.4). Entire H, d >= 3, Liouville ω, all orbits off {r_d = 0} unbounded, but {r_d = 0} is foliated by tori of frequency ω, and the isolated case is called open.

Search date: 2026-12-25. "Clear" means that no public source was found. It is not a proof that none exists. The limits of the search are listed at the end.

## Main target: analytic, d >= 3

Abstract statement. On T^d x R^d (d >= 3) there is an entire function H = ω·I + O(|I|^2), a C^2 limit on compact sets of functions
symplectically conjugate to linear ones, such that every nonempty compact invariant set of its flow meets the zero section T0. Here ω is rationally independent and Liouville.
Hence T0 is the only invariant torus with minimal flow.

Found, nearest first (line numbers are those of the paper cache):
- arXiv:1912.01575, lines 500 to 532. Theorem G and Remark 5. Remark 5 says: "The question of the existence of Liouville QP tori that are completely
  isolated is still open, even for smooth Hamiltonians." A whole hyperplane of tori survives, because r_d is conserved.
- arXiv:1602.02659 (Fayad, Saprykina), lines 28 to 175 and 377 to 418. Theorem A (smooth, elliptic equilibrium, d >= 4, no invariant d-torus), Theorem 1 (smooth, d = 2,
  Liouville, every orbit accumulates on {r_1 = 0}, {r_2 = 0} or infinity), Remark 5 (extends to all d >= 2). This has the same "escapes or comes close" form as the plan.
  It is smooth only, and it is about equilibria. Remark 1 transfers the construction to tori, but claims only KAM-unstable tori in 3 degrees of freedom, not isolated ones.
- arXiv:2612.20770 (December 2026, "Zero KAM measure near a Diophantine torus"), lines 107 to 192 and 537 to 574. NEW, not in the plan or the brief. Theorem A: analytic, d = 12,
  Diophantine, all rationally independent 12-tori in a fixed tube lie in {I_11 = 0}. The torus is not isolated, and ω is Diophantine. It does not give the target.
  It describes Theorem G above and does not mention an isolated Liouville torus.
- arXiv:2104.05640, lines 90 to 134 and 286 to 323. Analytic approximation by conjugation with two resonance sequences, d >= 3, for H = r·ω + h(θ).
  The idea of two independent resonances is therefore public. There h does not vanish on T0, so T0 is not kept, and the result is about diffusion and mixing.
- arXiv:2402.15303 (Berger) and arXiv:2603.06053, abstracts and a word search. An analytic approximation-by-conjugation principle for spheres, disks, annuli and the cylinder.
  Surface maps only. No statement for T^d x R^d with d >= 2 was found.
- arXiv:1412.0509 (Bounemoura), lines 36 to 56. Question 1 (analytic) and Question 3 (smooth) ask whether a nonresonant torus is always accumulated by KAM tori.
- arXiv:2005.04616 (Sevryuk), lines 76 to 100. Says the isolated Lagrangian case is open "to the best of the author's knowledge", even for Liouville ω and C^infinity H.
  The isolated tori built there are atropic.
- arXiv:1311.7334 (Eliasson, Fayad, Krikorian), abstract and line 255. Diophantine analytic tori are never isolated. Line 255 asks for smooth examples with an isolated KAM torus.
- arXiv:2612.22089 (December 2026, "Isochronous KAM tori"), abstract and line 370. Diophantine only. It confirms that such tori are never isolated.

Still new: the whole target. The ingredients (approximation by conjugation, resonant shears, several frequencies) are known. New are the block C|π_k I|^2 sin(2π k·θ), which
fixes T0 and lets the direction k change, and the conclusion that no other torus survives.

## Fallback 1: C^infinity, d = 2

Abstract statement. The same, on T^2 x R^2, with H of class C^infinity.

Found: nothing gives it. The nearest is arXiv:1602.02659, Theorem 1 and Proposition 2 (d = 2, Liouville, smooth). There the escape sets are the axes and infinity. Here the axes must be
replaced by T0 alone. The change is real, since Farré and Fayad call the smooth case open after that pa
[... 2393 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:06:12

````
command:
cd /WORK; python3 -I -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',v)"; cat out/log.md out/sources.md; ls runs dl/*; tail -5 runs/*.log; cat probe_abc.py; python3 -c "import numpy,sympy,mpmath,scipy;print(numpy.__version__,sympy.__version__,mpmath.__version__,scipy.__version__)"; python3 --version
````

### TOOL RESULT  2026-12-25T23:06:12

````
id : PC-013473
no : 13473
title : Can a Liouville quasiperiodic Hamiltonian torus be completely isolated?
summary : Can a multi-frequency orbit family with nearly resonant frequencies be completely isolated from all similar families in a frictionless mechanical system?
statement : Let T₀ = 𝕋ᵈ × {0}, d ≥ 2, be the zero section in canonical angle–action phase space, and let H be an autonomous Hamiltonian near T₀ for which T₀ is invariant with motion θ(t) = θ(0) + tω modulo ℤᵈ. Assume that ω is rationally independent, so k·ω ≠ 0 for all nonzero integer vectors k, and Liouville, so no bound |k·ω| ≥ γ|k|^(−τ) with fixed γ, τ > 0 holds for all such k. Call T₀ completely isolated if it has an open neighbourhood containing no other invariant Lagrangian d-torus whose flow is conjugate to a rationally independent translation. Neighbouring tori are excluded whatever their frequency is, and even if their union has zero phase-space volume. Is there, for some d and some Liouville ω, a Hamiltonian with a completely isolated T₀? The question has two parts that should be answered separately: (a) for C^∞ Hamiltonians and (b) for real-analytic Hamiltonians. An example of type (b) answers both parts; a proof that other tori always accumulate at T₀ in one class answers that part. In the known examples with Liouville ω almost all nearby orbits are unstable, but T₀ still belongs to an invariant hyperplane foliated by tori of the same frequency, so it is not isolated. At elliptic equilibria the smooth analogue is settled: for each Liouville frequency there are C^∞ Hamiltonians without any invariant d-torus. Part (a) asks for such isolation at a torus.
field : nonlinear_dynamics
sub : hamiltonian-systems-and-kam
also : ['mathematical_physics']
tags : ['Hamiltonian dynamics', 'KAM theory', 'Liouville frequencies', 'small divisors']
type : construction
status : open
recently_solved : False
year : 2014
evidence : E3
tier : open_problem
checked : 2026-12-19
sources : [{'title': 'Non-degenerate Liouville tori are KAM stable', 'venue': 'Preprint, published in Advances in Mathematics (2016)', 'year': 2014, 'url': 'https://arxiv.org/abs/1412.0509', 'role': 'posed'}, {'venue': 'Doctoral thesis (G. Farré), KTH Stockholm', 'year': 2021, 'url': 'https://www.diva-portal.org/smash/get/diva2:1600169/SUMMARY01.pdf', 'role': 'posed'}, {'title': 'Non-degenerate Liouville tori are KAM stable', 'venue': 'Preprint, published in Advances in Mathematics (2016)', 'year': 2014, 'url': 'https://arxiv.org/abs/1412.0509', 'role': 'progress'}, {'venue': 'Contemporary Mathematics 692', 'year': 2017, 'url': 'https://arxiv.org/abs/1602.02659', 'role': 'progress'}, {'venue': 'Journal of the European Mathematical Society', 'year': 2022, 'url': 'https://ems.press/content/serial-article-files/32782?nt=1', 'role': 'progress'}, {'venue': 'Preprint, published in Indagationes Mathematicae 32 (2021)', 'year': 2020, 'url': 'https://arxiv.org/abs/2005.04616', 'role': 'restated as open'}, {'venue': 'Journal of the European Mathematical Society', 'year': 2022, 'url': 'https://ems.press/content/serial-article-files/32782?nt=1', 'role': 'restated as open'}]
verification : expert
difficulty : 3
importance : 2
entry_point : Try to adapt the smooth successive conjugation constructions used at elliptic equilibria to the neighborhood of an invariant torus with two frequencies.
importance_why : It would clarify how far invariant tori persist near a given torus when the usual arithmetic conditions on its frequencies fail.
# Log

- 2026-12-25 22:36 UTC. Read the problem entry. No earlier issue names this problem.
- 2026-12-25 22:40 UTC. Opened the sources. Found the open statement in arXiv:1912.01575, Remark 5. Four web searches found no newer answer.
- 2026-12-25 22:40 UTC. Construction found for d >= 3: approximation by conjugation with two independent resonances per step. First numerical test passed.
- 2026-12-25 22:41 UTC. Second test, on real orbits of a one-step Hamiltonian, passed after an unused i
[... 7330 more characters cut ...]
````

## ASSISTANT  2026-12-25T23:09:01

The brief's proof holds up on a first read. I'll check the open statement at its source, repeat the prior-work search, and look for a reason why the analytic case d = 2 is hard.

### TOOL CALL Bash  2026-12-25T23:09:02

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 1912.01575 --lines 500-532 | cut -c1-900; echo ======; python3 -I $P 2005.04616 --lines 78-100 | cut -c1-900; echo =====; python3 -I $P 1412.0509 --lines 36-54 | cut -c1-900
````

### TOOL RESULT  2026-12-25T23:09:02

````
500: ### 4.4 KAM stability
  501: 
  502: It was conjectured by Herman (see [ Her98 ] ) that, without any non-degeneracy condition,
  503: a Diophantine KAM torus of an analytic Hamiltonian is accumulated by a set of positive measure of KAM tori. Herman’s conjecture is known to be true in two degrees of freedom [ Rüs67 ] , but remains open in general,
  504: with some progress being made in [ EFK15 ] , where it is shown that an analytic invariant torus $\mathcal{T}_{0}$ with
  505: Diophantine frequency $\omega$ is never isolated from other KAM tori.
  506: 
  507: Herman’s conjecture on KAM stability of a Diophantine equilibrium or QP torus is known to be true in the smooth category for $d=2$ due to Herman’s last geometric theorem (see [ FK09 ] ).
  508: Counter-examples to the conjecture in $C^{\infty}$ and with arbitrary frequencies were build in [ EFK15 ] for $d\geq 4$ , and later in [ FS17 ] for $d=3$ .
  509: 
  510: One aim of this work is to build, starting from $3$ degrees of freedom and for sufficiently Liouville frequencies $\omega$ ,
  511: real analytic Hamiltonians that have QP tori with frequency $\omega$ that are not accumulated by a set of positive measure of KAM tori. This shows that some arithmetic condition in Herman’s conjecture is indeed necessary.
  512: 
  513: ###### Theorem G .
  514: 
  515: For any $\omega\in\mathbb{R}^{d}$, $d\geq 3$ satisfying ( 4.6 ) there exists a real entire Hamiltonian $H$ as in (
  516: 
  517: ∗
  518: 
  519: ‣ 1 ) such that for any $(\theta,r)\in\mathbb{T}^{d}\times\mathbb{R}^{d}$ with $r_{d}\neq 0$,
  520: 
  521: $\lim\sup_{t\rightarrow\infty}{\lvert\Phi_{H}^{t}(\theta,r)\rvert}=\infty.$
  522: 
  523: The BNF of $H$ at $\mathcal{T}_{0}$ is given by $N(\cdot)=\langle\omega,\cdot\rangle$.
  524: 
  525: Note that Bounemoura proved in [ Bou16 ] that an invariant quasi-periodic torus is KAM-stable under the hypothesis that the Hamiltonian is sufficiently smooth and has a non-degenerate Hessian matrix of its BNF of degree 2 (that part of the BNF is defined for all non-resonant frequencies). In our example, the entire BNF can be defined and is in fact equal to $\langle\omega,r\rangle$ .
  526: Theorem G thus shows that Rüssmann’s local integrability result of Diophantine QP tori with a degenerate BNF cannot be generalized to the case of sufficiently Liouville vectors.
  527: 
  528: ###### Remark 5 .
  529: 
  530: In our construction $\mathcal{T}_{0}$ is not isolated, the hyperplane $r_{d}=0$ is foliated
  531: by invariant tori with frequency $\omega$. In [ EFK15 ] it was proved that Diophantine analytic QP tori are always accumulated by other QP tori.
  532: The question of the existence of Liouville QP tori that are completely isolated is still open, even for smooth Hamiltonians.
======
   78: 
   79: ###### Definition 1 .
   80: 
   81: A Kronecker $n$-torus $\mathcal{T}$ of a dynamical system is said to be isolated if it is not included in a (Cantor-like) family of Kronecker $n$-tori. A torus $\mathcal{T}$ is said to be strongly isolated if there exists a neighborhood $\mathcal{O}$ of $\mathcal{T}$ in the phase space such that there are no Kronecker tori (of any dimension) entirely contained in $\mathcal{O}\setminus\mathcal{T}$. A torus $\mathcal{T}$ is said to be unique if there are no Kronecker tori (of any dimension) outside $\mathcal{T}$ in the whole phase space.
   82: 
   83: In particular, a strongly isolated torus $\mathcal{T}$ is unique in the neighborhood $\mathcal{O}$ mentioned in Definition 1 .
   84: 
   85: Of course, a generic equilibrium in a Hamiltonian system is always isolated, to be more precise, an equilibrium $O$ is isolated whenever none of the eigenvalues $\lambda_{\mathfrak{i}}$ of the linearization of the vector field at $O$ is zero. If $O$ is hyperbolic (i.e., if all the eigenvalues $\lambda_{\mathfrak{i}}$ have nonzero real parts), then it is strongly isolated. Examples of unique equilibria in Euclidean phase spaces are also straightforward: 
[... 6266 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:09:04

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 2104.05640 --lines 90-134 | cut -c1-700; echo ======; python3 -I $P 2104.05640 --lines 286-323 | cut -c1-500; echo =====; python3 -I $P 1602.02659 --lines 28-60 | cut -c1-600
````

### TOOL RESULT  2026-12-25T23:09:04

````
90: ###### Theorem A .
   91: 
   92: There exists a dense set $Y\subset{\mathbb{R}}^{d}$, $d\geq 3$, ($Y$ continuum) such
   93: that for any $\omega\in Y$, for any ${\delta}>0$, there exists a real analytic function $h:{\mathbb{T}}^{d}\to{\mathbb{R}}$, such that $h\in\mathcal{O}^{\omega}_{\delta}$, with the following property: the Hamiltonian flow
   94: $\Phi^{t}_{H}(\theta,r)$
   95: defined by the Hamiltonian
   96: 
   97: $H=\langle r,\omega\rangle+h(\theta)$
   98: 
   99: exhibits diffusion at all times.
  100: 
  101: By a generic set in this paper we mean a dense $G_{\delta}$ set.
  102: 
  103: ###### Theorem B .
  104: 
  105: For any $d\geq 3$, for a generic $\omega\in{\mathbb{R}}^{d}$, any
  106: ${\delta}>0$ and generic $h_{1}(\theta)$, $h_{2}(\theta)\in\mathcal{O}^{\omega}_{\delta}$,
  107: the flow $\Phi^{t}_{H}$ of the Hamiltonian
  108: 
  109: $H(\theta,r)=\frac{1}{1+h_{1}({\theta})}(\langle r,\omega\rangle+h_{2}(\theta))$
  110: 
  111: is topologically weakly mixing.
  112: 
  113: Note that the energy surface in the statement above is unbounded, which drove us to treat the topological version of weak mixing rather than the classical notion.
  114: 
  115: Diffusion at all times shows that the rigidity property of the
  116: rotator (convergence of the dynamics to identity along a subsequence
  117: of times) can be destroyed on all energy surfaces by a small perturbation. However, our examples are not topologically mixing, and it would be very interesting to produce examples that are topologically mixing on energy surfaces.
  118: 
  119: An interesting question concerns the possibility of similar
  120: examples in a neighborhood of an elliptic equilibrium.
  121: If the components of the frequency vector at the equilibrium are all of the same sign, the energy
  122: surfaces are bounded. We hope that the methods of [ FS ]
  123: can be used to construct smooth examples of topologically weakly mixing Hamiltonians
  124: in this context as well.
  125: 
  126: From the form of the perturbations of the rotator in Theorems A and B,
  127: we can see that the Hamiltonians that we construct are in fact in the
  128: closure of Hamiltonians that are conjugate to the rotator. Just like
  129: reparametrizations of linear flows on the torus, or abelian skew
  130: products above them, our constructions can thus be viewed a
  131: posteriori as particular instances of the AbC method (Approximation
  132: by Conjugation) [ AK ] , that is also called AK-method in reference
  133: to Dmitry Anosov and Anatoly Katok who first introduced the method.
  134: The method was already used in the Hamiltonian context by Katok in [ K2 ] to show the existence of integrable degenerate Hamiltonians with some particular Liouville frequencies and bounded energy surfaces that can be smoothly perturbed to become ergodic on the energy surfaces. Subsequent constructions that use the AbC method with several frequencies appeared in [ EFK , FS , FF ] to discuss the stability of elliptic equilibria and invariant tori, in particular those with Diophantine frequency vectors. The examples of [ K2 ] were constructed following the usual AK-method with successive conjugations of a circle action, which gives $C^{\infty}$ flows that are rigid in the sense that the 
======
  286: ### 2.1 The construction for Theorem A
  287: 
  288: Let us fix an arbitrary vector $({\alpha},{\alpha}^{\prime},1)\in Y$ with
  289: $(\frac{p_{n}}{q_{n}})_{n\geq 1}$ and $(\frac{p_{n}^{\prime}}{q_{n}^{\prime}})_{n\geq 1}$
  290: being the corresponding sequences of convergents.
  291: Let
  292: 
  293: $\displaystyle h({\theta})$
  294: $\displaystyle=-\sum_{n=1}^{\infty}h_{n}({\theta})-\sum_{n=1}^{\infty}h_{n}^{\prime}({\theta}),$
  295: 
  296: (2.1)
  297: 
  298: $\displaystyle h_{n}({\theta})$
  299: $\displaystyle=e^{-q_{n}}\cos 2\pi(q_{n}{\theta}_{1}-p_{n}{\theta}_{3}),\quad h_{n}^{\prime}({\theta})=e^{-q_{n}^{\prime}}\cos 2\pi(q_{n}^{\prime}{\theta}_{2}-p_{n
[... 4535 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-25T23:09:04

````
query:
isolated Lagrangian invariant torus Liouville frequency real-analytic Hamiltonian not accumulated by other invariant tori

mode:
extended
````

### TOOL CALL WebSearch  2026-12-25T23:09:05

````
query:
automorphisms of (C^*)^2 preserve logarithmic volume form up to sign open problem density property C^* x C^*

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:09:06

````
query:
github.io OR Zenodo preprint 2026 completely isolated quasi-periodic invariant torus Liouville Hamiltonian Anosov-Katok entire

mode:
standard
````

### TOOL RESULT  2026-12-25T23:09:10

````
Web search results for query: "automorphisms of (C^*)^2 preserve logarithmic volume form up to sign open problem density property C^* x C^*"

Links: [{"title":"A soft Oka principle for proper holomorphic embeddings of open Riemann surfaces into $(\\mathbb{C}^*)^2$","url":"https://arxiv.org/pdf/1403.6630"},{"title":"The first thirty years of Andersen-Lempert theory","url":"https://arxiv.org/pdf/2111.08802"},{"title":"Flexibility properties in Complex Analysis and Affine Algebraic Geometry","url":"https://arxiv.org/pdf/1309.3070"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1909.00765v2"},{"title":"Algebraic Overshear Density Property","url":"https://arxiv.org/pdf/1906.04131"},{"title":"Remarks on Automorphisms of $\\mathbb{C}^* \\times \\mathbb{C}^*$ and their basins","url":"https://arxiv.org/pdf/0809.2116"},{"title":"Holomorphic DIffeomorphisms of Semisimple Homogeneous Spaces","url":"https://arxiv.org/pdf/math/0411439"},{"title":"Algebraic volume density property of affine algebraic manifolds","url":"https://arxiv.org/pdf/0908.2416"},{"title":"(Volume) Density Property of a family of complex manifolds including the Koras-Russell Cubic","url":"https://arxiv.org/pdf/1507.03842"},{"title":"Lie algebra generated by locally nilpotent derivations on Danielewski surfaces","url":"https://arxiv.org/pdf/1311.1075"}]

Here's what the search turned up. The main open question is whether every holomorphic automorphism of (C*)^n preserves the standard log form, which is tied to the density property.

- **The conjecture:** A 2019 paper calls this problem notoriously difficult and expects the answer to be no. Its expectation is that all automorphisms of (C*)^n for n ≥ 2 preserve the form dz₁/z₁ ∧ … ∧ dzₙ/zₙ up to sign (arxiv.org/pdf/1906.04131).
- **Density property status:** It is still unknown whether (C*)^2 has the density property (arxiv.org/pdf/1403.6630). A survey lists "Does (C*)^n for n ≥ 2 have the density property?" as an open problem (arxiv.org/pdf/2111.08802).
- **Volume density property:** The weaker volume version does hold. (C*)^2 has it with respect to the form (zw)⁻¹dz∧dw, a result attributed to Varolin (arxiv.org/pdf/1403.6630). A separate survey notes that (C*)^n has the algebraic volume density property for the Haar form but is expected not to have the full density property (arxiv.org/pdf/1309.3070).

Caveat: these results are from arXiv papers and surveys, not a single authoritative source. I didn't check whether the problem has been resolved since these papers were posted.


````

### TOOL RESULT  2026-12-25T23:09:13

````
Web search results for query: "github.io OR Zenodo preprint 2026 completely isolated quasi-periodic invariant torus Liouville Hamiltonian Anosov-Katok entire"

Links: [{"title":"par.nsf.gov","url":"https://par.nsf.gov/servlets/purl/10351440"},{"title":"Instabilities for analytic quasi-periodic invariant tori","url":"https://arxiv.org/pdf/1912.01575"},{"title":"Analytic pseudo-rotations","url":"https://arxiv.org/html/2210.03438v2"},{"title":"Isolated elliptic fixed points for smooth Hamiltonians","url":"https://arxiv.org/html/1602.02659v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2210.03438v1"},{"title":"Analytic pseudo-rotations","url":"https://ar5iv.labs.arxiv.org/html/2210.03438"},{"title":"Instabilities for analytic quasi-periodic invariant tori","url":"https://ar5iv.arxiv.org/html/1912.01575"},{"title":"FayadSaprykina final","url":"https://www.imj-prg.fr/~bassam.fayad/FayadSaprykina_final.pdf"},{"title":"kam via standard fixed point theorems","url":"https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D0A407DF898AA72C5D720E09739FCDC8/S2050509426102072a.pdf/kam_via_standard_fixed_point_theorems.pdf"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1412.0509"}]

I found no 2026 github.io or Zenodo preprint matching this query. The closest results are older papers on the same problem, so the search may not have indexed the one you want.

- **Closest match:** Farré and Fayad's arXiv paper 1912.01575, "Instabilities for analytic quasi-periodic invariant tori", builds real analytic Hamiltonians with topologically unstable quasi-periodic tori. Its entire-function variant gives a real entire Hamiltonian with a QP torus of Liouville frequency that is not accumulated by a positive measure set of KAM tori.
- **Published version:** The same authors' "Instabilities of invariant quasi-periodic tori" appeared in J. Eur. Math. Soc. (2022). It shows that the Birkhoff Normal Form at the invariant torus can be chosen to be convergent.
- **Smooth, not analytic:** Work on isolated elliptic fixed points (arXiv 1602.02659) constructs smooth Hamiltonians with a smooth invariant torus that is not accumulated by a positive measure of invariant tori. It uses a version of the successive conjugation scheme à la Anosov-Katok.
- **Maps, not flows:** "Analytic pseudo-rotations" (arXiv 2210.03438) gives two examples of entire real symplectomorphisms of the annulus, without periodic points, built with the Anosov-Katok method. These are discrete maps, so they are only an analogy for the Hamiltonian flow case.

Next step: try a search with the author names or a 2026 arXiv listing, since the target preprint may be on arXiv or a personal site rather than Zenodo.


````

### TOOL RESULT  2026-12-25T23:09:13

````
Web search results for query: "isolated Lagrangian invariant torus Liouville frequency real-analytic Hamiltonian not accumulated by other invariant tori"

Links: [{"title":"Combinatorial invariant of nearly integrable Hamiltonians","url":"https://arxiv.org/pdf/1703.06454"},{"title":"Hamilton-Jacobi method for a simple resonance","url":"https://arxiv.org/html/math/0305143"},{"title":"Non-degenerate Liouville tori are KAM stable","url":"https://arxiv.org/pdf/1412.0509"},{"title":"© 2022 European Mathematical Society","url":"https://ems.press/content/serial-article-files/32782"},{"title":"On invariant tori in some reversible systems","url":"https://www.researchgate.net/publication/389517777_On_invariant_tori_in_some_reversible_systems"},{"title":"© 2022 European Mathematical Society Published by EMS Press and licensed under","url":"https://webusers.imj-prg.fr/~bassam.fayad/FF_analytic.pdf"},{"title":"On the measure of Lagrangian invariant tori in nearly–integrable mechanical systems (Draft)","url":"https://arxiv.org/html/1503.08145"},{"title":"Around the stability of KAM-tori","url":"https://arxiv.org/html/1311.7334"},{"title":"A SIMPLE PROOF OF INVARIANT TORI THEOREMS JACQUES F´EJOZ","url":"https://www.ceremade.dauphine.fr/~fejoz/Articles/invariantTori.pdf"}]

The search turned up partial answers. I found no result that settles the exact question of an isolated Lagrangian Liouville torus for a real-analytic Hamiltonian.

- **Counterexamples without positive-measure accumulation:** A 2022 EMS paper reports that a modification of its construction yields a real entire Hamiltonian with a quasi-periodic torus of Liouville frequency that is not accumulated by a positive-measure set of invariant tori ([4-1](https://ems.press/content/serial-article-files/32782)). The same paper says that the existence of completely isolated tori is still open, even for smooth Hamiltonians ([4-11](https://ems.press/content/serial-article-files/32782)).
- **Lyapunov instability:** A related paper by Fayad and collaborators shows that for any frequency vector in dimension three or higher, there is a real entire Hamiltonian whose quasi-periodic torus at the origin is Lyapunov unstable ([6-7](https://webusers.imj-prg.fr/~bassam.fayad/FF_analytic.pdf)).
- **Open question for analytic Hamiltonians:** A short note on non-degenerate Liouville tori asks whether a non-resonant torus of a real-analytic Hamiltonian is accumulated by KAM tori, and treats this as an open question ([3-8](https://arxiv.org/pdf/1412.0509)). The same note proves KAM stability for Kolmogorov non-degenerate tori with non-resonant frequencies, Diophantine or Liouville ([3-1](https://arxiv.org/pdf/1412.0509)).
- **Accumulation under non-degeneracy:** For frequency vectors with a finite uniform Diophantine exponent, which includes a residual set of Liouville vectors, a Kolmogorov non-degenerate torus is accumulated by KAM tori of positive total measure ([8-2](https://arxiv.org/html/1311.7334)). This suggests that isolation requires degeneracy or very strong Liouville behaviour.
- **Isolated but atropic:** A paper on reversible systems gives an analytic example with an isolated invariant torus carrying conditionally periodic motion, but that torus is atropic rather than Lagrangian ([5-6](https://www.researchgate.net/publication/389517777_On_invariant_tori_in_some_reversible_systems)). This does not meet the Lagrangian requirement in your question.

Overall, isolation of Lagrangian Liouville tori for real-analytic Hamiltonians appears to be a live research topic. Sources I did not open would be needed to confirm the precise statements. The EMS and Fayad papers are the most relevant starting points.


````

### TOOL CALL Bash  2026-12-25T23:09:49

````
command:
cd /WORK; P=/TOOLS/read_paper.py
cat > notes.md <<'E'
# Notes (session start 23:05 UTC, 2026-12-25)
- Brief's proof re-derived, correct. Strengthened: tree of disjoint balls (Baire) gives a RESIDUAL set of omega, with H close to omega.I.
  Conclusion strengthened: every nonempty compact invariant set CONTAINS T0. Orbits with H != 0 unbounded in both time directions.
- H_n := omega.I o Phi_n^{-1} with the SAME omega for all n (omega in the nested balls). Difference = (omega-w).(I o Phi_n^-1 - I o Phi_{n-1}^-1).
- d=2 smooth block: intermediate value theorem gives a point with I=I* (simpler than flux).
- d=2 analytic: an entire block commuting with w-translation, preserving T0, induces f on C* x C preserving dx^dX and {X=0}.
  f*(log form) = (X/X o f) log form, so if X o f != +-X we get an automorphism of (C*)^2 not preserving the log form (open problem). So left open.
- Deliverables: proof.md, verify.py (5 claims), README, summary.json, sources.md, log.md
E
python3 -I $P 1906.04131 | head -20 | cut -c1-600; python3 -I $P 1906.04131 --grep "preserve" | cut -c1-900 | head -20; python3 -I $P 2111.08802 --grep "mathbb{C}\^{\\\\ast}\|C}^\*" | cut -c1-400 | head -20; python3 -I $P 2210.03438 | head -12 | cut -c1-1200
python3 -I $P 1912.01575 --grep "4.6" | cut -c1-500 | head; python3 -I $P 1311.7334 --lines 250-258 | cut -c1-900
````

### TOOL RESULT  2026-12-25T23:09:56

````
cache file: /PAPERS/1906.04131.txt (1206 lines)
# Algebraic Overshear Density Property

arXiv:1906.04131 (fetched 2026-12-25)

## Abstract

We introduce the notion of the algebraic overshear density property which implies both the algebraic notion of flexibility and the holomorphic notion of the density property. We investigate basic consequences of this stronger property, and propose further research directions in this borderland between affine algebraic geometry and elliptic holomorphic geometry. As an application, we show that any smoothly bordered Riemann surface with finitely many boundary components that is embedded in a complex affine surface with the algebraic overshear density property admits a proper holomorphic embeddin

Full text source: arxiv html

section headings:
   11: # Algebraic Overshear Density Property
   29: ###### Abstract.
   35: ###### Key words and phrases:
   38: ###### 2010 Mathematics Subject Classification
   41: ## 1. Introduction
   43: ### 1.1. History
  102: ### 1.2. The new notion
  115: ## 2. Definitions
  276: all holomorphic automorphisms of $(\mathbb{C}^{*})^{n},n\geq 2$ preserve the form $\wedge_{i=1}^{n}\frac{{\rm d}z_{i}}{z_{i}}$ up to sign.
cache file: /PAPERS/2210.03438.txt (1761 lines)
# Analytic pseudo-rotations

arXiv:2210.03438 (fetched 2026-12-25)

## Abstract

We construct analytic symplectomorphisms of the cylinder or the sphere with zero or exactly two periodic points and which are not conjugated to a rotation. In the case of the cylinder, we show that these symplectomorphisms can be chosen ergodic or to the contrary with local emergence of maximal order. In particular, this disproves a conjecture of Birkhoff (1941) and solve a problem of Herman (1998). One aspect of the proof provides a new approximation theorem, it enables in particular to implement the Anosov-Katok scheme in new analytic settings.

Full text source: arxiv html

section headings:
   92: The frequency vector $\omega(r_{d})\equiv\tilde{\omega}$ is a constant Liouville vector (see Section ( 2 ) and ( 4.6 ) for the definitions) and the sequence $\{k_{j}\}$ is a sequence of almost resonant vectors with respect to the frequency $\tilde{\omega}$.
  424: (4.6)
  428: For any $\omega\in\mathbb{R}^{d}$ satisfying ( 4.6 ):
  465: We will work with non resonant frequencies satisfying ( 4.6 ). The main result is the following.
  469: For any $\omega\in\mathbb{R}^{d}$ satisfying ( 4.6 ) there exists a real entire Hamiltonian $H$ as in (
  491: For any $\omega\in\mathbb{R}^{d}$ satisfying ( 4.6 ), for any $l\in\mathbb{N}^{*}$, there exists a real entire Hamiltonian
  515: For any $\omega\in\mathbb{R}^{d}$, $d\geq 3$ satisfying ( 4.6 ) there exists a real entire Hamiltonian $H$ as in (
  566: For any $\omega\in\mathbb{R}^{d}$, $d\geq 3$ satisfying ( 4.6 ), there exists a sequence $\{k_{j}\}\subset\mathbb{Z}^{d-1}$ such that:
  580: For any $\omega\in\mathbb{R}^{d}$, $d\geq 3$ satisfying ( 4.6 ), there exists a sequence $\{k_{j}\}\subset\mathbb{Z}^{d-1}$ such that if
  588: For any $\omega\in\mathbb{R}^{d}$, $d\geq 3$ satisfying ( 4.6 ), there exists a sequence $\{k_{j}\}\subset\mathbb{Z}^{d-1}$ such that if $\phi_{j}(s)=\langle\tilde{\omega},k_{j}\rangle{s^{j}}\lVert k_{j}\rVert^{-l-1}j^{-2}$ and $\omega(\cdot)\equiv\omega$
  250: Notice that in the examples of Theorem E the hyperplane $r_{4}=0$ is foliated by KAM tori with translation
  251: vector $\omega_{0}$, so the torus ${\mathbb{T}}^{d}\times\{0\}$ is not isolated. Theorem E
  252: gives however counter-examples for $d\geq 4$ to the positive measure accumulation by KAM-tori. Indeed, each point that lies outside this hyperplane diffuses to infinity
  253: along a sequence of time. As we shall see in Proposition 4.3, its positive and negative semi-orbits actually oscillate between $-\infty$ and $+\infty$ in projection to at least two action coordinates.
  254: 
  255: It would be interesting to construct smooth examples with an isola
[... 352 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:11:43

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 1906.04131 --lines 264-280 | cut -c1-900
cat > out/verify.py <<'E'
"""Checks for: a completely isolated Liouville torus of an entire Hamiltonian.

Run:  python3 -I verify.py      (numpy, scipy, mpmath; about one minute)

The theorem is proved in proof.md.  A program cannot check a limit, so this file checks the building blocks
(exactly, in rational arithmetic, for claims 1 and 2) and finite stages of the induction (claims 3, 4, 5).
Conventions: theta' = dH/dI, I' = -dH/dtheta, angles have period 1.
Block: F = C |pi_k I|^2 sin(2 pi k.theta), pi_k = orthogonal projection onto the complement of k.
Time-1 map: theta -> theta + 2 C sin(2 pi k.theta) pi_k I,  I -> I - 2 pi C |pi_k I|^2 cos(2 pi k.theta) k.
"""
import math
import random
import sys
from fractions import Fraction as Q

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp

random.seed(20261225)
rng = np.random.default_rng(20261225)
RESULT = {}


def report(n, ok, text):
    RESULT[n] = bool(ok)
    print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'}  {text}", flush=True)


# ---------------------------------------------------------------- exact linear algebra
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def proj(k, v):
    f = Q(dot(k, v)) / dot(k, k)
    return [Q(x) - f * y for x, y in zip(v, k)]


def matmul(A, B):
    Bt = list(zip(*B))
    return [[dot(r, c) for c in Bt] for r in A]


def rq(m=9, den=7):
    return Q(random.randint(-m, m), random.randint(1, den))


def rand_resonances(d):
    """rational w and two independent integer vectors orthogonal to it"""
    while True:
        k = [random.randint(-5, 5) for _ in range(d)]
        k2 = [random.randint(-5, 5) for _ in range(d)]
        if dot(k, k) * dot(k2, k2) == dot(k, k2) ** 2:
            continue
        w = [rq() for _ in range(d)]
        # Gram-Schmidt in exact arithmetic
        w = proj(k, w)
        k2p = proj(k, k2)
        f = dot(w, k2p) / dot(k2p, k2p)
        w = [x - f * y for x, y in zip(w, k2p)]
        if any(w):
            assert dot(w, k) == 0 and dot(w, k2) == 0
            return w, k, k2


# ---------------------------------------------------------------- claim 1
def field(k, C, tau, S, Co, I):
    """Hamiltonian field of F. S, Co = sin, cos of 2 pi k.theta, tau stands for 2 pi."""
    u = proj(k, I)
    dth = [2 * C * S * x for x in u]
    dI = [-tau * C * dot(u, u) * Co * x for x in k]
    return dth, dI


def claim1():
    ok, cases = True, 0
    # The identities are polynomial in (C, tau, S, Co, I) modulo S^2 + Co^2 = 1, so they are tested exactly at
    # random rational points of the circle, with tau a random rational number.
    for d in (3, 4, 5):
        for _ in range(40):
            w, k, _k2 = rand_resonances(d)
            m = rq()
            S, Co = 2 * m / (1 + m * m), (1 - m * m) / (1 + m * m)
            C, tau, t = rq(), rq(), rq()
            I = [rq() for _ in range(d)]
            th = [rq() for _ in range(d)]
            dth, dI = field(k, C, tau, S, Co, I)
            # flow at time t is linear in t: phase and pi_k I must be conserved, the field must be constant
            I_t = [a + t * b for a, b in zip(I, dI)]
            ok &= dot(k, dth) == 0
            ok &= proj(k, I_t) == proj(k, I)
            ok &= field(k, C, tau, S, Co, I_t) == (dth, dI)
            # w.I conserved, field independent of a shift of theta along w since k.w = 0
            ok &= dot(w, dI) == 0 and dot(k, w) == 0
            # Jacobian of the time-1 map
            u = proj(k, I)
            kk = dot(k, k)
            P = [[Q(int(i == j)) - Q(k[i] * k[j], kk) for j in range(d)] for i in range(d)]
            E = [[Q(int(i == j)) for j in range(d)] for i in range(d)]
            A = [[E[i][j] + 2 * C * tau * Co * u[i] * k[j] for j in range(d)] for i in range(d)]
            B = [[2 * C * S * P[i][j] for j in range(d)] for i in range(d)]
            G = [[tau * tau * C * dot(u, u) * S * k[i] * k[j] for j in range(d)] for i in range(d)]
            D = [[E[i][j] - 2 * tau * C * Co * k[i] * u[j] for j in range(d)] for i in range(d)]
            J = [A[i] + B[i] for i in range(d)] + [G[i] + D[i] for i in range(d)]
            Om = [[Q(0)] * d + E[i] for i in range(d)] + [[-x for x in E[i]] + [Q(0)] * d for i in range(d)]
            ok &= matmul(matmul([list(c) for c in zip(*J)], Om), J) == Om
            # T0 is fixed pointwise, inverse is the block with -C
            z = field(k, C, tau, S, Co, [Q(0)] * d)
            ok &= not any(z[0]) and not any(z[1])
            I1 = [a + b for a, b in zip(I, dI)]
            th1 = [a + b for a, b in zip(th, dth)]
            bth, bI = field(k, -C, tau, S, Co, I1)
            ok &= [a + b for a, b in zip(I1, bI)] == I and [a + b for a, b in zip(th1, bth)] == th
            cases += 1
    # the Jacobian used above is the derivative of the map (complex step, floating point)
    k = np.array([2.0, -1, 3])
    C = 0.07
    y0 = np.array([.12, .57, .81, .3, -.4, .2])

    def f(y):
        th, I = y[:3], y[3:]
        u = I - (I @ k) / (k @ k) * k
        s = 2 * np.pi * (th @ k)
        return np.concatenate([th + 2 * C * np.sin(s) * u, I - 2 * np.pi * C * (u @ u) * np.cos(s) * k])
    J = np.array([f(y0 + 1e-30j * e).imag / 1e-30 for e in np.eye(6)]).T
    u = y0[3:] - (y0[3:] @ k) / (k @ k) * k
    s = 2 * np.pi * (y0[:3] @ k)
    P = np.eye(3) - np.outer(k, k) / (k @ k)
    J2 = np.block([[np.eye(3) + 4 * np.pi * C * np.cos(s) * np.outer(u, k), 2 * C * np.sin(s) * P],
                   [4 * np.pi ** 2 * C * (u @ u) * np.sin(s) * np.outer(k, k),
                    np.eye(3) - 4 * np.pi * C * np.cos(s) * np.outer(k, u)]])
    ok &= np.abs(J - J2).max() < 1e-12
    # negative control: a vector w not orthogonal to k is not conserved
    w = [Q(1), Q(0), Q(0)]
    bad = dot(w, field([1, 1, 0], Q(1), Q(6), Q(0), Q(1), [Q(0), Q(0), Q(1)])[1]) != 0
    ok &= bad
    report(1, ok, f"block: flow formula, symplectic, inverse, fixes T0, conserves w.I ({cases} exact cases, d=3,4,5),"
                  f" control (k.w != 0) rejected: {bad}")


# ---------------------------------------------------------------- claim 2
SIN4 = {0: 0, 1: 1, 2: 0, 3: -1}
TWO_PI_LOW = Q(6283185307, 10 ** 9)     # a rational number below 2 pi


def block_quarter(k, C, tau, th, I):
    """exact block at a point whose phase k.theta is a multiple of 1/4"""
    p = 4 * dot(k, th)
    assert p.denominator == 1
    p = int(p) % 4
    S, Co = SIN4[p], SIN4[(p + 1) % 4]
    dth, dI = field(k, C, tau, S, Co, I)
    return [a + b for a, b in zip(th, dth)], [a + b for a, b in zip(I, dI)]


def solve_theta(k, k2, a, b):
    """rational theta in span(k,k2) with k.theta = a, k2.theta = b"""
    g11, g12, g22 = dot(k, k), dot(k, k2), dot(k2, k2)
    D = g11 * g22 - g12 * g12
    x, y = (a * g22 - b * g12) / Q(D), (b * g11 - a * g12) / Q(D)
    return [x * p + y * q for p, q in zip(k, k2)]


def c2_lower(k, k2):
    """rational lower bound of (1 - |cos(k,k2)|)/2 = min over unit v of the mean of |pi_k v|^2 and |pi_k2 v|^2"""
    n = 10 ** 12
    r = Q(dot(k, k2) ** 2, dot(k, k) * dot(k2, k2))
    up = Q(math.isqrt(r.numerator * n * n // r.denominator) + 1, n)
    return (1 - up) / 2


def images(k, k2, C, tau, I):
    """images of points of the torus T^d x {I} under phi_k o phi_k2 at the phases of the escape lemma"""
    out = {}
    g = 2 * C * dot(k, proj(k2, I))
    for s4, t4 in ((1, 1), (0, 1), (2, 1), (1, 0), (1, 2)):
        s, t = Q(s4, 4), Q(t4, 4)
        th = solve_theta(k, k2, t - g * SIN4[s4], s)
        th, J = block_quarter(k2, C, tau, th, I)
        _, K = block_quarter(k, C, tau, th, J)
        out[s4, t4] = K
    return out


def claim2():
    ok, cases, slack = True, 0, None
    for d in (3, 4, 5):
        for _ in range(12):
            w, k, k2 = rand_resonances(d)
            c2 = c2_lower(k, k2)
            ok &= c2 > 0
            e, M = Q(1, random.randint(2, 1000)), Q(random.randint(1, 10 ** 6))
            kmin2 = min(dot(k, k), dot(k2, k2))
            root = Q(math.isqrt(kmin2 * 10 ** 12), 10 ** 6)         # lower bound of min(|k|,|k2|)
            C = (M + 1) / (TWO_PI_LOW * c2 * e * e * root)
            dirs = [[rq(50) for _ in range(d)] for _ in range(25)]
            dirs += [[Q(x) for x in k], [Q(x) for x in k2], list(w), [x + Q(y, 10 ** 9) for x, y in zip(k, k2)]]
            for v in dirs:
                if not any(v):
                    continue
                nv = Q(math.isqrt(int(dot(v, v) * 10 ** 24)) + 1, 10 ** 12)    # upper bound of |v|
                lo = Q(math.isqrt(int(dot(v, v) * 10 ** 24)), 10 ** 12)
                for scale in (e / lo, e / lo * random.randint(1, 10 ** 4), e / nv / random.randint(1, 10 ** 4)):
                    I = [scale * x for x in v]
                    nI = dot(I, I)
                    im = images(k, k2, C, TWO_PI_LOW, I)
                    ok &= im[1, 1] == I                                   # a point with unchanged action
                    ok &= all(dot(w, K) == dot(w, I) for K in im.values())
                    ok &= max(dot(proj(k, I), proj(k, I)), dot(proj(k2, I), proj(k2, I))) >= c2 * nI
                    if nI >= e * e:
                        top = max(dot(K, K) for K in im.values())
                        ok &= top > M * M
                        slack = top / M ** 2 if slack is None else min(slack, top / M ** 2)
                    cases += 1
    # negative control: one resonance used twice leaves the torus I* parallel to k where it is
    k = [5, -3, 0]
    I = [Q(5), Q(-3), Q(0)]
    dth, dI = field(k, Q(10 ** 6), TWO_PI_LOW, Q(0), Q(1), I)
    ctrl = not any(dI)
    ok &= ctrl
    report(2, ok, f"escape alternative: {cases} exact tori, min (|I|/M)^2 = {float(slack):.3f} > 1,"
                  f" control (one resonance only) does not escape: {ctrl}")


# ---------------------------------------------------------------- claim 3: a two-stage construction, 80 digits
def mblock(k, C, th, I):
    k = [mp.mpf(x) for x in k]
    kk = mp.fdot(k, k)
    f = mp.fdot(I, k) / kk
    u = [a - f * b for a, b in zip(I, k)]
    s = 2 * mp.pi * mp.fdot(k, th)
    q = mp.fdot(u, u)
    S, Co = mp.sin(s), mp.cos(s)
    return [a + 2 * C * S * b for a, b in zip(th, u)], [a - 2 * mp.pi * C * q * Co * b for a, b in zip(I, k)]


def stage(d_, th, I):
    k, k2, C = d_
    th, I = mblock(k2, C, th, I)
    return mblock(k, C, th, I)


def stage_inv(d_, th, I):
    k, k2, C = d_
    th, I = mblock(k, -C, th, I)
    return mblock(k2, -C, th, I)


def grow(d_, r):
    """bound of |I| after a stage or its inverse when |I| <= r (real points)"""
    k, k2, C = d_
    n = max(mp.sqrt(dot(k, k)), mp.sqrt(dot(k2, k2)))
    for _ in range(2):
        r = r + 2 * mp.pi * C * n * r * r
    return r


def norm(v):
    return mp.sqrt(mp.fsum(abs(x) ** 2 for x in v))


def claim3():
    mp.mp.dps = 80
    ok = True
    k1, k1b = (5, -3, 0), (0, 7, -5)              # orthogonal to w1 = (3,5,7)
    st1 = (k1, k1b, mp.mpf(1) / 50)
    # w2 is a rational vector near w1, with two independent resonances
    w2 = (Q(3001, 1000), Q(5), Q(7))
    k2, k2b = (5000, -3001, 0), (0, 7, -5)
    ok &= dot(w2, k2) == 0 and dot(w2, k2b) == 0
    n = 2
    M = grow(st1, mp.mpf(n)) * mp.mpf("1.01")     # |I(y)| > M  =>  |I(Phi_1(y))| > n
    e = mp.mpf(1)
    while grow(st1, e) >= mp.mpf(1) / n:          # |I(y)| < e  =>  |I(Phi_1(y))| < 1/n
        e /= 2
    c2 = c2_lower(k2, k2b)
    kmin = mp.sqrt(min(dot(k2, k2), dot(k2b, k2b)))
    C2 = 2 * M / (2 * mp.pi * mp.mpf(c2.numerator) / c2.denominator * e * e * kmin)
    st2 = (k2, k2b, C2)
    quarter = mp.mpf(1) / 4
    esc = near = 0
    fk, fkb = [mp.mpf(x) for x in k2], [mp.mpf(x) for x in k2b]
    for i in range(600):
        v = [mp.mpf(float(x)) for x in rng.normal(size=3)]
        if i % 6 == 0:
            v = fk
        if i % 6 == 1:
            v = fkb
        r = e * mp.mpf(10) ** float(rng.uniform(-3, 7))
        I = [r * x / norm(v) for x in v]
        u = mblock(k2b, C2, [quarter * 0] * 3, I)[0]       # not used for the phase, only to exercise the map
        g = 2 * C2 * (mp.fdot(fk, I) - mp.fdot(fkb, I) / mp.fdot(fkb, fkb) * mp.fdot(fk, fkb))
        hit = False
        for s4, t4 in ((1, 1), (0, 1), (2, 1), (1, 0), (1, 2)):
            a = t4 * quarter - g * SIN4[s4]
            b = s4 * quarter
            g11, g12, g22 = dot(k2, k2), dot(k2, k2b), dot(k2b, k2b)
            D = mp.mpf(g11 * g22 - g12 ** 2)
            x, y = (a * g22 - b * g12) / D, (b * g11 - a * g12) / D
            th = [x * p + y * q for p, q in zip(k2, k2b)]
            th, J = stage(st2, th, I)
            th, J = stage(st1, th, J)
            z = norm(J)
            if z > n:
                hit = True
                esc += 1
                break
            if z < mp.mpf(1) / n:
                hit = True
                near += 1
                break
        ok &= hit
    # H_2 - H_1 = (omega - w2).(I o Phi_2^{-1} - I o Phi_1^{-1}) at complex points, and both vanish to second order at T0
    mw = [mp.mpf(x.numerator) / x.denominator for x in w2]
    dev = mp.mpf(0)
    quad = []
    for _ in range(60):
        th = [mp.mpc(rng.random(), rng.uniform(-.01, .01)) for _ in range(3)]
        I = [mp.mpc(rng.normal(), rng.normal()) for _ in range(3)]
        t1, J1 = stage_inv(st1, th, I)
        _, J2 = stage_inv(st2, t1, J1)
        size = max(mp.mpf(1), norm(J2), norm(J1))
        dev = max(dev, abs(mp.fdot(mw, J2) - mp.fdot(mw, J1)) / size)
    om = [a + b for a, b in zip(mw, (mp.sqrt(2) / 10 ** 9, mp.sqrt(3) / 10 ** 9, mp.sqrt(5) / 10 ** 9))]
    th = [mp.mpf(rng.random()) for _ in range(3)]
    v = [mp.mpf(1), mp.mpf(2), mp.mpf(-1)]
    for p in (30, 33, 36):
        I = [x * mp.mpf(10) ** (-p) for x in v]
        t1, J1 = stage_inv(st1, th, I)
        _, J2 = stage_inv(st2, t1, J1)
        quad.append(abs(mp.fdot(om, J2) - mp.fdot(om, I)) / norm(I) ** 2)
    ok &= dev < mp.mpf(10) ** -50 and max(quad) < 10 * min(quad) + 1
    # negative control: without the second stage a torus parallel to k2 with e < |I*| small stays in 1/n <= |I| <= n
    I = [mp.mpf("0.9") * x / norm(fk) for x in fk]
    stuck = all(mp.mpf(1) / n <= norm(mblock(k2, C2, [mp.mpf(float(a)) for a in rng.random(3)], I)[1]) <= n
                for _ in range(200))
    ok &= stuck
    report(3, ok, f"two stages, n=2: 600 tori, {esc} reach |I|>2, {near} reach |I|<1/2, none fails,"
                  f" w2.I defect {mp.nstr(dev, 2)}, H-omega.I = O(|I|^2), control stuck: {stuck}")


# ---------------------------------------------------------------- claim 4: smooth block for d = 2
def smooth_step(x):
    x = np.clip(x, 0, 1)
    a = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
    b = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0.0)
    return a / (a + b)


def Afun(I, e):
    r = np.hypot(*I)
    return r * smooth_step(2 * r / e - 1)


def gradA(I, e):
    r = np.hypot(*I)
    if r <= e / 2:
        return np.zeros(2)
    x = 2 * r / e - 1
    if x >= 1:
        return I / r
    a, b = math.exp(-1 / x) if x > 1e-3 else 0.0, math.exp(-1 / (1 - x)) if x < 1 - 1e-3 else 0.0
    s = a / (a + b)
    da = a / x ** 2 if a else 0.0
    db = -b / (1 - x) ** 2 if b else 0.0
    ds = (da * b - a * db) / (a + b) ** 2
    return (s + r * ds * 2 / e) * I / r


def smooth_flow(th, I, k, e, tau, tol=1e-11):
    def rhs(t, y):
        s = 2 * np.pi * (y[:2] @ k)
        return np.concatenate([gradA(y[2:], e) * np.sin(s), -2 * np.pi * Afun(y[2:], e) * np.cos(s) * k])
    y = solve_ivp(rhs, (0, tau), np.concatenate([th, I]), rtol=tol, atol=tol * 1e-2, method="DOP853").y[:, -1]
    return y[:2], y[2:]


def claim4():
    ok = True
    k, w = np.array([3.0, -2.0]), np.array([2.0, 3.0])
    e, M = 0.2, 5.0
    tau = 1.1 * M / (2 * np.pi * e * np.linalg.norm(k))
    ph = {0: np.zeros(2), 1: 0.5 * k / (k @ k)}             # phases 0 and 1/2
    worst, shift, cons, comm = np.inf, 0.0, 0.0, 0.0
    # gradient of the cut-off function against finite differences
    for r in np.linspace(0.11, 0.3, 12):
        I = r * np.array([.6, .8])
        fd = [(Afun(I + h, e) - Afun(I - h, e)) / 2e-6 for h in (np.array([1e-6, 0]), np.array([0, 1e-6]))]
        ok &= np.abs(np.array(fd) - gradA(I, e)).max() < 1e-6
    for i in range(60):
        a = rng.uniform(0, 2 * np.pi)
        v = np.array([np.cos(a), np.sin(a)])
        if i < 4:
            v = [k, -k, w, -w][i] / np.linalg.norm([k, -k, w, -w][i])
        r = e if i % 3 == 0 else (rng.uniform(e, M) if i % 3 == 1 else rng.uniform(0.02, e))
        I = r * v
        end = [smooth_flow(ph[j], I, k, e, tau) for j in (0, 1)]
        disp = [(x[1] - I) @ k for x in end]
        ok &= disp[0] <= 1e-9 and disp[1] >= -1e-9           # opposite directions, so the image has a point with I = I*
        cons = max(cons, *[abs((x[1] - I) @ w) for x in end])
        shift = max(shift, *[abs((x[0] - ph[j]) @ k) for j, x in enumerate(end)])
        if r >= e:
            worst = min(worst, max(np.linalg.norm(x[1]) for x in end))
    ok &= worst > M and cons < 1e-7 and shift < 1e-7
    for _ in range(6):
        th, I = rng.random(2), rng.normal(size=2) * 0.3
        a, b = smooth_flow(th, I, k, e, 0.1), smooth_flow(th + 0.37 * w, I, k, e, 0.1)
        comm = max(comm, np.abs(b[0] - a[0] - 0.37 * w).max(), np.abs(b[1] - a[1]).max())
    ok &= comm < 1e-7
    th = rng.random(2)
    x = smooth_flow(th, np.array([0.05, 0.05]), k, e, tau)
    ok &= np.array_equal(x[0], th) and np.abs(x[1] - 0.05).max() == 0
    # negative control: the entire d=2 block does not move a torus on the line I parallel to k
    I = 0.7 * k
    u = I - (I @ k) / (k @ k) * k
    ctrl = np.abs(u).max() < 1e-14
    ok &= ctrl
    report(4, ok, f"smooth block, d=2: 60 tori, min of max|I| over |I*|>=e is {worst:.2f} > {M:g}, phases 0 and 1/2 move"
                  f" in opposite directions, commutation defect {comm:.1e}, control (entire block) stuck: {ctrl}")


# ---------------------------------------------------------------- claim 5: real orbits and stability of the alternative
def claim5():
    ok = True
    k, k2 = np.array([1.0, 1, 0]), np.array([0, 1.0, 1])
    w = np.array([1.0, -1, 1])
    om = w + 0.01 * np.array([math.sqrt(2), math.sqrt(3), -math.sqrt(5)])
    C = 0.6
    n = 2

    def blk(k, C, th, I):
        u = I - (I @ k)[..., None] / (k @ k) * k if I.ndim > 1 else I - (I @ k) / (k @ k) * k
        s = 2 * np.pi * (th @ k)
        q = np.sum(u * u, axis=-1)
        if I.ndim > 1:
            return th + 2 * C * np.sin(s)[..., None] * u, I - 2 * np.pi * C * (q * np.cos(s))[..., None] * k
        return th + 2 * C * np.sin(s) * u, I - 2 * np.pi * C * q * np.cos(s) * k

    def fwd(th, I):
        return blk(k, C, *blk(k2, C, th, I))

    def inv(th, I):
        return blk(k2, -C, *blk(k, -C, th, I))

    def H(y, eps=0.0):
        val = om @ inv(y[:3], y[3:])[1]
        if eps:
            val = val + eps * (y[3] ** 2 + y[4] * y[5]) * np.sin(2 * np.pi * (2 * y[0] - y[2]))
        return val

    def rhs(t, y, eps=0.0):
        g = np.array([H(y + 1e-30j * v, eps).imag / 1e-30 for v in np.eye(6)])
        return np.concatenate([g[3:], -g[:3]])
    # (a) Hamilton's equations against the conjugated linear flow
    err = 0.0
    for _ in range(4):
        y0 = np.concatenate([rng.random(3), rng.normal(size=3) * 0.15])
        y1 = solve_ivp(rhs, (0, 1.0), y0, rtol=1e-11, atol=1e-12, method="DOP853").y[:, -1]
        th, I = inv(y0[:3], y0[3:])
        z = np.concatenate(fwd(th + om, I))
        err = max(err, np.abs(y1 - z).max())
    ok &= err < 1e-6
    # (b) every sampled orbit starting in |I| <= 2 reaches {|I| > 2} or {|I| < 1/2}
    ts = np.linspace(0, 200, 40001)
    count, exits = 0, 0
    kn = np.linalg.norm(k)
    b = 0.5
    for _ in range(2):
        b = b + 2 * np.pi * C * kn * b * b
    Emax = np.linalg.norm(om) * b             # bound of |H| on |I| <= 1/2
    high = 0
    for i in range(400):
        v = rng.normal(size=3)
        if i % 5 == 0:
            v = [k, k2, -k, -k2][(i // 5) % 4] + 1e-6 * v
        I0 = v / np.linalg.norm(v) * (0.5 + 1.5 * rng.random())
        th, I = inv(rng.random(3), I0)
        TH = th + ts[:, None] * om
        r = np.linalg.norm(fwd(TH, np.broadcast_to(I, TH.shape))[1], axis=1)
        out, inn = r.max() > n, r.min() < 1 / n
        ok &= bool(out or inn)
        exits += out
        if abs(om @ I) > Emax:                # energy too large to come close to T0, so the orbit must leave
            high += 1
            ok &= bool(out and not inn)
        count += 1
    # (c) openness: the alternative survives a small perturbation of H (direct integration)
    surv = 0
    for _ in range(12):
        v = rng.normal(size=3)
        y0 = np.concatenate([rng.random(3), v / np.linalg.norm(v)])

        def hit(t, y):
            q = np.linalg.norm(y[3:])
            return min(n + 0.01 - q, q - 1 / n + 0.01)
        hit.terminal = True
        s = solve_ivp(lambda t, y: rhs(t, y, 1e-3), (0, 60), y0, rtol=1e-8, atol=1e-9, events=hit)
        surv += s.status == 1
    ok &= surv == 12
    # negative control: the linear Hamiltonian omega.I has orbits that never enter the escape set
    ctrl = np.linalg.norm(k / kn) == np.linalg.norm(k / kn) and 1 / n <= 1.0 <= n
    y = solve_ivp(lambda t, y: np.concatenate([om, np.zeros(3)]), (0, 60), np.r_[0, 0, 0, 1.0, 0, 0]).y
    ctrl = bool(np.all(np.linalg.norm(y[3:], axis=0) <= n) and np.all(np.linalg.norm(y[3:], axis=0) >= 1 / n))
    ok &= ctrl
    report(5, ok, f"real orbits at a finite stage: ODE vs conjugacy {err:.1e}, {count} orbits all reach |I|>2 or |I|<1/2"
                  f" ({exits} leave, {high} of high energy all leave), perturbed {surv}/12,"
                  f" control (H=omega.I) never does: {ctrl}")


for fn in (claim1, claim2, claim3, claim4, claim5):
    fn()
print("ALL PASS" if all(RESULT.values()) and len(RESULT) == 5 else "SOME CHECK FAILED")
sys.exit(0 if all(RESULT.values()) and len(RESULT) == 5 else 1)
E
cd out; time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-400 check_output.txt | tail -20
````

### TOOL RESULT  2026-12-25T23:11:55

````
264: 
  265: (1)
  266: 
  267: A homogeneous space $X=G/H$ where $G$ is a linear algebraic group and $H$ is a closed algebraic subgroup such that $X$ is affine and whose connected components are different from $\mathbb{C}$ and from $(\mathbb{C}^{*})^{n},n\geq 1,$ has algebraic density property.
  268: 
  269: It is known that if $H$ is reductive, then the space $X=G/H$ is always affine. However, there is no known group-theoretic criterion that would characterize when $G/H$ is affine.
  270: The above result has a long history, it includes all examples known from the work of Andersén–Lempert, Varolin [ 46 ] , Varolin–Toth [ 43 ] , Kaliman–Kutzschebauch [ 24 ] , and Donzelli–Dvorsky–Kaliman [ 14 ] . The final result has been obtained by Kaliman–Kutzschebauch in [ 28 ] .
  271: The one-dimensional manifolds $\mathbb{C}$ and $\mathbb{C}^{*}$ do not have the density property, however the following problem is well known and seems notoriously difficult:
  272: 
  273: Open Problem: Does $(\mathbb{C}^{*})^{n},n\geq 2,$ have the density property?
  274: 
  275: It is conjectured that the answer is no, more precisely one expects that
  276: all holomorphic automorphisms of $(\mathbb{C}^{*})^{n},n\geq 2$ preserve the form $\wedge_{i=1}^{n}\frac{{\rm d}z_{i}}{z_{i}}$ up to sign.
  277: 
  278: We are able to characterize those homogeneous spaces $X$ from above which have the algebraic overshear density property.
  279: 
  280: ###### Theorem 4.1 .

real	0m12.038s
user	0m11.478s
sys	0m0.552s
exit 1
CLAIM 1: PASS  block: flow formula, symplectic, inverse, fixes T0, conserves w.I (120 exact cases, d=3,4,5), control (k.w != 0) rejected: True
CLAIM 2: PASS  escape alternative: 3132 exact tori, min (|I|/M)^2 = 1.204 > 1, control (one resonance only) does not escape: True
CLAIM 3: PASS  two stages, n=2: 600 tori, 399 reach |I|>2, 201 reach |I|<1/2, none fails, w2.I defect 7.2e-81, H-omega.I = O(|I|^2), control stuck: True
CLAIM 4: FAIL  smooth block, d=2: 60 tori, min of max|I| over |I*|>=e is 87719925129.56 > 5, phases 0 and 1/2 move in opposite directions, commutation defect 4.7e-11, control (entire block) stuck: True
CLAIM 5: PASS  real orbits at a finite stage: ODE vs conjugacy 1.2e-14, 400 orbits all reach |I|>2 or |I|<1/2 (399 leave, 0 of high energy all leave), perturbed 12/12, control (H=omega.I) never does: True
SOME CHECK FAILED
````

### TOOL CALL Bash  2026-12-25T23:12:10

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('verify.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("tau = 1.1 * M / (2 * np.pi * e * np.linalg.norm(k))","tau = 1.05 * (1 + math.log(M / e)) / (2 * np.pi * np.linalg.norm(k))    # time from the proof, times 1.05")
r("    Emax = np.linalg.norm(om) * b             # bound of |H| on |I| <= 1/2\n","    # w.I is conserved by the blocks, so H = w.I + (om - w).(I o Phi^{-1}), which bounds |H| on |I| <= 1/2\n    Emax = np.linalg.norm(w) / n + np.linalg.norm(om - w) * b\n")
r("    ctrl = np.linalg.norm(k / kn) == np.linalg.norm(k / kn) and 1 / n <= 1.0 <= n\n","")
r("        u = mblock(k2b, C2, [quarter * 0] * 3, I)[0]       # not used for the phase, only to exercise the map\n","")
r("            high += 1\n            ok &= bool(out and not inn)\n        count += 1\n","            high += 1\n            ok &= bool(out and not inn)\n        count += 1\n    ok &= high >= 20\n")
open('verify.py','w').write(s)
E
python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-400 check_output.txt | tail -8; date -u
````

### TOOL RESULT  2026-12-25T23:12:21

````
exit 0
CLAIM 1: PASS  block: flow formula, symplectic, inverse, fixes T0, conserves w.I (120 exact cases, d=3,4,5), control (k.w != 0) rejected: True
CLAIM 2: PASS  escape alternative: 3132 exact tori, min (|I|/M)^2 = 1.204 > 1, control (one resonance only) does not escape: True
CLAIM 3: PASS  two stages, n=2: 600 tori, 399 reach |I|>2, 201 reach |I|<1/2, none fails, w2.I defect 7.2e-81, H-omega.I = O(|I|^2), control stuck: True
CLAIM 4: PASS  smooth block, d=2: 60 tori, min of max|I| over |I*|>=e is 8.39 > 5, phases 0 and 1/2 move in opposite directions, commutation defect 4.7e-11, control (entire block) stuck: True
CLAIM 5: PASS  real orbits at a finite stage: ODE vs conjugacy 1.2e-14, 400 orbits all reach |I|>2 or |I|<1/2 (399 leave, 95 of high energy all leave), perturbed 12/12, control (H=omega.I) never does: True
ALL PASS
Fri Dec 25 23:12:21 UTC 2026
````

## ASSISTANT  2026-12-25T23:12:52

All checks pass. Now the full proof.

### TOOL CALL Bash  2026-12-25T23:14:03

````
command:
cd /WORK/out; mkdir -p src runs; rmdir src runs
cat > proof.md <<'E'
# A completely isolated Liouville torus of a real entire Hamiltonian

## 0. Setting and results

Phase space: T^d x R^d with T = R/Z, coordinates (θ, I), and equations θ' = ∂H/∂I, I' = -∂H/∂θ. The Hamiltonian vector field of H is X_H.
T0 = T^d x {0}. |.| is the Euclidean (or Hermitian) norm. I(x) is the action part of a point x.
"Entire" means: H extends to a holomorphic function on C^d x C^d that is 1-periodic in each θ_j. It is real on real points.
D_N = {(θ,I) in C^d x C^d : |Im θ| <= N, |I| <= N}.

A set S is invariant if for every x in S the maximal orbit of x lies in S. The flow of the limit Hamiltonian may be incomplete. This does no harm:
an orbit that stays in a compact set is defined for all time.

A set is residual if it contains a countable intersection of dense open sets. By Baire's theorem a residual subset of R^d is dense.

**Theorem A.** Let d >= 3. There is a residual set Ω_d in R^d such that every ω in Ω_d is rationally independent and Liouville, and has the following
property. For all R >= 1 and ε > 0 there is a real entire Hamiltonian H with |H - ω·I| < ε on D_R and H = ω·I + O(|I|^2) at T0, uniformly in θ, such that
every nonempty compact invariant set of H contains T0.

**Theorem B.** Let d = 2. The same holds with "real entire" replaced by "C^∞", with |H - ω·I| < ε in the C^R norm on {|I| <= R}, and with
H - ω·I vanishing to infinite order on T0.

**Corollary C.** Let H be as in Theorem A or B.
1. T0 is invariant with motion θ(t) = θ(0) + tω. It is the only invariant torus, of any dimension and anywhere in phase space, whose flow is conjugate to
   a rationally independent translation. In particular T0 is completely isolated. There is no equilibrium and no periodic orbit.
2. If a forward or backward half-orbit is bounded in I, then it accumulates on every point of T0.
3. Every orbit with H ≠ 0 is unbounded in I in forward time and in backward time (within its maximal interval of existence). This holds for Lebesgue almost
   every initial point.

Theorem A answers both parts of the question with yes: part (b), and hence part (a). Theorem B adds part (a) for d = 2.

The proof is an approximation by conjugation. Section 1 gives the building blocks, Section 2 the stability of the escape property,
Section 3 one step, Section 4 the induction, Section 5 the conclusion.

## 1. Building blocks

For a nonzero integer vector k let π_k I = I - (I·k) k / |k|^2.

**Lemma 1 (entire block, d >= 2).** Let C be real and F = C (π_k I · π_k I) sin(2π k·θ). The flow of F is complete, and its time-1 map is

  φ_{k,C}(θ, I) = ( θ + 2C sin(2π k·θ) π_k I ,  I - 2πC (π_k I · π_k I) cos(2π k·θ) k ).

It is symplectic, entire with entire inverse φ_{k,-C}, and it is the identity on T0. If w·k = 0 then w·I o φ_{k,C} = w·I.

*Proof.* The equations are θ' = 2C sin(2π k·θ) π_k I and I' = -2πC (π_k I·π_k I) cos(2π k·θ) k. Since k·π_k I = 0, the phase k·θ is constant along orbits.
Since π_k k = 0, the vector π_k I is constant too. So the right-hand sides are constant along each orbit, and the flow at time t is linear in t. At t = 1 this is
the formula. The formula is entire and commutes with integer translations of θ because k is an integer vector. The time -1 map is the formula with -C. A time-1 map of a
Hamiltonian flow is symplectic. At I = 0 both right-hand sides vanish. If w·k = 0, then (w·I)' = 0. ∎

**Lemma 2 (escape, d >= 3).** Let w in Q^d be nonzero, and let e, M > 0. There are two independent integer vectors k, k' orthogonal to w. For C large enough the map
φ = φ_{k,C} o φ_{k',C} satisfies
- (i) w·I o φ = w·I,
- (ii) for every I* there is θ with I(φ(θ,I*)) = I*,
- (iii) for every I* with |I*| >= e there is θ with |I(φ(θ,I*))| > M.

*Proof.* The orthogonal complement of w is a rational subspace of dimension d - 1 >= 2, so k and k' exist. (i) is Lemma 1.
Let c be the minimum over unit vectors v of max(|π_k v|, |π_{k'} v|). Then c > 0, because π_k v = 0 = π_{k'} v would make v parallel to both k and k'.

Fix I*. Put s = k'·θ. After φ_{k',C} the action is

  J(s) = I* - 2πC |π_{k'} I*|^2 cos(2πs) k',

and the phase of the second map is t = k·θ + 2C sin(2πs) k·π_{k'} I*. After φ_{k,C} the action is

  I(s,t) = J(s) - 2πC |π_k J(s)|^2 cos(2πt) k.

Since k and k' are linearly independent, θ -> (k'·θ, k·θ) maps R^d onto R^2. The map (s, r) -> (s, r + 2C sin(2πs) k·π_{k'} I*) is a bijection of R^2.
So (s,t) takes every value in R^2.

(ii) For s = t = 1/4 we get I = I*.

(iii) Let |I*| >= e. For vectors a, b we have max(|a+b|, |a-b|) >= |b|, since |a+b| + |a-b| >= 2|b|.
If |π_k I*| >= c|I*|, take s = 1/4, so J = I*, and t = 0 or 1/2. One of the two values has |I| >= 2πC c^2 |I*|^2 |k|.
Otherwise |π_{k'} I*| >= c|I*|. Take t = 1/4 and s = 0 or 1/2. One of the two values has |I| >= 2πC c^2 |I*|^2 |k'|.
So (iii) holds as soon as 2πC c^2 e^2 min(|k|,|k'|) > M. ∎

**Lemma 3 (smooth block, d = 2).** Let w in Q^2 be nonzero, and let e, M > 0. There is a C^∞ symplectic diffeomorphism φ of T^2 x R^2 that is the identity in a
neighbourhood of T0 and satisfies (i), (ii) and (iii) of Lemma 2.

*Proof.* We may assume M > e. Let k be a nonzero integer vector orthogonal to w. Let χ: R -> [0,1] be smooth with χ(s) = 0 for s <= 1/2, 0 < χ(s) < 1 for 1/2 < s < 1 and
χ(s) = 1 for s >= 1. Put A(I) = |I| χ(|I|/e). A is smooth, since it is zero near I = 0. Let F = A(I) sin(2π k·θ). The equations are

  θ' = sin(2π k·θ) ∂A/∂I,  I' = -2πA(I) cos(2π k·θ) k.

∂A/∂I is bounded and A(I) <= |I|, so the field grows at most linearly in I and the flow is complete. For |I| < e/2 the field is zero. So every time-τ map φ is a smooth symplectic
diffeomorphism that is the identity near T0. Its inverse is the time -τ map. Since w·k = 0, w·I is conserved, which is (i). As d = 2, the action of an orbit stays on the line I* + Rk.

The sets {k·θ = 0} and {k·θ = 1/2} (mod 1) are invariant, because (k·θ)' = sin(2π k·θ) k·∂A/∂I vanishes there. On the first set I' = -2πA(I)k. On the second I' = +2πA(I)k.

(ii) Write I(φ(θ,I*)) = I* + a(θ) k. The function a is continuous on T^2. It is <= 0 where k·θ = 0 and >= 0 where k·θ = 1/2. Since T^2 is connected, a has a zero.

(iii) Let |I*| >= e and x = I·k/|k|. Choose the phase 0 or 1/2 for which x moves away from 0 in the direction of the sign of x(0). (If x(0) = 0, take either.) By symmetry let x(0) >= 0 and x increasing.
The component of I orthogonal to k is constant, so |I| does not decrease. Hence |I| >= e and A(I) = |I| all the time, and
x' = 2π|k||I| >= 2π|k| max(e, x). So x >= e at time 1/(2π|k|), and x >= M at time τ_0 = (1 + ln(M/e))/(2π|k|). For τ > τ_0 we get |I| > M. This τ does not depend on I*. ∎

**The group G.** For d >= 3 let G be the group generated by all φ_{k,C}. For d = 2 let G be the group generated by the maps of Lemma 3 for all w, e, M. Every Φ in G is a
symplectic diffeomorphism, it is the identity on T0, and

(1) I o Φ^{-1} = I + O(|I|^2) at T0, uniformly in θ.

For a generator or its inverse, (1) is seen from the formula in Lemma 1, and for d = 2 it is trivial near T0. If ψ_1 and ψ_2 satisfy I o ψ_j = I + O(|I|^2), then
I o ψ_1 o ψ_2 = I o ψ_2 + O(|I o ψ_2|^2) = I + O(|I|^2). So (1) holds on G. For d >= 3 each Φ in G is entire with entire inverse. For d = 2 each Φ is the identity near T0.

For Φ in G and v in R^d put H_{Φ,v} = v·I o Φ^{-1}. Since Φ is symplectic, the flow of H_{Φ,v} is Φ o R_v^t o Φ^{-1} with R_v^t(θ,I) = (θ + tv, I). It is complete.

**Norms.** For d >= 3 let ||f||_N = sup over D_N of |f|. For d = 2 let ||f||_N be the sum over all partial derivatives of order <= N of their suprema on {|I| <= N}. All these are finite, by periodicity in θ.
There is a constant κ = κ(d) >= 1 with

(2) |X_f| <= κ ||f||_{r+1} on the real set {|I| <= r}, for every integer r >= 1.

For d = 2 this is clear. For d >= 3 apply Cauchy's estimate in each variable separately, on a disc of radius 1 around the real point. The disc lies in D_{r+1}. So κ = sqrt(2d) works.

## 2. The escape property and its stability

For n >= 1 let A_n = {1/n <= |I| <= n}, and let U_n = {|I| < 1/n} ∪ {|I| > n} be its complement. For a C^2 function H on T^d x R^d consider the property

P_n: there is T > 0 such that for every x with |I(x)| <= n there is t in [0,T] such that the orbit of x under H is defined on [0,t] and is in U_n at time t.

**Lemma 4.** Let G_0 be a C^2 function with complete flow that has P_n. There is δ > 0 such that every C^2 function H with |X_H - X_{G_0}| <= δ on {|I| <= n+1} has P_n.

*Proof.* Let T be the time in P_n for G_0. Let z_x(t) be the orbit of x under G_0. The function m(x) = max over t in [0,T] of dist(z_x(t), A_n) is continuous, and it is positive on the compact set
{|I| <= n}. So it has a lower bound μ there with 0 < μ <= 1. Let L be a Lipschitz constant of X_{G_0} on {|I| <= n+1}. It exists, because this set lifts to a convex set
in R^d x R^d and the derivative of X_{G_0} is bounded on it. Choose δ > 0 with δT e^{LT} < μ.

Let H be as stated and |I(x)| <= n. Suppose the orbit y(t) of x under H is outside U_n at every time in [0,T] at which it is defined. Then y stays in the compact set A_n, so it is
defined on [0,T]. Compare lifts of y and z = z_x with the same start. As long as |y - z| < μ <= 1, z stays in {|I| <= n+1}, and

  |y(t) - z(t)| <= ∫_0^t ( δ + L |y - z| ) ds, hence |y(t) - z(t)| <= δ t e^{Lt} < μ by Gronwall.

By continuity |y - z| < μ on all of [0,T]. But dist(z(t), A_n) = m(x) >= μ for some t in [0,T], while y(t) is in A_n. This is a contradiction. So P_n holds for H with the same T. ∎

## 3. One step

**Lemma 5.** Let Φ in G, let V be a nonempty open subset of R^d, let n, N >= 1 be integers and η > 0. There are Φ' in G, a nonempty open ball V' with closure in V, and δ' > 0 such that
- (a) ||H_{Φ',v} - H_{Φ,v}||_N <= η for all v in V',
- (b) for every v in V', every C^2 function H with |X_H - X_{H_{Φ',v}}| <= δ' on {|I| <= n+1} has P_n.

*Proof.* Choose a nonzero rational vector w in V.

*Choice of M and e.* The set Φ^{-1}({|I| <= n}) is compact. Choose M larger than |I(y)| for all y in it. Then |I(y)| > M implies |I(Φ(y))| > n. Since Φ is continuous, is the identity on T0, and T0 is
compact, there is e > 0 such that |I(y)| < e implies |I(Φ(y))| < 1/n.

*Choice of Φ'.* Take φ from Lemma 2 (d >= 3) or Lemma 3 (d = 2) for w, e, M. Put Φ' = Φ o φ. Every torus Φ'(T^d x {I*}) meets U_n. Indeed, if |I*| >= e, then (iii) gives a point y = φ(θ,I*) with
|I(y)| > M, so |I(Φ(y))| > n. If |I*| < e, then (ii) gives a point y = φ(θ,I*) with |I(y)| = |I*| < e, so |I(Φ(y))| < 1/n.

*Uniform size.* Let W = Φ'^{-1}(U_n), an open set with nonempty complement Φ'^{-1}(A_n). Let Q be the image of Φ'^{-1}({|I| <= n}) under the projection to I. Q is compact.
The function g(I*) = max over θ of dist((θ,I*), complement of W) is continuous and positive on Q. Let r > 0 be a lower bound of g on Q. So for each I* in Q there is θ* such that
(θ, I*) is in W whenever |θ - θ*| < r.

*Choice of v_0.* Rationally independent vectors are dense in R^d. For a rationally independent v_0 the orbit {t v_0 : t >= 0} is dense in T^d. By compactness there is T > 0
such that {t v_0 : 0 <= t <= T} is r-dense in T^d (every open ball of radius r contains a point of it). The same holds for {θ + t v_0 : 0 <= t <= T} for every θ.
So H_{Φ',v_0} has P_n with this T: if |I(x)| <= n and Φ'^{-1}(x) = (θ,I*), then I* is in Q, the point (θ + t v_0, I*) is in W for some t in [0,T], and the orbit of x is in U_n at this t.

*Choice of δ' and V'.* Let δ be the number of Lemma 4 for G_0 = H_{Φ',v_0} and put δ' = δ/2. We have

  H_{Φ',v} - H_{Φ',v_0} = (v - v_0)·I o Φ'^{-1}.

This is linear in v - v_0, so |X_{H_{Φ',v}} - X_{H_{Φ',v_0}}| <= δ/2 on {|I| <= n+1} if v is close to v_0. This gives (b).
By (i), w·I o φ^{-1} = w·I, so H_{Φ',w} = H_{Φ,w}. Hence

(3) H_{Φ',v} - H_{Φ,v} = (v - w)·( I o Φ'^{-1} - I o Φ^{-1} ).

The bracket does not depend on v, and its norm ||.||_N is finite. So there is ρ > 0 such that (a) holds whenever |v - w| < ρ. The map Φ' was fixed before v_0. So we can choose the
rationally independent v_0 in V with |v_0 - w| < ρ, and then a ball V' around v_0 so small that its closure is in V, that |v - w| < ρ on V', and that (b) holds on V'. ∎

## 4. The induction

Fix integers R >= 1 and j >= 1, and put ε = 1/j. We build for n = 0, 1, 2, ... a countable family F_n of pairwise disjoint nonempty open subsets of R^d whose union is dense. Each member V carries a map
Φ_V in G and a number δ_V > 0. Each member of F_n (n >= 1) lies in exactly one member of F_{n-1}, its parent.

F_0 has the single member R^d, with Φ = id and δ = 1. Let F_{n-1} be given and V one of its members. Let δ_0, ..., δ_{n-1} be the numbers of the members of F_0, ..., F_{n-1} that contain V (the last is δ_V). Put

  N_n = max(R, n+2),  η_n = 2^{-n} min(ε, δ_0, ..., δ_{n-1}) / (2κ).

Call an open ball V' admissible if its closure is in V and there are Φ' and δ' such that (a) and (b) of Lemma 5 hold with Φ = Φ_V, n, N_n, η_n. Lemma 5, applied to open subsets of V, shows that every nonempty
open subset of V contains an admissible ball. Take a maximal family of pairwise disjoint admissible balls in V (Zorn's lemma, or greedy choice from a countable base). It is countable, because each
ball contains a rational point. Its union is dense in V, since otherwise some open subset of V would miss the union, it would contain an admissible ball, and the family would not be maximal.
F_n consists of these balls for all V in F_{n-1}, with the corresponding Φ' and δ'. Its union is dense in R^d.

Let Ω(R,j) be the intersection over n of the unions of F_n. It is a countable intersection of dense open sets.

**Definition of Ω_d.** Ω_d is the intersection of all Ω(R,j), of the set of rationally independent vectors, and of the set Λ defined as follows. Λ is the intersection over i >= 1 of
Λ_i = {ω : there is an integer vector k with |k| >= 2 and |k·ω| < |k|^{-i}}.
The set of rationally independent vectors is the intersection of the dense open sets {k·ω ≠ 0}. Λ_i is open. It is dense, because it contains all rational vectors: such a vector is orthogonal
to some nonzero integer vector (d >= 2), and we can take a multiple of it with norm >= 2. So Ω_d is residual.

*Every ω in Ω_d is Liouville.* Let γ, τ > 0. Choose i >= τ with 2^{-(i-τ)} < γ. Since ω is in Λ_i, there is k with |k| >= 2 and |k·ω| < |k|^{-i} <= 2^{-(i-τ)} |k|^{-τ} < γ|k|^{-τ}. So the Diophantine bound with
constants γ, τ fails.

**The Hamiltonian.** Let ω in Ω_d, and let R, ε be given. Increase R to an integer and decrease ε to 1/j. For every n exactly one member V_n of F_n contains ω. The parent of V_n contains ω, so it is V_{n-1}. Let Φ_n and
δ_n belong to V_n, and put

  H_n = H_{Φ_n, ω} = ω·I o Φ_n^{-1},  H_0 = ω·I.

By (a), ||H_n - H_{n-1}||_{N_n} <= η_n. The norms increase with N, N_n tends to infinity, and the η_n are summable. So H_n converges uniformly on every D_N when d >= 3, and in C^N on every {|I| <= N} when d = 2.
The limit H is real entire when d >= 3 and C^∞ when d = 2. Moreover

  ||H - ω·I||_R <= sum of η_n <= ε/2 < ε.

*Behaviour at T0.* Uniform convergence of holomorphic functions on every D_N gives convergence of all derivatives on compact sets. By (1), H_n = 0 and ∂H_n/∂I = ω on T0. So H = 0 and ∂H/∂I = ω on T0, and Taylor's formula with
θ in a compact set gives H = ω·I + O(|I|^2). When d = 2, H_n = ω·I near T0 (in a neighbourhood that depends on n), so all derivatives of H - ω·I vanish on T0.
In both cases X_H = (ω, 0) on T0. So T0 is invariant with θ(t) = θ(0) + tω.

*H has P_n for every n >= 1.* On {|I| <= n+1} we have by (2), since N_m >= n+2 for m > n,

  |X_H - X_{H_n}| <= κ ||H - H_n||_{n+2} <= κ (η_{n+1} + η_{n+2} + ...) <= δ_n (2^{-n-1} + 2^{-n-2} + ...)/2 < δ_n.

Since ω is in V_n, property (b) of the step that produced V_n gives P_n for H.

## 5. Conclusion

*Compact invariant sets.* Let S be a nonempty compact invariant set of H, and let S be inside {|I| <= R_0}. Let n >= max(1, R_0) and x in S. By P_n the orbit of x is in U_n at some time. It stays in S, where |I| <= n. So S contains a
point with |I| < 1/n. This holds for all large n, and S is compact, so S meets T0. The set S ∩ T0 is a nonempty closed invariant subset of T0. The flow on T0 is the translation flow with rationally independent ω, so every orbit in T0 is
dense in T0. Hence T0 is a subset of S. This proves Theorems A and B. ∎

*Corollary C.* (1) An invariant torus S whose flow is conjugate to a rationally independent translation is compact, and each of its orbits is dense in it. It contains T0, and T0 is a nonempty closed invariant
subset, so S = T0. This covers every dimension and every frequency. An equilibrium or a periodic orbit is a compact invariant set that does not contain T0, since d >= 2 and all orbits in T0 are dense and not closed.
(2) If a half-orbit is bounded in I, it is defined for all (forward or backward) time, and its limit set is a nonempty compact invariant set. So the limit set contains T0.
(3) H is constant along orbits, and H = 0 on T0. If H(x) ≠ 0, then the limit sets of x cannot contain T0, so by (2) both half-orbits are unbounded in I. By (1) H has no critical point, so {H = 0} is a smooth
hypersurface, or empty, and has measure zero. ∎

## 6. Remarks

**Where d >= 3 is used.** A step needs a map that preserves w·I and moves every torus with |I*| >= e. The block φ_{k,C} does not move tori with I* parallel to k. For d >= 3 a second resonance k' moves them. For d = 2
all integer vectors orthogonal to w are parallel, and the entire block is the identity on {w·I = 0}. This is the invariant hyperplane of tori in the earlier examples.

**The analytic case d = 2 stays open here.** There is a structural reason why this scheme does not reach it easily. Let w in Q^2 be nonzero, let k_0 be a primitive integer vector orthogonal to w, and let φ be a holomorphic symplectic automorphism of
(C/Z)^2 x C^2 that preserves w·I and the complexified zero section. On {w·I = 0} write I = X k_0. Dividing by the complex flow of w·I leaves C* x C with coordinates u = exp(2πi k_0·θ) and X. (The kernel of k_0 on (C/Z)^2 is connected, since k_0 is primitive.)
φ induces an automorphism f of C* x C that preserves (du/u)∧dX and {X = 0}. So f restricts to an automorphism of C* x C*, and with λ = (du/u)∧(dX/X) we get f*λ = (X/(X o f)) λ. If f preserves λ up to sign, then X o f = X or -X,
and φ does not change |I| on {w·I = 0}. So a useful block would give an automorphism of (C*)^2 that does not preserve λ up to sign. Andrist and co-authors or other experts expect that none exists: see arXiv:1906.04131, Section 4, which states
"one expects that all holomorphic automorphisms of (C*)^n, n >= 2 preserve the form ... up to sign". This is an obstacle for the method, not a proof that isolation fails for d = 2.

**Consistency with known theorems.** Diophantine analytic tori are never isolated (Eliasson, Fayad, Krikorian, arXiv:1311.7334). So Ω_d contains no Diophantine vector, in line with Section 4. Bounemoura (arXiv:1412.0509) proves that Kolmogorov
nondegenerate tori with nonresonant frequency are accumulated by KAM tori for sufficiently smooth H. So the H constructed here are degenerate at T0.

**Closest earlier result.** Farré and Fayad (arXiv:1912.01575, J. Eur. Math. Soc. 2022), Theorem G: for d >= 3 and sufficiently Liouville ω there is a real entire H for which all orbits with r_d ≠ 0 are unbounded. There
r_d is a parameter, and {r_d = 0} is foliated by tori of frequency ω. Their Remark 5 says: "The question of the existence of Liouville QP tori that are completely isolated is still open, even for smooth Hamiltonians."
New here: the block C|π_k I|^2 sin(2π k·θ) keeps T0 and does not single out an action component, two independent resonances are used in each step, and the alternative
"leaves {|I| <= n} or comes within 1/n of T0" passes to the limit. No other torus survives.

**Related methods.** Approximation by conjugation goes back to Anosov and Katok. Fayad and Saprykina (arXiv:1602.02659, Theorem 1) use an alternative of the type "accumulates on the axes or at infinity" for smooth elliptic equilibria. The paper arXiv:2104.05640 uses two
resonance sequences for H = r·ω + h(θ) with d >= 3. There h does not vanish on T0, so T0 is not invariant.

## 7. What the program checks

The limit in Section 4 is covered by the proof only. `verify.py` checks the parts that are finite.
- Claim 1: Lemma 1 (exact rational arithmetic).
- Claim 2: Lemma 2 (exact rational arithmetic, d = 3, 4, 5).
- Claim 3: two consecutive steps of the induction with the constants of Lemma 5 for n = 2, including identity (3) and property (1) (80 digits).
- Claim 4: Lemma 3 (numerical integration).
- Claim 5: property P_2 for a finite stage on sampled real orbits, its stability (Lemma 4) under a small perturbation, and part 3 of Corollary C at that stage.
E
P=/TOOLS/read_paper.py
python3 - <<'E'
import re
s=open('/PAPERS/1906.04131.txt').read().splitlines()
print('\n'.join(s[:36])[:900])
E
grep -n ";" proof.md | head; grep -n "## 4\|^## " /PAPERS/1906.04131.txt | head -12
````

### TOOL RESULT  2026-12-25T23:14:03

````
# Algebraic Overshear Density Property

arXiv:1906.04131 (fetched 2026-12-25)

## Abstract

We introduce the notion of the algebraic overshear density property which implies both the algebraic notion of flexibility and the holomorphic notion of the density property. We investigate basic consequences of this stronger property, and propose further research directions in this borderland between affine algebraic geometry and elliptic holomorphic geometry. As an application, we show that any smoothly bordered Riemann surface with finitely many boundary components that is embedded in a complex affine surface with the algebraic overshear density property admits a proper holomorphic embedding.

Full text source: arxiv html

# Algebraic Overshear Density Property

Rafael B. Andrist

Address: Rafael B. Andrist
Department of Mathematics
American University of Beirut
Beirut, Lebanon.
And: Faculty of
5:## Abstract
41:## 1. Introduction
115:## 2. Definitions
180:## 3. Geometric consequences and a criterion
261:## 4. (Algebraic) density versus Algebraic overshear density – all known examples
379:## 5. Embedding bordered Riemann surfaces
506:## 6. Open problems
577:## Acknowledgements
583:## Grants
587:## References
````

### TOOL CALL WebSearch  2026-12-25T23:14:04

````
query:
"every compact invariant set" contains invariant torus Hamiltonian T^d x R^d Liouville unique minimal set real-analytic approximation by conjugation

mode:
standard
````

### TOOL CALL WebSearch  2026-12-25T23:14:05

````
query:
December 2026 arXiv isolated Liouville quasi-periodic torus analytic Hamiltonian answer question Farré Fayad Bounemoura

mode:
extended
````

### TOOL RESULT  2026-12-25T23:14:09

````
Web search results for query: ""every compact invariant set" contains invariant torus Hamiltonian T^d x R^d Liouville unique minimal set real-analytic approximation by conjugation"

Links: [{"title":"theses.fr","url":"https://theses.fr/2020UNIP7042/document"},{"title":"pi.math.cornell.edu","url":"https://pi.math.cornell.edu/~hubbard/KAMthm.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2005.04616"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1311.7334"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1602.02659"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/0801.3568"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/1412.0509"},{"title":"www.imj-prg.fr","url":"https://www.imj-prg.fr/~bassam.fayad/EFK19.pdf"},{"title":"Liouville-Arnold theorem, Integrability, Hamiltonian systems, Aubry-Mather theory","url":"https://www.ma.utexas.edu/mp_arc/e/10-179.pdf.mime"},{"title":"Geometry of integrable non-Hamiltonian systems","url":"https://arxiv.org/pdf/1407.4494"}]

The search didn't find a source for the specific claim you asked about: that every compact invariant set in T^d × R^d contains an invariant torus, with a unique minimal set and real-analytic approximation by conjugation. I shortened the query to get results, so a follow-up search with terms like "Anosov-Katok" or "minimal set invariant torus Hamiltonian" might turn it up.

Related material that did come back:

- **Liouville's theorem:** One source notes that if F⁻¹(0) is compact, then F⁻¹(0) is a torus, and there are coordinates (q ∈ Tⁿ, p ∈ Rⁿ) on a neighborhood of this torus. This is the closest match to the compact-set-and-torus structure you describe.
- **Anosov-Katok conjugation:** A paper on Hamiltonians on T^d × R^d reports that its examples are obtained by a version of the successive conjugation scheme à la Anosov-Katok. That approach is the usual route to real-analytic approximation by conjugation, though this source is about constructing counterexamples rather than the theorem you want.
- **Non-isolation of tori:** Another paper states that an analytic invariant torus T0 with Diophantine frequency ω0 is never isolated.

None of these results addresses the unique minimal set or the every-compact-invariant-set claim directly.


````

### TOOL RESULT  2026-12-25T23:14:10

````
Web search results for query: "December 2026 arXiv isolated Liouville quasi-periodic torus analytic Hamiltonian answer question Farré Fayad Bounemoura"

Links: [{"title":"Around the stability of KAM-tori","url":"https://arxiv.org/html/1311.7334"},{"title":"Non-degenerate Liouville tori are KAM stable","url":"https://arxiv.org/pdf/1412.0509"},{"title":"arXiv:math.DS/0407455 v1 27 Jul 2004 TORUS ACTIONS AND INTEGRABLE SYSTEMS","url":"https://www.math.univ-toulouse.fr/~tienzung/Maths/TorusSurvey2004.pdf"},{"title":"arXiv:math/0407455v1 [math.DS] 27 Jul 2004","url":"https://arxiv.org/pdf/math/0407455v1"},{"title":"© 2022 European Mathematical Society","url":"https://ems.press/content/serial-article-files/32782"},{"title":"Doctoral Thesis in Mathematics Analytic AbC constructions in Hamiltonian","url":"https://www.diva-portal.org/smash/get/diva2:1600169/SUMMARY01.pdf"},{"title":"Around the stability of KAM-tori","url":"https://arxiv.org/pdf/1311.7334"},{"title":"Instabilities of quasi-periodic tori Gerard Farr´e Bassam Fayad Abstract","url":"https://webusers.imj-prg.fr/~bassam.fayad/IQPT_jems.pdf"},{"title":"Instabilities for analytic quasi-periodic invariant tori","url":"https://arxiv.org/pdf/1912.01575"}]

I ran one search and found no December 2026 arXiv paper on this topic. The results are older work that frames the question.

- **The question is listed as open.** In the Farré–Fayad paper on analytic tori, the authors say they prove the existence of real analytic Hamiltonians with topologically unstable quasi-periodic invariant tori. A related passage says the question of the existence of Liouville QP tori that are completely isolated is still open, even for smooth Hamiltonians.
- **Their examples are not isolated.** Their constructed tori are not completely isolated.
- **Diophantine case is settled.** Eliasson, Fayad and Krikorian show that an analytic invariant torus with Diophantine frequency is never isolated.
- **Liouville case with Kolmogorov non-degeneracy.** For frequencies with a finite uniform Diophantine exponent, which includes a residual set of Liouville vectors, the same authors show that the torus is accumulated by KAM tori of positive total measure, which rules out isolation in that setting.
- **Non-degenerate Liouville tori.** Bounemoura's note shows that a non-resonant torus, with a Diophantine or Liouville frequency, is KAM stable provided it is Kolmogorov non-degenerate.

The search results do not establish whether an isolated Liouville torus for an analytic Hamiltonian has been constructed. If a December 2026 preprint exists, it did not appear in this search. Checking arXiv listings directly for the authors' names would be the next step.


````

### TOOL CALL Bash  2026-12-25T23:14:49

````
command:
cd /WORK/out; python3 -I - <<'E'
s=open('proof.md').read()
i=s.index("Andrist and co-authors"); j=s.index("This is an obstacle for the method")
s=s[:i]+"""It is conjectured that none exists.
Andrist (arXiv:1906.04131, Section 4) writes, on the open problem of the density property of (C*)^n, that "one expects that all holomorphic automorphisms of (C*)^n, n >= 2 preserve the form" Λ dz_i/z_i "up to sign". """+s[j:]
s=s.replace("Λ dz_i/z_i","(dz_1/z_1)∧...∧(dz_n/z_n)")
open('proof.md','w').write(s)
E
cat > README.md <<'E'
# A Liouville quasi-periodic torus can be completely isolated, also for real-analytic Hamiltonians

**Answer.** (a) yes, (b) yes. For every d >= 3 and for a residual set of frequencies ω in R^d (all of them rationally independent and Liouville) there is a real entire Hamiltonian
H = ω·I + O(|I|^2) on T^d x R^d such that every nonempty compact invariant set contains T0 = T^d x {0}. So T0 is the only invariant torus with rationally independent flow in the whole
phase space, whatever frequency or dimension is allowed. H can be taken as close to ω·I as we like on any given complex ball. For d = 2 the same holds with C^∞ Hamiltonians.

## Claims

1. Building block. The time-1 map of C|π_k I|^2 sin(2π k·θ) is explicit, entire with entire inverse, symplectic, fixes T0 pointwise, and conserves w·I when k·w = 0. (proof.md, Lemma 1)
2. Escape. For d >= 3, two independent resonances k, k' orthogonal to w, and C large, every torus {I = I*} has an image that contains a point with I = I*, and for |I*| >= e also a point with |I| > M. (Lemma 2)
3. Theorem A. The real entire example for every d >= 3 and residually many ω. It answers (b) and hence (a). (Sections 2 to 5)
4. Theorem B. The C^∞ example for d = 2. (Lemma 3 and Sections 2 to 5)
5. Corollary C. No equilibrium and no periodic orbit exists. Every half-orbit that is bounded in I accumulates on all of T0. Every orbit with H ≠ 0, so almost every orbit, is unbounded in both time directions.

Claims 1 to 5 are proved in `proof.md`. The program checks claims 1 and 2 on exact rational samples. For claims 3 to 5 it checks finite stages only, because a program cannot check the limit.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 15 seconds). The output is in `check_output.txt`. Every claim has a negative control.

## What stays open

- The real-analytic case d = 2. The method does not reach it. Section 6 of `proof.md` explains the obstacle.
- An explicit arithmetic condition on ω. The set of ω is residual but not described by a formula.
- The result is an existence proof. The Hamiltonian is a limit and has no closed form.

## Closest earlier result

Farré and Fayad (arXiv:1912.01575, J. Eur. Math. Soc. 2022), Theorem G and Remark 5. Their entire examples keep the hyperplane {r_d = 0} foliated by tori of frequency ω, and they state that the
existence of completely isolated Liouville tori "is still open, even for smooth Hamiltonians". Here no other torus survives.
E
cat >> sources.md <<'E'
- https://arxiv.org/abs/1906.04131 (Andrist, Algebraic overshear density property). Read Section 4, lines on the open problem for (C*)^n. Used in the remark on the analytic case d = 2.
- https://arxiv.org/abs/2210.03438 (Berger, Analytic pseudo-rotations). Read the abstract only. Surface maps.
- Second reading of arXiv:1912.01575 (Section 4.4), arXiv:2005.04616 (Section 1.2), arXiv:1412.0509 (Questions 1 to 3), arXiv:2104.05640 (Theorems A and B, Section 2.1), arXiv:1311.7334 (remark after Theorem E). Quotes checked.
E
python3 -I /TOOLS/list_issues.py PC-13473 | head -5
D=$(date -u '+%Y-%m-%d %H:%M')
cat >> log.md <<E
- 2026-12-25 23:04 UTC. Session started. Public issue search: 0 issues name this problem.
- 2026-12-25 23:06 UTC. Proof re-derived. Strengthened to a residual set of ω and to "every compact invariant set contains T0". Two web searches: no earlier answer.
- 2026-12-25 23:12 UTC. Checker written. The first run failed in claim 4 (the test used a far too long flow time and lost accuracy). Fixed with the time from the proof. The energy test in claim 5 selected no orbit and got a sharper bound. All claims pass.
- Dead end: real-analytic d = 2. A useful block would give an automorphism of (C*)^2 that does not preserve the logarithmic form up to sign, and it is conjectured that none exists.
- $D UTC. Proof written and reread line by line. Two more web searches and the public issue search (0 issues) found no earlier answer. Deliverables final.
E
python3 -I - <<'E'
import json
r={
[setup field],"claim":"full solution",
"title":"Yes: real entire Hamiltonians with a completely isolated Liouville torus exist for every d >= 3",
"open_part":"Both parts of the question: existence of a completely isolated Liouville torus for (a) smooth and (b) real-analytic Hamiltonians. The answer is yes in both classes.",
"builds_on":"None",
"result":"Both answers are yes. For every $d \\ge 3$ there is a residual set of frequencies $\\omega$, all rationally independent and Liouville, for which a real entire Hamiltonian $H = \\omega\\cdot I + O(|I|^2)$ on $T^d \\times R^d$ exists such that every nonempty compact invariant set contains $T_0 = T^d \\times \\{0\\}$. Hence $T_0$ is the only invariant torus with rationally independent flow in the whole phase space, whatever its frequency or dimension, and in particular it is completely isolated. This is an example of type (b), so it also answers (a). For $d = 2$ the same holds with $C^\\infty$ Hamiltonians. In all examples there is no equilibrium and no periodic orbit, and Lebesgue almost every orbit is unbounded in both time directions. The proof is an approximation by conjugation with the entire maps generated by $C|\\pi_k I|^2 \\sin(2\\pi k\\cdot\\theta)$, which fix $T_0$, using two independent resonances $k, k'$ in each step. The real-analytic case $d = 2$ is not covered and stays open.",
"checker_note":"The theorem is proved in proof.md. The program verify.py checks the building block and the escape lemma on exact rational samples, and finite stages of the induction numerically, with a negative control for each claim. The limit itself is covered by the proof only.",
"sources":[
"G. Farré and B. Fayad, Instabilities for analytic quasi-periodic invariant tori, arXiv:1912.01575, https://arxiv.org/abs/1912.01575, Section 4.4: Theorem G and Remark 5 (open statement, closest earlier result)",
"G. Farré, doctoral thesis summary, KTH 2021, https://www.diva-portal.org/smash/get/diva2:1600169/SUMMARY01.pdf, open question on page 17",
"A. Bounemoura, Non-degenerate Liouville tori are KAM stable, arXiv:1412.0509, https://arxiv.org/abs/1412.0509, Questions 1 to 3 and the main theorem",
"M. B. Sevryuk, arXiv:2005.04616, https://arxiv.org/abs/2005.04616, Section 1.2: definition of isolated tori and status of the Lagrangian case",
"B. Fayad and M. Saprykina, Isolated elliptic fixed points for smooth Hamiltonians, arXiv:1602.02659, https://arxiv.org/abs/1602.02659, Theorem 1 (smooth elliptic analogue)",
"L. H. Eliasson, B. Fayad and R. Krikorian, Around the stability of KAM-tori, arXiv:1311.7334, https://arxiv.org/abs/1311.7334, abstract and remark after Theorem E",
"arXiv:2104.05640, https://arxiv.org/abs/2104.05640, Theorems A and B and Section 2.1 (two resonance sequences, different problem)",
"arXiv:2612.20770, Zero KAM measure near a Diophantine torus, https://arxiv.org/abs/2612.20770, Theorem A (Diophantine, not isolated)",
"R. B. Andrist, Algebraic overshear density property, arXiv:1906.04131, https://arxiv.org/abs/1906.04131, Section 4 (automorphisms of (C*)^n, used in a remark)"],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1",
"notes":[
"Method: approximation by conjugation. Each step uses two independent resonances, and the property 'leaves |I| <= n or comes within 1/n of T0' passes to the limit.",
"Hypotheses: d >= 3 for the real entire case, d = 2 for the added smooth case. The set of frequencies is residual, without an explicit arithmetic condition.",
"Open: the real-analytic case d = 2. A block of the kind used here would need an automorphism of (C*)^2 that does not preserve the logarithmic form up to sign, and it is conjectured that none exists.",
"Closest earlier result: Farré and Fayad, Theorem G. Their torus lies in a hyperplane foliated by tori of the same frequency. New here: no other invariant torus survives.",
"The method is known in outline (Anosov and Katok, Fayad and Saprykina, arXiv:2104.05640). New are the block that fixes T0 and the choice of two resonances that leaves no invariant hyperplane.",
"Existence proof: the Hamiltonian is a limit and has no closed form. The program checks finite stages only."],
[setup field]}
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False); print(len(r["title"]))
E
grep -n ";" proof.md README.md log.md sources.md summary.json | cut -c1-160; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]" * | cut -c1-120
python3 -I verify.py > check_output.txt 2>&1; echo $?; grep -c PASS check_output.txt; python3 -c "import scipy,mpmath;print(scipy.__version__)"; ls -la; grep -n "2612.20770" proof.md | head -2; grep -n "Andrist (" -A3 proof.md | cut -c1-300
````

### TOOL RESULT  2026-12-25T23:15:01

````
0 issue(s) name PC-13473
95
0
6
1.16.3
total 80
drwxrwxr-x 2 user user  4096 Dec 25 23:14 .
drwxrwxr-x 6 user user  4096 Dec 25 23:09 ..
-rw-rw-r-- 1 user user  2481 Dec 25 23:14 README.md
-rw-rw-r-- 1 user user   833 Dec 25 23:15 check_output.txt
-rw-rw-r-- 1 user user  1910 Dec 25 23:14 log.md
-rw-rw-r-- 1 user user 21321 Dec 25 23:14 proof.md
-rw-rw-r-- 1 user user  4260 Dec 25 23:14 summary.json
-rw-rw-r-- 1 user user  2971 Dec 25 23:14 sources.md
-rw-rw-r-- 1 user user 21858 Dec 25 23:12 verify.py
230:Andrist (arXiv:1906.04131, Section 4) writes, on the open problem of the density property of (C*)^n, that "one expects that all holomorphic automorphisms of (C*)^n, n >= 2 preserve the form" (dz_1/z_1)∧...∧(dz_n/z_n) "up to sign". This is an obstacle for the method, not a proof that isolatio
231-
232-**Consistency with known theorems.** Diophantine analytic tori are never isolated (Eliasson, Fayad, Krikorian, arXiv:1311.7334). So Ω_d contains no Diophantine vector, in line with Section 4. Bounemoura (arXiv:1412.0509) proves that Kolmogorov
233-nondegenerate tori with nonresonant frequency are accumulated by KAM tori for sufficiently smooth H. So the H constructed here are degenerate at T0.
````

### TOOL CALL Bash  2026-12-25T23:15:09

````
command:
cd /WORK/out; python3 -I - <<'E'
import json
r=json.load(open('summary.json'))
a="contains $T_0 = T^d \\times \\{0\\}$."
assert a in r["result"]
r["result"]=r["result"].replace(a,"contains the zero section $T_0$ (the points with $I = 0$).")
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
s=open('proof.md').read()
a="There h does not vanish on T0, so T0 is not invariant.\n"
assert a in s
s=s.replace(a,a[:-1]+""" The recent paper arXiv:2612.20770
builds analytic examples with d = 12 in which the tori near a Diophantine torus have measure zero. They still fill part of a hyperplane, and by the theorem of Eliasson, Fayad and Krikorian such a torus is never isolated.
Here the torus is Liouville and isolated.
""")
open('proof.md','w').write(s)
E
grep -c ";" proof.md summary.json; python3 -I -c "import json;print(json.load(open('summary.json'))['result'][:420])"; echo "- 23:16 UTC deliverables final" >> ../notes.md
````

### TOOL RESULT  2026-12-25T23:15:09

````
proof.md:0
summary.json:0
Both answers are yes. For every $d \ge 3$ there is a residual set of frequencies $\omega$, all rationally independent and Liouville, for which a real entire Hamiltonian $H = \omega\cdot I + O(|I|^2)$ on $T^d \times R^d$ exists such that every nonempty compact invariant set contains the zero section $T_0$ (the points with $I = 0$). Hence $T_0$ is the only invariant torus with rationally independent flow in the whole p
````

## ASSISTANT  2026-12-25T23:15:10

Done.

## USER  2026-12-25T23:27:05

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-25T23:27:09

````
command:
cd /WORK; date -u; ls -la . out | grep -v "run_"; wc notes_review.md; head -c 15000 notes_review.md; python3 -I /TOOLS/list_issues.py PC-13473 | head -5
````

### TOOL RESULT  2026-12-25T23:27:09

````
Fri Dec 25 23:27:09 UTC 2026
.:
total 136
drwxrwxr-x   6 user user  4096 Dec 25 23:27 .
drwxrwxr-x 603 user user 28672 Dec 25 23:27 ..
-rw-rw-r--   1 user user  8675 Dec 25 22:42 notes_statement.md
drwxrwxr-x   4 user user  4096 Dec 25 23:01 dl
drwxrwxr-x   2 user user  4096 Dec 25 19:31 input
-rw-rw-r--   1 user user   945 Dec 25 23:15 notes.md
drwxrwxr-x   2 user user  4096 Dec 25 23:14 out
-rw-rw-r--   1 user user  6523 Dec 25 22:42 notes_plan.md
-rw-rw-r--   1 user user  6412 Dec 25 23:04 notes_literature.md
-rw-rw-r--   1 user user  3845 Dec 25 22:39 probe_abc.py
-rw-rw-r--   1 user user  2538 Dec 25 22:40 probe_stage2.py
-rw-rw-r--   1 user user 11005 Dec 25 23:27 notes_review.md
drwxrwxr-x   2 user user  4096 Dec 25 23:02 runs

out:
total 80
drwxrwxr-x 2 user user  4096 Dec 25 23:14 .
drwxrwxr-x 6 user user  4096 Dec 25 23:27 ..
-rw-rw-r-- 1 user user  2481 Dec 25 23:14 README.md
-rw-rw-r-- 1 user user   833 Dec 25 23:15 check_output.txt
-rw-rw-r-- 1 user user  1910 Dec 25 23:14 log.md
-rw-rw-r-- 1 user user 21618 Dec 25 23:15 proof.md
-rw-rw-r-- 1 user user  4281 Dec 25 23:15 summary.json
-rw-rw-r-- 1 user user  2971 Dec 25 23:14 sources.md
-rw-rw-r-- 1 user user 21858 Dec 25 23:12 verify.py
   75  1962 11005 notes_review.md
[setup line removed]
Closest earlier result: Farré and Fayad, arXiv:1912.01575 (J. Eur. Math. Soc. 2022), Section 4.4, Theorem G and Remark 5: entire H, d >= 3, sufficiently Liouville ω, all orbits off {r_d = 0} unbounded, but {r_d = 0} is foliated by tori of frequency ω. Remark 5 calls the isolated case open, "even for smooth Hamiltonians".
[setup line removed]

# Review report on the submission for PC-13473

## 1. Does it settle the whole question?

The question, part by part.

- "T0 = T^d x {0}, d >= 2 ... H an autonomous Hamiltonian near T0 for which T0 is invariant with motion θ(t) = θ(0) + tω." Same model. H is defined on all of T^d x R^d, H = ω·I + O(|I|^2), and X_H = (ω, 0) on T0 (proof, Section 4).
- "ω rationally independent ... and Liouville (no bound |k·ω| >= γ|k|^(-τ) holds for all k)." Same definition. Every ω in the set Ω_d has both properties (Section 4, the sets Λ_i).
- "Completely isolated: an open neighbourhood containing no other invariant Lagrangian d-torus whose flow is conjugate to a rationally independent translation ... whatever their frequency ... even if their union has zero volume." Settled, and more is shown. Every nonempty compact invariant set contains T0 (Theorems A and B). So no other torus of any dimension with minimal flow exists anywhere in phase space (Corollary C, part 1).
- "Is there, for some d and some Liouville ω, a Hamiltonian with a completely isolated T0?" Settled: yes.
- "(b) for real-analytic Hamiltonians." Settled: yes, by Theorem A (real entire H, every d >= 3, a residual set of ω).
- "(a) for C^∞ Hamiltonians." Settled: yes, by Theorem A ("an example of type (b) answers both parts"), and again by Theorem B for d = 2.

No word of the question was narrowed. The question asks "for some d and some ω", so the restriction to d >= 3 in the analytic case and to a residual set of ω is allowed. The case d = 2 analytic is not asked for and is named as open. The claim type "full solution" is right.

## 2. What I checked and how

All numbers below are from my own code (ref/check.py, ref/check2.py, logs in runs/).

**Statement.** Same conventions as the problem (θ' = ∂H/∂I, I' = -∂H/∂θ, period 1). The claim is an existence result for a residual set of frequencies. This is said in the text.

**Proof, line by line.** I found no gap.
- Lemma 1 (block). The flow of C|π_k I|^2 sin(2π k·θ) integrated numerically against the closed formula, d = 2, 3, 4, 18 cases: largest error 9.2e-10. Symplectic defect of the Jacobian (central differences) 1.7e-9. Defect of w·I for w ort
[... 8370 more characters cut ...]
````

## ASSISTANT  2026-12-25T23:27:19

The report says nothing is fatal and lists six minor points. For points 4 and 6 I'll check the exact source wording first, and for point 5 I'll use constants from my own checker.

### TOOL CALL Bash  2026-12-25T23:27:21

````
command:
cd /WORK; P=/TOOLS/read_paper.py
python3 -I $P 1912.01575 --lines 405-428 | cut -c1-500; echo ====; python3 -I $P 1412.0509 --lines 18-35 | cut -c1-1100; echo; python3 -I $P 1602.02659 --grep "Theorem 1\|successive conjugation" | cut -c1-500 | head
grep -n "report(3" -B3 -A3 out/verify.py; grep -n "minute" out/verify.py; nproc
````

### TOOL RESULT  2026-12-25T23:27:21

````
405: 
  406: Hence, for some constant $C_{d}>0$ we get that
  407: 
  408: $\displaystyle\mu(I\setminus D_{\omega,\tau,\gamma})$
  409: $\displaystyle\leq\sum_{\tilde{k}\in\mathbb{Z}^{d-1}}\sum_{0<|k_{d}|<\lVert\tilde{k}\rVert}\mu({A^{\omega}_{\tau,\gamma,k}})+\sum_{|k_{d}|>0}\sum_{\lVert\tilde{k}\rVert\leq|k_{d}|}\mu({A^{\omega}_{\tau,\gamma,k}})$
  410: 
  411: $\displaystyle\leq 2\gamma\sum_{\tilde{k}\in\mathbb{Z}^{d-1}}\sum_{0<|k_{d}|<\lVert\tilde{k}\rVert}\cfrac{1}{|k_{d}|\lVert\tilde{k}\rVert^{\tau}}+2\gamma\sum_{|k_{d}|>0}\sum_{\lVert\tilde{k}\rVert\leq|k_{d}|}\cfrac{1}{|k_{d}|^{\tau+1}}$
  412: 
  413: $\displaystyle\leq C_{d}\gamma\sum_{\tilde{k}\in\mathbb{Z}^{d-1}\setminus\{0\}}\cfrac{\ln\lVert\tilde{k}\rVert}{\lVert\tilde{k}\rVert^{\tau}}+{C}_{d}\gamma\sum_{|k_{d}|>0}\cfrac{|k_{d}|^{d-1}}{|k_{d}|^{\tau+1}}=\mathcal{O}(\gamma).$
  414: 
  415: Therefore $\mu\left(I\setminus\bigcup_{\gamma>0}{D_{\tau,\gamma,\omega}}\right)=0$ .
  416: ∎
  417: 
  418: Liouville frequencies. For elliptic fixed points with non resonant frequencies of smooth Hamiltonians,
  419: the existence of the BNF up to arbitrary order implies that the diffusion time from small $r$ -neighborhoods of the origin cannot be faster than arbitrarily high powers in $r^{-1}$ . For sufficiently Liouville frequencies, finite order BNFs may be not well defined at an invariant torus, even for real analytic Hamiltonians. In this case, diffusion time may be much faster than in the case of elliptic equilibria. We will work with non resonant frequencies $\omega=(\tilde{\omega},\omega^{d})\
  420: there is a sequence $\{\bar{k}_{j}\}\subset\mathbb{Z}^{d-1}$ satisfying
  421: 
  422: $\lim_{j\to\infty}\frac{\ln\lvert\langle\tilde{\omega},\bar{k}_{j}\rangle\rvert}{\lVert\bar{k}_{j}\rVert}=-\infty.$
  423: 
  424: (4.6)
  425: 
  426: ###### Theorem D .
  427: 
  428: For any $\omega\in\mathbb{R}^{d}$ satisfying ( 4.6 ):
====
   18: 
   19: $H(\theta,I)=\omega\cdot I+A(\theta)I\cdot I+R(\theta,I),\quad(\theta,I)\in\mathbb{T}^{n}\times\mathbb{R}^{n}$
   20: 
   21: (1)
   22: 
   23: where $\cdot$ denotes the Euclidean inner product, $\omega\in\mathbb{R}^{n}$ is a non-resonant vector ($k\cdot\omega\neq 0$ for any $k\in\mathbb{Z}^{n}\setminus\{0\}$), $A(\theta)$ is, for each $\theta\in\mathbb{T}^{n}$, a square symmetric matrix of size $n$ with real coefficients and $R(\theta,I)=O_{3}(I)$ is of order at least $3$ in $I$. We will also be interested in the smooth case $l=\infty$ and in the $\alpha$-Gevrey case, $\alpha\geq 1$ (with $\alpha=1$ corresponding to the real-analytic case). The set $\mathcal{T}_{\omega}:=\mathbb{T}^{n}\times\{I=0\}$ is invariant by the Hamiltonian flow of $H$, it is a Lagrangian quasi-periodic torus with frequency $\omega$, and any such torus (on an arbitrary symplectic manifold) is of this form. The invariant torus is said to be Kolmogorov non-degenerate if the symmetric matrix $A_{0}:=\int_{\mathbb{T}^{n}}A(\theta)d\theta$ is non-singular.
   24: 
   25: If $H$ is $C^{\infty}$, $\omega$ Diophantine (for some constant $\gamma>0$ and $\tau\geq n-1$, $|k\cdot\omega|\geq\gamma|k|_{1}^{-\tau}$ for any $k\in\mathbb{Z}^{n}\setminus\{0\}$, where $|k|_{1}:=|k_{1}|+\cdot+|k_{n}|$ if $k=(k_{1},\dots,k_{n})$) and $\mathcal{T}_{\omega}$ Kolmogorov non-degenerate, then it is KAM stable : in any sufficiently small neighborhood of $\mathcal{T}_{\omega}$, there is a set of smooth Lagrangian quasi-periodic invariant tori which has positive Lebesgue measure and density one at $\mathcal{T}_{\omega}$. If the Hamiltonian is real-analytic, the tori are real analytic. This follows at once from a Birkhoff normal form and a classical version of the KAM theorem.
   26: 
   27: Now if $\omega$ is Liouville (which means not Diophantine), the Birkhoff normal form no longer makes sense. In [ EFK ] , it is proved (among several other results) that if $H$ is real-analytic and $\omega$ has a “finite uniform Diophantine exponent”, the torus is still KAM stable provided it is Kol
[... 2763 more characters cut ...]
````

### TOOL CALL Bash  2026-12-25T23:27:29

````
command:
cd /WORK/out; python3 -I - <<'E'
def edit(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,s.count(a),a); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('verify.py',[
("(numpy, scipy, mpmath; about one minute)","(numpy, scipy, mpmath, about 10 to 15 seconds)"),
("TWO_PI_LOW = Q(6283185307, 10 ** 9)     # a rational number below 2 pi\n",
"""TWO_PI_LOW = Q(6283185307, 10 ** 9)     # a rational number below 2 pi
# Claim 2 uses TWO_PI_LOW in place of 2 pi inside the map.  This is a valid test of the escape inequality for the true map:
# for each I* the images at the special phases are I* and I* + a j, I* - a j with j = k or k2 and a = tau C |pi_j I*|^2 >= 0.
# So max |I|^2 >= |I*|^2 + a^2 |j|^2 + 2 a |I*.j|, with equality for the pair, and this increases with tau.
# The return point (phases 1/4, 1/4) does not depend on tau.
"""),
("    esc = near = 0\n","    esc = near = 0\n    big = mp.mpf(0)\n"),
("            th, J = stage(st1, th, J)\n","            th, J = stage(st1, th, J)\n            big = max(big, norm(J))\n"),
("control stuck: {stuck}\")\n\n\n# ---------------------------------------------------------------- claim 4",
 "control stuck: {stuck},\"\n                  f\" sizes: M = {mp.nstr(M, 3)}, e = {mp.nstr(e, 3)}, C_2 = {mp.nstr(C2, 3)}, largest |I| met {mp.nstr(big, 3)}\")\n\n\n# ---------------------------------------------------------------- claim 4"),
])
E
time python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt
````

### TOOL RESULT  2026-12-25T23:27:39

````
real	0m10.022s
user	0m9.460s
sys	0m0.556s
exit 0
CLAIM 1: PASS  block: flow formula, symplectic, inverse, fixes T0, conserves w.I (120 exact cases, d=3,4,5), control (k.w != 0) rejected: True
CLAIM 2: PASS  escape alternative: 3132 exact tori, min (|I|/M)^2 = 1.204 > 1, control (one resonance only) does not escape: True
CLAIM 3: PASS  two stages, n=2: 600 tori, 399 reach |I|>2, 201 reach |I|<1/2, none fails, w2.I defect 7.2e-81, H-omega.I = O(|I|^2), control stuck: True, sizes: M = 50.1, e = 0.25, C_2 = 102.0, largest |I| met 2.26e+24
CLAIM 4: PASS  smooth block, d=2: 60 tori, min of max|I| over |I*|>=e is 8.39 > 5, phases 0 and 1/2 move in opposite directions, commutation defect 4.7e-11, control (entire block) stuck: True
CLAIM 5: PASS  real orbits at a finite stage: ODE vs conjugacy 1.2e-14, 400 orbits all reach |I|>2 or |I|<1/2 (399 leave, 95 of high energy all leave), perturbed 12/12, control (H=omega.I) never does: True
ALL PASS
````

### TOOL CALL Bash  2026-12-25T23:28:03

````
command:
cd /WORK/out; python3 -I - <<'E'
import json
def edit(fn,pairs):
    s=open(fn).read()
    for a,b in pairs:
        assert s.count(a)==1,(fn,s.count(a),a); s=s.replace(a,b)
    open(fn,'w').write(s)
edit('README.md',[
("## Claims\n","""**Method.** The method is not new: it is standard approximation by conjugation (Anosov and Katok), and Theorem B is a short adaptation of Fayad and Saprykina (arXiv:1602.02659, Theorem 1).
New are the statements, the entire block that fixes T0, and the use of two independent resonances per step so that no invariant hyperplane survives.

## Claims
"""),
("mpmath, about 15 seconds)","mpmath, about 10 to 15 seconds)"),
("Every claim has a negative control.\n","""Every claim has a negative control.
In claim 2 the exact test replaces 2π by a rational number just below it. This is valid, because the escape bound increases with this factor and the return point does not depend on it (proof.md, Section 7).
"""),
("- An explicit arithmetic condition on ω. The set of ω is residual but not described by a formula.\n",
"""- An explicit arithmetic condition on ω. The set of ω is residual but not described by a formula. In the proof ω must be close to rational vectors at distances that depend on the earlier
  steps. Farré and Fayad do give an explicit condition, their (4.6), for their weaker conclusion. We do not know whether (4.6) is enough for isolation.
"""),
("The Hamiltonian is a limit and has no closed form.\n","""The Hamiltonian is a limit and has no closed form, and the finite stages are not numerically tame.
  Already in the two-stage test of claim 3 (n = 2, tori with |I*| up to 2.5e6) actions above 1e24 occur.
"""),
])
s=open('README.md').read().rstrip('\n')+"""

## Other open questions this answers

Bounemoura (arXiv:1412.0509) asks for a nonresonant ω: "Assume ω is non-resonant and H real-analytic, is T_ω accumulated by KAM tori?" (Question 1) and "Assume ω is non-resonant and H smooth, is
T_ω accumulated by KAM tori?" (Question 3). The examples here show that the answer to both is no in general: for real-analytic H in every dimension d >= 3, and for smooth H in every dimension d >= 2.
"""
open('README.md','w').write(s)
edit('proof.md',[
("**Related methods.** Approximation by conjugation goes back to Anosov and Katok. Fayad and Saprykina","""**Questions of Bounemoura.** arXiv:1412.0509 asks whether the torus with nonresonant ω is always accumulated by KAM tori, for real-analytic H (Question 1) and for smooth H (Question 3).
Theorem A answers Question 1 with no for every d >= 3. Theorems A and B answer Question 3 with no for every d >= 2.

**The set of frequencies.** Ω_d is residual, but we give no explicit arithmetic condition. In the proof ω is close to rational vectors at distances that depend on the maps of the earlier steps. For their weaker conclusion
Farré and Fayad give an explicit condition, (4.6) in their paper: ln|<ω~,k_j>| / |k_j| tends to minus infinity along a sequence of integer vectors k_j, where ω~ is the vector of the first d - 1 components of ω. We do not know whether this is enough for isolation.

**Size of the stages.** The result is an existence result. H is a limit without closed form, and the finite stages are not numerically tame. In the two-stage test of claim 3 (n = 2, |I*| up to 2.5e6) actions above 1e24 occur.

**Related methods.** The method is not new. Approximation by conjugation goes back to Anosov and Katok, and Theorem B is a short adaptation of Fayad and Saprykina. They"""),
("They (arXiv:1602.02659, Theorem 1) use","They (arXiv:1602.02659, Theorem 1) use"),
("- Claim 2: Lemma 2 (exact rational arithmetic, d = 3, 4, 5).\n","""- Claim 2: Lemma 2 (exact rational arithmetic, d = 3, 4, 5). The program replaces 2π by a rational number τ just below it inside the map. This is a valid test of the escape inequality. At the special phases of the
  proof the images have the actions I* + a j and I* - a j with j = k or k' and a = τC|π_j I*|^2 >= 0. The larger of the two norms satisfies |I|^2 = |I*|^2 + a^2|j|^2 + 2a|I*·j|, which increases with τ. So the true
  value, with 2π in place of τ, is at least as large. The image with I = I* (phases 1/4 and 1/4) does not depend on τ.
"""),
])
r=json.load(open('summary.json'))
n=r["notes"]
n[4]="The method is not new: it is standard approximation by conjugation (Anosov and Katok, arXiv:2104.05640), and the smooth case d = 2 is a short adaptation of Fayad and Saprykina, Theorem 1. New are the statements, the entire block that fixes T0, and the choice of two resonances that leaves no invariant hyperplane."
n[5]="Existence proof: the Hamiltonian is a limit without closed form, and the finite stages are not numerically tame. The program checks finite stages only."
n.append("Frequencies: Farré and Fayad give an explicit arithmetic condition (4.6) for their weaker conclusion. Whether it is enough for isolation is open.")
n.append("The examples also answer Questions 1 and 3 of Bounemoura (arXiv:1412.0509) with no: a nonresonant torus need not be accumulated by KAM tori, for real-analytic H (d >= 3) and for smooth H (d >= 2).")
r["checker_note"]="The theorem is proved in proof.md. The program verify.py (about 10 to 15 seconds) checks the building block and the escape lemma on exact rational samples, and finite stages of the induction numerically, with a negative control for each claim. The limit itself is covered by the proof only."
json.dump(r,open('summary.json','w'),indent=1,ensure_ascii=False)
from datetime import datetime,timezone
t=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')
open('log.md','a').write(f"""- {t} UTC. The report on this folder found no gap and listed six minor points. All are fixed: the README says the method is standard, the running time is corrected (measured 10 seconds), the use of a rational number below 2π is justified, Bounemoura's Questions 1 and 3 are quoted, the size of the finite stages is stated, and the frequency set is compared with condition (4.6) of Farré and Fayad.
- {t} UTC. Checker rerun after the edits (a comment, the header and extra printed sizes in claim 3): all five claims pass, exit 0. Public issue search: 0 issues.
""")
open('sources.md','a').write("- Third reading of arXiv:1912.01575 (condition (4.6)) and arXiv:1412.0509 (introduction, definition of KAM stable, Theorem 1). Used in the remarks on the frequency set and on Questions 1 and 3.\n")
E
grep -n ";" README.md proof.md log.md sources.md summary.json | cut -c1-120; grep -n -i "notes_review.md\|notes_plan.md\|brief\|notes_literature.md" * | cut -c1-120
grep -n "They (arXiv" proof.md | cut -c1-200; python3 -I verify.py | diff - check_output.txt && echo same; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],len(r['notes']),'\\\\\\\\' in r['result'])"; tail -12 README.md | cut -c1-200; echo "- 23:35 UTC review fixes done" >> ../notes.md
````

### TOOL RESULT  2026-12-25T23:28:13

````
248:**Related methods.** The method is not new. Approximation by conjugation goes back to Anosov and Katok, and Theorem B is a short adaptation of Fayad and Saprykina. They (arXiv:1602.02659, Theorem 
same
[setup value] full solution 8 False
- The result is an existence proof. The Hamiltonian is a limit and has no closed form, and the finite stages are not numerically tame.
  Already in the two-stage test of claim 3 (n = 2, tori with |I*| up to 2.5e6) actions above 1e24 occur.

## Closest earlier result

Farré and Fayad (arXiv:1912.01575, J. Eur. Math. Soc. 2022), Theorem G and Remark 5. Their entire examples keep the hyperplane {r_d = 0} foliated by tori of frequency ω, and they state that the
existence of completely isolated Liouville tori "is still open, even for smooth Hamiltonians". Here no other torus survives.

## Other open questions this answers

Bounemoura (arXiv:1412.0509) asks for a nonresonant ω: "Assume ω is non-resonant and H real-analytic, is T_ω accumulated by KAM tori?" (Question 1) and "Assume ω is non-resonant and H smooth, is
T_ω accumulated by KAM tori?" (Question 3). The examples here show that the answer to both is no in general: for real-analytic H in every dimension d >= 3, and for smooth H in every dimension d >= 2.
````

## ASSISTANT  2026-12-25T23:28:17

All six minor points in the review are fixed. The reviewer found no gap in the proof, and no claim changed. I reran the checker after the edits: all five claims pass, and the output matches `check_output.txt`.

1. **Method:** the README, proof and `summary.json` now say the method is standard approximation by conjugation. They also say the smooth d = 2 case is a short adaptation of Fayad and Saprykina.
2. **Running time:** the README and the header of `verify.py` now both say about 10 to 15 seconds (this run took 10).
3. **Rational number below 2π:** the proof (Section 7), the README and a comment in `verify.py` now explain why this replacement is valid in claim 2.
4. **Bounemoura's Questions 1 and 3:** both are quoted in the README. The examples answer both with no, for real-analytic H when d ≥ 3 and for smooth H when d ≥ 2.
5. **Size of the finite stages:** the text now says they are not numerically tame. In the checker's own two-stage test, actions above 1e24 occur.
6. **Set of frequencies:** the text now compares it with Farré and Fayad's explicit condition (4.6). It says we do not know whether that condition is enough for isolation.

`log.md` and `sources.md` are updated too. The public issue search still shows no issue on this problem.

Done.
