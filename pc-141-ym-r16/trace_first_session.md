# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-141. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T17:20:06 to 2026-12-30T18:22:54.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

The corrections after the review were made outside this session. log.md names them.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-30T17:20:06

[Instruction text removed. It starts the work on PC-141 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T17:20:09

````
command:
cd /WORK/PC-8100084; date -u; ls -la . input out 2>&1 | head -50; wc notes_plan.md notes_statement.md notes_literature.md; cat notes_plan.md | head -150; python3 -I /TOOLS/list_issues.py PC-8100084 | head -40

description:
List folder, read plan, check public issues
````

### TOOL RESULT  2026-12-30T17:20:09

````
Wed Dec 30 17:20:09 UTC 2026
.:
total 156
drwxrwxr-x    6 user user  4096 Dec 30 17:20 .
drwxrwxr-x 1657 user user 69632 Dec 30 17:18 ..
-rw-rw-r--    1 user user 13350 Dec 30 17:14 notes_plan_review.md
-rw-rw-r--    1 user user 10502 Dec 30 17:14 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 dl
drwxrwxr-x    2 user user  4096 Dec 30 17:14 input
drwxrwxr-x    2 user user  4096 Dec 30 17:14 out
-rw-rw-r--    1 user user 10457 Dec 30 17:14 notes_plan.md
-rw-rw-r--    1 user user  3702 Dec 30 17:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 probe

input:
total 48
drwxrwxr-x 2 user user  4096 Dec 30 17:14 .
drwxrwxr-x 6 user user  4096 Dec 30 17:20 ..
-rw-rw-r-- 1 user user     2 Dec 30 17:14 accepted_results.json
-rw-rw-r-- 1 user user  3698 Dec 30 17:14 problem.json
-rw-rw-r-- 1 user user  2304 Dec 30 17:14 related_index.md
-rw-rw-r-- 1 user user 27560 Dec 30 17:14 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 30 17:14 .
drwxrwxr-x 6 user user 4096 Dec 30 17:20 ..
   81  1785 10457 notes_plan.md
   76  1923 10502 notes_statement.md
   28   589  3702 notes_literature.md
  185  4297 24661 total
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-141 and look for YM-R16 in the titles. Several people post on this collection every day.
> [setup lines removed]

(0.78 x 0.30 = 23 percent, above the 8 percent bar. The main target is stronger than the one we were given. The given one is false as a proved claim for N >= 5, see below.)

# Main target
**Theorem.** Nearest-neighbour ferromagnetic O(3) model on Z^2, unit spins, weight exp(sum J_e s_x.s_y), 0 <= J_e <= beta (main case J_e = beta). For every beta there are C,c > 0 such that for every L and every boundary condition zeta on the boundary of B_L, the law in B_{L/4} is within C exp(-cL) in total variation of the free-boundary law.
**Consequences.** At every beta there is exactly one infinite-volume Gibbs measure, translation invariance not assumed. Free, periodic and all fixed boundaries, also frustrated ones, converge to it e
[... 7906 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:10

````
command:
cd /WORK/PC-8100084; head -c 14000 notes_statement.md; echo; echo =======; head -c 12000 notes_literature.md

description:
Read brief and prior-work notes
````

### TOOL RESULT  2026-12-30T17:20:10

````
# Brief for the worker: the 2D classical Heisenberg model forgets every boundary condition exponentially fast

## 0. Setting
Z^2, spins s_x in S^2, uniform surface measure, weight exp(sum_e J_e s_x.s_y), J_e in [0,beta] (main case J_e = beta). Box B_L (side about 2L, centre 0, B_L(z) is centred at z).
P^zeta_L: Gibbs measure in B_L with spins zeta in (S^2)^{boundary} outside. P^f: free boundary. Everything is uniform in J_e in [0,beta], so a finite domain is the case of zero couplings.
Components s = (s^1,s^2,s^3). a = |s^3|, r = sqrt(1-a^2), (s^1,s^2) = r u, u in S^1, b = |u^1|. M_x = (|s^1|,|s^2|,|s^3|). Uniform measure on S^2 makes a uniform on [0,1].
Given M the signs are three independent Ising models with couplings J_e |s^i_x||s^i_y|. Z_i(M) is the Ising partition function, Z_XY(r) the XY one with couplings J r r. The law of a has density Z_3(a) Z_XY(r)/norm.
FK bonds of copy i: open with probability 1-exp(-2 J |s^i_x||s^i_y|) if the signs agree. g is the boundary (ghost) when it is aligned.

## 1. Theorem (main target)
For every beta there are C,c > 0 such that for all L, all boundary conditions zeta and all J_e in [0,beta]:
  || P^zeta_L restricted to B_{L/4} - P^f_L restricted to B_{L/4} ||_TV <= C exp(-c L).
Hence at every beta the infinite-volume Gibbs measure mu is unique (no translation invariance assumed), free, periodic and all fixed boundary conditions converge to it exponentially fast,
all truncated correlations of bounded local observables (energy included) decay exponentially, and the pressure is differentiable in beta (C^infinity by summable truncated correlations, to be written).
beta = 0 is trivial. The constants may get very bad as beta grows. No rate is claimed.

## 2. Inputs
(D) Free decay. For n=3 and every beta there are A,m with <s_x.s_y>_U <= A exp(-m|x-y|) for EVERY finite subgraph U of Z^2 with free boundary and J_e in [0,beta]. OpenAI, 23 September 2026.
    Lean scope statement opened (openai/math, lean/docs/215.md). The paper itself was not opened here. Second source: Ding-Huang-Yang arXiv:2611.04908, Theorem 1.1 (1.4) and Theorem 4.1.
(G) GKS for Ising. Ginibre for XY, also with arbitrary boundary angles: <cos(t_x-t_y)>^{any angles} <= <cos(t_x-t_y)>^{aligned} (Ginibre 1970, Messager-Miracle-Sole-Pfister 1978, both to be opened).
(F) Strong FKG of the law of a for nonnegative couplings, also jointly with the FK bonds of copy 3. Mixed derivatives of log Z_3(a)+log Z_XY(r) are >= 0 by (G). Campbell-Chayes 1998, arXiv:2611.04908 Theorem 2.14 (XY case), arXiv:2611.01532 Lemma 2.7.
    The same for b in the XY model in a fixed environment r.
(MW) Spin-wave bound, proved in Lemma 2 below in the form needed.
NOT available: the same FKG for O(N), N >= 5. See notes_literature.md (Campbell erratum).

## 3. Lemmas with proofs
**Lemma 1 (order).** Let D be a box, M fixed arbitrarily outside D, signs summed. Then low_D <= law of a in D <= high_D (stochastic order), high_D = boundary e_3, low_D = boundary e_1.
Proof. The density ratio high/conditional is Z_3^+(a) Z_XY,free(r) / (Z_3^{out}(a) Z_XY^{out}(r)). It increases in each a_x. GKS gives <ee>^+ >= <ee>^{out}. In the XY part, given the outside moduli, u_x.u_y is a sum of two ferromagnetic Ising terms,
so its mean is >= the free one, and r decreases in a. The ratio conditional/low increases by the Ginibre inequality with arbitrary angles, averaged over signs. high and low are strong FKG, so Holley applies.
Tested exactly on a 4-cycle with 8 coupled outside sites (my/t1.py, my/t1b.py).
Quenched version: given a everywhere and M outside D, the law of b in D lies between boundary e_2 and boundary e_1 of the XY model in the environment a (raise r to 1 on the boundary).

**Lemma 2 (no crossing of a wide annulus wired on both sides).** Annulus 2n <= |x| <= Kn with both boundaries fixed to e_3, t = sqrt(K/2)-like middle radius, A' = {tn <= |x| <= 2tn}. For K >= K0(beta), n >= n0: P(copy-3 FK crossing of A') <= 1/2.
Proof. Rotate by angle phi(x) about e_1, phi = 0 at both
[... 10212 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:13

````
command:
cd /WORK/PC-8100084; cat notes_plan_review.md; ls -laR probe dl | head -60; cat setup_record.json; python3 -c "
import json;d=json.load(open('input/problem.json'))
for k,v in d.items(): print(k,':',str(v)[:900])"

description:
Read attack review and problem record
````

### TOOL RESULT  2026-12-30T17:20:13

````
[setup line removed]

[setup line removed]

Target attacked: 2D O(3), every beta, every boundary condition zeta on B_L, law in B_{L/4} within C exp(-cL) of the free law in total variation. Hence one Gibbs measure, no translation invariance assumed.

# Most serious objection

**Lemma 1 (order), high side, is false as proved.** The brief says the ratio high/conditional = Z_3^+(a) Z_XY,free(r) / (Z_3^out(a) Z_XY^out(r)) increases in each a_x, because "given the outside moduli, u_x.u_y is a sum of two ferromagnetic Ising terms, so its mean is >= the free one". That reason compares measures with different laws of the inside XY moduli, and the conclusion fails.

Counterexample (own code, `my/star.py`, `runs/star.log`). Box D = 3x3, centre x. The four edge midpoints y_i have a = 0. The corners have a = 1 (so they drop out of the XY layer). Outside: (2,0) and (-2,0) have M = (1,0,0), (0,2) and (0,-2) have M = (0,1,0), all other outside sites M = (0,0,1). Then Z_3 does not depend on a_x, and the XY part is a star.
log(Z_XY,free / Z_XY^out) as a function of r_x must decrease. It increases, at every beta tested:

| beta | r_x = 0.2 | r_x = 0.6 | r_x = 1.0 |
|---|---|---|---|
| 0.5 | 5.6e-9 | 4.4e-7 | 3.2e-6 |
| 1 | 1.1e-6 | 8.3e-5 | 5.3e-4 |
| 2 | 1.4e-4 | 7.7e-3 | 3.4e-2 |
| 4 | 6.8e-3 | 0.18 | 0.45 |

Reason, by expansion in kappa = beta r_x: the fourth-order term is sum over pairs of tr(Q_i Q_j), Q_i = E[u_i u_i^T]. Leaves pinned to perpendicular axes give 2 + 4p(1-p), free leaves give 3, and the difference is -(2p-1)^2 < 0 for every beta > 0. So outside moduli in perpendicular directions make the XY plane less attractive than the free state does. By continuity the Holley condition fails on an open set of configurations. The earlier exact test on a 4-cycle with random moduli cannot see it, because the Ising term (order beta a_y) hides a fourth-order effect unless the neighbours have a near 0.

This does not show that the stochastic order itself fails. It shows that the proof does, and the high side with full M outside is used in Lemma 4 (upper mean), Lemma 5 and Lemma 6 (bad blocks given all M outside), so in every later step.

**A repair exists for N = 3, but it is not in the plan and must be written.**
- The low side is fine (own test below). Apply it to each of the three copies. Given any M outside, E[(s^1_x)^2] and E[(s^2_x)^2] are each >= 1/3 - (1/3)P(x<->g). Hence E[a_x^2 | M outside] <= 1/3 + (2/3)P(x<->g). With a >= low and (a'-a)^2 <= a'^2 - a^2 this gives closeness to the low law. No high side is needed for Lemma 5.
- Lemma 6 then has to come after Lemma 5: condition on M outside B_3l(z), use total-variation closeness to the free law in B_2l(z), and bound the free law by the e_i state with the a-only version of the order (outside condition on a only, which is correct by Ginibre). The constants c0 and the "/25" in step 1 change, the logic does not.
- The version of Lemma 1 with only a given outside (used in Lemmas 2, 3, 4) is correct.

So the target does not fall. But the first lemma, marked "done, tested exactly", was wrong, and I found it in 15 minutes. This lowers trust in the other "done" marks, and it makes the proof depend on Lemma 5 in total variation, which is the least written part.

# Public work

Not public as far as I can find. Searched today (30 December 2026, 17:00 to 17:12 UTC), with wordings different from the earlier search:
- Bodies of the four posts in the block file (unique, Gibbs, boundary condition, DLR, mixing, translation invariant): two audits on YM-R16, nothing on Gibbs uniqueness.
- Public issue search for PC-141: 49 issues. Spin-model words appear only for gauge results (YM-B16, YM-C9 use Gibbs uniqueness for Wilson theories at small or large coupling). No O(3)
[... 11919 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:14

````
command:
cd /WORK/PC-8100084; cat input/related_index.md; python3 -I /TOOLS/list_issues.py PC-141 > /tmp/pc141.txt 2>&1; wc /tmp/pc141.txt; head -3 /tmp/pc141.txt | cut -c1-400; grep -n -i -E "R16|O\(3\)|sigma|Heisenberg|Gibbs" /tmp/pc141.txt | cut -c1-300 | head -40

description:
Related index and public issues of parent problem
````

### TOOL RESULT  2026-12-30T17:20:16

````
# Public posts on block YM-R16 of PC-141 (full bodies in related_issues.json)

- #4873 by xiaohuang-6, 2026-12-21, accepted: [PC-141] Solution (YM-R16): Independent verification of the 2D O(3) massive continuum limit, O(4)->O(3) transfer audit, errata E1-E3, and Lean 215.md scope check
  Result: Full technical comparison, complete `O(4) -> O(3)` transfer dictionary, 15-row Erratum E1 table, E2–E3 findings, Lean `215.md` gap analysis, and `o3-particle-pole.pdf` boundary table are in [`proof.md`](https://github.com/xiaohuang-6/pc-141-ym-r16-o3-continuum-audit/blob/ed4eb6e1e9115f8a89b29e63d57dcf4fa85ff47d/proof.md): - **Main statements (`Theorems 1.1–1.2`, `Corollary 1.3`, `§15.3`):** No fatal mathematical error found in audited transfers or uniqueness/OS/gap/non-Wick architecture. - **`\Rref` & locator audit:** 358 `reference-locators.tex` entries vs 358 `o4-paper` `\label`s; **128 unique / 168 total** invoked `\Rref`s have **0 errors**; Erratum E1 isolates **13 misnumbered + 1 stale + 1 omitted** unused entries. - **Key certified numbers:** `O(3)` `kappa_4 = -2/15`, `O(4)` `kappa_4 = -1/16`; `z_2(1) = 0.432332358382`, `z_3(1) = 0.415820830699`; `2 cos theta = 6/5`, support `343/1
- #7870 by DavetheSlayer, 2026-12-25, accepted: PC-141 (YM-R16): 2D O(3) massive continuum limit audit, Kallen-Lehmann gap sandwich, and Lemma 15.2 strengthening
  Result: 1. **Independent primary-source audit (SHA-256 pinned):** - Verified Theorems 1.1–1.2, Corollary 1.3, §3.4 (163 direct citations to `[28]`), §11.1–11.3, §14.5, and §15.1–15.3 of `massive-continuum-o3.pdf` (`e75bfb35...`), its three-tier import interface with `o4-paper.pdf` (`e87f407d...`), its downstream interface with `o3-particle-pole.pdf` Theorem 1.1 Eq. (1.2) (`302c6b61...`), and the exact finite-volume free-boundary Lean scope in `lean/docs/215.md` (`41ed31b3...`) and `ClassicalON.lean` (`c2f5f884...`). 2. **Four new self-contained mathematical theorems (proved in full in `proof.md`):** - **Theorem 1 (Exact $O(n)$ spherical moments & non-Gaussianity stability margin):** Proves $\kappa_4^{(n)} = -\frac{6}{n^2(n+2)}$ ($O(3)$: $-2/15$, $O(4)$: $-1/16$, ratio $32/15$) and the explicit non-asymptotic deviation bound $|\kappa_4(X_1,\dots,X_4) - \kappa_4^{(n)}| \le \frac{3\sqrt{\delta}}{n}
  197  4447 35403 /tmp/pc141.txt
#15454 by AIdevsmartdata, 2026-12-30T16:48:37Z, labels type:solution,needs-review,no-checker
  [PC-141] Solution: YM-R11, conditional: three durations on one Wilson section and a finite number of low levels
  Result: Put $s=3N/4$ and $F=\log Z_b$ on periodic boxes with $8\mid N$, and read three durations on one spatial section, $$ G_N=4F(s,N^3)-3F(N,N^3),\qquad J_N=\tfrac12\big(F(s,N^3)+F(N,N^3)\big)-F(7N/8,N^3). $$ $G_N$ is the order-$4/3$ Rényi entropy of the Gibbs weights at duration $s$ and $J_N$ the Bhattacharyya distance between the weights at $s$ and $N$. **Alternative at each fixed coupling 
3:  Result: Put $s=3N/4$ and $F=\log Z_b$ on periodic boxes with $8\mid N$, and read three durations on one spatial section, $$ G_N=4F(s,N^3)-3F(N,N^3),\qquad J_N=\tfrac12\big(F(s,N^3)+F(N,N^3)\big)-F(7N/8,N^3). $$ $G_N$ is the order-$4/3$ Rényi entropy of the Gibbs weights at duration $s$ and $J_N
27:  Result: Use four-dimensional defining $SU(2)$ with the half-trace coupling $\beta>0$. For each spatial unit cube subtract the average of one pair of opposite plaquettes from the average of another pair. Let $Z$ be this difference after any fixed $m\ge0$ forward spatial differences. In every tra
31:  Result: Take compact U(1) in three dimensions with one weight per geometric face, free boundary and fixed $b>0$ in $\exp(b\cos\theta)$, or Villain Fourier weights $\exp(-\alpha n^2)$ with $\alpha>0$. I propose log-concavity of $W(kJ)$ in integer $k$ for every integral 1-cycle and a sharp upper 
43:  Result: For compact $G\subset O(D)$, weight $\exp(b\sum_p\operatorname{Tr}U_p)$, continuous representation $\sigma:G\to O(q)$, $d\ge3$, $b>0$ and $6(d-1)(1-e^{-4Db}
[... 1246 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:20:18

````
command:
cd /tmp; UA="Mozilla/5.0 (compatible; generic-research-client)"; for q in '%22Gibbs+measure%22+AND+%22O(3)%22' 'Heisenberg+AND+%22unique+Gibbs%22' 'uniqueness+AND+Gibbs+AND+Heisenberg+AND+two-dimensional' '%22boundary+conditions%22+AND+%22O(3)%22+AND+exponential' '%22Heisenberg+model%22+AND+mixing' 'spin+AND+%22O(N)%22+AND+uniqueness' '%22sigma+model%22+AND+lattice+AND+%22mass+gap%22' '%22YM-R16%22' '%22Heisenberg%22+AND+%22weak+mixing%22'; do echo "== $q"; curl -s -m 40 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=12" | python3 -I -c "
import json,sys
try:
  d=json.load(sys.stdin)
  for h in d['hits']['hits']: print(h['id'],h['metadata'].get('publication_date'),h['metadata']['title'][:130])
except Exception as e: print('ERR',e)"; done

description:
Search Zenodo for the exact claim
````

### TOOL CALL WebSearch  2026-12-30T17:20:18

````
query:
uniqueness of Gibbs measure two-dimensional classical Heisenberg model O(3) all temperatures exponential mixing arbitrary boundary conditions proof 2026

mode:
extended
````

### TOOL RESULT  2026-12-30T17:20:30

````
== %22Gibbs+measure%22+AND+%22O(3)%22
== Heisenberg+AND+%22unique+Gibbs%22
== uniqueness+AND+Gibbs+AND+Heisenberg+AND+two-dimensional
25665867 2026-12-26 Power decay on the square lattice at and beyond the inverse fourth power
17744554 2025-11-28 The Goldbach Conjecture--A Deterministic Spectral-Operator Proof Beyond Sieve Theory: Where i) Herglotz Positivity, ii) Carleman U
25533632 2026-12-22 The Unified Theory of Physical Reality - From Determinacy to Matter, Spacetime, and Physical Dynamics
23352136 2026-10-13 DeHoLTZ(tau) v21: A Zero-Parameter Deterministic Derivation Database and Framework Built from a Single Lacunary Seed ∑ cos(π (√2)ⁿ
21170855 2026-07-03 Unity–Photon Duality (UPD): Technical Series
19744532 2026-04-24 Unforeseen Consequences: The Quantum Foundation of the Entropic Field, Derived from the Three Persistence Conditions Without Inten
== %22boundary+conditions%22+AND+%22O(3)%22+AND+exponential
== %22Heisenberg+model%22+AND+mixing
25729446 2026-12-28 The Aldous-Caputo spectral gap identity for spread hypergraphs of bounded edge size
== spin+AND+%22O(N)%22+AND+uniqueness
25797215 2026-12-30 Foundations II: Emergent Spacetime and Cosmic Expansion from Prelocal OT–GKSL Dynamics — Einstein, Dirac and Yang–Mills Recovery —
25788887 2026-12-30 MaQ#: Exact Execution and Model Checking of Q# Programs in Maude (Artifact)
25756113 2026-12-29 Haéryun II - Classical Communication Thresholds for Pure-State Entanglement Conversion, Universal Entanglement Embezzlement and Sh
25752930 2026-12-29 Massive factorization and the Virasoro-Shapiro amplitude
25735872 2026-12-29 Electric and magnetic sectors do not bind
25730258 2026-12-28 Kurtosis-Controlled Non-Uniqueness Across Disordered Inference and Spin-Glass Landscapes: Estimator-Dependent Collapse, Z2 Gauge S
25726434 2026-12-29 Bounding the Order of Interference with a Finite Probe
25706250 2026-12-28 Which Initial Data Determine Euler-Scale Currents in the Repulsive Lieb–Liniger Gas?
25705322 2026-12-28 Surface criticality in the three-dimensional Ising model at small bulk coupling
25670440 2026-12-26 2D and Above-Critical 3D φ⁴ Theories with Any Linear Term and Symmetric 3D Ising Have One Lightest Particle
25668732 2026-12-26 Charge relaxation and cutoff in quantum doubles
25665867 2026-12-26 Power decay on the square lattice at and beyond the inverse fourth power
== %22sigma+model%22+AND+lattice+AND+%22mass+gap%22
25648945 2026-12-26 Polyakov's (1975) Mass-Gap Law Holds for Every Charge in 2D O(N) Models with N ≥ 4
25449796 2026-12-20 The massive continuum limit of the two-dimensional O(4) sigma model
25731245 2026-12-28 Exponential decay of the two-dimensional O(n) model on tori, n ≥ 3: a Lean 4 extension of OpenAI's proof
25718233 2026-12-28 The Yang–Mills Mass Gap
25665905 2026-12-27 Low-temperature asymptotics of the exponential mass in the square-lattice O(3) model
24644092 2026-11-29 $GR \equiv C-PT \equiv QM \Rightarrow T_{\mu\nu}^{(eff)} \equiv 0$: The DA-HTGN Unified Field Architecture: UV-Regulated Nonlocal 
24138673 2026-11-11 PUH Theorem 405 — Which of the Lattice's Vibrations Belong to T175's Field: About a Massive Uniform Vacuum, Only Gapless Waves of 
24020627 2026-11-06 The Yang-Mills Mass Gap: A Structural Map — Eleven Implicit Assumptions, the LSI Convergence, and the Multiscale Third Object
22803397 2026-09-17 F2 Hadron Spectroscopy: Topological Identification of the Meson and Baryon Spectrum on the Flag Manifold
22710099 2026-09-11 The Lugon Framework: Informational Foundations of Physical Law, Part VIII — The Law of Non-Collapse and Finite Descent Gauge Struc
22136801 2026-08-28 The Mass Gap of F₂ Faddeev-Skyrme Theory
22136792 2026-08-28 Confinement from the Flag Manifold: Area Law for Faddeev-Niemi Wilson Loops
== %22YM-R16%22
== %22Heisenberg%22+AND+%22weak+mixing%22
17719770 2025-10-21 The Cosmic Expansion Characterizing the Primordial Universe from the Expanded Quantum String Theory with Gluonic Plasma (EQST-GP) 
23891812 2026-11-02 Quantum Sp
[... 589 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:20:39

````
Web search results for query: "uniqueness of Gibbs measure two-dimensional classical Heisenberg model O(3) all temperatures exponential mixing arbitrary boundary conditions proof 2026"

Links: [{"title":"On the Wasserstein distance and the Dobrushin uniqueness theorem.","url":"https://arxiv.org/html/2305.19371"},{"title":"Entropic repulsion to the middle layer","url":"https://arxiv.org/pdf/2609.07578"},{"title":"arXiv:2305.19371v4 [math-ph] 8 Feb 2025 On the Wasserstein distance and the","url":"https://arxiv.org/pdf/2305.19371"},{"title":"Small perturbations of the 2d classical Heisenberg model","url":"https://arxiv.org/pdf/2610.16824"},{"title":"A Finite-Volume Version of Aizenman-Higuchi Theorem for the 2d Ising Model","url":"https://arxiv.org/pdf/1003.6034"},{"title":"Gibbs Measures for Long-Range Ising Models","url":"https://arxiv.org/pdf/1911.01860"},{"title":"The maximal hard-core model as a recoverable system: Gibbs measures and phase coexistence","url":"https://arxiv.org/pdf/2510.19746"},{"title":"Small perturbations of the $2d$ classical Heisenberg model","url":"https://readsearch.ai/paper/openalex/W7221832352"},{"title":"On the Wasserstein distance and Dobrushin's uniqueness theorem.","url":"https://hal.science/hal-04108377/document"}]

I found no 2026 proof of uniqueness and exponential mixing for the 2D O(3) model at all temperatures with arbitrary boundary conditions. The results I found are partial or conjectural.

- **The main open question is still described as open.** A physics paper states that Polyakov predicted in 1975 that the spin O(3)-model (or classical Heisenberg model) should have exponential decay of correlations at all positive temperatures on ℤ². I found no result confirming this for the isotropic model.
- **Recent 2D work covers a modified model.** A paper on small perturbations proves, for an anisotropic variant with a modified scalar product, power-law decay of correlations if β is chosen large enough. That is weaker than exponential decay and does not apply to the isotropic O(3) case.
- **Uniqueness at all temperatures for a different class.** A 2026-era entropic repulsion paper reports a unique Gibbs measure in all dimensions d ≥2 and all temperatures, but this is for even, convex interaction energies, which I could not confirm covers the O(3) spin model. Its authors also state that the first result holds in two dimensions at all temperatures, for all even and convex interaction energies W, so it is a different setting.
- **High-temperature results only for the Heisenberg model.** A Dobrushin-type approach via Wasserstein distance gives uniqueness for the classical Heisenberg model in a high-temperature regime, with uniqueness holds at all temperatures appearing in the abstract for a general setting. I could not verify from the snippets whether that claim applies to the Heisenberg case.

Search results are limited and I could not open the full papers, so the status of the isotropic 2D O(3) question should be checked directly against the arXiv papers, especially the convex-interaction paper's scope and the Wasserstein paper's Heisenberg theorem.


````

### TOOL CALL Bash  2026-12-30T17:25:37

````
command:
cd /WORK/PC-8100084; T=/TOOLS; P="python3 -I $T/read_paper.py"
$P 2611.04908 | head -45; $P 2611.04908 --grep "Theorem 1.1" | cut -c1-400 | head -20; for id in 2611.01532 2610.16833 2610.16824; do echo "=== $id"; $P $id | head -6 | cut -c1-600; done; $P 2610.16833 --grep unique | cut -c1-500 | head; $P 2610.16824 --grep "unique" | cut -c1-500 | head -6

description:
Open the closest papers through the cache
````

### TOOL RESULT  2026-12-30T17:25:37

````
cache file: /PAPERS/2611.04908.txt (3540 lines)
# Exponential decay for the two-dimensional Heisenberg model

arXiv:2611.04908 (fetched 2026-12-30)

## Abstract

In this work, we prove exponential decay for the spin correlations of the two-dimensional spin $O(\mathsf{N})$ model for $\mathsf{N}\geq3$ at every temperature $ T>0 $. In particular, our work confirms Polyakov's prediction in 1975 on the Heisenberg model, i.e., the case of $\mathsf{N}=3$.

To this end, we investigate a generalized $O(\mathsf{N})$ model where $ \mathsf{N} $ is a positive \emph{real number}, as follows: we sample a loop soup on the metric graph (say of a box) with intensity $ \tfrac{\mathsf{N}}{2} $ subject to the conditioning that the local time at each lattice vertex is $\beta$, and then for each loop we independently assign it to copies $1\leq \mathsf{i}\leq \lceil\mathsf{N}\rceil$ such that it is assigned to copy $\mathsf{i}$ with probability $ \tfrac{1}{\mathsf{N}} $ for $ 1\leq \mathsf{i}\leq \lfloor\mathsf{N}\rfloor $. Then, by Lupu's isomorphism theorem, we can construct a spin field by assigning a random sign to each loop soup cluster in each copy independently, such that the field coincides with the spin $O(\mathsf{N})$ model when $\mathsf{N}$ is an integer. We then establish exponential decay for every real-valued $\mathsf{N}>2$. Our result reveals an underlying mechanism for exponential decay, which emerges as soon as $\mathsf{N}>2$ (i.e., as soon as beyond the range of the XY model) and does not necessarily rely on the rotation symmetry in the sphere $ \mathbb{S}^{2} $.

Full text source: arxiv html

section headings:
   13: # Exponential decay for the two-dimensional Heisenberg model
   24: ###### Abstract
   29: ## 1 Introduction
   48: ###### Theorem 1.1 .
   64: ###### Remark 1.2 .
   68: ###### Remark 1.3 .
   90: ###### Theorem 1.4 .
  101: ###### Remark 1.5 .
  170: ##### Statement:
  189: ## 2 Preliminaries
  195: ### 2.1 Formal definition of spin models
  225: ### 2.2 Loop soup representation
  232: #### 2.2.1 The metric graph loop soup
  275: #### 2.2.2 Two-copy measure with local time boundary conditions
  309: #### 2.2.3 Spatial restriction
  313: ###### Lemma 2.1 .
  328: ###### Proof.
  350: ###### Remark 2.2 .
  358: #### 2.2.4 Domain Markov Property
  362: ###### Lemma 2.3 .
  367: ###### Proof.
  447: ###### Corollary 2.4 .
  460: ###### Proof.
  466: #### 2.2.5 Copy assignment
  473: ###### Lemma 2.5 .
  480: ### 2.3 Relation between spin model and loop model
  484: ##### Free boundary condition case.
  502: ##### General boundary condition case.
  541: ###### Lemma 2.6 .
  550: ###### Proof.
  590: ###### Lemma 2.7 .
   48: ###### Theorem 1.1 .
   72: Our proof approach for Theorem 1.1 is via a generalized spin $O(\mathsf{N})$ model, which is defined for all positive real numbers $\mathsf{N}$ from the perspective of loop soups.
   79: where $L^{*}_{v}=\sum^{\mathsf{N}}_{\mathsf{i}=1}L^{\mathsf{i}}_{v}$ is the local time of the soup $\mathcal{L}^{\mathsf{N}/2}_{G}$ at $v$. When $\beta$ is a constant vector taking value $\beta_{*}$, the inverse temperature in Theorem 1.1 is $\frac{1}{T}=2\beta_{*}$; the factor $2$ here is such that
  103: As hinted earlier, Theorem 1.4 then implies exponential decay in Theorem 1.1 as desired (modulo consideration of boundary conditions). From what we understand, the proof of OpenAI for Theorem 1.1 relies crucially on the non-commutativity of rotations on $\mathbb{S}^{2}$ and on a magically (in our op
  152: In addition, on Oct 6, 2026, OpenAI released a proof for Theorem 1.1 ; in a very recent work [ 22 ] , a BKT transition was proved for the Heisenberg model with small perturbation, as discussed already in Remark 1.5 . These works appeared during the completion stage of this manuscript, and to the bes
  172: We have been working intensively on this project since June 2025, and were completing the draft when, on October 6, 2026, OpenAI released a proof of the result stated
[... 4611 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:25:40

````
command:
cd /WORK/PC-8100084; mkdir -p dl/a dl/z; UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -L -m 60 -A "$UA" https://raw.githubusercontent.com/openai/math/main/lean/docs/215.md -o dl/a/215.md; wc dl/a/215.md; head -c 5000 dl/a/215.md
for r in 24101645 25731245 25665867 25648945; do echo; echo "== $r"; curl -s -m 40 -A "$UA" https://zenodo.org/api/records/$r > dl/z/$r.json; python3 -I -c "
import json,re,sys
d=json.load(open(sys.argv[1]));print(d['metadata']['title']);print(re.sub('<[^>]+>','',d['metadata'].get('description',''))[:1500]);print([f['key'] for f in d.get('files',[])][:8])" dl/z/$r.json; done

description:
Open Lean scope text and close Zenodo records
````

### TOOL RESULT  2026-12-30T17:25:42

````
15  126 1031 dl/a/215.md
# Canonical $`O(3)`$ continuum limit and exact $`O(4)`$ mass asymptotics

The following describes the scope of the Lean formalization related to the following accompanying paper(s):

- [Exponential decay in two-dimensional classical $O(n)$ models](../../preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf)

## Scope

The formalized result proves exponential decay of spin correlations for the two-dimensional classical $O(n)$ model at every temperature when $n\ge3$. For each interaction bound $\beta>0$, constants $A$ and $m>0$ work for every finite square-lattice subgraph with free boundary and nonnegative edge strengths at most $\beta$: the correlation between sites $x,y$ is at most $Ae^{-m|x-y|}$. The infinite-volume limit and the separate $O(4)$ spectral-gap claim are not included.

## Comparator links

| Result | Comparator statement |
| --- | --- |
| Exponential correlation decay for classical $O(n)$ models | [ClassicalON.lean](../ComparatorChallenges/ClassicalON.lean) |

== 24101645
Exponential decay in two-dimensional vector spin glasses with at least four components
We consider the classical O(n) model on subgraphs of Z² with nearest-neighbour couplings of arbitrary sign and magnitude at most β, a class that contains the vector spin glasses. Assuming one estimate from a recent unrefereed manuscript on the O(4) model, a decay bound in a square with pinned boundary whose proof uses no positivity of the couplings, we show the following for every n ≥ 4 and every β. The two-point function of the free measure decays exponentially, uniformly in the graph and in the couplings; the one-point function decays exponentially in the distance to any set of pinned spins, uniformly in the pinned values; and the same bounds hold in every infinite-volume Gibbs state. The decay rate is at least c(β) exp(−πβ − C₀ √((1 + β) log(2 + β))), uniformly in n, where c(β) &gt; 0 is the constant of the cited estimate and C₀ is absolute. We state exactly what we use from that manuscript. Two conditioning steps reduce every case to the estimate. Conditioning on the spins on the boundary of a box around a site turns free, pinned and infinite-volume measures into a pinned square with arbitrary boundary values. For n ≥ 5, conditioning on n − 4 coordinates of every spin leaves an O(4) model whose couplings have the same bound on their magnitude and no external field.
['pei-2026-exponential-decay-vector-spin-glasses.pdf']

== 25731245
Exponential decay of the two-dimensional O(n) model on tori, n ≥ 3: a Lean 4 extension of OpenAI's proof
Lean 4 files (Lean 4.34.1, Mathlib, no sorry, only the three usual axioms). They prove exponential decay of the spin two-point function of the classical O(n) model, n ≥ 3, on two-dimensional tori. For every β &gt; 0 there are constants A, m &gt; 0 and L₀ such that 0 ≤ ⟨σx·σy⟩ ≤ A exp(−m d(x,y)) on every torus with both sides at least L₀, for all couplings between 0 and β, one for each edge. Here d is the larger of the two cyclic distances. The constants depend only on n and β and are not explicit.Most of this package is the work of OpenAI. The 117 files in the folder OAI are OpenAI's formalization of its preprint Exponential decay in two-dimensional classical O(n) models (23 September 2026), copied without any change from the public repository openai/math, revision 0364b3e, under the Apache-2.0 licence. They prove the decay on finite free subgraphs of the square lattice. The 14 files in the folder Torus (about 1,390 lines) are new. They reuse OpenAI's estimate for one annulus with pinned boundaries and its theorems for arbitrary finite graphs, and pass to tori.For n = 4 the result is the input on the O(4) model used in the article Three-dimensional SU(2) lattice gauge theory with widely spaced or stiff spatial layers, version 1.2. The rest of that article is not formalized.The files compile from scratch. The independent checker nanoda accepts all the declarat
[... 2939 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:25:50

````
command:
cd /WORK/PC-8100084; T=/TOOLS; P="python3 -I $T/read_paper.py"
$P 2611.04908 --lines 48-71 | cut -c1-1500; $P 2611.01532 --grep "uniqueness" | cut -c1-700 | head -8; $P 2611.01532 --grep "Lemma 2.7" | cut -c1-300 | head -3
python3 -I $T/list_citing.py 2611.04908 --grep unique,Gibbs,boundary,mixing 2>&1 | cut -c1-260 | head -40
UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -L -m 90 -A "$UA" "https://zenodo.org/api/records/25665867/files/square-lattice-inverse-fourth-power.pdf/content" -o dl/z/p4.pdf; curl -s -L -m 90 -A "$UA" "https://zenodo.org/api/records/24101645/files/pei-2026-exponential-decay-vector-spin-glasses.pdf/content" -o dl/z/pei.pdf; ls -la dl/z/*.pdf; for f in p4 pei; do pdftotext dl/z/$f.pdf dl/z/$f.txt; echo "== $f"; grep -n -i -E "unique|every Gibbs|Gibbs (state|measure)" dl/z/$f.txt | head -14; done

description:
Read exact theorem text, citing papers and close PDFs
````

### TOOL CALL WebSearch  2026-12-30T17:25:51

````
query:
"nonperiodic" OR "every boundary condition" Gibbs state unique two-dimensional O(3) model exponential decay "natural to expect that" holds for all boundary conditions Ding Huang Yang Heisenberg follow-up

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T17:25:52

````
query:
doctoral thesis uniqueness of Gibbs states two-dimensional O(N) spin model N>=3 weak mixing arbitrary boundary condition random cluster FKG absolute value of spin component

mode:
standard
````

### TOOL RESULT  2026-12-30T17:26:49

````
48: ###### Theorem 1.1 .
   49: 
   50: Fix $\mathsf{N}\geq 3$ to be an integer.
   51: For all $T>0$, there exists a constant $c_{T,\mathsf{N}}>0$ such that for all $L\geq 1$,
   52: 
   53: $|\langle\sigma_{o}\rangle^{\zeta}_{B_{L},T}|_{2}\leq c^{-1}_{T,\mathsf{N}}e^{-c_{T,\mathsf{N}}L}$
   54: 
   55: (1.3)
   56: 
   57: where $\zeta_{v}\equiv\zeta_{*}$ for every $v\in\partial B_{L}$ and $\zeta_{*}\in\mathbb{S}^{\mathsf{N}-1}$ is an arbitrarily chosen spin.
   58: Under the free boundary condition (denoted by $\mathsf{f}$, corresponding to the measure in ( 1.2 ) without the Dirac function), we have for all $u,v\in B_{L/2}$
   59: 
   60: $\langle\sigma_{u}\cdot\sigma_{v}\rangle^{\mathsf{f}}_{B_{L},T}\leq c_{T,\mathsf{N}}^{-1}e^{-c_{T,\mathsf{N}}|u-v|_{2}}.$
   61: 
   62: (1.4)
   63: 
   64: ###### Remark 1.2 .
   65: 
   66: The same proof applies verbatim to prove the same result when, in the definition of ( 1.1 ), the dot product $\sigma_{u}\cdot\sigma_{v}$ is multiplied by $\sqrt{J_{u}J_{v}}$ as long as $0\leq J_{u}\leq 1$ for all $u$.
   67: 
   68: ###### Remark 1.3 .
   69: 
   70: It is natural to expect that ( 1.3 ) holds for all boundary conditions $\zeta$, but it does not seem to be that immediate. On Oct 6, 2026, OpenAI released a proof of ( 1.4 ), and our feeling is that it may not yield ( 1.3 ) with all boundary conditions in a straightforward way either.
   71: 
 1407: covered, and neither is uniqueness of the Gibbs measure beyond the vanishing of odd one-point functions. In
  542: ###### Lemma 2.7 (joint association) .
  570: $T_{\varepsilon}$ is increasing, and for an increasing bond event $A$ Lemma 2.7 gives
== public issues that name 2611.04908: 0
== papers that cite 2611.04908: FAILED, use a web search for the title instead
-rw-rw-r-- 1 user user 310503 Dec 30 17:26 dl/z/p4.pdf
-rw-rw-r-- 1 user user 390804 Dec 30 17:26 dl/z/pei.pdf
/bin/bash: line 9: pdftotext: command not found
== p4
grep: dl/z/p4.txt: No such file or directory
/bin/bash: line 9: pdftotext: command not found
== pei
grep: dl/z/pei.txt: No such file or directory
````

### TOOL RESULT  2026-12-30T17:26:54

````
Web search results for query: ""nonperiodic" OR "every boundary condition" Gibbs state unique two-dimensional O(3) model exponential decay "natural to expect that" holds for all boundary conditions Ding Huang Yang Heisenberg follow-up"

Links: [{"title":"Entropic repulsion to the middle layer","url":"https://arxiv.org/pdf/2609.07578"},{"title":"jll.pub 412","url":"https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications/jll.pub_412.pdf"},{"title":"Exponential decay for the two-dimensional Heisenberg model","url":"https://arxiv.org/pdf/2611.04908"},{"title":"www.doi.org","url":"https://www.doi.org/10.1007/BF01011169"},{"title":"Submitted 16 Dec 2026","url":"https://www.alphaxiv.org/fa/abs/2611.04908"},{"title":"Submitted 16 Dec 2026","url":"https://www.alphaxiv.org/pl/abs/2611.04908"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1501.00673"},{"title":"www.math.uni-bielefeld.de","url":"https://www.math.uni-bielefeld.de/~bibos/preprints/02-07-096.pdf"},{"title":"High Temperature Expansions and Dynamical Systems","url":"https://arxiv.org/pdf/chao-dyn/9504015"},{"title":"Expansion creates spin-glass order in finite-connectivity models: a rigorous and intuitive approach from the theory of LDPC codes","url":"https://arxiv.org/pdf/2507.13342"}]

The most relevant result is an arXiv paper, "Exponential decay for the two-dimensional Heisenberg model" (arXiv 2611.04908). It proves exponential decay of spin correlations for the 2D O(N) model with N ≥ 3, which covers the Heisenberg case N = 3. Its main theorem applies to boundary conditions where each spin component is constant across the box boundary. The paper's Remark 1.3 says it is natural to expect the bound to hold for all boundary conditions, but that this does not seem immediate. It also notes that a separate OpenAI proof of another bound may not yield the general boundary-condition result easily.

The search did not confirm the authors (Ding, Huang, Yang), and I found no separate follow-up paper on Gibbs-state uniqueness for this model. The paper's own text includes a date referencing a future OpenAI release, so check the arXiv listing directly before relying on those details.


````

### TOOL RESULT  2026-12-30T17:26:55

````
Web search results for query: "doctoral thesis uniqueness of Gibbs states two-dimensional O(N) spin model N>=3 weak mixing arbitrary boundary condition random cluster FKG absolute value of spin component"

Links: [{"title":"Models with Continuous Symmetry","url":"https://www.unige.ch/~velenik/smbook/Models_with_Continuous_Symmetry.pdf"},{"title":"Regularity theory for lattice based harmonic maps and low temperature Gibbs measures of the spin-$O(N)$ model","url":"https://arxiv.org/pdf/2610.16833"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0407216"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0407216"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0310001v1"},{"title":"utheses-gateway.univie.ac.at","url":"https://utheses-gateway.univie.ac.at/api/document/get/file/68221"},{"title":"Junior Seminar in Mathematical Physics  Proofs from the Book","url":"https://web.math.princeton.edu/~js129/PDFs/Junior_Seminar_in_Mathematical_Physics__Proofs_from_the_Book.pdf"},{"title":"E08 10 301","url":"https://bibos.math.uni-bielefeld.de//preprints/E08-10-301.pdf"},{"title":"Exponential decay of loop lengths in the loop $O(n)$ model with large $n$","url":"https://arxiv.org/pdf/1412.8326"},{"title":"Relative Entropy, Gaussian Concentration and Uniqueness of Equilibrium States","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9689258/"}]

I ran one search and did not find the thesis you described, or any source that proves uniqueness of Gibbs states for the 2D O(N) model with N≥3. The results point the other way: the question appears to be open.

- **Open problem:** A 2026 arXiv paper on the spin-O(N) model says the uniqueness of Gibbs states is out of reach at the moment without Griffith's second inequality (even under the assumption of translation invariance).
- **Decay conjecture:** A loop O(n) paper says that spin-spin correlations decay exponentially (in the distance between the sites) in the planar spin O(n) model with n ≥ 3, at any positive temperature is a well-known conjecture, and that proving the conjecture itself remains a tantalizing challenge.
- **Related loop model:** The same paper reports uniqueness-type results for the loop O(n) model, but only for large n, and notes that adapting the ideas in [8] to the loop O(n) model poses a challenge as these rely on specific properties of the Potts model.
- **Background:** A standard lecture-notes chapter on continuous symmetry covers the 2D O(N) setup, including the N=3 Heisenberg case, but the snippet I saw did not address uniqueness for N≥3.

The search did not surface any of the specific techniques in your query (random-cluster representation, FKG, or absolute-value-of-spin arguments) as applied to this question. Searching for the thesis by its author or institution, or for "Gibbs uniqueness O(N) planar Mermin-Wagner," would be the next step.


````

### TOOL CALL Write  2026-12-30T17:29:24

````
file_path:
/WORK/PC-8100084/notes.md

content:
# Notes (working memory) started 2026-12-30 17:20 UTC

## Novelty search 1 (17:20-17:35 UTC): claim not public. PC-141: nothing on R16 beyond #4873, #7870. Zenodo, web: nothing.
Close: arXiv 2611.04908 Thm 1.1 + Rem 1.3 (constant bc only), 2611.01532, 2610.16833 (open), 2610.16824 (not known), Zenodo 24101645 (n>=4 odd one-point),
Zenodo 25665867 (power decay of boundary effect on ONE spin, TV, any n>=2, open pdf for uniqueness remarks).

## Structure of the proof (final design, covers N=3 and N=4)
Inputs: (D) free decay all subgraphs, J in [0,beta] (OpenAI, Lean 215.md). (DHY) 2611.04908 Thm 1.1 (1.3) constant boundary, J=beta, N>=3.
N=3: from (D) alone, all J_e in [0,beta]. N=4: from DHY, J=beta.
- L0 correlation inequalities. XY with arbitrary phases: diff = 2 S^2 by duplication (theta=al+be, theta'=al-be). Ising: |<s_A>_h| <= <s_A>_|h|.
- L1 orders. (a) X-only outside: both sides (N=3 X=a=|s3|, N=4 X=rho=|(s1,s2)|). (b) N=3, all moduli M outside: LOW side only (high side fails, star example).
  (c) quenched XY in env r, unsigned outside: law of b=|cos| between boundary e2 and e1.
- L2 gap by exploring g-cluster C of copy 1, boundary e1: for j != 1, E[s1_x^2; x notin C] <= E[sj_x^2; x notin C] (pair exchange given tau). So E s1^2 <= 1/N + (1-1/N) p.
  Quenched: <cos(tx+ty)>^al <= P(x or y <-> g).
- L3 P(y<->g) <= 2 beta sum_{y'~y} M_y M_y' <sigma_y'>.
- AD aligned decay. N=3 from (D): spin wave on annulus wired both sides + conditioning on s^3 in B_2k. N=4: DHY.
- PROP T (two scales, abstract): density G, (H1) |log G|<=Kn, (H2) bad prob given outside B_8l <= e^{-c0 l}, (H3) ring influence K(l N + n^3 e^{-c0 l}).
  H=101 C' independent of kappa. Final ring at 0.75 n, scale n/1000.
- MIX: law given M outside B_n (signs summed) vs free on B_n, TV on B_{n/2} <= C e^{-cn}.
  N=3: three copy trick: each |s^i| >= low, sum of squares = 1. No two-scale needed.
  N=4: two-scale with xi=rho, XY quenched influence |<cos(tx-ty)>^m - <>^f| <= <cos(tx+ty)>^al.
- Lemma D (descent): X coupled in L1 => b layer (sandwich gap q) => signs (magnetisation) => spins => DLR step gives TV. No W1->TV smoothing needed.
- THEOREM: Prop T with xi=M, R=free, w=P^zeta, Ising influence. End: Mix from 0.747n to 0.37n >= n/4.
- N>=5 open (needs FKG for a modulus of an O(3) or larger block).

````

### TOOL RESULT  2026-12-30T17:29:24

````
File created successfully at: /WORK/PC-8100084/notes.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-30T17:29:27

````
command:
cd /WORK/PC-8100084; PY=/TOOLS/python3; for p in python3 $PY; do $p -I -c "
import sys;print(sys.version.split()[0])
for m in ('numpy','scipy','mpmath','sympy','pypdf','fitz','PyPDF2','pdfminer'):
  try: print(m,getattr(__import__(m),'__version__','ok'))
  except Exception as e: print(m,'NO')"; done; which mutool pdftotext gs qpdf; nproc; uptime
cat > /tmp/px.py <<'E'
import sys,re
try:
    import fitz; t='\n'.join(p.get_text() for p in fitz.open(sys.argv[1]))
except ImportError:
    from pypdf import PdfReader; t='\n'.join((p.extract_text() or '') for p in PdfReader(sys.argv[1]).pages)
open(sys.argv[2],'w').write(t)
E
for f in p4 pei; do $PY -I /tmp/px.py dl/z/$f.pdf dl/z/$f.txt && (echo "== $f"; grep -n -i -E "unique|every Gibbs|O\(3\)|even observ" dl/z/$f.txt | head -16); done

description:
Check tools and read the two close PDFs for uniqueness statements
````

### TOOL RESULT  2026-12-30T17:29:28

````
Exit code 1
3.12.9
numpy 2.3.4
scipy 1.16.3
mpmath 1.4.1
sympy 1.14.0
pypdf NO
fitz NO
PyPDF2 NO
pdfminer NO
3.12.9
numpy 2.5.5
scipy 1.18.1
mpmath NO
sympy NO
pypdf NO
fitz NO
PyPDF2 NO
pdfminer NO
/usr/bin/gs
1
 17:29:28 up 29 days, 18:39,  4 users,  load average: 1.15, 1.30, 4.13
Traceback (most recent call last):
  File "/tmp/px.py", line 3, in <module>
    import fitz; t='\n'.join(p.get_text() for p in fitz.open(sys.argv[1]))
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/px.py", line 5, in <module>
    from pypdf import PdfReader; t='\n'.join((p.extract_text() or '') for p in PdfReader(sys.argv[1]).pages)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
Traceback (most recent call last):
  File "/tmp/px.py", line 3, in <module>
    import fitz; t='\n'.join(p.get_text() for p in fitz.open(sys.argv[1]))
    ^^^^^^^^^^^
ModuleNotFoundError: No module named 'fitz'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/tmp/px.py", line 5, in <module>
    from pypdf import PdfReader; t='\n'.join((p.extract_text() or '') for p in PdfReader(sys.argv[1]).pages)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'pypdf'
````

### TOOL CALL Bash  2026-12-30T17:29:38

````
command:
mkdir -p /WORK/PC-8100084/out/{src,runs}; cd /WORK/PC-8100084/out; cat > src/test_lemmas.py <<'E'
# Quick numerical tests of the lemmas on small graphs (floating point, not part of a proof).
import numpy as np, itertools, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 1)
nt=24
TH=2*np.pi*np.arange(nt)/nt           # trapezoid rule in the angle
# star-free general tool: 3 inside sites on a path/triangle, outside sites with fixed data
def xy3(J,h):                          # J symmetric 3x3, h complex fields on 3 sites, returns Z and weight array
    t1,t2,t3=np.meshgrid(TH,TH,TH,indexing='ij'); t=[t1,t2,t3]
    e=0
    for i in range(3):
        e=e+(h[i]*np.exp(-1j*t[i])).real
        for j in range(i): e=e+J[i,j]*np.cos(t[i]-t[j])
    w=np.exp(e); return w,t
def ev(w,f): return (w*f).sum()/w.sum()
bad=[0]*6; worst=[1e9]*6
def rec(k,v):
    worst[k]=min(worst[k],v)
    if v<-1e-9: bad[k]+=1
for trial in range(300):
    be=rng.choice([.5,1,2]); J=np.zeros((3,3))
    for i in range(3):
        for j in range(i): J[i,j]=J[j,i]=be*rng.random()
    amp=be*rng.random(3); ph=2*np.pi*rng.random(3)
    wa,t=xy3(J,amp*np.exp(1j*ph)); w0,_=xy3(J,amp+0j); wf,_=xy3(J,np.zeros(3)+0j)
    # 0: arbitrary phases below aligned
    for i in range(3):
        rec(0,ev(w0,np.cos(t[i]))-abs(ev(wa,np.exp(1j*t[i]))*1).real)
        for j in range(i): rec(0,ev(w0,np.cos(t[i]-t[j]))-ev(wa,np.cos(t[i]-t[j])))
    # 1: unsigned boundary: average over reflections of each field direction. |diff to free| <= <cos(x+y)>^al
    c,s=np.cos(ph),np.sin(ph); W=0
    for sg in itertools.product([1,-1],repeat=6):
        W=W+xy3(J,amp*(np.array(sg[:3])*c+1j*np.array(sg[3:])*s))[0]
    for i in range(3):
        for j in range(i):
            d=abs(ev(W,np.cos(t[i]-t[j]))-ev(wf,np.cos(t[i]-t[j])))
            rec(1,ev(w0,np.cos(t[i]+t[j]))-d)
        # 2: sandwich of b^2
        q=ev(w0,np.cos(2*t[i])); rec(2,q-abs(ev(W,np.cos(2*t[i]))))
    # 3: <cos 2theta>, <cos(x+y)> increasing in couplings
    J2=J*1.05; w2,_=xy3(J2,amp+0j); rec(3,ev(w2,np.cos(2*t[0]))-ev(w0,np.cos(2*t[0])))
for k in range(4): print('XY test',k,'violations',bad[k],'worst margin',worst[k])
E
PY=/TOOLS/python3; (OMP_NUM_THREADS=1 timeout 110 $PY -I src/test_lemmas.py 1 & OMP_NUM_THREADS=1 timeout 110 $PY -I src/test_lemmas.py 2 & wait)

description:
Test the XY lemmas on random three-site systems
````

### TOOL RESULT  2026-12-30T17:30:08

````
XY test 0 violations 0 worst margin 7.947020192761167e-05
XY test 1 violations 0 worst margin 0.0005305037717845448
XY test 2 violations 0 worst margin 4.930649943891879e-05
XY test 3 violations 0 worst margin 7.064075336545689e-06
XY test 0 violations 0 worst margin 6.3565973089374506e-06
XY test 1 violations 0 worst margin 0.00026646102402492675
XY test 2 violations 0 worst margin 2.2654150959778874e-05
XY test 3 violations 0 worst margin 1.607714329702743e-06
````

### TOOL CALL Bash  2026-12-30T17:30:53

````
command:
cd /WORK/PC-8100084; for f in p4 pei; do (timeout 60 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/z/$f.txt dl/z/$f.pdf 2>/dev/null; echo "== $f $(wc -w < dl/z/$f.txt)"; grep -n -i -E "unique|every (infinite-volume )?Gibbs|O\(3\)|even observ" dl/z/$f.txt | cut -c1-260 | head -14) & done; wait; grep -c processor /proc/cpuinfo; echo "OMP=$OMP_NUM_THREADS"

description:
Extract text of close PDFs and look for uniqueness statements
````

### TOOL RESULT  2026-12-30T17:30:54

````
== pei 4640
grep: dl/z/pei.txt: binary file matches
== p4 19001
grep: dl/z/p4.txt: binary file matches
[1]-  Done                    ( timeout 60 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/z/$f.txt dl/z/$f.pdf 2> /dev/null; echo "== $f $(wc -w < dl/z/$f.txt)"; grep -n -i -E "unique|every (infinite-volume )?Gibbs|O\(3\)|even observ" dl/z/$f.txt | cut -c1-260 | head -14 )
[2]+  Done                    ( timeout 60 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/z/$f.txt dl/z/$f.pdf 2> /dev/null; echo "== $f $(wc -w < dl/z/$f.txt)"; grep -n -i -E "unique|every (infinite-volume )?Gibbs|O\(3\)|even observ" dl/z/$f.txt | cut -c1-260 | head -14 )
192
OMP=1
````

### TOOL CALL Write  2026-12-30T17:32:12

````
file_path:
/WORK/PC-8100084/out/verify.py

content:
#!/usr/bin/env python3
"""Finite tests for proof.md (uniqueness and exponential mixing, 2D classical O(3) and O(4) models).

The theorems are proved in proof.md. No program can test them for all sizes. This program tests, on finite systems,
every inequality on which the written proof rests, and the integer geometry and the bookkeeping of the two-scale step.
Run: python3 -I verify.py      Needs numpy.      Exit code 0 only if all claims pass.
"""
import itertools, math, sys, time
from fractions import Fraction as F
import numpy as np

T0 = time.time()
RESULT = {}
def report(k, ok, text):
    RESULT[k] = bool(ok)
    print(f"CLAIM {k}: {'PASS' if ok else 'FAIL'}  {text}  [{time.time()-T0:.0f}s]", flush=True)
def note(s): print("   " + s, flush=True)

# ----------------------------------------------------------------------------------------------------------------
# XY model on a 4-cycle (the box of 2 x 2 sites), trapezoid rule in the angles, batches of environments
# ----------------------------------------------------------------------------------------------------------------
NT = 24
TH = 2 * np.pi * np.arange(NT) / NT
COSD = np.cos(TH[:, None] - TH[None, :])

def xy_cycle(Jr, site):
    """Jr: (B,4) couplings of edges 01,12,23,30. site: (B,4,NT) site weights. Returns Z (B,), marginals (B,4,NT),
    and pair law of sites 0,1 (B,NT,NT)."""
    K = np.exp(Jr[:, :, None, None] * COSD) / NT
    A = [K[:, e] * site[:, (e + 1) % 4][:, None, :] for e in range(4)]      # step from site e to e+1, weight of e+1
    marg = []
    for x in range(4):
        P = A[x] @ A[(x + 1) % 4] @ A[(x + 2) % 4] @ A[(x + 3) % 4]
        marg.append(np.einsum('bii->bi', P))
    Z = marg[0].sum(1)
    Q = (A[1] @ A[2] @ A[3]).transpose(0, 2, 1)                             # Q[0-state, 1-state]
    pair = A[0] * Q
    return Z, np.stack(marg, 1) / Z[:, None, None], pair / Z[:, None, None]

def sign_mean(m):
    """mean of sign(cos theta) for a smooth density given on the grid (Fourier, exact for band-limited densities)"""
    c = np.fft.rfft(m, axis=-1).real
    tot = 0
    for k in range(1, NT // 2, 2):
        tot = tot + 2 * c[..., k] * (2 / (np.pi * k)) * math.sin(k * math.pi / 2)
    return tot / c[..., 0]

# ----------------------------------------------------------------------------------------------------------------
# Claim 4: correlation inequalities (Lemmas 1, 5(c), 6(b))
# ----------------------------------------------------------------------------------------------------------------
def claim4(rng):
    worst = dict(phase=9., gap=9., b2=9., mono=9., ising=9.); neg = 0
    for t in range(150):
        be = rng.choice([.3, 1., 2., 3.]); J = be * rng.random((1, 4)); h = 2 * be * rng.random(4); ph = 2 * np.pi * rng.random(4)
        arb = np.exp(h[:, None] * np.cos(TH[None] - ph[:, None]))[None]
        al = np.exp(h[:, None] * np.cos(TH[None]))[None]
        fr = np.ones((1, 4, NT))
        _, ma, pa = xy_cycle(J, arb); _, m0, p0 = xy_cycle(J, al); _, mf, pf = xy_cycle(J, fr)
        worst['phase'] = min(worst['phase'], (p0 * COSD).sum() - (pa * COSD).sum(), ((m0 - ma) @ np.cos(TH)).min())
        # unsigned boundary: outside spin with fixed |cos|, |sin| and summed signs, independent for each site
        c, s = np.abs(np.cos(ph)), np.abs(np.sin(ph))
        un = (np.cosh(h[:, None] * c[:, None] * np.cos(TH)[None]) * np.cosh(h[:, None] * s[:, None] * np.sin(TH)[None]))[None]
        _, mu, pu = xy_cycle(J, un)
        csum = np.cos(TH[:, None] + TH[None])
        worst['gap'] = min(worst['gap'], (p0 * csum).sum() - abs((pu * COSD).sum() - (pf * COSD).sum()))
        worst['b2'] = min(worst['b2'], ((m0 @ np.cos(2 * TH)) - np.abs(mu @ np.cos(2 * TH))).min())
        _, m2, p2 = xy_cycle(1.1 * J, al)
        worst['mono'] = min(worst['mono'], ((m2 - m0) @ np.cos(2 * TH)).min(), (p2 * COSD).sum() - (p0 * COSD).sum())
        # Ising: |<s_A>_h| <= <s_A>_|h| on 5 sites, exact enumeration
        S = np.array(list(itertools.product([1, -1], repeat=5))); Jm = np.triu(be * rng.random((5, 5)), 1); hh = be * rng.normal(size=5)
        E = np.einsum('ki,ij,kj->k', S, Jm, S)
        w1, w2 = np.exp(E + S @ hh), np.exp(E + S @ np.abs(hh))
        for A in ((0,), (0, 1), (1, 2, 3), (0, 1, 2, 4)):
            pr = S[:, A].prod(1); worst['ising'] = min(worst['ising'], (pr @ w2) / w2.sum() - abs(pr @ w1) / w1.sum())
        # negative control: with couplings of both signs the first inequality must fail for some instances
        Js = J * np.array([[1, -1, 1, 1]])
        _, _, q0 = xy_cycle(Js, al); _, _, qa = xy_cycle(Js, arb)
        neg += (q0 * COSD).sum() - (qa * COSD).sum() < -1e-6
    note("smallest margins: " + ", ".join(f"{k} {v:.2e}" for k, v in worst.items()) + f". Control with a negative coupling fails in {neg} of 150 cases")
    return min(worst.values()) > -1e-10 and neg > 0

# ----------------------------------------------------------------------------------------------------------------
# Claim 1 tests: O(3) on the 2 x 2 box, all states (a, sign, theta) of a site, product quadrature
# ----------------------------------------------------------------------------------------------------------------
def o3_states(na=10):
    x, w = np.polynomial.legendre.leggauss(na); a = (x + 1) / 2; w = w / 2
    A, S, T = np.meshgrid(np.arange(na), [1, -1], TH, indexing='ij'); A = A.ravel()
    r = np.sqrt(1 - a[A] ** 2)
    v = np.stack([r * np.cos(T.ravel()), r * np.sin(T.ravel()), S.ravel() * a[A]], 1)
    return v, w[A] / (2 * NT)

def cyc_marg(Ks, Ds):
    """marginals of the four sites for edge matrices Ks[e] (site e to e+1) and site weights Ds[x]"""
    A = [Ks[e] * Ds[(e + 1) % 4][None, :] for e in range(4)]
    L, R = A[0] @ A[1], A[2] @ A[3]
    m0 = np.einsum('ij,ji->i', L, R); m2 = np.einsum('ij,ji->i', R, L)
    L, R = A[1] @ A[2], A[3] @ A[0]
    m1 = np.einsum('ij,ji->i', L, R); m3 = np.einsum('ij,ji->i', R, L)
    return [m / m.sum() for m in (m0, m1, m2, m3)]

def claim1(rng):
    v, w = o3_states(); a2 = v ** 2; dot = v @ v.T
    worst = dict(aligned_gap=9., low=9., three_copy_up=9., three_copy_low=9., conn=9.); ctrl = 0; quad = 0.; n = 0
    for be in (.3, 1., 2., 3.):
        K = [np.exp(be * dot)] * 4
        mf = cyc_marg(K, [w] * 4); quad = max(quad, max(abs(m @ a2 - 1 / 3).max() for m in mf))
        # aligned boundary e_3: every site of the 2x2 box has two outside neighbours
        al = [w * np.exp(2 * be * v[:, 2])] * 4
        m = cyc_marg(K, al); p = [mm @ np.sign(v[:, 2]) for mm in m]; e = [mm @ a2 for mm in m]
        for x in range(4):
            worst['aligned_gap'] = min(worst['aligned_gap'], 1 / 3 + 2 / 3 * p[x] - e[x][2])
            worst['low'] = min(worst['low'], e[x][0] - (1 / 3 - p[x] / 3))
        lowv = e[0][0]                                                      # E (s^1)^2 under boundary e_3 = low value
        ctrl += e[0][2] > 1 / 3 + 1e-3 and e[0][2] - 1 / 3 > p[0] / 3          # the constant 2/3 cannot be replaced by 1/3
        for t in range(6):
            # outside: random moduli, signs summed. Outside pairs next to edges 01 and 23 have locked signs (strong coupling)
            mo = np.abs(rng.normal(size=(8, 3)) * rng.choice([.05, 1., 1.], size=(8, 3))); mo /= np.linalg.norm(mo, axis=1)[:, None]
            single = [w * np.prod(np.cosh(be * v * mo[x]), 1) for x in range(4)]
            KK = list(K)
            for e_, (x, y) in ((0, (0, 1)), (2, (2, 3))):
                f = 1.
                for i in range(3): f = f * np.cosh(be * (v[:, i][:, None] * mo[4 + x][i] + v[:, i][None, :] * mo[4 + y][i]))
                KK[e_] = K[e_] * f
            mm = cyc_marg(KK, single)
            for x in range(4):
                q = mm[x] @ a2; n += 1
                worst['three_copy_low'] = min(worst['three_copy_low'], q.min() - lowv)
                worst['three_copy_up'] = min(worst['three_copy_up'], 1 / 3 + 2 / 3 * p[x] - q.max())
    # Lemma 7 (connection probability against the one-point function) on a chain of sites, end site 3 next to the boundary
    for be in (.3, 1., 2., 3.):
        Kc = np.exp(be * dot)
        f = [w * np.exp(be * v[:, 2])]
        for k in range(3): f.append(w * (Kc @ f[-1]))
        # site 3 (far end): law f[3]. site 2: f[2] times the free end
        l3 = f[3] / f[3].sum(); l2 = f[2] * (Kc @ w); l2 /= l2.sum()
        worst['conn'] = min(worst['conn'], 2 * be * (l2 @ v[:, 2]) - l3 @ np.sign(v[:, 2]))
    note("smallest margins: " + ", ".join(f"{k} {x:.2e}" for k, x in worst.items()) + f". {n} site laws with random outside moduli. Free symmetry error {quad:.1e}")
    note(f"control: with 1/3 in place of 2/3 the aligned bound fails for {ctrl} of 4 temperatures")
    return min(worst.values()) > -1e-9 and quad < 1e-9 and ctrl > 0

# ----------------------------------------------------------------------------------------------------------------
# Claim 2 tests: O(4) on the 2 x 2 box. s = (rho u, rho' v). Sum over rho^2 at the 4 sites, two XY models for each choice
# ----------------------------------------------------------------------------------------------------------------
def claim2(rng):
    nr = 7; x, w = np.polynomial.legendre.leggauss(nr); ph = (x + 1) * np.pi / 4; w = w * np.pi / 4 * 2 * np.sin(ph) * np.cos(ph); w /= w.sum()
    idx = np.array(list(itertools.product(range(nr), repeat=4))); rho = np.sin(ph)[idx]; rh2 = np.cos(ph)[idx]; W = w[idx].prod(1)
    nx = np.roll(np.arange(4), -1)
    worst = dict(gap4=9., order_up=9., order_low=9., sum_rule=9., ring_quenched=9.); viol = 0
    for be in (.5, 1., 2.):
        J1, J2 = be * rho * rho[:, nx], be * rh2 * rh2[:, nx]
        one = np.ones((len(idx), 4, NT))
        fld = lambda r, c: np.exp(c * be * r[:, :, None] * np.cos(TH)[None, None])
        Z1f, _, pf = xy_cycle(J1, one); Z2f, _, _ = xy_cycle(J2, one)
        Z1a, ma, pa = xy_cycle(J1, fld(rho, 2));
        Pal = W * Z1a * Z2f; Pal /= Pal.sum(); Pfr = W * Z1f * Z2f; Pfr /= Pfr.sum()
        s1 = (Pal[:, None] * rho ** 2 * (ma @ np.cos(TH) ** 2)).sum(0); p = (Pal[:, None] * sign_mean(ma)).sum(0)
        r2 = (Pal[:, None] * rho ** 2).sum(0)
        worst['gap4'] = min(worst['gap4'], (1 / 4 + 3 / 4 * p - s1).min(), (1 / 2 + p / 2 - r2).min())
        worst['sum_rule'] = min(worst['sum_rule'], 1e-6 - abs((Pfr[:, None] * rho ** 2).sum(0) - .5).max())
        # quenched ring bound: unsigned outside against free, for each rho
        c = rng.random(4) * np.pi / 2
        un = np.cosh(2 * be * rho[:, :, None] * (np.cos(c)[:, None] * np.cos(TH)[None])[None]) * np.cosh(2 * be * rho[:, :, None] * (np.sin(c)[:, None] * np.sin(TH)[None])[None])
        _, _, pu = xy_cycle(J1, un); csum = np.cos(TH[:, None] + TH[None])
        worst['ring_quenched'] = min(worst['ring_quenched'], ((pa * csum).sum((1, 2)) - np.abs((pu * COSD).sum((1, 2)) - (pf * COSD).sum((1, 2)))).min(),
                                     (sign_mean(ma)[:, 0] + sign_mean(ma)[:, 1] - (pa * csum).sum((1, 2))).min())
        # order for rho when only rho is given outside: outside spins with modulus R in the first plane, free phases (Bessel I0)
        for t in range(3):
            R = rng.random(4); S = np.sqrt(1 - R ** 2)
            g1 = np.i0(2 * be * rho * R).prod(1); g2 = np.i0(2 * be * rh2 * S).prod(1)
            Q = W * Z1f * g1 * Z2f * g2; Q /= Q.sum(); m = (Q[:, None] * rho ** 2).sum(0)
            worst['order_up'] = min(worst['order_up'], (r2 - m).min()); worst['order_low'] = min(worst['order_low'], (m - (1 - r2)).min())
    # control: why O(4) needs the extra step. Star of proof.md, Remark 2: outside moduli on perpendicular axes, the ratio is not monotone
    be = 2.; kap = be * np.linspace(0, 1, 6)
    y = np.exp(kap[:, None, None] * COSD)
    pin = np.cosh(be * np.cos(TH)), np.cosh(be * np.sin(TH))
    out = np.prod([(y * (q / q.sum())).sum(2) for q in (pin[0], pin[0], pin[1], pin[1])], 0).mean(1); fre = ((y / NT).sum(2) ** 4).mean(1)
    rat = np.log(fre / out); viol = rat[-1]
    note("smallest margins: " + ", ".join(f"{k} {v:.2e}" for k, v in worst.items()))
    note(f"control: for the star with perpendicular outside axes log(Z_free/Z_out) increases from {rat[0]:.1e} to {viol:.4f}, so the naive high side is rejected")
    return min(worst.values()) > -1e-9 and viol > 1e-2

# ----------------------------------------------------------------------------------------------------------------
# Claim 5: influence through a ring, Ising with random environment on a 9 x 9 box, transfer matrices, against Lemma 11
# ----------------------------------------------------------------------------------------------------------------
class Ising:
    """box of side m, environment M (m,m), couplings beta M M', boundary field H (m,m). Row transfer."""
    def __init__(s, m):
        s.m = m; s.S = np.array(list(itertools.product([1., -1.], repeat=m)))
    def run(s, Jh, Jv, H):
        m, S = s.m, s.S
        row = [np.exp((S[:, :-1] * S[:, 1:]) @ Jh[i] + S @ H[i]) for i in range(m)]
        def up(vec, J):                                       # product of single-site 2x2 kernels
            t = vec.reshape((2,) * m)
            for j in range(m):
                k = np.array([[np.exp(J[j]), np.exp(-J[j])], [np.exp(-J[j]), np.exp(J[j])]])
                t = np.moveaxis(np.tensordot(k, t, (1, j)), 0, j)
            return t.reshape(-1)
        f = [row[0]]; lg = 0.
        for i in range(1, m):
            c = f[-1].sum(); lg += math.log(c); f[-1] = f[-1] / c
            f.append(up(f[-1], Jv[i - 1]) * row[i])
        logZ = lg + math.log(f[-1].sum())
        b = np.ones(2 ** m); mag = np.zeros((m, m))
        for i in range(m - 1, -1, -1):
            q = f[i] * b; mag[i] = (q @ S) / q.sum()
            if i: b = up(row[i] * b, Jv[i - 1]); b /= b.sum()
        return logZ, mag

def claim5(rng):
    m = 9; I = Ising(m); c = np.abs(np.arange(m) - 4); rad = np.maximum(c[:, None], c[None, :])
    nb = np.zeros((m, m)); nb[0] += 1; nb[-1] += 1; nb[:, 0] += 1; nb[:, -1] += 1
    worst = 9.; worst2 = 9.; nontriv = 0.; ctrl = 0
    for t in range(24):
        be = [.6, 1., 1.5][t % 3]
        M0 = rng.random((m, m)) ** .7; M1 = np.where(rad <= 1, rng.random((m, m)), M0)      # inside |x|<=1 changes
        zeta = rng.choice([-1., 1.], size=(m, m)) * rng.random((m, m))
        cut = np.zeros((m, m), bool)
        ring = np.argwhere(rad == 3);
        for k in rng.choice(len(ring), 3, replace=False): cut[tuple(ring[k])] = True          # three bad ring sites
        def coup(M, cutm):
            G = np.where(cutm, 0., M); return be * G[:, :-1] * G[:, 1:], be * G[:-1] * G[1:]
        def logG(M, cutm):
            Jh, Jv = coup(M, cutm); Mc = np.where(cutm, 0., M)
            return I.run(Jh, Jv, be * nb * Mc * zeta)[0] - I.run(Jh, Jv, 0 * nb)[0]
        no = np.zeros((m, m), bool)
        lhs = abs(logG(M1, no) - logG(M0, no))
        # right side: cutting cost + integral along the path of the magnetisation bound in the cut system with + boundary
        cost = 4 * be * 4 * cut.sum()
        steps = 8; tot = 0.
        for k in range(steps):
            M = M0 + (M1 - M0) * (k + .5) / steps; Jh, Jv = coup(M, cut)
            mag = I.run(Jh, Jv, be * nb * np.where(cut, 0., M))[1]
            d = np.abs(M1 - M0)
            bh = (d[:, :-1] * M[:, 1:] + d[:, 1:] * M[:, :-1]) * (mag[:, :-1] + mag[:, 1:]); bv = (d[:-1] * M[1:] + d[1:] * M[:-1]) * (mag[:-1] + mag[1:])
            tot += 2 * be * (bh.sum() + bv.sum()) / steps
            inner = mag[rad <= 2].max(); worst2 = min(worst2, mag[(rad == 3) & ~cut].sum() - inner)
        lhc = abs(logG(M1, cut) - logG(M0, cut))
        worst = min(worst, tot - lhc, cost + tot - lhs); nontriv = max(nontriv, lhs)
        ctrl += lhs > 1e-3 * tot                                                   # the left side is not zero by construction
    note(f"24 random environments: smallest margin {worst:.2e}, ring separation margin {worst2:.2e}, largest left side {nontriv:.3f}, control count {ctrl}")
    return worst > -1e-9 and worst2 > -1e-9 and ctrl > 0

# ----------------------------------------------------------------------------------------------------------------
# Claim 6: integer geometry and constants of the two-scale proposition (exact), spin-wave cost of Lemma 8
# ----------------------------------------------------------------------------------------------------------------
def sphere_cycle(r):
    return [(-r + i, -r) for i in range(2 * r)] + [(r, -r + i) for i in range(2 * r)] + [(r - i, r) for i in range(2 * r)] + [(-r, r - i) for i in range(2 * r)]

def claim6():
    ok = True; mx = 0
    for r, l in ((40, 1), (60, 2), (100, 3), (200, 5), (333, 7), (750, 4), (800, 10)):
        cyc = sphere_cycle(r); ok &= len(set(cyc)) == 8 * r and all(max(abs(a), abs(b)) == r for a, b in cyc)
        cen = np.array(cyc[::l]); ok &= len(cen) <= 8 * r / l + 1
        C = np.array(cyc)
        ok &= all((np.abs(cen - p).max(1) <= l).any() for p in C)                               # blocks cover the ring
        mx = max(mx, max(int((np.abs(cen - z).max(1) <= 16 * l).sum()) for z in cen))
    ok &= mx <= 200
    bookkeeping = 0
    for K in (F(1), F(7), F(1000)):
        for c0 in (F(1), F(1, 10), F(1, 10 ** 6)):
            Cp = 400 * (2 * K + 2) / c0; H = 101 * Cp; kap = min(F(1, 10 ** 5), Cp / 100, c0 / (4000 * K * H))
            n = int(10 ** 4 / kap) + 1
            l = int(kap * n); l2 = n // 1000
            J = 0; r = -(-8 * n // 10) + 8 * l; radii = []
            J = (n - 8 * l - r) // (16 * l + 1) + 1                                                  # rings r + (16l+1) j
            ok &= J >= 1 / (100 * kap) and r + (16 * l + 1) * (J - 1) + 8 * l <= n
            rs = 3 * n // 4; ok &= rs + 8 * l2 < r - 8 * l and rs - 3 * l2 >= F(74, 100) * n
            k = -(-Cp // kap)
            ok &= c0 * l * k / 200 >= (2 * K + 2) * n                                             # few bad blocks
            ok &= F(k) / J <= H                                                                    # pigeonhole, H free of kappa
            ok &= K * l * H <= c0 * l2 / 3                                                         # big scale wins
            bookkeeping += 1
    note(f"ring covers exact, at most {mx} boxes in conflict (200 allowed), constants checked for {bookkeeping} pairs (K, c0)")
    # wrong order of constants must fail: H depending on 1/kappa
    K, c0 = F(7), F(1, 10); Cp = 400 * (2 * K + 2) / c0; bad = []
    for kap in (F(1, 10 ** 6), F(1, 10 ** 9), F(1, 10 ** 12)): bad.append(K * kap * (Cp / kap) <= c0 / 3000)
    ok &= not any(bad); note("control: a single annulus (no pigeonhole) never closes the estimate: " + str(not any(bad)))
    # spin wave: sum of squared angle differences over the annulus, against the bound of Lemma 8
    good = True; vals = []
    for t in (4, 16, 64, 256):
        for k in (1, 3, 10):
            f = lambda R: (0. if R <= 2 * k else math.log(R / (2 * k)) / math.log(t / 2) if R <= t * k else 1. if R <= 2 * t * k
                           else max(0., math.log((4 * t * t * k) / R) / math.log(2 * t)))
            s = sum(4 * (2 * R + 1) * (math.pi * (f(R + 1) - f(R))) ** 2 for R in range(2 * k, 4 * t * t * k + 1))
            good &= s <= 24 * math.pi ** 2 * (1 / math.log(t / 2) + 1 / math.log(t / 2) ** 2) * (1 + 1e-12); vals.append(s)
    # number of edges between |x|=R and |x|=R+1 is 4(2R+1): exact count
    for R in (1, 2, 5, 9):
        cnt = sum(1 for (x, y) in sphere_cycle(R) for d in ((1, 0), (-1, 0), (0, 1), (0, -1)) if max(abs(x + d[0]), abs(y + d[1])) == R + 1)
        good &= cnt == 4 * (2 * R + 1)
    note(f"spin-wave cost from {vals[0]:.1f} (t=4) down to {vals[-1]:.1f} (t=256), below the stated bound in all cases: {good}")
    return ok and good

# ----------------------------------------------------------------------------------------------------------------
# Claim 3 test: the final statement itself, Monte Carlo with frustrated boundaries (shares nothing with the proof)
# ----------------------------------------------------------------------------------------------------------------
def mc(n, zeta, be, reps, sweeps, burn, rng):
    """heat bath for O(3) in B_n, zeta (2n+3,2n+3,3) boundary spins or None. Returns mean and error of three even observables"""
    m = 2 * n + 3; s = rng.normal(size=(reps, m, m, 3)); s /= np.linalg.norm(s, axis=-1, keepdims=True)
    ins = np.zeros((m, m), bool); ins[1:-1, 1:-1] = True
    s[:, ~ins] = 0. if zeta is None else zeta[~ins]
    par = np.add.outer(np.arange(m), np.arange(m)) % 2; acc = []
    idx = [np.nonzero(ins & (par == q)) for q in (0, 1)]
    for sw in range(sweeps):
        for (i, j) in idx:
            h = be * (s[:, i - 1, j] + s[:, i + 1, j] + s[:, i, j - 1] + s[:, i, j + 1]); H = np.linalg.norm(h, axis=-1) + 1e-300
            U = rng.random(H.shape); c = 1 + np.log(U + (1 - U) * np.exp(-2 * H)) / H; c = np.clip(c, -1, 1)
            e = h / H[..., None]; g = rng.normal(size=h.shape); g -= (g * e).sum(-1, keepdims=True) * e; g /= np.linalg.norm(g, axis=-1, keepdims=True)
            s[:, i, j] = c[..., None] * e + np.sqrt(1 - c * c)[..., None] * g
        if sw >= burn:
            o = s[:, n + 1, n + 1]; q = s[:, n + 1, n + 2]
            acc.append(np.stack([o[:, 2] ** 2, o[:, 0] ** 2 - o[:, 1] ** 2, (o * q).sum(-1)], 1))
    a = np.mean(acc, 0); return a.mean(0), a.std(0) / math.sqrt(reps)

def claim3(rng):
    be = 1.; big = 0.; far = 0.
    for n, reps, sw, burn in ((1, 1500, 60, 20), (8, 500, 110, 50)):
        m = 2 * n + 3; X, Y = np.meshgrid(np.arange(m) - n - 1, np.arange(m) - n - 1, indexing='ij'); th = np.arctan2(Y, X)
        z = np.zeros((4, m, m, 3)); z[0, ..., 2] = 1; z[1, ..., 2] = np.where(X >= 0, 1, -1)
        z[2, ..., 0], z[2, ..., 1] = np.cos(th), np.sin(th); r = rng.normal(size=(m, m, 3)); z[3] = r / np.linalg.norm(r, axis=-1, keepdims=True)
        f, ef = mc(n, None, be, reps, sw, burn, rng); line = []
        for name, zz in zip(("aligned", "wall", "winding", "random"), z):
            g, eg = mc(n, zz, be, reps, sw, burn, rng); d = np.abs(g - f) / np.hypot(eg, ef); line.append(f"{name} {d.max():.1f}")
            if n == 1: big = max(big, d.max())
            else: far = max(far, d.max())
        note(f"n={n}: largest deviation from the free state in standard errors: " + ", ".join(line))
    return big > 8 and far < 4.5

if __name__ == '__main__':
    rng = np.random.default_rng(20261230)
    tail = "The theorem itself rests on proof.md."
    report(1, claim1(rng), "O(3): gap bound and three-component sandwich hold on the 2x2 box. " + tail)
    report(2, claim2(rng), "O(4): gap bound, order of rho and quenched bound hold on the 2x2 box. " + tail)
    report(3, claim3(rng), "Monte Carlo at beta=1: boundary effect visible at n=1, within noise at n=8. " + tail)
    report(4, claim4(rng), "correlation inequalities hold on random 4-cycles and 5-site Ising systems.")
    report(5, claim5(rng), "influence bound through a ring with cut sites holds on 9x9 random Ising systems.")
    report(6, claim6(), "ring geometry, order of constants and spin-wave cost are as stated.")
    sys.exit(0 if len(RESULT) == 6 and all(RESULT.values()) else 1)

````

### TOOL RESULT  2026-12-30T17:32:12

````
File created successfully at: /WORK/PC-8100084/out/verify.py (file state is current in your context — no need to Read it back)
````

## ASSISTANT  2026-12-30T17:32:14

I'll run the six claim tests as separate parallel processes, so a slow one doesn't hold up the others.

### TOOL CALL Bash  2026-12-30T17:32:16

````
command:
cd /WORK/PC-8100084; mkdir -p t; cat > t/one.py <<'E'
import sys,runpy,time,numpy as np
g=runpy.run_path(sys.argv[1]); k=sys.argv[2]; f=g['claim'+k]; t=time.time()
rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 20261230)
print('claim',k,f() if k=='6' else f(rng),'%.1fs'%(time.time()-t))
E
export OMP_NUM_THREADS=1; for k in 1 2 3 4 5 6; do timeout 115 python3 -I t/one.py out/verify.py $k > t/c$k.log 2>&1 & done; wait; tail -n 7 t/c?.log | cut -c1-420
for f in p4 pei; do echo "== $f"; grep -a -n -i -E "unique|every (infinite-volume )?Gibbs|O\(3\)|even observ" dl/z/$f.txt | cut -c1-240 | head -14; done

description:
Run the six claim tests in parallel and grep close PDFs
````

### TOOL RESULT  2026-12-30T17:32:30

````
[1]   Done                    timeout 115 python3 -I t/one.py out/verify.py $k > t/c$k.log 2>&1
[2]   Done                    timeout 115 python3 -I t/one.py out/verify.py $k > t/c$k.log 2>&1
[4]   Done                    timeout 115 python3 -I t/one.py out/verify.py $k > t/c$k.log 2>&1
[5]-  Done                    timeout 115 python3 -I t/one.py out/verify.py $k > t/c$k.log 2>&1
[3]-  Done                    timeout 115 python3 -I t/one.py out/verify.py $k > t/c$k.log 2>&1
[6]+  Done                    timeout 115 python3 -I t/one.py out/verify.py $k > t/c$k.log 2>&1
==> t/c1.log <==
   smallest margins: aligned_gap 1.79e-01, low 8.97e-02, three_copy_up 2.24e-01, three_copy_low 6.79e-03, conn 4.43e-04. 96 site laws with random outside moduli. Free symmetry error 5.6e-16
   control: with 1/3 in place of 2/3 the aligned bound fails for 2 of 4 temperatures
claim 1 True 0.9s

==> t/c2.log <==
   smallest margins: gap4 2.16e-01, order_up 1.35e-02, order_low 1.06e-02, sum_rule 1.00e-06, ring_quenched 4.00e-04
   control: for the star with perpendicular outside axes log(Z_free/Z_out) increases from 0.0e+00 to 0.0335, so the naive high side is rejected
claim 2 True 0.6s

==> t/c3.log <==
   n=1: largest deviation from the free state in standard errors: aligned 61.1, wall 0.9, winding 26.7, random 10.1
   n=8: largest deviation from the free state in standard errors: aligned 1.6, wall 1.1, winding 1.4, random 1.8
claim 3 True 13.2s

==> t/c4.log <==
   smallest margins: phase 1.46e-04, gap 4.63e-04, b2 6.09e-06, mono 1.80e-06, ising 0.00e+00. Control with a negative coupling fails in 30 of 150 cases
claim 4 True 0.1s

==> t/c5.log <==
   24 random environments: smallest margin 1.67e-01, ring separation margin 2.98e+00, largest left side 0.267, control count 6
claim 5 True 0.8s

==> t/c6.log <==
   ring covers exact, at most 49 boxes in conflict (200 allowed), constants checked for 9 pairs (K, c0)
   control: a single annulus (no pigeonhole) never closes the estimate: True
   spin-wave cost from 153.1 (t=4) down to 28.9 (t=256), below the stated bound in all cases: True
claim 6 True 3.6s
== p4
93:                In particular |E(sx·sy)| ≤ nC d(x,y)   for x 6= y. Every Gibbs state is invariant under simultaneous
98:                rotation-invariant function of several spins could still distinguish states. We make no uniqueness
1092:                in every Gibbs state of the rotator with coupling BJ. To see this, write sx = (cosθx,sinθx) and
1122:                approximation on all ﬁnite products gives a unique free limit, translation invariant and Gibbs.
1413:               prove uniqueness among translation-invariant equilibrium states in the absence of spontaneous
1419:               this would imply uniqueness, by averaging arbitrary local tests over the rotation group.
1461:        [3] J. Bricmont, J. R. Fontaine and L. J. Landau. On the uniqueness of the equilibrium state for
1498:       [19] A. Messager, S. Miracle-Solé and C.-E. Pﬁster. Correlation inequalities and uniqueness of the
== pei
101:                of couplings on the nearest-neighbour edges of Z2 with ♣b ♣ ≤ β for every edge. Every Gibbs measure
109:                 does not assert that the Gibbs measure is unique.
176:                 decay of general truncated correlations, such as those of the bond energies σx · σy, nor uniqueness
177:                 of the inĄnite-volume Gibbs measure. In [5], decay of general correlations and uniqueness of the
330:                                 uniqueness of the invariant probability measure on S .
````

### TOOL CALL Bash  2026-12-30T17:34:05

````
command:
cd /WORK/PC-8100084; P="python3 -I /TOOLS/read_paper.py"; UA="Mozilla/5.0 (compatible; generic-research-client)"
($P 2611.04908 --lines 29-47 | cut -c1-700) ; $P 2611.04908 --grep "partial B" | cut -c1-260 | head -4
($P 1707.00520 > t/dc.txt; head -5 t/dc.txt; F=$(ls /PAPERS/1707.00520.txt); grep -n -i -E "Edwards|Griffiths|FKG|comparison between|monoton" $F | cut -c1-170 | head -24) &
(curl -s -m 40 -A "$UA" https://api.github.com/repos/openai/math/contents/preprints | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for e in d if isinstance(d,list) else [d]:
  n=e.get('name',str(e)[:200])
  if any(w in n.lower() for w in ('o(','o4','o-','sigma','on-models','continuum')): print(n)" > t/oai.txt; head -20 t/oai.txt) &
wait
sed -n '92,112p;1408,1424p' dl/z/p4.txt | cut -c1-200; sed -n '99,112p;172,182p' dl/z/pei.txt | cut -c1-200

description:
Read box conventions, background notes and uniqueness disclaimers
````

### TOOL RESULT  2026-12-30T17:34:06

````
29: ## 1 Introduction
   30: 
   31: For integers $\mathsf{N}\geq 1$, we study the spin $O(\mathsf{N})$ model, in particular, the Heisenberg model (where $\mathsf{N}=3$) on the square lattice. Consider a finite graph $G=(V,E)\subset\mathbb{Z}^{2}$, and let $\partial V:=\{u\in V:v\sim u\text{ for some }v\in\mathbb{Z}^{2}\setminus V\}$ be the inner boundary of $V$ (here $u\sim v$ means $|u-v|_{2}=1$). Let $\mathbb{S}^{\mathsf{N}-1}\subset\mathbb{R}^{\mathsf{N}}$ be the $(\mathsf{N}-1)$-sphere. For $a,b\in\mathbb{R}^{\mathsf{N}}$, we write $a\cdot b=\sum_{i=1}^{\mathsf{N}}a^{i}b^{i}$ where $a^{i}$ and $b^{i}$ are the $i$th coordinates of $a$ and $b$. For a spin configuration $\sigma=(\sigma_{v})_{v\in V}\in(\mathbb{S}^{\mat
   32: 
   33: $H_{G}(\sigma):=-\sum_{u\sim v:\,u,v\in V}\sigma_{u}\cdot\sigma_{v}.$
   34: 
   35: (1.1)
   36: 
   37: For a temperature $T>0$ and boundary condition $\zeta\in(\mathbb{S}^{\mathsf{N}-1})^{\partial V}$, define the Gibbs measure $\langle\cdot\rangle^{\zeta}_{G,T}$ by
   38: 
   39: $\langle F(\sigma)\rangle^{\zeta}_{G,T}:=\frac{1}{Z^{\zeta}_{G,T}}\int F(\sigma)e^{-\frac{1}{T}H_{G}(\sigma)}\delta(\sigma|_{\partial V}-\zeta)d\sigma,\quad Z^{\zeta}_{G,T}:=\int e^{-\frac{1}{T}H_{G}(\sigma)}\delta(\sigma|_{\partial V}-\zeta)d\sigma$
   40: 
   41: (1.2)
   42: 
   43: for all measurable $F$, where $\delta(\sigma|_{\partial V}-\zeta)=\prod_{v\in\partial V}\delta(\sigma_{v}-\zeta_{v})$ is the product of Dirac masses and $d\sigma=\prod_{v\in V}d\sigma_{v}$ is the product of Haar measures.
   44: 
   45: The main result of this paper is to prove Polyakov’s prediction [ 39 ] on the exponential decay in two dimensions.
   46: Let $B_{L}:=B(o,L)\subset\mathbb{Z}^{2}$ be the two-dimensional box centered at $o$ with side length $L\geq 1$.
   47: 
   57: where $\zeta_{v}\equiv\zeta_{*}$ for every $v\in\partial B_{L}$ and $\zeta_{*}\in\mathbb{S}^{\mathsf{N}-1}$ is an arbitrarily chosen spin.
  450: Consider two regions $B_{1}\subset B_{2}$ and a boundary condition $\eta$ on $\partial B_{2}$. Let $\Xi$ be the collection of boundary conditions on $\partial B_{1}$.
  452: Then, for all local time conditions $\beta$ and every event $\mathcal{A}$ measurable with respect to loops and excursions on $B_{1}$ (by excursion on $B_{1}$ we mean segments of loop or excursion from larger boxes cut at $\partial B_{1}$), we have
 1414: Thus, when considering local time configurations, the spin boundary condition is equivalent to the local time boundary condition $\bar{\mathsf{b}}$, where $\bar{\mathsf{b}}$ is obtained from $\mathsf{b}$ by $\bar{\mathsf{b}}_{v}^{\mathsf{i}}=\beta(\math
cache file: /PAPERS/1707.00520.txt (5624 lines)
# Lectures on the Ising and Potts models on the hypercubic lattice

arXiv:1707.00520 (fetched 2026-12-29)

371:where $\sigma_{A}:=\prod_{x\in A}\sigma_{x}$ and $\mathcal{F}_{A}$ is the event that every cluster of $\omega$ intersects $A$ an even number of times. In particular, 
380:#### 1.3.1 Positive association and monotonicity
388:The random-cluster model with cluster-weight $q\geq 1$ enjoys some monotonicity properties regarding increasing events, and this special feature makes it more conveni
390:From now on, we always assume that the cluster-weight is larger or equal to 1, so that we will have the proper monotonicity properties (listed below).
462:(Comparison between boundary conditions) For any increasing event $\mathcal{A}$ and $\xi^{\prime}\geq\xi$ (meaning that the partition $\xi^{\prime}$ is coarser than t
470:(Monotonicity) For any increasing event $A$ and any $p^{\prime}\geq p$ ,
482:(FKG)
484:The assumption $q\geq 1$ is not simply technical: the different properties above fail when $q<1$. For instance, a short computation on a small graph shows that the ra
486:One important feature of the comparison between boundary conditions is that the free and wired boundary conditions are extremal in the following sense: for any increa
505:For ( FKG ), we need to be slightly more c
[... 9949 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:34:11

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"
grep -i -E "sigma|classical-On|continuum-lim|mass" t/oai.txt | head; mkdir -p dl/oai
curl -s -L -m 100 -A "$UA" "https://raw.githubusercontent.com/openai/math/main/preprints/Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026/paper.pdf" -o dl/oai/exp.pdf; ls -la dl/oai; timeout 80 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/oai/exp.txt dl/oai/exp.pdf 2>/dev/null; grep -a -n -i -E "Theorem 1\.|Corollary 1\.|unique|nonperiodic|every finite" dl/oai/exp.txt | cut -c1-220 | head -30

description:
Open the free-decay paper and find its theorem and scope
````

### TOOL RESULT  2026-12-30T17:34:13

````
Exact-mass-asymptotics-for-the-two-dimensional-O4-lattice-model-October-5-2026
Exponential-decay-in-two-dimensional-classical-On-models-September-23-2026
Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026
The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026
total 388
drwxrwxr-x 2 user user   4096 Dec 30 17:34 .
drwxrwxr-x 5 user user   4096 Dec 30 17:34 ..
-rw-rw-r-- 1 user user 385951 Dec 30 17:34 exp.pdf
27:                 Theorem 1.1. For every integer n ≥ 3 and every Ąnite β > 0, there are constants A = A(n,β) < ∞
33:                 Corollary 1.2 (Free-boundary limits). Let Λ = [−L,L] ∩Z , with all its nearest-neighbor edges,
41:                with the constants of Theorem 1.1. Every subsequential local weak limit of these laws satisĄes the
44:                    The volume-uniform estimate also gives Ąnite spin susceptibility in each limit from Corollary 1.2:
49:                the low-temperature correlation-length asymptotic or prove uniqueness of inĄnite-volume Gibbs
61:                Their theorem rules out an exponential upper bound in that regime, so Theorem 1.1 cannot extend
70:                pp. 2Ű3]. Theorem 1.1 resolves its spin-correlation formulation positively for the free-boundary
71:                laws (1.1) and their limits in Corollary 1.2.
78:                exponentially after averaging over the environment [2, Theorem 1.5]. Percolation of the strongly
127:             three-component estimate survives this conditioning. This proves Theorem 1.1 for every integer
128:             n≥3andthen Corollary 1.2.
998:                Proof of Theorem 1.1 and Corollary 1.2. For n = 3, Equation (4.6) and Proposition 4.7 give
1014:                Taking A = nA and m = m proves Theorem 1.1.
1018:                σ 7→ σ ·σ converges along it. Its limit therefore satisĄes the same bound. This proves Corollary 1.2
1020:                without a uniqueness assertion.
````

### TOOL CALL Bash  2026-12-30T17:34:18

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; sed -n '14,56p' dl/oai/exp.txt | cut -c1-190
B=https://raw.githubusercontent.com/openai/math/main/preprints
(curl -s -L -m 100 -A "$UA" "$B/Sharp-mass-bounds-for-the-two-dimensional-O4-model-September-23-2026/paper.pdf" -o dl/oai/o4.pdf; timeout 90 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/oai/o4.txt dl/oai/o4.pdf 2>/dev/null) &
(curl -s -L -m 100 -A "$UA" "$B/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/paper.pdf" -o dl/oai/o3.pdf; timeout 90 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/oai/o3.txt dl/oai/o3.pdf 2>/dev/null) & wait
for f in o4 o3; do echo "== $f $(wc -l < dl/oai/$f.txt)"; grep -a -n -i -E "uniqueness|nonperiodic|every possible|every Gibbs|DLR|Corollary 1.2" dl/oai/$f.txt | cut -c1-230 | head -14; done

description:
Read theorem statement and uniqueness remarks in the three OpenAI papers
````

### TOOL RESULT  2026-12-30T17:35:09

````
under weakening ferromagnetic couplings.
                    Let G = (V,E) be a Ąnite subgraph of the nearest-neighbor square lattice, and let b = (be)
                 satisfy 0 ≤ b ≤ β < ∞. At each vertex put a spin σ ∈ Sn−1. Write                                     e∈E
                              e                                         x
                                          (n)         1       X                 Y
                                                                                
                                       dµ    (σ) =       exp          b   σ ·σ         dω     (σ ),                  (1.1)
                                          G,b       Z(n)               xy x    y          n−1   x
                                                     G,b       ¶x,y♢∈E             x∈V
                 where ω      is uniform probability measure on the unit sphere. There are no Ąxed boundary spins
                         n−1                                                                                   (n)
                 in (1.1), and no external Ąeld or additional interaction. Expectations are denoted by ⟨·⟩        .
                                                                                                               G,b
                 Theorem 1.1. For every integer n ≥ 3 and every Ąnite β > 0, there are constants A = A(n,β) < ∞
                and m=m(n,β)>0 such that, for every Ąnite nearest-neighbor square-lattice subgraph G, every
                strength array b ∈ [0,β]E, and all x,y ∈ V ,
                                                0 ≤ ⟨σ ·σ ⟩(n) ≤ Aexp(−m∥x−y∥ ):                                     (1.2)
                                                       x    y G,b                      2
                                                                             2     2
                 Corollary 1.2 (Free-boundary limits). Let Λ = [−L,L] ∩Z , with all its nearest-neighbor edges,
                                                                 L                                      2
                 free boundary conditions, and constant strength β > 0. For every n ≥ 3 and x ∈ Z ,
                                                                   (n) 
                                                                             −m∥x∥
                                                   limsup ⟨σ ·σ ⟩         ≤Ae         2,                             (1.3)
                                                             0   x Λ ,β
                                                    L→∞              L
                with the constants of Theorem 1.1. Every subsequential local weak limit of these laws satisĄes the
                same two-point bound.
                                                                    1
                    The volume-uniform estimate also gives Ąnite spin susceptibility in each limit from Corollary 1.2:
                          P                                 P       −m∥x∥
                the sum     x∈Z2⟨σ0 · σx⟩ is bounded by A     x∈Z2 e      2 < ∞. The result concerns the spin two-
                point function. A full transfer gap would additionally control covariances of all local observables,
                including rotation-invariant bond energies, and requires a separate argument. We do not identify
                the low-temperature correlation-length asymptotic or prove uniqueness of inĄnite-volume Gibbs
                states. The constants may deteriorate as β → ∞.
                1.1    Historical context and the problem
                Mermin and Wagner proved the foundational no-order theorem for quantum Heisenberg systems [16];
                Mermin then gave a direct classical argument [15]. McBryan and Spencer used complex spin
                rotations to obtain algebraic upper bounds on two-dimensional correlations [14]. Gagnebin and
                Velenik extended 
[... 3188 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:35:16

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; D=The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026
F=$(curl -s -m 20 -A "$UA" "https://api.github.com/repos/openai/math/contents/preprints/$D" | python3 -I -c "
import json,sys
print('\n'.join(e['name'] for e in json.load(sys.stdin) if e['name'].endswith('.pdf')))"); echo "$F"; f=$(echo "$F" | grep -i continuum | head -1); [ -z "$f" ] && f=$(echo "$F" | head -1)
curl -s -L -m 50 -A "$UA" "https://raw.githubusercontent.com/openai/math/main/preprints/$D/$f" -o dl/oai/o3.pdf; ls -la dl/oai/o3.pdf; timeout 50 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/oai/o3.txt dl/oai/o3.pdf 2>/dev/null; grep -a -n -i -E "Theorem 1\.1|periodic thermodynamic|uniqueness|Gibbs" dl/oai/o3.txt | cut -c1-220 | head -12

description:
Fetch the O(3) continuum paper and find its state definition

run_in_background:
True
````

### TOOL RESULT  2026-12-30T17:35:16

````
Command running in background with ID: btc08fbta. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8100084; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Write  2026-12-30T17:38:34

````
file_path:
/WORK/PC-8100084/out/proof.md

content:
# The two-dimensional classical Heisenberg model forgets every boundary condition exponentially fast

Contents: 0 Results. 1 Notation and inputs. 2 Correlation inequalities. 3 Stochastic orders. 4 Gaps. 5 Decay for aligned boundaries.
6 From moduli to spins. 7 The two-scale proposition. 8 Influence through a ring. 9 Mixing when signs are summed. 10 Proof of Theorems A and B.
11 Proof of Theorem C. 12 Remarks, scope, and what stays open.

## 0. Results

Spins $s_x\in S^{N-1}$ sit on $\mathbb Z^2$. Each edge $e=xy$ has a strength $J_e\in[0,\beta]$ and the weight is $\exp(\sum_e J_e\,s_x\cdot s_y)$ with respect to the product of uniform measures.
$|x|$ is the sup norm and $B_L=\{|x|\le L\}$. For $\zeta\in(S^{N-1})^{\mathbb Z^2\setminus B_L}$ let $P^\zeta_L$ be the measure in $B_L$ with outside spins $\zeta$, and $P^f_L$ the measure with free boundary.
$\|\cdot\|$ is total variation distance, $\sup_F|\mu(F)-\mu'(F)|$.

**Theorem A (N = 3, every temperature).** For every $\beta<\infty$ there are $C,c>0$, depending only on $\beta$, such that for all strengths $J_e\in[0,\beta]$, all $L\ge1$ and all boundary conditions $\zeta$,
$$\|P^\zeta_L|_{B_{L/4}}-P^f_L|_{B_{L/4}}\|\le Ce^{-cL}.$$

**Theorem B (N = 4, every temperature).** The same bound holds for $N=4$ when all $J_e=\beta$.

**Theorem C (consequences, $N\in\{3,4\}$, all $J_e=\beta$, every $\beta<\infty$).**
1. There is exactly one infinite-volume Gibbs measure $\mu_\beta$ (DLR sense, translation invariance is not assumed). It is invariant under all lattice symmetries and under $O(N)$.
2. The free measures, the periodic measures on tori of side at least $2L+3$, and all measures $P^\zeta_L$ converge to $\mu_\beta$ on $B_{L/4}$ in total variation, with error at most $Ce^{-cL}$, uniformly in $\zeta$. In particular $|\langle s_0\rangle^\zeta_L|\le 2Ce^{-cL}$ for every $\zeta$.
3. If $f$ depends on the spins in $B_r$ and $g$ on the spins outside $B_d$ with $d\ge4r$, $d \ge 1$, both bounded and measurable, then $|\mathrm{Cov}_{\mu_\beta}(f,g)|\le 4C\|f\|_\infty\|g\|_\infty e^{-cd}$. Even observables such as the bond energy are included.
4. The pressure is continuously differentiable in $\beta$ on $(0,\infty)$, with derivative $2\langle s_0\cdot s_{(1,0)}\rangle_{\mu_\beta}$.

The constants are not explicit and may get very bad as $\beta$ grows.

## 1. Notation and inputs

**Inputs.** The proof uses one published theorem about spin decay for each $N$. Both are from 2026 and neither has been refereed as far as we know.

* **(D)** (OpenAI, *Exponential decay in two-dimensional classical O(n) models*, 23 September 2026, Theorem 1.1. The Lean scope file `lean/docs/215.md` describes the same statement.) For $n\ge3$ and $\beta<\infty$ there are $A,m>0$ with $0\le\langle s_x\cdot s_y\rangle_{U}\le Ae^{-m|x-y|}$ for every finite subgraph $U$ of $\mathbb Z^2$ with free boundary and all strengths in $[0,\beta]$. We use it for $n=3$ only. It is the only input of Theorem A. (The source uses the Euclidean norm, which is at least the sup norm.)
* **(DHY)** (Ding, Huang, Yang, arXiv:2611.04908, Theorem 1.1, formula (1.3).) For $N\ge3$ and all $J_e=\beta$, the spin at the centre of a box of side $L$ with a constant boundary spin has mean of norm at most $C e^{-cL}$. We use it for $N=4$. For $N=3$ and constant strengths it can replace (D), see Remark 12.2.

**Conventions.** $C,c>0$ depend on $\beta$ only and may change from line to line. $B_n(z)=\{|x-z|\le n\}$. For finite $D\subset\mathbb Z^2$, $P_D$ is the free measure on $D$, and $P^e_D$ is the measure on $D$ with all outside neighbours equal to $e\in S^{N-1}$. $e_1,\dots,e_N$ is the standard basis. $y\sim x$ means neighbours. An edge "of $D$" has at least one end in $D$ when a boundary is present, and both ends in $D$ when it is free. "Law $\nu$ is below $\nu'$" ($\nu\preceq\nu'$) means $\nu(\varphi)\le\nu'(\varphi)$ for all bounded increasing $\varphi$. Conditional laws are regular conditional laws. All densities below are strictly positive and continuous in the conditioning variables except on null sets, so statements for almost every condition are meant.

**Moduli.** $M_x=(|s^1_x|,\dots,|s^N_x|)$. Given $M$, the signs $\sigma^i_x$ of $s^i_x$ form $N$ independent Ising models, where copy $i$ has couplings $J_{xy}|s^i_x||s^i_y|$.
For an environment $\alpha\in[0,1]^D$ we write $\langle\cdot\rangle^{+}_{D,\alpha}$ for the Ising model on $D$ with couplings $J_{xy}\alpha_x\alpha_y$, boundary signs $+$ and boundary modulus $1$.

**First layer.** For $N=3$ put $X_x=|s^3_x|$ and $s_x=(r_x\cos\theta_x,r_x\sin\theta_x,\pm X_x)$ with $r=\sqrt{1-X^2}$. Under the uniform measure $X$, the sign and $\theta$ are independent, and $X$ and $\theta$ are uniform.
For $N=4$ put $X_x=|(s^1_x,s^2_x)|$ and $s_x=(X_x\cos\theta_x,X_x\sin\theta_x,X'_x\cos\theta'_x,X'_x\sin\theta'_x)$ with $X'=\sqrt{1-X^2}$. Then $X^2$, $\theta,\theta'$ are independent and uniform.
Given $X$, the model is a product of an XY model in environment $r$ and an Ising model in environment $X$ ($N=3$), or of two XY models in environments $X$ and $X'$ ($N=4$). "XY model in environment $\rho\in[0,1]^D$" means angles with weight $\exp\sum J_{xy}\rho_x\rho_y\cos(\theta_x-\theta_y)$.
We write $\langle\cdot\rangle^{al}_{D,\rho}$ for the XY model on $D$ in environment $\rho$ with *aligned* boundary, that is $\theta=0$ and $\rho=1$ on the outside neighbours, and $\langle\cdot\rangle^{f}_{D,\rho}$ for the free one.
Put
$$t_x^{D}(\rho)=\langle\cos\theta_x\rangle^{al}_{D,\rho}.$$

**Unsigned outside.** Let $\Lambda\supset D$ be finite. A boundary condition for $D$ is *unsigned* if on $\Lambda\setminus D$ the moduli ($|\alpha|$ for Ising, $\rho$ and $|\cos\theta|,|\sin\theta|$ for XY) are given, or are random with any law, and the signs are summed with the weights of the model on $\Lambda$. Free is a special case.

**FK bonds.** For an Ising model with couplings $K_{xy}\ge0$ and signs $\sigma$, open each edge with $\sigma_x=\sigma_y$ independently with probability $p_{xy}=1-e^{-2K_{xy}}\le2K_{xy}$. All boundary sites with sign $+$ and modulus 1 are identified to one vertex $g$. Then $\langle\sigma_x\rangle^+=P(x\leftrightarrow g)$, $\langle\sigma_x\sigma_y\rangle=P(x\leftrightarrow y)$, and the bond configuration $\omega$ has weight $\prod_{open}(e^{K}-e^{-K})\prod_{closed}e^{-K}\,2^{k(\omega)}$, where $k$ counts clusters without $g$. We use the standard facts for this random-cluster measure with $q=2$: positive association, monotonicity in $p$, and that given the other edges an edge is open with probability at most $p$ (Duminil-Copin, arXiv:1707.00520, Section 1.3). *Copy $i$ bonds* are the bonds for $\sigma^i$ given $M$.

**FKG.** A positive density $h$ on a product of intervals with $h(u\vee v)h(u\wedge v)\ge h(u)h(v)$ is called FKG. Its law is positively associated. If $h$ is FKG and $h_1/h$ is increasing, then the law of $h$ is below that of $h_1$, because $\int\varphi h_1/\int h_1=E_h[\varphi\,h_1/h]/E_h[h_1/h]\ge E_h[\varphi]$. If $h_1/h$ is decreasing, the law of $h_1$ is below that of $h$ in the same way.

## 2. Correlation inequalities

**Lemma 1.** (a) *XY.* Let $H(\theta)=\sum_kJ_k\cos(m_k\cdot\theta-\varphi_k)$ with $J_k\ge0$, $m_k\in\mathbb Z^D$ and real phases. For every $m\in\mathbb Z^D$, $\langle\cos(m\cdot\theta)\rangle_{\varphi}\le\langle\cos(m\cdot\theta)\rangle_{\varphi=0}$.
(b) *XY.* For $\varphi=0$, $\langle\cos(m\cdot\theta)\rangle\ge0$ and it is increasing in each $J_k$.
(c) *Ising.* With couplings $K\ge0$ and fields $h$ of any sign, $|\langle\sigma_A\rangle_h|\le\langle\sigma_A\rangle_{|h|}$, and $\langle\sigma_A\rangle_{|h|}$ is nonnegative and increasing in $K$ and $|h|$.

*Proof.* (a) Take independent copies, $\theta$ with all phases zero and $\theta'$ with phases $\varphi$. Up to the positive factor $1/(ZZ')$ the difference of the two sides is $\int\!\!\int(\cos m\cdot\theta-\cos m\cdot\theta')\,e^{\sum J_k[\cos(m_k\cdot\theta)+\cos(m_k\cdot\theta'-\varphi_k)]}$.
Substitute $\theta=u+v$, $\theta'=u-v$. The map $(u,v)\mapsto(u+v,u-v)$ is a surjective homomorphism of the torus, so it preserves Haar measure. Then
$\cos(m_k\cdot\theta)+\cos(m_k\cdot\theta'-\varphi_k)=2\cos(m_k\cdot u-\varphi_k/2)\cos(m_k\cdot v+\varphi_k/2)$ and $\cos m\cdot\theta-\cos m\cdot\theta'=-2\sin(m\cdot u)\sin(m\cdot v)$.
Expand the exponential. Each term is a nonnegative constant times $-2\,S\,S'$ with $S=\int\prod_j\cos(m_{k_j}\cdot u-\varphi_{k_j}/2)\sin(m\cdot u)du$ and $S'=\int\prod_j\cos(m_{k_j}\cdot v+\varphi_{k_j}/2)\sin(m\cdot v)dv$. The change $v\to-v$ gives $S'=-S$. So each term is $2S^2\ge0$.
(b) This is Ginibre's inequality. Nonnegativity follows by expanding the exponential into products of cosines, whose integrals are nonnegative. The derivative in $J_k$ is the covariance of two cosines, equal to $\frac12\langle(\cos m\cdot\theta-\cos m\cdot\theta')(\cos m_k\cdot\theta-\cos m_k\cdot\theta')\rangle$ for two copies with zero phases. The same substitution turns each term of the expansion into $\frac12\cdot4\,(\int\prod\cos(m_{k_j}\cdot u)\sin(m\cdot u)\sin(m_k\cdot u)du)^2\ge0$.
(c) Let $\sigma$ have fields $|h|$ and $\sigma'$ have fields $h$, independent, and write $\sigma'=\sigma\tau$. Then $\sigma_A\mp\sigma'_A=\sigma_A(1\mp\tau_A)$ and the exponent is $\sum K_{xy}\sigma_x\sigma_y(1+\tau_x\tau_y)+\sum\sigma_x(|h_x|+h_x\tau_x)$. For fixed $\tau$ all coefficients are nonnegative, so the sum over $\sigma$ of $\sigma_A$ times the exponential is nonnegative. The rest is the first and second Griffiths inequality. $\square$

*Remark 1.* Frozen spins are covered. A frozen outside neighbour with angle $\psi$ and modulus $\rho_y$ gives the term $J\rho_x\rho_y\cos(\theta_x-\psi)$. By (a) and (b), for every law of outside angles and every outside modulus in $[0,1]$,
$$\langle\cos(\theta_x-\theta_y)\rangle_{D,\rho}\le\langle\cos(\theta_x-\theta_y)\rangle^{al}_{D,\rho},\qquad \langle\cos\theta_x\rangle_{D,\rho}\le\langle\cos\theta_x\rangle^{al}_{D,\rho}.\tag{2.1}$$
Also $t^D_x(\rho)$ is increasing in $\rho$ and decreasing in $D$ (condition on the angles outside the smaller set and use (2.1)), and it can only decrease when some couplings are lowered.

**Lemma 2 (FKG of the layers).** (a) For free or aligned XY models, $\partial_{\rho_x}\partial_{\rho_y}\log Z(\rho)\ge0$ for $x\ne y$. For the Ising model with free or $+$ boundary, $\partial_{\alpha_x}\partial_{\alpha_y}\log Z(\alpha)\ge0$.
(b) The law of $X_D$ under $P_D$ and under $P_D^{e}$ for every coordinate vector $e$ is FKG.
(c) In a fixed environment $\rho$, the law of $b=(|\cos\theta_x|)_{x\in D}$ under $\langle\cdot\rangle^f_{D,\rho}$, $\langle\cdot\rangle^{al}_{D,\rho}$ and the measure with boundary angle $\pi/2$ is FKG.

*Proof.* (a) The derivative is $J_{xy}\langle\cos(\theta_x-\theta_y)\rangle$ plus covariances of cosines with nonnegative weights. Both are nonnegative by Lemma 1. The Ising case is the same.
(b) The density is a product of two partition functions, one in an environment that is increasing in each $X_x$ and one in an environment that is decreasing in each $X_x$. A function with the lattice property keeps it when all variables are replaced by increasing functions of single variables, or all by decreasing ones. For a coordinate boundary $e$, one of the two factors has an aligned (or, by a rotation, equivalent) boundary and the other one is free, since the boundary has modulus 1 in one layer and 0 in the other. (c) Given $b$, the signs of $\cos\theta$ and $\sin\theta$ are independent Ising models in the environments $\rho b$ and $\rho\sqrt{1-b^2}$. So the density is $Z_1(\rho b)Z_2(\rho\sqrt{1-b^2})$ with respect to a product measure, and the argument of (b) applies. $\square$

## 3. Stochastic orders

Put $hi=e_3$, $lo=e_1$ for $N=3$, and $hi=e_1$, $lo=e_3$ for $N=4$. So $X=1$ on a $hi$ boundary and $X=0$ on a $lo$ boundary.

**Lemma 3.** Let $D\subset\Lambda$ be finite.
(a) Under $P_\Lambda$, and also under $P^{hi}_\Lambda$, the law of $X_D$ given $X_{\Lambda\setminus D}$ is below the law of $X_D$ under $P_D^{hi}$. Under $P_\Lambda$ it is above the law of $X_D$ under $P_D^{lo}$.
(b) Let $N=3$ and $i\in\{1,2,3\}$. Under $P_\Lambda$, given all moduli $M_{\Lambda\setminus D}$, the law of $(|s^i_x|)_{x\in D}$ is above its law under $P^{e}_D$, for each coordinate vector $e\perp e_i$.
(c) For an XY model on $D$ in environment $\rho$ with unsigned outside, the law of $b_D=(|\cos\theta_x|)_{x \in D}$ is below its law under $\langle\cdot\rangle^{al}_{D,\rho}$ and above its law under the measure with boundary angle $\pi/2$ and boundary modulus 1.

*Proof.* In each case we compute the ratio of densities and use Lemma 2 for the comparison law.
(a) Write $Z_\uparrow$ for the layer whose environment is $X$ (Ising for $N=3$, XY for $N=4$) and $Z_\downarrow$ for the layer with environment $\sqrt{1-X^2}$ (XY). The density under $P_D^{hi}$ over the conditional density is proportional to
$[Z_\uparrow^{al,D}/Z_\uparrow^{\Lambda}]\cdot[Z_\downarrow^{f,D}/Z_\downarrow^{\Lambda}]$. The logarithmic derivative of the first factor in the environment at $x$ is a sum over neighbours $y$ of $J_{xy}$ times (environment at $y$, or 1) times correlations, aligned on $D$ minus those of $\Lambda$. It is nonnegative by (2.1), or by Lemma 1(c) for Ising. The logarithmic derivative of the second factor in the environment $\sqrt{1-X_x^2}$ is nonpositive, because the free model on $D$ has fewer couplings than the model on $\Lambda$ (Lemma 1(b)). For $P^{hi}_\Lambda$ the layer $\downarrow$ has a boundary of modulus 0, so it is still free. So the ratio increases in $X$. For $lo$ the roles are exchanged.
(b) By symmetry take $i=3$ and $e=e_1$. The conditional density of $X_D=|s^3|_D$ is proportional to $Z_3^{out}(X)\,Z_{XY}^{out}(r)$, where in both factors the outside moduli are fixed and the outside signs are summed. The density under $P^{e_1}_D$ is $Z_3^{f}(X)Z^{al}_{XY}(r)$. The ratio $Z_3^{out}/Z_3^f$ increases in $X$ by Lemma 1(c). The measure behind $Z^{out}_{XY}$ is a mixture over outside signs of measures with fixed outside angles, so by (2.1) $\partial_{r_x}\log Z^{out}_{XY}=\sum_yJ_{xy}r_y\langle\cos(\theta_x-\theta_y)\rangle^{out}\le\partial_{r_x}\log Z^{al}_{XY}$. So $Z^{out}_{XY}/Z^{al}_{XY}$ decreases in $r$ and increases in $X$.
(c) The conditional density of $b_D$ is $Z_1^{out}(\rho b)Z_2^{out}(\rho\sqrt{1-b^2})$, a product of Ising partition functions with outside signs summed. The aligned one is $Z_1^{+}(\rho b)Z_2^{f}(\rho\sqrt{1-b^2})$. By Lemma 1(c) the ratio aligned over conditional increases in $b$. The lower bound is the same with the two copies exchanged. Random outside moduli give mixtures, and the bounds do not depend on them. $\square$

*Remark 2 (why (b) is one-sided).* The upper bound that corresponds to (b) cannot be proved in this way. Take $D$ the box of 9 sites with centre $x$, corners with $X=1$, edge midpoints with $X=0$, and outside spins next to the midpoints with $M=(1,0,0)$ on two opposite sides and $M=(0,1,0)$ on the other two. Then $\log(Z^{f}_{XY}/Z^{out}_{XY})$ increases in $r_x$ (0.0335 at $\beta=2$, $r_x=1$, see `verify.py`), while the argument would need a decrease. Section 9 avoids this upper bound. For $N=3$ it uses (b) for the three components together. For $N=4$ even the lower bound with all outside moduli fails to follow, and Section 9 uses the two-scale proposition instead.

## 4. Gaps

For a boundary $e_1$ let $C$ be the set of sites of $D$ connected to $g$ by copy 1 bonds, and $p_x^D=P_D^{e_1}(x\in C)$. By symmetry $p^D_x$ is also the connection probability of copy $i$ under $P^{e_i}_D$. For the aligned XY model let $C$ be the same for the signs of $\cos\theta$ in the environment $\rho|\cos\theta|$, and $\pi_x^D(\rho)=\langle1\{x\in C\}\rangle^{al}_{D,\rho}$.

**Lemma 4.** (a) For $N\ge2$, $E^{e_1}_D[(s^1_x)^2]\le\frac1N+(1-\frac1N)p_x^D$. Hence for $N=3,4$
$$0\le E_D^{hi}[X_x^2]-E_D^{lo}[X_x^2]\le p^D_x,\tag{4.1}$$
and for $N=3$, with $e\perp e_i$, $E^e_D[(s^i_x)^2]\ge\frac13-\frac13p^D_x$.
(b) $\langle\cos(\theta_x+\theta_y)\rangle^{al}_{D,\rho}\le\pi_x^D(\rho)+\pi_y^D(\rho)$ and $0\le\langle\cos2\theta_x\rangle^{al}_{D,\rho}\le\pi_x^D(\rho)$.
(c) For an XY model on $D$ with unsigned outside, $|\langle\cos(\theta_x-\theta_y)\rangle-\langle\cos(\theta_x-\theta_y)\rangle^f_{D,\rho}|\le\langle\cos(\theta_x+\theta_y)\rangle^{al}_{D,\rho}$.

*Proof.* (a) Fix $j\ne1$ and put $\tau=\sqrt{(s^1)^2+(s^j)^2}$. Condition on $C$, on $\tau$, on all components other than $1,j$, and on $|s^1|$ on $C$. Put $U=D\setminus C$. From the weight of $\omega$, summed over all bond configurations with this $C$, the density of $b=|s^1|/\tau$ on $U$ is proportional to
$$Z_1^{f,U}(\tau b)\,\exp\Big(-\sum_{x\in U,y\in C}J_{xy}\tau_xb_x|s^1_y|\Big)\,Z_j^{D}(\tau\sqrt{1-b^2}),$$
because all edges between $U$ and $C\cup\{g\}$ are closed. The edges from $U$ to $g$ give one more factor of the same exponential form. In $Z_j^D$ the moduli $|s^j|$ on $C$ are fixed and the boundary has $s^j=0$. Compare with the density $Z_1^{f,U}(\tau b)Z_j^{f,U}(\tau\sqrt{1-b^2})$ of the free XY model on $U$ in environment $\tau$, which is FKG and in which $E[b_x^2]=\frac12$ by symmetry. The ratio is the exponential times $Z^D_j/Z^{f,U}_j$, which decreases in $b$. So $E[b_x^2\mid\cdot]\le\frac12$ for $x\in U$, that is $E[(s^1_x)^2\mid\cdot]\le E[(s^j_x)^2\mid\cdot]$.
Multiply by $1\{x\notin C\}$, average, and sum over $j$: $N\,E[(s_x^1)^21\{x\notin C\}]\le P(x\notin C)$. With $(s^1_x)^2\le1$ on $\{x\in C\}$ this gives the first claim.
For $N=3$: $E^{hi}X_x^2\le\frac13+\frac23p_x$. By symmetry, for $e\perp e_i$, $E^e(s^i_x)^2=\frac12(1-E^{e_1}(s^1_x)^2)\ge\frac13-\frac13p_x$. The difference is at most $p_x$. For $N=4$: $E^{hi}X_x^2=E(s^1_x)^2+\frac13(1-E(s_x^1)^2)\le\frac12+\frac12p_x$, and by exchanging the pairs $E^{lo}X_x^2=1-E^{hi}X_x^2\ge\frac12-\frac12p_x$. The lower bound in (4.1) is Lemma 3(a) with $\Lambda=D$.
(b) Condition on $C$ and on $b$ on $C$. As in (a) with $\tau=\rho$, the law of $b$ on $U$ is below the free XY law on $U$. For $x,y\in U$, $\cos\theta_x\cos\theta_y$ has conditional mean $E[b_xb_y\langle\sigma_x\sigma_y\rangle^{f,U}_{\rho b}]$, the mean of an increasing function of $b$, so it is at most its free value on $U$. And $\sin\theta_x\sin\theta_y$ has conditional mean at least its free value on $U$, because its Ising correlation is increasing in $\sqrt{1-b^2}$ and only grows with the additional couplings to $C$. The two free values agree by symmetry. So $\cos(\theta_x+\theta_y)=\cos\theta_x\cos\theta_y-\sin\theta_x\sin\theta_y$ has mean at most 0 on $\{x,y\notin C\}$, and it is at most 1 elsewhere. For $x=y$ the exceptional event is $\{x\in C\}$. Nonnegativity is Lemma 1(b).
(c) Upper bounds: by (2.1) both means on the left are at most $\langle\cos(\theta_x-\theta_y)\rangle^{al}$. Lower bounds: by Lemma 3(c) the law of $b_D$ is above the one with boundary angle $\pi/2$. $\cos\theta_x\cos\theta_y$ has mean $E[b_xb_y\langle\sigma_x\sigma_y\rangle^{out}_{\rho b}]\ge E[b_xb_y\langle\sigma_x\sigma_y\rangle^{f,D}_{\rho b}]$, increasing in $b$. So it is at least its mean for boundary angle $\pi/2$, where the signs of $\cos\theta$ have free boundary. That mean equals $\langle\sin\theta_x\sin\theta_y\rangle^{al}$ by the reflection $\theta\to\pi/2-\theta$. The same holds for $\sin\theta_x\sin\theta_y$. So both means on the left are at least $2\langle\sin\theta_x\sin\theta_y\rangle^{al}$. They lie in an interval of length $\langle\cos(\theta_x-\theta_y)\rangle^{al}-2\langle\sin\theta_x\sin\theta_y\rangle^{al}=\langle\cos(\theta_x+\theta_y)\rangle^{al}$. $\square$

**Lemma 5 (connection against one-point function).** Let all neighbours of $x$ lie in $D$. For an Ising model in environment $\alpha$, $\langle\sigma_x\rangle^+_{D,\alpha}\le2\sum_{y\sim x}J_{xy}\alpha_x\alpha_y\langle\sigma_y\rangle^+_{D,\alpha}$. Hence
$$\pi_x^D(\rho)\le2\beta\sum_{y\sim x}t^D_y(\rho),\qquad p_x^D\le2\beta\sum_{y\sim x}E_D^{e_1}[s_y^1].$$
Also $t^D_x(\rho)\le\pi_x^D(\rho)$.

*Proof.* If $x\leftrightarrow g$, take a self-avoiding open path and let $xy$ be its first edge. Then $xy$ is open and $y\leftrightarrow g$ without the edge $xy$. Given all other edges, $xy$ is open with probability at most $p_{xy}\le2J_{xy}\alpha_x\alpha_y$. Sum over $y$. For the next two claims put $\alpha=\rho|\cos\theta|$, or $\alpha=|s^1|$, drop the factor $\alpha_x\le1$ (and $\rho_y\le1$), and average over the moduli. The last claim is $\cos\theta_x=b_x\sigma_x$ and $b_x\le1$. $\square$

## 5. Decay for aligned boundaries

**Proposition 6.** Let $N=3$ and all $J_e\in[0,\beta]$, or $N=4$ and all $J_e=\beta$. There are $C_1\ge1$ and $c_1\in(0,1]$, depending on $\beta$ only, with $p^D_x\le C_1e^{-c_1d}$ for all finite $D$ and all $x$ with $B_d(x)\subset D$.

**Monotonicity in $D$.** We first reduce to boxes. *If $B\subset D$ and $x\in B$, then $E_D^{e_1}[s^1_x]\le E_B^{e_1}[s^1_x]$ for $N=4$ and $p^D_x\le p^B_x$ for $N=3$.* For $N=4$, given $X$ and all spins outside $B$, the mean of $s^1_x$ is at most $X_xt^B_x(X)$ by (2.1). This is increasing in $X_B$, and the law of $X_B$ given $X$ outside is below that of $P_B^{hi}$ by Lemma 3(a). For $N=3$ use copy 3 and boundary $e_3$: given $X=|s^3|$, $\langle\sigma_x\rangle^+_{D,X}\le\langle\sigma_x\rangle^+_{B,X}$, which is increasing in $X_B$, and Lemma 3(a) applies again.

**Case N = 4.** With $D=\{|y-x|\le n-1\}$, $E^{e_1}_D[s^1_x]$ is the mean in (DHY) for the box with inner boundary $\{|y-x|=n\}$ and constant boundary spin. So it is at most $Ce^{-cn}$. For $B_d(x)\subset D$ and $d\ge2$ the reduction gives $E_D^{e_1}[s^1_y]\le Ce^{-c(d-1)}$ for $y\sim x$, and Lemma 5 gives the claim. For $d\le1$ enlarge $C_1$.

**Case N = 3.** Now only (D) is used. We work with copy 3 and boundary $e_3$. Put $a=X=|s^3|$.

**Lemma 7.** Let $D$ be finite with boundary $e_3$. For $x,y\in D$, $P_D^{e_3}(x\leftrightarrow y,\ x\not\leftrightarrow g)\le C_2e^{-m|x-y|}$, with $C_2$ depending on $\beta$ only.

*Proof.* We may assume that the graph distance of $x,y$ is at least 3. Let $C$ be the cluster set of $g$. Condition on $C$ and $a_C$ (nothing is said about $\theta$ on $C$). On $U=D\setminus C$ the density of $a$ is proportional to $Z_3^{f,U}(a)\,e^{-\sum_{edges\ U-(C\cup g)}J a_xa_y}\,Z_{XY}^{f,D}(r_C,r_U)$. The free density on $U$ is $Z_3^{f,U}(a)Z_{XY}^{f,U}(r_U)$. The ratio of the first to the second decreases in $a$, because $Z_{XY}^{f,D}/Z_{XY}^{f,U}$ increases in $r_U$ by Lemma 1(b). By Lemma 2(b) the law of $a_U$ is below the free law on $U$. Given $a_U$, the bonds in $U$ are the free random-cluster model, so
$P(x\leftrightarrow y\mid C,a_C)\le E_U[\langle\sigma_x\sigma_y\rangle^f_{U,a}]$ when $x,y\in U$, since the correlation is increasing in $a$.
On $\{x\leftrightarrow y\}$ take a self-avoiding open path with first edge $xx'$ and last edge $y'y$. These edges are different, and $x'\leftrightarrow y'$ without them. Given the other edges both are open with probability at most $4J_{xx'}J_{yy'}a_xa_{x'}a_ya_{y'}\le4\beta^2a_{x'}a_{y'}$. Hence
$$E_U[\langle\sigma_x\sigma_y\rangle^f_{U,a}]\le4\beta^2\sum_{x'\sim x,\,y'\sim y}E_U[a_{x'}a_{y'}\sigma_{x'}\sigma_{y'}]=\frac{4\beta^2}3\sum_{x',y'}\langle s_{x'}\cdot s_{y'}\rangle_U\le\frac{64\beta^2}3Ae^{2m}e^{-m|x-y|}.$$
Average over $C$ and $a_C$. $\square$

**Lemma 8 (no crossing of an annulus that is aligned on both sides).** For integers $t\ge4$ even and $k\ge1$ let $V=\{2k<|x|<4t^2k\}$ with all spins on $|x|=2k$ and $|x|=4t^2k$ equal to $e_3$, and $A'=\{tk\le|x|\le2tk\}$. A crossing is an open path of copy 3 inside $A'$ from $|x|=tk$ to $|x|=2tk$. There are $t$ and $k_0$, depending on $\beta$ only, such that for $k\ge k_0$ the probability of a crossing is at most $\frac12$.

*Proof.* Let $f(x)$ depend on $|x|$ only, $f=\log(|x|/2k)/\log(t/2)$ for $2k\le|x|\le tk$, $f=1$ on $A'$, and $f=\log(4t^2k/|x|)/\log(2t)$ for $2tk\le|x|\le4t^2k$. Let $T_\pm$ rotate $s_x$ about the axis $e_1$ by the angle $\pm\pi f(x)$. Boundary spins do not move. Let $P$ be the measure on $V$ and $P_\pm$ the law of $T_\pm^{-1}s$. Rotations preserve the uniform measure, so with $\delta_{xy}=\pi(f(x)-f(y))$ and $R_\delta$ the rotation about $e_1$,
$$KL(P|P_+)+KL(P|P_-)=E_P\sum J_{xy}\,s_x\cdot(2-R_{\delta_{xy}}-R_{-\delta_{xy}})s_y=E_P\sum J_{xy}2(1-\cos\delta_{xy})\,s_x^\perp\cdot s_y^\perp\le\beta\sum\delta_{xy}^2,$$
where $s^\perp$ is the part orthogonal to $e_1$. Edges inside one sphere $|x|=R$ do not contribute. There are $4(2R+1)\le12R$ edges between $|x|=R$ and $|x|=R+1$, and $\log(1+1/R)\le1/R$. With $\sum_{R=u}^{v-1}1/R\le1+\log(v/u)$ for integers $1\le u<v$ we get
$$\sum\delta^2_{xy}\le12\pi^2\Big(\frac{1+\log(t/2)}{\log^2(t/2)}+\frac{1+\log(2t)}{\log^2(2t)}\Big)\le24\pi^2\Big(\frac1{\log(t/2)}+\frac1{\log^2(t/2)}\Big)=:S(t).$$
On $A'$ both $T_+$ and $T_-$ are the same map $T$, the rotation by $\pi$, which changes the signs of $s^2$ and $s^3$. One of the two divergences is at most $\beta S(t)/2$. By Pinsker's inequality the laws of $s_{A'}$ and of $Ts_{A'}$ under $P$ differ in total variation by at most $\eta(t)=\sqrt{\beta S(t)}/2$, which tends to 0 as $t\to\infty$.
Let $C_\pm$ be the event that some crossing consists of sites with sign $\pm$ of $s^3$. Given $s_{A'}$ the bonds in $A'$ are independent of everything else, and $T$ flips the signs of $s^3$ and keeps $a$. So $|P(C_+)-P(C_-)|\le\eta(t)$. Clusters of $g$ have sign $+$. So on $C_-$ there is a crossing that is not connected to $g$, and by Lemma 7 and a union bound over the end points $P(C_-)\le(8tk)(16tk)C_2e^{-mtk}$. The probability of a crossing is at most $P(C_+)+P(C_-)\le\eta(t)+2P(C_-)$. Choose $t$ with $\eta(t)\le\frac14$, then $k_0$. $\square$

*Proof of Proposition 6 for N = 3.* Fix $t$ from Lemma 8. By monotonicity in $D$ we may take $D=B_{4t^2k-1}(x)$ with $k=\lfloor(d+1)/(4t^2)\rfloor$. For $k<k_0$ enlarge $C_1$. Take $x=0$. Let $E$ be the event that $0$ is connected to $\{|y|=2k\}$ by open bonds inside $B_{2k}$. Given $s^3$ on $B_{2k}$, the bonds inside $B_{2k}$ are independent of everything outside.
*Claim: given $s^3$ on $B_{2k}$, the probability of a crossing of $A'$ is at most $\frac12$.* On $V$, the conditional density of $a_V$ is proportional to $Z_3^{\eta}(a_V)Z_{XY}^{f,D}(r_{B_{2k}},r_V)$, where $\eta$ are the given signs with the given moduli on $|y|=2k$ and $+$ at the outer boundary. The density for the measure of Lemma 8 is $Z_3^{+}(a_V)Z_{XY}^{f,V}(r_V)$. The ratio of the second to the first increases in $a_V$ by Lemma 1(c) and Lemma 1(b). So by Lemma 2 (with $+$ boundary on both sides) the conditional law of $a_V$ is below the one of Lemma 8. Given $a_V$, the random-cluster measure with boundary signs $\eta$ has the weight of the measure with all boundary sites identified, restricted to the event that no cluster contains boundary sites of both signs. (A cluster that touches the boundary has its sign forced in both cases, so $k(\omega)$ counts the same clusters.) That event is decreasing, so by positive association the conditional measure is below the one with all boundary sites identified and the same couplings, and raising the boundary moduli to 1 only increases it. The crossing probability of the latter is increasing in $a_V$. This proves the claim.
On $E$ without a crossing of $A'$, some $y$ with $|y|=2k$ satisfies $0\leftrightarrow y$, and $0\not\leftrightarrow g$, since every path from $B_{2k}$ to $g$ contains a crossing. So by Lemma 7
$$\tfrac12P(E)\le P(E,\text{ no crossing})\le16k\,C_2e^{-2mk},$$
and $\{0\leftrightarrow g\}\subset E$. This is exponentially small in $k$, hence in $d$. $\square$

## 6. From moduli to spins

Let $D_0=B_{n'}(z)$, $\Lambda\supset D_0$ finite. A law $\mu$ of spins on $\Lambda$ is of *type U on $D_0$* if it is $P_\Lambda$ conditioned on the values of all moduli $M$ on a set $\Lambda\setminus B_n(z)$ and of $X$ on a set $E\subset B_n(z)\setminus D_0$, for some $n\ge n'$ with $B_n(z)\subset\Lambda$.
Given in addition all of $X$ on $B_n(z)$, the remaining variables on $D_0$ are XY models (and for $N=3$ one Ising model) in fixed environments with unsigned outside. Write $\rho^{(p)}(X)$ for the XY environments: $\rho^{(1)}=\sqrt{1-X^2}$ for $N=3$, and $\rho^{(1)}=X$, $\rho^{(2)}=\sqrt{1-X^2}$ for $N=4$.

**Lemma 9.** Let $1\le d$, $2d+1<n'\le n$, $D_1=B_{n'-d}(z)$, $D_2=B_{n'-2d}(z)$, and let $\mu,\mu'$ be of type U on $D_0$ (possibly with different $\Lambda$, conditions and $n$). Let $0<\varepsilon\le1$ and assume:
(i) there is a coupling of $X_{D_0}$ under $\mu$ and $X'_{D_0}$ under $\mu'$ with $E\sum_{x\in D_0}|X_x^2-X_x'^2|\le\varepsilon$,
(ii) under $\mu$ and under $\mu'$, for all $p$, $E[t_x^{D_0}(\rho^{(p)}(X))]\le\varepsilon$ for $x\in B_{n'-d+1}(z)$ and $E[t_x^{D_1}(\rho^{(p)}(X))]\le\varepsilon$ for $x\in B_{n'-2d+1}(z)$,
(iii) for $N=3$, under $\mu$ and $\mu'$, $E\langle\sigma_x\rangle^+_{D_1,X}\le\varepsilon$ for $x\in D_2$.
Then on $B_{n'-2d-1}(z)$ the laws of the spins under $\mu$ and $\mu'$ differ in total variation by at most $C(n')^8\varepsilon^{1/4}$, with $C$ depending on $\beta$ only.

*Proof.* Two facts are used repeatedly. (F1) If two probability densities are $e^{H}/Z$ and $e^{H'}/Z'$ with $|H-H'|\le\Delta$, their distance is at most $\min(1,4\Delta)$, since the ratio of densities is at most $e^{2\Delta}$ and $e^{2\Delta}-1\le4\Delta$ for $\Delta\le\frac14$. (F2) For $u,v\in[0,1]$, $|u-v|\le|u^2-v^2|^{1/2}$ and $|\sqrt{1-u^2}-\sqrt{1-v^2}|\le|u^2-v^2|^{1/2}$. Couplings below are chosen measurably in the conditioning variables. This is possible because the set of (monotone, or optimal) couplings of two laws on a compact space is compact and depends on the two laws in a closed way, so a measurable selection exists.
*Step 1, the second layer on $D_1$.* Consider an XY pair with environment $\rho=\rho^{(p)}(X)$, $\rho'=\rho^{(p)}(X')$, and $b=|\cos\theta|$. Let $\kappa_\rho$ and $\kappa^\rho$ be the laws of $b_{D_0}$ for boundary angle $\pi/2$ and $0$. By Lemma 3(c) the law of $b_{D_0}$ given $X_{B_n}$ lies between them. By Lemma 4(b) and Lemma 5, for $x\in D_1$,
$\kappa^\rho(b_x^2)-\kappa_\rho(b_x^2)=\langle\cos2\theta_x\rangle^{al}_{D_0,\rho}\le\pi^{D_0}_x(\rho)\le2\beta\sum_{y\sim x}t_y^{D_0}(\rho)$. So $b_{D_0}$ can be coupled with $\underline b\sim\kappa_\rho$, $\underline b\le b$, and by (ii) $E\sum_{D_1}(b_x^2-\underline b_x^2)\le Cn'^2\varepsilon$. The same holds for $b'$ and $\underline b'\sim\kappa_{\rho'}$. By (F1) and (F2) the distance of $\kappa_\rho$ and $\kappa_{\rho'}$ is at most $16\beta\sum_{D_0}|\rho_x-\rho'_x|\le16\beta\sum_{D_0}|X_x^2-X_x'^2|^{1/2}$, whose mean is at most $Cn'^2\varepsilon^{1/2}$ by (i). Choose $\underline b=\underline b'$ with the largest possible probability and glue. Then $E\sum_{D_1}|b_x^2-b_x'^2|\le Cn'^4\varepsilon^{1/2}$. For $N=4$ do this for both pairs, which are independent given $X$.
Each modulus is $X$, $\rho b$ or $\rho\sqrt{1-b^2}$, so by (F2) and the inequality of Cauchy and Schwarz $E\sum_{D_1}|M_x-M'_x|_1\le Cn'^4\varepsilon^{1/4}$.
*Step 2, signs on $D_2$.* Given all moduli under $\mu$ (on $\Lambda$), the signs of copy $i$ on $D_1$ form an Ising model with random boundary fields between the $-$ and the $+$ boundary with modulus 1. By monotone coupling its law on $D_2$ and the law of the free Ising model on $D_1$ in the same environment differ by at most $\sum_{x\in D_2}\langle\sigma_x\rangle^+_{D_1,|s^i|}$. For copies in an XY pair, given $X$, this magnetisation is increasing in the modulus. By Lemma 3(c) on $D_1$ its mean is at most $\pi_x^{D_1}(\rho)\le2\beta\sum_{y\sim x}t^{D_1}_y(\rho)$, and (ii) applies. (For the sine copy use $\theta\to\pi/2-\theta$.) For copy 3 with $N=3$ use (iii). The same holds for $\mu'$. The free Ising models on $D_1$ in the environments $M$ and $M'$ differ by at most $C\beta\sum_{D_1}|M_x-M'_x|_1$ by (F1). So the coupling can be extended to the signs with $P(\text{signs differ on }D_2)\le Cn'^4\varepsilon^{1/4}$. Hence $E\sum_{D_2}|s_x-s'_x|_1\le Cn'^6\varepsilon^{1/4}$.
*Step 3, from closeness to total variation.* The condition in type U is about sites outside $D_0$. So given all spins outside $B_{n'-2d-1}(z)$, the spins inside follow the Gibbs measure with these boundary spins, for $\mu$ and for $\mu'$. By (F1) the two laws differ by at most $4\beta\sum|s_y-s_y'|_1$, the sum over the boundary edges, each site $y$ having at most two such edges. Average over the coupling. $\square$

## 7. The two-scale proposition

For $r>l\ge1$ order the $8r$ sites of the sphere $\Gamma_r=\{|x|=r\}$ cyclically and let $Z_l(r)$ consist of every $l$-th one. Then $|Z_l(r)|\le8r/l+1$ and the boxes $B_l(z)$, $z\in Z_l(r)$, cover $\Gamma_r$. A box of half side $16l$ meets each of the four sides of $\Gamma_r$ in at most $32l+1$ consecutive sites, hence at most $4\cdot35\le200$ points $z'\in Z_l(r)$ satisfy $|z-z'|\le16l$.

**Proposition 10.** Let $K\ge1$, $c_0\in(0,1]$, $l_0\ge1$. There are $n_0$ and $c_2>0$ depending only on $(K,c_0,l_0)$ with the following property. Let $n\ge n_0$, let $R$ be the law of a random field $\xi=(\xi_x)_{x\in B_n}$, and $w=G\,R/R(G)$ with $G>0$. For each $l\ge l_0$ and $z$ with $B_{8l}(z)\subset B_n$ let $\mathrm{Bad}_l(z)$ be an event that depends on $\xi$ on $B_{2l}(z)$ only. For $l\ge l_0$ and $r$ with $8l\le r\le n-8l$ let $N_{l,r}$ be the number of $z\in Z_l(r)$ for which $\mathrm{Bad}_l(z)$ occurs. Assume
(H1) $|\log G|\le Kn$,
(H2) $R(\mathrm{Bad}_l(z)\mid\xi\text{ outside }B_{8l}(z))\le e^{-c_0l}$ almost surely,
(H3) if $\xi,\xi'$ agree outside $B_{r-3l}$, then $|\log G(\xi)-\log G(\xi')|\le K(l\,N_{l,r}+n^3e^{-c_0l})$.
Put $l_2=\lfloor n/1000\rfloor$, $r^*=\lfloor3n/4\rfloor$, $n^*=r^*-3l_2$ and $F=\{N_{l_2,r^*}\ge1\}$. Then $w(F)+R(F)\le e^{-c_2n}$, and off $F$ the laws of $\xi_{B_{n^*}}$ given $\xi_{B_n\setminus B_{n^*}}$ under $w$ and under $R$ differ in total variation by at most $e^{-c_2n}$. Moreover $n^*\ge0.74n$.

*Proof.* Put $C'=400(2K+2)/c_0$, $H=101C'$ and $\kappa=\min(10^{-5},C'/100,c_0/(4000KH))$. Then $H$ does not depend on $\kappa$. Let $l=\lfloor\kappa n\rfloor$, and take $n$ so large that $l\ge\max(l_0,\kappa n/2)$ and $l_2 \ge l_0$. Let $r_j=\lceil0.8n\rceil+8l+(16l+1)(j-1)$ for $j=1,\dots,J$, as long as $r_j+8l\le n$. Then $J\ge1/(100\kappa)$ for large $n$. The annuli $A_j=\{r_j-8l\le|x|\le r_j+8l\}$ are disjoint and contain $B_{8l}(z)$ for $z\in Z_l(r_j)$. Write $N_j=N_{l,r_j}$.
*Few bad blocks.* Let $k=\lceil C'/\kappa\rceil$. If $\sum_jN_j\ge k$, there is a set $S$ of $k$ bad centres. Each box $B_{8l}(z)$ meets at most 200 of the boxes in $S$ (boxes in different annuli are disjoint), so a greedy choice gives $S'\subset S$ with at least $k/200$ centres and disjoint boxes $B_{8l}(z)$. By (H2), applied one box after the other, $R(\text{all of }S'\text{ bad})\le e^{-c_0lk/200}$. There are at most $J(8n/l+1)\le C(\kappa)$ centres. By (H1), $w\le e^{2Kn}R$. So
$$w\Big(\sum_jN_j\ge k\Big)\le C(\kappa)^k\exp(2Kn-c_0lk/200)\le C(\kappa)^k\exp(2Kn-(2K+2)n)\le e^{-n}$$
for large $n$, because $lk\ge\frac{\kappa n}2\cdot\frac{C'}\kappa$ and $c_0C'/400=2K+2$.
*Pigeonhole.* If $\sum N_j<k$, some $j$ has $N_j\le k/J\le100\kappa(C'/\kappa+1)\le101C'=H$, using $100 \kappa\le C'$.
*The larger scale.* Let $I_j=B_{r_j-8l-1}$. The number $N_j$ depends on $\xi$ outside $I_j$ only. On $\{N_j\le H\}$, (H3) gives for every event $F'$ that depends on $\xi$ on $I_j$: $w(F'\mid\xi\text{ outside }I_j)\le\exp(KlH+Kn^3e^{-c_0l})R(F'\mid\xi\text{ outside }I_j)$. For $z\in Z_{l_2}(r^*)$, $B_{8l_2}(z)\subset B_{0.758n}\subset I_j$. So by (H2) $R(F\mid\xi\text{ outside }I_j)\le(8n/l_2+1)e^{-c_0l_2}$, and the same for $R(F)$. Hence
$$w(F)\le e^{-n}+J(8n/l_2+1)\exp(KH\kappa n+Kn^3e^{-c_0l}-c_0l_2).$$
$KH\kappa n\le c_0n/4000\le c_0l_2/3$ for large $n$, so the right side is exponentially small in $n$.
*End.* Off $F$, (H3) with $l_2,r^*$ bounds the oscillation of $\log G$ in $\xi_{B_{n^*}}$ by $u=Kn^3e^{-c_0l_2}$. So the ratio of the two conditional laws is between $e^{-u}$ and $e^u$, and their distance is at most $e^u-1$. Finally $n^*\ge0.75n-1-0.003n\ge0.74n$ for large $n$. $\square$

The point of the proof is the order of the constants. At scale $\kappa n$ the bad blocks cannot be excluded, but some annulus has at most $H$ of them, and its influence $KH\kappa n$ is beaten by the exponent $c_0n/1000$ of a single bad block at the larger scale.

## 8. Influence through a ring

We verify (H3) in two situations. In both, $B_n$ is centred at a point $o$ that we take as the origin.

**Lemma 11 (Ising).** Let $\xi=M$ be a field of moduli in $[0,1]^N$ on $B_n$, and $G=\prod_{i\le N}Z_i^{\zeta}(M)/Z_i^{f}(M)$, where $Z_i^\zeta$ is the Ising partition function of copy $i$ on $B_n$ with boundary spins $\zeta^i\in[-1,1]$ and $Z_i^f$ is the free one. Let $\mathrm{Bad}_l(z)$ be the event that $\langle\sigma_y\rangle^+_{B_{2l}(z),|s^i|}>e^{-c_0l}$ for some $i$ and some $y\in B_l(z)$. Then (H1) and (H3) hold with $K$ depending on $\beta$ only.

*Proof.* There are $4(2n+1)$ boundary edges and each changes $\log Z_i$ by at most $\beta$, which is (H1). For (H3) let $V=B_{r+2l}\subset B_n$. Assign to each $y\in\Gamma_r$ a centre $z(y)\in Z_l(r)$ with $y\in B_l(z(y))$, and call $y$ cut if $\mathrm{Bad}_l(z(y))$ occurs. At most $4(2l+1)N_{l,r}$ sites are cut, since a box of half side $l$ meets each side of $\Gamma_r$ in at most $2l+1$ sites. Set the couplings of all edges at cut sites to 0 in $Z_i^\zeta$ and $Z_i^f$. This changes the logarithm of their ratio by at most $2\beta\cdot4\cdot4(2l+1)N_{l,r}\le96\beta lN_{l,r}$. Which sites are cut depends on $M$ on $\{r-2l\le|x|\le r+2l\}$ only, so $\xi$ and $\xi'$ have the same cut sites. Let $\hat G$ be the ratio after cutting.
Move $M$ to $M'$ linearly in time $u\in[0,1]$. Then $\frac d{du}\log\hat G_i=\sum_{xy}J_{xy}\frac{d(M^i_xM^i_y)}{du}(\langle\sigma_x\sigma_y\rangle^\zeta-\langle\sigma_x\sigma_y\rangle^f)$, over the at most $4(2n+1)^2$ edges with an end in $B_{r-3l}$, and the derivative of the product is at most 2 in modulus. Given the signs outside $V$, each of the two measures is an Ising model on $V$ with boundary between $-$ and $+$. By monotone coupling the difference of the two correlations is at most $2(\langle\sigma_x\rangle^++\langle\sigma_y\rangle^+)$, where $\langle\cdot\rangle^+$ is the cut model on $V$ with $+$ boundary of modulus 1. A path from $x$ or $y$ to the boundary of $V$ passes a site $v\in\Gamma_r$, and $v$ is not cut. So
$$\langle\sigma_x\rangle^+\le\sum_{v\in\Gamma_r\ \text{not cut}}\langle\sigma_v\rangle^+\le8n\max_{v}\langle\sigma_v\rangle^+_{B_{2l}(z(v)),|s^i|}\le8n\,e^{-c_0l}.$$
The second inequality is Lemma 1(c): $B_{2l}(z(v))\subset V$, and restoring couplings and raising the spins outside this box to $+1$ increases the magnetisation. The environment on $B_{2l}(z(v))$ does not move. So the total change of $\log\hat G$ is at most $C\beta n^3e^{-c_0l}$. $\square$

**Lemma 12 (XY).** Let $N=4$, let $\Lambda\supset B_n$ be finite and let moduli $m$ on $\Lambda\setminus B_n$ be given. Let $\xi=X$ on $B_n$ and $G=\prod_{p=1,2}Z_p^{m}(\rho^{(p)}(X))/Z_p^f(\rho^{(p)}(X))$. Here $Z_p^f$ is the free XY partition function on $B_n$, and $Z_p^m$ is the XY partition function of pair $p$ on $\Lambda$ with outside moduli $m$ and outside signs summed, divided by the partition function of the outside edges alone. Let $\mathrm{Bad}_l(z)$ be the event that $t_y^{B_{2l}(z)}(\rho^{(p)}(X))>e^{-c_0l}$ for some $p$ and some $y\in B_{l+1}(z)$. Then (H1) and (H3) hold for $l\ge2$ with $K$ depending on $\beta$ only.

*Proof.* (H1) is as before. For (H3) use the same $V$, the same rule for cut sites, and the same cost of cutting (each edge weight is between $e^{-\beta}$ and $e^\beta$). For each pair $p$ move the environment $\rho^{(p)}$ linearly. The derivative of $\log\hat G_p$ is a sum over the same edges of $J_{xy}\frac{d(\rho_x\rho_y)}{du}(\langle\cos(\theta_x-\theta_y)\rangle^m-\langle\cos(\theta_x-\theta_y)\rangle^f)$. Both measures are XY models on $V$ with unsigned outside, in the cut system. By Lemma 4(c) and (b) the difference is at most $2\langle\cos(\theta_x+\theta_y)\rangle^{al}_{V}\le2(\pi_x+\pi_y)$ with $\pi$ for the cut aligned model on $V$. As in Lemma 11, $\pi_x\le\sum_v\pi_v$ over sites $v\in\Gamma_r$ that are not cut. By Lemma 5, $\pi_v\le2\beta\sum_{v'\sim v}\langle\cos\theta_{v'}\rangle^{al,cut}_V$. By Remark 1 each term is at most $t_{v'}^{B_{2l}(z(v))}(\rho^{(p)})\le e^{-c_0l}$, since $v'\in B_{l+1}(z(v))$. So $\pi_x\le64\beta ne^{-c_0l}$ and the total change of $\log\hat G$ is at most $C n^3e^{-c_0l}$. $\square$

Note that in Lemma 12 we used the one-point function $t$ and not $\pi$ to define bad blocks, because $t$ is monotone in the environment, in the couplings and in the domain. We do not know this for $\pi$.

## 9. Mixing when signs are summed

**Proposition 13.** Let $N=3$ and $J_e\in[0,\beta]$, or $N=4$ and $J_e=\beta$. There are $C,c>0$ depending on $\beta$ only such that for all $n\ge1$, all $z$, all finite $\Lambda\supset B_n(z)$ and almost all moduli $m$,
$$\|P_\Lambda(s_{B_{n/2}(z)}\in\cdot\mid M_{\Lambda\setminus B_n(z)}=m)-P_{B_n(z)}(s_{B_{n/2}(z)}\in\cdot)\|\le Ce^{-cn}.$$

*Proof.* We may take $n$ large and $z=0$. Let $\mu$ be the conditional law and $\mu'=P_{B_n}$. Both are of type U on every box $B_{n'}$, $n'\le n$.

**N = 3.** Let $d=\lfloor n/10\rfloor$, $D_0=B_{n-d}$, $D_1=B_{n-2d}$, $D_2=B_{n-3d}$.
*Coupling of $X=|s^3|$.* Let $\nu$ be the law of $X$ on $B_n$ under $P_{B_n}^{e_1}$. By Lemma 3(b), under $\mu$ the law of each $|s^i|$ on $B_n$ is above its law for a boundary $e\perp e_i$. So by Lemma 4(a) $E_\mu(s^i_x)^2\ge\frac13-\frac13p_x$ for $i=1,2,3$, where $p_x=p_x^{B_n}$. The three squares add up to 1. Hence $E_\mu[X_x^2]\le1-2(\frac13-\frac13p_x)=\frac13+\frac23p_x$, while $E_\nu[X_x^2]\ge\frac13-\frac13p_x$. The law of $X$ under $\mu$ is above $\nu$, so there is a coupling with $\underline X\le X$, $\underline X\sim\nu$ and $E\sum_{D_0}(X_x^2-\underline X_x^2)\le\sum_{D_0}p_x$. The same holds for $\mu'$. Glue the two couplings along $\underline X$. By Proposition 6, (i) of Lemma 9 holds with $\varepsilon_1=Cn^2e^{-cn}$.
*(ii).* $t_x^{D}(\sqrt{1-X^2})$ decreases in $X$. By Lemma 3(b) for $D=D_0$ or $D_1$ (given all moduli outside $D$, then averaged) the law of $X_D$ under $\mu$ is above its law under $P_D^{e_1}$. So $E_\mu t^D_x\le E_D^{e_1}[t_x^D(r)]\le E_D^{e_1}[\pi_x^D(r)]=p_x^D$ by Lemma 5. The last equality holds because under $P_D^{e_1}$, given $X$, the angles follow the aligned XY model. The distance of $x$ to the complement of $D$ is at least $d-1$. The same holds for $\mu'$.
*(iii).* Under $\mu'=P_{B_n}$ the law of $X_{D_1}$ is below its law under $P_{D_1}^{e_3}$ by Lemma 3(a). The magnetisation $\langle\sigma_x\rangle^+_{D_1,X}$ increases in $X$. So its mean is at most $p_x^{D_1}\le Ce^{-cn}$ for $x\in D_2$. Under $\mu$ use the coupling: by (F1) and (F2), $|\langle\sigma_x\rangle^+_{D_1,X}-\langle\sigma_x\rangle^+_{D_1,X'}|\le C\sum_{D_1}|X_y^2-X_y'^2|^{1/2}$, with mean at most $Cn^2\varepsilon_1^{1/2}$.
So Lemma 9 applies with $\varepsilon=Cn^4e^{-cn}$ and gives the claim on $B_{n-3d-1}\supset B_{n/2}$.

**N = 4.** The law of $X$ on $B_n$ under $\mu$ is $w=GR/R(G)$, where $R$ is the law of $X$ under $\mu'=P_{B_n}$ and $G$ is as in Lemma 12. *(H2)* Let $c_0=c_1/4$. Given $X$ outside $B_{8l}(z')$, the law of $X$ on $B=B_{2l}(z')$ is below its law under $P_B^{hi}$ and above its law under $P_B^{lo}$ by Lemma 3(a). $t^B_y(X)$ increases in $X$ and $t^B_y(\sqrt{1-X^2})$ decreases. As in (ii) above both have mean at most $p_y^B\le C_1e^{-c_1(l-1)}$ for $y\in B_{l+1}(z')$. By Markov's inequality the conditional probability of $\mathrm{Bad}_l(z')$ is at most $2(2l+3)^2C_1e^{c_1}e^{-c_1l+c_0l}\le e^{-c_0l}$ for $l\ge l_0$. (H1) and (H3) are Lemma 12. So Proposition 10 applies. Let $F$, $n^*\ge0.74n$ be as there.
Take $\eta,\eta'\notin F$, two values of $X$ on $B_n\setminus B_{n^*}$. Let $\mu_\eta$ be $\mu$ conditioned on $X=\eta$ there, and $\mu'_{\eta'}$ in the same way. By Lemma 3(a), $R(X_{B_{n^*}}\in\cdot\mid\eta)$ and $R(\cdot\mid\eta')$ are both above $\nu$, the law of $X$ under $P^{lo}_{B_{n^*}}$, and below the law for $hi$. By (4.1) the gaps of $E X_x^2$ are at most $p_x^{B_{n^*}}$. So as for $N=3$ they can be coupled with $E\sum_{x\in B_{0.7n}}|X_x^2-X_x'^2|\le Cn^2e^{-cn}$. By Proposition 10, replacing $R(\cdot\mid\eta)$ by the law under $\mu_\eta$ costs at most $Cn^2e^{-c_2n}$ more. This is (i) of Lemma 9 with $n'=\lfloor0.7n\rfloor$ and $d=\lfloor n/20\rfloor$. (ii) For $D=D_0,D_1$ the means of $t^D_x$ under $R(\cdot\mid\eta)$ are at most $p_x^D\le Ce^{-cn}$ as in the proof of (H2), and under $\mu_\eta$ at most $e^{-c_2n}$ larger, since $0\le t\le1$. The laws $\mu_\eta,\mu'_{\eta'}$ are of type U on $D_0$. Lemma 9 gives that they differ on $B_{n'-2d-1}\supset B_{n/2}$ by at most $Ce^{-cn}$. Average over $\eta$ (law $w$) and $\eta'$ (law $R$) and add $w(F)+R(F)\le e^{-c_2n}$. $\square$

## 10. Proof of Theorems A and B

It is enough to treat large $L$. Let $n=L$, let $R$ be the law of $M$ on $B_L$ under $P^f_L=P_{B_L}$, and $w$ its law under $P^\zeta_L$. Given $M$ the signs are independent Ising models, so $w=GR/R(G)$ with $G$ as in Lemma 11. Lemma 11 gives (H1) and (H3) for the bad events defined there.

*(H2).* Let $B=B_{2l}(z)$ and $y\in B_l(z)$. We claim $E_{P_{B_{8l}(z)}}\langle\sigma_y\rangle^+_{B,|s^i|}\le Ce^{-c_1l}$ for each $i$. By symmetry of the free measure we may take $i=3$ for $N=3$ and $i=1$ for $N=4$. For $N=3$ the magnetisation increases in $X_B$, whose law is below that of $P_B^{hi}$ by Lemma 3(a), so the mean is at most $p_y^B$. For $N=4$, given $X$, the law of $|\cos\theta|$ on $B$ is below the aligned one by Lemma 3(c), so the conditional mean is at most $\pi_y^B(X)\le2\beta\sum_{y'\sim y}t^B_{y'}(X)$, which increases in $X$, so by Lemma 3(a) and Lemma 5 the mean is at most $2\beta\sum_{y'\sim y}p^B_{y'}$. Proposition 6 gives the claim. By Markov's inequality $P_{B_{8l}(z)}(\mathrm{Bad}_l(z))\le Cl^2e^{-(c_1-c_0)l}$. Proposition 13 with $n=8l$, $\Lambda=B_L$, and $B_{2l}(z)\subset B_{4l}(z)$ gives
$$R(\mathrm{Bad}_l(z)\mid M\text{ outside }B_{8l}(z))\le Cl^2e^{-(c_1-c_0)l}+Ce^{-8cl}\le e^{-c_0l}$$
for $l\ge l_0$, when $c_0$ is chosen small enough. This is (H2).

*Conclusion.* Apply Proposition 10 and let $F,n^*,l_2,r^*$ be as there. Compare $P^\zeta_L$ with $P^f_L$ on $B_{n^*/2}$ in three steps.
1. Off $F$ no site of $\Gamma_{r^*}$ is cut. By the argument in the proof of Lemma 11, given $M\notin F$, the signs on $B_{n^*}$ under $P^\zeta_L$ and under $P^f_L$ differ in law by at most $\sum_i\sum_{x\in B_{n^*}}\langle\sigma_x\rangle^+_V\le CL^3e^{-c_0l_2}$. So up to $w(F)+CL^3e^{-c_0l_2}$ we may replace the signs under $P_L^\zeta$ by signs drawn from the free Ising models given $M$. Call the result $\tilde P$. Under $\tilde P$ the moduli have law $w$ and the law of the signs given the moduli is that of $P_{B_L}$.
2. Off $F$, given $M$ on $B_L\setminus B_{n^*}$, the law of $M$ on $B_{n^*}$ under $w$ and under $R$ differ by at most $e^{-c_2L}$. So given $M_{B_L\setminus B_{n^*}}=\eta\notin F$, the spins on $B_{n^*}$ under $\tilde P$ have the law $P_{B_L}(\cdot\mid M_{B_L\setminus B_{n^*}}=\eta)$ up to $e^{-c_2L}$.
3. By Proposition 13 with $\Lambda=B_L$ and $B_{n^*}$, this law restricted to $B_{n^*/2}$ is within $Ce^{-cL}$ of $P_{B_{n^*}}$, for almost every $\eta$.
So $\|P^\zeta_L|_{B_{n^*/2}}-P_{B_{n^*}}|_{B_{n^*/2}}\|\le Ce^{-cL}$. Averaging Proposition 13 over the law of $\eta$ under $P_{B_L}$ gives the same bound for $P^f_L$. Since $n^*/2\ge0.37L\ge L/4$, the theorems follow. $\square$

## 11. Proof of Theorem C

All $J_e=\beta$.
*1 and 2.* Let $\mu$ be a Gibbs measure (one exists by compactness). By the DLR equation $\mu|_{B_L}$ is a mixture of $P^\zeta_L$. So $\|\mu|_{B_{L/4}}-P^f_L|_{B_{L/4}}\|\le Ce^{-cL}$. Two Gibbs measures agree on every $B_{L/4}$ up to $2Ce^{-cL}$. Since this holds for all larger $L$ and restriction does not increase the distance, they are equal. Lattice symmetries and $O(N)$ map Gibbs measures to Gibbs measures, so $\mu_\beta$ is invariant. A periodic measure on a torus of side at least $2L+3$, given the spins outside a copy of $B_L$, is some $P^\zeta_L$, so it obeys the same bound. By $O(N)$ invariance $\langle s_0\rangle^f=0$, and each component of $s_0$ along a unit vector lies in $[-1,1]$, so $|\langle s_0\rangle^\zeta_L|\le2Ce^{-cL}$. The comparison between $P^\zeta_L$ and $\mu_\beta$ costs at most $2Ce^{-cL}$, and we rename the constant.
*3.* Apply DLR in $B_d$: $E[f\mid s\text{ outside }B_d]=\int f\,dP_d^{\zeta}$, which differs from the constant $\int f\,dP_d^f$ by at most $2C\|f\|_\infty e^{-cd}$, because $r\le d/4$. So $|\mathrm{Cov}(f,g)|\le E|g|\,|E[f\mid\cdot]-E f|\le4C\|f\|_\infty\|g\|_\infty e^{-cd}$.
*4.* Let $q_L(\beta)=|B_L|^{-1}\log Z^f_L(\beta)$. Then $q_L'(\beta)=|B_L|^{-1}\sum_{xy}\langle s_x\cdot s_y\rangle^f_L$ over the edges of $B_L$. For an edge $xy$ with $B_h(x)\subset B_L$ and $h \ge 4$, the free measure given the spins outside $B_h(x)$ is a mixture of translates of $P_h^\zeta$, so $|\langle s_x\cdot s_y\rangle^f_L-\langle s_x\cdot s_y\rangle_{\mu_\beta}|\le4Ce^{-ch}$. The edges closer than $h$ to the boundary are a vanishing fraction. So $q_L'(\beta)\to2\langle s_0\cdot s_{(1,0)}\rangle_{\mu_\beta}=:g(\beta)$ for every $\beta>0$. The function $g$ is continuous: if $\beta_k\to\beta$, every weak limit of $\mu_{\beta_k}$ is a Gibbs measure at $\beta$, hence is $\mu_\beta$. Since $0\le q_L'\le2$, dominated convergence in $q_L(\beta)-q_L(\beta')=\int q_L'$ shows that the pressure is an integral of $g$, so it is $C^1$ with derivative $g$. $\square$

## 12. Remarks, scope, and what stays open

1. **Hypotheses.** Theorem A rests on (D) and on nothing else outside this text except standard facts (random-cluster measures with $q=2$, FKG, Pinsker, Griffiths). Theorem B rests on (DHY). If one of these inputs were withdrawn, the corresponding theorem would become conditional on it.
2. **A second route to Theorem A for constant strengths.** For $J_e=\beta$ and $N=3$ one can replace Lemmas 7 and 8 by (DHY). By Lemma 5 and the monotonicity in Section 5, $p_x^D\le p_x^{B_d(x)}\le2\beta\sum_{y\sim x}E^{e_1}_{B_d(x)}[s_y^1]$. Under $P^{e_1}$ and $N=3$, given the spins outside $B_{d-1}(y)$ and $r$, $E[s^1_y]\le r_yt_y(r)$, which increases in $r$. By Lemma 3(a), now with $X$ low in the state with boundary $e_1$, the mean is at most $E^{e_1}_{B_{d-1}(y)}[s^1_y]$. (The lower order under $P^{lo}_\Lambda$ instead of $P_\Lambda$ holds by the same proof, since the layer $\uparrow$ then has a boundary of modulus 0.) So Proposition 6 follows from (DHY). The theorem for the homogeneous model therefore has two independent supports.
3. **N = 2.** The theorem must fail for the XY model in its power-law phase. The proof shows where: Proposition 6 is false there.
4. **N ≥ 5 is open here.** The proof needs a first layer whose law is FKG. For $N\le4$ each layer is an Ising or an XY model, and Lemma 1 gives this. For $N\ge5$ a layer with at least three components appears, and the correlation inequality needed for it is not known to us.
5. **What is not claimed.** No rate and no dependence of $C,c$ on $\beta$. Nothing about the continuum limit $\beta\to\infty$, the mass, or the reconstruction of a quantum field theory. No analyticity of the pressure.
6. **Relation to the block.** The continuum construction starts from the periodic thermodynamic state at each large $\beta$. By Theorem C this state is the only Gibbs measure, and every other sequence of boundary conditions, also a frustrated one, gives the same state. The choice of periodic boundary conditions in the first limit is therefore not a restriction.
7. **Closest earlier results.** (DHY) Theorem 1.1 has free and constant boundaries and the spin only. Its Remark 1.3 says that it is natural to expect (1.3) for all boundary conditions, "but it does not seem to be that immediate". Theorem C.2 gives this for $N=3,4$. OpenAI's paper on the O(4) model (23 September 2026, Corollary 1.2) has all observables for the periodic state and says that "no assertion about every nonperiodic Gibbs state is included". Zenodo 24101645 has the decay of the one-point function for all pinned boundaries when $n\ge4$, conditional on one estimate, and says that it does not assert uniqueness. arXiv:2611.01532 and arXiv:2610.16833 name uniqueness as not covered or open. New here are the control of even observables under arbitrary boundaries, the uniqueness of the Gibbs measure, and $N=3$ with arbitrary boundaries.

````

### TOOL RESULT  2026-12-30T17:38:34

````
File created successfully at: /WORK/PC-8100084/out/proof.md (file state is current in your context — no need to Read it back)
````

### TOOL CALL Bash  2026-12-30T17:39:46

````
command:
cd /WORK/PC-8100084; tail -14 /SCRATCH/task-output | cut -c1-230
cat > out/src/decay_mc.py <<'E'
# Monte Carlo illustration of the final statement at one size. usage: decay_mc.py verify.py n beta seed
import sys, runpy, numpy as np
g = runpy.run_path(sys.argv[1]); mc = g['mc']; n = int(sys.argv[2]); be = float(sys.argv[3]); rng = np.random.default_rng(int(sys.argv[4]))
m = 2*n+3; X, Y = np.meshgrid(np.arange(m)-n-1, np.arange(m)-n-1, indexing='ij'); th = np.arctan2(Y, X)
z = {}; a = np.zeros((m, m, 3)); a[..., 2] = 1; z['aligned'] = a; a = np.zeros((m, m, 3)); a[..., 0], a[..., 1] = np.cos(th), np.sin(th); z['winding'] = a
R = {1: 6000, 2: 4000, 3: 3000, 4: 2000, 6: 1000}[n]; f, ef = mc(n, None, be, R, 100, 30, rng)
for k, v in z.items():
    q, e = mc(n, v, be, R, 100, 30, rng); print(f"beta={be} n={n} {k:8s} diff of E s3^2, E(s1^2-s2^2), E s0.s1:", ' '.join(f"{d:+.4f}({s:.4f})" for d, s in zip(q-f, np.hypot(e, ef))))
E
export OMP_NUM_THREADS=1
for s in 11 12; do for k in 1 2 4 5; do timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1 & done; done; wait; grep -h "^claim" t/s1?.c?.log; grep -L "True" t/s1?.c?.log
for n in 1 2 3 4 6; do timeout 100 python3 -I out/src/decay_mc.py out/verify.py $n 1.0 $n > t/mc$n.log 2>&1 & done; wait; cat t/mc?.log | tee out/runs/decay_mc.log | cut -c1-200
grep -n ";" out/proof.md | head

description:
Run extra seeds, size-decay Monte Carlo and a semicolon check
````

### TOOL CALL Bash  2026-12-30T17:39:52

````
command:
cd /tmp; UA="Mozilla/5.0 (compatible; generic-research-client)"; T=/TOOLS
q(){ curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$1&sort=mostrecent&size=8" | python3 -I -c "
import json,sys
try:
  d=json.load(sys.stdin); print('== $1'); [print('  ',h['id'],h['metadata'].get('publication_date'),h['metadata']['title'][:120]) for h in d['hits']['hits']]
except Exception as e: print('== $1 ERR',e)"; }
for s in '%22nonperiodic+Gibbs%22' '%22Gibbs+state%22+AND+%22Heisenberg%22+AND+unique' '%22classical+Heisenberg%22+AND+Gibbs' '%22every+boundary+condition%22+AND+spin' '%22O(n)+model%22+AND+Gibbs+AND+unique' '%22one+Gibbs%22+AND+spin' '%22two-dimensional%22+AND+%22O(3)%22+AND+Gibbs' '%22strong+spatial+mixing%22+AND+spin'; do q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6) & done; wait; cat /tmp/zq.*; rm -f /tmp/zq.*
python3 -I $T/list_issues.py PC-141 > /tmp/pc141b.txt 2>&1; diff <(grep '^#' /tmp/pc141.txt | cut -d' ' -f1) <(grep '^#' /tmp/pc141b.txt | cut -d' ' -f1); grep -n -i -E "R16|Heisenberg" /tmp/pc141b.txt | cut -c1-200
(timeout 50 python3 -I $T/list_citing.py 2611.01532 --grep unique,Gibbs,boundary 2>&1 | cut -c1-200 | head -12) & (timeout 50 python3 -I $T/list_citing.py 2610.16833 --grep unique,Gibbs 2>&1 | cut -c1-200 | head -12) & wait

description:
Repeat novelty search on Zenodo, public issues and citations
````

### TOOL CALL WebSearch  2026-12-30T17:39:52

````
query:
"Heisenberg model" OR "O(N) model" square lattice "unique Gibbs measure" "every temperature" N=3 weak mixing uniformly in boundary conditions December 2026 github.io OR arXiv

mode:
extended
````

### TOOL RESULT  2026-12-30T17:39:55

````
92:                 15 Uniqueness after canonical normalization                                                         117
94:                    15.2 An elementary uniqueness mechanism . . . . . . . . . . . . . . . . . . . . . . . . . . 118
102:               square lattice Λ, let qx ∈ S ⊂ R and let σ be normalized area measure on S . Its Gibbs probability
143:               speciĄed nearest-neighbor model and periodic thermodynamic state, as the bare coupling tends to
162:                 Stottmeister and Tanimoto proved existence and uniqueness for the constrained small-Ąeld variational
170:                 to inĄnity. Existence and uniqueness of this periodic limit are part of the preliminary estimates.
202:                 Theorem 1.1 (Canonical continuum limit). For the nearest-neighbor probability (1.1), the periodic
217:                    The assertion concerns the one lattice action and periodic thermodynamic state speciĄed above.
253:                    Theorem1.2constructs a continuum limit along a prescribed trajectory. Theorem 1.1 identiĄes its
338:           the same exact blocking geometry serves both Euclidean symmetry and canonical uniqueness.
1030:               the periodic limit and its uniqueness as in [28, Section 3.12]. For homogeneous rectangles, apply the
3013:                converting the chord-square action into the nearest-neighbor Gibbs weight. This construction uses

[exited with code 0]
[1]   Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
[2]   Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
[3]   Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
[4]   Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
[5]   Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
[6]   Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
[7]-  Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
[8]+  Done                    timeout 58 python3 -I t/one.py out/verify.py $k $s > t/s$s.c$k.log 2>&1
claim 1 True 0.9s
claim 2 True 0.6s
claim 4 True 0.1s
claim 5 True 0.8s
claim 1 True 0.9s
claim 2 True 0.6s
claim 4 True 0.1s
claim 5 True 0.8s
[1]   Done                    timeout 100 python3 -I out/src/decay_mc.py out/verify.py $n 1.0 $n > t/mc$n.log 2>&1
[2]   Done                    timeout 100 python3 -I out/src/decay_mc.py out/verify.py $n 1.0 $n > t/mc$n.log 2>&1
[3]   Done                    timeout 100 python3 -I out/src/decay_mc.py out/verify.py $n 1.0 $n > t/mc$n.log 2>&1
[4]-  Done                    timeout 100 python3 -I out/src/decay_mc.py out/verify.py $n 1.0 $n > t/mc$n.log 2>&1
[5]+  Done                    timeout 100 python3 -I out/src/decay_mc.py out/verify.py $n 1.0 $n > t/mc$n.log 2>&1
beta=1.0 n=1 aligned  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.1212(0.0007) +0.0012(0.0011) +0.1358(0.0011)
beta=1.0 n=1 winding  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0093(0.0007) +0.0018(0.0012) -0.0869(0.0012)
beta=1.0 n=2 aligned  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0532(0.0009) -0.0007(0.0015) +0.0539(0.0014)
beta=1.0 n=2 winding  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0049(0.0009) -0.0017(0.0015) -0.0301(0.0015)
beta=1.0 n=3 aligned  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0218(0.0011) +0.0004(0.0017) +0.0237(0.0016)
beta=1.0 n=3 winding  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0016(0.0010) +0.0021(0.0017) -0.0116(0.0017)
beta=1.0 n=4 aligned  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0110(0.0012) -0.0050(0.0022) +0.0088(0.0021)
beta=1.0 n=4 winding  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0026(0.0013) -0.0011(0.0022) -0.0011(0.0021)
beta=1.0 n=6 aligned  diff of E s3^2, E(s1^2-s2^2), E s0.s1: +0.0009(0.0018) -0.0041(0.0030) -0.0001(0.0029)
beta=1.0 n=6 winding  diff o
[... 80 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:40:48

````
[1]   Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
[5]   Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
[6]   Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
[7]-  Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
[8]+  Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
[2]   Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
[3]-  Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
[4]+  Done                    q "$s" > /tmp/zq.$(echo "$s" | md5sum | cut -c1-6)
== %22two-dimensional%22+AND+%22O(3)%22+AND+Gibbs
== %22classical+Heisenberg%22+AND+Gibbs
   25649118 2026-12-26 Continuous Phase Transition Proven for Classical XY and Heisenberg Magnets in 3D and Higher
== %22strong+spatial+mixing%22+AND+spin
   24465361 2026-11-23 Constant-time perfect marginal sampling for the hard-core model below the tree threshold
   25458830 2026-12-20 Proper colorings of trees and high-girth graphs have strong spatial mixing at q = Δ + 1
   24723676 2026-12-01 Coexistence of Infinite + and - Clusters in the Ising Model on the Square Matching Lattice Z_*^2 for All Subcritical Tem
== %22Gibbs+state%22+AND+%22Heisenberg%22+AND+unique
   25649118 2026-12-26 Continuous Phase Transition Proven for Classical XY and Heisenberg Magnets in 3D and Higher
== %22nonperiodic+Gibbs%22
== %22O(n)+model%22+AND+Gibbs+AND+unique
== %22one+Gibbs%22+AND+spin
   24775399 2026-12-03 Undecidability of symmetry breaking at low positive temperatures in one classical finite-range lattice model: temperatur
== %22every+boundary+condition%22+AND+spin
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
== public issues that name 2610.16833: 0
== papers that cite 2610.16833: 5, 0 with unique/gibbs
[1]-  Done                    ( timeout 50 python3 -I $T/list_citing.py 2611.01532 --grep unique,Gibbs,boundary 2>&1 | cut -c1-200 | head -12 )
[2]+  Done                    ( timeout 50 python3 -I $T/list_citing.py 2610.16833 --grep unique,Gibbs 2>&1 | cut -c1-200 | head -12 )
Shell cwd was reset to /WORK/PC-8100084
````

### TOOL RESULT  2026-12-30T17:40:55

````
Web search results for query: ""Heisenberg model" OR "O(N) model" square lattice "unique Gibbs measure" "every temperature" N=3 weak mixing uniformly in boundary conditions December 2026 github.io OR arXiv"

Links: [{"title":"Absence of Phase Transitions in the Repulsive Blume–Emery–Griffiths Model on the Square and Honeycomb Lattices","url":"https://arxiv.org/pdf/2612.15911"},{"title":"Absence of Phase Transitions in the RepulsiveBlume–Emery–Griffiths Modelon the Square and Honeycomb Lattices","url":"https://arxiv.org/html/2612.15911v1"},{"title":"Exponential decay of loop lengths in the loop $O(n)$ model with large $n$","url":"https://arxiv.org/pdf/1412.8326"},{"title":"O(n) Model -- from Wolfram MathWorld","url":"https://mathworld.wolfram.com/OnModel.html"},{"title":"On the Wasserstein distance and the Dobrushin uniqueness theorem","url":"https://arxiv.org/pdf/2305.19371"},{"title":"Structure of Gibbs measures for planar FK-percolation and Potts models","url":"https://arxiv.org/pdf/2106.02403"},{"title":"XY Model -- from Wolfram MathWorld","url":"https://mathworld.wolfram.com/XYModel.html"},{"title":"Uniform Lipschitz Functions on the Triangular Lattice Have Logarithmic Variations","url":"https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7897325/"},{"title":"Lectures on the Ising and Potts models on the hypercubic lattice","url":"https://arxiv.org/pdf/1707.00520"}]

The search didn't turn up a paper that establishes a unique Gibbs measure at every temperature for the N=3 (Heisenberg) model on the square lattice. I shortened your query and dropped the operators, so the results are looser than your original query intended.

- **Closest match:** A Wolfram MathWorld entry, updated about two days ago, says for the square lattice and every n>=3, OpenAI (2026c) proved finite-volume exponential decay of spin correlations. It also cites Pei (2026) for exponential decay of spin two-point correlations on finite square-lattice subgraphs with free boundary, for n>=3. Both are secondary citations here, and I couldn't open the original papers, so treat them as unverified.
- **Prediction, not proof:** The same family of sources notes that for n ≥ 3, it is predicted that no phase transition occurs and that spin-spin correlations decay exponentially fast at every positive temperature.
- **High-temperature result:** Dobrushin-type arguments give uniqueness only at high temperature. One paper applies this to the classical Heisenberg model, noting that provided that 12dC_0C_1(β)β < 1, there exists a unique limit Gibbs distribution at inverse temperature β > 0. That condition does not cover all temperatures.
- **Not relevant:** The arXiv result on the Blume–Emery–Griffiths model (2612.15911) proves uniqueness at every positive temperature, but for a different model, not the O(N) or Heisenberg model.

A follow-up search for the Pei or OpenAI papers directly, or for "classical Heisenberg model square lattice uniqueness arXiv", would be the next step.


````

### TOOL CALL Bash  2026-12-30T17:41:06

````
command:
ls -la /tmp/zq* 2>&1 | head; ps -eo pid,lstart,args | grep -E "zq\.|dl/zen" | grep -v grep | cut -c1-200 | head
if [ ! -e /tmp/zq.sh ]; then cat > /tmp/zq.sh <<'EOF_RESTORE'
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
EOF_RESTORE
fi; wc /tmp/zq.sh; bash -n /tmp/zq.sh && echo syntax ok
grep -l -s "zq\.sh" /WORK/*/notes.md 2>/dev/null | head -3; ls -la /tmp/pc141*.txt /tmp/px.py

description:
Restore the script I deleted by mistake and check whether anything uses it
````

### TOOL RESULT  2026-12-30T17:41:06

````
total 4728
drwxrwxr-x   2 user user    4096 Dec 30 16:40 .
drwxrwxrwt 161 root   root    135168 Dec 30 17:41 ..
-rw-rw-r--   1 user user  149038 Dec 30 16:32 1.json
-rw-rw-r--   1 user user      26 Dec 30 16:32 1.q
-rw-rw-r--   1 user user     460 Dec 30 16:32 10.json
-rw-rw-r--   1 user user      26 Dec 30 16:32 10.q
-rw-rw-r--   1 user user    1476 Dec 30 16:32 1312.0961.txt
-rw-rw-r--   1 user user   35153 Dec 30 16:32 2.json
-rw-rw-r--   1 user user      18 Dec 30 16:32 2.q
 16  73 623 /tmp/zq.sh
syntax ok
-rw-rw-r-- 1 user user 35403 Dec 30 17:20 /tmp/pc141.txt
-rw-rw-r-- 1 user user  1836 Dec 29 22:48 /tmp/pc14177_a.txt
-rw-rw-r-- 1 user user   733 Dec 29 22:48 /tmp/pc14177_b.txt
-rw-rw-r-- 1 user user 35399 Dec 30 17:39 /tmp/pc141b.txt
-rw-rw-r-- 1 user user   254 Dec 30 17:29 /tmp/px.py
````

### TOOL CALL Bash  2026-12-30T17:41:53

````
command:
cd /WORK/PC-8100084/out; python3 -I - <<'E'
p='verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("# Claim 4: correlation inequalities (Lemmas 1, 5(c), 6(b))","# Claim 4: correlation inequalities (Lemmas 1, 3(c), 4(b), 4(c))")
r("# Lemma 7 (connection probability against the one-point function) on a chain of sites, end site 3 next to the boundary","# Lemma 5 (connection probability against the one-point function) on a chain of 4 sites with a boundary spin at one end")
r("three_copy_low=9., conn=9.)","three_copy_low=9., conn=9., explore=9.)")
r("""    note("smallest margins: " + ", ".join(f"{k} {x:.2e}" for k, x in worst.items()) + f". {n} site laws""","""    # Lemma 7, exploration of the boundary cluster: two sites, each with three outside neighbours e_3.
    # P(x<->y, not <->g) under the aligned measure is at most P(x<->y) under the free measure
    x_, w_ = np.polynomial.legendre.leggauss(40); a = (x_ + 1) / 2; W = np.outer(w_, w_); aa = np.outer(a, a); r_ = np.sqrt(1 - a * a); rr = np.outer(r_, r_)
    for be in (.3, 1., 2., 3.):
        t_ = be * aa; h = 3 * be * (a[:, None] + a[None, :]); dh = 3 * be * (a[:, None] - a[None, :]); xy = np.i0(be * rr)
        Zal = 2 * np.exp(t_) * np.cosh(h) + 2 * np.exp(-t_) * np.cosh(dh)
        lhs = (W * xy * 4 * np.sinh(t_) * np.exp(-h)).sum() / (W * xy * Zal).sum()
        rhs = (W * xy * np.sinh(t_)).sum() / (W * xy * np.cosh(t_)).sum()
        worst['explore'] = min(worst['explore'], rhs - lhs)
    note("smallest margins: " + ", ".join(f"{k} {x:.2e}" for k, x in worst.items()) + f". {n} site laws""")
r('"correlation inequalities hold on random 4-cycles and 5-site Ising systems."','"Lemmas 1, 3(c), 4(b), 4(c): inequalities hold on random 4-cycles and 5-site Ising systems (proof: proof.md)."')
r('"influence bound through a ring with cut sites holds on 9x9 random Ising systems."','"Lemma 11: influence bound through a ring with cut sites holds on 9x9 random Ising systems (proof: proof.md)."')
r('"ring geometry, order of constants and spin-wave cost are as stated."','"Proposition 10 and Lemma 8: ring geometry, order of constants and spin-wave cost are as stated, for the listed parameters."')
open(p,'w').write(s)
E
cat > README.md <<'E'
# One Gibbs state for the 2D classical Heisenberg model at every temperature

PC-141, block YM-R16 (two-dimensional O(3) sigma model). Claim type: **partial result** for the block. The theorems below are complete as stated.

## Result

Nearest-neighbour ferromagnetic O(N) model on $\mathbb Z^2$, unit spins, weight $\exp(\beta\sum s_x\cdot s_y)$, N = 3 and N = 4, every finite $\beta$.
Hold the spins outside the box $B_L$ in any pattern $\zeta$, also a twisted or random one. The law of all spins in $B_{L/4}$ differs from the free-boundary law by at most $Ce^{-cL}$ in total variation, with $C,c>0$ that depend on $\beta$ only.
So there is exactly one infinite-volume Gibbs measure at every temperature, and translation invariance is not assumed. Free, periodic and all fixed boundaries converge to it exponentially fast.

The continuum construction of the block starts from the periodic state at each large $\beta$. The result shows that this state is the only one, so the choice of periodic boundaries is no restriction.

## Claims

1. **Theorem A.** N = 3, all strengths $J_e\in[0,\beta]$: exponential loss of memory of every boundary condition. Proved in `proof.md`, from the free-decay theorem of OpenAI (23 September 2026).
2. **Theorem B.** N = 4, constant strength: the same. Proved in `proof.md`, from Theorem 1.1 of Ding, Huang and Yang (arXiv:2611.04908).
3. **Theorem C.** Unique Gibbs measure, exponential convergence for all boundaries, exponential decay of covariances of all bounded local observables (bond energies included), pressure continuously differentiable in $\beta$. Proved in `proof.md`.
4. **Correlation inequalities** (Lemmas 1, 3, 4). In particular the change of $\langle\cos(\theta_x-\theta_y)\rangle$ caused by a boundary with summed signs is at most $\langle\cos(\theta_x+\theta_y)\rangle$ for the aligned boundary. Proved, and tested on random systems.
5. **Influence through a ring with few bad blocks** (Lemma 11). Proved, and tested on random Ising systems.
6. **Two-scale proposition** (Proposition 10) and the spin-wave estimate (Lemma 8). Proved, with the integer geometry and the order of constants checked by program.

## How to reproduce

`python3 -I verify.py` (needs numpy, about half a minute on one core). Output in `check_output.txt`. A PASS line means that the finite tests named in that line passed. The theorems themselves rest on the written proof. The program contains controls that must fail and do.
`src/decay_mc.py` with log `runs/decay_mc.log` shows the decay of the boundary effect at $\beta=1$. It illustrates and proves nothing.

## The most delicate point

The natural ordering argument for $|s^3|$ fails when all outside moduli are fixed: the upper comparison is not available. A star with outside spins on perpendicular axes shows this (Remark 2 of `proof.md`, reproduced in `verify.py`).
For N = 3 the proof uses only the lower comparison, for all three components at once, because the three squares add up to 1. For N = 4 it runs the two-scale argument twice.

## Closest earlier results

- Ding, Huang, Yang, arXiv:2611.04908, Theorem 1.1: free boundary and constant boundary, spin observable only. Remark 1.3 says it is natural to expect the bound for all boundary conditions, "but it does not seem to be that immediate". Theorem C gives this for N = 3 and 4.
- OpenAI, O(4) mass bounds (23 September 2026), Corollary 1.2: all observables for the periodic O(4) state. The paper says that "no assertion about every nonperiodic Gibbs state is included".
- Zenodo 24101645: one-point decay for all pinned boundaries, n at least 4, conditional on one estimate, no uniqueness.
- arXiv:2610.16833 calls uniqueness at all temperatures conjectured and still open. arXiv:2611.01532 says that uniqueness is not covered there.

New here: even observables under arbitrary boundaries, uniqueness of the Gibbs measure, and arbitrary boundaries for N = 3.

## What stays open

- The rest of the block: the continuum limit, its four-point function, the OS axioms and the gap are not touched.
- N at least 5. The proof needs a correlation inequality for a layer with three or more components.
- Explicit constants or rates. They depend on $\beta$ and are not computed.
- Both inputs are theorems from 2026 that are not refereed as far as we know. We did not run the public Lean proof of the first one.
E
cat > sources.md <<'E'
# Sources opened (30 December 2026)

1. OpenAI, *Exponential decay in two-dimensional classical O(n) models*, 23 September 2026. https://github.com/openai/math (folder preprints). Used: Theorem 1.1 (input D), Corollary 1.2, and the sentence that uniqueness of infinite-volume Gibbs states is not proved.
2. OpenAI, Lean scope file `lean/docs/215.md`. https://github.com/openai/math/blob/main/lean/docs/215.md. Used: the scope of the formal proof (every finite subgraph, free boundary, strengths at most beta).
3. J. Ding, X. Huang, Y. Yang (authors as given in the prior-work notes), *Exponential decay for the two-dimensional Heisenberg model*. https://arxiv.org/abs/2611.04908. Used: definitions, Theorem 1.1 (input DHY), Remarks 1.2 and 1.3.
4. OpenAI, *Sharp mass bounds for the two-dimensional O(4) model*, 23 September 2026. Same repository. Used: Corollary 1.2 and the remarks on nonperiodic Gibbs states.
5. OpenAI, *The canonical massive continuum limit of the two-dimensional O(3) model*, 4 October 2026. Same repository. Used: the statement that the construction starts from the periodic thermodynamic state.
6. *The massive phase of the two-dimensional Heisenberg model is stable under small anisotropy*. https://arxiv.org/abs/2611.01532. Used: the remark that uniqueness is not covered.
7. *Regularity theory for lattice based harmonic maps and low temperature Gibbs measures of the spin-O(N) model*. https://arxiv.org/abs/2610.16833. Used: uniqueness conjectured at all T > 0, still open.
8. *Small perturbations of the 2d classical Heisenberg model*. https://arxiv.org/abs/2610.16824. Used: the remark that a unique limit is not known.
9. *Exponential decay in two-dimensional vector spin glasses with at least four components*. https://zenodo.org/records/24101645. Used: Theorem 1.4 and the remark on uniqueness.
10. *Power decay on the square lattice at and beyond the inverse fourth power*. https://zenodo.org/records/25665867. Used: single-spin boundary effect, and the sentence that no uniqueness claim is made.
11. *Exponential decay of the two-dimensional O(n) model on tori, n >= 3*. https://zenodo.org/records/25731245. Record page only.
12. H. Duminil-Copin, *Lectures on the Ising and Potts models on the hypercubic lattice*. https://arxiv.org/abs/1707.00520. Used: Section 1.3, positive association and monotonicity of the random-cluster model, Griffiths inequality.

Searches: Zenodo (about 17 queries), four web searches, the public issues on PC-141, and the citation lists of 2611.04908 (list not available), 2611.01532 and 2610.16833. No proof of uniqueness for N = 3 or 4 was found.
E
grep -n -i "^authors\|Jian Ding\|Huang" ..//PAPERS/2611.04908.txt | head -5
(python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; cat check_output.txt | cut -c1-330)

description:
Update checker, write README and sources, run full verification
````

### TOOL RESULT  2026-12-30T17:42:13

````
15:Jian Ding
18:Fenglin Huang *
exit 0
   smallest margins: aligned_gap 1.79e-01, low 8.97e-02, three_copy_up 2.24e-01, three_copy_low 6.79e-03, conn 4.43e-04, explore 5.69e-02. 96 site laws with random outside moduli. Free symmetry error 5.6e-16
   control: with 1/3 in place of 2/3 the aligned bound fails for 2 of 4 temperatures
CLAIM 1: PASS  O(3): gap bound and three-component sandwich hold on the 2x2 box. The theorem itself rests on proof.md.  [1s]
   smallest margins: gap4 2.16e-01, order_up 1.39e-02, order_low 1.14e-02, sum_rule 1.00e-06, ring_quenched 4.00e-04
   control: for the star with perpendicular outside axes log(Z_free/Z_out) increases from 0.0e+00 to 0.0335, so the naive high side is rejected
CLAIM 2: PASS  O(4): gap bound, order of rho and quenched bound hold on the 2x2 box. The theorem itself rests on proof.md.  [2s]
   n=1: largest deviation from the free state in standard errors: aligned 62.6, wall 1.2, winding 27.6, random 10.5
   n=8: largest deviation from the free state in standard errors: aligned 1.1, wall 1.2, winding 1.9, random 1.7
CLAIM 3: PASS  Monte Carlo at beta=1: boundary effect visible at n=1, within noise at n=8. The theorem itself rests on proof.md.  [16s]
   smallest margins: phase 4.87e-04, gap 1.27e-03, b2 3.82e-05, mono 2.60e-06, ising -1.11e-16. Control with a negative coupling fails in 28 of 150 cases
CLAIM 4: PASS  Lemmas 1, 3(c), 4(b), 4(c): inequalities hold on random 4-cycles and 5-site Ising systems (proof: proof.md).  [16s]
   24 random environments: smallest margin 2.30e-01, ring separation margin 3.73e+00, largest left side 0.273, control count 10
CLAIM 5: PASS  Lemma 11: influence bound through a ring with cut sites holds on 9x9 random Ising systems (proof: proof.md).  [17s]
   ring covers exact, at most 49 boxes in conflict (200 allowed), constants checked for 9 pairs (K, c0)
   control: a single annulus (no pigeonhole) never closes the estimate: True
   spin-wave cost from 153.1 (t=4) down to 28.9 (t=256), below the stated bound in all cases: True
CLAIM 6: PASS  Proposition 10 and Lemma 8: ring geometry, order of constants and spin-wave cost are as stated, for the listed parameters.  [20s]
````

## ASSISTANT  2026-12-30T17:42:22

Everything passes in 20 s with exit code 0. What's left: fix the author line, write the log, `summary.json` and the review checklist, then do a last check of the public issues.

### TOOL CALL Bash  2026-12-30T17:42:43

````
command:
cd /WORK/PC-8100084; sed -n '13,24p' /PAPERS/2611.04908.txt | cut -c1-120; for i in 2611.01532 2610.16833 2610.16824; do echo "$i: $(sed -n '10,24p' /PAPERS/$i.txt | grep -v '^$' | cut -c1-90 | tr '\n' '|')"; done
cat > out/log.md <<E
# Log (UTC, 30 December 2026)

- 17:20 Start. Read the plan and its review. Public issue search on PC-141: only two audits on YM-R16, nothing on Gibbs uniqueness.
- 17:22 First novelty search (Zenodo, web, citations). No public proof.
- 17:25 Dead end recorded: the upper comparison of |s^3| with all outside moduli fixed is false by the natural argument (star example). New route for N = 3: lower comparison for all three components, whose squares add up to 1.
- 17:28 New inequality: the influence of a boundary with summed signs on an XY pair correlation is at most the mean of cos(x+y) for the aligned boundary. It allows the two-scale argument at the first layer for N = 4.
- 17:29 XY inequalities tested on 600 random three-site systems, no violation.
- 17:31 Checker written, all six groups pass, controls fail as they should.
- 17:35 Opened the free-decay paper, the O(4) and O(3) manuscripts, arXiv:2611.04908 and the other sources.
- 17:38 Full proof written, then attacked line by line (direction of each order, inclusion of boxes, constants).
- 17:40 Extra seeds pass. Monte Carlo at beta = 1: the effect of the aligned boundary on the mean of (s^3)^2 falls from 0.121 (n = 1) to 0.053, 0.022, 0.011 (n = 2, 3, 4) and is within noise at n = 6.
- 17:40 Second novelty search with other wordings. No public proof.
- $(date -u +%H:%M) Test of the exploration lemma added. Full run of the checker passes in about 20 seconds. Deliverables written.
E
python3 -I - <<'E'
import json,platform
import numpy
r=dict([setup field],claim="partial result",
title="The 2D Heisenberg model has one Gibbs state at every temperature, with exponential mixing for all boundaries",
open_part="Block YM-R16 starts from the periodic thermodynamic state of the lattice O(3) model at each large beta. We settle for every beta whether this state depends on the boundary condition. The continuum part of the block is not touched.",
builds_on="None",
result="Take the nearest-neighbour ferromagnetic O(N) model on the square lattice with unit spins, N = 3 or N = 4, at any finite $\\beta$. For every pattern of boundary spins outside the box $B_L$, also twisted or random ones, the law of all spins in $B_{L/4}$ is within $Ce^{-cL}$ of the free-boundary law in total variation, where $C,c>0$ depend on $\\beta$ only. Hence there is exactly one infinite-volume Gibbs measure at every temperature, without assuming translation invariance, and free, periodic and all fixed boundaries converge to it exponentially fast. Covariances of all bounded local observables, bond energies included, decay exponentially, and the pressure is continuously differentiable in $\\beta$. For N = 3 the bound is uniform over all edge strengths in $[0,\\beta]$ and rests on the free-decay theorem of OpenAI (23 September 2026). For N = 4 it rests on Theorem 1.1 of Ding, Huang and Yang (arXiv:2611.04908). So the periodic state used for the O(3) continuum construction is the only Gibbs state. The continuum limit itself, N at least 5 and explicit rates stay open.",
checker_note="The theorems are proved in proof.md. verify.py tests the inequalities behind the proof on small systems by quadrature and transfer matrices, checks the integer geometry and the order of constants, runs a Monte Carlo test with frustrated boundaries, and contains controls that must fail.",
sources=[l.split('. ',1)[1].strip() for l in open('out/sources.md') if l[:1].isdigit()],
software="Python %s, numpy %s"%(platform.python_version(),numpy.__version__),
notes=["Method: Ising and XY layers of the spins, stochastic order of the moduli, a spin-wave step for aligned boundaries, and a two-scale bad-block argument for frustrated boundaries.",
"Hypotheses: ferromagnetic nearest-neighbour couplings, no external field, square lattice, N = 3 (strengths in [0, beta]) or N = 4 (constant strength).",
"Conditional on two unrefereed 2026 theorems, one for each N. For N = 3 and constant strength either of them is enough.",
"Closest earlier result: arXiv:2611.04908, Theorem 1.1 (free and constant boundaries, spin only), whose Remark 1.3 leaves all boundary conditions open. New: every boundary condition, every local observable, uniqueness of the Gibbs measure.",
"Also close: OpenAI O(4) mass bounds, Corollary 1.2 (periodic state only), and Zenodo 24101645 (one-point function, n at least 4, conditional, no uniqueness).",
"The natural upper comparison for the modulus with all outside moduli fixed fails (Remark 2). The proof does not use it.",
"Open: the continuum statements of the block, N at least 5, explicit constants."],
[setup field])
assert len(r['title'])<=110,len(r['title'])
s=open('out/sources.md').read().replace("J. Ding, X. Huang, Y. Yang (authors as given in the prior-work notes)","Ding, Huang and Yang"); open('out/sources.md','w').write(s)
r['sources']=[x.replace("J. Ding, X. Huang, Y. Yang (authors as given in the prior-work notes)","Ding, Huang and Yang") for x in r['sources']]
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False); print(len(r['title']),len(r['sources']))
E
cat >> notes.md <<'E'

## Review list (step 3), answered 2026-12-30
- Direction of bounds: every order in Lemma 3 re-derived. Upper side with full M outside is NOT used. t (monotone) used in bad events, not pi.
- Stored constants in verify.py: only 200, 100/kappa, 101, 400, 4000, checked with Fractions. No decimal constant is part of a proof.
- Printed numbers: only illustrative (0.0335, Monte Carlo). No enclosure is claimed.
- PASS: lines for claims 1-3 say that the theorem rests on proof.md.
- Ends of ranges: small L, n, d absorbed in C. N=2 low temperature: fails at Prop 6 as it must. beta=0 trivial.
- Model: DLR kernel with arbitrary outside spins, sup-norm boxes, total variation on all spins in B_{L/4}. J=beta in Theorem C.
- Claim type: partial result (block), theorem complete for N=3 all beta. Closest result named in README and summary.json.
- Side incident: a cleanup glob rm -f /tmp/zq.* also deleted a file of another session (a Zenodo query script). Restored from its printed text as /tmp/zq.sh (extension inferred).
E
python3 -I /TOOLS/list_issues.py PC-141 > t/iss.txt 2>&1; head -1 t/iss.txt | cut -c1-120; grep -i -c -E "R16|Heisenberg|O\(3\)" t/iss.txt; grep -n ";" out/*.md out/summary.json | head; grep -n -i -E "notes_plan\.md|brief|notes_literature\.md|notes_review\.md|notes_plan_review\.md|list_issues\.py|PC-8|[setup file]" out/*.md out/*.json out/src/*.py out/verify.py | head; ls -la out out/src out/runs; date -u

description:
Write log, summary.json and checklist, then run final hygiene checks
````

### TOOL RESULT  2026-12-30T17:42:44

````
# Exponential decay for the two-dimensional Heisenberg model

Jian Ding
† † thanks: New Cornerstone Science Laboratory, School of Mathematical Sciences, Peking University

Fenglin Huang *

Peng Yang *

December 16, 2026

###### Abstract
2611.01532: # The massive phase of the two-dimensional Heisenberg model|is stable under small anisotropy|Yan Ru Pei|Email: [email redacted]|November 2026|###### Abstract|Polyakov predicted that the classical Heisenberg model on $\mathbb{Z}^{2}$ has exponential|correlations at every temperature, and proofs of this have recently been posted. We show t|massive phase survives small anisotropy. For every inverse temperature $\beta$ there is|
2610.16833: The fact we obtain results uniformly in the boundary conditions allows us to extend our re|We also discuss implications of our analysis in dimensions $d\geq 3$.|Full text source: arxiv html|# Regularity theory for lattice based harmonic maps and low temperature Gibbs measures of|the spin-$O(N)$ model|Christophe Garban|Address: Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, 69622 |Email address: [email redacted]|
2610.16824: This is the first evidence that arbitrary small smooth modifications of the classical Heis|The two main ingredients used in our proof are the stability of the BKT phase under percol|Full text source: arxiv html|# Small perturbations of the $2d$ classical Heisenberg model|Christophe Garban|Address: Université Claude Bernard Lyon 1, CNRS UMR 5208, Institut Camille Jordan, 69622 |Email address: [email redacted]|
108 12
#15454 by AIdevsmartdata, 2026-12-30T16:48:37Z, labels type:solution,needs-review,no-checker
0
out:
total 120
drwxrwxr-x 4 user user  4096 Dec 30 17:42 .
drwxrwxr-x 7 user user  4096 Dec 30 17:32 ..
-rw-rw-r-- 1 user user  4354 Dec 30 17:41 README.md
-rw-rw-r-- 1 user user  2142 Dec 30 17:42 check_output.txt
-rw-rw-r-- 1 user user  1443 Dec 30 17:42 log.md
-rw-rw-r-- 1 user user 52592 Dec 30 17:38 proof.md
-rw-rw-r-- 1 user user  5361 Dec 30 17:42 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 17:39 runs
-rw-rw-r-- 1 user user  2566 Dec 30 17:42 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 17:39 src
-rw-rw-r-- 1 user user 24071 Dec 30 17:41 verify.py

out/runs:
total 12
drwxrwxr-x 2 user user 4096 Dec 30 17:39 .
drwxrwxr-x 4 user user 4096 Dec 30 17:42 ..
-rw-rw-r-- 1 user user 1090 Dec 30 17:39 decay_mc.log

out/src:
total 16
drwxrwxr-x 2 user user 4096 Dec 30 17:39 .
drwxrwxr-x 4 user user 4096 Dec 30 17:42 ..
-rw-rw-r-- 1 user user  836 Dec 30 17:39 decay_mc.py
-rw-rw-r-- 1 user user 2084 Dec 30 17:29 test_lemmas.py
Wed Dec 30 17:42:44 UTC 2026
````

### TOOL CALL Bash  2026-12-30T17:42:51

````
command:
cd /WORK/PC-8100084/out; tail -3 log.md | cut -c1-160; tail -4 README.md | cut -c1-160; sed -i '1a\
\
Start, test and end times are from the clock. Times between them are to within a few minutes.' log.md; head -5 log.md; python3 -I -c "
import json;r=json.load(open('summary.json'));print(r['setup field'],r['claim'],r['software']);print(r['sources'][2][:120]);t=r['result'];print(len(t), '\\\\,' in t)"; (python3 -I verify.py > /dev/null; echo "exit $?")

description:
Final read of file ends, JSON validity and checker exit code
````

### TOOL RESULT  2026-12-30T17:43:11

````
- 17:40 Extra seeds pass. Monte Carlo at beta = 1: the effect of the aligned boundary on the mean of (s^3)^2 falls from 0.121 (n = 1) to 0.053, 0.022, 0.011 (n 
- 17:40 Second novelty search with other wordings. No public proof.
- 17:42 Test of the exploration lemma added. Full run of the checker passes in about 20 seconds. Deliverables written.
- The rest of the block: the continuum limit, its four-point function, the OS axioms and the gap are not touched.
- N at least 5. The proof needs a correlation inequality for a layer with three or more components.
- Explicit constants or rates. They depend on $\beta$ and are not computed.
- Both inputs are theorems from 2026 that are not refereed as far as we know. We did not run the public Lean proof of the first one.
# Log (UTC, 30 December 2026)

Start, test and end times are from the clock. Times between them are to within a few minutes.

- 17:20 Start. Read the plan and its review. Public issue search on PC-141: only two audits on YM-R16, nothing on Gibbs uniqueness.
[setup value] partial result Python 3.12.9, numpy 2.3.4
Ding, Huang and Yang, *Exponential decay for the two-dimensional Heisenberg model*. https://arxiv.org/abs/2611.04908. Us
1079 False
exit 0
````

## ASSISTANT  2026-12-30T17:43:13

Done.

## USER  2026-12-30T17:56:48

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T17:56:53

````
command:
cd /WORK/PC-8100084; date -u; ls -la . out; wc notes_review.md; head -c 24000 notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-30T17:56:53

````
Wed Dec 30 17:56:53 UTC 2026
.:
total 180
drwxrwxr-x    7 user user  4096 Dec 30 17:56 .
drwxrwxr-x 1660 user user 69632 Dec 30 17:56 ..
-rw-rw-r--    1 user user 13350 Dec 30 17:14 notes_plan_review.md
-rw-rw-r--    1 user user 10502 Dec 30 17:14 notes_statement.md
drwxrwxr-x    5 user user  4096 Dec 30 17:34 dl
drwxrwxr-x    2 user user  4096 Dec 30 17:14 input
-rw-rw-r--    1 user user  3317 Dec 30 17:42 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 17:42 out
-rw-rw-r--    1 user user 10457 Dec 30 17:14 notes_plan.md
-rw-rw-r--    1 user user  3702 Dec 30 17:14 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 30 17:14 probe
-rw-rw-r--    1 user user  9661 Dec 30 17:56 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 30 17:42 t

out:
total 120
drwxrwxr-x 4 user user  4096 Dec 30 17:42 .
drwxrwxr-x 7 user user  4096 Dec 30 17:56 ..
-rw-rw-r-- 1 user user  4354 Dec 30 17:41 README.md
-rw-rw-r-- 1 user user  2142 Dec 30 17:42 check_output.txt
-rw-rw-r-- 1 user user  1538 Dec 30 17:42 log.md
-rw-rw-r-- 1 user user 52592 Dec 30 17:38 proof.md
-rw-rw-r-- 1 user user  5361 Dec 30 17:42 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 17:39 runs
-rw-rw-r-- 1 user user  2566 Dec 30 17:42 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 17:39 src
-rw-rw-r-- 1 user user 24071 Dec 30 17:41 verify.py
  74 1618 9661 notes_review.md
[setup line removed]
Closest earlier result: Ding, Huang, Yang, arXiv:2611.04908, Theorem 1.1 (1.3)-(1.4): exponential decay for free and constant boundary, spin observable only. Remark 1.3 leaves all boundary conditions open.
[setup line removed]

Review run of 30 December 2026, 17:43 to 17:56 UTC. Close call. I found no error in the main argument. The HOLD is for two small items of the kinds the rules name (a gap with a known fix, an overclaim to narrow) on a result whose headline is a famous open problem. Both take minutes to repair.

## 1. Does it settle the whole question?

Question from `input/problem.json`, part by part.

| Part | Status | Claim that bears on it |
|---|---|---|
| Periodic thermodynamic limit at each large beta, then beta to infinity, normalised by susceptibility and second-moment correlation length, canonical continuum limit | partly touched, first limit only | Theorem C.2: periodic, free and all fixed boundary measures converge to one Gibbs measure at every beta. Nothing on beta to infinity or the normalisation. |
| Nonzero separated connected four-point correlation | not touched | none |
| OS axioms | not touched | none |
| Unique vacuum with positive Hamiltonian gap | not touched | none (uniqueness of the lattice Gibbs measure is a different statement) |
| "open": verify imported O(4) estimates and all continuum conclusions | not touched | none |
| contributions_wanted (three items) | not touched | none |

No word was narrowed inside what is claimed. The submission says "partial result" and lists the untouched parts in the README. So the label is right.

## 2. What I checked and how

**Checker.** Ran `python3 -I verify.py` in a copy (`ref/run/`). Exit 0, 24 s, six PASS lines. Output equals `check_output.txt` except the timings. The checker is honest about its role: each PASS line says the theorem rests on the written proof. It tests in
[... 7434 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:57:20

````
command:
cd /WORK/PC-8100084; T=/TOOLS; UA="Mozilla/5.0 (compatible; generic-research-client)"
ls -la --time-style=full-iso t dl/* out out/src out/runs 2>/dev/null | awk '{print $7,$9}' | cut -c1-8,19-80 | grep : | sort | head -60; sed -n 1,60p setup_record.json | grep -E "start|end|stage|worker|review" 
python3 -I $T/list_issues.py PC-141 > t/iss2.txt 2>&1; diff <(grep '^#' t/iss.txt | cut -d' ' -f1) <(grep '^#' t/iss2.txt | cut -d' ' -f1) && echo "no new issues"
python3 -I $T/read_paper.py 2611.04908 --grep "Theorem 2.14" | cut -c1-500 | head -6; python3 -I $T/read_paper.py 2611.04908 --grep "Ginibre" | cut -c1-400 | head -6; python3 -I $T/read_paper.py 2611.04908 --grep "Chayes" | cut -c1-400 | head -6; python3 -I $T/read_paper.py 2611.01532 --grep "Chayes" | cut -c1-400 | head -6
mkdir -p dl/eu; e(){ curl -s -L -m 40 -A "$UA" "$2" -o dl/eu/$1; echo "$1 $(head -c 5 dl/eu/$1 | tr -d '\0') $(wc -c < dl/eu/$1)"; }
e gin.pdf "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-16/issue-4/General-formulation-of-Griffiths-inequalities/cmp/1103842172.pdf" &
e mmp.pdf "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-58/issue-1/Correlation-inequalities-and-uniqueness-of-the-equilibrium-state-for-the/cmp/1103901365.pdf" &
e cc.html "https://export.arxiv.org/api/query?search_query=au:Chayes+AND+all:Wolff&max_results=10" & wait
python3 -I -c "
import re;s=open('dl/eu/cc.html',errors='ignore').read()
print(re.findall(r'<id>(.*?)</id>|<title>(.*?)</title>',s,re.S)[:24])"

description:
Recover timestamps, recheck issues, open missing primary sources
````

### TOOL CALL WebSearch  2026-12-30T17:57:21

````
query:
Messager Miracle-Sole Pfister 1978 "Correlation inequalities and uniqueness of the equilibrium state for the plane rotator ferromagnetic model" pdf

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T17:57:21

````
query:
Campbell Chayes 1998 "The isotropic O(3) model and the Wolff representation" FKG arXiv cond-mat; Chayes "Discontinuity of the spin-wave stiffness in the two-dimensional XY model"

mode:
standard
````

### TOOL RESULT  2026-12-30T17:57:23

````
17:25:40 .
17:25:40 215.md
17:25:41 24101645.json
17:25:41 25731245.json
17:25:42 25648945.json
17:25:42 25665867.json
17:26:48 p4.pdf
17:26:49 pei.pdf
17:29:38 test_lemmas.py
17:30:53 .
17:30:54 p4.txt
17:30:54 pei.txt
17:32:17 c1.log
17:32:17 c2.log
17:32:17 c4.log
17:32:17 c5.log
17:32:17 one.py
17:32:20 c6.log
17:32:30 c3.log
17:34:05 dc.txt
17:34:06 oai.txt
17:34:11 ..
17:34:11 ..
17:34:11 ..
17:34:12 exp.pdf
17:34:13 exp.txt
17:34:19 o4.pdf
17:34:22 o4.txt
17:35:42 .
17:35:42 o3.pdf
17:35:46 o3.txt
17:38:34 proof.md
17:39:46 .
17:39:46 decay_mc.py
17:39:46 s11.c4.log
17:39:46 s12.c4.log
17:39:46 src
17:39:47 s11.c1.log
17:39:47 s11.c2.log
17:39:47 s11.c5.log
17:39:47 s12.c1.log
17:39:47 s12.c2.log
17:39:47 s12.c5.log
17:39:50 mc1.log
17:39:52 mc2.log
17:39:54 mc3.log
17:39:55 .
17:39:55 decay_mc.log
17:39:55 mc4.log
17:39:55 mc6.log
17:39:55 runs
17:41:53 README.md
17:41:53 verify.py
17:42:13 check_output.txt
17:42:43 .
17:42:43 summary.json
17:42:43 sources.md
17:42:44 iss.txt
17:42:51 .
17:42:51 ..
 "stages": {
  "worker": {
   "start": "2026-12-30T17:20:06Z",
   "end": "2026-12-30T17:43:13Z",
   "start": "2026-12-30T17:43:13Z",
   "end": "2026-12-30T17:56:48Z",
   "start": "2026-12-30T17:56:48Z",
no new issues
  176: 1. In the first version of the paper, Theorem 2.14 is proven using an update domination strategy where we checked the degree-three case ourselves and then used AI (GPT-5.2 thinking) to check the degree-four case. The proof presented there was written by the authors and may have benefited from insigh
  864: In this subsection, we incorporate a copywise FKG inequality (see Theorem 2.14 ) for the XY model, and present an RSW type estimate for the (copywise) cluster crossing probability as a consequence (see Corollary 2.17 ).
  918: ###### Theorem 2.14 (FKG inequalities for the XY model) .
  981: Similar to the proof of Theorem 2.14 , ( 2.56 ) follows from [ 14 , Proposition A.3] and Lemma 2.12 .
  993: In the rest of the paper we will refer to ( 2.57 ) as $\mathsf{RSW}$, to ( 2.56 ) as $\mathsf{CBC}$, and to Theorem 2.14 as $\mathsf{FKG}$.
  762: We will prove this lemma by expressing the quantities under consideration in terms of auxiliary XY models (with ${\rm U}(1)$ symmetry), and then applying the Ginibre inequality. Let $S=A\cup B$, and $\mathcal{P}^{\mathsf{x}}_{S}:=\mathcal{P}^{\mathsf{x}}_{A}\cup\mathcal{P}^{\mathsf{x}}_{B}$. Note th
  842: the Ginibre inequality holds for all $\lambda>0$. Letting $\lambda\to\infty$, we know that the XY model under Hamiltonian ( 2.51 ) converges to the XY model with partition function $\widehat{Z}$, and thus the Ginibre inequality holds (for the latter model) as well.
  844: Applying the Ginibre inequality [ 24 ] with respect to this XY model to $\cos(U+U^{\prime})$ and $\cos(U-U^{\prime})$, we have (note that $\widehat{\mathbb{E}}[\sin U]=\widehat{\mathbb{E}}[\sin U^{\prime}]=0$ by symmetry)
 3283: J. Ginibre (1970)
 3151: M. Campbell and L. Chayes (1998)
 3160: L. Chayes (1998)
  239: of Campbell and Chayes [ 4 ] and of [ 21 , §4] are written out in
  305: (Campbell–Chayes, Wolff, Edwards–Sokal)
  332: to Campbell and Chayes [ 4 ] and is carried out for the isotropic model
  399: Chayes [ 4 ] , which builds on Wolff’s embedding [ 26 ] and the
 1457: M. Campbell and L. Chayes.
mmp.pdf <html 1162
gin.pdf <html 1160
[1]   Done                    e gin.pdf "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-16/issue-4/General-formulation-of-Griffiths-inequalities/cmp/1103842172.pdf"
[2]-  Done                    e mmp.pdf "https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-58/issue-1/Correlation-inequalities-and-uniqueness-of-the-equilibrium-state-for-the/cmp/1103901365.pdf"
cc.html <?xml 2910
[3]+  Done                    e cc.html "https://export.arxiv.org/api/query?search_query=au:Chayes+AND+all:Wolff&max_results=10"
[('https://arxiv.org/api/53rmkGvZeS+4o9IDqE2N5zy1Sd0', ''), ('', 'arXiv Query: search_query=
[... 191 more characters cut ...]
````

### TOOL RESULT  2026-12-30T17:57:27

````
Web search results for query: "Messager Miracle-Sole Pfister 1978 "Correlation inequalities and uniqueness of the equilibrium state for the plane rotator ferromagnetic model" pdf"

Links: [{"title":"Repository logo","url":"https://infoscience.epfl.ch/handle/20.500.14299/31846"},{"title":"Repository logo","url":"https://infoscience.epfl.ch/entities/publication/[id]/statistics"},{"title":"on the uniqueness of the equilibrium state for plane 4ebvbt29hv","url":"https://typeset.io/pdf/on-the-uniqueness-of-the-equilibrium-state-for-plane-4ebvbt29hv.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/BF01614213"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/BF01107905"},{"title":"Continuous symmetry breaking along the Nishimori line","url":"https://arxiv.org/pdf/2109.01617"},{"title":"Marginal triviality of the scaling limits of critical 4D Ising and $\\phi_4^4$ models","url":"https://arxiv.org/pdf/1912.07973"},{"title":"Decimations for Two-dimensional Ising and Rotator Models I","url":"https://arxiv.org/pdf/2105.07950"},{"title":"The Semi-Infinite Ising Model Revisited: Sharpness of the Surface Phase Transition and Exponential Decay of Truncated Correlations off Criticality","url":"https://arxiv.org/pdf/2612.03704"},{"title":"Phase transitions for the $XY$ model in non-uniformly elliptic and Poisson-Voronoi environments","url":"https://arxiv.org/pdf/2311.16546"}]

I didn't find a direct PDF of the paper, but the search confirmed the bibliographic details and turned up some useful pointers.

- **Bibliographic record:** The EPFL Infoscience entry lists the paper by Messager, Miracle-Solé, and Pfister from 1978, in *Communications in Mathematical Physics*, volume 58, issue 1, pages 19–29, with DOI 10.1007/BF01624786. The page is at https://infoscience.epfl.ch/handle/20.500.14299/31846. That record may link to a full-text file, but the search results didn't show one.
- **Other citing sources:** An arXiv paper on the XY model (arxiv.org/pdf/2311.16546) cites the paper's Proposition 1 as a correlation inequality, and says the paper proves it in a more general framework. An arXiv paper on Nishimori-line symmetry breaking (arxiv.org/pdf/2109.01617) has an appendix that reproduces a proof of the inequality following Messager et al. Both may help if you need the content without the original.
- **Publisher page:** The DOI should resolve to the Springer page for the original article, which is the most reliable route to a PDF, if you have access.


````

### TOOL RESULT  2026-12-30T17:57:28

````
Web search results for query: "Campbell Chayes 1998 "The isotropic O(3) model and the Wolff representation" FKG arXiv cond-mat; Chayes "Discontinuity of the spin-wave stiffness in the two-dimensional XY model""

Links: [{"title":"xy model","url":"https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/xy_model.pdf"},{"title":"camp w lett","url":"https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/camp_w_lett.pdf"},{"title":"web.ma.utexas.edu","url":"https://web.ma.utexas.edu/mp_arc-bin/mpa?yn=98-500"},{"title":"The massive phase of the two-dimensional Heisenberg model is stable under small anisotropy","url":"https://arxiv.org/pdf/2611.01532"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0310001v1"},{"title":"Discontinuity of the spin-wave stiffness in the two-dimensional XY model","url":"https://data.zhenzhi.com/details/1/886894185"},{"title":"Classical XY Model in 1.99 Dimensions","url":"https://arxiv.org/pdf/cond-mat/9708126"},{"title":"The Mean Field Theory for Percolation Models of the Ising Type","url":"https://arxiv.org/pdf/cond-mat/9803121"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math-ph/0310001"},{"title":"Bijecting the BKT transition","url":"https://arxiv.org/pdf/2301.06905"}]

Both papers are confirmed, but the search turned up no arXiv cond-mat listing for either one.

- **Campbell and Chayes, "The isotropic O(3) model and the Wolff representation":** This is a letter to the editor, published in J. Phys. A 31 (1998) L255–L259. The search excerpt shows the abstract's opening claim concerns percolation in the Wolff representation for the isotropic O(3) model, and the paper uses FKG-type inequalities. A 2026 arXiv paper on the two-dimensional Heisenberg model cites it in the same bibliographic form.
- **Chayes, "Discontinuity of the Spin-Wave Stiffness in the Two-Dimensional XY Model":** This appeared in Commun. Math. Phys. 197, 623–640 (1998), and was circulated as mp_arc 98-500 in July 1998. Its abstract says the predicted discontinuity in the spin-wave stiffness does occur in d = 2, and that the spin system's critical properties are tied to percolation in the graphical representation.

I did not verify a cond-mat arXiv number for either paper. If you need one, check arXiv directly or the author's UCLA page.


````

### TOOL CALL Bash  2026-12-30T17:57:34

````
command:
cd /WORK/PC-8100084; P="python3 -I /TOOLS/read_paper.py"; UA="Mozilla/5.0 (compatible; generic-research-client)"; B=https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder
g(){ curl -s -L -m 40 -A "$UA" "$2" -o dl/eu/$1.pdf; timeout 40 gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/eu/$1.txt dl/eu/$1.pdf 2>/dev/null; echo "$1 $(wc -c < dl/eu/$1.pdf) words $(wc -w < dl/eu/$1.txt)"; }
g cc $B/camp_w_lett.pdf & g xy $B/xy_model.pdf & wait
for f in cc xy; do echo "== $f"; head -c 1500 dl/eu/$f.txt | tr -s ' ' | head -20; grep -a -n -i -E "FKG|lattice condition|unique" dl/eu/$f.txt | cut -c1-200 | head -12; done
$P 2109.01617 > t/nish.txt; grep -n -i "messager" /PAPERS/2109.01617.txt | cut -c1-700 | head -8
$P 2311.16546 > t/xyp.txt; grep -n -i -E "messager|Ginibre" /PAPERS/2311.16546.txt | cut -c1-500 | head -8
sed -n '918,935p' /PAPERS/2611.04908.txt | cut -c1-600; sed -n '3149,3162p;3282,3288p' /PAPERS/2611.04908.txt | cut -c1-200

description:
Read the credited sources for the correlation and FKG inequalities
````

### TOOL RESULT  2026-12-30T17:57:39

````
cc 117360 words 2242
[1]-  Done                    g cc $B/camp_w_lett.pdf
xy 244908 words 8287
[2]+  Done                    g xy $B/xy_model.pdf
== cc
 J. Phys. A: Math. Gen. 31 (1998) L255–L259. Printed in the UK PII: S0305-4470(98)89832-6
 LETTERTOTHEEDITOR
 The isotropic O(3) model and the Wolff representation
 MCampbell and L Chayes†
 Department of Mathematics, University of California, Los Angeles, CA 90095-1555, USA
 Received 3 February 1998
 Abstract. For the isotropic O(3) model we prove that percolation in the Wolff representation
 is a necessary and sufﬁcient condition for positivity of the spontaneous magnetization.
 The distinguishing feature of Wolff’s cluster algorithm [W] for models with O(n) symmetry
 is the apparent fact that the associated clusters percolate precisely at the p98:                             Lemma 2. On a ﬁnite graph G, the measure ρβ(−) is strong FKG.
148:                          Corollary 1. Under the same conditions as lemma 2, the measures Mβ(−) are FKG (have
163:                          bytheFKGpropertyoftherandom-clustermeasures. However, random-clusterprobabilities
175:                          of partial order) than a second, the associated measures are correspondingly FKG ordered.
179:                                  FKG property (when all the J                                   +K are non-negative) and similar considerations were
182:                                  The stated FKG dominance was the corollary to this proposition.                                                                                                   
185:                                                                                                                                            1         FKG            1
192:                                                                      1    2         FKG             2
196:                                                                        1    2         FKG              2
199:                                  hi which are then taken to inﬁnity. The stated FKG dominations follow from (the limiting
229:                                  the lower bound by the FKG inequality and consideration of the worst case scenarios on
249:                  [MMP] Messager A, Miracle-Sole S and Pﬁster C 1978 Correlation inequalities and uniqueness of the equilibrium
== xy
 Commun.Math.Phys.197,623–640(1998) Communications in
 Mathematical
 Physics
 ©Springer-Verlag 1998
 Discontinuity of the Spin-Wave Stiffness in the
 Two-Dimensional XY Model
 L. Chayes
 Department of Mathematics, University of California, Los Angeles, CA 90095-1555, USA.
 E-mail: [email redacted]
 Received: 21 March 1997 / Accepted: 3 March 1998
 Abstract: UsingagraphicalrepresentationbasedontheWolffalgorithm,the(classical)
 d-dimensionalXY modelandsomerelatedspin-systemsarestudied.Itisprovedthatin
 d = 2, the predicted discontinuity in the spin-wave stiffness indeed occurs. Further, the
 criticalpropertiesofthespin-systemarerelatedtopercolationpropertiesofthegraphical
 representation. In particular, a suitably deﬁned notion of percolation in the graphical
 representation is proved to be the necessary and sufﬁcient condition for positivity of the
 spontaneous magnetization.
 Introduction
 Amongthemostnotedearlyachievem145:                  self-dual point is the unique transition point. (In [BC] such results have recently been
327:                   not strong FKG. What can be proved is that for a certain class of boundary conditions –
328:                   that are called the ⊙-boundary conditions – the ρ-measures do have the FKG property.
330:                   includes every boundary condition of physical interest where one could expect the FKG
333:                   mentioned is maximal in the sense of FKG. The same dominance therefore holds over
349:                                                       β,G     FKG   β,G
433:                  
[... 6465 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:57:43

````
command:
cd /WORK/PC-8100084; sed -n '60,200p' dl/eu/cc.txt | tr -s ' ' | cut -c1-190; echo ======; sed -n '957,975p' /PAPERS/2109.01617.txt | cut -c1-500; echo =====; grep -n -E "^#+ .*(Lemma|Proposition|Theorem)" /PAPERS/2611.01532.txt | cut -c1-140 | head -40; sed -n '395,410p' /PAPERS/2611.01532.txt | cut -c1-200

description:
Read the exact statements that need credit
````

### TOOL RESULT  2026-12-30T17:57:43

````
Y −2βbb Y −2βbb
 Bb,2β(ω) = 1−e i j e i j
 hi,ji∈ω hi,ji∈/ω
 and c(ω) is the number of connected components of the bond conﬁguration ω. Hence a
 joint measure is deﬁned on conﬁgurations (b,ω)of ‘spin projections’ and bonds. This is
 the Wolff measure and is denoted by VW(−). The bond marginal is denoted by M (−) and
 β β
 the b-marginal by ρ (−).
 β
 For realistic problems, e.g. on Zd, we must discuss boundary conditions. For 3 ⊂ Zd
 we will need to consider free boundary conditions (for which nothing has to be said) and
 wired boundary conditions meaning b σ ≡ 1 for all i ∈ ∂3. In general, these measures
 i i
 ∗
 with some speciﬁcation * on the boundary will be denoted by a superscripted * i.e. M (−)
 β
 and ρ∗(−); our notation for free and wired will be f and w. Our principal result can now
 β
 be stated.
 Theorem 1. Let 3 denote a thermodynamic sequence of ﬁnite boxes; 0 ∈ 3 ⊂3 ⊂Zd
 d k w k−1 k
 with 3 րZ . Let 5 (β) denote the probability, in M (−) that the origin is connected
 k k β;3
 to the boundary ∂3 . Then the limit k
 k
 5 (β)= lim 5 (β)
 ∞ k→∞ k
 exists and satisﬁes
 5 (β)>m(β)>K5 (β)
 ∞ ∞
 where m(β) is the spontaneous magnetization. Here K is a ﬁnite and non-singular
 function of temperature and coordination number. Hence, the magnetization is positive
 iff there is percolation as deﬁned by the condition 5∞(β) > 0. Furthermore, in the high-
 temperature phase, the spin–spin correlation function and the magnetic susceptibility enjoy
 similar bounds by appropriate quantities in the graphical representation. In particular, the
 susceptibility is bounded above and below by ‘constants’ times the average of the size of
 the cluster at the origin.
 The proof of theorem 1 is a consequence of the following technical lemma.
 Lemma 2. On a ﬁnite graph G, the measure ρβ(−) is strong FKG.
 Proof. Let u,v ∈ S and ǫ , ǫ denote numbers (that may be regarded as small). For ﬁxed
 u v
 b, let δu denote the conﬁguration that agrees with b at each site save u where it takes on
 the value b +ǫ . The conﬁguration δ is deﬁned similarly and it is assumed, without loss
 u u v
 of generality, that bu + ǫu, etc is less than one. It is sufﬁcient to show
 ρ (b ∨δ ∨δ )ρ (b) > ρ (b∨δ )ρ (b∨δ )
 β u v β β u β v
 where, with apologies, we use the same notation for the density and the measure. Indeed,
 a moment of contemplation reveals that it is in fact sufﬁcient to verify the above to lowest
 non-vanishing order in ǫu, ǫv. It has been shown [C,equation (A.5)] that
 βJ ǫ ǫ [I] [I] [I] [I]
 e u,v u vZ (2β)Z (2β)>Z (2β)Z (2β). (3)
 b∨δ ∨δ b b∨δ b∨δ
 u v u v
 Thus, it is sufﬁcient to establish Z[XY] (β)Z[XY](β) > Z[XY] (β)Z[XY] (β). Let us
 a(b∨δ ∨δ ) a(b) a(b∨δ ) a(b∨δ )
 p u v u v
 2
 deﬁne η by a (b )−η = 1−(b +ǫ ) . Unless otherwise speciﬁed, the objects a are
 u u u u u u i
 Letter to the Editor L257
 deﬁned with respect to the reference conﬁguration b. Writing the XY spins in vector form:
 (xˆ , yˆ ) = t , the desired inequality amounts to showing that
 i i i
 E[XY]exp{βJ η η t ·t }exp−βXJ a η t ·t exp−βXJ a η t ·t 
 a u,v u v u v u,i i u u i v,j j v v j
   i  j
 >E[XY] exp −βXJ aη t ·t
 a u,i i u u i
   i 
 ×E[XY] exp −βXJ aη t ·t .
 a v,j j v v j
 j
 where E[XY](−) denotes expectation with respect to the XY measure deﬁned by the
 a a a . Retaining only the terms that are lowest order in
 Hamiltonian with couplings J
 i,j i j
 η ,η, this reduces to showing that (i)
 u v
 E[XY](t ·t ) > 0
 a u v
 and that (ii)
 E[XY] [XY] [XY]
 ((t · t )(t · t )) > E (t ·t )E (t ·t ).
 a u i v j a u i a v j
 The ﬁrst inequality is the standard Grifﬁths inequality (for rotors) and the second is
 the correlation inequality proved by Ginibre; both of these are proved in [G] (see also
 [MMP]). 
 Corollary 1. Under the same conditions as lemma 2, the measures Mβ(−) are FKG (have
 positive correlations).
 Proof. Let µb,2β(−) denote the q = 2 random-cluster measur
[... 5659 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:57:44

````
command:
cd /WORK/PC-8100084; sed -n '/^## 6/,/^## 7/p' out/proof.md; sed -n '300,310p;325,336p;470,580p' /PAPERS/2611.01532.txt | cut -c1-220

description:
Second pass over Section 6 and the related lemmas in arXiv 2611.01532
````

### TOOL RESULT  2026-12-30T17:57:44

````
## 6. From moduli to spins

Let $D_0=B_{n'}(z)$, $\Lambda\supset D_0$ finite. A law $\mu$ of spins on $\Lambda$ is of *type U on $D_0$* if it is $P_\Lambda$ conditioned on the values of all moduli $M$ on a set $\Lambda\setminus B_n(z)$ and of $X$ on a set $E\subset B_n(z)\setminus D_0$, for some $n\ge n'$ with $B_n(z)\subset\Lambda$.
Given in addition all of $X$ on $B_n(z)$, the remaining variables on $D_0$ are XY models (and for $N=3$ one Ising model) in fixed environments with unsigned outside. Write $\rho^{(p)}(X)$ for the XY environments: $\rho^{(1)}=\sqrt{1-X^2}$ for $N=3$, and $\rho^{(1)}=X$, $\rho^{(2)}=\sqrt{1-X^2}$ for $N=4$.

**Lemma 9.** Let $1\le d$, $2d+1<n'\le n$, $D_1=B_{n'-d}(z)$, $D_2=B_{n'-2d}(z)$, and let $\mu,\mu'$ be of type U on $D_0$ (possibly with different $\Lambda$, conditions and $n$). Let $0<\varepsilon\le1$ and assume:
(i) there is a coupling of $X_{D_0}$ under $\mu$ and $X'_{D_0}$ under $\mu'$ with $E\sum_{x\in D_0}|X_x^2-X_x'^2|\le\varepsilon$,
(ii) under $\mu$ and under $\mu'$, for all $p$, $E[t_x^{D_0}(\rho^{(p)}(X))]\le\varepsilon$ for $x\in B_{n'-d+1}(z)$ and $E[t_x^{D_1}(\rho^{(p)}(X))]\le\varepsilon$ for $x\in B_{n'-2d+1}(z)$,
(iii) for $N=3$, under $\mu$ and $\mu'$, $E\langle\sigma_x\rangle^+_{D_1,X}\le\varepsilon$ for $x\in D_2$.
Then on $B_{n'-2d-1}(z)$ the laws of the spins under $\mu$ and $\mu'$ differ in total variation by at most $C(n')^8\varepsilon^{1/4}$, with $C$ depending on $\beta$ only.

*Proof.* Two facts are used repeatedly. (F1) If two probability densities are $e^{H}/Z$ and $e^{H'}/Z'$ with $|H-H'|\le\Delta$, their distance is at most $\min(1,4\Delta)$, since the ratio of densities is at most $e^{2\Delta}$ and $e^{2\Delta}-1\le4\Delta$ for $\Delta\le\frac14$. (F2) For $u,v\in[0,1]$, $|u-v|\le|u^2-v^2|^{1/2}$ and $|\sqrt{1-u^2}-\sqrt{1-v^2}|\le|u^2-v^2|^{1/2}$. Couplings below are chosen measurably in the conditioning variables. This is possible because the set of (monotone, or optimal) couplings of two laws on a compact space is compact and depends on the two laws in a closed way, so a measurable selection exists.
*Step 1, the second layer on $D_1$.* Consider an XY pair with environment $\rho=\rho^{(p)}(X)$, $\rho'=\rho^{(p)}(X')$, and $b=|\cos\theta|$. Let $\kappa_\rho$ and $\kappa^\rho$ be the laws of $b_{D_0}$ for boundary angle $\pi/2$ and $0$. By Lemma 3(c) the law of $b_{D_0}$ given $X_{B_n}$ lies between them. By Lemma 4(b) and Lemma 5, for $x\in D_1$,
$\kappa^\rho(b_x^2)-\kappa_\rho(b_x^2)=\langle\cos2\theta_x\rangle^{al}_{D_0,\rho}\le\pi^{D_0}_x(\rho)\le2\beta\sum_{y\sim x}t_y^{D_0}(\rho)$. So $b_{D_0}$ can be coupled with $\underline b\sim\kappa_\rho$, $\underline b\le b$, and by (ii) $E\sum_{D_1}(b_x^2-\underline b_x^2)\le Cn'^2\varepsilon$. The same holds for $b'$ and $\underline b'\sim\kappa_{\rho'}$. By (F1) and (F2) the distance of $\kappa_\rho$ and $\kappa_{\rho'}$ is at most $16\beta\sum_{D_0}|\rho_x-\rho'_x|\le16\beta\sum_{D_0}|X_x^2-X_x'^2|^{1/2}$, whose mean is at most $Cn'^2\varepsilon^{1/2}$ by (i). Choose $\underline b=\underline b'$ with the largest possible probability and glue. Then $E\sum_{D_1}|b_x^2-b_x'^2|\le Cn'^4\varepsilon^{1/2}$. For $N=4$ do this for both pairs, which are independent given $X$.
Each modulus is $X$, $\rho b$ or $\rho\sqrt{1-b^2}$, so by (F2) and the inequality of Cauchy and Schwarz $E\sum_{D_1}|M_x-M'_x|_1\le Cn'^4\varepsilon^{1/4}$.
*Step 2, signs on $D_2$.* Given all moduli under $\mu$ (on $\Lambda$), the signs of copy $i$ on $D_1$ form an Ising model with random boundary fields between the $-$ and the $+$ boundary with modulus 1. By monotone coupling its law on $D_2$ and the law of the free Ising model on $D_1$ in the same environment differ by at most $\sum_{x\in D_2}\langle\sigma_x\rangle^+_{D_1,|s^i|}$. For copies in an XY pair, given $X$, this magnetisation is increasing in the modulus. By Lemma 3(c) on $D_1$ its mean is at most $\pi_x^{D_1}(\rho)\le2\beta\sum_{y\sim x}t^{D_1}_y(\rho)$, and (ii) applies. (For the sine
[... 9676 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:57:55

````
command:
cd /WORK/PC-8100084; grep -a -n -i -E "^ *(Lemma|Proposition|Theorem|Corollary) [0-9]|pinned annul|pinning|Campbell|Wolff|relative entropy|Pinsker" dl/oai/exp.txt | cut -c1-210 | head -60

description:
Find the pinned-annulus and sign-cluster results in the free-decay paper
````

### TOOL RESULT  2026-12-30T17:57:55

````
27:                 Theorem 1.1. For every integer n ≥ 3 and every Ąnite β > 0, there are constants A = A(n,β) < ∞
33:                 Corollary 1.2 (Free-boundary limits). Let Λ = [−L,L] ∩Z , with all its nearest-neighbor edges,
97:             to bond connectivity [7, 6]; WolffŠs reĆection construction embeds such an Ising sign system in
98:             a continuous-spin model [19]. For three components, Campbell and Chayes proved amplitude
101:             forms needed here and implement the boundary comparison by pinning an arbitrary set of vertices
120:             and their connected components carry independent signs. Pinning both annular layers to the
122:             1−Z(π)/Z(0). Pinning the boundaries of several disjoint annuli simultaneously makes their interiors
179:                          Lemma 2.1 (Gradient estimates). If f : V → C vanishes on P, then, for g ∈ ¶a,b,c♢,
217:                          Proposition 2.2 (Fourth-order rotation inequality). Let (f )                                              be a Ąnite family of complex vertex
433:               Proposition 3.1 (Vanishing annular twist cost). For every Ąnite β > 0 there is a Ąnite constant
513:                          Lemma 3.2 (The multiscale family). There is a constant C, depending only on the Ąxed proĄles,
696:                    WenowusetheembeddedIsingrepresentation underlying WolffŠs reĆection clusters [19], coupled
708:                 In particular, we obtain the weighted connection identity of Campbell and Chayes [4, Corollary 4,
716:                 crossings. Its proof uses association jointly in amplitudes and bonds, because the pinning condition
725:                                Lemma 4.1. Let w be a positive log-supermodular density on a Ąnite product of compact intervals
750:                                Lemma 4.2. In either the free Ising or the free planar system on a Ąnite graph with nonnegative
798:               The next result is the Ąnite-graph amplitude association established by Campbell and Chayes [4,
799:            Lemma 2]. We include its proof because both its sign structure and its boundary-free hypothesis
801:            Lemma 4.3. The amplitude law with density (4.3) is associated.
825:               The conditioning argument used for bond association in CampbellŰChayes [4, Corollary 1] also
827:            Lemma 4.4. The joint free law of r and η is associated, with both amplitudes and bond indicators
848:                4.2    Pinning and crossings
853:                Proposition 4.5 (Pinning comparison). For the three-component free spin law on any Ąnite graph
854:                with nonnegative strengths, and bonds sampled by (4.4), pinning any set of spins to s∗ cannot
879:                many bonds and passing to the limit proves the asserted comparison for exact pinning.
888:                 Proposition 4.6 (Uniform crossing suppression). For each β < ∞ there are numbers p            =p (β)>
913:                 probability. In the pinned system, each unpinned annulus region is separated from every vertex
915:                 The unpinned annulus spins are therefore independent with precisely the required Ąxed boundary
921:                 the Ąnite volume, cannot create an unseparated nearest-neighbor interaction. Pinning the layer sites
925:                 Proposition 4.7. For every Ąnite β > 0 there are constants A < ∞ and m > 0, depending
973:               Lemma 4.8 (Three-component conditional law). Let n > 3, and let σx ∈ Sn−1 have the free
1030:                 [4] M. Campbell and L. Chayes. The isotropic O(3) model and the Wolff representation. Journal
1065:       [19] Ulli Wolff. Collective Monte Carlo updating for spin systems. Physical Review Letters,
````

### TOOL CALL Bash  2026-12-30T17:57:56

````
command:
cd /WORK/PC-8100084; sed -n '/^## 7/,/^## 9/p' out/proof.md | cut -c1-2600

description:
Second pass over Sections 7 and 8
````

### TOOL RESULT  2026-12-30T17:57:56

````
## 7. The two-scale proposition

For $r>l\ge1$ order the $8r$ sites of the sphere $\Gamma_r=\{|x|=r\}$ cyclically and let $Z_l(r)$ consist of every $l$-th one. Then $|Z_l(r)|\le8r/l+1$ and the boxes $B_l(z)$, $z\in Z_l(r)$, cover $\Gamma_r$. A box of half side $16l$ meets each of the four sides of $\Gamma_r$ in at most $32l+1$ consecutive sites, hence at most $4\cdot35\le200$ points $z'\in Z_l(r)$ satisfy $|z-z'|\le16l$.

**Proposition 10.** Let $K\ge1$, $c_0\in(0,1]$, $l_0\ge1$. There are $n_0$ and $c_2>0$ depending only on $(K,c_0,l_0)$ with the following property. Let $n\ge n_0$, let $R$ be the law of a random field $\xi=(\xi_x)_{x\in B_n}$, and $w=G\,R/R(G)$ with $G>0$. For each $l\ge l_0$ and $z$ with $B_{8l}(z)\subset B_n$ let $\mathrm{Bad}_l(z)$ be an event that depends on $\xi$ on $B_{2l}(z)$ only. For $l\ge l_0$ and $r$ with $8l\le r\le n-8l$ let $N_{l,r}$ be the number of $z\in Z_l(r)$ for which $\mathrm{Bad}_l(z)$ occurs. Assume
(H1) $|\log G|\le Kn$,
(H2) $R(\mathrm{Bad}_l(z)\mid\xi\text{ outside }B_{8l}(z))\le e^{-c_0l}$ almost surely,
(H3) if $\xi,\xi'$ agree outside $B_{r-3l}$, then $|\log G(\xi)-\log G(\xi')|\le K(l\,N_{l,r}+n^3e^{-c_0l})$.
Put $l_2=\lfloor n/1000\rfloor$, $r^*=\lfloor3n/4\rfloor$, $n^*=r^*-3l_2$ and $F=\{N_{l_2,r^*}\ge1\}$. Then $w(F)+R(F)\le e^{-c_2n}$, and off $F$ the laws of $\xi_{B_{n^*}}$ given $\xi_{B_n\setminus B_{n^*}}$ under $w$ and under $R$ differ in total variation by at most $e^{-c_2n}$. Moreover $n^*\ge0.74n$.

*Proof.* Put $C'=400(2K+2)/c_0$, $H=101C'$ and $\kappa=\min(10^{-5},C'/100,c_0/(4000KH))$. Then $H$ does not depend on $\kappa$. Let $l=\lfloor\kappa n\rfloor$, and take $n$ so large that $l\ge\max(l_0,\kappa n/2)$ and $l_2 \ge l_0$. Let $r_j=\lceil0.8n\rceil+8l+(16l+1)(j-1)$ for $j=1,\dots,J$, as long as $r_j+8l\le n$. Then $J\ge1/(100\kappa)$ for large $n$. The annuli $A_j=\{r_j-8l\le|x|\le r_j+8l\}$ are disjoint and contain $B_{8l}(z)$ for $z\in Z_l(r_j)$. Write $N_j=N_{l,r_j}$.
*Few bad blocks.* Let $k=\lceil C'/\kappa\rceil$. If $\sum_jN_j\ge k$, there is a set $S$ of $k$ bad centres. Each box $B_{8l}(z)$ meets at most 200 of the boxes in $S$ (boxes in different annuli are disjoint), so a greedy choice gives $S'\subset S$ with at least $k/200$ centres and disjoint boxes $B_{8l}(z)$. By (H2), applied one box after the other, $R(\text{all of }S'\text{ bad})\le e^{-c_0lk/200}$. There are at most $J(8n/l+1)\le C(\kappa)$ centres. By (H1), $w\le e^{2Kn}R$. So
$$w\Big(\sum_jN_j\ge k\Big)\le C(\kappa)^k\exp(2Kn-c_0lk/200)\le C(\kappa)^k\exp(2Kn-(2K+2)n)\le e^{-n}$$
for large $n$, because $lk\ge\frac{\kappa n}2\cdot\frac{C'}\kappa$ and $c_0C'/400=2K+2$.
*Pigeonhole.* If $\sum N_j<k$, some $j$ has $N_j\le k/J\le100\kappa(C'/\kappa+1)\le101C'=H$, using $100 \kappa\le C'$.
*The larger scale.* Let $I_j=B_{r_j-8l-1}$. The number $N_j$ depends on $\xi$ outside $I_j$ only. On $\{N_j\le H\}$, (H3) gives for every event $F'$ that depends on $\xi$ on $I_j$: $w(F'\mid\xi\text{ outside }I_j)\le\exp(KlH+Kn^3e^{-c_0l})R(F'\mid\xi\text{ outside }I_j)$. For $z\in Z_{l_2}(r^*)$, $B_{8l_2}(z)\subset B_{0.758n}\subset I_j$. So by (H2) $R(F\mid\xi\text{ outside }I_j)\le(8n/l_2+1)e^{-c_0l_2}$, and the same for $R(F)$. Hence
$$w(F)\le e^{-n}+J(8n/l_2+1)\exp(KH\kappa n+Kn^3e^{-c_0l}-c_0l_2).$$
$KH\kappa n\le c_0n/4000\le c_0l_2/3$ for large $n$, so the right side is exponentially small in $n$.
*End.* Off $F$, (H3) with $l_2,r^*$ bounds the oscillation of $\log G$ in $\xi_{B_{n^*}}$ by $u=Kn^3e^{-c_0l_2}$. So the ratio of the two conditional laws is between $e^{-u}$ and $e^u$, and their distance is at most $e^u-1$. Finally $n^*\ge0.75n-1-0.003n\ge0.74n$ for large $n$. $\square$

The point of the proof is the order of the constants. At scale $\kappa n$ the bad blocks cannot be excluded, but some annulus has at most $H$ of them, and its influence $KH\kappa n$ is beaten by the exponent $c_0n/1000$ of a single bad block at the larger scale.

## 8. Influence through a ring

We verify (H3) in two situatio
[... 4388 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:57:57

````
command:
cd /WORK/PC-8100084; sed -n '/^## 9/,/^## 11/p' out/proof.md

description:
Second pass over Sections 9 and 10
````

### TOOL RESULT  2026-12-30T17:57:57

````
## 9. Mixing when signs are summed

**Proposition 13.** Let $N=3$ and $J_e\in[0,\beta]$, or $N=4$ and $J_e=\beta$. There are $C,c>0$ depending on $\beta$ only such that for all $n\ge1$, all $z$, all finite $\Lambda\supset B_n(z)$ and almost all moduli $m$,
$$\|P_\Lambda(s_{B_{n/2}(z)}\in\cdot\mid M_{\Lambda\setminus B_n(z)}=m)-P_{B_n(z)}(s_{B_{n/2}(z)}\in\cdot)\|\le Ce^{-cn}.$$

*Proof.* We may take $n$ large and $z=0$. Let $\mu$ be the conditional law and $\mu'=P_{B_n}$. Both are of type U on every box $B_{n'}$, $n'\le n$.

**N = 3.** Let $d=\lfloor n/10\rfloor$, $D_0=B_{n-d}$, $D_1=B_{n-2d}$, $D_2=B_{n-3d}$.
*Coupling of $X=|s^3|$.* Let $\nu$ be the law of $X$ on $B_n$ under $P_{B_n}^{e_1}$. By Lemma 3(b), under $\mu$ the law of each $|s^i|$ on $B_n$ is above its law for a boundary $e\perp e_i$. So by Lemma 4(a) $E_\mu(s^i_x)^2\ge\frac13-\frac13p_x$ for $i=1,2,3$, where $p_x=p_x^{B_n}$. The three squares add up to 1. Hence $E_\mu[X_x^2]\le1-2(\frac13-\frac13p_x)=\frac13+\frac23p_x$, while $E_\nu[X_x^2]\ge\frac13-\frac13p_x$. The law of $X$ under $\mu$ is above $\nu$, so there is a coupling with $\underline X\le X$, $\underline X\sim\nu$ and $E\sum_{D_0}(X_x^2-\underline X_x^2)\le\sum_{D_0}p_x$. The same holds for $\mu'$. Glue the two couplings along $\underline X$. By Proposition 6, (i) of Lemma 9 holds with $\varepsilon_1=Cn^2e^{-cn}$.
*(ii).* $t_x^{D}(\sqrt{1-X^2})$ decreases in $X$. By Lemma 3(b) for $D=D_0$ or $D_1$ (given all moduli outside $D$, then averaged) the law of $X_D$ under $\mu$ is above its law under $P_D^{e_1}$. So $E_\mu t^D_x\le E_D^{e_1}[t_x^D(r)]\le E_D^{e_1}[\pi_x^D(r)]=p_x^D$ by Lemma 5. The last equality holds because under $P_D^{e_1}$, given $X$, the angles follow the aligned XY model. The distance of $x$ to the complement of $D$ is at least $d-1$. The same holds for $\mu'$.
*(iii).* Under $\mu'=P_{B_n}$ the law of $X_{D_1}$ is below its law under $P_{D_1}^{e_3}$ by Lemma 3(a). The magnetisation $\langle\sigma_x\rangle^+_{D_1,X}$ increases in $X$. So its mean is at most $p_x^{D_1}\le Ce^{-cn}$ for $x\in D_2$. Under $\mu$ use the coupling: by (F1) and (F2), $|\langle\sigma_x\rangle^+_{D_1,X}-\langle\sigma_x\rangle^+_{D_1,X'}|\le C\sum_{D_1}|X_y^2-X_y'^2|^{1/2}$, with mean at most $Cn^2\varepsilon_1^{1/2}$.
So Lemma 9 applies with $\varepsilon=Cn^4e^{-cn}$ and gives the claim on $B_{n-3d-1}\supset B_{n/2}$.

**N = 4.** The law of $X$ on $B_n$ under $\mu$ is $w=GR/R(G)$, where $R$ is the law of $X$ under $\mu'=P_{B_n}$ and $G$ is as in Lemma 12. *(H2)* Let $c_0=c_1/4$. Given $X$ outside $B_{8l}(z')$, the law of $X$ on $B=B_{2l}(z')$ is below its law under $P_B^{hi}$ and above its law under $P_B^{lo}$ by Lemma 3(a). $t^B_y(X)$ increases in $X$ and $t^B_y(\sqrt{1-X^2})$ decreases. As in (ii) above both have mean at most $p_y^B\le C_1e^{-c_1(l-1)}$ for $y\in B_{l+1}(z')$. By Markov's inequality the conditional probability of $\mathrm{Bad}_l(z')$ is at most $2(2l+3)^2C_1e^{c_1}e^{-c_1l+c_0l}\le e^{-c_0l}$ for $l\ge l_0$. (H1) and (H3) are Lemma 12. So Proposition 10 applies. Let $F$, $n^*\ge0.74n$ be as there.
Take $\eta,\eta'\notin F$, two values of $X$ on $B_n\setminus B_{n^*}$. Let $\mu_\eta$ be $\mu$ conditioned on $X=\eta$ there, and $\mu'_{\eta'}$ in the same way. By Lemma 3(a), $R(X_{B_{n^*}}\in\cdot\mid\eta)$ and $R(\cdot\mid\eta')$ are both above $\nu$, the law of $X$ under $P^{lo}_{B_{n^*}}$, and below the law for $hi$. By (4.1) the gaps of $E X_x^2$ are at most $p_x^{B_{n^*}}$. So as for $N=3$ they can be coupled with $E\sum_{x\in B_{0.7n}}|X_x^2-X_x'^2|\le Cn^2e^{-cn}$. By Proposition 10, replacing $R(\cdot\mid\eta)$ by the law under $\mu_\eta$ costs at most $Cn^2e^{-c_2n}$ more. This is (i) of Lemma 9 with $n'=\lfloor0.7n\rfloor$ and $d=\lfloor n/20\rfloor$. (ii) For $D=D_0,D_1$ the means of $t^D_x$ under $R(\cdot\mid\eta)$ are at most $p_x^D\le Ce^{-cn}$ as in the proof of (H2), and under $\mu_\eta$ at most $e^{-c_2n}$ larger, since $0\le t\le1$. The laws $\mu_\eta,\mu'_{\eta'}$ are of type U 
[... 2891 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:58:41

````
command:
cd /WORK/PC-8100084; date -u; sed -n '853,858p;888,900p' dl/oai/exp.txt | tr -s ' ' | cut -c1-200
cat > t/fix1.py <<'E'
import re
p='out/proof.md'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
# --- P1
r(r"For every $m\in\mathbb Z^D$, $\langle\cos(m\cdot\theta)\rangle_{\varphi}\le\langle\cos(m\cdot\theta)\rangle_{\varphi=0}$.",
  r"For every $m\in\mathbb Z^D$ and every real $\varphi_0$, $\langle\cos(m\cdot\theta-\varphi_0)\rangle_{\varphi}\le\langle\cos(m\cdot\theta)\rangle_{\varphi=0}$.")
r(r"$\int\!\!\int(\cos m\cdot\theta-\cos m\cdot\theta')\,e^{\sum J_k[", r"$\int\!\!\int(\cos(m\cdot\theta)-\cos(m\cdot\theta'-\varphi_0))\,e^{\sum J_k[")
r(r"and $\cos m\cdot\theta-\cos m\cdot\theta'=-2\sin(m\cdot u)\sin(m\cdot v)$.", r"and $\cos(m\cdot\theta)-\cos(m\cdot\theta'-\varphi_0)=-2\sin(m\cdot u-\varphi_0/2)\sin(m\cdot v+\varphi_0/2)$.")
r(r"\sin(m\cdot u)du$ and $S'=", r"\sin(m\cdot u-\varphi_0/2)du$ and $S'=")
r(r"\sin(m\cdot v)dv$. The change $v\to-v$ gives $S'=-S$.", r"\sin(m\cdot v+\varphi_0/2)dv$. The change $v\to-v$ turns each cosine into $\cos(m_{k_j}\cdot v-\varphi_{k_j}/2)$ and the sine into $-\sin(m\cdot v-\varphi_0/2)$, so $S'=-S$.")
r(r"\le\langle\cos\theta_x\rangle^{al}_{D,\rho}.\tag{2.1}$$", r"""\le\langle\cos\theta_x\rangle^{al}_{D,\rho}.\tag{2.1}$$
We also need the observable of an edge that leaves $D$. Let $x\in D$ and $y\notin D$, and let the outside angles $\psi$ and moduli in $[0,1]$ be frozen or have any joint law with the angles in $D$ such that, given the outside, the angles in $D$ follow the XY model with this outside. Then
$$\langle\cos(\theta_x-\psi_y)\rangle_{D,\rho}\le\langle\cos\theta_x\rangle^{al}_{D,\rho}.\tag{2.2}$$
Given the outside this is (a) with $m\cdot\theta=\theta_x$ and $\varphi_0=\psi_y$, followed by (b) to raise the outside moduli to 1. Then average over the outside.""")
r(r"It is nonnegative by (2.1), or by Lemma 1(c) for Ising.", r"For XY and $y\in D$ it is nonnegative by (2.1). For $y\notin D$ the aligned correlation is $\langle\cos\theta_x\rangle^{al}_{D}$ with weight 1, the one of $\Lambda$ is $\langle\cos(\theta_x-\theta_y)\rangle^\Lambda$ with weight at most 1, and (2.2) applies, because given the angles outside $D$ the model on $\Lambda$ is an XY model on $D$ with frozen outside. For Ising the same follows from Lemma 1(c), with $\langle\sigma_x\sigma_y\rangle^\Lambda\le\langle\sigma_x\rangle^+_D$ for $y\notin D$.")
r(r"measures with fixed outside angles, so by (2.1) $\partial_{r_x}\log Z^{out}_{XY}=\sum_yJ_{xy}r_y\langle\cos(\theta_x-\theta_y)\rangle^{out}\le\partial_{r_x}\log Z^{al}_{XY}$.",
  r"measures with fixed outside angles. In $\partial_{r_x}\log Z^{out}_{XY}=\sum_yJ_{xy}r_y\langle\cos(\theta_x-\theta_y)\rangle^{out}$ the terms with $y\in D$ are at most the aligned ones by (2.1), and the terms with $y\notin D$ are at most $J_{xy}\langle\cos\theta_x\rangle^{al}$ by (2.2). So $\partial_{r_x}\log Z^{out}_{XY}\le\partial_{r_x}\log Z^{al}_{XY}$.")
# --- P2
r("## 2. Correlation inequalities\n", r"""## 2. Correlation inequalities

*Credits.* The results of this section are known. Lemma 1(b) is due to Ginibre (Commun. Math. Phys. 16, 1970) and Lemma 1(a) to Messager, Miracle-Sole and Pfister (Commun. Math. Phys. 58, 1978). We could not open these two papers. We read the statement and proof of the second result in the appendix of arXiv:2109.01617 (Theorem 7.1 there), and the first in arXiv:2611.01532 (Lemma 2.5 there). Lemma 1(c) is Griffiths' inequality in a standard form. For $N=3$, Lemma 2(b) is Lemma 2 of Campbell and Chayes (J. Phys. A 31, 1998, L255). For the XY model, FKG properties of the moduli are in Chayes (Commun. Math. Phys. 197, 1998, Proposition A.1) and in arXiv:2611.04908 (Theorem 2.14). We include short proofs so that the exact form used here can be checked.
""")
r("## 3. Stochastic orders\n", r"""## 3. Stochastic orders

*Credits.* For $N=3$ the comparison of a wired boundary with the free or a larger system, which is the upper half of (a), is in Campbell and Chayes (1998, Corollaries 2 and 3). See also the pinning comparison in OpenAI (23 September 2026, Proposition 4.5). We do not know an earlier source for (b).
""")
r("**Lemma 5 (connection against one-point function).** Let", "**Lemma 5 (connection against one-point function).** (For $N=3$ a bound of this kind is Theorem 1 of Campbell and Chayes, 1998.) Let")
r("**Case N = 3.** Now only (D) is used.", "**Case N = 3.** Now only (D) is used. The source of (D) contains a related estimate for annuli with pinned boundaries (Proposition 4.6 there, uniform crossing suppression). We derive what we need from the statement of (D) alone, by a rotation argument of Mermin and Wagner type.")
# --- P3
r(r"*Proof.* We may assume that the graph distance of $x,y$ is at least 3.", r"*Proof.* If the graph distance of $x,y$ is at most 2, the bound holds as soon as $C_2\ge e^{2m}$. So let $C_2=\max(e^{2m},\frac{64\beta^2}3Ae^{2m})$ and let the graph distance be at least 3.")
r(r"at most $C(n')^8\varepsilon^{1/4}$", r"at most $C(n')^6\varepsilon^{1/4}$")
r("the sum over the boundary edges, each site $y$ having at most two such edges. Average over the coupling.", "the sum over the sites $y\\in D_2$ next to the box, each of which has one edge to it. The mean over the coupling is at most $Cn'^6\\varepsilon^{1/4}$.")
r("We use it for $N=4$. For $N=3$", "The source puts the constant spin on the inner boundary of the box, so its box of side $2n$ is our $\\{|x|\\le n-1\\}$ with outside neighbours fixed. Another convention would change constants only. We use it for $N=4$. For $N=3$")
r("# The two-dimensional classical Heisenberg model forgets every boundary condition exponentially fast\n", "# The two-dimensional classical Heisenberg model forgets every boundary condition exponentially fast, given the 2026 decay theorems\n")
r("**Theorem A (N = 3, every temperature).** For", "All three theorems depend on theorems from 2026 that are stated in Section 1 and are not refereed as far as we know: Theorem A on (D), Theorem B on (DHY), and Theorem C on the one for its $N$.\n\n**Theorem A (N = 3, every temperature, given (D)).** For")
r("**Theorem B (N = 4, every temperature).**","**Theorem B (N = 4, every temperature, given (DHY)).**")
i=s.index("6. **Relation to the block.**"); j=s.index("7. **Closest earlier results.**")
s=s[:i]+"""6. **Relation to the block.** The block asks for the continuum limit and for a verification of its proof. This text does neither. The construction there takes the periodic thermodynamic state at each large $\\beta$ and has its own proof that this state exists, so our result closes no gap in it. What it adds is a lattice fact next to the first limit: the periodic state is the only Gibbs measure, and any other sequence of boundary conditions, also a frustrated one, gives the same state.
"""+s[j:]
r("New here are the control","The correlation inequalities, the FKG property of the moduli and the wired comparison are known (credits in Sections 2 and 3). New here are the lower comparison with all outside moduli fixed (Lemma 3(b)), the gap bounds of Lemma 4, the two-scale argument, and through them the control")
open(p,'w').write(s)
E
python3 -I t/fix1.py && grep -n "(2.1)\|(2.2)" out/proof.md | cut -c1-140; grep -n ";" out/proof.md | head -3

description:
Apply the proof fixes and list every use of the comparison inequality
````

### TOOL RESULT  2026-12-30T17:58:41

````
Wed Dec 30 17:58:41 UTC 2026
 Proposition 4.5 (Pinning comparison). For the three-component free spin law on any Ąnite graph
 with nonnegative strengths, and bonds sampled by (4.4), pinning any set of spins to s∗ cannot
 decrease the probability of any increasing bond event A.
 Proof. For 0 < ε < 1, condition the free system on r ≥ 1 − ε and τ = 1 for every x ∈ B.
 x −k (η) x
 Conditional on r,η, the probability of the sign requirement is 2 B , where kB is the number of
 Proposition 4.6 (Uniform crossing suppression). For each β < ∞ there are numbers p =p (β)>
 N N
 0 tending to zero as N → ∞ with the following property. For every Ąnite lattice subgraph, every
 strength array in [0,β], and every list of centers whose closed boxes of sup radius 2N are pairwise
 disjoint, the free probability that all the corresponding annuli are crossed is at most p to the number
 of annuli. The boxes need not lie inside the Ąnite graph. N
 Proof. First work in one restricted annulus graph. Pin both of its layers to s , and let Z(0) be its
 ∗
 partition function. Let Z(π) be the partition function with the inner layer changed to −s and the
 outer layer left at s . Then ∗
 ∗ Z(π)
 Ppinned(crossing) = 1 − Z(0): (4.9)
 Indeed, in the expansion (4.5), every open component missing the pinned layers has two sign choices.
73:Also $t^D_x(\rho)$ is increasing in $\rho$ and decreasing in $D$ (condition on the angles outside the smaller set and use (2.1)), and it 
95:$[Z_\uparrow^{al,D}/Z_\uparrow^{\Lambda}]\cdot[Z_\downarrow^{f,D}/Z_\downarrow^{\Lambda}]$. The logarithmic derivative of the first facto
96:(b) By symmetry take $i=3$ and $e=e_1$. The conditional density of $X_D=|s^3|_D$ is proportional to $Z_3^{out}(X)\,Z_{XY}^{out}(r)$, wher
117:(c) Upper bounds: by (2.1) both means on the left are at most $\langle\cos(\theta_x-\theta_y)\rangle^{al}$. Lower bounds: by Lemma 3(c) 
129:**Monotonicity in $D$.** We first reduce to boxes. *If $B\subset D$ and $x\in B$, then $E_D^{e_1}[s^1_x]\le E_B^{e_1}[s^1_x]$ for $N=4$
````

### TOOL CALL Bash  2026-12-30T17:58:57

````
command:
cd /WORK/PC-8100084; cat > t/fix2.py <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r("# Claim 4: correlation inequalities (Lemmas 1, 3(c), 4(b), 4(c))","# Claim 4: Lemma 3(b) (density ratio) and Lemma 4 (a)-(c). The classical Lemma 1 and Lemma 3(c) are tested along the way")
r("def claim4(rng):\n","""def ratio_3b(rng):
    \"\"\"Lemma 3(b): two inside sites x-y, outside sites 0,1 next to x and 2,3 next to y, outside couplings 0-2 and 1-3, outside signs summed.
    log of (conditional density of (|s^3_x|,|s^3_y|)) / (density for boundary e_1) must increase in both variables. Returns the smallest step.\"\"\"
    g = np.linspace(0, 1, 6); low = 9.; C, S = np.cos(TH), np.sin(TH)
    sg = np.array(list(itertools.product([1., -1.], repeat=4)))
    for t in range(16):
        be = [.5, 1., 2., 3.][t % 4]; J = be * rng.random(3); Jo = be * rng.random(4)
        mo = np.abs(rng.normal(size=(4, 3))) * rng.choice([0., 1.], size=(4, 3), p=[.4, .6]) + 1e-9; mo /= np.linalg.norm(mo, axis=1)[:, None]
        wo = [np.exp(J[1] * mo[0, i] * mo[2, i] * sg[:, 0] * sg[:, 2] + J[2] * mo[1, i] * mo[3, i] * sg[:, 1] * sg[:, 3]) for i in range(3)]
        hx = [sg[:, 0] * Jo[0] * mo[0, i] + sg[:, 1] * Jo[1] * mo[1, i] for i in range(3)]; hy = [sg[:, 2] * Jo[2] * mo[2, i] + sg[:, 3] * Jo[3] * mo[3, i] for i in range(3)]
        L = np.zeros((6, 6))
        for p, a in enumerate(g):
            for q, b in enumerate(g):
                ra, rb = math.sqrt(1 - a * a), math.sqrt(1 - b * b); k = J[0] * a * b
                zo = (wo[2] * 2 * (np.exp(k) * np.cosh(a * hx[2] + b * hy[2]) + np.exp(-k) * np.cosh(a * hx[2] - b * hy[2]))).sum()
                # XY part factors over cos and sin signs of the outside sites
                F = [np.einsum('k,kx,ky->xy', wo[i], np.exp(ra * np.outer(hx[i], c)), np.exp(rb * np.outer(hy[i], c))) for i, c in ((0, C), (1, S))]
                e = np.exp(J[0] * ra * rb * COSD)
                al = np.exp(ra * (Jo[0] + Jo[1]) * C)[:, None] * np.exp(rb * (Jo[2] + Jo[3]) * C)[None]
                L[p, q] = math.log(zo * (e * F[0] * F[1]).sum()) - math.log(4 * math.cosh(k) * (e * al).sum())
        low = min(low, np.diff(L, axis=0).min(), np.diff(L, axis=1).min())
    return low

def claim4(rng):
""")
r("worst = dict(phase=9., gap=9., b2=9., mono=9., ising=9.); neg = 0","worst = dict(phase=9., phase0=9., gap=9., b2=9., mono=9., ising=9.); neg = 0")
r("        # unsigned boundary: outside spin","""        # Lemma 1(a) with a phase in the observable: sup over phi0 of <cos(theta_x - phi0)> is the modulus of <exp(i theta_x)>
        worst['phase0'] = min(worst['phase0'], (m0 @ np.cos(TH) - np.abs(ma @ np.exp(1j * TH))).min())
        # unsigned boundary: outside spin""")
r("""        # negative control: with couplings of both signs""","""        # Lemma 4(b): <cos(x+y)> and <cos 2x> against connection probabilities of the aligned model
        px = sign_mean(m0)[0]; worst['conn_b'] = min(worst.get('conn_b', 9.), px[0] + px[1] - (p0 * csum).sum(), (px - m0[0] @ np.cos(2 * TH)).min())
        # negative control: with couplings of both signs""")
r("    note(\"smallest margins: \" + \", \".join(f\"{k} {v:.2e}\" for k, v in worst.items()) + f\". Control with a negative","    worst['ratio_3b'] = ratio_3b(np.random.default_rng(7)); worst.update({k: MARG[k] for k in ('aligned_gap', 'low', 'gap4')})     # Lemma 4(a), from the first two groups\n    note(\"smallest margins: \" + \", \".join(f\"{k} {v:.2e}\" for k, v in worst.items()) + f\". Control with a negative")
r("RESULT = {}","RESULT = {}\nMARG = {}        # margins of Lemma 4(a) measured in the first two groups, reused for claim 4")
r("    return min(worst.values()) > -1e-9 and quad < 1e-9 and ctrl > 0","    MARG.update(aligned_gap=worst['aligned_gap'], low=worst['low'])\n    return min(worst.values()) > -1e-9 and quad < 1e-9 and ctrl > 0")
r("    return min(worst.values()) > -1e-9 and viol > 1e-2","    MARG.update(gap4=worst['gap4'])\n    return min(worst.values()) > -1e-9 and viol > 1e-2")
r("Lemmas 1, 3(c), 4(b), 4(c): inequalities hold on random 4-cycles and 5-site Ising systems (proof: proof.md).","Lemma 3(b) and Lemma 4(a)-(c) hold on small random systems, and so do the classical inequalities of Lemma 1 (proof: proof.md).")
r('O(3): gap bound and three','O(3), given (D): gap bound and three'); r('O(4): gap bound, order','O(4), given (DHY): gap bound, order')
open(p,'w').write(s)
E
python3 -I t/fix2.py && cd out && OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?"; cut -c1-430 check_output.txt

description:
Extend the checker to the repaired lemma and the narrowed claim, then run it
````

### TOOL RESULT  2026-12-30T17:59:21

````
exit 0
   smallest margins: aligned_gap 1.79e-01, low 8.97e-02, three_copy_up 2.24e-01, three_copy_low 6.79e-03, conn 4.43e-04, explore 5.69e-02. 96 site laws with random outside moduli. Free symmetry error 5.6e-16
   control: with 1/3 in place of 2/3 the aligned bound fails for 2 of 4 temperatures
CLAIM 1: PASS  O(3), given (D): gap bound and three-component sandwich hold on the 2x2 box. The theorem itself rests on proof.md.  [1s]
   smallest margins: gap4 2.16e-01, order_up 1.39e-02, order_low 1.14e-02, sum_rule 1.00e-06, ring_quenched 4.00e-04
   control: for the star with perpendicular outside axes log(Z_free/Z_out) increases from 0.0e+00 to 0.0335, so the naive high side is rejected
CLAIM 2: PASS  O(4), given (DHY): gap bound, order of rho and quenched bound hold on the 2x2 box. The theorem itself rests on proof.md.  [2s]
   n=1: largest deviation from the free state in standard errors: aligned 62.6, wall 1.2, winding 27.6, random 10.5
   n=8: largest deviation from the free state in standard errors: aligned 1.1, wall 1.2, winding 1.9, random 1.7
CLAIM 3: PASS  Monte Carlo at beta=1: boundary effect visible at n=1, within noise at n=8. The theorem itself rests on proof.md.  [19s]
   smallest margins: phase 4.87e-04, phase0 4.74e-04, gap 1.27e-03, b2 3.82e-05, mono 2.60e-06, ising -1.11e-16, conn_b 1.32e-02, ratio_3b 1.76e-04, aligned_gap 1.79e-01, low 8.97e-02, gap4 2.16e-01. Control with a negative coupling fails in 28 of 150 cases
CLAIM 4: PASS  Lemma 3(b) and Lemma 4(a)-(c) hold on small random systems, and so do the classical inequalities of Lemma 1 (proof: proof.md).  [19s]
   24 random environments: smallest margin 2.30e-01, ring separation margin 3.73e+00, largest left side 0.273, control count 10
CLAIM 5: PASS  Lemma 11: influence bound through a ring with cut sites holds on 9x9 random Ising systems (proof: proof.md).  [20s]
   ring covers exact, at most 49 boxes in conflict (200 allowed), constants checked for 9 pairs (K, c0)
   control: a single annulus (no pigeonhole) never closes the estimate: True
   spin-wave cost from 153.1 (t=4) down to 28.9 (t=256), below the stated bound in all cases: True
CLAIM 6: PASS  Proposition 10 and Lemma 8: ring geometry, order of constants and spin-wave cost are as stated, for the listed parameters.  [24s]
````

### TOOL CALL Bash  2026-12-30T17:59:55

````
command:
cd /WORK/PC-8100084; cat > t/fix3.py <<'E'
import json,re,subprocess
now=lambda: subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[("Lemma 1(a) to Messager, Miracle-Sole and Pfister (Commun. Math. Phys. 58, 1978).","Lemma 1(a), in a slightly different form, to Messager, Miracle-Sole and Pfister (Commun. Math. Phys. 58, 1978).")])
s=open('out/README.md').read()
i=s.index('4. **Correlation inequalities**'); j=s.index('5. **Influence through a ring')
s=s[:i]+"""4. **Comparison and gap bounds** (Lemma 3(b) and Lemma 4(a) to 4(c)). For N = 3 the modulus of each component, with all outside moduli fixed and outside signs summed, lies above its law for an orthogonal aligned boundary. The gaps between the extreme states are bounded by connection probabilities. The change of $\\langle\\cos(\\theta_x-\\theta_y)\\rangle$ caused by a boundary with summed signs is at most $\\langle\\cos(\\theta_x+\\theta_y)\\rangle$ for the aligned boundary. Proved, and tested on small systems.
"""+s[j:]
s=s.replace("# One Gibbs state for the 2D classical Heisenberg model at every temperature\n","# One Gibbs state for the 2D classical Heisenberg model at every temperature, given the 2026 decay theorems\n")
s=s.replace("## Result\n","## Result\n\n**Condition.** The result uses one unrefereed theorem from 2026 for each N: free decay by OpenAI for N = 3, and Theorem 1.1 of arXiv:2611.04908 for N = 4. Everything else is proved in `proof.md` or is standard.\n",1)
a=s.index("The continuum construction of the block starts"); b=s.index("## Claims")
s=s[:a]+"""Relation to the block: the continuum construction starts from the periodic state at each large $\\beta$ and has its own proof that this state exists. Our result closes no gap in that construction. It adds that the periodic state is the only Gibbs measure, so any other boundaries in the first limit give the same state.

"""+s[b:]
s=s.replace("(needs numpy, about half a minute on one core)","(needs numpy, about half a minute on one core)")
s=s.replace("## Closest earlier results\n","""## Known ingredients

Lemma 1 (Griffiths, Ginibre 1970, Messager, Miracle-Sole and Pfister 1978), the FKG property of the moduli in Lemma 2 (Campbell and Chayes 1998 for N = 3, Chayes 1998 and arXiv:2611.04908, Theorem 2.14, for the XY model), and the comparison with wired boundaries (Campbell and Chayes 1998, Corollaries 2 and 3) are not ours. `proof.md` contains short proofs of the forms that are used, and gives the credits at the start of Sections 2 and 3.

## Closest earlier results
""")
open('out/README.md','w').write(s)
s=open('out/sources.md').read(); k=s.index("Searches:")
s=s[:k]+"""13. M. Campbell and L. Chayes, *The isotropic O(3) model and the Wolff representation*, J. Phys. A 31 (1998) L255. https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/camp_w_lett.pdf. Used: Theorem 1, Lemma 2, Corollaries 1 to 3 (FKG of the modulus, wired comparison). Credit for Lemma 2(b), part of Lemma 3(a), and Lemma 5 for N = 3.
14. L. Chayes, *Discontinuity of the spin-wave stiffness in the two-dimensional XY model*, Commun. Math. Phys. 197 (1998) 623. https://www.math.ucla.edu/~lchayes/lchayes_website_folder/old_publications_folder/xy_model.pdf. Used: Proposition A.1 (FKG for the XY moduli), for credit.
15. *Continuous symmetry breaking along the Nishimori line*. https://arxiv.org/abs/2109.01617. Used: Section 7, Theorem 7.1, statement and proof of the inequality of Messager, Miracle-Sole and Pfister.

In source 1 we also read Propositions 4.5 and 4.6 (pinning comparison, uniform crossing suppression). In source 3 we also read Theorem 2.14 (FKG for the XY model). In source 6 we also read Section 2 (Lemma 2.5 is the Ginibre inequality with proof).

# Named for credit, not opened

- J. Ginibre, *General formulation of Griffiths' inequalities*, Commun. Math. Phys. 16 (1970) 310. The publisher page gave no text. Statement read in source 6.
- A. Messager, S. Miracle-Sole, C.-E. Pfister, *Correlation inequalities and uniqueness of the equilibrium state for the plane rotator ferromagnetic model*, Commun. Math. Phys. 58 (1978) 19. The publisher page gave no text. Statement read in source 15.

"""+s[k:].replace("Zenodo (about 17 queries), four web searches","Zenodo (about 17 queries), six web searches")
open('out/sources.md','w').write(s)
t=now()
open('out/log.md','w').write(f"""# Log (UTC, 30 December 2026)

This log was rewritten during the revision. An earlier version gave estimated times for some steps. Times below come from the clock or from file timestamps. Steps without a recorded time are listed under the interval in which they happened.

## First session

- 17:20 Start. Read the plan and its review. Public issue search on PC-141: only two audits on YM-R16, nothing on Gibbs uniqueness. First Zenodo and web search followed (no separate time recorded).
- Dead end, known from the review of the plan before the session: the upper comparison of |s^3| with all outside moduli fixed fails by the natural argument (star example).
- 17:25 to 17:26 Lean scope file and five Zenodo records or papers downloaded.
- Between 17:26 and 17:29 (not recorded more exactly) new route fixed: for N = 3 the lower comparison for all three components, for N = 4 the bound by the mean of cos(x+y) and a two-scale argument at the first layer.
- 17:29 XY inequalities tested on 600 random three-site systems, no violation.
- 17:32 First version of the checker. All six groups pass, the controls fail as they should.
- 17:34 to 17:35 Free-decay paper and the O(4) and O(3) manuscripts opened.
- 17:38 Full proof written. It was then read through once for the direction of each order, the inclusion of boxes and the constants.
- 17:39 Extra seeds pass. Monte Carlo at beta = 1: the effect of the aligned boundary on the mean of (s^3)^2 falls from 0.121 (n = 1) to 0.053, 0.022, 0.011 (n = 2, 3, 4) and is within noise at n = 6. Second novelty search between 17:39 and 17:41.
- 17:41 Test of the exploration lemma added, README written.
- 17:42 Full run of the checker passes. Deliverables complete.

## Revision after an independent report

- 17:56 Report received. It found no error in the main argument. It asked for a repair of Lemma 1(a), for credits, and for a conditional headline.
- 17:58 Public issue search repeated: no new issue. Primary sources for the credits opened where possible. Second line by line pass over Sections 6 to 10: no error, two loose constants in Lemma 9 corrected.
- Between 17:58 and {t}: Lemma 1(a) now allows a phase in the observable, and Lemma 3(a) and 3(b) use the new inequality (2.2) for edges that leave the region. Credits added in proof.md, README.md, sources.md. Claim 4 restricted to Lemma 3(b) and Lemma 4. Lemma 7 states the short distances. Condition on the 2026 theorems moved to the headline.
- Checker extended: phased form of Lemma 1(a), density ratio of Lemma 3(b), connection bounds of Lemma 4(b). No earlier test was removed or loosened. All claims pass.
- {t} Deliverables updated.
""")
r=json.load(open('out/summary.json'))
r['title']="Given 2026 decay theorems, the 2D Heisenberg model has one Gibbs state at every temperature, for all boundaries"
assert len(r['title'])<=110,len(r['title'])
x=r['result']
x=x.replace("Take the nearest-neighbour ferromagnetic","The result is conditional on one unrefereed theorem from 2026 for each N, named below. Take the nearest-neighbour ferromagnetic",1)
x=x.replace("So the periodic state used for the O(3) continuum construction is the only Gibbs state. The continuum limit itself, N at least 5 and explicit rates stay open.","The periodic state used in the O(3) continuum construction is thus the only Gibbs state, but this closes no gap in that construction, and the continuum limit, N at least 5 and explicit rates stay open.")
r['result']=x
r['open_part']="Block YM-R16 starts from the periodic thermodynamic state of the lattice O(3) model at each large beta. We show, given a 2026 decay theorem, that at every beta this state does not depend on the boundary condition. No listed part of the block (continuum limit, four-point function, OS axioms, gap, verification of the imported estimates) is settled."
r['sources']=[re.sub(r'^\d+\. ','',l).strip() for l in open('out/sources.md') if re.match(r'\d+\. ',l)]
r['notes'].insert(3,"Known ingredients, not claimed: Griffiths, Ginibre and Messager-Miracle-Sole-Pfister inequalities (Lemma 1), FKG of the moduli (Lemma 2, Campbell and Chayes 1998, Chayes 1998, arXiv:2611.04908 Theorem 2.14), wired comparison (Campbell and Chayes 1998). The 1970 and 1978 papers were not opened, their statements were read in later papers.")
r['notes'].insert(4,"New lemmas: the lower comparison with all outside moduli fixed (Lemma 3(b)), the gap bounds of Lemma 4, and the two-scale argument (Proposition 10 with Lemmas 11 and 12).")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
n=len(re.findall(r'[.!?](?= [A-Z]|$)',x)); print(len(r['title']),'sentences',n,len(r['sources']))
E
python3 -I t/fix3.py; sed -i 's/^/ /;s/^ //' out/README.md; grep -n ";" out/*.md out/summary.json | head; grep -n -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes_plan_review\.md|list_issues\.py|PC-8|[setup file]" out/*.md out/*.json out/verify.py out/src/*.py | head; sed -n '1,34p' out/README.md | cut -c1-330
python3 -I -c "import json;print(json.load(open('out/summary.json'))['result'])"

description:
Update README, sources, log and summary.json, then check wording rules
````

### TOOL RESULT  2026-12-30T17:59:55

````
Traceback (most recent call last):
  File "/WORK/PC-8100084/t/fix3.py", line 70, in <module>
    assert len(r['title'])<=110,len(r['title'])
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: 111
# One Gibbs state for the 2D classical Heisenberg model at every temperature, given the 2026 decay theorems

PC-141, block YM-R16 (two-dimensional O(3) sigma model). Claim type: **partial result** for the block. The theorems below are complete as stated.

## Result

**Condition.** The result uses one unrefereed theorem from 2026 for each N: free decay by OpenAI for N = 3, and Theorem 1.1 of arXiv:2611.04908 for N = 4. Everything else is proved in `proof.md` or is standard.

Nearest-neighbour ferromagnetic O(N) model on $\mathbb Z^2$, unit spins, weight $\exp(\beta\sum s_x\cdot s_y)$, N = 3 and N = 4, every finite $\beta$.
Hold the spins outside the box $B_L$ in any pattern $\zeta$, also a twisted or random one. The law of all spins in $B_{L/4}$ differs from the free-boundary law by at most $Ce^{-cL}$ in total variation, with $C,c>0$ that depend on $\beta$ only.
So there is exactly one infinite-volume Gibbs measure at every temperature, and translation invariance is not assumed. Free, periodic and all fixed boundaries converge to it exponentially fast.

Relation to the block: the continuum construction starts from the periodic state at each large $\beta$ and has its own proof that this state exists. Our result closes no gap in that construction. It adds that the periodic state is the only Gibbs measure, so any other boundaries in the first limit give the same state.

## Claims

1. **Theorem A.** N = 3, all strengths $J_e\in[0,\beta]$: exponential loss of memory of every boundary condition. Proved in `proof.md`, from the free-decay theorem of OpenAI (23 September 2026).
2. **Theorem B.** N = 4, constant strength: the same. Proved in `proof.md`, from Theorem 1.1 of Ding, Huang and Yang (arXiv:2611.04908).
3. **Theorem C.** Unique Gibbs measure, exponential convergence for all boundaries, exponential decay of covariances of all bounded local observables (bond energies included), pressure continuously differentiable in $\beta$. Proved in `proof.md`.
4. **Comparison and gap bounds** (Lemma 3(b) and Lemma 4(a) to 4(c)). For N = 3 the modulus of each component, with all outside moduli fixed and outside signs summed, lies above its law for an orthogonal aligned boundary. The gaps between the extreme states are bounded by connection probabilities. The change of $\langle\cos(\the
5. **Influence through a ring with few bad blocks** (Lemma 11). Proved, and tested on random Ising systems.
6. **Two-scale proposition** (Proposition 10) and the spin-wave estimate (Lemma 8). Proved, with the integer geometry and the order of constants checked by program.

## How to reproduce

`python3 -I verify.py` (needs numpy, about half a minute on one core). Output in `check_output.txt`. A PASS line means that the finite tests named in that line passed. The theorems themselves rest on the written proof. The program contains controls that must fail and do.
`src/decay_mc.py` with log `runs/decay_mc.log` shows the decay of the boundary effect at $\beta=1$. It illustrates and proves nothing.

## The most delicate point

The natural ordering argument for $|s^3|$ fails when all outside moduli are fixed: the upper comparison is not available. A star with outside spins on perpendicular axes shows this (Remark 2 of `proof.md`, reproduced in `verify.py`).
For N = 3 the proof uses only the lower comparison, for all three components at once, because the three squares add up to 1. For N = 4 it runs the two-scale argument twice.

## Known ingredients
Take the nearest-neighbour ferromagnetic O(N) model on the square lattice with unit spins, N = 3 or N = 4, at any finite $\beta$. For every pattern of boundary spins outside the box $B_L$, also twisted or random ones, the law of all spins in $B_{L/4}$ is within $Ce^{-cL}$ of the free-boundary law in tota
[... 869 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T17:59:59

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p t/z
i=0; for q in '%22Gibbs%22+AND+%22Heisenberg%22+AND+%22boundary%22' '%22O(3)%22+AND+uniqueness+AND+Gibbs' '%22classical+O(n)%22' 'uniqueness+AND+%22Gibbs+measure%22+AND+%22spin+O%22'; do i=$((i+1)); curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o t/z/$i.json & done
python3 -I /TOOLS/list_issues.py PC-141 > t/iss3.txt 2>&1 & wait
for i in 1 2 3 4; do python3 -I -c "
import json,sys
d=json.load(open(sys.argv[1]));print('==',sys.argv[1]);[print('  ',h['id'],h['metadata'].get('publication_date'),h['metadata']['title'][:120]) for h in d['hits']['hits']]" t/z/$i.json; done
diff <(grep '^#' t/iss.txt | cut -d' ' -f1) <(grep '^#' t/iss3.txt | cut -d' ' -f1) && echo "no new issues"; sed -n '/^## 2/,/^\*\*Lemma 2/p;/^## 3/,/^\*Remark 2/p' out/proof.md

description:
Final novelty check and re-read of the repaired Sections 2 and 3
````

### TOOL RESULT  2026-12-30T18:00:05

````
[1]   Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o t/z/$i.json
[2]   Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o t/z/$i.json
[3]   Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o t/z/$i.json
[4]-  Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o t/z/$i.json
[5]+  Done                    python3 -I /TOOLS/list_issues.py PC-141 > t/iss3.txt 2>&1
== t/z/1.json
   25665867 2026-12-26 Power decay on the square lattice at and beyond the inverse fourth power
   25649118 2026-12-26 Continuous Phase Transition Proven for Classical XY and Heisenberg Magnets in 3D and Higher
   23849842 2026-10-01 Exponential decay of charged correlations at all temperatures in two-dimensional lattice sigma models with non-Abelian s
   19447899 2026-04-07 The Atom is Not a Random Space or a Cloud of Probabilities; Rather, it is a Rigid Operational Machine Resembling an Ultr
   19229168 2026-03-26 The Comprehensive Operational Directive for the Collapse of the Israeli Intelligent Assassination Doctrine and the Sunse
   25553280 2026-12-22 Finite-size criteria for spectral gaps that ignore a boundary shell of any sublinear width
   25533632 2026-12-22 The Unified Theory of Physical Reality - From Determinacy to Matter, Spacetime, and Physical Dynamics
   25524656 2026-12-22 Algebraic correlation bounds for two-dimensional O(n) spins with inverse-fourth-power interactions
== t/z/2.json
== t/z/3.json
   25716477 2026-12-28 Hybrid on the dashboard, classical on the wire: testbed, protocol and data
   25690119 2026-12-27 Exponential decay for planar vector fields with unbounded radii
   25684615 2026-12-27 One Spin Component Detects the Full Transfer Gap in the Square-Lattice O(N) Model for N ≥ 3
   25665867 2026-12-26 Power decay on the square lattice at and beyond the inverse fourth power
   25494791 2026-12-21 Robotics and Quantum Computing: Hybrid Architectures, Grover Search Complexity, and Variational Quantum Optimization
   25216552 2026-12-15 The Right Definition for AI in Math
   21646700 2026-07-28 Decoration from Marguerite de Bourbon's tomb
   20163874 2026-05-12 Decoration from Marguerite de Bourbon's tomb
== t/z/4.json
no new issues
## 2. Correlation inequalities

*Credits.* The results of this section are known. Lemma 1(b) is due to Ginibre (Commun. Math. Phys. 16, 1970) and Lemma 1(a), in a slightly different form, to Messager, Miracle-Sole and Pfister (Commun. Math. Phys. 58, 1978). We could not open these two papers. We read the statement and proof of the second result in the appendix of arXiv:2109.01617 (Theorem 7.1 there), and the first in arXiv:2611.01532 (Lemma 2.5 there). Lemma 1(c) is Griffiths' inequality in a standard form. For $N=3$, Lemma 2(b) is Lemma 2 of Campbell and Chayes (J. Phys. A 31, 1998, L255). For the XY model, FKG properties of the moduli are in Chayes (Commun. Math. Phys. 197, 1998, Proposition A.1) and in arXiv:2611.04908 (Theorem 2.14). We include short proofs so that the exact form used here can be checked.

**Lemma 1.** (a) *XY.* Let $H(\theta)=\sum_kJ_k\cos(m_k\cdot\theta-\varphi_k)$ with $J_k\ge0$, $m_k\in\mathbb Z^D$ and real phases. For every $m\in\mathbb Z^D$ and every real $\varphi_0$, $\langle\cos(m\cdot\theta-\varphi_0)\rangle_{\varphi}\le\langle\cos(m\cdot\theta)\rangle_{\varphi=0}$.
(b) *XY.* For $\varphi=0$, $\langle\cos(m\cdot\theta)\rangle\ge0$ and it is increasing in each $J_k$.
(c) *Ising.* With couplings $K\ge0$ and fields $h$ of any sign, $|\langle\sigma_A\rangle_h|\le\langle\sigma_A\rangle_{|h|}$, and $\langle\sigma_A\rangle_{|h|}$ is nonnegative and increasing in $K$ and $|h|$.

*Proof.* (a) Take independent copies, $\theta$ with all phases zero and $\theta'$ with phases $\varphi$. Up to the positive factor $1/(ZZ')$ the difference of th
[... 7922 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:00:50

````
command:
cd /WORK/PC-8100084
cat > t/cnt.py <<'E'
import json,sys
n=0;z=0
for l in open(sys.argv[1]):
    try:d=json.loads(l)
    except: continue
    m=d.get('message')
    if d.get('type')!='assistant' or not isinstance(m,dict): continue
    for c in m.get('content') or []:
        if isinstance(c,dict) and c.get('type')=='tool_use':
            if c['name']=='WebSearch': n+=1; print(d.get('timestamp'),c['input'].get('query'))
            elif 'zenodo.org/api' in json.dumps(c['input']): z+=1; print(d.get('timestamp'),'zenodo call')
print(n,z)
E
python3 -I t/cnt.py [agent-state path redacted]
grep -n -A12 "Searches:" out/sources.md | cut -c1-900
grep -n "25684615\|23849842" -r out notes.md notes_literature.md notes_statement.md | cut -c1-300
python3 -I - <<'E'
import json,re
for f in (1,3):
  for h in json.load(open(f't/z/{f}.json'))['hits']['hits']:
    if h['id'] in (25684615,23849842,25649118):
      print('##',h['id'],h['metadata']['title'],[x['key'] for x in h.get('files',[])]); print(re.sub('<[^>]+>','',h['metadata'].get('description',''))[:1800])
E

description:
Count searches actually made and read abstracts of nearby Zenodo records
````

### TOOL RESULT  2026-12-30T18:00:51

````
2026-12-30T17:20:18.055Z zenodo call
2026-12-30T17:20:18.783Z uniqueness of Gibbs measure two-dimensional classical Heisenberg model O(3) all temperatures exponential mixing arbitrary boundary conditions proof 2026
2026-12-30T17:25:40.293Z zenodo call
2026-12-30T17:25:50.798Z zenodo call
2026-12-30T17:25:51.852Z "nonperiodic" OR "every boundary condition" Gibbs state unique two-dimensional O(3) model exponential decay "natural to expect that" holds for all boundary conditions Ding Huang Yang Heisenberg follow-up
2026-12-30T17:25:52.666Z doctoral thesis uniqueness of Gibbs states two-dimensional O(N) spin model N>=3 weak mixing arbitrary boundary condition random cluster FKG absolute value of spin component
2026-12-30T17:39:52.051Z zenodo call
2026-12-30T17:39:52.927Z "Heisenberg model" OR "O(N) model" square lattice "unique Gibbs measure" "every temperature" N=3 weak mixing uniformly in boundary conditions December 2026 github.io OR arXiv
2026-12-30T17:41:06.141Z zenodo call
2026-12-30T17:57:21.110Z Messager Miracle-Sole Pfister 1978 "Correlation inequalities and uniqueness of the equilibrium state for the plane rotator ferromagnetic model" pdf
2026-12-30T17:57:21.980Z Campbell Chayes 1998 "The isotropic O(3) model and the Wolff representation" FKG arXiv cond-mat; Chayes "Discontinuity of the spin-wave stiffness in the two-dimensional XY model"
2026-12-30T17:59:59.813Z zenodo call
6 6
27:Searches: Zenodo (about 17 queries), six web searches, the public issues on PC-141, and the citation lists of 2611.04908 (list not available), 2611.01532 and 2610.16833. No proof of uniqueness for N = 3 or 4 was found.
## 25649118 Continuous Phase Transition Proven for Classical XY and Heisenberg Magnets in 3D and Higher ['xy_heisenberg_continuous_transition_v2_source.zip', 'xy_heisenberg_continuous_transition_v2.pdf']
We prove that spontaneous magnetization vanishes continuously at the onset of order in the nearest-neighbor classical XY and Heisenberg ferromagnets on Z^d for every d &gt;= 3. At and below the critical inverse temperature there is a unique translation-invariant Gibbs state. It is extremal among all Gibbs states and its spin correlation at distance r is O(r^{2-d}). Invariance under just d-1 linearly independent lattice translations suffices for uniqueness. We also obtain convergence for arbitrary boundary spins in a closed semicircle for XY and in the intersection of two fixed closed hemispheres with nonparallel normals for Heisenberg. Uniqueness among arbitrary Gibbs states at criticality remains open. The proof orders absolute spin projections by coupling their conditional quantiles. A random-current argument in a stationary environment then rules out order of the embedded Ising signs. A local sampling rule from independent labels gives the result with fewer translation symmetries.Lean 4 source: https://github.com/david44hello/paper_xy_heisenberg_continuous_transition/tree/main/leanThis work was done with the assistance of AI tools under the author's supervision and steer; the author takes full responsibility for all contents (with machine-checked Lean 4 proofs linked where applicable).
## 23849842 Exponential decay of charged correlations at all temperatures in two-dimensional lattice sigma models with non-Abelian symmetry ['expdecay.pdf']

Let $K$ be a compact connected semisimple Lie group acting on a compact manifold $M$ with an invariant probability measure. For nearest-neighbour lattice models on $\Z^2$ whose pair interactions are smooth $K$-invariant functions on $M\times M$, possibly different on different edges, with couplings of either sign bounded by $\beta$, we prove that correlations of $K$-charged observables decay exponentially for every $\beta&lt;\infty$. The correlation length is at most $\exp\bigl(4\pi\kappa_2\beta/\Gamma_K+C\sqrt{\beta\log\beta}\bigr)$, where $\kappa_2$ bounds the second derivatives of the interactions along the action and $\Gamma_K&gt;0$ is a constant determined by the Lie bracket, at least
[... 2859 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:01:01

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"
mkdir -p dl/z25684615 dl/z23849842 dl/z25649118
curl -s -L -m 60 -A "$UA" -o dl/z25684615/p.pdf "https://zenodo.org/api/records/25684615/files/transfer_gap_2d_on_models_v1.pdf/content" &
curl -s -L -m 60 -A "$UA" -o dl/z23849842/p.pdf "https://zenodo.org/api/records/23849842/files/expdecay.pdf/content" &
curl -s -L -m 60 -A "$UA" -o dl/z25649118/p.pdf "https://zenodo.org/api/records/25649118/files/xy_heisenberg_continuous_transition_v2.pdf/content" &
wait
for d in z25684615 z23849842 z25649118; do pdftotext -layout dl/$d/p.pdf dl/$d/p.txt; echo "=== $d $(wc -l < dl/$d/p.txt)"; grep -n -i -E "unique|every gibbs|all gibbs|boundary condition|weak mixing|arbitrary boundary|periodic plane state" dl/$d/p.txt | cut -c1-230 | head -32; done

description:
Download the three nearby papers and search them for uniqueness statements
````

### TOOL RESULT  2026-12-30T18:01:03

````
[1]   Done                    curl -s -L -m 60 -A "$UA" -o dl/z25684615/p.pdf "https://zenodo.org/api/records/25684615/files/transfer_gap_2d_on_models_v1.pdf/content"
[2]-  Done                    curl -s -L -m 60 -A "$UA" -o dl/z23849842/p.pdf "https://zenodo.org/api/records/23849842/files/expdecay.pdf/content"
[3]+  Done                    curl -s -L -m 60 -A "$UA" -o dl/z25649118/p.pdf "https://zenodo.org/api/records/25649118/files/xy_heisenberg_continuous_transition_v2.pdf/content"
/bin/bash: line 13: pdftotext: command not found
/bin/bash: line 13: dl/z25684615/p.txt: No such file or directory
=== z25684615 
grep: dl/z25684615/p.txt: No such file or directory
/bin/bash: line 13: pdftotext: command not found
/bin/bash: line 13: dl/z23849842/p.txt: No such file or directory
=== z23849842 
grep: dl/z23849842/p.txt: No such file or directory
/bin/bash: line 13: pdftotext: command not found
/bin/bash: line 13: dl/z25649118/p.txt: No such file or directory
=== z25649118 
grep: dl/z25649118/p.txt: No such file or directory
````

### TOOL CALL Bash  2026-12-30T18:01:06

````
command:
cd /WORK/PC-8100084; ls -la dl | head -20; ls -la dl/z*/p.pdf; ls /TOOLS; which mutool pdftk gs qpdf
for P in /TOOLS/python3 python3; do for m in fitz pypdf PyPDF2 pdfminer pdfplumber; do $P -I -c "import $m" 2>/dev/null && echo $P $m; done; done
grep -n -i "pdf" notes.md | head; ls t | head -40

description:
Find an available PDF text extractor
````

### TOOL RESULT  2026-12-30T18:01:06

````
total 36
drwxrwxr-x 9 user user 4096 Dec 30 18:01 .
drwxrwxr-x 7 user user 4096 Dec 30 17:56 ..
drwxrwxr-x 2 user user 4096 Dec 30 17:25 a
drwxrwxr-x 2 user user 4096 Dec 30 17:57 eu
drwxrwxr-x 2 user user 4096 Dec 30 17:35 oai
drwxrwxr-x 2 user user 4096 Dec 30 17:30 z
drwxrwxr-x 2 user user 4096 Dec 30 18:01 z23849842
drwxrwxr-x 2 user user 4096 Dec 30 18:01 z25649118
drwxrwxr-x 2 user user 4096 Dec 30 18:01 z25684615
-rw-rw-r-- 1 user user 497719 Dec 30 18:01 dl/z23849842/p.pdf
-rw-rw-r-- 1 user user 539837 Dec 30 18:01 dl/z25649118/p.pdf
-rw-rw-r-- 1 user user 403743 Dec 30 18:01 dl/z25684615/p.pdf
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
/usr/bin/gs
5:Zenodo 25665867 (power decay of boundary effect on ONE spin, TV, any n>=2, open pdf for uniqueness remarks).
c1.log
c2.log
c3.log
c4.log
c5.log
c6.log
cnt.py
dc.txt
fix1.py
fix2.py
fix3.py
iss.txt
iss2.txt
iss3.txt
mc1.log
mc2.log
mc3.log
mc4.log
mc6.log
nish.txt
oai.txt
one.py
s11.c1.log
s11.c2.log
s11.c4.log
s11.c5.log
s12.c1.log
s12.c2.log
s12.c4.log
s12.c5.log
xyp.txt
z
````

## ASSISTANT  2026-12-30T18:01:07

Ghostscript can extract the text.

### TOOL CALL Bash  2026-12-30T18:01:09

````
command:
cd /WORK/PC-8100084
for d in z25684615 z23849842 z25649118; do gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/$d/p.txt dl/$d/p.pdf 2>/dev/null; echo "=== $d $(wc -l < dl/$d/p.txt)"; grep -n -i -E "unique|every gibbs|all gibbs|every infinite|weak mixing|arbitrary boundary|plane state|every boundary" dl/$d/p.txt | sed 's/  */ /g' | cut -c1-210 | head -30; done

description:
Extract text from the three papers and search for uniqueness statements
````

### TOOL RESULT  2026-12-30T18:01:12

````
=== z25684615 344
grep: dl/z25684615/p.txt: binary file matches
=== z23849842 1585
grep: dl/z23849842/p.txt: binary file matches
=== z25649118 1441
grep: dl/z25649118/p.txt: binary file matches
````

### TOOL CALL Bash  2026-12-30T18:01:15

````
command:
cd /WORK/PC-8100084
for d in z25684615 z23849842 z25649118; do echo "=== $d"; grep -a -n -i -E "unique|every gibbs|all gibbs|every infinite|weak mixing|arbitrary boundary|plane state|every boundary|limit state" dl/$d/p.txt | sed 's/  */ /g' | cut -c1-220 | head -28; done

description:
Search the extracted text for uniqueness statements
````

### TOOL RESULT  2026-12-30T18:01:15

````
=== z25684615
7: lattice at zero Ąeld, in its periodic plane state, we prove that for every N ≥ 3 and every positive
38: plane state obtained as a limit from even square tori (existence of a subsequential limit follows
49: spin symmetries to the limit). For N ≥ 3, µ is the unique translation-invariant Gibbs state by [1,
50: Theorems 1 and 2]. We make no uniqueness assertion for arbitrary boundary conditions.
88: zero-Ąeld, nearest-neighbor bilinear ferromagnet of unit spins on Z2 in its periodic plane state µ;
89: nothing here proves uniqueness under arbitrary boundary conditions, an exact factor of two for
237: Proof of Theorem 1.1. The Ąnite-graph bound (Theorem 2.1) passes to the periodic plane state
328: [3] S. Cao, X. Yu, and X. Li, Critical continuity and periodic KMS uniqueness for three- and higher-dimensional
=== z23849842
17: the couplings, and holds in every infinite-volume Gibbs state. It applies to the principal chiral
66: interactions, and it holds in every infinite-volume Gibbs state. The examples in Section 2.4 include
253: antiferromagnetic or random-sign couplings, and every boundary condition. For each realization
518: Definition 4.1. QS is the class of all pinned squares of side S with arbitrary boundary data,
=== z25649118
8: and below the critical inverse temperature there is a unique translation-invariant Gibbs state. It
9: is extremal among all Gibbs states and its spin correlation at distance r is O(r2−d). Invariance
10: under just d − 1 linearly independent lattice translations suffices for uniqueness. We also obtain
11: convergence for arbitrary boundary spins in a closed semicircle for XY and in the intersection of
12: two Ąxed closed hemispheres with nonparallel normals for Heisenberg. Uniqueness among arbitrary
70: in one direction. Uniqueness among stationary states does not by itself imply uniqueness with
89: limit from below. The resulting uniqueness passes to smaller absolute projections.
357: conditional distribution. This works for every Gibbs state, by disintegration and countability of
382: the sign speciĄcation has a unique Gibbs measure there. If a Gibbs state at β has amplitude law
458: Weprove uniqueness of the inĄnite cluster for the stationary law P itself. It need not be ergodic.
490: and Ix for the indicator that x lies in an inĄnite cluster. By uniqueness, stationarity and JensenŠs
518: Every Gibbs state lies between them. Moreover the plus magnetization is increasing in all cou-
522: 5. Uniqueness among stationary states
544: component along u. The sign speciĄcation for η along v therefore has a unique Gibbs measure
546: speciĄcation. Its unique measure is invariant under global sign reversal. This proves invariance of
553: every Ąxed coordinate has almost surely a unique conditional sign measure. By Proposition 3.1 any
598: signs of coordinate j have the unique Ising law determined by ♣Sj♣. In particular this kernel does
606: proves uniqueness among stationary Gibbs states. Their common law has zero vector mean. By
680: for the two-component model. In particular every Gibbs state of that model is invariant under
690: joint limit is stationary. Given a and the angles, the sign law is the unique law above, so the full
736: absolute coordinates are determined, and both sign kernels are unique. This proves the planar
764: coupling. Rotating gives the reference law for every absolute coordinate Ąeld under η, with a unique
773: coordinates given all amplitudes are independent and unique almost surely. Resampling one t
786: identity, keeping all signs Ąxed before integrating. Finite changes of the bonds preserve uniqueness
839: equality. This identiĄes the joint amplitudes and the unique sign kernels reconstruct the spins.
848: zero-Ąeld Ising speciĄcation with couplings β♣u · S ♣♣u · S ♣ has a unique Gibbs state. Equivalently
853: nonparallel regular axes suffice. In both models µβ is extremal among all Gibbs states.
856: is a transverse unit spi
[... 75 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:01:21

````
command:
cd /WORK/PC-8100084; S='s/  */ /g'
sed -n '34,52p;84,92p;318,330p' dl/z25684615/p.txt | sed "$S"; echo ------; grep -a -n -E "Theorem [12]\.|Theorem 2|Corollary|Heisenberg" dl/z23849842/p.txt | sed "$S" | cut -c1-200 | head -24; sed -n '205,300p' dl/z23849842/p.txt | sed "$S" | cut -c1-230; echo -----; sed -n '/^## Closest/,/^## What/p' out/README.md | cut -c1-900; sed -n '1,26p' out/sources.md | cut -c1-260

description:
Read the relevant theorem statements and our current list of closest results
````

### TOOL RESULT  2026-12-30T18:01:21

````
 
 exp β sx · sy , 0 < β < ∞,
 ⟨x,y⟩
 with each nearest-neighbor edge counted once and zero external Ąeld. Write µ for the periodic
 plane state obtained as a limit from even square tori (existence of a subsequential limit follows
 by compactness, and even square tori pass translation, reĆection, quarter-turn, and orthogonal
 2020 Mathematics Subject ClassiĄcation. Primary 82B20; Secondary 81T25, 60K35, 30C15.
 Key words and phrases. classical O(N) spin model, transfer operator, spectral gap, rotation-invariant sector, real
 stable polynomials, LeeŰYang theorem.
 1Public chronology (UTC; mathpreprints.org/NGXKM.SZPNB and timestamp proofs):
 • 2026-12-27, 11:30 UTC Ů v1: doi:10.5281/zenodo.25684615 (latest 25684614) · GitHub v1
 2Lean source link (when available):
 https://github.com/david44hello/paper_transfer_gap_2d_on_models/tree/main/lean
 1
 2 DAVEGOEL
 spin symmetries to the limit). For N ≥ 3, µ is the unique translation-invariant Gibbs state by [1,
 Theorems 1 and 2]. We make no uniqueness assertion for arbitrary boundary conditions.
 Write θ for reĆection across the time slice t = 0 and τ for forward translation of the support
 by one time step, acting on local functions of spins by replacing each spin s(t,u) with s(−t,u) and
 there is no eigenvector at that endpoint, and the bounds m ≤ m ≤ 2m apply to the
 spin inv spin
 invariant subspace I ∩ 1⊥ as a whole without asserting that any particular observable attains
 either endpoint. For the inĄnite-volume transfer-operator results (Theorem 1.1), we treat only the
 zero-Ąeld, nearest-neighbor bilinear ferromagnet of unit spins on Z2 in its periodic plane state µ;
 nothing here proves uniqueness under arbitrary boundary conditions, an exact factor of two for
 N−1
 general N, or claims for real projective spins RP or general nonlinear interactions.
 Relation to earlier work. For N = 3, [7, Propositions 4.1 and 4.3] already proves a quadratic
 vector representation and combining it with m =m ≤m ≤2m yields(1.1). □
 full spin inv spin
 Acknowledgments
 This work was done overwhelmingly by AI models, under authorŠs supervision and steer, variously
 using AnthropicŠs Claude, OpenAIŠs ChatGPT and GoogleŠs Gemini. The author assumes full
 responsibility for the correctness of this manuscript.
 References
 [1] S. Barez, Translation-invariant Gibbs states of the classical O(N) model, Hexagon 2612.07648v1 (2026).
 [2] P. Brändén, Polynomials with the half-plane property and matroid theory, Adv. Math. 216 (2007), 302Ű320,
 arXiv:math/0605678v4.
 [3] S. Cao, X. Yu, and X. Li, Critical continuity and periodic KMS uniqueness for three- and higher-dimensional
 quantum Heisenberg antiferromagnets, Hexagon 2612.09121v1 (2026).
 [4] I. DŠAmbrosio, Partition function zeros of ferromagnetic classical rotors with any number of components are
------
19: RPn−1 models, and to Heisenberg models with couplings of arbitrary sign; for the O(4) model the
42: Heisenberg model was listed as open in [1]. Two recent unrefereed manuscripts [15, 16] treat O(n)
54: In this paper we prove exponential decay in that generality. Theorem 2.1 states that for every
69: Grassmannian and RP models, Heisenberg models with couplings of arbitrary sign, and the
202: Corollary 2.2. Let ⟨·⟩ be an infinite-volume Gibbs measure on Z2 for interactions with (2.1)
216: bounded by Theorem 2.1 with H = 1 and distance at least r, and H is measurable with respect
218: Remark 2.3. For the O(4) model, 4πκ /Γ =πand(2.6)hastheformof[16, (3.1)]. Theorem 2.1
227: Heisenberg models with couplings of both signs and n ̸= 4, the strongest low-temperature bound
250: Example 2.8 (Heisenberg models with couplings of both signs). Let M = Sn−1, n ≥ 3, K =
251: SO(n)andΦ(s,s′) = s·s′. Theorem 2.1 applies to every coupling array with |b | ≤ β, for instance
261: with K-invariant interactions Φe(·,·;ω) satisfying (2.1) uniformly in ω. Theorem 2.1 applies to
1233: M =⌈B 0⌉ and s = R M . Given G, P a
[... 11016 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-30T18:01:26

````
query:
Barez "Translation-invariant Gibbs states of the classical O(N) model" Hexagon 2612.07648

mode:
extended
````

### TOOL CALL Bash  2026-12-30T18:01:30

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/hex
grep -a -n -i -E "hexagon|barez" dl/z25649118/p.txt | cut -c1-300 | head; grep -rn -i -E "hexagon|barez" notes_literature.md notes_statement.md notes_plan.md notes.md input/*.md 2>/dev/null | cut -c1-250 | head
i=0; for u in https://hexagon.org/abs/2612.07648 https://www.hexagon.org/abs/2612.07648v1 https://hexagonpreprints.org/abs/2612.07648 https://mathpreprints.org/abs/2612.07648 https://mathpreprints.org/NGXKM.SZPNB; do i=$((i+1)); curl -s -L -m 25 -A "$UA" -o dl/hex/$i.html -w "%{http_code} %{url_effective} %{size_download}\n" "$u"; grep -a -o -i "<title>[^<]*" dl/hex/$i.html | head -1; done
sed -n '40,75p;200,217p' dl/z23849842/p.txt | sed 's/  */ /g'; sed -n '160,200p' dl/z23849842/p.txt | sed 's/  */ /g'

description:
Look for the Barez preprint and read the exact theorem on charged decay
````

### TOOL RESULT  2026-12-30T18:01:31

````
Web search results for query: "Barez "Translation-invariant Gibbs states of the classical O(N) model" Hexagon 2612.07648"

Links: [{"title":"Translation-Invariant Gibbs States of Ising model: General Setting","url":"https://arxiv.org/pdf/1710.07608"},{"title":"Loop correlations in random wire models","url":"https://arxiv.org/pdf/1807.06564"},{"title":"On the Gibbs states of the noncritical Potts model on Z^2","url":"https://arxiv.org/pdf/1205.4659"},{"title":"Translation invariant Gibbs states for the Ising model","url":"https://arxiv.org/pdf/math/0409079"},{"title":"Low-Temperature Gibbs States on the $DF$ Line of the Blume--Emery--Griffiths Model","url":"https://arxiv.org/pdf/2612.15924"},{"title":"Parsimonious Description of Generalized Gibbs Measures : Decimation of the 2d-Ising Model","url":"https://arxiv.org/pdf/1303.2380"},{"title":"TRANSLATION INVARIANT GIBBS STATES FOR THE ISING MODEL T. BODINEAU Abstract. We","url":"https://web.ma.utexas.edu/mp_arc/c/04/04-263.pdf"},{"title":"On the Gibbs states of the noncritical Potts model on Z2","url":"https://www.unige.ch/%7Eduminil/publi/Gibbs_Potts.pdf"},{"title":"Translation Invariant Gibbs States of Ising model: General Setting Aran Raouﬁ","url":"https://www.ihes.fr/~/raoufi/papers/AmenableIsing.pdf"}]

I couldn't find the paper itself. None of the results is arXiv 2612.07648 or mentions a Barez paper on the classical O(N) model, and I didn't find anything about "Hexagon" in connection with it.

The closest results are related work on translation-invariant Gibbs states in other models:

- **Ising model, general setting:** A paper on amenable transitive graphs argues that the automorphism-invariant Gibbs states of the ferromagnetic Ising model are mixtures of the plus and minus states ([1-1]).
- **Ising model, low temperature:** Bodineau's work reports that, below the critical temperature on Z^d with finite-range interactions, the only extremal translation-invariant Gibbs states are the plus and minus states ([1-11]).
- **O(2) / XY model:** Pfister's characterization of translation-invariant Gibbs states for the O(2) spin model is cited in a random-wire paper ([2-1]). That is the nearest result I found to the O(N) question.
- **Potts model:** For the noncritical Potts model on Z², every Gibbs state is shown to be translation-invariant when β > β_c(q) ([8-11]).

The arXiv identifier 2612.07648 or the exact title may be wrong, so checking the arXiv listing directly, or searching by author name and the phrase "O(N) model," would be the next step.


````

### TOOL RESULT  2026-12-30T18:01:34

````
403 https://hexagon.org/abs/2612.07648 5499
<title>Attention Required! | Cloudflare
403 https://www.hexagon.org/abs/2612.07648v1 5498
<title>Attention Required! | Cloudflare
000 https://hexagonpreprints.org/abs/2612.07648 0
grep: dl/hex/3.html: No such file or directory
404 https://mathpreprints.org/abs/2612.07648 3568
<title>Record not found · MathPreprints
200 https://mathpreprints.org/NGXKM.SZPNB/ 15143
<title>One Spin Component Detects the Full Transfer Gap in the Square-Lattice O(N) Model for N ≥ 3 (NGXKM.SZPNB) · MathPreprints
 of the continuous symmetry [14, 7] and the algebraic upper bounds of McBryan and Spencer
 [13, 10], whose exponent is proportional to 1/β. Exponential decay at all temperatures for the
 Heisenberg model was listed as open in [1]. Two recent unrefereed manuscripts [15, 16] treat O(n)
 models. The first proves exponential decay at every temperature for the nearest-neighbour O(n)
 models, n ≥ 3, with nonnegative couplings; its decoupling step uses the sign-cluster representation
 [20, 4] and requires a spherical target and nonnegative couplings. The second proves sharp mass
 bounds for O(4). In the proof of its preliminary mixing estimate [16, Theorem 3.1] it shows,
 uniformly over couplings of either sign and fixed right twists, that charged correlations of the
 √
 O(4) model decay exponentially with correlation length at most exp(πβ +C βlogβ) [16, (3.1),
 (3.61)–(3.62)]. In [12] we proved, for every compact semisimple K and interactions as above, that
 charged correlations decay faster than any power, with the bound exp(−clogRloglogR).
 1
 2 DYLANZ.LIU
 In this paper we prove exponential decay in that generality. Theorem 2.1 states that for every
 β <∞thecorrelation of a charged observable supported on A with any observable supported at
 distance d from A, and with the boundary condition, is at most C|A|exp(−cd/s(β)), where
 4πκ p
 logs(β) = 2 β +C (1+β)log(2+β).
 Γ
 K
 Here κ bounds the second derivatives of the interactions along the action, (2.1), and Γ >0is
 2 K
 defined in (2.5) from the Lie bracket of k; it is at least (rankK/dimK)cK, where cK is the smallest
 eigenvalue of the Casimir operator of the adjoint representation. The estimate is uniform in the
 finite volume, in the boundary condition, in the couplings in [−β,β] and in the edge-dependent
 interactions, and it holds in every infinite-volume Gibbs state. The examples in Section 2.4 include
 the principal chiral models of all compact simple groups, the U(N) chiral models, the CPN−1,
 n−1
 Grassmannian and RP models, Heisenberg models with couplings of arbitrary sign, and the
 Higgs sector of two-dimensional gauge–Higgs models. For the O(4) model, with K = SU(2) acting
 on S3 by left multiplication, 4πκ2/ΓK = π, the one-loop value and the leading term of [16, (3.1)].
 For the principal chiral model of SU(3) the exponent is smaller than twice the one-loop value
 (Section 2.5).
 The proof follows [16, ➜3.1–3.10]. Its first part renormalizes the stiffness, the second derivative
 of the free energy of a pinned square under a linear twist of its boundary data. A Gaussian
 With H =1 this says that a charged observable feels the boundary condition only through an
 exponentially small term. The bound (2.7) passes to limits:
 Corollary 2.2. Let ⟨·⟩ be an infinite-volume Gibbs measure on Z2 for interactions with (2.1)
 ′ ′
 and couplings in [−β,β]. Then (2.7) holds with dist(A,A ) in place of dist(A,A ∪P). The same
 holds for the Gibbs measure on a torus (Z/n Z) × (Z/n Z), with the torus distance, whenever
 1 2
 ′
 dist(A,A ) ≤ min(n ,n )/3.
 1 2
 ′
 Proof. Let r = dist(A,A )/2 and let D be the set of sites at distance less than r from A. Condi-
 tionally on the spins outside D, the law of the spins in D is a measure (2.2) on the subgraph of Z2
 spanned by D and its outer boundary, with the outer boundary pinned; on the torus the condition
 ′ 2
 on dist(A,A ) makes D and its outer boundary embe
[... 1610 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-30T18:01:40

````
query:
Hexagon preprint server mathematics 2612.07648 Barez O(N) model translation-invariant Gibbs states unique N≥3 two dimensions

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T18:01:41

````
query:
December 2026 preprint two-dimensional classical Heisenberg O(N) model unique Gibbs measure all boundary conditions "translation-invariant" removed, uniqueness among all Gibbs states every temperature N≥3

mode:
extended
````

### TOOL CALL Bash  2026-12-30T18:01:44

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"
grep -a -o -i -E 'href="[^"]*"' dl/hex/5.html | sort -u | head -40
curl -s -L -m 25 -A "$UA" -o dl/hex/mp.html -w "%{http_code} %{url_effective}\n" "https://mathpreprints.org/"
grep -a -o -i -E '(action|href)="[^"]*(search|list|browse|api|recent)[^"]*"' dl/hex/mp.html | sort -u | head -20
[search in private setup files]

description:
Look for a search page on MathPreprints and any notes on the Hexagon server
````

### TOOL RESULT  2026-12-30T18:01:45

````
Web search results for query: "Hexagon preprint server mathematics 2612.07648 Barez O(N) model translation-invariant Gibbs states unique N≥3 two dimensions"

Links: [{"title":"export.arxiv.org","url":"https://export.arxiv.org/pdf/2412.12333"},{"title":"mason.gmu.edu","url":"https://mason.gmu.edu/~bschwei/Hadwiger.pdf"},{"title":"Planar percolation and the loop O(n) model","url":"https://arxiv.org/pdf/2508.20917"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2001.11977v1"},{"title":"Regularity theory for lattice based harmonic maps and low temperature Gibbs measures of the spin-$O(N)$ model","url":"https://arxiv.org/pdf/2610.16833"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2412.12333v2"},{"title":"Gibbs measure structure FK","url":"https://homeweb.unifr.ch/manolesc/Pub/publications/Gibbs measure structure FK.pdf"},{"title":"Uniqueness of Infinite Homogeneous Clusters in 1-2 Model","url":"https://arxiv.org/pdf/1210.3525"},{"title":"Universal rotational invariance of two-point functions in cubic lattice models: Ising, Potts and $O(N)$","url":"https://arxiv.org/pdf/2611.35889"},{"title":"Macroscopic loops in the loop O(n) model via the XOR trick","url":"https://arxiv.org/pdf/2001.11977"}]

I couldn't find the paper you asked about. The search didn't return arXiv 2612.07648 or any "Hexagon" preprint server, so I can't confirm its title, authors, or claims.

The closest result is arXiv 2610.16833, on low-temperature Gibbs measures of the spin-O(N) model. It says the uniqueness of Gibbs states is out of reach at the moment without Griffith's second inequality (even under the assumption of translation invariance). That suggests uniqueness for translation-invariant O(N) Gibbs states was still open in that work, though it doesn't address 2612.07648 directly.

Other results were about loop O(n) models, hexagonal-lattice Gibbs measures, and Hadwiger-type Markov fields, none of which address the N≥3 two-dimensional uniqueness question.

To find the paper, try searching its arXiv listing directly or its exact title, if you have one.


````

### TOOL RESULT  2026-12-30T18:01:48

````
Web search results for query: "December 2026 preprint two-dimensional classical Heisenberg O(N) model unique Gibbs measure all boundary conditions "translation-invariant" removed, uniqueness among all Gibbs states every temperature N≥3"

Links: [{"title":"Small perturbations of the 2d classical Heisenberg model","url":"https://arxiv.org/pdf/2610.16824"},{"title":"Regularity theory for lattice based harmonic maps and low temperature Gibbs measures of the spin-O(N) model","url":"https://arxiv.org/pdf/2610.16833"},{"title":"The massive phase of the two-dimensional Heisenberg model","url":"https://arxiv.org/pdf/2611.01532"},{"title":"Gibbs Measures for Long-Range Ising Models","url":"https://arxiv.org/pdf/1911.01860"},{"title":"1Introduction","url":"https://arxiv.org/html/hep-lat/0209166.pdf"},{"title":"Structure of Gibbs measures for planar FK-percolation and Potts models","url":"https://arxiv.org/pdf/2106.02403"},{"title":"Decimations for Two-dimensional Ising and Rotator Models I","url":"https://arxiv.org/pdf/2105.07950"},{"title":"Upper bound on correlations for two-dimensional O(N)-symmetric models","url":"https://www.unige.ch/~velenik/papers/slides-GV13.pdf"},{"title":"SciPost Submission: The classical two-dimensional Heisenber…","url":"https://scipost.org/submissions/2106.06310v2/"}]

I ran one search and did not find a preprint that proves what you described. No result shows uniqueness of the Gibbs measure for the 2D classical Heisenberg or O(N) model (N≥3) at every temperature, with all boundary conditions removed.

- **Closest match (low temperature only):** arXiv 2610.16833, "Regularity theory for lattice based harmonic maps and low temperature Gibbs measures of the spin-O(N) model," is a 2026 preprint. Its results are uniform over boundary conditions and cover d = 2, N ≥ 3. It is framed as a low-temperature regularity result, taking T toward 0, and it describes the structure of all infinite-volume Gibbs measures rather than proving a single one. As T ↘0, it obtains a local regularity theory for all infinite volume Spin O(N) Gibbs measures, at least when d = 2 and N ≥3. I did not see a uniqueness theorem in the snippets.
- **Open-problem context:** arXiv 2610.16824, "Small perturbations of the 2d classical Heisenberg model," says it is not known whether a unique limit exists as Λ ↗Z2, so "classical Heisenberg model on Z2" refers to any subsequential limit. Its main result concerns power-law decay of correlations for small perturbations, not uniqueness.
- **Related but not a full answer:** arXiv 2611.01532, "The massive phase of the two-dimensional Heisenberg model," works mostly with free boundary conditions. Its authors say that neither is uniqueness of the Gibbs measure beyond the vanishing of odd observables covered. This suggests uniqueness is not established there.
- **Older background:** a 2002 paper (hep-lat/0209166) shows a unique O(N)-invariant Gibbs state for 1≤D≤2 with free boundary conditions. That is a different model, a non-translation-invariant one-dimensional reformulation, so it does not settle the lattice Heisenberg question.

Next step: search arXiv directly for the 2610.16833 abstract to check whether it claims uniqueness at all temperatures, since the snippets only show low-temperature results.


````

### TOOL RESULT  2026-12-30T18:01:49

````
href="#main-content"
href="#versions"
href="../"
href="../assets/favicon.svg"
href="../assets/style.css?v=97e7b35f"
href="../u/davegoel/"
href="../u/davegoel/?subject=Mathematics"
href="../u/davegoel/lean/single-spin-component-full-transfer-gap-2d-on-model/"
href="./mv1/"
href="./mv1/#verify"
href="./proofs/v1/SHA256SUMS.txt"
href="./proofs/v1/transfer_gap_2d_on_models_v1.pdf.ots"
href="./proofs/v1/transfer_gap_2d_on_models_v1.pdf.tsr"
href="./v1.pdf"
href="https://doi.org/10.5281/zenodo.25684614"
href="https://github.com/david44hello/paper_transfer_gap_2d_on_models"
href="https://github.com/david44hello/paper_transfer_gap_2d_on_models/tree/main/lean"
href="https://github.com/david44hello/paper_transfer_gap_2d_on_models/tree/v1"
href="https://hexagonmath.org/2612.10136"
href="https://mathpreprints.org/NGXKM.SZPNB"
href="https://mathpreprints.org/NGXKM.SZPNB/"
href="https://orcid.org/0009-0008-7568-1943"
href="https://zenodo.org/records/25684615"
200 https://mathpreprints.org/
href="https://worldresearchstate.com/research/"
href="https://worldresearchstate.com/research/text/"
````

## ASSISTANT  2026-12-30T18:01:50

Hexagon is at hexagonmath.org. I'll open the paper there.

### TOOL CALL Bash  2026-12-30T18:01:53

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/barez
curl -s -L -m 30 -A "$UA" -o dl/barez/abs.html -w "%{http_code} %{url_effective} %{size_download}\n" https://hexagonmath.org/2612.07648
curl -s -L -m 30 -A "$UA" -o dl/barez/home.html -w "%{http_code} %{url_effective} %{size_download}\n" https://hexagonmath.org/
curl -s -m 20 -A "$UA" https://hexagonmath.org/robots.txt | head -20
python3 -I -c "
import re,html,sys
s=open(sys.argv[1],errors='ignore').read()
print(sorted(set(re.findall(r'href=\"([^\"]*)\"',s)))[:40])
s=re.sub(r'<(script|style).*?</\1>','',s,flags=re.S);s=html.unescape(re.sub(r'<[^>]+>',' ',s));print(re.sub(r'\s+',' ',s)[:3500])" dl/barez/abs.html
grep -o -i -E '(action|href)="[^"]*(search|list|api|browse)[^"]*"' dl/barez/home.html | sort -u | head

description:
Open the Barez preprint page on Hexagon
````

### TOOL RESULT  2026-12-30T18:01:57

````
200 https://hexagonmath.org/2612.07648 63835
200 https://hexagonmath.org/ 185036
User-Agent: *
Allow: /
Disallow: /account
Disallow: /admin
Disallow: /moderate
Disallow: /submit
Disallow: /search
Disallow: /api/query
Disallow: /api/admin
Disallow: /api/moderate
Disallow: /api/v1/submissions

Host: https://hexagonmath.org
Sitemap: https://hexagonmath.org/sitemap.xml
['#bibliography', '#history', '#main-content', '#overview', '/', '/2612.07648v1', '/_next/static/chunks/BQ3GtL8p.js', '/_next/static/chunks/C6uMXBTr.js', '/_next/static/chunks/CYsDl51n.js', '/_next/static/chunks/DhYs2oOV.js', '/_next/static/chunks/DwLNApDI.js', '/_next/static/chunks/G3TaynIF.js', '/_next/static/chunks/hGCo--Mx.js', '/_next/static/chunks/kxWCbdiu.js', '/_next/static/css/BXXXT0BQ.css', '/about', '/access?next=%2F', '/api/bibtex/2612.07648v1', '/api/v1', '/favicon-192.png', '/favicon-dark.svg', '/favicon-light.svg', '/favicon-neutral.svg', '/favicon.ico', '/favicon.png', '/feeds', '/guidelines', '/pdf/2612.07648v1', '/report', '/report?identifier=2612.07648&amp;path=%2F2612.07648v1', '/search?advanced=1&amp;msc=60K35', '/search?advanced=1&amp;msc=82B20', '/search?advanced=1&amp;msc=82B26', '/search?subject=math-ph', '/search?tag=Classical+O%28N%29+model', '/src/2612.07648v1', '/src/2612.07648v1/files', '/submit', '/users/user_[id]', '/who']
 Translation-Invariant Gibbs States of the Classical O(N) Model · Hexagon Skip to main content HEXAGON beta Submit Guidelines About Who we are Sign in Physics / math-ph — Mathematical Physics / hexagon: 2612.07648 v 1 Translation-Invariant Gibbs States of the Classical O(N) Model Primarily AI-generated text Human understanding: no parts math-ph — Mathematical Physics Contributed by Sayed Barez ↗ Version 1 / Dec 25, 2026 / CC BY 4.0 Overview References 5 History View PDF Download source Browse source files versions 1 Abstract We classify the translation-invariant zero-field Gibbs states of the nearest-neighbor ferromagnetic O ( N ) O(N) O ( N ) model on Z d \mathbb Z^d Z d for N ≥ 2 N\ge2 N ≥ 2 , d ≥ 1 d\ge1 d ≥ 1 and 0 < β < ∞ 0<\beta<\infty 0 < β < ∞ , using the finite-graph Lee–Yang theorem of D'Ambrosio. At zero spontaneous magnetization there is a unique translation-invariant state. At positive magnetization m m m , each unit vector u u u determines a unique state with mean m u mu m u , and every translation-invariant state is a unique mixture of these states. The same classification holds under invariance by a finite-index sublattice. The proof recovers a Gibbs law from two adjacent layers, uses transverse fields to determine the length of the mean in every ergodic component, and separates higher moments with sparse local fields. The zero-field pressure is differentiable in β \beta β , and the spontaneous magnetization is continuous at every positive finite inverse temperature. References R. M. Burton and M. Keane, Density and uniqueness in percolation (https://doi.org/10.1007/BF01217735), Comm. Math. Phys. 121 (1989), 501--505. DOI I. D'Ambrosio, Partition function zeros of ferromagnetic classical rotors with any number of components are purely imaginary (https://hexagonmath.org/pdf/2612.05780v2#page=2), Hexagon 2612.05780v2 (2026), Theorems 1.1--1.2. link J. Fröhlich, B. Simon and T. Spencer, Infrared bounds, phase transitions and continuous symmetry breaking (https://doi.org/10.1007/BF01608557), Comm. Math. Phys. 50 (1976), 79--95. DOI C.-E. Pfister, On the symmetry of the Gibbs states in two-dimensional lattice systems (https://doi.org/10.1007/BF01942060), Comm. Math. Phys. 79 (1981), 181--188. DOI C.-E. Pfister, Translation invariant equilibrium states of ferromagnetic Abelian lattice systems (https://doi.org/10.1007/BF01212175), Comm. Math. Phys. 86 (1982), 375--390. DOI Version history v 1 · 16 pages Submitted by Sayed Barez Initial deposit Current Dec 25, 2026 Identifiers and rights Hexagon hexagon: 2612.07648 v 1 DOI Not assigned ORCID 0009-0006-2883-7373 Version 1 / current License CC BY 4.0 @misc{hex
[... 714 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:02:07

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/hexlist
for p in list feeds api/v1 sitemap.xml pdf/2612.07648v1; do f=$(echo $p | tr '/' '_'); curl -s -L -m 40 -A "$UA" -o dl/hexlist/$f -w "%{http_code} %{url_effective} %{size_download} %{content_type}\n" https://hexagonmath.org/$p; done
grep -o -E 'href="/list[^"]*"|href="/feeds?[^"]*"|href="[^"]*(rss|atom)[^"]*"' dl/hexlist/list dl/hexlist/feeds | sort -u | head -50
head -c 1500 dl/hexlist/api_v1; echo; grep -o "<loc>[^<]*" dl/hexlist/sitemap.xml | wc -l; grep -o "<loc>[^<]*" dl/hexlist/sitemap.xml | head -5
gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/hexlist/barez.txt dl/hexlist/pdf_2612.07648v1 2>/dev/null; grep -a -n -i -E "Theorem [0-9]|boundary condition|all gibbs|non-?translation|not translation|differentiable|d ?= ?2|two-dimensional" dl/hexlist/barez.txt | sed 's/  */ /g' | cut -c1-220 | head -40

description:
Fetch Hexagon's open listings and the Barez PDF, then search it
````

### TOOL RESULT  2026-12-30T18:02:10

````
200 https://hexagonmath.org/list 14536 text/html; charset=utf-8
200 https://hexagonmath.org/feeds 30966 text/html; charset=utf-8
200 https://hexagonmath.org/api/v1 776 application/json
200 https://hexagonmath.org/sitemap.xml 632 application/xml; charset=utf-8
200 https://hexagonmath.org/pdf/2612.07648v1 384835 application/pdf
dl/hexlist/feeds:href="/feeds"
dl/hexlist/feeds:href="/rss/all"
dl/hexlist/feeds:href="/rss/cs"
dl/hexlist/feeds:href="/rss/cs.AI"
dl/hexlist/feeds:href="/rss/cs.CC"
dl/hexlist/feeds:href="/rss/cs.CG"
dl/hexlist/feeds:href="/rss/cs.DM"
dl/hexlist/feeds:href="/rss/cs.DS"
dl/hexlist/feeds:href="/rss/cs.FL"
dl/hexlist/feeds:href="/rss/cs.GT"
dl/hexlist/feeds:href="/rss/cs.IT"
dl/hexlist/feeds:href="/rss/cs.LO"
dl/hexlist/feeds:href="/rss/cs.MS"
dl/hexlist/feeds:href="/rss/cs.NA"
dl/hexlist/feeds:href="/rss/cs.SC"
dl/hexlist/feeds:href="/rss/math"
dl/hexlist/feeds:href="/rss/math-ph"
dl/hexlist/feeds:href="/rss/math.AC"
dl/hexlist/feeds:href="/rss/math.AG"
dl/hexlist/feeds:href="/rss/math.AP"
dl/hexlist/feeds:href="/rss/math.AT"
dl/hexlist/feeds:href="/rss/math.CA"
dl/hexlist/feeds:href="/rss/math.CO"
dl/hexlist/feeds:href="/rss/math.CT"
dl/hexlist/feeds:href="/rss/math.CV"
dl/hexlist/feeds:href="/rss/math.DG"
dl/hexlist/feeds:href="/rss/math.DS"
dl/hexlist/feeds:href="/rss/math.FA"
dl/hexlist/feeds:href="/rss/math.GM"
dl/hexlist/feeds:href="/rss/math.GN"
dl/hexlist/feeds:href="/rss/math.GR"
dl/hexlist/feeds:href="/rss/math.GT"
dl/hexlist/feeds:href="/rss/math.HO"
dl/hexlist/feeds:href="/rss/math.IT"
dl/hexlist/feeds:href="/rss/math.KT"
dl/hexlist/feeds:href="/rss/math.LO"
dl/hexlist/feeds:href="/rss/math.MG"
dl/hexlist/feeds:href="/rss/math.NA"
dl/hexlist/feeds:href="/rss/math.NT"
dl/hexlist/feeds:href="/rss/math.OA"
dl/hexlist/feeds:href="/rss/math.OC"
dl/hexlist/feeds:href="/rss/math.PR"
dl/hexlist/feeds:href="/rss/math.QA"
dl/hexlist/feeds:href="/rss/math.RA"
dl/hexlist/feeds:href="/rss/math.RT"
dl/hexlist/feeds:href="/rss/math.SG"
dl/hexlist/feeds:href="/rss/math.SP"
dl/hexlist/feeds:href="/rss/math.ST"
dl/hexlist/feeds:href="/rss/physics"
dl/hexlist/feeds:href="/rss/quant-ph"
{"name":"Hexagon API","version":"v1","documentation":"https://hexagonmath.org/api/v1/openapi.json","works":"https://hexagonmath.org/api/v1/works","source_tree_template":"https://hexagonmath.org/api/v1/works/{identifier}/source","subjects":"https://hexagonmath.org/api/v1/subjects","msc":"https://hexagonmath.org/api/v1/msc","tags":"https://hexagonmath.org/api/v1/tags","bibtex_template":"https://hexagonmath.org/api/bibtex/{identifier}","arxiv_compatible_query":"https://hexagonmath.org/api/query","mcp":"https://hexagonmath.org/mcp","writes":"Authenticated browser sessions or account-issued submissions:write bearer credentials may use the idempotent resumable submission API. Other API surfaces remain read-only.","submissions":"https://hexagonmath.org/api/v1/submissions"}
7
<loc>https://hexagonmath.org/sitemap/pages.xml
<loc>https://hexagonmath.org/sitemap/2609-0.xml
<loc>https://hexagonmath.org/sitemap/2610-0.xml
<loc>https://hexagonmath.org/sitemap/2611-0.xml
<loc>https://hexagonmath.org/sitemap/2612-0.xml
13: local Ąelds. The zero-Ąeld pressure is differentiable in β, and the spontaneous magnetization
34: Theorem 1 (ClassiĄcation). For the model (1) the following alternatives hold.
51: Theorem 2 (Thermodynamic consequences). One has m(β) = ∂+p(β,0). The zero-Ąeld pres-
53: sure p(β,0) is continuously differentiable in β and m(β) is continuous on (0,∞). For d ≤ 2, m
59: siĄcation yields differentiability. Our subject is the isotropic nearest-neighbor model. Theorem 1
468: Theorem 3. Every Γ-ergodic phase has mean of length m. In particular, every translation-
730: The derivatives converge uniformly, forcing g to be continuously differentiable in the interior of
735: Proof of Theorem 1. By Theorem 3 every phase has radius m. Proposition 8.2 identiĄes a unique
845: Completion of the proof of Theorem 2. The pressure identities fol
[... 134 more characters cut ...]
````

## ASSISTANT  2026-12-30T18:02:13

The public works API and the RSS feeds are allowed. I'll search those for competing results.

### TOOL CALL Bash  2026-12-30T18:02:20

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; cd dl/hexlist
curl -s -m 30 -A "$UA" https://hexagonmath.org/api/v1/openapi.json -o oa.json; python3 -I -c "
import json;d=json.load(open('oa.json'));g=d['paths'];print(list(g)[:20]);
for k in g:
  if k.endswith('works'): print([ (p.get('name'),p.get('schema',{}).get('maximum')) for p in g[k]['get'].get('parameters',[])])"
for r in math-ph math.PR; do curl -s -m 30 -A "$UA" https://hexagonmath.org/rss/$r -o rss_$r.xml; done
i=0; for q in 'Heisenberg' 'Gibbs' 'O(N)' 'boundary+condition' 'sigma+model' 'spin'; do i=$((i+1)); curl -s -m 30 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q&limit=100" -o w$i.json; sleep 1; done
python3 -I - <<'E'
import json,re,glob,html
for f in sorted(glob.glob('rss_*.xml')):
    t=re.findall(r'<item>.*?</item>',open(f,errors='ignore').read(),flags=re.S); print(f,len(t))
seen={}
for f in sorted(glob.glob('w*.json')):
    try: d=json.load(open(f))
    except Exception as e: print(f,open(f,errors='ignore').read()[:150]); continue
    L=d if isinstance(d,list) else next((v for v in d.values() if isinstance(v,list)),[])
    print(f,len(L),{k:v for k,v in d.items() if not isinstance(v,(list,dict))} if isinstance(d,dict) else '')
    for h in L: seen[str(h.get('identifier') or h.get('id'))]=(h.get('title'),str(h.get('abstract','')))
K=re.compile(r'heisenberg|o\(n\)|o\(3\)|rotor|sigma model|classical spin|n-vector|gibbs (state|measure)|spin model',re.I)
for f in glob.glob('rss_*.xml'):
    for it in re.findall(r'<item>.*?</item>',open(f,errors='ignore').read(),flags=re.S):
        T=html.unescape(re.search(r'<title>(.*?)</title>',it,re.S).group(1)); l=re.search(r'<link>(.*?)</link>',it,re.S).group(1)
        seen.setdefault(l.split('/')[-1],(T,html.unescape(it)))
n=0
for k,(t,a) in sorted(seen.items(),reverse=True):
    if K.search(t) or (K.search(a) and re.search('unique|boundary|mixing',a,re.I)): print(k,t[:130]); n+=1
print(n,'of',len(seen))
E

description:
Search Hexagon through its public API and feeds
````

### TOOL RESULT  2026-12-30T18:02:35

````
['/api/query', '/api/v1/works', '/api/v1/works/{identifier}', '/api/v1/works/{identifier}/source', '/api/v1/works/{identifier}/arxiv-id', '/api/v1/works/{identifier}/formalizations', '/api/v1/subjects', '/api/v1/msc', '/api/v1/tags', '/api/bibtex/{identifier}', '/api/v1/works/{identifier}/tags', '/api/v1/submissions', '/api/v1/submissions/{draftId}', '/api/v1/submissions/{draftId}/corrections', '/api/v1/submissions/{draftId}/revise', '/api/v1/submissions/{draftId}/uploads', '/api/v1/submissions/{draftId}/uploads/{uploadId}/parts/{partNumber}', '/api/v1/submissions/{draftId}/uploads/{uploadId}', '/api/v1/submissions/{draftId}/uploads/{uploadId}/complete', '/api/v1/submissions/{draftId}/uploads/{uploadId}/expand']
[('q', None), ('title', None), ('author', None), ('abstract', None), ('sponsor', None), ('identifier', None), ('tool', None), ('msc', None), ('subject', None), ('tag', None), ('text_origin', None), ('human_understanding', None), ('cursor', None), ('limit', None)]
rss_math-ph.xml 50
rss_math.PR.xml 50
w1.json 77 {}
w2.json 100 {}
w3.json 100 {}
w4.json 60 {}
w5.json 6 {}
w6.json 100 {}
2612.12298v1 An existence criterion for order-invariant measures on sprinkled causal sets in flat expanding universes
2612.12298 An existence criterion for order-invariant measures on sprinkled causal sets in flat expanding universes
2612.12251 Classification of small actions of $\mathrm{GL}_n(\mathbb{F}_q)$: a $q$-analogue of the Jordan–Liebeck theorem
2612.11969 A sharp lower bound for spin models on locally tree-like regular bipartite graphs
2612.11930v1 The ordering transition of the q-state cosine clock model on Z^2 lies at temperatures of order q^-2: explicit two-sided bounds
2612.11930 The ordering transition of the q-state cosine clock model on Z^2 lies at temperatures of order q^-2: explicit two-sided bounds
2612.11842v1 Ising comparison bounds for the ordered and disordered regimes of clock models on the square lattice
2612.11842 Ising comparison bounds for the ordered and disordered regimes of clock models on the square lattice
2612.11721 Spin waves and replica twists on cubic tori without reflection positivity
2612.11572 Interacting-Electron RKKY Néel Order and Thermal Phase Boundaries in a Half-Filled $\pi$-Flux Kondo–Hubbard Lattice
2612.11524 The Computational Power of Quantum Hidden Variables
2612.11514 An explicit intermediate massless phase of the q-state cosine clock model on Z^2 for every q >= 11
2612.11400 Noise on a subset of the sites: quantum spin systems that relax at a rate independent of their size
2612.11254 Exponential Decay in the Two-Dimensional Quantum Heisenberg Model at All Positive Temperatures
2612.10842 Horizontal approximation on stratified groups and bounded representatives on the Heisenberg group
2612.10780 Below Critical Mass, the 3D Quartic Quantum Field Allows Only Two Locally Normal Pure Phases
2612.10736 How the expansion of space shapes order-invariant and Gibbs measures on sprinkled causal sets
2612.10630 Regular $n$-gons can be squared with $n/4+o(n)$ pieces
2612.10564 Strict locality and Gibbs stationarity in fermion rings
2612.10556 Pair-local rigidity of generic quantum Gibbs states
2612.10136 One Spin Component Detects the Full Transfer Gap in the Square-Lattice O(N) Model for N ≥ 3
2612.09903 The Boundary Trace Determines the Interior Law of the 3D Quartic Quantum Field at Every Mass
2612.09795 Uniqueness of the zero-slope phase in the antiferroelectric six-vertex model
2612.09606 Weak-Field Chiral Spin Liquid in the Kitaev Honeycomb Model
2612.09605 The Simple-Cubic Spin-1/2 Heisenberg Ferromagnet: From Bloch's Law to Dyson's Two-Magnon Scattering Factor in the Static Spin Stif
2612.09387 A Normal Sequence Beyond Boolean Grammars: Square-Root Discrepancy on a Multitape Linear Bounded Automaton
2612.09317 Limits of commuting patterns in finite groups
2612.09121 Critical Continuity and Periodic KMS Uniqueness for Three- and Higher-Dimensional Quantum Heisenberg Antiferromagnets
2612.0911
[... 6135 more characters cut ...]
````

## ASSISTANT  2026-12-30T18:02:38

Most titles are unrelated. I'll read the abstracts that could overlap, plus the exact theorem in the Barez paper.

### TOOL CALL Bash  2026-12-30T18:02:42

````
command:
cd /WORK/PC-8100084/dl/hexlist
python3 -I - <<'E'
import json,glob,re
S={}
for f in glob.glob('w*.json'):
    d=json.load(open(f)); L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
    for h in L: S[str(h.get('identifier') or h.get('id'))]=h
for k in ['2612.09108','2612.11254','2612.09095','2612.05688','2612.06893','2612.11969']:
    h=next((v for q,v in S.items() if q.startswith(k)),None)
    if h: print('##',k,h['title'][:90],'\n',re.sub(r'\s+',' ',str(h.get('abstract')))[:1100])
print('--- any abstract: d=2 classical O(N) + uniqueness')
for q,h in S.items():
    a=h['title']+' '+str(h.get('abstract'))
    if re.search(r'every boundary|arbitrary boundary|all boundary|unique (infinite-volume )?gibbs|uniqueness of (the )?gibbs',a,re.I): print(q,h['title'][:110])
E
sed -n '30,66p' barez.txt | sed 's/  */ /g'

description:
Read the overlapping abstracts and the Barez theorems
````

### TOOL RESULT  2026-12-30T18:02:42

````
## 2612.09108 Lorentz-Cone Lee–Yang Theory and Critical Continuity for Classical $O(N)$ and Quantum $XY$ 
 Whether the spontaneous magnetization of a three-dimensional continuous-symmetry ferromagnet vanishes continuously at the onset of long-range order has remained open since the reflection-positivity infrared bounds of Fröhlich–Simon–Spencer (1976) and Dyson–Lieb–Simon (1978). We resolve this problem unconditionally in all dimensions $d \ge 3$ for nearest-neighbor and reflection-positive finite-range classical bilinear $O(N)$ ferromagnets satisfying the periodic infrared bound for every finite dimension $N \ge 2$ (both unit spheres $S^{N-1}$ and unbounded radial quartic $\phi^4_d$ spins within tempered states) and for nearest-neighbor quantum $XY$ ferromagnets of every finite spin $S \in \{\tfrac12, 1, \tfrac32, \dots\}$. Both classical and quantum models share a common round Lorentz-cone zero-free field domain replacing the classical diagonal $\ell^1$ Lee–Yang barrier with the optimal Euclidean operator-norm threshold $J_{xy}^1 \ge \|A_{xy}\|_{\mathrm{op}}$, admitting isotropic couplings together with unrestricted independent real transverse fields and time-ordered imaginary-time puls
## 2612.11254 Exponential Decay in the Two-Dimensional Quantum Heisenberg Model at All Positive Temperat 
 We prove exponential decay of spin correlations in the nearest-neighbor quantum Heisenberg model on the square lattice at every positive temperature. The estimate holds for both ferromagnetic and antiferromagnetic exchange and for every fixed finite spin. It is uniform in the volume and the imaginary-time separation. For arbitrary bounded signed couplings we first obtain decay faster than any power by constructing local operators on disjoint annuli that implement a spin rotation and have small conditional second moments. When the bond signs factor through vertex signs, a four-point inequality for ordered spin insertions and a rotation across a cut give exponential decay.
## 2612.09095 Non-Abelian Multi-Scale Annulus Orthogonality and Positive-Temperature Exponential Decay f 
 We prove unconditional positive-temperature exponential decay of correlations for two-dimensional and finite-thickness multilayer finite-range quantum Heisenberg ferromagnets and bipartite antiferromagnets at every inverse temperature $0<\beta<\infty$ and every finite spin $S\in\{\tfrac12,1,\tfrac32,\ldots\}$. A single exponential rate controls loop diameters in the positive spin-$S$ random-loop representation, spin--spin two-point functions, and arbitrary local non-trivial $SO(3)$-charged multi-point imaginary-time ordered correlations in free and compatible periodic Gibbs states, all subsequential interior thermodynamic limits, and receding aligned boundary-field or uniformly vanishing aligned bulk-field limits. For reflection-positive antiferromagnetic geometries, this uniform rate induces a strict spatial transfer-matrix mass gap $\|T|_{(1-\Pi_0)\mathcal H_{\mathrm{RP}}}\|\le e^{-c_\beta}<1$ on the entire rotationally charged subspace. The proof rests on a model-independent non-Abelian multi-scale annulus orthogonality engine---combining the non-Abelian current-commutator identit
## 2612.05688 The massive continuum limit of the two-dimensional O(4) sigma model 
 We give a conditional construction of the continuum limit of the nearest-neighbor $O(4)$ spin model on the square lattice. The assumptions include stated results and steps in the proofs of two unrefereed, AI-generated manuscripts released by OpenAI on the $O(4)$ renormalization group and the $O(3)$ continuum limit. In particular, we specify which parts of the renormalization group construction must remain valid under the modifications used here. As the inverse temperature $\beta$ tends to infinity through all real values, the spin field normalized by the susceptibility and the second-moment correlation length converges to a non-Gaussian field satisfying the Osterwalder--Schrader axioms. The correlation l
[... 6160 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:02:53

````
command:
cd /WORK/PC-8100084; grep -n -i -E "pressure|new here|new is|what is new|translation|charged|periodic" out/proof.md | cut -c1-420; echo; sed -n '/^\*Remark 12.6\|Remark 12.6/,$p' out/proof.md | cut -c1-2500; echo ----; sed -n '/^## Closest/,$p' out/README.md; python3 -I -c "
import json;r=json.load(open('out/summary.json'))
print(r['checker_note']);print(r['builds_on']);[print('-',n) for n in r['notes']];print(r['open_part'])"; grep -n -i pressure out/verify.py | head

description:
Locate all novelty statements in proof, README and summary.json
````

### TOOL RESULT  2026-12-30T18:02:53

````
21:1. There is exactly one infinite-volume Gibbs measure $\mu_\beta$ (DLR sense, translation invariance is not assumed). It is invariant under all lattice symmetries and under $O(N)$.
22:2. The free measures, the periodic measures on tori of side at least $2L+3$, and all measures $P^\zeta_L$ converge to $\mu_\beta$ on $B_{L/4}$ in total variation, with error at most $Ce^{-cL}$, uniformly in $\zeta$. In particular $|\langle s_0\rangle^\zeta_L|\le 2Ce^{-cL}$ for every $\zeta$.
24:4. The pressure is continuously differentiable in $\beta$ on $(0,\infty)$, with derivative $2\langle s_0\cdot s_{(1,0)}\rangle_{\mu_\beta}$.
248:*1 and 2.* Let $\mu$ be a Gibbs measure (one exists by compactness). By the DLR equation $\mu|_{B_L}$ is a mixture of $P^\zeta_L$. So $\|\mu|_{B_{L/4}}-P^f_L|_{B_{L/4}}\|\le Ce^{-cL}$. Two Gibbs measures agree on every $B_{L/4}$ up to $2Ce^{-cL}$. Since this holds for all larger $L$ and restriction does not increase the distance, they are equal. Lattice symmetries and $O(N)$ map Gibbs measures to Gibbs measures, 
250:*4.* Let $q_L(\beta)=|B_L|^{-1}\log Z^f_L(\beta)$. Then $q_L'(\beta)=|B_L|^{-1}\sum_{xy}\langle s_x\cdot s_y\rangle^f_L$ over the edges of $B_L$. For an edge $xy$ with $B_h(x)\subset B_L$ and $h \ge 4$, the free measure given the spins outside $B_h(x)$ is a mixture of translates of $P_h^\zeta$, so $|\langle s_x\cdot s_y\rangle^f_L-\langle s_x\cdot s_y\rangle_{\mu_\beta}|\le4Ce^{-ch}$. The edges closer than $h$ to
258:5. **What is not claimed.** No rate and no dependence of $C,c$ on $\beta$. Nothing about the continuum limit $\beta\to\infty$, the mass, or the reconstruction of a quantum field theory. No analyticity of the pressure.
259:6. **Relation to the block.** The block asks for the continuum limit and for a verification of its proof. This text does neither. The construction there takes the periodic thermodynamic state at each large $\beta$ and has its own proof that this state exists, so our result closes no gap in it. What it adds is a lattice fact next to the first limit: the periodic state is the only Gibbs measure, and any other seque
260:7. **Closest earlier results.** (DHY) Theorem 1.1 has free and constant boundaries and the spin only. Its Remark 1.3 says that it is natural to expect (1.3) for all boundary conditions, "but it does not seem to be that immediate". Theorem C.2 gives this for $N=3,4$. OpenAI's paper on the O(4) model (23 September 2026, Corollary 1.2) has all observables for the periodic state and says that "no assertion about ever

----
## Closest earlier results

- Ding, Huang, Yang, arXiv:2611.04908, Theorem 1.1: free boundary and constant boundary, spin observable only. Remark 1.3 says it is natural to expect the bound for all boundary conditions, "but it does not seem to be that immediate". Theorem C gives this for N = 3 and 4.
- OpenAI, O(4) mass bounds (23 September 2026), Corollary 1.2: all observables for the periodic O(4) state. The paper says that "no assertion about every nonperiodic Gibbs state is included".
- Zenodo 24101645: one-point decay for all pinned boundaries, n at least 4, conditional on one estimate, no uniqueness.
- arXiv:2610.16833 calls uniqueness at all temperatures conjectured and still open. arXiv:2611.01532 says that uniqueness is not covered there.

New here: even observables under arbitrary boundaries, uniqueness of the Gibbs measure, and arbitrary boundaries for N = 3.

## What stays open

- The rest of the block: the continuum limit, its four-point function, the OS axioms and the gap are not touched.
- N at least 5. The proof needs a correlation inequality for a layer with three or more components.
- Explicit constants or rates. They depend on $\beta$ and are not computed.
- Both inputs are theorems from 2026 that are not refereed as far as we know. We did not run the public Lean proof of the first one.
The theorems are proved in proof.md. verify.py tests the inequalities behind the proof on small systems by quadrature and transfer matrice
[... 1441 more characters cut ...]
````

## ASSISTANT  2026-12-30T18:02:58

Now I'll narrow every one of these statements, and finish `summary.json`, the log and the notes.

### TOOL CALL Bash  2026-12-30T18:03:31

````
command:
cd /WORK/PC-8100084; cp out/proof.md t/proof_before4.md
cat > t/fix4.py <<'E'
import json,re,subprocess
t=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
P='out/proof.md'; s=open(P).read()
i=s.index("7. **Closest earlier results.**"); print("OLD 7:",s[i:][:1800]); 
new7="""7. **Closest earlier results and what is new.** All of the 2026 texts below are unrefereed as far as we know. We read their statements and did not check their proofs.
   - *Translation-invariant states.* Barez (Hexagon 2612.07648, 25 December 2026, Theorems 1 and 2) proves for every $N\\ge2$ and $d\\le2$ that there is exactly one translation-invariant Gibbs state, and that the pressure is continuously differentiable in $\\beta$. He or she uses a Lee-Yang theorem and no decay theorem. So C.4 is known, and so is C.1 restricted to translation-invariant states. The paper says that its Theorem 1 "leaves open the possibility of nonperiodic Gibbs states" and that it gives no exponential decay estimate.
   - *Charged observables.* Liu (Zenodo 23849842, 1 October 2026, Theorem 2.1 and Example 2.8) proves for all $N\\ge3$ and couplings of both signs that observables with mean zero under rotations decay exponentially, uniformly in the boundary condition. So the bound $|\\langle s_0\\rangle^\\zeta_L|\\le2Ce^{-cL}$ in C.2 is known. Rotation-invariant observables such as the bond energy, and the law of the spins, are not covered there. Its free-boundary case has the same form as (D).
   - *Periodic state.* OpenAI's paper on the O(4) model (23 September 2026, Corollary 1.2) has all observables for the periodic state and says that "no assertion about every nonperiodic Gibbs state is included". Goel (Zenodo 25684615, 27 December 2026) proves for all $N\\ge3$ that the full transfer gap of the periodic state equals the spin mass, and says "We make no uniqueness assertion for arbitrary boundary conditions".
   - *Free and constant boundaries.* (DHY) Theorem 1.1 is about the spin only. Its Remark 1.3 says that it is natural to expect (1.3) for all boundary conditions, "but it does not seem to be that immediate".
   - *New here,* given (D) or (DHY): total variation bounds for the law of all spins under every boundary condition, so also for rotation-invariant observables (Theorems A and B), uniqueness among all Gibbs measures without translation invariance (C.1), and covariance decay for all bounded local observables that is uniform in the boundary condition (C.3).
"""
j=s.find("\n8. **",i); tail=s[j+1:] if j>0 else ''
k=s.find("\n## ",i); 
if j<0 and k>0: tail=s[k+1:]
s=s[:i]+new7.replace("He or she uses","The proof uses")+("\n"+tail if tail else '')
a="with derivative $2\\langle s_0\\cdot s_{(1,0)}\\rangle_{\\mu_\\beta}$."
assert s.count(a)==1; s=s.replace(a,a+" (This part is not new, see Remark 12.7.)")
open(P,'w').write(s)
R='out/README.md'; s=open(R).read()
i=s.index("- Ding, Huang, Yang, arXiv:2611.04908"); j=s.index("## What stays open")
s=s[:i]+"""- S. Barez, Hexagon 2612.07648 (25 December 2026), Theorems 1 and 2: for every N at least 2 in two dimensions there is exactly one translation-invariant Gibbs state, and the pressure is continuously differentiable. The paper says that this "leaves open the possibility of nonperiodic Gibbs states", and it gives no exponential decay.
- D. Z. Liu, Zenodo 23849842 (1 October 2026), Theorem 2.1: for N at least 3, observables with mean zero under rotations decay exponentially, uniformly in the boundary condition. Rotation-invariant observables such as the bond energy are not covered.
- D. Goel, Zenodo 25684615 (27 December 2026): full transfer gap of the periodic state for N at least 3, with "no uniqueness assertion for arbitrary boundary conditions".
- Ding, Huang, Yang, arXiv:2611.04908, Theorem 1.1: free boundary and constant boundary, spin observable only. Remark 1.3 says it is natural to expect the bound for all boundary conditions, "but it does not seem to be that immediate".
- OpenAI, O(4) mass bounds (23 September 2026), Corollary 1.2: all observables for the periodic O(4) state. The paper says that "no assertion about every nonperiodic Gibbs state is included".
- Zenodo 24101645: one-point decay for all pinned boundaries, n at least 4, conditional on one estimate, no uniqueness.
- arXiv:2610.16833 calls uniqueness at all temperatures conjectured and still open. arXiv:2611.01532 says that uniqueness is not covered there.

All of these are unrefereed as far as we know.

New here: uniqueness among all Gibbs measures (not only translation-invariant ones), exponential total variation bounds for the law of all spins under every boundary condition, so also for rotation-invariant observables, and covariance decay uniform in the boundary condition. Not new: uniqueness among translation-invariant states, the smoothness of the pressure, and the decay of the mean spin under every boundary condition.

"""+s[j:]
a="pressure continuously differentiable in $\\beta$. Proved in `proof.md`."
assert s.count(a)==1; s=s.replace(a,"pressure continuously differentiable in $\\beta$ (this last part was already proved by Barez, see below). Proved in `proof.md`.")
open(R,'w').write(s)
Q='out/sources.md'; s=open(Q).read()
s=s.replace("\n\n13. M. Campbell","\n13. M. Campbell",1)
a="\nIn source 1 we also read Propositions"; assert s.count(a)==1
s=s.replace(a,"""16. S. Barez, *Translation-invariant Gibbs states of the classical O(N) model*, Hexagon 2612.07648v1, 25 December 2026. https://hexagonmath.org/2612.07648v1. Used: Theorems 1 and 2 and the paragraph after them (translation-invariant states, pressure, what stays open).
17. D. Z. Liu, *Exponential decay of charged correlations at all temperatures in two-dimensional lattice sigma models with non-Abelian symmetry*, 1 October 2026. https://zenodo.org/records/23849842. Used: Theorem 2.1, Corollary 2.2, Example 2.8 (every boundary condition, charged observables only).
18. D. Goel, *One spin component detects the full transfer gap in the square-lattice O(N) model for N >= 3*, 27 December 2026. https://zenodo.org/records/25684615. Used: introduction (periodic state, no claim on arbitrary boundaries).
19. *Continuous phase transition proven for classical XY and Heisenberg magnets in 3D and higher*. https://zenodo.org/records/25649118. Used: abstract only (three and more dimensions, translation-invariant states).
"""+a)
a="six web searches"; assert s.count(a)==1
s=s.replace("Zenodo (about 17 queries), six web searches, the public issues","Zenodo (about 21 queries), Hexagon (six queries to its public interface and two feeds, 492 records), seven web searches for prior work and two for the credits, the public issues")
s=s.replace("No proof of uniqueness for N = 3 or 4 was found.","No proof of uniqueness among all Gibbs measures for N = 3 or 4 was found. Uniqueness among translation-invariant states is known (source 16).")
open(Q,'w').write(s)
L='out/log.md'; s=open(L).read()
i=s.rindex("- "); s=s[:i]+f"""- 18:00 Zenodo search repeated, a final check before release. It showed three records that the first session had not used. 18:01 They were downloaded and their statements read.
- After 18:01: one of them cites a paper by Barez on Hexagon, a server that the first session had not searched. Paper opened, Hexagon listings searched. Result: uniqueness among translation-invariant states and the smoothness of the pressure were already public, and so was the decay of charged observables under every boundary condition. The first version of the README said that arbitrary boundaries for N = 3 were new. That was too wide and is corrected. The main statements (all Gibbs measures, all observables, all boundaries) were not found anywhere.
- {t} README.md, proof.md (Remark 12.7), sources.md and summary.json updated. Checker run again on the final files.
"""
open(L,'w').write(s)
r=json.load(open('out/summary.json'))
r['title']="Given 2026 decay theorems, the 2D Heisenberg model has one Gibbs state at every temperature, all boundaries"
assert len(r['title'])<=110
r['result']="""The result is conditional on one unrefereed theorem from 2026 for each N: the free-decay theorem of OpenAI (23 September 2026) for N = 3, and Theorem 1.1 of Ding, Huang and Yang (arXiv:2611.04908) for N = 4. Take the nearest-neighbour ferromagnetic O(N) model on the square lattice with unit spins, N = 3 or N = 4, at any finite $\\beta$. For every pattern of boundary spins outside the box $B_L$, also twisted or random ones, the law of all spins in $B_{L/4}$ is within $Ce^{-cL}$ of the free-boundary law in total variation, where $C,c>0$ depend on $\\beta$ only. For N = 3 the bound is uniform over all edge strengths in $[0,\\beta]$. Hence there is exactly one infinite-volume Gibbs measure at every temperature, without assuming translation invariance, and free, periodic and all fixed boundaries converge to it exponentially fast. Covariances of all bounded local observables, bond energies included, decay exponentially, uniformly in the boundary condition. Uniqueness among translation-invariant states (Barez, Hexagon 2612.07648) and decay of charged observables under every boundary condition (Zenodo 23849842) were already public, and the new part is all Gibbs measures and all observables. The result closes no gap in the O(3) continuum construction, and the continuum limit, N at least 5 and explicit rates stay open."""
r['open_part']="Block YM-R16 starts from the periodic thermodynamic state of the lattice O(3) model at each large beta. We show, given a 2026 decay theorem, that at every beta this state is the only Gibbs measure, whatever the boundary condition. The parts that the block lists (continuum limit, four-point function, OS axioms, gap, verification of its proof) are not settled."
r['sources']=[re.sub(r'^\d+\. ','',l).strip() for l in open(Q) if re.match(r'\d+\. ',l)]
N=[n for n in r['notes'] if not n.startswith(('Closest earlier','Also close'))]
k=next(q for q,n in enumerate(N) if n.startswith('Conditional'))+1
N[k:k]=["Closest earlier results: Barez, Hexagon 2612.07648 (one translation-invariant Gibbs state for all N at least 2 in two dimensions, C1 pressure, nonperiodic states left open). Liu, Zenodo 23849842, Theorem 2.1 (charged observables, every boundary condition, N at least 3). arXiv:2611.04908, Theorem 1.1 (free and constant boundaries, spin only).",
"New beyond them: uniqueness among all Gibbs measures, total variation bounds for the law of all spins under every boundary condition, rotation-invariant observables included. The C1 pressure in claim 3 is not new.",
"Also close: Goel, Zenodo 25684615, and OpenAI O(4) mass bounds, Corollary 1.2 (periodic state only), and Zenodo 24101645 (one-point function, n at least 4, conditional, no uniqueness).",
"Known ingredients, not claimed: Griffiths, Ginibre and Messager-Miracle-Sole-Pfister inequalities (Lemma 1), FKG of the moduli (Lemma 2, Campbell and Chayes 1998, Chayes 1998, arXiv:2611.04908 Theorem 2.14), wired comparison (Campbell and Chayes 1998). The papers of Ginibre (1970) and of Messager, Miracle-Sole and Pfister (1978) were not opened, their statements were read in later papers.",
"New lemmas as far as we know: the lower comparison with all outside moduli fixed (Lemma 3(b)), and the two-scale argument (Proposition 10 with Lemmas 11 and 12)."]
r['notes']=N; r['setup field']='[setup value]'; r['setup field']=''
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
print(len(r['title']),len(re.findall(r'[.](?= [A-Z]|$)',r['result'])),len(r['sources']))
E
python3 -I t/fix4.py
grep -n -i -E "monte|random\.default_rng|def " out/verify.py | cut -c1-110 | head -50; tail -5 out/proof.md | cut -c1-200

description:
Narrow the novelty statements in all deliverables
````

### TOOL RESULT  2026-12-30T18:03:31

````
OLD 7: 7. **Closest earlier results.** (DHY) Theorem 1.1 has free and constant boundaries and the spin only. Its Remark 1.3 says that it is natural to expect (1.3) for all boundary conditions, "but it does not seem to be that immediate". Theorem C.2 gives this for $N=3,4$. OpenAI's paper on the O(4) model (23 September 2026, Corollary 1.2) has all observables for the periodic state and says that "no assertion about every nonperiodic Gibbs state is included". Zenodo 24101645 has the decay of the one-point function for all pinned boundaries when $n\ge4$, conditional on one estimate, and says that it does not assert uniqueness. arXiv:2611.01532 and arXiv:2610.16833 name uniqueness as not covered or open. The correlation inequalities, the FKG property of the moduli and the wired comparison are known (credits in Sections 2 and 3). New here are the lower comparison with all outside moduli fixed (Lemma 3(b)), the gap bounds of Lemma 4, the two-scale argument, and through them the control of even observables under arbitrary boundaries, the uniqueness of the Gibbs measure, and $N=3$ with arbitrary boundaries.

107 8 19
15:def report(k, ok, text):
18:def note(s): print("   " + s, flush=True)
27:def xy_cycle(Jr, site):
41:def sign_mean(m):
52:def ratio_3b(rng):
75:def claim4(rng):
107:    worst['ratio_3b'] = ratio_3b(np.random.default_rng(7)); worst.update({k: MARG[k] for k in ('aligned_ga
114:def o3_states(na=10):
121:def cyc_marg(Ks, Ds):
130:def claim1(rng):
183:def claim2(rng):
227:    def __init__(s, m):
229:    def run(s, Jh, Jv, H):
232:        def up(vec, J):                                       # product of single-site 2x2 kernels
249:def claim5(rng):
260:        def coup(M, cutm):
262:        def logG(M, cutm):
286:def sphere_cycle(r):
289:def claim6():
334:# Claim 3 test: the final statement itself, Monte Carlo with frustrated boundaries (shares nothing with th
336:def mc(n, zeta, be, reps, sweeps, burn, rng):
354:def claim3(rng):
369:    rng = np.random.default_rng(20261230)
373:    report(3, claim3(rng), "Monte Carlo at beta=1: boundary effect visible at n=1, within noise at n=8. " 
   - *Translation-invariant states.* Barez (Hexagon 2612.07648, 25 December 2026, Theorems 1 and 2) proves for every $N\ge2$ and $d\le2$ that there is exactly one translation-invariant Gibbs state, an
   - *Charged observables.* Liu (Zenodo 23849842, 1 October 2026, Theorem 2.1 and Example 2.8) proves for all $N\ge3$ and couplings of both signs that observables with mean zero under rotations decay 
   - *Periodic state.* OpenAI's paper on the O(4) model (23 September 2026, Corollary 1.2) has all observables for the periodic state and says that "no assertion about every nonperiodic Gibbs state is
   - *Free and constant boundaries.* (DHY) Theorem 1.1 is about the spin only. Its Remark 1.3 says that it is natural to expect (1.3) for all boundary conditions, "but it does not seem to be that imme
   - *New here,* given (D) or (DHY): total variation bounds for the law of all spins under every boundary condition, so also for rotation-invariant observables (Theorems A and B), uniqueness among all
````

### TOOL CALL Bash  2026-12-30T18:03:33

````
command:
cd /WORK/PC-8100084/out; PY=/TOOLS/python3; python3 -I -c "import numpy" 2>/dev/null && PY=python3; OMP_NUM_THREADS=1 $PY -I verify.py > ../t/final.txt 2>&1; echo exit $?; diff ../t/final.txt check_output.txt | head -10; cp ../t/final.txt check_output.txt; grep -E "^CLAIM" check_output.txt | cut -c1-230; date -u

description:
Run the checker on the final files and save its output
````

### TOOL RESULT  2026-12-30T18:03:56

````
exit 0
9c9
< CLAIM 3: PASS  Monte Carlo at beta=1: boundary effect visible at n=1, within noise at n=8. The theorem itself rests on proof.md.  [18s]
---
> CLAIM 3: PASS  Monte Carlo at beta=1: boundary effect visible at n=1, within noise at n=8. The theorem itself rests on proof.md.  [19s]
11c11
< CLAIM 4: PASS  Lemma 3(b) and Lemma 4(a)-(c) hold on small random systems, and so do the classical inequalities of Lemma 1 (proof: proof.md).  [18s]
---
> CLAIM 4: PASS  Lemma 3(b) and Lemma 4(a)-(c) hold on small random systems, and so do the classical inequalities of Lemma 1 (proof: proof.md).  [19s]
13c13
< CLAIM 5: PASS  Lemma 11: influence bound through a ring with cut sites holds on 9x9 random Ising systems (proof: proof.md).  [19s]
CLAIM 1: PASS  O(3), given (D): gap bound and three-component sandwich hold on the 2x2 box. The theorem itself rests on proof.md.  [1s]
CLAIM 2: PASS  O(4), given (DHY): gap bound, order of rho and quenched bound hold on the 2x2 box. The theorem itself rests on proof.md.  [2s]
CLAIM 3: PASS  Monte Carlo at beta=1: boundary effect visible at n=1, within noise at n=8. The theorem itself rests on proof.md.  [18s]
CLAIM 4: PASS  Lemma 3(b) and Lemma 4(a)-(c) hold on small random systems, and so do the classical inequalities of Lemma 1 (proof: proof.md).  [18s]
CLAIM 5: PASS  Lemma 11: influence bound through a ring with cut sites holds on 9x9 random Ising systems (proof: proof.md).  [19s]
CLAIM 6: PASS  Proposition 10 and Lemma 8: ring geometry, order of constants and spin-wave cost are as stated, for the listed parameters.  [23s]
Wed Dec 30 18:03:56 UTC 2026
````

### TOOL CALL Bash  2026-12-30T18:04:14

````
command:
cd /WORK/PC-8100084; cat > t/fix5.py <<'E'
import json,glob,re
S=set()
for f in glob.glob('dl/hexlist/w*.json'):
    d=json.load(open(f)); L=d if isinstance(d,list) else next(v for v in d.values() if isinstance(v,list))
    S|={re.sub(r'v\d+$','',str(h.get('identifier') or h.get('id'))) for h in L}
for f in glob.glob('dl/hexlist/rss_*.xml'):
    S|={re.sub(r'v\d+$','',l.split('/')[-1]) for it in re.findall(r'<item>.*?</item>',open(f,errors='ignore').read(),re.S) for l in re.findall(r'<link>(.*?)</link>',it)}
n=len(S); print('distinct',n)
s=open('out/sources.md').read(); assert s.count('492 records')==1; open('out/sources.md','w').write(s.replace('492 records',f'{n} records, titles and abstracts filtered by keyword'))
s=open('out/proof.md').read(); a="   - *New here,* given"; assert s.count(a)==1
s=s.replace(a,"""   - *Further texts.* Zenodo 24101645 has the decay of the one-point function for all pinned boundaries when $n\\ge4$, conditional on one estimate, and says that it does not assert uniqueness. arXiv:2611.01532 and arXiv:2610.16833 name uniqueness as not covered or open. The correlation inequalities, the FKG property of the moduli and the wired comparison are known (credits in Sections 2 and 3).
"""+a)
s=s.rstrip()+" The new tools, as far as we know, are the lower comparison with all outside moduli fixed (Lemma 3(b)), the gap bounds of Lemma 4 and the two-scale argument (Proposition 10 with Lemmas 11 and 12).\n"
open('out/proof.md','w').write(s)
s=open('out/log.md').read(); a="- 18:00 Zenodo search repeated"; assert s.count(a)==1
open('out/log.md','w').write(s.replace(a,"- 18:00 Public issue search repeated: no new issue. Zenodo search repeated"))
r=json.load(open('out/summary.json')); r['notes']=[x.replace("(Lemma 3(b)), and the two-scale","(Lemma 3(b)), the gap bounds of Lemma 4, and the two-scale") for x in r['notes']]
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('notes.md','a').write("""
# Revision, 30 December 2026 (after notes_review.md)
- P1: Lemma 1(a) with phase, (2.2) for edges leaving D. P2: credits, claim 4 narrowed, sources. P3: log clock times, Lemma 7, Lemma 9, conditional headline, box convention, honest remark on the block.
- Extended verify.py (phase0, ratio_3b, conn_b), exit 0. Second pass over Sections 6-10 was our own, no error found.
- NEW PRIOR WORK found in the final search, missed before by us and by the reviewer: Barez hexagon 2612.07648 (TI uniqueness, C1 pressure), Liu Zenodo 23849842 (charged decay, all boundaries, N>=3), Goel Zenodo 25684615. Main theorem not covered (Barez: nonperiodic states left open). Novelty text narrowed everywhere. WORTH A SECOND LOOK by the reviewer.
- Hexagon: https://hexagonmath.org/api/v1/works?q=... (allowed by robots.txt, /search and /api/query are not). Search it before release.
""")
E
python3 -I t/fix5.py
grep -n ";" out/*.md out/summary.json | cut -c1-160; grep -n -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes_plan_review\.md|notes\.md|list_issues\.py|list_citing\.py|PC-8|[setup file]|user" out/*.md out/*.json out/*.txt out/verify.py out/src/*.py out/runs/* | cut -c1-160; grep -n -i "new here\|arbitrary boundaries for N\|smoothness" out/*.md out/summary.json | cut -c1-200
python3 -I -c "
import json;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],'|',r['title'],len(r['title']));[print('-',n[:170]) for n in r['notes']]"
sed -n '/Searches:/,$p' out/sources.md; sed -n '/^## Revision/,$p' out/log.md; ls out out/src out/runs

description:
Restore dropped references, correct the count, record notes and run final wording checks
````

### TOOL RESULT  2026-12-30T18:04:14

````
distinct 466
out/README.md:50:New here: uniqueness among all Gibbs measures (not only translation-invariant ones), exponential total variation bounds for the law of all spins under every boundary condition, so als
out/log.md:26:- After 18:01: one of them cites a paper by Barez on Hexagon, a server that the first session had not searched. Paper opened, Hexagon listings searched. Result: uniqueness among translat
out/proof.md:266:   - *New here,* given (D) or (DHY): total variation bounds for the law of all spins under every boundary condition, so also for rotation-invariant observables (Theorems A and B), uni
[setup value] partial result | Given 2026 decay theorems, the 2D Heisenberg model has one Gibbs state at every temperature, all boundaries 107
- Method: Ising and XY layers of the spins, stochastic order of the moduli, a spin-wave step for aligned boundaries, and a two-scale bad-block argument for frustrated bound
- Hypotheses: ferromagnetic nearest-neighbour couplings, no external field, square lattice, N = 3 (strengths in [0, beta]) or N = 4 (constant strength).
- Conditional on two unrefereed 2026 theorems, one for each N. For N = 3 and constant strength either of them is enough.
- Closest earlier results: Barez, Hexagon 2612.07648 (one translation-invariant Gibbs state for all N at least 2 in two dimensions, C1 pressure, nonperiodic states left ope
- New beyond them: uniqueness among all Gibbs measures, total variation bounds for the law of all spins under every boundary condition, rotation-invariant observables inclu
- Also close: Goel, Zenodo 25684615, and OpenAI O(4) mass bounds, Corollary 1.2 (periodic state only), and Zenodo 24101645 (one-point function, n at least 4, conditional, n
- Known ingredients, not claimed: Griffiths, Ginibre and Messager-Miracle-Sole-Pfister inequalities (Lemma 1), FKG of the moduli (Lemma 2, Campbell and Chayes 1998, Chayes 
- New lemmas as far as we know: the lower comparison with all outside moduli fixed (Lemma 3(b)), the gap bounds of Lemma 4, and the two-scale argument (Proposition 10 with 
- The natural upper comparison for the modulus with all outside moduli fixed fails (Remark 2). The proof does not use it.
- Open: the continuum statements of the block, N at least 5, explicit constants.
Searches: Zenodo (about 21 queries), Hexagon (six queries to its public interface and two feeds, 466 records, titles and abstracts filtered by keyword), seven web searches for prior work and two for the credits, the public issues on PC-141, and the citation lists of 2611.04908 (list not available), 2611.01532 and 2610.16833. No proof of uniqueness among all Gibbs measures for N = 3 or 4 was found. Uniqueness among translation-invariant states is known (source 16).
## Revision after an independent report

- 17:56 Report received. It found no error in the main argument. It asked for a repair of Lemma 1(a), for credits, and for a conditional headline.
- 17:58 Public issue search repeated: no new issue. Primary sources for the credits opened where possible. Second line by line pass over Sections 6 to 10: no error, two loose constants in Lemma 9 corrected.
- Between 17:58 and 17:59: Lemma 1(a) now allows a phase in the observable, and Lemma 3(a) and 3(b) use the new inequality (2.2) for edges that leave the region. Credits added in proof.md, README.md, sources.md. Claim 4 restricted to Lemma 3(b) and Lemma 4. Lemma 7 states the short distances. Condition on the 2026 theorems moved to the headline.
- Checker extended: phased form of Lemma 1(a), density ratio of Lemma 3(b), connection bounds of Lemma 4(b). No earlier test was removed or loosened. All claims pass.
- 18:00 Public issue search repeated: no new issue. Zenodo search repeated, a final check before release. It showed three records that the first session had not used. 18:01 They were downloaded and their statements read.
- After 18:01: one of them cites a paper by Barez on Hexagon, a server that the first session had not searched. Paper opened, Hexa
[... 694 more characters cut ...]
````

## ASSISTANT  2026-12-30T18:04:16

Done.

## USER  2026-12-30T18:19:57

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T18:20:00

````
command:
cd /WORK/PC-8100084; date -u; ls -la --time-sort=yes . out t 2>/dev/null | head -5; ls -la *.md out; wc notes_review.md; cut -c1-1800 notes_review.md

description:
Read the current review and check file times
````

### TOOL RESULT  2026-12-30T18:20:00

````
Wed Dec 30 18:20:00 UTC 2026
-rw-rw-r-- 1 user user 13350 Dec 30 17:14 notes_plan_review.md
-rw-rw-r-- 1 user user 10502 Dec 30 17:14 notes_statement.md
-rw-rw-r-- 1 user user  4176 Dec 30 18:04 notes.md
-rw-rw-r-- 1 user user 10457 Dec 30 17:14 notes_plan.md
-rw-rw-r-- 1 user user  3702 Dec 30 17:14 notes_literature.md
-rw-rw-r-- 1 user user 10627 Dec 30 18:19 notes_review.md

out:
total 140
drwxrwxr-x 4 user user  4096 Dec 30 17:59 .
drwxrwxr-x 7 user user  4096 Dec 30 18:19 ..
-rw-rw-r-- 1 user user  6541 Dec 30 18:03 README.md
-rw-rw-r-- 1 user user  2288 Dec 30 18:03 check_output.txt
-rw-rw-r-- 1 user user  3516 Dec 30 18:04 log.md
-rw-rw-r-- 1 user user 58084 Dec 30 18:04 proof.md
-rw-rw-r-- 1 user user  8553 Dec 30 18:04 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 17:39 runs
-rw-rw-r-- 1 user user  5378 Dec 30 18:04 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 17:39 src
-rw-rw-r-- 1 user user 26940 Dec 30 17:58 verify.py
   92  1798 10627 notes_review.md
[setup line removed]
Closest earlier result: S. Barez, Hexagon 2612.07648 (25 Dec 2026): exactly one translation-invariant Gibbs state for O(N), N >= 2, d <= 2, no decay and nothing on nonperiodic states. Next: D. Z. Liu, Zenodo 23849842 (charged observables decay uniformly in the boundary condition, neutral ones not covered).
[setup line removed]

# Review report, PC-8100084 (YM-R16), 30 December 2026, 18:04 to 18:20 UTC

## 1. Does it settle the whole question?

Question, part by part (from input/problem.json):

| Part | Status | Remark |
|---|---|---|
| Periodic thermodynamic limit at each large beta, then beta to infinity through real values, normalised by susceptibility and second-moment correlation length, giving the canonical interacting continuum limit | not touched | The submission only adds a fact next to the first limit: at every beta the periodic state is the only Gibbs measure (given input D). The source already has its own proof that the periodic limit exists. |
| Nonzero separated connected four-point correlation | not touched | |
| OS axioms | not touched | |
| Unique vacuum with positive Hamiltonian gap above it | not touched | |
| "open" line: independently verify the imported and adapted estimates and all continuum conclusions | not touched | |
| contributions wanted (imported O(4) estimates, normalisation and OS audit, sharper mass asymptotics) | not touched | |

No word of the question is narrowed, because no part is claimed. The README says this plainly ("Our result closes no gap in that construction", "The rest of the block ... not touched"). The label "partial result" is the weakest one available and is acceptable. The release stage should know that this is a new theorem about the lattice model of the block, not progress on any listed part.

## 2. What the submission claims

Given Theorem 1.1 of OpenAI's free-decay paper (input D, N = 3, all strengths in [0, beta]) or Theorem 1.1 (1.3) of Ding, Huang and Yang (input DHY, N = 4, constant strength): for every boundary condition the law of all spins in B_{L/4} is within C exp(-cL) in total variation of the free law. Consequences: one Gibbs measure in the DLR sense without translation invariance, exponential convergence for all boundaries, covariance decay for all bounded local observables, C^1 pressure (this last part credited to Barez).

## 3. Proof, read line by line (all of Sections 0 to 11)

I checked the direction of every stochastic order, each density ratio, the box inclusions and the constants. I found no error. Notes per step:

- Lemma 1(a) (phase in the observable, repaired in th
[... 7682 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:20:07

````
command:
cd /WORK/PC-8100084; grep -n "^#\|^- \*\*\|^[0-9]\. " [setup file] | cut -c1-130; grep -a -n -A1 "leaves open\|Theorem 1$" dl/hexlist/barez.txt | sed 's/  */ /g'; ls ref 2>/dev/null; grep -n "^## \|^\*\*\(Lemma\|Prop\)" out/proof.md | cut -c1-110

description:
Check the instructions, confirm the quote in the PDF text and list proof sections
````

### TOOL RESULT  2026-12-30T18:20:08

````
[lines of the setup file removed]
60: leaves open the possibility of nonperiodic Gibbs states. Continuity of the order parameter alone
61- gives no exponential decay estimate throughout the region below the onset of magnetization.
7:## 0. Results
28:## 1. Notation and inputs
53:## 2. Correlation inequalities
57:**Lemma 1.** (a) *XY.* Let $H(\theta)=\sum_kJ_k\cos(m_k\cdot\theta-\varphi_k)$ with $J_k\ge0$, $m_k\in\math
75:**Lemma 2 (FKG of the layers).** (a) For free or aligned XY models, $\partial_{\rho_x}\partial_{\rho_y}\log
82:## 3. Stochastic orders
88:**Lemma 3.** Let $D\subset\Lambda$ be finite.
101:## 4. Gaps
105:**Lemma 4.** (a) For $N\ge2$, $E^{e_1}_D[(s^1_x)^2]\le\frac1N+(1-\frac1N)p_x^D$. Hence for $N=3,4$
119:**Lemma 5 (connection against one-point function).** (For $N=3$ a bound of this kind is Theorem 1 of Campb
125:## 5. Decay for aligned boundaries
127:**Proposition 6.** Let $N=3$ and all $J_e\in[0,\beta]$, or $N=4$ and all $J_e=\beta$. There are $C_1\ge1$ 
135:**Lemma 7.** Let $D$ be finite with boundary $e_3$. For $x,y\in D$, $P_D^{e_3}(x\leftrightarrow y,\ x\not\
143:**Lemma 8 (no crossing of an annulus that is aligned on both sides).** For integers $t\ge4$ even and $k\ge
158:## 6. From moduli to spins
163:**Lemma 9.** Let $1\le d$, $2d+1<n'\le n$, $D_1=B_{n'-d}(z)$, $D_2=B_{n'-2d}(z)$, and let $\mu,\mu'$ be of
176:## 7. The two-scale proposition
180:**Proposition 10.** Let $K\ge1$, $c_0\in(0,1]$, $l_0\ge1$. There are $n_0$ and $c_2>0$ depending only on $
198:## 8. Influence through a ring
202:**Lemma 11 (Ising).** Let $\xi=M$ be a field of moduli in $[0,1]^N$ on $B_n$, and $G=\prod_{i\le N}Z_i^{\z
209:**Lemma 12 (XY).** Let $N=4$, let $\Lambda\supset B_n$ be finite and let moduli $m$ on $\Lambda\setminus B
215:## 9. Mixing when signs are summed
217:**Proposition 13.** Let $N=3$ and $J_e\in[0,\beta]$, or $N=4$ and $J_e=\beta$. There are $C,c>0$ depending
231:## 10. Proof of Theorems A and B
245:## 11. Proof of Theorem C
252:## 12. Remarks, scope, and what stays open
````

### TOOL CALL Bash  2026-12-30T18:20:08

````
command:
cd /WORK/PC-8100084; sed -n '/^## 5/,/^## 8/p' out/proof.md

description:
Read proof Sections 5 to 7
````

### TOOL RESULT  2026-12-30T18:20:08

````
## 5. Decay for aligned boundaries

**Proposition 6.** Let $N=3$ and all $J_e\in[0,\beta]$, or $N=4$ and all $J_e=\beta$. There are $C_1\ge1$ and $c_1\in(0,1]$, depending on $\beta$ only, with $p^D_x\le C_1e^{-c_1d}$ for all finite $D$ and all $x$ with $B_d(x)\subset D$.

**Monotonicity in $D$.** We first reduce to boxes. *If $B\subset D$ and $x\in B$, then $E_D^{e_1}[s^1_x]\le E_B^{e_1}[s^1_x]$ for $N=4$ and $p^D_x\le p^B_x$ for $N=3$.* For $N=4$, given $X$ and all spins outside $B$, the mean of $s^1_x$ is at most $X_xt^B_x(X)$ by (2.1). This is increasing in $X_B$, and the law of $X_B$ given $X$ outside is below that of $P_B^{hi}$ by Lemma 3(a). For $N=3$ use copy 3 and boundary $e_3$: given $X=|s^3|$, $\langle\sigma_x\rangle^+_{D,X}\le\langle\sigma_x\rangle^+_{B,X}$, which is increasing in $X_B$, and Lemma 3(a) applies again.

**Case N = 4.** With $D=\{|y-x|\le n-1\}$, $E^{e_1}_D[s^1_x]$ is the mean in (DHY) for the box with inner boundary $\{|y-x|=n\}$ and constant boundary spin. So it is at most $Ce^{-cn}$. For $B_d(x)\subset D$ and $d\ge2$ the reduction gives $E_D^{e_1}[s^1_y]\le Ce^{-c(d-1)}$ for $y\sim x$, and Lemma 5 gives the claim. For $d\le1$ enlarge $C_1$.

**Case N = 3.** Now only (D) is used. The source of (D) contains a related estimate for annuli with pinned boundaries (Proposition 4.6 there, uniform crossing suppression). We derive what we need from the statement of (D) alone, by a rotation argument of Mermin and Wagner type. We work with copy 3 and boundary $e_3$. Put $a=X=|s^3|$.

**Lemma 7.** Let $D$ be finite with boundary $e_3$. For $x,y\in D$, $P_D^{e_3}(x\leftrightarrow y,\ x\not\leftrightarrow g)\le C_2e^{-m|x-y|}$, with $C_2$ depending on $\beta$ only.

*Proof.* If the graph distance of $x,y$ is at most 2, the bound holds as soon as $C_2\ge e^{2m}$. So let $C_2=\max(e^{2m},\frac{64\beta^2}3Ae^{2m})$ and let the graph distance be at least 3. Let $C$ be the cluster set of $g$. Condition on $C$ and $a_C$ (nothing is said about $\theta$ on $C$). On $U=D\setminus C$ the density of $a$ is proportional to $Z_3^{f,U}(a)\,e^{-\sum_{edges\ U-(C\cup g)}J a_xa_y}\,Z_{XY}^{f,D}(r_C,r_U)$. The free density on $U$ is $Z_3^{f,U}(a)Z_{XY}^{f,U}(r_U)$. The ratio of the first to the second decreases in $a$, because $Z_{XY}^{f,D}/Z_{XY}^{f,U}$ increases in $r_U$ by Lemma 1(b). By Lemma 2(b) the law of $a_U$ is below the free law on $U$. Given $a_U$, the bonds in $U$ are the free random-cluster model, so
$P(x\leftrightarrow y\mid C,a_C)\le E_U[\langle\sigma_x\sigma_y\rangle^f_{U,a}]$ when $x,y\in U$, since the correlation is increasing in $a$.
On $\{x\leftrightarrow y\}$ take a self-avoiding open path with first edge $xx'$ and last edge $y'y$. These edges are different, and $x'\leftrightarrow y'$ without them. Given the other edges both are open with probability at most $4J_{xx'}J_{yy'}a_xa_{x'}a_ya_{y'}\le4\beta^2a_{x'}a_{y'}$. Hence
$$E_U[\langle\sigma_x\sigma_y\rangle^f_{U,a}]\le4\beta^2\sum_{x'\sim x,\,y'\sim y}E_U[a_{x'}a_{y'}\sigma_{x'}\sigma_{y'}]=\frac{4\beta^2}3\sum_{x',y'}\langle s_{x'}\cdot s_{y'}\rangle_U\le\frac{64\beta^2}3Ae^{2m}e^{-m|x-y|}.$$
Average over $C$ and $a_C$. $\square$

**Lemma 8 (no crossing of an annulus that is aligned on both sides).** For integers $t\ge4$ even and $k\ge1$ let $V=\{2k<|x|<4t^2k\}$ with all spins on $|x|=2k$ and $|x|=4t^2k$ equal to $e_3$, and $A'=\{tk\le|x|\le2tk\}$. A crossing is an open path of copy 3 inside $A'$ from $|x|=tk$ to $|x|=2tk$. There are $t$ and $k_0$, depending on $\beta$ only, such that for $k\ge k_0$ the probability of a crossing is at most $\frac12$.

*Proof.* Let $f(x)$ depend on $|x|$ only, $f=\log(|x|/2k)/\log(t/2)$ for $2k\le|x|\le tk$, $f=1$ on $A'$, and $f=\log(4t^2k/|x|)/\log(2t)$ for $2tk\le|x|\le4t^2k$. Let $T_\pm$ rotate $s_x$ about the axis $e_1$ by the angle $\pm\pi f(x)$. Boundary spins do not move. Let $P$ be the measure on $V$ and $P_\pm$ the law of $T_\pm^{-1}s$. Rotations preserve the uniform measure, so with $\delta_{xy}=\pi(f(x)-f(y))$ a
[... 12273 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:20:09

````
command:
cd /WORK/PC-8100084; sed -n '/^## 8/,/^## 11/p' out/proof.md

description:
Read proof Sections 8 to 10
````

### TOOL RESULT  2026-12-30T18:20:09

````
## 8. Influence through a ring

We verify (H3) in two situations. In both, $B_n$ is centred at a point $o$ that we take as the origin.

**Lemma 11 (Ising).** Let $\xi=M$ be a field of moduli in $[0,1]^N$ on $B_n$, and $G=\prod_{i\le N}Z_i^{\zeta}(M)/Z_i^{f}(M)$, where $Z_i^\zeta$ is the Ising partition function of copy $i$ on $B_n$ with boundary spins $\zeta^i\in[-1,1]$ and $Z_i^f$ is the free one. Let $\mathrm{Bad}_l(z)$ be the event that $\langle\sigma_y\rangle^+_{B_{2l}(z),|s^i|}>e^{-c_0l}$ for some $i$ and some $y\in B_l(z)$. Then (H1) and (H3) hold with $K$ depending on $\beta$ only.

*Proof.* There are $4(2n+1)$ boundary edges and each changes $\log Z_i$ by at most $\beta$, which is (H1). For (H3) let $V=B_{r+2l}\subset B_n$. Assign to each $y\in\Gamma_r$ a centre $z(y)\in Z_l(r)$ with $y\in B_l(z(y))$, and call $y$ cut if $\mathrm{Bad}_l(z(y))$ occurs. At most $4(2l+1)N_{l,r}$ sites are cut, since a box of half side $l$ meets each side of $\Gamma_r$ in at most $2l+1$ sites. Set the couplings of all edges at cut sites to 0 in $Z_i^\zeta$ and $Z_i^f$. This changes the logarithm of their ratio by at most $2\beta\cdot4\cdot4(2l+1)N_{l,r}\le96\beta lN_{l,r}$. Which sites are cut depends on $M$ on $\{r-2l\le|x|\le r+2l\}$ only, so $\xi$ and $\xi'$ have the same cut sites. Let $\hat G$ be the ratio after cutting.
Move $M$ to $M'$ linearly in time $u\in[0,1]$. Then $\frac d{du}\log\hat G_i=\sum_{xy}J_{xy}\frac{d(M^i_xM^i_y)}{du}(\langle\sigma_x\sigma_y\rangle^\zeta-\langle\sigma_x\sigma_y\rangle^f)$, over the at most $4(2n+1)^2$ edges with an end in $B_{r-3l}$, and the derivative of the product is at most 2 in modulus. Given the signs outside $V$, each of the two measures is an Ising model on $V$ with boundary between $-$ and $+$. By monotone coupling the difference of the two correlations is at most $2(\langle\sigma_x\rangle^++\langle\sigma_y\rangle^+)$, where $\langle\cdot\rangle^+$ is the cut model on $V$ with $+$ boundary of modulus 1. A path from $x$ or $y$ to the boundary of $V$ passes a site $v\in\Gamma_r$, and $v$ is not cut. So
$$\langle\sigma_x\rangle^+\le\sum_{v\in\Gamma_r\ \text{not cut}}\langle\sigma_v\rangle^+\le8n\max_{v}\langle\sigma_v\rangle^+_{B_{2l}(z(v)),|s^i|}\le8n\,e^{-c_0l}.$$
The second inequality is Lemma 1(c): $B_{2l}(z(v))\subset V$, and restoring couplings and raising the spins outside this box to $+1$ increases the magnetisation. The environment on $B_{2l}(z(v))$ does not move. So the total change of $\log\hat G$ is at most $C\beta n^3e^{-c_0l}$. $\square$

**Lemma 12 (XY).** Let $N=4$, let $\Lambda\supset B_n$ be finite and let moduli $m$ on $\Lambda\setminus B_n$ be given. Let $\xi=X$ on $B_n$ and $G=\prod_{p=1,2}Z_p^{m}(\rho^{(p)}(X))/Z_p^f(\rho^{(p)}(X))$. Here $Z_p^f$ is the free XY partition function on $B_n$, and $Z_p^m$ is the XY partition function of pair $p$ on $\Lambda$ with outside moduli $m$ and outside signs summed, divided by the partition function of the outside edges alone. Let $\mathrm{Bad}_l(z)$ be the event that $t_y^{B_{2l}(z)}(\rho^{(p)}(X))>e^{-c_0l}$ for some $p$ and some $y\in B_{l+1}(z)$. Then (H1) and (H3) hold for $l\ge2$ with $K$ depending on $\beta$ only.

*Proof.* (H1) is as before. For (H3) use the same $V$, the same rule for cut sites, and the same cost of cutting (each edge weight is between $e^{-\beta}$ and $e^\beta$). For each pair $p$ move the environment $\rho^{(p)}$ linearly. The derivative of $\log\hat G_p$ is a sum over the same edges of $J_{xy}\frac{d(\rho_x\rho_y)}{du}(\langle\cos(\theta_x-\theta_y)\rangle^m-\langle\cos(\theta_x-\theta_y)\rangle^f)$. Both measures are XY models on $V$ with unsigned outside, in the cut system. By Lemma 4(c) and (b) the difference is at most $2\langle\cos(\theta_x+\theta_y)\rangle^{al}_{V}\le2(\pi_x+\pi_y)$ with $\pi$ for the cut aligned model on $V$. As in Lemma 11, $\pi_x\le\sum_v\pi_v$ over sites $v\in\Gamma_r$ that are not cut. By Lemma 5, $\pi_v\le2\beta\sum_{v'\sim v}\langle\cos\theta_{v'}\rangle^{al,cut}_V$. By Remark 
[... 7307 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:21:15

````
command:
cd /WORK/PC-8100084; grep -n "very bad\|get very" out/*.md out/summary.json | cut -c1-600; sed -n '/^## 12/,/^6\. /p' out/proof.md | cut -c1-700; sed -n '286,332p' out/verify.py; sed -n '360,400p' out/verify.py; sed -n 1,6p out/README.md; sed -n '/^## What stays/,$p' out/README.md; grep -a -n $'\f' dl/hexlist/barez.txt | head -3; sed -n '24,29p;66,74p' dl/hexlist/barez.txt | sed 's/  */ /g'

description:
Show the passages and checker code to be changed
````

### TOOL RESULT  2026-12-30T18:21:15

````
out/proof.md:26:The constants are not explicit and may get very bad as $\beta$ grows.
## 12. Remarks, scope, and what stays open

1. **Hypotheses.** Theorem A rests on (D) and on nothing else outside this text except standard facts (random-cluster measures with $q=2$, FKG, Pinsker, Griffiths). Theorem B rests on (DHY). If one of these inputs were withdrawn, the corresponding theorem would become conditional on it.
2. **A second route to Theorem A for constant strengths.** For $J_e=\beta$ and $N=3$ one can replace Lemmas 7 and 8 by (DHY). By Lemma 5 and the monotonicity in Section 5, $p_x^D\le p_x^{B_d(x)}\le2\beta\sum_{y\sim x}E^{e_1}_{B_d(x)}[s_y^1]$. Under $P^{e_1}$ and $N=3$, given the spins outside $B_{d-1}(y)$ and $r$, $E[s^1_y]\le r_yt_y(r)$, which increases in $r$. By Lemma 3(a), now with $X$ low in the state with boundary $e_1$, the mean is at most $E^{e_1}_{B_{d-1}(y)}[s^1_y]$. (The lower order under $P^{lo}_\Lambda$ instead of $P_\Lambda$ holds by the same proof, since the layer $\uparrow$ then has a boundary of modulus 0.) So Proposition 6 follows from (DHY). The theorem for the homogeneous
3. **N = 2.** The theorem must fail for the XY model in its power-law phase. The proof shows where: Proposition 6 is false there.
4. **N ≥ 5 is open here.** The proof needs a first layer whose law is FKG. For $N\le4$ each layer is an Ising or an XY model, and Lemma 1 gives this. For $N\ge5$ a layer with at least three components appears, and the correlation inequality needed for it is not known to us.
5. **What is not claimed.** No rate and no dependence of $C,c$ on $\beta$. Nothing about the continuum limit $\beta\to\infty$, the mass, or the reconstruction of a quantum field theory. No analyticity of the pressure.
6. **Relation to the block.** The block asks for the continuum limit and for a verification of its proof. This text does neither. The construction there takes the periodic thermodynamic state at each large $\beta$ and has its own proof that this state exists, so our result closes no gap in it. What it adds is a lattice fact next to the first limit: the periodic state is the only Gibbs measure, and any other sequence of boundary conditions, also a frustrated one, gives the same state.
def sphere_cycle(r):
    return [(-r + i, -r) for i in range(2 * r)] + [(r, -r + i) for i in range(2 * r)] + [(r - i, r) for i in range(2 * r)] + [(-r, r - i) for i in range(2 * r)]

def claim6():
    ok = True; mx = 0
    for r, l in ((40, 1), (60, 2), (100, 3), (200, 5), (333, 7), (750, 4), (800, 10)):
        cyc = sphere_cycle(r); ok &= len(set(cyc)) == 8 * r and all(max(abs(a), abs(b)) == r for a, b in cyc)
        cen = np.array(cyc[::l]); ok &= len(cen) <= 8 * r / l + 1
        C = np.array(cyc)
        ok &= all((np.abs(cen - p).max(1) <= l).any() for p in C)                               # blocks cover the ring
        mx = max(mx, max(int((np.abs(cen - z).max(1) <= 16 * l).sum()) for z in cen))
    ok &= mx <= 200
    bookkeeping = 0
    for K in (F(1), F(7), F(1000)):
        for c0 in (F(1), F(1, 10), F(1, 10 ** 6)):
            Cp = 400 * (2 * K + 2) / c0; H = 101 * Cp; kap = min(F(1, 10 ** 5), Cp / 100, c0 / (4000 * K * H))
            n = int(10 ** 4 / kap) + 1
            l = int(kap * n); l2 = n // 1000
            J = 0; r = -(-8 * n // 10) + 8 * l; radii = []
            J = (n - 8 * l - r) // (16 * l + 1) + 1                                                  # rings r + (16l+1) j
            ok &= J >= 1 / (100 * kap) and r + (16 * l + 1) * (J - 1) + 8 * l <= n
            rs = 3 * n // 4; ok &= rs + 8 * l2 < r - 8 * l and rs - 3 * l2 >= F(74, 100) * n
            k = -(-Cp // kap)
            ok &= c0 * l * k / 200 >= (2 * K + 2) * n                                             # few bad blocks
            ok &= F(k) / J <= H                                                                    # pigeonhole, H free of kappa
            ok &= K * l * H <= c0 * l2 / 3                                                         # 
[... 4945 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T18:21:22

````
command:
cd /WORK/PC-8100084; UA="Mozilla/5.0 (compatible; generic-research-client)"; mkdir -p dl/s3
(python3 -I /TOOLS/list_issues.py PC-141 > t/iss4.txt 2>&1) &
i=0; for q in 'uniqueness+AND+Heisenberg+AND+Gibbs' '%22nonperiodic%22+AND+Gibbs' '%22every+boundary+condition%22' '%22O(N)%22+AND+%22boundary+condition%22'; do i=$((i+1)); curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=10" -o dl/s3/z$i.json & done
i=0; for q in 'Heisenberg' 'Gibbs' 'boundary+condition' 'O(N)'; do i=$((i+1)); curl -s -m 30 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q&limit=100" -o dl/s3/h$i.json & done
curl -s -L -m 25 -A "$UA" -o dl/s3/krn.html -w "%{http_code}\n" "https://en.wikipedia.org/wiki/Kuratowski_and_Ryll-Nardzewski_measurable_selection_theorem" &
curl -s -L -m 25 -A "$UA" -o dl/s3/hemi.html -w "%{http_code}\n" "https://en.wikipedia.org/wiki/Hemicontinuity" &
wait
diff <(grep '^#' t/iss.txt | cut -d' ' -f1) <(grep '^#' t/iss4.txt | cut -d' ' -f1) && echo "no new issues"
python3 -I - <<'E'
import json,glob,re,html
old=set()
for f in glob.glob('dl/hexlist/w*.json')+glob.glob('t/z/*.json')+glob.glob('dl/s3/*.json'):
    try:d=json.load(open(f))
    except Exception: print('bad',f);continue
    L=d if isinstance(d,list) else (d['hits']['hits'] if isinstance(d.get('hits'),dict) else next((v for v in d.values() if isinstance(v,list)),[]))
    if 's3' not in f: old|={str(h.get('identifier') or h.get('id')) for h in L}
    else:
        print(f,len(L))
        for h in L:
            k=str(h.get('identifier') or h.get('id'))
            if k not in old: old.add(k); print('  new',k,(h.get('title') or h['metadata']['title'])[:120])
s=html.unescape(re.sub(r'<[^>]+>','',open('dl/s3/krn.html').read())); i=s.find('Statement'); print(re.sub(r'\s+',' ',s[i:i+900]))
E

description:
Repeat the public issue, Zenodo and Hexagon searches and open a selection theorem reference
````

### TOOL CALL WebSearch  2026-12-30T18:21:23

````
query:
uniqueness of Gibbs measure two-dimensional classical Heisenberg model every temperature arbitrary boundary conditions exponential mixing nonperiodic Gibbs states O(3) December 2026

mode:
standard
````

### TOOL RESULT  2026-12-30T18:21:24

````
200
200
[1]   Done                    ( python3 -I /TOOLS/list_issues.py PC-141 > t/iss4.txt 2>&1 )
[3]   Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=10" -o dl/s3/z$i.json
[4]   Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=10" -o dl/s3/z$i.json
[5]   Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=10" -o dl/s3/z$i.json
[6]   Done                    curl -s -m 30 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q&limit=100" -o dl/s3/h$i.json
[7]   Done                    curl -s -m 30 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q&limit=100" -o dl/s3/h$i.json
[8]   Done                    curl -s -m 30 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q&limit=100" -o dl/s3/h$i.json
[9]   Done                    curl -s -m 30 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q&limit=100" -o dl/s3/h$i.json
[10]-  Done                    curl -s -L -m 25 -A "$UA" -o dl/s3/krn.html -w "%{http_code}\n" "https://en.wikipedia.org/wiki/Kuratowski_and_Ryll-Nardzewski_measurable_selection_theorem"
[11]+  Done                    curl -s -L -m 25 -A "$UA" -o dl/s3/hemi.html -w "%{http_code}\n" "https://en.wikipedia.org/wiki/Hemicontinuity"
[2]+  Done                    curl -s -m 25 -A "$UA" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=10" -o dl/s3/z$i.json
no new issues
dl/s3/z3.json 4
  new 25568056 Glauber Dynamics for the Critical 3D Ising Model Mixes in Polynomial Time
  new 24047743 An effective-conductance bound for the arboreal gas
  new 20582981 GAL-2 RC4 72-Hour Extended Holdover Official Run: PASS_WITH_DOCUMENTED_BOUNDARY_FAIL_CLOSED_ROW
  new 18042995 High-Level AI Guardrails & Reference Architectures
dl/s3/h3.json 60
dl/s3/h1.json 77
dl/s3/z2.json 6
  new 18330400 IsadoreNabi/EmpiricalDynamics: EmpiricalDynamics package
  new 25522452 On Consciousness and Perception of Reality
  new 25522158 Bilinç ve Gerçeklik Algısı Üzerine
  new 25175809 Aperiodic order at positive temperature in two and three dimensions
  new 25141219 thefourceprinciples/aero-scale-diag: v0.2.0-gate1 — Dyadic Scale-Redistribution CFD Diagnostics, 3-Grid Convergence Audi
  new 24144192 An uncomputable phase diagram at positive temperature for one classical lattice model
dl/s3/h4.json 100
dl/s3/z4.json 10
  new 25798126 A Column of Hard-Sphere Boltzmann Gas Under Gravity Becomes Isothermal, Even When Isolated, However Far From Equilibrium
  new 25783681 Localized Planar Disturbances of a Hard-Sphere Boltzmann Gas, However Large, End as Five Diffusion Waves, and Above a Wa
  new 25731336 Data for 'A field validated finite element model of Rocky Mountain elk antlers identifies "tool" and possible "signal" e
  new 25762489 Radial Velocity in Linearized Pipe Flow Can Grow by the Cube Root of the Reynolds Number at Prescribed Times
  new 25760664 Cool touch of linen, cotton, viscose, silk, wool and polyester fabrics (q-max, thermal absorptivity): systematic review 
  new 25748047 Could we create tension toward the past of the 4D solution we live in?
  new 25716358 From brain to biophotons: Directed negentropy transfer, inerton mechanics, and macro-systemic isomorphism of the sacred 
  new 25744962 Environmental Claim Specificity, Third-Party Certification, And Willingness to Pay a Premium for Refillable Shampoo in V
  new 25743530 The Role of Applied/Work-Based Learning (Apprenticeships and Internships) In Vocational Outcomes: A Mediated-Moderation 
  new 25720775 Stationary measures of the half-space KPZ equation and their domains of attraction
dl/s3/z1.json 8
  new 17744554 The Goldbach Conjecture--A Deterministic Spectral-Operator Proof Beyond Sieve Theory: Where i) Herglotz Positivity, ii) 
  new 23352136 DeHoLTZ(tau) v21: A Zero-Parameter Deterministic Derivation Database and Framework Built from a Single Lacunary Seed ∑ c
  new 21170855 Unity–Photon Duality 
[... 585 more characters cut ...]
````

### TOOL RESULT  2026-12-30T18:21:33

````
Web search results for query: "uniqueness of Gibbs measure two-dimensional classical Heisenberg model every temperature arbitrary boundary conditions exponential mixing nonperiodic Gibbs states O(3) December 2026"

Links: [{"title":"On the Wasserstein distance and the Dobrushin uniqueness theorem","url":"https://arxiv.org/pdf/2305.19371"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/math/0110127"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/math/0110127"},{"title":"Gaussian concentration and uniqueness of equilibrium states in lattice systems","url":"https://arxiv.org/pdf/2006.05320"},{"title":"Statistical Mechanics: A Selective Review of Two Central Issues","url":"https://arxiv.org/pdf/math-ph/0010018"},{"title":"Models with Continuous Symmetry","url":"https://www.unige.ch/~velenik/smbook/Models_with_Continuous_Symmetry.pdf"},{"title":"The maximal hard-core model as a recoverable system: Gibbs measures and phase coexistence","url":"https://arxiv.org/pdf/2510.19746"},{"title":"A Finite-Volume Version of Aizenman-Higuchi Theorem for the 2d Ising Model","url":"https://arxiv.org/pdf/1003.6034"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2106.06310"},{"title":"# Uniqueness of Gibbs States of a Quantum System on Graphs","url":"https://pdf.arxiv.org/pdf/math-ph/0609046"}]

I ran one search, and it did not turn up a result that settles the full question. No source I found proves uniqueness of the 2D O(3) Gibbs measure at every temperature with exponential mixing, and none addresses nonperiodic Gibbs states for O(3).

- **High temperature:** Dobrushin's uniqueness condition gives an explicit inverse-temperature bound that guarantees uniqueness, and the Heisenberg model is a direct application. A preprint on Wasserstein distance applies it this way (Dobrushin's uniqueness theorem gives a simple explicit upper bound for the inverse temperature). That bound is only a sufficient condition for small β, not a result for all temperatures.
- **Continuous symmetry in 2D:** Velenik's notes on continuous-symmetry models say a continuous symmetry changes the picture in one and two dimensions compared with discrete ones like the Ising model (in one- and two-dimensional models, a global continuous symmetry is the focus). They also treat N = 3 as the classical Heisenberg model (N = 3 corresponds to the (classical) Heisenberg model.). A separate paper reports that the correlations decay at least as a power law for one class of such models. A power-law decay is not exponential mixing.
- **Symmetry is not uniqueness:** One paper notes that the G-invariance does not imply the uniqueness of the Gibbs state with the interaction. The reason is that the interaction may possess an additional discrete symmetry, which may be broken.
- **Correlation length:** A 2021 tensor-network study of the 2D classical Heisenberg model reports a rapidly diverging correlation length as temperature drops. It says this is compatible with both a finite-temperature transition and asymptotic freedom, so the question is still disputed. A diverging correlation length conflicts with exponential mixing at low temperature.

Not found: a rigorous uniqueness theorem for all temperatures, a proof of exponential mixing for O(3) in 2D, or a characterization of nonperiodic Gibbs states for O(3). A follow-up search on the Mermin–Wagner theorem and the mathematical literature on O(N) models (for example, Gibbs states of the O(N) nonlinear sigma model in 2D) would be the next step.


````

### TOOL CALL Bash  2026-12-30T18:22:19

````
command:
cd /WORK/PC-8100084
python3 -I -c "
import re,html
s=html.unescape(re.sub(r'<[^>]+>','',open('dl/s3/krn.html').read())); s=re.sub(r'\s+',' ',s)
for m in list(re.finditer('Polish',s))[:2]: print('KRN:',s[max(0,m.start()-250):m.start()+650]);break"
cp out/proof.md t/proof_before6.md; cp out/verify.py t/verify_before6.py
cat > t/fix6.py <<'E'
import json,re,subprocess
t=subprocess.run(['date','-u','+%H:%M'],capture_output=True,text=True).stdout.strip()
def ed(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
("The constants are not explicit and may get very bad as $\\beta$ grows.",
 "The constants are not computed, and they are very bad for large $\\beta$. For $N=3$ the proof through Lemma 8 gives a rate $c$ below $\\frac m8e^{-1894\\beta}$, where $m$ is the rate in (D). See Remark 12.5."),
("Couplings below are chosen measurably in the conditioning variables. This is possible because the set of (monotone, or optimal) couplings of two laws on a compact space is compact and depends on the two laws in a closed way, so a measurable selection exists.",
 "Couplings below are chosen measurably in the conditioning variables, by the following fact. (F3) Let $S$ be a Borel space of parameters, $Y$ a compact metric space, $\\Phi:S\\to T$ a Borel map into a metric space, and $\\mathcal C\\subset T\\times Y$ a closed set whose sections $\\mathcal C_\\tau$, $\\tau\\in\\Phi(S)$, are not empty. Then there is a Borel map $h:S\\to Y$ with $h(s)\\in\\mathcal C_{\\Phi(s)}$. Indeed, for closed $A\\subset Y$ the set $\\{\\tau:\\mathcal C_\\tau\\cap A\\ne\\emptyset\\}$ is the projection of a closed set along a compact space, so it is closed. An open subset of $Y$ is a countable union of closed sets, so for open $A$ the set is Borel. This is the hypothesis of the selection theorem of Kuratowski and Ryll-Nardzewski, which gives $h$. We use (F3) with $Y$ a space of probability measures on a compact space with the weak topology."),
("Choose $\\underline b=\\underline b'$ with the largest possible probability and glue.",
 "Choose $\\underline b=\\underline b'$ with the largest possible probability and glue. In detail, let $\\lambda,\\lambda'$ be the laws of $b_{D_0},b'_{D_0}$ given $X,X'$, and let $q$ be the coupling of $\\kappa_\\rho$ and $\\kappa_{\\rho'}$ that puts the minimum of the two densities on the diagonal and is a product on the rest. It is given by a formula, so it is measurable in $(X,X')$. Let $\\mathcal C$ be the set of $(\\lambda,q,\\lambda',\\pi)$ for which $\\pi$ is a law of $(b,\\underline b,\\underline b',b')$ with $b\\sim\\lambda$, $b'\\sim\\lambda'$, $(\\underline b,\\underline b')\\sim q$, $\\underline b\\le b$ and $\\underline b'\\le b'$. It is closed, since marginals are continuous and the order is a closed relation. The sections that we need are not empty, by Strassen's theorem for the two monotone couplings and by gluing them along $q$. So (F3) gives $\\pi$ as a measurable function of $(X,X')$."),
("So the coupling can be extended to the signs with","The signs on $D_2$ take finitely many values, so the coupling that puts the minimum of the two weights on the diagonal is explicit and measurable. So the coupling can be extended to the signs with"),
("5. **What is not claimed.** No rate and no dependence of $C,c$ on $\\beta$.",
 "5. **Size of the constants, and what is not claimed.** We do not compute $C,c$. For $N=3$ the proof through Lemma 8 loses very much. With $a=96\\pi^2\\beta$ and $\\ell=\\log(t/2)$ the condition $\\eta(t)\\le\\frac14$ is $a(\\ell^{-1}+\\ell^{-2})\\le1$. It holds for $\\ell\\ge a+1$, because $(a+1)^2-a(a+1)-a=1$, and it fails for $\\ell\\le a$. As $96\\pi^2>947$, we have $t>2e^{947\\beta}$. The proof of Proposition 6 then gives at best $c_1=m/(2t^2)<\\frac m8e^{-1894\\beta}$, and the later steps only make the rate smaller (Proposition 10 cannot give more than $c_0/1000$ with $c_0<c_1$). So for large $\\beta$ the bounds say something only in boxes of astronomical size. For constant strengths Remark 2 avoids Lemma 8, and the rate is then limited by the one in (DHY), which is not explicit in what we use. The true dependence of the rate on $\\beta$ is not addressed."),
("(Hexagon 2612.07648, 25 December 2026, Theorems 1 and 2)","(Hexagon 2612.07648v1, 25 December 2026, Theorems 1 and 2)"),
("The paper says that its Theorem 1 \"leaves open the possibility of nonperiodic Gibbs states\" and","The paper says that its Theorem 1 \"leaves open the possibility of nonperiodic Gibbs states\" (full text, paragraph after Theorem 2) and"),
])
ed('out/verify.py',[
("    note(f\"spin-wave cost from","""    # size of t in Lemma 8: eta(t) <= 1/4 iff a (1/L + 1/L^2) <= 1, a = 96 pi^2 beta, L = log(t/2). L = a + 1 works, L = a fails. 96 pi^2 > 947
    lo, hi = F(314159, 100000), F(314160, 100000); size = 96 * lo ** 2 > 947 and 2 * 947 == 1894
    for be in (F(1, 10), F(1), F(3), F(50)):
        for a in (96 * lo ** 2 * be, 96 * hi ** 2 * be):
            size &= a * (1 / (a + 1) + 1 / (a + 1) ** 2) <= 1 and not a * (1 / a + 1 / a ** 2) <= 1
    good &= size; note(f"size of t in Lemma 8: log(t/2) = 96 pi^2 beta + 1 suffices, log(t/2) = 96 pi^2 beta does not: {size}")
    note(f\"spin-wave cost from"""),
("order of constants and spin-wave cost are as stated,","order of constants, spin-wave cost and size of t are as stated,")])
ed('out/README.md',[
("The theorems below are complete as stated.","The theorems below are complete as stated. They are a side result on the lattice model of the block. They settle none of the parts that the block lists (continuum limit, four-point function, OS axioms, vacuum and gap, check of the imported estimates)."),
("- Explicit constants or rates. They depend on $\\beta$ and are not computed.","- Useful constants or rates. They depend on $\\beta$, are not computed, and are very bad for large $\\beta$. For N = 3 the proof through Lemma 8 gives a rate below $\\frac m8e^{-1894\\beta}$, where $m$ is the rate in the free-decay theorem (Remark 12.5 of `proof.md`)."),
("with the integer geometry and the order of constants checked by program.","with the integer geometry, the order of constants and the size of the scale $t$ in Lemma 8 checked by program."),
])
ed('out/sources.md',[
("Used: Theorems 1 and 2 and the paragraph after them (translation-invariant states, pressure, what stays open).","The full PDF was opened, https://hexagonmath.org/pdf/2612.07648v1. Used: Theorems 1 and 2 (translation-invariant states, pressure) and the paragraph after Theorem 2, from which the quoted words on nonperiodic Gibbs states are taken. They are not on the abstract page."),
("\nIn source 1 we also read","20. *Kuratowski and Ryll-Nardzewski measurable selection theorem*, Wikipedia. https://en.wikipedia.org/wiki/Kuratowski_and_Ryll-Nardzewski_measurable_selection_theorem. Used: the statement of the theorem, for Lemma 9 (F3).\n\nIn source 1 we also read"),
("Zenodo (about 21 queries), Hexagon (six queries","Zenodo (about 25 queries), Hexagon (ten queries"),
("seven web searches for prior work","eight web searches for prior work"),
])
r=json.load(open('out/summary.json'))
r['sources']=[re.sub(r'^\d+\. ','',l).strip() for l in open('out/sources.md') if re.match(r'\d+\. ',l)]
r['notes'].append("Size of the constants: not computed, and very bad for large beta. For N = 3 the proof through Lemma 8 gives a rate below (m/8) exp(-1894 beta), where m is the rate in the free-decay theorem.")
r['notes'].insert(0,"Scope: a side result on the lattice model of the block. It settles none of the parts that the block lists.")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/log.md','a').write(f"""
## Second revision after a second independent report

- 18:20 Report received. It found no error in the proof and its own tests agree with the lemmas. It listed small points: relevance for the block, the source of one quote, the size of the constants, and one sentence on measurable couplings.
- 18:20 to {t}: Sections 5 to 10 read once more line by line, with the box inclusions and union bounds recomputed by hand. No error found. This was our own reading, not an independent one.
- Same interval: the quote from Barez confirmed in the full PDF text. Public issues, Zenodo, Hexagon and the web searched again. Nothing new on this question.
- {t} Changes: the size of the constants is stated (rate below (m/8) exp(-1894 beta) for N = 3), Lemma 9 has a full argument for the measurable choice of couplings, the README says at the top that no listed part of the block is settled, and the source list says where the quote stands. The checker has one more test in claim 6, for the size of t, with a value that must fail. No theorem changed.
""")
E
python3 -I t/fix6.py && cd out && PY=$(python3 -I -c "import numpy" 2>/dev/null && echo python3 || echo /TOOLS/python3)
OMP_NUM_THREADS=1 $PY -I verify.py > ../t/final2.txt 2>&1; echo "exit $?"; diff <(sed 's/\[[0-9]*s\]//' ../t/final2.txt) <(sed 's/\[[0-9]*s\]//' check_output.txt); cp ../t/final2.txt check_output.txt; grep -c "PASS" check_output.txt; date -u

description:
Apply the fixes to all deliverables and rerun the checker
````

### TOOL RESULT  2026-12-30T18:22:38

````
KRN: yclopedia In mathematics, the Kuratowski–Ryll-Nardzewski measurable selection theorem is a result from measure theory that gives a sufficient condition for a set-valued function to have a measurable selection function.[1][2][3] It is named after the Polish mathematicians Kazimierz Kuratowski and Czesław Ryll-Nardzewski.[4] Many classical selection results follow from this theorem[5] and it is widely used in mathematical economics and optimal control.[6] Statement of the theorem[edit] Let X be a Polish space, ℬ(X) the Borel σ-algebra of X, (Ω,ℱ) a measurable space and ψ a multifunction on Ω taking values in the set of nonempty closed subsets of X. Suppose that ψ is ℱ-weakly measurable, that is, for every open subset U of X, we have {ω:ψ(ω)∩U≠∅︀}∈ℱ. Then ψ has a selection that is ℱ-ℬ(X)-measurable.[7] See also[edit] Selection theorem References[edit] .mw-parser-output .reflist-columns-2{co
exit 0
16d15
<    size of t in Lemma 8: log(t/2) = 96 pi^2 beta + 1 suffices, log(t/2) = 96 pi^2 beta does not: True
18c17
< CLAIM 6: PASS  Proposition 10 and Lemma 8: ring geometry, order of constants, spin-wave cost and size of t are as stated, for the listed parameters.  
---
> CLAIM 6: PASS  Proposition 10 and Lemma 8: ring geometry, order of constants and spin-wave cost are as stated, for the listed parameters.  
6
Wed Dec 30 18:22:38 UTC 2026
````

## ASSISTANT  2026-12-30T18:22:42

The checker exits 0 with all six claims passing, and the new control fails as it should. Last come the wording checks and my notes.

### TOOL CALL Bash  2026-12-30T18:22:47

````
command:
cd /WORK/PC-8100084; cat >> notes.md <<'E'

# Second revision, 30 December 2026 (review at 18:20, verdict [setup value])
- Added: size of constants (proof 12.5, claim 6 test), Lemma 9 (F3) measurable selection, exact place of the Barez quote (dl/hexlist/barez.txt line 60, full PDF), scope sentence at the top of README. Sections 5-10 reread, no error. Searches repeated, nothing new.
- For release: decide whether a side result belongs under YM-R16. An independent specialist reading of Sections 6-10 is still worth it.
E
grep -n ";" out/*.md out/summary.json | cut -c1-160
grep -n -i -E "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes_plan_review\.md|notes\.md|list_issues\.py|list_citing\.py|PC-8|[setup file]|user" -r out | cut -c1-160
python3 -I -c "
import json,re;r=json.load(open('out/summary.json'));print(r['setup field'],r['claim'],len(r['title']),len(r['sources']),len(re.findall(r'[.](?= [A-Z]|$)',r['result'])),repr(r['setup field']));print(r['notes'][0]);print(r['notes'][-1])
s=open('out/proof.md').read();print('dollar parity',s.count('\$')%2)"
grep -n "F3" out/proof.md | cut -c1-120; tail -8 out/log.md | cut -c1-260; ls wait.json job.done 2>&1 | head -2

description:
Run final wording and format checks and record notes
````

### TOOL RESULT  2026-12-30T18:22:47

````
[setup value] partial result 107 20 8 ''
Scope: a side result on the lattice model of the block. It settles none of the parts that the block lists.
Size of the constants: not computed, and very bad for large beta. For N = 3 the proof through Lemma 8 gives a rate below (m/8) exp(-1894 beta), where m is the rate in the free-decay theorem.
dollar parity 0
169:*Proof.* Two facts are used repeatedly. (F1) If two probability densities are $e^{H}/Z$ and $e^{H'}/Z'$ with $|H-H'|
171:$\kappa^\rho(b_x^2)-\kappa_\rho(b_x^2)=\langle\cos2\theta_x\rangle^{al}_{D_0,\rho}\le\pi^{D_0}_x(\rho)\le2\beta\sum_
- 18:03 README.md, proof.md (Remark 12.7), sources.md and summary.json updated. Checker run again on the final files.

## Second revision after a second independent report

- 18:20 Report received. It found no error in the proof and its own tests agree with the lemmas. It listed small points: relevance for the block, the source of one quote, the size of the constants, and one sentence on measurable couplings.
- 18:20 to 18:22: Sections 5 to 10 read once more line by line, with the box inclusions and union bounds recomputed by hand. No error found. This was our own reading, not an independent one.
- Same interval: the quote from Barez confirmed in the full PDF text. Public issues, Zenodo, Hexagon and the web searched again. Nothing new on this question.
- 18:22 Changes: the size of the constants is stated (rate below (m/8) exp(-1894 beta) for N = 3), Lemma 9 has a full argument for the measurable choice of couplings, the README says at the top that no listed part of the block is settled, and the source list s
ls: cannot access 'wait.json': No such file or directory
ls: cannot access 'job.done': No such file or directory
````

### TOOL CALL Bash  2026-12-30T18:22:50

````
command:
cd /WORK/PC-8100084; sed -i 's/^\*Proof\.\* Two facts are used repeatedly\. (F1)/*Proof.* Three facts are used. (F1)/' out/proof.md; grep -c "Three facts are used" out/proof.md; ls -la out | tail -9

description:
Correct the count of facts in the proof of Lemma 9
````

### TOOL RESULT  2026-12-30T18:22:50

````
1
-rw-rw-r-- 1 user user  6977 Dec 30 18:22 README.md
-rw-rw-r-- 1 user user  2401 Dec 30 18:22 check_output.txt
-rw-rw-r-- 1 user user  4559 Dec 30 18:22 log.md
-rw-rw-r-- 1 user user 60569 Dec 30 18:22 proof.md
-rw-rw-r-- 1 user user  9242 Dec 30 18:22 summary.json
drwxrwxr-x 2 user user  4096 Dec 30 17:39 runs
-rw-rw-r-- 1 user user  5758 Dec 30 18:22 sources.md
drwxrwxr-x 2 user user  4096 Dec 30 17:39 src
-rw-rw-r-- 1 user user 27522 Dec 30 18:22 verify.py
````

## ASSISTANT  2026-12-30T18:22:51

Done.
