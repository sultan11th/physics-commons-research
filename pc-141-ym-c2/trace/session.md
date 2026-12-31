# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-141. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-30T22:47:43 to 2026-12-30T23:57:52.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-30T22:47:43

[Instruction text removed. It starts the work on PC-141 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-30T22:47:46

````
command:
cd /WORK/PC-8100231; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md; python3 -I /TOOLS/list_issues.py PC-8100231 | head -40; ls [agent-state path redacted] | head

description:
List folder contents and public issues on the problem
````

### TOOL RESULT  2026-12-30T22:47:47

````
Wed Dec 30 22:47:46 UTC 2026
.:
total 124
drwxrwxr-x    3 user user  4096 Dec 30 22:47 .
drwxrwxr-x 1689 user user 69632 Dec 30 22:47 ..
-rw-rw-r--    1 user user  9928 Dec 30 19:23 notes_statement.md
drwxrwxr-x    3 user user  4096 Dec 30 22:47 input
-rw-rw-r--    1 user user  7908 Dec 30 22:47 notes_plan.md
-rw-rw-r--    1 user user  4091 Dec 30 19:23 notes_literature.md

input:
total 92
drwxrwxr-x 3 user user  4096 Dec 30 22:47 .
drwxrwxr-x 3 user user  4096 Dec 30 22:47 ..
-rw-rw-r-- 1 user user     2 Dec 30 17:14 accepted_results.json
-rw-rw-r-- 1 user user  2655 Dec 30 19:55 earlier_notes.md
-rw-rw-r-- 1 user user 10424 Dec 30 19:52 earlier_review.md
drwxrwxr-x 2 user user  4096 Dec 30 19:40 earlier_work
-rw-rw-r-- 1 user user  4707 Dec 30 22:47 problem.json
-rw-rw-r-- 1 user user  5625 Dec 30 17:14 related_index.md
-rw-rw-r-- 1 user user 41386 Dec 30 17:14 related_issues.json
   44  1330  7908 notes_plan.md
   74  1889  9928 notes_statement.md
   37   636  4091 notes_literature.md
  155  3855 21927 total
0 issue(s) name PC-8100231
````

### TOOL CALL Bash  2026-12-30T22:47:47

````
command:
cd /WORK/PC-8100231; head -c 14000 notes_plan.md; echo; echo =======BRIEF; head -c 16000 notes_statement.md

description:
Read plan and brief
````

### TOOL RESULT  2026-12-30T22:47:47

````
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. Accepted results on it are partial results. For this session "the whole question" in the instructions means the MAIN TARGET below,
> complete and as stated. The right claim is "partial result", with the open rest of the block named plainly.
> For the public issue search use the parent number PC-141 and look for YM-C2 in the titles.
> **There is a finished, reviewed and unpublished result of ours in `input/earlier_work/`** (its out/ folder), with the notes of its session in `input/earlier_notes.md` and the last review in `input/earlier_review.md`. This session replaces it by a
> clearly stronger one. Read its proof.md first. Reuse every lemma and program that still serves, with full proofs, so that the new `out/` is self-contained and contains everything of value of the earlier one. Never mention "earlier_work" or an
> earlier version of ours in `out/`. If neither the main target nor a listed fallback is reached, write HOLD with the exact obstacle: the earlier result stays as it is, and a small addition is not worth a new version.
> [setup lines removed]
## Where we stand
The earlier work proves for every compact connected SEMISIMPLE gauge group, d >= 3, every coupling: static energies of charge assignments with equal centre class differ by at most C per changed site. So the string tension of the static energy depends on the centre class only (N-ality), and arXiv:1710.06509 names a direct proof of this universality as missing.
A reviewer calls it one-sided for the block: "the area law of the block is not touched". The aim now is to make the result bear on confinement itself, and to make it complete.

## Main target (at least two of the three theorems T1, T2, T3, each complete)

**T1 (all compact gauge groups, and unconditional confinement for whole classes).** Extend Theorem 1 to every compact connected Lie group, U(1) factors included (U(N), U(1) x SU(N), ...), and if possible to disconnected groups with a clean definition of the class (finite groups: say exactly what replaces the centre class, there the static charge can be screened only by the representations
generated by the plaquette weight near the trivial flux). The centre class of an irrep is the character of the centre, so for U(N) it contains the U(1) charge. New points: the centre is infinite, so the class flow takes values in a lattice, large fluxes of the U(1) part cost only Gaussian weight, and a cluster can carry a large central flux which cannot be thrown away. Compare q and q' with the SAME class
flow, so that the U(1) part of the flux stays unchanged and only the semisimple part is cut. Check the comparison lemma for this.
Then use what is known in three dimensions for a central U(1): "A short proof of confinement in three-dimensional lattice gauge theories with a central U(1)" (cited in input/problem.json, open it, find the exact hypotheses, the representat
[... 13849 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:47:47

````
command:
cd /WORK/PC-8100231; head -c 12000 notes_literature.md; echo; head -c 5000 input/problem.json

description:
Read prior work notes and problem statement
````

### TOOL RESULT  2026-12-30T22:47:48

````
[setup line removed]

Note: this search was made for the earlier, weaker target. It is a start. Repeat it for the main target of notes_plan.md.
Two independent searches of 30 December 2026. The second one is in `notes_plan_review.md`, section Public work, and corrects the first.

# Prior work, YM-C2 (30 December 2026)

## What was searched

- Bodies of all posts in `blocks.json` (YM-C2, YM-C7, YM-C3): words N-ality, half-integer, screen, static potential, representation, Polyakov, transfer matrix, spin network, adjoint. No comparison between two charges was found.
- Newer public posts with parent PC-141: 49 posts, titles and result lines only (`runs/issues141.log`). None compares representations. The YM-B17 posts treat screened charges at strong coupling.
- Web: 10 queries with different wordings (N-ality theorem, half-integer spin, SU(3) triality and sextet, inequalities between Wilson loops, transfer matrix with static charges, gluon screening proof, Nissim, sector comparison without physics words, truncation of Littlewood-Richardson coefficients). Two of them in extended mode.
- Zenodo: 50 queries. The first 11 were useless, because plain words are joined by OR. The later 39 used quotes, AND and title fields (`runs/zenodo2.log`, `runs/zdesc.log`, `runs/zenodo3.log`).
- arXiv papers opened through the local tool: 1407.4128, 1710.06509. arXiv:2605.16162v2 was read from the cached PDF with Ghostscript, because pdftotext is missing.

## Known, must not be claimed as new

1. **Bounded potential for every zero-N-ality charge, SU(N), all couplings, d >= 3.** Eriksson, Zenodo 25744995 (v2, 29 December 2026), Theorem 2.2: 0 <= V(R,L) <= 2 E_gluelump <= -8 ln r_mu + 4(8d-19) beta, all L >= 4. v1 is of 29 November. The same author has the adjoint SU(2) case with an extra adjoint coupling in Zenodo 24653402. The proof uses a decoupled plaquette state times the vacuum. It is unreviewed and I did not check it fully, but the idea is simple and looks right. **So the integer-spin half of the original target is public.**
2. Perimeter lower bound for center-neutral loops: #4243 (A), #4258 (B). Nissim, arXiv:2605.16162v2, Theorem 1.1: SO(3), strong coupling, almost every coupling. Remark 1.4 there states the expected screening criterion for general charges but only for charges that can be screened completely.
3. Transfer matrix with static charges, positivity of the Wilson coefficients, Polyakov loops as sector traces: standard.
4. Large link spins are strongly suppressed in the SU(2) transfer matrix: Yates, Zenodo 25585722 (23 December 2026, abstract read only). It is about a global cutoff error, not about charges. Cite it.
5. Static SU(2) and SU(3) charges at weak coupling: Yates, Zenodo 25551751 (logarithmic lower bound), Takada, Zenodo 25668413 (abstracts read only). No comparison of charges of the same class.
6. Strong-coupling bounds for k-strings: Eriksson, Zenodo 24648765 (abstract and a word search only). The lower bound depends on N-ality, but no equality of tensions is claimed in what I read.
7. Hives, Horn inequalities and saturation (Knutson-Tao). The dominance order on dominant weights is standard. Look up exact theorem numbers before citing. They were not opened here.

## Open according to the literature

- arXiv:1710.06509, introduction: "The lack of a direct proof of the expected universality of string tension, specially for finite N, calls for a new perspective on the problem."
- arXiv:1407.4128 calls the statement "generally accepted" and gives the physical screening picture.

## What is new

For charges that feel the center (half-integer spin for SU(2), nonzero triality for SU(3)) nobody was found who bounds V_rho - V_rho' uniformly in R at even one coupling. The tensor-product truncation lemma for SU(3) was not found either (two web queries and two Zenodo queries).

## Limits of the search

Titles and abstracts decide most of the Zenodo screening. The bodies of the 49 newer posts were not all opened. Posts of other collections were not searched. 
[... 4784 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:47:50

````
command:
cd /WORK/PC-8100231; find input/earlier_work -type f | xargs ls -la | head -40; cat input/earlier_notes.md; head -c 10500 input/earlier_review.md

description:
Read earlier notes and review
````

### TOOL RESULT  2026-12-30T22:47:50

````
-rw-rw-r-- 1 user user  9898 Dec 30 19:54 input/earlier_work/README.md
-rw-rw-r-- 1 user user  4846 Dec 30 19:54 input/earlier_work/check_output.txt
-rw-rw-r-- 1 user user  2600 Dec 30 19:55 input/earlier_work/log.md
-rw-rw-r-- 1 user user 43204 Dec 30 19:54 input/earlier_work/proof.md
-rw-rw-r-- 1 user user  7967 Dec 30 19:54 input/earlier_work/summary.json
-rw-rw-r-- 1 user user  3569 Dec 30 19:54 input/earlier_work/sources.md
-rw-rw-r-- 1 user user 46798 Dec 30 19:54 input/earlier_work/verify.py
# notes (session start 2026-12-30 19:23Z)
KEY PROOF (much simpler than plan Route 1), found 19:3xZ:
- l(lam)=max<lam,coroot>. r'_e = minuscule(class r_e) + 2 N_e rho inside W, N_e = sum of t_x over plaquette loops p_x. Site lemma: Klimyk + (difference of two minuscules is W-conj to minuscule) + semigroup property of allowed tuples.
- cost: log k(r)/k(r') <= -a2 U(E(W)) + C1 U(dW) + C2|W|, U=sum l log(1+l)
- W_n = cubes around charge. stop at first n with U(dW_n) <= eps (U(E(W_n))+|W_n|). Before: growth (1+eps)^n. One class per n, NO entropy. sum_n exp(-c(1+eps)^n + C n^D) < inf.
- Stronger: Schatten-M norm triangle inequality gives Tr_{S(q')}T^M <= C^M Tr_{S(q)}T^M for all M>=1 => finite temperature Polyakov correlators of the same class comparable.
- Thm 2: class transport along links costs C per link.
- keep SU(2) explicit constant 218.3 (old cluster proof) as separate theorem.
DETAILS
- G semisimple ok. (W): a w(l)-a' <= u=log k(0)/k <= A(w+1), w=t log(1+t) Wilson any faithful V, w=t^2 heat kernel.
- one Theorem with class flow kappa on links: |log Tr_{S(q)}T^M - log Tr_{S(q')}T^M| <= C M (#diff sites + |supp kappa|).
- t_x = sum cut l + l(R) + 2D; eps=a/(4(C1+1)); total sum_n exp(-(a/4)(1+eps)^(n-1) + C(2n+1)^D)
- verify claims: 1 S3 identity+trace ineq, SU(2) bigon chain end-to-end; 2 site lemma (Klimyk, many groups); 3 weights intervals; 4 fill+stopping on lattice; 5 SU(2) 218.3 (old cluster proof); 6 d=2 fails all G.
- Wilson loop tension equality: not proved (overlap); decorated loops have rate exactly E.
SELF-REVIEW (list of [setup file] step 3)
- Direction: only printed constants 218.3/922.3 (upper, tested hi(C)<=lo(printed)). Lemma 3: a w-a1 tested lo(u)>=hi, A tested hi(u)<=lo. tail enclosures [0,1]*tail one-sided ok (positive terms).
- Printed numbers: 218.2839 is the truncated computed value, 218.3 is the claim. Chain numbers are floats, quoted with "about".
- PASS meaning: each line names finite test, theorem rests on proof.
- Lemma ends: k=0 in Lemma 4 (eta trivial, delta=0), trivial centre (m_0 only), corner of free box with D=2 (only 2 inner links) ok, L=3 torus (W_1 = all), n(r) at whole slice, M=1, lambda=0 in Lemma 3, K=1 in Lemma 8. Lemma 8 reduction to triples reordered before capping (old order had a gap: intermediates may exceed K+1).
- Model: E from Polyakov loops, Wilson only upper bound.
- Claim type: partial result (block = area law).
- Closest: Eriksson 25744995, Kanazawa 0808.3442.
REVISION 19:52Z: all 8 review points treated. Extra finding: #4243 covers class zero for every compact connected G at T=0 (novelty wording corrected). Chain = Proposition 3 (proved with D=2 constants).
[setup line removed]
Closest earlier result: L. Eriksson, Zenodo 25744995 v2 (29 Dec 2026, unrefereed), zero-N-ality charges of SU(N) have a bounded static potential at all couplings, d >= 3. Nothing found that compares two charges of the same nonzero class.
[setup line removed]

## Does it settle the whole question?

Question, part by part (input/problem.json):
1. "3D isotropic SU(2) Wilson theory, action and loop in the defining rep": not touched as such. The result holds in a 
[... 9609 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:47:52

````
command:
cd /WORK/PC-8100231; cat input/related_index.md | cut -c1-900; python3 -I /TOOLS/list_issues.py PC-141 > /tmp/pc141_issues.txt 2>&1; wc -l /tmp/pc141_issues.txt; head -3 /tmp/pc141_issues.txt | cut -c1-300; grep -n "YM-C2\|YM-C7\|YM-C3" /tmp/pc141_issues.txt | cut -c1-260 | head -40

description:
Read related index and list parent issues
````

### TOOL RESULT  2026-12-30T22:47:53

````
# Public posts on block YM-C2 of PC-141 (full bodies in related_issues.json)

- #4731 by hmyuuu, 2026-12-21, accepted: [PC-141] Solution: Logarithmic perimeter gain up to b^(1/4) and Haar total-variation bounds for 3D SU(2) Wilson rectangles (Yang–Mills Track C, Block YM-C2)
  Result: Uniformly over all free-box subsequential limits $\mu$ on $\mathbb{Z}^3$, all positions and coordinate orientations, and all integers $R, T \ge 1$ with $P = 2(R+T)$ and $m = \min(R,T)$, we prove: 1. **Logarithmic gain up to $b^{1/4}$ (Eq. 1):** With an absolute finite constant $C$ and $b \ge 1$, $|\mu W| \le \exp\left[-\frac{P}{b} \left\{\frac{3}{4\pi} \log(\min(m, b^{1/4})) - C\right\}\right]$. 2. **Explicit all-coupling bounds (Eq. 2):** For every $b > 0$, $|\mu W| \le (1 + 3/(4b))^{-\max(R,T)/2}$ and (for $m \ge 6$) $|\mu W| \le (1 + 123/(116b))^{-\{2(R-6)_+ + 2(T-6)_+\}/2}$ via a 13-link cross-section stencil. 3. **Full holonomy distribution (Section 8):** Using spherical harmonics on $S^3$, the total-variation distance of the loop holonomy from Haar measure obeys the same logarithmic coefficient up to the $b^{1/4}$ cutoff. The proof is purely local on finite free boxes wit
- #6645 by DTitovAI, 2026-12-24, accepted: [PC-141] Solution: YM-C2 — Logarithmic perimeter gain up to β_W^(2/7) for SU(2) rectangles and a conditional area law
  Result: Let β = β_W = 2b, where b multiplies the full real trace. Set P = 2(R+T), m = min(R,T) and W equal to the half trace of the rectangle. 1. For β ≥ 1 and all positive integer R,T, with one absolute finite C, $$ |\mu W|\le \exp\!\left[-\frac P\beta\left(\frac3{4\pi}\log\min(m,\beta^{2/7})-C\right)\right]. $$ The one-loop holonomy distance to Haar in total variation is at most 27 times the same bound. This also works for Wilson Gibbs states. The coefficient of log β in the saturated bracket increases from 3/(16π) to 3/(14π). This is an asymptotic comparison up to additive constants. A triangular choice of plaquettes, an odd cubic integral estimate and matching the face Haar powers in two different gauges give the cell bound. A transverse comparison after conditional averaging gives the endpoint without a logarithmic loss. 2. At fixed b, if the three ordinary ratios in (15) 
- #7221 by DavetheSlayer, 2026-12-25, accepted: [PC-141] Solution: YM-C2 — 3D SU(2) Wilson-rectangle perimeter gain to β_W^{3/10}, Haar TV prefactor 10, and sharpened conditional area law
  Result: 1. **Theorem 1 , Unconditional Logarithmic Perimeter Gain up to $\beta_W^{3/10}$ & Sharp Haar TV Prefactor $10$:** For every $\beta = \beta_W = 2b \ge 1$, every free-box subsequential thermodynamic limit (and every infinite-volume Wilson Gibbs state) $\mu$ of 3D isotropic defining $SU(2)$ Wilson theory, and all positive integers $R, T \ge 1$ ($P = 2(R+T)$, $m = \min(R, T)$), $$\max\!\left\{|\mu W(R, T)|,\; \tfrac{1}{10}\|\mathcal{L}_\mu(U_{\partial(R, T)}) - \mathrm{Haar}_{SU(2)}\|_{\mathrm{TV}}\right\} \le \exp\!\left[-\frac{P}{\beta}\left(\frac{3}{4\pi}\log\min(m, \beta^{3/10}) - C\right)\right].$$ - Strictly advances the cutoff from $\beta^{1/4}$ (#4731) and $\beta^{2/7}$ (#6645) to **$\beta^{3/10}$** (pure, with no $\log\log\beta$ loss, improving the cell threshold from $\beta \ge A d^7$ to $\beta \ge A d^5$), raising the saturated $\log\beta$ coefficient from $\frac{3}{14\
- #8995 by xiaohuang-6, 2026-12-26, accepted: [PC-141] Solution (YM-C2): 3D SU(2) perimeter gain to beta_W^(5/16), Haar TV prefactor 29/20, and fractional-q conditional area law to rho=1/19 (partial result)
  Result: Let $\beta = \beta_W = 2b \ge 1$, $P = 2(R + T)$, $m = \min(R, T)$, and $W(R, T) = \frac{1}{2}\operatorname{Re}\operatorname{Tr} U_{\partial(R, T)}$. 1. **Theorem 1 (Unconditional Logarithmic Perimeter Gain to $\beta^{5/16}$ & Haar TV Prefactor $29/20$).** There exists an absolute constant $C > 0$ such that for all $\beta \ge 1$, all free-box subsequential limits (and infinite-volume Wilson Gibbs states) $\mu$, and all inte
[... 1904 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:47:56

````
command:
cd /WORK/PC-8100231; grep -n -i "N-ality\|screen\|string tension\|4243\|4258\|static\|tension\|Polyakov\|representation\|U(1)\|flux" /tmp/pc141_issues.txt | cut -c1-330 | head -40; sed -n 1,140p input/earlier_work/proof.md

description:
Search issues for related topics and read earlier proof part 1
````

### TOOL RESULT  2026-12-30T22:47:56

````
6:  [PC-141] Solution: YM-E1, partial: the first doubling of a scale-invariant flux response in 4D SU(2) at every coupling (Lean 4), and the comparison a loss at al
10:  [PC-141] Solution: YM-E1, partial: elastic walls, an exact formula for the change of flux response under doubling, and its sign at the first doubling in 4D SU(2
11:  Result: Pure $SU(2)$ Wilson theory in four dimensions, box $\{0,\dots,L\}^4$ with all faces fixed at an abelian background of uniform flux $t$, free energy $F_L(t)$, and $\widetilde J_L=F_L''(0)/L^4$, so that $\widetilde J_1=\beta$. **Formula.** Attach the links of the four median walls of the box of side $2R$ to the backgr
38:  [PC-141] Solution: YM-E4 — A positive-density obstruction and the resolution of four-rectangle static-force measurements
54:  [PC-141] Solution: YM-B18 — Sharp projected areas and charge growth for three-dimensional U(1) loops
55:  Result: Take compact U(1) in three dimensions with one weight per geometric face, free boundary and fixed $b>0$ in $\exp(b\cos\theta)$, or Villain Fourier weights $\exp(-\alpha n^2)$ with $\alpha>0$. I propose log-concavity of $W(kJ)$ in integer $k$ for every integral 1-cycle and a sharp upper bound $\exp(-\sigma A_{\rm pro
66:  [PC-141] Solution: YM-B17 — The bare Wilson screening threshold and its approach for compact matrix groups
67:  Result: For compact $G\subset O(D)$, weight $\exp(b\sum_p\operatorname{Tr}U_p)$, continuous representation $\sigma:G\to O(q)$, $d\ge3$, $b>0$ and $6(d-1)(1-e^{-4Db})<1$, I propose $V_\infty=2M$, taking infinite volume first, then time at fixed separation, then separation. Here $M$ is the infimum of the one-source energies o
75:  Result: For $d\ge2$, $U(N)$ and $SU(N)$, $N\ge2$, with exponent $Nb\sum_p\operatorname{Re}\operatorname{Tr}U_p$, put $x=2(d-1)b$. For $0<b<(\sqrt5-1)/[8(d-1)]$, the proposed bound on normalized defining rectangles is $|\mathbb E W(R,T)|\le[2b/(1/2-x-2x^2+2b)]^{RT}$ in free boxes and arbitrary infinite-volume Gibbs states, a
79:  Result: For $Q_N(b)=Z_{2N}(b)/Z_N(b)^{16}$ in the defining $SU(2)$ model on periodic four-cubes with exponent $b\sum_p\operatorname{Tr}U_p$, I propose $Q_{16}(b)<0.967864$ for all $b\ge10$. If every eigenvalue ratio in a single-winding flux sector were at most $317/500$, a positive combination of four short correlations wou
83:  Result: On the periodic four-dimensional lattice of side $N$ with $SU(2)$ initial law proportional to $e^{-\beta E}$ relative to product Haar measure, take $E=\sum_p(1-\operatorname{Tr}H_p/2)$, $0\le\beta<\infty$, a fixed center, integer $128\le R\le N/16$, $V_R=(2R+1)^4$ and $\epsilon>0$. For $x=(4\beta+1)\epsilon/(6V_R)<1
114:  [PC-141] Solution: YM-R12 and YM-R15, twisted slab in 4D SU(2): full transfer gap >= c(B)/N and electric flux tension >= c(B)/N^2 along a refining sequence, wit
130:  [PC-141] Solution: YM-E1 and YM-E7 — Exact axial flux dominance and a one-cube decision between a periodic gap and eight low levels
143:  Result: SU(2), Wilson weight exp(-beta (1 - Re tr U_p / 2)), beta = 4/g_0^2, four dimensions, short plane N x N with one unit of 't Hooft flux, third side M. For every eps in (0,1) there are C(eps) and m(eps) such that for all N >= 1, all beta >= C(eps) N^4 and all M >= 2 m(eps) N, the gap of the transfer operator on the s
158:  [PC-141] YM-B17 — The bare Wilson screening threshold and its approach at strong coupling
166:  [PC-141] Solution: YM-E1 — Seven of eight neutral SU(2) flux completions force an eight-level vacuum cluster if their total purity is high
170:  [PC-141] Solution: YM-B18, 3D U(1) string tension >= 3D Ising interface tension at K = log(I0/I1)/2, area law for b <= 1.529
171:  Result: For compact U(1) on the 3D lattice with weight exp(b sum cos theta_p), let kappa(b) = (1/2) log(I_0(b)/I_1(b)). For every b > 0, every free finite box and every R x T rectangle in it, the Wilson loop is at most exp(-tau(kappa(b)) RT), where tau(K) is the interface tension of the 3D Ising model at coupling K. This g

[... 23633 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T22:47:57

````
command:
cd /WORK/PC-8100231; sed -n 141,420p input/earlier_work/proof.md

description:
Read earlier proof part 2
````

### TOOL RESULT  2026-12-30T22:47:57

````
- (ii) for each $y\in W$, $y\ne x$, with $x\in p_y$: $2t_y\rho_0$ on the two links of $p_y$ at $x$, and 0 on all other links and for the charge.

In (i) the sum of the classes is $\mathrm{div}([r]+\kappa)(x)-[q_x]=[q'_x]+\mathrm{div}\,\kappa(x)-[q_x]=0$. The irreps other than the two on $\epsilon,\epsilon'$ have levels with sum at most $2D+\sum_{\partial W}\ell(r_e)+\ell_{\mathcal R}\le2t_x$. So Lemma 4 applies. In (ii) there is an invariant, since $2t_y\rho_0$ is self-dual. By Lemma 5 the sum of all these labels has an invariant. The sum is $r'$ at $x$ with the charge $q_x$. $\square$

**Cost.** Let $U(F)=\sum_{e\in F}w(\ell(r_e))$ for a set $F$ of links.

**Lemma 7.** In the situation of Lemma 6
$$\sum_{e\in E(W)}\big(u(r'_e)-u(r_e)\big)\le-a\,U(E(W))+C_1\,U(\partial W)+C_2'|W|,$$
with $P=4D-2$, $J=2DP$, $c_1=1+2HP(\ell_{\mathcal R}+2D)$ and
$$C_1=4A\,\beta_{2H(J+1)},\qquad C_2'=D\big(A(1+w((J+1)c_1))+a'\big).$$

*Proof.* A plaquette that contains the link $e$ has the two ends of $e$ and two more sites, and there are at most $2(D-1)$ such plaquettes. So at most $2+4(D-1)=P$ sites $x$ have $e\in p_x$. Since $\lceil s/2\rceil\le s$ for integers $s\geq0$, $t_x\le\sum_{\partial W\ni e'\ni x}\ell(r_{e'})+\ell_{\mathcal R}+2D$. So
$$\ell(r'_e)\le1+2HN_e\le c_1+2H\sum_{x:e\in p_x}\ \sum_{e'\in\partial W,e'\ni x}\ell(r_{e'}).$$
The double sum has at most $J$ terms. A sum of $J+1$ terms is at most $J+1$ times the largest one, and $w$ is nondecreasing and nonnegative. So
$$w(\ell(r'_e))\le w((J+1)c_1)+\beta_{2H(J+1)}\sum_{x:e\in p_x}\ \sum_{e'\in\partial W,e'\ni x}w(\ell(r_{e'})).$$
Sum over $e\in E(W)$. Each $e'\in\partial W$ has one end $x$ in $W$, and $p_x$ has four links. So $U(\partial W)$ appears at most four times. Moreover $|E(W)|\le D|W|$. Now use $u(r'_e)\le A(w(\ell(r'_e))+1)$ and $u(r_e)\ge aw(\ell(r_e))-a'$. $\square$

## 5. The stopping radius and the proof of Theorem 1

**One step.** Let $q',q$ have values in $\mathcal R$. Suppose that either

- (A) they differ only at the site $o$, and $[q_o]=[q'_o]$, $\kappa=0$, or
- (B) they differ at most at the two ends $o,y$ of a link $e_0$, and $[q]-[q']=\mathrm{div}\,\kappa$ with $\kappa$ zero off $e_0$.

In case (B) $e_0\in E(W_n)$ for all $n\ge1$ by (G3).

*The radius.* We may lower $a$, so let $a\le2$. Put
$$\varepsilon=\frac a{4(C_1+1)},\qquad Z_n(r)=U(E(W_n))+|W_n| .$$
For a labelling $r$ let $n(r)$ be the smallest $n\ge1$ with $U(\partial W_n)\le\varepsilon Z_n(r)$. It exists, because $\partial W_n=\emptyset$ when $W_n$ is the whole slice. If $n<n(r)$, then by (G3) $E(W_n)\cup\partial W_n\subset E(W_{n+1})$ and
$$Z_{n+1}\ge Z_n+U(\partial W_n)>(1+\varepsilon)Z_n .$$
Since $Z_1\ge1$,
$$Z_{n(r)}(r)\ge(1+\varepsilon)^{n(r)-1}.\tag{3}$$

*The classes.* Let $B_n=E(W_n)\cup\partial W_n$ be the set of links that touch $W_n$. The event $n(r)=n$ depends only on $r|_{B_n}$. For $n\ge1$ take all labellings $r_B$ of $B_n$ with $n(r_B)=n$ such that $(r_B,q')$ is allowed at all sites of $W_n$. For each of them take $r'$ from Lemma 6 (condition (1) holds at the sites of $W_n$) and the operators $D_{r_B,j}$ of Section 2 with $W=W_n$. A block $r$ of $S(q')$ is hit by $n=n(r)$ and $r_B=r|_{B_n}$ and by no other pair. For this pair $\sum_jD_{r_B,j}^*D_{r_B,j}$ is the identity on the block. So $\sum_iD_i^*D_i=1$ on $S(q')$.

*The weights.* For an index of radius $n$, Lemma 7 and $C_1U(\partial W_n)=(C_1+1)U(\partial W_n)-U(\partial W_n)\le\frac a4Z_n-U(\partial W_n)$ give
$$\log w_i=\sum_{e\in E(W_n)}(u(r'_e)-u(r_e))\le-\frac{3a}4U(E(W_n))-U(\partial W_n)+\Big(C_2'+\frac a4\Big)|W_n|$$
$$\le-\frac a4Z_n-\frac a2\sum_{e\in B_n}w(\ell(r_e))+\Big(C_2'+\frac a2\Big)|W_n| .$$

*The sum.* Every plaquette with a link in $B_n$ contains a site of $W_n$, and a site lies on at most $2D(D-1)$ plaquettes. So $\mathrm{osc}\mathcal V_i\le4D(D-1)\|\varphi\|_\infty|W_n|$. For given $r_B$ the number of $j$ is at most the dimension of the product of all spaces at $W_n$, so at most $d_{\mathcal R}^{|W_n|}\prod_{
[... 15899 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:06:11

````
command:
cd /WORK/PC-8100231; mkdir -p out/src out/runs dl t; cp input/earlier_work/log.md t/old_log.md; date -u > t/start.txt
cat > notes.md <<'E'
# notes (session start 2026-12-30 22:47Z)
KEY PLAN FOR T3 (found 23:0xZ)
- temporal gauge, slice Hilbert space, T. Charge rho at x0=(-a,0). Right half = z>=0. A_j=rho(line x0->plane) e_j.
- N = closed span of words (right functions, T) A_j Omega. RP at plane z=0: <Psi,T^t Psi> <= C_Psi W_rho(2a,t)^{1/2} for Psi in words. So V_plain(2a) <= 2 E(q) for every q with rho at x0, rest of charges at z>=0, IF N = whole sector.
- N = whole: commutant C (projection) of {T, right functions, right gauge}. Eliminate layer by layer:
  S1 remove h-link kernel when dressed translation known (K_h injective). S2 vertical link e with one unknown plaquette: C_w m_w S m_w' = m_w S m_w' C_w' => D=m^-1 C m indep of w, m^2 D = D* m^2 => D commutes with functions of the staple. Gauss gives next h translation.
  S3 below x0 (Gauss contains rho): localise kernel at w'=w, derivative: Phi' = -(1/(q+1)) dr(X) Theta_1 => C commutes with N_i^X = d_i^X - dr(X)/(q+1), commutators of i != j give dr([X,Y]).
- infinite volume: limit state of tori, local normality, T injective via X=e^{-V/2}X0 e^{V/2}.
- THEN V_rho'(2a) <= 2E_rho'(a) <= 2E_rho(a)+4C <= 2V_rho(a)+4C : equal tensions of plain loops in a class.
- concavity in R and T (RP) => W(R,T) <= exp(-sigma R T) with sharp sigma.
T2: W^{N,Y}_rho(R,T) <= exp(-RT (E_flux(c;N,Y)-C)/N). For fixed transverse Y: flux = static = plain tension, by cutting (one-sided Theorem 1 with arbitrary source charge, Lemma 1(b)).
T1: relative condition (W): u(lam)-u(m_[lam]). Heat kernel ok for U(N). Wilson U(N): gain weakens to l^2/n at large U(1) charge n => open.
Negative control: bigon chain: plain rho loop has R e(rho,rho), static screened => plain != static there (no plaquettes across sites).
E
P=/TOOLS/read_paper.py; python3 -I $P 2602.00436 | head -45
UA="Mozilla/5.0 (compatible; generic-research-client)"
for q in '"string tension" AND "N-ality" AND lattice' '"Wilson loops" AND "N-ality" AND "string tension" AND proof' '"static potential" AND "Wilson loop" AND overlap AND lattice AND theorem' '"center class" AND "Wilson loop"' '"plain Wilson loop"' '"electric flux" AND "string tension" AND lattice AND proof' '"half-integer spin" AND "Wilson loop"'; do echo "== $q"; curl -s -A "$UA" -G "https://zenodo.org/api/records" --data-urlencode "q=$q" -d sort=mostrecent -d size=12 | python3 -I -c "import sys,json
try:
  d=json.load(sys.stdin)
  print(d['hits']['total'])
  for h in d['hits']['hits']: print(h['id'],h['metadata'].get('publication_date'),h['metadata']['title'][:130])
except Exception as e: print('err',e)"; done

description:
Save notes, open the central U(1) paper, and search Zenodo for prior work
````

### TOOL CALL WebSearch  2026-12-30T23:06:12

````
query:
rigorous proof string tension of Wilson loop depends only on N-ality lattice gauge theory transfer matrix static charges all couplings

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T23:06:13

````
query:
lattice gauge theory Wilson loop overlap with ground state static potential nonzero proof reflection positivity "static potential" equals Wilson loop string tension theorem

mode:
standard
````

### TOOL CALL Bash  2026-12-30T23:06:15

````
command:
UA="Mozilla/5.0 (compatible; generic-research-client)"; for q in "N-ality" "string tension representation Wilson loop" "static charges same centre class"; do echo "== $q"; curl -s -A "$UA" -G "https://hexagonmath.org/api/v1/works" --data-urlencode "q=$q" | head -c 1500; echo; done; grep -n -i "lower bound\|perimeter\|adjoint" /tmp/pc141_issues.txt | cut -c1-260 | head -12

description:
Search Hexagon and parent issues
````

### TOOL RESULT  2026-12-30T23:06:18

````
cache file: /PAPERS/2602.00436.txt (583 lines)
# A short proof of confinement in three-dimensional lattice gauge theories with a central $\mathrm{U}(1)$

arXiv:2602.00436 (fetched 2026-12-28)

## Abstract

Pure lattice gauge theories in three dimensions are widely expected to confine. A rigorous proof of confinement for three-dimensional $\mathrm{U}(1)$ lattice gauge theory with Villain action was given by Göpfert and Mack. Beyond the abelian case, rigorous confinement results are comparatively scarce; one general mechanism applies when the gauge group has a central copy of $\mathrm{U}(1)$. Indeed, combining a comparison inequality of Fr{ö}hlich with earlier work of Glimm and Jaffe yields confinement with a logarithmically growing quark-antiquark potential for this class of theories. The purpose of this note is to give a short, self-contained proof of this classical result for three-dimensional Wilson lattice gauge theory: when $G\subseteq \mathrm{U}(n)$ contains the full circle of scalar matrices $\{zI:\ |z|=1\}$, rectangular Wilson loops obey an explicit upper bound of the form $\lvert\langle W_\ell\rangle\rvert \le n\exp\{-c(1+n\beta)^{-1}T\log(R+1)\}$.

Full text source: arxiv html

section headings:
   11: # A short proof of confinement in three-dimensional lattice gauge theories with a central $\mathrm{U}(1)$
   18: ###### Abstract
   39: ## 1 Lattice gauge theories and Wilson loops
   69: ## 2 Quark confinement
   88: ## 3 Confinement in 3D lattice gauge theories
  102: ###### Theorem 3.1 .
  110: ### History.
  121: ### Idea of the proof.
  132: ### On the stronger area law.
  143: ## 4 Proof
  147: ###### Lemma 4.1 .
  155: ###### Proof.
  256: ###### Corollary 4.2 .
  264: ###### Proof.
  285: ###### Lemma 4.3 .
  293: ###### Proof.
  412: ###### Proof of Theorem 3.1 .
  512: ## References
== "string tension" AND "N-ality" AND lattice
4
24648765 2026-11-29 Exact k-String Tension Enclosures, Z_N-Graded Homological Weight Floors, Antisymmetric-Symmetric Binding Dichotomy, and Constructi
24644536 2026-11-29 Exact Plaquette Chromatic Number, Prefix-Free Surface Entropy, and Certified Volume-Uniform String-Tension Lower Bounds for d-Dime
24151207 2026-11-11 APF Paper 29 — Plaquette Representation Dominance in SU(2) and SU(3) Lattice Gauge Theory
19820930 2026-04-27 Colour Confinement from the Z3 Vacuum Topology of Modular Entropic Gravity
== "Wilson loops" AND "N-ality" AND "string tension" AND proof
0
== "static potential" AND "Wilson loop" AND overlap AND lattice AND theorem
0
== "center class" AND "Wilson loop"
0
== "plain Wilson loop"
0
== "electric flux" AND "string tension" AND lattice AND proof
3
25749159 2026-12-29 The string tension of SU(2) lattice gauge theory on a small twisted torus times a plane: the exponent at weak coupling
25730698 2026-12-28 Two inequalities on periodic boxes of one size, and a spectral gap in three dimensions
25551756 2026-12-22 An upper bound on the string tension of three-dimensional SU(2) lattice gauge theory at weak coupling
== "half-integer spin" AND "Wilson loop"
1
24787977 2026-12-03 Gauge and Flavour Structure of a Chiral Three-Valent Elastic Network: From Normal Modes to Particle Phenomenology
````

### TOOL RESULT  2026-12-30T23:06:23

````
Web search results for query: "rigorous proof string tension of Wilson loop depends only on N-ality lattice gauge theory transfer matrix static charges all couplings"

Links: [{"title":"On the representation (in)dependence of kš‘˜k-strings in pure Yang-Mills theory via supersymmetry","url":"https://ar5iv.arxiv.org/html/1710.06509"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/0604055v1"},{"title":"High Energy Physics - Theory","url":"https://arxiv.org/abs/hep-th/0604055"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/hep-th/0604055"},{"title":"worktribe.com","url":"https://durham-repository.worktribe.com/OutputFile/1237977"},{"title":"Universality of k-string Tensions from Holography and the Lattice","url":"https://arxiv.org/pdf/hep-th/0604055"},{"title":"String tensions in deformed Yang-Mills theory","url":"https://arxiv.org/pdf/1708.08821"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1101.5344"},{"title":"Magnetic monopoles and center vortices as gauge-invariant topological defects simultaneously responsible for confinement","url":"https://arxiv.org/pdf/0802.3829"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-lat/0209088"}]

The search didn't turn up a rigorous proof. The sources mostly say that one doesn't exist yet, at least at finite N.

- **The expected result:** A 2017 paper notes that the general lore is that the string tension cannot depend on the representation, and instead can only depend on its N-ality.
- **The proof gap:** That same paper says it is extremely difficult to provide a direct mathematical proof of such an intuitive argument; the strong coupling nature of QCD hinders the chances to find such proof. A companion paper says the N-ality dependence was shown only in the 't Hooft large-N limit, leaving behind the finite N case with no direct answer.
- **Holographic and large-N results:** An AdS/CFT analysis (Armoni and Lucini, hep-th/0604055) finds that the Wilson loop goes as dim R times exp(−σ_k A), so the tension depends only on N-ality while the prefactor depends on the representation. The same paper reports that the strong-coupling lattice expansion shows representation dependence at finite N, which the authors treat as an artifact.
- **Lattice side:** Armoni and Lucini re-analyse existing lattice data and argue it supports universality. A 2017 paper also proposes a continuity between super Yang-Mills on R³×S¹ and pure Yang-Mills to study this, but it says a proof of the continuity is still lacking.
- **Related work:** Papers on deformed Yang-Mills and on center vortices argue for N-ality dependence through symmetry or vortex arguments. These are arguments, not proofs for general couplings.

Net: N-ality dependence of the asymptotic string tension is the standard expectation and has support from large-N, holographic, and lattice results. I found no rigorous proof for finite N and arbitrary couplings. The searches didn't cover recent work from the last few months, so a specialised search on mathematical-physics preprints may turn up more.


````

### TOOL RESULT  2026-12-30T23:06:25

````
Web search results for query: "lattice gauge theory Wilson loop overlap with ground state static potential nonzero proof reflection positivity "static potential" equals Wilson loop string tension theorem"

Links: [{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1908.09178v2"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2605.02156"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1908.09178v1"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2502.14421"},{"title":"Inequalities for Wilson loops, cusp singularities, area law and shape of a drum","url":"https://arxiv.org/pdf/hep-th/0702123"},{"title":"QCD forces and heavy quark bound states","url":"https://arxiv.org/pdf/hep-ph/0001312"},{"title":"Absence of confinement in the absence of vortices","url":"https://arxiv.org/pdf/hep-lat/9806030"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2502.14421"},{"title":"Reflection-Positive Construction of a Four-Dimensional SU(N) Yang-Mills Theory with Mass Gap and Confinement","url":"https://arxiv.org/pdf/2606.19362"},{"title":"Reflection Positive Doubles","url":"https://arxiv.org/pdf/1607.07126"}]

The search didn't turn up a source that proves the specific claim you asked about, that the Wilson loop overlaps nonzero with the ground state. It did turn up related results, which I've paraphrased below.

- **Static potential from Wilson loops:** The static potential is defined as the large-time limit of the logarithm of the rectangular Wilson loop, scaled by time. The large T behavior of $\ln W(T,R)$ is described by the static heavy-quark potential $V(R) = -\lim_{T \to \infty} \frac{1}{T} \ln W(T, R)$. The ground-state identification is the step that relies on the transfer-matrix picture, which the sources discuss but do not fully prove in the snippets.
- **Reflection positivity and convexity:** Reflection positivity of Euclidean correlators is the tool used for the main inequalities. One review says reflection positivity of Euclidean n-point functions implies convexity of the static potential, V''(r) ≤ 0. A separate paper notes that the potential V(R) cannot grow faster than linearly, which follows from the same inequalities.
- **String tension is a different quantity:** Linear growth of the potential at large distance is the source of the string tension, but the potential itself is not the string tension. The area-law statement is about the Wilson loop decaying with area, not the potential. The Z2 paper gives a related area-law statement: the expectation value of a gauge-invariant loop operator decays as the exponential of minus the area.
- **Caveat on reflection positivity:** Reflection positivity is not universally established for every lattice model. One Z2 paper states that reflection positivity is not yet proved (and may actually be false). This matters for any proof that relies on it. For standard Wilson-action gauge theories, a 2016 paper states that by a miracle, this action also gives a reflection-positive expectation.

Overall, the results support reflection positivity giving convexity and linear-growth bounds on the static potential. They do not directly establish a nonzero ground-state overlap or a theorem that equates the static potential with the string tension. If you need the overlap statement specifically, the Osterwalder–Seiler and Osterwalder–Schrader literature, or the transfer-matrix arguments cited in the 2026 Yang–Mills survey, would be the next places to look.


````

### TOOL RESULT  2026-12-30T23:06:27

````
== N-ality
{"works":[],"page":{"limit":20,"next_cursor":null,"has_more":false,"total":0}}
== string tension representation Wilson loop
{"works":[],"page":{"limit":20,"next_cursor":null,"has_more":false,"total":0}}
== static charges same centre class
{"works":[],"page":{"limit":20,"next_cursor":null,"has_more":false,"total":0}}
74:  [PC-141] Solution: YM-B13 — A perimeter-free Wilson area bound uniform in rank at fixed ’t Hooft coupling
162:  [PC-141] YM-B13 — A rank-uniform Wilson area bound without a perimeter factor
194:  [PC-141] Solution: YM-C11 — a 0.477505 lower bound for the 4D SU(3) Wilson plaquette at b = 2
````

## ASSISTANT  2026-12-30T23:07:00

Nothing public covers this claim so far. Next is a numerical test of the irreducibility step and of V_plain(2a) ≤ 2E(a) on small finite-group slices.

### TOOL CALL Bash  2026-12-30T23:07:15

````
command:
cd /WORK/PC-8100231; cat > t/ladder.py <<'E'
import numpy as np, itertools, sys
def group(gens):
    key=lambda m: tuple(np.round(m.ravel(),6)+0.0)
    els=[np.eye(len(gens[0]),dtype=complex)]; idx={key(els[0]):0}; i=0
    while i<len(els):
        for g in gens:
            m=els[i]@g
            if key(m) not in idx: idx[key(m)]=len(els); els.append(m)
        i+=1
    n=len(els); mul=np.array([[idx[key(a@b)] for b in els] for a in els]); inv=np.array([int(np.where(mul[i]==0)[0][0]) for i in range(n)])
    return np.array(els),mul,inv
def S3():
    c,s=np.cos(2*np.pi/3),np.sin(2*np.pi/3); R=np.array([[c,-s],[s,c]],complex); F=np.diag([1,-1]).astype(complex); return group([R,F])
def D4(): return group([np.array([[0,-1],[1,0]],complex),np.diag([1,-1]).astype(complex)])
def SL23():
    i=np.array([[1j,0],[0,-1j]]); j=np.array([[0,1],[-1,0]],complex); k=i@j; return group([i,(-np.eye(2)+i+j+k)/2])
class Ladder:
    """slice {-n..n} x {0,1}; axes = dressed rungs w_{-n..n}; trailing axes = charge indices (rho at x0=(-a,0), rho* at z=c)"""
    def __init__(s,G,n,b,rep=None,a=None,c=None,couple=True):
        s.V,s.mul,s.inv=G; s.g=len(s.V); s.n=n; s.N=2*n+1; s.rep=rep; s.a=a; s.c=c
        ch=np.real(np.trace(s.V,axis1=1,axis2=2)); s.f=np.exp(b*ch); s.phi=b*ch*(1 if couple else 0)
        s.Kw=s.f[s.mul[:,s.inv]]           # f(w w'^-1)
        s.f0=s.f/ s.f.sum(); s.Kw=s.Kw/s.f.sum()
        s.P=np.exp(s.phi[s.mul[:,s.inv]]/2) # e^{phi(w w'^-1)/2}
    def half(s,x):
        for i in range(s.N-1):
            sh=[1]*x.ndim; sh[i]=sh[i+1]=s.g; x=x*s.P.reshape(sh)
        return x
    def Kh(s,x,z,y):  # link between z and the next layer closer to the plane; z<0 or z>0
        axes=range(0,z+s.n+1) if z<0 else range(z+s.n,s.N)
        out=np.zeros_like(x)
        for t in range(s.g):
            u=x
            for ax in axes:
                p=s.mul[t] if y==0 else s.mul[:,s.inv[t]]
                u=np.take(u,p,axis=ax)
            if s.rep is not None and y==0:
                if z<0 and -s.a<=z: u=np.moveaxis(np.tensordot(np.conj(s.rep[t]).T,u,axes=(1,s.N)),0,s.N)
                if z>0 and s.c>=z: u=np.moveaxis(np.tensordot(s.rep[t].T,u,axes=(1,s.N+1)),0,s.N+1)
            out+=s.f0[t]*u
        return out
    def T(s,x):
        x=s.half(x)
        for i in range(s.N): x=np.moveaxis(np.tensordot(s.Kw,x,axes=(1,i)),0,i)
        for z in range(-s.n,s.n+1):
            if z: 
                for y in (0,1): x=s.Kh(x,z,y)
        return s.half(x)
    def power(s,x,it):
        r=[]
        for _ in range(it):
            x=x/np.linalg.norm(x); y=s.T(x); r.append(np.vdot(x,y).real); x=y
        return x/np.linalg.norm(x),r
def run(G,n,b,rep,a,it=60,seed=1,couple=True):
    L=Ladder(G,n,b,couple=couple); Om,r0=L.power(np.ones((L.g,)*L.N,complex),it); lam0=r0[-1]
    d=rep.shape[1]; rng=np.random.default_rng(seed)
    P=Ladder(G,n,b,rep,a,a,couple=couple); x=Om[...,None,None]*np.eye(d); _,rp=P.power(x,it)
    y=rng.normal(size=x.shape)+0j; _,re=P.power(y,2*it)
    H=Ladder(G,n,b,rep,a,0,couple=couple); y=rng.normal(size=x.shape)+0j; _,rh=H.power(y,2*it)
    l=lambda r:-np.log(np.array(r)/lam0)
    return l(rp)[-1],l(rp)[-2],l(re)[-1],l(rh)[-1]
if __name__=="__main__":
    for name,G in (("S3",S3()),("D4",D4())):
        for b in (0.15,0.4,0.8):
            for n,a in ((1,1),(2,1),(2,2)):
                for cp in (True,False):
                    v=run(G,n,b,G[0],a,40,couple=cp); print(name,"b",b,"n",n,"a",a,"coupled",cp,"Vplain(2a)=%.6f (prev %.6f) E(2a)=%.6f 2E(a)=%.6f"%(v[0],v[1],v[2],2*v[3]), "OK" if v[0]<=2*v[3]+1e-6 else "VIOL",flush=True)
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=4; time timeout 550 $PY -I t/ladder.py

description:
Test the plain versus static energy inequality on finite-group ladder slices

timeout:
600000
````

### TOOL RESULT  2026-12-30T23:15:37

````
S3 b 0.15 n 1 a 1 coupled True Vplain(2a)=5.037208 (prev 5.037208) E(2a)=5.037209 2E(a)=5.037209 OK
S3 b 0.15 n 1 a 1 coupled False Vplain(2a)=5.037306 (prev 5.037306) E(2a)=5.037306 2E(a)=5.037306 OK
S3 b 0.15 n 2 a 1 coupled True Vplain(2a)=5.037208 (prev 5.037208) E(2a)=5.037208 2E(a)=5.037209 OK
S3 b 0.15 n 2 a 1 coupled False Vplain(2a)=5.037306 (prev 5.037306) E(2a)=5.037306 2E(a)=5.037306 OK
S3 b 0.15 n 2 a 2 coupled True Vplain(2a)=10.074417 (prev 10.074417) E(2a)=10.074417 2E(a)=10.074417 OK
S3 b 0.15 n 2 a 2 coupled False Vplain(2a)=10.074612 (prev 10.074612) E(2a)=10.074612 2E(a)=10.074612 OK
S3 b 0.4 n 1 a 1 coupled True Vplain(2a)=2.871501 (prev 2.871501) E(2a)=2.871665 2E(a)=2.871742 OK
S3 b 0.4 n 1 a 1 coupled False Vplain(2a)=2.880630 (prev 2.880630) E(2a)=2.880630 2E(a)=2.880630 OK
S3 b 0.4 n 2 a 1 coupled True Vplain(2a)=2.871459 (prev 2.871459) E(2a)=2.871488 2E(a)=2.871702 OK
S3 b 0.4 n 2 a 1 coupled False Vplain(2a)=2.880630 (prev 2.880630) E(2a)=2.880630 2E(a)=2.880630 OK
S3 b 0.4 n 2 a 2 coupled True Vplain(2a)=5.742675 (prev 5.742675) E(2a)=5.742713 2E(a)=5.742959 OK
S3 b 0.4 n 2 a 2 coupled False Vplain(2a)=5.761259 (prev 5.761259) E(2a)=5.761259 2E(a)=5.761259 OK
S3 b 0.8 n 1 a 1 coupled True Vplain(2a)=1.083407 (prev 1.083407) E(2a)=1.089547 2E(a)=1.113113 OK
S3 b 0.8 n 1 a 1 coupled False Vplain(2a)=1.351417 (prev 1.351417) E(2a)=1.351417 2E(a)=1.351417 OK
S3 b 0.8 n 2 a 1 coupled True Vplain(2a)=1.042030 (prev 1.042030) E(2a)=1.051836 2E(a)=1.080747 OK
S3 b 0.8 n 2 a 1 coupled False Vplain(2a)=1.351417 (prev 1.351417) E(2a)=1.351417 2E(a)=1.351417 OK
S3 b 0.8 n 2 a 2 coupled True Vplain(2a)=2.040595 (prev 2.040595) E(2a)=2.042607 2E(a)=2.121555 OK
S3 b 0.8 n 2 a 2 coupled False Vplain(2a)=2.702834 (prev 2.702834) E(2a)=2.702834 2E(a)=2.702834 OK
D4 b 0.15 n 1 a 1 coupled True Vplain(2a)=5.173100 (prev 5.173100) E(2a)=5.173100 2E(a)=5.173100 OK
D4 b 0.15 n 1 a 1 coupled False Vplain(2a)=5.173166 (prev 5.173166) E(2a)=5.173166 2E(a)=5.173166 OK
D4 b 0.15 n 2 a 1 coupled True Vplain(2a)=5.173100 (prev 5.173100) E(2a)=5.173100 2E(a)=5.173100 OK
D4 b 0.15 n 2 a 1 coupled False Vplain(2a)=5.173166 (prev 5.173166) E(2a)=5.173166 2E(a)=5.173166 OK
D4 b 0.15 n 2 a 2 coupled True Vplain(2a)=10.346200 (prev 10.346200) E(2a)=10.346200 2E(a)=10.346200 OK
D4 b 0.15 n 2 a 2 coupled False Vplain(2a)=10.346331 (prev 10.346331) E(2a)=10.346331 2E(a)=10.346331 OK
D4 b 0.4 n 1 a 1 coupled True Vplain(2a)=3.167897 (prev 3.167897) E(2a)=3.167968 2E(a)=3.167978 OK
D4 b 0.4 n 1 a 1 coupled False Vplain(2a)=3.171895 (prev 3.171895) E(2a)=3.171895 2E(a)=3.171895 OK
D4 b 0.4 n 2 a 1 coupled True Vplain(2a)=3.167889 (prev 3.167889) E(2a)=3.167958 2E(a)=3.167970 OK
D4 b 0.4 n 2 a 1 coupled False Vplain(2a)=3.171895 (prev 3.171895) E(2a)=3.171895 2E(a)=3.171895 OK
D4 b 0.4 n 2 a 2 coupled True Vplain(2a)=6.335694 (prev 6.335694) E(2a)=6.335772 2E(a)=6.335785 OK
D4 b 0.4 n 2 a 2 coupled False Vplain(2a)=6.343789 (prev 6.343789) E(2a)=6.343789 2E(a)=6.343789 OK
D4 b 0.8 n 1 a 1 coupled True Vplain(2a)=1.597078 (prev 1.597078) E(2a)=1.602186 2E(a)=1.607179 OK
D4 b 0.8 n 1 a 1 coupled False Vplain(2a)=1.706995 (prev 1.706995) E(2a)=1.706995 2E(a)=1.706995 OK
D4 b 0.8 n 2 a 1 coupled True Vplain(2a)=1.589812 (prev 1.589812) E(2a)=1.592823 2E(a)=1.601409 OK
D4 b 0.8 n 2 a 1 coupled False Vplain(2a)=1.706995 (prev 1.706995) E(2a)=1.706995 2E(a)=1.706995 OK
D4 b 0.8 n 2 a 2 coupled True Vplain(2a)=3.163160 (prev 3.163160) E(2a)=3.165883 2E(a)=3.186590 OK
D4 b 0.8 n 2 a 2 coupled False Vplain(2a)=3.413991 (prev 3.413991) E(2a)=3.413991 2E(a)=3.413991 OK

real	8m22.201s
user	30m25.379s
sys	2m57.395s
````

### TOOL CALL Bash  2026-12-30T23:16:02

````
command:
cd /WORK/PC-8100231; cat > t/lad2.py <<'E'
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ladder import *
from scipy.sparse.linalg import eigsh,LinearOperator
def lanc(T,x,m):
    sh=x.shape; Q=[x.ravel()/np.linalg.norm(x)]; al=[];be=[]
    for k in range(m):
        w=T(Q[-1].reshape(sh)).ravel(); al.append(np.vdot(Q[-1],w).real)
        for _ in range(2):
            for q in Q: w=w-np.vdot(q,w)*q
        n=np.linalg.norm(w)
        if n<1e-11: break
        be.append(n); Q.append(w/n)
    A=np.diag(al)+np.diag(be[:len(al)-1],1)+np.diag(be[:len(al)-1],-1); return np.linalg.eigvalsh(A)[-1]
def top(T,sh):
    N=int(np.prod(sh)); return eigsh(LinearOperator((N,N),matvec=lambda v:T(v.reshape(sh)).ravel(),dtype=complex),k=1,which='LA',tol=1e-10,ncv=24)[0][0]
g,b,n,a,cp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
G={"S3":S3,"D4":D4,"SL":SL23}[g](); rep=G[0]; d=2
L=Ladder(G,n,b,couple=cp); Om,r=L.power(np.ones((L.g,)*L.N,complex),25 if g!="SL" else 15); l0=lanc(L.T,Om,8)
P=Ladder(G,n,b,rep,a,a,couple=cp); H=Ladder(G,n,b,rep,a,0,couple=cp); x=Om[...,None,None]*np.eye(d)
vp=-np.log(lanc(P.T,x,14)/l0); e2=-np.log(top(P.T,x.shape)/l0); e1=-np.log(top(H.T,x.shape)/l0)
print(g,"b",b,"n",n,"a",a,"coupled",cp,"Vplain(2a)=%.8f E(2a)=%.8f 2E(a)=%.8f"%(vp,e2,2*e1),"Vp>=E:",vp>=e2-1e-8,"Vp<=2E(a):",vp<=2*e1+1e-8)
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
( for c in "S3 0.4 1 1 1" "S3 0.8 1 1 1" "S3 1.5 1 1 1" "S3 1.5 1 1 0" "D4 0.8 1 1 1" "D4 1.5 1 1 1" "SL 0.8 1 1 1" "SL 0.8 1 1 0" "S3 0.8 2 1 1" "S3 0.8 2 2 1" "S3 1.5 2 2 1" "S3 2.5 1 1 1"; do echo $c; done ) | timeout 170 xargs -P 12 -L1 $PY -I t/lad2.py 2>&1 | sort

description:
Rerun the inequality test with Lanczos on parallel cases

timeout:
200000
````

### TOOL RESULT  2026-12-30T23:16:09

````
D4 b 0.8 n 1 a 1 coupled 1 Vplain(2a)=1.59707816 E(2a)=1.59707816 2E(a)=1.60717893 Vp>=E: True Vp<=2E(a): True
D4 b 1.5 n 1 a 1 coupled 1 Vplain(2a)=0.08173050 E(2a)=0.08173050 2E(a)=0.08457769 Vp>=E: True Vp<=2E(a): True
S3 b 0.4 n 1 a 1 coupled 1 Vplain(2a)=2.87150091 E(2a)=2.87150091 2E(a)=2.87174234 Vp>=E: True Vp<=2E(a): True
S3 b 0.8 n 1 a 1 coupled 1 Vplain(2a)=1.08340735 E(2a)=1.08340735 2E(a)=1.11311269 Vp>=E: True Vp<=2E(a): True
S3 b 0.8 n 2 a 1 coupled 1 Vplain(2a)=1.04202981 E(2a)=1.04202981 2E(a)=1.08074675 Vp>=E: True Vp<=2E(a): True
S3 b 0.8 n 2 a 2 coupled 1 Vplain(2a)=2.04059504 E(2a)=2.04059504 2E(a)=2.12155458 Vp>=E: True Vp<=2E(a): True
S3 b 1.5 n 1 a 1 coupled 0 Vplain(2a)=0.33904749 E(2a)=0.33904749 2E(a)=0.33904749 Vp>=E: True Vp<=2E(a): True
S3 b 1.5 n 1 a 1 coupled 1 Vplain(2a)=0.03774601 E(2a)=0.03774601 2E(a)=0.03873553 Vp>=E: True Vp<=2E(a): True
S3 b 1.5 n 2 a 2 coupled 1 Vplain(2a)=0.05720799 E(2a)=0.05720799 2E(a)=0.05828339 Vp>=E: True Vp<=2E(a): True
S3 b 2.5 n 1 a 1 coupled 1 Vplain(2a)=0.00056064 E(2a)=0.00056064 2E(a)=0.00056254 Vp>=E: True Vp<=2E(a): True
SL b 0.8 n 1 a 1 coupled 0 Vplain(2a)=2.02012822 E(2a)=2.02012822 2E(a)=2.02012822 Vp>=E: True Vp<=2E(a): True
SL b 0.8 n 1 a 1 coupled 1 Vplain(2a)=1.98631273 E(2a)=1.98631273 2E(a)=1.98916274 Vp>=E: True Vp<=2E(a): True
````

### TOOL CALL Bash  2026-12-30T23:18:57

````
command:
cd /WORK/PC-8100231; cat >> notes.md <<'E'
## State after 1st numerics (t/lad2.py, Lanczos, S3/D4/SL(2,3) ladders): Vplain(2a)=E(2a) <= 2E(a) in all 12 cases. (Power iteration in t/ladder.py was NOT converged for E, ignore its E values.)
## Final theorem list
Th1 comparison: (a) M=inf, any compact connected G with relative (W), kappa=0, ONE-SIDED with arbitrary source charge q' (Lemma 1(b), no entropy sum); (b) semisimple: all M, class flows.
Th2 plain<=2 static: infinite volume limits of tori, and finite slices [-n,n]xY, Y product of cycles>=3 (need q=2(D-1)>=2 verticals per site for S3).
Th3 sigma_W(rho) depends on class only, W<=exp(-sigma R T) all R,T, sharp. RP site+link => concave in R.
Th4 flux: W^{N,Y}<=exp(-RT(e_N(c)-C)/N); tubes: flux=static=plain.
Limit space: ultraproduct, H=closure{X Omega_n}, X local ops. T preserves H and is injective: X=e^{-V_F/2}X0e^{V_F/2}: XT=TX', and TX=X''T for X=e^{V_F/2}X0e^{-V_F/2}.
S3 weak commutation with G'=d_i+mu-dr/(q+1), G'^* too => N_i skew part. core argument: m Theta S' m maps core to core.
E
cd input/earlier_work; grep -n "^def \|^class \|^import\|^from\|^if __name__" verify.py; sed -n '/^if __name__/,$p' verify.py; tail -40 verify.py; cat check_output.txt | cut -c1-260

description:
Save theorem list and inspect the earlier checker
````

### TOOL RESULT  2026-12-30T23:18:57

````
4:import itertools, sys
5:from collections import defaultdict
6:from math import factorial
7:from fractions import Fraction as Fr
8:import mpmath
9:import numpy as np
10:from mpmath import iv
14:def lo(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[0])     # exact end points as plain numbers
15:def hi(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[1])
17:def claim(n, ok, text):
21:def inv2(t): return sum(t) % 2 == 0 and 2 * max(t) <= sum(t)       # invariants for SU(2) labels n = 2J
25:def bessel(n, b):                    # enclosure of I_n(b), b a positive Fraction
37:def cartan(t, n):
48:class Lie:
141:def claim2():
187:def q_iv(b): return iv.mpf(b.numerator) / b.denominator
189:def lem_const(b, v, lV, kap):
197:def w_iv(l): return l * iv.log(iv.mpf(1 + l))
199:def mult_series(g, tops, nmax):
215:def claim3():
253:def finite_group_test():
360:def sixj(a, b, c, d, e, f):                                        # arguments are twice the spins, Racah's formula
375:def chain_test(b, N=22, Jm=9):
408:def claim1():
428:class Slice:
454:def split(X, W):
459:def stop(X, g, r, o, eps, w):                     # first radius n >= 1 with w(cut) <= eps (w(inside) + number of sites)
466:def fill(X, g, r, W, inn, cut, lR, flow, loops=True):
480:def inv3np(x, c, d):                              # closed criterion for SU(3) triples, x = arrays of labels (Begin, Mathieu, Walton)
486:def allowed_at(g, legs):
500:def legs_at(X, g, r, q, x):
503:def random_labels(X, g, o, rnd):
527:def chain_fill_test(rnd, tests=300):
557:def claim4():
600:def phi2(n, K):
604:def su2_constant(b, D, lab):         # upper bound for |E(n) - E(n+2)|, torus slice of dimension D
615:def clusters(mmax):                  # connected link sets attached to two squares at 0 in Z^2
636:def cover_test():                    # Section 6: the class of a labelling is fixed by the labels on B
657:def claim5():
696:def claim6():
        print("  SU(2), d=%d, b=%s: |E(1/2)-E(3/2)| per charge <= %s (computed upper end %s)" % (D + 1, b, up, mpmath.nstr(hi(C), 7)))
    cnt, pl = clusters(4)
    ok &= all(cnt[m] <= 2 ** 8 * 4 ** (2 * m + 16) and pl[m] <= 4 * (m + 7) for m in range(5))
    print("  attached clusters of 0..4 links: %s, plaquettes touched at most %s" % (cnt, pl))
    claim(5, ok and bad == 0 and ctl > 0, "the printed SU(2) constants in interval arithmetic, and all steps of their derivation on finite ranges (all labels: written proof)")

# ---------------------------------------------------------------- d = 2, no plaquette in the slice
def claim6():
    ok = True
    for b in (Fr(1, 2), Fr(1), Fr(3)):
        u = [iv.log(bessel(1, 2 * b) / bessel(n + 1, 2 * b)) for n in range(12)]
        ok &= all(lo(u[n + 1]) > hi(u[n]) for n in range(11))
        for R in (1, 4, 9):
            L = R + 1 + int(mpmath.ceil(hi(R * u[3] / u[1])))
            V = {}
            for n in (1, 3):
                c = [(R * u[r] + (L - R) * u[s], r, s) for r in range(12) for s in range(8) if inv2((r, s, n))]
                best = min(c, key=lambda t: hi(t[0])); ok &= best[1:] == (n, 0) and all(x[1:] == best[1:] or lo(x[0]) > hi(best[0]) for x in c); V[n] = best[0]
            ok &= lo(V[3] - V[1]) > 0
        print("  SU(2), b=%s: V(3/2)-V(1/2) = R*%s on a long ring" % (b, mpmath.nstr(lo(u[3] - u[1]), 6)))
    for name, g, top, rho in (("SU(3)", Lie("A", 2), (1, 0), (1, 1)), ("G2", Lie("G", 2), next(l for l in ((1, 0), (0, 1)) if Lie("G", 2).dim(l) == 7), None)):
        rho = rho or top; v = g.dim(top); b = Fr(1); N = 40; Sr = mult_series(g, [top], N); f = [iv.mpf(1)]
        for n in range(1, N + 2): f.append(f[-1] * q_iv(b) / (2 * n))
        tail = f[N + 1] * iv.mpf(2 * v) ** (N + 1) * 2; assert v * b < (N + 2) / 2
        P = [l for l in itertools.product(range(7), repeat=2) if g.lev(l) <= 6]
        k = {l: (sum((f[n] * Sr[n][l] for n in range(N + 1) if l in Sr[n]), iv.mpf(0)) + iv.mpf([0, 1]) * tail) / g.dim(l) for l in P}
        u = {l: iv.log(k[(0, 0)] / k[l]) for l in P}; um = 
[... 5626 more characters cut ...]
````

## ASSISTANT  2026-12-30T23:19:20

Now I'll write the new checker parts: an exact mod-p rank test of the irreducibility step, the plain versus static test, flux on Z2 tubes, and the derivative identity.

### TOOL CALL Bash  2026-12-30T23:19:50

````
command:
cd /WORK/PC-8100231; sed -n 1,20p input/earlier_work/verify.py; sed -n 375,426p input/earlier_work/verify.py; cat > t/new_parts.py <<'E'
# ================================================================ plain loops (Theorems 2 to 4)
def finite_group(gens):                    # list of matrices, product table, inverses
    key = lambda m: tuple(np.round(np.asarray(m, float).ravel(), 6) + 0.0)
    els = [np.eye(len(gens[0]))]; idx = {key(els[0]): 0}; i = 0
    while i < len(els):
        for g in gens:
            m = els[i] @ g
            if key(m) not in idx: idx[key(m)] = len(els); els.append(m)
        i += 1
    mul = np.array([[idx[key(a @ b)] for b in els] for a in els])
    return np.array(els), mul, np.argmin(mul, axis=1)
G_S3 = finite_group([np.array([[0., -1], [1, -1]]), np.array([[0., 1], [1, 0]])])     # integer matrices, a 2-dimensional irrep
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
U_S3 = finite_group([np.array([[c3, -s3], [s3, c3]]), np.diag([1., -1])])
U_D4 = finite_group([np.array([[0., -1], [1, 0]]), np.diag([1., -1])])

PR = 1048573                               # a prime below 2^20
def rank_mod(A):                           # rank over the field with PR elements, a lower bound for the rank over Q
    A = np.array(A, dtype=np.int64) % PR; n, m = A.shape; r = 0; B = 48
    for c0 in range(0, m, B):
        c1 = min(m, c0 + B); r0 = r; mult = np.zeros((n, 0), dtype=np.int64); piv = []
        for c in range(c0, c1):
            nz = np.nonzero(A[r:, c])[0]
            if not len(nz): continue
            k = r + nz[0]
            if k != r: A[[r, k]] = A[[k, r]]; mult[[r, k]] = mult[[k, r]]
            f = np.zeros(n, dtype=np.int64); f[r + 1:] = A[r + 1:, c] * pow(int(A[r, c]), PR - 2, PR) % PR
            A[r + 1:, c0:c1] = (A[r + 1:, c0:c1] - f[r + 1:, None] * A[r, c0:c1]) % PR
            mult = np.hstack([mult, f[:, None]]); piv.append(c); r += 1
        if r > r0 and c1 < m:              # apply the same row operations to the columns on the right
            for i in range(r0, r):
                for j in range(r0, i): A[i, c1:] = (A[i, c1:] - mult[i, j - r0] * A[j, c1:]) % PR
            A[r:, c1:] = (A[r:, c1:] - (mult[r:].astype(float) @ A[r0:r, c1:].astype(float) % PR).astype(np.int64)) % PR
        if r == n: break
    return r

def word_span(G, m, depth, y0, coupled, seed, start):
    """left part of a slice: depths 1..depth, transverse path of m sites, charge at depth 1, transverse position y0.
    Dressed variables w[z][y] (link y -> y+1 at depth z). Rank of the span of words in the transfer matrix with
    prescribed right links, applied to a start vector. Exact arithmetic modulo PR with rational weights."""
    V, mul, inv = G; g = len(V); rng = np.random.default_rng(seed); nv = (m - 1) * depth; d = V.shape[1]
    ch = np.rint(np.trace(V, axis1=1, axis2=2)).astype(np.int64)
    f = 7 + 2 * ch + ch ** 2; P = (5 + ch) if coupled else np.ones(g, dtype=np.int64)     # f > 0 with positive coefficients, P = e^{phi/2}
    rot = np.rint(V).astype(np.int64)
    def half(x, R):                        # x has shape (g,)*nv + (d, columns), R = right links of the plane
        for y in range(m - 1):
            s = [1] * x.ndim; s[y] = g; x = x * (5 + ch)[mul[:, inv[R[y]]]].reshape(s) % PR          # plane to depth 1
            for z in range(depth - 1):
                s = [1] * x.ndim; s[z * (m - 1) + y] = g; s[(z + 1) * (m - 1) + y] = g
                x = x * P[mul[:, inv]].reshape(s) % PR
        return x
    def T(x, R1, R2):
        x = half(x, R2)
        for i in range(nv): x = np.moveaxis(np.tensordot(f[mul[:, inv]], x, axes=(1, i)) % PR, 0, i)
        for z in range(depth):
            for y in range(m):
                out = np.zeros_like(x)
                for t in range(g):
                    u = x
                    for zz in range(z, depth):
                        if y < m - 1: u = np.take(u, mul[t], axis=zz * (m - 1) + y)
                        if y > 0: u = np.take(u, mul[:, inv[t]], axis=zz * (m - 1) + y - 1)
                    if y == y0 and z == 0: u = np.moveaxis(np.tensordot(rot[inv[t]], u, axes=(1, nv)), 0, nv)
                    out = (out + f[t] * u) % PR
                x = out
        return half(x, R1)
    N = g ** nv * d; sh = (g,) * nv
    x = np.ones(sh + (d, d), dtype=np.int64) * np.eye(d, dtype=np.int64) if start == "line" else rng.integers(0, PR, sh + (d, 1))
    B = x.reshape(N, -1); r = B.shape[1]; new = B
    while True:
        Rs = [(rng.integers(0, g, m - 1), rng.integers(0, g, m - 1)) for _ in range(6)]
        cols = np.hstack([T(new.reshape(sh + (d, -1)), a, b).reshape(N, -1) for a, b in Rs])
        if cols.shape[1] > N + 8:          # random combinations keep the size small
            C = rng.integers(0, PR, (cols.shape[1], N + 8)); cols = np.hstack([(sum((cols[:, i:i + 64].astype(float) @ C[i:i + 64, j:j + 256].astype(float)) % PR for i in range(0, cols.shape[1], 64)) % PR).astype(np.int64) for j in range(0, N + 8, 256)])
        B2 = np.hstack([B, cols]); r2 = rank_mod(B2.T)
        if r2 == r or r2 == N: return r2, N
        r = r2; B = B2; new = cols

class Ladder:
    """slice {-n..n} x {0,1} for a finite group, dressed rungs w_{-n..n}, charge indices of rho at (-a,0) and rho* at (c,0)"""
    def __init__(s, G, n, b, rep=None, a=None, c=None):
        s.V, s.mul, s.inv = G; s.g = len(s.V); s.n = n; s.N = 2 * n + 1; s.rep, s.a, s.c = rep, a, c
        ch = np.trace(s.V, axis1=1, axis2=2); f = np.exp(b * ch); s.f = f / f.sum()
        s.K = s.f[s.mul[:, s.inv]]; s.P = np.exp(b * ch / 2)[s.mul[:, s.inv]]
    def half(s, x):
        for i in range(s.N - 1):
            sh = [1] * x.ndim; sh[i] = sh[i + 1] = s.g; x = x * s.P.reshape(sh)
        return x
    def T(s, x):
        x = s.half(x)
        for i in range(s.N): x = np.moveaxis(np.tensordot(s.K, x, axes=(1, i)), 0, i)
        for z in range(-s.n, s.n + 1):
            for y in (0, 1) if z else ():
                out = 0
                for t in range(s.g):
                    u = x
                    for ax in range(0, z + s.n + 1) if z < 0 else range(z + s.n, s.N): u = np.take(u, s.mul[t] if y == 0 else s.mul[:, s.inv[t]], axis=ax)
                    if s.rep is not None and y == 0 and -s.a <= z < 0: u = np.moveaxis(np.tensordot(s.rep[t].T, u, axes=(1, s.N)), 0, s.N)
                    if s.rep is not None and y == 0 and 0 < z <= s.c: u = np.moveaxis(np.tensordot(s.rep[t].T, u, axes=(1, s.N + 1)), 0, s.N + 1)
                    out = out + s.f[t] * u
                x = out
        return s.half(x)

def lanczos_top(T, x, m):                  # largest eigenvalue met by the start vector x
    sh = x.shape; Q = [x.ravel() / np.linalg.norm(x)]; al, be = [], []
    for _ in range(m):
        w = T(Q[-1].reshape(sh)).ravel(); al.append(Q[-1] @ w)
        for _ in range(2):
            M = np.array(Q); w = w - M.T @ (M @ w)
        n = np.linalg.norm(w)
        if n < 1e-11: break
        be.append(n); Q.append(w / n)
    k = len(al); return np.linalg.eigvalsh(np.diag(al) + np.diag(be[:k - 1], 1) + np.diag(be[:k - 1], -1))[-1]

def plain_static(G, n, a, b):
    rng = np.random.default_rng(5); d = G[0].shape[1]
    L = Ladder(G, n, b); Om = np.ones((L.g,) * L.N)
    for _ in range(25): Om = L.T(Om); Om /= np.linalg.norm(Om)
    l0 = lanczos_top(L.T, Om, 8); E = lambda x: -np.log(x / l0)
    P = Ladder(G, n, b, G[0], a, a); H = Ladder(G, n, b, G[0], a, 0); x = Om[..., None, None] * np.eye(d)
    return E(lanczos_top(P.T, x, 14)), E(lanczos_top(P.T, rng.normal(size=x.shape), 45)), E(lanczos_top(H.T, rng.normal(size=x.shape), 45))
E
cat > t/try.py <<'E'
import sys,time; import numpy as np
exec(open(sys.argv[1]).read())
w=sys.argv[2]; t=time.time()
if w=="r": 
    a=eval(sys.argv[3]); print(a, word_span(*([G_S3 if a[0]=="S3" else finite_group([np.array([[0.,-1],[1,0]]),np.diag([1.,-1])])]+list(a[1:]))), round(time.time()-t,1))
else:
    a=eval(sys.argv[3]); print(a, plain_static(*([U_S3 if a[0]=="S3" else U_D4]+list(a[1:]))), round(time.time()-t,1))
E
PY=/TOOLS/python3; export OMP_NUM_THREADS=1
{ echo 'r ("S3",2,2,0,True,1,"line")'; echo 'r ("S3",2,2,0,True,1,"rand")'; echo 'r ("S3",2,2,0,False,1,"line")'; echo 'r ("S3",3,1,1,True,1,"line")'; echo 'r ("S3",3,1,1,True,1,"rand")'; echo 'r ("D4",2,2,0,True,1,"line")'; echo 'r ("S3",3,2,1,True,1,"line")'; echo 'r ("S3",3,2,1,False,1,"line")'; echo 'e ("S3",1,1,0.8)'; echo 'e ("D4",1,1,0.8)'; echo 'e ("S3",2,2,0.8)'; } | sed 's/"/\\"/g' | timeout 170 xargs -P 11 -L1 $PY -I t/try.py t/new_parts.py 2>&1 | tail -30

description:
Write and try the new checker parts on parallel small cases

timeout:
200000
````

### TOOL RESULT  2026-12-30T23:19:57

````
#!/usr/bin/env python3
"""Checks for the comparison of static charges with equal centre class, every compact connected semisimple gauge group.
Integers and outward rounded intervals (mpmath.iv) where a claim line says so.  Exit code 0 only if all claims pass."""
import itertools, sys
from collections import defaultdict
from math import factorial
from fractions import Fraction as Fr
import mpmath
import numpy as np
from mpmath import iv
iv.prec = 360
mpmath.mp.prec = 400                 # plain numbers (end points, ceilings) carry more digits than the intervals
RES = {}
def lo(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[0])     # exact end points as plain numbers
def hi(x): return mpmath.mp.make_mpf(iv.convert(x)._mpi_[1])

def claim(n, ok, text):
    RES[n] = bool(ok)
    print("CLAIM %d: %s  %s" % (n, "PASS" if ok else "FAIL", text), flush=True)

def chain_test(b, N=22, Jm=9):
    """SU(2) on a chain of sites 0..R, two links between neighbours and one plaquette Re Tr U1 U2^-1 on them (floats).
    This graph is not a slice of Theorem 1.  It is covered by Proposition 3 of proof.md.  Everything factorizes over the
    plaquettes, so the energies and the traces are computed at every distance R."""
    X = {}; T = {}; ok = True
    k = [float(mpmath.besseli(n + 1, 2 * b)) / b for n in range(N + 1)]
    for l in range(Jm + 1):
        for r in range(l % 2, l + 1, 2):
            B = [(m, n) for m in range(N + 1) for n in range(N + 1) if inv2((m, n, l)) and inv2((m, n, r))]; at = {x: i for i, x in enumerate(B)}
            A = np.zeros((len(B), len(B)))
            for (m, n), i in at.items():
                for x in ((m + 1, n + 1), (m + 1, n - 1), (m - 1, n + 1), (m - 1, n - 1)):
                    if x in at:
                        A[i, at[x]] = np.sqrt((m + 1) * (n + 1) * (x[0] + 1) * (x[1] + 1)) * sixj(m, n, l, x[1], x[0], 1) * sixj(m, n, r, x[1], x[0], 1)
            ok &= abs(A - A.T).max() < 1e-12 and abs(np.linalg.eigvalsh(A)).max() < 2 + 1e-9
            w, v = np.linalg.eigh(A); e = v @ np.diag(np.exp(b * w / 2)) @ v.T
            X[l, r] = X[r, l] = (A, at); T[l, r] = T[r, l] = np.linalg.eigvalsh(e @ np.diag([k[m] * k[n] for m, n in B]) @ e)
    # independent check of the matrices: moments of the plaquette averaged over a whole block are Haar moments 1, 2, 5
    for (m, n) in ((0, 0), (1, 0), (2, 1), (3, 2)):
        for p, cat in ((2, 1), (4, 2), (6, 5)):
            t = sum((l + 1) * (r + 1) * np.linalg.matrix_power(A, p)[at[m, n], at[m, n]] for (l, r), (A, at) in X.items() if (m, n) in at)
            ok &= abs(t / ((m + 1) * (n + 1)) ** 2 - cat) < 1e-9
    out = {}
    for M in (1, 2, 4, 16, None):                                  # None: ground state energies
        S = np.array([[0.0 if (i + j) % 2 else (T[i, j].max() if M is None else (T[i, j].clip(0) ** M).sum()) for j in range(Jm + 1)] for i in range(Jm + 1)])
        P = np.eye(Jm + 1); G = []; lg = [0.0, 0.0]                      # logarithm of the scale for even and odd labels
        for R in range(1, 61):
            P = np.max(P[:, :, None] * S[None], axis=1) if M is None else P @ S
            for c in (0, 1): z = P[c, c]; P[c::2] /= z; lg[c] += np.log(z)
            G.append([(lg[0] - lg[q % 2] - np.log(P[q, q])) / (M or 1) for q in (1, 3, 5, 2, 4)])      # vacuum: P[0,0] = 1
        out[M] = np.array(G)
    return ok, out

def claim1():
    ok = True
    good, worst, control, rows, tests, tight = finite_group_test(); ok &= good
    print("  exact S3 gauge model: error of sum w O*TO = T is %.1e, with one plaquette dropped (control) %.1e" % (worst, control))
    print("  S3 trace inequalities Tr T^M (charge q') <= C^M Tr T^M (charge q): %d tests with M = 1..9, largest ratio of the two sides (power 1/M) %.3f" % (tests, tight))
    for b in (0.7, 1.5):
        flat = 0.0
        good, out = chain_test(b); ok &= good
        for M, G in out.items():
            d1, d2 = G[:, 1] - G[:, 0], G[:, 2] - G[:, 0]; slope = G[-1, 0] - G[-2, 0]
            
[... 1833 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:20:47

````
command:
cd /WORK/PC-8100231; cat >> t/new_parts.py <<'E'

def claim2():
    ok = True
    for args, full in ((("S3", 2, 2, 0, True, 1, "line"), True), (("S3", 2, 2, 0, True, 2, "random"), True), (("S3", 3, 1, 1, True, 3, "random"), True), (("D4", 2, 2, 0, True, 1, "line"), True),
                       (("S3", 3, 2, 1, True, 1, "line"), True), (("S3", 2, 2, 0, False, 1, "line"), False), (("S3", 3, 2, 1, False, 1, "line"), False)):
        r, N = word_span(*((G_S3 if args[0] == "S3" else U_D4,) + args[1:])); ok &= (r == N) == full
        print("  %s, %d transverse sites, left depth %d, %s start vector%s: the words span %d of %d dimensions (exact, modulo a prime)" % (args[0], args[1], args[2], args[6], "" if full else ", plaquettes between depth 1 and 2 removed (control)", r, N))
    for name, G, n, a, b in (("S3", U_S3, 1, 1, 0.4), ("S3", U_S3, 1, 1, 1.5), ("D4", U_D4, 1, 1, 0.8), ("S3", U_S3, 2, 1, 0.8), ("S3", U_S3, 2, 2, 0.8), ("S3", U_S3, 2, 2, 1.5)):
        vp, e2, e1 = plain_static(G, n, a, b); ok &= e2 - 1e-7 <= vp <= 2 * e1 + 1e-7
        print("  %s ladder slice {-%d..%d}, b=%s, half width a=%d: E(2a)=%.6f <= Vplain(2a)=%.6f <= 2E(a)=%.6f" % (name, n, n, b, a, e2, vp, 2 * e1))
    for b in (0.7, 1.5):                   # control: Proposition 3, no plaquette joins two sides of a site
        _, out, pl = chain_test(b); G = out[None]; V32 = G[:, 1] ; bad = [a for a in range(1, 31) if 2 * a * pl > 2 * V32[a - 1] + 1e-9]
        ok &= len(bad) > 0 and pl > G[-1, 0] - G[-2, 0] + 0.1
        print("  control, SU(2) chain of Proposition 3, b=%s: the plain loop of spin 3/2 has %.4f per step, the static energy grows by %.4f per step, and Vplain(2a) <= 2E(a) fails from a=%d on" % (b, pl, V32[-1] - V32[-2], bad[0]))
    claim(2, ok, "words fill the whole sector in exact finite models, and E(2a) <= Vplain(2a) <= 2E(a) in finite-group slices (floating point), with failing controls (all groups and infinite volume: written proof)")

def derivative_identity(b, q):             # Lemma 15: int f^q (d/ds f(e^{sX} t)) D(t) dt = -(1/(q+1)) dD(X) int f^{q+1} D dt for SU(2), D = spin 1/2 and spin 1
    sg = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); X = 1j * (0.3 * sg[0] - 0.7 * sg[1] + 0.5 * sg[2])
    x, wx = np.polynomial.legendre.leggauss(60); psi = (x + 1) * np.pi / 2; c, wc = np.polynomial.legendre.leggauss(12); ph = np.arange(24) * 2 * np.pi / 24
    L1 = R1 = 0; L2 = R2 = 0
    adj = lambda t: np.array([[0.5 * np.trace(sg[i] @ t @ sg[j] @ t.conj().T).real for j in range(3)] for i in range(3)])
    dad = np.array([[0.5 * np.trace(sg[i] @ (X @ sg[j] - sg[j] @ X)).real for j in range(3)] for i in range(3)])
    for p, wp in zip(psi, wx):
        for cc, w2 in zip(c, wc):
            for f1 in ph:
                s = np.sqrt(1 - cc * cc); n = np.array([s * np.cos(f1), s * np.sin(f1), cc]); t = np.cos(p) * np.eye(2) + 1j * np.sin(p) * np.tensordot(n, sg, axes=(0, 0))
                w = wp * w2 * np.sin(p) ** 2 / 48; f = np.exp(b * np.trace(t).real); g = w * f ** q * b * np.trace(X @ t).real * f; h = w * f ** (q + 1); A = adj(t)
                L1 = L1 + g * t; R1 = R1 + h * t; L2 = L2 + g * A; R2 = R2 + h * A
    n1, n2 = abs(R1).max(), abs(R2).max()
    return max(abs(L1 + X @ R1 / (q + 1)).max() / n1, abs(L2 + dad @ R2 / (q + 1)).max() / n2), abs(L1 + X @ R1 / q).max() / n1

def claim3():
    ok = True
    for b, q in ((0.6, 2), (1.3, 2), (0.6, 4)):
        e, c = derivative_identity(b, q); ok &= e < 1e-9 and c > 1e-3
        print("  derivative identity of Lemma 15 for SU(2), b=%s, q=%d: relative error %.1e, with the factor 1/q instead of 1/(q+1) (control) %.1e" % (b, q, e, c))
    for name, G, b in (("S3", U_S3, 0.8), ("S3", U_S3, 1.5), ("D4", U_D4, 0.8)):      # site reflection in a slice {-2..2} x {0,1}
        n = 2 if name == "S3" else 1; d = 2; L = Ladder(G, n, b); Om = np.ones((L.g,) * L.N)
        for _ in range(40): Om = L.T(Om); Om /= np.linalg.norm(Om)
        l0 = np.vdot(Om, L.T(Om)); F = {}
        for p in range(n + 1):
            for p2 in range(p, n + 1):
                S = Ladder(G, n, b, G[0], p, p2); x0 = Om[..., None, None] * np.eye(d) / np.sqrt(d); x = x0; F[p, p2] = [0.0]
                for t in range(6): x = S.T(x) / l0; F[p, p2].append(-np.log(np.vdot(x0, x)))
        bad = 0; cnt = 0
        for (p, p2), f in F.items():
            for t in range(1, 7):
                cnt += 2; bad += f[t] < (F[p, p][t] + F[p2, p2][t]) / 2 - 1e-9; bad += t < 6 and 2 * f[t] < f[t - 1] + f[t + 1] - 1e-9
        ok &= bad == 0
        print("  %s slice {-%d..%d}, b=%s: -log W is concave in the time extent and satisfies the site reflection inequality, %d tests, %d failures" % (name, n, n, b, cnt, bad))
    claim(3, ok, "the derivative identity and the two concavity inequalities behind Theorem 3 hold in the tested cases (Theorem 3 itself: written proof)")

class Z2Torus:                             # slice Z/N x {0,1}, links h(z,y) and v(z), all as signs, weight e^{b U_p}
    def __init__(s, N, b):
        s.N, s.b = N, b; n = 3 * N; s.n = n; I = np.arange(1 << n, dtype=np.int64); s.sg = lambda i: 1 - 2 * ((I >> i) & 1).astype(np.int8)
        V = np.zeros(1 << n)
        for z in range(N): V += b * (s.sg(2 * z) * s.sg(2 * z + 1) * s.sg(2 * N + z) * s.sg(2 * N + (z + 1) % N))
        s.e = np.exp(V / 2); s.th = np.tanh(b)
        s.Om = np.ones(1 << n)
        for _ in range(60): s.Om = s.T(s.Om); s.Om /= np.linalg.norm(s.Om)
        s.l0 = s.Om @ s.T(s.Om)
    def T(s, x):                           # K normalized to 1 on constants
        x = x * s.e
        for i in range(s.n):
            y = x.reshape(-1, 2, 1 << i); a, c = y[:, 0].copy(), y[:, 1].copy(); y[:, 0] = ((1 + s.th) * a + (1 - s.th) * c) / 2; y[:, 1] = ((1 - s.th) * a + (1 + s.th) * c) / 2
        return x * s.e
    def line(s, R):
        x = s.Om.copy()
        for z in range(R): x *= s.sg(2 * z)
        return x

def claim4():
    ok = True; ctl = 0
    for b in (0.3, 0.6, 1.0):
        fl, st = {}, {}
        for N in (3, 4, 5, 6):
            m = Z2Torus(N, b); fl[N] = -np.log(lanczos_top(m.T, m.line(N), 20) / m.l0); f = {}
            for R in range(1, N + 1):
                x0 = m.line(R); x = x0; f[R] = [0.0]
                for t in range(6): x = m.T(x) / m.l0; f[R].append(-np.log(x0 @ x))
                if N == 6 and R < N: st[R] = -np.log(lanczos_top(m.T, x0, 20) / m.l0)
            for R in f:
                for t in range(1, 7):
                    ok &= f[R][t] >= R * t * fl[N] / N - 1e-9; ctl += f[R][t] < 1.3 * R * t * fl[N] / N
                    if N % 2 == 0 and 1 < R < N: ok &= 2 * f[R][t] >= f[R - 1][t] + f[R + 1][t] - 1e-9
        dif = [st[R] - fl[R] for R in (3, 4, 5)]; ok &= max(map(abs, dif)) < 1
        print("  Z2, slices Z/N x {0,1}, b=%s: flux energies for N=3..6: %s, static energy minus flux energy at R=3,4,5: %s" % (b, " ".join("%.5f" % fl[N] for N in sorted(fl)), " ".join("%.5f" % x for x in dif)))
    ok &= ctl > 0
    print("  W(R,T) <= exp(-R T e_N/N) at all R <= N, T <= 6, and concavity in R for even N. Control: with 1.3 e_N the bound fails in %d cases" % ctl)
    claim(4, ok, "the flux bound of Theorem 4 (constant 0 for Z2) and the bounded difference of flux and static energies in an exactly solvable small model (floating point, all groups: written proof)")
E
$HOME/none 2>/dev/null; python3 -I - <<'E'
import re
o=open('input/earlier_work/verify.py').read(); n=open('t/new_parts.py').read()
o=o.replace('"""Checks for the comparison of static charges with equal centre class, every compact connected semisimple gauge group.','"""Checks for: plain Wilson loops of charges with equal centre class have the same string tension at every coupling.')
o=o.replace('''def inv2(t)''','''PART = {}
def part(n, ok, text):                 # the parts of claim 1 and claim 6
    PART[n] = bool(ok); print("  part %s: %s  %s" % (n, "ok" if ok else "FAILED", text), flush=True)

def inv2(t)''',1)
for k,l in ((1,'a'),(2,'b'),(3,'c'),(4,'d')):
    o=o.replace('def claim%d():'%k,'def part_%s():'%l).replace('    claim(%d, '%k,'    part("1%s", '%l)
o=o.replace('def claim6():','def part_6():').replace('    claim(6, ','    part("6", ')
o=o.replace('    out = {}\n    for M in (1, 2, 4, 16, None):','    out = {}; plain = np.log(T[0, 0].max() / T[3, 3].max())        # rate per step of the plain spin 3/2 line\n    for M in (1, 2, 4, 16, None):')
o=o.replace('    return ok, out\n','    return ok, out, plain\n').replace('good, out = chain_test(b)','good, out, _ = chain_test(b)')
i=o.index('for f in (claim1, claim2'); tail='''
def claim1():
    for f in (part_a, part_b, part_c, part_d): f()
    claim(1, all(PART["1" + x] for x in "abcd"), "the comparison identity, the site lemma, the weight bounds and the filling hold in all tested cases (Theorem 1 for all groups and slices: written proof)")

def claim6():
    part_6()
    claim(6, PART["6"], "in d=2 the comparison fails linearly in the distance at the tested couplings and labels (every semisimple group and b: written proof)")

for f in (claim1, claim2, claim3, claim4, claim5, claim6): f()
'''
o=o[:i]+n+tail+o[i:].split('\n',1)[1]
open('out/verify.py','w').write(o)
E
grep -n "Theorem 2\|Section\|Lemma" out/verify.py | cut -c1-150 | head -40
cd out; PY=/TOOLS/python3; (time timeout 280 $PY -I verify.py > check_output.txt) 2> ../t/err.txt; tail -4 ../t/err.txt; grep -n "part\|CLAIM\|PASS\|FAIL" check_output.txt | cut -c1-120; sed -n '/^CLAIM 1/,/^CLAIM 4/p' check_output.txt | cut -c1-240

description:
Assemble the full checker and run it

timeout:
300000
````

### TOOL RESULT  2026-12-30T23:20:48

````
194:    """Lemma 3: a w - a1 <= u <= A (w + 1) with w = l log(1+l).  Interval enclosures of a, a1, A."""
254:    part("1c", ok and ctl > 0, "a w - a' <= u <= A(w+1) with the constants of Lemma 3 at all tested points (all groups: written proof)")
258:    """Section 2 on an exact gauge model with the group S3 (all Fourier sums finite).  Sites 0,z,w,t, two links
591:                if g.n == 1:                      # the cost inequality of Section 5 with its constants, b = 1, V = C^2
640:def cover_test():                    # Section 6: the class of a labelling is fixed by the labels on B
866:def derivative_identity(b, q):             # Lemma 15: int f^q (d/ds f(e^{sX} t)) D(t) dt = -(1/(q+1)) dD(X) int f^{q+1} D dt for SU(2), D = spin 
885:        print("  derivative identity of Lemma 15 for SU(2), b=%s, q=%d: relative error %.1e, with the factor 1/q instead of 1/(q+1) (control) %.1e

real	0m0.046s
user	0m0.042s
sys	0m0.005s
````

### TOOL CALL Bash  2026-12-30T23:20:52

````
command:
cd /WORK/PC-8100231/out; cat ../t/err.txt | head; PY=/TOOLS/python3; python3 -I -c "import numpy,scipy,mpmath,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__)"; $PY -V; (time OMP_NUM_THREADS=1 timeout 280 $PY -I verify.py > check_output.txt) 2> ../t/err.txt; tail -8 ../t/err.txt; grep -n "part\|CLAIM\|ALL PASS\|FAIL" check_output.txt | cut -c1-120; sed -n '/^CLAIM 1/,/^CLAIM 4/p' check_output.txt | cut -c1-240

description:
Diagnose and rerun the checker

timeout:
300000
````

### TOOL RESULT  2026-12-30T23:20:52

````
Traceback (most recent call last):
  File "/WORK/PC-8100231/out/verify.py", line 8, in <module>
    import mpmath
ModuleNotFoundError: No module named 'mpmath'

real	0m0.046s
user	0m0.042s
sys	0m0.005s
3.12.9 | packaged by Anaconda, Inc. | (main, Feb  6 2025, 18:56:27) [GCC 11.2.0] 2.3.4 1.16.3 1.4.1
Python 3.12.9
Traceback (most recent call last):
  File "/WORK/PC-8100231/out/verify.py", line 8, in <module>
    import mpmath
ModuleNotFoundError: No module named 'mpmath'

real	0m0.037s
user	0m0.034s
sys	0m0.003s
````

### TOOL CALL Bash  2026-12-30T23:20:55

````
command:
cd /WORK/PC-8100231/out; export OMP_NUM_THREADS=1; (time timeout 280 python3 -I verify.py > check_output.txt) 2> ../t/err.txt; tail -8 ../t/err.txt; grep -n "part\|CLAIM\|ALL PASS\|FAIL" check_output.txt | cut -c1-120; sed -n '/^CLAIM 1/,/^CLAIM 4/p' check_output.txt | cut -c1-240

description:
Rerun the checker with the system Python

timeout:
300000
````

### TOOL RESULT  2026-12-30T23:21:40

````
real	0m44.976s
user	0m42.651s
sys	0m2.290s
15:  part 1a: ok  operator identity and trace inequality in an exact finite model, bounded differences up to distance 60
20:  part 1b: ok  small irreps, site lemma and sum rule hold in all tested cases (all groups and weights: written proof)
23:  part 1c: ok  a w - a' <= u <= A(w+1) with the constants of Lemma 3 at all tested points (all groups: written proof)
27:  part 1d: ok  filled cubes are allowed, the stopping radius is local, growth and cost inequality hold on all tested 
28:CLAIM 1: PASS  the comparison identity, the site lemma, the weight bounds and the filling hold in all tested cases (T
44:CLAIM 2: PASS  words fill the whole sector in exact finite models, and E(2a) <= Vplain(2a) <= 2E(a) in finite-group s
51:CLAIM 3: PASS  the derivative identity and the two concavity inequalities behind Theorem 3 hold in the tested cases (
56:CLAIM 4: PASS  the flux bound of Theorem 4 (constant 0 for Z2) and the bounded difference of flux and static energies
62:CLAIM 5: PASS  the printed SU(2) constants in interval arithmetic, and all steps of their derivation on finite ranges
68:  part 6: ok  in d=2 the comparison fails linearly in the distance at the tested couplings and labels (every group an
69:CLAIM 6: PASS  in d=2 the comparison fails linearly in the distance at the tested couplings and labels (every semisim
70:ALL PASS
CLAIM 1: PASS  the comparison identity, the site lemma, the weight bounds and the filling hold in all tested cases (Theorem 1 for all groups and slices: written proof)
  S3, 2 transverse sites, left depth 2, line start vector: the words span 72 of 72 dimensions (exact, modulo a prime)
  S3, 2 transverse sites, left depth 2, random start vector: the words span 72 of 72 dimensions (exact, modulo a prime)
  S3, 3 transverse sites, left depth 1, random start vector: the words span 72 of 72 dimensions (exact, modulo a prime)
  D4, 2 transverse sites, left depth 2, line start vector: the words span 128 of 128 dimensions (exact, modulo a prime)
  S3, 3 transverse sites, left depth 2, line start vector: the words span 2592 of 2592 dimensions (exact, modulo a prime)
  S3, 2 transverse sites, left depth 2, line start vector, plaquettes between depth 1 and 2 removed (control): the words span 12 of 72 dimensions (exact, modulo a prime)
  S3, 3 transverse sites, left depth 2, line start vector, plaquettes between depth 1 and 2 removed (control): the words span 72 of 2592 dimensions (exact, modulo a prime)
  S3 ladder slice {-1..1}, b=0.4, half width a=1: E(2a)=2.871501 <= Vplain(2a)=2.871501 <= 2E(a)=2.871742
  S3 ladder slice {-1..1}, b=1.5, half width a=1: E(2a)=0.037746 <= Vplain(2a)=0.037746 <= 2E(a)=0.038736
  D4 ladder slice {-1..1}, b=0.8, half width a=1: E(2a)=1.597078 <= Vplain(2a)=1.597078 <= 2E(a)=1.607179
  S3 ladder slice {-2..2}, b=0.8, half width a=1: E(2a)=1.042030 <= Vplain(2a)=1.042030 <= 2E(a)=1.080747
  S3 ladder slice {-2..2}, b=0.8, half width a=2: E(2a)=2.040595 <= Vplain(2a)=2.040595 <= 2E(a)=2.121555
  S3 ladder slice {-2..2}, b=1.5, half width a=2: E(2a)=0.057208 <= Vplain(2a)=0.057208 <= 2E(a)=0.058283
  control, SU(2) chain of Proposition 3, b=0.7: the plain loop of spin 3/2 has 3.3243 per step, the static energy grows by 0.8712 per step, and Vplain(2a) <= 2E(a) fails from a=3 on
  control, SU(2) chain of Proposition 3, b=1.5: the plain loop of spin 3/2 has 1.5172 per step, the static energy grows by 0.3257 per step, and Vplain(2a) <= 2E(a) fails from a=4 on
CLAIM 2: PASS  words fill the whole sector in exact finite models, and E(2a) <= Vplain(2a) <= 2E(a) in finite-group slices (floating point), with failing controls (all groups and infinite volume: written proof)
  derivative identity of Lemma 15 for SU(2), b=0.6, q=2: relative error 2.2e-14, with the factor 1/q instead of 1/(q+1) (control) 1.3e-01
  derivative identity of Lemma 15 for SU(2), b=1.3, q=2: relative error 3.6e-15, with the factor 1/q instead of 1/(q+1) (control) 1.3e-01
  derivative iden
[... 1473 more characters cut ...]
````

## ASSISTANT  2026-12-30T23:22:44

All six claims pass, each with a failing control. Next I'll assemble the proof, reusing the verified lemmas and writing the new sections in full.

### TOOL CALL Bash  2026-12-30T23:23:40

````
command:
cd /WORK/PC-8100231; mkdir -p t/p; cat > t/p/s1.md <<'E'
# Plain Wilson loops of charges with equal centre class have the same string tension at every coupling: the proof

## 1. Setting and statements

**What is not proved.** Nothing here shows that a string tension is positive. The area law for the defining representation of $SU(2)$ in three dimensions at weak coupling stays open. The results say that the tension, zero or not, is the same number for all charges of one centre class, for plain rectangular Wilson loops, for static energies and (in the forms of Theorem 4) for the electric flux on a torus.

**Group.** $G$ is a compact connected Lie group, $G\ne1$, with maximal torus $T_G$, character lattice $X$, root lattice $Q\subset X$ and root system $\Phi$. It may have $U(1)$ factors. Irreps are labelled by the dominant weights $\lambda\in X$, $d_\lambda=\dim V_\lambda$. The class $[\lambda]\in X/Q$ is the same information as the restriction of $V_\lambda$ to the centre of $G$. For $SU(N)$ it is the N-ality. If $G$ is semisimple there are finitely many classes. We fix a Weyl invariant inner product on $X\otimes\mathbb R$.

**Slices.** The space-time dimension is $d\ge3$ and $D=d-1\ge2$. A slice is a product of $D$ graphs, each a path with at least 2 sites or a cycle with at least 3 sites. $E$ is the set of links. Two different plaquettes share at most one link, and the four sites of a plaquette are distinct.

**Transfer matrix.** The spatial plaquettes have the weight $e^{\varphi(U_p)}$, the temporal ones the weight $f(U_p)$. Both $\varphi$ and $f>0$ are real $C^1$ class functions on $G$ that are invariant under $g\to g^{-1}$. On $L^2(G^E)$ let $\mathcal V=-\sum_p\varphi(U_p)$, let $K$ be the product over the links of the convolutions with $f$, and
$$T=e^{-\mathcal V/2}Ke^{-\mathcal V/2}.$$
On matrix coefficients of $V_\lambda$ the convolution is the number $k(\lambda)=c_\lambda/d_\lambda$ with $c_\lambda=\int_Gf\,\overline{\chi_\lambda}$. We assume $k(\lambda)>0$ for all $\lambda$ and put $u(\lambda)=\log(k(0)/k(\lambda))\ge0$. We use these conditions.

- (F) If $\varphi(wc)=\varphi(w)$ for all $w\in G$, then $c=1$.
- (P) The character coefficients of $e^\varphi$ are not negative.
- (W) is a growth condition on $u$, stated below.

**The level.** For $\lambda\in X$ let $\ell(\lambda)=\max_{\alpha\in\Phi}\langle\lambda,\alpha^\vee\rangle$ (and 0 if $\Phi=\emptyset$). It is a nonnegative integer, invariant under the Weyl group and subadditive, and $\ell(t\lambda)=t\,\ell(\lambda)$ for integers $t\ge0$. The weights of $V_\lambda$ lie in the convex hull of the Weyl orbit of $\lambda$, so their level is at most $\ell(\lambda)$. The highest weight of a component of $V_\lambda\otimes V_\mu$ is a sum of two such weights, so its level is at most $\ell(\lambda)+\ell(\mu)$. For $SU(N)$ and dominant $\lambda$ it is the sum of the Dynkin labels. A dominant weight is called *small* if its level is at most 1. By Lemma 2 each class $c$ contains exactly one small weight $m_c$.

**Condition (W).** There are constants $a,a',A>0$, a nondecreasing function $w:\mathbb Z_{\ge0}\to[0,\infty)$ with $w(0)=0$ and a function $z\ge0$ on $X/Q$ such that $\hat u(\lambda)=u(\lambda)-z([\lambda])$ satisfies

1. $\hat u(\lambda)\ge a\,w(\ell(\lambda))-a'$ for all $\lambda$, and $\hat u(\lambda)\le A\,(w(\ell(\lambda))+1)$ for all $\lambda=m_c+2t\rho_0$ with integers $t\ge0$ ($\rho_0$ is half the sum of the positive roots),
2. for each integer $j\ge1$ there is $\beta_j$ with $w(jt)\le\beta_jw(t)$ for all $t$,
3. $w(t)/\log t\to\infty$.

If $G$ is semisimple we require in addition $z=0$. Lemma 3 shows (W) in these cases.

- *Wilson action, $G$ semisimple.* $f=e^{b\,\mathrm{Re\,Tr}_V}$ with a faithful unitary representation $V$ and any $b>0$.
- *Heat kernel, every $G$.* $f$ is the heat kernel at any time $\tau>0$.

For $\varphi=b'\,\mathrm{Re\,Tr}_V$ with $V$ faithful, $b'>0$, and for $\varphi=\log(\text{heat kernel})$ the conditions (F) and (P) hold (Lemma 3). So all theorems below apply to the isotropic Wilson action of $SU(N)$ and to the heat kernel action of $U(N)$, at every coupling. For the Wilson action of groups with a $U(1)$ factor only Theorem 2 is proved.

**Sectors and static energies.** A charge assignment $q$ gives a finite-dimensional irrep $q_x$ to each site $x$. The sector $S(q)$ is the space of $\Psi\in L^2(G^E)\otimes\bigotimes_xV_{q_x}$ with $\Psi(U^g)=\bigotimes_xq_x(g_x)\Psi(U)$ for all gauge transformations $g$, where $(U^g)_e=g_xU_eg_y^{-1}$ for a link $e$ from $x$ to $y$. $T$ acts on it as a positive operator of trace class. For $M\in[1,\infty]$ let $\|T\|_{q,M}$ be the Schatten norm of $T$ on $S(q)$. $\Lambda(q)=\|T\|_{q,\infty}$ is the largest eigenvalue. The *static energy* is $E(q)=\log(\Lambda(0)/\Lambda(q))$, and at time extent $M$ the static free energy is $F_M(q)=\log(\|T\|_{0,M}/\|T\|_{q,M})$, $F_\infty=E$.

**Class flows.** A class flow $\kappa$ gives a class $\kappa(e)\in X/Q$ to each link. Let $\mathrm{div}\,\kappa(x)$ be the sum of $\kappa(e)$ over the links that start at $x$ minus the sum over the links that end at $x$, and $|\kappa|$ the number of links with $\kappa(e)\ne0$.

**Theorem 1 (comparison of static energies).** Let (W) hold and let $\mathcal R$ be a finite set of irreps. There is $C<\infty$, which depends on $G,d,\varphi,f,\mathcal R$ only, such that the following holds for all slices.

(a) Let $q$ have values in $\mathcal R$ and let $q'$ be any charge assignment with $[q_x]=[q'_x]$ at all sites. Then $\Lambda(q')\le e^{C\#\{x:q_x\ne q'_x\}}\Lambda(q)$.

(b) Let $G$ be semisimple, let $q,q'$ have values in $\mathcal R$, and let $\kappa$ be a class flow with $[q_x]-[q'_x]=\mathrm{div}\,\kappa(x)$ for all $x$. Then $S(q)\ne0$ exactly when $S(q')\ne0$, and in this case for all $M\in[1,\infty]$
$$|F_M(q)-F_M(q')|\le C\big(\#\{x:q_x\ne q'_x\}+|\kappa|\big).$$

**Plain loops.** One direction of the slice is called the $z$ direction. For an integer $R\ge0$ and a time $t\ge0$ let $W_\rho(R,t)$ be $d_\rho^{-1}\chi_\rho$ of the holonomy around the rectangle with a straight side of $R$ links in the $z$ direction and $t$ time steps, without any decoration. $\langle\cdot\rangle$ is the expectation at infinite time extent.

**Thermodynamic limits.** Let $X_n=\prod_i\mathbb Z/N_{n,i}$ be tori with even sides that all tend to infinity. A *limit state* is a limit of the expectations $\langle\cdot\rangle_{X_n}$ of all gauge invariant local functions along a subsequence. The time extent goes to infinity first, on each slice. Every sequence of tori has such a subsequence.

**Theorem 2 (plain loops see the static energy up to a factor two in the distance).** Let $G$ be any compact connected Lie group, $k>0$, and let (F) hold. (W) is not needed.

(a) *Finite slices.* Let the slice be $\{-n,\dots,n\}\times Y$ where $Y$ is a product of $D-1$ cycles with at least 3 sites. Let $1\le a\le n$ and let $x_0=(-a,y_0)$. Then $V_\rho(2a)=-\lim_t\frac1t\log\langle W_\rho(2a,t)\rangle$, for the loop with the static sides at $(\pm a,y_0)$, satisfies
$$V_\rho(2a)\le2E(q)$$
for every charge assignment $q$ with $q_{x_0}=\rho$ and $q_x=0$ at all other sites with $z<0$. The charges at $z\ge0$ are arbitrary.

(b) *Limit states.* The same holds for every limit state, with the static energy $E^\infty(q)$ of Section 7 (the lowest energy of local excitations with the charges $q$).

In particular the charge $\rho^*$ may sit at distance $a$ from $x_0$. So the plain loop of width $2a$ costs at most twice the optimal energy at distance $a$, whatever the overlap of the straight string with the optimal state is.

**Theorem 3 (one string tension for each class).** Let (W), (F) and (P) hold, and let $\langle\cdot\rangle$ be a limit state. For each class $c\in X/Q$ there is a number $\sigma(c)\in[0,\infty)$ such that for every irrep $\rho$ of class $c$

(a) $0\le\langle W_\rho(R,T)\rangle\le e^{-\sigma(c)RT}$ for all integers $R,T\ge1$, with no perimeter term and no other constant,

(b) $-\frac1{RT}\log\langle W_\rho(R,T)\rangle\to\sigma(c)$ when $R,T\to\infty$ in any way,

(c) $\sigma(c)=\lim_RV_\rho(R)/R=\lim_RE^\infty(\rho,R)/R$, where $V_\rho(R)=-\lim_T\frac1T\log\langle W_\rho(R,T)\rangle$ and $E^\infty(\rho,R)$ is the static energy of $\rho,\rho^*$ at distance $R$ in the $z$ direction,

(d) if $[\rho]=[\rho']$ then $V_{\rho'}(2a)\le2V_\rho(a)+4C$ for all $a\ge1$, with the constant $C$ of Theorem 1 for $\mathcal R=\{\rho,\rho^*\}$. In particular $V_\rho\le4C$ and $\sigma=0$ for the class zero.

*Consequence.* An area law $\langle W_\rho(R,T)\rangle\le C_0e^{c_0(R+T)-c_1RT}$ with $c_1>0$ for one irrep $\rho$ implies $\langle W_{\rho'}(R,T)\rangle\le e^{-c_1RT}$ for all irreps $\rho'$ of the same class and all $R,T$. For $SU(2)$ the area laws of all half-integer spins are equivalent, with the same tension.

**Flux energies.** On a slice with a cycle of $N$ sites in the $z$ direction the class of the flux through a section $z\to z+1$ is conserved by $T$. Let $\Lambda(0;c)$ be the largest eigenvalue on the vectors of $S(0)$ with the flux class $c$ through each section, and $e(c)=\log(\Lambda(0)/\Lambda(0;c))$. This is the energy of 't Hooft's electric flux.

**Theorem 4 (static tension and flux tension).** (a) Let (W) and (P) hold. There is $C<\infty$, which depends on $G,d,\varphi,f,\rho$ only, such that on every slice with a cycle of even length $N\ge4$ in the $z$ direction
$$\langle W_\rho(R,T)\rangle\le\exp\Big(-\frac{RT}N\,\big(e([\rho])-C\big)\Big)\qquad(1\le R\le N,\ T\ge1).$$
Hence $\sigma(c)\ge\limsup_ne_n(c)/N_n$ in each limit state of tori with sides $N_n$ in the $z$ direction, if (F) holds too.

(b) Let $G$ be semisimple, let (W) and (F) hold, and fix a product $Y$ of $D-1$ cycles with at least 3 sites. For each class $c$ the limit $\sigma_Y(c)=\lim_{N\to\infty}e_{N,Y}(c)/N$ over the tori $\mathbb Z/N\times Y$ exists. On the slices $\{-n,\dots,n\}\times Y$ the static energies $E_n$ and the rates $V_{n}$ of the plain loops of every $\rho$ of class $c$ satisfy, uniformly in $n\ge a$,
$$\lim_{a\to\infty}\frac{E_n(\rho\text{ at }-a,\ \rho^*\text{ at }a)}{2a}=\lim_{a\to\infty}\frac{V_n(\rho;2a)}{2a}=\sigma_Y(c).$$

**Theorem 5 (an explicit constant for SU(2)).** Let $G=SU(2)$ with the Wilson action $\varphi=b\,\mathrm{Tr}$, $f=e^\varphi$ of the defining representation, let the slice be a torus, and write irreps as $n=2J$. Put
$$\Gamma=2(2D)^2e^{8bD(D-1)},\qquad C_2=\log\big[2^9(2D)^{16}(1+(K+3)/b)^8\big]+56\,b\,D(D-1),$$
where $K\ge\max(2,b\sqrt\Gamma)$ is an integer that is at least every label of $q,q'$. If $q$ and $q'$ differ at one site only, by $n\to n\pm2$, then $|E(q)-E(q')|\le C_2$. For $d=3$, $b=1$ and charges of spin at most $3/2$ this gives 218.3.

**Proposition 1 ($d\ge3$ is needed).** Let $d=2$, let $G$ be semisimple and let (W) hold. For every irrep $\rho\ne0$ of class zero the static energy of $\rho,\rho^*$ at distance $R$ on a sufficiently long ring is $R\,u(\rho)$ with $u(\rho)>0$. For $SU(2)$ with the Wilson action the energies of spin $3/2$ and spin $1/2$ differ by an amount that grows linearly in $R$.

**Proposition 2 (plaquettes that join the two sides of a site are needed).** Let the slice be replaced by the chain with the sites $0,\dots,L$ in which neighbours $i,i+1$ are joined by two links with one plaquette term $\varphi(U_{e_i}U_{e'_i}^{-1})$. Then Theorem 1 holds with the constant for $D=2$, but the rate of the plain line of $\rho$ is exactly $R\,e_\rho$ with a number $e_\rho$ that depends on $\rho$ and not on the class only.

`verify.py` finds $e_{3/2}=3.3243$ and a static growth of $0.8712$ per step for $SU(2)$ at $b=0.7$ (rounded floating point values). So the gap between plain loops and static energies is a real phenomenon, and Theorem 2 needs the plaquettes of a true slice.
E
cat > t/p/asm.py <<'E'
import re
o=open('input/earlier_work/proof.md').read()
def sec(n): 
    i=o.index('## %d. '%n); j=o.find('\n## %d. '%(n+1)); return o[i:j if j>0 else None].strip()+'\n'
s2,s3,s4,s7,s8=sec(2),sec(3),sec(4),sec(7),sec(8)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
s2=rep(s2,"and we use it only for Theorem 2.","and we use it for all statements about largest eigenvalues.")
s2=rep(s2,"So it is the sum","So it is the sum") if "So it is the sum" in s2 else s2
s3=rep(s3,"**Lemma 2 (small irreps).** Call a dominant $m\\in X$ *small* if $\\ell(m)\\le1$.","**Lemma 2 (small irreps).** A dominant $m\\in X$ is small if $\\ell(m)\\le1$.")
s3=rep(s3,"**Lemma 3 (condition (W)).** (a) Let $f=e^{b\\mathrm{Re\\,Tr}_V}$ with $V$ faithful,","**Lemma 3 (the conditions).** (a) Let $G$ be semisimple and $f=e^{b\\mathrm{Re\\,Tr}_V}$ with $V$ faithful,")
s3=rep(s3,"Then (W) holds with $w(t)=t\\log(1+t)$,","Then $a\\,w(\\ell(\\lambda))-a'\\le u(\\lambda)\\le A(w(\\ell(\\lambda))+1)$ for all $\\lambda$, so (W) holds with $z=0$, $w(t)=t\\log(1+t)$,")
s3=rep(s3,"(b) If $f$ is the heat kernel of $G$ at time $\\tau>0$, then (W) holds with $w(t)=t^2$.","(b) If $f$ is the heat kernel of $G$ at time $\\tau>0$ for a bi-invariant metric, then (W) holds with $w(t)=t^2$, with $z=0$ if $G$ is semisimple and with $z(c)=u(m_c)$ in general.\n\n(c) (F) and (P) hold for $\\varphi=b'\\,\\mathrm{Re\\,Tr}_V$, $V$ faithful, $b'>0$, and for $\\varphi=\\log h$ with a heat kernel $h$.")
i=s3.index("(b) $k(\\lambda)=e^{-\\tau C(\\lambda)}$"); j=s3.index("**Lemma 4 (site lemma).**")
s3=s3[:i]+r"""(b) The metric gives a Weyl invariant inner product on $X\otimes\mathbb R$, and $k(\lambda)=e^{-\tau C(\lambda)}$ with $C(\lambda)=(\lambda,\lambda+2\rho_0)$. Split $\lambda=\lambda_z+\lambda_s$ into the part orthogonal to all roots and the part in the span of the roots. Then $C(\lambda)=|\lambda_z|^2+C(\lambda_s)$, and $\lambda_z$ depends only on the class, because roots have no such part. So $u(\lambda)-u(m_{[\lambda]})=\tau\big(C(\lambda_s)-C((m_{[\lambda]})_s)\big)$. The vector $(m_c)_s$ is fixed by its pairings with the simple coroots, which are 0 or 1. So $C((m_c)_s)$ takes finitely many values. On dominant $\lambda_s$ the level is comparable with the length, so $C(\lambda_s)$ lies between two positive multiples of $\ell^2$ (use $\ell\le\ell^2$ for the linear term). This gives condition 1 with $z(c)=u(m_c)$. If $G$ is semisimple, then $\lambda=\lambda_s$ and the same bounds hold with $z=0$. Conditions 2 and 3 are clear for $w(t)=t^2$. The heat kernel is positive and smooth.

(c) *Traces.* Let $\mathrm{Re\,Tr}_V(wc)=\mathrm{Re\,Tr}_V(w)$ for all $w$. With $w=1$ this gives $\mathrm{Re\,Tr}_V(c)=\dim V$. The eigenvalues of $V(c)$ have modulus 1, so $V(c)=1$ and $c=1$. The expansion of $e^{b'\mathrm{Re\,Tr}_V}$ in tensor powers of $V\oplus V^*$ has nonnegative coefficients. *Heat kernels.* $h=\sum_\lambda d_\lambda e^{-\tau C(\lambda)}\chi_\lambda$ has positive coefficients. $h(c)=h(1)$ forces $\chi_\lambda(c)=d_\lambda$ for all $\lambda$, so $c$ acts trivially in all irreps and $c=1$. $\square$

"""+s3[j:]
s4=rep(s4,"and let $q',q$ be assignments with values in $\\mathcal R$.","let $q$ be an assignment with values in $\\mathcal R$ and $q'$ any assignment.")
s4=rep(s4,"**Lemma 7.** In the situation of Lemma 6","**Lemma 7.** In the situation of Lemma 6 let $\\kappa=0$ or let $G$ be semisimple. Then")
s4=rep(s4,"Now use $u(r'_e)\\le A(w(\\ell(r'_e))+1)$ and $u(r_e)\\ge aw(\\ell(r_e))-a'$.","By (W), $\\hat u(r'_e)\\le A(w(\\ell(r'_e))+1)$ and $\\hat u(r_e)\\ge aw(\\ell(r_e))-a'$. If $\\kappa=0$, then $r'_e$ and $r_e$ have the same class, and if $G$ is semisimple, then $z=0$. So $u(r'_e)-u(r_e)=\\hat u(r'_e)-\\hat u(r_e)$ in both cases.")
s7=s7.replace("## 7. Two space-time dimensions","### Two space-time dimensions").replace("*Proof of Proposition 2.*","*Proof of Proposition 1.*").replace("$V_\\rho$","$V_\\rho$")
s8=s8.replace("## 8. Proof of Theorem 2","## 13. Proof of Theorem 5").replace("**Proof of Theorem 2.**","**Proof of Theorem 5.**")
new=lambda k:open('t/p/s%s.md'%k).read().strip()+'\n'
out="\n".join([new('1'),s2,s3,s4,new('5'),new('7'),new('9'),new('10'),new('12a'),s7,new('12b'),s8,new('14')])
open('out/proof.md','w').write(out)
print(len(out)); print([l for l in out.split('\n') if l.startswith('#')])
bad=[l[:160] for l in out.split('\n') if ';' in l]; print('semicolons',len(bad),bad[:8])
E
grep -n "Proposition\|Corollary\|Theorem 2\|Section [0-9]" input/earlier_work/proof.md | sed -n '1,60p' | cut -c1-150 | awk -F: '$1>140' | head -30

description:
Write the statements section and the assembly script for the proof
````

### TOOL RESULT  2026-12-30T23:23:40

````
174:*The classes.* Let $B_n=E(W_n)\cup\partial W_n$ be the set of links that touch $W_n$. The event $n(r)=n$ depends only on $r|_{B_n}$. For $n\ge1$ t
192:**Proof of Proposition 3.** Section 2 uses only that the slice is a finite graph with plaquette terms that are gauge invariant functions of the li
197:- Section 5: $|B_n|\le4|W_n|=2D|W_n|$. A site lies on at most $2\le2D(D-1)=4$ plaquettes, and a plaquette with a link in $B_n$ contains a site of 
205:**Corollary 1.** Let $R(g)$ be the unitary gauge transformation on $L^2(G^E)$. It commutes with $T$. Integrate the weight over the spatial links w
209:**Corollary 2.** By (6) and $\frac1M\log\mathrm{Tr}_{S}T^M\to\log\|T\|_S$ the limit is $E(q)$. The first bound is Theorem 1 with $M=\infty$ and $\
211:**Corollary 3.** The kernel of $T$ is positive, so $|\langle\Psi,T\Psi\rangle|\le\langle|\Psi|,T|\Psi|\rangle\le\Lambda(0)|\Psi|^2$ for $\Psi\in S
213:**Corollary 4.** Transform the temporal links between the two spatial sides away. The integral over the remaining ones is the projection to $S(0)$
215:It is not negative. By Hölder's inequality for the exponents $M/(M-t)$ and $M/t$ the numerator is at most $(\mathrm{Tr}_{S(0)}T^M)^{(M-t)/M}(\mat
217:**Proposition 1.** The kernel of $T$ is continuous and strictly positive on the compact space $G^E$. So the largest eigenvalue on $L^2(G^E)$ is si
221:*Proof of Proposition 2.* For $d=2$ the slice is a ring of $L$ links without plaquettes, and $T=K$. With charges $\rho$, $\rho^*$ at distance $R$ 
225:## 8. Proof of Theorem 2
247:**Proof of Theorem 2.** Let $q'$ have the charge $n'$ and $q$ the charge $n'\pm2$ at the site 0. Let $F_0$ be the set of the 8 links of $p_1,p_2$ 
249:*Clusters.* Call a link large if its label exceeds $K$. Two links are connected if they share a site. Let $\gamma(r)$ be the union of the connecte
264:- For undecorated Wilson loops only the upper bound of Corollary 4 is proved. The opposite bound needs a lower bound, uniform in the distance, for
265:- The constant of Theorem 1 is finite and computable from (4), but it is astronomically large. It is a statement at fixed lattice spacing and says
````

### TOOL CALL Bash  2026-12-30T23:24:25

````
command:
cd /WORK/PC-8100231; sed -i 's/with the constant $C$ of Theorem 1 for $\\mathcal R=\\{\\rho,\\rho^\*\\}$. In particular $V_\\rho\\le4C$ and $\\sigma=0$ for the class zero./with the constant $C$ of Theorem 1 for $\\mathcal R=\\{\\rho'"'"',\\rho'"'"'^*\\}$. If $\\rho'"'"'$ has class zero, then $V_{\\rho'"'"'}\\le4C$ at all distances, so $\\sigma(0)=0$./; s/There is $C<\\infty$, which depends on $G,d,\\varphi,f,\\rho$ only, such that on every slice with a cycle/There is $C<\\infty$, which depends on $G,d,\\varphi,f$ only, such that on every slice with a cycle/' t/p/s1.md; grep -c "all distances, so" t/p/s1.md; grep -c 'depends on $G,d,\\varphi,f$ only, such that on every' t/p/s1.md
cat > t/p/s5.md <<'E'
## 5. The stopping radius and the proof of Theorem 1

**One step.** Let $q$ have values in $\mathcal R$. Suppose that either

- (A) $q'$ and $q$ differ only at the site $o$, $[q_o]=[q'_o]$, $\kappa=0$, or
- (B) $G$ is semisimple, $q'$ and $q$ differ at most at the two ends $o,y$ of a link $e_0$, and $[q]-[q']=\mathrm{div}\,\kappa$ with $\kappa$ zero off $e_0$.

The irrep $q'_o$ is arbitrary in (A). In case (B) $e_0\in E(W_n)$ for all $n\ge1$ by (G3).

*The radius.* We may lower $a$, so let $a\le2$. Put $\varepsilon=\frac a{4(C_1+1)}$ and $Z_n(r)=U(E(W_n))+|W_n|$. For a labelling $r$ let $n(r)$ be the smallest $n\ge1$ with $U(\partial W_n)\le\varepsilon Z_n(r)$. It exists, because $\partial W_n=\emptyset$ when $W_n$ is the whole slice. If $n<n(r)$, then by (G3) $E(W_n)\cup\partial W_n\subset E(W_{n+1})$ and $Z_{n+1}\ge Z_n+U(\partial W_n)>(1+\varepsilon)Z_n$. Since $Z_1\ge1$,
$$Z_{n(r)}(r)\ge(1+\varepsilon)^{n(r)-1}.\tag{3}$$

*The operators.* Let $B_n=E(W_n)\cup\partial W_n$ be the set of links that touch $W_n$. The event $n(r)=n$ depends only on $r|_{B_n}$. For $n\ge1$ take all labellings $r_B$ of $B_n$ with $n(r_B)=n$ such that $(r_B,q')$ is allowed at all sites of $W_n$. For each of them take $r'$ from Lemma 6 (condition (1) holds at the sites of $W_n$) and the operators $D_{r_B,j}$ of Section 2 with $W=W_n$. A block $r$ of $S(q')$ is hit by $n=n(r)$ and $r_B=r|_{B_n}$ and by no other pair. For this pair $\sum_jD_{r_B,j}^*D_{r_B,j}$ is the identity on the block. So $\sum_iD_i^*D_i=1$ on $S(q')$.

*The weights.* For an index of radius $n$, Lemma 7 and $C_1U(\partial W_n)=(C_1+1)U(\partial W_n)-U(\partial W_n)\le\frac a4Z_n-U(\partial W_n)$ give
$$\log w_i=\sum_{e\in E(W_n)}(u(r'_e)-u(r_e))\le-\frac a4Z_n-\frac a2\sum_{e\in B_n}w(\ell(r_e))+\Big(C_2'+\frac a2\Big)|W_n| .\tag{4}$$
Every plaquette with a link in $B_n$ contains a site of $W_n$, and a site lies on at most $2D(D-1)$ plaquettes. So $\mathrm{osc}\mathcal V_i\le4D(D-1)\|\varphi\|_\infty|W_n|$.

*Largest eigenvalues.* Use Lemma 1(b) with the classes $\gamma=n$. By (3), (4) and (G1),
$$\frac{\Lambda(q')}{\Lambda(q)}\le\Sigma_\infty:=\sum_{n\ge1}\exp\Big(-\frac a4(1+\varepsilon)^{n-1}+C_3'(2n+1)^D\Big),\qquad C_3'=C_2'+\frac a2+4D(D-1)\|\varphi\|_\infty .\tag{5}$$
The series converges, since $(1+\varepsilon)^n$ grows faster than every power of $n$. No sum over labels or basis vectors is needed here. The numbers $C_1,C_2'$ of Lemma 7 depend on $\mathcal R$ through the levels of $q$ only. So (5) is uniform in $q'$.

*Proof of (a).* The number of sites with $q_x\ne q'_x$ is $s$. Change them one by one with steps (A). The target of each step has the values of $q$ at the changed sites and of $q'$ elsewhere. Lemma 6 uses the bound $\ell_{\mathcal R}$ for the target charges in $W_n$, and these may still be values of $q'$. To avoid this we choose the order of the maps differently. Let $o$ be the first site that is changed. In Lemma 6 the number $t_x$ contains $\ell_{\mathcal R}$ as a bound for the level of the charge at $x$. At sites $x\ne o$ where the charge $q'_x$ is large, the invariance at $x$ gives no bound. So (a) with several large charges is proved as follows. Let $P$ be the set of the $s$ sites. We treat all of them at the same time, with the region $W_n(P)=\bigcup_{o\in P}W_n(o)$ in place of $W_n$. The properties (G1) to (G3) hold with $|W_n(P)|\le s(2n+1)^D$. Inside $W_n(P)$ all sites outside $P$ carry charges in $\mathcal R$ or, if they carry a charge outside $\mathcal R$, they are in $P$ by definition when $q_x\ne q'_x$, and otherwise $q'_x=q_x\in\mathcal R$. So all target charges are in $\mathcal R$. Everything above holds for $W_n(P)$, and (3) improves to $Z_{n(r)}\ge s(1+\varepsilon)^{n(r)-1}$, because $Z_1\ge|W_1(P)|\ge s$. Hence
$$\frac{\Lambda(q')}{\Lambda(q)}\le\sum_{n\ge1}\exp\Big(s\Big[-\frac a4(1+\varepsilon)^{n-1}+C_3'(2n+1)^D\Big]\Big)\le e^{Cs},$$
where $C=\max(0,\log\Sigma')$ with $\Sigma'=\sum_{n\ge1}e^{g_n}$, $g_n=-\frac a4(1+\varepsilon)^{n-1}+C_3'(2n+1)^D$. Indeed $\sum_ne^{sg_n}\le(\sum_ne^{g_n})^s$ for integers $s\ge1$. This is (a). $\square$

*Schatten norms, $G$ semisimple.* Let $q,q'$ both have values in $\mathcal R$ and consider one step (A) or (B). Use Lemma 1(a). For given $r_B$ the number of $j$ is at most the dimension of the product of all spaces at $W_n$, so at most $d_{\mathcal R}^{|W_n|}\prod_{e\in B_n}d_{r_e}^2$, where $d_{\mathcal R}$ is the largest dimension in $\mathcal R$. Put $\Theta_0=\sum_\lambda d_\lambda^2\,e^{-\frac a2w(\ell(\lambda))}$. This is finite, because the number of dominant $\lambda$ of level $t$ and their dimensions are bounded by powers of $1+t$ (here $G$ is semisimple) and $w(t)/\log t\to\infty$. Also $\Theta_0\ge1$ and $|B_n|\le2D|W_n|$. With (3), (4) and (G1),
$$\sum_iw_ie^{\mathrm{osc}\mathcal V_i}\le\sum_{n\ge1}\exp\Big(-\frac a4(1+\varepsilon)^{n-1}+C_3(2n+1)^D\Big)=:e^{C_4},\qquad C_3=C_3'+\log d_{\mathcal R}+2D\log\Theta_0 .$$
Lemma 1(a) gives $\|T\|_{q',M}\le e^{C_4}\|T\|_{q,M}$ for all $M\in[1,\infty]$. If $S(q')\ne0$, a block $r$ of it exists, and Lemma 6 with $W$ the whole slice shows $S(q)\ne0$. The hypotheses are symmetric in $q,q'$ (replace $\kappa$ by $-\kappa$). So
$$|F_M(q)-F_M(q')|\le C_4\qquad(1\le M\le\infty).\tag{6}$$

*Proof of (b).* Let $\mathcal R^+$ be $\mathcal R$ together with the small irreps, and let $C_4$ belong to $\mathcal R^+$. Let $e_1,\dots,e_s$, $s=|\kappa|$, be the links with $\kappa\ne0$. Start with $q'$. In step $j$ change the charges at the two ends of $e_j$ to the small irreps of the classes that they get when $\mathrm{div}(\kappa|_{e_j})$ is added. This is a step (B). After $s$ steps the class at every site is $[q_x]$. The charge differs from $q_x$ at most at the at most $2s$ ends of the $e_j$ and at the sites with $q_x\ne q'_x$. Correct these sites one after the other by steps (A). There are at most $3s+\#\{x:q_x\ne q'_x\}$ steps, and each one costs at most $C_4$. So (b) holds with $C=3C_4$. $\square$

In the maps of this section the class of every link is unchanged when $\kappa=0$. So all bounds with $\kappa=0$ hold separately on the subspaces with a given flux class through a section of the slice.

## 6. Loops as matrix elements in a finite slice

**Ground state.** The kernel of $T$ is continuous and strictly positive on the compact space $G^E$. So the largest eigenvalue $\Lambda(0)$ of $T$ on $L^2(G^E)$ is simple, with a continuous eigenfunction $\Omega>0$, $\|\Omega\|=1$. It is gauge invariant, because $T$ commutes with gauge transformations and preserves positive functions. We write $\hat T=T/\Lambda(0)$, so $0\le\hat T\le1$ and $\hat T\Omega=\Omega$.

**Temporal gauge.** At infinite time extent the temporal links can be transformed to 1. The spatial links then form a stationary process $(U^{(s)})_{s\in\mathbb Z}$ with
$$\mathbb E\big[F_0(U^{(0)})F_1(U^{(1)})\cdots F_m(U^{(m)})\big]=\langle\Omega,F_0\hat TF_1\hat T\cdots F_m\Omega\rangle .\tag{7}$$
It is the limit $M\to\infty$ of the probability measures on $(U^{(s)})_{|s|\le M}$ with density proportional to $\prod_se^{-\mathcal V(U^{(s)})}\prod_{s,e}f(U^{(s)}_e(U^{(s+1)}_e)^{-1})$, up to the factors at the two time ends, because $\hat T^M1\to\langle\Omega,1\rangle\Omega$. The same process results from periodic time of extent $M\to\infty$, for gauge invariant functions.

**Plain loops.** Let $\gamma$ be the straight path of $R$ links from $x$ to $y$ in the $z$ direction and $A\Psi=d_\rho^{-1/2}\rho(U_\gamma)\Psi$. The matrix $\rho(U_\gamma)$ has the norm $d_\rho^{1/2}$ in $V_\rho\otimes V_\rho^*$. So $A$ is an isometry from $S(0)$ to $S(q)$, where $q$ has the charges $\rho$ at $x$ and $\rho^*$ at $y$. By (7)
$$\langle W_\rho(R,t)\rangle=\langle A\Omega,\hat T^tA\Omega\rangle=\int_{[0,1]}\lambda^t\,d\mu(\lambda)\tag{8}$$
with a probability measure $\mu$ on $[0,e^{-E(q)}]$. So $\langle W_\rho(R,t)\rangle\ge0$, it does not increase in $t$, $\langle W_\rho(R,t)\rangle^{1/t}$ does not decrease in $t$ (Hölder), the limit $V_\rho$ exists, and
$$V_\rho\ge E(q),\qquad\langle W_\rho(R,t)\rangle\le e^{-tE(q)}.\tag{9}$$

**Positive energies.** $|\langle\Psi,T\Psi\rangle|\le\langle|\Psi|,T|\Psi|\rangle\le\Lambda(0)|\Psi|^2$ for $\Psi\in S(q)$ with the pointwise norm $|\Psi|$. So $E(q)\ge0$ for all $q$.

**Polyakov loops.** Let $G$ be semisimple. At periodic time of extent $M\ge2$ one has $\langle\prod_x\chi_{q_x}(P_x)\rangle=\mathrm{Tr}_{S(q)}T^M/\mathrm{Tr}_{S(0)}T^M=e^{-MF_M(q)}$, because the integral over the temporal links gives $\mathrm{Tr}\,T^MR(g)$ with the gauge transformation $R(g)$, $g_x=P_x$, and the integral against $\chi_q(g)$ projects to the isotypic subspace of type $q$ or $q^*$, on which $T$ has the same spectrum by complex conjugation. So Theorem 1(b) says that $\langle\chi_\rho(P_x)\overline{\chi_\rho(P_y)}\rangle$ for two irreps of the same class differ at most by factors $e^{\pm2CM}$, in every volume and at every distance.
E
echo done

description:
Write proof sections on Theorem 1 and finite-volume loops
````

### TOOL RESULT  2026-12-30T23:24:25

````
1
1
done
````

### TOOL CALL Bash  2026-12-30T23:25:48

````
command:
cd /WORK/PC-8100231; wc t/p/*; cat t/p/s1.md | cut -c1-1500; date -u; cat t/start.txt

description:
Show the statement section and the elapsed time
````

### TOOL RESULT  2026-12-30T23:25:48

````
29   531  4457 t/p/asm.py
   88  1731 11762 t/p/s1.md
   51  1219  8915 t/p/s5.md
  168  3481 25134 total
# Plain Wilson loops of charges with equal centre class have the same string tension at every coupling: the proof

## 1. Setting and statements

**What is not proved.** Nothing here shows that a string tension is positive. The area law for the defining representation of $SU(2)$ in three dimensions at weak coupling stays open. The results say that the tension, zero or not, is the same number for all charges of one centre class, for plain rectangular Wilson loops, for static energies and (in the forms of Theorem 4) for the electric flux on a torus.

**Group.** $G$ is a compact connected Lie group, $G\ne1$, with maximal torus $T_G$, character lattice $X$, root lattice $Q\subset X$ and root system $\Phi$. It may have $U(1)$ factors. Irreps are labelled by the dominant weights $\lambda\in X$, $d_\lambda=\dim V_\lambda$. The class $[\lambda]\in X/Q$ is the same information as the restriction of $V_\lambda$ to the centre of $G$. For $SU(N)$ it is the N-ality. If $G$ is semisimple there are finitely many classes. We fix a Weyl invariant inner product on $X\otimes\mathbb R$.

**Slices.** The space-time dimension is $d\ge3$ and $D=d-1\ge2$. A slice is a product of $D$ graphs, each a path with at least 2 sites or a cycle with at least 3 sites. $E$ is the set of links. Two different plaquettes share at most one link, and the four sites of a plaquette are distinct.

**Transfer matrix.** The spatial plaquettes have the weight $e^{\varphi(U_p)}$, the temporal ones the weight $f(U_p)$. Both $\varphi$ and $f>0$ are real $C^1$ class functions on $G$ that are invariant under $g\to g^{-1}$. On $L^2(G^E)$ let $\mathcal V=-\sum_p\varphi(U_p)$, let $K$ be the product over the links of the convolutions with $f$, and
$$T=e^{-\mathcal V/2}Ke^{-\mathcal V/2}.$$
On matrix coefficients of $V_\lambda$ the convolution is the number $k(\lambda)=c_\lambda/d_\lambda$ with $c_\lambda=\int_Gf\,\overline{\chi_\lambda}$. We assume $k(\lambda)>0$ for all $\lambda$ and put $u(\lambda)=\log(k(0)/k(\lambda))\ge0$. We use these conditions.

- (F) If $\varphi(wc)=\varphi(w)$ for all $w\in G$, then $c=1$.
- (P) The character coefficients of $e^\varphi$ are not negative.
- (W) is a growth condition on $u$, stated below.

**The level.** For $\lambda\in X$ let $\ell(\lambda)=\max_{\alpha\in\Phi}\langle\lambda,\alpha^\vee\rangle$ (and 0 if $\Phi=\emptyset$). It is a nonnegative integer, invariant under the Weyl group and subadditive, and $\ell(t\lambda)=t\,\ell(\lambda)$ for integers $t\ge0$. The weights of $V_\lambda$ lie in the convex hull of the Weyl orbit of $\lambda$, so their level is at most $\ell(\lambda)$. The highest weight of a component of $V_\lambda\otimes V_\mu$ is a sum of two such weights, so its level is at most $\ell(\lambda)+\ell(\mu)$. For $SU(N)$ and dominant $\lambda$ it is the sum of the Dynkin labels. A dominant weight is called *small* if its level is at most 1. By Lemma 2 each class $c$ contains exactly one small weight $m_c$.

**Condition (W).** There are constants $a,a',A>0$, a nondecreasing function $w:\mathbb Z_{\ge0}\to[0,\infty)$ with $w(0)=0$ and a function $z\ge0$ on $X/Q$ such that $\hat u(\lambda)=u(\lambda)-z([\lambda])$ satisfies

1. $\hat u(\lambda)\ge a\,w(\ell(\lambda))-a'$ for all $\lambda$, and $\hat u(\lambda)\le A\,(w(\ell(\lambda))+1)$ for all $\lambda=m_c+2t\rho_0$ with integers $t\ge0$ ($\rho_0$ is half the sum of the positive roots),
2. for each integer $j\ge1$ there is $\beta_j$ with $w(jt)\le\beta_jw(t)$ for all $t$,
3. $w(t)/\log t\to\infty$.

If $G$ is semisimple we require in addition $z=0$. Lemma 3 shows (W) in these cases.

- *Wilson action, $G$ semisimple.* $f=e^{b\,\mathrm{Re\,Tr}_V}$ with a faithful unitary representation $V$ and any $b>0$.
- *Heat kernel, every $G$.* $f$ is the heat kernel at any time $\tau>0$.

For $\varphi=b'\,\mathrm{Re\,Tr}_V$ with $V$ faithful, $b'>0$, and for $\varphi=\log(\text{heat kerne
[... 7925 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:25:49

````
command:
cd /WORK/PC-8100231; grep -n '^## \|^\*\*Lemma\|^\*\*Prop\|^(G' input/earlier_work/proof.md | cut -c1-160; sed -n 60,149p input/earlier_work/proof.md

description:
Show the reusable lemmas of the earlier proof
````

### TOOL RESULT  2026-12-30T23:25:49

````
3:## 1. Setting and statements
42:**Proposition 1 (decorated loops see the static energy exactly).** Let $q$ be the charges $\rho,\rho^*$ at $x,y$ on a fixed slice. There is a finite linear c
44:**Proposition 2 ($d\ge3$ is needed).** Let $d=2$ and let (W) hold. For every group $G$ as above and every irrep $\rho\ne0$ of class zero, $V_\rho$ at distanc
46:**Proposition 3 (a solvable chain).** Let the slice be replaced by the chain with the sites $0,1,\dots,L$, $L\ge1$, in which each pair of neighbours $i,i+1$ 
56:## 2. The comparison lemma
64:**Lemma 1.** Let a countable family of such operators $D_i:S(q')\to S(q)$ be given, $i=(W_i,r,r',j)$, with $\sum_iD_i^*D_i=1$ on $S(q')$. Let $w_i=k(r)/k(r')
80:## 3. Irreps
82:**Lemma 2 (small irreps).** Call a dominant $m\in X$ *small* if $\ell(m)\le1$.
96:**Lemma 3 (condition (W)).** (a) Let $f=e^{b\mathrm{Re\,Tr}_V}$ with $V$ faithful, $v=\dim V$, $b>0$. For $\lambda\ne0$ let $s(\lambda)$ be the least $n$ suc
114:**Lemma 4 (site lemma).** Let $c,c'$ be classes and $\lambda_1,\dots,\lambda_k$ irreps with $c+c'+\sum[\lambda_i]=0$, and let $t\ge\frac12\sum\ell(\lambda_i
120:**Lemma 5 (sum rule).** If $\bigotimes_{i=1}^nV_{\lambda_i}$ and $\bigotimes_{i=1}^nV_{\lambda'_i}$ have nonzero invariant vectors, so has $\bigotimes_{i=1}
124:## 4. Filling a cube
134:**Lemma 6 (filling).** Let $W=W_n$, let $r$ be a labelling and let $q',q$ be assignments with values in $\mathcal R$. Let $\kappa$ be a class flow that vani
147:**Lemma 7.** In the situation of Lemma 6
158:## 5. The stopping radius and the proof of Theorem 1
203:## 6. Proof of the corollaries
217:**Proposition 1.** The kernel of $T$ is continuous and strictly positive on the compact space $G^E$. So the largest eigenvalue on $L^2(G^E)$ is simple, with
219:## 7. Two space-time dimensions
225:## 8. Proof of Theorem 2
229:**Lemma 8 (lowering).** For an integer $K\ge1$ let $\phi_K(n)=n$ for $n\le K$, and otherwise let $\phi_K(n)$ be the number in $\{K-1,K\}$ with the parity of
233:**Lemma 9 (gain and cost).** If $n\ge K+1$ and $n\geq2$ then $k(n-2)/k(n)\ge1+(K+1)(K+2)/b^2$. So $k(\phi_K(n))/k(n)$ has the same lower bound when $\phi_K(
237:**Lemma 10 (the move at the charge).** Let the site 0 have the links $\pm x,\pm y$ in one lattice plane, and let $p_1,p_2$ be the plaquettes at 0 on $+x,+y$
261:## 9. What the method does not give

**Operators.** Let $W$ be a set of sites, $B$ the set of all links that touch $W$, and let $q=q'$ off $W$. Let $r$ and $r'$ be labellings of $B$ that differ only on links with both ends in $W$, such that $(r,q')$ and $(r',q)$ are allowed at all $x\in W$. Choose a unit vector $m'\in\bigotimes_{x\in W}I_x(r',q)$ and an orthonormal basis $m_j$ of $\bigotimes_{x\in W}I_x(r,q')$. In the block $r$ the space $L^2(G^B)\otimes\bigotimes_{x\in W}V_{q'_x}$ (or its dual) is the tensor product over $x\in W$ of the product $M_x(r)$ of all factors that belong to $x$, times the factors of the links of $B$ at sites off $W$. All links at $x\in W$ are in $B$, so $I_x(r,q')\subset M_x(r)$. The links whose labels change have both ends in $W$, so the factors off $W$ are the same spaces for $r$ and $r'$. Let $D_{r,j}$ be $|m'\rangle\langle m_j|$ on the factors at $W$, the identity on the factors off $W$, and zero on the other blocks. This operator acts on the links of $B$ and on the charge spaces at $W$ only. So it commutes with every function of the links off $B$ and with the convolutions on these links. It maps invariants to invariants at the sites of $W$ and commutes with the gauge group elsewhere. So it maps $S(q')$ to $S(q)$. $D_{r,j}^*D_{r,j}$ is the projection onto $m_j$ inside the block $r$, it commutes with $K$, and
$$D_{r,j}^*KD_{r,j}=\frac{k(r')}{k(r)}\,K\,D_{r,j}^*D_{r,j},\qquad k(r)=\prod_{e\in B}k(r_e).$$

**Lemma 1.** Let a countable family of such operators $D_i:S(q')\to S(q)$ be given, $i=(W_i,r,r',j)$, with $\sum_iD_i^*D_i=1$ on $S(q')$. Let $w_i=k(r)/k(r')$, let $B_i$ be the set of links that touch $W_i$, and let $\ma
[... 11953 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:25:50

````
command:
cd /WORK/PC-8100231; cat t/p/asm.py | cut -c1-400 | head -80

description:
Show the assembly script
````

### TOOL RESULT  2026-12-30T23:25:50

````
import re
o=open('input/earlier_work/proof.md').read()
def sec(n): 
    i=o.index('## %d. '%n); j=o.find('\n## %d. '%(n+1)); return o[i:j if j>0 else None].strip()+'\n'
s2,s3,s4,s7,s8=sec(2),sec(3),sec(4),sec(7),sec(8)
def rep(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:70]); return s.replace(a,b)
s2=rep(s2,"and we use it only for Theorem 2.","and we use it for all statements about largest eigenvalues.")
s2=rep(s2,"So it is the sum","So it is the sum") if "So it is the sum" in s2 else s2
s3=rep(s3,"**Lemma 2 (small irreps).** Call a dominant $m\\in X$ *small* if $\\ell(m)\\le1$.","**Lemma 2 (small irreps).** A dominant $m\\in X$ is small if $\\ell(m)\\le1$.")
s3=rep(s3,"**Lemma 3 (condition (W)).** (a) Let $f=e^{b\\mathrm{Re\\,Tr}_V}$ with $V$ faithful,","**Lemma 3 (the conditions).** (a) Let $G$ be semisimple and $f=e^{b\\mathrm{Re\\,Tr}_V}$ with $V$ faithful,")
s3=rep(s3,"Then (W) holds with $w(t)=t\\log(1+t)$,","Then $a\\,w(\\ell(\\lambda))-a'\\le u(\\lambda)\\le A(w(\\ell(\\lambda))+1)$ for all $\\lambda$, so (W) holds with $z=0$, $w(t)=t\\log(1+t)$,")
s3=rep(s3,"(b) If $f$ is the heat kernel of $G$ at time $\\tau>0$, then (W) holds with $w(t)=t^2$.","(b) If $f$ is the heat kernel of $G$ at time $\\tau>0$ for a bi-invariant metric, then (W) holds with $w(t)=t^2$, with $z=0$ if $G$ is semisimple and with $z(c)=u(m_c)$ in general.\n\n(c) (F) and (P) hold for $\\varphi=b'\\,\\mathrm{Re\\,Tr}_V$, $V$ faithful, $b'>0$, and for $\\varphi=\\log h$ with
i=s3.index("(b) $k(\\lambda)=e^{-\\tau C(\\lambda)}$"); j=s3.index("**Lemma 4 (site lemma).**")
s3=s3[:i]+r"""(b) The metric gives a Weyl invariant inner product on $X\otimes\mathbb R$, and $k(\lambda)=e^{-\tau C(\lambda)}$ with $C(\lambda)=(\lambda,\lambda+2\rho_0)$. Split $\lambda=\lambda_z+\lambda_s$ into the part orthogonal to all roots and the part in the span of the roots. Then $C(\lambda)=|\lambda_z|^2+C(\lambda_s)$, and $\lambda_z$ depends only on the class, because roots have no suc

(c) *Traces.* Let $\mathrm{Re\,Tr}_V(wc)=\mathrm{Re\,Tr}_V(w)$ for all $w$. With $w=1$ this gives $\mathrm{Re\,Tr}_V(c)=\dim V$. The eigenvalues of $V(c)$ have modulus 1, so $V(c)=1$ and $c=1$. The expansion of $e^{b'\mathrm{Re\,Tr}_V}$ in tensor powers of $V\oplus V^*$ has nonnegative coefficients. *Heat kernels.* $h=\sum_\lambda d_\lambda e^{-\tau C(\lambda)}\chi_\lambda$ has positive coefficien

"""+s3[j:]
s4=rep(s4,"and let $q',q$ be assignments with values in $\\mathcal R$.","let $q$ be an assignment with values in $\\mathcal R$ and $q'$ any assignment.")
s4=rep(s4,"**Lemma 7.** In the situation of Lemma 6","**Lemma 7.** In the situation of Lemma 6 let $\\kappa=0$ or let $G$ be semisimple. Then")
s4=rep(s4,"Now use $u(r'_e)\\le A(w(\\ell(r'_e))+1)$ and $u(r_e)\\ge aw(\\ell(r_e))-a'$.","By (W), $\\hat u(r'_e)\\le A(w(\\ell(r'_e))+1)$ and $\\hat u(r_e)\\ge aw(\\ell(r_e))-a'$. If $\\kappa=0$, then $r'_e$ and $r_e$ have the same class, and if $G$ is semisimple, then $z=0$. So $u(r'_e)-u(r_e)=\\hat u(r'_e)-\\hat u(r_e)$ in both cases.")
s7=s7.replace("## 7. Two space-time dimensions","### Two space-time dimensions").replace("*Proof of Proposition 2.*","*Proof of Proposition 1.*").replace("$V_\\rho$","$V_\\rho$")
s8=s8.replace("## 8. Proof of Theorem 2","## 13. Proof of Theorem 5").replace("**Proof of Theorem 2.**","**Proof of Theorem 5.**")
new=lambda k:open('t/p/s%s.md'%k).read().strip()+'\n'
out="\n".join([new('1'),s2,s3,s4,new('5'),new('7'),new('9'),new('10'),new('12a'),s7,new('12b'),s8,new('14')])
open('out/proof.md','w').write(out)
print(len(out)); print([l for l in out.split('\n') if l.startswith('#')])
bad=[l[:160] for l in out.split('\n') if ';' in l]; print('semicolons',len(bad),bad[:8])
````

### TOOL CALL Bash  2026-12-30T23:30:07

````
command:
cd /WORK/PC-8100231; sed -n 46,55p input/earlier_work/proof.md; echo ------; sed -n 188,202p input/earlier_work/proof.md; echo -----; sed -n 219,228p input/earlier_work/proof.md; echo ----; sed -n '261,$p' input/earlier_work/proof.md | cut -c1-900; grep -n "Lemma 15\|derivative identity" out/verify.py | head; grep -n "def deriv" -A25 out/verify.py | head -50

description:
Read the chain, two-dimensional and closing parts of the earlier proof
````

### TOOL RESULT  2026-12-30T23:30:07

````
**Proposition 3 (a solvable chain).** Let the slice be replaced by the chain with the sites $0,1,\dots,L$, $L\ge1$, in which each pair of neighbours $i,i+1$ is joined by two links $e_i,e_i'$ from $i$ to $i+1$, with one plaquette term $\varphi(U_{e_i}U_{e_i'}^{-1})$ for each pair. Then Theorem 1 holds with the constant $C$ for $D=2$.

This graph is not a slice in the sense above, because its plaquettes have two sites and two links. It is used only for a numerical test.

**Theorem 2 (an explicit constant for SU(2)).** Let $G=SU(2)$ with the Wilson action of the defining representation, let the slice be a torus, and write irreps as $n=2J$. Put
$$\Gamma=2(2D)^2e^{8bD(D-1)},\qquad C_2=\log\big[2^9(2D)^{16}(1+(K+3)/b)^8\big]+56\,b\,D(D-1),$$
where $K\ge\max(2,b\sqrt\Gamma)$ is an integer that is at least every label of $q,q'$. If $q$ and $q'$ differ at one site only, by $n\to n\pm2$, then $|E(q)-E(q')|\le C_2$. For $d=3$, $b=1$ and charges of spin at most $3/2$ this gives 218.3.

Nothing here says that a string tension is positive.

------
$$|F_M(q)-F_M(q')|\le C_4\qquad(1\le M\le\infty).\tag{5}$$

**General charges.** Let $\mathcal R^+$ be $\mathcal R$ together with the small irreps, and let $C_4$ belong to $\mathcal R^+$. Let $q,q',\kappa$ be as in Theorem 1, and let $e_1,\dots,e_s$, $s=|\kappa|$, be the links with $\kappa\ne0$. Start with $q'$. In step $j$ change the charges at the two ends of $e_j$ to the small irreps of the classes that they get when $\mathrm{div}(\kappa|_{e_j})$ is added. This is a step (B). After $s$ steps the class at every site is $[q_x]$. The charge differs from $q_x$ at most at the at most $2s$ ends of the $e_j$ and at the sites with $q_x\ne q'_x$. Correct these sites one after the other by steps (A). In total there are at most $3s+\#\{x:q_x\ne q'_x\}$ steps, and each one costs at most $C_4$ by (5). This proves Theorem 1 with $C=3C_4$. $\square$

**Proof of Proposition 3.** Section 2 uses only that the slice is a finite graph with plaquette terms that are gauge invariant functions of the links. Section 3 does not refer to the lattice. In Sections 4 and 5 let $W_n$ be the set of sites at distance at most $n\ge1$ from $o$, and for $x\in W_n$ let $p_x$ be the pair of links that joins $x$ to a neighbour in $W_n$. We go through the places where the lattice enters, with $D=2$ in all constants.

- (G1) $|W_n|\le2n+1\le(2n+1)^2$, and $W_n$ is the whole chain for large $n$. (G3) holds. In place of (G2), $p_x$ is a closed path of two links with both sites in $W_n$. The site $x$ lies on exactly two links of $p_x$, and they are distinct. This is all that the proof of Lemma 6 uses of $p_x$, for the site $x$ itself in (i) and for the sites $y$ with $x\in p_y$ in (ii).
- Lemma 6: at most $4=2D$ links meet at a site. So the levels of the small irreps at $x$ add up to at most $2D$.
- Lemma 7: a link lies in $p_x$ for at most 2 sites $x$, and $2\le P=6$. At most $2D=4$ links of $\partial W$ meet at a site. The path $p_x$ has $2\le4$ links, so $U(\partial W)$ appears at most twice. Since $w\ge0$ and all constants are nonnegative, the bounds of Lemma 7 stay true. A set $W_n$ is an interval, so $|E(W_n)|=2(|W_n|-1)\le D|W_n|$.
- Section 5: $|B_n|\le4|W_n|=2D|W_n|$. A site lies on at most $2\le2D(D-1)=4$ plaquettes, and a plaquette with a link in $B_n$ contains a site of $W_n$. In a step (B) the link $e_0$ is in $E(W_n)$ for all $n\ge1$.

All other steps are unchanged, so (4) and (5) hold with the constants for $D=2$. $\square$

`verify.py` solves this chain for $SU(2)$ numerically at all distances up to 60, and it tests the filling and the cost inequality on it.

-----
## 7. Two space-time dimensions

*Proof of Proposition 2.* For $d=2$ the slice is a ring of $L$ links without plaquettes, and $T=K$. With charges $\rho$, $\rho^*$ at distance $R$ the label is constant on each of the two arcs, $r$ on the arc of length $R$ and $s$ on the other one, and $V_\rho=\min[R\,u(r)+(L-R)u(s)]$ over the pairs for which $V_\rho$ occurs in $
[... 4735 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:32:47

````
command:
cd /WORK/PC-8100231
python3 -I - <<'E'
p='t/p/s5.md'; s=open(p).read()
i=s.index('**One step.**'); j=s.index('*The operators.*')
s=s[:i]+r'''**One step.** Let $q$ have values in $\mathcal R$. Suppose that either

- (A) $\kappa=0$, $[q_x]=[q'_x]$ for all $x$, and $P=\{x:q_x\ne q'_x\}$ has $s\ge1$ elements, or
- (B) $G$ is semisimple, $q'$ and $q$ differ at most at the two ends $o,y$ of a link $e_0$, and $[q]-[q']=\mathrm{div}\,\kappa$ with $\kappa$ zero off $e_0$. In this case put $P=\{o\}$ and $s=1$.

For $n\ge1$ let $W_n=\bigcup_{o\in P}W_n(o)$ be the union of the cubes of Section 4. The properties (G2) and (G3) hold for this union (with "all neighbours of $P$" in (G3)), (G1) becomes $|W_n|\le s(2n+1)^D$, and Lemmas 6 and 7 use (G2) and local counts only. So they hold for $W_n$. In case (B) the link $e_0$ is in $E(W_n)$ for all $n\ge1$. The irreps $q'_x$, $x\in P$, are arbitrary in (A).

*The radius.* We may lower $a$, so let $a\le2$. Put $\varepsilon=\frac a{4(C_1+1)}$ and $Z_n(r)=U(E(W_n))+|W_n|$. For a labelling $r$ let $n(r)$ be the smallest $n\ge1$ with $U(\partial W_n)\le\varepsilon Z_n(r)$. It exists, because $\partial W_n=\emptyset$ when $W_n$ is the whole slice. If $n<n(r)$, then by (G3) $E(W_n)\cup\partial W_n\subset E(W_{n+1})$ and $Z_{n+1}\ge Z_n+U(\partial W_n)>(1+\varepsilon)Z_n$. Since $Z_1\ge|W_1|\ge s$,
$$Z_{n(r)}(r)\ge s(1+\varepsilon)^{n(r)-1}.\tag{3}$$

'''+s[j:]
i=s.index('*Largest eigenvalues.*'); j=s.index('*Schatten norms, $G$ semisimple.*')
s=s[:i]+r'''*Proof of (a).* Use step (A) and Lemma 1(b) with the classes $\gamma=n$. By (3), (4) and (G1),
$$\frac{\Lambda(q')}{\Lambda(q)}\le\sum_{n\ge1}e^{s g_n},\qquad g_n=-\frac a4(1+\varepsilon)^{n-1}+C_3'(2n+1)^D,\qquad C_3'=C_2'+\frac a2+4D(D-1)\|\varphi\|_\infty .\tag{5}$$
The series converges, since $(1+\varepsilon)^n$ grows faster than every power of $n$. No sum over labels or basis vectors is needed here. The numbers $C_1,C_2'$ of Lemma 7 depend on $\mathcal R$ through the levels of $q$ only, so the bound is uniform in $q'$. As $s\ge1$ is an integer, $\sum_ne^{sg_n}\le\big(\sum_ne^{g_n}\big)^s$. So (a) holds with $C=\max(0,\log\sum_ne^{g_n})$. If $S(q')=0$ there is nothing to prove, and if $S(q')\ne0$ then Lemma 6 shows $S(q)\ne0$. $\square$

'''+s[j:]
s=s.replace("one step (A) or (B). Use Lemma 1(a).","one step (B), or one step (A) with $s=1$. Use Lemma 1(a).")
open(p,'w').write(s)
E
cat > t/p/s7.md <<'E'
## 7. The limit space

In this section $X_n$ is a sequence of tori that defines a limit state, $T_n$ is the transfer matrix of $X_n$ divided by its largest eigenvalue, and $\Omega_n>0$ is the normalized ground state. So $0\le T_n\le1$ and $T_n\Omega_n=\Omega_n$. For a finite set $F$ of links of $\mathbb Z^D$ let $\mathcal A_F=B(L^2(G^F))$. It acts on $L^2(G^{E(X_n)})$ for all large $n$. An operator in some $\mathcal A_F$ is called *local*.

**The space.** Fix an ultrafilter on the index set that contains the tails of the sequence, and write $\lim$ for the limit along it. In the ultraproduct of the Hilbert spaces $L^2(G^{E(X_n)})$ let $\Omega$ be the class of $(\Omega_n)$. Local operators act on it, and $(T_n)$ defines an operator $T$ with $0\le T\le1$ and $T\Omega=\Omega$. Let $\mathcal H$ be the closure of $\{X\Omega:X\text{ local}\}$. For a finite slice we put $\mathcal H=L^2(G^E)$, with $T$ divided by $\Lambda(0)$. All operators on $L^2(G^E)$ are local in this case, and the statements of this section are immediate or have the same proof.

**Lemma 11 (local normality).** The representation of each $\mathcal A_F$ on $\mathcal H$ is normal. So $\mathcal H\cong L^2(G^F)\otimes\mathcal H_F$, where $\mathcal A_F$ acts on the first factor. $\mathcal H$ is separable.

*Proof.* Write a point of $G^{E(X_n)}$ as $(u,\zeta)$ with $u\in G^F$. In $\Omega_n(u,\zeta)=\int T_n(u,\zeta;U')\Omega_n(U')dU'$ the kernel depends on $u$ only through $f$ at the links of $F$ and through the plaquettes that touch $F$. As $\varphi$ and $\log f$ are uniformly continuous, $\Omega_n(\bar u,\zeta)\le e^{\delta(u,\bar u)}\Omega_n(u,\zeta)$ with a function $\delta$ that does not depend on $n$ and tends to 0 uniformly when $\bar u\to u$. It is also bounded by a constant $\delta_F$. The reduced density kernels $\varrho_n(u,\bar u)=\int\Omega_n(u,\zeta)\Omega_n(\bar u,\zeta)d\zeta$ satisfy $\int\varrho_n(u,u)du=1$. So they are bounded by $e^{2\delta_F}$, and they are equicontinuous. By the theorem of Arzelà and Ascoli they converge uniformly along the ultrafilter to a continuous kernel $\varrho$ of a positive operator with trace $\int\varrho(u,u)du=1$. So $\langle\Omega,X\Omega\rangle=\mathrm{Tr}(\varrho X)$ for $X\in\mathcal A_F$ is a normal state. For $Y\in\mathcal A_{F'}$ with $F'\supset F$, $\langle Y\Omega,XY\Omega\rangle=\mathrm{Tr}(\varrho_{F'}Y^*XY)$ is normal in $X\in\mathcal A_F$. The vectors $Y\Omega$ are dense, and norm limits of normal functionals are normal. So the representation is normal, and normal representations of $B(L^2(G^F))$ have the stated form. The unit ball of $\mathcal A_F$ has a countable strongly dense set, and there are countably many $F$. So $\mathcal H$ is separable. $\square$

For a finite set $F$ let $K_F$ be the product of the convolutions with $f$ on the links of $F$. An operator $X_0\in\mathcal A_F$ is called *finite* if $X_0=pX_0p$ for the projection $p$ onto finitely many labels on $F$. Then $K_F^{\pm1}X_0K_F^{\mp1}$ are bounded, because $k>0$.

**Lemma 12.** $T\mathcal H\subset\mathcal H$, and $T$ is injective on $\mathcal H$.

*Proof.* Let $V_F$ be the sum of the terms of $\mathcal V$ from the plaquettes that touch $F$. $\mathcal V-V_F$ commutes with $\mathcal A_F$. Let $X_0\in\mathcal A_F$ be finite. A direct computation with $T=\Lambda^{-1}e^{-\mathcal V/2}Ke^{-\mathcal V/2}$ gives
$$T\,e^{V_F/2}X_0e^{-V_F/2}=e^{-V_F/2}K_FX_0K_F^{-1}e^{V_F/2}\,T,\qquad e^{-V_F/2}X_0e^{V_F/2}\,T=T\,e^{V_F/2}K_F^{-1}X_0K_Fe^{-V_F/2}.\tag{10}$$

*Density.* Let $Y\in\mathcal A_{F_0}$, and let $F$ contain all links of the plaquettes that touch $F_0$. Write $V_F=V_{in}+V_{bd}$, where $V_{in}$ has the plaquettes with all links in $F$. The plaquettes of $V_{bd}$ do not touch $F_0$. So $Y$ commutes with $V_{bd}$. The operator $e^{-V_{in}/2}Ye^{V_{in}/2}\in\mathcal A_F$ is the strong limit of a bounded sequence of finite operators $X_0$. By Lemma 11 $e^{V_F/2}X_0e^{-V_F/2}\to e^{V_{bd}/2}Ye^{-V_{bd}/2}=Y$ strongly on $\mathcal H$. The same holds with $V$ replaced by $-V$. So both families $e^{\pm V_F/2}X_0e^{\mp V_F/2}\Omega$ are dense in $\mathcal H$.

By the first identity in (10) $T$ maps a dense set to $\mathcal H$. By the second one, applied to $\Omega=T\Omega$, $T\mathcal H$ contains a dense set. $T$ is self-adjoint, so its kernel on $\mathcal H$ is 0. $\square$

**Lemma 13 (removing links).** Let $F$ be a finite set of links and $\Pi$ a finite set of plaquettes that contains all plaquettes that touch $F$. Let $V_\Pi$ be the part of $\mathcal V$ from $\Pi$. There is a bounded, positive and injective operator $T_{F,\Pi}$ on $\mathcal H$ that commutes with $\mathcal A_F$ and satisfies
$$e^{V_\Pi/2}Te^{V_\Pi/2}=K_FT_{F,\Pi}.$$
If $\Pi'\supset\Pi$, then $T_{F,\Pi'}=e^{V_{\Pi'\setminus\Pi}/2}T_{F,\Pi}e^{V_{\Pi'\setminus\Pi}/2}$. If $F'\supset F$ and $\Pi$ contains all plaquettes that touch $F'$, then $T_{F,\Pi}=K_{F'\setminus F}T_{F',\Pi}$.

*Proof.* On a finite slice $\mathcal V-V_\Pi$ does not depend on the links of $F$. So $e^{V_\Pi/2}Te^{V_\Pi/2}=K_F\otimes S$ with $S\ge0$ on the space of the other links, and $\|K_F\|\|S\|\le e^{\sup V_\Pi}$. So the operators $1\otimes S$ are bounded uniformly in $n$ and define $T_{F,\Pi}$ on the ultraproduct. It commutes with $\mathcal A_F$ and satisfies the identity. For the projection $p_r\in\mathcal A_F$ onto the label $r$ on $F$ one has $T_{F,\Pi}p_r=k(r)^{-1}p_re^{V_\Pi/2}Te^{V_\Pi/2}p_r$. This preserves $\mathcal H$ by Lemma 12, and $\sum_rp_r=1$ strongly on $\mathcal H$ by Lemma 11. So $T_{F,\Pi}\mathcal H\subset\mathcal H$. It is injective, because $e^{V_\Pi/2}Te^{V_\Pi/2}$ is injective. The other two identities hold on each finite slice. $\square$

**Sectors and energies.** The gauge transformation $g$ at the site $x$ acts on $\mathcal H$ by a local unitary operator, $(R_x(g)\Psi)(U)=\Psi(U^g)$. It is strongly continuous in $g$ by Lemma 11, commutes with $T$ and fixes $\Omega$. Let $q$ be a charge assignment that is trivial off a finite set. $\mathcal H_q$ is the space of all $\Psi\in\mathcal H\otimes\bigotimes_xV_{q_x}$ with $R_x(g)\Psi=q_x(g)\Psi$ for all $x,g$, where $q_x(g)$ acts on the factor $V_{q_x}$. Put $E^\infty(q)=-\log\|T|_{\mathcal H_q}\|$ (and $\infty$ if $\mathcal H_q=0$). For a finite slice this is $E(q)$.

**Lemma 14 (comparison in the limit).** Let (W) hold, and let $q,q'$ be as in Theorem 1(a), both trivial off a finite set. With the same constant $C$, $E^\infty(q)\le E^\infty(q')+C\,\#\{x:q_x\ne q'_x\}$.

*Proof.* Use the operators of Section 5, step (A). For the classes $n\le m$ they lie in $\mathcal A_F$ with a finite set $F$ that depends on $m$ only, when the torus is large. Let $p_n=\sum_{i\in n}D_i^*D_i$. It is the projection onto the labellings with $n(r)=n$, and $p_{>m}=1-\sum_{n\le m}p_n$ is local as well. By (2), for a set $F_m$ that contains the links of all $B_n$, $n\le m$,
$$\sum_{i\in n}w_iO_i^*TO_i=T\,e^{V_{F_m}/2}p_ne^{-V_{F_m}/2}\quad(n\le m),\qquad T-\sum_{n\le m}\sum_{i\in n}w_iO_i^*TO_i=T\,e^{V_{F_m}/2}p_{>m}e^{-V_{F_m}/2}.$$
The first identity holds for each $i$ separately, with $D_i^*D_i$ in place of $p_n$. So it holds on $\mathcal H$ for each $i$, and by Lemma 11 also for the sum. In every torus the last operator is the sum of the terms with $n>m$ in (2). By the proof of Lemma 1(b) and $T\le1$ its quadratic form on $S(q')$ is at most $\delta_m=\sum_{n>m}e^{sg_n}$. This passes to the limit. Hence for $\Psi\in\mathcal H_{q'}$ the proof of Lemma 1(b) gives $\langle\Psi,T\Psi\rangle\le(\delta_m+e^{-E^\infty(q)}\sum_{n\le m}e^{sg_n})|\Psi|^2$, because $O_i\Psi\in\mathcal H_q$. Let $m\to\infty$. $\square$

**Loops.** By (7) and (8) the expectations of a limit state are $\langle W_\rho(R,t)\rangle=\langle A\Omega,T^tA\Omega\rangle$ with $A\Omega\in\mathcal H_q$, where $q$ has $\rho,\rho^*$ at distance $R$. So (8) and (9) hold in $\mathcal H$ with $E^\infty$. As $T$ is injective, $\langle W_\rho(R,t)\rangle>0$.

## 8. Words and reflection

From here to the end of Section 9 $\mathcal H$ is the space of a limit state, or of the slice $\{-n,\dots,n\}\times Y$ of Theorem 2(a). A link is a *right link* if both ends have $z\ge0$, and a *left link* otherwise. A site with $z<0$ is a *left site*. For a site $x$ with $z(x)\le0$ let $\tau_x$ be the holonomy along the straight path in the $z$ direction from $x$ to the plane $z=0$. Let $x_0=(-a,y_0)$, $a\ge1$, and $A_j=\rho(\tau_{x_0})e_j$ for an orthonormal basis $e_j$ of $V_\rho$. $A_j$ maps $\mathcal H$ to $\mathcal H\otimes V_\rho$. Let
$$\mathcal K=\{\Psi\in\mathcal H\otimes V_\rho:\ R_x(g)\Psi=\rho(g)^{\delta_{x,x_0}}\Psi\ \text{for all left sites }x\}.$$
Then $A_j\Omega\in\mathcal K$. A *word* is a vector
$$F_0TF_1T\cdots TF_mA_j\Omega,\qquad m\ge0,$$
where the $F_i$ are continuous functions of finitely many right links. Words lie in $\mathcal K$. Let $\mathcal N$ be the closed span of all words.

**Proposition 3 (reflection bound).** $\|T|_{\mathcal N}\|\le e^{-V_\rho(2a)/2}$.

*Proof.* Let $\Psi=F_0T\cdots F_mA_j\Omega$ and $\Psi'=F'_0T\cdots F'_{m'}A_{j'}\Omega$ be words. On a finite slice (7) gives, with $t'=m+t+m'$,
$$\langle\Psi,T^t\Psi'\rangle=\mathbb E\big[h_{jj'}\Phi\big],\qquad h_{jj'}=\big(\rho(\tau^{(0)}_{x_0})^*\rho(\tau^{(t')}_{x_0})\big)_{jj'},$$
where $\Phi$ is a function of the right links and $|\Phi|\le\prod\|F_i\|_\infty\prod\|F'_i\|_\infty=:c$. On a torus with $N$ sites in the $z$ direction let $n$ be so large that all right links in question have $0\le z\le N/2$. Let $\mathcal P$ be the family of all links in the plane $z=0$ (and in the plane $z=N/2$ for a torus) at all times. In the process of Section 6 with finite time extent the density is a product of factors for the plaquettes, and each plaquette lies in one of the two closed halves. So the two halves are conditionally independent given $\mathcal P$, and the reflection $\theta:z\to-z$ maps one conditional law to the other. This remains true in the limit of infinite time extent for the expectations that we need. So
$$|\mathbb E[h_{jj'}\Phi]|=|\mathbb E[\mathbb E(h_{jj'}|\mathcal P)\mathbb E(\Phi|\mathcal P)]|\le c\,\big(\mathbb E|\mathbb E(h_{jj'}|\mathcal P)|^2\big)^{1/2}=c\,\big(\mathbb E[h_{jj'}\overline{\theta h_{jj'}}]\big)^{1/2}.$$
All terms $\mathbb E[h_{jj'}\overline{\theta h_{jj'}}]$ are nonnegative, and their sum over $j,j'$ is the expectation of the character $\chi_\rho$ of the closed path that consists of the path in $h$ and its mirror image. This is the rectangle with the static sides at $z=\pm a$ and $t'$ time steps. So $|\langle\Psi,T^t\Psi'\rangle|\le c\,(d_\rho\langle W_\rho(2a,t')\rangle)^{1/2}\le c\,(d_\rho\langle W_\rho(2a,t)\rangle)^{1/2}$, because the loop does not increase in time. The constants do not depend on the slice. So the bound holds for limit states too. By linearity $\langle\Psi,T^t\Psi\rangle\le C_\Psi\langle W_\rho(2a,t)\rangle^{1/2}$ for all finite linear combinations $\Psi$ of words. The largest point of the spectral measure of $\Psi$ is $\lim_t\langle\Psi,T^t\Psi\rangle^{1/t}\le e^{-V_\rho(2a)/2}$. These $\Psi$ are dense in $\mathcal N$, and $T\mathcal N\subset\mathcal N$. So the spectrum of $T$ on $\mathcal N$ ends there. $\square$

**Proposition 4 (words are dense).** If $k>0$ and (F) holds, then $\mathcal N=\mathcal K$.

The proof is in Section 9.

**Proof of Theorem 2.** Let $q_{x_0}=\rho$ and let $q_x$ be trivial at all other left sites. $\mathcal H_q$ is a subspace of $\mathcal K\otimes\bigotimes_{z(x)\ge0}V_{q_x}$, and $T$ acts as $T\otimes1$. So $e^{-E^\infty(q)}=\|T|_{\mathcal H_q}\|\le\|T|_{\mathcal K}\|=\|T|_{\mathcal N}\|\le e^{-V_\rho(2a)/2}$. This is (a) for the finite slice and (b) for limit states. $\square$

On a finite torus Proposition 4 can fail. The flux that winds around the torus in the $z$ direction is a conserved quantity which right functions and $T$ do not change. This is why (a) is stated for slices that are free in the $z$ direction and (b) for infinite tori.
E
cat > t/p/s9.md <<'E'
## 9. Words are dense: proof of Proposition 4

Let $\mathfrak C$ be the orthogonal projection of $\mathcal K$ onto $\mathcal N$, and let $\mathfrak B$ be the set of all bounded operators on $\mathcal K$ that commute with $\mathfrak C$. $\mathfrak B$ is a von Neumann algebra.

**Known elements.** $\mathfrak B$ contains $T$, all continuous functions of finitely many right links, and $R_x(g)$ for $z(x)\ge0$. Indeed these operators and their adjoints map $\mathcal K$ to $\mathcal K$ and words to combinations of words. For $R_x(g)$ this holds since $R_x(g)$ commutes with $T$, fixes $\Omega$, satisfies $R_x(g)F=F^gR_x(g)$ with $F^g(U)=F(U^g)$, and maps $A_j$ to a linear combination of the $A_i$ (if $x$ is the end of the path of $\tau_{x_0}$) or to $A_j$.

**Notation on the left side.** $\hat e$ is the unit step in the $z$ direction. The *depth* of a site is $-z$. For a left site $x$ let $h_x$ be the link from $x$ to $x+\hat e$, so $\tau_x=h_x\tau_{x+\hat e}$, and let $x^-=x-\hat e$. A link in a plane $z=$ const is called *vertical*. For a vertical link $e$ from $x$ to $x'$ at depth $k\ge0$ put $w_e=\tau_x^{-1}U_e\tau_{x'}$ (so $w_e=U_e$ at depth 0), and let $e^-$ be its translate at depth $k+1$. We use these local unitary operators, which preserve $\mathcal K$.

- $\hat W_e(g)$ is the substitution $U_e\to\tau_xg^{-1}\tau_x^{-1}U_e$, that is $w_e\to g^{-1}w_e$. For a link that ends at $x$ we reverse its orientation first. The operators $\hat W_e(g)$ and the continuous functions of $w_e$ generate a von Neumann algebra $\mathcal B_e\cong B(L^2(G))$. For different links these algebras commute.
- $\hat E_x(g)$ is the substitution $h_x\to h_x\tau_{x+\hat e}\,g\,\tau_{x+\hat e}^{-1}$, that is $\tau_x\to\tau_xg$. We have $\hat E_x(g)\hat E_x(g')=\hat E_x(gg')$. As $f$ is a class function, the convolution with $f$ on $h_x$ is
$$K_{h_x}=\int_Gf(g)\hat E_x(g)\,dg.\tag{11}$$
- $Z(g)=\rho(\tau_{x_0}g\tau_{x_0}^{-1})$ acts on the factor $V_\rho$.

The convolution $K_e$ on a vertical link is the convolution with $f$ in the variable $w_e$.

*Plaquettes.* A plaquette that contains $h_x$ and $h_{x'}$ has the vertical links $e^-$ (from $x$ to $x'$) and $e$. Its holonomy is conjugate to $w_{e^-}w_e^{-1}$, so its weight is $\varphi(w_ew_{e^-}^{-1})$. We call it the *lower* plaquette of $e$ and the *upper* plaquette of $e^-$. The other plaquettes at $e$ are *in-layer* plaquettes (in the plane of $e$), and their holonomies are conjugate to products of the $w$ of their links. For $z(e)=0$ there is also the plaquette on the right side of $e$.

*Gauss law.* Let $x$ be a left site and $\hat W_x(g)=\prod_{e\ni x}\hat W_e(g)$ over the vertical links at $x$, all oriented away from $x$. On $\mathcal K$
$$\hat E_x(g)=\hat E_{x^-}(g)\,\hat W_x(g)\,Z(g)^{\delta_{x,x_0}} .\tag{12}$$
Here $\hat E_{x^-}(g)=1$ if $x^-$ is not in the slice. To see this apply to $\Psi\in\mathcal K$ the gauge transformation at $x$ with $\gamma=\tau_xg\tau_x^{-1}$, where the parameter may depend on $U$ because the covariance of $\Psi$ holds pointwise. It replaces $h_x$ by $\gamma h_x=h_x\tau_{x+\hat e}g\tau_{x+\hat e}^{-1}$, the link $h_{x^-}$ by $h_{x^-}\tau_xg^{-1}\tau_x^{-1}$ and $U_e$ by $\tau_xg\tau_x^{-1}U_e$, and it multiplies $\Psi$ by $\rho(\gamma)^{\delta_{x,x_0}}$. The substitutions for the same $g$ commute. So $\hat E_x(g)\hat E_{x^-}(g)^{-1}\hat W_x(g)^{-1}=Z(g)^{\delta_{x,x_0}}$ on $\mathcal K$. For a site $x$ with $z(x)=0$ the same computation with $\tau_x=1$ shows that $\hat E_{x^-}(g^{-1})$ is $R_x(g)$ times left translations of the right links at $x$.

### Three elimination steps

The operators $T_{F,\Pi}$ of Lemma 13 preserve $\mathcal K$, because $T$, $V_\Pi$ and $K_F$ commute with gauge transformations. We use Lemma 13 without mention. (S0) If $T_{F,\Pi}\in\mathfrak B$ and $\varphi(U_p)\in\mathfrak B$, then $T_{F,\Pi\cup p}\in\mathfrak B$.

**(S1)** *Let $T_{F,\Pi}\in\mathfrak B$, let $h_x\notin F$, let $\Pi$ contain all plaquettes at $h_x$, and let $\hat E_x(g)\in\mathfrak B$ for all $g$. Then $T_{F\cup h_x,\Pi}\in\mathfrak B$.*

*Proof.* $T_{F,\Pi}=K_{h_x}T'$ with $T'=T_{F\cup h_x,\Pi}$, and $K_{h_x}\in\mathfrak B$ by (11). So $K_{h_x}(\mathfrak CT'-T'\mathfrak C)=0$, where we used that $T'$ commutes with $K_{h_x}$. $K_{h_x}$ is injective. $\square$

**(S2)** *Let $e$ be a vertical link at depth $k\ge0$, or any right link (then put $w_e=U_e$). Let $e\notin F$, let $T_{F,\Pi}\in\mathfrak B$, let all continuous functions of $w_e$ be in $\mathfrak B$, and let $\Pi$ contain all plaquettes at $e$ except possibly the lower plaquette $p$ of a vertical link $e$. Then $\mathcal B_e\subset\mathfrak B$ and $T_{F\cup e,\Pi\cup p}\in\mathfrak B$, and if $p$ is present and not in $\Pi$, then all continuous functions of $w_{e^-}$ are in $\mathfrak B$.*

*Proof.* By Lemma 11 $\mathcal K=L^2(G)\otimes\mathcal G$ such that $\mathcal B_e$ acts on the first factor, whose variable is $w=w_e$. The operator $S=T_{F\cup e,\Pi\cup p}$ commutes with $\mathcal B_e$, so it acts on $\mathcal G$. It is injective there. Put $m_w=e^{\varphi(ww_{e^-}^{-1})/2}$ (and $m_w=1$ if there is no such $p$). This is a positive invertible operator on $\mathcal G$, and $T_{F,\Pi}$ has the kernel $f(ww'^{-1})\,m_wSm_{w'}$. $\mathfrak C$ commutes with functions of $w$, so $\mathfrak C=\int^\oplus\mathfrak C_w\,dw$ with projections $\mathfrak C_w$ on $\mathcal G$. It commutes with $T_{F,\Pi}$ and $f>0$. So for almost all $(w,w')$
$$\mathfrak C_wm_wSm_{w'}=m_wSm_{w'}\mathfrak C_{w'},\qquad\text{that is}\qquad(m_w^{-1}\mathfrak C_wm_w)\,S=S\,(m_{w'}\mathfrak C_{w'}m_{w'}^{-1}).$$
The left side depends on $w$ only and the right side on $w'$ only. So both are constant almost everywhere. The range of $S$ is dense, so $D=m_w^{-1}\mathfrak C_wm_w$ is constant. From $\mathfrak C_w=\mathfrak C_w^*$ we get $m_w^2D=D^*m_w^2$ for almost all $w$, and by continuity for all $w$. Hence $D$ commutes with $m_{w_2}^{-2}m_{w_1}^2=\exp[\varphi(w_1v^{-1})-\varphi(w_2v^{-1})]$, $v=w_{e^-}$, for all $w_1,w_2\in G$. These functions of $v$ separate the points of $G$. Indeed, if they agree at $v$ and $v'$ for all $w_1,w_2$, then $\varphi(wv^{-1})-\varphi(wv'^{-1})$ does not depend on $w$. Its integral over $w$ is 0, so it vanishes, and $\varphi(wv'v^{-1})=\varphi(w)$ for all $w$. By (F) $v=v'$. By the theorem of Stone and Weierstrass $D$ commutes with all continuous functions of $v$, in particular with $m_w$. So $\mathfrak C_w=D$ for almost all $w$. Therefore $\mathfrak C=1\otimes D$ commutes with $\mathcal B_e$ and with functions of $v$, and the relation above becomes $DS=SD$. $\square$

**Lemma 15 (derivative identity).** Let $r$ be a strongly continuous unitary representation of $G$, $q\ge1$ an integer, $X\in\mathfrak g$ and $dr(X)$ the generator of $r(e^{sX})$. Put $\Theta=\int f(t)^{q+1}r(t)\,dt$. Then $\Theta$ is positive and injective and commutes with all $r(g)$, it maps into the domain of $dr(X)$, and
$$\frac d{ds}\Big|_{s=0}\int f(t)^q\,f(e^{-sX}t)\,r(t)\,dt=\frac1{q+1}\,dr(X)\,\Theta$$
in norm. (With $e^{sX}$ in place of $e^{-sX}$ the sign changes.)

*Proof.* $f^{q+1}$ is a $C^1$ class function. On vectors of type $\lambda$ the operator $\Theta$ is the number $\frac1{d_\lambda}\int f^{q+1}\chi_\lambda$. The product of characters has nonnegative coefficients. $f$ has positive coefficients at all irreps, and $f^q$ has a positive coefficient at the trivial irrep. So all coefficients of $f^{q+1}$ are positive. This gives the first statements. Next $f(t)^q\frac d{ds}f(e^{-sX}t)|_0=\frac1{q+1}\frac d{ds}f(e^{-sX}t)^{q+1}|_0$, uniformly in $t$, and $\int f(e^{-sX}t)^{q+1}r(t)dt=r(e^{sX})\Theta$. $\square$

**(S3)** *Let $x_1=x_0^-$ be a site of the slice, and let $e_1,\dots,e_q$ be the vertical links at $x_1$, oriented away from $x_1$. Here $q=2(D-1)\ge2$. Let $T_{F,\Pi}\in\mathfrak B$ where $F$ contains all $h_x$ of the column of $x_0$ up to the depth of $x_0$, but not $h_{x_1}$, no $e_i$ and no deeper link. Let $\Pi$ contain all plaquettes at $h_{x_1}$ and all plaquettes at the $e_i$ except their lower plaquettes $p_i$. Let all continuous functions of the $w_{e_i}$ and the operators $Q(g)=\hat E_{x_1}(g)Z(g)$ be in $\mathfrak B$. Then $\mathcal B_{e_i}$, $\hat E_{x_1}(g)$, $Z(g)$, all continuous functions of $w_{e_i^-}$, and $T_{F'',\Pi''}$ with $F''=F\cup\{h_{x_1},e_1,\dots,e_q\}$, $\Pi''=\Pi\cup\{p_1,\dots,p_q\}$ are in $\mathfrak B$.*

*Proof.* The other ends of the $e_i$ are distinct, because the factors of $Y$ are cycles with at least 3 sites (or lines $\mathbb Z$). By Lemma 11 $\mathcal K=L^2(G^q)\otimes\mathcal G$, where the $\mathcal B_{e_i}$ act on the first factor with the variables $w=(w_1,\dots,w_q)$, $w_i=w_{e_i}$. The following operators commute with all $\mathcal B_{e_i}$, so they act on $\mathcal G$.

- $S=T_{F'',\Pi''}$, positive and injective,
- $v_i=w_{e_i^-}$ (as multiplication operators) and $m_w=\prod_im_{i}$, $m_i=e^{\varphi(w_iv_i^{-1})/2}$,
- $r(g)=\hat E_{x_1^-}(g)$. It maps $v_i$ to $g^{-1}v_i$, so $r(g)m_wr(g)^{-1}=m_{gw}$ with $gw=(gw_1,\dots,gw_q)$.

$S$ commutes with $r(g)$. Indeed the plaquettes at $h_{x_1^-}$ are exactly the $p_i$, and they are in $\Pi''$. So $S=K_{h_{x_1^-}}S''$, where $S''$ commutes with all operators on the links of $F''\cup h_{x_1^-}$. $r(g)$ acts on these links only, and it commutes with the convolution on $h_{x_1^-}$, since it is a right translation by an element that depends on the other links.

By (11), (12) at $x_1$ (where $Z$ is absent) and $\hat W_{x_1}(t):w\to t^{-1}w$, the operator $T_{F,\Pi}=m\,K_{h_{x_1}}\prod_iK_{e_i}\,S\,m$ has the kernel
$$m_w\,\Phi(ww'^{-1})\,S\,m_{w'},\qquad\Phi(g_1,\dots,g_q)=\int f(t)\prod_{i=1}^qf(t^{-1}g_i)\,r(t)\,dt .$$
$\Phi$ is $C^1$ in the operator norm, commutes with $S$, and $\Phi(1)=\Theta$ is the operator of Lemma 15, since $f(t^{-1})=f(t)$.

*Continuity.* As in (S2) $\mathfrak C=\int^\oplus\mathfrak C_wdw$. Put $D_w=m_w^{-1}\mathfrak C_wm_w$. The operators $D_w$ are uniformly bounded, $D_w^*=m_w\mathfrak C_wm_w^{-1}$, and for almost all $(w,w')$
$$D_w\,\Phi(ww'^{-1})\,S=\Phi(ww'^{-1})\,S\,D_{w'}^*.\tag{13}$$
So $\|D_w\Theta S-\Theta SD_{w'}^*\|\le c\,\|\Phi(ww'^{-1})-\Theta\|$, and by comparing $w_1,w_2$ with a common $w'$ we see that $D_w\Theta S$ agrees almost everywhere with a norm continuous function. $\Theta S$ is self-adjoint and injective, so its range is dense. So $D_w$ has a strongly continuous version, which we use from now on. Then $\mathfrak C_w=m_wD_wm_w^{-1}$ is strongly continuous, self-adjoint for all $w$, and (13) holds for all $w,w'$. For $w=w'$ it says $D_w\Theta S=\Theta SD_w^*$.

*Dependence on $w_i$.* Let $c=\frac1{q+1}$, let $X\in\mathfrak g$, and let $w(s)$ be $w$ with $w_i$ replaced by $e^{sX}w_i$. By Lemma 15 $\Phi$ at $g_i=e^{sX}$ and $g_j=1$ $(j\ne i)$ is $\Theta+s\,c\,dr(X)\Theta+o(s)$ in norm, because $f(t^{-1}e^{sX})=f(e^{-sX}t)$. Insert this in (13) with $w(s)$ and $w$. We get
$$\frac{D_{w(s)}-D_w}s\,\Theta S=c\,dr(X)\Theta S D_w^*-D_{w(s)}\,c\,dr(X)\Theta S+o(1)\ \longrightarrow\ c\,\big[dr(X)D_w-D_wdr(X)\big]\Theta S$$
strongly for $s\to0$. In the first term we used $\Theta SD_w^*=D_w\Theta S$, whose range is therefore in the domain of $dr(X)$. The same holds at each $w(s)$. Let $\eta$ be in the domain of $dr(X)$ and $\eta_s=r(e^{csX})\eta$. $\Theta S$ commutes with $r$. So
$$\frac d{ds}D_{w(s)}\Theta S\eta_s=c[dr(X)D_{w(s)}-D_{w(s)}dr(X)]\Theta S\eta_s+D_{w(s)}\Theta S\,c\,dr(X)\eta_s=c\,dr(X)\,D_{w(s)}\Theta S\eta_s .$$
The solution of this equation is $D_{w(s)}\Theta S\eta_s=r(e^{csX})D_w\Theta S\eta$ (pair with vectors in the domain of $dr(X)$ to see that $r(e^{-csX})D_{w(s)}\Theta S\eta_s$ is constant). The vectors $\Theta S\eta$ are dense. So
$$D_{w(s)}=r(e^{csX})\,D_w\,r(e^{csX})^{-1}\qquad\text{for each }i,\ X\in\mathfrak g,\ s\in\mathbb R.\tag{14}$$

*$D_w$ commutes with $r$.* Use (14) for two different indices $i\ne j$ with $X$ and $X'$. The changes of $w_i$ and of $w_j$ can be made in both orders. So $D_w$ commutes with $r(g^{-1}g'^{-1}gg')$ for $g=e^{cX}$, $g'=e^{cX'}$. The exponential map of $G$ is surjective, so $g,g'$ are arbitrary, and $D_w$ commutes with $r([G,G])$. Next let $g=e^X$ with $X$ in the centre of $\mathfrak g$. Then $Z(g)$ is a scalar, so $\hat E_{x_1}(g)\in\mathfrak B$. By (12) $\hat E_{x_1}(g)=r(g)\hat W_{x_1}(g)$. That it commutes with $\mathfrak C$ means $\mathfrak C_{gw}=r(g)\mathfrak C_wr(g)^{-1}$, and the same holds for $D_w$, because $m_{gw}=r(g)m_wr(g)^{-1}$. But (14), applied to all $q$ indices, gives $D_{gw}=r(e^{qcX})D_wr(e^{qcX})^{-1}$. So $D_w$ commutes with $r(e^{(1-qc)X})=r(e^{X/(q+1)})$. Hence it commutes with $r$ on the identity component of the centre. $G$ is the product of this component and $[G,G]$. So $D_w$ commutes with all $r(g)$.

*End.* By (14) $D_w=D$ does not depend on $w$. As in (S2) $D$ commutes with $m_{w}^{-2}m_{w'}^2$ for all $w,w'$. Vary one $w_i$ at a time. Then $D$ commutes with all continuous functions of each $v_i$, hence with $m_w$, and $\mathfrak C_w=D$. So $\mathfrak C=1\otimes D$ commutes with all $\mathcal B_{e_i}$, with functions of $v_i$, with $r(g)$, with $\hat E_{x_1}(g)=r(g)\hat W_{x_1}(g)$, and so with $Z(g)=\hat E_{x_1}(g)^{-1}Q(g)$. Finally $D\Theta S=\Theta SD$, and $D$ commutes with $\Theta$. So $\Theta(DS-SD)=0$ and $DS=SD$. $\square$

If $x_1$ lies in the deepest layer of a finite slice, then there are no $p_i$ and no $h_{x_1^-}$. The proof holds with $m=1$ and $r=1$, and (14) says directly that $D_w$ is constant.

### The induction

We go down layer by layer. For a finite slice let $B_m=Y$ for all $m$. For a limit state let $B_m\subset\mathbb Z^{D-1}$ be the cube of radius $m$ around $y_0$. Fix a large integer $M$ and a finite set $F_R$ of right links that contains all right links at the sites $(0,y)$, $y\in B_M$.

*Stage 0.* Start with $T=T_{\emptyset,\emptyset}\in\mathfrak B$. All plaquettes made of right links have weights in $\mathfrak B$, so we may add them to $\Pi$ by (S0). A right link in no plane $z=0$ lies on such plaquettes only. A vertical link at $z=0$ lies on such plaquettes and on its lower plaquette. So (S2) applies to the links of $F_R$ one after the other. The result is $T_{F_R,\Pi}\in\mathfrak B$, $\mathcal B_e\subset\mathfrak B$ for $e\in F_R$, and all continuous functions of $w_e$ for the vertical $e$ at depth 1 with both ends over $B_M$. By the last statement on the Gauss law, $\hat E_x(g)\in\mathfrak B$ for $x=(-1,y)$, $y\in B_M$, or $Q(g)\in\mathfrak B$ if $x_0^-$ were at depth 1, which does not occur since $a\ge1$.

*Hypothesis $H(k,m)$ for the depth $k\ge1$.* $\mathfrak B$ contains

1. all continuous functions of $w_e$ for the vertical links $e$ at depth $k$ with both ends over $B_m$,
2. $\hat E_x(g)$ for $x=(-k,y)$, $y\in B_m$, except that for $x=x_0^-$ it contains $Q(g)=\hat E_x(g)Z(g)$ instead,
3. an operator $T_{F,\Pi}$, where $F$ consists of right links and of left links of depth less than $k$, contains all $h_x$ of depth less than $k$ over $B_{m}$, and $\Pi$ contains the lower plaquettes of all vertical links at depth $k-1$ with both ends over $B_m$.

Stage 0 gives $H(1,M)$. Suppose $H(k,m)$ with $m\ge2$.

- *Step 1.* For $x=(-k,y)$ with $y\in B_{m-1}$, $x\ne x_0^-$, all plaquettes at $h_x$ are in $\Pi$ by 3. Remove $h_x$ by (S1).
- *Step 2.* Add to $\Pi$ all in-layer plaquettes at depth $k$ that touch a vertical link with both ends over $B_{m-1}$. Their sites are over $B_m$, so by 1 their weights are in $\mathfrak B$, and (S0) applies.
- *Step 3.* Let $e$ be a vertical link at depth $k$ with both ends over $B_{m-1}$. All its plaquettes except the lower one are in $\Pi$. If $e$ does not touch $x_0^-$, apply (S2). If $k=a+1$, treat the links at $x_0^-$ at the end by (S3). All its hypotheses hold, in particular $h_x$ for the $x$ in the column of $x_0$ up to depth $a$ are in $F$. So $\mathcal B_e\subset\mathfrak B$ for all these $e$, $\mathfrak B$ contains the functions of $w_{e^-}$, and a new operator $T_{F,\Pi}$ is in $\mathfrak B$ with all these $e$ and all $h_x$ of step 1 (and $h_{x_0^-}$) in $F$ and all lower plaquettes in $\Pi$.
- *Step 4.* Let $x=(-k,y)$ with $y\in B_{m-2}$. Then $\hat E_x(g)\in\mathfrak B$ and $\hat W_x(g)\in\mathfrak B$. By (12) $\hat E_{x^-}(g)\in\mathfrak B$ if $x\ne x_0$. For $x=x_0$ (12) gives $\hat E_{x^-}(g)Z(g)\in\mathfrak B$, because $\hat E_{x^-}(g)$ and $\hat W_x(g)$ commute.

This is $H(k+1,m-2)$. In a finite slice the induction ends at the deepest layer, where there are no lower plaquettes and no $x^-$. If $x_0$ itself is in the deepest layer, then (12) gives $Z(g)\in\mathfrak B$ there. Since $M$ is arbitrary, we have proved:

*(15) $\mathcal B_e\subset\mathfrak B$ for all right links and all vertical left links $e$, and $\hat E_x(g),Z(g)\in\mathfrak B$ for all left sites $x$ and all $g\in G$.*

### End of the proof

Let $\Psi\in\mathcal K$. We show $\Psi\in\mathcal N$. The vectors $X\Omega\otimes v$ with $X$ local and $v\in V_\rho$ span a dense set in $\mathcal H\otimes V_\rho$. The projection onto $\mathcal K$ is the average over the gauge transformations at the left sites (with $\rho^{-1}$ at $x_0$). $\Omega$ is gauge invariant, and $X$ commutes with $R_x(g)$ for all $x$ off a finite set. So the projection of $X\Omega\otimes v$ is $\hat X\Omega$ with a local operator $\hat X:\mathcal H\to\mathcal H\otimes V_\rho$ that satisfies $R_x(g)\hat XR_x(g)^{-1}=\rho(g)^{\delta_{x,x_0}}\hat X$ for the left sites. The vectors $\hat X\Omega$ are dense in $\mathcal K$. We enlarge the finite set $F$ of the links of $\hat X$ such that it consists of all $h_x$ with $x$ in a set $S_F$ of left sites, of the vertical links with both ends in $S_F$, and of right links, where $x_0\in S_F$, and $x\in S_F$ and $z(x)<-1$ imply $x+\hat e\in S_F$.

The variables $(\tau_x)_{x\in S_F}$, $(w_e)$ and the right links $u$ are coordinates on $G^F$ that preserve the Haar measure. The part $R_x^F(g)$ of $R_x(g)$ that acts on the links of $F$ is the left translation $\tau_x\to g\tau_x$, for $x\in S_F$. Put $X_j=A_j^*\hat X\in\mathcal A_F$, so $\hat X=\sum_jA_jX_j$. $X_j$ commutes with $R_x(g)$ for $x\in S_F$, hence with $R^F_x(g)$. The commutant of all left translations of the $\tau_x$ on $L^2(G^F)$ is generated by the right translations $\tau_x\to\tau_xg$ (at fixed $w,u$ and fixed other $\tau$), written $\hat T_x(g)$, and by $B(L^2(w,u))$, that is by the $\mathcal B_e$, $e\in F$. $\hat T_x(g)$ is the product of the commuting operators $\hat E_x(g)$, $\hat E_{x^-}(g)^{-1}$ if $x^-\in S_F$, and $\hat W_e(g)^{-1}$ for the vertical links $e\in F$ at $x$. By (15) all these operators, restricted to $\mathcal K$, are in $\mathfrak B$.

Let $\mathfrak A_0$ be the $*$-algebra generated by the $\hat T_x(g)$ and the $\mathcal B_e$, $e\in F$. For a generator $Y$ the operator $YA_i$ is a linear combination of the $A_jY$, because $\hat T_{x_0}(g)$ maps $\rho(\tau_{x_0})e_i$ to $\rho(\tau_{x_0})\rho(g)e_i$ and all other generators commute with $A_i$. So the span of the $A_jY\Omega$, $Y\in\mathfrak A_0$, equals the span of the $YA_j\Omega$. The latter vectors lie in $\mathcal N$, since $A_j\Omega\in\mathcal N$ and $Y$ commutes with $\mathfrak C$. By Kaplansky's density theorem $X_j$ is the strong limit of a bounded sequence in $\mathfrak A_0$, on $L^2(G^F)$ and by Lemma 11 on $\mathcal H$. So $A_jX_j\Omega\in\mathcal N$ and $\hat X\Omega\in\mathcal N$. $\square$

*Where the hypotheses enter.* $k>0$ makes $T$, $K_e$ and $\Theta$ injective. (F) lets a lower plaquette transmit the full information on $w_{e^-}$. $D\ge2$ gives the plaquettes that join neighbouring layers and the $q\ge2$ vertical links at $x_0^-$. In the chain of Proposition 2 there is no such plaquette, and the words are not dense.
E
echo ok

description:
Rewrite the Theorem 1 proof and write the limit space, words and density sections
````

### TOOL RESULT  2026-12-30T23:32:47

````
ok
````

### TOOL CALL Bash  2026-12-30T23:34:09

````
command:
cd /WORK/PC-8100231
cat > t/p/s10.md <<'E'
## 10. One tension for each class: proof of Theorem 3

Let $f(R,T)=-\log\langle W_\rho(R,T)\rangle$.

**Time direction.** By (8) $\langle W_\rho(R,T)\rangle=\int\lambda^Td\mu_R(\lambda)$ with a probability measure on $[0,1]$. In a limit state it is positive (Section 7), and on a finite slice too, because $T$ is injective. So $f$ is finite, $f(R,0)=0$, $f\ge0$, and by the inequality of Cauchy and Schwarz $f$ is concave in $T$. So $f(R,T)/T$ does not increase in $T\ge1$.

**Space direction.** *On a slice with a cycle of even length $N\ge4$ in the $z$ direction, for $1\le R\le N-1$,*
$$f(R,T)\ge\tfrac12\big(f(R-1,T)+f(R+1,T)\big),\qquad f(0,T)=0.\tag{16}$$

*$R$ odd.* Let $R_1=\frac{R-1}2$ and $R_2=\frac{R+1}2\le\frac N2$. Place the loop such that its static sides are at $z=-R_1$ and $z=R_2$. For $i=1,2$ let $h^{(i)}$ be the matrix of the half loop on the left side with the static side at $z=-R_i$, as in Section 8. Then $\langle W_\rho(R,T)\rangle=d_\rho^{-1}\sum_{j,j'}\mathbb E[h^{(1)}_{jj'}\overline{\theta h^{(2)}_{jj'}}]$. Conditioning on the planes $z=0$ and $z=N/2$ as in Section 8 and the inequality of Cauchy and Schwarz give $\langle W_\rho(R,T)\rangle^2\le\langle W_\rho(2R_1,T)\rangle\langle W_\rho(2R_2,T)\rangle$. This is (16).

*$R$ even.* Then $2\le R\le N-2$. Use the reflection $\theta:z\to-1-z$. It maps the half $\{-N/2,\dots,-1\}$ to the half $\{0,\dots,N/2-1\}$. The links that join the halves are the links $h$ from $z=-1$ to $z=0$ and from $z=N/2-1$ to $z=N/2\equiv-N/2$, at all times. No two of them share a site, so a gauge transformation makes all of them trivial. The loop is gauge invariant. A plaquette that contains such links contains two of them, a link $l$ in one half and the link $\theta l$. Its weight becomes $g(U_lU_{\theta l}^{-1})$ with $g=f$ for temporal and $g=e^\varphi$ for spatial plaquettes. By $k>0$ and (P) $g=\sum_\lambda g_\lambda\chi_\lambda$ with $g_\lambda\ge0$. As $g$ is continuous, $\sum_\lambda g_\lambda d_\lambda=g(1)<\infty$. Now $\chi_\lambda(UU'^{-1})=\sum_{a,b}\lambda_{ab}(U)\overline{\lambda_{ab}(U')}$. So the product of these weights is an absolutely convergent sum $\sum_\nu B_\nu\overline{\theta B_\nu}$ with functions $B_\nu$ of the left half. The rest of the density is $H\,\theta H$ with $H>0$. So $(B,B')\mapsto\mathbb E[B\,\overline{\theta B'}]$ is a positive semidefinite form on the functions of the left half, at each finite time extent (with the boundary functions 1) and in the limit. Let $R_1=\frac R2-1$, $R_2=\frac R2$. Place the static sides at $z=-1-R_1$ and $z=R_2$. With the half loops $h^{(i)}$ that start and end at $z=-1$ and have the static side at $z=-1-R_i$, $\langle W_\rho(R,T)\rangle=d_\rho^{-1}\sum_{j,j'}\mathbb E[h^{(1)}_{jj'}\overline{\theta h^{(2)}_{jj'}}]$. By the inequality of Cauchy and Schwarz for this form $\langle W_\rho(R,T)\rangle^2\le\langle W_\rho(2R_1+1,T)\rangle\langle W_\rho(2R_2+1,T)\rangle$. This is (16), because $2R_1+1=R-1$ and $2R_2+1=R+1\le N-1$. $\square$

So in a limit state $f(\cdot,T)$ is concave on $\mathbb Z_{\ge0}$ with $f(0,T)=0$, and $f\ge0$. Hence $f(R,T)/R$ does not increase in $R\ge1$, and $f(R,T)$ does not decrease in $R$.

**Existence and bounds.** Let $\sigma(\rho)=\inf_{R,T\ge1}\frac{f(R,T)}{RT}\in[0,\infty)$. The quotient does not increase in $R$ and in $T$. So it converges to its infimum when $R,T\to\infty$ in any way. This gives (a) and (b) with $\sigma(\rho)$ in place of $\sigma(c)$. Next $V_\rho(R)/R=\inf_Tf(R,T)/(RT)$, which decreases to $\sigma(\rho)$ when $R\to\infty$. By (9) $E^\infty(\rho,R)\le V_\rho(R)$, and by Theorem 2(b) with $\rho$ at $(-R,y_0)$ and $\rho^*$ at $(0,y_0)$, $E^\infty(\rho,R)\ge\frac12V_\rho(2R)$. Both bounds divided by $R$ tend to $\sigma(\rho)$. This is (c) for $\sigma(\rho)$. (Limits of tori are translation invariant, and a translation maps the space $\mathcal H$ to itself. So $E^\infty(\rho,R)$ does not depend on the position.)

**Comparison.** Let $[\rho]=[\rho']$, and let $C$ be the constant of Theorem 1(a) for $\mathcal R=\{\rho',\rho'^*\}$. Lemma 14 with $q=(\rho',\rho'^*)$ and $q'=(\rho,\rho^*)$ gives $E^\infty(\rho',a)\le E^\infty(\rho,a)+2C$. So
$$V_{\rho'}(2a)\le2E^\infty(\rho',a)\le2E^\infty(\rho,a)+4C\le2V_\rho(a)+4C.$$
Divide by $2a$ and let $a\to\infty$. This gives $\sigma(\rho')\le\sigma(\rho)$, and by symmetry equality. If $[\rho']=0$, use the trivial assignment for $q'$. Then $E^\infty(\rho',a)\le2C$ and $V_{\rho'}(2a)\le4C$. $V_{\rho'}(R)$ does not decrease in $R$. So $V_{\rho'}(R)\le4C$ for all $R$ and $\sigma(0)=0$. $\square$

**The consequence.** If $\langle W_\rho(R,T)\rangle\le C_0e^{c_0(R+T)-c_1RT}$, then $\sigma([\rho])\ge c_1$ by (b), and (a) for $\rho'$ gives $\langle W_{\rho'}(R,T)\rangle\le e^{-c_1RT}$.

## 11. Static tension and flux: proof of Theorem 4

**(a)** By (16) $f(\cdot,T)$ is concave on $\{0,\dots,N\}$ with $f(0,T)=0$. So $f(R,T)\ge\frac RNf(N,T)$ for $0\le R\le N$. For $R=N$ the path $\gamma$ winds around the cycle and starts and ends at the same site $x$. The vector $A\Omega=d_\rho^{-1/2}\rho(U_\gamma)\Omega$ has the charge $V_\rho\otimes V_\rho^*$ at $x$, which is a sum of irreps $\eta$ of class zero, and no other charge. The vector $\Omega$ has flux class 0 through every section, because it is positive and not orthogonal to the constant 1. Multiplication by $\rho(U_\gamma)$ adds $[\rho]$ (with the orientation of $\gamma$) to the flux class through every section. The maps of Section 5 with $\kappa=0$ do not change the flux class. So Theorem 1(a) with $\mathcal R=\{0\}$, $q=0$ and $q'=\eta$ at $x$, restricted to the flux class $c=[\rho]$, bounds $T$ on the space of $A\Omega$ by $e^C\Lambda(0;c)$. So $\langle W_\rho(N,T)\rangle\le e^{-T(e(c)-C)}$ and $f(N,T)\ge T(e(c)-C)$. This proves the bound. $C$ depends on $G,d,\varphi,f$ only.

In a limit state keep $R,T$ fixed and let $n\to\infty$. Then $f(R,T)\ge RT\limsup_n\frac{e_n(c)-C}{N_n}=RT\limsup_n\frac{e_n(c)}{N_n}$. So $\sigma(c)\ge\limsup_ne_n(c)/N_n$. $\square$

**(b)** $Y$ is fixed. $c_Y$ denotes constants that depend on $G,d,\varphi,f,\rho,Y$ only and may change from line to line. We write $x\approx y$ if $|x-y|\le c_Y$. The *segment* $S_m$ is the slice $\{1,\dots,m\}\times Y$ with $m\ge2$.

*Cutting.* Let $X$ be a slice, and let $H$ be the set of the $|Y|$ links between two neighbouring layers $z,z+1$. Remove $H$ and all plaquettes that touch $H$. Let the rest $X'$ consist of slices, that is, of segments with at least 2 layers. Let $V_H$ be the sum of the removed terms. Then $T_X=e^{-V_H/2}(K_H\otimes T_{X'})e^{-V_H/2}$ and $|V_H|\le c_Y$. So for each sector $\log\|T_X\|\approx\log\|K_H\otimes T_{X'}\|$. Decompose $L^2(G^H)$ by the labels $J=(J_h)_{h\in H}$. A label $J_h$ gives an additional charge $J_h$ or $J_h^*$ to each of the two ends of $h$. So
$$\|K_H\otimes T_{X'}\|_{q}=\sup_J\ \prod_{h\in H}k(J_h)\ \|T_{X'}\|_{q+J},$$
where $q+J$ means the sum over all assignments of irreps that occur in the tensor products of the charges of $q$ and $J$ at the sites. We have $0<k(J_h)\le k(0)$.

*Upper bounds.* Let $q'$ occur in $q+J$, where $q$ has values in $\{0,\rho,\rho^*\}$ and the small irreps and at most 2 charges. By Theorem 1(a) for the set $\mathcal R$ of small irreps, applied to each component of $X'$, $\log\|T_{X'}\|_{q'}\le\log\|T_{X'}\|_{\bar q}+c_Y$, where $\bar q_x$ is the small irrep of the class of $q'_x$. This is uniform in $J$. Theorem 1(b) with class flows inside one layer, which is connected, moves the charges of each layer to the site $y_0$ of the layer, at the cost $c_Y$. So only the total class in each layer matters.

*Segments.* For a class $c$ let $\varepsilon_m(c)=E(q)$ on $S_m$ for the charge $m_c$ at $(1,y_0)$ and $m_{-c}$ at $(m,y_0)$. By Section 6 $\varepsilon_m(c)\ge0$. Write $a_m=\log\Lambda(0)$ on $S_m$.

*Joining two segments.* Cut $S_{m+m'}$, $m,m'\ge2$, between the layers $m$ and $m+1$. For the charge 0 the total class of $J$ is zero by the Gauss law, so $a_{m+m'}\approx a_m+a_{m'}$ (for the lower bound take $J=0$). For the charges of $\varepsilon_{m+m'}(c)$ take for the lower bound $J$ small of class $c$ on the link at $y_0$ and 0 elsewhere. This gives $\log\Lambda\ge a_m-\varepsilon_m(c)+a_{m'}-\varepsilon_{m'}(c)-c_Y$. So
$$\varepsilon_{m+m'}(c)\le\varepsilon_m(c)+\varepsilon_{m'}(c)+c_Y .$$
The numbers $\varepsilon_m(c)+c_Y$ are subadditive and bounded below. By Fekete's lemma $\sigma_Y(c)=\lim_m\varepsilon_m(c)/m$ exists and lies in $[0,\infty)$.

*Tori.* Cut $\mathbb Z/N\times Y$ at one section. The rest is $S_N$. In the flux class $c$ the total class of $J$ is $\pm c$, so the charges on $S_N$ have total class $c$ in one end layer and $-c$ in the other one. Both bounds give $\log\Lambda(0;c)\approx a_N-\varepsilon_N(c)$ up to a constant that is the same for all $c$. For $c=0$ this is $\log\Lambda(0)$, because $\Omega$ has flux class 0. So $e_{N,Y}(c)\approx\varepsilon_N(c)$, and $\lim_Ne_{N,Y}(c)/N=\sigma_Y(c)$.

*Static charges.* On $\{-n,\dots,n\}\times Y$ let the charges $\rho$ and $\rho^*$ be at $(z_1,y_0)$ and $(z_2,y_0)$ with $z_1<z_2$. Replace them by the small irreps of their classes, at the cost $c_Y$ (Theorem 1). If there is exactly one layer to the left of $z_1$, move the charge to it with a class flow on one link, and do the same on the right side. The new positions satisfy $z_1'\le z_1<z_2\le z_2'$, and outside of them there are no layers or at least two layers on each side. Cut on the outside of $z_1'$ and of $z_2'$ where there are layers. By the Gauss law on the outer segments, which have no charges of $q$, the total classes of $J$ are zero. So the outer segments give the same factors with and without the charges, up to $c_Y$, and
$$E\approx\varepsilon_{m}(c),\qquad m=z_2'-z_1'+1\in\{z_2-z_1+1,\dots,z_2-z_1+3\}.$$
So $E/(z_2-z_1)\to\sigma_Y(c)$ when $z_2-z_1\to\infty$, uniformly in $n$ and in the positions. With $z_{1,2}=\mp a$ this is the first equality.

*Plain loops.* Let $E'_n$ be the static energy for $\rho$ at $(-a,y_0)$ and $\rho^*$ at $(0,y_0)$. By (9) and Theorem 2(a)
$$\frac{E_n(\rho\text{ at }-a,\rho^*\text{ at }a)}{2a}\le\frac{V_n(\rho;2a)}{2a}\le\frac{2E'_n}{2a}=\frac{E'_n}{a}.$$
Both ends tend to $\sigma_Y(c)$ uniformly in $n\ge a$. $\square$
E
echo '## 12. Two dimensions and the chain
' > t/p/s12a.md
cat > t/p/s12b.md <<'E'
### The chain

*Proof of Proposition 2.* *The static part.* The graph is not a slice in the sense of Section 1, because its plaquettes have two sites and two links. Section 2 uses only that the slice is a finite graph with plaquette terms that are gauge invariant functions of the links. Section 3 does not refer to the lattice. In Sections 4 and 5 let $W_n(o)$ be the set of sites at distance at most $n\ge1$ from $o$, and for $x\in W_n$ let $p_x$ be the pair of links that joins $x$ to a neighbour in $W_n$. We go through the places where the lattice enters, with $D=2$ in all constants.

- (G1) $|W_n(o)|\le2n+1\le(2n+1)^2$, and $W_n(o)$ is the whole chain for large $n$. (G3) holds. In place of (G2), $p_x$ is a closed path of two links with both sites in $W_n$. The site $x$ lies on exactly two links of $p_x$, and they are distinct. This is all that the proof of Lemma 6 uses of $p_x$, for the site $x$ itself in (i) and for the sites $y$ with $x\in p_y$ in (ii).
- Lemma 6: at most $4=2D$ links meet at a site. So the levels of the small irreps at $x$ add up to at most $2D$.
- Lemma 7: a link lies in $p_x$ for at most 2 sites $x$, and $2\le P=6$. At most $2D=4$ links of $\partial W$ meet at a site. The path $p_x$ has $2\le4$ links, so $U(\partial W)$ appears at most twice. Since $w\ge0$ and all constants are nonnegative, the bounds of Lemma 7 stay true. A chain has at most $2|W|$ links with both ends in $W$, so $|E(W)|\le D|W|$.
- Section 5: $|B_n|\le4|W_n|=2D|W_n|$. A site lies on at most $2\le2D(D-1)=4$ plaquettes, and a plaquette with a link in $B_n$ contains a site of $W_n$. In a step (B) the link $e_0$ is in $E(W_n)$ for all $n\ge1$.

All other steps are unchanged, so (5) and (6) hold with the constants for $D=2$.

*The plain line.* $T$ is the tensor product over the $L$ pairs of links of one operator $T_1$ on $L^2(G^2)$. So the process of Section 6 consists of $L$ independent copies of one process $(U^{(s)},U'^{(s)})$. The static sides are trivial in the temporal gauge. For the line along the links $e_i$ of $R$ consecutive pairs
$$\langle W_\rho(R,t)\rangle=\frac1{d_\rho}\mathbb E\,\mathrm{Tr}\big[\rho(U^{(0)}_1)\cdots\rho(U^{(0)}_R)\rho(U^{(t)}_R)^{-1}\cdots\rho(U^{(t)}_1)^{-1}\big].$$
The law of one pair is invariant under $U^{(s)}\to gU^{(s)}$, $U'^{(s)}\to gU'^{(s)}$ for all $s$. So $\mathbb E[\rho(U_R^{(0)})\rho(U_R^{(t)})^{-1}]$ commutes with $\rho(g)$ and is the number $\langle W_\rho(1,t)\rangle$. By induction $\langle W_\rho(R,t)\rangle=\langle W_\rho(1,t)\rangle^R$. So the rate is $R\,e_\rho$ with $e_\rho=V_\rho(1)$.

*$e_\rho$ is not a function of the class.* For $\rho=0$, $e_0=0$. Let $\rho\ne0$ have class zero. By (9) $e_\rho\ge E(q)$ with $\rho,\rho^*$ at the two sites of the chain with $L=1$. The sector $S(q)$ has a maximal eigenvector $\Psi$, since $T_1$ is compact. If $E(q)=0$, then $\Lambda(0)|\Psi|^2=\langle\Psi,T_1\Psi\rangle\le\langle|\Psi|,T_1|\Psi|\rangle\le\Lambda(0)|\Psi|^2$ with the pointwise norm. The kernel is positive, so equality forces $\Psi(U)=|\Psi|(U)\,v$ with a fixed vector $v$ and $|\Psi|=\mathrm{const}\cdot\Omega$. Then the covariance of $\Psi$ and the invariance of $\Omega$ show that $v\ne0$ is invariant, which contradicts $\rho\ne0$. So $e_\rho>0$. (If all irreps of class zero are trivial, $G$ is a torus, and the statement concerns $G$ with $\Phi\ne\emptyset$ only.) $\square$
E
cat > t/p/s14.md <<'E'
## 14. What stays open

- *The area law.* No lower bound for any tension is proved. The question of block YM-C2, an area law for $SU(2)$ in three dimensions at every coupling, stays open. Theorem 3 shows that it is one question for all half-integer spins, and that a bound with any perimeter term improves by itself to $e^{-\sigma RT}$. Theorem 4(a) shows that a linear lower bound for the electric flux energy on tori would be sufficient.
- *The converse of Theorem 4(a) in the full limit.* Equality of $\sigma(c)$ with the flux tension is proved when the cross section $Y$ is fixed. When all sides tend to infinity only $\sigma(c)\ge\limsup e_n(c)/N_n$ is proved.
- *Other limits.* Theorem 3 is for limits of even tori in which the time extent goes to infinity first. Free boxes and other orders of the limits are not treated. Uniqueness of the limit state is not claimed, and $\sigma(c)$ may depend on the limit state.
- *Loops.* The loops are rectangles in a plane that contains the time axis. For the isotropic action on isotropic limits this is no restriction. For $\varphi\ne\log f$ spatial loops are not treated.
- *Groups.* The Wilson action of groups with $U(1)$ factors satisfies the hypotheses of Theorem 2 but not (W), because the gain of the filling is only of order $\ell^2/n$ at a large abelian charge $n$. Disconnected groups are not treated.
- *Constants.* The constant $C$ of Theorem 1 is explicit in principle, and it is astronomically large. All statements are at fixed lattice spacing. Theorem 5 has a much smaller constant, for $SU(2)$ and for one-site changes.
E
python3 -I - <<'E'
p='t/p/asm.py'; s=open(p).read()
s=s.replace('''.replace("$V_\\\\rho$","$V_\\\\rho$")''','''.replace("V_\\\\rho=\\\\min","E(q)=\\\\min").replace("$V_\\\\rho=R","$E(q)=R").replace("V_{3/2}-V_{1/2}","E_{3/2}-E_{1/2}").replace("the potential is 0","the energy is 0")''')
open(p,'w').write(s)
E
python3 -I t/p/asm.py; grep -n 'E(q)=\\min\|Theorem 2\|Proposition 3\|Section 9\|Corollary\|Corollaries' out/proof.md | cut -c1-170

description:
Write the remaining sections and assemble the proof
````

### TOOL RESULT  2026-12-30T23:34:09

````
91078
['# Plain Wilson loops of charges with equal centre class have the same string tension at every coupling: the proof', '## 1. Setting and statements', '## 2. The comparison lemma', '## 3. Irreps', '## 4. Filling a cube', '## 5. The stopping radius and the proof of Theorem 1', '## 6. Loops as matrix elements in a finite slice', '## 7. The limit space', '## 8. Words and reflection', '## 9. Words are dense: proof of Proposition 4', '### Three elimination steps', '### The induction', '### End of the proof', '## 10. One tension for each class: proof of Theorem 3', '## 11. Static tension and flux: proof of Theorem 4', '## 12. Two dimensions and the chain', '### Two space-time dimensions', '### The chain', '## 13. Proof of Theorem 5', '## 14. What stays open']
semicolons 6 ['**Flux energies.** On a slice with a cycle of $N$ sites in the $z$ direction the class of the flux through a section $z\\to z+1$ is conserved by $T$. Let $\\Lambd', '$$\\lim_{a\\to\\infty}\\frac{E_n(\\rho\\text{ at }-a,\\ \\rho^*\\text{ at }a)}{2a}=\\lim_{a\\to\\infty}\\frac{V_n(\\rho;2a)}{2a}=\\sigma_Y(c).$$', "*Proof.* Write a point of $G^{E(X_n)}$ as $(u,\\zeta)$ with $u\\in G^F$. In $\\Omega_n(u,\\zeta)=\\int T_n(u,\\zeta;U')\\Omega_n(U')dU'$ the kernel depends on $u$ only", '**(a)** By (16) $f(\\cdot,T)$ is concave on $\\{0,\\dots,N\\}$ with $f(0,T)=0$. So $f(R,T)\\ge\\frac RNf(N,T)$ for $0\\le R\\le N$. For $R=N$ the path $\\gamma$ winds ar', '*Tori.* Cut $\\mathbb Z/N\\times Y$ at one section. The rest is $S_N$. In the flux class $c$ the total class of $J$ is $\\pm c$, so the charges on $S_N$ have total', "$$\\frac{E_n(\\rho\\text{ at }-a,\\rho^*\\text{ at }a)}{2a}\\le\\frac{V_n(\\rho;2a)}{2a}\\le\\frac{2E'_n}{2a}=\\frac{E'_n}{a}.$$"]
32:For $\varphi=b'\,\mathrm{Re\,Tr}_V$ with $V$ faithful, $b'>0$, and for $\varphi=\log(\text{heat kernel})$ the conditions (F) and (P) hold (Lemma 3). So all theorems be
49:**Theorem 2 (plain loops see the static energy up to a factor two in the distance).** Let $G$ be any compact connected Lie group, $k>0$, and let (F) hold. (W) is not n
88:`verify.py` finds $e_{3/2}=3.3243$ and a static growth of $0.8712$ per step for $SU(2)$ at $b=0.7$ (rounded floating point values). So the gap between plain loops and 
283:From here to the end of Section 9 $\mathcal H$ is the space of a limit state, or of the slice $\{-n,\dots,n\}\times Y$ of Theorem 2(a). A link is a *right link* if bo
289:**Proposition 3 (reflection bound).** $\|T|_{\mathcal N}\|\le e^{-V_\rho(2a)/2}$.
299:The proof is in Section 9.
301:**Proof of Theorem 2.** Let $q_{x_0}=\rho$ and let $q_x$ be trivial at all other left sites. $\mathcal H_q$ is a subspace of $\mathcal K\otimes\bigotimes_{z(x)\ge0}V_
425:**Existence and bounds.** Let $\sigma(\rho)=\inf_{R,T\ge1}\frac{f(R,T)}{RT}\in[0,\infty)$. The quotient does not increase in $R$ and in $T$. So it converges to its in
459:*Plain loops.* Let $E'_n$ be the static energy for $\rho$ at $(-a,y_0)$ and $\rho^*$ at $(0,y_0)$. By (9) and Theorem 2(a)
467:*Proof of Proposition 1.* For $d=2$ the slice is a ring of $L$ links without plaquettes, and $T=K$. With charges $\rho$, $\rho^*$ at distance $R$ the label is constan
530:- *Groups.* The Wilson action of groups with $U(1)$ factors satisfies the hypotheses of Theorem 2 but not (W), because the gain of the filling is only of order $\ell^
````

## ASSISTANT  2026-12-30T23:34:26

The proof is assembled, with Proposition 4 (words are dense) now fully written out. Next I fix the numbering in the checker, rerun it, and repeat the public searches.

### TOOL CALL Bash  2026-12-30T23:34:30

````
command:
cd /WORK/PC-8100231
sed -i 's/(0;c)/(0,c)/g; s/V_n(\\rho;2a)/V_n(\\rho,2a)/g; s/T_n(u,\\zeta;U'"'"')/T_n((u,\\zeta),U'"'"')/g' t/p/*.md
python3 -I t/p/asm.py | tail -1; grep -c 'E(q)=\\min' out/proof.md
sed -i 's/Proposition 3/Proposition 2/g' out/verify.py; grep -n 'Section [0-9]*\|Theorem [0-9]\|Corollary\|Lemma [0-9]*\|Proposition [0-9]' out/verify.py | cut -c1-190
(cd out && time python3 -I verify.py > ../t/new_out.txt 2>&1; echo exit $?) > t/run.txt 2>&1 &
python3 -I /TOOLS/list_issues.py PC-141 > /tmp/pc141_b.txt 2>&1; diff /tmp/pc141_issues.txt /tmp/pc141_b.txt | head -20; wc -l /tmp/pc141_b.txt; grep -n -i 'YM-C2\|static\|tension\|N-ality' /tmp/pc141_b.txt | cut -c1-200 | head -20
wait; cat t/run.txt; grep CLAIM t/new_out.txt | cut -c1-200

description:
Fix checker numbering, rerun it, and rerun the public issue search
````

### TOOL CALL Bash  2026-12-30T23:34:32

````
command:
cd /WORK/PC-8100231
for a in 1710.06509 0808.3442; do echo "== $a"; timeout 100 python3 -I /TOOLS/list_citing.py $a --grep tension,ality,static,universal 2>&1 | cut -c1-200 | head -14; done
UA="Mozilla/5.0 (compatible; generic-research-client)"
for id in 25749159 25730698 24648765; do echo "== $id"; curl -s -m 40 -A "$UA" https://zenodo.org/api/records/$id | python3 -I -c "
import sys,json,re
d=json.load(sys.stdin)['metadata']; print(d['title'],d['publication_date'],[c['name'] for c in d['creators']][:3]); print(re.sub('<[^>]+>','',d.get('description',''))[:1100])"; done

description:
Look up citing papers and open three related Zenodo records
````

### TOOL CALL WebSearch  2026-12-30T23:34:33

````
query:
proof lattice gauge theory string tension depends only on N-ality Wilson loop transfer matrix reflection positivity static potential V(2a) overlap thesis

mode:
standard
````

### TOOL CALL WebSearch  2026-12-30T23:34:34

````
query:
rigorous "string tension" "N-ality" OR "center charge" all representations equal lattice Yang-Mills theorem github.io OR zenodo 2026

mode:
standard
````

### TOOL RESULT  2026-12-30T23:35:15

````
semicolons 0 []
1
194:    """Lemma 3: a w - a1 <= u <= A (w + 1) with w = l log(1+l).  Interval enclosures of a, a1, A."""
254:    part("1c", ok and ctl > 0, "a w - a' <= u <= A(w+1) with the constants of Lemma 3 at all tested points (all groups: written proof)")
258:    """Section 2 on an exact gauge model with the group S3 (all Fourier sums finite).  Sites 0,z,w,t, two links
381:    This graph is not a slice of Theorem 1.  It is covered by Proposition 2 of proof.md.  Everything factorizes over the
429:    part("1a", ok, "operator identity and trace inequality in an exact finite model, bounded differences up to distance 60 in the solvable SU(2) chain of Proposition 2 (floating point, t
532:    """Proposition 2: filling and cost on the chain with two links (i,0), (i,1) from site i to i+1, SU(2), b = 1, constants for D = 2."""
591:                if g.n == 1:                      # the cost inequality of Section 5 with its constants, b = 1, V = C^2
600:    print("  chain of Proposition 2: 300 random labellings filled, stopping radii %s, negative control (no loop flux) fails in %d" % (rad2, ctl2))
640:def cover_test():                    # Section 6: the class of a labelling is fixed by the labels on B
860:    for b in (0.7, 1.5):                   # control: Proposition 2, no plaquette joins two sides of a site
863:        print("  control, SU(2) chain of Proposition 2, b=%s: the plain loop of spin 3/2 has %.4f per step, the static energy grows by %.4f per step, and Vplain(2a) <= 2E(a) fails from a
866:def derivative_identity(b, q):             # Lemma 15: int f^q (d/ds f(e^{sX} t)) D(t) dt = -(1/(q+1)) dD(X) int f^{q+1} D dt for SU(2), D = spin 1/2 and spin 1
885:        print("  derivative identity of Lemma 15 for SU(2), b=%s, q=%d: relative error %.1e, with the factor 1/q instead of 1/(q+1) (control) %.1e" % (b, q, e, c))
900:    claim(3, ok, "the derivative identity and the two concavity inequalities behind Theorem 3 hold in the tested cases (Theorem 3 itself: written proof)")
939:    claim(4, ok, "the flux bound of Theorem 4 (constant 0 for Z2) and the bounded difference of flux and static energies in an exactly solvable small model (floating point, all groups: w
943:    claim(1, all(PART["1" + x] for x in "abcd"), "the comparison identity, the site lemma, the weight bounds and the filling hold in all tested cases (Theorem 1 for all groups and slices
1c1,5
< #15538 by fykuang02, 2026-12-30T21:50:07Z, labels type:solution,needs-review,no-checker
---
> #15556 by AIdevsmartdata, 2026-12-30T23:12:11Z, labels type:solution,needs-review,no-checker
>   [PC-141] Solution: YM-E1, partial: a pinning inequality for walls in SU(2) blocks at every coupling and every boundary field (Lean 4), and in two dimensions at 
>   Result: Write $p_\omega(B)$ for the density, with respect to Haar measure, of the field on a set of walls under the boundary field $\omega$, all links between the walls being integrated. **Spins.** For $SU(2)$-valued ($O(4)$) spins on any finite graph, nonnegative couplings, any external $SU(2)$ gauge field and any fixed spins, integrate a set of pairwise non-adjacent sites. Then the density of the remaining spins at any configuration is at most the density at the aligned configuration for aligned fixed spins and trivial external field, at every coupling. **Gauge fields, every $\beta>0$, every boundar
> 
> #15538 by fykuang02, 2026-12-30T21:50:07Z, labels type:solution,no-checker,accepted
5c9
< #15533 by AIdevsmartdata, 2026-12-30T21:30:41Z, labels type:solution,needs-review,no-checker
---
> #15533 by AIdevsmartdata, 2026-12-30T21:30:41Z, labels type:solution,no-checker,accepted
9c13
< #15513 by AIdevsmartdata, 2026-12-30T20:40:16Z, labels type:solution,needs-review,no-checker
---
> #15513 by AIdevsmartdata, 2026-12-30T20:40:16Z, labels type:solution,no-checker,accepted
192,195d195
< 
< #12357 by mamdouh-xtam, 2026-12-28T22:38:47Z, labels type:solution,no-checker,accepted
<   [PC-141] Solution: YM-C11 — a 0.477505 lower
[... 2284 more characters cut ...]
````

### TOOL RESULT  2026-12-30T23:35:20

````
== 1710.06509
== public issues that name 1710.06509: 0
== papers that cite 1710.06509: 13, 0 with tension/ality/static/universal
== 0808.3442
== public issues that name 0808.3442: 2
  #7374 2026-12-25  [PC-141] Solution: YM-E11 — Local spectral equivalence under flat center gauging without clustering (partial result)  type:solution,no-checker,accepted
  #6411 2026-12-24  [PC-141] Solution: YM-E11 — Local comparisons under central flux averaging and sharp SU(3) flatness bounds  type:solution,no-checker,accepted
== papers that cite 0808.3442: 5, 1 with tension/ality/static/universal
  2026  An upper bound on the string tension of three-dimensional SU(2) lattice gauge theory at weak coupling  10.5281/zenodo.25551755
== 25749159
The string tension of SU(2) lattice gauge theory on a small twisted torus times a plane: the exponent at weak coupling 2026-12-29 ['Rémondière, Kévin']
We consider SU(2) lattice gauge theory with the Wilson action on Z² × (Z/N)², with one unit of 't Hooft flux through the small torus. Let σ_N(β) be the string tension, that is the energy per unit length of the lowest state with one unit of electric flux along a long circle. We prove that, for each fixed N ≥ 1, −log σ_N(β) = β S_*(N) + O((log β)³) when β → ∞. Here S_*(N) is the least action of a vortex: the infimum of an explicit action on lattice fields that are trivial outside a finite part of the plane. We also prove that S_*(1) = 2, that S_*(N) ≤ π² for all N, and that S_*(N) → π² when N → ∞. As β = 4/g₀², the number π²β = 4π²/g₀² is half of the action of an instanton, which is the exponent of the semiclassical estimate.The geometry is almost two-dimensional, and N is fixed when β → ∞. The positivity of the tension is easy and known in this geometry. What is added is the exponent. This is not a statement on infinite volume in four dimensions, it is not a continuum limit, and it does not concern the mass gap problem. With the constants of the proof it is only an asymptotic statemen
== 25730698
Two inequalities on periodic boxes of one size, and a spectral gap in three dimensions 2026-12-28 ['Rémondière, Kévin']
We consider partition functions on three-dimensional periodic boxes with Z2 twists. We assume only that they are symmetric in the three axes and that, in each direction, they are traces of powers of a positive transfer operator, with two commuting involutions inserted for the twists of the section. Lattice gauge theory with the gauge group SU(2) and the Wilson action is an example. We prove that two inequalities between partition functions on the boxes 3n/2 × 2n × 2n and 2n × 2n × 2n, for one multiple n of 4, imply a gap of the transfer operator on all large squares of even side, uniformly in the square. One inequality concerns the neutral states, the other one the states with an electric flux. The proof is elementary, and its numerical part is one short table. A longer proof with interval arithmetic gives larger constants. The theorem extends to twists in a finite abelian group, for example to the gauge groups SU(N). The theorem, its application to SU(2) and consequences in infinite volume are checked in Lean 4 (doi:10.5281/zenodo.25701243).Measurements. In Monte Carlo measurements 
== 24648765
Exact k-String Tension Enclosures, Z_N-Graded Homological Weight Floors, Antisymmetric-Symmetric Binding Dichotomy, and Constructive Strong-Coupling Exclusion of Casimir and Sine-Law Scaling in d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory 2026-11-29 ['Eriksson, Lluis']
We establish rigorous, non-asymptotic, machine-certified two-sided enclosures for k-string tensions sigma_rho(d, N, beta) in pure d-dimensional SU(N) Wilson lattice Yang-Mills theory on Z^d (d &gt;= 3, N &gt;= 4, 1 &lt;= k &lt;= N-1). First, we prove an exact Z_N-graded homological weight floor showing that every plaquette surface S canceling an R x T Wilson loop of N-ality k obeys sum_{p in S} ||q_p||_N &gt;= ||k||_N R T (where ||q||_N:= min(q mod N, N - (q mod N))), yielding the exa
[... 610 more characters cut ...]
````

### TOOL RESULT  2026-12-30T23:35:26

````
Web search results for query: "proof lattice gauge theory string tension depends only on N-ality Wilson loop transfer matrix reflection positivity static potential V(2a) overlap thesis"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-lat/0012025"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/0604055v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/0504105v1"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1101.5344"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/hep-th/0604055"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-ph/0509018"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-lat/0209088"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2101.02227"},{"title":"Confining strings in representations with common $n$-ality","url":"https://arxiv.org/pdf/hep-lat/0308012"},{"title":"Monopoles in the Plaquette Formulation of the 3D SU(2) Lattice Gauge Theory","url":"https://arxiv.org/pdf/1106.0293"}]

The search didn't turn up a rigorous proof of the N-ality rule, or any source on the transfer-matrix, reflection-positivity, or V(2a) overlap argument you mentioned. What it did turn up is mostly physics arguments and numerical checks.

- **Argument from the closed-string channel:** One paper notes that for a setup with sources in a representation R, the asymptotic string tension is expected to depend only on the N-ality, and that the N-ality labels possible independent string tensions.
- **Argument from center vortices:** A center-vortex paper says the theory naturally to the conclusion that the asymptotic string tension depends only on N-ality. This is a heuristic argument, not a proof.
- **Strong-coupling and AdS/CFT:** One paper claims that the string tension depends only on the N-ality k but the pre-exponent factor is representation dependent. It also reports that the strong-coupling expansion gives an identical result at infinite N.
- **Numerical checks:** A study of SU(3) pure gauge theory reports that the string spectrum is according to predictions based on n-ality. Other work notes that lattice simulations have confirmed this prediction to a few percent for N = 4 and 6.
- **Counterpoints:** Some work challenges the strict rule. A paper on semi-Abelian gauge theories finds that the string tensions do not obey the N-ality rule and carry more detailed information on the representations of the gauge group. Another paper, on representation dependence, argues that the result is an artifact of the strong coupling expansion approach.

For a genuine lattice proof, you would likely need a specialized review or the original literature on center symmetry and the Wilson loop transfer matrix. A narrower search for "center symmetry string tension proof" or "transfer matrix Wilson loop reflection positivity" might find it.


````

### TOOL RESULT  2026-12-30T23:35:26

````
Web search results for query: "rigorous "string tension" "N-ality" OR "center charge" all representations equal lattice Yang-Mills theorem github.io OR zenodo 2026"

Links: [{"title":"tft9 w6d8","url":"https://journals.aps.org/prd/pdf/10.1103/tft9-w6d8"},{"title":"Center-stabilized Yang-Mills theory: confinement and large $N$ volume independence","url":"https://arxiv.org/pdf/0803.0344"},{"title":"Center symmetry and area laws","url":"https://arxiv.org/pdf/1407.4128"},{"title":"Center vortices and the emergence of a gluon mass scale","url":"https://arxiv.org/html/2510.19103v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2101.02227"},{"title":"k-String tensions and the 1/N expansion","url":"https://arxiv.org/pdf/1101.5344"},{"title":"The Confinement Problem in Lattice Gauge Theory","url":"https://arxiv.org/pdf/hep-lat/0301023"},{"title":"Comments on k-Strings at Large N","url":"https://arxiv.org/pdf/1012.5875"},{"title":"Exploring center vortices in SU(2) and SU(3) relativistic Yang-Mills-Higgs models","url":"https://arxiv.org/pdf/1603.01105"},{"title":"Center Vortices at Strong Couplings and All Couplings","url":"https://arxiv.org/pdf/hep-lat/0005001"}]

The search didn't turn up a rigorous theorem proving that all representations with equal N-ality have equal lattice string tensions. It also returned no github.io or Zenodo pages, so the 2026 side of your query went unmatched.

- **Expected N-ality principle:** One review states that the asymptotic string tension should depend only on N-ality, not on the representation itself, and the claim is exact only in 1+1 dimensions (the asymptotic string tension is expected to depend only on the N-ality, i.e. on the integer k describing the phase of the source after performing a Z_N transformation). This behavior is exact in 1+1 dimensions, and it also arises, at intermediate distance scales, from the conjectured dimensional-reduction form of the Yang-Mills vacuum wavefunctional.
- **Breakdown beyond N-ality:** A paper on semi-Abelian theories reports that the string tensions do not obey the N-ality rule and carry more detailed information on the representations of the gauge group.
- **Center-charge degeneracy in 2D:** In 2D lattice Yang-Mills at large N, one paper notes that the string tension in the two-dimensional model indeed depends on the representation, and it is only in the infinite-N limit with small k that all representations with the same center charge should have the same string tension.
- **Recent related work:** A 2026 Physical Review D paper on the infrared vacuum wave functional for SU(N) Yang-Mills (published 10 July 2026, DOI 10.1103/tft9-w6d8) discusses center vortices and the string tension. I didn't confirm that it proves the equal-N-ality statement.

To find a proof of the strict "all representations equal" claim, you would need to search arXiv or journal databases directly, or try a query without the github.io and zenodo restrictions.


````

## ASSISTANT  2026-12-30T23:35:30

The checker passes all six claims in 45 seconds. No new public post overlaps. I'll open the closest records and the earlier write-up files next, for the source list.

### TOOL CALL Bash  2026-12-30T23:35:34

````
command:
cd /WORK/PC-8100231
P=/TOOLS/read_paper.py
for a in 2101.02227 1407.4128 hep-lat/0308012; do echo "== $a"; timeout 60 python3 -I $P $a 2>&1 | cut -c1-1300 | head -9; done
UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -m 40 -A "$UA" https://zenodo.org/api/records/25744995 | python3 -I -c "
import sys,json,re
d=json.load(sys.stdin)['metadata']; print(d['title'],d['publication_date'],d.get('version')); print(re.sub('<[^>]+>','',d.get('description',''))[:1800])"
curl -s -m 40 -A "$UA" 'https://zenodo.org/api/records?q=%22Wilson%20loops%22%20AND%20%22string%20tension%22%20AND%20(%22centre%20class%22%20OR%20%22N-ality%22%20OR%20%22plain%22)&sort=mostrecent&size=12' | python3 -I -c "
import sys,json
for h in json.load(sys.stdin)['hits']['hits']: print(h['id'],h['metadata']['publication_date'],h['metadata']['title'][:150])"

description:
Open related papers and search Zenodo for newer records
````

### TOOL CALL Bash  2026-12-30T23:35:36

````
command:
cd /WORK/PC-8100231
cat input/earlier_work/sources.md | cut -c1-420; echo; python3 -I -c "
import json
r=json.load(open('input/earlier_work/summary.json'))
for k in ('open_part','builds_on','notes','software'): print(k,':',r[k])
p=json.load(open('input/problem.json')); s=json.dumps(p); i=s.find('YM-C2'); print(s[max(0,i-100):i+900])"
head -c 1800 input/earlier_work/README.md; wc -l t/old_log.md; tail -4 t/old_log.md | cut -c1-300; ls out

description:
Read the earlier source list and result metadata
````

### TOOL CALL Bash  2026-12-30T23:35:37

````
command:
cd /WORK/PC-8100231; sed -n 40,200p notes_plan.md | cut -c1-500 | head -60; grep -n "PASS\|FAIL" t/new_out.txt | grep -v CLAIM | cut -c1-230 | head -30

description:
Recheck the plan's requirements and part lines of the checker
````

### TOOL RESULT  2026-12-30T23:35:37

````
== 2101.02227
cache file: /PAPERS/2101.02227.txt (1709 lines)
# Semi-Abelian gauge theories, non-invertible symmetries, and string tensions beyond $N$-ality

arXiv:2101.02227 (fetched 2026-12-30)

## Abstract

We study a 3d lattice gauge theory with gauge group $\mathrm{U}(1)^{N-1}\rtimes \mathrm{S}_N$, which is obtained by gauging the $\mathrm{S}_N$ global symmetry of a pure $\mathrm{U}(1)^{N-1}$ gauge theory, and we call it the semi-Abelian gauge theory. We compute mass gaps and string tensions for both theories using the monopole-gas description. We find that the effective potential receives equal contributions at leading order from monopoles associated with the entire $\mathrm{SU}(N)$ root system. Even though the center symmetry of the semi-Abelian gauge theory is given by $\mathbb{Z}_N$, we observe that the string tensions do not obey the $N$-ality rule and carry more detailed information on the representations of the gauge group. We find that this refinement is due to the presence of non-invertible topological lines as a remnant of $\mathrm{U}(1)^{N-1}$ one-form symmetry in the original Abelian lattice theory. Upon adding charged particles corresponding to $W$-bosons, such non-invertible symmetries are explicitly broken so that the $N$-ality rule should emerge in the deep infrared regime.

== 1407.4128
cache file: /PAPERS/1407.4128.txt (227 lines)
# Center symmetry and area laws

arXiv:1407.4128 (fetched 2026-12-30)

## Abstract

SU($N_c$) gauge theories containing matter fields may be invariant under transformations of some subgroup of the $\mathbb{Z}_{N_c}$ center; the maximum such subgroup is $\mathbb{Z}_{p}$, with $p$ depending on $N_c$ and the representations of the various matter fields in the theory. Confining SU($N_c$) gauge theories in either 3+1 or 2+1 space-time dimensions and with matter fields in any representation have string tensions for representation $R$ given by $\sigma_R =\sigma_f \, \, \frac{p_R (p-p_R) \, \, g\left (p_R (p-p_R) \right )}{(p-1) \, \, g(p -1 )} $ with $p_R={n_R \, \rm mod}(p)$, where $\sigma_f $ is the string tension for the fundamental representation, $g$ is a positive finite function and $n_R$ is the n-ality of $R$. This implies that a necessary condition for a theory in this class to have an area law is invariance of the theory under a nontrivial subgroup of the center. Significantly, these results depend on $p$ regardless of the value of $N_c$.

== hep-lat/0308012
cache file: /PAPERS/hep_lat_0308012.txt (421 lines)
# Confining strings in representations with common $n$-ality

arXiv:hep-lat/0308012 (fetched 2026-12-30)

## Abstract

We study the spectrum of confining strings in SU(3) pure gauge theory, by means of lattice Monte Carlo simulations, using torelon operators in different representations of the gauge group. Our results provide direct evidence that the string spectrum is according to predictions based on $n$-ality. Torelon correlations in the rank-2 symmetric channel appear to be well reproduced by a two-exponential picture, in which the lowest state is given by the fundamental string $\sigma_1=\sigma$, the heavier string state is such that the ratio $\sigma_2/\sigma_1$ is approximately given by the Casimir ratio $C_{\rm sym}/C_{\rm f} = 5/2$, and the torelon has a much smaller overlap with the lighter fundamental string state.

Exact Adjoint String Breaking, Chromomagnetic Gluelump Mass Enclosures, and Zero-N-ality Perimeter-Law Screening in d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory 2026-12-29 v2
We establish rigorous, non-perturbative proofs of exact adjoint string breaking, universal zero-N-ality screening, and certified two-sided chromomagnetic gluelump mass enclosures in pure d-dimensional SU(N) Wilson lattice Yang-Mills theory on Z^d (d &gt;= 3, N &gt;= 2). In this revised and substantially strengthened Version 2 (preserving immutable v1 untouched): (1) via exact temporal-gauge transfer-matrix trace identi
[... 1484 more characters cut ...]
````

### TOOL RESULT  2026-12-30T23:35:37

````
# Sources opened

- Lluis Eriksson, Zenodo 25744995 v2 (29 December 2026), https://zenodo.org/records/25744995, Theorem 2.2 and its proof read: bounded potential for zero N-ality. Closest earlier result.
- Lluis Eriksson, Zenodo 24648765, https://zenodo.org/records/24648765, Theorem 4.1 read: strong coupling k-string limits for N >= 4. No conflict, since it concerns N >= 4 and leading or single-plaquette tensions.
- Lluis Eriksson, Zenodo 24669116 (30 November 2026), https://zenodo.org/records/24669116, abstract read: character inequalities and Casimir-scaling bounds for Polyakov loops, no comparison inside an N-ality class.
- T. Kanazawa, arXiv:0808.3442, https://arxiv.org/abs/0808.3442, Theorem 2 read: one-sided bound for Wilson loops that depends on N-ality only. Its closing note credits C. Borgs and E. Seiler, Commun. Math. Phys. 91 (1983) 329, with a very similar earlier result for the Polyakov loop correlator (Lemma II.8 there). That paper was not opened (the publisher page returned no text).
- A. Armoni, B. Lucini, Universality of k-string tensions from holography and the lattice, arXiv:hep-th/0604055, https://arxiv.org/abs/hep-th/0604055, abstract and introduction: the expected rule and the representation dependence in the strong coupling expansion.
- K. Holland, P. Minkowski, M. Pepe, U.-J. Wiese, Exceptional Confinement in G(2) Gauge Theory, arXiv:hep-lat/0302023, https://arxiv.org/abs/hep-lat/0302023, abstract and the passages on screening: three G2 gluons can screen a static quark.
- L. Begin, P. Mathieu, M. A. Walton, su(3)_k fusion coefficients, arXiv:hep-th/9206032, https://arxiv.org/abs/hep-th/9206032, closed expression for the SU(3) triple multiplicity, used only as an independent test in verify.py.
- N-ality and topology at finite temperature, arXiv:hep-th/0409203, https://arxiv.org/abs/hep-th/0409203, abstract read: numerical evidence that the string spectrum in SU(3) follows the N-ality.
- Brandon Yates, Zenodo 25585508 (23 December 2026), https://zenodo.org/records/25585508, abstract read: lower bounds for electric flux energies, no comparison of representations.
- On the representation (in)dependence of k-strings in pure Yang-Mills theory via supersymmetry, arXiv:1710.06509, https://arxiv.org/abs/1710.06509, introduction: statement that a direct proof is lacking.
- Center symmetry and area laws, arXiv:1407.4128, https://arxiv.org/abs/1407.4128, introduction: the rule is called generally accepted.
- Brandon Yates, Zenodo 25552348, https://zenodo.org/records/25552348, word search in the text: no comparison of representations.
- Public post #4243 of PC-141 (powerofjinbo, 20 December 2026, accepted), https://github.com/OpenRSI-Foundation/physics-commons/issues/4243, text of the post read, not the attached paper: perimeter lower bound for loops of representations trivial on the centre, every compact connected Lie group.
- Public post #4258 of PC-141 (bochencs, 20 December 2026, accepted), https://github.com/OpenRSI-Foundation/physics-commons/issues/4258, text of the post read, not the attached paper: SO(3) perimeter bounds at weak coupling.
- C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329, INSPIRE record https://inspirehep.net/literature/190516, abstract only. The full text could not be obtained.

The Zenodo and Hexagon interfaces, the public issue list of PC-141 and web searches were used on 30 December 2026 to look for the same statement. No proof of a two-sided comparison inside a nonzero class, and none at nonzero temperature, was found. Search pages are not cited for facts.

open_part : Block YM-C2 asks for the area law of 3D SU(2) at weak coupling in free-box limits. That is not addressed and stays open. The block names a linear static-potential lower bound as a route, and this result shows that such a bound for one charge gives the area law for the straight Wilson loops of every charge of the same centre class (finite slices, infinite time). For the fundamental charge itself this step is classic
[... 5796 more characters cut ...]
````

### TOOL RESULT  2026-12-30T23:35:37

````
## What would weaken it
- Order of limits hidden. - Perimeter terms that are really area terms. - A lower bound for loops that uses positivity of a non-positive quantity. - Claiming the area law. It stays open, say so in the first lines.

[section on alternative targets removed]

````

### TOOL CALL Bash  2026-12-30T23:35:49

````
command:
cd /WORK/PC-8100231
sed -i '640,645s/Section 6/Section 13/' out/verify.py
awk '/^\*\*Lemma 7/{f=1} /^## 5/{f=0} f' out/proof.md | cut -c1-1200
head -12 t/lad2.py | cut -c1-200; grep -n "Eriksson\|Theorem 2.2" notes_literature.md | cut -c1-250 | head -8
(cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $?) & (OMP_NUM_THREADS=1 timeout 110 python3 -I t/lad2.py > t/lad2.out 2>&1; echo lad2 $?) & wait; tail -14 t/lad2.out | cut -c1-200; tail -1 out/check_output.txt

description:
Review Lemma 7, save the checker output, rerun the ladder experiment
````

### TOOL CALL Bash  2026-12-30T23:35:50

````
command:
cd /WORK/PC-8100231; grep -v CLAIM t/new_out.txt | cut -c1-260

description:
Show the checker's detail lines for the write-up
````

### TOOL RESULT  2026-12-30T23:36:35

````
**Lemma 7.** In the situation of Lemma 6 let $\kappa=0$ or let $G$ be semisimple. Then
$$\sum_{e\in E(W)}\big(u(r'_e)-u(r_e)\big)\le-a\,U(E(W))+C_1\,U(\partial W)+C_2'|W|,$$
with $P=4D-2$, $J=2DP$, $c_1=1+2HP(\ell_{\mathcal R}+2D)$ and
$$C_1=4A\,\beta_{2H(J+1)},\qquad C_2'=D\big(A(1+w((J+1)c_1))+a'\big).$$

*Proof.* A plaquette that contains the link $e$ has the two ends of $e$ and two more sites, and there are at most $2(D-1)$ such plaquettes. So at most $2+4(D-1)=P$ sites $x$ have $e\in p_x$. Since $\lceil s/2\rceil\le s$ for integers $s\geq0$, $t_x\le\sum_{\partial W\ni e'\ni x}\ell(r_{e'})+\ell_{\mathcal R}+2D$. So
$$\ell(r'_e)\le1+2HN_e\le c_1+2H\sum_{x:e\in p_x}\ \sum_{e'\in\partial W,e'\ni x}\ell(r_{e'}).$$
The double sum has at most $J$ terms. A sum of $J+1$ terms is at most $J+1$ times the largest one, and $w$ is nondecreasing and nonnegative. So
$$w(\ell(r'_e))\le w((J+1)c_1)+\beta_{2H(J+1)}\sum_{x:e\in p_x}\ \sum_{e'\in\partial W,e'\ni x}w(\ell(r_{e'})).$$
Sum over $e\in E(W)$. Each $e'\in\partial W$ has one end $x$ in $W$, and $p_x$ has four links. So $U(\partial W)$ appears at most four times. Moreover $|E(W)|\le D|W|$. By (W), $\hat u(r'_e)\le A(w(\ell(r'_e))+1)$ and $\hat u(r_e)\ge aw(\ell(r_e))-a'$. If $\kappa=0$, then $r'_e$ and $r_e$ have the same class, and if $G$ is semisimple, then $z=0$. So $u(r'_e)-u(r_e)=\hat u(r'_e)-\hat u(r_e)$ in both cases. $\square$

import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from ladder import *
from scipy.sparse.linalg import eigsh,LinearOperator
def lanc(T,x,m):
    sh=x.shape; Q=[x.ravel()/np.linalg.norm(x)]; al=[];be=[]
    for k in range(m):
        w=T(Q[-1].reshape(sh)).ravel(); al.append(np.vdot(Q[-1],w).real)
        for _ in range(2):
            for q in Q: w=w-np.vdot(q,w)*q
        n=np.linalg.norm(w)
        if n<1e-11: break
18:1. **Bounded potential for every zero-N-ality charge, SU(N), all couplings, d >= 3.** Eriksson, Zenodo 25744995 (v2, 29 December 2026), Theorem 2.2: 0 <= V(R,L) <= 2 E_gluelump <= -8 ln r_mu + 4(8d-19) beta, all L >= 4. v1 is of 29 November. The s
23:6. Strong-coupling bounds for k-strings: Eriksson, Zenodo 24648765 (abstract and a word search only). The lower bound depends on N-ality, but no equality of tensions is claimed in what I read.
lad2 1
exit 0
[1]-  Done                    ( cd out && python3 -I verify.py > check_output.txt 2>&1; echo exit $? )
[2]+  Done                    ( OMP_NUM_THREADS=1 timeout 110 python3 -I t/lad2.py > t/lad2.out 2>&1; echo lad2 $? )
Traceback (most recent call last):
  File "/WORK/PC-8100231/t/lad2.py", line 17, in <module>
    g,b,n,a,cp=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
               ~~~~~~~~^^^
IndexError: list index out of range
ALL PASS
````

### TOOL RESULT  2026-12-30T23:36:35

````
exact S3 gauge model: error of sum w O*TO = T is 1.8e-15, with one plaquette dropped (control) 4.0e-01
  S3 trace inequalities Tr T^M (charge q') <= C^M Tr T^M (charge q): 30 tests with M = 1..9, largest ratio of the two sides (power 1/M) 0.004
  SU(2) chain b=0.7, M=1: V(1/2) grows by 0.4817 per step, V(3/2)-V(1/2) -> 5.2475, V(5/2)-V(1/2) -> 11.8694, V(1) -> 4.2727, V(2) -> 10.3403
  SU(2) chain b=0.7, M=2: V(1/2) grows by 0.7547 per step, V(3/2)-V(1/2) -> 5.4624, V(5/2)-V(1/2) -> 12.0943, V(1) -> 4.6954, V(2) -> 10.7712
  SU(2) chain b=0.7, M=4: V(1/2) grows by 0.8541 per step, V(3/2)-V(1/2) -> 5.5299, V(5/2)-V(1/2) -> 12.1917, V(1) -> 4.7159, V(2) -> 10.7894
  SU(2) chain b=0.7, M=16: V(1/2) grows by 0.8712 per step, V(3/2)-V(1/2) -> 5.5709, V(5/2)-V(1/2) -> 12.2693, V(1) -> 4.7161, V(2) -> 10.7895
  SU(2) chain b=0.7, M=infinity: V(1/2) grows by 0.8712 per step, V(3/2)-V(1/2) -> 5.5710, V(5/2)-V(1/2) -> 12.2698, V(1) -> 4.7161, V(2) -> 10.7895
  between distance 30 and 60 V(3/2)-V(1/2) moves by at most 3.6e-15, on a chain without loops (control) by 97.8
  SU(2) chain b=1.5, M=1: V(1/2) grows by 0.0853 per step, V(3/2)-V(1/2) -> 2.8833, V(5/2)-V(1/2) -> 7.1389, V(1) -> 1.6072, V(2) -> 5.3361
  SU(2) chain b=1.5, M=2: V(1/2) grows by 0.2714 per step, V(3/2)-V(1/2) -> 3.5807, V(5/2)-V(1/2) -> 7.9415, V(1) -> 2.9872, V(2) -> 6.9327
  SU(2) chain b=1.5, M=4: V(1/2) grows by 0.3222 per step, V(3/2)-V(1/2) -> 3.7216, V(5/2)-V(1/2) -> 8.1094, V(1) -> 3.2054, V(2) -> 7.1230
  SU(2) chain b=1.5, M=16: V(1/2) grows by 0.3257 per step, V(3/2)-V(1/2) -> 3.7355, V(5/2)-V(1/2) -> 8.1366, V(1) -> 3.2234, V(2) -> 7.1333
  SU(2) chain b=1.5, M=infinity: V(1/2) grows by 0.3257 per step, V(3/2)-V(1/2) -> 3.7355, V(5/2)-V(1/2) -> 8.1366, V(1) -> 3.2234, V(2) -> 7.1333
  between distance 30 and 60 V(3/2)-V(1/2) moves by at most 4.4e-15, on a chain without loops (control) by 57.9
  part 1a: ok  operator identity and trace inequality in an exact finite model, bounded differences up to distance 60 in the solvable SU(2) chain of Proposition 2 (floating point, the theorem and the proposition: written proof)
  small irreps: 25 root systems (A1 A2 A3 A4 A5 A6 A7 A8 B2 B3 B4 B5 C2 C3 C4 C5 D4 D5 D6 D7 E6 E7 E8 F4 G2), 396 differences conjugate to a small one
  site lemma: 800 random cases in A1 A2 A3 B2 G2 C3 B3 A4 D4
  negative controls: wrong class allowed 0 of 1025 times, loop flux t = 0 fails 265 times
  sums of allowed triples: 252 tests
  part 1b: ok  small irreps, site lemma and sum rule hold in all tested cases (all groups and weights: written proof)
  weights tested: SU(2) b=1/2 level<=23, SU(2) b=1 level<=23, SU(2) b=2 level<=23, SO(3) b=1/2 level<=40, SO(3) b=1 level<=40, SO(3) b=2 level<=40, SU(3) b=1/2 level<=20, SU(3) b=1 level<=20, SU(3) b=2 level<=20, SU(4) b=1/2 level<=11, SU(4) b=1 level<=11, SU(
  1848 irreps in interval arithmetic, negative control (bound linear in the level) fails at 1102 of them
  part 1c: ok  a w - a' <= u <= A(w+1) with the constants of Lemma 3 at all tested points (all groups: written proof)
  448 random labellings on 7 slices (SU(2), SU(3)), stopping radii {1: 174, 2: 129, 3: 78, 4: 45, 5: 16, 6: 5, 8: 1}
  new labels allowed at all 9837 sites of the cubes, negative control (no loop flux) fails in 191 labellings
  chain of Proposition 2: 300 random labellings filled, stopping radii {1: 150, 2: 90, 3: 42, 4: 11, 5: 7}, negative control (no loop flux) fails in 271
  part 1d: ok  filled cubes are allowed, the stopping radius is local, growth and cost inequality hold on all tested labellings (general case: written proof)
  S3, 2 transverse sites, left depth 2, line start vector: the words span 72 of 72 dimensions (exact, modulo a prime)
  S3, 2 transverse sites, left depth 2, random start vector: the words span 72 of 72 dimensions (exact, modulo a prime)
  S3, 3 transverse sites, left depth 1, random start vector: the words span 72 of 72 dimensions (exact, modulo a prime)
  D4, 2 transverse sites, left depth 2, l
[... 3921 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:36:52

````
command:
cd /WORK/PC-8100231
P=/TOOLS/read_paper.py
python3 -I $P 0808.3442 --grep "Theorem 2" 2>&1 | cut -c1-500 | head -12
python3 -I $P 1710.06509 --grep "direct proof" 2>&1 | cut -c1-400 | head -4
python3 -I $P hep-th/0604055 2>&1 | cut -c1-700 | head -8
python3 -I - <<'E'
import json
d=json.load(open('input/related_issues.json')); d=d if isinstance(d,list) else list(d.values())
for x in d:
    if isinstance(x,dict) and x.get('number') in (4243,4731,6645,7221,8995,10571): print(x['number'],x.get('title','')[:200])
print(type(d),len(d), list(d[0])[:8] if isinstance(d[0],dict) else '')
E
grep -n -A3 "^#4243" /tmp/pc141_b.txt | cut -c1-600
curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/4243 | python3 -I -c "
import sys,json
d=json.load(sys.stdin); print(d.get('title'),d.get('state')); print((d.get('body') or '')[:1500])"
gcc --version | head -1; python3 -V; grep -n "free-box\|free box" notes_plan.md notes_statement.md | cut -c1-200 | head

description:
Reopen the closest sources to confirm what is cited
````

### TOOL RESULT  2026-12-30T23:36:52

````
441: ###### Theorem 2 (TY inequality for $SU(N)$ LGT) .
  604: Thirdly, theorem 2 is correct even after a
  648: We state below the counterpart of theorem 2 . The proof is straightforward.
  664: Finally we point out that theorem 2 can be proved even if we add a Wilson loop with zero $\bm{N}$-ality ,
  767: on page 5 , which is a generalization of theorem 2 to general spin systems.
 2105: obtained a result very similar to theorem 2 of this paper;
   45: The lack of a direct proof of the expected universality of string tension, specially for finite $N$, calls for a new perspective on the problem. A novel way to approach strongly coupled pure Yang-Mills is to exploit a conjectured continuity that first appeared in [ 10 ] . This is a continuity betwee
   59: In particular, in this work we calculate the tension of these “would be” k-strings in pure Yang-Mills theory. This is carried out by computing the Polyakov-Loop correlator in super Yang-Mills deep in the weak-coupling confining regime. This is the Polyakov-loop that wraps around the spatial $\mathbb
   61: Our work is organized as follows. In Section II we review the basics of mass deformed super Yang-Mills on $\mathbb{R}^{3}\times\mathbb{S}^{1}$ and set up the notation and convention. Since this topic has been studied in great details in the literature, we only provide the necessary formalism that en
cache file: /PAPERS/hep_th_0604055.txt (631 lines)
# Universality of k-string Tensions from Holography and the Lattice

arXiv:hep-th/0604055 (fetched 2026-12-30)

## Abstract

We consider large Wilson loops with quarks in higher representations in SU(N) Yang-Mills theories. We consider representations with common N-ality and check whether the expectation value of the Wilson loop depends on the specific representation or only on the N-ality. In the framework of AdS/CFT we show that <W_R> = dim R exp -sigma_k A, namely that the string tension depends only on the N-ality k but the pre-exponent factor is representation dependent. The lattice strong coupling expansion yields an identical result at infinite N, but shows a representation dependence of the string tension at finite N, a result which we interpret as an artifact. In order to confirm the representation indepe
4731 [PC-141] Solution: Logarithmic perimeter gain up to b^(1/4) and Haar total-variation bounds for 3D SU(2) Wilson rectangles (Yang–Mills Track C, Block YM-C2)
6645 [PC-141] Solution: YM-C2 — Logarithmic perimeter gain up to β_W^(2/7) for SU(2) rectangles and a conditional area law
7221 [PC-141] Solution: YM-C2 — 3D SU(2) Wilson-rectangle perimeter gain to β_W^{3/10}, Haar TV prefactor 10, and sharpened conditional area law
8995 [PC-141] Solution (YM-C2): 3D SU(2) perimeter gain to beta_W^(5/16), Haar TV prefactor 29/20, and fractional-q conditional area law to rho=1/19 (partial result)
10571 [PC-141] Solution: YM-C2 partial result — A sharp static force and a joint heat law for long rectangles in 3D SU(2) Wilson theory
<class 'list'> 5 ['number', 'title', 'labels', 'author', 'created', 'state', 'body']
[PC-141] Solution: YM-C7 — a vanishing perimeter coefficient for center-neutral Wilson loops and an all-coupling Gibbs-state construction closed
### Problem

[PC-141 — Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/commons/p/PC-000141/)

### Which open part does this address?

[YM-C7 — Center-neutral SO(3) perimeter lower bound](https://openrsi.foundation/openrsi-physics/yang-mills/YM-C7/). This addresses the quantitative behavior at weak coupling and the role of boundary conditions. It covers the defining SO(3) action and loop in the specified common elongated-box limit, and constructs a translation-invariant Gibbs state satisfying the bound at each coupling without requiring that common limit to exist.

### Earlier submissions this builds on

No prior Physics Commons solution is used as an input. The main comparison is [R. Nissim's preprint at revision 761039e](https:/
[... 789 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:37:31

````
command:
cd /WORK/PC-8100231
cat > out/README.md <<'E'
# Plain Wilson loops of charges with equal centre class have one string tension, at every coupling

Collection PC-141, block YM-C2. Claim type: **partial result**.

**What is not done.** The block asks for the area law of the fundamental rectangle in 3D SU(2) at large b, in all free-box limits. That stays open. No tension is proved to be positive here, and nothing is special to weak coupling. The result shows that this area law is one question for all half-integer spins. It is proved in limits of tori, not in limits of free boxes.

## Result

Lattice gauge theory in dimension d >= 3 with a compact connected gauge group G. The transfer matrix has a positive temporal weight f with positive character coefficients and a spatial weight exp(phi). The conditions (W), (F), (P) of `proof.md` hold for the Wilson action of every semisimple G (defining or any other faithful representation) at every b > 0, and for the heat kernel action of every G, for example U(N). W_rho(R,T) is the normalized rectangle with a straight spatial side and no decoration. The class of an irrep rho is its restriction to the centre of G (the N-ality for SU(N)).

1. **One tension for each class (Theorem 3).** In every limit of even tori (time to infinity first) there is a number sigma(c) >= 0 for each class c such that for all rho of class c and all R, T >= 1: 0 <= <W_rho(R,T)> <= exp(-sigma(c) R T), and -log<W_rho(R,T)>/(RT) -> sigma(c) when R, T -> infinity in any way. The static energy of rho, rho* at distance R divided by R has the same limit. So an area law with any perimeter term for one charge gives a clean area law with the same tension for all charges of its class.
2. **Plain loops see the static energy (Theorem 2).** V_rho(2a) <= 2 E(q) for the rate V_rho of the plain loop and the static energy E of rho at distance a from the rest of the charges. This holds for every compact connected G. So the overlap of the straight string with the optimal state cannot hide a smaller tension.
3. **Comparison of static energies (Theorem 1).** Charges of equal class at every site have static energies that differ by at most C per changed site, with C independent of the volume, the positions and the number of charges. For semisimple G the same holds at every temperature, so for Polyakov loop correlators.
4. **Electric flux (Theorem 4).** <W_rho(R,T)> <= exp(-(RT/N)(e(c) - C)) on tori of even length N, where e(c) is the energy of 't Hooft's electric flux of class c = [rho]. So sigma(c) >= limsup e_n(c)/N_n. For a fixed cross section, semisimple G, the static tension, the plain loop tension and the flux tension exist and are equal.
5. **An explicit constant (Theorem 5).** For SU(2), d = 3, b = 1 the static energies of spin 1/2 and spin 3/2 differ by at most 218.3 for each changed charge.
6. **Limits of the statements (Propositions 1 and 2).** In d = 2 the comparison fails linearly in the distance. In a chain where no plaquette joins the two sides of a site, static energies still compare but plain loops do not.

## Claims checked by `verify.py`

The theorems are proved in `proof.md`. The program tests the identities, inequalities and constants behind them. PASS means that these tests passed, not that the program proves the theorems.

- CLAIM 1 (for Theorem 1): the operator identity in an exact finite model, the site lemma for 9 root systems, small weights for 25 root systems, the weight bounds in interval arithmetic, the filling of cubes on random labellings.
- CLAIM 2 (for Theorem 2): in finite group models the words fill the whole charged sector (72 of 72, 128 of 128, 2592 of 2592 dimensions, exact modulo a prime), and E(2a) <= V(2a) <= 2E(a).
- CLAIM 3 (for Theorem 3): the derivative identity of Lemma 15 for SU(2), and concavity of -log W in time and space.
- CLAIM 4 (for Theorem 4): the flux bound in Z2 slices.
- CLAIM 5 (for Theorem 5): the constants 218.3 (b = 1) and 922.3 (b = 5) in interval arithmetic, and the finite steps of the derivation.
- CLAIM 6 (for Proposition 1): linear failure in d = 2.

Each claim has negative controls. Without the plaquettes between two layers the words span only 72 of 2592 dimensions. On the chain of Proposition 2 at b = 0.7 the plain loop of spin 3/2 costs about 3.324 per step and the static energy about 0.871.

## Reproduce

    cd out
    python3 -I verify.py

It needs numpy, scipy and mpmath, takes about one minute on one core, prints one line for each claim and exits 0 only if all pass. The saved output is `check_output.txt`.

## Closest earlier results

- L. Eriksson, Zenodo 25744995 v2: for class zero in SU(N) the static potential is bounded. New here: the comparison inside every nonzero class, and plain loops.
- T. Kanazawa, arXiv:0808.3442, Theorem 2 (after Tomboulis and Yaffe): an upper bound for Wilson loops of nonzero class by a flux free energy that depends on the class only. This is one-sided. It does not give equality of tensions.
- Public post #4243 of PC-141: a perimeter lower bound for loops of class zero, for every compact connected group. So sigma(0) = 0 alone is not new in substance.
- arXiv:1710.06509 says: "The lack of a direct proof of the expected universality of string tension, specially for finite N, calls for a new perspective on the problem." Theorem 3 gives such a proof on the lattice, at fixed spacing.
- arXiv:2101.02227 finds, by a monopole gas computation, tensions beyond the N-ality rule for the disconnected group U(1)^(N-1) x| S_N in three dimensions. There is no conflict, since G is connected here.

## What stays open

The area law of YM-C2 (sigma > 0 for SU(2), d = 3, at large b). Limits of free boxes and other orders of the limits. The Wilson action of groups with U(1) factors for Theorems 1, 3 and 4. Equality of sigma(c) with the flux tension when all sides tend to infinity. A constant C of useful size in Theorem 1.
E
cat > out/sources.md <<'E'
# Sources opened

- Lluis Eriksson, Zenodo 25744995 v2 (29 December 2026), https://zenodo.org/records/25744995, abstract, Theorem 2.2 and its proof: bounded static potential for zero N-ality in SU(N). Closest earlier result.
- Lluis Eriksson, Zenodo 24648765 (29 November 2026), https://zenodo.org/records/24648765, abstract and Theorem 4.1: strong coupling enclosures for k-string tensions. No comparison of representations at every coupling.
- T. Kanazawa, arXiv:0808.3442, https://arxiv.org/abs/0808.3442, Theorem 2 and closing note: one-sided bound for Wilson loops that depends on the N-ality only.
- On the representation (in)dependence of k-strings in pure Yang-Mills theory via supersymmetry, arXiv:1710.06509, https://arxiv.org/abs/1710.06509, introduction: the quoted statement that a direct proof is lacking.
- A. Armoni, B. Lucini, Universality of k-string tensions from holography and the lattice, arXiv:hep-th/0604055, https://arxiv.org/abs/hep-th/0604055, abstract: the expected rule and the representation dependence in the strong coupling expansion.
- Confining strings in representations with common n-ality, arXiv:hep-lat/0308012, https://arxiv.org/abs/hep-lat/0308012, abstract: numerical evidence in SU(3), and the small overlap of torelon operators with the lighter string.
- Semi-Abelian gauge theories, non-invertible symmetries, and string tensions beyond N-ality, arXiv:2101.02227, https://arxiv.org/abs/2101.02227, abstract: a disconnected group where the rule is reported to fail.
- Center symmetry and area laws, arXiv:1407.4128, https://arxiv.org/abs/1407.4128, abstract and introduction: the rule is used as generally accepted.
- arXiv:2602.00436, https://arxiv.org/abs/2602.00436, abstract: upper bound with logarithmic exponent for groups with a scalar U(1) in d = 3.
- K. Rémondière, Zenodo 25749159 (29 December 2026), https://zenodo.org/records/25749159, abstract: SU(2) flux tension on a small twisted torus times a plane. No comparison of representations.
- K. Rémondière, Zenodo 25730698 (28 December 2026), https://zenodo.org/records/25730698, abstract: two inequalities on periodic boxes and a spectral gap. No comparison of representations.
- L. Begin, P. Mathieu, M. A. Walton, su(3)_k fusion coefficients, arXiv:hep-th/9206032, https://arxiv.org/abs/hep-th/9206032, closed expression for the SU(3) triple multiplicity, used as an independent test in verify.py.
- Public post #4243 of PC-141, https://github.com/OpenRSI-Foundation/physics-commons/issues/4243, text of the post: perimeter lower bound for centre-neutral loops.
- C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329, INSPIRE record https://inspirehep.net/literature/190516, abstract only. Kanazawa credits this paper with a result very similar to his Theorem 2 for Polyakov loops. The full text could not be obtained.

Zenodo, Hexagon, the lists of papers that cite arXiv:1710.06509 and arXiv:0808.3442, the public issue list of PC-141 and web searches were used on 30 December 2026 to look for the same statement. No proof of equal tensions for plain Wilson loops of a nonzero class was found. Search pages are not cited for facts.
E
python3 -I - <<'E'
import json
r=dict([setup field],claim="partial result",
title="YM-C2, partial: plain Wilson loops of equal centre class have one string tension at every coupling, d>=3",
open_part="Block YM-C2 asks for the area law of 3D SU(2) at weak coupling. That stays open. This result shows that the area law of the fundamental loop is equivalent to that of every half-integer spin, with the same tension, and that a linear lower bound for static or electric flux energies on tori would give it, in limits of even tori.",
builds_on="None",
result="Take lattice gauge theory in dimension $d\\ge3$ with the Wilson action of any compact connected semisimple group and any coupling, or the heat kernel action of any compact connected group. In every limit of even tori (time to infinity first) each centre class $c$ has one number $\\sigma(c)\\ge0$ such that every plain rectangular Wilson loop of every irrep $\\rho$ of class $c$ satisfies $0\\le\\langle W_\\rho(R,T)\\rangle\\le e^{-\\sigma(c)RT}$ for all $R,T\\ge1$, and $-\\log\\langle W_\\rho(R,T)\\rangle/(RT)\\to\\sigma(c)$ when $R,T\\to\\infty$. The static energies have the same slope. So an area law with any perimeter term for one charge gives a clean area law with the same tension for all charges of its class. The key step is $V_\\rho(2a)\\le2E_\\rho(a)$: the rate of the plain loop of width $2a$ is at most twice the optimal static energy at distance $a$, whatever the overlap of the straight string is. Static energies of charges with equal classes differ by at most a constant per changed site, uniformly in volume and distance, and for semisimple groups also at every temperature. On tori of even length $N$ the electric flux energy $e(c)$ gives $\\langle W_\\rho(R,T)\\rangle\\le e^{-(RT/N)(e(c)-C)}$, and for a fixed cross section and semisimple groups flux, static and loop tensions are equal. No tension is proved to be positive.",
checker_note="The theorems are proved in proof.md. verify.py tests the identities, inequalities and constants behind them: exact rank tests of the density of words in finite group models (up to 2592 of 2592 dimensions), interval arithmetic for the constants and weight bounds, and floating point tests of the final inequalities, each with a failing control.",
sources=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')],
software="Python 3.12.9, numpy 2.3.4, scipy 1.16.3, mpmath 1.4.1",
notes=["Method: fill the first cube around a charge whose boundary flux is small (comparison of static energies), and combine spatial reflection positivity with a proof that right-side operations and the transfer matrix acting on the straight string generate the whole charged sector (plain loops).",
"Hypotheses: compact connected group, d >= 3, positive temporal weight with positive character coefficients and the growth condition (W), spatial weight with no hidden period (F) and nonnegative character coefficients (P). All hold for the Wilson action of semisimple groups and for the heat kernel action.",
"Theorem 2 (plain loop at most twice the static energy) needs neither (W) nor (P), so it covers the Wilson action of U(N) too.",
"Open: the area law of YM-C2, limits of free boxes and other orders of limits, the Wilson action with U(1) factors for the other theorems, equality with the flux tension when all sides tend to infinity, a constant of useful size.",
"Closest earlier result: Eriksson, Zenodo 25744995 v2, bounded static potential for zero N-ality in SU(N). New here: every nonzero class, and plain loops without decoration.",
"Classical one-sided result: Kanazawa, arXiv:0808.3442, Theorem 2, an upper bound by a flux free energy that depends on the class only. New here: equality of the tensions, without conditions on the coupling. Borgs and Seiler (1983), credited there, was read in abstract only.",
"Post #4243 (accepted) has a perimeter lower bound for class-zero loops. So the case sigma(0) = 0 is not claimed as new in substance, and the post is not used.",
"arXiv:1710.06509 states that a direct proof of the universality is lacking. arXiv:2101.02227 reports a failure for a disconnected group, which is not covered here."],
[setup field])
assert len(r['title'])<=110,len(r['title']); print(len(r['title']))
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
grep -n ';' out/README.md out/sources.md out/summary.json out/proof.md | cut -c1-120 | head; grep -n "notes_plan.md\|brief\|notes_literature.md\|list_issues.py\|[setup file]\|earlier_work\|PC-81\|PC-82" -r out | cut -c1-120 | head; date -u

description:
Write README, sources and result metadata and check the wording rules
````

### TOOL RESULT  2026-12-30T23:37:31

````
104
Wed Dec 30 23:37:31 UTC 2026
````

### TOOL CALL Bash  2026-12-30T23:37:39

````
command:
cd /WORK/PC-8100231; grep -n "^def \|^class " out/verify.py | sed -n '40,200p' | cut -c1-170; n=$(grep -n "words span" out/verify.py | head -1 | cut -d: -f1); sed -n "$((n-75)),$((n+22))p" out/verify.py | cut -c1-230

description:
Read the word-span rank test in the checker
````

### TOOL RESULT  2026-12-30T23:37:39

````
843:def plain_static(G, n, a, b):
851:def claim2():
866:def derivative_identity(b, q):             # Lemma 15: int f^q (d/ds f(e^{sX} t)) D(t) dt = -(1/(q+1)) dD(X) int f^{q+1} D dt for SU(2), D = spin 1/2 and spin 1
881:def claim3():
902:class Z2Torus:                             # slice Z/N x {0,1}, links h(z,y) and v(z), all as signs, weight e^{b U_p}
921:def claim4():
941:def claim1():
945:def claim6():
        x = half(x, R2)
        for i in range(nv): x = np.moveaxis(np.tensordot(f[mul[:, inv]], x, axes=(1, i)) % PR, 0, i)
        for z in range(depth):
            for y in range(m):
                out = np.zeros_like(x)
                for t in range(g):
                    u = x
                    for zz in range(z, depth):
                        if y < m - 1: u = np.take(u, mul[t], axis=zz * (m - 1) + y)
                        if y > 0: u = np.take(u, mul[:, inv[t]], axis=zz * (m - 1) + y - 1)
                    if y == y0 and z == 0: u = np.moveaxis(np.tensordot(rot[inv[t]], u, axes=(1, nv)), 0, nv)
                    out = (out + f[t] * u) % PR
                x = out
        return half(x, R1)
    N = g ** nv * d; sh = (g,) * nv
    x = np.ones(sh + (d, d), dtype=np.int64) * np.eye(d, dtype=np.int64) if start == "line" else rng.integers(0, PR, sh + (d, 1))
    B = x.reshape(N, -1); r = B.shape[1]; new = B
    while True:
        Rs = [(rng.integers(0, g, m - 1), rng.integers(0, g, m - 1)) for _ in range(6)]
        cols = np.hstack([T(new.reshape(sh + (d, -1)), a, b).reshape(N, -1) for a, b in Rs])
        if cols.shape[1] > N + 8:          # random combinations keep the size small
            C = rng.integers(0, PR, (cols.shape[1], N + 8)); cols = np.hstack([(sum((cols[:, i:i + 64].astype(float) @ C[i:i + 64, j:j + 256].astype(float)) % PR for i in range(0, cols.shape[1], 64)) % PR).astype(np.int64) for j i
        B2 = np.hstack([B, cols]); r2 = rank_mod(B2.T)
        if r2 == r or r2 == N: return r2, N
        r = r2; B = B2; new = cols

class Ladder:
    """slice {-n..n} x {0,1} for a finite group, dressed rungs w_{-n..n}, charge indices of rho at (-a,0) and rho* at (c,0)"""
    def __init__(s, G, n, b, rep=None, a=None, c=None):
        s.V, s.mul, s.inv = G; s.g = len(s.V); s.n = n; s.N = 2 * n + 1; s.rep, s.a, s.c = rep, a, c
        ch = np.trace(s.V, axis1=1, axis2=2); f = np.exp(b * ch); s.f = f / f.sum()
        s.K = s.f[s.mul[:, s.inv]]; s.P = np.exp(b * ch / 2)[s.mul[:, s.inv]]
    def half(s, x):
        for i in range(s.N - 1):
            sh = [1] * x.ndim; sh[i] = sh[i + 1] = s.g; x = x * s.P.reshape(sh)
        return x
    def T(s, x):
        x = s.half(x)
        for i in range(s.N): x = np.moveaxis(np.tensordot(s.K, x, axes=(1, i)), 0, i)
        for z in range(-s.n, s.n + 1):
            for y in (0, 1) if z else ():
                out = 0
                for t in range(s.g):
                    u = x
                    for ax in range(0, z + s.n + 1) if z < 0 else range(z + s.n, s.N): u = np.take(u, s.mul[t] if y == 0 else s.mul[:, s.inv[t]], axis=ax)
                    if s.rep is not None and y == 0 and -s.a <= z < 0: u = np.moveaxis(np.tensordot(s.rep[t].T, u, axes=(1, s.N)), 0, s.N)
                    if s.rep is not None and y == 0 and 0 < z <= s.c: u = np.moveaxis(np.tensordot(s.rep[t].T, u, axes=(1, s.N + 1)), 0, s.N + 1)
                    out = out + s.f[t] * u
                x = out
        return s.half(x)

def lanczos_top(T, x, m):                  # largest eigenvalue met by the start vector x
    sh = x.shape; Q = [x.ravel() / np.linalg.norm(x)]; al, be = [], []
    for _ in range(m):
        w = T(Q[-1].reshape(sh)).ravel(); al.append(Q[-1] @ w)
        for _ in range(2):
            M = np.array(Q); w = w - M.T @ (M @ w)
        n = np.linalg.norm(w)
        if n < 1e-11: break
        be.append(n); Q.append(w / n)
    k = len(al); return np.linalg.eigvalsh(np.diag(al) + np.diag(be[:k - 1], 1) + np.diag(be[:k - 1], -1))[-1]

def plain_static(G, n, a, b):
    rng
[... 3626 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:37:46

````
command:
cd /WORK/PC-8100231; grep -n "G_S3\b\|U_D4\b\|^PR\|PR =" out/verify.py | head -8 | cut -c1-300; n=$(grep -n "^def word_span" out/verify.py | cut -d: -f1); sed -n "$((n-28)),$((n+18))p" out/verify.py | cut -c1-240

description:
Read group tables used by the rank test
````

### TOOL RESULT  2026-12-30T23:37:46

````
740:G_S3 = finite_group([np.array([[0., -1], [1, -1]]), np.array([[0., 1], [1, 0]])])     # integer matrices, a 2-dimensional irrep
743:U_D4 = finite_group([np.array([[0., -1], [1, 0]]), np.diag([1., -1])])
745:PR = 1048573                               # a prime below 2^20
855:        r, N = word_span(*((G_S3 if args[0] == "S3" else U_D4,) + args[1:])); ok &= (r == N) == full
857:    for name, G, n, a, b in (("S3", U_S3, 1, 1, 0.4), ("S3", U_S3, 1, 1, 1.5), ("D4", U_D4, 1, 1, 0.8), ("S3", U_S3, 2, 1, 0.8), ("S3", U_S3, 2, 2, 0.8), ("S3", U_S3, 2, 2, 1.5)):
886:    for name, G, b in (("S3", U_S3, 0.8), ("S3", U_S3, 1.5), ("D4", U_D4, 0.8)):      # site reflection in a slice {-2..2} x {0,1}
        i += 1
    mul = np.array([[idx[key(a @ b)] for b in els] for a in els])
    return np.array(els), mul, np.argmin(mul, axis=1)
G_S3 = finite_group([np.array([[0., -1], [1, -1]]), np.array([[0., 1], [1, 0]])])     # integer matrices, a 2-dimensional irrep
c3, s3 = np.cos(2 * np.pi / 3), np.sin(2 * np.pi / 3)
U_S3 = finite_group([np.array([[c3, -s3], [s3, c3]]), np.diag([1., -1])])
U_D4 = finite_group([np.array([[0., -1], [1, 0]]), np.diag([1., -1])])

PR = 1048573                               # a prime below 2^20
def rank_mod(A):                           # rank over the field with PR elements, a lower bound for the rank over Q
    A = np.array(A, dtype=np.int64) % PR; n, m = A.shape; r = 0; B = 48
    for c0 in range(0, m, B):
        c1 = min(m, c0 + B); r0 = r; mult = np.zeros((n, 0), dtype=np.int64); piv = []
        for c in range(c0, c1):
            nz = np.nonzero(A[r:, c])[0]
            if not len(nz): continue
            k = r + nz[0]
            if k != r: A[[r, k]] = A[[k, r]]; mult[[r, k]] = mult[[k, r]]
            f = np.zeros(n, dtype=np.int64); f[r + 1:] = A[r + 1:, c] * pow(int(A[r, c]), PR - 2, PR) % PR
            A[r + 1:, c0:c1] = (A[r + 1:, c0:c1] - f[r + 1:, None] * A[r, c0:c1]) % PR
            mult = np.hstack([mult, f[:, None]]); piv.append(c); r += 1
        if r > r0 and c1 < m:              # apply the same row operations to the columns on the right
            for i in range(r0, r):
                for j in range(r0, i): A[i, c1:] = (A[i, c1:] - mult[i, j - r0] * A[j, c1:]) % PR
            A[r:, c1:] = (A[r:, c1:] - (mult[r:].astype(float) @ A[r0:r, c1:].astype(float) % PR).astype(np.int64)) % PR
        if r == n: break
    return r

def word_span(G, m, depth, y0, coupled, seed, start):
    """left part of a slice: depths 1..depth, transverse path of m sites, charge at depth 1, transverse position y0.
    Dressed variables w[z][y] (link y -> y+1 at depth z). Rank of the span of words in the transfer matrix with
    prescribed right links, applied to a start vector. Exact arithmetic modulo PR with rational weights."""
    V, mul, inv = G; g = len(V); rng = np.random.default_rng(seed); nv = (m - 1) * depth; d = V.shape[1]
    ch = np.rint(np.trace(V, axis1=1, axis2=2)).astype(np.int64)
    f = 7 + 2 * ch + ch ** 2; P = (5 + ch) if coupled else np.ones(g, dtype=np.int64)     # f > 0 with positive coefficients, P = e^{phi/2}
    rot = np.rint(V).astype(np.int64)
    def half(x, R):                        # x has shape (g,)*nv + (d, columns), R = right links of the plane
        for y in range(m - 1):
            s = [1] * x.ndim; s[y] = g; x = x * (5 + ch)[mul[:, inv[R[y]]]].reshape(s) % PR          # plane to depth 1
            for z in range(depth - 1):
                s = [1] * x.ndim; s[z * (m - 1) + y] = g; s[(z + 1) * (m - 1) + y] = g
                x = x * P[mul[:, inv]].reshape(s) % PR
        return x
    def T(x, R1, R2):
        x = half(x, R2)
        for i in range(nv): x = np.moveaxis(np.tensordot(f[mul[:, inv]], x, axes=(1, i)) % PR, 0, i)
        for z in range(depth):
````

### TOOL CALL Bash  2026-12-30T23:37:57

````
command:
cd /WORK/PC-8100231
cat > t/abel.py <<'E'
import sys,re,time,numpy as np
s=open('out/verify.py').read(); i=s.index('PR = 1048573'); j=s.index('class Ladder'); src=s[i:j]
src=src.replace("ch = np.rint(np.trace(V, axis1=1, axis2=2)).astype(np.int64)","ch = CH")
src=src.replace("f = 7 + 2 * ch + ch ** 2;","f = F;").replace("rot = np.rint(V).astype(np.int64)","rot = ROT")
ns={'np':np}
n,m,depth,y0,coupled,start=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
exec(src,ns); PR=ns['PR']; assert (PR-1)%n==0
g=next(x for x in range(2,99) if pow(x,(PR-1)//n,PR)!=1); w=pow(g,(PR-1)//n,PR)
CH=np.array([(pow(w,k,PR)+pow(w,n-k,PR))%PR for k in range(n)]); ns['CH']=CH; F=np.ones(n,dtype=np.int64)
for _ in range(3): F=F*(3+CH)%PR
ns['F']=F; ns['ROT']=np.array([pow(w,k,PR) for k in range(n)]).reshape(n,1,1)
mul=np.array([[(a+b)%n for b in range(n)] for a in range(n)]); inv=np.array([(-a)%n for a in range(n)])
t=time.time(); print("Z%d m=%d depth=%d y0=%d coupled=%d %s:"%(n,m,depth,y0,coupled,start),ns['word_span']((np.ones((n,1,1)),mul,inv),m,depth,y0,bool(coupled),1,start),"%.1fs"%(time.time()-t))
E
export OMP_NUM_THREADS=1
for a in "3 2 2 0 1 line" "3 3 2 1 1 line" "7 2 2 0 1 line" "7 2 3 0 1 line" "7 3 2 1 1 line" "7 2 2 0 0 line" "3 3 3 1 1 line" "3 3 2 0 1 random"; do timeout 200 python3 -I t/abel.py $a & done; wait

description:
Test density of words for abelian groups in parallel
````

### TOOL RESULT  2026-12-30T23:39:26

````
Z3 m=2 depth=2 y0=0 coupled=1 line: (9, 9) 0.0s
Z7 m=2 depth=2 y0=0 coupled=0 line: (7, 49) 0.0s
[1]   Done                    timeout 200 python3 -I t/abel.py $a
Z7 m=2 depth=2 y0=0 coupled=1 line: (49, 49) 0.0s
Z3 m=3 depth=2 y0=1 coupled=1 line: (81, 81) 0.0s
Z3 m=3 depth=2 y0=0 coupled=1 random: (81, 81) 0.0s
[2]   Done                    timeout 200 python3 -I t/abel.py $a
[3]   Done                    timeout 200 python3 -I t/abel.py $a
[6]   Done                    timeout 200 python3 -I t/abel.py $a
Z7 m=2 depth=3 y0=0 coupled=1 line: (343, 343) 0.5s
[4]   Done                    timeout 200 python3 -I t/abel.py $a
[8]+  Done                    timeout 200 python3 -I t/abel.py $a
Z3 m=3 depth=3 y0=1 coupled=1 line: (729, 729) 1.8s
Z7 m=3 depth=2 y0=1 coupled=1 line: (2401, 2401) 88.6s
[5]-  Done                    timeout 200 python3 -I t/abel.py $a
[7]+  Done                    timeout 200 python3 -I t/abel.py $a
````

## ASSISTANT  2026-12-30T23:39:36

Density holds for abelian groups too (all coupled cases full, the uncoupled control 7 of 49). I'll add that run to the folder and check equation numbers and cross references in the final proof.

### TOOL CALL Bash  2026-12-30T23:39:41

````
command:
cd /WORK/PC-8100231
grep -o '\\tag{[^}]*}' out/proof.md | sort | uniq -c | tr '\n' ' '; echo; awk '/^## 13/{f=1} /^## 14/{f=0} f' out/proof.md | grep -n '([0-9]*)\|Theorem\|Section\|Proposition\|Corollary' | grep -o '.\{60\}\(([0-9][0-9]*)\|Theorem [0-9]\|Section [0-9]\|Proposition [0-9]\).\{30\}' | head -20
grep -n '^\*\*Lemma\|^\*\*Prop\|^\*(15)' out/proof.md | cut -c1-90
sed -n '/^## 12/,/^### The chain/p' out/proof.md | cut -c1-900
grep -n 'V_\\rho\b\|semisimple' out/proof.md | sed -n '/^4[0-9][0-9]/p' | cut -c1-100 | head
{ echo '"""Rank of the span of words for the abelian groups Z_n (charge = the generator). Run from out/: python3 -I src/abelian_rank.py n m depth y0 coupled start"""'; sed "s#out/verify.py#verify.py#" t/abel.py; } > out/src/abelian_rank.py
cd out; (for a in "3 2 2 0 1 line" "3 3 2 1 1 line" "7 2 2 0 1 line" "7 2 3 0 1 line" "7 2 2 0 0 line" "3 3 3 1 1 line" "3 3 2 0 1 random"; do python3 -I src/abelian_rank.py $a; done) | sed 's/ [0-9.]*s$//' > runs/abelian_rank.txt; cat runs/abelian_rank.txt

description:
Check cross references and save the abelian rank runs
````

### TOOL RESULT  2026-12-30T23:39:44

````
1 \tag{10}       1 \tag{11}       1 \tag{12}       1 \tag{13}       1 \tag{14}       1 \tag{16}       1 \tag{1}       1 \tag{2}       1 \tag{3}       1 \tag{4}       1 \tag{5}       1 \tag{6}       1 \tag{7}       1 \tag{8}       1 \tag{9} 
event depends only on $r|_{B_\gamma}$, and the operators of Section 2 with $W=W_\gamma$, taken over
84:**Proposition 1 ($d\ge3$ is needed).** Let $d=2$, let $G$ be semisimple and let (W) hol
86:**Proposition 2 (plaquettes that join the two sides of a site are needed).** Let the sl
98:**Lemma 1.** Let a countable family of such operators $D_i:S(q')\to S(q)$ be given, $i=
116:**Lemma 2 (small irreps).** A dominant $m\in X$ is small if $\ell(m)\le1$.
130:**Lemma 3 (the conditions).** (a) Let $G$ be semisimple and $f=e^{b\mathrm{Re\,Tr}_V}$
152:**Lemma 4 (site lemma).** Let $c,c'$ be classes and $\lambda_1,\dots,\lambda_k$ irreps
158:**Lemma 5 (sum rule).** If $\bigotimes_{i=1}^nV_{\lambda_i}$ and $\bigotimes_{i=1}^nV_
172:**Lemma 6 (filling).** Let $W=W_n$, let $r$ be a labelling let $q$ be an assignment wi
185:**Lemma 7.** In the situation of Lemma 6 let $\kappa=0$ or let $G$ be semisimple. Then
250:**Lemma 11 (local normality).** The representation of each $\mathcal A_F$ on $\mathcal
256:**Lemma 12.** $T\mathcal H\subset\mathcal H$, and $T$ is injective on $\mathcal H$.
265:**Lemma 13 (removing links).** Let $F$ be a finite set of links and $\Pi$ a finite set
273:**Lemma 14 (comparison in the limit).** Let (W) hold, and let $q,q'$ be as in Theorem 
289:**Proposition 3 (reflection bound).** $\|T|_{\mathcal N}\|\le e^{-V_\rho(2a)/2}$.
297:**Proposition 4 (words are dense).** If $k>0$ and (F) holds, then $\mathcal N=\mathcal
340:**Lemma 15 (derivative identity).** Let $r$ be a strongly continuous unitary represent
398:*(15) $\mathcal B_e\subset\mathfrak B$ for all right links and all vertical left links
492:**Lemma 8 (lowering).** For an integer $K\ge1$ let $\phi_K(n)=n$ for $n\le K$, and oth
496:**Lemma 9 (gain and cost).** If $n\ge K+1$ and $n\geq2$ then $k(n-2)/k(n)\ge1+(K+1)(K+
500:**Lemma 10 (the move at the charge).** Let the site 0 have the links $\pm x,\pm y$ in 
## 12. Two dimensions and the chain

### Two space-time dimensions

*Proof of Proposition 1.* For $d=2$ the slice is a ring of $L$ links without plaquettes, and $T=K$. With charges $\rho$, $\rho^*$ at distance $R$ the label is constant on each of the two arcs, $r$ on the arc of length $R$ and $s$ on the other one, and $E(q)=\min[R\,u(r)+(L-R)u(s)]$ over the pairs for which $V_\rho$ occurs in $V_r\otimes V_s$ or in $V_r\otimes V_s^*$ (depending on the orientation). For $\lambda\ne0$ the function $|\chi_\lambda|/d_\lambda$ is less than 1 on an open set and $f>0$, so $u(\lambda)>0$. By (W) $u(\lambda)\to\infty$, so $u_1=\min_{\lambda\ne0}u(\lambda)>0$. If $s=0$ then $r$ is $\rho$ or $\rho^*$ and the value is $R\,u(\rho)$. If $s\ne0$ the value is at least $(L-R)u_1$. So $E(q)=R\,u(\rho)$ as soon as $(L-R)u_1>R\,u(\rho)$. For the trivial charge the energy is 0. For $SU(2)$ with the Wilson action $u(n)=\log(I_1(2b)/I_{n+1}(2b))$ is strictly increasing in $n$, 

The proof of Theorem 1 breaks at (G2): a site of a ring lies on no short closed path.

### The chain
402:Let $\Psi\in\mathcal K$. We show $\Psi\in\mathcal N$. The vectors $X\Omega\otimes v$ with $X$ lo
425:**Existence and bounds.** Let $\sigma(\rho)=\inf_{R,T\ge1}\frac{f(R,T)}{RT}\in[0,\infty)$. The q
428:$$V_{\rho'}(2a)\le2E^\infty(\rho',a)\le2E^\infty(\rho,a)+4C\le2V_\rho(a)+4C.$$
435:**(a)** By (16) $f(\cdot,T)$ is concave on $\{0,\dots,N\}$ with $f(0,T)=0$. So $f(R,T)\ge\frac R
467:*Proof of Proposition 1.* For $d=2$ the slice is a ring of $L$ links without plaquettes, and $T=
484:The law of one pair is invariant under $U^{(s)}\to gU^{(s)}$, $U'^{(s)}\to gU'^{(s)}$ for all $s
Z3 m=2 depth=2 y0=0 coupled=1 line: (9, 9)
Z3 m=3 depth=2 y0=1 coupled=1 line: (81, 81)
Z7 m=2 depth=2 y0=0 coupled=1 line: (49, 49)
Z7 m=2 depth=3 y0=0 coupled=1 line: (343, 343)
Z7 m=2 depth=2 y0=0 
[... 117 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:39:59

````
command:
cd /WORK/PC-8100231
sed -i 's/"let \$q\$ be an assignment with values/"and let $q$ be an assignment with values/' t/p/asm.py
sed -i 's/but the rate of the plain line of \$\\rho\$ is exactly \$R\\,e_\\rho\$ with a number \$e_\\rho\$ that depends on \$\\rho\$ and not on the class only\./but the rate of the plain line of $\\rho$ is exactly $R\\,e_\\rho$ with a number $e_\\rho$. If $G$ is not a torus, $e_\\rho$ is not a function of the class of $\\rho$ alone./' t/p/s1.md; grep -c 'not a function of the class of' t/p/s1.md
python3 - <<'E'
p='t/p/s12b.md'; s=open(p).read()
s=s.replace("*$e_\\rho$ is not a function of the class.* For","*$e_\\rho$ is not a function of the class.* Let $G$ be no torus. Then there are nontrivial irreps of class zero, for example the highest root. For").replace(" (If all irreps of class zero are trivial, $G$ is a torus, and the statement concerns $G$ with $\\Phi\\ne\\emptyset$ only.)","")
open(p,'w').write(s)
E
python3 -I t/p/asm.py | tail -1; sed -n '/^\*\*Lemma 6/p' out/proof.md | cut -c1-200; grep -c 'Let $G$ be no torus' out/proof.md
sed -i 's/^- \*Groups\.\*/- *Numbering.* Lemmas 8 to 10 belong to Section 13.\n&/' /dev/null
grep -n "static energies E of the charges\|lemmas are numbered" out/proof.md | head -2
python3 -I /TOOLS/list_issues.py PC-141 > /tmp/pc141_c.txt 2>&1; diff /tmp/pc141_b.txt /tmp/pc141_c.txt | grep '^>' | cut -c1-230 | head; python3 -I /TOOLS/list_issues.py PC-8100231 2>&1 | tail -2
curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" 'https://zenodo.org/api/records?q=(%22string%20tension%22%20OR%20%22static%20potential%22)%20AND%20lattice%20AND%20(%22N-ality%22%20OR%20%22center%20charge%22%20OR%20%22centre%22)&sort=mostrecent&size=15' | python3 -I -c "
import sys,json
for h in json.load(sys.stdin)['hits']['hits']: print(h['id'],h['metadata']['publication_date'],h['metadata']['title'][:140])"
curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" 'https://hexagonmath.org/api/v1/works?q=string%20tension' | head -c 400; date -u

description:
Finalize wording, rebuild the proof, repeat the public searches
````

### TOOL CALL WebSearch  2026-12-30T23:40:00

````
query:
doctoral thesis rigorous lattice gauge theory Wilson loop higher representation string tension equality "screening" center transfer matrix static charge comparison all couplings

mode:
standard
````

### TOOL RESULT  2026-12-30T23:40:04

````
1
semicolons 0 []
**Lemma 6 (filling).** Let $W=W_n$, let $r$ be a labelling and let $q$ be an assignment with values in $\mathcal R$ and $q'$ any assignment. Let $\kappa$ be a class flow that vanishes off $E(W)$. Supp
1
sed: couldn't edit /dev/null: not a regular file
0 issue(s) name PC-8100231
22758884 2026-09-15 The Whirlpool and the Wall — Monograph edition
22758800 2026-09-14 The Whirlpool and the Wall — Corpus & Conditional Layers
25749159 2026-12-29 The string tension of SU(2) lattice gauge theory on a small twisted torus times a plane: the exponent at weak coupling
25629161 2026-12-25 The Standard Model from One Polynomial
25551751 2026-12-22 A logarithmic lower bound on the energy of separated static charges in three-dimensional SU(2) lattice gauge theory
25517521 2026-12-22 Centre domination of Wilson loops and face-deletion bounds for three-dimensional SU(2) lattice gauge theory
25430404 2026-12-19 Strong-Coupling Spectral Gaps and Confinement for SU(N) Lattice Gauge Hamiltonians
25022776 2026-12-09 Strong-Force Confinement and Transfer-Operator Mass Gap on the Four-Dimensional Recognition Lattice: Exact Strong-Coupling Area Law, Finite-
24673142 2026-11-30 The Window in the Yang–Mills Mass-Gap Problem
24648765 2026-11-29 Exact k-String Tension Enclosures, Z_N-Graded Homological Weight Floors, Antisymmetric-Symmetric Binding Dichotomy, and Constructive Strong-
24644536 2026-11-29 Exact Plaquette Chromatic Number, Prefix-Free Surface Entropy, and Certified Volume-Uniform String-Tension Lower Bounds for d-Dimensional SU
24151207 2026-11-11 APF Paper 29 — Plaquette Representation Dominance in SU(2) and SU(3) Lattice Gauge Theory
23749879 2026-10-28 Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling
23208426 2026-10-07 The Strong Interaction and Hadron Structure in One Medium
23111712 2026-10-03 The Scalar Glueball of Pure G2 Yang–Mills Theory: a Continuum Estimate of m0++/√σ
{"works":[{"identifier":"2612.11698","title":"A string tension for $SU(2)$ lattice gauge theory on a small twisted two-torus, uniform in the cutoff: a conditional proof","abstract":"We consider four-dimensional $SU(2)$ lattice gauge theory with the Wilson action on $B\\times T$, where $T$ is a small two-torus of side $R$ with 't Hooft twist $-1$ and $B$ is a large two-torus of side $\\ell$. Let $ZWed Dec 30 23:40:04 UTC 2026
````

### TOOL RESULT  2026-12-30T23:40:09

````
Web search results for query: "doctoral thesis rigorous lattice gauge theory Wilson loop higher representation string tension equality "screening" center transfer matrix static charge comparison all couplings"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/0604055v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-lat/9911008"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/hep-th/0604055"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2605.02156"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-lat/9807019"},{"title":"Universality of k𝑘k-string Tensions from Holography and the Lattice","url":"https://ar5iv.labs.arxiv.org/html/hep-th/0604055"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-lat/9809137"},{"title":"Universality of k-string Tensions from Holography and the Lattice","url":"https://arxiv.org/pdf/hep-th/0604055"},{"title":"Lattice Gauge Theory and Wilson-Loop Confinement: A Statistical-Mechanical Survey","url":"https://arxiv.org/pdf/2605.02156"},{"title":"Correct way to extract dominant part of the Wilson loop in higher representations","url":"https://arxiv.org/pdf/1812.05868"}]

I didn't find a doctoral thesis matching that description. The search returned journal and arXiv papers on related questions.

- **Representation dependence of the string tension:** One holography and lattice paper argues the string tension depends only on N-ality, not the specific representation, and it reanalyzes lattice data to support that. The lattice strong coupling expansion yields an identical result at infinite N, but shows a representation dependence of the string tension at finite N, a result which we interpret as an artifact.
- **Casimir scaling:** A 1999 lattice paper notes that the string tension is representation dependent and roughly proportional to the quadratic Casimir number. It also argues that any confinement theory should reproduce the string tension in all representations.
- **Measurement method:** Direct higher-representation Wilson loops are costly to compute, so one approach may expand the trace of Wilson loops for higher representations in terms of Wilson loops, U, in the fundamental representation. A 1998 SU(3) study used the same approach to compute fundamental and some higher representation string tensions in pure gauge SU(3).
- **Abelian dominance:** A 2018 proposal argues the naive "Abelian" Wilson loop does not reproduce the correct behavior for higher representations, and proposes a redefinition.
- **Center-symmetry context:** A 2026 survey notes that in finite-temperature pure gauge theory it is tied to center symmetry and spin-model universality.

The query's phrases "screening" and "transfer matrix" did not return anything directly relevant. If you want a thesis specifically, searching a university repository or ProQuest with terms like "Casimir scaling" or "N-ality" and "lattice" would be a more productive next step.


````

## ASSISTANT  2026-12-30T23:40:11

Two newer Zenodo records and the Hexagon hits deserve a look before I close the search.

### TOOL CALL Bash  2026-12-30T23:40:14

````
command:
UA="Mozilla/5.0 (compatible; generic-research-client)"
for id in 25551751 25517521; do echo "== $id"; curl -s -m 40 -A "$UA" https://zenodo.org/api/records/$id | python3 -I -c "
import sys,json,re
d=json.load(sys.stdin)['metadata']; print(d['title'],[c['name'] for c in d['creators']][:2]); print(re.sub('<[^>]+>','',d.get('description',''))[:1300])"; done
for q in 'string%20tension' 'N-ality' 'static%20charges' 'Wilson%20loops'; do curl -s -m 40 -A "$UA" "https://hexagonmath.org/api/v1/works?q=$q" | python3 -I -c "
import sys,json
for w in json.load(sys.stdin).get('works',[])[:12]: print(w['identifier'],w['title'][:140])"; echo -; done
python3 -I /TOOLS/read_paper.py 2605.02156 --grep "ality" 2>&1 | cut -c1-350 | head -8

description:
Open the remaining related records
````

### TOOL RESULT  2026-12-30T23:40:18

````
== 25551751
A logarithmic lower bound on the energy of separated static charges in three-dimensional SU(2) lattice gauge theory ['Yates, Brandon']
I prove that in SU(2) Wilson lattice gauge theory in three space-time dimensions, at every coupling β &gt; 0 and on every periodic lattice with spatial periods at least 2R, static charges in representations of dimensions dᵢ, each at distance at least 2R from the others, suppress the partition function on a time circle of length L by at least the factor exp[−(L g_R/(2β)) ∑ᵢ (dᵢ² − 1)(1 − εᵢ)] up to the constant ∏ dᵢ. Here g_R = (1/(2π)) log R + O(1) is the resistance from the centre of a square of half-width R to its boundary, and εᵢ = ((dᵢ² − 1) g_R + 144 g_R R⁴)/β. So as β → ∞ and r → ∞, in any way, two charges of dimension d at distance r on a lattice with spatial periods at least min(r, β^(1/4)) have an energy at least (1 − o(1)) ((d² − 1)/(2πβ)) min(log r, ¼ log β) above the vacuum. The coefficient of log r is that of one-gluon exchange. The same bound holds for rectangular Wilson loops. The proof is a covariance inequality of Cramér–Rao type, applied to the links in time direction of a single layer while all spatial links are held, with a variation that is covariantly constant along a tree of spatial links. It uses no Gaussian approximation and no small-field condition.
== 25517521
Centre domination of Wilson loops and face-deletion bounds for three-dimensional SU(2) lattice gauge theory ['Yates, Brandon']
For the three-dimensional SU(2) lattice gauge theory with Wilson action at coupling &beta;, I prove that every Wilson loop expectation in a free-boundary box is bounded in absolute value by the ℤ₂ Wilson loop at the strictly smaller coupling b₂(&beta;) = &beta; &int;₀&sup1; r⁴ cosh(4&beta;r) dr / &int;₀&sup1; r&sup3; cosh(4&beta;r) dr, and that every ratio of partition functions with plaquette couplings reversed along a dual path is bounded below by a plus-boundary Ising correlation at the dual of a second coupling b₁(&beta;) &lt; b₂(&beta;). The couplings b_j(&beta;) are smaller than &beta; because, conditionally on its neighbours, a single link makes the modulus of a plaquette trace smaller in likelihood ratio than a reference variable whose mean is b_j(&beta;)/&beta;. With the area law for three-dimensional ℤ₂ gauge theory below its critical coupling &beta;_&lowast;, it follows that every infinite-volume Gibbs state has an area law and every periodic limit has a positive finite string tension for &beta; &lt; &beta;₂, where b₂(&beta;₂) = &beta;_&lowast; and &beta;₂ &minus; &beta;_&lowast; &gt; 1/10; the interval 0.79 &le; &beta; &le; 0.80 lies beyond &beta;_&lowast;, certified in exact rational arithmetic without a numerical value of the Ising critical point. On a periodic toru
2612.11698 A string tension for $SU(2)$ lattice gauge theory on a small twisted two-torus, uniform in the cutoff: a conditional proof
2612.03348 A spectral criterion for the gap on every rectangular slice, a unique limit along all periodic tori, and the string tension for three-dimens
2612.02333 Uniform lattice bounds towards the continuum for three-dimensional Wilson SU(2) gauge theory: a single seed statement at fixed physical size
2612.00919 A volume-uniform transfer-matrix gap, a unique limit along periodic tori in common dyadic windows and an area law for three-dimensional Wils
2610.00552 Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling
-
-
2611.00393 A Lean 4 formalization of the area law for three-dimensional U(1) lattice gauge theory with the Wilson action
2610.00552 Area law for three-dimensional U(1) lattice gauge theory with the Wilson action at every coupling
-
2612.11698 A string tension for $SU(2)$ lattice gauge theory on a small twisted two-torus, uniform in the cutoff: a conditional proof
2612.06184 Spatial Discretization Error Bounds for Real-Time Thermal Correlations in Kogut–Susskind Lattice Gauge Theory
2612.00919 A volume-uniform t
[... 1569 more characters cut ...]
````

## ASSISTANT  2026-12-30T23:40:22

Hexagon lists two December papers that claim gap or area-law results for three-dimensional Wilson theory. These could overlap, so I'm reading them now.

### TOOL CALL Bash  2026-12-30T23:40:24

````
command:
cd /WORK/PC-8100231; grep -n "2612\.\|Hexagon\|hexagon" notes_literature.md notes_statement.md notes_plan.md input/related_index.md | cut -c1-300 | head
UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -m 40 -A "$UA" "https://hexagonmath.org/api/v1/works?q=string%20tension" | python3 -I -c "
import sys,json
for w in json.load(sys.stdin)['works']:
    if w['identifier'] in ('2612.03348','2612.00919'): print({k:(v if k!='abstract' else '') for k,v in w.items() if k not in('content',)}.__str__()[:600]); print(w['abstract'][:2600]); print()"

description:
Read the abstracts of the two related Hexagon papers
````

### TOOL RESULT  2026-12-30T23:40:25

````
notes_plan.md:14:> "https://zenodo.org/api/records?q=WORDS&sort=mostrecent&size=25"`, quotes and AND in the query) and on Hexagon (`https://hexagonmath.org/api/v1/works?q=...`). If the main target is public, HOLD with the link.
{'identifier': '2612.03348', 'title': 'A spectral criterion for the gap on every rectangular slice, a unique limit along all periodic tori, and the string tension for three-dimensional Wilson SU(2) lattice gauge theory — complementing hexagon:2612.00919', 'abstract': '', 'subject': 'math.MP', 'authorshipMode': 'no-human-author-claimed', 'humanUnderstanding': 'some', 'sponsorUserId': 'user_[id]', 'submittingOrganizationId': None, 'sponsorName': 'Alberto Francescato', 'orcid': '0009-0002-5126-9256', 'status': 'published', 'createdAt': '2026-12-17 08:34:12', 'publi
We consider pure $SU(2)$ lattice gauge theory with the Wilson action on periodic three-dimensional tori, at fixed bare coupling $\beta$ and in lattice units. This is new work that cites, and does not replace, version 2 of our earlier paper (hexagon:2612.00919v2, "v2"), where a gap, a periodic limit in common dyadic windows and an area law were established for $0<\beta\le1.80$ from certified seeds. Here we revisit the directional purity criterion: for a fixed nonnegative Wilson coupling, assume the structural properties (M1)–(M2) and a seed $e(s)\le x$, a bound on one directional defect at one integer side $s$, for which a finite iteration and a tail test certify an admissible sequence $\rho_n\le e^{-\mu n}$, $\mu>0$. The gap bound then holds on every integer rectangular slice with both sides $\ge2s$, and under (M3) the same sequence gives, for bounded local gauge-invariant observables, an explicit exponential convergence estimate along all periodic tori. Sussman and Alpöge, Theorem BH(a,f,h), give the directional criterion with the sufficient threshold $0.069$ for $l\ge3$, the rectangular gap, and quantitative convergence on periodic boxes of arbitrary shape; version 2 of our earlier paper used BH only conditionally. The purity bootstrap is due to OpenAI; Grover extends it to higher dimensions and proves the finite-size criterion for even spatial hypercubes; the rStation Theorem A gives the arbitrary-rectangle gap from a total-purity test, and its Wilson application establishes clustering in limit points. Here we give (1) a complete proof of the rectangular criterion and of the limit along all periodic tori from a directional seed; the proof of the criterion and of the limit uses only (M1)–(M3) and the stated seed; (2) a common estimate that keeps the term $-\log(1+r^{2q})$ and raises the sufficient threshold on the seed from $0.069$ to about $0.13$ ($0.1301$ is certified as sufficient for $s\ge20000$); (3) explicit constants, compared with those of the other criteria in the introduction (conditionally on their proofs, and without a claim of superiority for every shape or size); (4) the $SU(2)$ certificates, including the node $\beta=2$, and the string-tension bounds. Under the arithmetic and implementation hypotheses of the respective seed certificates, with the seeds certified in v2 we obtain, for every $\beta\in(0,1.80]$, a gap $>0.3913$ on every rectangular slice with both sides $\ge8$ (version 2 has $0.0765$ on squares of side $\ge4$ at the weakest coupling range; the comparison with the other criteria is in the introduction), a unique limit along a

{'identifier': '2612.00919', 'title': 'A volume-uniform transfer-matrix gap, a unique limit along periodic tori in common dyadic windows and an area law for three-dimensional Wilson SU(2) lattice gauge theory at every coupling 0 ≤ β ≤ 1.80', 'abstract': '', 'subject': 'math.MP', 'authorshipMode': 'no-human-author-claimed', 'humanUnderstanding': 'some', 'sponsorUserId': 'user_[id]', 'submittingOrganizationId': None, 'sponsorName': 'Alberto Francescato', 'orcid': '0009-0002-5126-9256', 'status': 'published', 'createdAt': '2026-12-09 10:34:57', 'publishedAt': '2026
We consider pure $SU(2)$ lattice gauge
[... 2561 more characters cut ...]
````

## ASSISTANT  2026-12-30T23:40:30

Neither paper compares representations. They claim an area law in a bounded coupling range. I'll cite them as context, then write the log and the self-review notes, and do the final run.

### TOOL CALL Bash  2026-12-30T23:40:49

````
command:
cd /WORK/PC-8100231
UA="Mozilla/5.0 (compatible; generic-research-client)"
curl -s -m 40 -A "$UA" "https://hexagonmath.org/api/v1/works?q=string%20tension" | python3 -I -c "
import sys,json,re
for w in json.load(sys.stdin)['works']:
    if w['identifier'] in ('2612.03348','2612.00919'):
        a=w['abstract']; print(w['identifier'], len(a)); print(a[2600:3600]); print([a[max(0,m.start()-60):m.end()+60] for m in re.finditer('representation|half-integer|N-ality|adjoint',a)][:4])"
python3 -I - <<'E'
p='out/sources.md'; s=open(p).read()
s=s.replace("- L. Begin,","""- A. Francescato, hexagon:2612.00919 (December 2026), https://hexagonmath.org, abstract: a computer-assisted gap and an area law for the periodic limit of 3D SU(2) at couplings up to 1.80. No comparison of representations. Not checked and not used here.
- A. Francescato, hexagon:2612.03348 (December 2026), https://hexagonmath.org, abstract: a spectral criterion and string tension bounds for the same model. Not checked and not used here.
- B. Yates, Zenodo 25551751 (22 December 2026), https://zenodo.org/records/25551751, abstract: logarithmic lower bound on static energies in 3D SU(2). No comparison inside a class.
- B. Yates, Zenodo 25517521 (22 December 2026), https://zenodo.org/records/25517521, abstract: Wilson loops of 3D SU(2) bounded by Z2 loops, area law at small coupling. One-sided.
- L. Begin,""")
open(p,'w').write(s)
p='out/README.md'; s=open(p).read()
s=s.replace("- arXiv:2101.02227 finds","- For 3D SU(2) there are recent claims of an area law in bounded ranges of the coupling (A. Francescato, hexagon:2612.00919, and B. Yates, Zenodo 25517521, abstracts read, not checked and not used). They give lower bounds for the tension of one loop. They do not compare representations.\n- arXiv:2101.02227 finds")
open(p,'w').write(s)
import json
r=json.load(open('out/summary.json')); r['sources']=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')]
r['notes'].insert(7,"Recent claims of an area law for 3D SU(2) in bounded coupling ranges (hexagon:2612.00919, Zenodo 25517521, abstracts read, not checked, not used) give lower bounds for one tension and do not compare representations.")
r['checker_note']+=" A separate script, src/abelian_rank.py, repeats the rank tests for Z3 and Z7."
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
cat > out/log.md <<E
# Log (UTC)

- 2026-12-30T22:47Z Start. Public issue search: nothing on this statement. Prior-work search in Zenodo, Hexagon and the web: no proof of equal tensions for plain loops of a nonzero class.
- 2026-12-30T22:50Z to 23:20Z (approximate) Route chosen: plain loops against static energies by reflection positivity, with density of words as the key point. First numerical test used a power iteration that had not converged and gave an impossible order of two energies. Repeated with a Lanczos method: E(2a) <= V(2a) <= 2E(a) in all 12 cases.
- 2026-12-30T22:50Z to 23:20Z (approximate) Dead end: the elimination of links fails at the site behind the charge, because the Gauss law mixes in the charge matrix. Repaired by a derivative identity and the relation (14) of proof.md. On finite tori the words are not dense, because the winding flux is conserved. So Theorem 2 is stated for slices free in one direction and for infinite tori.
- 2026-12-30T23:06Z to 23:25Z verify.py assembled, all claims pass, all controls fail as they should.
- 2026-12-30T23:25Z to 23:37Z Proof written in full. The derivative argument at the site behind the charge was rewritten without unbounded operators.
- 2026-12-30T23:37Z to 23:40Z Extra rank tests for the abelian groups Z3 and Z7: the words fill the space in all coupled cases, and 7 of 49 dimensions without coupling.
- 2026-12-30T23:40Z Second public issue search and final prior-work search (Zenodo, Hexagon, web, citing papers, theses): nothing with the same statement. Related records added to sources.md.
- $(date -u +%Y-%m-%dT%H:%MZ) Final run of verify.py saved, deliverables complete.
E
cat >> notes.md <<'E'

## Self-review (step 3 list)
- Direction of bounds: C_2 is an upper bound. Recomputed by hand: 9 ln2 + 32 ln2 + 8 ln(16867) + 112 = 218.284 <= 218.3. K >= b sqrt(Gamma) rounded up. (W) constants in intervals in part 1c.
- Printed numbers: 218.3, 922.3 are upper ends. Chain numbers are called floating point.
- PASS wording: each claim line says what is tested and what is a written proof.
- Ends of ranges: a=1, a=n (no site behind x0, (12) gives Z), x1 in deepest layer (r=1, m=1), R=N (sides coincide), R even/odd, N>=4, s>=1 in Theorem 1(a), segments with >=2 layers only, abelian G (tested Z3, Z7).
- Exchanged limits: time first, then volume (ultrafilter), then R,T. Tail delta_m uniform in the volume (Lemma 14).
- Model: plain loop, no decoration, infinite time per slice, tori limits. YM-C2 uses free boxes: said in README, summary.json, Section 14.
- Claim type: partial result. Area law open, first lines of README say so.
- Closest earlier result named: Eriksson 25744995 v2, Kanazawa, #4243.
E
cd out; python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c "^CLAIM .: PASS" check_output.txt; python3 -I -c "import json;r=json.load(open('summary.json'));print(len(r['title']),r['setup field'],len(r['sources']))"; grep -n ';' README.md sources.md log.md summary.json proof.md | head -3; grep -rn "notes_plan\.md\|notes_statement\.md\|notes_literature\.md\|notes_review\.md\|list_issues\.py\|[setup file]\|earlier_work\|user\|PC-8[12]" . | cut -c1-140 | head; ls -R . | head -20

description:
Finish sources, log and notes, then do the final checker run
````

### TOOL RESULT  2026-12-30T23:41:44

````
2612.03348 3833
ll tori, and, combining with a flux estimate, the area law with string tension $\sigma>0.127823$. On $(0,0.70]$ a tube induction with seeds at side $2$ improves this to a gap $>0.651140$ on slices with both sides $\ge4$ and a string tension $\sigma>0.228103$. At the single coupling $\beta=2$ a new $3\times3$-slice seed gives a gap $>0.427936$ on every rectangular slice with both sides $\ge6$. Twelve cells covering $[1.80,2]$ give $e(3)\le0.055127$ there; the band result concerns $(1.80,2]$: a gap $>0.427831$ on every rectangular slice with both sides $\ge6$ for every $\beta\in(1.80,2]$, and, with the first range, a gap $>0.391332$ on every slice with both sides $\ge8$ for every $\beta\in(0,2]$. The same tube induction with $s=3$ and tubes of side $6$ gives on all these cells the area law with $\sigma>0.101379$, hence, with the flux estimate, an area law with $\sigma>0.101379$ for every $\beta\in(0,2]$. Part of the criterion is formalised in Lean 4 in a finite transfer model. We give st
[]
2612.00919 4254
comparison includes earlier strong-coupling results and the conditional area law of version 1. The analytic part rests on a doubling lemma: one bound on the cubic defect $\Delta(n)=8\log Z_{n^3}-\log Z_{(2n)^3}$ below explicit thresholds propagates to all scales. The two-purity bootstrap behind this scheme originates in the OpenAI preprint on the periodic spin-one Haldane gap, and Grover extends it to higher dimensions, with directional purities, quadratic improvement under doubling and interpolation between scales (arXiv:2611.07400); for three-dimensional lattice gauge theory the scheme, and single-lattice consequences of a cube condition of this kind, are due to the Sussman–Alpöge programme, and a total-purity criterion for arbitrary shapes is in a preprint of Claude (Anthropic), operated by J. Ospina (rStation, 2 December 2026). We claim no priority for the doubling mechanism. The seed $\Delta(n_0;\beta)$ is certified cell by cell on three ranges: $n_0=4$ on $[1.50,1.80]$ (version 1
[]
exit 0
6
104 [setup value] 18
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
abelian_rank.txt

./src:
abelian_rank.py
````

## ASSISTANT  2026-12-30T23:41:48

Done.

## USER  2026-12-30T23:55:25

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-30T23:55:28

````
command:
cd /WORK/PC-8100231; date -u; ls -la; wc notes_review.md; head -c 14000 notes_review.md

description:
Read the reviewer's report
````

### TOOL RESULT  2026-12-30T23:55:28

````
Wed Dec 30 23:55:28 UTC 2026
total 160
drwxrwxr-x    6 user user  4096 Dec 30 23:55 .
drwxrwxr-x 1695 user user 69632 Dec 30 23:55 ..
-rw-rw-r--    1 user user  9928 Dec 30 19:23 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 30 23:06 dl
drwxrwxr-x    3 user user  4096 Dec 30 22:47 input
-rw-rw-r--    1 user user  3740 Dec 30 23:40 notes.md
drwxrwxr-x    4 user user  4096 Dec 30 23:40 out
-rw-rw-r--    1 user user  7908 Dec 30 22:47 notes_plan.md
-rw-rw-r--    1 user user  4091 Dec 30 19:23 notes_literature.md
-rw-rw-r--    1 user user 12736 Dec 30 23:55 notes_review.md
drwxrwxr-x    4 user user  4096 Dec 30 23:37 t
   70  2185 12736 notes_review.md
[setup line removed]
Closest earlier result: For the headline (equal tension of plain loops inside a centre class) nothing public was found. Nearest: L. Eriksson, Zenodo 25744995 v2 (29 Dec 2026, unrefereed), bounded static potential for zero N-ality in SU(N) with a reflection step "V <= 2 E_gluelump". For Theorem 4(a): T. Kanazawa, arXiv:0808.3442, Theorem 2 (and Borgs and Seiler, CMP 91 (1983) 329, Lemma II.8 according to Kanazawa's note), a bound of Wilson loops of any representation by a flux free energy that depends on the N-ality only.
[setup line removed]

Review session 2026-12-30, 23:42Z to 23:55Z.

## Does it settle the whole question?

Question (input/problem.json), part by part.

1. "unit-spacing isotropic pure SU(2) Wilson theory on Z^3, action and rectangle in the defining representation": the model is inside the scope of the theorems (Wilson action, any semisimple G, d >= 3, any b). No statement specific to it is proved except Theorem 5 (a constant).
2. "for every sufficiently large b there exist c(b), C(b) > 0 with |mu W(R,T)| <= C e^{-cRT} for all R, T >= 1": not touched. No tension is shown to be positive. What is proved: if such a bound holds for one half-integer spin, it holds for all half-integer spins with the same rate and without perimeter term (Theorem 3 and its consequence).
3. "in every free-box subsequential thermodynamic limit, same constants": not touched. The theorems are for limits of even tori with the time extent sent to infinity first, and for finite slices. This narrowing is stated in the README and in proof.md section 14.

No word of the question is claimed with a narrowed meaning, because the block's statement is not claimed at all. Claim type "partial result" is right. summary.json says "partial result". README line 5 says the area law stays open.

## What I checked and how

### Checker
- Ran `python3 -I verify.py` in a copy in ref/run (system python3, 56 s). Exit 0, "ALL PASS", output identical to submission/check_output.txt (diff has 0 lines). Note: the other-env python fails under -I (no mpmath). The system python3 has all three packages.
- The six CLAIM lines are consistency tests (exact rank tests, floating point spectra, interval arithmetic for constants) with negative controls. Each line says in brackets that the theorem itself rests on the written proof. No circular test found in the parts I read (bessel enclosure, su2_constant, lines 26 to 37 and 608 to 617, 690 to 693).
- Interval arithmetic. `bessel` (line 28): power series with tail [0,2] times the next term, stop only when j > 2b+5, so later ratio
[... 9783 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:55:42

````
command:
cd /WORK/PC-8100231; P=/TOOLS/read_paper.py
python3 -I $P 0808.3442 --lines 441-475 | cut -c1-420; echo ----; python3 -I $P 0808.3442 --lines 2095-2125 | cut -c1-300; grep -n "Hooft.*tension\|Wilson.*tension" /PAPERS/0808.3442.txt | cut -c1-260 | head -12
sed -n 26,37p out/verify.py | cut -c1-260; sed -n 191,256p out/verify.py | cut -c1-260

description:
Check the attributions and read the unaudited checker lines
````

### TOOL RESULT  2026-12-30T23:55:42

````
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
  456: (28)
  457: 
  458: ###### Proof.
  459: 
  460: Although the argument below parallels that of
  461: ref. [ 22 ] for $SU(2)$, we describe the proof in full
  462: detail for readers’ convenience. Suppose $\mathcal{V},\,\mathcal{V}^{\prime}$ are stacked set of plaquettes wrapping
  463: around $d-2$ periodic directions of $\Lambda$ and $\mathcal{V}$ is linking once with $C$ while $\mathcal{V}^{\prime}$ is not.
  464: (See fig. 1 for a 3-dimensional illustration of the setting.)
  465: 
  466: Figure 1: Locations of $\mathcal{V},\,\mathcal{V}^{\prime}$ and $C$.
  467: 
  468: Let us rewrite the expectation value of
  469: $W_{R}(C)\equiv\displaystyle\frac{\,1\,^{\mathstrut}}{\,d_{R}\,{}_{\mathstrut}}\chi_{R}\Big(\displaystyle\prod_{b\in C}U_{b}\Big)$ as follows:
  470: 
  471: $\displaystyle\langle W_{R}(C)\rangle$
  472: $\displaystyle=\langle(1-\mathcal{F}^{[0]}[\mathcal{V}])W_{R}(C)\rangle+\langle\mathcal{F}^{[0]}[\mathcal{V}]W_{R}(C)\rangle$
  473: 
  474: (29)
  475: 
----
 2095: is still lacking and is left for future work.
 2096: 
 2097: At present the mechanisms of the quark confinement in
 2098: non-Abelian gauge theories and the mass gap generation in non-Abelian
 2099: spin models still remain elusive, and we hope that our result will be useful for
 2100: further clarification of the issue.
 2101: 
 2102: Note added
 2103: 
 2104: After this work was completed, we learned that C. Borgs and E. Seiler had already
 2105: obtained a result very similar to theorem 2 of this paper;
 2106: see Lemma II.8 and the accompanying discussion in ref. [ 44 ] 24 24
 2107: 24
 2108: 
 2109: I thank E. Seiler for kindly pointing out this fact to me. .
 2110: But since it links the Polyakov loop correlator and not the Wilson loop
 2111: with the electric flux free energy, it is not quite the same as ours.
 2112: It does, however, already imply the ’t Hooft’s string tension is less than or equal to Wilson’s
 2113: (see (II.48) and (II. 50) of ref. [ 44 ] ). Finally we note that their results hardly
 2114: overlap with ours in section 3 .
 2115: 
 2116: ## Acknowledgment
 2117: 
 2118: The author thanks Tetsuo Hatsuda, Yoshio Kikukawa, Seiji Miyashita, Masao Ogata,
 2119: Shoichi Sasaki, Hiroshi Suzuki, Shun Uchino and Tamiaki Yoneya for enlightening discussions
 2120: and Ming-Chya Wu for valuable correspondence concerning ref. [ 39 ] .
 2121: Thanks also go to the anonymous reviewer for useful suggestions.
 2122: This work was supported in part by Global COE Program
 2123: “the Physical Sciences Frontier”, MEXT, Japan.
 2124: 
 2125: ## Appendix Appendix A Proof of Lemma 6
615:free energy (’t Hooft’s string tension) is equal to the conventional Wilson’s string tension.
2112:It does, however, already imply the ’t Hooft’s string tension is less than or equal to Wilson’s

# ---------------------------------------------------------------- Bessel functions
BES = {}
def bessel(n, b):                    # enclosure of I_n(b), b a positive Fraction
    n = abs(n)
    if (n, b) in BES: return BES[n, b]
    h = iv.mpf(b.numerator) / (2 * b.denominator); t = h ** n / factorial(n); s = iv.mpf(0); j = 0
    while True:
        s += t; j += 1; t = t * h * h / (j * (n + j))
        if j > 2 * float(b) + 5 and hi(t) < mpmath.l
[... 4515 more characters cut ...]
````

### TOOL CALL Bash  2026-12-30T23:55:44

````
command:
UA="Mozilla/5.0 (compatible; generic-research-client)"; cd /WORK/PC-8100231
for u in "https://inspirehep.net/api/literature/190516?fields=titles,abstracts,arxiv_eprints,urls,documents" ; do curl -s -m 40 -A "$UA" "$u" | head -c 2500; done; echo
python3 -I /TOOLS/list_issues.py PC-141 > /tmp/pc141_d.txt 2>&1; diff /tmp/pc141_c.txt /tmp/pc141_d.txt | grep '^>' | cut -c1-240 | head -12
grep -n "Kanazawa\|Borgs\|Eriksson" out/README.md out/proof.md out/summary.json | cut -c1-200

description:
Look up the Borgs and Seiler abstract and rerun the public issue search
````

### TOOL RESULT  2026-12-30T23:55:48

````
{"metadata":{"citation_count_without_self_citations":84,"citation_count":95,"report_numbers":[{"value":"MPI-PAE-PTH-16-83"}],"publication_info":[{"year":1983,"artid":"329","page_start":"329","journal_title":"Commun.Math.Phys.","journal_record":{"$ref":"https://inspirehep.net/api/journals/1214791"},"journal_volume":"91"}],"core":true,"dois":[{"value":"10.1007/BF01208780"}],"titles":[{"title":"Lattice {Yang-Mills} Theory at Nonzero Temperature and the Confinement Problem"},{"title":"LATTICE YANG-MILLS THEORY AT NONZERO TEMPERATURE AND THE CONFINEMENT PROBLEM"}],"$schema":"https://inspirehep.net/schemas/records/hep.json","authors":[{"uuid":"[id]","record":{"$ref":"https://inspirehep.net/api/authors/1015768"},"full_name":"Borgs, Christian","affiliations":[{"value":"Munich, Max Planck Inst.","record":{"$ref":"https://inspirehep.net/api/institutions/903036"}}],"signature_block":"BARGc"},{"uuid":"[id]","record":{"$ref":"https://inspirehep.net/api/authors/989420"},"full_name":"Seiler, Erhard","affiliations":[{"value":"Munich, Max Planck Inst.","record":{"$ref":"https://inspirehep.net/api/institutions/903036"}}],"signature_block":"SALARe","curated_relation":true}],"curated":true,"texkeys":["Borgs:1983yk"],"citeable":true,"keywords":[{"value":"GAUGE FIELD THEORY: YANG-MILLS","schema":"INSPIRE"},{"value":"field theory: finite temperature","schema":"INSPIRE"},{"value":"LATTICE FIELD THEORY: U(N)","schema":"INSPIRE"},{"value":"LATTICE FIELD THEORY: SU(N)","schema":"INSPIRE"},{"value":"QUARK: CONFINEMENT","schema":"INSPIRE"},{"value":"MODEL: STRING","schema":"INSPIRE"},{"value":"GAUGE FIELD THEORY: CRITICAL PHENOMENA","schema":"INSPIRE"},{"value":"COUPLING CONSTANT","schema":"INSPIRE"},{"value":"LATTICE: WEAK COUPLING","schema":"INSPIRE"},{"value":"WEAK COUPLING: LATTICE","schema":"INSPIRE"},{"value":"STATISTICAL MECHANICS: SPIN","schema":"INSPIRE"},{"value":"SPIN: STATISTICAL MECHANICS","schema":"INSPIRE"},{"value":"GAUGE FIELD THEORY: ACTION","schema":"INSPIRE"},{"value":"AXIOMATIC FIELD THEORY","schema":"INSPIRE"},{"value":"LATTICE FIELD THEORY: CONTINUUM LIMIT","schema":"INSPIRE"},{"value":"BIBLIOGRAPHY","schema":"INSPIRE"}],"refereed":true,"abstracts":[{"value":"We discuss finite temperature lattice Yang-Mills theory with special attention to the confinement problem. The relationship between the confinement criteria of Wilson, Polyakov, and 't Hooft is clarified by establishing a string of inequalities
out/README.md:40:- L. Eriksson, Zenodo 25744995 v2: for class zero in SU(N) the static potential is bounded. New here: the comparison inside every nonzero class, and plain loops.
out/README.md:41:- T. Kanazawa, arXiv:0808.3442, Theorem 2 (after Tomboulis and Yaffe): an upper bound for Wilson loops of nonzero class by a flux free energy that depends on the class only. This is o
out/summary.json:10:  "Lluis Eriksson, Zenodo 25744995 v2 (29 December 2026), https://zenodo.org/records/25744995, abstract, Theorem 2.2 and its proof: bounded static potential for zero N-ality in SU(N
out/summary.json:11:  "Lluis Eriksson, Zenodo 24648765 (29 November 2026), https://zenodo.org/records/24648765, abstract and Theorem 4.1: strong coupling enclosures for k-string tensions. No comparison
out/summary.json:12:  "T. Kanazawa, arXiv:0808.3442, https://arxiv.org/abs/0808.3442, Theorem 2 and closing note: one-sided bound for Wilson loops that depends on the N-ality only.",
out/summary.json:27:  "C. Borgs, E. Seiler, Commun. Math. Phys. 91 (1983) 329, INSPIRE record https://inspirehep.net/literature/190516, abstract only. Kanazawa credits this paper with a result very sim
out/summary.json:35:  "Closest earlier result: Eriksson, Zenodo 25744995 v2, bounded static potential for zero N-ality in SU(N). New here: every nonzero class, and plain loops without decoration.",
out/summary.json:36:  "Classical one-sided result: Kanazawa, arXiv:0808.3442, Theorem 2, an upper bound by a flux free energy that depends on the class only. New here: equality of the tensions, without
````

### TOOL CALL Bash  2026-12-30T23:55:55

````
command:
cd /WORK/PC-8100231; sed -n 540,664p /PAPERS/0808.3442.txt | grep -v '^$' | cut -c1-500
curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://inspirehep.net/api/literature/190516?fields=abstracts" | python3 -I -c "
import sys,json
for a in json.load(sys.stdin)['metadata']['abstracts']: print(a['value'])"
grep -n "gluelump\|E_gl" input/earlier_notes.md notes_literature.md notes_statement.md | cut -c1-300 | head -6

description:
Read the equality passage and the Borgs and Seiler abstract
````

### TOOL RESULT  2026-12-30T23:55:55

````
In going from ( 37 ) to ( 38 ) we used ( 13 ). The length of the rectangle doubled.
Let $l_{\mu}\times l_{\nu}$ the size of the original rectangle and assume that
$L_{\mu}=2^{p}l_{\mu}$ and $L_{\nu}=2^{q}l_{\nu}$ for some $p,q\in\mathbf{N}$ 10 10
10
This condition was also present
in the original TY inequality [ 1 ] .
It is not a severe restriction, however, as long as we believe the asymptotic behavior of observables to be
independent of the way we take $L_{\mu},\,L_{\nu}$ to infinity. . Repeating the operation above for sufficiently many times in
both $x^{\mu}$- and $x^{\nu}$- directions, due to the periodic boundary conditions the rectangle finally
vanishes away, yielding
$\displaystyle\langle(1-\mathcal{F}^{[0]}[\mathcal{V}])W_{R}(C)\rangle$
$\displaystyle\leq\left\{1-\langle\mathcal{F}^{[0]}[\mathcal{V}]\rangle\right\}^{1/2^{p+q}}$
(40)
$\displaystyle=\left\{1-\langle\mathcal{F}^{[0]}[\mathcal{V}]\rangle\right\}^{l_{\mu}l_{\nu}/L_{\mu}L_{\nu}}=\left\{1-\langle\mathcal{F}^{[0]}[\mathcal{V}]\rangle\right\}^{A_{C}/L_{\mu}L_{\nu}}.$
(41)
$\langle\mathcal{F}^{[\pm N(R)]}[\mathcal{V}^{\prime}]W_{R}(C)\rangle\leq\langle\mathcal{F}^{[\pm N(R)]}[\mathcal{V}^{\prime}]\rangle^{A_{C}/L_{\mu}L_{\nu}}$ can be shown in a similar way,
hence ( 26 ) is proved.
( 27 ) is a consequence of ( 26 ) and $\langle\mathcal{F}^{[N(R)]}[\mathcal{V}]\rangle\leq 1-\langle\mathcal{F}^{[0]}[\mathcal{V}]\rangle$.
∎
The message of ( 28 ) is that the exponential decay of the vortex free energy, i.e.
$\langle\mathcal{O}^{[k]}[\mathcal{V}]\rangle\equiv{\mathrm{e}}^{-F_{v}^{[k]}}=1-O({\mathrm{e}}^{-\rho L_{\mu}L_{\nu}})$ for every $k$ ,
is a sufficient condition for the area law of the Wilson loop to hold . The area law does not hold, or is
at least difficult to prove, if not all of the $\langle\mathcal{O}\rangle$’s converge to 1.
Several comments are in order. Firstly, suppose that
the action in ( 2 ) is in the adjoint representation.
Then $\langle\mathcal{O}^{[k]}[\mathcal{V}]\rangle=1$ follows for any $k$, hence making $\langle W_{R}(C)\rangle$ with $N(R)\not=0$
vanish identically for arbitrary finite volume (see ( 28 )). This is to be anticipated;
since the adjoint Wilson action is invariant under
the local transformation $U\to zU$ $(z\in Z_{N})$, which cannot break spontaneously according to the
Elitzur’s theorem, and since $W_{R}(C)$ with $N(R)\not=0$ transforms nontrivially under this transformation,
its expectation value must vanish.
Secondly, there are a lot more varieties of inequalities available other than ( 26 ).
Assume $N=6$ for instance. From ( 13 ) we have
$\big\langle(\mathcal{F}^{[1]}[\mathcal{V}]+\mathcal{F}^{[2]}[\mathcal{V}])(\mathcal{F}^{[1]}[\mathcal{V}^{\prime}]+\mathcal{F}^{[2]}[\mathcal{V}^{\prime}])\big\rangle=\langle\mathcal{F}^{[1]}[\mathcal{V}]+\mathcal{F}^{[2]}[\mathcal{V}]\rangle$ and
$\big\langle(\mathcal{F}^{[3]}[\mathcal{V}]+\mathcal{F}^{[4]}[\mathcal{V}]+\mathcal{F}^{[5]}[\mathcal{V}])(\mathcal{F}^{[3]}[\mathcal{V}^{\prime}]+\mathcal{F}^{[4]}[\mathcal{V}^{\prime}]+\mathcal{F}^{[5]}[\mathcal{V}^{\prime}])\big\rangle=\langle\mathcal{F}^{[3]}[\mathcal{V}]+\mathcal{F}^{[4]}[\mathcal{V}]+\mathcal{F}^{[5]}[\mathcal{V}]\rangle$, hence by
modifying the above proof one can straightforwardly show
$|\langle W_{R}(C)\rangle|\leq\langle\mathcal{F}^{[N(R)]}\rangle^{A_{C}/L_{\mu}L_{\nu}}+\left\{\langle\mathcal{F}^{[1]}+\mathcal{F}^{[2]}\rangle\right\}^{A_{C}/L_{\mu}L_{\nu}}+\left\{\langle\mathcal{F}^{[3]}+\mathcal{F}^{[4]}+\mathcal{F}^{[5]}\rangle\right\}^{A_{C}/L_{\mu}L_{\nu}}.$
(42)
However ( 42 ) and all of its cousins are weaker than ( 26 ) with $N=6$, which can be understood by
the elementary inequality $(\sum_{i}x_{i})^{\alpha}<\sum_{i}(x_{i})^{\alpha}$ for $0<\alpha<1$ and $0<x_{i}$.
Note that one cannot derive the area law from ( 26 ) when $N(R)=0$, as can be seen from
$\Big[{\rm{r.h.s.}}\ {\rm{of}}\ (\ref{N})\Big]\geq\langle\mathcal{F}^{[0]}[\mathcal{V}]\rangle^{A_{C}/L_{\mu}L_{\nu}}\geq\Big(\displaystyle\frac{\,1\,^{\mathstrut}}{
[... 4506 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-30T23:55:56

````
query:
Borgs Seiler 1983 "Lattice Yang-Mills theory at nonzero temperature and the confinement problem" string of inequalities Wilson Polyakov 't Hooft string tension equality electric flux free energy

mode:
standard
````

### TOOL RESULT  2026-12-30T23:56:00

````
Web search results for query: "Borgs Seiler 1983 "Lattice Yang-Mills theory at nonzero temperature and the confinement problem" string of inequalities Wilson Polyakov 't Hooft string tension equality electric flux free energy"

Links: [{"title":"projecteuclid.org","url":"https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-91/issue-3/Lattice-Yang-Mills-theory-at-nonzero-temperature-and-the-confinement/cmp/1103940613.full"},{"title":"Lattice Yang-Mills Theory at Nonzero Temperature and the Confinement Problem","url":"https://www.microsoft.com/en-us/research/?p=318611"},{"title":"Lattice Yang-Mills Theory at Nonzero Temperature and the Confinement Problem","url":"https://www.microsoft.com/en-us/research/publication/lattice-yang-mills-theory-nonzero-temperature-confinement-problem/"},{"title":"Lattice Yang-Mills theory at nonzero temperature and the confinement problem","url":"https://scilit.com/publications/041970a890ad57ede46e093a558e58c5"},{"title":"www.microsoft.com","url":"https://www.microsoft.com/en-us/research/wp-json/wp/v2/msr-research-item/318611"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/BF01206134"},{"title":"bibsonomy.org","url":"https://bibsonomy.org/bibtex/2c6b09de4024b2e63771033e26c045315/gber"},{"title":"www.unige.ch","url":"https://www.unige.ch/~knowles/diploma.pdf"},{"title":"link.springer.com","url":"https://link.springer.com/article/10.1007/BF01225259"},{"title":"core.ac.uk","url":"https://core.ac.uk/download/15988723.pdf"}]

The search confirmed the paper's basic bibliographic details but did not surface the specific inequality chain you asked about.

- **Publication:** Borgs and Seiler's paper appeared in Communications in Mathematical Physics, 91(3), 329-380 (1983).
- **Scope:** According to the Microsoft Research listing, the paper uses the close connection between finite temperature Yang-Mills models and spin models to bound the critical coupling above which confinement occurs.
- **Infrared bounds:** The same listing notes the approach yields infrared bounds that give a lower bound on that critical coupling, which shows a weak-coupling regime without confinement at nonzero temperature (sentence 2-3, truncated in the source).
- **Related work:** A companion paper by the same authors, on the deconfinement of quarks at high temperature, is A rigorous proof in Nuclear Physics B (vol. 215, 1983). The bibliographic record gives only the title and abstract-level description, not the argument.

**Gap:** None of the results contained the Wilson/Polyakov/'t Hooft string tension chain, the electric-flux or free-energy equalities, or the proof details. I can't confirm how the inequalities in that paper are stated. To get them, read the full text via the Springer DOI (10.1007/bf01208780) or the Project Euclid page, or check a secondary review of finite-temperature confinement bounds.


````

### TOOL CALL Bash  2026-12-30T23:56:42

````
command:
cd /WORK/PC-8100231
cp out/proof.md t/before.md; python3 -I t/p/asm.py >/dev/null; cmp out/proof.md t/before.md && echo same
cat > t/fix.py <<'E'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('t/p/s7.md',[("With $\\Lambda$","With $\\Lambda$")] if False else [
("Put $E^\\infty(q)=-\\log\\|T|_{\\mathcal H_q}\\|$ (and $\\infty$ if $\\mathcal H_q=0$). For a finite slice this is $E(q)$.",
 "Put $E^\\infty(q)=-\\log\\|T|_{\\mathcal H_q}\\|$ (and $\\infty$ if $\\mathcal H_q=0$). For a finite slice this is $E(q)$.\n\n*Dependence on the ultrafilter.* For a limit state $\\mathcal H$ and $E^\\infty(q)$ are defined with the chosen ultrafilter, and we do not claim that $E^\\infty(q)$ is the same for all choices. The expectations of loops, and so $V_\\rho$ and $\\sigma(c)$, depend on the limit state only. All statements that contain $E^\\infty$ (Theorem 2(b), Theorem 3(c), Lemma 14) hold for every choice of the ultrafilter.")])
ed('t/p/s10.md',[
("## 11. Static tension and flux: proof of Theorem 4\n",
 "## 11. Static tension and flux: proof of Theorem 4\n\n**What is known.** Part (a) is known in substance. T. Kanazawa (arXiv:0808.3442, Theorem 2, after Tomboulis and Yaffe) bounds the Wilson loop of every irrep of $SU(N)$ by flux quantities of a periodic box that depend on the N-ality only, with the exponent area of the loop over area of the section. His closing note says that C. Borgs and E. Seiler (Commun. Math. Phys. 91 (1983) 329, Lemma II.8) had a very similar result for the Polyakov loop correlator, and that it already implies that 't Hooft's string tension is at most Wilson's. So the inequality $\\sigma(c)\\ge\\limsup_ne_n(c)/N_n$ is not new in substance. Part (a) is a transfer matrix form of it. It differs in the group (every compact connected $G$ with (W) and (P)), in the infinite time extent and in the additive constant $C$. Part (b), the equality of the flux, static and plain loop tensions at a fixed cross section and at every coupling, was not found in the literature. The same paper of Kanazawa reports that at strong coupling Münster obtained the equality of the vortex tension and Wilson's tension to all orders of the expansion. The full text of Borgs and Seiler was not available to us, only its abstract, which announces inequalities between the string tensions of Wilson, Polyakov and 't Hooft.\n"),
("By Section 6 $\\varepsilon_m(c)\\ge0$.","By Section 6 $\\varepsilon_m(c)\\ge0$. Complex conjugation commutes with $T$ and replaces all charges by their duals, so $\\varepsilon_m(-c)=\\varepsilon_m(c)$."),
])
ed('t/p/s1.md',[("**Theorem 4 (static tension and flux tension).** (a) Let","**Theorem 4 (static tension and flux tension).** Part (a) is a transfer matrix form of a known inequality (see Section 11). Part (b) is the new part.\n\n(a) Let")])
ed('out/README.md',[
("No tension is proved to be positive here, and nothing is special to weak coupling.","No tension is proved to be positive here, and nothing is special to weak coupling. So the observable of the block gets no new bound."),
("4. **Electric flux (Theorem 4).** <W_rho","4. **Electric flux (Theorem 4).** Part (a), known in substance: <W_rho"),
("So sigma(c) >= limsup e_n(c)/N_n. For a fixed cross section, semisimple G,","So sigma(c) >= limsup e_n(c)/N_n. This is a transfer matrix form of an inequality of Kanazawa (after Tomboulis and Yaffe, and Borgs and Seiler for Polyakov loops). It differs only in the class of groups, the infinite time extent and the additive constant C. Part (b), the new part: for a fixed cross section, semisimple G,"),
("- L. Eriksson, Zenodo 25744995 v2: for class zero in SU(N) the static potential is bounded. New here: the comparison inside every nonzero class, and plain loops.",
 "- L. Eriksson, Zenodo 25744995 v2 (unrefereed): for class zero in SU(N) the static potential is bounded. The abstract already has the reflection step: the full-sector potential, defined by Polyakov loop trace identities, is at most twice the energy of one screened charge. So the factor two by reflection is not new for class zero. New in Theorem 2 are the plain loop without decoration (through Proposition 4, the density of words) and the nonzero classes. New in Theorem 1 is the comparison inside every nonzero class."),
("This is one-sided. It does not give equality of tensions.",
 "This is one-sided. It does not give equality of tensions. Theorem 4(a) is a form of it. The paper also reports that at strong coupling Münster found the vortex tension equal to Wilson's tension to all orders of the expansion.\n- C. Borgs and E. Seiler, Commun. Math. Phys. 91 (1983) 329: inequalities between the string tensions of Wilson, Polyakov and 't Hooft (abstract). According to arXiv:0808.3442 they imply that 't Hooft's tension is at most Wilson's. We could read only the abstract. The equalities of Theorems 3(c) and 4(b) were not found there or elsewhere, but without the full text some doubt about their novelty remains. The equality across the irreps of one class (Theorem 3) is not concerned according to these descriptions."),
("It needs numpy, scipy and mpmath, takes","It needs numpy, scipy and mpmath in the site-packages of the interpreter itself. With the option `-I` Python ignores packages in the user directory and in PYTHONPATH, so an interpreter without its own mpmath stops at the import. It was run with Python 3.12.9, numpy 2.3.4, scipy 1.16.3 and mpmath 1.4.1. It takes"),
])
ed('out/sources.md',[
("abstract, Theorem 2.2 and its proof: bounded static potential for zero N-ality in SU(N). Closest earlier result.","abstract, Theorem 2.2 and its proof: bounded static potential for zero N-ality in SU(N), by a reflection step (potential at most twice the energy of one screened charge, for the spectral potential from Polyakov loops). Closest earlier result."),
("Theorem 2 and closing note: one-sided bound for Wilson loops that depends on the N-ality only.","Theorem 2, the remarks after it and the closing note: one-sided bound for Wilson loops that depends on the N-ality only (Theorem 4(a) is a form of it), the credit to Borgs and Seiler, and the report on the strong coupling equality of Münster (whose paper was not opened)."),
("abstract only. Kanazawa credits this paper with a result very similar to his Theorem 2 for Polyakov loops. The full text could not be obtained.","abstract only: a string of inequalities between the string tensions of Wilson, Polyakov and 't Hooft. Kanazawa credits this paper with a result very similar to his Theorem 2 for Polyakov loops, which implies that 't Hooft's tension is at most Wilson's. The full text could not be obtained."),
])
r=json.load(open('out/summary.json'))
a="On tori of even length $N$ the electric flux energy $e(c)$ gives $\\langle W_\\rho(R,T)\\rangle\\le e^{-(RT/N)(e(c)-C)}$, and for a fixed cross section and semisimple groups flux, static and loop tensions are equal."
assert a in r['result']
r['result']=r['result'].replace(a,"For semisimple groups and a fixed cross section of the slice the electric flux, static and plain loop tensions are equal, while the one-sided flux bound for large tori that is also proved is a form of a known inequality (Kanazawa, Borgs and Seiler).")
def note(start,new):
    k=[i for i,n in enumerate(r['notes']) if n.startswith(start)]; assert len(k)==1; r['notes'][k[0]]=new
note("Closest earlier result","Closest earlier result: Eriksson, Zenodo 25744995 v2 (unrefereed), bounded static potential for zero N-ality in SU(N). It already has the reflection step (potential at most twice the energy of one screened charge) for the spectral potential from Polyakov loops. New here: plain loops without decoration (density of words, Proposition 4), and every nonzero class.")
note("Classical one-sided","Theorem 4(a) is known in substance: Kanazawa, arXiv:0808.3442, Theorem 2 (after Tomboulis and Yaffe), bounds loops of every irrep by flux quantities that depend on the N-ality only, and credits Borgs and Seiler (Commun. Math. Phys. 91 (1983) 329) with a similar result that implies 't Hooft's tension is at most Wilson's. New in Theorem 4 is part (b), equality at a fixed cross section at every coupling.")
r['notes'].insert(6,"Caveat on novelty: Borgs and Seiler (1983) was read in abstract only (inequalities between the Wilson, Polyakov and 't Hooft tensions). The equalities of Theorems 3(c) and 4(b) were not found there or elsewhere, but the full text was not available.")
r['notes'].append("The static energy in a limit state is defined with a chosen ultrafilter. The statements hold for every choice, and loop rates and tensions depend on the limit state only.")
r['notes'].append("verify.py needs numpy, scipy and mpmath in the site-packages of the interpreter itself, because python3 -I ignores user packages.")
r['sources']=[l[2:].strip() for l in open('out/sources.md') if l.startswith('- ')]
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I t/fix.py && python3 -I t/p/asm.py | tail -1; diff t/before.md out/proof.md | grep -c '^>'
date -u; (cd out && time python3 -I verify.py > ../t/rev_out.txt 2>&1; echo exit $?); diff t/rev_out.txt out/check_output.txt && echo identical; cp t/rev_out.txt out/check_output.txt; grep -c '^CLAIM .: PASS' out/check_output.txt

description:
Apply all report fixes, rebuild the proof and rerun the checker
````

### TOOL RESULT  2026-12-30T23:57:36

````
same
semicolons 0 []
8
Wed Dec 30 23:56:42 UTC 2026

real	0m54.237s
user	0m51.523s
sys	0m2.646s
exit 0
identical
6
````

### TOOL CALL Bash  2026-12-30T23:57:47

````
command:
cd /WORK/PC-8100231
cat >> out/log.md <<E
- 2026-12-30T23:55Z Report of an independent reader received: no fatal problem, five points of text to fix, and a list of parts that the reader did not recompute.
- 2026-12-30T23:56Z Kanazawa, arXiv:0808.3442, Theorem 2, the remarks after it and the closing note read again. Theorem 4(a) is now marked as known in substance, with (b) as the new part (README, proof.md Sections 1 and 11, summary.json). The same paper reports a strong coupling equality of Münster, which is now mentioned too.
- 2026-12-30T23:56Z Eriksson's reflection step for class zero is credited, and the caveat on Borgs and Seiler (abstract only) is stated in README and summary.json. Another web search for the full text found only bibliographic pages. Dependence of the limit energies on the ultrafilter stated in Section 7. Requirements of the program stated in README.
- 2026-12-30T23:56Z Parts not recomputed by the reader read again: Lemmas 4 and 5, Theorem 1(b), Section 11(b), Proposition 1, the static part of Proposition 2, and the interval code for Lemma 3 (directions of all comparisons, tail bound). No error found. One sentence added in Section 11(b): the segment energies for c and -c are equal. No theorem was changed.
- $(date -u +%Y-%m-%dT%H:%MZ) Public issue search repeated, no new post on this statement. verify.py run again, exit code 0, all six claims pass, output identical to the saved one. Deliverables updated.
E
cat >> notes.md <<'E'

## Revision after notes_review.md
Points 1 to 5 fixed in README, proof.md (Sections 1, 7, 11), summary.json, sources.md. Point 6: README now says the block's observable gets no new bound. Point 7: uncovered parts reread, no error, one sentence added in 11(b). Münster strong-coupling equality (via Kanazawa) added as context for 4(b).
E
python3 -I - <<'E'
import json,re
r=json.load(open('out/summary.json')); t=r['result']
print(r['setup field'],r['claim'],len(r['title']),len(re.findall(r'\.(?:\s|$)',t)),r'\,' in t, '\\\\' in t, '$$' in t); print(t[-420:])
E
grep -n ';' out/*.md out/summary.json | head -3; grep -rniE "notes_review\.md|notes_plan\.md|notes_statement\.md|notes_literature\.md|list_issues\.py|[setup file]|earlier_work|user|other-env|PC-8[12]" out | cut -c1-120 | head -5
grep -n "Dependence on the ultrafilter\|What is known\|known inequality" out/proof.md | cut -c1-110; sed -n 14,24p out/README.md | cut -c1-420

description:
Update the log and notes and run final consistency checks
````

### TOOL RESULT  2026-12-30T23:57:48

````
[setup value] partial result 104 8 False False False
differ by at most a constant per changed site, uniformly in volume and distance, and for semisimple groups also at every temperature. For semisimple groups and a fixed cross section of the slice the electric flux, static and plain loop tensions are equal, while the one-sided flux bound for large tori that is also proved is a form of a known inequality (Kanazawa, Borgs and Seiler). No tension is proved to be positive.
73:**Theorem 4 (static tension and flux tension).** Part (a) is a transfer matrix form of a known inequality (
275:*Dependence on the ultrafilter.* For a limit state $\mathcal H$ and $E^\infty(q)$ are defined with the cho
439:**What is known.** Part (a) is known in substance. T. Kanazawa (arXiv:0808.3442, Theorem 2, after Tombouli
4. **Electric flux (Theorem 4).** Part (a), known in substance: <W_rho(R,T)> <= exp(-(RT/N)(e(c) - C)) on tori of even length N, where e(c) is the energy of 't Hooft's electric flux of class c = [rho]. So sigma(c) >= limsup e_n(c)/N_n. This is a transfer matrix form of an inequality of Kanazawa (after Tomboulis and Yaffe, and Borgs and Seiler for Polyakov loops). It differs only in the class of groups, the infinite t
5. **An explicit constant (Theorem 5).** For SU(2), d = 3, b = 1 the static energies of spin 1/2 and spin 3/2 differ by at most 218.3 for each changed charge.
6. **Limits of the statements (Propositions 1 and 2).** In d = 2 the comparison fails linearly in the distance. In a chain where no plaquette joins the two sides of a site, static energies still compare but plain loops do not.

## Claims checked by `verify.py`

The theorems are proved in `proof.md`. The program tests the identities, inequalities and constants behind them. PASS means that these tests passed, not that the program proves the theorems.

- CLAIM 1 (for Theorem 1): the operator identity in an exact finite model, the site lemma for 9 root systems, small weights for 25 root systems, the weight bounds in interval arithmetic, the filling of cubes on random labellings.
- CLAIM 2 (for Theorem 2): in finite group models the words fill the whole charged sector (72 of 72, 128 of 128, 2592 of 2592 dimensions, exact modulo a prime), and E(2a) <= V(2a) <= 2E(a).
- CLAIM 3 (for Theorem 3): the derivative identity of Lemma 15 for SU(2), and concavity of -log W in time and space.
````

## ASSISTANT  2026-12-30T23:57:50

Done.
