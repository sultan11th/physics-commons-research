# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-141. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-29T01:14:53 to 2026-12-29T02:32:19.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-29T01:14:53

[Instruction text removed. It starts the work on PC-141 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-29T01:14:57

````
command:
cd /WORK/PC-8100049; date -u; ls -la . input out 2>/dev/null | head -50; wc *.md input/*; python3 -I /TOOLS/list_issues.py PC-8100049 | head -40; cat [agent-state path redacted] 2>/dev/null | head -30

description:
List folder, public issues and memory
````

### TOOL RESULT  2026-12-29T01:14:58

````
Tue Dec 29 01:14:57 UTC 2026
.:
total 144
drwxrwxr-x    6 user user  4096 Dec 29 01:14 .
drwxrwxr-x 1283 user user 57344 Dec 29 01:14 ..
-rw-rw-r--    1 user user 14613 Dec 29 00:59 notes_plan_review.md
-rw-rw-r--    1 user user 11650 Dec 29 00:59 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 29 00:59 dl
drwxrwxr-x    2 user user  4096 Dec 29 00:59 input
drwxrwxr-x    2 user user  4096 Dec 29 00:59 out
-rw-rw-r--    1 user user 11619 Dec 29 00:59 notes_plan.md
-rw-rw-r--    1 user user  3490 Dec 29 00:59 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 00:59 probe

input:
total 100
drwxrwxr-x 2 user user  4096 Dec 29 00:59 .
drwxrwxr-x 6 user user  4096 Dec 29 01:14 ..
-rw-rw-r-- 1 user user     2 Dec 29 00:59 accepted_results.json
-rw-rw-r-- 1 user user  4258 Dec 29 00:59 problem.json
-rw-rw-r-- 1 user user  5518 Dec 29 00:59 related_index.md
-rw-rw-r-- 1 user user 70346 Dec 29 00:59 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 29 00:59 .
drwxrwxr-x 6 user user 4096 Dec 29 01:14 ..
   106   2312  14613 notes_plan_review.md
    85   1947  11650 notes_statement.md
    89   1928  11619 notes_plan.md
    37    521   3490 notes_literature.md
     0      1      2 input/accepted_results.json
    11    447   4258 input/problem.json
    14    641   5518 input/related_index.md
    78   7278  70346 input/related_issues.json
   577  17474 136045 total
0 issue(s) name PC-8100049
````

### TOOL CALL Bash  2026-12-29T01:14:58

````
command:
cd /WORK/PC-8100049; head -c 14000 notes_plan.md

description:
Read the plan
````

### TOOL RESULT  2026-12-29T01:14:58

````
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan is in `notes_plan_review.md`: read it first, follow its advice for the session,
> and answer its most serious objection in the deliverables.
> For the public issue search use the parent number PC-141 and look for YM-D8 in the titles. Several people post on this collection every day.

## Main target (complete statement)

The original target (one number at one kinematic point) is no longer the main target. Its parts (a) to (c) are now proved by exact arithmetic in about 2 seconds, and its open part (d) follows from a general lemma. The main target is the general statement, with the number as its worked example.

Setting. G compact simple, D = 4 + 2z = 4 - 2 eps, Landau gauge, log-density signs of the November assessment. Source = the pinned Lean code OpenAI-YM-20261104, commit c1bb5a55. Source lines are P(k)/k^2 (1 - H(rho^2 k^2)) with H(u) = (1+u)e^{-u}, and ghost lines have the same factor. "Before X" means before the field and coupling conversion into scheme X.

**Theorem A (continuation, every loop closure, every loop order).** Fix all edge scales. Let the integrand of one closure be a finite sum of (polynomial in z) x (tensor polynomial in the loop momentum q and the external data) x exp(-A|q|^2 + linear + external), A > 0. For every sector m and every external list in sector m, the source operation `closeG` (split radial integral, m+1 chopping derivatives, `innerTrace` with `yeast`, factors `gage` and `feeD`) equals the conventional integral (2 pi)^{-D} int d^Dq with vector trace D, for all Re z > -1. The result is again in the same class, so the statement iterates through nested closures. It covers gluon lines, because the source shell is 2 rho^4 (q^2 delta - q q) e^{-rho^2 q^2}, a polynomial times a Gaussian.

**Theorem B (one loop, every arity).** For every G, every N >= 2, all colours and polarizations, and all Euclidean momenta for which no proper partial sum vanishes, the renormalized one-loop unmarked amputated connected kernel of the source (sum over all scale-ordered histories, pole subtraction at fixed rho, then rho -> infinity) exists and equals the conventional Landau-gauge MS-bar one-loop kernel at log mass y = log mu + (gamma_E - log 4 pi)/2. The error at finite rho is O(rho^-2), locally uniform in the momenta. Reducible terms are included. This is before X.

**Theorem C (complete four-gluon entry).** At (p,p,p,-3p), every leg with the same colour h and the same unit e, e.p = 0, coupling and momentum delta stripped, the full kernel (gluon boxes, triangles, bubbles, ghost boxes) is tr(F_h^4)/(64 pi^2) times
- c_tot = -903/40 + 202 log 2 - (18873/160) log 3 = -12.14745530209876128...
- gluon part 3 log(mu^2/p^2) - 107/8 + (1042/5) log 2 - (20817/160) log 3, ghost part -3 log(mu^2/p^2) - 46/5 - (32/5) log 2 + (243/20) log 3.
- The total has no pole, does not depend on mu, and is the same for vector trace 4 or D.
- At finite rho the value is c_tot - 36/(rho|p|)^2 + O((rho|p|)^-4).
- Second point (p,2p,p,-4p): c_tot = -9146/405 - (497414/1215) log 2 + (811/3) log 3 = -9.36165629346556992..., infrared coefficient -68/3.

**Stretch, Theorem D (all orders at fixed rho).** At 
[... 7618 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:58

````
command:
cd /WORK/PC-8100049; head -c 16000 notes_statement.md

description:
Read the brief
````

### TOOL RESULT  2026-12-29T01:14:58

````
# Brief for the worker: YM-D8, one-loop identification

## 1. Definitions and normalizations

- D = 4 + 2z = 4 - 2 eps. MS-bar measure mu_DR^{2 eps} d^Dk/(2 pi)^D, mu_DR^2 = e^{gamma_E} mu^2/(4 pi). Source log mass y = log mu + (gamma_E - log 4 pi)/2.
- Weight e^{-S}, kernels are log-density (sign opposite to the effective action). V_3 = -(g/2) int F_0 Q, V_4 = -(g^2/4) int Q^2, ghost -g int (d_mu cbar) f A_mu c.
- Lines: gluon P(k)/k^2 with P = delta - k k/k^2, ghost 1/k^2. At infrared length rho = e^s multiply each by 1 - H(rho^2 k^2), H(u) = (1+u)e^{-u}.
- Shell: d/ds [1 - H(e^{2s} k^2)] = 2u^2 e^{-u}, u = rho^2 k^2. So d/ds of the gluon line is 2 rho^4 (k^2 delta - k k) e^{-rho^2 k^2}, a polynomial times a Gaussian. Likewise the ghost line 2 rho^4 k^2 e^{-rho^2 k^2}.
- Sector m of the source = real momenta in 4 + 2m axes, used only to test external data.

## 2. Source definitions (commit c1bb5a5566b2bad9d593980d470439f815895317, folder lean/YM/MS, local copy dl/lean)

| Object | File | Content |
|---|---|---|
| innerTrace | ScaleForest/Glue.lean:65 | trace over sector axes + 2(z-m) yeast |
| yeast | Arts/Tall.lean | contribution of one new axis |
| loopCarpet, closeG | ScaleForest/Glue.lean, 80 for closeG | integral over sector m, extra radius r on a new axis, weight r^{2z+1}, m+1 choppings |
| closeG_integer | ScaleForest/Glue.lean:143 | equals the ordinary integral at integer z = n >= m |
| gage m | Arc/Pumps.lean:11 | 2 pi^{-m} (-1/2)^{m+1} |
| chop | Arc/Leaves.lean:13 | f -> int_0^1 f_rr(t r) dt = f_r(r)/r for f even in r |
| feeD z | Train/MeasureD.lean | (2 pi)^{-4} exp(z(log pi - 2 log 2 pi))/Gamma(z+1) |
| tenorK z y | Train/MeasureD.lean | weight z 1 y * feeD z, the mass factor e^{-2zy} (read off closeG_integer) |
| GraphSum, instructions, sew | ScaleForest/Ordered.lean:70, 105 | vertex, loop, bridge, then scale integral and counterterm |
| scaleIntegral, regulated | ScaleForest/UV.lean:56, 63 | continued integral from -infinity to 0 in s |
| counterterm, Mint | ScaleForest/Sew.lean:238, Pearl/Ivy.lean:30 | minus the pole part, pure negative powers of z |
| bulks, hist_program | ScaleForest/AllHistories.lean:54, 72 | all histories, and their recursion |
| halfP_components, propagator | ScaleForest/HeatScale.lean | integrated shell = half of P/k^2 (1 - H) |
| oneLoopFinite | ScaleForest/PageOne.lean:51 | finite value of a one-loop integration |
| B_1, B_2, chi | Motif/Receipt.lean | classical cubic part (with ghost sources) and quartic part |

`Flats` is indexed by the number of explicit loops, so the one-loop part is a definite component. At coupling order n with N legs the loop number is (n + 2 - N)/2. `Dock.program` is defined in lean/YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean:17 as one half of the sum over ordered pairs (i,j), i + j = n, both below n, of `drive0` = `TreeN (A0 G 0)`, the bridge with the unit-length shell. `step0` in lean/YM/MS/Dock/Make.lean:26 is `CycleN (A0 G 0)`, the self-closure with the same shell. `Vibe/Dart.lean` (`grow_host`) uses their sum `program G n X + step0 G (X n)` as the force. This is the Polchinski equation at coupling order n. `platform` is the version with one marked insertion.

## 3. Lemmas with proofs

**Lemma 1 (one closure).** Let g(r) = r^{2j} e^{-A r^2}, A > 0, and chop = (1/r) d/dr. For Re z > -1,

feeD(z) gage(m) int_0^infty r^{2z+1} chop^{m+1} g dr = (2 pi)^{-4-2z} pi^{z-m} (z-m)_j A^{-(z-m)-j},

where (a)_j is the Pochhammer symbol. The right side is (2 pi)^{-D} times the Gaussian moment int d^{2(z-m)}y |y|^{2j} e^{-A|y|^2}.

Proof. Take Re z > m. Integrate by parts m+1 times. Each step uses int r^{2w+1} (1/r) f' dr = -2w int r^{2w-1} f dr with vanishing boundary terms. The product is (-2)^{m+1} z(z-1)...(z-m) int r^{2z-2m-1} g dr = (-2)^{m+1} [Gamma(z+1)/Gamma(z-m)] (1/2) Gamma(z-m+j) A^{-(z-m)-j}. Multiply by gage: (-2)^{m+1}(-1/2)^{m+1} = 1 and 2 x 1/2 = 1, which leaves pi^{-m} Gamma(z+1) (z-m)_j A^{-(z-m)-j}. Multiply by feeD: Gamma(z+1) cancel
[... 7649 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:14:59

````
command:
cd /WORK/PC-8100049; head -c 14000 notes_literature.md

description:
Read the prior-work notes
````

### TOOL RESULT  2026-12-29T01:14:59

````
[setup line removed]
Two independent searches of 29 December 2026. The second one is in `notes_plan_review.md`, section Novelty, and corrects the first.

# Prior work

## Searched

- Blocks file: bodies of all 11 posts on YM-D8 and YM-D12, for gluon loops, four-gluon, every arity, scale order, innerTrace, yeast.
- Public issue list for PC-141 on 29 December, 00:09 UTC. The listing is capped at 50 issues, so an older post could be missed. No post on YM-D8 or YM-D12 after 26 December in it. The GitHub search for "YM-D8" after 26 December returned 0 items. Pull request #12254 (28 December) names YM-D12 only for a replay of #4807.
- Nine web searches: flow equations and minimal subtraction (three wordings), four-gluon vertex at (p,p,p,-3p), Yang-Mills flow equations and infrared limits, uniqueness of dimensional regularization, scale-ordered identification in 2026 (extended mode), infrared rearrangement, one-loop effective action in an abelian background.
- Papers opened through the cache: 2403.17056, 1407.3677, 1704.06799, 2402.16071 (searched by keyword), hep-th/0612294, 2202.03294, hep-ph/9605348 (abstracts and headings). 1703.03776 could not be opened here.

## Known, must not be claimed as new

- Ghost box at (p,p,p,-3p) and its Lean proof: assessment, #4275, #4435, #4807. General collinear and noncollinear ghost box: #7318, #4998, #9166.
- Gluon bubble 25/12 and 89/36, two-point sum 13/6 and 97/36, and the Lean equality for the submitted bubble: assessment.
- The radial formula for the ghost box at sector 0 (assessment, equation for (z)_j A^{-z-j}). Lemma 1 extends it to every sector m, gives the source constants, and adds the vector trace. Credit the assessment.
- Agreement of closeG with ordinary integrals at integer parameters: `closeG_integer` in the source.
- Dimensional regularization is fixed by its values on Gaussians (Wilson, Collins chapter 4). Seen only in search results, not opened. Open it before citing.
- Collinear one-loop vertices reduce to bubbles: 2403.17056 appendix A (massive model, SU(3), analytic expressions for any collinear configuration). Its supplementary notebook was not opened. The massless limit of its symmetric form factor should contain c_tot. Compare before release and cite it for the method.
- At (p,p,p,-3p) only the tree tensor and one symmetric tensor appear: 1407.3677 and 2403.17056.
- Minimal-subtraction counterterms do not depend on masses, infrared rearrangement: standard.
- Renormalizability of SU(2) Yang-Mills by flow equations with infrared bounds at nonexceptional momenta: 1704.06799. It avoids dimensional regularization on purpose.
- Conjectured equivalence of a Polchinski-type scheme with MS for phi^4: hep-th/0612294. Flow equation with dimensional regularization for scalars: 2202.03294.

## Not found

- A proof that the submitted continuation rule equals D-dimensional integration for non-integer z and general integrands.
- An identification of all one-loop kernels of the submitted reference with MS-bar.
- The massless closed form c_tot, or any complete (gluon plus ghost) four-leg comparison on the Commons.

The search was moderate (nine queries). "Not found" is not proof of absence.

## New in one sentence

The submitted non-integer-dimension rule is shown to be ordinary dimensional integration for every loop closure, so all one-loop Landau-gauge kernels of the submitted reference equal MS-bar before scheme X, with the complete four-gluon value as the first example that includes gluon loops.
DONE
````

### TOOL CALL Bash  2026-12-29T01:15:01

````
command:
cd /WORK/PC-8100049; cat notes_plan_review.md

description:
Read the independent review of the plan
````

### TOOL RESULT  2026-12-29T01:15:01

````
[setup line removed]

# Attack on the plan for YM-D8 (one-loop identification, four-gluon entry)

Written 29 December 2026, 00:29 to 00:43 UTC (from `date -u`). My own code is in `work/` (c4.py, kap.py, lem1.py), logs in `runs/`. Downloads are in `dl/` and were only read.

## Most serious objection

Everything that ties the result to the submitted reference passes through one unproved step, Lemma 2 (history sum of the source = Wick expansion in dimension D with cut-off lines).

- Theorem C is computed on the conventional side only. No script evaluates the source's own rules (scale-ordered histories, `scaleIntegral` with `belowCut`, `closeG`) for a gluon loop. The "end-to-end" test ddim2 uses Feynman rules with cut-off lines and trace D. That tests Lemma 3 and the arithmetic, not the dictionary.
- So if Lemma 2 is not nailed down, Theorem C is a conventional number whose nearest prior is the massless limit of the collinear reduction in arXiv:2403.17056 App. A, and Theorem A is a short extension of the assessment's sector-0 radial formula and of `closeG_integer`. That package looks like #4275.
- The plan itself admits the trace through `spiraling`, `allBridges`, `Dock.program` and `step0` was not done (60 to 75 minutes are budgeted for it). The source is machine-written with opaque names, and Lean cannot be built in the session. I rate this step as likely true but with a real chance of taking far longer than planned.
- The checker cannot run a paper dictionary. The precedent is mild: #4998 got B with the limit "the map from the full Lean tensor/continuation evaluator to the expanded scalar-antighost rules remains a written proof (honestly disclosed)". So an honest written map can still get B, but it will not get more.

Second objection, smaller. Theorem A is true but thin. The assessment already has the radial formula at sector 0 for j = 0..4, the group's Lean checks (`GluonLoopRadial.lean`, `GluonLoopContinuation.lean`, `GluonLoopYeast.lean`) already do radial integral, chop and yeast for the gluon bubble at `SectorP 0`, and `GluonPolarizationAudit.lean` proves innerTrace = 4 + 2z in every sector. The plan cites only `acceptance` and `closeG_integer`. A strict checker will name these files. The new part is "every sector m, every Gaussian integrand, nested".

Third objection, scope. The block asks for scheme-X coefficients of gauge-invariant operators. This is a component check before X. The plan says so. It must stay in the title.

I did not find an error in any stated number, a rival post, or an earlier proof.

## Check of the statement (what I recomputed)

All with my own code, written from the formulas in the brief, no test scripts were available or used.

1. Theorem C, first point (p,p,p,-3p). Method: -(1/2) Tr log of the transverse gluon operator plus Tr log of the ghost operator, expanded to fourth order, 21 gluon traces and 6 ghost traces, exact polynomial traces (3 x 3 block plus D_s - 3 scalar copies), exact angular averages in D - 1 dimensions, reduction to two-denominator Gamma integrals by the relation sum c_i d_i = 1, evaluation at 14 values of eps with 90 digits and a Laurent fit. Results in units of tr(F_h^4)/(64 pi^2):
   - gluon part: pole coefficient 3.000..., finite -11.85945265383264405354.
   - ghost part: pole coefficient -3.000..., finite -0.28800264826611723. This equals -3 (46/15 + (32/15) log 2 - (81/20) log 3), the YM-D12 value. So the normalization is fixed by a known result.
   - total -12.14745530209876128. This matches c_tot = -903/40 + 202 log 2 - (18873/160) log 3 to all 19 printed digits.
   - No pole in the total. Trace 4 and trace D give the same gluon value to 22 digits.
2. Second point (p,2p,p,-4p): total 4 x (-2.713964264770417207818 + 0.3735501914040247281397) = -9.36165629346556992. Matches the plan.
3. Two legs (control of vertices and projectors
[... 10610 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:15:02

````
command:
cd /WORK/PC-8100049; cat input/problem.json; echo; cat input/related_index.md; cat setup_record.json; ls -la probe dl; du -sh dl; python3 -I /TOOLS/list_issues.py PC-141 | grep -n -i -E "D8|issue\(s\)" | head -40

description:
Read problem, index, and list probe files
````

### TOOL RESULT  2026-12-29T01:15:03

````
{
 "no": 8100049,
 "id": "PC-8100049",
 "title": "YM-D8: Identify the submitted perturbative reference with conventional MS-bar",
 "type": "block of a collection",
 "field": "Yang-Mills",
 "status": "open",
 "parent": "PC-141",
 "block": "YM-D8",
 "statement": "site_difficulty: research-level open\n\nstatement: For each admitted gauge group and the matched Wilson run of YM-D16, prove that the submitted graph coefficients $C^X_{n,k}$ and OPE coefficients equal those of independently defined conventional dimensional renormalization in Landau gauge, after the specified field and coupling conversion into scheme X, at every fixed order, arity, finite input and OPE output cutoff and separated shape. Use a consistent basis of renormalized composite operators and treat overlapping subtractions and evanescent terms.\n\nopen: Open: conventional all-orders coefficient and scale conversion, composite mixing, Ward and stress normalization, and contact terms. OpenAI's November manuscript claims agreement with MS-bar at every fixed order, in common field and coupling normalization; the group's AI-generated review defers full identification. Progress can be recorded by named observable and loop order: tree, one loop, two loops, higher. Examples are the separated connected two-point function of renormalized $\\operatorname{tr}F^2$ and one named finite OPE coefficient. Each entry states the power of the coupling at which each loop contributes, the first predicted nonzero correction, the operator basis and mixing, the Landau-gauge MS-bar convention and its conversion into X, the finite-order remainder, and whether contact terms are covered. The ghost and gluon bubbles are component checks, and the box equality of YM-D12 is still open.\n\nproved: YM-D16 supplies finite-order bounds relative to the submitted graph reference. The 25 November summary reports independent finite bubble comparisons. The projected four-leg evaluator in YM-D12 is a diagnostic of the reference; its equality would address one test within the comparison.\n\ncontributions_wanted: [\"Independent diagram comparison, including certified low-order coefficients and explicit scheme conversion\"]\n\ndepends_on: [\"YM-D16\", \"YM-A9\"]\n\nrefs: [{\"title\": \"OpenAI Yang–Mills: November assessment\", \"venue\": \"25 November 2026 AI-generated summary under human supervision, with limited human review\", \"year\": 2026, \"url\": \"https://raw.githubusercontent.com/yang-mills-group/submissions/main/docs/assessments/november-4-assessment.pdf\"}, {\"title\": \"OpenAI Yang–Mills construction and perturbative matching, November submission\", \"venue\": \"Lean source, commit c1bb5a5566b2bad9d593980d470439f815895317\", \"year\": 2026, \"url\": \"https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317\"}, {\"title\": \"Continuum Yang–Mills theory\", \"venue\": \"1,147-page natural-language manuscript received 15 November 2026; submitter-reported alignment with Lean\", \"year\": 2026, \"url\": \"https://github.com/yang-mills-group/OpenAI-informal-20261115\"}, {\"title\": \"Fourth Statement by the Shepherding Committee\", \"venue\": \"KITP, 25 November 2026\", \"year\": 2026, \"url\": \"https://www.kitp.ucsb.edu/sites/default/files/4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf\"}, {\"title\": \"All-order bounds for correlation functions of gauge-invariant operators in Yang-Mills theory\", \"venue\": \"Journal of Mathematical Physics 57, 122301; perturbative flow-equation comparison\", \"year\": 2016, \"url\": \"https://arxiv.org/pdf/1511.09425v2\"}, {\"title\": \"All-orders perturbative matching: November 4 Yang–Mills submission\", \"venue\": \"Initial working assessment, not group-approved, AI generated by GPT Astra under human supervision, 25 November 2026, p. 1, pinned revision\", \"year\": 2026, \"url\": \"https://raw.githubusercontent.com/yang-mills-group/submissions/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7/reviews/openai-20261104/doc
[... 7019 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:15:10

````
command:
cd /WORK/PC-8100049; mkdir -p dl/api out/src out/runs
UA="Mozilla/5.0 (compatible; generic-research-client)"
C=c1bb5a5566b2bad9d593980d470439f815895317
curl -sL -m 60 -A "$UA" "https://api.github.com/repos/yang-mills-group/OpenAI-YM-20261104/git/trees/$C?recursive=1" -o dl/api/tree1.json
curl -sL -m 60 -A "$UA" "https://api.github.com/repos/yang-mills-group/submissions/git/trees/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7?recursive=1" -o dl/api/tree2.json
curl -sL -m 60 -A "$UA" "https://api.github.com/repos/yang-mills-group/OpenAI-informal-20261115/git/trees/main?recursive=1" -o dl/api/tree3.json
ls -la dl/api
cat > probe/tree.py <<'E'
import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f)); t=d.get('tree',[]); print(f,len(t),d.get('truncated'),d.get('message'), sum(x.get('size',0) for x in t))
E
python3 -I probe/tree.py dl/api/*.json
python3 -I - <<'E'
import json
t=json.load(open('dl/api/tree1.json')).get('tree',[])
print([ (x['path'],x.get('size')) for x in t if '/MS/' in x['path'] and x['type']=='tree'][:60])
t=json.load(open('dl/api/tree3.json')).get('tree',[])
print([ (x['path'],x.get('size')) for x in t][:40])
E

description:
Fetch repository file listings for the pinned commits
````

### TOOL RESULT  2026-12-29T01:15:14

````
total 10676
drwxrwxr-x 2 user user     4096 Dec 29 01:15 .
drwxrwxr-x 3 user user     4096 Dec 29 01:15 ..
-rw-rw-r-- 1 user user 10813243 Dec 29 01:15 tree1.json
-rw-rw-r-- 1 user user   103257 Dec 29 01:15 tree2.json
-rw-rw-r-- 1 user user     1202 Dec 29 01:15 tree3.json
dl/api/tree1.json 39745 False None 227774387
dl/api/tree2.json 363 False None 22092492
dl/api/tree3.json 4 False None 9138946
[('lean/YM/MS/Alps', None), ('lean/YM/MS/Arc', None), ('lean/YM/MS/Arts', None), ('lean/YM/MS/Awning', None), ('lean/YM/MS/Bare', None), ('lean/YM/MS/Book', None), ('lean/YM/MS/Breeze', None), ('lean/YM/MS/City', None), ('lean/YM/MS/Class', None), ('lean/YM/MS/Color', None), ('lean/YM/MS/Cylinder', None), ('lean/YM/MS/Dial', None), ('lean/YM/MS/Dock', None), ('lean/YM/MS/Drops', None), ('lean/YM/MS/Echo', None), ('lean/YM/MS/Fiddle', None), ('lean/YM/MS/Fleet', None), ('lean/YM/MS/Garment', None), ('lean/YM/MS/Graphical', None), ('lean/YM/MS/Halo', None), ('lean/YM/MS/Heat', None), ('lean/YM/MS/Hem', None), ('lean/YM/MS/High', None), ('lean/YM/MS/Image', None), ('lean/YM/MS/Latch', None), ('lean/YM/MS/Lifting', None), ('lean/YM/MS/Local', None), ('lean/YM/MS/Mach', None), ('lean/YM/MS/Menus', None), ('lean/YM/MS/Milk', None), ('lean/YM/MS/Motif', None), ('lean/YM/MS/Orbit', None), ('lean/YM/MS/Osc', None), ('lean/YM/MS/Pearl', None), ('lean/YM/MS/Plum', None), ('lean/YM/MS/Port', None), ('lean/YM/MS/Puff', None), ('lean/YM/MS/Rake', None), ('lean/YM/MS/Rock', None), ('lean/YM/MS/ScaleForest', None), ('lean/YM/MS/Shine', None), ('lean/YM/MS/SpaceOut', None), ('lean/YM/MS/Swirl', None), ('lean/YM/MS/Theater', None), ('lean/YM/MS/Tide', None), ('lean/YM/MS/Tone', None), ('lean/YM/MS/Train', None), ('lean/YM/MS/Vane', None), ('lean/YM/MS/Vibe', None), ('lean/YM/MS/Vista', None), ('lean/YM/MS/Wilson', None), ('lean/YM/MS/Wind', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/Alps', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/Arc', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/Arts', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/Bare', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/Book', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/City', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/Class', None), ('lean/YangMills/WilsonProof/NativeSupport/YM/MS/Color', None)]
[('.gitattributes', 13), ('README.md', 1791), ('SHA256SUMS', 98), ('continuum-yang-mills-theory.pdf', 9137044)]
````

### TOOL CALL Bash  2026-12-29T01:15:20

````
command:
cd /WORK/PC-8100049; 
cat > probe/fetch.py <<'E'
import json,sys,os,re,urllib.request,concurrent.futures as cf
tree,repo,commit,dest,pat=sys.argv[1:6]
t=[x for x in json.load(open(tree))['tree'] if x['type']=='blob' and re.search(pat,x['path'])]
print(len(t),sum(x['size'] for x in t))
if len(sys.argv)>6: sys.exit()
def g(x):
    p=os.path.join(dest,x['path'])
    if os.path.exists(p): return 0
    os.makedirs(os.path.dirname(p),exist_ok=True)
    r=urllib.request.Request(f'https://raw.githubusercontent.com/{repo}/{commit}/'+x['path'],headers={'User-Agent':'Mozilla/5.0 (compatible; generic-research-client)'})
    for k in range(3):
        try:
            b=urllib.request.urlopen(r,timeout=60).read(); open(p,'wb').write(b); return 0
        except Exception as e: err=e
    print('FAIL',x['path'],err); return 1
with cf.ThreadPoolExecutor(12) as ex: print('fails',sum(ex.map(g,t)))
E
C=c1bb5a5566b2bad9d593980d470439f815895317; S=923ac56b962c3981c9068f0b47ef47eb6ae3e9d7
python3 -I probe/fetch.py dl/api/tree1.json yang-mills-group/OpenAI-YM-20261104 $C dl/lean '/YM/MS/.*\.lean$' dry
python3 -I probe/fetch.py dl/api/tree2.json yang-mills-group/submissions $S dl/subs '(matching|Matching).*\.(lean|tex|md|py)$' dry
python3 -I - <<'E'
import json
for x in json.load(open('dl/api/tree2.json'))['tree']:
    if 'atching' in x['path']: print(x['path'],x.get('size'))
E

description:
Size up the source files to download
````

### TOOL RESULT  2026-12-29T01:15:20

````
883 3890166
46 585903
reviews/openai-20261104/checks/matching None
reviews/openai-20261104/checks/matching/AllOrdersStatement.lean 9225
reviews/openai-20261104/checks/matching/CountertermAudit.lean 2003
reviews/openai-20261104/checks/matching/DiagramReferenceAudit.lean 3947
reviews/openai-20261104/checks/matching/GhostBoxSource.lean 7823
reviews/openai-20261104/checks/matching/GhostConventionCheck.lean 4857
reviews/openai-20261104/checks/matching/GhostFiniteAudit.lean 572
reviews/openai-20261104/checks/matching/GhostLoopBenchmark.lean 16443
reviews/openai-20261104/checks/matching/GhostLoopContinuation.lean 18625
reviews/openai-20261104/checks/matching/GhostLoopFiniteEvaluation.lean 28302
reviews/openai-20261104/checks/matching/GhostLoopFlow.lean 8538
reviews/openai-20261104/checks/matching/GhostLoopInfrared.lean 5522
reviews/openai-20261104/checks/matching/GhostLoopJet.lean 17919
reviews/openai-20261104/checks/matching/GhostLoopMellin.lean 5836
reviews/openai-20261104/checks/matching/GhostLoopPrimitive.lean 5393
reviews/openai-20261104/checks/matching/GhostLoopRadial.lean 15663
reviews/openai-20261104/checks/matching/GhostLoopSolution.lean 5517
reviews/openai-20261104/checks/matching/GhostLoopTensor.lean 5746
reviews/openai-20261104/checks/matching/GhostLoopTrace.lean 26419
reviews/openai-20261104/checks/matching/GhostLoopUnit.lean 7411
reviews/openai-20261104/checks/matching/GluonFiniteAudit.lean 652
reviews/openai-20261104/checks/matching/GluonLoopCarpet.lean 7352
reviews/openai-20261104/checks/matching/GluonLoopContinuation.lean 9409
reviews/openai-20261104/checks/matching/GluonLoopContraction.lean 1351
reviews/openai-20261104/checks/matching/GluonLoopFinite.lean 7453
reviews/openai-20261104/checks/matching/GluonLoopFlow.lean 4407
reviews/openai-20261104/checks/matching/GluonLoopGaussian.lean 8245
reviews/openai-20261104/checks/matching/GluonLoopHeat.lean 3731
reviews/openai-20261104/checks/matching/GluonLoopInfrared.lean 4193
reviews/openai-20261104/checks/matching/GluonLoopJet.lean 9617
reviews/openai-20261104/checks/matching/GluonLoopJetParameter.lean 10956
reviews/openai-20261104/checks/matching/GluonLoopRadial.lean 8739
reviews/openai-20261104/checks/matching/GluonLoopSolution.lean 5371
reviews/openai-20261104/checks/matching/GluonLoopTensor.lean 4791
reviews/openai-20261104/checks/matching/GluonLoopTrace.lean 6708
reviews/openai-20261104/checks/matching/GluonLoopUnit.lean 7015
reviews/openai-20261104/checks/matching/GluonLoopVertex.lean 7604
reviews/openai-20261104/checks/matching/GluonLoopYeast.lean 6960
reviews/openai-20261104/checks/matching/GluonPolarizationAudit.lean 3233
reviews/openai-20261104/checks/matching/IndependentMatchingTests.lean 8434
reviews/openai-20261104/checks/matching/README.md 5687
reviews/openai-20261104/checks/matching/Section23Audit.lean 2411
reviews/openai-20261104/docs/matching None
reviews/openai-20261104/docs/matching/all-orders-statement-review.md 13729
reviews/openai-20261104/docs/matching/assessment-source-map.json 18668
reviews/openai-20261104/docs/matching/definition-glossary.json 20340
reviews/openai-20261104/docs/matching/document-checks.json 1143
reviews/openai-20261104/docs/matching/ghost-finite-check.md 8242
reviews/openai-20261104/docs/matching/gluon-bubble-finite-identity.pdf 270409
reviews/openai-20261104/docs/matching/gluon-bubble-finite-identity.tex 19497
reviews/openai-20261104/docs/matching/gluon-bubble-source-map.json 3501
reviews/openai-20261104/docs/matching/gluon-finite-document-checks.json 1349
reviews/openai-20261104/docs/matching/november-matching-assessment.pdf 431060
reviews/openai-20261104/docs/matching/november-matching-assessment.tex 83853
reviews/openai-20261104/docs/matching/november-perturbative-matching.pdf 557064
reviews/openai-20261104/docs/matching/november-perturbative-matching.tex 130502
reviews/openai-20261104/docs/matching/openai-test-inventory.json 22692
reviews/openai-20261104/docs/matching/section23-source-map.json 10085
reviews/openai-20261104/d
[... 9625 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:15:27

````
command:
cd /WORK/PC-8100049; 
C=c1bb5a5566b2bad9d593980d470439f815895317; S=923ac56b962c3981c9068f0b47ef47eb6ae3e9d7
python3 -I probe/fetch.py dl/api/tree1.json yang-mills-group/OpenAI-YM-20261104 $C dl/lean '/YM/MS/.*\.lean$'
python3 -I probe/fetch.py dl/api/tree2.json yang-mills-group/submissions $S dl/subs '(matching|Matching).*\.(lean|tex|md|py)$'
mkdir -p dl/informal; curl -sL -m 200 -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/informal/m.pdf https://raw.githubusercontent.com/yang-mills-group/OpenAI-informal-20261115/main/continuum-yang-mills-theory.pdf; ls -la dl/informal; which pdftotext && pdftotext -layout dl/informal/m.pdf dl/informal/m.txt; wc dl/informal/m.txt
python3 -V; python3 -I -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
/TOOLS/python3 -I -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
cd dl/lean; wc -l lean/YM/MS/ScaleForest/*.lean lean/YM/MS/Dock/*.lean | tail -80

description:
Download the pinned source files and manuscript, check software

timeout:
400000
````

### TOOL CALL Bash  2026-12-29T01:15:28

````
command:
cd /WORK/PC-8100049; wc -l probe/*; cat probe/exact4.py; sed -n 1,80p probe/closure_test.py

description:
Read the existing exact four-gluon script and closure test
````

### TOOL RESULT  2026-12-29T01:22:07

````
Command did not complete within its 400s timeout and was moved to the background (ID: bkvua8y49). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. No output had been read from it when it was moved. A program that buffers its output, or a pipe into one such as tail, can keep the output file empty until the command finishes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8100049; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL RESULT  2026-12-29T01:22:07

````
51 probe/closure_test.py
   62 probe/ddim.py
   64 probe/ddim2.py
  151 probe/exact4.py
   16 probe/fetch.py
   49 probe/kappa.py
   55 probe/nested.py
   48 probe/soft.py
   48 probe/soft8.py
    3 probe/tree.py
  547 total
# exact-in-D one-colour gluon+ghost n-leg function at collinear momenta, e.p=0, p^2=1. usage: exact4.py p1 p2 ... (integers summing to 0)
import sys, itertools, time
from fractions import Fraction as F
from collections import defaultdict
import sympy as sp
from sympy.polys.rings import ring
from sympy import QQ
R,x,t,s=ring("x,t,s",QQ)
D,Ds=sp.symbols('D Ds'); 
ps=[int(v) for v in sys.argv[1:]]; n=len(ps); assert sum(ps)==0
T0=time.time()
def dn(a): return (x+a)**2+t**2+s**2
def vec(a): return [x+a,t,s]
def mm(A,B): return [[sum((A[i][k]*B[k][j] for k in range(3)),R(0)) for j in range(3)] for i in range(3)]
def Pn(a):  # d*P , to be divided by d^2
    v=vec(a); d=dn(a); return [[(d if i==j else R(0))-v[i]*v[j] for j in range(3)] for i in range(3)]
def V1(ao,ai):
    o=vec(ao); i_=vec(ai); M=[[R(0)]*3 for _ in range(3)]
    for m in range(3):
        for q in range(3):
            v=R(0)
            if m==q: v+=2*t
            if m==1: v-=2*o[q]
            if q==1: v-=2*i_[m]
            M[m][q]=v
    return M
V2=[[R(1),R(0),R(0)],[R(0),R(0),R(0)],[R(0),R(0),R(1)]]
# accumulators: key=(sector, dimfactor flag, dens tuple ((a,pow),..)) -> poly
acc=defaultdict(lambda:R(0))
def comps(n):
    if n==0: yield (); return
    for c in (1,2):
        if c<=n:
            for r in comps(n-c): yield (c,)+r
seen={}
words=defaultdict(int)
for perm in itertools.permutations(range(n)):
    seq=[ps[i] for i in perm]
    for c in comps(n):
        # momenta of lines
        a=0; knots=[]; pos=0; 
        for w in c:
            knots.append(a); a+=sum(seq[pos:pos+w]); pos+=w
        # canonical under rotation (shift of k allowed): use cyclic rotation with shift -> keep simple: count identical
        words[(tuple(knots),c)]+=1
for (knots,c),mult in words.items():
    m=len(c); sgn=F((-1)**(m-1),m)*mult
    # gluon -1/2, 3x3 block
    M=None
    for j in range(m):
        ao=knots[(j+1)%m]; ai=knots[j]
        V=V1(ao,ai) if c[j]==1 else V2
        A=mm(V,Pn(ai)); M=A if M is None else mm(A,M)
    tr=M[0][0]+M[1][1]+M[2][2]
    pw=defaultdict(int)
    for a in knots: pw[a]+=1
    acc[('gl','1',tuple(sorted((a,2*q) for a,q in pw.items())))]+=tr*QQ(*( (sgn*F(-1,2)).as_integer_ratio()))
    sc=R(1)
    for w in c: sc*= (2*t if w==1 else R(1))
    acc[('gl','tr',tuple(sorted(pw.items())))]+=sc*QQ(*((sgn*F(-1,2)).as_integer_ratio()))
    if all(w==1 for w in c):
        acc[('gh','1',tuple(sorted(pw.items())))]+=t**m*QQ(*(sgn.as_integer_ratio()))
print('words',len(words),'terms',len(acc),'t',round(time.time()-T0,1),flush=True)
# reduction. split poly by (2m,2l) powers of t,s ; r^2=t^2+s^2 -> <t^2m s^2l> = r^(2m+2l) avg(m,l)
from functools import lru_cache
@lru_cache(None)
def pf(dens):
    """partial fractions of 1/prod d_a^pow into pairs: dict {((a,p),(b,q)):coef}; p,q may be <=0? keep only >0"""
    if len(dens)<=2: return {dens:F(1)}
    (a0,p0),(a1,p1),(a2,p2)=dens[:3]
    out=defaultdict(F)
    A=[a0,a1,a2]
    for i in range(3):
        ci=F(1); 
        for j in range(3):
            if j!=i: ci/= (A[i]-A[j])
        nd=[list(z) for z in dens]; nd[i][1]-=1
        nd=tuple(tuple(z) for z in nd if z[1]>0)
        for k,v in pf(nd).items(): out[k]+=ci*v
    return dict(out)
@lru_cache(None)
def num2(i,l,a,b):
    """x^i r^(2l) as poly in (da,db): dict"""
    # x=(db-da-b^2+a^2)/(2(b-a)); r2=da-(x+a)^2
    S,u,v=ring("u,v",QQ)
    X=(v-u-QQ(b*b-a*a))*QQ(1,2*(b-a)); r2=u-(X+QQ(a))**2
    return {k:F(int(c.numerator),int(c.denominator)) for k,c in (X**i*r2**l).items()}
# result[sector][flag][(m,l)][(|a-b|,al,be)] 
res=defaultdict(F)
for (sec,fl,dens),poly in acc.items():
    par=pf(dens)
    for (i,m2,l2),co in poly.items():
        co=F(int(co.numerator),int(co.denominator))
        if m2%2: continue   # odd in t : zero
      
[... 5040 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:22:11

````
command:
cd /WORK/PC-8100049; date -u; cat /SCRATCH/task-output | tail -5; find dl/lean -name '*.lean' | wc -l; find dl/subs -type f | wc -l; ls -la dl/informal 2>/dev/null; ls dl/lean/lean/YM/MS/ScaleForest dl/lean/lean/YM/MS/Dock 2>/dev/null | head -80; which pdftotext

description:
Check download progress
````

### TOOL RESULT  2026-12-29T01:22:11

````
Exit code 1
Tue Dec 29 01:22:11 UTC 2026
284
find: ‘dl/subs’: No such file or directory
0
dl/lean/lean/YM/MS/Dock:
Assembly.lean
Clime.lean
Cream.lean
Dance.lean
Earn.lean
Hearth.lean
Make.lean
Recipes.lean
Unify.lean
````

### TOOL CALL Bash  2026-12-29T01:22:19

````
command:
cd /WORK/PC-8100049; mkdir -p dl/subs dl/informal
UA="Mozilla/5.0 (compatible; generic-research-client)"
S=923ac56b962c3981c9068f0b47ef47eb6ae3e9d7
B=https://raw.githubusercontent.com/yang-mills-group/submissions/$S/reviews/openai-20261104
python3 -I - > probe/subs.cfg <<'E'
import json,re
S='923ac56b962c3981c9068f0b47ef47eb6ae3e9d7'
for x in json.load(open('dl/api/tree2.json'))['tree']:
    if x['type']=='blob' and re.search(r'(matching|Matching).*\.(lean|tex|md|py)$',x['path']):
        print(f'url = "https://raw.githubusercontent.com/yang-mills-group/submissions/{S}/{x["path"]}"\noutput = "dl/subs/{x["path"].split("/")[-1]}"')
E
(time timeout 80 curl -s --parallel --parallel-max 12 -A "$UA" -K probe/subs.cfg) 2>&1 | grep real
ls dl/subs | wc -l; wc -c dl/subs/*.tex
(timeout 90 curl -sL -A "$UA" -o dl/informal/m.pdf -w '%{http_code} %{size_download} %{time_total}\n' https://raw.githubusercontent.com/yang-mills-group/OpenAI-informal-20261115/main/continuum-yang-mills-theory.pdf)
find dl/lean -name '*.lean' | wc -l

description:
Fetch the assessment files and manuscript with parallel curl

timeout:
200000
````

### TOOL RESULT  2026-12-29T01:23:50

````
real	0m1.383s
46
 19497 dl/subs/gluon-bubble-finite-identity.tex
 83853 dl/subs/november-matching-assessment.tex
130502 dl/subs/november-perturbative-matching.tex
233852 total
357
````

## ASSISTANT  2026-12-29T01:23:54

The slowness came from my Python downloader. Curl fetched 46 files in 1.4 s, so I'm stopping my own slow process and using curl for the rest.

### TOOL CALL Bash  2026-12-29T01:24:00

````
command:
cd /WORK/PC-8100049
for p in $(pgrep -u "$USER" -f 'probe/fetch.py dl/api/tree'); do if [ "$(readlink /proc/$p/cwd)" = "$PWD" ]; then echo stop $p; kill $p; fi; done
UA="Mozilla/5.0 (compatible; generic-research-client)"
python3 -I - > probe/lean.cfg <<'E'
import json,re
C='c1bb5a5566b2bad9d593980d470439f815895317'
for x in json.load(open('dl/api/tree1.json'))['tree']:
    if x['type']=='blob' and re.search(r'/YM/MS/.*\.lean$',x['path']):
        print(f'url = "https://raw.githubusercontent.com/yang-mills-group/OpenAI-YM-20261104/{C}/{x["path"]}"\noutput = "dl/src/{x["path"]}"')
E
(time timeout 100 curl -s --create-dirs --parallel --parallel-max 12 -A "$UA" -K probe/lean.cfg) 2>&1 | grep real
find dl/src -name '*.lean' | wc -l; du -sh dl/src
cat > probe/sizes.py <<'E'
import json,os
b=0
for x in json.load(open('dl/api/tree1.json'))['tree']:
    if x['type']=='blob' and '/YM/MS/' in x['path'] and x['path'].endswith('.lean'):
        p='dl/src/'+x['path']
        if not os.path.exists(p) or os.path.getsize(p)!=x['size']: b+=1; print('BAD',x['path']) if b<5 else 0
print('bad',b)
E
python3 -I probe/sizes.py; ls -la dl/informal
/TOOLS/python3 -I -c "import sys,numpy,scipy,sympy,mpmath;print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"
which pdftotext mutool; python3 -I -c "import fitz" 2>&1 | tail -1;python3 -I -c "import pypdf" 2>&1 | tail -1; /TOOLS/python3 -I -c "import pypdf" 2>&1|tail -1

description:
Stop my slow downloader and fetch the Lean files with curl

timeout:
150000
````

### TOOL CALL Bash  2026-12-29T01:24:02

````
command:
cd /WORK/PC-8100049; timeout 600 curl -sL -C - -A "Mozilla/5.0 (compatible; generic-research-client)" -o dl/informal/m.pdf -w '%{http_code} %{size_download} %{time_total}\n' https://raw.githubusercontent.com/yang-mills-group/OpenAI-informal-20261115/main/continuum-yang-mills-theory.pdf; ls -la dl/informal

description:
Download the manuscript PDF in the background

timeout:
620000

run_in_background:
True
````

### TOOL RESULT  2026-12-29T01:24:16

````
stop 2836438
stop 2836440
real	0m16.062s
883
6.0M	dl/src
bad 0
total 8
drwxrwxr-x 2 user user 4096 Dec 29 01:22 .
drwxrwxr-x 7 user user 4096 Dec 29 01:24 ..
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
ModuleNotFoundError: No module named 'fitz'
ModuleNotFoundError: No module named 'pypdf'
ModuleNotFoundError: No module named 'pypdf'
````

### TOOL RESULT  2026-12-29T01:24:16

````
Command running in background with ID: bdfaodqkn. Output is being written to: /SCRATCH/task-output You will be notified when it completes. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8100049; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T01:24:21

````
command:
cd /WORK/PC-8100049; for py in python3 /usr/bin/python3 /TOOLS/python3; do for m in numpy scipy sympy mpmath; do $py -I -c "import $m;print('$py','$m',$m.__version__)" 2>&1 | tail -1; done; done; python3 -V; gcc --version | head -1
mkdir -p dl/lean0 && rm -rf dl/lean && ln -s src/lean dl/L
cd dl/L/YM/MS; wc -l ScaleForest/*.lean Dock/*.lean Vibe/Dart.lean Motif/Receipt.lean | sort -n | tail -70

description:
Check Python packages and size of source modules
````

### TOOL CALL Bash  2026-12-29T01:24:22

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; cat ScaleForest/Glue.lean | head -190; cat ScaleForest/Ordered.lean

description:
Read loop closure and ordered-graph definitions
````

### TOOL RESULT  2026-12-29T01:24:22

````
python3 numpy 2.3.4
python3 scipy 1.16.3
python3 sympy 1.14.0
python3 mpmath 1.4.1
ModuleNotFoundError: No module named 'numpy'
ModuleNotFoundError: No module named 'scipy'
ModuleNotFoundError: No module named 'sympy'
ModuleNotFoundError: No module named 'mpmath'
/TOOLS/python3 numpy 2.5.5
/TOOLS/python3 scipy 1.18.1
ModuleNotFoundError: No module named 'sympy'
ModuleNotFoundError: No module named 'mpmath'
Python 3.12.9
gcc (Ubuntu 11.4.0-1ubuntu1~22.04.5) 11.4.0
    83 ScaleForest/LineSums.lean
    83 ScaleForest/UnaryConvention.lean
    83 ScaleForest/VegSmooth.lean
    84 ScaleForest/Parking.lean
    84 ScaleForest/Reaching.lean
    85 ScaleForest/DeliveryLine.lean
    86 ScaleForest/Sense.lean
    86 ScaleForest/Sow.lean
    86 ScaleForest/UtterPass.lean
    87 ScaleForest/JointScale.lean
    88 ScaleForest/Rephase.lean
    89 ScaleForest/Aurora.lean
    90 ScaleForest/Icy.lean
    91 ScaleForest/DoubleCross.lean
    92 ScaleForest/Backing.lean
    93 ScaleForest/Degrees.lean
    93 ScaleForest/Meridian.lean
    93 ScaleForest/Waves.lean
    95 ScaleForest/SecondaryOsc.lean
    95 ScaleForest/Warming.lean
    99 ScaleForest/TestScale.lean
   100 ScaleForest/Optics.lean
   102 ScaleForest/Stertor.lean
   103 ScaleForest/AtOrigin.lean
   104 ScaleForest/Budget.lean
   105 ScaleForest/PinnedCut.lean
   105 ScaleForest/SternBranch.lean
   105 ScaleForest/TailBeam.lean
   105 ScaleForest/WirePinned.lean
   106 ScaleForest/Beamline.lean
   106 ScaleForest/Reinstate.lean
   107 ScaleForest/LoadB.lean
   107 ScaleForest/Orchards.lean
   108 ScaleForest/LinearSweep.lean
   109 ScaleForest/ScreenArm.lean
   109 ScaleForest/SternGroup.lean
   112 ScaleForest/Locus.lean
   112 ScaleForest/QuadraticLabel.lean
   113 ScaleForest/Fueled.lean
   114 ScaleForest/CloseBlock.lean
   115 ScaleForest/ColumnSums.lean
   115 ScaleForest/RoseInput.lean
   115 ScaleForest/Tally.lean
   117 ScaleForest/Planted.lean
   118 ScaleForest/Triangle.lean
   119 ScaleForest/Calibrate.lean
   124 ScaleForest/Distribute.lean
   124 ScaleForest/Gaussian.lean
   125 ScaleForest/AllHistories.lean
   126 ScaleForest/PackedPairs.lean
   128 ScaleForest/Angular.lean
   131 ScaleForest/Bubbles.lean
   131 ScaleForest/TracedCubic.lean
   132 ScaleForest/Sway.lean
   141 ScaleForest/OpenTensor.lean
   147 ScaleForest/SpinResolve.lean
   151 ScaleForest/QuarticRule.lean
   157 ScaleForest/Halves.lean
   157 ScaleForest/RoseTensor.lean
   160 ScaleForest/TwoVertices.lean
   166 ScaleForest/HeatScale.lean
   166 ScaleForest/RoseBridge.lean
   168 ScaleForest/WaveSwipe.lean
   170 ScaleForest/PageOne.lean
   180 ScaleForest/Quotients.lean
   181 ScaleForest/Ordered.lean
   202 ScaleForest/Glue.lean
   251 ScaleForest/UV.lean
   279 ScaleForest/Sew.lean
 10353 total
````

### TOOL RESULT  2026-12-29T01:24:22

````
import YM.MS.ScaleForest.UV
import YM.MS.Dock.Dance

/-!
# Single line sewing in an ordered-scale graph

Graph readings use full external lists (color, ghost data, dynamical momenta).
Sector `m` is real momentum with `(4 + 2*m)` axes. Use it to TEST the
external data; the dimension of integration and tracing is `4 + 2*z`.
Weights in the Flats leg-array are indexed by number of **explicit** loops
(loops still to be counted as integrations in the graphs being evaluated,
not inside inserted counterterms). For this convention we use the following
elementary Feynman rules, including for an edge in a quotient graph:

* Bare action, single mark, and Wick half-line input are specified in `Mob`
  tensor conventions. The half-line is a Polchinski shell with the half from
  the second-order Wick operator. Use **both** orientations in a cross
  (in `bridgeG` they combine to give twice one kernel); impose conservation on the *first*
  component, which is
  unmarked. This fixes the continuation off the conservation locus as well.
  An ordered bulk/bulk forcing has a further factor `1/2`, but a join to a
  component with marks (ordinary, commuting sources) uses the **whole**
  cross. Use `scatter` (Koszul shuffle); external lists are in symbol
  convention (derivatives starting with the *first* element).
* A self join uses **ordered** half edges (left derivatives; the half-line
  already includes its factor). For our germs use the split-radial definition of
  dimensional integration. `innerTrace` uses exactly the open tensor trace
  including the extra direction trace `yeast`, and `closeG` does actual
  integration (NOT linear extension on arbitrary data). This fixes the
  evanescent prescription at noninteger dimension. No claim about doing
  dimensional regularization some other way. Use it also if the physical
  component of a field is all that is requested. We verify recovery of the
  ordinary-dimensional integral for integer dimension parameter, whenever the
  input is admissible and test axes fit. Also see `PolarView`: recovers the
  familiar radial weight `r^(codimension - 1)` in continuous dimension,
  including the complex parameter in a half-plane.

Scales: symbols stored at log length `s=0` and `y=0`. `y` is log mass in
`Train.tenorK` convention. At other values test with `Parade`. Prove that
the integrand scales back to the physical-momenta integral, including all
per-loop measure factors.
-/

set_option autoImplicit false
noncomputable section
namespace YM.MS.ScaleForest
open Set Filter MeasureTheory Real
open Plane Koszul Heat Flux Landau Arts Arc Spin Pilot Wire Rock Path Oceans Plum Alps Garment Color
open Book Convolve Signal Shine Hem Mell Pearl Train Dock Garment.Wick
open scoped Topology ContDiff

variable {G : Gauge} {K : Rip G} {F : Mob G} {b : Bool} {z : ℂ} {m n : ℕ}

/-- Ordered two-child contraction. `K` includes momentum/color kernel and is
already **halved**; include both terms of the Wick cross. -/
def bridgeG (K : Rip G) (F H : Mob G) : Mob G :=
  fun m w => scatter (field parity) w (fun l r =>
    let q := -net l
    ∑ i : Cfield G m, ∑ j : Cfield G m,
      (2 * K m i j q) * (cross (parity j) (degree (field parity) l) * F m ((i,q)::l)) * H m ((j,-q)::r))

/-- Actual dimension trace at supplied loop momentum in the test sector.
`yeast` is in `Arts/Tall`: sum a pair of vector legs in a new dimension,
accounted at *dimension parameter* `z`, not at the test sector's dimension. -/
def innerTrace (K : Rip G) (F : Mob G) (z : ℂ) (q : SectorP m) (w : Legs (Shore G m)) : ℂ :=
  (∑ i, ∑ j, K m i j q * F m ((i,q)::(j,-q)::w)) +
    (2*(z-m)) * yeast K F q w

/-- For evaluating the split integral on an external list, put the extra
radial variable in one new test axis. Keep the whole external ray to
parameterize the differentiations in `pruning`. -/
def loopCarpet (K : Rip G) (F : Mob G) (z : ℂ) (w : Legs (Shore G m)) (p : ℝ × ℝ) : ℂ :=
  ∫ q : SectorP m,
    innerTrace K F z (slideA (Nat.lt_succ_self m) (q,p.1)) (Arts.lift
[... 14350 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:24:39

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; cat ScaleForest/AllHistories.lean; cat Dock/Recipes.lean | head -150; cat Dock/Make.lean | head -90; ls ../../YangMills/WilsonProof/NativeSupport/YM/MS/Dock

description:
Read history sum and flow recursion definitions
````

### TOOL RESULT  2026-12-29T01:24:39

````
import YM.MS.ScaleForest.BridgeBlock
import YM.MS.ScaleForest.Inputs
/-!
# All-orders Laurent calculation as explicit forest sums

Keep the diagrams as in `Ordered`. Collect prior orders before gluing bridge
edges. Loops already closed with Rank estimate in `CloseBlock`. We may keep
entries even with not enough legs (their germs are 0). Use a shared palette
also when examining individual marks. `bulkSeries` and `atMark` are the
series independently defined with the UV scale regularized graph integrals
and the sign-weighted forest expansion, even BEFORE specialization to those
of four physical dimensions.

This already handles infrared regularization for ZERO and ONE marks at a
RETAINED length endpoint. Compare these Laurent series in that convention,
not the limit of each kernel as length→∞ (which need not make sense).
-/
set_option autoImplicit false
noncomputable section
namespace YM.MS.ScaleForest
open Set Filter MeasureTheory Real Function
open Plane Koszul Heat Flux Landau Arts Arc Spin Pilot Wire Rock Path Oceans Plum Alps Garment Color Book Convolve Signal Shine Hem Mell Pearl Train Dock Garment.Wick Garment.Wave GraphSum Motif Literal Mach Halo Emit Local.Physical
open scoped Topology ContDiff
variable {G : Gauge} {h n : ℕ} {b : Bool}

/-- Include all order partitions at bridges. In bulk both sides need
positive coupling-order, otherwise just the left (unmarked) side. -/
def parts (b : Bool) (n : ℕ) := (Finset.antidiagonal n).filter fun v=>0<v.1 ∧ (b=false ∨ 0<v.2)

theorem parts_mem (b : Bool) (n i j : ℕ) : (i,j) ∈ parts b n ↔ (i+j=n) ∧ (0 < i) ∧ (b=false ∨ 0 < j) := by simp [parts]

theorem allb (n : ℕ) : parts true n= shortB n := by
  ext p; simp only [parts,shortB,Finset.mem_filter,Finset.mem_antidiagonal,Bool.true_eq_false,false_or]; omega

theorem allm (n : ℕ) : parts false n= shortM n:= by
  ext p; simp only [parts,shortM,Finset.mem_filter,Finset.mem_antidiagonal,true_or,and_true]; omega

variable (P : Palette G)

def allBridges (L : T (Hist G true 4)) (R : T (Hist G b h)) (n : ℕ) :=
  (parts b n).toList.flatMap fun v=> everyBridge P (L v.1) (R v.2)

-- unfold/assembly

theorem bridges_compute (L : T (Hist G true 4)) (R : T (Hist G b h)) (n : ℕ) :
    Computes (allBridges P L R n) ((factor b:ℂ) • ∑ i∈ parts b n, drive0 G (renHistory ∘ L <| i.1) (renHistory (R i.2))) 0 := by
  have he := Computes.sums _ (parts b n).toList (fun i _ => every_computes P (L i.1) (R i.2))
  unfold allBridges; rw [Finset.smul_sum]
  simpa only [Function.comp, id_eq, Finset.sum_map_toList,Finset.sum_const_zero] using he

def through (A : T (Hist G b h)) (n : ℕ) (f : ∀ i (_:i<n), Hist G b h) : T (Hist G b h) :=
  fun i=> if he : i<n then f i he else A i

def bulks (P : Palette G) (n : ℕ) : Hist G true 4 := Nat.strongRecOn n (motive := fun _ => Hist G true 4) (fun n f=>
  if n=0 then [] else
    spiraling P (vertex (interaction G n)) ++ allBridges P (through (fun _ => []) n f) (through (fun _=> []) n f) n)

theorem flat_from {I V : Type} (f g : I → List V) (L : List I) (h : ∀ i∈L, f i=g i) : L.flatMap f=L.flatMap g := by
  induction L with
  | nil=> rfl
  | cons i L ih=> rw [List.flatMap_cons,List.flatMap_cons,h i (by simp),ih (fun i hi=> h _ (List.mem_cons_of_mem _ hi))]

theorem bulb (n : ℕ) : bulks P n= if n=0 then [] else
    spiraling P (vertex (interaction G n)) ++ allBridges P (bulks P) (bulks P) n := by
  unfold bulks; rw [Nat.strongRecOn_eq]; split; rfl; apply congr_arg ( _ ++ · ); unfold allBridges; apply flat_from
  intro i hi; obtain ⟨hi,hI⟩ := Finset.mem_filter.mp (show i∈shortB n from allb _ ▸ Finset.mem_toList.mp hi)
  rw [through, dif_pos hI.1,through,dif_pos hI.2]

def bulkSeries (P : Palette G) : T (Flats G) := fun n=> forest (bulks P n)
def bulkPoles (P : Palette G) : T (Coat G) := fun n=> poleHistory (bulks P n)

theorem hist_program (n : ℕ) : Computes (bulks P n) (Dock.program G n (renHistory ∘ bulks P))
    (gloss (pulseX G) n) := by
  rw (occs:=.pos [1]) [bulb P n]
  split; next h=>
    subst n; obtain ht : gloss (p
[... 7151 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:24:42

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; cat ../../YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean | head -120; cat Vibe/Dart.lean | head -150; grep -rn "def arbor\|def tree\b\|def TreeN\|def CycleN\|def explodeL\|def swamp\|def unitC\|def blap\|def A0\|def Parade\|def vamp\|def pulse\|def tenorK\|def Flats\|def Coat\|def Mob\|def Rip\|def collapsed\|def integratePages\|def scatter\|def cross\|def sail\|def ray\b\|def pruning\|def wing\b\|def yeast\|abbrev Flats\|abbrev Coat\|abbrev Mob\|abbrev Rip\|def plow\|def Tad\|def Home\|abbrev Legs\|def Shore\|def Cfield\|abbrev Cfield\|abbrev Shore" . ../../YangMills/WilsonProof/NativeSupport/YM/MS | head -60

description:
Read the program recursion and locate all base definitions
````

### TOOL RESULT  2026-12-29T01:24:42

````
import YM.MS.Dock.Recipes
import YM.MS.Dock.Dance
/-!
# Bulk and mark specifications for MS scheme.

Full coefficients, not evaluation after field change. Include spin/projection only when taking limits. `B`: input seed homogeneous (renormalized perturbative interaction polynomial part). More precision below. Normalization already feeD.
 -/
set_option autoImplicit false
noncomputable section
namespace YM.MS.Dock
open Set Filter Function Finset MeasureTheory Metric Arc Real
open Plane Koszul Heat Flux Landau Arts Pilot Spin Arc Wire Rock Path Oceans Plum Alps Garment Color _root_.YM.MS.Shine Hem Mell Logarithm Pearl Train
open Signal Book Convolve Garment.Wave Garment.Wick
open scoped Topology ContDiff Interval
variable {I A:Type}{G:Gauge}{X Y F:T (Flats G)}{b c:Bool}{t v r:ℤ}{n m h ℓ:ℕ}{i:ℂ}{a h' q p B:T (Coat G)}
-- pol actual from Hamilton law ℓ cost.
def program (G:Gauge) : Drive G:= fun k X=> (2:ℂ)⁻¹ • ∑ i∈ shortB k, drive0 G ( X i.1) ( X i.2)
def platform (F:T (Flats G)): Drive G:= fun k X=> ∑ i∈ shortM k,drive0 G ( F i.1) (X i.2)
lemma pb_u : lowD (program G) (program G):= by
    intro n F J h; apply pact_scaled; exact pact_sum _ (fun i hi=> pair_pact _ (h i.1 (Finset.mem_filter.mp hi|>.2.1)) ( h i.2 ( Finset.mem_filter.mp hi|>.2.2)))
lemma pm_u (hp:∀ i,Pact (F i) (X i)): lowD (platform F) (platform X):= by intro n F J h; exact pact_sum _ (fun i hi=> pair_pact _ (hp i.1) (h i.2 ( Finset.mem_filter.mp hi|>.2)))
lemma pb_coal (h:∀ i<n, Gang true 4 0 (X i)):∃ r,Coal true 4 0 r (program G n X) := by
    have hp := glow_sum ( shortB n) (fun i hi=> feed ( h _ ( Finset.mem_filter.mp hi|>.2.1)) (h _ (Finset.mem_filter.mp hi|>.2.2)) );
    obtain ⟨r,h⟩:=hp; exact ⟨_, glazer h _ (by simp) ⟩ -- int zero add
lemma pm_coal (he:∀ i<n, Gang false m t (X i))(ht: ∀ i,Gang true 4 0 (F i)):∃ r,Coal false m t r (platform F n X):= by
   apply glow_sum; intro i hi; obtain h:= feed (gangLo (b:=false) (ht i.1)) (he i.2 (Finset.mem_filter.mp hi|>.2)); simpa only [zero_add] using h
-- $ζ$ Full. name conflicts Bulk many. marks of weights from High.
abbrev Schema (b:Bool)(t:ℤ)(h:ℕ)(B:T (Coat G)) := ∀ n,Badge b (B n) h t
abbrev leader (G:Gauge)(X:T (Flats G))(B q:T (Coat G)):= LPT (program G) (fun i=>i=0) true 0 4 B X q
abbrev comet (h:ℕ)(g:ℤ)(B:T (Flats G))(a:T (Coat G))(X:T (Flats G))(q:T (Coat G)):= LPT (platform B) (fun _=>False) false g h a X q
lemma satisfy (hx:Schema true 0 4 B)(he:B 0=0): ∃ X q, leader G X B q:= by
    refine Ethics.pow ⟨ pb_u,fun n F q H=> ?_⟩; by_cases ht:n=0
    · subst n; rw [show program G 0 F=0 from ?_, he]; exact ⟨0,0, zero_sing _⟩; unfold program shortB; simp -- simp antidiag
    exact vocals ht (hx n) (pb_coal (fun i hi=> gang (H i hi)))
lemma satisfyY (hx:leader G X B q)(he:Schema false r h a):∃ Y s,comet h r X a Y s:= Ethics.pow ⟨ pm_u (fun _=>fun _=> EventuallyEq.rfl), fun n _ _ H=> vocals (fun h=>h) (he n) ( pm_coal (fun i hi=> gang (H i hi)) (fun i=>gang (hx i)))⟩
lemma pc_max (hp:X 0=0)(k:ℕ): program G k X= (2:ℂ)⁻¹ • pairW (drive0 G) X X k:= by
    unfold program; rw [paired]; refine congr_arg (( (2:ℂ)⁻¹ ) • ·) (Finset.sum_subset (Finset.filter_subset ..) (fun v hv ht=>?_)); obtain he:= Finset.mem_antidiagonal.mp hv; obtain h:v.1=0 ∨ v.2=0:= by simp only [shortB, Finset.mem_filter,hv,true_and] at ht; omega
    rcases h with h|h <;> first|simp [h,hp]
lemma pm_max (hp:F 0=0)(k:ℕ): platform F k X= pairW (drive0 G) F X k:= by
    unfold platform; rw [paired]; refine Finset.sum_subset (Finset.filter_subset ..) (fun i hi ht=>?_); obtain he:= Finset.mem_antidiagonal.mp hi; have hm:i.1=0:= by simp only [shortM,Finset.mem_filter,hi,true_and] at ht; omega
    simp [hm,hp]
lemma unique_B (h:leader G F B q)(he:leader G X B a): q=a∧∀ i,Pact (F i) ( X i):= LPT.unique h he pb_u
lemma unique_M {p' Y'}(ht:comet h r F a Y q)(he:comet h r X a Y' p')(hx:∀ i,Pact (F i) (X i)): q=p'∧∀ i,Pact (Y i) (Y' i):= LPT.unique ht he (pm_u hx)
end YM.MS.Dock
import YM.MS.Vibe.Morse
/-!
# Horizon dynamics at complex ε

Ext.P Rotation. Evanesce
[... 6924 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:24:54

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; grep -rnE "(def|structure|abbrev|inductive) (LPT|PathD|Joint|Vibe|Return|Pact|Stay|ClockD|Count|drive0|Drive|dotty|Town|Mint|collapsed|File|toll|hikeP|weight|feeD|room|gage|pitch|chop|amount|sr|mass|port|squad|attaches|choir|line|token|Wtr|trc|slideA|SectorP|L|Leg|Note|Row|Rack|Ridge|Px|μhalf|field|parity|degree|net|Host|Knot|Form0|HalfKernel|pulseX|interaction|gloss|Goods|Collar|feed|theta|wfield|lift|Mode|forest|renHistory|poleHistory|Computes|primary_computes|spiraling|everyBridge|oneLoopFinite|halfP|propagator|cut|regulated|scaleIntegral|counterterm|belowCut)\b" . $N | sort -t: -k3 | cut -c1-260

description:
Locate the base definitions of the flow recursion
````

### TOOL RESULT  2026-12-29T01:24:54

````
./Dock/Hearth.lean:18:abbrev ClockD (b:Bool)(i r:ℤ)(F:Flats G): Prop:= SeedP (Cap0 (G:=G) b i r) F
./ScaleForest/BridgeBlock.lean:21:abbrev Computes (L : Hist G b h) (Z : Flats G) (W : Coat G) := ∃ r : ℤ,
../../YangMills/WilsonProof/NativeSupport/YM/MS/Local/Occupation.lean:39:abbrev Count (A : Mover G):= joint (MatrixLet.one A)
./Dock/Earn.lean:16:abbrev Count (p:Coat G)(h:ℕ): Prop:= ∀ i, Home (p i) h
./Dock/Assembly.lean:14:abbrev Drive (G:Gauge):= ℕ→ (ℕ→ Flats G) → Flats G
./Vibe/Scale.lean:22:abbrev File (z:ℂ)(s y:ℝ)(h:ℕ)(F:T (Flats G)) : T (Mob G) := fun i=> Parade (F i) h y s z
./Latch/Gully.lean:13:abbrev L (H:Belt I) := H.price.length
./Arts/Par.lean:10:abbrev L (n:ℕ):= Fin (Zed n)
./Dock/Assembly.lean:34:abbrev LPT (D:Drive G)(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(B: T (Coat G))(F:T ( Flats G))(q:T (Coat G)): Prop:= ∀ n:ℕ, PathD D F B q K b t h n
./Landau.lean:18:abbrev Leg (A C :Type*) := Atom A × C
./Latch/Country.lean:34:abbrev Mint (S:Scale ι)(μ:ι→Measure QP)(d:ℕ) := ∀ (E:Type)[ NormedAddCommGroup E ], S.full.Le (fun i (_:E)=>∫ q,S.dust d i q∂μ i) (fun i _=> fee S i)
./Plane.lean:17:abbrev Mode (A P : Type*) := A × P
./Properties.lean:25:abbrev Note (G : Gauge) (D P : Type) := Mode (Branch G D) P
./Train/Hosts.lean:22:abbrev Pact (F X:Flats G): Prop:=∀ i, Spotty (F i) (X i)
./Dock/Assembly.lean:16:abbrev PathD (D:Drive G)(p:ℕ→ Flats G)(a: T (Coat G))(P:T (Coat G))(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(i:ℕ) : Prop := sings b t h (a i) (K i) (D i p) (p i) (P i)
./Arts/Range.lean:13:abbrev Rack (G: Gauge)(m:ℕ):= Row (Cfield G m) (SectorP m) ℂ
./Dock/Earn.lean:15:abbrev Return (F:Flats G)(f:Coat G)(h:ℕ): Prop:= ∀ᶠ i in dotty, Wind (fun t=>plow (-(h:ℂ)) t (F 0 i)) atBot (f i)
./Arts/Range.lean:15:abbrev Ridge (G:Gauge)(m:ℕ):= Flux (Cfield G m) (SectorP m) ℂ
./Plane.lean:18:abbrev Row (A P R : Type*) := Raw (Mode A P) R
./Arts/Par.lean:11:abbrev SectorP (n:ℕ):= Momentum (L n)
./Pearl/Ivy.lean:13:abbrev Stay (h:ℕ)(F: Flats G): Prop:= ∀ y t,Live (Parade F h y t)
./Pearl/Ivy.lean:12:abbrev Vibe (h:ℕ)(F H: Flats G): Prop:=∀ᶠ i in dotty, ∀ ℓ,Mell.Trail (F ℓ i) (H ℓ i) (vamp i h ℓ)
./Theater/Seat.lean:28:abbrev amount (j:ℕ):ℝ:= ( Nat.factorial j:ℝ )⁻¹
./ScaleForest/Sew.lean:60:abbrev collapsed (f : Coat G) : Flats G := Finsupp.single 0 f
./Book/Triang.lean:17:abbrev cut (c:Cn)(i j:ℕ):= coeff j (c^i)
./Shine/Perch.lean:7:abbrev dotty := 𝓝[≠] (0:ℂ)
./Dock/Dance.lean:23:abbrev drive0 (G:Gauge):= TreeN (A0 G 0)
./Plane.lean:19:abbrev field (p : Sector A) : Sector (Mode A P) := fun x=> p x.1
./ScaleForest/HeatScale.lean:27:abbrev halfP (G : Gauge) (r : ℝ) : Rip G := fun _ => Landau.choir (Swirl.Near.Fuel r) id
./Arts/Range.lean:22:abbrev lift (h:m≤n): Legs (Shore G m)→ Legs (Shore G n):= List.map (Prod.map (embA (rises h) : Cfield G m↪_) (Left h))
./Landau.lean:20:abbrev parity (i:Leg A C) := p i.1
./Latch/Sofa.lean:16:abbrev pitch (l:Legs (Mode (BH G) J)): ℤ:= fieldDim wfield l
./Motif/Receipt.lean:22:abbrev pulseX (G:Gauge): T (Mob G):= linear (Mob G) (χ G)
./Class/Cube.lean:15:abbrev token (F: Law G) (i j k:CI G):= F [S i 0,C j 0,C k 0]
./LandauCost.lean:14:abbrev wfield (a:Leg A C) := (dim a.1:ℤ)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Arc/Sky.lean:21:abbrev μhalf: Measure ℝ:= volume.restrict (Ioi 0)
./Garment/Volume.lean:16:def Goods (k:ℤ)(F:Mob G): Prop:=∀ m, Book.rank k (F m)
./Pearl/Ivy.lean:30:def Mint (n:ℕ)(V:Flats G): Coat G:= ∑ i∈ Finset.range n, Ice (n-i) (Press V i n 0)
./Rock/Stone.lean:15:def Px (m:ℕ): Measure (SectorP m):= volume
./Arc/Opp.lean:15:def Town : Set ℂ:= setOf ups
./Arts/Tall.lean:14:def Wtr (z:ℂ)(U:Rip G)(F: Mob G)(x:SectorP m): Rack G m:= trc (U m) x (F m)+(2*(z-m)) • yeast U F x -- check scalar parse
./Alps/Easy.lean:11:def amount (a:ℂ)(t:ℝ): ℂ:= Complex.exp ((t:ℂ)*a)
./Plane.lean:60:def attaches (p : Sector A) (K : Flux A P R) (F H : Row A P R) (l k : Legs (Mode A P)) : R :=
./ScaleForest/UV.lean:51:def belowCut (a : ℝ) (x : ℂ) (k : ℕ) (W : Mob G) : Mob G :=
./LandauCost.lean:13:def choir (K : Flux (Atom A) (Momentu
[... 4041 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:24:55

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; cat ScaleForest/HeatScale.lean | sed -n 1,166p; cat ScaleForest/PageOne.lean | sed -n 1,110p

description:
Read line kernels and the one-loop finite part
````

### TOOL RESULT  2026-12-29T01:24:55

````
import YM.MS.ScaleForest.TwoVertices
import YM.MS.Swirl.LandLine

/-!
# Full propagator and two parameters for the same dressing

We elect the **actual** `M=1` heat dressing of `A0`, retained IR
propagator `(1-H₁(ρ²p²))*P`, `ρ` length; zero at p=0. `halfP`, based on
the supplied `Fuel`, includes 1/2 (as do the shell kernels) and has color
identity. With the same packing of axes and ghosts this recovers the
filing's line including the FP sign at both ends. Provide the linear-length
(instead of log-length) version of the first bridge calculation too, for use
in doing the actual loop integral.
-/
set_option autoImplicit false
noncomputable section
namespace YM.MS.ScaleForest

open Function Set Filter MeasureTheory Real
open Plane Koszul Heat Flux Landau Arts Arc Spin Pilot Wire Rock Path Oceans Plum Alps Garment Color
open Book Convolve Signal Shine Hem Mell Pearl Train Dock Garment.Wick Garment.Wave GraphSum
open City (LegsK)
open Momentum
open scoped Topology ContDiff
variable {G : Gauge} {n m h : ℕ} {b : Bool}

abbrev halfP (G : Gauge) (r : ℝ) : Rip G := fun _ => Landau.choir (Swirl.Near.Fuel r) id
abbrev radial (G : Gauge) (r : ℝ) : Rip G := fun _ => LegsK id r

theorem halfP_components (r : ℝ) (p : SectorP n) (i j : Cfield G n) :
    (2 : ℂ) * halfP G r n i j p =
      (1-(( (1+r^2*p.sq)*exp (-(r^2*p.sq)) :ℝ):ℂ))* Landau.choir Swirl.Near.Tail id i j p := by
  simp only [halfP, Landau.choir, id_eq, Swirl.Near.Fuel]; split <;> rename_i h
  rw [Swirl.Near.lown p r]; ring
  simp

theorem radial_log (G : Gauge) (t : ℝ) : A0 G t = (exp t : ℂ) • radial G (exp t) := by
  funext n i j q; unfold A0; simp only [radial,LegsK, Landau.choir,Pi.smul_apply,id_eq]; split
  · exact (City.brushed ..).symm
  exact (mul_zero _).symm

theorem radial_atOne (G : Gauge) : A0 G 0= radial G 1:= by simp [radial_log]

theorem continuous_radial (i j : Cfield G n) (p : SectorP n) : Continuous fun s => radial G s n i j p := by
  unfold radial LegsK Landau.choir; split
  swap
  · exact continuous_const
  rcases i with ⟨⟨_|a,_|_⟩,θ⟩ <;> rcases j with ⟨⟨_|j,_|_⟩,κ⟩ <;>
    simp only [City.L0, id_eq] <;> try exact continuous_const
  all_goals unfold City.brush; fun_prop

theorem shell_deriv (i j : Cfield G n) (p : SectorP n) (r : ℝ) : HasDerivAt (fun s => halfP G s n i j p)
      (radial G r n i j p) r := by
  unfold halfP radial LegsK Landau.choir; split
  exact Swirl.Near.swing ..
  exact hasDerivAt_const ..

theorem propagator (s a : ℝ) (i j : Cfield G n) (p : SectorP n) :
    (∫ t in a..s, A0 G t n i j p) = halfP G (exp s) n i j p - halfP G (exp a) n i j p := by
  simp_rw [radial_log,Pi.smul_apply, smul_eq_mul, ← Complex.real_smul]; refine Eq.trans ?_
    (intervalIntegral.integral_eq_sub_of_hasDerivAt
      (a := exp a) (b:=exp s) (fun x _ => shell_deriv i j p x)
      ((continuous_radial i j p).intervalIntegrable _ _))
  exact intervalIntegral.integral_deriv_smul_comp (fun t _ => Real.hasDerivAt_exp t)
    continuous_exp.continuousOn (continuous_radial i j p)

theorem halfP_nil (G : Gauge) (n : ℕ) : halfP G 0 n=0 := by
  funext i j q; unfold halfP Landau.choir Swirl.Near.Fuel
  rw [Swirl.Near.ohLow]; split <;> simp

theorem bridgeG_smul (G : Gauge) (K : Rip G) (c : ℂ) (A B : Mob G) :
    bridgeG (c•K) A B = c • bridgeG K A B := by
  funext m w; unfold bridgeG; simp only [Pi.smul_apply,smul_eq_mul]
  let L(i j : Cfield G m)(l r : Legs (Shore G m)) := Heat.radius Landau.parity (K m) i j (A m) (B m) l r
  let V l r:= ∑ i, ∑ j, L i j l r
  change _ = c * scatter (field parity) w V
  rw [show c * scatter (field parity) w V = _ from
    (show c * scatter _ w V = allocate (field parity) w (c • V) from (map_smul (allocate ..) c V).symm)]
  apply scatter_congr
  intro l r h; unfold V L Heat.radius
  simp only [Pi.smul_apply,smul_eq_mul,Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  ring

private theorem diff_bridge (w : Legs (Shore G m)) (F H : Mob G) (r : ℝ) :
    HasDerivAt (fun v => bridgeG (halfP G v) F H m w) (b
[... 9605 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:25:01

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; sed -n 1,60p Dock/Assembly.lean | cut -c1-420; echo =====EARN; sed -n 8,40p Dock/Earn.lean | cut -c1-400; echo ====IVY; sed -n 8,40p Pearl/Ivy.lean | cut -c1-300; echo ===TRAIL; grep -rn "Trail" --include=*.lean Mell* Shine Pearl $N/Mell* 2>/dev/null| grep -E "structure|def |abbrev" | head; echo ===PLANE; sed -n 10,110p Plane.lean | cut -c1-300; echo; echo ==LANDAU; sed -n 8,80p Landau.lean | cut -c1-250; echo ==COST; sed -n 8,22p LandauCost.lean

description:
Read flow, uniqueness and basic tensor definitions
````

### TOOL RESULT  2026-12-29T01:25:02

````
import YM.MS.Dock.Clime
/-!
# Assemble Quarters into overarching perturbative series at formal ζ level
 -/
set_option autoImplicit false
noncomputable section
namespace YM.MS.Dock
open Set Filter Function Finset MeasureTheory Metric Arc Real
open Plane Koszul Heat Flux Landau Arts Pilot Spin Arc Wire Rock Path Oceans Plum Alps Garment Color _root_.YM.MS.Shine Hem Mell Logarithm Pearl Train
open Signal Book Convolve Garment.Wave Garment.Wick
open scoped Topology ContDiff Interval
variable {I A:Type}{G:Gauge}{X Y F J:Flats G}{b c:Bool}{t v r:ℤ}{n m h ℓ:ℕ}{i:ℂ}{f g p:Coat G}
abbrev Pin:=ℕ→ Prop
abbrev Drive (G:Gauge):= ℕ→ (ℕ→ Flats G) → Flats G
def sings (b:Bool) (t:ℤ) (h:ℕ) (f:Coat G) (C: Prop) (J:Flats G)(X:Flats G)(p:Coat G): Prop:= ((∃ r:ℤ,Bob b h t r J X f p)) ∧ (C→ X=0)
abbrev PathD (D:Drive G)(p:ℕ→ Flats G)(a: T (Coat G))(P:T (Coat G))(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(i:ℕ) : Prop := sings b t h (a i) (K i) (D i p) (p i) (P i)
abbrev Region (D: Drive G) (K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(a P: T (Coat G))(F:T (Flats G))(n:ℕ): Prop:= ∀ i<n,PathD D F a P K b t h i
def lowD (D E:Drive G): Prop:=∀ n f p,(∀ i<n,Pact (f i) ( p i))→ Pact (D n f) ( E n p)
lemma sings.via {P:Prop}(hP : sings b t h f P X Y p)(hp:Pact X J): sings b t h f P J Y p:= by obtain ⟨⟨n,hp',hP⟩,H⟩:= hP; exact ⟨ ⟨_, hp'.via (common hp (fun _=>EventuallyEq.rfl)), hP⟩,H ⟩
variable {P M:Pin}{D E:Drive G} {B a c' q:T (Coat G)}{F H:T ( Flats G)}
structure Ethics (D:Drive G)(P:Pin)(B: T (Coat G))(b:Bool)(t:ℤ)(h:ℕ): Prop where
   low: lowD D D
   rise n F q : Region D P b t h B q F n→∃ X: Flats G,∃ p:Coat G, sings b t h ( B n) (P n) (D n F) X p
lemma Ethics.rebar (h:Ethics D P B b t n)(m:ℕ): ∃ q F, Region D P b t n B q F m:= by
   induction m with
   | zero=> exact ⟨0,0,fun i hi=>by omega⟩
   | succ m ih=>
      obtain ⟨q,F,H⟩:=ih; obtain ⟨X,p,hX⟩:=h.rise m F q H; let G:= Function.update F m X; let Y:= Function.update q m p; refine ⟨Y,G,fun i hi=>?_ ⟩; have he:{k:ℕ}→k≤m→ Pact (D k F) ( D k G):= fun {k} hk=> h.low _ _ _ (by intro j hj; rw [show G j= F j from Function.update_of_ne (by omega : j≠m) ..]; intro j; exact EventuallyEq.rfl); unfold PathD; by_cases hL:i=m; · subst i; unfold G Y; simp only
      rw [show G i=_ from Function.update_of_ne hL .., show Y i=q i from Function.update_of_ne hL ..]; exact sings.via (H i (by omega)) (he (by omega))
lemma reune (H₀: Region D P b t h B a F m)(H₁: Region E M b t h B q H n)(he:lowD D E): ∀ i< min m n,Pact ( F i) (H i)∧a i=q i:= by
   intro k; induction k using Nat.strong_induction_on with
   | h k ih=>
      intro hk; obtain ⟨⟨s,hu,hA,hp⟩,hq⟩:= H₀ k (by omega); obtain ⟨⟨v,hv,hY,hX⟩,ha⟩:= H₁ k (by omega); exact super hu hv (pact_sym ( he k F H ( fun i hi=> (ih i hi (hi.trans hk)).1))) EventuallyEq.rfl hA hY
abbrev LPT (D:Drive G)(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(B: T (Coat G))(F:T ( Flats G))(q:T (Coat G)): Prop:= ∀ n:ℕ, PathD D F B q K b t h n
lemma Ethics.pow (hP: Ethics D P B b t h): ∃ F q,LPT D P b t h B F q:= by
    choose u V hu using Ethics.rebar hP; let F (i:ℕ) := V (i+1) i; let Q(i:ℕ):= u (i+1) i; refine ⟨ F,Q,fun i=>?_⟩; exact sings.via (hu (i+1) i (by omega)) ( hP.low i (V (i+1)) F (fun j hj=> ( reune (hu (i+1)) (hu (j+1)) hP.low j (by omega)).1 ))
lemma LPT.unique (hx:LPT D P b t h B F q)(hp:LPT E M b t h B H a)(ht:lowD D E) : q=a∧∀ i,Pact (F i) (H i):= by
    have hh (i:ℕ):= reune (fun j (h:j < i+1)=> hx j) (fun j (h:j < i+1)=> hp j) ht i (by omega); exact ⟨ funext fun i=> (hh i).2,fun i=> (hh i).1⟩
end YM.MS.Dock
=====EARN
noncomputable section
namespace YM.MS.Dock
open Set Filter Function Finset MeasureTheory Metric Arc Real
open Plane Koszul Heat Flux Landau Arts Pilot Spin Arc Wire Rock Path Oceans Plum Alps Garment Color _root_.YM.MS.Shine Hem Mell Logarithm Pearl Train
open Signal Book Convolve Garment.Wave Garment.Wick
open scoped Topology ContDiff Interval
variable {I:Type}{G:Gauge}{X Y F Z J L:Flats G}{U: Mob G}{f g p q:Coat G}{b c:Bool}{t r:ℤ}{n h ℓ:ℕ}{i:ℂ}
abbrev Return (F:Flats G)(f:Coat G)(h:ℕ): Prop:= ∀ᶠ i in dotty, Wind (fu
[... 15602 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:25:03

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; cat Motif/Receipt.lean | cut -c1-500 | head -60; grep -rlE "def χ|abbrev χ" . $N; grep -rnE "(def|abbrev) (L0|brush|Fuel|Tail|low|linear|χ|bch|ohLow)\b" . $N | cut -c1-400; grep -rn "lemma lown\|theorem lown" -A6 . | head -12; sed -n 30,60p $N/City/Lines.lean | cut -c1-300; ls Motif $N/Motif 2>/dev/null | head -60

description:
Read bare vertices and line definitions
````

### TOOL RESULT  2026-12-29T01:25:03

````
import YM.MS.Motif.Pulp
import YM.MS.Motif.Shift

set_option autoImplicit false
noncomputable section
namespace YM.MS.Motif
open Set Filter Function Finset MeasureTheory Metric Real
open Plane Koszul Heat Flux Landau Arts Book Convolve
open Literal
open scoped Topology ContDiff InnerProductSpace
variable {G:Gauge} {n:ℕ}
local notation "S"=> field ( Landau.parity ( A:=Arts.L n ) (C:=G.ColorIndex))
def quill (i j:Arts.L n): Mield G n:= jaw G n (A n G i) ( A n G j )
def top3 (G:Gauge)(n:ℕ): Rack G n:= (-(1/4):ℂ) • ∑ i:Arts.L n,∑ j:Arts.L n,(sume (G:=G) (F₀ i j) ( quill i j )+sume ( quill i j ) ( F₀ i j ))
def top4 (G:Gauge)(n:ℕ): Rack G n:= (-(1/4):ℂ) • ∑ i:Arts.L n,∑ j:Arts.L n, sume ( G:=G) (quill i j) ( quill i j )
def blazeV (G:Gauge)(n:ℕ): Chan G n→ Rack G n
 | (some p,i)=> jaw G n (A n G p) (cwave n G) i
 | (none,i)=> Sc 1 G n i
def B₁ (G:Gauge) :Mob G:= fun n=> top3 G n+ cape ( blazeV G n )
def B₂ (G:Gauge) : Mob G:= top4 G
def χ (G: Gauge) : Box (Mob G):= .single 1 (B₁ G)+.single 2 (B₂ G)
abbrev pulseX (G:Gauge): T (Mob G):= linear (Mob G) (χ G)
end YM.MS.Motif
./Vista/Bunker.lean
./Motif/Receipt.lean
./ScaleForest/DeliveryLine.lean
./City/Lines.lean:12:def brush (r:ℝ)(p:Momentum D) := r^3*exp (-(r^2*p.sq))
./City/Lines.lean:13:def L0 (r:ℝ): YMflow D
./Vista/Folk.lean:22:abbrev Tail (V:Visa I)(L:I→Side)(p:(After V L).time):= exp (-eps_gain * ( tstart p-until0 L p.1 ))
./Swirl/LandLine.lean:17:def Tail : YMflow A
./Swirl/LandLine.lean:30:abbrev Fuel (t:ℝ): YMflow A:= fun i j p=> (1-(low t p:ℂ))*Tail i j p/2
./Motif/Shift.lean:26:def linear (E:Type)[AddCommGroup E][Module ℂ E] : Box E→ₗ[ℂ] T E where
./Motif/Receipt.lean:21:def χ (G: Gauge) : Box (Mob G):= .single 1 (B₁ G)+.single 2 (B₂ G)
./Landau.lean:68:def low (r:ℝ) (p:Momentum A):= coat 0 r (fun p : Momentum A=> 1 + p.sq) p
./Garment/Wick.lean:19:def L0' (s:ℝ): Rip G:= fun _=> Landau.choir (laplace (dotLow (exp s))) id
./Swirl/LandLine.lean:23:lemma lown (p:Momentum A)(t:ℝ): low t p = (1+t^2*p.sq)*exp (-(t^2*p.sq)):= by simp only [low,coat,pow_zero, one_mul,scaling]
./Swirl/LandLine.lean-24-omit [DecidableEq A] in
./Swirl/LandLine.lean-25-lemma ohLow (p:Momentum A): low 0 p=1:= by rw [lown]; norm_num
./Swirl/LandLine.lean-26-omit [DecidableEq A] in
./Swirl/LandLine.lean-27-lemma lowers (hp:0<p.sq): Tendsto (fun t=> low t p) atTop (𝓝 0):= by
./Swirl/LandLine.lean-28-    let z(t:ℝ):= t^2*p.sq; have he : Tendsto z atTop atTop:= ?_; swap; · exact Filter.Tendsto.atTop_mul_const hp (tendsto_pow_atTop ( show 2≠0 from (by omega) )) -- signatures
./Swirl/LandLine.lean-29-    obtain hv:= tendsto_exp_neg_atTop_nhds_zero.comp he; obtain ht:= (tendsto_pow_mul_exp_neg_atTop_nhds_zero 1).comp he; simp_rw [pow_one] at ht; simp_rw [ lown, add_mul, one_mul ]; exact Eq.mp (by rw [add_zero]; rfl : ((Tendsto _ atTop (𝓝 (0+0:ℝ))))=_ ) ( hv.add ht ) -- metavars
   convert! ((hu.const_add 1).mul hu.neg.exp) using 1; rw [Pi.neg_apply]; ring
lemma lap_der (r:ℝ)(i k:Atom D)(p: Momentum D): HasDerivAt (fun t=>X0 t i k p) (X1 r i k p) r:= by
   let K: ℝ→ℝ:=fun t=> low t p; have h:= Complex.ofRealCLM.hasFDerivAt.comp_hasDerivAt r (xH r p)
   rcases i with ⟨_|i,_|_⟩ <;> rcases k with ⟨_|k,_|_⟩ <;> first| exact hasDerivAt_const ..| (unfold X1 X0; simp only [laplace, delta]; first| exact h.neg.div_const _ | (split <;> first| exact h.div_const _ | simpa only [Complex.ofReal_zero,zero_div] using hasDerivAt_const r (0:ℂ)))
lemma L_change (r:ℝ)(i k:Atom D)(p:Momentum D): Plane.Charge.change (stamp id) (L0 r) i k p=X1 r i k p:= by
   by_cases he:r=0; · subst r; rw [show L0 0 =(0:YMflow D) from ?_, show X1 0=(0:YMflow D) from ?_]; simp [Plane.Charge.change]
                      swap; · funext i j p; rcases i with ⟨_|i,_|_⟩ <;> rcases j with ⟨_|j,_|_⟩ <;> simp [L0,brush]
                      funext i j p; rcases i with ⟨_|i,_|_⟩ <;> rcases j with ⟨_|j,_|_⟩ <;> simp [brush,X1,laplace,delta]
   apply mul_left_cancel₀ (show (r:ℂ)≠0 by exact_mod_cast he); rw [lap1,← identity]; unfold Charge.change; simp_rw [mul
[... 2525 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:28:27

````
command:
cd /WORK/PC-8100049; date -u
cat > notes.md <<'E'
# notes (working memory, not public)
Start 01:15 UTC 29 Dec 2026. Files: dl/src/lean (883 Lean files, all under /YM/MS/, link dl/L), dl/subs (assessment tex + check Lean files), dl/informal/m.pdf (manuscript).
python3 (system) has numpy 2.3.4 scipy 1.16.3 sympy 1.14.0 mpmath 1.4.1.

## KEY IDEA (01:40): all orders, not only one loop
1. Source theorem `calculates_bulk` (ScaleForest/AllHistories.lean): history sum solves `leader` = flow with force program + step0. `LPT.unique`/`unique_B` (Dock/Assembly, Make/Dart). So NO graph counting for Lemma 2.
2. Fixed z generic: X_n(l;z) unit-length kernels, l = explicit loops. Unique solution smooth at p=0 (homogeneous degree nonint for l>=1), l=0 by initial condition B+P.
   Conventional C_rho kernels (alpha in [0,rho^2]) solve the same flow -> equal.
3. IR at all orders, fixed z on |z|=delta: hard momenta lambda p (N legs, nonexceptional), n soft legs O(1) with soft sum exactly 0.
   Bound |X_{N,n}(q; lambda p)| <= C (1+|q|)^K lambda^{2-N+c|z|} for n>=2. Proof by flow from M=1 to lambda. bridges with hard momentum exp small,
   bridge at momentum 0 vanishes (shell(0)=0). => n=0: lambda-derivative of scaled kernel is O(lambda^{-2+c|z|}), so limit exists.
4. R_rho(z) analytic in |z|<2delta (source finiteness), converges uniformly on |z|=delta => max principle => converges in disc, R_inf analytic at 0.
   => source counterterms make massless theory finite => = conventional MS-bar counterterms by uniqueness of pure-pole local. rate O(rho^{-2+delta'}).
5. R_inf(z) = conventional massless dimreg: large-rho expansion of alpha integrals, constant term = Speer continuation (kappa_e aux exponents), other exponents contain 2 z l_soft, l_soft>=1, so no collision.
6. Same for one marked insertion (`comet`, `computes_mark`, `unique_M`), all nonempty subset sums nonzero.
Open: scheme X conversion, several marks / contact terms, OPE coefficients.
E
echo "# Log (times from date -u)

- $(date -u '+%Y-%m-%d %H:%M') Start. Public issue search: no new post on block YM-D8. Pinned Lean source and assessment downloaded for reading." > out/log.md
cd dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS
for d in Trail Blink Live Lean Merg Cool Ice mer Cap0 SeedP ocean Ccy blast explode tapeL tapeB Hist ups Spotty Rent Press speed Curve Bless progress cPos restore carpet OfRank Sewable; do grep -rnE "(def|structure|abbrev|class) $d\b" . $N | cut -c1-420; done; cat Alps/Easy.lean | sed -n 8,18p; sed -n 45,75p ScaleForest/UV.lean; sed -n 175,190p ScaleForest/Sew.lean;  sed -n 14,60p Train/Profile.lean | cut -c1-300

description:
Save notes and look up remaining source definitions
````

### TOOL RESULT  2026-12-29T01:28:28

````
Tue Dec 29 01:28:27 UTC 2026
./Hem/Goal.lean:25:structure Trail (F J:Mob G)(a:ℂ): Prop where
../../YangMills/WilsonProof/NativeSupport/YM/MS/Heat/Health.lean:18:def Trail (l: tagSmooth E A P): Prop:= ∀ i∈l, ContDiff ℝ ∞ i.2
./Vibe/Escape.lean:39:abbrev Blink (b:Bool)(V:Flats G)(r:ℤ): Prop:=∀ᶠ i in dotty,∀ n, zeroTest b (V n i) r
./Shine/Heart.lean:12:abbrev Live (f:ℂ→Mob G): Prop:=∃ H:Mob G, Lift f H
../../YangMills/WilsonProof/NativeSupport/YM/MS/Pearl/Flats.lean:26:abbrev Merg (F:Flats G) : Prop:= ∀ i,mer (F i)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Purity.lean:16:abbrev Cool (f:ℂ→ Mob G): Prop:= f∈cone G
./Shine/Purity.lean:10:def Ice (m:ℕ)(F:Mob G)(i:ℂ): Mob G:= i⁻¹^m • F
../../YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Mud.lean:25:def mer (f:ℂ→Mob G): Prop:= ∃ n:ℕ, altitude n f
./Dock/Hearth.lean:15:structure Cap0 (b:Bool)(i r:ℤ)(F:Coat G): Prop where
./Train/Hosts.lean:32:abbrev SeedP (P:Coat G→Prop)(F:Flats G): Prop:=∀ i, P (F i)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Rock/Stone.lean:50:def ocean (z:ℂ)(U:Rip G)(f:Mob G):Mob G:= fun _ l=> spout z U f (ray l) (1:ℝ)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Heat/OneLoop.lean:17:abbrev Ccy (K:Flux A P ℂ)(F:Row A P ℂ)(μ:Measure P): Row A P ℂ:= fun w=> ∫ q,trc K q F w ∂μ
./Train/Lark.lean:19:def blast (n:ℕ)(M:MH (Coat G)): MH (Flats G):= Finsupp.lsum ℂ fun i:ℕ=> (Finsupp.lsingle (i+n):Coat G→ₗ[ℂ] Flats G).comp M
./Train/Lark.lean:32:def explode (M:Signal.Pair (Coat G)) : Signal.Pair ( Flats G):= Finsupp.lsum ℂ fun i:ℕ=> {
./Train/Lark.lean:14:def tapeL (M:ℂ→ MH (Mob G)) : MH (Coat G) := { toFun x z:= M z (x z),map_smul' c x:= funext fun i=>map_smul (M i) c (x i),map_add' x y:= funext fun i=> map_add (M i) (x i) (y i) }
./Train/Lark.lean:15:def tapeB (M: Oceans.Pair G) : Signal.Pair (Coat G) where
./ScaleForest/CloseBlock.lean:23:abbrev Hist (G : Gauge) (b : Bool) (h : ℕ) := List (GraphSum G b h)
./Arc/Pumps.lean:9:def ups (S:ℂ): Prop := 0<2*S.re+1
./Train/Hosts.lean:13:abbrev Spotty (f g:Coat G): Prop:= f=ᶠ[dotty] g
./Pearl/Flats.lean:15:abbrev Rent (F:Flats G)(j:ℕ): Prop:= ∀ i, altitude j ( F i)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Pearl/Flats.lean:13:def Press (v: Flats G)(j m:ℕ)(y:ℝ): Mob G := v.sum fun ℓ x=>priceY j m ℓ x y
./Alps/Mattel.lean:26:abbrev speed (u:ℝ→ Mob G)(H:Mob G)(t:ℝ): Prop:=∀ m l, HasDerivAt (fun i:ℝ=> u i m l) (H m l) t
./Alps/Mattel.lean:22:structure Curve (v:ℝ→ Mob G)(Y:Mob G)(t:ℝ): Prop where
../../YangMills/WilsonProof/NativeSupport/YM/MS/Hem/Choose.lean:47:def Bless (n ℓ:ℕ)(i:ℂ)(F:Mob G): Mob G:= progress (n+1) (vamp i n ℓ) F + if ℓ=0 then 0 else cPos (n+1) (vamp i n ℓ) F
./Hem/Rita.lean:15:def progress (k:ℕ)(i:ℂ)(F:Mob G) : Mob G:= mend (fun t=> wood k i t F) 0
../../YangMills/WilsonProof/NativeSupport/YM/MS/Hem/Choose.lean:41:def cPos (n:ℕ) (x:ℂ)(F:Mob G): Mob G:= ∑ i∈Finset.range n,(x+i)⁻¹ • Tad F i -- j redundant remove
./Arc/Pumps.lean:13:def carpet (μ:Measure G)(f:(G×ℝ)×E→ F): Tree E F:= fun p=> ∫ x,f ((x,p.1),p.2) ∂μ
./ScaleForest/Sew.lean:59:abbrev OfRank (r : ℤ) (X : Flats G) := SeedP (fun f => To f (good r G)) X
./ScaleForest/Sew.lean:55:structure Sewable (b : Bool) (r : ℤ) (h : ℕ) (f : Coat G) (X : Flats G) : Prop where
open scoped Topology ContDiff
variable {G : Gauge} {A P : Type} [NormedAddCommGroup P] [NormedSpace ℝ P] {m : ℕ}

def amount (a:ℂ)(t:ℝ): ℂ:= Complex.exp ((t:ℂ)*a)
def mass (l:Legs (Mode (Cfield G m) P)): ℤ:= fieldDim wfield l
def sr (t:ℝ) : Legs (Mode A P)→ Legs (Mode A P):= List.map (fun i=> (i.1,Real.exp t • i.2))
def plow (a:ℂ)(t:ℝ)(F:Mob G): Mob G := fun _ l=> amount (a+(mass l:ℂ)) t * F _ (sr t l)
end YM.MS.Alps

/-- Mellin integral at *both* cutoffs. No pole extraction. -/
def finiteIntegral (a s : ℝ) (x : ℂ) (W : Mob G) : Mob G :=
  fun _ w => ∫ t in a..s, plow x t W _ w

/-- Below-cutoff Taylor power integrals. Use with nonsingular denominators. -/
def belowCut (a : ℝ) (x : ℂ) (k : ℕ) (W : Mob G) : Mob G :=
  ∑ j ∈ Finset.range k, (x + j)⁻¹ • amount (x + j) a • Tad W j
[... 5421 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:28:38

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS
sed -n 15,40p Hem/Goal.lean | cut -c1-350; echo ==HEART; sed -n 8,24p Shine/Heart.lean | cut -c1-300; echo ==MUD; sed -n 10,40p $N/Shine/Mud.lean | cut -c1-300; echo ==PUR; sed -n 8,24p Shine/Purity.lean $N/Shine/Purity.lean | cut -c1-300; echo ==HEARTH; sed -n 10,40p Dock/Hearth.lean | cut -c1-350; echo ==EXCH; sed -n 8,30p Rock/Exchange.lean | cut -c1-300; echo ==VOL; sed -n 10,45p Garment/Volume.lean | cut -c1-300; for d in kPrice rPrice Lift Pure Symm altitude vampV Pick Tame Tune tune lawless zeroTest To good grade; do grep -rnE "(def|structure|abbrev|class) $d\b" . $N | cut -c1-420; done; sed -n 30,60p ScaleForest/Sew.lean

description:
Read regularity classes used by the flow solution
````

### TOOL RESULT  2026-12-29T01:28:38

````
lemma frame_time (p:ℝ): plow x p (progress n x W)=mend (fun s=>wood n x s W) p:= by
    funext m l; change Alps.amount _ p * (∫ t in Iic (0:ℝ), wood n x t W m (sr p l))=_; rw [← integral_const_mul]; change (∫ t in Iic (0:ℝ), plow x p (wood n x t W) m l)=_ ; simp_rw [word]; unfold mend; obtain he:= (measurePreserving_add_left (MeasureSpace.volume:Measure ℝ) p).setIntegral_preimage_emb (Homeomorph.addLeft p|>.measurableE
lemma frame_lim : Wind (fun t=> plow x t (progress n x W)) atBot 0:= by
    intro m l; simp_rw [frame_time]; exact tendsto_integral_Iic_zero tendsto_id -- check start
lemma frame_inv (h:kPrice W)(hp:0<x.re+n)(s:ℝ) : speed (fun t=> plow x t (progress n x W)) (wood n x s W) s:= by
    intro m l; let F(t:ℝ):=wood n x t W m l; simp_rw [frame_time,mend]; obtain hz:Continuous F:= sturdy_wood h l; have hv := frame h hp;
    let H (t:ℝ):= ∫ x in Iic t,F x; change HasDerivAt H (F s) s; rw [show H=(fun t=> (∫ x in (0:ℝ)..t, F x)+ H 0) from funext (fun i=> sub_eq_iff_eq_add.mp (intervalIntegral.integral_Iic_sub_Iic (hv 0 m l) (hv i m l)))]; exact ( intervalIntegral.integral_hasDerivAt_right (hz.intervalIntegrable _ _) hz.aestronglyMeasurable.stronglyMeasurable
lemma senior_c (h:kPrice W)(s:ℝ) : speed (fun t=> plow x t (Tad W n)) ((x+n) • (plow x s (Tad W n))) s:= by
    intro m l; simp_rw [move_tad h]; convert (amountD (x+n) s).mul_const (Tad W n m l) using 1; rfl; rfl; exact mul_assoc (x+n) (amount (x+n) s) (Tad W n m l) |>.symm
-- package ODE
structure Trail (F J:Mob G)(a:ℂ): Prop where
   derive s: speed (fun s=> plow a s F) ( plow a s J) s
-- ∆ phase later
namespace Trail
variable {L R T: Mob G}
lemma plus (h:Trail W S x)(hv:Trail L R x): Trail (W+L) (S+R) x:= by constructor; intro i; simp_rw [← cert,map_add]; exact speed_add (h.derive i) (hv.derive i)
lemma smul (h:Trail W S x)(q:ℂ): Trail (q • W) (q • S) x:= by constructor; intro t; simp_rw [← cert,map_smul]; exact speed_mul (h.derive t) q
lemma zero : Trail (0:Mob G) 0 x:= by constructor; intro s; simp_rw [← cert,map_zero]; exact fun _ _=> hasDerivAt_const _ _ -- check
lemma prog_p (h:kPrice W)(hp:0<x.re+n): Trail (progress n x W) (Hem.clear n W) x:= ⟨ frame_inv h hp ⟩
lemma u_pose (h:kPrice W): Trail (Tad W n) ((x+n) • Tad W n) x := ⟨fun s=> by rw [← cert,map_smul]; exact senior_c h s⟩
end Trail
end YM.MS.Hem.Mell
==HEART
open Plane Koszul Flux Landau Arts Arc Wire Rock
open scoped Topology ContDiff
variable {G:Gauge} {R:ℝ} {F H:Mob G} {x:ℂ→ℂ} {f g:ℂ→ Mob G}
abbrev Lift (f:ℂ→Mob G)(H:Mob G): Prop:=∃ g:ℂ→Mob G,∃ R:ℝ,0<R ∧ Hol (disc R) g ∧ g=ᶠ[dotty] f ∧ g 0=H
abbrev Live (f:ℂ→Mob G): Prop:=∃ H:Mob G, Lift f H
def slip (f:ℂ→Mob G)(H:Mob G)(x:ℂ): Mob G:= x⁻¹ • (f x-H)
namespace Lift
lemma trim (h:Hol (disc R) f)(hr:0<R): Lift f (f 0):= ⟨f,R,hr,h,EventuallyEq.refl .., rfl⟩
lemma congr (h:Lift f F)(he:f=ᶠ[dotty] g): Lift g F:=by obtain ⟨p,R,hr,h,Hx,Hz⟩:=h; exact ⟨p,R,hr,h,Hx.trans he,Hz⟩
lemma hols (h:Lift f F): Live (slip f F):= by
    obtain ⟨g,R,hR,h,ht,rfl⟩:=h; refine ⟨_,Lift.congr (trim (HolG h hR) hR) ?_⟩; filter_upwards [ht,dotty_non] with i hi hI; unfold slip; rw [hung hI,hi] -- hi xf def Prop
end Lift
end YM.MS.Shine
==MUD
open Set Filter Function Finset MeasureTheory Metric Arc
open Plane Koszul Heat Flux Landau Arts Pilot Spin Arc Wire Rock Path Oceans Plum Alps Garment Color
open scoped Topology ContDiff
variable {I:Type}{G:Gauge}{b:Bool}{D W:Set ℂ}{R T:ℝ}{c:ℂ}{F H:Mob G}{U:Rip G}{x:ℂ→ℂ}{f g:ℂ→ Mob G} {k:ℤ} {m n:ℕ}
lemma Lift.cycle (h:Lift f F)(hp:Knot b U)(he:∀ᶠ i in dotty, Sturdy b (f i)): Lift (fun i=> ocean i U (f i)) (ocean 0 U F):= by
    obtain ⟨x,R,hr,hx',hH,rfl,Hx⟩:= Lift.spin h he; obtain ⟨T,ht,hV⟩:= dotty_mem.mp high0; let A:= min R T; let D:= disc A; have hA :0<A:= lt_min hr ht; have hh:D⊆disc R:= ball_subset_ball (min_le_left ..);
    refine Lift.congr (Lift.trim ( wind_he (u:=fun _=>U) ( hx'.mono hh) (Hop.crate hp.price) (fun i hi=> ?_) (fun i hi=> Hx i (hh hi)) (fun _ _=>hp.token) isOpen_ball ) hA) ?_
    · by_cases he:i=0; · rw [he]; simpa us
[... 12965 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:28:39

````
command:
cd /WORK/PC-8100049/dl/subs; grep -n -iE "all-order|forest|continuation comparison|remains open|length.*infinity|\\\\rho *\\\\to|infrared" november-matching-assessment.tex | cut -c1-330 | head -60

description:
Find what the assessment says about all orders and the infrared limit
````

### TOOL RESULT  2026-12-29T01:28:39

````
7: pdftitle={Initial draft assessment: All-orders perturbative matching},
14:\fancyhead[L]{\small All-orders perturbative matching}
26:{\large All-orders perturbative matching}\par
143:regulator removal and infrared-cutoff removal in the graph definition are
220:removes the dimensional regulator and then sends the retained infrared
221:length to infinity. The existence of these limits is established by separate
258:Gauge vertices & Derivatives of $-gF_0Q/2-g^2Q^2/4$ in the submitted color metric. & Density identities checked in Lean; tensors derived and tested by exact algebra. Generic Lean tensor comparison remains open.\\[4pt]
259:Subtraction & Pure-pole subtraction in \eqref{eq:scheme}, with child counterterms included in each summed scale sector. & Forest identity, ghost finite value and gluon finite value checked; box compared analytically. Conventional all-order forest/continuation comparison remains open.\\[4pt]
446:\code{Outlook.four} and taken to its infrared limit. It covers every nonzero
508:opposite sign. The integral has no infrared divergence at these momenta;
625:For infrared length $\rho=e^s$, the scalar full line is
644:\subsection{Dimensional continuation, subtraction and infrared limit}
676:The removal of the infrared cutoff does not introduce a finite shift.
678:least one exponentially decreasing $H(\rho^2(k+jp)^2)$. It is also infrared
690:then take $\rho\to\infty$. Combining this with the sector sum gives
778:\item \textbf{Connect subtraction and the infrared limit.}
820:and infrared limit. The earlier trace diagnostics are retained below.
893:infrared poles; the reduction is an identity of meromorphic integrals,
1016:all-orders reference identification. The finite $1/3$ contribution remains
1159:\code{GraphSum.forest_germ} proves equality with the recursively enumerated
1161:complements. The theorem is for the source's scale-ordered forest
1163:incidence-graph forest prescription.
1182:The remaining all-order comparison with conventional dimensional
1187:the comparison prescription is stated, forest equivalence and the
1201:indicated. In \code{ScaleForest/Optics.lean}, \code{common_label},
1292:completed an independent all-order equivalence proof.
1315:\code{integrateRen}; \code{ScaleForest/Quotients.lean} defines the recursive
1316:contracted-history sum and proves \code{forest_germ}. The complement retains
1317:the regulator. \code{ScaleForest/Glue.lean} defines \code{innerTrace} and
1324:constructs \code{OpenAxis.Plot}; \code{YM/MS/ScaleForest/Optics.lean}
1369:one finite projection with an independent forest calculation. Record any
1407:review. The all-orders flow and composite-operator literature~\cite{fhh,fh} supplies
1436:Ghost-box source rules & Under \code{YM/MS/ScaleForest/}: \code{Ordered.lean}, \code{Glue.lean}, \code{AllHistories.lean}, \code{Reaching.lean}, \code{Entry.lean}, \code{Halves.lean}, \code{HeatScale.lean}, \code{TwoVertices.lean} and \code{PageOne.lean}. Koszul allocation is in \code{YM/MS/KoszulAllocate.lean}; the radial 
1437:Gluon trace and sewing & \code{YM/MS/Landau.lean}: \code{precision}. \code{YM/MS/Arts/Tall.lean}: \code{yeast}. \code{YM/MS/ScaleForest/Glue.lean}: \code{innerTrace}, \code{closeG_integer}. \code{YM/WilsonMS/Beta/Flash.lean}: \code{field_W}. \code{ScaleForest/TracedCubic.lean}, \code{LoadB.lean}, \code{Bubbles.lean}: \code{
1475:only. It does not prove a conventional all-order forest equivalence.
1529:\emph{All-order bounds for correlation functions of gauge-invariant
1536:\emph{All-order existence of and recursion relations for the operator
1539:An all-order OPE comparison relevant to the scope of the reference.
````

### TOOL CALL Bash  2026-12-29T01:28:42

````
command:
cd /WORK/PC-8100049/dl/subs; sed -n 95,232p november-matching-assessment.tex; echo -----; sed -n 1140,1200p november-matching-assessment.tex

description:
Read how the assessment defines the reference and what it leaves open
````

### TOOL RESULT  2026-12-29T01:28:42

````
For every finite $N$, derivative order $j$, tuple of degree cutoffs, and
compact set $K$ of separated shapes, there are $A$ and $r_0>0$ such that
\begin{equation}\label{eq:matching}
 \left\|D_x^\ell\left[
 S_{\sigma,r}(v;x,o)-\sum_{k=0}^{N}g_X(r)^k C^X_{n,k}(v;x)
 \right]\right\|
 \le A\prod_i\|v_i\|_{\rm coeff}\,|g_X(r)|^{N+1}
\end{equation}
for $0<r<r_0$, $x\in K$, $0\le\ell\le j$, all allowed fields, all centers
and all the indicated phases. The constants may depend on $N,j,K$ and the
degree cutoffs, and are uniform in the fields, phase, center and point.
The derivatives act on the shape variables $x$ at fixed $r$.

The $C^X_{n,k}$ are defined from continuum graph coefficients followed by a
fixed conversion to the position-calibrated scheme $X$, independently of
the correlations on the left side. Equation~\eqref{eq:matching} asserts an
asymptotic expansion at every fixed finite order. It gives no bound uniform
in $N$ and makes no claim of convergence or Borel summability. The index $k$
counts coupling powers; a one-loop four-gluon contribution, for example,
occurs at order $g^4$.

\subsection{OPE, stress, and order of limits}

For every finite output cutoff $h$, sum the actual OPE channel fields through
that degree and pull the output back by $J_r^{-1}$. The result
$\mathcal C_r^{\le h}$ satisfies the analogous coefficient-norm estimate
\begin{equation}\label{eq:ope}
 \left\|\mathcal C_r^{\le h}(v;x,o)
 -\sum_{k=0}^N g_X(r)^k C_{\mathrm{OPE},k}^{X,\le h}(v;x)\right\|_{\rm coeff}
 \le A\prod_i\|v_i\|_{\rm coeff}|g_X(r)|^{N+1}.
\end{equation}
The full formulation also controls shape derivatives by testing against the
dual unit ball, uniformly in the center. The output degree $h$ and coupling
order $N$ are independent quantifiers. The channels form a basis of the
whole finite output space. The reference OPE is uniquely characterized by
tests against arbitrary exterior insertions. This OPE clause has no phase
index of its own.

The stress tensor is compared with the normalized Ward stress series. Its
remainder, after engineering rescaling, inverse-frame transport and testing
against linear functionals, is $o(g_X^N)$. The stress clause does not include
the derivative estimate~\eqref{eq:matching}. The full theorem also contains
smeared separated tests and bounds on phase differences by powers of $r$,
consistent with agreement to all fixed coupling orders.

The construction first takes its lattice ultraviolet limit at fixed period,
then a selected large-volume limit. The limit $r\downarrow0$ in
\eqref{eq:matching} is taken within that continuum hierarchy. Dimensional
regulator removal and infrared-cutoff removal in the graph definition are
separate, sequential operations. The theorem does not itself identify
contact terms or prove uniqueness of all nonperturbative volume limits.

\section{Reference perturbation theory}
\label{sec:conventions}

The intended conventional reference is pure Euclidean Yang--Mills theory
in Landau gauge, with Faddeev--Popov ghosts and dimensional minimal
subtraction in the scale convention below. The comparison with the submitted
definitions is summarized in Section~\ref{sec:dictionary}.

\subsection{Action and Feynman rules}

Use the submission's invariant color inner product, an orthonormal real
basis, and $[T_b,T_c]=f^{bc}{}_{a}T_a$. This fixes the color normalization,
including $C_A$. Let $g$ be the formal scalar coupling, before conversion
to $g_X(r)$. Set
\begin{align}
 F^a_{\mu\nu}&=F^a_{0,\mu\nu}+gQ^a_{\mu\nu},&
 F^a_{0,\mu\nu}&=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu,\nonumber\\
 Q^a_{\mu\nu}&=f^{bc}{}_{a}A^b_\mu A^c_\nu,&
 (D_\mu c)^a&=\partial_\mu c^a+g f^{bc}{}_{a}A^b_\mu c^c.
\end{align}
For positive $\xi$, the Euclidean action fixing our signs is
\begin{equation}\label{eq:action}
 S_\xi=\int d^4x\left\{\frac14 F^2+
 \frac{(\partial\cdot A)^2}{2\xi}
 +(\partial_\mu\bar c^a)(D_\mu c)^a\right\},\qquad\text{weight }e^{-S_\xi}.
\end{equation}
The reference is defined using the transverse cova
[... 6705 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:28:48

````
command:
cd /WORK/PC-8100049/dl/subs; sed -n 1190,1345p november-matching-assessment.tex

description:
Read the assessment on composite insertions and correlations
````

### TOOL RESULT  2026-12-29T01:28:48

````
\subsection{Local fields, composite insertions, and OPE}

The public labels are gauge-invariant free on-shell curvature-jet
polynomials. The graph correlation expands a label in a finite basis and
uses the actual insertion polynomial chosen by \code{OpenAxis.Plot}.
The source then constructs the marked kernels and their counterterms.
This is more specific than assigning an arbitrary perturbative series to
each label.

A stronger internal identification is available than the previous table
indicated. In \code{ScaleForest/Optics.lean}, \code{common_label},
\code{common_column} and \code{common_native} identify the OpenAxis and
JRad insertion constructions, including their auxiliary-dimensional
components, before applying measured field frames. Thus agreement is not
merely equality of four-dimensional labels after forgetting evanescent
data. The corresponding uniqueness theorems identify the marked Laurent
germs on these inputs.

For the public OPE, \code{HasChannelBasis} requires the channels through
the output cutoff to form the whole finite field space. \code{measuredOPE}
applies the inverse measured frame to the summed physical output.
The estimate tests the full coefficient norm and the dual unit ball;
it is not just an equality of vacuum expectations. The reference OPE is
characterized by arbitrary exterior insertions.

\emph{Assessment.} The internal label and insertion bridges are stronger
than ``definitions located.'' The unresolved external comparison concerns
the meaning of the renormalized operators. In particular, a free label
such as $F_0^2$ does not by its name identify a conventional interacting
normal product $[F^2]_{\MS}$: the covariant completion, mixing, equation-of-motion
terms and continuation must be compared. Human review should decide whether
the claimed physical operator system is the intended one, and whether the
separated-point scope is made explicit. Contact identities and an arbitrary
off-shell operator algebra do not follow from this OPE statement.

\subsection{Wilson normalization and calibration}

The public lattice law has precisely the normalized Wilson density
$\exp(-\beta\sum_p[1-\Re\tr(U_p)/d_{\rm rep}])$ against product Haar
measure, with each positively oriented plaquette counted once.
\code{energy_eq}, \code{law_eq} and \code{moment_eq} in
\code{WilsonBridge.lean}
identify the public formulas with the internal energy, measure and finite
moments. \code{AdmissibleLattice} also retains the native insertion
coordinates. These checks rule out a discrepancy at this public interface;
they do not by themselves check the full renormalization construction.

Independently, for a smooth anti-Hermitian connection $\mathcal A$,
the plaquette has logarithm $a^2\mathcal F_{\mu\nu}+O(a^3)$. Its trace gives
\[
 1-\Re\tr U_p/d_{\rm rep}
  =\frac{a^4}{2}|\mathcal F_{\mu\nu}|^2+O(a^5).
\]
Summing $\mu<\nu$ produces $\tfrac14\sum_{\mu,\nu}\mathcal F_{\mu\nu}^2$.
Writing $\mathcal A=gA$ and $\beta=g^{-2}$ therefore gives the canonical
action used above at leading order. The exact finite tests multiply the
four link exponentials through degree four for affine noncommuting SU(2)
fields. Their $a^4$ coefficients are $2$, $71$, $7$, and $129/2$, each equal
to $|\partial_\mu\mathcal A_\nu-\partial_\nu\mathcal A_\mu+
[\mathcal A_\mu,\mathcal A_\nu]|^2/2$. This checks the trace, orientation,
derivative and commutator factors in nontrivial cases; it is not an estimate
uniform over fluctuating lattice fields.

The public calibration is also restrictive. Its coupling is an exact signed
triangle measurement divided by a fixed $c_T$, rather than an adjustable
parameter chosen separately for each coefficient. The field frame solves
fixed position normalization conditions. The reference is fixed before
the hierarchy, and a hierarchy's frame and coupling are fixed before the
perturbative order. \code{Reference.scheme_unique} proves uniqueness for
the prescribed group menu. Higher-order tuning preserves earlier orders
in \code{
[... 5112 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:28:50

````
command:
cd /WORK/PC-8100049; cat > probe/i.py <<'E'
import json
d=json.load(open('input/related_issues.json'))
for x in (d if isinstance(d,list) else d.get('issues',[])):
    b=x.get('body') or ''
    n=x.get('number')
    if n==6433:
        print(n,len(b)); print(b[1200:7500])
E
python3 -I probe/i.py; head -c 1500 probe/i.py >/dev/null; which gs pdftoppm qpdf mutool java node | head

description:
Read the all-orders claims in issue 6433
````

### TOOL RESULT  2026-12-29T01:28:50

````
6433 17496
al puts $1 - e^{-u}$ on $\delta_{MN}$; equating `City.L0` with conventional unbounded Landau-gauge $\overline{\mathrm{MS}}$ remains open.

### Claim

partial result

### Checker verdict

No automated platform checker (`no-checker`; expert review). Self-contained verification reproduced in the pinned repository: `./check_lean.sh` passes from scratch under Lean 4.35.0 (`warningAsError = true`, zero external dependencies across 3 modules `SchemeXConversion`, `ForestBijection`, `ExactBenchmarks`; 2,896 lines, `0` `sorry`, 29 `#print axioms` checks reporting only `[propext, Classical.choice, Quot.sound]` or subset), and `python3 -I -B check.py` passes all 9 required pure-stdlib suites (`0` failures, including 240 pseudographs / 49,348 marked histories, first-principles $D$-dimensional 4-gluon contraction and Fourier–Laurent derivation of $T_\infty(p)$ with $P_{\mu\nu} = p^2\delta_{\mu\nu}$ and $Q_{\mu\nu} = p_\mu p_\nu$, 54-digit Clausen quadrature, and 6 negative/tamper controls).

### Earlier submissions this builds on

Contextualized against the pinned November 2026 Lean submission (`yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`) and the 25 November 2026 working assessment (`yang-mills-group/submissions`, commit `923ac56b962c3981c9068f0b47ef47eb6ae3e9d7`). Prior `PC-141` Layer-D submissions `#4998` and `#4275`, `#4435`, `#4807` evaluated one-loop four-leg ghost-box diagrams (`YM-D12`).

### Result

For four-dimensional pure Euclidean Yang–Mills theory with a compact simple gauge group $G$ ($D = 4 + 2z = 4 - 2\epsilon$, $L = g^2/(16\pi^2)$, $\bar{\mu}^2 = 4\pi e^{-\gamma_E}\mu^2$), we establish four self-contained theorems (full exposition in [`proof.md`](https://github.com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/proof.md) and [`paper/main.pdf`](https://github.com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/paper/main.pdf)):

1. **Theorem 1 (Combinatorial Pseudograph Forest Bijection and Proper-Time BPHZ Properties):**
   - *(Machine-checked combinatorial bijection on finite pseudographs):* Constructs an explicit two-sided bijection (`YMD8.Forest.DisjointFamily.graft_split`, `split_graft` in `ForestBijection.lean`; tested across 240 pseudographs and 49,348 marked histories in `check.py` Suite 1) between marked deletion hierarchies $(H, A)$ and quotient-plus-graft hierarchy tuples on arbitrary finite connected pseudographs (allowing parallel edges and self-loops), together with graph-theoretic bridge inheritance (`IsBridge.inherited_by_subgraph`).
   - *(Analytic proper-time properties for the independent prescription):* Proves analytically for our independent proper-time prescription (Section 2) joint Symanzik Mellin continuation, BPHZ forest equivalence, 1PR bridge counterterm vanishing via $U_\gamma = U_{\gamma_1}U_{\gamma_2}$, and Lowenstein–Speer $O(R^{-2}(\log R)^L)$ proper-time infrared cutoff decay on separated configurations.
2. **Theorem 2 (Unconditional Free Reflected Positivity, Conventional Finite-Probe OPE, and Formal Scheme-$X$ Calibration):** Using the universal harmonic jet identity $d(\iota_x F) = (j+2)F$, $\Delta(x \wedge \iota_x F - \frac{1}{2}|x|^2 F) = 0$ on $\mathbb{R}^4$ (`probes_harmonic_cancellation`), proves strict positive definiteness of the free reflected two-point matrix $G_w(0)$ at every weight $w \ge 0$, constructs the conventional Landau-gauge $\overline{\mathrm{MS}}$ finite-cutoff OPE $O^{\mathrm{inc}}_{n,h,k}$ unconditionally via Mellin residues on separated clusters, and establishes uniqueness of the formal scheme-$X$ conversion $\Phi = (g(g_X), Z(g_X))$ mapping $(C^{\mathrm{inc}}, O^{\mathrm{inc}}) \mapsto (C^{\mathrm{inc},X}, O^{\mathrm{inc},X})$ on separated points (with one-loop Ward cancellation $c_A + c_B = 0$; diagonal contact terms excluded).
3. **Theorem 3 (Formal Scheme-$X$ Lift-Change Algebra and Conditional Covariant L
[... 2323 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:29:00

````
command:
cd /WORK/PC-8100049; python3 -I - <<'E'
import json,re
t=json.load(open('dl/api/tree1.json'))['tree']
p=[x for x in t if x['type']=='blob' and x['path'].endswith('.lean')]
for pat in ['Outlook','OpenAxis','MSConv','MSPos','Plot','Reference','Position/','Matching','PerturbativeMatching']:
    m=[(x['path'],x['size']) for x in p if pat in x['path']]
    print(pat,len(m),m[:14])
E
cd dl/L/YM/MS; grep -rln "Outlook" . | head; grep -rnE "(def|structure|abbrev) four\b" . | head -5; grep -n -iE "Outlook|MSConversion|correlation" /WORK/PC-8100049/dl/subs/all-orders-statement-review.md | cut -c1-400 | head -30
sed -n 436,470p /WORK/PC-8100049/dl/subs/november-matching-assessment.tex

description:
Locate files that define the reference correlations
````

### TOOL RESULT  2026-12-29T01:29:01

````
Outlook 1 [('lean/YM/AllOrder/Catch/Outlook.lean', 7230)]
OpenAxis 0 []
MSConv 1 [('lean/MSConversion.lean', 6669)]
MSPos 7 [('lean/MSPositionCubic.lean', 4184), ('lean/MSPositionFrame.lean', 6431), ('lean/MSPositionLabels.lean', 4589), ('lean/MSPositionPrescription.lean', 1338), ('lean/MSPositionScreens.lean', 4391), ('lean/YangMills/WilsonProof/NativeSupport/MSPositionCubic.lean', 439), ('lean/YangMills/WilsonProof/NativeSupport/MSPositionLabels.lean', 720)]
Plot 31 [('lean/YM/FormalBulk08/Lotus/Plot.lean', 4479), ('lean/YM/FormalOPE/RG10/Gists/Plot.lean', 3085), ('lean/YM/Integration/QLocalFullSupportPlot.lean', 6653), ('lean/YM/Integration/WilsonMacroscopicRichWatchPlot.lean', 2626), ('lean/YM/Integration/WilsonSeparatedPlottedExterior.lean', 6427), ('lean/YM/Integration/WilsonSurveyedColorPlot.lean', 4634), ('lean/YM/OPE/Log/PricePlot.lean', 4696), ('lean/YM/OPE/Trees/Plot.lean', 6734), ('lean/YM/PhysicalNext/AFTERNOON_INTERACTING_RANK_COMPARISON/Opacity/Plotter.lean', 9131), ('lean/YM/PhysicalNext/RG_NEXT_COMPLETE_REPEATABLE_NONLINEAR_STEP/Malachite/Plot.lean', 8105), ('lean/YM/Push/COMMON_WITNESSES/Plot.lean', 8538), ('lean/YM/RG08/Plot/Alto.lean', 6232), ('lean/YM/RG08/Plot/Atelier.lean', 8884), ('lean/YM/RG08/Plot/Brook.lean', 5354)]
Reference 26 [('lean/MSReference.lean', 496), ('lean/YM/FrontierTrace/Shear/Reference.lean', 6374), ('lean/YM/Integration/WilsonGraphGroupPositionReference.lean', 4645), ('lean/YM/Integration/WilsonLimitConstruction/FundedPhysicalConnectedReference.lean', 3436), ('lean/YM/Integration/WilsonOriginalCensusFiledFlatReference.lean', 10241), ('lean/YM/Integration/WilsonOriginalClubSourceReference.lean', 3172), ('lean/YM/Integration/WilsonOriginalPublicRelativeGramReference.lean', 3626), ('lean/YM/Integration/WilsonOriginalReceivedFiledReference.lean', 8277), ('lean/YM/Integration/WilsonPhysicalExteriorSlotReference.lean', 5161), ('lean/YM/Integration/WilsonPhysicalStationReferenceSalary.lean', 4347), ('lean/YM/Integration/WilsonRootedNonflatReference.lean', 6735), ('lean/YM/Integration/WilsonThermometerMarchReference.lean', 3141), ('lean/YM/Integration/WilsonThermometerReferenceGrowth.lean', 3145), ('lean/YM/Integration/WilsonThermometerReferenceMesh.lean', 1677)]
Position/ 51 [('lean/YM/FVA2/Position/Ace.lean', 4307), ('lean/YM/FVA2/Position/Brass.lean', 6300), ('lean/YM/FVA2/Position/Browse.lean', 9763), ('lean/YM/FVA2/Position/Column.lean', 8125), ('lean/YM/FVA2/Position/Echo.lean', 5930), ('lean/YM/FVA2/Position/Favors.lean', 8537), ('lean/YM/FVA2/Position/Flight.lean', 3823), ('lean/YM/FVA2/Position/Frugal.lean', 11233), ('lean/YM/FVA2/Position/Habitat.lean', 7501), ('lean/YM/FVA2/Position/Hall.lean', 8234), ('lean/YM/FVA2/Position/Lantern.lean', 7113), ('lean/YM/FVA2/Position/OrbitPole.lean', 7223), ('lean/YM/FVA2/Position/Park.lean', 4223), ('lean/YM/FVA2/Position/Slew.lean', 5090)]
Matching 172 [('lean/Comparators/Matching/Challenge.lean', 402), ('lean/Comparators/Matching/Solution.lean', 517), ('lean/YM/Comparison/Density/Markers/Matching.lean', 6300), ('lean/YM/Integration/WilsonPositionSeparatedProfileMatching.lean', 6211), ('lean/YM/MatchingLedger/Books/Almanac.lean', 4459), ('lean/YM/MatchingLedger/Books/Fountain.lean', 4832), ('lean/YM/MatchingLedger/Books/Jets.lean', 6917), ('lean/YM/MatchingLedger/Books/Payment.lean', 4533), ('lean/YM/MatchingLedger/Books/Report.lean', 3947), ('lean/YM/MatchingLedger/Books/Solve.lean', 7291), ('lean/YM/MatchingLedger/Books/Stencil.lean', 9378), ('lean/YM/MatchingLedger/Books/Tokens.lean', 9352), ('lean/YM/MatchingLedger/Coercive.lean', 11770), ('lean/YM/MatchingLedger/Compass/Deck.lean', 7031)]
PerturbativeMatching 12 [('lean/YangMills/PerturbativeMatching.lean', 3160), ('lean/YangMills/PerturbativeMatching/Asymptotics.lean', 3001), ('lean/YangMills/PerturbativeMatching/Calibration.lean', 4885), ('lean/YangMills/PerturbativeMatching/Correlations.lean', 4520), ('lean/YangMills/PerturbativeMatching/GraphCoefficients.lean', 2303), ('lean/YangMills
[... 6182 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:29:01

````
command:
cd /WORK/PC-8100049; grep -n -iE "Position|correl|infrared|marks|table" dl/subs/november-perturbative-matching.tex | cut -c1-260 | head -70

description:
Search the matching manuscript for the correlation construction
````

### TOOL RESULT  2026-12-29T01:29:01

````
7:\usepackage{amsmath,amssymb,mathtools,booktabs,longtable,array,enumitem,microtype,xcolor,xurl,hyperref,fancyhdr}
31:\tableofcontents\endgroup}
54:through every finite order for separated correlations and the full
57:The estimates include position derivatives and apply to the mixed
58:hierarchy and every character phase where the correlation statement
76:the actual submitted, regulator-removed graph in the infinite infrared
160:a character phase (\code{some character}). Both the positions and the
176:dimensional regulator and infrared cutoff, whose removal is a separate
184:The public definition \code{graphCorrelation} first includes all input
189:definition does not take a continuum Wilson correlation as an argument.
236:assembled. \code{irRemoved} subsequently takes the large infrared-length
238:contributions into full moments. The public correlation definition
248:positions at every fixed perturbative order, convergence of the
249:dimensionally regulated expression at each positive infrared length,
324:and its color delta. It does not yet prove the position-space curvature
328:The line table uses a scalar odd ghost $c$ and an odd vector source
352:Both equal $ip_\mu/p^2$, as in the submitted line table; color deltas
477:at retained infrared length, \code{Triangle.ghost_input} proves an
520:not a complete gauge-invariant correlation function. In particular it
604:Here $s=\log\rho$ is the retained infrared length and
626:to this bubble, use its $\MS$ logarithmic scale, and let the infrared
635:and removes the infrared cutoff. Covariance and momentum rescaling
682:This is an infrared cutoff in a perturbative graph, not a claim about
685:physical correlation. \src{S}
697:infrared length. After regulator removal,
700:\code{calibrated_gates} identifies the graph-derived calibrated table
702:table used on the Wilson side of the asymptotic comparison.
704:matching estimates; they do not define the actual physical correlations
765:and the pointwise infrared limit of the actual integrated line.
781:a position-space prescription from the free sectors and gauge group,
795:The raw position frame, denoted here by $J_r^{\mathrm{pos}}$, solves
878:The graph reference is converted to the position prescription by a
886:The raw position frame can mix lower engineering weights. A prescribed
894:For correlations, the converted coefficient is the coefficient of
906:\section{The correlation statement in ordinary notation}
907:\label{sec:correlations}
955:\section{How the correlation proof is assembled}
989:after the same position calibration, are limits of a common regulated
1009:\subsection{Position derivatives require an additional argument}
1020:raising coefficient with the expansion of the correlation containing
1043:coefficient array, and \code{correlationInFrame} supplies the
1044:\code{CorrelationExpansion} in \code{MatchedRefinement}. The assembly
1058:\emph{correlations} and arbitrary exterior fields. For homogeneous
1059:inputs of total engineering degree $D$, shrink their positions by
1060:$\lambda=e^{-t}$ while exterior insertions $b$ at positions $y$ remain
1087:correlations, not only by their vacuum expectation. Reviewing the
1113:the correlation hierarchy and the separate exterior estimates explain
1122:\subsection{Why correlation matching alone is not the whole proof}
1126:correlation: the inner cluster paired with exterior fields, and the
1127:correlation with a single output field at the fusion center paired
1172:uniform $O(g_X^{p+1})$ derivative bounds stated for general correlations.
1184:correlations in the stated local field system, and all finite-degree
1204:correlator not used to define the scheme. Agreement for a defining
1215:possibility. Infrared phase uniqueness, a mass gap, and a unique
1218:The separated-position statements also leave contact terms outside
1221:flux tests, but these facts do not turn the correlation/OPE matching
1269:stencils, compact interpolation and suitable smearings are included (G09).
1274:\co
[... 860 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:29:05

````
command:
cd /WORK/PC-8100049; sed -n 176,262p dl/subs/november-perturbative-matching.tex
UA="Mozilla/5.0 (compatible; generic-research-client)"; B=https://raw.githubusercontent.com/yang-mills-group/OpenAI-YM-20261104/c1bb5a5566b2bad9d593980d470439f815895317/lean
mkdir -p dl/more; for f in MSReference MSConversion MSPositionPrescription YangMills/PerturbativeMatching/GraphCoefficients YangMills/PerturbativeMatching/Reference; do curl -s -A "$UA" -o dl/more/$(basename $f).lean $B/$f.lean; done
cat dl/more/GraphCoefficients.lean dl/more/MSReference.lean; head -80 dl/more/Reference.lean

description:
Read the public graph-correlation definition
````

### TOOL RESULT  2026-12-29T01:31:05

````
[… earlier output omitted; full output: /SCRATCH/task-output
\subsection{Subtraction and removal of regulators}

At a graph node, \code{integrateRen} first integrates the shell expression,
including the counterterms of its children. It then adds the negative
Laurent principal part of the resulting \emph{summed} sector. The
counterterm is defined by finite Taylor-coefficient extraction after
multiplication by a sufficient power of the dimensional parameter.
The code therefore specifies a subtraction operation; it does not leave
the renormalized answer as an arbitrary parameter. \src{D}

\code{regularPart} takes the dimensional parameter to zero through
nonzero complex values after the counterterm expressions have been
assembled. \code{irRemoved} subsequently takes the large infrared-length
limit. The remaining moment assembly combines connected cluster
contributions into full moments. The public correlation definition
uses the logarithmic reference scale
\begin{equation}\label{eq:ms-scale}
 y_{\MS}=\log 1+\tfrac12\bigl(\gamma_E-\log(4\pi)\bigr).
\end{equation}
Thus the $\MS$ convention is represented by an actual constant in the
definition. \src{G,D}

There are accompanying theorems, not only totalized limit definitions.
\code{WilsonGraphNamedGraphForestLimits.physical} states, for separated
positions at every fixed perturbative order, convergence of the
dimensionally regulated expression at each positive infrared length,
followed by convergence as that length tends to infinity to the issued
graph coefficient. \code{WilsonGraphPublicForestLimits.convertedLimits}
transports these limits through the finite scheme conversion.
This is a sequential removal of regulators; it should not be described
as an unrestricted joint limit. \src{R}

The present investigation has followed these definitions and theorems
into the matching argument. It has not independently checked every
graph multiplicity or every estimate used to remove the regulators.

\subsection{Why these graphs are more than a stipulated reference}
\label{sec:graph-audit}
Command did not complete within its 120s timeout and was moved to the background (ID: brjdvq08o). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/PC-8100049; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-29T01:31:13

````
command:
cd /WORK/PC-8100049
for p in $(pgrep -u "$USER" -x curl); do [ "$(readlink /proc/$p/cwd)" = "$PWD" ] && kill $p; done
UA="Mozilla/5.0 (compatible; generic-research-client)"; B=https://raw.githubusercontent.com/yang-mills-group/OpenAI-YM-20261104/c1bb5a5566b2bad9d593980d470439f815895317/lean
python3 -I - > probe/more.cfg <<'E'
import json
B="https://raw.githubusercontent.com/yang-mills-group/OpenAI-YM-20261104/c1bb5a5566b2bad9d593980d470439f815895317/"
t=[x['path'] for x in json.load(open('dl/api/tree1.json'))['tree'] if x['type']=='blob' and x['path'].endswith('.lean')]
w=[p for p in t if p in('lean/MSReference.lean','lean/MSConversion.lean','lean/MSPositionPrescription.lean','lean/YM/AllOrder/Catch/Outlook.lean') or 'YangMills/PerturbativeMatching/' in p or 'WilsonGraphNamedGraphForestLimits' in p or 'WilsonGraphPublicForestLimits' in p or p.startswith('lean/YM/AllOrder/') or p.startswith('lean/YM/FVA2/Position/')]
import sys
print(len(w),file=sys.stderr)
for p in w: print(f'url = "{B}{p}"\noutput = "dl/src/{p}"')
E
timeout 60 curl -s --create-dirs --connect-timeout 8 -m 20 --retry 2 --parallel --parallel-max 12 -A "$UA" -K probe/more.cfg; ls dl/src/lean | head -20; ls dl/src/lean/YM/AllOrder | head -40
sed -n 180,236p dl/subs/november-perturbative-matching.tex; cat dl/src/lean/YangMills/PerturbativeMatching/GraphCoefficients.lean | head -70

description:
Fetch the public reference definition files with timeouts

timeout:
90000
````

### TOOL RESULT  2026-12-29T01:31:23

````
430
MSConversion.lean
MSPositionPrescription.lean
MSReference.lean
YM
YangMills
Burn
Carillon
Catch
Construction
Docket
Fire
Floe
FrameCost
Gyro
Haiku
High
Horizon
Ink
Iron
Ker
Kinetic
Laplace
Leading
Local
Plateau
Quay
Response
Rosary
Till
Transit
Wheel
\label{sec:graphs}

\subsection{Local vertices, propagators, and graph assembly}

The public definition \code{graphCorrelation} first includes all input
fields in a common finite cutoff, expands them in its graded basis,
evaluates each basis tuple with \code{YM.MS.Graphical.fullGraph}, and
extends multilinearly. The local insertion polynomials come from
\code{OpenAxis.Plot}; the common basis is \code{Press.portDeck}. This
definition does not take a continuum Wilson correlation as an argument.
\src{G}

The graph machinery represents families of scale-ordered graphs by
three operations: a local vertex, joining two connected components by
an edge, and closing a pair of legs inside a component. A \code{Diagram}
is therefore not a single fully labelled incidence graph. Its evaluator
performs the field-index sums, graded permutations, contractions and
scale integrations. The enumeration includes repeated closures and
recursively allocates positive coupling order to bulk vertices.
\src{D}

The bulk input is explicitly
\[
 \chi=g B_1+g^2B_2.
\]
In \code{Motif/Receipt.lean}, $B_1$ contains the cubic gauge vertex
\code{top3} and the term \code{cape (blazeV)} in the ghost/source
formalism; $B_2$ is the quartic gauge vertex \code{top4}. The displayed
gauge terms carry $-1/4$ times, respectively, the two cross terms
$F_0[A,A]+[A,A]F_0$ and the term $[A,A][A,A]$. The sign must be read with
the source's exponent and anti-Hermitian trace conventions. These
formulas are evidence for the intended Yang--Mills vertices; a human
validation should still follow their tensor and graded-sign conventions
down to the kernels.

The propagator operations use \code{Landau.choir} and heat-shell kernels.
The edge rule includes graded signs for field parity. The distinction
between a bridge and a loop closure is explicit: only closure increments
the dimensionally continued loop count. This is a scale-integral
organization of the calculation, rather than a list of momentum-space
Feynman integrals in familiar notation. A reader should verify its
equivalence to the intended gauge-fixed rules, rather than infer it from
the names of the modules. \src{D}

\subsection{Subtraction and removal of regulators}

At a graph node, \code{integrateRen} first integrates the shell expression,
including the counterterms of its children. It then adds the negative
Laurent principal part of the resulting \emph{summed} sector. The
counterterm is defined by finite Taylor-coefficient extraction after
multiplication by a sufficient power of the dimensional parameter.
The code therefore specifies a subtraction operation; it does not leave
the renormalized answer as an arbitrary parameter. \src{D}

\code{regularPart} takes the dimensional parameter to zero through
nonzero complex values after the counterterm expressions have been
assembled. \code{irRemoved} subsequently takes the large infrared-length
import Mathlib.NumberTheory.Harmonic.EulerMascheroni
import YangMills.MaxwellReference
import YM.FVA2.Position.Table
import YM.FVA2.Press.Deck
import YM.MS.Theater.Horizon
import YM.MS.Graphical.Panels

set_option autoImplicit false
noncomputable section

namespace YM.MS.Graphical

open scoped BigOperators Classical

/-- Expand each external field in the basis of the common finite sector. For
each basis tuple the continuum evaluator sums the renormalized graphs of order
k at the insertion positions. The multilinear coordinate form weights that
value by the coefficients of the external fields. -/
def msbarCorrelationForm {n : ℕ} (G : Gauge) (grade : ℕ) (x : Points n) (k : ℕ) :
    MultilinearMap ℂ (fun _ : Fin n => YM.Maxwell.shellSector G grade) ℂ :=
  let gradedBasis := YM.FVA2.Press.portDeck G
  let BasisIndex := YM.MS.Menus.Glyph graded
[... 1408 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:31:26

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; wc -l Graphical/*.lean | tail -20; cat Graphical/Sector.lean Graphical/Block.lean Graphical/Panels.lean

description:
Read the public graph evaluator
````

### TOOL RESULT  2026-12-29T01:31:26

````
93 Graphical/InteriorJet.lean
   23 Graphical/Ladder.lean
   15 Graphical/Leading.lean
   46 Graphical/Lines.lean
   39 Graphical/ManyRoot.lean
  140 Graphical/MeshDensity.lean
   15 Graphical/NextWick.lean
   92 Graphical/OneRoot.lean
   93 Graphical/OscillatingPlane.lean
   31 Graphical/Panels.lean
   64 Graphical/PinPhases.lean
   12 Graphical/PinScale.lean
  143 Graphical/PinWing.lean
   14 Graphical/PricePin.lean
   15 Graphical/Registered.lean
   75 Graphical/RemovingFactor.lean
   29 Graphical/Sector.lean
  105 Graphical/TimesMeasurable.lean
  121 Graphical/WingLink.lean
 1425 total
import YM.MS.Alps.Easy
import YM.MS.Hem.Aryl
import YM.MS.Hem.Choose

set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical
open Set (Iic)
open Filter Function Finset MeasureTheory
open Plane Koszul Flux Landau Arts Alps
open Hem Mell
open scoped Topology ContDiff Interval
variable {G: Gauge} {m k h: ℕ} {F: Mob G} {z x: ℂ}
/-- Integrand : in log length `t`, with the common IR convention using actual
momenta (scale-one argument of `F` gets the **scaled** external momenta). -/
def scalingShell (x : ℂ) (F : Mob G) (t : ℝ) : Mob G :=
  fun _ w => Complex.exp ((t : ℂ) * (x + (mass w : ℂ))) * F _ (sr t w)
/-- Analytic endpoint integral of the indicated Taylor orders below the cut.
This is *added*. Don't interpret this evaluation at a resonant exponent. -/
def analyticTail (k : ℕ) (x : ℂ) (cut : ℝ) (F : Mob G) : Mob G :=
  ∑ j ∈ range k, (Alps.amount (x + j) cut / (x + j)) • Tad F j
def cutIntegral (loops h : ℕ) (s cut : ℝ) (z : ℂ) (F : Mob G) : Mob G := fun m w =>
  (∫ t in cut..s, scalingShell (vamp z h loops) F t m w) +
  if loops = 0 then 0 else analyticTail (h + 1) (vamp z h loops) cut F m w
/-- Sector prescription at the largest remaining log length integration, holding
`s` (common IR log length) **fixed**. For hypotheses giving this limit, see `removal`. -/
def scaleIntegral (loops h : ℕ) (s : ℝ) (z : ℂ) (F : Mob G) : Mob G := fun m w =>
  limUnder atBot (fun cut : ℝ => cutIntegral loops h s cut z F m w)
end YM.MS.Graphical
import YM.MS.Graphical.Sector
import YM.MS.Pearl.Flats
import YM.MS.Shine.Purity

set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical
open Filter Set Function Finset MeasureTheory
open Plane Koszul Flux Landau Arts Arc Wire Rock Alps
open _root_.YM.MS.Shine Hem Mell Pearl
open scoped Topology ContDiff Interval Classical
variable {G: Gauge} {V X: Flats G} {n h ℓ: ℕ} {z: ℂ} {f: Coat G}
/-- Integral of a scale sector node. `V` is the graph/forest sum with the
largest-scale edge marked with shell at scale 1, still to integrate d(log length).
Normalized to upper length 1, to be read out with `hikeP`/`Parade`. -/
def integrateShell (h : ℕ) (V : Flats G) : Flats G :=
  V.sum fun ℓ f => Finsupp.single ℓ (fun z => scaleIntegral ℓ h 0 z (f z))
/-- Choose a common upper bound on pole order across pages (junk off domain);
NOT extracted from any MS data. -/
def poleBound (X : Flats G) := if h : ∃ n, Rent X n then Nat.find h else 0
/-- Counterterm sign included. For transparency evaluate a single ordinary
Laurent PP on the **summed** sector, multiplying by z^poleBound before
reading Taylor coefficients. -/
def selectCT (h : ℕ) (X : Flats G) : Coat G :=
  -(∑ i ∈ range (poleBound X), Ice (poleBound X-i) (ruby (paid (poleBound X) (Parade X h 0 0)) i))
structure SectorFamily (G : Gauge) where
  pages : Flats G
  ct : Coat G
  deriving Inhabited
/-- Renormalized history through this node. `V` already includes the child pole
insertions with their signs. The overall pole part subtracted off is formed from
the integrated `V`. -/
def integrateRen (h : ℕ) (V : Flats G) : SectorFamily G :=
  let X := integrateShell h V
  let W := selectCT h X
  ⟨X + Finsupp.single 0 W, W⟩
end YM.MS.Graphical
import YM.MS.Graphical.ManyRoot
import YM.MS.Graphical.Leading
import YM.MS.Puff.State
import YM.MS.Graphical.PricePin
import YM.MS.Rake.Sequence

/-! Finite parts, infrared limit and assembly of the renormal
[... 955 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:31:43

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; grep -rnE "(def|structure|abbrev|inductive) (Population|clusters|Population\.clusters|regularPart|Schedule|bouquet|Mom|out|allScale|sectorMark|sectorSeed|bulk|Diagram|Deck|Label|Booked|QP|Land|calc|eval)\b" . $N ../AllOrder | cut -c1-300; wc -l Puff/*.lean Theater/*.lean Rake/*.lean | tail -1; grep -rln "Population" . $N | head -30

description:
Locate the many-insertion cluster definitions
````

### TOOL RESULT  2026-12-29T01:31:43

````
./Vista/VCore.lean:20:abbrev bulk (P:Belt I)(X:Rake.Site G I): Prop:= ∀ n,0<n→ χr P n X
./Puff/State.lean:23:def bouquet (F:Finset W→ T ℂ ): Finset W→T ℂ:= Cheer Trunk ( marked W ) F
./Tone/Beat.lean:10:abbrev QP := Momentum Axis
./Rake/Sequence.lean:11:structure Label (B: Local.Physical.Deck G) where
./Local/Labels.lean:11:structure Deck (G : Gauge) where
./Mach/Land.lean:12:structure Booked (B:Deck G) where
./Theater/Scale.lean:16:abbrev out : E4≃ₗ[ℝ] FourP:= WithLp.linearEquiv 2 ℝ _
./Graphical/PricePin.lean:13:def regularPart (F : Schedule G) (t : ℝ) : Mob G := fun m w=> limUnder dotty (fun z=> F t z m w)
./Graphical/Leading.lean:10:def bulk (G : Gauge) (n : ℕ) := allPages 4 (0:ℕ→ Mob G) (ambient n) true
./Graphical/Leading.lean:11:def sectorMark (G : Gauge) (h : ℕ) (a : ℕ → Mob G) (n : ℕ) : Flats G := allPages h a (insertions h n) false
./Graphical/Leading.lean:12:def sectorSeed {D : Deck G} (A : Booked D) (h : ℕ) (v : Plaid D h) : ℕ → Mob G :=
./Graphical/PinScale.lean:11:abbrev Schedule (G : Gauge) := ℝ → Coat G
./Graphical/ManyRoot.lean:12:structure Population (G : Gauge) (I : Type) where
./Graphical/ManyRoot.lean:37:def clusters : Packets G I := fun s=> Finset.strongInductionOn s X.recursion
./Graphical/Diagram.lean:17:inductive Diagram
./Graphical/Panels.lean:25:def allScale (x : I → Tone.QP) : Population G I := ⟨fun i=>(u i).h, x,y,bulkSchedule G y,fun i=>singleSchedule X (u i) y⟩
  2218 total
./Graphical/ManyRoot.lean
./Graphical/Panels.lean
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/ManyRoot.lean
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Panels.lean
````

### TOOL CALL Bash  2026-12-29T01:31:47

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; cat Graphical/ManyRoot.lean Graphical/Leading.lean Graphical/PinScale.lean Graphical/PricePin.lean Graphical/Lines.lean Graphical/Diagram.lean; ls Graphical; for f in Bags Mob Pack; do ls Puff/$f.lean 2>/dev/null; done; cat Puff/State.lean | head -45; cat Mach/Land.lean | sed -n 8,30p; cat $N/Graphical/ManyRoot.lean | head -60

description:
Read the recursion for clusters of many insertions
````

### TOOL RESULT  2026-12-29T01:31:47

````
import YM.MS.Graphical.DeepClusters
import YM.MS.Rake.Cluster

set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical
open Set Filter Function Finset MeasureTheory Real Metric
open Plane Koszul Flux Landau Arts Arc Wire Rock Path Alps
open _root_.YM.MS.Shine Hem Mell Pearl Train Rake
open scoped Topology ContDiff Interval
variable {I: Type} [LinearOrder I] {G: Gauge}
structure Population (G : Gauge) (I : Type) where
  height : I→ℕ
  x : I → Tone.QP
  y : ℝ
  bulk : ℕ → Schedule G
  single : I → ℕ → Schedule G
namespace Population
variable {m n: ℕ} {X: Population G I} {s t: Finset I}
variable (X)
abbrev points : Position I Unit := fun i _=> X.x i
abbrev sepCost (s t : Finset I) := rootX X.points t () - rootX X.points s ()
abbrev budget (n : ℕ) (s : Finset I): ℕ := (∑ i ∈ s, X.height i)+ 2*n
abbrev groupedTree (bulk side : ℕ → Schedule G) (n : ℕ) := ∑ i ∈ Domain.paths n 0,
   treeAt (bulk (n-i)) (side i)
abbrev Packets (G : Gauge) (I : Type):= Finset I → ℕ→ Schedule G
def touchPair (T : Packets G I) (s t : Finset I) (n : ℕ) : Schedule G :=
  ∑ i ∈ antidiagonal n, joinAt (X.sepCost s t) X.y (T t i.1) (T (s \ t) i.2)
def links (side : ℕ→Schedule G) (T : Packets G I) (s : Finset I) (n : ℕ) :=
  groupedTree X.bulk side n + ∑ t ∈ picks s, touchPair X T s t n
def closeM (T : Packets G I) (s : Finset I) (n : ℕ) : Schedule G :=
  Nat.strongRecOn n (fun m h=> pinTower X.y (X.links (fun i => if h' : i < m then h i h' else 0) T s m) (X.budget m s))
def recursion (s : Finset I) (f : ∀ t:Finset I, t ⊂ s → ℕ→Schedule G) (n : ℕ) : Schedule G :=
  if h:s.Nonempty then
    if s.card<2 then X.single (s.min' h) n else X.closeM (fun t=> if h:t ⊂ s then f t h else 0) s n
  else 0
def clusters : Packets G I := fun s=> Finset.strongInductionOn s X.recursion
end Population
end YM.MS.Graphical
import YM.MS.Graphical.Enumeration
import YM.MS.Mach.Land
/-! Bulk and marked vertices of the fixed continuum graph formula. -/
set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical.Diagram
open Arts Pearl Local.Physical Land Motif.Literal

variable {G : Gauge}
def bulk (G : Gauge) (n : ℕ) := allPages 4 (0:ℕ→ Mob G) (ambient n) true
def sectorMark (G : Gauge) (h : ℕ) (a : ℕ → Mob G) (n : ℕ) : Flats G := allPages h a (insertions h n) false
def sectorSeed {D : Deck G} (A : Booked D) (h : ℕ) (v : Plaid D h) : ℕ → Mob G :=
  linear (Mob G) (A.optics h v)

end YM.MS.Graphical.Diagram
import YM.MS.Pearl.Flats

set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical
open Set Filter Function Finset MeasureTheory Real Metric
open Plane Koszul Flux Landau Arts Arc Wire Rock Alps
open _root_.YM.MS.Shine Hem Mell Pearl
open scoped Topology ContDiff
variable {G: Gauge}
abbrev Schedule (G : Gauge) := ℝ → Coat G
end YM.MS.Graphical
import YM.MS.Graphical.PinScale

noncomputable section
namespace YM.MS.Graphical
open Set Filter Function Finset MeasureTheory Real Metric
open Plane Koszul Flux Landau Arts Arc Wire Rock Alps
open _root_.YM.MS.Shine Hem Mell Pearl
open scoped Topology ContDiff Interval
variable {t w: ℝ} {m: ℕ} {G: Gauge}
variable {F: Schedule G} {z: ℂ}
/-- Specialize, always **after** collecting the counterterm graphs. Pointwise limit as `z`
tends to zero, through nonzero values. See `Countered.limit`. -/
def regularPart (F : Schedule G) (t : ℝ) : Mob G := fun m w=> limUnder dotty (fun z=> F t z m w)
end YM.MS.Graphical
import YM.MS.Arc.Pumps
import YM.MS.Arc.R1
import YM.MS.City.Lines
import YM.MS.Pearl.Flats
import YM.MS.Rock.Stone
import YM.MS.Train.MeasureD

set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical
open Filter Function Finset MeasureTheory
open Plane Koszul Flux Landau Arts Arc Wire Rock Path Alps
open Shine Hem Mell Pearl Train
open scoped Topology ContDiff Interval
variable {G: Gauge} {m: ℕ} {z: ℂ} {F H: Mob G} {V: Flats G}
variable (s: ℝ) (i j: Cfield G m) (p: SectorP m)
/-- Half the shell propagator = per d(log length). -/
def halfD (s : ℝ) : Rip G := fun
[... 7888 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:33:52

````
command:
cd /WORK/PC-8100049; date -u
cat >> notes.md <<'E'
## 01:55 bigger target: raw correlation coefficients C_{n,k}(x) (public graphCorrelation) at all orders
Public def: YangMills/PerturbativeMatching/GraphCoefficients.lean -> YM.MS.Graphical.fullGraph (Panels.lean) = bouquet(irRemoved) ; irRemoved = lim_{t->inf} regularPart(clusters) (z->0 first, then IR length).
clusters (Graphical/ManyRoot.lean): recursion over pin subsets: bulk trees + touchPair joins + pinTower closures, zero start at -inf for >=2 pins. 
IR in position space at fixed z: |X_{S,n}(q; x/lambda)| <= C lambda^{h_S-1+c|z|} for n>=1 soft legs => limit exists with rate rho^{-1+}. Then max principle.
Lemma (alpha sectors): Hepp sector t_j exponents s_j = n_j - z L_j + kappa(gamma_j), V/U = t_{j*}..t_E W, W>0. Large T=rho^2: I_rho = I_inf + sum T^{n - z(L-L_j) + kappa(comp)}; L-L_j>=1 when no zero-momentum bridge. So constant term isolated at kappa=0, z small nonzero.
Conventional MSbar counterterms characterised as unique pure-pole local ones making massless nonexceptional kernels finite.
Two-loop check to do: ghost self-energy Landau gauge with C_rho lines at p->0, expect gamma: 1 loop 3/4 C_A, 2 loop 95/48 C_A^2 (2*95/48+59/8=34/3).
#6433 assumed "raw reference identification" as hypothesis; that is what we prove. #7308: City.L0 vs Schwinger propagator.
E
cd dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; cat Graphical/DeepClusters.lean Graphical/IntegratePins.lean Graphical/PinWing.lean | grep -v "^open\|^import\|set_option" | cut -c1-330 | head -210; grep -rnE "def (rootX|joinAt|treeAt|pinTower|picks|joined)\b" . $N ..| cut -c1-300 | head

description:
Save plan and read the pin join and closure rules
````

### TOOL RESULT  2026-12-29T01:33:52

````
Tue Dec 29 01:33:52 UTC 2026

noncomputable section
namespace YM.MS.Graphical
variable {n: ℕ} {G: Gauge}
variable {F: Schedule G}
def runCloses (y : ℝ) (F : Schedule G) (n : ℕ) := (integratePins ∘ closeAt y)^[n] (integratePins F)
def pinTower (y : ℝ) (F : Schedule G) (n : ℕ) := ∑ i∈ Finset.range (n+1), runCloses y F i
end YM.MS.Graphical

noncomputable section
namespace YM.MS.Graphical
variable {G : Gauge}
/-- Integrate the scale force for a genuine multi-pin. No extra subtraction
hidden in this integral. `mend` is the length integral from log time −∞ through upper t
(here verify by UV limit at fixed IR). -/
def integratePins (F : Schedule G) : Schedule G := fun t z=> mend (fun x=> F x z) t
end YM.MS.Graphical

/-!
# Joining pinned components in the Arc rule with just a single loop integral, subtracting intra-pairs
before momentum integration

Useful for small-scale bounds. Anchor shift by `u` must be paid for on the
left operand also when this is a connected (≥2 pins) component; the right
side contains the minimum pin in the whole row.
-/

noncomputable section
namespace YM.MS.Graphical
variable {G : Gauge} {E A J : Type} [NormedAddCommGroup E] [NormedSpace ℝ E] {b : Bool}
    {F H : Mob G} {U : Rip G} {z : ℂ} {m n : ℕ}

-- core at scalar external row with any linear read on finite collection of words
abbrev WingDomain (m : ℕ) (E : Type) := (SectorP m×ℝ) × E

def readWing (U : Rip G) (z : ℂ) (F : Mob G) (L : E → Rack G m→ℂ) (p : WingDomain m E) :=
   L p.2 (pulls (Nat.le_succ m) (Wtr z U F (slideA (Nat.lt_succ_self m) p.1)))

lemma readWing_eval (U : Rip G) (z : ℂ) (F : Mob G) (w : Touch G m E):
    readWing U z F (fun i f=> f (sail w i)) = wing z U F w := rfl

omit [NormedAddCommGroup E] [NormedSpace ℝ E] in
lemma read_mirror (hf : Sturdy b F) (hU : Ruddy b U) (z : ℂ) (L : E → Rack G m →ℂ) :
    mirror (readWing U z F L) := by
  intro x y w; apply congr_arg (L w); funext i
  obtain he:=wing_mirror hf hU z (ray i) x y 1
  simp only [wing,ray_sail] at he; exact he

lemma swoop_minus {f g : WingDomain m E→ℂ} (hf : Ultra f) (hg : Ultra g)
    (h : mirror f) (hx : mirror g) (hz : z∈ Town) :
    swoop z (Px m) m (f-g)=swoop z (Px m) m f - swoop z (Px m) m g := by
  have he : carpet (Px m) (f-g)=carpet (Px m) f-carpet (Px m) g:= by
    ext w; exact integral_sub ((Q.Gmajor (Px m) hf ()).values w) ((Q.Gmajor (Px m) hg ()).values w)
  unfold swoop; rw [he]
  have ht : Ultra (carpet (Px m) f) := Q.Gquiet (Px m) hf; have hy : Ultra (carpet (Px m) g) := Q.Gquiet (Px m) hg
  apply eq_sub_of_add_eq
  rw [← core_pl (show Ultra (carpet (Px m) f-carpet (Px m) g) from ht.sub hy) (show Reflect (carpet (Px m) f-carpet (Px m) g) from ?_)
    hy (mirror_r (Px m) hx) hz,sub_add_cancel]
  exact fun y t=> congr_arg₂ (·-·) (mirror_r (Px m) h y t) (mirror_r (Px m) hx y t)

variable {L : E → Rack G m → ℂ}
lemma readWing_integral (hf : Form0 b F) (hu : Knot b U) (hx : z ∈ Town)
    (hU : Ultra (readWing U z F L)) (x : E) (hz : L x ∈ Centre _) :
    swoop z (Px m) m (readWing U z F L) x = L x (ocean z U F m):= by
  obtain ⟨h,_,HP⟩:= catalog hu hf hx hz
  rw [← HP]; unfold swoop coreC fetching fetchP; simp only [Pi.smul_apply]

  refine congr_arg (gage m • ·) (integral_congr_ae (Eventually.of_forall fun i=>?_))
  apply congr_arg (cloud z i • ·)
  apply Fiber.pruneC (f := carpet (Px m) (readWing U z F L)) x (1:ℝ) ((Q.Gquiet (Px m) hU).smooth ()) (h.smooth ())
     (show ∀ r, carpet (Px m) (readWing U z F L) (r,x)=strand (L x) U F z (r,(1:ℝ)) from ?_) (m+1) i
  intro r
  have he := cent_arguments (Px m) hz (f:=fun y w=> wing z U F (ray w) ((y,r),1))
      (fun i=> (Q.Gmajor (Px m) (exact_test hf.price hu.price (ray i) z) ()).values (r,1));
  simp_rw [wing,ray_sail] at he; unfold carpet strand; simp_rw [carpet,wing,ray_sail]; exact he.2

def leftMesh (F H : Mob G) (U : Rip G) (z : ℂ) (w : Touch G m E) : WingDomain m E→ℂ :=
  readWing U z F (fun i f => product (field Landau.parity) f (H _) (sail w i))

def rightMesh (F H : Mob G) (U : Rip G) (z : ℂ) (w : Touch
[... 5841 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:33:54

````
command:
cd /WORK/PC-8100049/dl/src/lean; cat MSReference.lean | tail -12; sed -n 1,140p MSConversion.lean; sed -n 1,75p YangMills/PerturbativeMatching/Reference.lean; ls YangMills/PerturbativeMatching; ls YM/Integration 2>/dev/null; sed -n 1,95p YM/AllOrder/Catch/Outlook.lean | cut -c1-250

description:
Read the scheme-X conversion and reference structure
````

### TOOL RESULT  2026-12-29T01:33:54

````
import YangMills.FreeFields

/-! Types shared by the all-orders statement and the numerical perturbative
reference. The reference used by the challenge is fixed in MSMatchingTarget. -/
set_option autoImplicit false
namespace YangMills.MSbar

structure Coefficients {g : GaugeGroup} (B : Maxwell.Reference g) where
  correlation (n k : ℕ) (a : Fin n → Σ d, B.sector d) (x : Points n) : ℂ
  ope (n h k : ℕ) (a : Fin n → Σ d, B.sector d) (x : Points n) : B.sector h

end YangMills.MSbar
import MSFormalSeries
import MSPositionFrame
import MSScalarReverse

/-! Convert the continuum MS coefficients to the prescribed position scheme at
unit renormalization scale. The field equations are solved before the triangle is read. The
mass-independent position frame keeps the blocks of equal engineering weight
in the reparametrized field series. -/

set_option autoImplicit false
noncomputable section

namespace YangMills.MSbar

open MeasureTheory
open scoped BigOperators Classical

variable {g : GaugeGroup} {B : Maxwell.Reference g}

namespace Position

/-- The three ordinary moments are first combined at a fixed geometry, with a
unit in each omitted slot. Multiplication of power series convolves all lower
orders. The profile is only applied after the connected coefficient is formed. -/
def triangleKernel (M : Coefficients B) (P : PositionPrescription B)
    (k : ℕ) (x : Points 3) : ℂ :=
  let face (I : Finset (Fin 3)) : PowerSeries ℂ :=
    PowerSeries.mk fun j => rawMoment M P 6 j 3 (P.triangle.face I) x
  PowerSeries.coeff k (connectedThree face)

def triangleAmplitude (M : Coefficients B) (P : PositionPrescription B) (k : ℕ) : ℂ :=
  ∫ x, P.triangle.profile x * triangleKernel M P k x

/-- The signed cubic tree calibration fixes the slope. Centering subtracts the
constant term of the measured series before compositional inversion. -/
def measuredCoupling (M : Coefficients B) (P : PositionPrescription B) (k : ℕ) : ℂ :=
  (triangleAmplitude M P k - if k = 0 then triangleAmplitude M P 0 else 0) /
    (P.triangle.cT : ℂ)

def positionReading (M : Coefficients B) (P : PositionPrescription B) (k : ℕ) : ℝ :=
  (measuredCoupling M P k).re

def msCoupling (M : Coefficients B) (P : PositionPrescription B) : ℕ → ℝ :=
  Series.inverseCoupling (positionReading M P)

/-- The raw position field map in the measured coupling. Its unequal-weight
blocks are still present at this stage. -/
def reparametrizedFrame (M : Coefficients B) (P : PositionPrescription B) : Series.Frame B :=
  Series.reparametrize B (msCoupling M P) (rawFrame M P)

/-- Compose scalar formal series with zero constant term, through one chosen
degree. The inverse equations use both orders of composition. -/
def composeAt (outer inner : ℕ → ℝ) (k : ℕ) : ℝ :=
  ∑ j ∈ Finset.range (k + 1), outer j * Matching.couplingPower inner j k

@[simp] theorem positionReading_zero (M : Coefficients B) (P : PositionPrescription B) :
    positionReading M P 0 = 0 := by
  simp [positionReading, measuredCoupling]

/-- Once the independent cubic slope has the prescribed value, direct formal
reversion gives both inverse identities through every order. -/
theorem reversion (M : Coefficients B) (P : PositionPrescription B)
    (slope : positionReading M P 1 = 1) (k : ℕ) :
    composeAt (positionReading M P) (msCoupling M P) k = (if k = 1 then 1 else 0) ∧
    composeAt (msCoupling M P) (positionReading M P) k = (if k = 1 then 1 else 0) :=
  ⟨Series.coupling_after_inverse _ (positionReading_zero M P) slope k,
    Series.inverse_after_coupling _ (positionReading_zero M P) slope k⟩

/-- Multiplying the prescribed correction into the raw field series in the
measured coupling gives exactly its homogeneous, equal-weight part. -/
theorem correction_factorizes (M : Coefficients B) (P : PositionPrescription B) :
    let D := reparametrizedFrame M P
    Series.cauchy B D (Series.adjustment B D) = Series.gradeFrame B D := by
  let D := reparametrizedFrame M P
  have lead (d : ℕ) : D d 0 = LinearMap.id :=
    (Series.reparametri
[... 12194 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:35:44

````
command:
cd /WORK/PC-8100049; date -u
cat >> notes.md <<'E'
## 01:45 STRUCTURE OF THE FULL PROOF (whole block YM-D8)
OPE entry = Ordinary.read(correlation) unique; ConversionValid determined by raw correlation M + prescription P (conversionValid_unique). => raw equality for all n,k,x gives C^X and OPE^X equality.
P1 closeG = D-int functional (entire in z). P2 source kernels = cut-off D-dim Wick expansion (flow uniqueness: page l>=1 difference homogeneous noninteger degree & smooth => 0; page 0 initial cond).
P3 graph lemma: I_T = (1/2pi i) int dsigma M(sigma) T^{sE-sigma}/(sE-sigma); M(sE) = Feynman-parameter formula Gamma(..) int U.. V.. = conventional massless value. Right poles sigma=s_j+k -> T^{sE-s_j-k}, exponents int - z(L-L_j), L-L_j>=1. NO kappa needed.
   position version: exp(-w/(t_j0..t_E)), M=Gamma(-sigma) int.. w^sigma, extra poles sigma=k -> T^{sE-k}, sE=int - zL*.
P4 IR bounds physical units: |d^a V_rho^{N hard, soft}(k;p)| <= C rho^{|a|} rho^{mass_soft-2+c}(1+rho|k|)^K, soft sum 0, >=2 soft legs. Flow from rho'=1.
   pins: |V_S^{soft}| <= C rho^{mass_soft-1+c}(1+rho|k|)^K for >=1 soft legs.
P5 max principle on |z|=delta; counterterm uniqueness. P6 pins. P7 X and OPE.
Limits: same D-dim representative (OpenAxis.Plot) of each operator on both sides; separated points; contact terms open. Relies on source Lean theorems (list them).
E
cd dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; grep -rnE "Diagram\.bulk|sectorMark|bulkSchedule|singleSchedule|allPages" . $N ../../YangMills/PerturbativeMatching | grep -v "^./Graphical/Leading" | cut -c1-260 | head -30; cat Graphical/Enumeration.lean | sed -n 8,60p; ls $N/Graphical; cat ../../YangMills/PerturbativeMatching/WilsonGraphNamedGraphForestLimits.lean ../../YangMills/PerturbativeMatching/WilsonGraphPublicForestLimits.lean 2>/dev/null | grep -v "^open\|^import" | cut -c1-260 | head -90

description:
Save the proof plan and trace the public evaluator to the flow theorem
````

### TOOL RESULT  2026-12-29T01:35:44

````
Tue Dec 29 01:35:44 UTC 2026
./Graphical/OneRoot.lean:6:For example our `Diagram.sectorMark` has a rank cap and satisfies the analytic
./Graphical/Panels.lean:15:def bulkSchedule (G : Gauge) (y : ℝ) (k : ℕ) : Schedule G := fun t=> Parade (Diagram.bulk G k) 4 y t
./Graphical/Panels.lean:20:  Diagram.sectorMark G u.h (Diagram.sectorSeed X u.h u.item)
./Graphical/Panels.lean:22:def singleSchedule (X : Booked B) (u : Label B) (y : ℝ) (k : ℕ) : Schedule G := fun t=>
./Graphical/Panels.lean:25:def allScale (x : I → Tone.QP) : Population G I := ⟨fun i=>(u i).h, x,y,bulkSchedule G y,fun i=>singleSchedule X (u i) y⟩
./Graphical/Ladder.lean:22:def allPages (f : Multiset Diagram) (b : Bool) := total f (fun i => (evalD i b).pages)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:42:      (allPages h a (tower b h n u) b)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:44:  unfold allPages allCT tower; rw [total_bind,total_bind]; apply bob_total
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:49:       fee b • drive0 G (allPages h a u true) (allPages h a v b) := by
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:50:  rw [total_bind]; unfold allPages;
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:68:      fee b • ∑ p∈S, drive0 G (allPages h a (L p.1) true) (allPages h a (R p.2) b) := by
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:85:lemma bulk_P (a : ℕ→Mob G)(n h : ℕ) : allPages h a (ambient n) true = bulk G n:= by
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:86:  unfold bulk allPages; exact total_congr _ _ _ (fun i hi=> congr_arg _ (eval_ambient G ..))
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:92:  · subst n; unfold program bulkCT bulk allPages allCT shortB; rw [ambient_zero];
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:111:      unfold bulk allPages; rw [ambient_zero]; simp [total])⟩
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:118:    Bob false h 0 (↑(rankRoom h false n)) (platform (bulk G) n (sectorMark G h a)) (sectorMark G h a n)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:133:    comet h 0 (bulk G) (gloss a) (sectorMark G h a) (sectorCT G h a) := fun n=>
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:150:    sectorCT G h s = T.poles h v ∧ ∀ i, Pact (sectorMark G h s i) (T.marks h v i) :=
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Panels.lean:12:from `Diagram.bulk`, `sectorMark`, transported into schedules by Parade. The
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Panels.lean:67:    exact Eq.symm (congr_fun (fromLimit (t:=t) (bulkSchedule G y k) (Lift.congr
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Panels.lean:71:  exact Eq.symm (congr_fun (fromLimit (t:=t) (singleSchedule X (u j) y k)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Ladder.lean:61:   Bob b (dimTarget h b) 0 r (input a h g b) (allPages h a (ladder g n) b)
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Ladder.lean:68:       unfold ladderBob allPages allCT; simp only [ladder,total, Multiset.map_singleton, Multiset.sum_singleton]
../../YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Ladder.lean:79:       unfold ladderBob allPages allCT
open _root_.YM.MS.Shine Hem Mell Pearl Train Book Convolve Dock
open Motif Literal
open scoped Topology ContDiff BigOperators
/-- Enumerate all ordered connected tree joins. -/
def distributeS (S : Finset (ℕ×ℕ)) (L R : ℕ→ Multiset Diagram) : Multiset Diagram :=
   S.val.bind (fun p => (L p.1).bind (fun x => (R p.2).map (fun y => Diagram.merge x y)))
def tower (b : Bool) (h n : ℕ) (U : Multiset Diagram) :=
   Multiset.bind U (fun g => ladder g (rankRoom h b n))
noncomputable section
def truncateD {α : Type} [Zero α] (n : ℕ) (V : ∀ i, i<n → α) (i : ℕ) := if h:i<n then V i h else
[... 856 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:35:48

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; sed -n 84,155p $N/Graphical/Leading.lean | cut -c1-260; echo =====PANELS; sed -n 20,140p $N/Graphical/Panels.lean | cut -c1-260; ls -la ../../YangMills/PerturbativeMatching/ | awk '{print $5,$9}'

description:
Read the theorems linking the public evaluator to the flow
````

### TOOL RESULT  2026-12-29T01:35:48

````
def bulkCT (n : ℕ) := allCT 4 (0:ℕ→ Mob G) (ambient n) true
lemma bulk_P (a : ℕ→Mob G)(n h : ℕ) : allPages h a (ambient n) true = bulk G n:= by
  unfold bulk allPages; exact total_congr _ _ _ (fun i hi=> congr_arg _ (eval_ambient G ..))

theorem ambient_bob (n : ℕ) :
   Bob true 4 0 (↑(rankRoom 4 true n)) (program G n (bulk G)) (bulk G n)
      (gloss (pulseX G) n) (bulkCT G n) := by
  by_cases ht : n = 0
  · subst n; unfold program bulkCT bulk allPages allCT shortB; rw [ambient_zero];
    rw [show gloss (pulseX G) 0 = 0 from funext (fun _=> (Up0 G))]
    simp only [Nat.antidiagonal_zero, total, Multiset.map_zero,Multiset.sum_zero]
    rw [Finset.filter_false_of_mem (by simp)] -- false filter
    rw [Finset.sum_empty,smul_zero,Bob,map_zero,zero_add]; exact ⟨Joint.zero, fun i=> Cap0.zero,Cap0.zero⟩
  let S := shortB n; let u := {lit n}+distributeS S ambient ambient
  obtain h : Is true n u := Is.sum (Is.litV (fun _=> by omega))
    (Is.dist (fun i _=> is_ambient i.1) (fun i _=> is_ambient i.2) (Finset.filter_subset ..))
  have hz := all_bases u h (show ∀ i, VertexOK false 4 ((0:ℕ→ Mob G) i) from
     fun _=> ⟨fun _=>Home.zero _,Cap0.zero⟩)
  unfold u at hz; rw [total_add,total_add,all_total_forcing,all_tree_seeds] at hz
  have he : tower true 4 n u=ambient n := (ambient_unfold (by omega : 0<n)).symm
  rw [he] at hz
  simp only [total,Multiset.map_singleton,Multiset.sum_singleton,input,initialVertex,zero_add,
        add_zero] at hz; exact hz

/-- Bulk recursion realized by the graph operands. -/
theorem preparation : leader G (bulk G) (gloss (pulseX G)) (bulkCT G) := fun n=>
  ⟨⟨_,ambient_bob G n⟩, fun hn=> hn.symm ▸ (show bulk G 0 = 0 from by
      unfold bulk allPages; rw [ambient_zero]; simp [total])⟩


/-- Marked pole table with the same signs as `bulkCT`. -/
def sectorCT (h : ℕ) (a : ℕ → Mob G) (n : ℕ) : Coat G := allCT h a (insertions h n) false

lemma mark_bob (hp : ∀ i, VertexOK (G := G) false h (a i)) (n : ℕ) :
    Bob false h 0 (↑(rankRoom h false n)) (platform (bulk G) n (sectorMark G h a)) (sectorMark G h a n)
      (gloss a n) (sectorCT G h a n) := by
  let S := shortM n; let u := {lit n}+distributeS S ambient (insertions h)
  have he : Is false n u := Is.sum (Is.litV (by simp))
    (Is.dist (fun i _=> is_ambient i.1) (fun i _=> is_insertions h i.2) (Finset.filter_subset ..))
  obtain hv:= all_bases u he hp
  unfold u at hv; rw [total_add,total_add,all_total_forcing,all_tree_seeds] at hv
  rw [show tower false h n u = insertions h n from (mark_unfold h n).symm] at hv
  simp only [total,Multiset.map_singleton,Multiset.sum_singleton,input,initialVertex,zero_add,
        add_zero,fee,Bool.false_eq_true,↓reduceIte,one_smul] at hv
  simp_rw [bulk_P G a _ h] at hv
  exact hv

/-- Marked recursion, height-h, with the actual bulk series in `platform`. -/
theorem contracted (a : ℕ → Mob G) (hp : ∀ i, VertexOK false h (a i)) :
    comet h 0 (bulk G) (gloss a) (sectorMark G h a) (sectorCT G h a) := fun n=>
  ⟨⟨_,mark_bob G hp n⟩,fun h=>h.elim⟩

variable {G}

theorem income_bulk {D : Deck G} {A : Booked D} (T : MS_Data G A) :
    bulkCT G = T.poleS ∧ ∀ i, Pact (bulk G i) (T.bulk i) :=
  original_external_bulk_germ T (preparation G)

theorem contracts_seed {D : Deck G} (A : Booked D) (h : ℕ) (v : Plaid D h) (n : ℕ) :
    VertexOK false h (sectorSeed A h v n) := mark_ok _ _ _ (A.law h v) n

/-- Every nominated physical mark, with exact pole (as a function) and
germ equality for every page. Does *not* assert equality at z=0 on
representatives of punctured-regulator germs. -/
theorem income_mark {D : Deck G} {A : Booked D} (T : MS_Data G A) (h : ℕ) (v : Plaid D h) :
    let s := sectorSeed A h v
    sectorCT G h s = T.poles h v ∧ ∀ i, Pact (sectorMark G h s i) (T.marks h v i) :=
  original_external_marked_germ T (preparation G) h v
    (contracted G (sectorSeed A h v) (fun i=>contracts_seed A h v i))
end Diagram
end YM.MS.Graphical
=====PANELS
`full_regulation` also send the IR length bound to ∞, scalar closed readings,
again **on
[... 5027 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:35:51

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; sed -n 60,140p $N/Graphical/ManyRoot.lean | cut -c1-260; echo ==REG; grep -v "^open" Graphical/Registered.lean; grep -rnE "def (wickJoin|bring|shuffleRows|mend|fell|rib|field_W|F₀|jaw|sume|cwave|Sc|cape|A)\b" . $N .. | sort -u | cut -c1-330; python3 -I - <<'E'
import json
t=json.load(open('/WORK/PC-8100049/dl/api/tree1.json'))['tree']
print([x['path'] for x in t if 'ForestLimits' in x['path']])
E

description:
Read the cluster lemmas and vertex building blocks
````

### TOOL RESULT  2026-12-29T01:35:51

````
lemma exactRec {T : Packets G I} : X.closeM T s n =
    pinTower X.y (X.links (X.closeM T s) T s n) (X.budget n s) := by
  unfold closeM; rw [Nat.strongRecOn_eq]; congr 1
  unfold links groupedTree; refine congr_arg₂ (·+·) (Finset.sum_congr rfl (fun i hi=>?_)) rfl
  dsimp only; rw [dif_pos ((Finset.mem_Ico.mp hi).2)]

lemma unpinned : X.clusters ∅ =0:= by funext n; rw [clusters,Finset.strongInductionOn_eq]; simp [recursion]
lemma one (v : I) : X.clusters {v} = X.single v:= by funext n; rw [clusters,Finset.strongInductionOn_eq]; simp [recursion]
lemma joined (hp : 2 ≤ s.card) (n : ℕ) : X.clusters s n=
    pinTower X.y (X.links (X.clusters s) X.clusters s n) (X.budget n s) := by
  let V(t:Finset I):= if t ⊂ s then X.clusters t else 0
  have hx:X.clusters s=X.closeM V s:= by
      funext n; rw [clusters, Finset.strongInductionOn_eq]; simp only [recursion,dif_pos
        (Finset.card_pos.mp (show s.card>0 by omega)),if_neg (show ¬ s.card<2 by omega), dite_eq_ite]; rfl
  rw [hx,X.exactRec]; apply congr_arg (fun T=> pinTower X.y T (X.budget n s)); rw [links,links]; refine congr_arg₂ (·+·) ?_ ?_
  · rfl
  unfold touchPair; exact Finset.sum_congr rfl fun i hi=> Finset.sum_congr rfl (fun j _=> by
     simp_rw [V, if_pos (n_small hi|>.1),if_pos (n_small hi|>.2.2.2)])

structure Ready : Prop where
  separated : Injective X.x
  bulkOK n: Countered false (2*n+2 : ℕ) (X.bulk n)
  cost i n: Countered false (X.budget n {i}) (X.single i n)
variable {X}

lemma pairBound (X : Population G I) (hs : t ⊆ s) (h : m+n=k) :
   X.budget m t + X.budget n (s \ t) = X.budget k s:= by
  have hh:= Finset.sum_sdiff hs (f:=X.height); unfold budget; omega

variable (h : Ready X)
include h
section goals
local notation "F" => X.clusters
abbrev Receipt (s : Finset I) (T : ℕ→ Schedule G) (n : ℕ) := Countered false (X.budget n s) (T n)

variable {T : Packets G I} (hp : ∀ i ⊂ s, i.Nonempty→ ∀ j, Receipt (X:=X) i (T i) j)
variable {side : ℕ→Schedule G} (he : ∀ j<n,Countered true (X.budget j s) (side j))

include hp
lemma touches' (hi : t∈picks s) {p : ℕ × ℕ} (hj : p∈antidiagonal n) :
 Countered true (X.budget n s) (joinAt (X.sepCost s t) X.y (T t p.1) (T (s\t) p.2)) := by
  obtain ⟨ht,hv,hs,hL⟩:= n_small hi
  obtain HR := Countered.joinT (hp t ht hv p.1) (hp (s\t) hL hs p.2) (X.sepCost s t) (sub_ne_zero.mpr (urRoom hi h.separated)) X.y
  apply HR.up; obtain hu:= X.pairBound ht.le (Finset.mem_antidiagonal.mp hj);
  omega

omit hp
include he
omit [LinearOrder I] in
lemma tree_link (hi : m ∈ Domain.paths n 0) : Countered true (X.budget n s) (treeAt (X.bulk (n-m)) (side m)) := by
  have hk:= Finset.mem_Ico.mp hi |>.2
  apply ((h.bulkOK (n-m)).treeT (he _ hk)).up; unfold budget; omega

include hp
lemma links_receipt : Countered true (X.budget n s) (X.links side T s n) := by
  apply (Countered.add _ (Countered.sum _ fun t ht=> Countered.sum _ fun v hv=> touches' h hp ht hv)); exact
    Countered.sum _ fun m hm=> tree_link h he hm

omit hp he
lemma formed : Countered (decide (2≤ s.card)) (X.budget n s) (X.clusters s n) := by
  classical
  induction s using Finset.strongInductionOn generalizing n with
  | _ s ih=>
     by_cases hs:2≤s.card; swap
     · obtain he|he:= s.eq_empty_or_nonempty; · subst s; rw [X.unpinned]; exact Countered.zero' ..
       obtain ⟨i,rfl⟩:= Finset.card_eq_one.mp (show s.card=1 from (by obtain he := Finset.card_pos.mpr he; omega));
       rw [decide_eq_false hs, X.one]; exact h.cost _ _
     rw [decide_eq_true hs];
     induction n using Nat.strong_induction_on with
     | h n ht=> rw [X.joined hs]; exact (links_receipt h (fun i hi _ j=> Countered.weak (ih i hi)) ht).poses X.y _

-- UV cost for the *actual* regulated forest input
lemma multi_force_ok (hs : 2≤s.card) (n : ℕ) :
    Countered true (X.budget n s) (X.links (F s) F s n):=
  links_receipt h (fun _ _ _ _=> Countered.weak (formed h)) (fun _ _=> decide_eq_true hs ▸ formed h)

def physicalGroups (T : Packets G I) : Rake.Dance G Unit I:= fun i j=> at4 (T i j)

==REG
import YM.MS.Graphical.NextWi
[... 3889 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:36:05

````
command:
cd /WORK/PC-8100049/dl/L/YM/MS; N=../../YangMills/WilsonProof/NativeSupport/YM/MS; grep -v "^open\|^import" Graphical/NextWick.lean; grep -v "^open\|^import" Motif/Pulp.lean | cut -c1-300; sed -n 8,45p Motif/Beat.lean | cut -c1-300; sed -n 10,30p Motif/Matrix.lean | cut -c1-420; grep -rnE "def (paths|phase|leaf|onX|bite|lip|Mield|Chan|mow|VertexOK|product|allocate|scatter)\b|abbrev (Mield|Chan|onX|phase|VertexOK|Center)\b|structure (VertexOK|Ele|Countered)\b" -A4 . $N | cut -c1-330 | head -80; sed -n 14,60p KoszulAllocate.lean | cut -c1-250; sed -n 8,28p $N/Rock/Fell.lean Rock/Fell.lean | cut -c1-300; sed -n 14,22p Swirl/LandLine.lean; sed -n 10,32p City/Lines.lean 2>/dev/null; sed -n 10,30p $N/City/Lines.lean | cut -c1-250

description:
Read join rule, vertex tensors, signs and line kernels
````

### TOOL RESULT  2026-12-29T01:36:05

````
noncomputable section
namespace YM.MS.Graphical
variable {G: Gauge} {F H: Mob G}
variable {U: Rip G} {z: ℂ}
def wickJoin (u : Tone.QP) (U : Rip G) (z : ℂ) (y : ℝ) (F H : Mob G) : Mob G :=
  radialClose U z y (shuffleRows (bring u F) H) -
    shuffleRows (radialClose U z y (bring u F)) H - shuffleRows (bring u F) (radialClose U z y H)
end YM.MS.Graphical

set_option autoImplicit false
noncomputable section
namespace YM.MS.Motif
variable {G:Gauge} {n:ℕ}
def δ (a:Arts.L n) : SectorP n→+ℂ:= AddMonoidHom.mk' (fun x=>Complex.I * (x a:ℂ)) (fun x y=>by change Complex.I*((x a+y a:ℝ):ℂ)=_; push_cast; ring ) -- mk'
abbrev rowP (a:Arts.L n): Op ( Shore G n ) ℂ:= moment (δ a)
abbrev axisP (a:Arts.L n) : Mield G n→ₗ[ℂ] Mield G n:= forge (rowP a)
def lip (b:Bool) (a:Option ( Arts.L n )) : Mield G n:= fun c=> leaf ( onX b (a,c))
def A (n:ℕ)(G:Gauge)(i:Arts.L n) : Mield G n:= lip false (some i)
def cwave (n:ℕ)(G:Gauge): Mield G n:= lip false none
def convoke (z:ℂ)(a:Arts.L n) : Mield G n→ₗ[ℂ] Mield G n:= axisP a+ z • jaw G n ( A n G a )
def F₀ (a b:Arts.L n) : Mield G n:= axisP a ( A n G b ) - axisP b ( A n G a)
def cur (z:ℂ)(a b:Arts.L n): Mield G n:= F₀ a b+ z • jaw G n ( A n G a ) ( A n G b )
def Sc (z:ℂ)(G:Gauge)(n:ℕ): Mield G n:= (-z/2:ℂ) • jaw G n (cwave n G) ( cwave n G)
def applyS (z:ℂ)(G:Gauge)(n:ℕ): Chan G n→ Rack G n
 | (none,i)=> Sc z G n i
 | (some a,i)=> convoke z a (cwave n G) i
local notation "S" => field ( Landau.parity ( A:=Arts.L n ) (C:=G.ColorIndex))
def sume (F H:Mield G n): Rack G n:= ∑ i:G.ColorIndex, bite n G (F i) ( H i )
local notation "g"=> cwave n G
local notation "Ω" => jaw G n
lemma realA (a:Arts.L n): Mood false (A n G a):= ⟨ fun i=> note_p (p:=parity) ( onX false ( some a,i)) (fun _=>(1:ℂ)), fun i=> section_n (G:=G) (some a,i) (fun _=>1) ⟩ -- note_p p implicit ? Fint
lemma ghMd : Mood true ( cwave n G ):= ⟨fun i=> note_p (p:= parity) (onX false (none,i)) (fun _=> (1:ℂ)), fun i=> section_n (n:=n) (none,i) (fun _=>1)⟩
variable (z:ℂ)
lemma heatSA (b:Bool)(u:Mield G n)(h:Mood b u)(a:Arts.L n): Mood b (convoke z a u):= by rw [convoke,LinearMap.add_apply,LinearMap.smul_apply]; cases b <;> exact (h.moment (δ a)).add ((realA a|>.jawn h).smul z)
lemma curs (a b:Arts.L n): Mood (G:=G) false (cur z a b):=( ( ( realA b ).moment (δ a) ).sub (realA a |>.moment (δ b))).add (( realA a |>.jawn ( realA b )).smul z)
lemma Shc : Mood false (Sc z G n):= ( ghMd.jawn ghMd ).smul _
lemma application : Lamp (applyS z G n):= by constructor <;> rintro ⟨_|a,i⟩; exacts [Shc z |>.tune i, heatSA z _ _ ghMd a|>.tune i,Shc z|>.rank i,heatSA z _ _ ghMd a|>.rank i]
local notation "σ" => dot (applyS z G n)
local notation "Sg" => forge σ
lemma S_action (a: Arts.L n) : Sg (A n G a)=convoke z a g:= funext fun i=> dot_call ( some a,i)
variable {u:Mield G n} {b:Bool}
lemma comm_d (s:Arts.L n) : Sg (axisP s u)=axisP s ( Sg u):= funext fun _=> dot_moment (δ s)
lemma deriv_v (h:Mood b u)(H:Mield G n): Sg (Ω u H)= Ω (Sg u) H + (cross true b:ℂ) • Ω u (Sg H):= derive h.tune (application z)
lemma S_D (a:Arts.L n) : Sg ( convoke z a u)= convoke z a ( Sg u) + z • Ω (convoke z a g) u:= by simp only [convoke,LinearMap.add_apply, map_add,LinearMap.smul_apply,map_smul,comm_d, deriv_v z (realA a), cross_false',one_smul, S_action]; rw [smul_add]; abel
end YM.MS.Motif
open Plane Koszul Heat Flux Landau Arts
open scoped Topology ContDiff
variable {A:Type} {G:Gauge} {n:ℕ} {F H:Rack G n} {b:Bool} {k:Chan G n}
local notation "S" => field ( Landau.parity ( A:=Arts.L n ) (C:=G.ColorIndex))
abbrev fieldSection (b:Bool)(F:Rack G n): Prop:=∀ k i, D (onX (!b) k,i) F=0
def dot (v:Chan G n→ Rack G n): Op ( Shore G n ) ℂ:= ∑ i:Chan G n, quash parity (onX false i) (v i)
/-- Odd vector input at unstar -/
structure Lamp (v: Chan G n→Rack G n): Prop where
   being i : Pure S (true ^^ parity (onX false i)) (v i)
   onlyA i: fieldSection false (v i)
abbrev leaf (a:Cfield G n): Rack G n:= Motif.note a (fun _=>1)
local infixl:67 "⋄"=> product S
def cape (v:Chan G n→ Rack G n): Rack G n:=
[... 16540 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:38:39

````
command:
cd /WORK/PC-8100049; cat >> notes.md <<'E'
## Source theorem names for the proof (NativeSupport = lean/YangMills/WilsonProof/NativeSupport/YM/MS)
preparation, contracted (Graphical/Leading.lean 105-140) ; joined, formed, unpinned, one, Ready (Graphical/ManyRoot.lean) ; screened, full_regulation, identification (Graphical/Panels.lean) ; LPT.unique.
wickJoin (Graphical/NextWick.lean) ; radialClose, bridging (Graphical/Lines.lean) ; Tail (Swirl/LandLine.lean) ; L0,brush (City/Lines.lean); kPrice=fell all derivatives poly growth.
Two-loop test: ghost self energy, a=-Sigma/p^2, 1 loop Z=3/4, expect Z2=-35/32/eps^2+95/96/eps (CA^2). diagrams D1 rainbow,D2 crossed,D3 gluon SE,D4 three-gluon.
E
mkdir -p out/src; cat > out/src/twoloop_exact.py <<'E'
# Two-loop ghost field renormalization in Landau gauge, exact poles. a=-Sigma/p^2 in units g^2/(16 pi^2), C_A=1.
import sympy as sp
from functools import lru_cache
e=sp.symbols('e'); D=4-2*e
K2,L2,X=sp.symbols('K2 L2 X')   # K2=k^2, L2=l^2, X=(k+l)^2 ; k.l=(X-K2-L2)/2
def G(a,b):   # int d^Dk/(pi^{D/2}) 1/(k^2)^a((k+l)^2)^b = G (l^2)^{D/2-a-b}
    if a<=0 or b<=0: return sp.Integer(0)
    g=sp.gamma
    return g(D/2-a)*g(D/2-b)*g(a+b-D/2)/(g(a)*g(b)*g(D-a-b))
# normalised with exp(gamma e) per loop (MS-bar)
def inner(expr):
    """integrate over k at l^2=1; expr Laurent polynomial in K2,X"""
    expr=sp.expand(expr.subs(L2,1)); r=0
    for t in sp.Add.make_args(expr):
        c,pw=t.as_independent(K2,X); d=pw.as_powers_dict()
        r+=c*G(-d.get(K2,0),-d.get(X,0))
    return r*sp.exp(sp.EulerGamma*e)
def ser(f,n):
    f=sp.simplify(sp.gammasimp(f)); return sp.series(f,e,0,n).removeO()
kl=(X-K2-L2)/2
# ghost self-energy function: Sigma1(l)= g^2 C_A l^2 * s(l), s = int (l P(k) l)/l^2/(k^2 (k+l)^2)
s=inner((L2-kl**2/K2)/(K2*X))
sA=ser(s,2)
# gluon self-energy: log density pi(l)=+l^2 * w , transverse trace /(D-1). gluon loop + ghost loop, from Feynman rules
import itertools
def dimtrace():
    # 1/2 * V3 V3 P P + ghost loop, contracted with P(l)/(D-1). explicit scalar algebra by tensor contraction in symbolic D
    # use generic decomposition: vectors k,l ; metric contraction handled by small tensor engine
    vec={'k':(1,0),'l':(0,1)}
    dot={('k','k'):K2,('l','l'):L2,('k','l'):kl,('l','k'):kl}
    # tensor = dict{frozenset of pairings}: represent term as list of factors: ('g',i,j) or ('v',vecname,i)
    def contract(terms):
        tot=0
        for c,fs in terms:
            fs=list(fs); coef=c
            while fs:
                f=fs.pop()
                if f[0]=='g':
                    i,j=f[1],f[2]
                    if i==j: coef*=D; continue
                    for q,h in enumerate(fs):
                        if j in h[1:] :
                            fs[q]=(h[0],)+tuple(i if u==j else u for u in h[1:]) if h[0]=='g' else ('v',i,h[2]); break
                    else: raise Exception
                else:
                    i,v=f[1],f[2]
                    for q,h in enumerate(fs):
                        if i in h[1:3] and h[0]=='g':
                            o=h[2] if h[1]==i else h[1]; fs[q]=('v',o,v); break
                        if h[0]=='v' and h[1]==i:
                            coef*=dot[(v,h[2])]; fs.pop(q); break
                    else: raise Exception
            tot+=coef
        return sp.expand(tot)
    def mul(*T):
        r=[(sp.Integer(1),())]
        for t in T: r=[(a*b,f+g) for a,f in r for b,g in t]
        return r
    def vecl(cf,i): return [(sp.Integer(c),(('v',i,v),)) for v,c in cf.items() if c]
    def P(i,j,cf,k2): # P_ij(cf)
        r=[(sp.Integer(1),(('g',i,j),))]
        for v,c in cf.items():
            for u,b in cf.items():
                if c*b: r.append((-sp.Integer(c*b)/k2,(('v',i,v),('v',j,u))))
        return r
    # three gluon log-density vertex /(-i g f^{123}) : V3=-g sum_sigma i r_x[y] d(x,w) f^{y w x}
    def V3(legs):  # legs [(idx,cf)]
        r=[]
        for (x,y,w) in itertools.permutations(range(3)):
            sg={ (0,1,2):1,(1,2,0):1,(2,0,1):1 }.get((y,w,x),-1)
            for c,f in vecl(legs[x][1],legs[y][0]): r.append((sg*c,f+(('g',legs[x][0],legs[w][0]),)))
        return r
    neg=lambda c:{v:-b for v,b in c.items()}
    ck={'k':1,'l':0}; cq={'k':-1,'l':-1}; cl={'k':0,'l':1}   # l+k+q=0 incoming at vertex 1
    # colour: f^{acd} f^{bcd}=C_A ; vertex2 legs incoming -l,-k,-q. (-i g)^2=-g^2
    T=mul(V3([('m1',cl),('a1',ck),('b1',cq)]),V3([('m2',neg(cl)),('a2',neg(ck)),('b2',neg(cq))]),P('a1','a2',ck,K2),P('b1','b2',cq,X),P('m1','m2',cl,L2))
    glu=sp.Rational(1,2)*(-1)*contract(T)/(K2*X)
    # ghost loop: vertex factor i g q_mu (outgoing ghost), closed loop sign -1, colour tr(F^aF^b)=-C_A
    # q1=k -> absorbs l -> q2=k+l -> emits l -> k : (ig)^2 (k+l).P(l).k * (-1)*(-C_A) = - k P k
    gho=-(K2-kl**2/L2)/(K2*X)
    return inner(glu)/(D-1),inner(gho)/(D-1)
wg,wh=dimtrace()
wA=ser(wg,2); wB=ser(wh,2)
if __name__=='__main__':
    print('ghost self energy s:',sp.nsimplify(sp.expand(ser(s,1))))
    print('gluon pi/l^2 gluon loop:',sp.expand(ser(wg,1)),' ghost loop:',sp.expand(ser(wh,1)))
# one loop: a1 = -(1-1/D) int 1/k^4 -> pole; Z1=3/4
def K(f):
    f=sp.expand(sp.series(f,e,0,1).removeO()); return sum(f.coeff(e,-j)*e**(-j) for j in range(1,5))
lam=(1-1/D)
# nested: outer log integral int d^Dl/(pi^{D/2}) (l^2)^{-2-n e}: UV pole from [1,inf): Omega/2 * int dx x^{D/2-3-n e+...}= 1/Gamma(D/2) * 1/((n+1) e)
def outer(n): return sp.exp(sp.EulerGamma*e)/sp.gamma(D/2)/((n+1)*e)
Z1=sp.Rational(3,4)/e
def nested(A,sign_out):
    pole=K(A); return K(sp.expand(sp.series(sign_out*lam*A*outer(1),e,0,1).removeO()))-K(sp.expand(sp.series(sign_out*lam*pole*outer(0),e,0,1).removeO()))
# D1: a=-(1-1/D) int 1/k^6 * k^2 s(k) ; D3: a=-(1-1/D) int pi(k)/k^6
r1=nested(ser(s,2),-1); r3=nested(ser(wg+wh,2),-1)
# D2: D=4 finite: a=-(1/2)(1/D) int int l.P(k)P(l).k /(k^2 l^2 k^2 l^2 X)
n2=(kl - kl - kl + kl**3/(K2*L2))   # l.P(k).P(l).k = l.k - l.k -l.k + (l.k)^3/(k^2 l^2)
c2=inner(n2/(K2**2*L2**2*X)); c2v=sp.limit(sp.simplify(sp.gammasimp(c2)),e,0)
r2=-sp.Rational(1,2)*sp.Rational(1,4)*c2v/(2*e)
# D4: explicit components in D=4, SU(2) colour
def D4():
    k,l,c,sn=sp.symbols('k l c sn')
    k1=sp.Matrix([k,0]); k2=sp.Matrix([l*c,l*sn]); k3=-(k1+k2)
    # 4-dim: two transverse directions extra
    ex=lambda v: sp.Matrix([v[0],v[1],0,0]); k1,k2,k3=map(ex,(k1,k2,k3)); ks=[k1,k2,k3]
    sq=[sp.expand((v.T*v)[0]) for v in ks]
    Pm=[sp.eye(4)-v*v.T/q for v,q in zip(ks,sq)]
    eps=lambda a,b,c_: sp.LeviCivita(a,b,c_)
    F=[sp.Matrix(3,3,lambda a,c_: eps(b,c_,a)) for b in range(3)]
    col=sum((eps(a,b,c_)*F[c_]*F[b]*F[a] for a in range(3) for b in range(3) for c_ in range(3)),sp.zeros(3))[0,0]/sp.Integer(4) # /C_A^2
    r=[-v for v in ks]; tot=0
    import itertools as it
    left=Pm[0]; right=Pm[2]; mid=Pm[1]*k1   # v1: p via P(k1); v2: q2=k1+k2 -> P(k2)k1 ; v3: p via P(k3)
    for (x,y,w) in it.permutations(range(3)):
        sg=sp.LeviCivita(y,w,x)
        for m in range(4):
            for idx in range(4):
                # tensor r_x[mu_y] delta(mu_x,mu_w): contract
                val=[None]*3
                # sum over p direction average -> left[m,mu1] right[m,mu3]
                f=[lambda u:left[m,u],lambda u:mid[u],lambda u:right[m,u]]
                tot+= sg*f[x](idx)*f[w](idx)*(sum(r[x][u]*f[y](u) for u in range(4)) )
    # factors: (ig)^3 * (-g i) = -g^4*i^4 = -g^4 ; a=-Sigma/p^2
    tot=sp.simplify(tot.subs(sn**2,1-c**2)); tot=sp.simplify(sp.expand(tot).subs(sn,sp.sqrt(1-c**2)))
    tot=tot.subs({k:sp.sqrt(K2),l:sp.sqrt(L2)}); tot=sp.simplify(tot.subs(c,kl/sp.sqrt(K2*L2)))
    # q1=k1: ghost lines 1/k1^2, 1/k3^2(q2=-k3). gluon 1/(K2 L2 X)
    return col,sp.factor(tot)
col,n4=D4()
ig=sp.together(-(col*(-1))*n4/4/(K2*L2*X)/(K2*X))
c4=inner(sp.expand(sp.apart(sp.expand(ig),K2)) if False else sp.expand(ig)); c4v=sp.limit(sp.simplify(sp.gammasimp(c4)),e,0)
r4=c4v/(2*e)
if __name__=='__main__':
    print('colour D4',col,'numerator D4',n4)
    for n,r in (('D1',r1),('D2',r2),('D3',r3),('D4',r4)): print(n,'R-pole of a:',sp.expand(r))
    print('Z2 = ',sp.expand(-(r1+r2+r3+r4)))
E
time timeout 300 python3 -I out/src/twoloop_exact.py

description:
Compute exact two-loop ghost renormalization poles

timeout:
310000
````

### TOOL RESULT  2026-12-29T01:38:44

````
ghost self energy s: 1 + 3/(4*e)
gluon pi/l^2 gluon loop: 89/36 + 25/(12*e)  ghost loop: 2/9 + 1/(12*e)
colour D4 1/2 numerator D4 -sqrt(K2*L2)*(-13*K2**(13/2)*L2**3 + 12*K2**(11/2)*L2**4 + 28*K2**(11/2)*L2**3*X + 14*K2**(9/2)*L2**5 + 52*K2**(9/2)*L2**4*X - 18*K2**(9/2)*L2**3*X**2 - 12*K2**(7/2)*L2**6 + 28*K2**(7/2)*L2**5*X - 20*K2**(7/2)*L2**4*X**2 + 4*K2**(7/2)*L2**3*X**3 - K2**(5/2)*L2**7 + 4*K2**(5/2)*L2**6*X - 6*K2**(5/2)*L2**5*X**2 + 4*K2**(5/2)*L2**4*X**3 - K2**(5/2)*L2**3*X**4 + 12*K2**4*sqrt(L2)*(K2*L2)**(5/2) + 38*K2**3*L2**(3/2)*(K2*L2)**(5/2) - 36*K2**3*sqrt(L2)*X*(K2*L2)**(5/2) + 42*K2**2*L2**(5/2)*(K2*L2)**(5/2) - 78*K2**2*L2**(3/2)*X*(K2*L2)**(5/2) + 36*K2**2*sqrt(L2)*X**2*(K2*L2)**(5/2) - 48*K2**2*sqrt(L2)*(K2*L2)**(7/2) + 18*K2*L2**(7/2)*(K2*L2)**(5/2) - 48*K2*L2**(5/2)*X*(K2*L2)**(5/2) + 42*K2*L2**(3/2)*X**2*(K2*L2)**(5/2) - 56*K2*L2**(3/2)*(K2*L2)**(7/2) - 12*K2*sqrt(L2)*X**3*(K2*L2)**(5/2) + 48*K2*sqrt(L2)*X*(K2*L2)**(7/2) + 2*L2**(9/2)*(K2*L2)**(5/2) - 6*L2**(7/2)*X*(K2*L2)**(5/2) + 6*L2**(5/2)*X**2*(K2*L2)**(5/2) - 8*L2**(5/2)*(K2*L2)**(7/2) - 2*L2**(3/2)*X**3*(K2*L2)**(5/2) + 8*L2**(3/2)*X*(K2*L2)**(7/2))/(8*K2**(7/2)*L2**4*(-K2**(3/2)*sqrt(L2) - sqrt(K2)*L2**(3/2) + sqrt(K2)*sqrt(L2)*X + K2*sqrt(K2*L2) + L2*sqrt(K2*L2)))
D1 R-pole of a: -9/(64*e) + 9/(32*e**2)
D2 R-pole of a: -3/(128*e)
D3 R-pole of a: -1/(3*e) + 13/(16*e**2)
D4 R-pole of a: -63/(128*e)
Z2 =  95/(96*e) - 35/(32*e**2)

real	0m5.095s
user	0m5.032s
sys	0m0.060s
````

### TOOL CALL Bash  2026-12-29T01:40:07

````
command:
cd /WORK/PC-8100049; date -u; cat out/log.md | tail -15; timeout 100 python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss_$$.txt 2>&1; grep -n -i "YM-D8\|reference" /tmp/iss_$$.txt | cut -c1-200 | tail -12; wc -l /tmp/iss_$$.txt
echo "- $(date -u '+%F %H:%M') UTC. Exact two-loop computation of the Landau-gauge ghost field renormalization (four overlapping or nested diagrams, massless lines). Poles -35/32 and 95/96 in units C_A^2 (g^2/16 pi^2)^2, as expected from the published anomalous dimensions. One-loop polarization constants 89/36 and 2/9 reproduced from Feynman rules." >> out/log.md
ls probe out/src out/runs; wc -l notes.md; sed -n 1,200p notes.md | cut -c1-600 | head -120

description:
Check time, public issues, log and notes

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:40:08

````
Tue Dec 29 01:40:07 UTC 2026
# Log (times from date -u)

- 2026-12-29 01:28 Start. Public issue search: no new post on block YM-D8. Pinned Lean source and assessment downloaded for reading.
201 /tmp/iss_2884190.txt
out/runs:

out/src:
twoloop_exact.py

probe:
closure_test.py
ddim.py
ddim2.py
exact4.py
fetch.py
i.py
kappa.py
lean.cfg
more.cfg
nested.py
sizes.py
soft.py
soft8.py
subs.cfg
tree.py
37 notes.md
# notes (working memory, not public)
Start 01:15 UTC 29 Dec 2026. Files: dl/src/lean (883 Lean files, all under /YM/MS/, link dl/L), dl/subs (assessment tex + check Lean files), dl/informal/m.pdf (manuscript).
python3 (system) has numpy 2.3.4 scipy 1.16.3 sympy 1.14.0 mpmath 1.4.1.

## KEY IDEA (01:40): all orders, not only one loop
1. Source theorem `calculates_bulk` (ScaleForest/AllHistories.lean): history sum solves `leader` = flow with force program + step0. `LPT.unique`/`unique_B` (Dock/Assembly, Make/Dart). So NO graph counting for Lemma 2.
2. Fixed z generic: X_n(l;z) unit-length kernels, l = explicit loops. Unique solution smooth at p=0 (homogeneous degree nonint for l>=1), l=0 by initial condition B+P.
   Conventional C_rho kernels (alpha in [0,rho^2]) solve the same flow -> equal.
3. IR at all orders, fixed z on |z|=delta: hard momenta lambda p (N legs, nonexceptional), n soft legs O(1) with soft sum exactly 0.
   Bound |X_{N,n}(q; lambda p)| <= C (1+|q|)^K lambda^{2-N+c|z|} for n>=2. Proof by flow from M=1 to lambda. bridges with hard momentum exp small,
   bridge at momentum 0 vanishes (shell(0)=0). => n=0: lambda-derivative of scaled kernel is O(lambda^{-2+c|z|}), so limit exists.
4. R_rho(z) analytic in |z|<2delta (source finiteness), converges uniformly on |z|=delta => max principle => converges in disc, R_inf analytic at 0.
   => source counterterms make massless theory finite => = conventional MS-bar counterterms by uniqueness of pure-pole local. rate O(rho^{-2+delta'}).
5. R_inf(z) = conventional massless dimreg: large-rho expansion of alpha integrals, constant term = Speer continuation (kappa_e aux exponents), other exponents contain 2 z l_soft, l_soft>=1, so no collision.
6. Same for one marked insertion (`comet`, `computes_mark`, `unique_M`), all nonempty subset sums nonzero.
Open: scheme X conversion, several marks / contact terms, OPE coefficients.
## 01:55 bigger target: raw correlation coefficients C_{n,k}(x) (public graphCorrelation) at all orders
Public def: YangMills/PerturbativeMatching/GraphCoefficients.lean -> YM.MS.Graphical.fullGraph (Panels.lean) = bouquet(irRemoved) ; irRemoved = lim_{t->inf} regularPart(clusters) (z->0 first, then IR length).
clusters (Graphical/ManyRoot.lean): recursion over pin subsets: bulk trees + touchPair joins + pinTower closures, zero start at -inf for >=2 pins. 
IR in position space at fixed z: |X_{S,n}(q; x/lambda)| <= C lambda^{h_S-1+c|z|} for n>=1 soft legs => limit exists with rate rho^{-1+}. Then max principle.
Lemma (alpha sectors): Hepp sector t_j exponents s_j = n_j - z L_j + kappa(gamma_j), V/U = t_{j*}..t_E W, W>0. Large T=rho^2: I_rho = I_inf + sum T^{n - z(L-L_j) + kappa(comp)}; L-L_j>=1 when no zero-momentum bridge. So constant term isolated at kappa=0, z small nonzero.
Conventional MSbar counterterms characterised as unique pure-pole local ones making massless nonexceptional kernels finite.
Two-loop check to do: ghost self-energy Landau gauge with C_rho lines at p->0, expect gamma: 1 loop 3/4 C_A, 2 loop 95/48 C_A^2 (2*95/48+59/8=34/3).
#6433 assumed "raw reference identification" as hypothesis; that is what we prove. #7308: City.L0 vs Schwinger propagator.
## 01:45 STRUCTURE OF THE FULL PROOF (whole block YM-D8)
OPE entry = Ordinary.read(correlation) unique; ConversionValid determined by raw correlation M + prescription P (conversionValid_unique). => raw equality for all n,k,x gives C^X and OPE^X equality.
P1 closeG = D-int functional (entire in z). P2 source kernels = cut-off D-dim Wick expansion (flow uniqueness: page l>=1 difference homo
[... 1565 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:40:09

````
command:
cd /WORK/PC-8100049; timeout 100 gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=txtwrite -sOutputFile=dl/informal/m.txt dl/informal/m.pdf 2>&1 | tail -2; wc dl/informal/m.txt; grep -n -i "minimal subtraction\|MS-bar\|dimensional reg\|dimensional ren\|conventional" dl/informal/m.txt | cut -c1-220 | head -50

description:
Extract manuscript text and search for scheme statements

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:41:41

````
61027  726915 6381108 dl/informal/m.txt
grep: dl/informal/m.txt: binary file matches
````

### TOOL CALL Bash  2026-12-29T01:41:44

````
command:
cd /WORK/PC-8100049; timeout 30 grep -a -n -i "minimal subtraction\|MS-bar\|dimensional reg\|dimensional ren\|dimensional cont\|Breitenlohner\|conventional" dl/informal/m.txt | tr -s ' ' | cut -c1-230 | head -60; timeout 20 grep -a -n -i "YM-D8\|#8892\|#6433" /tmp/iss_2884190.txt | cut -c1-200 | head; head -c 600 /tmp/iss_2884190.txt

description:
Search manuscript text for scheme statements

timeout:
60000
````

### TOOL RESULT  2026-12-29T01:41:44

````
9: its coeﬀicients and the short-distance correlations agree with modified minimal subtraction to every
20: the running of the fitted coupling gives the conventional one-loop coeﬀicient 43/3.
106: Part V. Matching conventional perturbation theory 655
108: 79. Minimal subtraction in lattice spacing and the leading logarithms 657
109: 80. From the position scheme to dimensional minimal subtraction 679
219: finite-dimensional regularized integral and then taking a continuum limit.
304: Part V relates these predictions to the perturbative calculations conventionally used in Yang–
307: subtraction in the lattice spacing, then with dimensional regularization and modified minimal sub-
346: ultraviolet intervals gives the conventional one-loop coeﬀicient 43/3. The gauge field contributes
578: To make sense of these expressions, we need to introduce a regulator. In dimensional regularisa-
1150: conversion to minimal subtraction in the lattice spacing. Theorem 87.1 also identifies the
1177: scheme to conventional subtraction prescriptions and derives the further perturbative and real-
19112: Withtheforwardconventionalreadyfixed, the Fourier transform of sgn(t)e−E|t| is −2ip/(E2+p2),
21611: for the conventional-scheme comparisons in Part V.
21736: Part V identifies this perturbative calculation with conventional subtraction schemes. It also
22276: inverse-ρm errors in those coeﬀicients, is not yet the conventional perturbative singularity claim.
23644: separated configurations. We begin with the finite-dimensional contact calculation on continuum
24431: The comparison with conventional lattice perturbation theory first requires control of infrared
24592: propagation, conditional-to-conventional diagram comparison, or multipoint reports are required as
25630: eachfinite arity admitted in the fixed-order comparison. These can be calculated by the conventional
26234: in a regulator-free conventional scheme.
26535: values in a scheme such as minimal subtraction.
26981: This definition does calculate a perturbative separated OPE in the conventional short-distance
27130: haven’t computed a conversion to modified minimal subtraction or proved a result for elementary
29565: weight w on the output within ≤ h, the coeﬀicient is the corresponding conventional-scheme
29654: starting from conventional Wilson lattice Feynman rules at a finite cutoff (with the specified sym-
31649: to every fixed order. Part V then identifies the conventional subtraction schemes.
31655: (including the unit). All arities and grade filters are taken fixed at a time. The conventional
31736: weight w, one has the same conventional-scheme asymptotic agreement through all fixed or-
32863: horizons, and then compare the finite nested expression with conventional perturbation theory. The
33529: the conventional PT prescription of Theorem 71.1, using its analytically continued Euclidean point
33590: conventional mass units, and put Ts φ(y) = χ(y/s)P ya∂aφ(0), with Ts = 0 for m < 0. If
33805: order. All the operations in (74.4) at each order are usual finite integrals of the conventional-scheme
34990: Part V. Matching conventional perturbation theory
34994: struction. For comparison with conventional Yang–Mills calculations, we need to express the same
35001: correlations and OPE coeﬀicients agree with those computed in the modified minimal subtraction
35021: sions turns ultraviolet divergences into poles in ǫ. In ’t Hooft’s minimal subtraction one removes
35028: dimensional contractions and subtractions. Only then do we impose the four-dimensional identities
35099: Matching conventional perturbation theory
35119: 79. Minimal subtraction in lattice spacing and the leading logarithms
36255: 80. From the position scheme to dimensional minimal subtraction
36258: spacing. To compare with the conventional continuum calculation, we now pass to dimensional reg-
36259: ularization and modified minimal subtraction, denoted MS.
36460: We define d
[... 2101 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:41:46

````
command:
cd /WORK/PC-8100049; L=dl/L; ls -la dl/L | cut -c1-200; F=$(find dl/src/lean -name ManyRoot.lean -o -name Panels.lean -o -name NextWick.lean -o -name PricePin.lean | grep Graphical); wc -l $F; P=$(echo "$F" | grep -v Native | grep ManyRoot); sed -n 1,260p $P | cut -c1-190

description:
Re-read cluster recursion definitions

timeout:
60000
````

### TOOL RESULT  2026-12-29T01:41:46

````
lrwxrwxrwx 1 user user 8 Dec 29 01:24 dl/L -> src/lean
  111 dl/src/lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/PricePin.lean
  172 dl/src/lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/ManyRoot.lean
  111 dl/src/lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Panels.lean
  100 dl/src/lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/NextWick.lean
   14 dl/src/lean/YM/MS/Graphical/PricePin.lean
   39 dl/src/lean/YM/MS/Graphical/ManyRoot.lean
   31 dl/src/lean/YM/MS/Graphical/Panels.lean
   15 dl/src/lean/YM/MS/Graphical/NextWick.lean
  593 total
import YM.MS.Graphical.DeepClusters
import YM.MS.Rake.Cluster

set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical
open Set Filter Function Finset MeasureTheory Real Metric
open Plane Koszul Flux Landau Arts Arc Wire Rock Path Alps
open _root_.YM.MS.Shine Hem Mell Pearl Train Rake
open scoped Topology ContDiff Interval
variable {I: Type} [LinearOrder I] {G: Gauge}
structure Population (G : Gauge) (I : Type) where
  height : I→ℕ
  x : I → Tone.QP
  y : ℝ
  bulk : ℕ → Schedule G
  single : I → ℕ → Schedule G
namespace Population
variable {m n: ℕ} {X: Population G I} {s t: Finset I}
variable (X)
abbrev points : Position I Unit := fun i _=> X.x i
abbrev sepCost (s t : Finset I) := rootX X.points t () - rootX X.points s ()
abbrev budget (n : ℕ) (s : Finset I): ℕ := (∑ i ∈ s, X.height i)+ 2*n
abbrev groupedTree (bulk side : ℕ → Schedule G) (n : ℕ) := ∑ i ∈ Domain.paths n 0,
   treeAt (bulk (n-i)) (side i)
abbrev Packets (G : Gauge) (I : Type):= Finset I → ℕ→ Schedule G
def touchPair (T : Packets G I) (s t : Finset I) (n : ℕ) : Schedule G :=
  ∑ i ∈ antidiagonal n, joinAt (X.sepCost s t) X.y (T t i.1) (T (s \ t) i.2)
def links (side : ℕ→Schedule G) (T : Packets G I) (s : Finset I) (n : ℕ) :=
  groupedTree X.bulk side n + ∑ t ∈ picks s, touchPair X T s t n
def closeM (T : Packets G I) (s : Finset I) (n : ℕ) : Schedule G :=
  Nat.strongRecOn n (fun m h=> pinTower X.y (X.links (fun i => if h' : i < m then h i h' else 0) T s m) (X.budget m s))
def recursion (s : Finset I) (f : ∀ t:Finset I, t ⊂ s → ℕ→Schedule G) (n : ℕ) : Schedule G :=
  if h:s.Nonempty then
    if s.card<2 then X.single (s.min' h) n else X.closeM (fun t=> if h:t ⊂ s then f t h else 0) s n
  else 0
def clusters : Packets G I := fun s=> Finset.strongInductionOn s X.recursion
end Population
end YM.MS.Graphical
````

## ASSISTANT  2026-12-29T01:41:48

The manuscript has direct statements on this. I'll read those passages, since they decide how to phrase novelty.

### TOOL CALL Bash  2026-12-29T01:41:50

````
command:
cd /WORK/PC-8100049; s(){ sed -n "$1p" dl/informal/m.txt | tr -s ' ' | tr -d '\000' | cut -c1-260; echo ------; }; s 35014,35034; s 36455,36530; s 37395,37412; s 37588,37612

description:
Read manuscript passages on dimensional regularization
````

### TOOL RESULT  2026-12-29T01:41:50

````
divergent coeﬀicients consist of inverse powers of the spacing and polynomials in its logarithm.
 Subtracting them in the specified minimal convention gives a mass-independent lattice scheme.
 Section 79 proves its existence and uniqueness, constructs its finite relation to the position scheme,
 and derives the leading logarithms and the all-order trace identity. Both calculations start from the
 same Wilson lattice diagrams.
 Bollini and Giambiagi [22] and, independently, ’t Hooft and Veltman [23] developed dimensional
 regularization. Continuing the momentum integrals and tensor contractions to D = 4 − 2ǫ dimen-
 sions turns ultraviolet divergences into poles in ǫ. In ’t Hooft’s minimal subtraction one removes
 just the pole terms [46]. The modified prescription MS uses the scale convention of Bardeen, Buras,
 Duke and Muta [47]. In Section 82 we keep an infrared cutoff while making these subtractions.
 Convergence at large distances can then be addressed separately.
 For composite fields, the order of these operations matters. A tensor expression that vanishes
 in four dimensions can be nonzero at D = 4 − 2ǫ. Multiplication by a pole can leave a finite
 contribution after subtraction. We therefore keep the tensor indices open while performing the
 dimensional contractions and subtractions. Only then do we impose the four-dimensional identities
 and identify the physical fields, including any surviving finite contribution.
 Preserving gauge symmetry. Theperturbativecalculation uses gauge fixing, auxiliary variables,
 and ghost fields. Their identities constrain the local terms that renormalization can generate. To
 follow these identities through integration, we express them in the Batalin–Vilkovisky master equa-
 tion. Section 81 shows that Gaussian integration transports this equation to the remaining variables
 at each scale.
------
 sum of external momenta, and P0,ρ vanishes at zero to order at least 2M, also on the mesh. No
 coincident momentum distribution is being differentiated by this test; the kernels multiplying the
 single conservation factor are used throughout. We will apply this observation in place of extracting
 the Slavnov equation for gauge-fixed infinite-volume diagrams at exceptional momenta.
 82. Dimensional prescription before the adiabatic limit
 We define dimensional regularization (DR) with a Wilsonian infrared cutoff at length ρ. The
 modification of the propagators at high momenta is exponentially small. We need a prescription
 that remains compatible when this cutoff changes, or when we integrate down to lower momenta.
 Withphysicalcouplingsandfieldsexpressedinfour-dimensionalunits, eachindependentmomentum
 integration uses
 dDk
 (82.1) (ζµ2)ǫ , D=4−2ǫ, ζ = eγE/(4π),
 (2π)D
 γE Euler’s constant, µ > 0 the MS renormalization mass. That is, factors of µ are arranged so that
 translation-invariant vertex kernels (conservation factored out) use four-dimensional engineering
 dimensions, with (82.1) once per independent loop at all gluon, ghost, and antifield contractions,
 including BV loop contractions. Equivalently write the momentum conservation delta dual to this
 measure at each vertex, and use convolution and position Fourier measure accordingly (one overall
 position action integral uses the inverse factor (ζµ2)−ǫ). Subtract just the pole part at ǫ = 0 with
 this choice. Use ~ = g2, where g fixed here denotes the MS coupling at µ; local counterterms
 below enter with positive powers of ~ and no finite term. Set initial polynomial powers of g aside
 on operator normalizations. In this section “bare DR graphs” means graphs computed with no
 dimensional pole counterterms (we allow arbitrary given polynomial input vertices); of course this
 terminology does not specify any bare lattice graphs.
 82.1. Gaussian packets in dimensionally continued tensor calculus. To integrate at non-
 integer D we use a polynomial tensor calculus generated by δij and scala
[... 8623 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:41:51

````
command:
cd /WORK/PC-8100049; grep -a -n "Theorem 87.1\|Zimmermann\|Lowenstein\|Speer\|Hepp\|BPHZ" dl/informal/m.txt | tr -s ' ' | cut -c1-220 | head -30; grep -n -i "conventional" dl/subs/november-matching-assessment.tex | cut -c1-260 | head -40

description:
Find theorem 87.1 and assessment remarks
````

### TOOL RESULT  2026-12-29T01:41:51

````
291: a single point. Wilson proposed this operator product expansion (OPE) [16], and Zimmermann
1150: conversion to minimal subtraction in the lattice spacing. Theorem 87.1 also identifies the
21601: point, with coeﬀicients depending on the positions inside the cluster. Zimmermann established
22469: to continuum separated Wick/BPHZ or dimensional-subtraction tree order, using the corresponding
23934: prescription rather than, for example, establishing comparison of an all-order continuum BPHZ
35102: perturbative order. Theorem 87.1 gives this comparison in the unselected hierar-
36268: character. Theorem 87.1 gives the asymptotic comparison obtained by making this substitution.
38523: Theorem 87.1 (Separated Yang–Mills comparison with MS). Use the Wilson construction, com-
40395: exterior tests gives (87.8). Theorem 87.1 therefore transfers the separated correlation and OPE
60804: theory in modified minimal subtraction through every fixed order (Theorem 87.1). At zero spatial
60884: [17] W.Zimmermann,“Normalproductsandtheshortdistanceexpansionintheperturbationtheoryofrenormalizable
57:a full identification with an independently specified conventional reference
150:The intended conventional reference is pure Euclidean Yang--Mills theory
245:polynomials; their comparison with a conventional renormalized operator
255:Color and coupling & Submitted metric, $f^{bc}{}_a$, and $G.\mathrm{casimir}$; conversion to $g_X$ by the fixed calibration. & Trace metric and adjoint Casimir checked; conventional SU($N$) conversion stated in Section~\ref{sec:completion}.\\[4pt]
259:Subtraction & Pure-pole subtraction in \eqref{eq:scheme}, with child counterterms included in each summed scale sector. & Forest identity, ghost finite value and gluon finite value checked; box compared analytically. Conventional all-order forest/continuat
396:between these objects and individual conventional Feynman graphs would
411:$C^{ab}=C_A\delta^{ab}$ in the submitted metric. The conventional integral
454:and scale. The conventional integral-to-Gamma reduction
467:constant. We give the conventional calculation first, then the source
817:We calculate the conventional Landau-gauge bubble through its finite term
948:conventional dimensional regularization. Equation~\eqref{eq:full-two-point}
949:is therefore the complete conventional pure-gauge one-loop two-point
1015:it does not complete the human review or establish the conventional
1093:equivalence of all renormalized BV source insertions with a conventional
1182:The remaining all-order comparison with conventional dimensional
1184:fixing what ``the conventional $\MS$ reference'' means for these open
1219:such as $F_0^2$ does not by its name identify a conventional interacting
1276:and subtraction prescription coincide with the intended conventional
1309:of their conventional interpretation. Helper theorems must be read with
1319:integral. The conventional identification of overlapping incidence-graph
1334:identification with conventional interacting BRST and equation-of-motion
1344:independent conventional mixing matrix for a chosen operator.
1404:with independent conventional calculations, and explicit source machinery
1453:The independent conventional box calculation is reproduced by
1475:only. It does not prove a conventional all-order forest equivalence.
````

### TOOL CALL Bash  2026-12-29T01:41:56

````
command:
cd /WORK/PC-8100049; s(){ sed -n "$1p" dl/informal/m.txt | tr -s ' ' | tr -d '\000' | cut -c1-240; echo ------; }; s 37412,37440; s 37500,37587; s 37612,37720

description:
Read manuscript section on the infrared limit exchange
````

### TOOL RESULT  2026-12-29T01:41:56

````
diagrams with the stated choice of ordinary IR limit. The separate equality with the LPT diagrams
 is not part of its definition.
 Wecan for now include all multiple-J contacts required for the continuum DR prescription (de-
 fined by the coeﬀicient procedure of Theorem 82.3, with no assertion needed here on exact higher-
 source quantumidentities). The result at each ρ can be read as a distribution kernel for the displayed
 external variables (including the J tests) in actual four dimensions, using the packet representation.
 It is the continuum connected amputated/interaction reading using the IR-regulated Wick covari-
 ances. In particular differentiated in k copies of J, then evaluated at zero dynamical fields, it
 gives, after multiplying by ~k−1, the usual connected correlations of the unscaled operators, up to
 local source contact counterterms (the factor follows from the log convention with sources in the
 numerator). For each insertion first choose a common minimum-rank bound r as in Theorem 84.1,
 then multiply by g−r. The prescribed physical lifts retain their free slot rank before dimensional
 specialization, so that rank may be used for them. The resulting separated correlations have only
 nonnegative powers of g. Indeed, in a graph with m vertices of field ranks nv and no external dy-
 namical legs, at least k carrying source incidences in a product of separated single-source insertions
 k−1+1+1Pvnv−m
 (higher-source contacts absent), the loop factor for this reading is ~ 2 times positive
 explicit vertex orders, while the bare minima are as in Section 82 and unmarked nontrivial vertices
 at least quadratic, giving at least gPri prior to dividing out the operator factors. Disconnected
 readings are of course restored by products over partitions.
 For a field basis use any fixed graded G-invariant free Maxwell-jet basis as in (84.1), with slot-
 number grading kept, an equivariant lift to curvature polynomials, and its chosen covariantization
 and dimensional continuation in open-index notation. More explicitly for the latter choice one
 can do the MS subtraction on all the needed open F and covariant derivative tensors with color
 contractions, before projection of their Lorentz indices to the real four-dimensional basis components,
 then apply this projection after the pole calculation. This fixes also the choice for pseudoscalars,
 and for combinations related by four-dimensional tensor identities. All answers on the physical
 basis below refer to this prescription. We discuss evanescent insertions and their physical quotient
 further below.
------
 ρ,z
 Indeed for type 2 with previously established rapid bounds or the singleton bounds, take the gain
 (85.1) to any order, absorbing also all derivative costs. Type 1 already uses a rapid bound on its Z
 input. Integrating from zero is now immediate, with rescaling into ρ from the earlier σ wavelengths
 (andchoosingrapidboundstocoveranychangeofanchorintheboundedgeometry). Forderivatives
 or evaluation on a fixed compact joint domain of the xi, allow any fixed seminorm requirements
 accordingly. This recursion reads exactly the continuum multi-source distribution kernel from The-
 orem 82.3 at separated insertions: that kernel satisfies (81.7), so on any test supported as indicated
 its difference from the recursion through a given (Z,l,n) has zero log-scale derivative, by induction.
 704 CONTINUUM YANG-MILLS THEORY
 In making this test note that all flow operations treat the source positions simply as external param-
 eters, and applying the inductive equality inside the contractions is legitimate with smooth external
 test extensions and the polynomial bounds, by integrating the unmarked anchor and applying the
 derivative-distribution rules; the identification on compact tests extends to the weighted tests used
 here by increasing q and taking smooth compact truncations in the dynamical variables.
 Finally this distri
[... 16465 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:41:58

````
command:
cd /WORK/PC-8100049; ls input; grep -n "YM-D8" -r input/*.md input/*.json notes_plan.md notes_statement.md | cut -c1-300 | head -20; python3 -I - <<'E'
import json,re
d=json.load(open('input/problem.json')); s=json.dumps(d,ensure_ascii=False)
i=s.find('YM-D8'); 
while i>=0 and i<len(s):
    print(s[max(0,i-200):i+1800]); print('=====');break
E

description:
Re-read the block statement
````

### TOOL RESULT  2026-12-29T01:41:58

````
accepted_results.json
problem.json
related_index.md
related_issues.json
input/related_index.md:1:# Public posts on block YM-D8 of PC-141 (full bodies in related_issues.json)
input/related_index.md:3:- #4220 by yuema137, 2026-12-20, closed, grade None: [PC-141] Challenge: Yang–Mills roadmap — regime labels for the settled cases, a U(1) trial for weak-coupling proofs, and a graded perturbative comparison (layer B, YM-D16, YM-D8)
input/related_index.md:5:- #4998 by Greyyy-HJC, 2026-12-22, accepted: [PC-141] Solution: YM-D8 - a non-collinear ghost-box test with vanishing pole and tree projection
input/related_index.md:7:- #6433 by bochencs, 2026-12-24, accepted: [PC-141] Partial result (YM-D8): Conventional Landau-gauge MS-bar finite-probe OPE positivity, conditional scheme-X lift invariance, pseudograph forest bijection, and two-loop benchmarks
input/related_index.md:9:- #6848 by DTitovAI, 2026-12-24, accepted: [PC-141] Solution: YM-D8 — A scalar Wilson coefficient for the Ward stress at one loop and its first nonzero trace
input/related_index.md:11:- #7308 by DavetheSlayer, 2026-12-25, accepted: [PC-141] Partial result (YM-D8): Exact City.L0 vs. Schwinger Landau propagator identity, all-orders stress-F^2 OPE, four scheme-X invariants, and universal simple-group 1-loop renormalization
input/related_index.md:12:  Result: **Partial result** on `YM-D8` with four verified exact-rational theorem packages: 1. **Resolves the `City.L0` vs. Schwinger Landau-gauge propagator discrepancy from `#6433`** (Theorem 1): proves the exact finite-cutoff identity $G^{\mathrm{Schw}}_{ij} - G^{\mathrm
input/related_index.md:13:- #8892 by xiaohuang-6, 2026-12-26, accepted: [PC-141] Solution (YM-D8): Exact bareTriangle conformal theorem, 2-loop subdivergences & City.L0 IR, 1-loop F^2 dictionary, and 2-loop general-R_xi MS-bar bridge
input/problem.json:4: "title": "YM-D8: Identify the submitted perturbative reference with conventional MS-bar",
input/problem.json:9: "block": "YM-D8",
input/related_issues.json:4:  "title": "[PC-141] Challenge: Yang–Mills roadmap — regime labels for the settled cases, a U(1) trial for weak-coupling proofs, and a graded perturbative comparison (layer B, YM-D16, YM-D8)",
input/related_issues.json:12:  "body": "### Problem\nPC-141 (Yang–Mills roadmap: layer B, and nodes YM-C3, YM-C5, YM-C6, YM-E1, YM-E4, YM-D16, YM-D8)\n\n### Challenge type\nOther\n\n### Description\nFourth note in the series (#4204, #4207, #4208; overall note #4217). It proposes regime labels for 
input/related_issues.json:16:  "title": "[PC-141] Solution: YM-D8 - a non-collinear ghost-box test with vanishing pole and tree projection",
input/related_issues.json:25:  "body": "### Problem\n\n[PC-141 · Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/#commons/p/PC-141)\n\n### Which open part does this address?\n\n[YM-D8](https://openrsi.foundation/openrsi-physics/#yang-mills/YM-D8), an independent one-
input/related_issues.json:29:  "title": "[PC-141] Partial result (YM-D8): Conventional Landau-gauge MS-bar finite-probe OPE positivity, conditional scheme-X lift invariance, pseudograph forest bijection, and two-loop benchmarks",
input/related_issues.json:38:  "body": "### Problem\n\n[PC-141 · Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/#commons/p/PC-141)\n\n### Which open part does this address?\n\n[YM-D8](https://openrsi.foundation/openrsi-physics/#yang-mills/YM-D8) — Partial result t
input/related_issues.json:42:  "title": "[PC-141] Solution: YM-D8 — A scalar Wilson coefficient for the Ward stress at one loop and its first nonzero trace",
input/related_issues.json:51:  "body": "### Problem\n\n[PC-141 · Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/commons/p/PC-000141/) · [YM-D8 · Compare the submitted perturbative reference with conventional modified minimal subtraction](https://openrsi.foundation
input/related_issues.json:
[... 2358 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:42:11

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; c(){ sed -n "$2p" $1 | grep -v '^import\|^open\|^set_option' | cut -c1-220; echo "------ $1"; }; c YM/MS/Dock/Earn.lean 1,80; c YM/MS/Dock/Recipes.lean 1,60; c YM/MS/Dock/Make.lean 1,40; c YM/MS/Dock/Assembly.lean 1,60; c $N/Dock/Recipes.lean 1,40

description:
Re-read flow equation structures
````

### TOOL RESULT  2026-12-29T01:42:11

````
/-!
# Zero-cycle part and MS scheme requirements

Output Pole is addition in bare. `Joint H J X B P` uncycled flow with Inhomogeneous T (may use X itself for actual equations). Counterpart uniqueness. `Vibe`: param at all weights; equality valid only in $ℓ$ finite. $P
 -/
noncomputable section
namespace YM.MS.Dock
variable {I:Type}{G:Gauge}{X Y F Z J L:Flats G}{U: Mob G}{f g p q:Coat G}{b c:Bool}{t r:ℤ}{n h ℓ:ℕ}{i:ℂ}
abbrev Return (F:Flats G)(f:Coat G)(h:ℕ): Prop:= ∀ᶠ i in dotty, Wind (fun t=>plow (-(h:ℂ)) t (F 0 i)) atBot (f i)
abbrev Count (p:Coat G)(h:ℕ): Prop:= ∀ i, Home (p i) h
structure Joint (h:ℕ)(J X: Flats G)(B P:Coat G): Prop where
    advance: Vibe h X J -- yes order
    toll: Stay h X
    wet: Merg X
    ice: Cool P
    worth: mer P
    back: Count P h
    sip: Return X (B+P) h
-- closure linear
lemma vibe_plus (ht:Vibe h X Y)(hp:Vibe h J F): Vibe h (X+J) (Y+F):= (ht.and hp).mono fun _ hv i=> (hv.1 i).plus (hv.2 i)
lemma vibe_trans (hQ:Vibe h X Y)(hp:Pact X Z)(ht:Pact Y F): Vibe h Z F := by filter_upwards [hQ,took hp,took ht] with i hi hp ht k; rw [← ht,← hp]; exact hi k
lemma vibe_static (hp:Vibe h X Y)(c:ℂ): Vibe h (c • X) (c • Y):= hp.mono fun _ he n=> (he n).smul _
lemma vibe_zero : Vibe h (G:=G) 0 0:= Eventually.of_forall fun _ _=> Mell.Trail.zero
lemma vibe_root (hp:Count f h): Vibe h (Finsupp.single 0 f) 0:= by
    refine Eventually.of_forall ?_; intro i m; simp only [Finsupp.single_apply]; split <;> rename_i hm; · subst m; rw [vampV]; exact (hp i).stalled
    exact Mell.Trail.zero
lemma vibe_sub (hv:Vibe h X J)(hp:Vibe h F L): Vibe h (X-F) (J-L) := by simpa only [← sub_eq_add_neg, neg_one_smul] using vibe_plus hv (vibe_static hp (-1))
lemma sip_static (c:ℂ)(he: Return F f h): Return (c • F) (c • f) h := by filter_upwards [he] with i hi; intro m l; simp_rw [Finsupp.smul_apply, Pi.smul_apply, ← cert,map_smul]; exact Tendsto.const_smul (hi m l) _
lemma sip_plus (h:Return F f n)(hp:Return X g n): Return (F+X) (f+g) n:= by filter_upwards [h,hp] with i hi hp; intro m l; simp_rw [Finsupp.add_apply, Pi.add_apply,← cert,map_add]; exact Tendsto.add (hi m l) (hp m l)
lemma sip_sub (h:Return F f n)(hp:Return X g n): Return (F-X) (f-g) n := by simpa only [← sub_eq_add_neg,neg_one_smul] using sip_plus h (sip_static (-1) hp)
lemma sip_root (h:Count f n): Return (.single 0 f) f n:= Eventually.of_forall fun i=> by simp only [Finsupp.single_eq_same]; exact (h i).view
namespace Joint
lemma zero : Joint (G:=G) n 0 0 0 0:= by
   refine ⟨ vibe_zero, (fun y s=> by rw [pageZ]; exact Live.zero),fun _=> mer.zero,(cone G).zero_mem,mer.zero,fun _=>Home.zero _,?_⟩; rw [add_zero]; exact (by simpa using (sip_root (G:=G) (f:=0) fun _=>Home.zero n))
lemma plus (hX:Joint h J X f p)(hY:Joint h L Y g q): Joint h (J+L) (X+Y) (f+g) (p+q) :={
    advance:=vibe_plus hX.advance hY.advance
    toll:=Stay_add hX.toll hY.toll
    wet:= Weighted.plus hX.wet hY.wet
    ice:= (cone G).add_mem hX.ice hY.ice
    worth:= hX.worth.add hY.worth
    back:= fun i=> (hX.back i).add (hY.back i)
    sip:= by rw [show f+g+(p+q)=(f+p)+(g+q) by abel]; exact sip_plus hX.sip hY.sip }
lemma scale (hP:Joint n J F f p)(c:ℂ): Joint n (c • J) (c • F) (c • f) (c • p) := ⟨ vibe_static hP.advance c, Stay_scale hP.toll c, fun _=> mer.static (hP.wet _) _, (cone G).smul_mem _ hP.ice, hP.worth.static
lemma sub (hx:Joint h J X f p)(hy:Joint h L Y g q): Joint h (J-L) (X-Y) (f-g) (p-q):= by simp only [sub_eq_add_neg]; simpa using hx.plus (hy.scale (-1))
lemma via (hx:Joint h J X f p)(he:Pact J F): Joint h F X f p:= {hx with advance:= vibe_trans hx.advance (fun _=> EventuallyEq.rfl) he}
lemma VU (hx: Joint h J X f p)(he:Spotty f g): Joint h J X g p:={ hx with sip:=(hx.sip.and he).mono (fun i hi=> show Wind _ _ _ from (show (f+p) i=(g+p) i from congr_arg (·+p i) hi.2) ▸ hi.1) } -- coercion
end Joint
end YM.MS.Dock
------ YM/MS/Dock/Earn.lean

namespace YM.MS.Dock
def shortB (n:ℕ) := (antidiagonal n).filter fun p=> p.1<n ∧ p.2<n
def shortM (n:ℕ) := (antidiagonal n).filter fun p=> p.2<n
[... 9421 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:42:12

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; c(){ sed -n "$2p" $1 | grep -v '^import\|^open\|^set_option' | cut -c1-240; echo "------ $1"; }; c $N/Graphical/Leading.lean 85,150; c $N/Graphical/ManyRoot.lean 20,172; c YM/MS/Pearl/Flats.lean 1,60; c YM/MS/Pearl/Ivy.lean 1,60

description:
Re-read main source theorems
````

### TOOL RESULT  2026-12-29T01:42:12

````
lemma bulk_P (a : ℕ→Mob G)(n h : ℕ) : allPages h a (ambient n) true = bulk G n:= by
  unfold bulk allPages; exact total_congr _ _ _ (fun i hi=> congr_arg _ (eval_ambient G ..))

theorem ambient_bob (n : ℕ) :
   Bob true 4 0 (↑(rankRoom 4 true n)) (program G n (bulk G)) (bulk G n)
      (gloss (pulseX G) n) (bulkCT G n) := by
  by_cases ht : n = 0
  · subst n; unfold program bulkCT bulk allPages allCT shortB; rw [ambient_zero];
    rw [show gloss (pulseX G) 0 = 0 from funext (fun _=> (Up0 G))]
    simp only [Nat.antidiagonal_zero, total, Multiset.map_zero,Multiset.sum_zero]
    rw [Finset.filter_false_of_mem (by simp)] -- false filter
    rw [Finset.sum_empty,smul_zero,Bob,map_zero,zero_add]; exact ⟨Joint.zero, fun i=> Cap0.zero,Cap0.zero⟩
  let S := shortB n; let u := {lit n}+distributeS S ambient ambient
  obtain h : Is true n u := Is.sum (Is.litV (fun _=> by omega))
    (Is.dist (fun i _=> is_ambient i.1) (fun i _=> is_ambient i.2) (Finset.filter_subset ..))
  have hz := all_bases u h (show ∀ i, VertexOK false 4 ((0:ℕ→ Mob G) i) from
     fun _=> ⟨fun _=>Home.zero _,Cap0.zero⟩)
  unfold u at hz; rw [total_add,total_add,all_total_forcing,all_tree_seeds] at hz
  have he : tower true 4 n u=ambient n := (ambient_unfold (by omega : 0<n)).symm
  rw [he] at hz
  simp only [total,Multiset.map_singleton,Multiset.sum_singleton,input,initialVertex,zero_add,
        add_zero] at hz; exact hz

/-- Bulk recursion realized by the graph operands. -/
theorem preparation : leader G (bulk G) (gloss (pulseX G)) (bulkCT G) := fun n=>
  ⟨⟨_,ambient_bob G n⟩, fun hn=> hn.symm ▸ (show bulk G 0 = 0 from by
      unfold bulk allPages; rw [ambient_zero]; simp [total])⟩


/-- Marked pole table with the same signs as `bulkCT`. -/
def sectorCT (h : ℕ) (a : ℕ → Mob G) (n : ℕ) : Coat G := allCT h a (insertions h n) false

lemma mark_bob (hp : ∀ i, VertexOK (G := G) false h (a i)) (n : ℕ) :
    Bob false h 0 (↑(rankRoom h false n)) (platform (bulk G) n (sectorMark G h a)) (sectorMark G h a n)
      (gloss a n) (sectorCT G h a n) := by
  let S := shortM n; let u := {lit n}+distributeS S ambient (insertions h)
  have he : Is false n u := Is.sum (Is.litV (by simp))
    (Is.dist (fun i _=> is_ambient i.1) (fun i _=> is_insertions h i.2) (Finset.filter_subset ..))
  obtain hv:= all_bases u he hp
  unfold u at hv; rw [total_add,total_add,all_total_forcing,all_tree_seeds] at hv
  rw [show tower false h n u = insertions h n from (mark_unfold h n).symm] at hv
  simp only [total,Multiset.map_singleton,Multiset.sum_singleton,input,initialVertex,zero_add,
        add_zero,fee,Bool.false_eq_true,↓reduceIte,one_smul] at hv
  simp_rw [bulk_P G a _ h] at hv
  exact hv

/-- Marked recursion, height-h, with the actual bulk series in `platform`. -/
theorem contracted (a : ℕ → Mob G) (hp : ∀ i, VertexOK false h (a i)) :
    comet h 0 (bulk G) (gloss a) (sectorMark G h a) (sectorCT G h a) := fun n=>
  ⟨⟨_,mark_bob G hp n⟩,fun h=>h.elim⟩

variable {G}

theorem income_bulk {D : Deck G} {A : Booked D} (T : MS_Data G A) :
    bulkCT G = T.poleS ∧ ∀ i, Pact (bulk G i) (T.bulk i) :=
  original_external_bulk_germ T (preparation G)

theorem contracts_seed {D : Deck G} (A : Booked D) (h : ℕ) (v : Plaid D h) (n : ℕ) :
    VertexOK false h (sectorSeed A h v n) := mark_ok _ _ _ (A.law h v) n

/-- Every nominated physical mark, with exact pole (as a function) and
germ equality for every page. Does *not* assert equality at z=0 on
representatives of punctured-regulator germs. -/
theorem income_mark {D : Deck G} {A : Booked D} (T : MS_Data G A) (h : ℕ) (v : Plaid D h) :
    let s := sectorSeed A h v
    sectorCT G h s = T.poles h v ∧ ∀ i, Pact (sectorMark G h s i) (T.marks h v i) :=
------ YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean

These are scale-*forces*. Integrate to the indicated scale, including in the
sum further ordered self-pairs on the joined component with scale lengths after
this one, up to the rank budget (`pinTower`, with padding). See `joined` for
the exact
[... 11726 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:43:48

````
command:
cd /WORK/PC-8100049; cat > out/src/twoloop_cutoff.py <<'E'
# Nested two-loop ghost self-energy graphs with the source lines C_rho (alpha in [0,rho^2]), poles in e by a Cauchy circle.
import sys,math,numpy as np, sympy as sp
from scipy.special import gamma as G, roots_legendre
sys.path.insert(0,sys.argv[1]) if len(sys.argv)>1 else None
import importlib.util
spec=importlib.util.spec_from_file_location('tl','out/src/twoloop_exact.py'); 
src=open('out/src/twoloop_exact.py').read().split("wg,wh=dimtrace()")[0]
src=src.replace("return inner(glu)/(D-1),inner(gho)/(D-1)","return glu,gho")
ns={'__name__':'x'}; exec(src,ns)
K2,L2,X,e=ns['K2'],ns['L2'],ns['X'],ns['e']; D=4-2*e; kl=ns['kl']
glu,gho=ns['dimtrace']()
ghost=(L2-kl**2/K2)/(K2*X)/L2
def moments(massless):
    """integrand*(A K2^2)(B X^2), averaged over the Gaussian: list of (coef(e), powers of r, S^-1, x)"""
    r,x,u,w=sp.symbols('r x u w')  # u=kappa^2, w=kappa.l
    f=sp.expand(sp.expand(massless*K2**2*X**2).subs({K2:u+2*r*w+r**2*x,X:u+2*(1+r)*w+(1+r)**2*x,L2:x}))
    p=sp.Poly(sp.expand(f*x),u,w,r,x); out={}
    for (a,b,c,d),co in p.terms():
        if b%2: continue
        h=b//2; m=a+h
        val=co*sp.rf(sp.Rational(1,2),h)/sp.rf(D/2,h)*sp.rf(D/2,m)
        k=(m,c,d-1+h); out[k]=out.get(k,0)+val
    return [(k,sp.lambdify(e,sp.simplify(v),'numpy')) for k,v in out.items() if sp.simplify(v)!=0]
def low(s,c):   # int_0^1 t^{s-1} e^{-ct} dt continued
    term=1/s; tot=np.zeros_like(c,dtype=complex)+term; k=0; t=np.full_like(tot,term)
    while True:
        k+=1; t=t*c/(s+k); tot+=t
        if k>30 and np.max(np.abs(t))<1e-17*np.max(np.abs(tot)): break
        if k>3000: break
    return np.exp(-c)*tot
def de(n,h):  # double exponential nodes on (0,1)
    j=np.arange(-n,n+1)*h; q=np.pi/2*np.sinh(j); v=1/(1+np.exp(-2*q)); return v,h*np.pi/2*np.cosh(j)/np.cosh(q)**2/2
H=lambda u:(1+u)*np.exp(-u)
def oneminusH(u): return np.where(u<1e-2,u**2/2-u**3/3+u**4/8-u**5/30,1-H(u))
def inner(mom,ev,x,v,mode):
    """mode 'cum': integral over t in [0,1]; 'face': value at t=1. both orderings of A,B. returns array [x,v]"""
    tot=0; Dv=4-2*ev
    for a,b in ((1.,v),(v,1.)):
        S=a+b; r=-(b/S); c=x*(a*b/S)
        cache={}
        for (m,cc,d),f in mom:
            # t-power: A*B=t^2, S^{-D/2-m} , measure t dt -> t^{3-D/2-m} dt
            s=4-Dv/2-m
            if mode=='cum':
                if m not in cache: cache[m]=low(s,c)
                T=cache[m]
            else: T=np.exp(-c)
            tot=tot+f(ev)*a*b*r**cc*S**(-Dv/2-m)*x**d*T
    return tot
def tot(mom,ev,trace=None):
    Dv=4-2*ev; pre=-(1-1/Dv)/G(Dv/2)
    gx,gw=roots_legendre(60); v=(gx+1)/2; vw=gw/2
    # outer face
    xs=[];ws=[]
    for lo,hi in ((0,2),(2,6),(6,14),(14,30),(30,60)):
        xs.append(lo+(hi-lo)*(gx+1)/2); ws.append(gw*(hi-lo)/2)
    x=np.concatenate(xs)[:,None]; w=np.concatenate(ws)
    I=(inner(mom,ev,x,v[None,:],'cum')*vw).sum(1); x=x[:,0]
    Fo=(w*x**(Dv/2-3)*3*oneminusH(x)**2*2*x**2*np.exp(-x)*I).sum()
    # inner face: x=u/(1-u)
    q,qw=de(70,0.05); vv,vw2=de(70,0.05); 
    j=np.arange(-160,161)*0.05; x=np.exp(np.pi/2*np.sinh(j)*0.6+j*0); xw=0.05*np.pi/2*0.6*np.cosh(j)*x
    ok=(x>1e-14)&(x<1e14); x=x[ok]; xw=xw[ok]
    I=(inner(mom,ev,x[:,None],vv[None,:],'face')*vw2).sum(1)*2
    Fi=(xw*x**(Dv/2-3)*oneminusH(x)**3*I).sum()
    return pre*(Fo+Fi)/(4*ev)
def one(ev):  # one-loop outer integral with a local insertion, three cut lines
    Dv=4-2*ev; gx,gw=roots_legendre(200); x=30*(gx+1); w=30*gw
    return -(1-1/Dv)/G(Dv/2)*(w*x**(Dv/2-3)*3*oneminusH(x)**2*2*x**2*np.exp(-x)).sum()/(2*ev)
def laurent(f,R=0.2,N=16):
    z=R*np.exp(2j*np.pi*np.arange(N)/N); y=np.array([f(q) for q in z]); return {k:(y*z**(-k)).mean() for k in (-3,-2,-1,0)}
gE=np.euler_gamma
if __name__=='__main__':
    for name,ml,K,ex in (('D1',ghost,.75,(9/32,-9/64)),('D3',(glu+gho)/(D-1)/L2,13/6,(13/16,-1/3)),('D3 gluon loop',glu/(D-1)/L2,25/12,None)):
        mom=moments(ml)
        def f(ev): return np.exp(2*gE*ev)*tot(mom,ev)-K/ev*np.exp(gE*ev)*one(ev)
        r=laurent(f); print(name,{k:complex(round(v.real,10),round(v.imag,10)) for k,v in r.items()},'expected',ex,flush=True)
E
time timeout 280 python3 out/src/twoloop_cutoff.py

description:
Two-loop poles with the source's cut-off lines

timeout:
290000
````

### TOOL RESULT  2026-12-29T01:43:50

````
Exit code 1
/WORK/PC-8100049/out/src/twoloop_cutoff.py:62: RuntimeWarning: overflow encountered in exp
  j=np.arange(-160,161)*0.05; x=np.exp(np.pi/2*np.sinh(j)*0.6+j*0); xw=0.05*np.pi/2*0.6*np.cosh(j)*x
D1 {-3: 0j, -2: (0.28125+0j), -1: (-0.140625-0j), 0: (0.0282989192+0j)} expected (0.28125, -0.140625)
Traceback (most recent call last):
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 231, in _parallel_dict_from_expr_if_gens
    monom[indices[base]] = exp
          ~~~~~~~^^^^^^
KeyError: 1/(-16*e*x + 24*x)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/WORK/PC-8100049/out/src/twoloop_cutoff.py", line 75, in <module>
    mom=moments(ml)
        ^^^^^^^^^^^
  File "/WORK/PC-8100049/out/src/twoloop_cutoff.py", line 17, in moments
    p=sp.Poly(sp.expand(f*x),u,w,r,x); out={}
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polytools.py", line 190, in __new__
    return cls._from_expr(rep, opt)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polytools.py", line 319, in _from_expr
    rep, opt = _dict_from_expr(rep, opt)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 388, in _dict_from_expr
    rep, gens = _dict_from_expr_if_gens(expr, opt)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 327, in _dict_from_expr_if_gens
    (poly,), gens = _parallel_dict_from_expr_if_gens((expr,), opt)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 236, in _parallel_dict_from_expr_if_gens
    raise PolynomialError("%s contains an element of "
sympy.polys.polyerrors.PolynomialError: 1/(-16*e*x + 24*x) contains an element of the set of generators.

real	0m2.130s
user	0m2.029s
sys	0m0.100s
````

## ASSISTANT  2026-12-29T01:43:52

D1 reproduces 9/32 and −9/64 exactly with the source's lines. D3 only failed on symbolic handling, so I'm fixing that.

### TOOL CALL Bash  2026-12-29T01:43:55

````
command:
cd /WORK/PC-8100049; python3 - <<'E'
p='out/src/twoloop_cutoff.py'; s=open(p).read()
s=s.replace("def moments(massless):","def moments(massless,fac=1):").replace("sp.lambdify(e,sp.simplify(v),'numpy')","sp.lambdify(e,sp.simplify(v*fac),'numpy')")
s=s.replace("(glu+gho)/(D-1)/L2","(glu+gho)/L2").replace("glu/(D-1)/L2","glu/L2").replace("mom=moments(ml)","mom=moments(ml,1 if name=='D1' else 1/(D-1))")
s=s.replace("x=np.exp(np.pi/2*np.sinh(j)*0.6+j*0)","x=np.exp(np.clip(np.pi/2*np.sinh(j)*0.6,-50,50))")
open(p,'w').write(s)
E
time timeout 280 python3 out/src/twoloop_cutoff.py

description:
Rerun two-loop cut-off test

timeout:
290000
````

### TOOL RESULT  2026-12-29T01:43:57

````
Exit code 1
D1 {-3: 0j, -2: (0.28125+0j), -1: (-0.140625-0j), 0: (0.0282989192+0j)} expected (0.28125, -0.140625)
Traceback (most recent call last):
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 231, in _parallel_dict_from_expr_if_gens
    monom[indices[base]] = exp
          ~~~~~~~^^^^^^
KeyError: 1/x

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/WORK/PC-8100049/out/src/twoloop_cutoff.py", line 75, in <module>
    mom=moments(ml,1 if name=='D1' else 1/(D-1))
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/WORK/PC-8100049/out/src/twoloop_cutoff.py", line 17, in moments
    p=sp.Poly(sp.expand(f*x),u,w,r,x); out={}
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polytools.py", line 190, in __new__
    return cls._from_expr(rep, opt)
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polytools.py", line 319, in _from_expr
    rep, opt = _dict_from_expr(rep, opt)
               ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 388, in _dict_from_expr
    rep, gens = _dict_from_expr_if_gens(expr, opt)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 327, in _dict_from_expr_if_gens
    (poly,), gens = _parallel_dict_from_expr_if_gens((expr,), opt)
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/PYTHON/lib/python3.12/site-packages/sympy/polys/polyutils.py", line 236, in _parallel_dict_from_expr_if_gens
    raise PolynomialError("%s contains an element of "
sympy.polys.polyerrors.PolynomialError: 1/x contains an element of the set of generators.

real	0m1.918s
user	0m1.845s
sys	0m0.072s
````

### TOOL CALL Bash  2026-12-29T01:44:00

````
command:
cd /WORK/PC-8100049; sed -i 's/sp.expand(f\*x),u,w,r,x)/sp.expand(f*x**2),u,w,r,x)/; s/k=(m,c,d-1+h)/k=(m,c,d-2+h)/' out/src/twoloop_cutoff.py; time timeout 280 python3 out/src/twoloop_cutoff.py 2>&1 | tail -8

description:
Rerun two-loop cut-off test

timeout:
290000
````

### TOOL RESULT  2026-12-29T01:44:05

````
D1 {-3: 0j, -2: (0.28125+0j), -1: (-0.140625-0j), 0: (0.0282989192+0j)} expected (0.28125, -0.140625)
D3 {-3: (-0+0j), -2: (0.8125+0j), -1: (-0.3333333333-0j), 0: (0.8678270015+0j)} expected (0.8125, -0.3333333333333333)
D3 gluon loop {-3: 0j, -2: (0.78125+0j), -1: (-0.2760416666-0j), 0: (1.026924475+0j)} expected None

real	0m4.381s
user	0m4.265s
sys	0m0.116s
````

### TOOL CALL Bash  2026-12-29T01:47:14

````
command:
cd /WORK/PC-8100049; echo "- $(date -u '+%F %H:%M') UTC. Two-loop test with the source lines C_rho in place of massless lines and the same one-loop pole counterterms: nested graphs D1 and D3 give 9/32, -9/64 and 13/16, -1/3, equal to the massless values to 10 digits." >> out/log.md
cat >> notes.md <<'E'
## 02:00 FINAL PROOF ARRANGEMENT (replaces P3-P5 details)
- cut-off graphs alpha in [0,rho^2], continued from Re z<<0 : pages hom. of degree. Uniqueness: page l>=1 difference homogeneous nonint degree & smooth =>0 ; page 0 by sip.
- IR bound by FLOW at |z|=delta: r>=2 soft legs, soft sum 0: |d^a X_rho(p;k)|<=C rho^{|a|+M_r-2+c}(1+rho|k|)^K. (hard-hard bridge exp small; soft bridge with all soft legs has K_S=0 -> shell 0). r=0: derivative O(rho^{-2+c}).
- pins: r>=1: rho^{|a|+M_r-1+c}. r=0 rate rho^{-1+c}.
- massless id: Mellin in sectors: I_T = const + sum c T^{a}, a=n-z(L-L_j)-k never 0 for small z!=0; limit exists => limit = const = Speer/Feynman-parameter value. (individual graph terms may have positive powers, cancel in the sum: that is why flow is used)
- V/U=t_{j*}..t_E W, W>0 by energy argument; pins: Q=w/(t_{j0}..t_E), min over potentials. 
- max principle; uniqueness of pure-pole local counterterms; EVANESCENT THEOREM: two lifts with same D=4 seed differ by sum g^n c_j [O_j], c const (mu-indep): lowest-order difference at z=0 has zero scale derivative => homogeneous degree h => local polynomial.
- closest earlier statement: informal manuscript Sec 82, 85.2 (claims commuting limits, 'no finite IR adjustment'), Theorem 87.1. Group's assessment says all-order comparison not finished.
- tests done: twoloop_exact.py, twoloop_cutoff.py (both OK).
E
cd dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; grep -rn "drive0\b" YM/MS --include=*.lean | grep "def\|abbrev" | cut -c1-260; grep -rn "abbrev drive\|def drive\|def CycleN\|abbrev CycleN\|def A0\|abbrev A0\|abbrev L0\|def L0\|def Tail\|abbrev Tail\|def halfD\|def bridgeG\|def bridging\|def radialClose\|def closeForce" YM $N --include=*.lean | cut -c1-300; sed -n 1,40p YM/MS/City/Lines.lean | cut -c1-220; sed -n 1,45p YM/MS/Swirl/LandLine.lean | cut -c1-220

description:
Log progress and read line definitions for the ghost sign
````

### TOOL RESULT  2026-12-29T01:47:14

````
YM/MS/Dock/Dance.lean:23:abbrev drive0 (G:Gauge):= TreeN (A0 G 0)
YM/MS/City/Lines.lean:13:def L0 (r:ℝ): YMflow D
YM/MS/Vista/Folk.lean:22:abbrev Tail (V:Visa I)(L:I→Side)(p:(After V L).time):= exp (-eps_gain * ( tstart p-until0 L p.1 ))
YM/MS/Swirl/LandLine.lean:17:def Tail : YMflow A
YM/MS/Wilson/Energy.lean:72:def drive (n:Side): Rail (Site n):= Lattice.step
YM/MS/ScaleForest/Glue.lean:56:def bridgeG (K : Rip G) (F H : Mob G) : Mob G :=
YM/MS/Orbit/Wheel.lean:26:def drive (u v:ℂ)(F: Raw A ℂ): Raw A ℂ | []=>F []| x::w=> drive u v (blend S u v x F) w
YM/MS/Dock/Dance.lean:23:abbrev drive0 (G:Gauge):= TreeN (A0 G 0)
YM/MS/Garment/Wick.lean:17:def A0 (s:ℝ): Rip G:= fun _=> Landau.choir (line (exp s)) id
YM/MS/Garment/Wick.lean:19:def L0' (s:ℝ): Rip G:= fun _=> Landau.choir (laplace (dotLow (exp s))) id
YM/MS/Graphical/Lines.lean:18:def halfD (s : ℝ) : Rip G := fun _ i j p =>
YM/MS/Graphical/Lines.lean:29:def bridging (s : ℝ) (F H : Mob G) : Mob G := fun _ w =>
YM/MS/Graphical/Lines.lean:37:def radialClose (U : Rip G) (z : ℂ) (y : ℝ) (F : Mob G) : Mob G :=
YM/MS/Graphical/Lines.lean:44:def closeForce (V : Flats G) : Flats G := V.sum fun i f =>
YM/MS/Train/Profile.lean:15:def CycleN (U:Rip G) : MH (Flats G):= blast 1 (swamp U)
import YM.MS.Landau

set_option autoImplicit false
noncomputable section
namespace YM.MS.City
open Function Filter Set Finset Plane Koszul Flux MeasureTheory
open Landau Momentum Real
open Complex (I)
open scoped Topology ContDiff
variable {D:Type} [Fintype D] [DecidableEq D]
abbrev YMflow (D:Type) := Flux (Atom D) (Momentum D) ℂ
def brush (r:ℝ)(p:Momentum D) := r^3*exp (-(r^2*p.sq))
def L0 (r:ℝ): YMflow D
 | (some i,false),(some j,false),p=> ((brush r p*precision i j p :ℝ):ℂ)
 | (some i,true),(none,false),p=> I*(brush r p*(p.sq*p i):ℝ)
 | (none,false),(some i,true),p=> I*(brush r p*(p.sq*p i):ℝ)
 | _,_,_=> 0
end YM.MS.City
import YM.MS.Swirl.UnSeat
import YM.MS.SpaceOut.Saga
/-!
# Finite dimensional terminal supplies. Line in core Landau chart, for Vista terminal.
-/
set_option autoImplicit false
noncomputable section
namespace YM.MS.Swirl.Near
open Function Set Filter Finset Metric MeasureTheory Real
open Koszul Plane Landau Tone Lattice City Latch Detect Tone Momentum Heat Orbit Cog Orbit.LogReal Book Convolve Program
open Complex (I)
open scoped Topology ContDiff Interval
variable {G:Gauge}{A E:Type}[Fintype A][DecidableEq A]{p:Momentum A}(x y:Atom A)
-- no low cost. including projected inversion ghosts
/-- Terminal covariance, both orientations; λ^{-1} harmless at λ=0 by modulus convention.
Harmonics set to zero. -/
def Tail : YMflow A
 | (some i,false),(some j,false),p=> ((precision i j p/p.sq^2 :ℝ):ℂ)
 | (some i,true),(none,false),p=> I*((p i/p.sq:ℝ):ℂ)
 | (none,false),(some i,true),p=> I*((p i/p.sq:ℝ):ℂ)
 | _,_,_=>0
omit [DecidableEq A] in
lemma lown (p:Momentum A)(t:ℝ): low t p = (1+t^2*p.sq)*exp (-(t^2*p.sq)):= by simp only [low,coat,pow_zero, one_mul,scaling]
omit [DecidableEq A] in
lemma ohLow (p:Momentum A): low 0 p=1:= by rw [lown]; norm_num
omit [DecidableEq A] in
lemma lowers (hp:0<p.sq): Tendsto (fun t=> low t p) atTop (𝓝 0):= by
    let z(t:ℝ):= t^2*p.sq; have he : Tendsto z atTop atTop:= ?_; swap; · exact Filter.Tendsto.atTop_mul_const hp (tendsto_pow_atTop ( show 2≠0 from (by omega) )) -- signatures
    obtain hv:= tendsto_exp_neg_atTop_nhds_zero.comp he; obtain ht:= (tendsto_pow_mul_exp_neg_atTop_nhds_zero 1).comp he; simp_rw [pow_one] at ht; simp_rw [ lown, add_mul, one_mul ]; exact Eq.mp (by rw [add_zero]; rfl : 
abbrev Fuel (t:ℝ): YMflow A:= fun i j p=> (1-(low t p:ℂ))*Tail i j p/2
lemma zeroShift (hp:p.sq=0): Tail x y p=0:= by rcases x with ⟨_|x,_|_⟩ <;> rcases y with ⟨_|y,_|_⟩ <;> simp [ Tail,hp ]
omit [DecidableEq A] in
lemma NoWave (p:Momentum A)(h:p.sq=0): p=0:= by apply norm_eq_zero.mp; nlinarith [sup_square p,norm_nonneg p]
lemma bruC (hp:p.sq=0)(t:ℝ): L0 t x y p=0:= by rw [NoWave p hp]; rcases x with ⟨_|x,_|_⟩ <;> rcases y with ⟨_|y,_|_⟩ <;> simp [L0,precision,delta,Momentum.
[... 1274 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:47:16

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; sed -n 1,60p YM/MS/ScaleForest/Glue.lean | cut -c1-240; echo; sed -n 1,60p YM/MS/Graphical/Lines.lean | cut -c1-240; ls $N/City $N/Swirl 2>/dev/null | head -40; grep -n "theorem\|lemma" $N/City/Lines.lean $N/Swirl/LandLine.lean $N/ScaleForest/HeatScale.lean 2>/dev/null| cut -c1-300 | head -40

description:
Re-read closure, bridge and line definitions
````

### TOOL RESULT  2026-12-29T01:47:16

````
import YM.MS.ScaleForest.UV
import YM.MS.Dock.Dance

/-!
# Single line sewing in an ordered-scale graph

Graph readings use full external lists (color, ghost data, dynamical momenta).
Sector `m` is real momentum with `(4 + 2*m)` axes. Use it to TEST the
external data; the dimension of integration and tracing is `4 + 2*z`.
Weights in the Flats leg-array are indexed by number of **explicit** loops
(loops still to be counted as integrations in the graphs being evaluated,
not inside inserted counterterms). For this convention we use the following
elementary Feynman rules, including for an edge in a quotient graph:

* Bare action, single mark, and Wick half-line input are specified in `Mob`
  tensor conventions. The half-line is a Polchinski shell with the half from
  the second-order Wick operator. Use **both** orientations in a cross
  (in `bridgeG` they combine to give twice one kernel); impose conservation on the *first*
  component, which is
  unmarked. This fixes the continuation off the conservation locus as well.
  An ordered bulk/bulk forcing has a further factor `1/2`, but a join to a
  component with marks (ordinary, commuting sources) uses the **whole**
  cross. Use `scatter` (Koszul shuffle); external lists are in symbol
  convention (derivatives starting with the *first* element).
* A self join uses **ordered** half edges (left derivatives; the half-line
  already includes its factor). For our germs use the split-radial definition of
  dimensional integration. `innerTrace` uses exactly the open tensor trace
  including the extra direction trace `yeast`, and `closeG` does actual
  integration (NOT linear extension on arbitrary data). This fixes the
  evanescent prescription at noninteger dimension. No claim about doing
  dimensional regularization some other way. Use it also if the physical
  component of a field is all that is requested. We verify recovery of the
  ordinary-dimensional integral for integer dimension parameter, whenever the
  input is admissible and test axes fit. Also see `PolarView`: recovers the
  familiar radial weight `r^(codimension - 1)` in continuous dimension,
  including the complex parameter in a half-plane.

Scales: symbols stored at log length `s=0` and `y=0`. `y` is log mass in
`Train.tenorK` convention. At other values test with `Parade`. Prove that
the integrand scales back to the physical-momenta integral, including all
per-loop measure factors.
-/

set_option autoImplicit false
noncomputable section
namespace YM.MS.ScaleForest
open Set Filter MeasureTheory Real
open Plane Koszul Heat Flux Landau Arts Arc Spin Pilot Wire Rock Path Oceans Plum Alps Garment Color
open Book Convolve Signal Shine Hem Mell Pearl Train Dock Garment.Wick
open scoped Topology ContDiff

variable {G : Gauge} {K : Rip G} {F : Mob G} {b : Bool} {z : ℂ} {m n : ℕ}

/-- Ordered two-child contraction. `K` includes momentum/color kernel and is
already **halved**; include both terms of the Wick cross. -/
def bridgeG (K : Rip G) (F H : Mob G) : Mob G :=
  fun m w => scatter (field parity) w (fun l r =>
    let q := -net l
    ∑ i : Cfield G m, ∑ j : Cfield G m,
      (2 * K m i j q) * (cross (parity j) (degree (field parity) l) * F m ((i,q)::l)) * H m ((j,-q)::r))

import YM.MS.Arc.Pumps
import YM.MS.Arc.R1
import YM.MS.City.Lines
import YM.MS.Pearl.Flats
import YM.MS.Rock.Stone
import YM.MS.Train.MeasureD

set_option autoImplicit false
noncomputable section
namespace YM.MS.Graphical
open Filter Function Finset MeasureTheory
open Plane Koszul Flux Landau Arts Arc Wire Rock Path Alps
open Shine Hem Mell Pearl Train
open scoped Topology ContDiff Interval
variable {G: Gauge} {m: ℕ} {z: ℂ} {F H: Mob G} {V: Flats G}
variable (s: ℝ) (i j: Cfield G m) (p: SectorP m)
/-- Half the shell propagator = per d(log length). -/
def halfD (s : ℝ) : Rip G := fun _ i j p =>
  (Real.exp s : ℝ) • Landau.choir (City.L0 (Real.exp s)) id i j p
/-- An individual bridge allocation, before shuffle and before possible 1/2 for
**component order**. T
[... 4630 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:48:34

````
command:
cd /WORK/PC-8100049; cat > out/src/source_rules.py <<'E'
# Transcription of the source list rules (scatter, cross, bridgeTerm, jaw, cape, top3, top4, Tail) for SU(2).
import itertools, random
from fractions import Fraction as Fr
# exact complex rationals
class C:
    __slots__=('a','b')
    def __init__(s,a,b=0): s.a=Fr(a); s.b=Fr(b)
    def __add__(s,o): o=o if isinstance(o,C) else C(o); return C(s.a+o.a,s.b+o.b)
    __radd__=__add__
    def __neg__(s): return C(-s.a,-s.b)
    def __sub__(s,o): return s+(-o if isinstance(o,C) else C(-o))
    def __mul__(s,o):
        o=o if isinstance(o,C) else C(o); return C(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    __rmul__=__mul__
    def __eq__(s,o): o=o if isinstance(o,C) else C(o); return s.a==o.a and s.b==o.b
    def zero(s): return s.a==0 and s.b==0
    def __repr__(s): return f'({s.a}+{s.b}i)'
I=C(0,1); Z=C(0)
def eps(a,b,c): return (a-b)*(b-c)*(c-a)//2
# leg = (kind, axis, colour, momentum) kind: 'A' gauge, 'c' ghost, 'K' source of A
par=lambda l:0 if l[0]=='A' else 1
def net(w,d): return tuple(sum(l[3][a] for l in w) for a in range(d))
def scatter(w,f):   # scatter p (i::w) f = scatter w (l r -> f(i::l) r + cross(p i)(degree l) f l (i::r))
    tot=Z; n=len(w)
    def rec(k,l,r,s):
        nonlocal tot
        if k<0:
            v=f(l,r)
            tot=tot+(v if s==1 else -v); return
        i=w[k]
        rec(k-1,(i,)+l,r,s)
        sg=-1 if par(i) and sum(map(par,l))%2 else 1
        rec(k-1,l,(i,)+r,s*sg)
    # the recursion peels the head first and prepends it last, so walk from the tail
    rec(n-1,(),(),1); return tot
def prod(F,H): return lambda w: scatter(w,lambda l,r: (lambda x: Z if x.zero() else x*H(r))(F(l)))
def leaf(kind,axis,col): return lambda w: C(1) if len(w)==1 and w[0][:3]==(kind,axis,col) else Z
class Rules:
    def __init__(s,d,ghost_sign=1): s.d=d; s.gs=ghost_sign
    def axisP(s,a,F): return lambda w: F(w)*I*net(w,s.d)[a]
    def add(s,*Fs): return lambda w: sum((F(w) for F in Fs),Z)
    def scal(s,c,F): return lambda w: F(w)*c
    def jaw(s,F,U,i): return s.add(*[s.scal(eps(j,k,i),prod(F(j),U(k))) for j in range(3) for k in range(3) if eps(j,k,i)])
    def A(s,a): return lambda c: leaf('A',a,c)
    def quill(s,a,b): return lambda i: s.jaw(s.A(a),s.A(b),i)
    def F0(s,a,b): return lambda i: s.add(s.axisP(a,leaf('A',b,i)),s.scal(-1,s.axisP(b,leaf('A',a,i))))
    def B1(s,w):
        if len(w)!=3: return Z
        n=sum(map(par,w)); d=s.d
        if n==0:
            t=Z
            for a in range(d):
                for b in range(d):
                    if a==b: continue
                    for i in range(3): t=t+prod(s.F0(a,b)(i),s.quill(a,b)(i))(w)+prod(s.quill(a,b)(i),s.F0(a,b)(i))(w)
            return t*Fr(-1,4)
        if sorted(l[0] for l in w)==['A','K','c']:
            t=Z
            for a in range(d):
                for i in range(3): t=t+prod(leaf('K',a,i),s.jaw(s.A(a),lambda c:leaf('c',None,c),i))(w)
            return t*s.gs
        return Z
    def B2(s,w):
        if len(w)!=4 or any(map(par,w)): return Z
        t=Z
        for a in range(s.d):
            for b in range(s.d):
                if a==b: continue
                for i in range(3): t=t+prod(s.quill(a,b)(i),s.quill(a,b)(i))(w)
        return t*Fr(-1,4)
    def line(s,x,y,p):  # Tail, colour diagonal. x,y=(kind,axis,colour)
        if x[2]!=y[2]: return Z
        sq=sum(q*q for q in p)
        if x[0]=='A' and y[0]=='A': return C(((sq if x[1]==y[1] else 0)-p[x[1]]*p[y[1]])/sq**2)
        if (x[0],y[0])==('K','c'): return I*(p[x[1]]/sq)
        if (x[0],y[0])==('c','K'): return I*(p[y[1]]/sq)
        return Z
    def fields(s,kinds):
        r=[]
        if 'A' in kinds: r+=[('A',a,c) for a in range(s.d) for c in range(3)]
        if 'g' in kinds: r+=[('K',a,c) for a in range(s.d) for c in range(3)]+[('c',None,c) for c in range(3)]
        return r
    def pairs(s,kinds):
        f=s.fields(kinds)
        return [(x,y) for x in f for y in f if x[2]==y[2] and ((x[0]=='A' and y[0]=='A') or {x[0],y[0]}=={'K','c'})]
    def bridge(s,F,H,kinds='Ag'):
        P=s.pairs(kinds)
        def g(w):
            def term(l,r):
                q=tuple(-v for v in net(l,s.d)); t=Z
                if not any(q): return Z
                dl=sum(map(par,l))%2
                for x,y in P:
                    k=s.line(x,y,q)
                    if k.zero(): continue
                    f=F((x+(q,),)+l)
                    if f.zero(): continue
                    f=f*k*H((y+(tuple(-v for v in q),),)+r)
                    t=t+(-f if dl and par(y) else f)
                return t
            return scatter(w,term)
        return g
    def close(s,F,k,w,kinds='Ag'):  # integrand of the ordered self join
        t=Z
        for x,y in s.pairs(kinds):
            l=s.line(x,y,k)
            if not l.zero(): t=t+l*F((x+(k,),y+(tuple(-v for v in k),))+w)
        return t
def rnd(d): return tuple(Fr(random.randint(-9,9)) for _ in range(d))
def neg(p): return tuple(-x for x in p)
def add(*p): return tuple(map(sum,zip(*p)))
def ghost_loop_source(R,ext,k):
    """sum over trees of n ghost vertices, one ghost line closed: only graphs whose all lines are ghosts"""
    n=len(ext); T=R.B1
    # trees with m vertices and only ghost lines: (m-1) T_m = bridge(B1,T_{m-1}) summed over chain ends. use T_m = 1/(m-1) * 1/2 * sum bridge(T_a,T_b)
    Ts={1:R.B1}
    for m in range(2,n+1):
        parts=[R.bridge(Ts[a],Ts[m-a],'g') for a in range(1,m)]
        Ts[m]=R.scal(Fr(1,2*(m-1)),R.add(*parts))
    return lambda kk: R.close(Ts[n],kk,tuple(ext),'g')*Fr(1,2)
def ghost_loop_feynman(ext,k,d):
    """-(1/n)*... = - sum over cyclic orders of tr prod [ (i g)^n q_out.. ] ghost propagator 1/q^2, vertex: ghost in (q), ghost out (q+p), factor i (q+p)_mu, colour (F^a)_{out,in}
       log density S_gh = -cbar(-d.D)c, D c = dc + A x c ; each propagator 1/q^2 with loop momentum k flowing into the first leg"""
    return None
E
sed -n 1,200p out/src/source_rules.py >/dev/null; cat > /tmp/t_sr.py <<'E'
import sys; sys.path.insert(0,'out/src'); from source_rules import *
random.seed(3); d=3
R=Rules(d)
# 1. propagator sign: N bridge N = -N for the quadratic log density
p=rnd(d)
def N(w):
    if len(w)!=2: return Z
    x,y=w; 
    if x[2]!=y[2]: return Z
    if x[0]==y[0]=='A':
        q=x[3]; sq=sum(v*v for v in q); return C(-((sq if x[1]==y[1] else 0)-q[x[1]]*q[y[1]]))
    t=Z
    for a in range(d): 
        for c in range(3): t=t+prod(leaf('K',a,c),R.axisP(a,leaf('c',None,c)))(w)
    return t
bad=0
for x,y in R.pairs('Ag'):
    w=(x+(p,),y+(neg(p),)); v=R.bridge(N,N,'Ag')(w)
    if not v==(-N(w)): bad+=1
    # both bridge orientations are 'whole cross': for ghosts the two list orders
print('N.C.N=-N failures',bad,'of',len(R.pairs('Ag')))
x,y=('c',None,0),('K',1,0); w=(x+(p,),y+(neg(p),)); print(R.bridge(N,N)(w),N(w))
x,y=('A',0,0),('A',1,0); w=(x+(p,),y+(neg(p),)); print(R.bridge(N,N)(w),N(w))
E
date -u; time timeout 100 python3 /tmp/t_sr.py

description:
Transcribe source rules and test the propagator sign

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:48:34

````
Tue Dec 29 01:48:34 UTC 2026
N.C.N=-N failures 45 of 45
(0+18i) (0+-9i)
(36+0i) (-18+0i)

real	0m0.240s
user	0m0.232s
sys	0m0.008s
````

### TOOL CALL Bash  2026-12-29T01:48:56

````
command:
cd /WORK/PC-8100049; cat > /tmp/t_sr2.py <<'E'
import sys; sys.path.insert(0,'out/src'); from source_rules import *
import time
random.seed(5)
def ghost_feyn(ext,k,d):
    """log det(-d.D): sum over cyclic orders and over the line carrying k (both directions, halved)"""
    n=len(ext); tot=Z
    F=lambda a,i,m: eps(a,m,i)
    for per in itertools.permutations(range(1,n)):
        order=(0,)+per
        for st in range(n):
            o=order[st:]+order[:st]
            for sg in (1,-1):
                q=tuple(sg*x for x in k); amp=C((-1)**(n+1))*Fr(1,2)
                M=[[1 if i==j else 0 for j in range(3)] for i in range(3)]
                for v in o:
                    _,mu,a,p=ext[v]; sq=sum(x*x for x in q); q2=add(q,p)
                    amp=amp*C(0,-q2[mu])*Fr(1,1)*(Fr(1)/sq)
                    M=[[sum(F(a,i,m)*M[m][j] for m in range(3)) for j in range(3)] for i in range(3)]; q=q2
                tot=tot+amp*sum(M[i][i] for i in range(3))
    return tot
def legs(n,d,cols):
    ps=[rnd(d) for _ in range(n-1)]; ps.append(neg(add(*ps))); return [('A',random.randrange(d),c,p) for c,p in zip(cols,ps)]
for d in (2,):
  for n,cols in ((2,(0,0)),(3,(0,1,2)),(4,(0,0,1,1))):
    ok=0; badsign=0; tr=0; t0=time.time()
    while tr<2:
        ext=legs(n,d,cols); k=rnd(d)
        b=ghost_feyn(ext,k,d)
        if b.zero(): continue
        tr+=1; a=ghost_loop_source(Rules(d),ext,k)(k); ok+= a==b
        a2=ghost_loop_source(Rules(d,-1),ext,k)(k); badsign+= a2==b
    print(d,n,'source==Feynman',ok,'/2   with flipped ghost vertex sign',badsign,'/2',round(time.time()-t0,1),flush=True)
# gluon vertices: compare with multilinear part of -1/4 (dA-dA+AxA)^2 by direct polarization
def direct(ext,d):
    """sum over assignments: coefficient of the product of plane waves in -1/4 F.F"""
    n=len(ext); tot=Z
    def Flin(l,a,b,i): return (C(0,l[3][a])*(1 if (l[1]==b and l[2]==i) else 0))+(C(0,-l[3][b])*(1 if (l[1]==a and l[2]==i) else 0))
    def Fq(l,m,a,b,i): return C((eps(l[2],m[2],i) if (l[1]==a and m[1]==b) else 0)+(eps(m[2],l[2],i) if (m[1]==a and l[1]==b) else 0))
    for a in range(d):
        for b in range(d):
            for i in range(3):
                if n==3:
                    for u in range(3):
                        v,w=[x for x in range(3) if x!=u]; tot=tot+Flin(ext[u],a,b,i)*Fq(ext[v],ext[w],a,b,i)*2
                else:
                    for v,w,x,y in ((0,1,2,3),(0,2,1,3),(0,3,1,2)): tot=tot+Fq(ext[v],ext[w],a,b,i)*Fq(ext[x],ext[y],a,b,i)*2
    return tot*Fr(-1,4)
R=Rules(3); g=0;nz=0
for t in range(60):
    n=3+t%2; e=legs(n,3,[random.randrange(3) for _ in range(n)]) if n==4 else legs(3,3,(0,1,2)); 
    s=(R.B1 if n==3 else R.B2)(tuple(e)); g+= s==direct(e,3); nz+= not s.zero()
print('gluon vertices equal',g,'of 60, nonzero',nz)
E
time timeout 110 python3 /tmp/t_sr2.py

description:
Compare ghost loops and gluon vertices with standard rules

timeout:
120000
````

### TOOL CALL Bash  2026-12-29T01:48:58

````
command:
cd /WORK/PC-8100049; date -u; for w in "conventional" "Speer" "Breitenlohner"; do grep -n -i "$w" notes_literature.md notes_plan.md notes_statement.md | cut -c1-240 | head -8; done; grep -o "arXiv:[0-9.a-z/-]*\|hep-[a-z]*/[0-9]*\|[0-9]\{4\}\.[0-9]\{5\}" notes_literature.md | sort | uniq -c | sort -rn | head -40

description:
List literature found in the prior-work search
````

### TOOL RESULT  2026-12-29T01:50:46

````
Exit code 124
2 2 source==Feynman 2 /2   with flipped ghost vertex sign 2 /2 0.4
2 3 source==Feynman 2 /2   with flipped ghost vertex sign 0 /2 87.3

real	1m50.004s
user	1m49.933s
sys	0m0.019s
````

### TOOL RESULT  2026-12-29T01:50:46

````
Tue Dec 29 01:50:46 UTC 2026
notes_plan.md:19:**Theorem A (continuation, every loop closure, every loop order).** Fix all edge scales. Let the integrand of one closure be a finite sum of (polynomial in z) x (tensor polynomial in the loop momentum q and the external data) x e
notes_plan.md:21:**Theorem B (one loop, every arity).** For every G, every N >= 2, all colours and polarizations, and all Euclidean momenta for which no proper partial sum vanishes, the renormalized one-loop unmarked amputated connected kernel of
notes_plan.md:30:**Stretch, Theorem D (all orders at fixed rho).** At fixed rho and every coupling order, the unmarked source kernels are exactly the perturbation theory in dimension D with the infrared-cut lines above and with the unique pure-po
notes_plan.md:38:- YM-D8 asks for the identification of the submitted graph reference with conventional dimensional renormalization, recorded by loop order. All entries on the graph side so far are single diagrams: ghost bubble, gluon bubble, gho
notes_plan.md:39:- The assessment table says that the conventional all-order forest and continuation comparison remains open. Its section on subtraction says that the integer-dimension identities "cannot alone characterize the continuation near z
notes_statement.md:55:Not proved: that the massless conventional counterterms also make the C_rho theory finite, and rho -> infinity beyond one loop. The naive infrared power count gives rho^-2 times logarithms, and four-dimensional bounds of this ty
      3 2403.17056
      2 hep-th/0612294
      2 2202.03294
      2 1704.06799
      1 hep-ph/9605348
      1 2402.16071
      1 1703.03776
````

### TOOL CALL Bash  2026-12-29T01:50:56

````
command:
cd /WORK/PC-8100049; python3 - <<'E'
p='out/src/source_rules.py'; s=open(p).read()
s=s.replace("""        return g
    def close""","""        memo={}
        def gm(w):
            if w not in memo: memo[w]=g(w)
            return memo[w]
        return gm
    def close""")
s=s.replace("    def B1(s,w):\n        if len(w)!=3: return Z\n","    def B1(s,w):\n        if len(w)!=3: return Z\n        if w not in s.memo: s.memo[w]=s.B1_(w)\n        return s.memo[w]\n    def B1_(s,w):\n")
s=s.replace("s.d=d; s.gs=ghost_sign","s.d=d; s.gs=ghost_sign; s.memo={}")
# ghost colour pre-check
s=s.replace("        if sorted(l[0] for l in w)==['A','K','c']:\n","        if sorted(l[0] for l in w)==['A','K','c']:\n            if len({l[2] for l in w})<3 or {l[0]:l[1] for l in w}['A']!={l[0]:l[1] for l in w}['K']: return Z\n")
s=s.split("def ghost_loop_feynman")[0]
open(p,'w').write(s)
t=open('/tmp/t_sr2.py').read()
a,b=t.split("# gluon vertices")
open('/tmp/t_a.py','w').write(a.replace("for n,cols in ((2,(0,0)),(3,(0,1,2)),(4,(0,0,1,1))):","for n,cols in ((int(sys.argv[1]),((0,0),(0,1,2),(0,0,1,1))[int(sys.argv[1])-2]),):"))
i=a.index("for d in (2,):"); open('/tmp/t_b.py','w').write(a[:i]+"#"+b)
E
(timeout 70 python3 /tmp/t_a.py 2; timeout 70 python3 /tmp/t_a.py 3) & (timeout 100 python3 /tmp/t_a.py 4; echo four $?) & timeout 100 python3 /tmp/t_b.py; wait

description:
Run faster source-rule tests in parallel

timeout:
120000
````

### TOOL CALL Bash  2026-12-29T01:50:57

````
command:
cd /WORK/PC-8100049; T=/TOOLS/read_paper.py; for a in hep-ph/0405193 hep-th/0612294; do timeout 50 python3 -I $T $a 2>&1 | head -12 | cut -c1-900; done; timeout 50 python3 -I $T hep-ph/0405193 --grep "Landau" | head -12 | cut -c1-300

description:
Open the reference for the two-loop anomalous dimensions

timeout:
120000
````

### TOOL CALL WebSearch  2026-12-29T01:50:58

````
query:
massless dimensional regularization limit commutes infrared cutoff removal nonexceptional momenta minimal subtraction flow equation proof Yang-Mills renormalization equivalence BPHZ dimensional renormalization

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T01:50:59

````
query:
dimensional renormalization Feynman parametric representation Hepp sectors massless Euclidean nonexceptional momenta analytic continuation Speer Breitenlohner Maison arXiv review

mode:
standard
````

### TOOL RESULT  2026-12-29T01:52:36

````
2 2 source==Feynman 2 /2   with flipped ghost vertex sign 2 /2 0.1
gluon vertices equal 60 of 60, nonzero 19
2 3 source==Feynman 2 /2   with flipped ghost vertex sign 0 /2 13.4
[1]-  Done                    ( timeout 70 python3 /tmp/t_a.py 2; timeout 70 python3 /tmp/t_a.py 3 )
four 124
[2]+  Done                    ( timeout 100 python3 /tmp/t_a.py 4; echo four $? )
````

### TOOL RESULT  2026-12-29T01:52:37

````
cache file: /PAPERS/hep_ph_0405193.txt (1010 lines)
# Four-loop renormalization of QCD: full set of renormalization constants and anomalous dimensions

arXiv:hep-ph/0405193 (fetched 2026-12-29)

## Abstract

The anomalous dimensions of the gluon and ghost fields as well as the ghost-ghost-gluon and quark-quark-gluon vertexes are analytically computed in pQCD. Taken together with already available anomalous dimensions of the coupling constant, the quark field and the mass the results lead to complete knowledge of all renormalization constant entering into the renormalization of the QCD Lagrangian at the four-loop level. As a by-product we get scale and scheme invariant gluon and ghost propagators at NNNLO. Using a theorem due to Dudal, Verschelde and Sorella, we also construct the four-loop anomalous dimension of the ``gluon mass operator'', A^2, in the Landau gauge.

Full text source: arxiv html

section headings:
cache file: /PAPERS/hep_th_0612294.txt (1317 lines)
# On the relation between RG and ERG

arXiv:hep-th/0612294 (fetched 2026-12-29)

## Abstract

We discuss how the ordinary renormalization group (RG) equations arise in the context of Wilson's exact renormalization group (ERG) as formulated by Polchinski. We consider the phi4 theory in four dimensional euclidean space as an example, and introduce a particular scheme of parameterizing the solutions of the ERG equations. By analyzing the scalar composite operators of dimension two and four, we show that the parameters obey mass independent RG equations. We conjecture the equivalence of our parameterization scheme with the MS scheme for dimensional regularization.

Full text source: arxiv html

section headings:
    7: The anomalous dimensions of the gluon and ghost fields as well as the ghost-ghost-gluon and quark-quark-gluon vertexes are analytically computed in pQCD. Taken together with already available anomalous dimensions of the coupling constant, the quark field and the mass the results lead to compl
   43: dimension of the “gluon mass operator”, $A^{2}$, in the Landau gauge.
  119: to the Landau gauge).
  466: For an important particular case of the Landau gauge $\xi_{L}=0$ we get:
  508: The case of the massless QCD with the Landau gauge fixing is
  606: The relevance of the operator $A^{2}\equiv A^{a}_{\mu}A^{a}_{\mu}$ in the Landau gauge in
  690: vertex is unrenormalized in the Landau gauge, that is
````

### TOOL RESULT  2026-12-29T01:52:44

````
Web search results for query: "massless dimensional regularization limit commutes infrared cutoff removal nonexceptional momenta minimal subtraction flow equation proof Yang-Mills renormalization equivalence BPHZ dimensional renormalization"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/0309133v1"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/hep-th/0309133"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9612038v1"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/hep-th/9612038"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2105.08085"},{"title":"# Two-loop RGE of a general renormalizable Yang-Mills theory in a renormalization scheme with an explicit UV cutoff","url":"https://pure.mpg.de/pubman/item/item_2351462_5/component/file_2351461/1608.02270.pdf"},{"title":"mpg.de","url":"https://pure.mpg.de/pubman/item/item_2351462_5/component/file_2367123/JHEP11%282016%29105.pdf"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2105.08085"},{"title":"Comparing Implicit, Differential, Dimensional and BPHZ Renormalisation","url":"https://arxiv.org/pdf/hep-th/0203261"},{"title":"Renormalization in Quantum Field Theory: An Improved Rigorous Method","url":"https://arxiv.org/pdf/0901.2252"}]

The search didn't turn up a paper that proves the exact combination you asked about (massless dimensional regularization, IR cutoff removal, nonexceptional momenta, minimal subtraction, and flow equations for Yang-Mills). It did surface related work on the pieces.

- **IR-regulated massless Yang-Mills with BPHZ:** Quadri's 2003 paper handles massless Yang-Mills in Landau gauge by giving massless fields an auxiliary mass tied to a parameter s, then taking the limit s→1. It needs zero-momentum subtractions at both s=0 and s=1 to make that limit exist, and it notes dimensional regularization as the usual alternative for non-chiral gauge models. (arxiv.org/pdf/hep-th/0309133v1)
- **Regularization-independent treatments:** Work from the late 1990s proposes a generalized minimal subtraction scheme that enforces UV convergence in momentum space without dimensional regularization, and argues that the massless schemes, including MS, fall within this class. (arxiv.org/pdf/hep-th/9612038v1)
- **Implicit regularization and BPHZ:** A 2021 review argues that Implicit Regularization satisfies the BPHZ theorem, which implies preservation of unitarity and locality to arbitrary loop order, though it restricts itself to infrared-finite integrals. (pdf.arxiv.org/pdf/2105.08085)
- **Comparison of schemes:** A 2002 paper compares implicit, differential, dimensional and BPHZ renormalisation, and argues for equivalence between IR and dimensional schemes at one loop. (arxiv.org/pdf/hep-th/0203261)
- **Modified BPHZ:** A 2009 paper proposes a modified BPHZ procedure, justified via its relation to Epstein-Glaser, that combines the practical advantages of dimensional regularization with BPHZ's structure. (arxiv.org/pdf/0901.2252)
- **Cutoff-regularized Yang-Mills:** A 2016 JHEP paper performs one-loop renormalization of Yang-Mills with a smooth momentum cutoff and constructs counterterms to restore BRST invariance. It states that dimensional regularization preserves gauge symmetry automatically, which a physical cutoff does not. (JHEP11(2016)105)

Gaps: none of these results is a flow-equation proof, and I found no source establishing that the massless dimensional-regularization limit commutes with IR cutoff removal for nonexceptional momenta. A follow-up search on Wilsonian or flow-equation renormalization of Yang-Mills, or on the Lowenstein-Zimmermann prescription, would be the next step.


````

### TOOL RESULT  2026-12-29T01:52:44

````
Web search results for query: "dimensional renormalization Feynman parametric representation Hepp sectors massless Euclidean nonexceptional momenta analytic continuation Speer Breitenlohner Maison arXiv review"

Links: [{"title":"projecteuclid.org","url":"https://projecteuclid.org/download/pdfview_1/euclid.cmp/1103920156"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1806.01086.pdf"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1806.01086"},{"title":"On the status of expansion by regions","url":"https://arxiv.org/pdf/1809.04325"},{"title":"Hepp and Speer Sectors within Modern Strategies of Sector Decomposition","url":"https://arxiv.org/pdf/0812.4700"},{"title":"projecteuclid.org","url":"https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-52/issue-1/Dimensional-renormalization-and-the-action-principle/cmp/1103900439.pdf"},{"title":"High Energy Physics - Phenomenology","url":"https://arxiv.org/abs/0812.4700v1"},{"title":"Parametric Representation of Rank d Tensorial Group Field Theory: Abelian Models with Kinetic Term $\\sum_{s}|p_s| + \\mu$","url":"https://arxiv.org/pdf/1409.0398"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0812.4700v1"},{"title":"Sector Decomposition","url":"https://arxiv.org/pdf/0803.4177"}]

I ran one search. It didn't turn up a single review that matches the full query, but it found several relevant papers.

- **Most on-point, Schultka (arXiv:1806.01086):** This paper builds on Feynman integrals in parametric form and recovers the sector decompositions of Hepp and Speer. It also treats dimensional regularization of Feynman integrals using sector decomposition plus analytic continuation. As particular cases, we recover the sector decompositions of Hepp, Speer and Smirnov, as well as the iterated blow-up constructions of Brown and Bloch-Esnault-Kreimer. A fundamental role is played to dimensional regularization of Feynman integrals, based on sector decomposition and on analytic continuation.
- **Hepp and Speer sectors (arXiv:0812.4700):** This paper covers the Euclidean setting you asked about. Hepp and Speer sectors were successfully used in the sixties and seventies for proving mathematical theorems on analytically or/and dimensionally regularized and renormalized Feynman integrals at Euclidean external momenta. Its limitation is that in practice, one often deals with Feynman integrals on a mass shell or at a threshold. In this case, Hepp or Speer sectors generally do not provide a factorization of the integrand.
- **Breitenlohner and Maison (1977):** Their dimensional renormalization papers are the original references for the massless-particle case. The 1977 series is cited as Dimensionally Renormalized Green's Functions for Theories with Massless Particles, in two parts.
- **Speer's sectors (arXiv:1809.04325):** This paper notes that both Hepp and Speer sectors are introduced globally, i.e. once and forever. It also reports that Speer's approach analytically continues the regularized function to the point where the regularization parameters vanish, which defines dimensionally regularized integrals even without a convergence domain.
- **Bergère and David (1981):** This paper gives a compact convergent integral representation for dimensionally renormalized Feynman amplitudes, which is relevant to the parametric side of your query.

The results don't include a dedicated review that covers all of these pieces together, so the Schultka and Kaneko/Hepp–Speer papers are the best starting points.


````

### TOOL CALL Bash  2026-12-29T01:52:50

````
command:
cd /WORK/PC-8100049; T=/TOOLS/read_paper.py; for a in 1809.04325 0812.4700 1806.01086; do timeout 50 python3 -I $T $a 2>&1 | sed -n '1,8p' | cut -c1-500; timeout 50 python3 -I $T $a --grep "Speer" | cut -c1-420 | head -14; echo =====; done; timeout 50 python3 -I $T hep-ph/0405193 --lines 440-530 | cut -c1-200 | head -80

description:
Open papers on the analytic definition of massless integrals

timeout:
120000
````

### TOOL CALL Bash  2026-12-29T01:52:52

````
command:
cd /WORK/PC-8100049; python3 -I - <<'E'
import json
d=json.load(open('input/related_issues.json')); d=d if isinstance(d,list) else list(d.values())
for x in d:
    n=x.get('number') or x.get('no') or x.get('id'); b=x['body']
    if str(n) in('6433','8892'):
        i=b.find('Theorem 1'); print(n,len(b)); print(b[max(0,i-200):i+2600]); print('=======')
E
grep -n -i "limit\|raw\|assum" dl/subs/november-perturbative-matching.tex | cut -c1-220 | head -40

description:
Re-read closest earlier issue statements
````

### TOOL RESULT  2026-12-29T01:52:53

````
cache file: /PAPERS/1809.04325.txt (1381 lines)
# On the status of expansion by regions

arXiv:1809.04325 (fetched 2026-12-29)

## Abstract

We discuss the status of expansion by regions, i.e. a well-known strategy to obtain an expansion of a given multiloop Feynman integral in a given limit where some kinematic invariants and/or masses have certain scaling measured in powers of a given small parameter. Using the Lee-Pomeransky parametric representation, we formulate the corresponding prescriptions in a simple geometrical language and make a conjecture that they hold even in a much more general case. We prove this conjecture in some 
  476: Speer defines [ 18 ] such an integral 7 7
  484: Moreover, Speer proves explicitly that such a domain of parameters $\lambda_{l}$ is non-empty.
  486: To prove this statement Speer uses the Feynman parametric representation of so analytically and dimensionally
  509: Speer suggests [ 18 ] to analytically continue this function to the point where all the $\lambda$-parameters are zero
  513: Both Hepp [ 17 ] and Speer [ 18 ] sectors are introduced globally , i.e. once and forever.
  514: In fact, the Speer sectors 8 8
  517: A variant of the Speer sectors is described in [ 22 ] ; it is implemented
  546: case of Hepp and Speer sectors and in final sectors within some recursive strategy.
  572: the Speer’s definition [ 18 ] and use it to prove that this naive way is right.
  579: the Speer’s domain of parameters $\lambda_{i}$ where the given parametric integral is convergent
  583: However, extensions of the Speer’s prescription to situations with on-shell infrared divergences
  601: Then, similarly to how this was done by Speer for Feynman integrals at Euclidean external momenta [ 18 ] ,
  827: as an analogue of the Speer’s theorem [ 18 ] .
 1169: the Speer’s theorem for integrals ( 5 ) and presented a general definition of dimensionally regularized
=====
cache file: /PAPERS/0812.4700.txt (754 lines)
# Hepp and Speer Sectors within Modern Strategies of Sector Decomposition

arXiv:0812.4700 (fetched 2026-12-29)

## Abstract

Hepp and Speer sectors were successfully used in the sixties and seventies for proving mathematical theorems on analytically or/and dimensionally regularized and renormalized Feynman integrals at Euclidean external momenta. We describe them within recently developed strategies of introducing iterative sector decompositions. We show that Speer sectors are reproduced within one of the existing strategies.
    1: # Hepp and Speer Sectors within Modern Strategies of Sector Decomposition
    7: Hepp and Speer sectors were successfully used in the sixties and seventies for proving mathematical theorems on analytically or/and dimensionally regularized and renormalized Feynman integrals at Euclidean external momenta. We describe them within recently developed strategies of introducing iterati
   11: Hepp and Speer Sectors within Modern Strategies of Sector Decomposition
   32: Hepp and Speer sectors were successfully used in the sixties and seventies
   36: introducing iterative sector decompositions. We show that Speer sectors
   50: successful for Euclidean external momenta, i.e with $\left(\sum q_{i}\right)^{2}<0$ for any partial sum, when the sectors of Hepp [ 3 ] and Speer
   54: mass shell or at a threshold. In this case, Hepp or Speer sectors generally do
   63: In contrast to Hepp and Speer sectors, the sectors of [ 14 ] are introduced
   80: Let us stress that Hepp and Speer sectors generally do not provide
   91: The purpose of this paper is to describe Hepp and Speer sectors in an iterative
   94: that Speer sectors are reproduced within Strategy S. In the next section, we
   95: describe the alpha representation and Hepp and Speer sectors in a simplified
   99: ## 2 Hepp and Speer sectors
  350: ## 3 Strategies to reproduce Hepp and Speer sectors
=====
cache file: /PAPERS/1806.01086.txt (3125 lines)
# Toric geometry an
[... 6315 more characters cut ...]
````

### TOOL RESULT  2026-12-29T01:52:53

````
6433 17496
 roadmap node `YM-D8` (*Identify the submitted perturbative reference with conventional $\overline{\mathrm{MS}}$*).

**Explicit scope note (withdrawn raw-reference identification claim):** The former Theorem 1 (claiming an all-orders raw incidence-graph identification $C^{\mathrm{inc}}_{n,k} = C^{\mathrm{sub}}_{n,k}$ between our proper-time conventional Landau-gauge $\overline{\mathrm{MS}}$ prescription and `City.L0` in `YM/MS/City/Lines.lean` / `YM/MS/Landau.lean` of `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`) and all downstream claims depending on it—including $O^{\mathrm{inc}}_{n,h,k} = O^{\mathrm{sub}}_{n,h,k}$, transfer of `YM-D16` `MatchedRun` remainders onto $(C^{\mathrm{inc},X}, O^{\mathrm{inc},X})$, and complete resolution of `YM-D8`—are **withdrawn**. In `c1bb5a55`, `City.L0` applies $1 - (1+u)e^{-u}$ to the full transverse propagator, whereas cutting off our proper-time integral puts $1 - e^{-u}$ on $\delta_{MN}$; equating `City.L0` with conventional unbounded Landau-gauge $\overline{\mathrm{MS}}$ remains open.

### Claim

partial result

### Checker verdict

No automated platform checker (`no-checker`; expert review). Self-contained verification reproduced in the pinned repository: `./check_lean.sh` passes from scratch under Lean 4.35.0 (`warningAsError = true`, zero external dependencies across 3 modules `SchemeXConversion`, `ForestBijection`, `ExactBenchmarks`; 2,896 lines, `0` `sorry`, 29 `#print axioms` checks reporting only `[propext, Classical.choice, Quot.sound]` or subset), and `python3 -I -B check.py` passes all 9 required pure-stdlib suites (`0` failures, including 240 pseudographs / 49,348 marked histories, first-principles $D$-dimensional 4-gluon contraction and Fourier–Laurent derivation of $T_\infty(p)$ with $P_{\mu\nu} = p^2\delta_{\mu\nu}$ and $Q_{\mu\nu} = p_\mu p_\nu$, 54-digit Clausen quadrature, and 6 negative/tamper controls).

### Earlier submissions this builds on

Contextualized against the pinned November 2026 Lean submission (`yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`) and the 25 November 2026 working assessment (`yang-mills-group/submissions`, commit `923ac56b962c3981c9068f0b47ef47eb6ae3e9d7`). Prior `PC-141` Layer-D submissions `#4998` and `#4275`, `#4435`, `#4807` evaluated one-loop four-leg ghost-box diagrams (`YM-D12`).

### Result

For four-dimensional pure Euclidean Yang–Mills theory with a compact simple gauge group $G$ ($D = 4 + 2z = 4 - 2\epsilon$, $L = g^2/(16\pi^2)$, $\bar{\mu}^2 = 4\pi e^{-\gamma_E}\mu^2$), we establish four self-contained theorems (full exposition in [`proof.md`](https://github.com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/proof.md) and
=======
8892 15508
ching.tex` §I2 and delivers four verified theorems: (1) exact conformal evaluation, smooth `ContDiffBump` primary-ball IBP certification, and universal negativity of `MSPositionCubic.bareTriangle` (**Theorem 1**); (2) exact $D = 4 - 2\epsilon$ two-loop pure-YM nested ghost self-energy (`G+B` VP insertion, `ruby` $\mathcal{O}(\epsilon)$ jet, $D_s = D$ vs. $4$), exact `City.L0` $H(u)=(1+u)e^{-u}$ vs. Schwinger $e^{-u}$ finite-IR-cutoff asymptotics, and exact overlapping massless kite $K_{\mathrm{ov}}$ via Chetyrkin–Tkachov IBP with disjoint $5! = 120$ scale-forest partition (**Theorem 2**); (3) complete exact $D$-dimensional 1-loop 1PI $\Gamma_{F^2 AA}(p_1,p_2;q)$ dictionary at $q=0$, on-shell ($\xi = 0, 1$), and symmetric point $p_1^2 = p_2^2 = q^2 = 1$, including 90-dps `python-flint` Arb $\Phi^{(1)}(1,1)$, exact pole/EOM/Ward decomposition, doubly-transverse evanescent shift, derivative descendant, and $\mathcal{O}_D + \epsilon\mathcal{P}_D$ (**Theorem 3**); and (4) self-contained two-loop general-$R_\xi$ pure-YM verification against `RUVV arXiv:1703.08532v2` (`anc/*.h`, all 13 `resMSbar.h` terms, $\beta_1 = \frac{34}{3}C_A^2$, double-pole RGE in $\x
[... 4478 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:52:54

````
command:
cd /WORK/PC-8100049/dl/L; find . -name MSReference.lean -o -name MSConversion.lean -o -name Reference.lean -o -name MSPositionPrescription.lean -o -name GraphCoefficients.lean | xargs wc -l; f=$(find . -name MSConversion.lean | head -1); grep -n "theorem\|def \|structure\|abbrev" $f | cut -c1-220; f=$(find . -path '*PerturbativeMatching/Reference.lean' | head -1); grep -n "theorem\|def \|structure\|abbrev" $f | cut -c1-240 | head -40; f=$(find . -name MSReference.lean | head -1); grep -n "theorem\|def \|structure\|abbrev" $f | cut -c1-240 | head

description:
Re-read conversion and reference definitions
````

### TOOL RESULT  2026-12-29T01:52:54

````
51 ./YangMills/PerturbativeMatching/GraphCoefficients.lean
   60 ./YangMills/PerturbativeMatching/Reference.lean
   12 ./MSReference.lean
   32 ./MSPositionPrescription.lean
  141 ./MSConversion.lean
  296 total
25:def triangleKernel (M : Coefficients B) (P : PositionPrescription B)
31:def triangleAmplitude (M : Coefficients B) (P : PositionPrescription B) (k : ℕ) : ℂ :=
36:def measuredCoupling (M : Coefficients B) (P : PositionPrescription B) (k : ℕ) : ℂ :=
40:def positionReading (M : Coefficients B) (P : PositionPrescription B) (k : ℕ) : ℝ :=
43:def msCoupling (M : Coefficients B) (P : PositionPrescription B) : ℕ → ℝ :=
48:def reparametrizedFrame (M : Coefficients B) (P : PositionPrescription B) : Series.Frame B :=
53:def composeAt (outer inner : ℕ → ℝ) (k : ℕ) : ℝ :=
56:@[simp] theorem positionReading_zero (M : Coefficients B) (P : PositionPrescription B) :
62:theorem reversion (M : Coefficients B) (P : PositionPrescription B)
71:theorem correction_factorizes (M : Coefficients B) (P : PositionPrescription B) :
83:structure PositionConversion (B : Maxwell.Reference g) where
90:structure ConversionValid (M : Coefficients B) (P : PositionPrescription B)
120:theorem conversionValid_unique {M : Coefficients B} {P : PositionPrescription B}
13:def OPEIsDetermined (g : GaugeGroup) : Prop :=
18:def msbarCoefficients (g : GaugeGroup) (determined : OPEIsDetermined g) :
25:theorem valid_iff_eq_reference (g : GaugeGroup) (determined : OPEIsDetermined g)
35:structure Reference (g : GaugeGroup) where
44:abbrev Reference.coefficients {g : GaugeGroup} (reference : Reference g) :=
47:theorem Reference.scheme_unique {g : GaugeGroup} (left right : Reference g) :
8:structure Coefficients {g : GaugeGroup} (B : Maxwell.Reference g) where
````

### TOOL CALL Bash  2026-12-29T01:53:00

````
command:
cd /WORK/PC-8100049; T=/TOOLS/read_paper.py; timeout 50 python3 -I $T 1809.04325 --lines 440-530 | cut -c1-420; timeout 50 python3 -I $T 1809.04325 --lines 572-604 | cut -c1-300; timeout 50 python3 -I $T hep-ph/0405193 --grep "ghost" | cut -c1-260 | head -20

description:
Read the analytic definition and the ghost anomalous dimension

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:53:00

````
440: one can formulate similar prescriptions. Then, the expansion is given by
  441: a similar sum over facets of a Newton polynomial which is determined for each choice
  442: of the variables $s_{i}$. (This is how the code asy.m [ 8 ] works in this case.)
  443: 
  444: ## 3 Convergence and sector decompositions
  445: 
  446: When formulating the main conjecture in the previous section we did not discuss conditions under which
  447: integral ( 5 ) is convergent. As is well known, dimensional regularization is introduced
  448: for Feynman integrals, i.e. when polynomial is given by ( 6 ), in order that various divergences
  449: become regularized so that the integral becomes a meromorphic function of the regularization parameter
  450: $\varepsilon$. Then one can deal with the regularized quantity where divergences manifest themselves
  451: as various poles at $\varepsilon=0$. However, a given Feynman integral can have both ultraviolet divergences
  452: which can be regularized by increasing Re$(\varepsilon)$ and (off-shell or on-shell)
  453: infrared 6 6
  454: 6
  455: 
  456: We follow the terminology introduced in the sixties and seventies.
  457: Ultraviolet (infrared) divergences arise from integration over large (small)
  458: loop momenta. By off-shell infrared divergences we mean divergences at small
  459: loop momenta in situations where external momenta are not put on a mass shell.
  460: In particular, external momenta can be considered Euclidean (any partial sum
  461: of external momenta is space-like) (see, for example, Ref. [ 18 ] ), or
  462: a Feynman integral can be considered as a tempered distribution with respect
  463: to external momenta (for example, in very well-known papers on renormalization
  464: [ 17 , 19 , 20 , 21 ] ).
  465: On-shell infrared divergences appear when an external momentum is considered
  466: on a mass shell, $p^{2}=m^{2}$, in particular a massless mass shell. In the latter case,
  467: collinear divergences can appear due to integration near light-like lines.
  468: as well as collinear
  469: divergences which can be regularized by decreasing Re$(\varepsilon)$. Then, typically, there is no domain of
  470: $\varepsilon$ where the integral is convergent. In numerous calculations, one does not bother about this problem.
  471: Rather, various methods of evaluating Feynman integrals are applied and in the end of a calculation,
  472: one arrives at a result which looks like several terms of a Laurent expansion in $\varepsilon$.
  473: 
  474: Let us now remember that there is a mathematical definition of a dimensionally regularized Feynman integral
  475: in the case where both ultraviolet and off-shell infrared divergences are present.
  476: Speer defines [ 18 ] such an integral 7 7
  477: 7
  478: 
  479: without massless detachable subgraphs; this means that there are
  480: no one-vertex-irreducible subgraphs with zero incoming momenta. The corresponding integrals would be
  481: scaleless integrals. as an analytic continuation of the corresponding dimensionally and analytically regularized
  482: integral, i.e. with all propagators $1/(-p_{l}^{2}+m^{2}-i0)$ replaced by $1/(-p_{l}^{2}+m^{2}-i0)^{1+\lambda_{l}}$,
  483: from a domain of analytic regularization parameters $\lambda_{l}$ where the integral is absolutely convergent.
  484: Moreover, Speer proves explicitly that such a domain of parameters $\lambda_{l}$ is non-empty.
  485: 
  486: To prove this statement Speer uses the Feynman parametric representation of so analytically and dimensionally
  487: regularized Feynman integral
  488: 
  489: $\displaystyle\left(i\pi^{d/2}\right)^{h}\frac{\Gamma(n+\sum\lambda_{i}-hd/2)}{\prod_{i}\Gamma(1+\lambda_{i})}$
  490: 
  491: (16)
  492: 
  493: $\displaystyle\hskip-133.72795pt\times\int_{0}^{\infty}\ldots\int_{0}^{\infty}\,\prod_{i}x_{i}^{\lambda_{i}}U^{n+\sum\lambda_{i}-(h+1)d/2}F^{hd/2-n-\sum\lambda_{i}}$
  494: 
  495: $\displaystyle\hskip-133.72795pt\times\delta\
[... 6700 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:53:02

````
command:
cd /WORK/PC-8100049; s(){ sed -n "$1p" dl/informal/m.txt | tr -s ' ' | tr -d '\000' | cut -c1-230; echo ------; }; s 38523,38560; s 37720,37800; sed -n 1175,1190p dl/subs/november-matching-assessment.tex; sed -n 1313,1323p dl/subs/november-matching-assessment.tex

description:
Read manuscript theorem 87.1 and end of section 85.2
````

### TOOL RESULT  2026-12-29T01:53:02

````
Theorem 87.1 (Separated Yang–Mills comparison with MS). Use the Wilson construction, com-
 ˇ
 mon strengthened schedule, continuum hierarchy, and measured frames H1/s of Theorem 71.1, with
 the representative (65.2). For each strictly increasing sequence of prescribed periods use the common
 refinement of Proposition 69.1 and the separated representatives of (71.1). Use the physical MS
 prescription of Section 82, its infrared limit from Section 85, and the operator and redundancy
 724 CONTINUUM YANG-MILLS THEORY
 conventions of this section. There is one formal coupling conversion f(t) = t + O(t2) and one
 compatible family of invertible formal field maps Z(t) = I +O(t), given by (87.6), with the following
 properties. The maps are independent of positions and of the character phase, preserve the unit and
 the real and signed-axis conventions, and Z preserves each engineering dimension exactly. They
 apply at every fixed perturbative order, finite input list, and finite output horizon.
 Put
 t = gex(1/s) ∼ (2b log(1/s))−1/2, b = 11CA.
 0 0 48π2
 On the compact smooth separated profiles of (65.3) and (65.9), in the unselected hierarchy and in
 every character phase, the correlations and exact OPE coeﬀicients satisfy
 *Yˇ + m 
 (87.9) H1/s(vi)(sxi) ∼G f(t);xi;Z(t)vi ,
 i
 ˇ−1 W,ex ˇ −1 m
 (87.10) H1/sC≤h (s;y)[H1/s(vi)] ∼ Z(t) Cpert,≤h(f(t);1,y)[Z(t)vi].
 Here CW,ex is the sum over all physical channels of weight at most h, each coeﬀicient multiplying
 ≤h
 its channel field included in the space of fields through weight h. The inverse measured frame on
 this whole sum gives the left side of (87.10). Correspondingly, on the right Z−1 acts on the whole
 output at that horizon. Both sides use a single frame on every insertion and output. Translation
 invariance permits an arbitrary common center in the displayed measurements. The right sides use
 renormalization scale one in the displayed coordinates, equivalently 1/s before rescaling with the
 appropriate engineering factors. The entire composed series is truncated at the requested order. The
 symbol ∼ means that the error after order n is o(tn) on separated tests, with a fixed test-derivative
 order at fixed arity and field cutoffs. On a compact set K of separated shapes, let j be any fixed order
 of differentiation in the shape variables. For either expansion the remainder through perturbative
 order p, including derivatives through order j, is bounded for small s by
 CK,j,p |t|p+1 Ykvik.
 i
 Here arity, input cutoffs, and the output cutoff for the OPE are fixed. Use the sum of the absolute
 polynomial coeﬀicients for the norm at each cutoff. The OPE estimate includes the whole output
------
 with a common product for the fixed calculation). With the MS pole completions on unmarked and
 each singleton source, the multiple-pin answer is in fact holomorphic since the recursion only uses
 those answers and converging operations. Specializing yields the pin recursion used earlier in four
 dimensions: this follows from the Gaussian rule on the now regular packet representatives at each
 scale, and the proved convergence (D = 4 phase-packaged answers have the corresponding Fourier
 inverse distribution and solve that same recursion). Thus in particular imposing pole subtractions
 also at possibly coinciding sources in the unpinned calculation adds no discrepancy here.
 At larger scales ρ ≥ 1 the limit of the connected scalar readings in this dimensional calculation
 exists even before specializing, on a possibly smaller punctured disc about ǫ = 0 for the finite graphs
 of interest, meromorphic there including at zero, and holomorphic there for the renormalized sums.
 To check this version choose η suﬀiciently small and the associated disc still smaller through all
 stipulated orders in (85.5). Use the same induction as for (85.3), now allowing max(1,σ2ℜǫ,ση) ≤
 Cση losses (increase η by a fixed factor in this notation) on each operat
[... 8516 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:53:22

````
command:
cd /WORK/PC-8100049; T=/TOOLS/read_paper.py; timeout 50 python3 -I $T hep-ph/0405193 --lines 180-330 | grep -n "gamma_3\|gamma\^\|c}\|frac{9}\|frac{95}\|frac{3}{4}\|h\^" | cut -c1-260 | head -40; sed -n 100,175p /PAPERS/hep_ph_0405193.txt | cut -c1-200
cat > /tmp/mellin.py <<'E'
# scalar two-loop pinned graph pin--line--bubble--line--pin with cut lines int_0^T e^{-a k^2}da at D=3.4 (z=-0.3), |x|=1
import numpy as np, math
from scipy.special import gamma as G
def gl(n,a,b):
    x,w=np.polynomial.legendre.leggauss(n); return (b-a)*(x+1)/2+a,(b-a)*w/2
D=3.4
def IT(T,n=40):
    # scale all alpha by T: a=T*u, u in[0,1]. I= T^4 T^{-D} int (4pi)^{-D}(b1+b2)^{-D/2} M^{-D/2} exp(-1/(4 T M)), M=c1+c2+b1b2/(b1+b2)
    # s=c1+c2 density w(s)=s (s<1), 2-s. b1=t, b2=t v, v in[0,1], times 2
    tot=0
    h=0.05; j=np.arange(-110,111)*h; v=1/(1+np.exp(-np.pi*np.sinh(j))); wv=h*np.pi*np.cosh(j)*v*(1-v)
    j=np.arange(-140,141)*h; q=np.pi/2*np.sinh(j); t=1/(1+np.exp(-2*q)); wt=h*np.pi/2*np.cosh(j)/np.cosh(q)**2/2
    ss=[];ws=[]
    # s from 0..1 log-scaled and 1..2
    L,wL=gl(200,math.log(1e-3/T),0); ss.append(np.exp(L)); ws.append(wL*np.exp(L)*np.exp(L))
    s2,w2=gl(60,1,2); ss.append(s2); ws.append(w2*(2-s2))
    s=np.concatenate(ss); w=np.concatenate(ws)
    for vi,wi in zip(v,wv):
        if wi<1e-18: continue
        M=s[:,None]+t[None,:]*vi/(1+vi)
        f=t[None,:]**(1-D/2)*(1+vi)**(-D/2)*M**(-D/2)*np.exp(-1/(4*T*M))
        tot+=2*wi*(w@f@wt)
    return T**(4-D)*(4*np.pi)**(-D)*tot
# massless value: B(q)=G(1,1)(q^2)^{D/2-2}/(4pi)^{D/2}; FT of (q^2)^{-a}: Gamma(D/2-a)/(4^a pi^{D/2}Gamma(a)) x^{2a-D}
g=G(D/2-1)**2*G(2-D/2)/G(D-2)/(4*np.pi)**(D/2); a=4-D/2
exact=g*G(D/2-a)/(4**a*np.pi**(D/2)*G(a))
if __name__=='__main__':
    Ts=np.array([10*1.7**i for i in range(9)]); y=np.array([IT(T) for T in Ts])
    ex=[0]+[0.6-k for k in range(4)]+[-0.7-k for k in range(4)]
    A=np.array([[T**e for e in ex] for T in Ts]); sc=np.abs(A).max(0); c=np.linalg.solve(A/sc,y)/sc
    print('raw values',y[:3],y[-1]); print('constant term',c[0],'massless',exact,'rel',c[0]/exact-1); print('T^0.6 coefficient',c[1])
E
time timeout 100 python3 /tmp/mellin.py

description:
Test the large cutoff expansion lemma on a two-loop graph

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:53:23

````
11:  190: $\displaystyle Z_{1}^{ccg}(Z_{3})^{-1/2}(Z_{3}^{c})^{-1},\ \ $
33:  212: $\gamma(h)=-\mu^{2}\frac{\mathrm{d}\log Z(h)}{\mathrm{d}\mu^{2}}=h\frac{\partial z^{(1)}(h)}{\partial h}=-\sum_{n=0}^{\infty}(\gamma)_{n}\,h^{(n+1)}{}.$
40:  219: $\beta(h)=2\gamma_{g}(h)=2h\,\frac{\partial z^{(1)}_{g}(h)}{\partial h}=-\sum_{n=0}^{\infty}\beta_{n}h^{(n+1)}{}.$
60:  239: $\displaystyle 2\,\gamma_{1}^{ccg}-2\ \gamma_{3}^{c}-\,\gamma_{3},$
98:  277: $Z_{m}$, all three wave-function RCs $Z_{3},Z_{2},Z_{3}^{c}$, and the coupling constant RC $Z_{g}$ or, instead, at least one
103:  282: specific RC to compute, say, $Z_{3}$ and $Z_{3}^{c}$.
146:  325: In our calculation of $Z_{3}$ and $Z_{3}^{c}$ we have used the first,

$\displaystyle G^{a}_{\mu\nu}$
$\displaystyle=$
$\displaystyle\partial_{\mu}A^{a}_{\nu}-\partial_{\nu}A^{a}_{\mu}+g\,(A_{\mu}\times A_{\nu})^{a},\ \ \ (A\times B)^{a}=f^{abc}A^{b}B^{c},$

(3)

$\displaystyle D_{\mu}$
$\displaystyle=$
$\displaystyle/$ $\displaystyle D$ $\textstyle/$ $\textstyle D$ $\scriptstyle/$ $\scriptstyle D$ $\scriptscriptstyle/$ $\scriptscriptstyle D$ $\displaystyle\partial_{\mu}-\mathrm{i}gA^{a}_{\mu}T^{a},\

(4)

The quark field $\psi^{f}_{i}$ has a mass $m_{f}$ and transforms as the
fundamental representation and the gluon fields $A^{a}_{\mu}$ as the
adjoint representation of the gauge group $\mathrm{SU}(3)$. $T^{a}_{ij}$ and
$f^{abc}$ are the generators of the fundamental and adjoint
representation of the corresponding Lie algebra. The $c^{a}$ are the
ghost fields and $\xi_{L}$ is the gauge parameter ($\xi_{L}=0$ corresponds
to the Landau gauge).

By adding to ( 1 ) all counterterms necessary to remove UV divergences
from Green functions, one arrives at the bare
QCD Lagrangian written in terms of the renormalized fields 2 2
2

For simplicity we set the t ′ Hooft mass $\mu=1$ in eq. ( 5 )
below.
:

$\displaystyle{\cal L}_{0}$
$\displaystyle=$
$\displaystyle-\frac{1}{4}Z_{3}\,(\partial_{\mu}A_{\nu}-\partial_{\nu}A_{\mu})^{2}-\frac{1}{2}g\,Z_{1}^{3g}\,(\partial_{\mu}A^{a}_{\nu}-\partial_{\nu}A^{a}_{\mu})\,(A_{\mu}\times A_{\nu})^{a}$

(5)

$\displaystyle-$
$\displaystyle\frac{1}{4}g^{2}\,Z^{4g}_{1}\,(A_{\mu}\times A_{\nu})^{2}-Z_{\xi}^{2g}\,\frac{1}{2\xi_{L}}(\partial_{\nu}A_{\mu})^{2}+Z^{c}_{3}\,\partial_{\nu}\bar{c}\,(\partial_{\nu}c)$

$\displaystyle+$
$\displaystyle/$ $\displaystyle\partial$ $\textstyle/$ $\textstyle\partial$ $\scriptstyle/$ $\scriptstyle\partial$ $\scriptscriptstyle/$ $\scriptscriptstyle\partial$ $\displaystyle/$ $\displaystyle A$

Here
$Z_{\xi}^{2g}$ is expressed through the RC of the gauge fixing parameter
$\xi_{L}$ as follows

$\xi_{L,0}=Z_{\xi}\xi_{L},\ \ \ Z_{\xi}^{2g}=Z_{3}/Z_{\xi}{}.$

$Z_{3},Z_{2},Z_{3}^{c}$ are the wave-function RCs
appearing in the relations between the renormalized and bare
gluon, quark and ghosts fields, viz.

$A^{a\mu}_{0}=\sqrt{Z_{3}}\ A^{a\mu},\ \ \psi^{f}_{0}=\sqrt{Z_{2}}\ \psi^{f}_{0},\ \ c^{a}_{0}=\sqrt{Z_{3}^{c}}\ c^{a}{}.$

(6)

The full set of the vertex RCs

$Z^{V}_{1},\ \ \ V\in\{\mathrm{3g,\ 4g,\ ccg,\ \psi\psi g}\}{}$

(7)

serve to renormalize 3-gluon, 4-gluon, ghost-ghost-gluon,
quark-quark-gluon vertex functions respectively.

The Slavnov-Taylor identities allows one to express all four vertex
RCs in terms of an independent one, $Z_{g}=\frac{\displaystyle g_{0}\mu^{-\epsilon}}{\displaystyle g}$,
and the above listed wave function RCs.
The corresponding relations are:

$\displaystyle Z_{\xi}$
$\displaystyle=$
$\displaystyle Z_{3},$

(8)

/tmp/mellin.py:12: RuntimeWarning: overflow encountered in exp
  j=np.arange(-140,141)*h; q=np.pi/2*np.sinh(j); t=1/(1+np.exp(-2*q)); wt=h*np.pi/2*np.cosh(j)/np.cosh(q)**2/2
/tmp/mellin.py:12: RuntimeWarning: overflow encountered in cosh
  j=np.arange(-140,141)*h; q=np.pi/2*np.sinh(j); t=1/(1+np.exp(-2*q)); wt=h*np.pi/2*np.cosh(j)/np.cosh(q)**2/2
/tmp/mellin.py:12: RuntimeWarning: overflow encountered in square
  j=np.arange(-140,141)*h; q=np.pi/2*np.sinh(j); t=1/(1+np.exp(-2*q)); wt=h*np.pi/2*np.co
[... 402 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:53:31

````
command:
cd /WORK/PC-8100049; sed -i 's/j=np.arange(-140,141)\*h;/j=np.arange(-88,75)*h;/' /tmp/mellin.py; time timeout 100 python3 /tmp/mellin.py; sed -n 225,250p /PAPERS/hep_ph_0405193.txt | cut -c1-160; grep -n "102\|(\\\\gamma_{3}^{c})" /PAPERS/hep_ph_0405193.txt | cut -c1-200 | head; date -u

description:
Rerun expansion test and read RG relations

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:53:32

````
raw values [0.00486878 0.0070872  0.01016259] 0.07576363540303444
constant term -0.001434700851952434 massless -0.0014346997748300673 rel 7.507649932847471e-07
T^0.6 coefficient 0.0015176166178411496

real	0m0.525s
user	0m0.477s
sys	0m0.048s
$\displaystyle\beta$
$\displaystyle=$
$\displaystyle\,\gamma_{1}^{4g}-2\,\gamma_{3},$

(16)

$\displaystyle\beta$
$\displaystyle=$
$\displaystyle 2\,\gamma_{1}^{3g}-3\,\gamma_{3},$

(17)

$\displaystyle\beta$
$\displaystyle=$
$\displaystyle 2\,\gamma_{1}^{ccg}-2\ \gamma_{3}^{c}-\,\gamma_{3},$

(18)

$\displaystyle\beta$
$\displaystyle=$
$\displaystyle 2\,\gamma_{1}^{\psi\psi g}-2\ \gamma_{2}-\,\gamma_{3}{}.$

(19)

As is well-known there is a one-to-one correspondence between an anomalous dimension
and the corresponding RC. For instance,
380:$\displaystyle(\gamma_{3}^{c})_{0}=-\frac{9}{4}+\frac{3}{4}\,\xi_{L}{},$
384:$\displaystyle(\gamma_{3}^{c})_{1}=-\frac{285}{16}-\frac{9}{16}\,\xi_{L}{+}\frac{5}{4}\,n_{f}{},$
388:$\displaystyle(\gamma_{3}^{c})_{2}$
399:$\displaystyle(\gamma_{3}^{c})_{3}=$
800:Phys. Rev. D61 (2000) 114508, hep-ph/9910204.
878:Int. J. Mod. Phys. A15 (2000) 5087, hep-ph/0102033.
Tue Dec 29 01:53:32 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:55:23

````
command:
cd /WORK/PC-8100049; cp /tmp/mellin.py out/src/expansion_test.py
cat >> notes.md <<'E'
## 01:55 tests done: source_rules (vertices 60/60, ghost loops n=2,3; n=4 too slow, not claimed), expansion_test (const term rel 7.5e-7), twoloop_*. Chetyrkin hep-ph/0405193 eq near (34): gamma3c Landau -9/4,-285/16.
#6433 text: 'equating City.L0 with conventional unbounded Landau-gauge MS-bar remains open' (withdrew raw identification). Quote it.
Manuscript Sec 85.2 has same outline for ITS target (IR regulated), says 'We don't claim results for arbitrary other prescriptions resolving that ambiguity'. Glue.lean comment: 'No claim about doing dimensional regularization some other way.' Speer def quoted in 1809.04325 lines 474-511.
Lift theorem: at z=0 the d=4 flow closes; lowest-order difference, top leg number: scale-independent => polynomial degree h-mass (log-polynomial vs power argument).
verify claims: 1 closure,2 dictionary,3 counterterms(2-loop),4 correlations(expansion+bubble rate),5 lifts(1-loop example).
E
python3 - <<'E'
src=open('out/src/source_rules.py').read()
two=open('out/src/twoloop_exact.py').read()
cut=open('out/src/twoloop_cutoff.py').read()
mel=open('out/src/expansion_test.py').read()
head='''#!/usr/bin/env python3
"""Checks for: the submitted Yang-Mills perturbative reference equals conventional Landau-gauge MS-bar (PC-141, block YM-D8).
Run: python3 -I verify.py . One line per claim. Exit code 0 only if every claim passes.
The all-order statements are proved in proof.md. The lines below say exactly what is tested here.
Units: g^2/(16 pi^2) per loop, adjoint Casimir set to 1, D=4-2e=4+2z."""
import sys, math, itertools, random, time, warnings
from fractions import Fraction as Fr
import numpy as np, sympy as sp, mpmath as mp
from scipy.special import gamma as Gf, roots_legendre
warnings.filterwarnings('ignore')
T0=time.time(); RES={}
def report(n,ok,msg):
    RES[n]=bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} - {msg}",flush=True)
def info(m): print('   '+m,flush=True)
'''
# --- claim 1
c1='''
# ---------------------------------------------------------------- claim 1: closure rule
def closure_rule(z,m,A,B,trace_yeast=True):
    """Source rule on F(q)=(delta_ij q^2 - q_i q_j)-type data, traced, times exp(-A q^2). Plane R^{4+2m} integrated, one radial variable r.
       feeD(z)*gage(m)*int r^{2z+1} ((1/r)d/dr)^{m+1} [ plane integral ] dr. B selects the scalar (0) or the traced tensor (1) integrand."""
    n=4+2*m; r=mp.mpf
    feed=(2*mp.pi)**(-4)*mp.exp(z*(mp.log(mp.pi)-2*mp.log(2*mp.pi)))/mp.gamma(z+1)
    gage=mp.pi**(-m)*2*mp.mpf(-1)/2 if m==0 else mp.pi**(-m)*2*(mp.mpf(-1)/2)**(m+1)
    # plane integral of e^{-A(k^2+u)} , u=r^2 : (pi/A)^{n/2} e^{-Au} ; with k^2+u : extra (n/(2A)+u)
    pre=(mp.pi/A)**(mp.mpf(n)/2)
    tr=n+2*(z-m)*(1 if trace_yeast else 0)      # innerTrace: plane trace + 2(z-m)*extra component
    # (1/r)d/dr = 2 d/du . derivative of order m+1 of (a+b u)e^{-Au}
    k=m+1
    def integrand(t):
        u=t*t
        if B==0: d=(-A)**k*mp.exp(-A*u)
        else:
            a=mp.mpf(n)/(2*A); f=lambda a,b:(((-A)**k)*(a+b*u)+k*b*(-A)**(k-1))*mp.exp(-A*u)
            d=f((tr-1)*a,(tr-1))
        return t**(2*z+1)*2**k*d
    val=mp.quad(integrand,[0,1,3,8,20])
    return feed*gage*pre*val
def gaussian_D(z,A,B):
    D=4+2*z; v=(2*mp.pi)**(-D)*(mp.pi/A)**(D/2)
    return v if B==0 else v*(D-1)*D/(2*A)
def claim1():
    mp.mp.dps=30; worst=mp.mpf(0); ctrl=mp.inf
    for z in (mp.mpc('0.13','0.21'),mp.mpc('-0.2','0.05'),mp.mpf('0.31')):
        for m in (0,1,2,3):
            for A in (mp.mpf('0.7'),mp.mpf('1.9')):
                for B in (0,1):
                    e=gaussian_D(z,A,B); worst=max(worst,abs(closure_rule(z,m,A,B)/e-1))
                e=gaussian_D(z,A,1); ctrl=min(ctrl,abs(closure_rule(z,m,A,1,False)/e-1))
    info(f"largest relative deviation of the split radial rule from the D-dimensional Gaussian formula: {mp.nstr(worst,3)} (48 cases)")
    info(f"negative control, tensor trace without the 2(z-m) term: smallest deviation {mp.nstr(ctrl,3)}")
    report(1,worst<mp.mpf(10)**(-15) and ctrl>mp.mpf('0.01'),"the source closure rule in sectors m=0..3 gives the D-dimensional Gaussian integral, scalar and traced tensor, at noninteger D (numerical, 30 digits, proof in Lemma 1)")
'''
a,b=src.split("# exact complex rationals"); srcbody="# exact complex rationals"+b
t=open('/tmp/t_sr2.py').read(); i=t.index("def ghost_feyn"); j=t.index("for d in (2,):"); k=t.index("def direct(ext,d):"); l=t.index("R=Rules(3); g=0")
c2='''
# ---------------------------------------------------------------- claim 2: Feynman rules of the source
'''+srcbody+t[i:j]+t[k:l]+'''
def quad(d):
    """quadratic log density: -(1/2)A(q^2-qq)A + K_j d_j c"""
    R=Rules(d)
    def N(w):
        if len(w)!=2: return Z
        x,y=w
        if x[2]!=y[2]: return Z
        if x[0]==y[0]=='A':
            q=x[3]; sq=sum(v*v for v in q); return C(-((sq if x[1]==y[1] else 0)-q[x[1]]*q[y[1]]))
        return sum((prod(leaf('K',a,c),R.axisP(a,leaf('c',None,c)))(w) for a in range(d) for c in range(3)),Z)
    return R,N
def claim2():
    random.seed(11)
    R,N=quad(4); p=rnd(4); bad=0; tot=0
    for x,y in R.pairs('Ag'):
        if x[2]!=0: continue
        w=(x+(p,),y+(neg(p),)); v=R.bridge(N,N)(w)*Fr(1,2); tot+=1
        if x[0]=='A': bad+= not v==-N(w)
        else: bad+= not v==-N(w)
    info(f"line = -(quadratic form)^(-1), gluon and ghost with the same sign rule: {tot-bad} of {tot} exact")
    R=Rules(3); g=nz=0
    for t in range(80):
        n=3+t%2; e=legs(n,3,[random.randrange(3) for _ in range(n)]) if n==4 else legs(3,3,(0,1,2))
        s=(R.B1 if n==3 else R.B2)(tuple(e)); g+= s==direct(e,3); nz+= not s.zero()
    info(f"three- and four-gluon vertices against -F^2/4: {g} of 80 exact, {nz} nonzero")
    ok={}; flip={}
    for n,cols in ((2,(0,0)),(3,(0,1,2))):
        ok[n]=0; flip[n]=0; tr=0
        while tr<2:
            ext=legs(n,2,cols); k=rnd(2); b=ghost_feyn(ext,k,2)
            if b.zero(): continue
            tr+=1; ok[n]+= ghost_loop_source(Rules(2),ext,k)(k)==b
            flip[n]+= ghost_loop_source(Rules(2,-1),ext,k)(k)==b
    info(f"ghost loop integrand against log det(-d.D): two legs {ok[2]} of 2, three legs {ok[3]} of 2 exact")
    info(f"negative control, ghost vertex with the wrong sign: three legs {flip[3]} of 2 agree (two legs cannot see it: {flip[2]} of 2)")
    report(2,bad==0 and g==80 and nz>=10 and ok[2]==2 and ok[3]==2 and flip[3]==0,"the transcribed source rules (SU(2), exact rationals) equal the Landau-gauge Yang-Mills and ghost Feynman rules with weight exp(-S), including the ghost loop sign")
'''
# --- two-loop exact
body=two.replace("import sympy as sp\nfrom functools import lru_cache\n","").replace("def G(a,b):","def Gm(a,b):").replace("c*G(-d","c*Gm(-d")
body=body.replace("e=sp.symbols('e')","e=sp.symbols('e')",1)
import re
body="\n".join(x for x in body.split("\n"))
# split parts
p1,p2=body.split("wg,wh=dimtrace()\n")
p1=p1.replace("def dimtrace():","def dimtrace(TR=None):\n    TR=D if TR is None else TR").replace("coef*=D; continue","coef*=TR; continue").replace("return inner(glu)/(D-1),inner(gho)/(D-1)","return glu,gho")
p2=p2.replace("if __name__=='__main__':\n    print('ghost self energy","if False:\n    print('ghost self energy")
p2=p2.replace("if __name__=='__main__':\n    print('colour D4'","if False:\n    print('colour D4'")
ind=lambda s:"\n".join(("    "+x if x.strip() else x) for x in s.split("\n"))
p2="glu,gho=dimtrace(); wg,wh=inner(glu)/(D-1),inner(gho)/(D-1)\n"+p2
p2=p2.replace("def K(f):","def Kp(f):").replace("pole=K(A); return K(","pole=Kp(A); return Kp(").replace("-K(sp.expand(","-Kp(sp.expand(")
c3="\n# ---------------------------------------------------------------- claim 3: two-loop counterterm\n"+p1.replace("X=sp.symbols('K2 L2 X')","X=sp.symbols('K2 L2 X')")+"def exact_two_loop():\n"+ind(p2)+"\n    return (wA,wB),sp.expand(r1),sp.expand(r2),sp.expand(r3),sp.expand(r4)\n"
q=cut[cut.index("def moments"):cut.index("gE=np.euler_gamma")]
q=q.replace("/G(Dv/2)","/Gf(Dv/2)").replace("def inner(","def inner_cut(").replace("inner(mom","inner_cut(mom").replace("def inner_cut_cut","def inner_cut")
c3+="\n"+q+'''
gE=np.euler_gamma
def claim3():
    global GLU,GHO
    (wA,wB),r1,r2,r3,r4=exact_two_loop(); GLU,GHO=dimtrace()
    R=sp.Rational
    want=[R(9,32)/e**2-R(9,64)/e,-R(3,128)/e,R(13,16)/e**2-R(1,3)/e,-R(63,128)/e]
    ex=[sp.simplify(a-b)==0 for a,b in zip((r1,r2,r3,r4),want)]
    Z2=sp.expand(-(r1+r2+r3+r4)); okZ=sp.simplify(Z2-(R(95,96)/e-R(35,32)/e**2))==0
    # published Landau value: (gamma_3^c)_0=-9/4, (gamma_3^c)_1=-285/16 for SU(3), n_f=0 : loop factor times pole = -gamma_n
    pub= 3*R(3,4)==R(9,4) and 2*R(95,96)*9==R(285,16)
    info(f"massless lines, exact: rainbow, crossed, gluon insertion, three-gluon graph {ex}; Z2 = {Z2}")
    info(f"published ghost anomalous dimension reproduced at one and two loops (SU(3): 9/4, 285/16): {pub and okZ}")
    ghost=(L2-kl**2/K2)/(K2*X)/L2; dev=0; ctrl=None
    for name,ml,fac,Kc,exv in (('rainbow',ghost,1,.75,(9/32,-9/64)),('gluon insertion',(GLU+GHO)/L2,1/(D-1),13/6,(13/16,-1/3))):
        mom=moments(ml,fac)
        f=lambda ev,K1=Kc:np.exp(2*gE*ev)*tot(mom,ev)-K1/ev*np.exp(gE*ev)*one(ev)
        r=laurent(f); d=max(abs(r[-3]),abs(r[-2]-exv[0]),abs(r[-1]-exv[1])); dev=max(dev,d)
        info(f"source lines C_rho, {name}: 1/e^2 {r[-2].real:.10f}, 1/e {r[-1].real:.10f}, expected {exv[0]:.10f}, {exv[1]:.10f}")
        if ctrl is None:
            r0=laurent(lambda ev:np.exp(2*gE*ev)*tot(mom,ev)); ctrl=abs(r0[-1]-exv[1])
    info(f"negative control, no subdivergence counterterm: 1/e coefficient off by {ctrl:.3f}")
    report(3,all(ex) and okZ and pub and dev<1e-8 and ctrl>1e-2,"two-loop ghost counterterm: nested graphs with the cut-off source lines have the same MS-bar poles as massless lines, total 95/96 and -35/32 (floating point check of Theorem A at two loops, the all-order statement rests on proof.md)")
'''
m=mel[mel.index("def gl("):mel.index("if __name__")].replace("from scipy.special import gamma as G\n","").replace("D=3.4\n","D34=3.4\n")
m=re.sub(r"(?<![A-Za-z_])D(?![A-Za-z_0-9])","D34",m).replace("D3434","D34"); m=re.sub(r"(?<![A-Za-z_])G\(","Gf(",m)
m=m.replace("g=Gf(","g_m=Gf(").replace("; a=4-D34/2","; a_m=4-D34/2").replace("exact=g*Gf(D34/2-a)/(4**a*np.pi**(D34/2)*Gf(a))","exact_m=g_m*Gf(D34/2-a_m)/(4**a_m*np.pi**(D34/2)*Gf(a_m))")
c4='''
# ---------------------------------------------------------------- claim 4: infrared limit
'''+m+'''
def bubble(xs,trace=None):
    """renormalized transverse one-loop polarization with cut lines (gluon plus ghost loop) + (13/6) log x"""
    glu,gho=dimtrace(trace); mg=moments((glu+gho)/L2,1/(D-1)); h=0.05; v,w=de(75,h); out=[]
    for x in xs:
        f=lambda ev:np.exp(gE*ev)*((inner_cut(mg,ev,np.array([[x]]),v[None,:],'cum')*w).sum()/Gf(1.0))
        r=laurent(f,R=0.2,N=16); out.append((r[-1].real,r[0].real+13/6*math.log(x)))
    return out
def claim4():
    Ts=np.array([10*1.7**i for i in range(9)]); y=np.array([IT(T) for T in Ts])
    ex=[0]+[0.6-k for k in range(4)]+[-0.7-k for k in range(4)]
    A=np.array([[T**s for s in ex] for T in Ts]); sc=np.abs(A).max(0); c=np.linalg.solve(A/sc,y)/sc; rel=abs(c[0]/exact_m-1)
    info(f"two-loop pinned scalar graph at D=3.4: cut integral grows from {y[0]:.4f} to {y[-1]:.4f}, constant term {c[0]:.8f}, massless value {exact_m:.8f}")
    xs=(25.,100.,400.); b=bubble(xs); dv=[r-97/36 for _,r in b]
    info("polarization with cut lines: "+", ".join(f"rho^2 p^2={x:.0f}: deviation from 97/36 is {d:.6f}" for x,d in zip(xs,dv)))
    rate=[d*x for d,x in zip(dv,xs)]; ctrl=bubble((400.,),4)[0][1]-97/36
    info("deviation times rho^2 p^2: "+", ".join(f"{r:.4f}" for r in rate)+f" ; pole {b[0][0]:.10f} (13/6)")
    info(f"negative control, four-dimensional tensor trace: deviation {ctrl:.4f} (tends to -1/3)")
    ok=rel<1e-5 and all(abs(p-13/6)<1e-9 for p,_ in b) and abs(dv[2])<abs(dv[1])<abs(dv[0]) and abs(dv[2])<0.03 and max(map(abs,rate))<20 and abs(ctrl+1/3)<0.05
    report(4,ok,"tests of Theorem B: constant term of the large cut-off expansion equals the massless value, and the renormalized polarization with cut lines tends to 97/36 with error of order 1/(rho^2 p^2) (floating point, the all-order statement and the C^X and OPE corollary rest on proof.md)")
def claim5():
    r,f,L=sp.symbols('r f L'); u=1-e/2   # lift by the factor D/4
    bare=(r/e+f)*sp.exp(-e*L); ser_=lambda h:sp.expand(sp.series(h,e,0,1).removeO())
    fin=lambda h:ser_(h).coeff(e,0)
    d=sp.simplify(fin(u*bare)-fin(bare)); ok1= d==-r/2 and not d.has(L)
    z2=sp.simplify(fin((1-e)*bare)-fin(bare))
    info(f"lift by D/4 instead of 1: finite one-loop difference {d}, independent of the scale L; negative control, lift by (D-2)/2: {z2}, different")
    report(5,ok1 and z2!=d,"one-loop example of Theorem C: two D-dimensional lifts of one operator differ by a finite scale-independent multiple (exact, the general statement rests on proof.md)")
if __name__=='__main__':
    for f in (claim1,claim2,claim3,claim4,claim5): f()
    print(f"ALL CLAIMS {'PASS' if len(RES)==5 and all(RES.values()) else 'FAIL'}, {time.time()-T0:.0f} s, Python {sys.version.split()[0]}, numpy {np.__version__}, sympy {sp.__version__}, mpmath {mp.__version__}")
    sys.exit(0 if len(RES)==5 and all(RES.values()) else 1)
'''
open('out/verify.py','w').write(head+c1+c2+c3+c4)
E
cd out; time timeout 110 python3 -I verify.py 2>&1 | tail -40 | cut -c1-330

description:
Assemble and run the self-contained checker

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:55:50

````
largest relative deviation of the split radial rule from the D-dimensional Gaussian formula: 4.2e-31 (48 cases)
   negative control, tensor trace without the 2(z-m) term: smallest deviation 0.15
CLAIM 1: PASS - the source closure rule in sectors m=0..3 gives the D-dimensional Gaussian integral, scalar and traced tensor, at noninteger D (numerical, 30 digits, proof in Lemma 1)
   line = -(quadratic form)^(-1), gluon and ghost with the same sign rule: 24 of 24 exact
   three- and four-gluon vertices against -F^2/4: 80 of 80 exact, 29 nonzero
   ghost loop integrand against log det(-d.D): two legs 2 of 2, three legs 2 of 2 exact
   negative control, ghost vertex with the wrong sign: three legs 0 of 2 agree (two legs cannot see it: 2 of 2)
CLAIM 2: PASS - the transcribed source rules (SU(2), exact rationals) equal the Landau-gauge Yang-Mills and ghost Feynman rules with weight exp(-S), including the ghost loop sign
   massless lines, exact: rainbow, crossed, gluon insertion, three-gluon graph [True, True, True, True]; Z2 = 95/(96*e) - 35/(32*e**2)
   published ghost anomalous dimension reproduced at one and two loops (SU(3): 9/4, 285/16): True
   source lines C_rho, rainbow: 1/e^2 0.2812500000, 1/e -0.1406250000, expected 0.2812500000, -0.1406250000
   source lines C_rho, gluon insertion: 1/e^2 0.8125000000, 1/e -0.3333333333, expected 0.8125000000, -0.3333333333
   negative control, no subdivergence counterterm: 1/e coefficient off by 0.128
CLAIM 3: PASS - two-loop ghost counterterm: nested graphs with the cut-off source lines have the same MS-bar poles as massless lines, total 95/96 and -35/32 (floating point check of Theorem A at two loops, the all-order statement rests on proof.md)
   two-loop pinned scalar graph at D=3.4: cut integral grows from 0.0049 to 0.0758, constant term -0.00143470, massless value -0.00143470
   polarization with cut lines: rho^2 p^2=25: deviation from 97/36 is -0.257386, rho^2 p^2=100: deviation from 97/36 is -0.061097, rho^2 p^2=400: deviation from 97/36 is -0.015069
   deviation times rho^2 p^2: -6.4347, -6.1097, -6.0275 ; pole 2.1666666667 (13/6)
   negative control, four-dimensional tensor trace: deviation 1.6516 (tends to -1/3)
CLAIM 4: FAIL - tests of Theorem B: constant term of the large cut-off expansion equals the massless value, and the renormalized polarization with cut lines tends to 97/36 with error of order 1/(rho^2 p^2) (floating point, the all-order statement and the C^X and OPE corollary rest on proof.md)
   lift by D/4 instead of 1: finite one-loop difference -r/2, independent of the scale L; negative control, lift by (D-2)/2: -r, different
CLAIM 5: PASS - one-loop example of Theorem C: two D-dimensional lifts of one operator differ by a finite scale-independent multiple (exact, the general statement rests on proof.md)
ALL CLAIMS FAIL, 27 s, Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1

real	0m26.967s
user	0m26.835s
sys	0m0.123s
````

### TOOL CALL Bash  2026-12-29T01:56:06

````
command:
cd /WORK/PC-8100049; python3 - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace("def bubble(xs,trace=None):","def bubble(xs,norm=None):").replace("glu,gho=dimtrace(trace); mg=moments((glu+gho)/L2,1/(D-1))","glu,gho=dimtrace(); mg=moments((glu+gho)/L2,1/(D-1) if norm is None else norm)")
s=s.replace("ctrl=bubble((400.,),4)[0][1]-97/36","ctrl=bubble((400.,),sp.Rational(1,3))[0][1]-97/36-dv[2]")
s=s.replace('info(f"negative control, four-dimensional tensor trace: deviation {ctrl:.4f} (tends to -1/3)")','info(f"negative control, projector normalized by 1/3 instead of 1/(D-1): finite part shifts by {ctrl:.6f} (-13/9 expected), so the test sees order-e tensor algebra")')
s=s.replace("abs(ctrl+1/3)<0.05","abs(ctrl+13/9)<1e-6")
s=s.replace("polarization with cut lines: ","polarization with cut lines (gluon loop plus ghost loop, the seagull adds a multiple of 1/(rho^2 p^2) and is left out): ")
open(p,'w').write(s)
E
cd out; timeout 100 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n "CLAIM\|control\|times" check_output.txt | cut -c1-230; echo "- $(date -u '+%F %H:%M') UTC. Checker assembled. Source list rules transcribed for SU(2): vertices, lines and ghost loops with two and three legs equal the standard rules. The four-leg ghost loop took too long and is not claimed. Expansion lemma tested on a two-loop pinned graph. A first negative control for the tensor trace had a wrong expected value and was replaced." >> log.md; date -u

description:
Fix the negative control and rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-29T01:56:33

````
exit 0
2:   negative control, tensor trace without the 2(z-m) term: smallest deviation 0.15
3:CLAIM 1: PASS - the source closure rule in sectors m=0..3 gives the D-dimensional Gaussian integral, scalar and traced tensor, at noninteger D (numerical, 30 digits, proof in Lemma 1)
7:   negative control, ghost vertex with the wrong sign: three legs 0 of 2 agree (two legs cannot see it: 2 of 2)
8:CLAIM 2: PASS - the transcribed source rules (SU(2), exact rationals) equal the Landau-gauge Yang-Mills and ghost Feynman rules with weight exp(-S), including the ghost loop sign
13:   negative control, no subdivergence counterterm: 1/e coefficient off by 0.128
14:CLAIM 3: PASS - two-loop ghost counterterm: nested graphs with the cut-off source lines have the same MS-bar poles as massless lines, total 95/96 and -35/32 (floating point check of Theorem A at two loops, the all-order stateme
17:   deviation times rho^2 p^2: -6.4347, -6.1097, -6.0275 ; pole 2.1666666667 (13/6)
18:   negative control, projector normalized by 1/3 instead of 1/(D-1): finite part shifts by -1.444444 (-13/9 expected), so the test sees order-e tensor algebra
19:CLAIM 4: PASS - tests of Theorem B: constant term of the large cut-off expansion equals the massless value, and the renormalized polarization with cut lines tends to 97/36 with error of order 1/(rho^2 p^2) (floating point, the 
20:   lift by D/4 instead of 1: finite one-loop difference -r/2, independent of the scale L; negative control, lift by (D-2)/2: -r, different
21:CLAIM 5: PASS - one-loop example of Theorem C: two D-dimensional lifts of one operator differ by a finite scale-independent multiple (exact, the general statement rests on proof.md)
22:ALL CLAIMS PASS, 26 s, Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1
Tue Dec 29 01:56:33 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:56:42

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; c(){ sed -n "$2p" $1 | grep -v '^import\|^open\|^set_option\|^$' | cut -c1-230; echo "------ $1"; }; grep -rn "structure Trail\|def Trail\|abbrev Trail" YM $N --include=*.lean | cut -c1-260; grep -rn "def hikeP\|abbrev hikeP\|def vamp\|abbrev vamp\|def plow\|abbrev plow\|def toll\|abbrev toll\|abbrev Live\|def Live\|structure Live\|def dotty\|abbrev dotty\|def Home\b\|abbrev Home\b\|def Wind\|abbrev Wind\|abbrev Pact\|def Pact\|def blast\|def swamp\|abbrev swamp\|abbrev blast" YM $N --include=*.lean | cut -c1-280; c YM/MS/Graphical/DeepClusters.lean 1,60; c YM/MS/Graphical/IntegratePins.lean 1,50; c YM/MS/Graphical/Panels.lean 1,31; c YM/MS/Graphical/PricePin.lean 1,14; c YM/MS/Graphical/Registered.lean 1,60

description:
Recheck source definitions used in the proof
````

### TOOL RESULT  2026-12-29T01:56:42

````
YM/MS/Hem/Goal.lean:25:structure Trail (F J:Mob G)(a:ℂ): Prop where
YM/MS/Alps/Sierra.lean:17:abbrev Trail0 (t:ℝ) := (Town0 t).Elem -- syntax .Elem?
YangMills/WilsonProof/NativeSupport/YM/MS/Heat/Health.lean:18:def Trail (l: tagSmooth E A P): Prop:= ∀ i∈l, ContDiff ℝ ∞ i.2
YM/AllOrder/Ink/Twine.lean:13:def toll {x y:Slip (Point α)} (i:LeafIdx x)(j:LeafIdx y)(w:Cover):= (knot x i).1 + w - (knot y j).1
YM/AllOrder/Floe/Lucent.lean:25:abbrev tollN (u:ℝ):ℝ:= (1/(u/2))/(u/4)*‖earth (step 0 : Track)‖^2
YM/MS/Hem/Foundation.lean:38:def Home (F:Mob G)(h:ℕ): Prop:= ∀ t:ℝ, plow (-(h:ℂ)) t F=F
YM/MS/Hem/Choose.lean:4:def toll (z:ℂ)(ℓ:ℕ): ℂ:= -(2:ℂ)*z*ℓ
YM/MS/Hem/Choose.lean:5:def vamp (z:ℂ)(h ℓ:ℕ): ℂ:= -(h:ℂ)+toll z ℓ
YM/MS/Vista/Ship.lean:13:abbrev Window (p:Bool)(A B:I→Cover)(μ:I→Measure QP)(K:I→Latch.Edge G)(F H:I→Law G)(i:I): Law G:= PairV p (μ i) (A i) ( B i ) ( K i ) (F i) ( H i )
YM/MS/Pearl/Broach.lean:18:def hikeP (x:ℂ)(h ℓ:ℕ)(y t:ℝ)(f:Mob G): Mob G:= weight x ℓ y • plow (vamp x h ℓ) t f
YM/MS/Shine/Perch.lean:7:abbrev dotty := 𝓝[≠] (0:ℂ)
YM/MS/Shine/Heart.lean:12:abbrev Live (f:ℂ→Mob G): Prop:=∃ H:Mob G, Lift f H
YM/MS/ScaleForest/Frontier.lean:71:def WindowIR (F:Curtain G I) (m:ℕ) (z:ℂ) (i:I):= limUnder atTop fun s:ℝ=> F z s i m []
YM/MS/Dial/Loom.lean:16:def Window (w:W)(p d:W→ QP): QP:= open Classical in if Clamp p d then d w else p w
YM/MS/Alps/Easy.lean:14:def plow (a:ℂ)(t:ℝ)(F:Mob G): Mob G := fun _ l=> amount (a+(mass l:ℂ)) t * F _ (sr t l)
YM/MS/Alps/Mountain.lean:14:def plower (a:ℂ)(t:ℝ): Signal.MH (Mob G):= {
YM/MS/Train/Hosts.lean:22:abbrev Pact (F X:Flats G): Prop:=∀ i, Spotty (F i) (X i)
YM/MS/Train/Lark.lean:19:def blast (n:ℕ)(M:MH (Coat G)): MH (Flats G):= Finsupp.lsum ℂ fun i:ℕ=> (Finsupp.lsingle (i+n):Coat G→ₗ[ℂ] Flats G).comp M
YM/MS/Train/Profile.lean:14:def swamp (U:Rip G) : MH (Coat G) := tapeL fun i=> feeD i • port i U
YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Perch.lean:23:def Wind (a:I→Mob G)(f:Filter I)(F:Mob G): Prop:=∀ m w, Tendsto (fun i=> a i m w) f (𝓝 (F m w))
noncomputable section
namespace YM.MS.Graphical
variable {n: ℕ} {G: Gauge}
variable {F: Schedule G}
def runCloses (y : ℝ) (F : Schedule G) (n : ℕ) := (integratePins ∘ closeAt y)^[n] (integratePins F)
def pinTower (y : ℝ) (F : Schedule G) (n : ℕ) := ∑ i∈ Finset.range (n+1), runCloses y F i
end YM.MS.Graphical
------ YM/MS/Graphical/DeepClusters.lean
noncomputable section
namespace YM.MS.Graphical
variable {G : Gauge}
/-- Integrate the scale force for a genuine multi-pin. No extra subtraction
hidden in this integral. `mend` is the length integral from log time −∞ through upper t
(here verify by UV limit at fixed IR). -/
def integratePins (F : Schedule G) : Schedule G := fun t z=> mend (fun x=> F x z) t
end YM.MS.Graphical
------ YM/MS/Graphical/IntegratePins.lean
/-! Finite parts, infrared limit and assembly of the renormalized graph sum. -/
noncomputable section
namespace YM.MS.Graphical
variable {I : Type} [LinearOrder I] {G : Gauge} {B : Deck G}
def bulkSchedule (G : Gauge) (y : ℝ) (k : ℕ) : Schedule G := fun t=> Parade (Diagram.bulk G k) 4 y t
variable (X : Booked B) (u : I → Label B) (y : ℝ)
def markerPage (X : Booked B) (u : Label B) :=
  Diagram.sectorMark G u.h (Diagram.sectorSeed X u.h u.item)
def singleSchedule (X : Booked B) (u : Label B) (y : ℝ) (k : ℕ) : Schedule G := fun t=>
   Parade (markerPage X u k) u.h y t
def allScale (x : I → Tone.QP) : Population G I := ⟨fun i=>(u i).h, x,y,bulkSchedule G y,fun i=>singleSchedule X (u i) y⟩
def irRemoved (x : I→Tone.QP) (s : Finset I) (k : ℕ): ℂ := limUnder atTop (fun t:ℝ=> regularPart (Population.clusters (allScale X u y x) s k) t 0 [])
def fullGraph (x : I→Tone.QP) := Puff.Mom.bouquet (irRemoved X u y x)
end YM.MS.Graphical
------ YM/MS/Graphical/Panels.lean
noncomputable section
namespace YM.MS.Graphical
variable {t w: ℝ} {m: ℕ} {G: Gauge}
variable {F: Schedule G} {z: ℂ}
/-- Specialize, always **after** collecting the counterterm graphs. Pointwise limit as `z`
tends to zero, throug
[... 674 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:56:44

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; c(){ sed -n "$2p" $1 | grep -v '^import\|^open\|^set_option\|^$' | cut -c1-260; echo "------ $1"; }; c $N/Graphical/Panels.lean 15,111; grep -rn "structure Countered" -A16 YM $N --include=*.lean | cut -c1-240; grep -n "theorem\|lemma" $N/Graphical/DeepClusters.lean $N/Graphical/IntegratePins.lean | cut -c1-260 | head -30

description:
Read the infrared limit theorems and the regularity structure
````

### TOOL RESULT  2026-12-29T01:56:44

````
`bouquet`, the disjoint-subset exponential).
`gauge_cluster` and `screened` prove these are the filed results at finite IR
length (after UV limit, then specialization to 4d, i.e. finite part in a row
where pole has canceled). `collection_limits`, `identification` and
`full_regulation` also send the IR length bound to ∞, scalar closed readings,
again **on the same graphs**. Uses the library estimates for the final IR
limit on the complete filed sum, not requiring limits of arbitrarily split
summands. Formal across all orders. For further conclusions including coupling
and field conversion see e.g. the top-level calibrated gates applications.
-/
noncomputable section
namespace YM.MS.Graphical
variable {I : Type} [LinearOrder I] {G : Gauge} {n k : ℕ} {s : Finset I} {x : I→Tone.QP} {B : Deck G}
variable (X : Booked B) (u : I → Label B) (y : ℝ)
local notation "Z"=> allScale X u y x
local notation "C"=> Population.clusters
omit [LinearOrder I] in
lemma price_room (hx : Injective x) : (Z).Ready where
  bulkOK := fun k=> by
    obtain ⟨ht,h,hP⟩:= Diagram.ambient_bob G k
    exact mark_prices (all0 (clockMoon h)) (clockCap h) 4 ht.toll y
  cost := fun i k=> by
    obtain ⟨ht,h,hP⟩:= Diagram.mark_bob G (h:=(u i).h)
       (fun n=> Diagram.contracts_seed X _ (u i).item n) k
    convert mark_prices (clockMoon h) (clockCap h) _ ht.toll y using 1; swap; · rfl
    simp [allScale, budget, Diagram.rankRoom]; omega
  separated:=hx
theorem gauge_cluster (T : MS_Data G X) (hx : Injective x) : Vane.DOrd X (Tide.frameF Unit y) T u (fun i _=>x i)
    (physicalGroups (C (Z))) := by
  obtain h:= Population.groups (price_room X u y hx)
  unfold Vane.DOrd; rw [show approach (Tide.frameF Unit y) T=at4 ∘ (Z).bulk from ?_,
        show rowM (Tide.frameF Unit y) T ∘ u=(fun i=> at4 ∘ (Z).single i) from ?_]; exact h
  swap
  · -- bulk schedule
    funext k i t
    have hh:= (prom ((Diagram.income_bulk T).2 k) 4 t y)
    exact Eq.symm (congr_fun (fromLimit (t:=t) (bulkSchedule G y k) (Lift.congr
      (Outlook.live0 (Dock.gang (T.bulkOK k)).dost) hh.symm)) 0)
  funext j k i t
  have hh:= prom ((Diagram.income_mark T (u j).h (u j).item).2 k) (u j).h t y
  exact Eq.symm (congr_fun (fromLimit (t:=t) (singleSchedule X (u j) y k)
      (Lift.congr (Outlook.live0 (Dock.gang (T.markOK (u j).h (u j).item k)).dost) hh.symm)) 0)
theorem screened (T : MS_Data G X) (hx : Injective x) : ∀ t:ℝ,
    Lift ((C (Z)) s k t) (regularPart ((C (Z)) s k) t) ∧
    regularPart ((C (Z)) s k) t 0 = Dial.spine T u y x s k () t := by
  obtain hp:= perfect (gauge_cluster X u y T hx) (Dial.pin T u y hx); intro t; refine ⟨(formed (s:=s) (price_room X u y hx)).limit _,?_⟩; rw [← hp]; rfl
omit [LinearOrder I] in
lemma fixed_room (x : I→Tone.QP) (hx : Injective x) (y : ℝ) : Mesh (Tide.frameF Unit y) (fun p (_:Unit)=>x p) := by
    intro i j hi; have he:0<‖x i-x j‖:= norm_pos_iff.mpr (sub_ne_zero.mpr (hx.ne hi)); refine ⟨⟨_,he,fun i=>?_⟩,⟨_,he,fun i=>?_⟩⟩ <;> simp [roots]
lemma collection_limits (T : MS_Data G X) (hx : Injective x) (s : Finset I) (k : ℕ) :
    Tendsto (fun t=> regularPart ((C (Z)) s k) t 0 []) atTop (𝓝 (Dial.book T u y x s k)):= by
  simp_rw [show ∀ t, regularPart _ t 0 = _ from (fun t:ℝ=> (screened X u y T (k:=k) (s:=s) hx t).2)]
  obtain hX | hV:= s.eq_empty_or_nonempty;
  · subst s; obtain he:= (Dial.pin T u y hx).1
    unfold Dial.book Vane.blade; rw [he]; exact (Fleet.allow_zero (I:=Unit) (G:=G) ()).1
  exact (Dial.reports u (fixed_room _ hx y) (Dial.pin T u y hx) hV k).1 ()
theorem identification (T : MS_Data G X) (hx : Injective x) : irRemoved X u y x = Dial.book T u y x ∧
    fullGraph X u y x = Dial.tour T u y x := by
  obtain he : irRemoved X u y x = Dial.book T u y x := funext fun i=>funext fun k=> (collection_limits X u y T hx i k).limUnder_eq
  exact ⟨he,congr_arg Puff.Mom.bouquet he⟩
-- no switching IR length across graphs necessary, even in the unconnected reading
theorem full_regulation (T : MS_Data G X) (hx : Injective x) :
    Tendsto (fun t=> Puff.Mom.bouquet 
[... 5257 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:56:52

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; sed -n 15,45p YM/MS/Hem/Goal.lean | cut -c1-240; grep -rn "abbrev ClockD\|structure Clock\|def ClockD\|structure Moony\|abbrev Moony\|def Moony\|abbrev kPrice\|def kPrice\|def fell\|abbrev fell\|structure Fine\|def altitude\|abbrev altitude\|abbrev clockMoon\|structure Moon" YM $N --include=*.lean | cut -c1-300; f=$(grep -rln "structure Clock" YM $N --include=*.lean | head -1); [ -n "$f" ] && grep -n "structure Clock" -A14 $f | cut -c1-240; date -u

description:
Check smoothness fields of the source pages
````

### TOOL RESULT  2026-12-29T01:56:52

````
lemma frame_time (p:ℝ): plow x p (progress n x W)=mend (fun s=>wood n x s W) p:= by
    funext m l; change Alps.amount _ p * (∫ t in Iic (0:ℝ), wood n x t W m (sr p l))=_; rw [← integral_const_mul]; change (∫ t in Iic (0:ℝ), plow x p (wood n x t W) m l)=_ ; simp_rw [word]; unfold mend; obtain he:= (measurePreserv
lemma frame_lim : Wind (fun t=> plow x t (progress n x W)) atBot 0:= by
    intro m l; simp_rw [frame_time]; exact tendsto_integral_Iic_zero tendsto_id -- check start
lemma frame_inv (h:kPrice W)(hp:0<x.re+n)(s:ℝ) : speed (fun t=> plow x t (progress n x W)) (wood n x s W) s:= by
    intro m l; let F(t:ℝ):=wood n x t W m l; simp_rw [frame_time,mend]; obtain hz:Continuous F:= sturdy_wood h l; have hv := frame h hp;
    let H (t:ℝ):= ∫ x in Iic t,F x; change HasDerivAt H (F s) s; rw [show H=(fun t=> (∫ x in (0:ℝ)..t, F x)+ H 0) from funext (fun i=> sub_eq_iff_eq_add.mp (intervalIntegral.integral_Iic_sub_Iic (hv 0 m l) (hv i m l)))]; exact ( int
lemma senior_c (h:kPrice W)(s:ℝ) : speed (fun t=> plow x t (Tad W n)) ((x+n) • (plow x s (Tad W n))) s:= by
    intro m l; simp_rw [move_tad h]; convert (amountD (x+n) s).mul_const (Tad W n m l) using 1; rfl; rfl; exact mul_assoc (x+n) (amount (x+n) s) (Tad W n m l) |>.symm
-- package ODE
structure Trail (F J:Mob G)(a:ℂ): Prop where
   derive s: speed (fun s=> plow a s F) ( plow a s J) s
-- ∆ phase later
namespace Trail
variable {L R T: Mob G}
lemma plus (h:Trail W S x)(hv:Trail L R x): Trail (W+L) (S+R) x:= by constructor; intro i; simp_rw [← cert,map_add]; exact speed_add (h.derive i) (hv.derive i)
lemma smul (h:Trail W S x)(q:ℂ): Trail (q • W) (q • S) x:= by constructor; intro t; simp_rw [← cert,map_smul]; exact speed_mul (h.derive t) q
lemma zero : Trail (0:Mob G) 0 x:= by constructor; intro s; simp_rw [← cert,map_zero]; exact fun _ _=> hasDerivAt_const _ _ -- check
lemma prog_p (h:kPrice W)(hp:0<x.re+n): Trail (progress n x W) (Hem.clear n W) x:= ⟨ frame_inv h hp ⟩
lemma u_pose (h:kPrice W): Trail (Tad W n) ((x+n) • Tad W n) x := ⟨fun s=> by rw [← cert,map_smul]; exact senior_c h s⟩
end Trail
end YM.MS.Hem.Mell
YM/AllOrder/Catch/Line.lean:8:structure Clock (X:Type*) where
YM/MS/Shine/Mud.lean:11:def altitude (n:ℕ)(f:ℂ→Mob G): Prop:= Live (paid n f)
YM/MS/Rock/Fell.lean:13:def fell (z:UScale I)(a:I→ℝ)(f:I→Mob G): Prop:= ∀ m (E:Type)[NormedAddCommGroup E][NormedSpace ℝ E][FiniteDimensional ℝ E], ∀ w:Wire (Cfield G m) E (SectorP m), veg z (fun i=>fieldVal (f i m) w) a
YM/MS/Rock/StarRy.lean:17:abbrev kPrice (F:Mob G): Prop:= fell 0 (fun _:Unit=> 1) (fun _=>F)
YM/MS/Dock/Hearth.lean:18:abbrev ClockD (b:Bool)(i r:ℤ)(F:Flats G): Prop:= SeedP (Cap0 (G:=G) b i r) F
YM/MS/Train/Music.lean:13:structure Fine (b:Bool) (i:ℤ) (F:Coat G): Prop where
YM/MS/Train/Dais.lean:38:abbrev Moony (b:Bool)(X: Flats G) := SeedP (Sun b) X
8:structure Clock (X:Type*) where
9- rail : Filter X
10- cost : X→ℝ
11- drive : Tendsto cost rail atTop
12-namespace Clock
13-variable {X Y α:Type*}{V:X→Type*} (S:Clock X){U:Clock Y} {f g:X→ℝ}{a b c:ℝ}
14-local notation "Z"=>S.rail
15-local notation "h"=>S.cost
16-def Meter (f:X→ℝ) (a:ℝ): Prop:= ∀ b>a,∀ᶠ i in Z, |f i| ≤ (S.cost i)^b
17-local notation "H"=> S.Meter
18-lemma pos : ∀ᶠ i in Z, 1 ≤ S.cost i:= S.drive.eventually_ge_atTop _
19-lemma positive : ∀ᶠ i in Z, 0<S.cost i:= (pos S).mono fun i hi=> zero_lt_one.trans_le hi
20-lemma slack (h0:a<b) (c:ℝ): ∀ᶠ i in S.rail, c*(S.cost i)^a< (S.cost i)^b:= by
21- filter_upwards [((tendsto_rpow_atTop (sub_pos.mpr h0)).comp S.drive).eventually_gt_atTop c,S.positive] with i hi hI
22- change c<(S.cost i)^(b-a) at hi; rwa [Real.rpow_sub hI, lt_div_iff₀ (Real.rpow_pos_of_pos hI _)] at hi
Tue Dec 29 01:56:52 UTC 2026
````

### TOOL CALL Bash  2026-12-29T01:58:27

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; sed -n 60,140p YM/MS/ScaleForest/Glue.lean | cut -c1-200; grep -rn "def yeast\|abbrev yeast\|def innerTrace\|def wing\|abbrev wing\|def ray\b\|abbrev ray\b\|abbrev Px\|def Px\|def carpet\|abbrev carpet\|def pruning\|abbrev pruning\|abbrev SectorP\|def SectorP\|def chop\|abbrev chop\|def onRay\|def port\b\|abbrev port\b" YM $N --include=*.lean | cut -c1-330

description:
Read the extra-dimensional trace definitions
````

### TOOL RESULT  2026-12-29T01:58:27

````
(2 * K m i j q) * (cross (parity j) (degree (field parity) l) * F m ((i,q)::l)) * H m ((j,-q)::r))

/-- Actual dimension trace at supplied loop momentum in the test sector.
`yeast` is in `Arts/Tall`: sum a pair of vector legs in a new dimension,
accounted at *dimension parameter* `z`, not at the test sector's dimension. -/
def innerTrace (K : Rip G) (F : Mob G) (z : ℂ) (q : SectorP m) (w : Legs (Shore G m)) : ℂ :=
  (∑ i, ∑ j, K m i j q * F m ((i,q)::(j,-q)::w)) +
    (2*(z-m)) * yeast K F q w

/-- For evaluating the split integral on an external list, put the extra
radial variable in one new test axis. Keep the whole external ray to
parameterize the differentiations in `pruning`. -/
def loopCarpet (K : Rip G) (F : Mob G) (z : ℂ) (w : Legs (Shore G m)) (p : ℝ × ℝ) : ℂ :=
  ∫ q : SectorP m,
    innerTrace K F z (slideA (Nat.lt_succ_self m) (q,p.1)) (Arts.lift (Nat.le_succ m) (sail (ray w) p.2))
    ∂(Px m)

/-- Last edge closes a loop. Integrate the primary projection with radial
weight `r^(2*z+1)` and the m+1 chopping derivatives (`Arc.restore`, namely
`1/r * d/dr` with smooth extension to zero). -/
def closeG (K : Rip G) (z : ℂ) (y : ℝ) (F : Mob G) : Mob G :=
  fun m w => tenorK z y • (gage m • ∫ r : ℝ,
    (r:ℂ) ^ (2*z+1) * pruning (m+1) (loopCarpet K F z w) (r,1) ∂μhalf)

theorem bridgeG_eq (hu : reverseF K) (F H : Mob G) : bridgeG K F H = arbor K F H := by
  funext m w
  unfold bridgeG arbor tree
  exact scatter_congr _ w _ _ fun _ _ _ => Eq.symm (convertR (hu m))

theorem innerTrace_eq (K : Rip G) (F : Mob G) (z : ℂ) (q : SectorP m) (w : Legs (Shore G m)) :
    innerTrace K F z q w = Wtr z K F q w := by rw [Wtr,Pi.add_apply,Pi.smul_apply,at_trc]; rfl

theorem loopCarpet_eq (K : Rip G) (F : Mob G) (z : ℂ) (w : Legs (Shore G m)) :
    loopCarpet K F z w = carpet (Px m) (wing z K F (ray w)) := by
  funext p
  unfold loopCarpet carpet
  simp_rw [innerTrace_eq]
  rfl

theorem closeG_eq (K : Rip G) (F : Mob G) (z : ℂ) (y : ℝ) : closeG K z y F = tenorK z y • ocean z K F := by
  funext m w
  rw [closeG,loopCarpet_eq]; rfl

theorem loopCarpet_integrable (hK : rPrice K) (hF : kPrice F) (z : ℂ) (w : Legs (Shore G m)) (p : ℝ × ℝ) :
    Integrable (fun q : SectorP m =>
      innerTrace K F z (slideA (Nat.lt_succ_self m) (q,p.1)) (Arts.lift (Nat.le_succ m) (sail (ray w) p.2)))
      (Px m) := by
  simp_rw [innerTrace_eq]
  exact (Arc.Q.Gmajor (Px m) (exact_test hF hK (ray w) z) ()).values p

/-- Prices and convergence of all the operations in closing the loop. -/
theorem loop_converges (hK : Knot b K) (hF : Form0 b F) (hz : z ∈ Town) (w : Legs (Shore G m)) :
    (∀ p : ℝ × ℝ, Integrable (fun q : SectorP m =>
      innerTrace K F z (slideA (Nat.lt_succ_self m) (q,p.1)) (Arts.lift (Nat.le_succ m) (sail (ray w) p.2)))
      (Px m)) ∧
    (∀ j, Ultra (pruning j (loopCarpet K F z w)) ∧ Reflect (pruning j (loopCarpet K F z w)) ∧
      ∀ p : ℝ × ℝ, IntervalIntegrable (fun t : ℝ => Arc.d (Arc.d (pruning j (loopCarpet K F z w)))
        (t*p.1,p.2)) MeasureTheory.volume 0 1) ∧
    Integrable (fun r : ℝ => (r:ℂ)^(2*z+1) * pruning (m+1) (loopCarpet K F z w) (r,1)) μhalf := by
  refine ⟨loopCarpet_integrable hK.price hF.price z w,?_⟩
  rw [loopCarpet_eq]
  let g := carpet (Px m) (wing z K F (ray w))
  have ht : Ultra g := carpet_test hF.price hK.price _ z
  have hv : Reflect g := mirror_r (Px m) (wing_mirror hF.token hK.token z _)
  refine ⟨fun j => ⟨(pruned ht (fun _ => hv) j).1,(pruned ht (fun _ => hv) j).2 (), fun p => ?_ ⟩,
    meets ((pruned ht (fun _ => hv) _).1) hz 1⟩
  exact ((fresh (fresh ((pruned ht (fun _ => hv) j).1.smooth ()))).continuous.comp
    (show Continuous (fun t : ℝ => (t*p.1,p.2)) by fun_prop)).intervalIntegrable 0 1

theorem feeD_pitch (m : ℕ) : feeD m * (pitch m : ℝ) = (↑(((2*π)^ (4 + 2*m))⁻¹) : ℂ) := by
  have ht : 0 < 2 * π := by positivity
  have h : 0 < π := Real.pi_pos
  have he := Nat.factorial_ne_zero m
  unfold feeD room Arc.pitch
  rw [Complex.Gamma_nat_eq_factorial, Complex.exp_nat_mul, ← Complex.ofReal_exp,
    
[... 2085 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T01:58:30

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS; for w in "def yeast" "def innerTrace" "def wing" "def carpet" "def pruning" "def Px\|abbrev Px"; do f=$(grep -rl "$w" YM --include=*.lean | head -1); echo "== $f"; grep -n "$w" -B3 -A9 $f | cut -c1-230; done; grep -n "closeG_integer" -B6 -A14 $N/ScaleForest/*.lean | cut -c1-220 | head -50; ls $N/ScaleForest | head -60; cat $(find . -name PolarView.lean | head -1) | sed -n 1,50p | cut -c1-220

description:
Read trace helper definitions and the polar view theorem
````

### TOOL RESULT  2026-12-29T01:58:30

````
== YM/MS/Arts/Tall.lean
10-variable {G:Gauge} {m:ℕ} {F:Mob G} {U:Rip G}
11-variable {s t:Bool} {c d:G.ColorIndex} {x:SectorP m} {l: Legs (Shore G m)}
12-def token (U:Rip G)(F:Mob G)(s t:Bool)(c d:G.ColorIndex)(x:SectorP m)(l:Legs (Shore G m)): ℂ:= fleck (Nat.le_succ m) U F (step (Nat.lt_succ_self m)) (step (Nat.lt_succ_self m)) s t c d x l
13:def yeast (U:Rip G)(F:Mob G)(x:SectorP m)(l:Legs (Shore G m)): ℂ:= ∑ s:Bool,∑ c:G.ColorIndex,∑ t:Bool,∑ d:G.ColorIndex,token U F s t c d x l
14-def Wtr (z:ℂ)(U:Rip G)(F: Mob G)(x:SectorP m): Rack G m:= trc (U m) x (F m)+(2*(z-m)) • yeast U F x -- check scalar parse
15-end YM.MS.Arts
== YM/MS/ScaleForest/Glue.lean
62-/-- Actual dimension trace at supplied loop momentum in the test sector.
63-`yeast` is in `Arts/Tall`: sum a pair of vector legs in a new dimension,
64-accounted at *dimension parameter* `z`, not at the test sector's dimension. -/
65:def innerTrace (K : Rip G) (F : Mob G) (z : ℂ) (q : SectorP m) (w : Legs (Shore G m)) : ℂ :=
66-  (∑ i, ∑ j, K m i j q * F m ((i,q)::(j,-q)::w)) +
67-    (2*(z-m)) * yeast K F q w
68-
69-/-- For evaluating the split integral on an external list, put the extra
70-radial variable in one new test axis. Keep the whole external ray to
71-parameterize the differentiations in `pruning`. -/
72-def loopCarpet (K : Rip G) (F : Mob G) (z : ℂ) (w : Legs (Shore G m)) (p : ℝ × ℝ) : ℂ :=
73-  ∫ q : SectorP m,
74-    innerTrace K F z (slideA (Nat.lt_succ_self m) (q,p.1)) (Arts.lift (Nat.le_succ m) (sail (ray w) p.2))
== YM/MS/Rock/Stone.lean
11-
12-namespace Path
13-def slideA (h:m<n): SectorP m×ℝ→L[ℝ] SectorP n:= Left h.le ∘L ContinuousLinearMap.fst ℝ _ _+ (ContinuousLinearMap.snd ℝ (SectorP m) ℝ).smulRight (spray (hatch h))
14:def wing (z:ℂ)(U: Rip G)(F:Mob G)(W:Touch G m E) : (SectorP m×ℝ)×E→ℂ:= fun p=> Wtr z U F (slideA (Nat.lt_succ_self m) p.1) (Arts.lift (Nat.le_succ m) (sail W p.2))
15-def Px (m:ℕ): Measure (SectorP m):= volume
16-end Path
17-end YM.MS.Rock
== YM/MS/Arc/Pumps.lean
10--- differs from actual dr by β = π^z /Γ(z+1) times measure factor. n-dim ordinary outputs then β.
11-def gage (m:ℕ): ℝ:= π⁻¹^m *2*(-(2:ℝ)⁻¹)^(m+1)
12-variable [MeasurableSpace G] [BorelSpace G] [FiniteDimensional ℝ G] (μ:Measure G) [μ.IsAddHaarMeasure]
13:def carpet (μ:Measure G)(f:(G×ℝ)×E→ F): Tree E F:= fun p=> ∫ x,f ((x,p.1),p.2) ∂μ
14-end YM.MS.Arc
== YM/MS/Arc/R1.lean
6-open Function Filter Set Finset MeasureTheory Real
7-open scoped Topology Interval
8-variable {E F: Type} [NormedAddCommGroup E] [NormedSpace ℝ E] [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F]
9:def pruning (b:ℕ) (f:Tree E F): Tree E F:= chop^[b] f
10-end YM.MS.Arc
== YM/MS/Rock/Stone.lean
12-namespace Path
13-def slideA (h:m<n): SectorP m×ℝ→L[ℝ] SectorP n:= Left h.le ∘L ContinuousLinearMap.fst ℝ _ _+ (ContinuousLinearMap.snd ℝ (SectorP m) ℝ).smulRight (spray (hatch h))
14-def wing (z:ℂ)(U: Rip G)(F:Mob G)(W:Touch G m E) : (SectorP m×ℝ)×E→ℂ:= fun p=> Wtr z U F (slideA (Nat.lt_succ_self m) p.1) (Arts.lift (Nat.le_succ m) (sail W p.2))
15:def Px (m:ℕ): Measure (SectorP m):= volume
16-end Path
17-end YM.MS.Rock
grep: YangMills/WilsonProof/NativeSupport/YM/MS/ScaleForest/*.lean: No such file or directory
ls: cannot access 'YangMills/WilsonProof/NativeSupport/YM/MS/ScaleForest': No such file or directory
````

### TOOL CALL Bash  2026-12-29T02:01:14

````
command:
cd /WORK/PC-8100049; cat > out/proof.md <<'E'
# The submitted perturbative Yang-Mills reference is conventional Landau-gauge MS-bar

Problem PC-141, block YM-D8. All file names below refer to the pinned Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`. "The assessment" is `november-matching-assessment.tex` in `yang-mills-group/submissions`, commit `923ac56b962c3981c9068f0b47ef47eb6ae3e9d7`.

## 0. Statement

Let G be an admitted (compact, simple) gauge group. Write D = 4 + 2z = 4 - 2e. Let n be the order in the coupling g.

**Theorem A (counterterms and amputated kernels).** At every order n the bulk counterterms of the source (`bulkCT`) are the MS-bar counterterms of massless Landau-gauge Yang-Mills theory in D dimensions, and for every operator label the mark counterterms of the source (`sectorCT`) are the MS-bar counterterms of the insertion of that operator, taken with the same D-dimensional representative. For Euclidean momenta p in R^4 with no vanishing proper partial sum, the renormalized source kernel at infrared length rho converges for rho to infinity to the conventional renormalized massless amputated connected kernel. For every eta > 0 the error is O(rho^(-2+eta)).

**Theorem B (correlations).** For every finite set S of insertions at distinct points x_i in R^4, all operator labels and every order n, the submitted coefficient `irRemoved` (first z to 0 at finite rho, then rho to infinity) equals the conventional renormalized coefficient (first the massless D-dimensional integral, then z to 0). For at least two insertions the error at finite rho is O(rho^(-1+eta)) for every eta > 0, locally uniformly in the separated points and with all derivatives in the points. The same equality holds for the assembled moments `fullGraph`, that is for `graphCorrelation`.

**Corollary.** For each admitted gauge group, every fixed order, arity, finite input list, OPE output cutoff and separated shape, the submitted scheme-X coefficients C^X_{n,k} and the submitted OPE coefficients equal those computed from conventional Landau-gauge MS-bar with the same conversion into scheme X.

**Theorem C (evanescent freedom of the operator basis).** Let two D-dimensional representatives of one operator of dimension h agree at D = 4. Their MS-bar insertions differ by a finite combination, with constant coefficients of positive order in g, of the MS-bar insertions of the local monomials of dimension h. The coefficients do not depend on the momenta, the points, the infrared length or the renormalization mass.

What is used from the source is listed in Section 1. These are definitions and theorems that were read in the pinned repository. They were not recompiled here. Contact terms (coinciding points) are not covered. Section 11 lists the limits of the result.

## 1. The source objects

Kernels are functions of a list of legs (field component, colour, momentum). They are the coefficients of the logarithm of the density, with weight exp(-S). Fields are the gauge field A (mass 1), the ghost c (mass 1), the source K of the gauge field (mass 2) and the source of the ghost (mass 2). In Landau gauge K carries minus the derivative of the antighost. The mass of a list is the sum of the masses of its legs. A page l is a kernel with l explicit loop integrations.

**(S1) Lines.** `Tail` in `Swirl/LandLine.lean`: the gluon line is P_ij(k)/k^4 with P = k^2 delta - k k, and the line between c and K_j is i k_j/k^2. The line at infrared length rho is C_rho(k) = (1 - H(rho^2 k^2)) Tail(k), H(u) = (1+u) exp(-u). This is `Fuel` without its factor 1/2, and `swing` proves that its rho-derivative is `L0` (with the same factor). Since the integral of a exp(-a k^2) over a in [0,T] equals (1 - H(T k^2))/k^4,

    C_rho(k) = int_0^{rho^2} a N(k) exp(-a k^2) da,   N = P_ij(k)  or  N = i k^2 k_j .      (1.1)

The shell is C'_rho = d C_rho / d log rho = 2 rho^4 N(k) exp(-rho^2 k^2). Both vanish at k = 0.

**(S2) Vertices.** `Motif/Receipt.lean`: the interaction is g B_1 + g^2 B_2 with the cubic and quartic parts of -F^2/4 and the source terms K_i [A_i, c] and the source of c. The source of the ghost has no line.

**(S3) Bridge and closure.** `bridgeG` joins two kernels by one line with momentum fixed by conservation. `closeG` contracts two legs of one kernel. In test sector m the plane R^(4+2m) is integrated, and the loop momentum gets one extra radial component r in a new axis. The index trace runs over the axes of sector m+1 plus 2(z-m-1) times the value in one more axis. The radial integral is

    tenorK(z,y) gage(m) int_0^inf r^(2z+1) ((1/r) d/dr)^(m+1) f(r) dr,                      (1.2)

    gage(m) = 2 pi^(-m) (-1/2)^(m+1),
    tenorK(z,y) = exp(-2zy) (2 pi)^(-4) exp(z(log pi - 2 log 2pi)) / Gamma(z+1).

Every explicit loop has the factor exp(-2zy) with y = log mu + (gamma_E - log 4pi)/2. This is (mu^2 exp(gamma_E)/(4 pi))^e, the usual MS-bar factor.

**(S4) Bulk and mark flow.** `preparation` and `contracted` in `Graphical/Leading.lean` prove `leader` and `comet` for the actual graph sums. By the structure `Joint` in `Dock/Earn.lean` this means the following, for z in a punctured neighbourhood of 0. Let X_n be the order-n bulk kernel at infrared length rho. Page l of X_n is rho^(mass - 4 - 2zl) X_{n,l}(rho k). Then

    d X_n / d log rho = Close(X_n) + (1/2) sum_{a+b=n, a,b<n} Bridge(X_a, X_b),   X_0 = 0,   (1.3)

with the shell C'_rho in both operations, and Close raises the page by one. For a mark of dimension h, page l is rho^(mass - h - 2zl) Y_{n,l}(rho k) and

    d Y_n / d log rho = Close(Y_n) + sum_{a+b=n, b<n} Bridge(X_a, Y_b).                    (1.4)

Moreover (toll) the sum over the pages has a finite limit for z to 0 at every rho and y. (ice, back) The counterterm P_n is a polynomial in 1/z without constant term, and its coefficients are homogeneous local polynomials in the momenta of degree 4 - mass (h - mass for marks). (sip) For rho to 0 the page 0 in physical units tends to B_n + P_n, where B_n is the bare vertex (the seed a_n for marks). All kernels are smooth with polynomially bounded derivatives (`kPrice`).

**(S5) Several marks.** `joined` in `Graphical/ManyRoot.lean`: for a set S of at least two marks at distinct points, the cluster kernel X_S solves

    d X_{S,n} / d log rho = Close(X_{S,n}) + sum_{m<n} Bridge(X_{n-m}, X_{S,m})
        + sum_{S = S' + S''} sum_{a+b=n} Join(X_{S',a}, X_{S'',b}),                         (1.5)

integrated from rho = 0 with zero start and no further subtraction (`pinTower`, `integratePins`). Join contracts one leg of each factor with the shell, with a D-dimensional integral over the line momentum q and the phase exp(i q (x_{S''} - x_{S'})) up to the sign convention. Single marks are those of (S4).

**(S6) The submitted number.** `irRemoved` is the limit for rho to infinity of the value at z = 0 of X_S without legs. `screened` and `full_regulation` in `Graphical/Panels.lean` prove that both limits exist. `fullGraph` is the exponential formula applied to `irRemoved`, and `graphCorrelation` in `YangMills/PerturbativeMatching/GraphCoefficients.lean` is this number with mu = 1.

**(S7) Determination.** The submitted OPE coefficients are a function of `graphCorrelation` alone (`msbarCoefficients` and `valid_iff_eq_reference` in `Reference.lean`). The conversion into scheme X is a function of the raw coefficients and of the fixed position prescription (`ConversionValid` and `conversionValid_unique` in `MSConversion.lean`).

The comment in `ScaleForest/Glue.lean` says about (1.2): "No claim about doing dimensional regularization some other way." The proof below supplies this comparison.

## 2. The conventional side

**(C1) Rules.** Massless lines Tail(k), the vertices of (S2), one D-dimensional momentum integral per independent loop with the measure factor of (S3), Gaussian integration by

    int d^Dq/(2pi)^D exp(-A q^2 + 2 J q) = (2pi)^(-D) (pi/A)^(D/2) exp(J^2/A)               (2.1)

and its J-derivatives, delta_ii = D. External momenta, polarizations and points are in R^4.

**(C2) Massless graphs.** Write each line as in (1.1) with T = infinity. After the Gaussian integrals a graph is a parametric integral. In general it has no common domain of convergence in z, since ultraviolet and infrared singularities need opposite signs of Re z. The standard definition is due to Speer. The powers of the lines get auxiliary exponents, and the integral is continued analytically in all exponents. It is described in Smirnov, arXiv:1809.04325, Section 3: "even if there is no domain of e where (1) is convergent". In sector variables this gives formulas (4.4) and (4.6) below, and this is the definition used here. Graphs with a line that carries momentum zero identically are zero. Graphs without external scale are zero.

**(C3) Minimal subtraction.** The conventional counterterms are the vertices added at each order that are (i) polynomials in 1/z without constant term, (ii) local, that is polynomials in the momenta, homogeneous of degree 4 - mass (h - mass for the insertion of an operator of dimension h), such that (iii) the sum of all massless graphs of that order is finite for z to 0 at all momenta in R^4 without vanishing proper partial sum (for insertions, without vanishing nonempty partial sum), where in (i)-(iii) tensors are kept in D-dimensional form (valid in every integer dimension). Multiplicative renormalization gives such vertices. If every renormalization constant is 1 plus polynomials in 1/z without constant term, then so is every product, and the coefficients of the renormalized action minus those of the bare action have property (i). Locality and homogeneity are clear, and (iii) is what the constants are chosen for. Section 7 shows that (i)-(iii) have exactly one solution, so no choice is left.

**(C4) Correlations.** The conventional coefficient of a connected product of renormalized operators at distinct points is the limit for z to 0 of the sum of the massless graphs with these operators as external vertices at x_i and no other external legs, with the counterterms of (C3) for the action and for each operator. No subtraction for coinciding points enters.

A convention that places the powers of mu^e differently, by rescaling g, the fields and the operators by powers of exp(zy), multiplies the finite renormalized sum by a factor that tends to 1.

## 3. Closure rule and signs

**Lemma 1.** Let f(q) be a contraction of polynomials in q with exp(-A q^2 + 2 b q), A > 0, b in the plane R^(4+2m), all open indices in the plane. Then for Re z > -1/2 the rule (1.2) gives the D-dimensional Gaussian integral (2.1) with the measure factor exp(-2zy), for every m.

*Proof.* Decompose q = (q', q_perp) with q' in the plane of dimension N = 4+2m. The complement has formal dimension kappa = D - N = 2(z-m). By rotation invariance in the complement, open extra indices are absent, terms odd in q_perp vanish, and after contraction f is a polynomial in the components of q' and in r^2 = q_perp^2, times the exponential. Its value is found by putting q_perp = r u with a unit vector u and by tracing over the plane, the direction u and kappa - 1 = 1 + 2(z-m-1) further directions, which all give the same value. This is the trace in (S3). Let F(r) be the integral over q'. It is a finite sum of c_j r^(2j) exp(-A r^2). For Re z > m partial integration gives

    int_0^inf r^(2z+1) ((1/r) d/dr)^(m+1) F dr = (-2)^(m+1) z(z-1)...(z-m) int_0^inf r^(2z-2m-1) F dr.

The boundary terms vanish because r^(2z-2i) F and its analogues vanish at 0 for i <= m and at infinity. The product is (-2)^(m+1) Gamma(z+1)/Gamma(z-m). Multiplication by gage(m) and tenorK gives

    exp(-2zy) (2 pi)^(-D) * [2 pi^(kappa/2)/Gamma(kappa/2)] int_0^inf r^(kappa-1) F dr.

The bracket is the area of the unit sphere in kappa dimensions, so r^(2j) exp(-A r^2) contributes (pi/A)^(kappa/2) (kappa/2)_j A^(-j). These are the moments of (2.1). For integer kappa >= 1 this is ordinary integration. Both sides are the exponential factors times polynomials in kappa, so the identity of moments holds for Re z > m. Both sides are analytic for Re z > -1/2, since ((1/r) d/dr)^(m+1) F is smooth at r = 0 and decays. Hence the identity holds there. QED

Let Close_z denote this functional. From (1.2), for |Re z| <= 1/4 and every smooth f,

    |Close_z f| <= C_m sup_q (1+|q|)^(8+2m) sum_{|a| <= 2m+2} |d^a f(q)|.                     (3.1)

(((1/r)d/dr)^(m+1) of an even smooth function is bounded by its derivatives up to order 2m+2.) If f(q) = h(rho q), the factor rho^(-4-2z) comes out.

**Lemma 2.** With the bridge and closure signs of the source, the lines (S1) are minus the inverse of the quadratic part of the logarithm of the density, for the gluon on transverse fields and for the pair (K, c), where the quadratic parts are -(1/2) A (q^2 delta - q q) A and K_j d_j c. Hence tree joining and loop closing in the source are Wick contraction for the Landau-gauge weight exp(-S), with the usual sign -1 for a ghost loop.

*Proof.* The bridge of `bridgeTerm` contracts leg i of the first factor F and leg j of the second factor H with the line K_ij(q), where q is the momentum of leg i, and has the sign (-1)^(|j| |F - i|). This is the sign of the operator K_ij d_j d_i applied to the product F H with left derivatives. The sum of both orientations is the operator (1/2) sum K_ij d_j d_i of (S1) with its half. The closure uses the same operator inside one kernel. So the operations are the first and second order parts of one Gaussian contraction operator. A Gaussian contraction with covariance K belongs to the quadratic density Q exactly if contracting Q with Q gives -Q on the fields where K is invertible. For the gluon, -(q^2) P/q^2 composed with P/q^4 P is P, which is -(-P). For the ghost take Q = K_j(-q) i q_j c(q). The left derivative with respect to c gives -K_j i q_j. The sign factor of the bridge is -1, since K remains in the first factor. The line is i q_l/q^2, and the derivative of the second factor with respect to K_l gives i q_l c. The product is K_j i q_j (i q_l)(i q_l)/q^2 c = -K_j i q_j c. This is -Q. The covariant derivative d c + [A, c] and the curvature dA - dA + [A, A] use the same structure constants and the same sign of A (`quill`, `blazeV`), so with K = -d(cbar) the density contains cbar d_j D_j c, the usual ghost term. QED

`verify.py` transcribes these rules for SU(2) in exact arithmetic. It checks the lines, the vertices, and the ghost loops with two and three gluons. The loop with three gluons fails if the sign of the ghost vertex is changed.

## 4. Parametric form and large infrared length

Let Gamma be a connected graph with E lines, built from bare vertices and counterterm vertices (fixed z-dependent factors, set aside here). Two cases occur.

* Case M: external momenta p in R^4 enter at vertices, no proper partial sum vanishes (for one inserted operator the operator vertex takes the momentum -sum p, and no nonempty partial sum vanishes).
* Case P: no external momenta, k >= 2 external vertices at distinct points x_i.

In case P let Gamma* be the graph in which the k external vertices are identified. In case M put Gamma* = Gamma. For a set c of lines let L(c) be the number of loops of c in Gamma*. Let L = L(all lines), T = rho^2, and give every line the parameter a_e in [0,T] by (1.1). The Gaussian integrals give

    I_T = int_{[0,T]^E} prod_e a_e da_e  U^(-D/2) R(a) exp(-S(a)),                          (4.1)

up to the constant (4 pi)^(-LD/2) and measure factors. Here U is the sum over spanning trees of Gamma* of the product of a_e over the lines outside the tree. R is polynomial in the external data and D, with coefficients that are polynomials in a divided by powers of U. The exponent is

    case M:  S(a) = min { sum_e a_e |k_e|^2 : flows k with the given external momenta },
    case P:  S(a) = (1/4) min { sum_e |f_v - f_w|^2/a_e : f : vertices -> R^4, f(x-vertex i) = x_i }.

Both follow by completing the square in (2.1). In case P one integrates the line momenta with the phases exp(i k_e (f_v-f_w)), which is the same as convolving Gaussians in position space, and the exponent does not see the extra dimensions because the points lie in R^4.

**Sectors.** Fix an ordering of the lines and put a_(i) = t_i t_(i+1) ... t_E for the i-th line, with t_j in [0,1] for j < E and t_E in [0,T]. The E! sectors a_(1) <= ... <= a_(E) cover the domain. The Jacobian is prod t_j^(j-1), and prod a_e = prod t_j^j. Let c_j be the set of the first j lines and L_j = L(c_j).

**Lemma 3.** (a) U = prod_j t_j^(L_j) U~, where U~ is a polynomial in t_1..t_(E-1) with U~ >= 1. (b) In case M let j* be the smallest j such that some flow with the given external momenta is supported on c_j. Then S = t_(j*) ... t_E W. (c) In case P let j* be the smallest j such that c_j connects two of the points. Then S = W/(t_(j*) ... t_E). In both cases W is smooth on the closed cube [0,1]^(E-1) and W >= w_0 > 0 there. In case P, w_0 and the bounds are locally uniform in the separated points.

*Proof.* (a) For a spanning tree the number of lines of c_j outside it is at least L_j. The tree built greedily along the ordering has equality for all j. So the monomials of U are divisible by prod t_j^(L_j), and one of the quotients is 1.
(b) Upper bound: a fixed flow on c_(j*) gives S <= C a_(j*), since a_(i) <= a_(j*) for i <= j*. Lower bound: no flow with these external momenta is supported on c_(j*-1). The set of all such flows is a closed affine space, so the maximum of |k_e| over e outside c_(j*-1) has a positive minimum over it. All those lines have a_e >= a_(j*). So S >= c a_(j*). Now V = U S is a polynomial in a, hence in t. The quotient V/(prod t_j^(L_j) t_(j*)...t_E) is bounded on (0,1]^E. A polynomial with this property is divisible by the monomial, since in each variable its order of vanishing at generic values of the others is at least the exponent. So W = V~/U~ with a polynomial V~ is smooth, and it is >= c on the open cube, hence on the closed cube.
(c) Lower bound: some path in c_(j*) joins two distinct points, so some line of c_(j*) has |f_v - f_w| >= c. Its parameter is at most a_(j*), so S >= c^2/(4 a_(j*)). Upper bound: c_(j*-1) does not connect different points. Choose f constant on its components. All other lines have a_e >= a_(j*), so S <= C/a_(j*). By the matrix tree theorem U S is a polynomial in a (sum over spanning forests that separate the external vertices into two groups), and U S a_(j*)/prod t_j^(L_j) is bounded on (0,1]^E. The conclusion follows as in (b). QED

By Lemma 3 the contribution of a sector is a finite sum of terms

    int_0^T dt_E int_{[0,1]^(E-1)} prod_j t_j^(s_j - 1) G(t_1..t_(E-1)) exp(-S),   s_j = n_j - z L_j,   (4.2)

with integers n_j and smooth G. The variable t_E occurs in the prefactor only as a power, because U and R are homogeneous in a for a fixed monomial in the external data. If L_j = 0 then U and the denominators of R do not contain t_j, so s_j >= 2j >= 1. For Re z sufficiently negative the integrals over [0,T]^E converge absolutely. By Taylor expansion in t_j at 0 they continue to meromorphic functions of z with poles only where s_j is in {0,-1,-2,...} for some j with L_j >= 1. Let z_0 = 1/(1+L_max), with L_max the largest number of loops at the order considered. In 0 < |z| < z_0 there is no pole. This defines the cut-off graph for small z. It is also the value obtained by evaluating (1.2) loop by loop (Section 5).

**Lemma 4.** Let 0 < |z| < z_0. Then, for T to infinity and every R > 0,

    I_T = I_inf + sum_i c_i(z) T^(b_i) (log T)^(m_i) + O(T^(-R)),                          (4.3)

a finite sum with exponents b_i that are never 0. The term I_inf is the massless value of the graph in the sense of (C2). A graph that has a line with identically vanishing momentum gives I_T = I_inf = 0.

*Proof.* If a line carries momentum zero identically, the factor C_rho(0) = 0 makes the graph vanish. Assume that there is no such line. Put tau = product of t_j over j* <= j < E.

Claim: L_j < L for every j with j* <= j < E. Suppose L_j = L. Then after contraction of the components of c_j in Gamma* no loop is left, so every line outside c_j is a bridge of Gamma*. In case M the momentum of a bridge is determined by the external momenta. A flow supported on c_j exists and has momentum zero on it. So the bridge has momentum zero, which is excluded. In case P the points form one vertex of Gamma*. A bridge separates a part that contains no external vertex, and there are no external momenta, so its momentum is zero, which is excluded.

Case M. Insert exp(-u) = (1/2 pi i) int Gamma(s) u^(-s) ds with u = t_E tau W. For Re z very negative choose the line Re s = 1/2. All integrals converge absolutely, because Re s_j >= 1 for all j. The t_E integral is T^(s_E - s)/(s_E - s). So

    I_T = (1/2 pi i) int ds Gamma(s) M(s) T^(s_E - s)/(s_E - s),
    M(s) = int_{[0,1]^(E-1)} prod_{j<j*} t_j^(s_j-1) prod_{j*<=j<E} t_j^(s_j-s-1) G W^(-s) dt.

M continues meromorphically in s and z by Taylor expansion in the t_j. Its poles in s are at s = s_j + k with j* <= j < E and k >= 0. Away from the poles M grows at most polynomially in Im s on vertical strips, since W^(-s) and its t-derivatives do, by w_0 <= W <= w_1. Gamma(s) decays exponentially. Now continue in z to the given value along a path on which no s_j or s_E with positive loop number takes a value in {0,-1,...}. The left poles s = -k of Gamma never meet the right poles s_j + k', s_E, so the contour can be deformed to separate them. Then move the contour to the right across all right poles with real part below a large number. The pole at s = s_E gives Gamma(s_E) M(s_E). The pole at s = s_j + k gives T^(s_E - s_j - k), with powers of log T if several poles coincide. Its exponent is

    b = n_E - n_j - k - z (L - L_j).

By the claim L - L_j >= 1. For 0 < |z| < z_0 the number z(L - L_j) is not an integer, so b is not 0. For the same reason M is regular at s_E. So

    I_inf = sum over sectors and terms of Gamma(s_E) M(s_E).                              (4.4)

This is the massless value: for T = infinity the t_E integral of t_E^(s_E - 1) exp(-t_E tau W) is Gamma(s_E)(tau W)^(-s_E), and (4.4) is the resulting projective integral with every power of t_j continued separately. If the lines get auxiliary exponents l_e, then s_j is replaced by s_j + sum of l_e over c_j. The result is meromorphic in (l, z) and regular at l = 0, because none of the factors s_j + k (j < j*) and s_j - s_E + k (j* <= j < E) vanishes at l = 0. In a domain of absolute convergence it is the integral over all a_e in [0,infinity). So (4.4) is the analytic continuation of (C2).

Case P. Now u = W/(tau t_E). Use Re s = c large. The integrals

    I_T = (1/2 pi i) int ds Gamma(s) M(s) T^(s_E + s)/(s_E + s),
    M(s) = int prod_{j<j*} t_j^(s_j-1) prod_{j*<=j<E} t_j^(s_j+s-1) G W^(-s) dt               (4.5)

converge for large c in the variables t_j with j >= j*, and are continued in s_j for j < j*. So (4.5) holds directly for 0 < |z| < z_0. Move the contour to the left. The pole at s = -s_E gives

    I_inf = sum of Gamma(-s_E) M(-s_E),                                                   (4.6)

which is the massless value as before. The other poles are at s = -k, with exponent b = n_E - k - zL, and at s = -s_j - k, with exponent b = n_E - n_j - k - z(L - L_j). Here L >= 1, since two identified points in a connected graph give a loop of Gamma*. By the claim the exponents are never 0, and M and Gamma are regular at -s_E. QED

Remark. Single graphs can have terms with positive real part of b. The first part of claim 4 in `verify.py` shows this for a two-loop graph, whose cut-off value grows while its constant term is the massless value. For the sum of all graphs of a given order such terms cancel. This will follow from the flow equation in Section 6.

**Lemma 5.** Let finitely many distinct b_i be nonzero and let I(T) = I_0 + sum_i Q_i(log T) T^(b_i) + o(1) with polynomials Q_i. If I(T) has a limit for T to infinity, the limit is I_0.

*Proof.* Terms with Re b_i < 0 tend to 0. Put x = log T. The function sum over Re b_i >= 0 of Q_i(x) exp(b_i x) converges to a constant q for x to infinity. Divide by x^m exp(b x), with b the largest real part and m the largest degree at this real part. The leading part is a trigonometric sum with distinct frequencies, whose mean square is the sum of the squares of its coefficients. If b > 0 or m > 0 the quotient tends to 0, so these coefficients vanish, a contradiction. So only terms with constant Q_i and purely imaginary nonzero b_i are left. Then sum q_i exp(b_i x) - q tends to 0, and its mean square is sum |q_i|^2 + |q|^2. So q_i = 0 and q = 0. QED

## 5. The source kernels are the cut-off D-dimensional graphs

Let V be the sum of the bare vertices and the source counterterms P(z). Let X^gr_n be the sum of all connected amputated graphs of order n with lines C_rho and vertices V, in D dimensions, with the usual symmetry factors. Page l collects the graphs with l loop integrals. Let Y^gr_n be the same with one mark and X^gr_S with marks at points.

**Proposition 6.** For small z != 0 and all rho, the source kernels on the conservation locus are X_n = X^gr_n and Y_n = Y^gr_n. For at least two marks at distinct points X_S = X^gr_S.

*Proof.* First let Re z be very negative, with P(z) replaced by free parameters. All graphs converge absolutely. The derivative d/d log rho of a graph replaces one line by the shell. If this line is a bridge of the graph, the graph falls into two connected graphs joined by it. If not, the graph is a connected graph of the same order with two more legs and one loop less, closed by the shell. With symmetry factors this is the standard identity d W = Close(W) + (1/2) Bridge(W, W) for W = log(exp(Delta_rho) exp V), and it follows from the identity for one Gaussian contraction operator, since d Delta_rho/d log rho commutes with Delta_rho and is of second order. By Lemma 2 the operations are those of the source, and by Lemma 1 the closure is the D-dimensional Gaussian integral. The parameter integrals and the closure integral are interchanged by absolute convergence. Both sides are meromorphic in z. Near z = 0 the closure of a continued kernel is again given by (1.2), because the continued kernel is a finite sum of parameter integrals of t-derivatives of polynomials times exp(-quadratic form), and the shell supplies Gaussian decay in the loop momentum. So (1.3), (1.4) and (1.5) hold for the graphs for 0 < |z| < z_0. A graph with l loops scales as rho^(mass - 4 - 2zl) times a function of rho k, by a -> a rho^2 and by the homogeneity of the vertices, so the pages scale as in (S4). The page functions are smooth with polynomially bounded derivatives, uniformly for z on compact subsets of 0 < |z| < z_0.

Bulk. Argue by induction on n and then on the page l. The right side of (1.3) for page l of order n contains lower orders and page l - 1 of order n. So the difference d of the two page-l kernels satisfies d/d log rho [rho^(mass-4-2zl) d(rho k)] = 0. Hence d(rho k) = rho^(4 - mass + 2zl) d(k) for all rho > 0. For l >= 1 the exponent is not an integer when 0 < |z| < z_0. A smooth function at k = 0 with this property vanishes: divide by rho^N for an integer N above the real part of the exponent, and compare with the Taylor polynomial of degree N at 0. Every homogeneous Taylor term must vanish since its degree is an integer. The remainder is O(rho^(N+1)) for rho to 0, so d(k) = O(rho^(N+1-Re(4-mass+2zl))) tends to 0. For l = 0 the difference is a homogeneous polynomial by the same argument, and its value is its limit for rho to 0 in physical units. By (sip) the source gives B_n + P_n. The graphs of page 0 are trees, their lines tend to 0 with rho at fixed momenta, and only the single vertex B_n + P_n remains. So the difference is 0. The mark case is the same with h in place of 4.

Several marks. Argue by induction on |S| and n. For fixed S and n, induct on the number of legs from above. The number of legs is bounded at given order, so for the largest number Close does not contribute. The right sides of (1.5) agree by induction. The source starts from zero at rho = 0. The graphs also tend to zero for rho to 0: by Lemma 3 the exponent S is at least w_0/rho^2 in every sector (legs only add a nonnegative quadratic form and phases), and exp(-w_0/(2 rho^2)) dominates all powers of rho, also after the Taylor expansion in the variables t_j, j < j*. QED

## 6. Infrared bounds from the flow

Fix an order and a number d with 0 < d < z_0, and let |z| = d. All kernels up to this order are finite for these z. Constants C, K, c do not depend on z on the circle and on rho >= 1. The constant c d collects the real parts of the finitely many exponents 2zl and of the loop measures. It can be made as small as we like by the choice of d. A value of c may increase from line to line, finitely often. The momenta of soft legs may lie in R^N for any N = 4+2m, since the closure of a kernel needs a kernel in sector m+1. The number of legs is bounded at each order, so only finitely many N occur.

Notation: M is the total mass of the soft legs. By (S4), for a kernel with only soft legs k, for rho >= 1,

    bulk:       |d^a X_rho(k)| <= C rho^(|a| + M - 4 + c d) (1 + rho|k|)^K,               (6.1)
    one mark:   |d^a Y_rho(k)| <= C rho^(|a| + M - h + c d) (1 + rho|k|)^K.               (6.2)

The shell between legs of masses m, m' satisfies |d^a C'_rho(q)| <= C rho^(|a| + 4 - m - m') (1+rho|q|)^K exp(-rho^2 q^2), because the gluon numerator has degree 2 = 4 - 2 + ... in the sense 2 rho^4 q^2 = 2 rho^2 (rho q)^2, with 4 - 1 - 1 = 2, and the ghost numerator gives 2 rho^4 q^3 = 2 rho (rho q)^3, with 4 - 1 - 2 = 1.

**Proposition 7.** Let p = (p_1..p_N), N >= 2, be hard momenta in R^4 with sum zero and no vanishing proper partial sum. Let k = (k_1..k_r) be soft momenta with sum zero, r = 0 or r >= 2. For r >= 2 and rho >= 1

    |d_k^a X_rho(p; k)| <= C rho^(|a| + M - 2 + c d) (1 + rho|k|)^K                        (6.3)

(derivatives along the plane sum k = 0), and for r = 0

    |d X_rho(p)/d log rho| <= C rho^(-2 + c d).                                             (6.4)

*Proof.* Induct on the order n, and for fixed n on the number of soft legs from above. At rho = 1 the bound (6.3) is the polynomial bound on the smooth kernel. We bound the right side of (1.3). Let e_0 > 0 be the minimum of |sum of p over A| over nonempty proper A.

(i) Bridges with hard legs on both sides. The line momentum is q = -(p_A + k_B), with |p_A| >= e_0. The two factors are bounded by C rho^C (1+rho|k|)^K, by (S4) and |p| <= C. If |k_B| <= e_0/2, then |q| >= e_0/2 and the shell is at most C rho^C exp(-rho^2 e_0^2/8). If |k_B| > e_0/2, then 1 <= (2 rho|k|/(e_0 rho))^J for every J, which trades powers of rho for a larger K. In both cases the term is at most C_J rho^(-J) (1+rho|k|)^(K_J). The same holds with derivatives.

(ii) Bridges with all hard legs on one side and a set B of soft legs on the other side. The line momentum is minus or plus k_B = sum of k over B. If B is empty or B is the set of all soft legs, then the line momentum is 0 and the shell vanishes. Otherwise the hard factor has the soft legs outside B and one more soft leg with momentum k_B. These are at least two legs, with sum zero. By induction (both orders are smaller than n) the term is at most

    C rho^(M_out + m - 2 + c d) rho^(m' + M_B - 4 + c d) rho^(4 - m - m') (1+rho|k|)^K = C rho^(M - 2 + c d)(1+rho|k|)^K,

and every derivative costs one power of rho. The momentum k_B is linear in k, so (1+rho|k_B|)^K is absorbed.

(iii) Closure. The kernel has two more soft legs with momenta q, -q, so the sum is still zero and r + 2 >= 2. By induction (6.3) holds for it. By (3.1) with scaling, the closure is at most C rho^(-4 + c d) rho^(4 - m - m') rho^(M + m + m' - 2 + c d) (1+rho|k|)^K = C rho^(M - 2 + c d)(1+rho|k|)^K.

So the right side of (1.3) is at most C rho^(M-2+cd)(1+rho|k|)^K. For r = 0 there are no soft legs, M = 0, (ii) is absent, and this is (6.4). For r >= 2 we have M >= 2. Integrate from 1 to rho. For s <= rho we have (1+s|k|) <= (1+rho|k|), and the integral of s^(|a|+M-2+cd) ds/s is at most C rho^(|a|+M-2+cd), since the exponent is positive. This gives (6.3). QED

**Proposition 8.** (a) One mark of dimension h >= 1 and hard momenta p_1..p_N in R^4, N >= 1, with no vanishing nonempty partial sum. For r >= 1 soft legs with arbitrary momenta and rho >= 1

    |d_k^a Y_rho(p;k)| <= C rho^(|a| + M - 1 + c d)(1+rho|k|)^K,   and for r = 0:  |d Y_rho(p)/d log rho| <= C rho^(-1 + c d).

(b) A set S of marks of dimensions h_i >= 1 at distinct points, no hard legs. For r >= 1 and rho >= 1

    |d_k^a X_{S,rho}(k)| <= C rho^(|a| + M - 1 + c d)(1+rho|k|)^K,   and for r = 0, |S| >= 2:  |d X_{S,rho}/d log rho| <= C rho^(-1 + c d).

For |S| = 1 and r = 0 the kernel is at most C rho^(-h+cd). In (b) the constants are locally uniform in the separated points, also for derivatives in the points.

*Proof.* (a) Induct as before with (1.4). At rho = 1 the bound is clear. A bridge joins a bulk kernel and a mark kernel. The line momentum is minus the total momentum of the outer legs of the bulk kernel. If this set contains a hard leg, then the momentum is p_A + k_B with A nonempty, and p_A != 0, also when A contains all hard legs. As in (i) the term is smaller than every power. If all hard legs are at the mark, the term is at most C rho^(M_out + m - 1 + cd) rho^(m' + M_B - 4 + cd) rho^(4-m-m')(1+rho|k|)^K = C rho^(M-1+cd)(1+rho|k|)^K, where B is not empty (for empty B the line has momentum zero). The mark kernel has at least one soft leg, so the induction applies. The closure gives rho^(-4+4-m-m'+M+m+m'-1+cd) = rho^(M-1+cd). For r >= 1 we have M >= 1. The integral from 1 to rho gives the bound, since M - 1 + cd > 0. For r = 0 only the closure and the exponentially small terms remain, and M = 0.

(b) For |S| = 1 use (6.2) and h >= 1. For |S| >= 2 induct on |S|, the order and the number of legs from above. At rho = 1 the kernels are finite and smooth with polynomial bounds, as shown below. Bulk bridges and closures are estimated as in (a). For Join(X_{S'}, X_{S''}) each factor has the contracted leg, so it has at least one leg and the bounds hold. The term is at most

    C rho^(-4+cd) rho^(M' + m - 1 + cd) rho^(M'' + m' - 1 + cd) rho^(4-m-m') (1+rho|k|)^K = C rho^(M - 2 + cd)(1+rho|k|)^K.

The phase exp(i q x) costs a factor |x| <= C <= C rho per q-derivative, which is within the allowed cost. A derivative in x gives a factor q, which costs nothing after scaling for rho >= 1. Integration from 1 gives the claim.

It remains to bound the kernels for rho <= 1. We show |d^a X_{S,rho}(k)| <= C_J rho^J (1+|k|)^(K_J) for every J and |S| >= 2. In a join of two factors, integrate by parts in q along the direction of x = x_{S''} - x_{S'} != 0. For single marks a q-derivative of the factors or of the shell costs at most C rho (1+rho|q|+rho|k|)^K, by the scaling of the pages. So each step gains rho/|x|, and J' steps give rho^(J'), which beats the fixed negative powers of rho. If a factor has at least two marks it is already small by induction. In (3.1) the direction x lies in R^4, hence in the plane, so ordinary partial integration in the plane applies. Bulk bridges and closures cost fixed powers of rho and keep the smallness. Integration of (1.5) from 0 gives the bound. QED

## 7. Proof of Theorem A

**Step 1. The limit exists on a circle.** Let |z| = d with c d < 1. By (6.4) and Proposition 8(a) the kernels X_rho(p) and Y_rho(p) without soft legs converge for rho to infinity, uniformly on the circle, with error O(rho^(-2+cd)) and O(rho^(-1+cd)).

**Step 2. The limit is the massless sum.** By Proposition 6 the kernel is the sum of the cut-off graphs. By Lemma 4 it is the massless sum plus terms with nonzero exponents plus o(1). By Lemma 5 the limit is the massless sum with the counterterms P(z) of the source.

**Step 3. The limit is regular at z = 0.** For fixed rho the kernel is meromorphic in |z| < z_0 with a pole at most at 0. By (toll) it has a finite limit at 0, so it is holomorphic in |z| < z_0. By Cauchy's formula uniform convergence on |z| = d gives uniform convergence on |z| <= d, with the same rate, to a holomorphic function X_inf(z;p). The massless sum is meromorphic in |z| < z_0 with a pole at most at 0 and equals X_inf on the circle, so it equals X_inf for 0 < |z| <= d. Hence the massless sum with the source counterterms is finite for z to 0, and its limit is the limit of the source kernels at z = 0 for rho to infinity. Since d can be chosen as small as we like, the rate is O(rho^(-2+eta)) for every eta > 0 (for marks O(rho^(-1+eta))).

**Step 4. The counterterms are the conventional ones.** By (ice, back) and Step 3 the source counterterms satisfy (i), (ii) and (iii) of (C3). Let P' be another solution and n the first order with P'_n != P_n. All graphs of order n with a counterterm of order below n agree. A counterterm of order n occurs in order n only as a single vertex, since every other vertex has positive order. So the difference of the two massless sums of order n is P'_n - P_n, evaluated at the external momenta. It is finite for z to 0 and a polynomial in 1/z without constant term. So it vanishes at all momenta without vanishing partial sums. These are dense in the conservation plane when there are at least three legs, or two legs with p != 0, and for marks with at least one leg. So the polynomial vanishes. The cases with fewer legs are a bulk vertex with one leg, which is a homogeneous polynomial of degree 3 or 2 at momentum 0, and a mark vertex without legs, which is a homogeneous polynomial of degree h >= 1 in no variables. Both are zero. The tensors are identified in every dimension N = 4+2m by the same argument with momenta in R^N, or by their expansion in the metric with open indices as in (C3). So P' = P. QED

For momenta in R^N the proofs of Sections 4 to 6 apply without change.

## 8. Proof of Theorem B

Let S be a set of marks at distinct points and take no legs. Operators of dimension 0 are multiples of the unit, have no legs, and factor out on both sides in the same way. So let all h_i >= 1.

For |S| = 1 the kernel tends to 0 by Proposition 8(b) on |z| = d, and by Step 3 of Section 7 also at z = 0. The conventional one-point graphs have no scale and are 0.

Let |S| >= 2. For fixed rho the kernel X_{S,rho}(z) is holomorphic in |z| < z_0. The single marks and the bulk kernels are holomorphic there by (toll). The right side of (1.5) and its integral from 0 converge uniformly for z in compact subsets of |z| < z_0. For this the bounds for rho <= 1 in Proposition 8 are applied on a circle and extended to the disc by the maximum principle. By Proposition 8(b) X_{S,rho}(z) converges for rho to infinity uniformly on |z| = d, with error O(rho^(-1+cd)). By Cauchy's formula the convergence is uniform on |z| <= d and the limit is holomorphic. By Proposition 6, Lemma 4 (case P) and Lemma 5 the limit on the circle, and then for 0 < |z| <= d, is the sum of the massless graphs with the source counterterms. By Theorem A these are the conventional counterterms. So

    lim_{rho to inf} X_{S,rho}(0) = lim_{z to 0} (massless D-dimensional sum with MS-bar counterterms).

The left side is `irRemoved` by (S6). The right side is the conventional coefficient (C4). Local uniformity and derivatives in the points follow from the same statements in Proposition 8. Moments are obtained from connected coefficients by the same exponential formula on both sides. QED

## 9. Proof of the Corollary

The conventional OPE coefficients are defined from the conventional correlations by the same reading as in the source: for given input and output cutoff they are the coefficients for which the product, tested against further separated insertions, has the short-distance expansion through that cutoff. By (S7) the submitted OPE coefficients are the unique family determined in this way by `graphCorrelation`. By Theorem B the raw correlations agree for all orders, arities, labels and separated points. So the OPE coefficients agree for every output cutoff. Also by (S7) the conversion into scheme X (coupling series and field frame) is determined by the raw coefficients and by the fixed position prescription. Equal raw coefficients give the same conversion and the same converted coefficients C^X_{n,k} and OPE^X. The gauge group enters only through its structure constants and its metric, so the argument applies to each admitted group. QED

Powers of the coupling: a connected graph of order n without legs for k marks, with bare vertices only and with r_i legs at mark i, has 2E = sum r_i + sum over vertices of (order + 2) and L = E minus the number of vertices. So L = (n + sum r_i)/2 with n the order carried by the bulk vertices. For two insertions of tr F^2 the leading term has two lines and L = 1. The interaction parts of tr F^2 of relative order j have 2 + j legs, so odd total orders vanish and the leading correction is of relative order g^2.

## 10. Proof of Theorem C

Let a(z) and a'(z) be local polynomial seeds of dimension h with tensors in D-dimensional form, analytic in z at 0, with a(0) = a'(0) for momenta and polarizations in R^4. Let Y and Y' be the renormalized mark kernels at infrared length rho, and let D_n = Y'_n - Y_n at z = 0 on R^4.

**The flow at z = 0 closes in four dimensions.** The total kernels are holomorphic at z = 0, and so are the coefficients of (1.4). At z = 0 the rule (1.2) for total kernels with legs in R^4 is ordinary integration over R^4 with trace 4, by Lemma 1 with D = 4 for the parametric integrands, or directly since for m = 0 the factor of the extra directions is 2z and the radial integral of (1/r)(d/dr)F times -r is F(0). So D satisfies the linear equation (1.4) at D = 4 with the common renormalized bulk kernels.

**A scale-independent kernel is local.** The total kernel at z = 0 has the form rho^(mass-h) u(y + log rho, rho k), where u(t,k) is a polynomial in t with coefficients smooth in k. This comes from the pages exp(-2zl(y + log rho)) and the cancellation of the poles. Suppose such a kernel does not depend on rho. Then u(y+s, k) = e^(s(h-mass)) u(y, e^(-s) k). Compare Taylor coefficients of degree j in k at 0. The left side is a polynomial in s, the right side is exp(s(h - mass - j)) times a constant. So only j = h - mass remains, and its coefficient does not depend on y. Subtract this Taylor term. The remainder v vanishes to order h - mass + 1 at k = 0 (to order 0 if h < mass), satisfies the same relation, and v(y+s,k) = O(e^(-s)) for s to infinity (or O(e^(s(h-mass))) with h < mass). A polynomial in s that tends to 0 is 0. So the kernel is a homogeneous polynomial of degree h - mass, independent of rho and y.

**Order 0.** At order 0 there are no bulk vertices, and the kernel is exp(Delta_rho) a. Each closure of a polynomial with one line contributes an independent integral over a in [0,rho^2] of a^(-b/2 - z - 1) with an integer b >= 2, the mass removed by the closure. Its value has the factor 1/(-b/2 - z), regular at z = 0. So there are no poles and no counterterms, and D_0 is obtained by four-dimensional closures from a'(0) - a(0) = 0. So D_0 = 0.

**Induction.** Let n >= 1 and suppose that constants have been found such that D - sum_{m<n} g^m sum_j c_j^(m) Y[m_j] vanishes below order n, where m_j runs over a basis of the local monomials of dimension h with fixed D-dimensional lifts, and Y[m_j] is the renormalized insertion. Call the order-n part of this difference D_n again. By (1.4) its derivative in log rho is Close(D_n), since the bridge terms contain lower orders. Consider the largest number of legs for which D_n is not zero. There the derivative is 0, so this component is a homogeneous polynomial of degree h - mass. It is a combination of the monomials m_j with this number of legs. Subtract g^n sum c_j^(n) Y[m_j] with these constants. This changes order n by the zero-order kernels exp(Delta_rho) m_j, which have the same component at this number of legs and otherwise fewer legs. So the largest number of legs drops. After finitely many steps D_n = 0. The constants do not depend on rho and y.

Hence Y' = Y + sum_{n>=1} g^n sum_j c_j^(n) Y[m_j]. The equation (1.5) is linear in each single mark, so the same relation holds for all correlations at separated points. QED

In words: a conventional calculation that uses other D-dimensional representatives of the operators, for example another way to write the traces, is related to the submitted basis by a constant invertible matrix of the form 1 + O(g) on the space of all local monomials of dimension h. This is the finite renormalization usually used to treat evanescent operators. In Theorem B the same representatives are used on both sides, so no such matrix is needed.

## 11. What is and what is not covered

* Covered: every admitted gauge group, every order, arity, finite input list, output cutoff, separated points. Overlapping and nested subtractions are covered because no graphwise forest formula is needed. The counterterm sum is characterized by finiteness and locality.
* The proof uses the source theorems listed in (S1)-(S7) as they stand in the pinned repository. They were read, not recompiled.
* The points are distinct. Contact terms at coinciding points, exceptional momenta and on-shell limits are not covered.
* The operator labels are those of the source, including gauge-variant local monomials in Theorem C. No statement is made here that a particular conventional basis (for example one adapted to the equations of motion or to the stress tensor) has particular Ward identities. Such identities hold on one side exactly if they hold on the other, since the coefficients are equal.
* The equality concerns the perturbative reference. The distance between this reference and the nonperturbative Wilson construction is the subject of YM-D16 and is not discussed.

## 12. Earlier statements and what is new

* The informal manuscript of the group (Sections 82 and 85.2, Theorem 87.1) claims agreement with MS-bar at every order. Section 85.2 argues, with holomorphic bounds on a small disc, that specialization to D = 4 and the infrared limit commute for its own target, which is defined with an infrared cut-off. It adds: "We don't claim results for arbitrary other prescriptions resolving that ambiguity". The outline of Sections 6 and 8 here (bounds at fixed nonzero z, then the maximum principle) is similar. New here are the identification of the objects defined in the Lean files, the target defined independently by Speer's continuation together with Lemma 4, the uniqueness argument that identifies all counterterms without graph counting, the statement for amputated kernels, and Theorem C.
* The assessment says: "The remaining all-order comparison with conventional dimensional renormalization is not finished."
* Public issue #6433 withdrew an earlier all-order identification and states that "equating `City.L0` with conventional unbounded Landau-gauge MS-bar remains open". Theorems A and B prove this equality. The cut-off 1 - H on the full transverse line, which was the obstacle named there, is (1.1).
* Public issues #4998, #6848, #7308 and #8892 contain one-loop and two-loop component results. They are not used in the proof.
E
grep -c ';' out/proof.md; grep -n ';' out/proof.md | head; wc out/proof.md; date -u

description:
Write the full proof document
````

### TOOL RESULT  2026-12-29T02:01:14

````
3
204:    |d_k^a X_rho(p; k)| <= C rho^(|a| + M - 2 + c d) (1 + rho|k|)^K                        (6.3)
226:    |d_k^a Y_rho(p;k)| <= C rho^(|a| + M - 1 + c d)(1+rho|k|)^K,   and for r = 0:  |d Y_rho(p)/d log rho| <= C rho^(-1 + c d).
250:**Step 3. The limit is regular at z = 0.** For fixed rho the kernel is meromorphic in |z| < z_0 with a pole at most at 0. By (toll) it has a finite limit at 0, so it is holomorphic in |z| < z_0. By Cauchy's formula uniform convergence on |z| = d gives uniform convergence on |z| <= d, with the same rate, to a holomorphic function X_inf(z;p). The massless sum is meromorphic in |z| < z_0 with a pole at most at 0 and equals X_inf on the circle, so it equals X_inf for 0 < |z| <= d. Hence the massless sum with the source counterterms is finite for z to 0, and its limit is the limit of the source kernels at z = 0 for rho to infinity. Since d can be chosen as small as we like, the rate is O(rho^(-2+eta)) for every eta > 0 (for marks O(rho^(-1+eta))).
  303  8715 47362 out/proof.md
Tue Dec 29 02:01:14 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:02:18

````
command:
cd /WORK/PC-8100049/dl/L; grep -rn "abbrev Badge\|def Badge\|structure Badge\|abbrev Cap0\|structure Cap0\|def Cap0\|abbrev gloss\|def gloss\|abbrev Lift\b\|structure Lift\b\|def Lift\b\|abbrev Spotty\|def Spotty" YM YangMills --include=*.lean | cut -c1-260; f=$(grep -rln "structure Cap0" YM --include=*.lean | head -1); [ -n "$f" ] && grep -n "structure Cap0" -A10 $f | cut -c1-200; grep -n "lemma satisfyY\|lemma satisfy \|unique_M\|unique_B" -r YM YangMills/WilsonProof/NativeSupport/YM/MS/Dock --include=*.lean | cut -c1-260 | head
cd ../..; python3 - <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,(a[:60]); s=s.replace(a,b)
r("X_rho(p; k)","X_rho(p | k)"); r("Y_rho(p;k)","Y_rho(p | k)"); r("X_inf(z;p)","X_inf(z, p)")
r("such that (iii) the sum of all massless graphs of that order is finite for z to 0 at all momenta in R^4 without vanishing proper partial sum (for insertions, without vanishing nonempty partial sum), where in (i)-(iii) tensors are kept in D-dimensional form (valid in every integer dimension).",
 "such that (iii) the sum of all massless graphs of that order is finite for z to 0 at all momenta in R^N, for every N = 4+2m, without vanishing proper partial sum (for insertions, without vanishing nonempty partial sum). Allowing every N, while the loop dimension is D, means that the tensors are kept in D-dimensional form and that the poles are removed from every tensor structure, also from those that vanish in four dimensions.")
r("For the gluon, -(q^2) P/q^2 composed with P/q^4 P is P, which is -(-P). For the ghost take","More precisely (1/2) Bridge(Q,Q) = -Q, where Bridge sums both orientations. For the gluon Q = -(1/2) A P A with P = q^2 delta - q q. The derivative of Q is -P A, the line is P/q^4 and P^3 = q^4 P, so (1/2) (P A)(P/q^4)(P A) = (1/2) A P A = -Q. For the ghost take")
r("This is -Q. The covariant","This is -Q. The other orientation gives the same by symmetry, so half of the sum is -Q. The covariant")
r(", because the gluon numerator has degree 2 = 4 - 2 + ... in the sense 2 rho^4 q^2 = 2 rho^2 (rho q)^2, with 4 - 1 - 1 = 2, and the ghost numerator gives 2 rho^4 q^3 = 2 rho (rho q)^3, with 4 - 1 - 2 = 1.",
 ". For the gluon 2 rho^4 q^2 = 2 rho^2 (rho q)^2 and 4 - 1 - 1 = 2. For the ghost 2 rho^4 q^3 = 2 rho (rho q)^3 and 4 - 1 - 2 = 1.")
r("At z = 0 the rule (1.2) for total kernels with legs in R^4 is ordinary integration over R^4 with trace 4, by Lemma 1 with D = 4 for the parametric integrands, or directly since for m = 0 the factor of the extra directions is 2z and the radial integral of (1/r)(d/dr)F times -r is F(0).",
 "Take m = 0 in (1.2) and let z tend to 0. The radial part is gage(0) int_0^inf r (1/r) F'(r) dr = -(F(inf) - F(0)) = F(0). At r = 0 the extra directions are equivalent, and their weights 1 + 1 + 2(z-1) add up to 0. The factor tenorK is (2 pi)^(-4). So the rule becomes integration over R^4 with trace 4, applied to the restriction of the total kernel to R^4. The kernels are holomorphic in z with uniform polynomial bounds, so the limit can be taken inside.")
r("Remark. Single graphs can have","Remark. If a graph contains a part without external data that is attached at one vertex only, the graph is a product, and that part is a constant times T^b with b = n - z l, l >= 1. All exponents of the product then keep a nonzero coefficient of z, so I_inf = 0. This is the usual rule that scaleless parts vanish.\n\nRemark. Single graphs can have")
r("Let a(z) and a'(z) be local polynomial seeds of dimension h with tensors in D-dimensional form, analytic in z at 0, with a(0) = a'(0) for momenta and polarizations in R^4. Let Y and Y'",
 "Let a and a' be local polynomial seeds of dimension h, given in every dimension N = 4+2m, that agree for momenta and polarizations in R^4. An example is a pair of expressions that are related by an identity valid only in four dimensions. For seeds independent of z the renormalized insertion exists by (S4). The proof also covers seeds that are analytic in z with a(0) = a'(0) on R^4 (such as a factor D/4) whenever the renormalized insertion in the sense of (C3) exists. Let Y and Y'")
r("**Step 3. The limit","**Step 3. The limit")
r("For momenta in R^N the proofs of Sections 4 to 6 apply without change.","For momenta in R^N the proofs of Sections 4 to 6 and Steps 1 to 3 apply without change.")
r("The tensors are identified in every dimension N = 4+2m by the same argument with momenta in R^N, or by their expansion in the metric with open indices as in (C3).","The argument is made with momenta in R^N for every N, so the counterterms agree also in the tensor structures that vanish in four dimensions.")
open(p,'w').write(s); print(s.count(';'))
E
date -u

description:
Check seed hypotheses in the source and repair the proof
````

### TOOL RESULT  2026-12-29T02:02:18

````
YM/MS/Fleet/Price.lean:40:def Badge (U: W→ Actor G): Prop:=∀ i,Circle G ( U i ) false 0
YM/MS/Vibe/Morse.lean:21:def gloss (t:T (Mob G)): T (Coat G):= fun n _=> t n
YM/MS/Puff/Ring.lean:39:abbrev Lift (L:Bil E F H) : Bil (I→E) (I→ F) ( I→ H ):= {
YM/MS/Shine/Heart.lean:11:abbrev Lift (f:ℂ→Mob G)(H:Mob G): Prop:=∃ g:ℂ→Mob G,∃ R:ℝ,0<R ∧ Hol (disc R) g ∧ g=ᶠ[dotty] f ∧ g 0=H
YM/MS/Dock/Hearth.lean:15:structure Cap0 (b:Bool)(i r:ℤ)(F:Coat G): Prop where
YM/MS/Dock/Dance.lean:15:structure Badge (b:Bool)(f:Coat G) (h:ℕ)(t:ℤ): Prop where
YM/MS/Train/Hosts.lean:13:abbrev Spotty (f g:Coat G): Prop:= f=ᶠ[dotty] g
15:structure Cap0 (b:Bool)(i r:ℤ)(F:Coat G): Prop where
16-    fine: Fine b i F
17-    cap: To F (grade r G)
18-abbrev ClockD (b:Bool)(i r:ℤ)(F:Flats G): Prop:= SeedP (Cap0 (G:=G) b i r) F
19-namespace Cap0
20-lemma zero : Cap0 b t r (0:Coat G):= ⟨ Fine.zero,(washed _).zero⟩
21-lemma add (h:Cap0 b t r f)(he:Cap0 b t r g): Cap0 b t r (f+g):= ⟨h.fine.add he.fine,(washed _).add _ _ h.cap he.cap⟩
22-lemma sub (h: Cap0 b t r f)(he: Cap0 b t r g): Cap0 b t r (f-g):= ⟨ h.fine.sub he.fine,(h.cap.and he.cap).mono fun _ hi=> (grade r G).sub_mem hi.1 hi.2⟩
23-lemma smul (h:Cap0 b t r f)(hx:star i=i): Cap0 b t r (i • f):= ⟨ h.fine.smul hx, h.cap.mono fun _ hi=> (grade r G).smul_mem _ hi⟩
24-lemma neg (h:Cap0 b t r f): Cap0 b t r (-f):= by simpa only [zero_sub] using Cap0.zero.sub h
25-lemma collects (h:Cap0 b t r f){u:ℤ}(hp:r≤u): Cap0 b t u f:= ⟨h.fine,h.cap.mono fun j hj=> show Issue u (f j) from fun n l hz=> (show Issue r (f j) from hj) n l (hp.trans_lt hz)⟩
YM/FVA2/Position/Habitat.lean:52:theorem rotates (i: Plaid H w): Φ ∘ S.poles w i=rotatedPoles s S w i ∧ ∀ n,Pact (V ( S.marks w i n )) ( rotatedMarks s S w i n ) := unique_M (soaring s⁻¹ ( S.markOK w i ) (strongest S.bulkOK)) (installed s S i) (fun _
YM/FVA2/Position/Hall.lean:52:    obtain ht := S.markOK 0 P; rw [ms_s P t h, (show gloss (Literal.linear (Mob G) (Finsupp.single 0 (pawnMob G t)))=UnitF (Brace G t) from ?_)] at ht; exact (unique_M (once t S.bulk) ht (fun _ _=> EventuallyEq.rfl)).2; funext i j
YM/MS/ScaleForest/Optics.lean:85:  exact unique_M ht (F.markOK h v) (unique_B T.bulkOK F.bulkOK).2
YM/MS/ScaleForest/Optics.lean:98:  exact unique_M hx (F.markOK h v) (unique_B T.bulkOK F.bulkOK).2
YM/MS/ScaleForest/Reaching.lean:82:  obtain ⟨hp,hv⟩:= unique_B (calculates_bulk P) (calculates_bulk V)
YM/MS/ScaleForest/Reaching.lean:83:  exact ⟨hp,hv,fun h W=> unique_M (computes_mark P W) (computes_mark V W) hv⟩
YM/MS/ScaleForest/ColumnSums.lean:91:  unique_M (computes_mark P (columnV r z)) (summed_plane r z F) (germ_bulk P F).2
YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean:31:lemma satisfy (hx:Schema true 0 4 B)(he:B 0=0): ∃ X q, leader G X B q:= by
YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean:35:lemma satisfyY (hx:leader G X B q)(he:Schema false r h a):∃ Y s,comet h r X a Y s:= Ethics.pow ⟨ pm_u (fun _=>fun _=> EventuallyEq.rfl), fun n _ _ H=> vocals (fun h=>h) (he n) ( pm_coal (fun i 
YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean:42:lemma unique_B (h:leader G F B q)(he:leader G X B a): q=a∧∀ i,Pact (F i) ( X i):= LPT.unique h he pb_u
0
Tue Dec 29 02:02:18 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:02:54

````
command:
cd /WORK/PC-8100049; python3 - <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r("Let z_0 = 1/(1+L_max), with L_max the largest number of loops at the order considered. In 0 < |z| < z_0 there is no pole.",
  "Let z_0 = 1/(4(1+L_max)), with L_max the largest number of loops at the order considered. In 0 < |z| < z_0 there is no pole, and neither z l nor 2 z l is an integer for 1 <= l <= L_max.")
r("A counterterm of order n occurs in order n only as a single vertex, since every other vertex has positive order.",
  "A counterterm of order n occurs in order n only as a single vertex, since every other vertex has positive order (for marks, every bulk vertex). Lines from this vertex to itself give scaleless integrals, which are zero in the massless sum.")
open(p,'w').write(s)
p='out/verify.py'; s=open(p).read()
r("def claim4():\n",'''def separated_correlation(rhos,x=1.0,eq_shift=0.0):
    """order g^2 correction to the trace of <A_i(x) A_i(0)>/3 (gluon and ghost loop) with cut lines, minus the massless MS-bar value, mu=1.
       The value at finite rho is taken at e=0 first. kernel: (1-H)^2 R/q^2, massless: (97/36-(13/6) log q^2)/q^2."""
    from scipy.interpolate import CubicSpline
    from scipy.special import j1
    lg=np.linspace(math.log(1e-3),math.log(900.),70); dev=np.array([b-97/36 for _,b in bubble(np.exp(lg))])
    xs=np.exp(lg); sp1=CubicSpline(lg,dev*xs)          # dev(x) x is bounded
    def d(X):
        L=np.log(X); return np.where(X>900,sp1(lg[-1]),sp1(np.clip(L,lg[0],lg[-1])))/X
    out=[]
    for rho in rhos:
        # q from 0 to qmax. the difference decays like 1/(rho^2 q^4) times q^2 J1: use u=rho q up to 400 and Gauss panels
        tot=0
        ed=np.concatenate([[0],np.geomspace(1e-2,3,12),np.arange(4,400*max(1,1.0),1.5)]); g,w=roots_legendre(12)
        for a,b in zip(ed[:-1],ed[1:]):
            u=a+(b-a)*(g+1)/2; q=u/rho; X=u*u; m=97/36-13/6*np.log(q*q)
            f=oneminusH(X)**2*(m+d(X)+eq_shift)-m
            tot+=((b-a)/2/rho*w*j1(q*x)*f).sum()
        out.append(tot/(4*math.pi**2*x))
    return out
def claim4():
''')
r("    ok=rel<1e-5 and all",'''    rh=(4.,8.,16.,32.); sc_=separated_correlation(rh); mless=(97/36+13/6*(2*np.euler_gamma-2*math.log(2)))/(4*math.pi**2)
    bad=separated_correlation((32.,),eq_shift=1.0)[0]
    info(f"separated points, order g^2 of <A A> at |x|=1: massless value {mless:.6f}, cut minus massless at rho=4,8,16,32: "+", ".join(f"{v:.6f}" for v in sc_)+f"; times rho: "+", ".join(f"{v*q:.4f}" for v,q in zip(sc_,rh)))
    info(f"negative control, finite part shifted by 1: difference {bad:.6f} at rho=32")
    okx=all(abs(sc_[i+1])<0.6*abs(sc_[i]) for i in range(3)) and abs(sc_[3])<2e-3 and abs(bad)>1e-2
    ok=okx and rel<1e-5 and all''')
r("tends to 97/36 with error of order 1/(rho^2 p^2) (floating point","tends to 97/36 with error of order 1/(rho^2 p^2), and the order g^2 correlation at separated points tends to its massless value (floating point")
open(p,'w').write(s)
E
cd out; time timeout 110 python3 -I verify.py > /tmp/co.txt 2>&1; echo $?; sed -n '/two-loop pinned/,$p' /tmp/co.txt | cut -c1-420; date -u

description:
Repair the proof and add an end-to-end correlation test

timeout:
120000
````

### TOOL RESULT  2026-12-29T02:03:29

````
real	0m35.094s
user	0m34.862s
sys	0m0.216s
0
   two-loop pinned scalar graph at D=3.4: cut integral grows from 0.0049 to 0.0758, constant term -0.00143470, massless value -0.00143470
   polarization with cut lines (gluon loop plus ghost loop, the seagull adds a multiple of 1/(rho^2 p^2) and is left out): rho^2 p^2=25: deviation from 97/36 is -0.257386, rho^2 p^2=100: deviation from 97/36 is -0.061097, rho^2 p^2=400: deviation from 97/36 is -0.015069
   deviation times rho^2 p^2: -6.4347, -6.1097, -6.0275 ; pole 2.1666666667 (13/6)
   negative control, projector normalized by 1/3 instead of 1/(D-1): finite part shifts by -1.444444 (-13/9 expected), so the test sees order-e tensor algebra
   separated points, order g^2 of <A A> at |x|=1: massless value 0.055526, cut minus massless at rho=4,8,16,32: -0.017612, -0.006073, -0.001931, -0.000586; times rho: -0.0704, -0.0486, -0.0309, -0.0187
   negative control, finite part shifted by 1: difference 0.021208 at rho=32
CLAIM 4: PASS - tests of Theorem B: constant term of the large cut-off expansion equals the massless value, and the renormalized polarization with cut lines tends to 97/36 with error of order 1/(rho^2 p^2), and the order g^2 correlation at separated points tends to its massless value (floating point, the all-order statement and the C^X and OPE corollary rest on proof.md)
   lift by D/4 instead of 1: finite one-loop difference -r/2, independent of the scale L; negative control, lift by (D-2)/2: -r, different
CLAIM 5: PASS - one-loop example of Theorem C: two D-dimensional lifts of one operator differ by a finite scale-independent multiple (exact, the general statement rests on proof.md)
ALL CLAIMS PASS, 35 s, Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1
Tue Dec 29 02:03:29 UTC 2026
````

### TOOL CALL Bash  2026-12-29T02:03:40

````
command:
cd /WORK/PC-8100049; cp /tmp/co.txt out/check_output.txt; TL=/TOOLS; (timeout 90 python3 -I $TL/list_issues.py PC-141 > /tmp/iss2.txt 2>&1; diff <(grep -o '^#[0-9]*' /tmp/iss_2884190.txt | sort) <(grep -o '^#[0-9]*' /tmp/iss2.txt | sort) | head; grep -n -i "YM-D8\|MS-bar\|dimensional reg" /tmp/iss2.txt | cut -c1-230 | head -12) & (timeout 100 python3 -I $TL/list_citing.py 1809.04325 --grep Yang-Mills,flow,Landau 2>&1 | cut -c1-200 | tail -12) & (timeout 100 python3 -I $TL/list_citing.py hep-th/0612294 --grep minimal,MS,dimensional 2>&1 | cut -c1-200 | tail -14) & wait; date -u

description:
Repeat issue and citation searches

timeout:
120000
````

### TOOL CALL WebSearch  2026-12-29T02:03:41

````
query:
OpenAI Yang-Mills Lean formalization perturbative reference MS-bar all orders identification conventional dimensional regularization City.L0 Landau gauge proof

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T02:03:41

````
query:
flow equations and minimal subtraction dimensional regularization equivalence proof Wilson Polchinski infrared cutoff MS scheme massless theory doctoral thesis

mode:
standard
````

### TOOL RESULT  2026-12-29T02:03:42

````
== public issues that name 1809.04325: 0
== papers that cite 1809.04325: 52, 3 with yang-mills/flow/landau
  2024-07-18  Dissecting polytopes: Landau singularities and asymptotic expansions in 2 → 2 scattering  2407.13738
  2022-11-27  The on-shell expansion: from Landau equations to the Newton polytope  2211.14845
  2021-09-16  Landau discriminants  2109.08036
== public issues that name hep-th/0612294: 0
== papers that cite hep-th/0612294: 9, 1 with minimal/ms/dimensional
  2009-10-02  Perturbative construction of the two-dimensional O(N) non-linear sigma model with ERG  0910.0351
[1]   Done                    ( timeout 90 python3 -I $TL/list_issues.py PC-141 > /tmp/iss2.txt 2>&1; diff <(grep -o '^#[0-9]*' /tmp/iss_2884190.txt | sort) <(grep -o '^#[0-9]*' /tmp/iss2.txt | sort) | head; grep -n -i "YM-D8\|MS-bar\|dimensional reg" /tmp/iss2.txt | cut -c1-230 | head -12 )
[2]-  Done                    ( timeout 100 python3 -I $TL/list_citing.py 1809.04325 --grep Yang-Mills,flow,Landau 2>&1 | cut -c1-200 | tail -12 )
[3]+  Done                    ( timeout 100 python3 -I $TL/list_citing.py hep-th/0612294 --grep minimal,MS,dimensional 2>&1 | cut -c1-200 | tail -14 )
Tue Dec 29 02:03:42 UTC 2026
````

### TOOL CALL WebSearch  2026-12-29T02:03:43

````
query:
"minimal subtraction" "flow equation" OR "exact renormalization group" dimensional regularization all orders proof equivalence Bogoliubov-Parasiuk Keller Kopper Salmhofer massless Yang-Mills renormalization nonexceptional momenta github.io OR zenodo

mode:
standard
````

### TOOL RESULT  2026-12-29T02:03:47

````
Web search results for query: "flow equations and minimal subtraction dimensional regularization equivalence proof Wilson Polchinski infrared cutoff MS scheme massless theory doctoral thesis"

Links: [{"title":"Functional Renormalization and MS¯¯MS\\overline{\\text{MS}}\\,","url":"https://ar5iv.arxiv.org/html/2009.03255"},{"title":"Perturbative Renormalization with Flow Equations in Minkowski Space","url":"https://arxiv.org/pdf/hep-th/9605137"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2009.03255"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9912248v1"},{"title":"On the relation between RG and ERG","url":"https://ar5iv.labs.arxiv.org/html/hep-th/0612294"},{"title":"On the relation between RG and ERG","url":"https://arxiv.org/pdf/hep-th/0612294"},{"title":"sissa.it","url":"https://iris.sissa.it/retrieve/[id]/PhysRevD.103.076012.pdf"},{"title":"Effective average action in statistical physics and quantum field theory","url":"https://arxiv.org/pdf/hep-ph/0101178"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/hep-th/0612294"},{"title":"Perturbative Renormalization by Flow Equations","url":"https://arxiv.org/pdf/hep-th/0208211"}]

I ran one search. It did not turn up a doctoral thesis or a full proof of equivalence between flow equations and MS for massless theories, but it did surface related work.

- **Polchinski's flow-equation proof:** Polchinski applied Wilson's flow equations to perturbative renormalization, and his proof covered massive φ⁴ theory. Adapting the Wilson flow equations to perturbation theory Polchinski first applied this method to the renormalization problem of perturbative field theory. Keller, Kopper and Schophaus later extended the method to relativistic theories ([hep-th/9605137](https://arxiv.org/pdf/hep-th/9605137)).
- **Massless case:** Their introduction lists renormalization of massless φ⁴ theory among the applications, but the snippet gives no details of that proof.
- **Polchinski's ERG and MS:** Raciti and Riva's related work on RG and ERG ([hep-th/0612294](https://arxiv.org/pdf/hep-th/0612294)) notes that Polchinski's flow has redundant parameters, which complicates deriving the β-functions. The authors conjecture the equivalence of our parameterization scheme with the MS scheme for dimensional regularization. This is a conjecture, not a proof.
- **Functional RG and MS:** Baldazzi, Percacci and Zambelli ([Phys. Rev. D 103, 076012](https://iris.sissa.it/retrieve/[id]/PhysRevD.103.076012.pdf)) argue that suitably chosen regulators in the functional RG reproduce dimensional regularization results at one and two loops. They describe the resulting flow equations as nonperturbative extensions of the MS scheme.

For the rigorous massless MS equivalence, I'd suggest searching for Polchinski's original 1984 paper and any follow-up work on massless flows, or Keller, Kopper and Salmhofer's review of perturbative renormalization by flow equations.


````

### TOOL RESULT  2026-12-29T02:03:49

````
Web search results for query: ""minimal subtraction" "flow equation" OR "exact renormalization group" dimensional regularization all orders proof equivalence Bogoliubov-Parasiuk Keller Kopper Salmhofer massless Yang-Mills renormalization nonexceptional momenta github.io OR zenodo"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2202.03294.pdf"},{"title":"The exact renormalization group and dimensional regularization","url":"https://ar5iv.labs.arxiv.org/html/2202.03294"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2009.03255"},{"title":"Functional Renormalization and MS¯¯MS\\overline{\\text{MS}}\\,","url":"https://ar5iv.arxiv.org/html/2009.03255"},{"title":"The renormalization group equations revisited","url":"https://arxiv.org/pdf/1810.04933"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2202.03294v2"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9802181"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9912248v1"},{"title":"Functional Renormalization and $\\overline{\\text{MS}}$","url":"https://arxiv.org/pdf/2009.03255"},{"title":"Perturbative Renormalization with Flow Equations in Minkowski Space","url":"https://arxiv.org/pdf/hep-th/9605137"}]

The search didn't turn up a paper that proves, for all orders, that minimal subtraction in dimensional regularization is equivalent to a flow-equation or exact renormalization group scheme, and it didn't cover massless Yang-Mills or nonexceptional momenta. Nothing came from github.io or zenodo.

The closest results:

- **Trinchero (arXiv:2202.03294)** builds a Wilsonian exact renormalization group that uses dimensional regularization, and says the flow-equation solutions match the field-theory expressions. It gives a diagrammatic, non-perturbative argument for this, and works only in n = 4. It is a relevant lead, but it is not an all-orders proof. Its scope is limited to a truncated, non-perturbative approximation. Section 5 gives a diagrammatic non-perturbative proof that the solutions of the ERG equations coincides with the expression for these functions given in field theory.
- **Keller, Kopper, and Schophaus (hep-th/9605137)** extend the flow-equation method to Minkowski space and prove perturbative renormalizability of massive φ⁴ theory. They use Bogoliubov-Parasiuk-style subtraction at zero momentum, not minimal subtraction in dimensional regularization. In 1966 Hepp used the Bogoliubov-Parasiuk subtraction method, which corresponds to imposing renormalization conditions at 0 momentum, to prove the perturbative renormalizability of a relativistic massive scalar field theory.
- **Zambelli et al. (arXiv:2009.03255)** look at how regulators in the functional renormalization group equation can reproduce dimensional regularization with modified minimal subtraction at one and two loops, in scalar theories only. Working with scalar field theories, we discuss choices of regulator that, inserted in the functional renormalization group equation, reproduce the results of dimensional regularization at one and two loops.
- **Naud, Nemenman, Van Raamsdonk, and Periwal (hep-th/9802181)** show renormalizability with minimal subtraction through the Callan-Symanzik equation, without normalization conditions. The paper covers φ⁴ theory and quantum electrodynamics, not Yang-Mills. It is shown that demanding that the renormalization group functions take the form required for minimal subtraction allows one to prove renormalizability using the Callan-Symanzik equation, without imposing normalization conditions.

For the specific all-orders, massless Yang-Mills, nonexceptional-momenta claim, I'd search for Keller/Kopper work on massless gauge theories or Salmhofer's renormalization papers, and check arXiv listings directly.


````

### TOOL RESULT  2026-12-29T02:03:49

````
Web search results for query: "OpenAI Yang-Mills Lean formalization perturbative reference MS-bar all orders identification conventional dimensional regularization City.L0 Landau gauge proof"

Links: [{"title":"YM Mass Gap Status 2026 11 30","url":"https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf"},{"title":"Published May 28, 2026 | Version v23","url":"https://zenodo.org/records/20432205"},{"title":"yang mills group publish openai lean code","url":"https://cryptobriefing.com/yang-mills-group-publish-openai-lean-code/"},{"title":"OpenAI Claims Proofs of Yang-Mills Existence and ETH Refutation","url":"https://letsdatascience.com/news/openai-claims-proofs-of-yang-mills-existence-and-eth-refutat-3ded6200"},{"title":"openai yang mills proof confirmed mass gap open","url":"https://pasqualepillitteri.it/en/news/32547/openai-yang-mills-proof-confirmed-mass-gap-open"},{"title":"Roadmap for proving the Yang--Mills gap with the Tensor Renormalization Group","url":"https://arxiv.org/pdf/2612.06189"},{"title":"Zulip Chat Archive","url":"https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/OpenAI.20Result.20in.20Theoretical.20Physics.html"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.15770"},{"title":"kingy.ai","url":"https://kingy.ai/?p=937310"},{"title":"Axioms for physical reasoning: codifying the Seiberg--Witten solution in Lean","url":"https://arxiv.org/pdf/2607.06379"}]

The search did not turn up anything on the specific points you asked about: MS-bar identification, dimensional regularization, or a Landau gauge proof. The results cover the broader OpenAI Yang-Mills claim, and they say the perturbative comparison is still open.

- **Status of the claim:** OpenAI announced on October 26, 2026 a proof that pure Yang-Mills theory exists. It finished the Lean formalization of Yang-Mills existence on October 16. The Gross-led Yang-Mills Working Group published the Lean code and a validation document on November 10, 2026. The theory's existence is proven, the Clay Prize mass gap is not.
- **Perturbative agreement is unresolved:** A November 30 status PDF from the nLab lists full agreement with perturbation theory (under review) as an open question, alongside the mass gap. A separate analysis says that it is not shown that the OPE matches the perturbative predictions.
- **Degree vs. loop order:** One analysis notes that a bound for truncations at every field degree does not mean that every perturbative loop coefficient has been calculated or matched. It also says degree describes the field labels used in the expansion; loop order describes a different perturbative bookkeeping scheme.
- **What Lean verification covers:** Formal verification establishes that the proof leads from the definitions to the written statement, using only the permitted axioms. Validation is a separate question: whether that statement really expresses the Yang-Mills construction that was intended.
- **Availability:** The 1147-page manuscript containing the informal proof has not been released, so the natural-language argument is not publicly checkable yet.

I found no source on MS-bar scheme matching, dimensional regularization, or a Landau gauge treatment in the OpenAI work. The sources are news articles, a status note, and a Lean community thread. Some of the results are unrelated, such as a conditional exercise on a hypothetical mass gap. For the technical details, the original GitHub repositories (OpenAI-YM-20261028 and the yang-mills-group repositories) and the validation assessment would be the places to check.


````

### TOOL CALL Bash  2026-12-29T02:03:57

````
command:
cd /WORK/PC-8100049; T=/TOOLS/read_paper.py; for a in 1704.06799 2009.03255 2202.03294 2403.17056; do (timeout 60 python3 -I $T $a > /tmp/p_$a.txt 2>&1) & done; wait; for a in 1704.06799 2009.03255 2202.03294 2403.17056; do sed -n '2,9p' /tmp/p_$a.txt | cut -c1-900; done; timeout 50 python3 -I $T 1704.06799 --grep "exceptional" | cut -c1-260 | head -8; timeout 50 python3 -I $T hep-th/0612294 --grep "conjecture" | cut -c1-260 | head -5; for n in 4998 6848 7308; do python3 -I - $n <<'E'
import json,sys
for x in json.load(open('input/related_issues.json')):
    if str(x['number'])==sys.argv[1]:
        b=x['body']; i=b.find('remain'); print(sys.argv[1],x['title'][:160]); 
        for k in ('raw','City.L0','all-order','all order'):
            j=b.find(k); 
            if j>=0: print('  ',k,':',b[max(0,j-150):j+200].replace('\n',' '))
E
done

description:
Open the closest published papers and issues

timeout:
120000
````

### TOOL CALL WebFetch  2026-12-29T02:03:58

````
url:
https://ncatlab.org/nlab/files/YM-Mass-Gap-Status_2026-11-30.pdf

prompt:
Quote verbatim every sentence about agreement with perturbation theory, MS-bar, dimensional regularization, or OPE matching, and say whether it is listed as open.
````

### TOOL RESULT  2026-12-29T02:04:00

````
[1]   Done                    ( timeout 60 python3 -I $T $a > /tmp/p_$a.txt 2>&1 )
[3]-  Done                    ( timeout 60 python3 -I $T $a > /tmp/p_$a.txt 2>&1 )
[4]+  Done                    ( timeout 60 python3 -I $T $a > /tmp/p_$a.txt 2>&1 )
[2]+  Done                    ( timeout 60 python3 -I $T $a > /tmp/p_$a.txt 2>&1 )
# Renormalization of SU(2) Yang-Mills theory with Flow Equations

arXiv:1704.06799 (fetched 2026-12-29)

## Abstract

We give a proof of perturbative renormalizability of SU(2) Yang--Mills theory in four-dimensional Euclidean space which is based on the Flow Equations of the renormalization group. The main motivation is to present a proof which does not make appear mathematically undefined objects (as for example dimensionally regularized generating functionals), which permits to parametrize the theory in terms of {\it physical} renormalization conditions, and which allows to control the singularities of the correlation functions of the theory in the infrared domain. Thus a large part of the proof is dedicated to bounds on massless correlation functions.

# Functional Renormalization and $\overline{\text{MS}}$

arXiv:2009.03255 (fetched 2026-12-29)

## Abstract

Working with scalar field theories, we discuss choices of regulator that, inserted in the functional renormalization group equation, reproduce the results of dimensional regularization at one and two loops. The resulting flow equations can be seen as nonperturbative extensions of the $\overline{\text{MS}}\,$ scheme. We support this claim by recovering all the multicritical models in two dimensions. We discuss a possible generalization to any dimension. Finally, we show that the method also preserves nonlinearly realized symmetries, which is a definite advantage with respect to other regulators.

# The exact renormalization group and dimensional regularization

arXiv:2202.03294 (fetched 2026-12-29)

## Abstract

The exact renormalization group (ERG) is formulated implementing the decimation of degrees of freedom by means of a particular momentum integration measure. The definition of this measure involves a distribution that links this decimation process with the dimensional regularization technique employed in field theory calculations. Taking the dimension d=4-\epsilon, the one loop solutions to the ERG equations for the scalar field theory in this scheme are shown to coincide with the dimensionally regularized perturbative field theory calculation in the limit \mu\to0, if a particular relation between the scale parameter \mu and \epsilon is employed. In general, it is shown that in this scheme the solutions to the ERG equations for the proper functions coincide when \mu\to0 with the complete diagrammatic contributions appearing in field theory for these functions and this theory, provided tha

# Four-gluon vertex from the Curci-Ferrari model at one-loop order

arXiv:2403.17056 (fetched 2026-12-28)

## Abstract

We compute the four-gluon vertex from the Curci-Ferrari model at one-loop order for a collinear configuration. Our results display a good agreement with the first lattice data for this vertex, released very recently ( arXiv:2401.12008 ). A noteworthy novelty of our work is that we can provide analytical expressions for the four-gluon vertex in collinear configurations, together with a renormalization scheme that allows us to perform reliable perturbative computations even in the infrared regime. We observe an infrared suppression in the form factor associated with the tree-level four-gluon tensor with a possible zero-crossing in the deep infrared which demands new lattice investigations to be confirmed. Moreover, we report an infrared divergence in the completely symmetric tensor form factor due to the ghost-loop contributions. These results come as predictions since previous two-point c

   70: and nonexceptional momenta.
   74: from the bounds follow the existence of the IR limit of 1PI functions at nonexceptional momenta and the ex
[... 3719 more characters cut ...]
````

### TOOL RESULT  2026-12-29T02:04:04

````
I couldn't find any sentences about agreement with perturbation theory, MS-bar, dimensional regularization, or OPE matching, so I have no quotes to provide and can't say whether any are listed as open.

The content you pasted is a raw PDF file. Its text is stored in compressed (FlateDecode) streams, which appear here as unreadable binary. The only readable parts are PDF object syntax, such as form XObject and font definitions. If you paste the document's extracted text, or the decompressed page content, I can search it and quote the relevant sentences, keeping each quote within the 125-character limit.

[Binary content (application/pdf, 57.8KB) also saved to [agent-state path redacted]
````

### TOOL CALL Bash  2026-12-29T02:04:40

````
command:
cd /WORK/PC-8100049; rm -r out/src out/runs; python3 - <<'E'
p='out/proof.md'; s=open(p).read()
a="* Public issues #4998, #6848, #7308 and #8892"
assert s.count(a)==1
s=s.replace(a,"""* Published work. Efremov, Guida and Kopper (arXiv:1704.06799) prove renormalizability of SU(2) Yang-Mills theory with flow equations and bounds for massless correlation functions at nonexceptional momenta. They avoid dimensional regularization on purpose. The bounds in Section 6 are of this type, but at fixed complex dimension and for the source flow. Sonoda (arXiv:hep-th/0612294) conjectures the equivalence of a flow-equation parameterization with MS for the phi^4 theory. Baldazzi, Percacci and Zambelli (arXiv:2009.03255) reproduce MS-bar for scalar theories at one and two loops with special regulators. Trinchero (arXiv:2202.03294) uses a momentum measure tied to dimensional regularization for a scalar theory. None of them treats this reference or all-order MS-bar in Yang-Mills theory with an infrared cut-off.
"""+a)
open(p,'w').write(s)
open('out/README.md','w').write("""# The submitted Yang-Mills perturbative reference equals conventional Landau-gauge MS-bar at every order

Problem PC-141, block YM-D8. Source: `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`.

## Result

For every admitted gauge group, every fixed order, arity, finite input list, OPE output cutoff and separated shape, the submitted graph coefficients C^X_{n,k} and OPE coefficients equal those of conventional dimensional renormalization in Landau gauge, after the same conversion into scheme X. The conventional side is defined independently: massless propagators, D = 4 - 2e, Speer's analytic continuation of the parametric integrals, and minimal local pole counterterms.

The two sides take their limits in opposite order. The source subtracts poles with an infrared cut-off rho, sets e = 0, and then sends rho to infinity. The conventional calculation has no cut-off and sends e to 0 at the end. The proof shows that the order does not matter:

1. At fixed e != 0 the source kernels are the D-dimensional Feynman graphs with cut-off lines.
2. The flow in rho gives infrared bounds at fixed e != 0, so the limit rho to infinity exists on a small circle in the e-plane.
3. A Mellin expansion shows that this limit is the massless dimensionally regularized value. No other term can mix with it, since every other power of rho depends on e.
4. The maximum principle carries the convergence to e = 0. Finiteness and locality then fix the counterterms uniquely, so they are the MS-bar ones. Overlapping subtractions need no separate graph counting.

## Claims

1. The split radial closure rule of the source is D-dimensional Gaussian integration, with trace D, in every test sector. (Lemma 1, tested in sectors 0 to 3 at noninteger D.)
2. The line, vertex and sign rules of the source are the Landau-gauge Yang-Mills and ghost rules for the weight exp(-S). (Lemma 2, tested in exact arithmetic for SU(2).)
3. At every order the source counterterms, for the action and for each operator insertion, are the MS-bar counterterms, and the amputated kernels at nonexceptional momenta converge to the conventional ones. (Theorem A, tested at two loops: with the cut-off lines the nested ghost graphs have the massless poles, total 95/96 and -35/32 in units of the squared adjoint Casimir and (g^2/16 pi^2)^2, in agreement with the published anomalous dimension.)
4. At every order the correlation coefficients at separated points agree, and with them C^X and the OPE coefficients. (Theorem B and Corollary, tested on the constant term of a two-loop pinned graph and on the order g^2 gluon correlation at finite rho.)
5. Two D-dimensional representatives of one operator that agree at D = 4 give MS-bar insertions that differ by constant finite coefficients. This treats evanescent terms. (Theorem C, tested on a one-loop example.)

The all-order statements rest on the written proof in `proof.md`. The program tests consequences of them and does not prove them.

## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy, scipy, sympy and mpmath, runs about 35 seconds on one core, prints one line per claim and exits with 0 only if all pass. Each claim has a negative control. The saved output is `check_output.txt`.

## What the result relies on, and what stays open

* The proof uses definitions and theorems of the pinned Lean source, listed with file names in Section 1 of `proof.md`. They were read, not recompiled. The new argument is a written proof and is not formalized in Lean.
* Contact terms at coinciding points, exceptional momenta and on-shell limits are not covered. The block statement asks for separated shapes.
* The same D-dimensional representative of each operator is used on both sides. Claim 5 says what changes otherwise.
* The result does not derive Ward identities or a stress-tensor normalization. It shows that both sides have the same coefficients, so such identities hold on both sides or on neither.
* The test of the ghost loop signs covers two and three gluon legs. A test with four legs was too slow and is not claimed.

## Closest earlier statements

* The group's informal manuscript claims agreement with MS-bar at every order (Theorem 87.1). Its Section 85.2 argues that specialization and the infrared limit commute for a target that is itself defined with an infrared cut-off. The outline of steps 2 and 4 is similar. New here are the identification of the Lean objects, the independent massless target with step 3, the uniqueness argument for all counterterms, the amputated kernels, and Theorem C.
* The group's assessment says that the all-order comparison with conventional dimensional renormalization "is not finished".
* Public issue #6433 withdrew an earlier all-order identification and calls it open. This result proves it.
""")
open('out/sources.md','w').write("""# Sources opened

* Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit c1bb5a5566b2bad9d593980d470439f815895317, https://github.com/yang-mills-group/OpenAI-YM-20261104 . Used: `ScaleForest/Glue.lean`, `Arc/Pumps.lean`, `Rock/Stone.lean`, `Arts/Tall.lean` (closure rule), `Swirl/LandLine.lean`, `City/Lines.lean` (lines), `Motif/*.lean` (vertices), `Graphical/Lines.lean`, `Graphical/ManyRoot.lean`, `Graphical/Panels.lean`, `Graphical/Leading.lean`, `Dock/Earn.lean`, `Dock/Recipes.lean`, `Dock/Assembly.lean`, `Pearl/*.lean` (flow, counterterms, clusters, limits), `YangMills/PerturbativeMatching/*.lean` and `MSConversion.lean` (public coefficients and conversion).
* Assessment texts in `yang-mills-group/submissions`, commit 923ac56b962c3981c9068f0b47ef47eb6ae3e9d7, https://github.com/yang-mills-group/submissions . Used: statement that the all-order comparison is not finished, list of open comparison items.
* Informal manuscript of the group (PDF from the same organization). Used: Sections 79 to 87, in particular 82, 85.2 and Theorem 87.1, as the closest earlier statement.
* V. A. Smirnov and coauthor, On the status of expansion by regions, arXiv:1809.04325, https://arxiv.org/abs/1809.04325 . Used: Section 3, definition of dimensionally regularized massless integrals after Speer.
* Hepp and Speer Sectors within Modern Strategies of Sector Decomposition, arXiv:0812.4700, https://arxiv.org/abs/0812.4700 . Used: abstract and introduction, sectors at Euclidean momenta.
* Toric geometry and regularization of Feynman integrals, arXiv:1806.01086, https://arxiv.org/abs/1806.01086 . Used: abstract and the section on Speer sectors.
* K. G. Chetyrkin, Four-loop renormalization of QCD, arXiv:hep-ph/0405193, https://arxiv.org/abs/hep-ph/0405193 . Used: Landau-gauge values (gamma_3^c)_0 = -9/4 and (gamma_3^c)_1 = -285/16 at n_f = 0.
* Efremov, Guida, Kopper, Renormalization of SU(2) Yang-Mills theory with Flow Equations, arXiv:1704.06799, https://arxiv.org/abs/1704.06799 . Used: abstract and introduction, bounds at nonexceptional momenta.
* H. Sonoda, On the relation between RG and ERG, arXiv:hep-th/0612294, https://arxiv.org/abs/hep-th/0612294 . Used: abstract, conjectured equivalence with MS.
* Baldazzi, Percacci, Zambelli, Functional Renormalization and MS-bar, arXiv:2009.03255, https://arxiv.org/abs/2009.03255 . Used: abstract.
* R. Trinchero, The exact renormalization group and dimensional regularization, arXiv:2202.03294, https://arxiv.org/abs/2202.03294 . Used: abstract.
* Public issues of the Physics Commons on PC-141: #4220, #4998, #6433, #6848, #7308, #8892. Used: comparison of scope. #6433 for the statement that the raw identification is open.
""")
E
for a in 1809.04325 hep-th/0612294 2202.03294 1704.06799 0812.4700 1806.01086; do f=/PAPERS/$(echo $a | tr '/-' '__' ).txt; ls $f >/dev/null 2>&1 && sed -n '14,32p' $f | tr '\n' '|' | cut -c1-330; echo; done

description:
Write README and sources, and check author names
````

### TOOL RESULT  2026-12-29T02:04:40

````
1||e-mail: [email redacted] 2 2|2||e-mail: [email redacted] 3 3|3||e-mail: [email redacted]||# On the status of expansion by regions||Journal: Eur. Phys. J. C||Tatiana Yu. Semenova e1,addr1||Affiliation: Department of Mechanics and Mathematics, Moscow State University,|119992 Moscow, Russia||

|H Sonoda||Affiliation: Physics Department, Kobe University, Kobe 657-8501, Japan||Email: [email redacted]||###### Abstract||We discuss how the ordinary renormalization group (RG) equations arise|in the context of Wilson’s exact renormalization group (ERG) as|formulated by Polchinski. We consider the $\phi^{4}$ theory in f

|Address: Instituto Balseiro and Centro Atómico Bariloche||Date: 05/11/2021||###### Abstract.||The exact renormalization group(ERG) is formulated implementing the|decimation of degrees of freedom by means of a particular momentum|integration measure. The definition of this measure involves a distribution|that links this decimat

Alexander N. Efremov||Université Paris-Saclay , Doctoral School ED564 ,||CPHT, Ecole Polytechnique, F-91128 Palaiseau, France.||[email redacted]||Riccardo Guida||Institut de Physique Théorique, Université Paris-Saclay, CEA, CNRS,||F-91191 Gif-sur-Yvette, France||ORCID iD : orcid.org/0000-0002-2854-7214||ResearcherID : N-7

1||E-mail: [email redacted]||Scientific Research|Computing Center of Moscow State University||and||V.A. Smirnov 2 2|2||E-mail: [email redacted]||Nuclear Physics Institute of Moscow State University||Abstract||Hepp and Speer sectors were successfully used in the sixties and seventies|

Schultka||Note: [email redacted]||August 24, 2026||###### Abstract||We study multivariate Mellin transforms of Laurent polynomials by considering special toric|compactifications which make their singular structure apparent. This gives a precise description|of their convergence domain, refining results of Nilsson, Passa
````

## ASSISTANT  2026-12-29T02:05:28

The source list contains file names and titles I wrote from memory, so I'm checking them against the actual files. I'm also rereading the proof once in full.

### TOOL CALL Bash  2026-12-29T02:05:32

````
command:
cd /WORK/PC-8100049; date -u; ls -la dl dl/L | head -20; for f in ScaleForest/Glue Arc/Pumps Rock/Stone Arts/Tall Swirl/LandLine City/Lines Graphical/Lines Graphical/ManyRoot Graphical/Panels Graphical/Leading Dock/Earn Dock/Recipes Dock/Assembly MSConversion; do n=$(find -L dl -path "*$f.lean" | head -1); echo "$f -> ${n:-MISSING}"; done; find -L dl -type d \( -name Motif -o -name Pearl -o -name PerturbativeMatching \); for a in 1704.06799 hep-th/0612294 2202.03294 2009.03255 0812.4700 1806.01086 1809.04325 hep-ph/0405193; do echo "== $a"; python3 -I /TOOLS/read_paper.py $a 2>/dev/null | head -5 | cut -c1-250; done; grep -nE "^ *(79|8[0-7])(\.[0-9])? +[A-Z]" dl/informal/m.txt | head -40; grep -no "[^ ]*\.lean" out/proof.md | sort -t: -k2 -u | head -60

description:
Check source file names, paper titles and manuscript section numbers
````

### TOOL RESULT  2026-12-29T02:05:33

````
Tue Dec 29 02:05:32 UTC 2026
lrwxrwxrwx 1 user user    8 Dec 29 01:24 dl/L -> src/lean

dl:
total 32
drwxrwxr-x 8 user user 4096 Dec 29 01:29 .
drwxrwxr-x 6 user user 4096 Dec 29 01:28 ..
lrwxrwxrwx 1 user user    8 Dec 29 01:24 L -> src/lean
drwxrwxr-x 2 user user 4096 Dec 29 01:15 api
drwxrwxr-x 2 user user 4096 Dec 29 01:40 informal
drwxrwxr-x 2 user user 4096 Dec 29 01:24 lean0
drwxrwxr-x 2 user user 4096 Dec 29 01:33 more
drwxr-x--- 3 user user 4096 Dec 29 01:24 src
drwxrwxr-x 2 user user 4096 Dec 29 01:22 subs
ScaleForest/Glue -> dl/L/YM/MS/ScaleForest/Glue.lean
Arc/Pumps -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Arc/Pumps.lean
Rock/Stone -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Rock/Stone.lean
Arts/Tall -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Arts/Tall.lean
Swirl/LandLine -> dl/L/YM/MS/Swirl/LandLine.lean
City/Lines -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/City/Lines.lean
Graphical/Lines -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Lines.lean
Graphical/ManyRoot -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/ManyRoot.lean
Graphical/Panels -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Panels.lean
Graphical/Leading -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean
Dock/Earn -> dl/L/YM/MS/Dock/Earn.lean
Dock/Recipes -> dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean
Dock/Assembly -> dl/L/YM/MS/Dock/Assembly.lean
MSConversion -> dl/L/MSConversion.lean
dl/L/YangMills/PerturbativeMatching
dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Pearl
dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Motif
dl/L/YM/MS/Pearl
dl/L/YM/MS/Motif
dl/src/lean/YangMills/PerturbativeMatching
dl/src/lean/YangMills/WilsonProof/NativeSupport/YM/MS/Pearl
dl/src/lean/YangMills/WilsonProof/NativeSupport/YM/MS/Motif
dl/src/lean/YM/MS/Pearl
dl/src/lean/YM/MS/Motif
== 1704.06799
cache file: /PAPERS/1704.06799.txt (5753 lines)
# Renormalization of SU(2) Yang-Mills theory with Flow Equations

arXiv:1704.06799 (fetched 2026-12-29)

== hep-th/0612294
cache file: /PAPERS/hep_th_0612294.txt (1317 lines)
# On the relation between RG and ERG

arXiv:hep-th/0612294 (fetched 2026-12-29)

== 2202.03294
cache file: /PAPERS/2202.03294.txt (1435 lines)
# The exact renormalization group and dimensional regularization

arXiv:2202.03294 (fetched 2026-12-29)

== 2009.03255
cache file: /PAPERS/2009.03255.txt (4974 lines)
# Functional Renormalization and $\overline{\text{MS}}$

arXiv:2009.03255 (fetched 2026-12-29)

== 0812.4700
cache file: /PAPERS/0812.4700.txt (754 lines)
# Hepp and Speer Sectors within Modern Strategies of Sector Decomposition

arXiv:0812.4700 (fetched 2026-12-29)

== 1806.01086
cache file: /PAPERS/1806.01086.txt (3125 lines)
# Toric geometry and regularization of Feynman integrals

arXiv:1806.01086 (fetched 2026-12-29)

== 1809.04325
cache file: /PAPERS/1809.04325.txt (1381 lines)
# On the status of expansion by regions

arXiv:1809.04325 (fetched 2026-12-29)

== hep-ph/0405193
cache file: /PAPERS/hep_ph_0405193.txt (1010 lines)
# Four-loop renormalization of QCD: full set of renormalization constants and anomalous dimensions

arXiv:hep-ph/0405193 (fetched 2026-12-29)

grep: dl/informal/m.txt: binary file matches
40:`Dock/Earn.lean
40:`Graphical/Leading.lean
50:`Graphical/ManyRoot.lean
57:`Graphical/Panels.lean
59:`MSConversion.lean
29:`Motif/Receipt.lean
59:`Reference.lean
61:`ScaleForest/Glue.lean
23:`Swirl/LandLine.lean
57:`YangMills/PerturbativeMatching/GraphCoefficients.lean
````

### TOOL CALL Bash  2026-12-29T02:05:33

````
command:
cd /WORK/PC-8100049; wc out/proof.md; sed -n '1,150p' out/proof.md

description:
Reread the first half of the proof
````

### TOOL RESULT  2026-12-29T02:05:33

````
306  9093 49475 out/proof.md
# The submitted perturbative Yang-Mills reference is conventional Landau-gauge MS-bar

Problem PC-141, block YM-D8. All file names below refer to the pinned Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`. "The assessment" is `november-matching-assessment.tex` in `yang-mills-group/submissions`, commit `923ac56b962c3981c9068f0b47ef47eb6ae3e9d7`.

## 0. Statement

Let G be an admitted (compact, simple) gauge group. Write D = 4 + 2z = 4 - 2e. Let n be the order in the coupling g.

**Theorem A (counterterms and amputated kernels).** At every order n the bulk counterterms of the source (`bulkCT`) are the MS-bar counterterms of massless Landau-gauge Yang-Mills theory in D dimensions, and for every operator label the mark counterterms of the source (`sectorCT`) are the MS-bar counterterms of the insertion of that operator, taken with the same D-dimensional representative. For Euclidean momenta p in R^4 with no vanishing proper partial sum, the renormalized source kernel at infrared length rho converges for rho to infinity to the conventional renormalized massless amputated connected kernel. For every eta > 0 the error is O(rho^(-2+eta)).

**Theorem B (correlations).** For every finite set S of insertions at distinct points x_i in R^4, all operator labels and every order n, the submitted coefficient `irRemoved` (first z to 0 at finite rho, then rho to infinity) equals the conventional renormalized coefficient (first the massless D-dimensional integral, then z to 0). For at least two insertions the error at finite rho is O(rho^(-1+eta)) for every eta > 0, locally uniformly in the separated points and with all derivatives in the points. The same equality holds for the assembled moments `fullGraph`, that is for `graphCorrelation`.

**Corollary.** For each admitted gauge group, every fixed order, arity, finite input list, OPE output cutoff and separated shape, the submitted scheme-X coefficients C^X_{n,k} and the submitted OPE coefficients equal those computed from conventional Landau-gauge MS-bar with the same conversion into scheme X.

**Theorem C (evanescent freedom of the operator basis).** Let two D-dimensional representatives of one operator of dimension h agree at D = 4. Their MS-bar insertions differ by a finite combination, with constant coefficients of positive order in g, of the MS-bar insertions of the local monomials of dimension h. The coefficients do not depend on the momenta, the points, the infrared length or the renormalization mass.

What is used from the source is listed in Section 1. These are definitions and theorems that were read in the pinned repository. They were not recompiled here. Contact terms (coinciding points) are not covered. Section 11 lists the limits of the result.

## 1. The source objects

Kernels are functions of a list of legs (field component, colour, momentum). They are the coefficients of the logarithm of the density, with weight exp(-S). Fields are the gauge field A (mass 1), the ghost c (mass 1), the source K of the gauge field (mass 2) and the source of the ghost (mass 2). In Landau gauge K carries minus the derivative of the antighost. The mass of a list is the sum of the masses of its legs. A page l is a kernel with l explicit loop integrations.

**(S1) Lines.** `Tail` in `Swirl/LandLine.lean`: the gluon line is P_ij(k)/k^4 with P = k^2 delta - k k, and the line between c and K_j is i k_j/k^2. The line at infrared length rho is C_rho(k) = (1 - H(rho^2 k^2)) Tail(k), H(u) = (1+u) exp(-u). This is `Fuel` without its factor 1/2, and `swing` proves that its rho-derivative is `L0` (with the same factor). Since the integral of a exp(-a k^2) over a in [0,T] equals (1 - H(T k^2))/k^4,

    C_rho(k) = int_0^{rho^2} a N(k) exp(-a k^2) da,   N = P_ij(k)  or  N = i k^2 k_j .      (1.1)

The shell is C'_rho = d C_rho / d log rho = 2 rho^4 N(k) exp(-rho^2 k^2). Both vanish at k = 0.

**(S2) Vertices.** `Motif/Receipt.le
[... 17438 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:05:34

````
command:
cd /WORK/PC-8100049; sed -n '151,330p' out/proof.md

description:
Reread the second half of the proof
````

### TOOL RESULT  2026-12-29T02:05:34

````
M continues meromorphically in s and z by Taylor expansion in the t_j. Its poles in s are at s = s_j + k with j* <= j < E and k >= 0. Away from the poles M grows at most polynomially in Im s on vertical strips, since W^(-s) and its t-derivatives do, by w_0 <= W <= w_1. Gamma(s) decays exponentially. Now continue in z to the given value along a path on which no s_j or s_E with positive loop number takes a value in {0,-1,...}. The left poles s = -k of Gamma never meet the right poles s_j + k', s_E, so the contour can be deformed to separate them. Then move the contour to the right across all right poles with real part below a large number. The pole at s = s_E gives Gamma(s_E) M(s_E). The pole at s = s_j + k gives T^(s_E - s_j - k), with powers of log T if several poles coincide. Its exponent is

    b = n_E - n_j - k - z (L - L_j).

By the claim L - L_j >= 1. For 0 < |z| < z_0 the number z(L - L_j) is not an integer, so b is not 0. For the same reason M is regular at s_E. So

    I_inf = sum over sectors and terms of Gamma(s_E) M(s_E).                              (4.4)

This is the massless value: for T = infinity the t_E integral of t_E^(s_E - 1) exp(-t_E tau W) is Gamma(s_E)(tau W)^(-s_E), and (4.4) is the resulting projective integral with every power of t_j continued separately. If the lines get auxiliary exponents l_e, then s_j is replaced by s_j + sum of l_e over c_j. The result is meromorphic in (l, z) and regular at l = 0, because none of the factors s_j + k (j < j*) and s_j - s_E + k (j* <= j < E) vanishes at l = 0. In a domain of absolute convergence it is the integral over all a_e in [0,infinity). So (4.4) is the analytic continuation of (C2).

Case P. Now u = W/(tau t_E). Use Re s = c large. The integrals

    I_T = (1/2 pi i) int ds Gamma(s) M(s) T^(s_E + s)/(s_E + s),
    M(s) = int prod_{j<j*} t_j^(s_j-1) prod_{j*<=j<E} t_j^(s_j+s-1) G W^(-s) dt               (4.5)

converge for large c in the variables t_j with j >= j*, and are continued in s_j for j < j*. So (4.5) holds directly for 0 < |z| < z_0. Move the contour to the left. The pole at s = -s_E gives

    I_inf = sum of Gamma(-s_E) M(-s_E),                                                   (4.6)

which is the massless value as before. The other poles are at s = -k, with exponent b = n_E - k - zL, and at s = -s_j - k, with exponent b = n_E - n_j - k - z(L - L_j). Here L >= 1, since two identified points in a connected graph give a loop of Gamma*. By the claim the exponents are never 0, and M and Gamma are regular at -s_E. QED

Remark. If a graph contains a part without external data that is attached at one vertex only, the graph is a product, and that part is a constant times T^b with b = n - z l, l >= 1. All exponents of the product then keep a nonzero coefficient of z, so I_inf = 0. This is the usual rule that scaleless parts vanish.

Remark. Single graphs can have terms with positive real part of b. The first part of claim 4 in `verify.py` shows this for a two-loop graph, whose cut-off value grows while its constant term is the massless value. For the sum of all graphs of a given order such terms cancel. This will follow from the flow equation in Section 6.

**Lemma 5.** Let finitely many distinct b_i be nonzero and let I(T) = I_0 + sum_i Q_i(log T) T^(b_i) + o(1) with polynomials Q_i. If I(T) has a limit for T to infinity, the limit is I_0.

*Proof.* Terms with Re b_i < 0 tend to 0. Put x = log T. The function sum over Re b_i >= 0 of Q_i(x) exp(b_i x) converges to a constant q for x to infinity. Divide by x^m exp(b x), with b the largest real part and m the largest degree at this real part. The leading part is a trigonometric sum with distinct frequencies, whose mean square is the sum of the squares of its coefficients. If b > 0 or m > 0 the quotient tends to 0, so these coefficients vanish, a contradiction. So only terms with constant Q_i and purely imaginary nonzero b_i are left. Then sum q_i exp(b_i x) - q tends to 0, and its mean square is sum |q_i|^2
[... 24063 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:06:04

````
command:
cd /WORK/PC-8100049; P=/PAPERS
python3 -I - <<'E'
import json
d=json.load(open('input/problem.json'))
print(d.keys())
def walk(o,p=''):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'/%d'%i)
    elif isinstance(o,str) and ('YM-D8' in o or 'YM-D8' in p): print(p,':',o[:200].replace('\n',' '), len(o))
walk(d)
E
grep -rn "YM-D8" notes_statement.md notes_plan.md | cut -c1-300 | head -12
sed -n 474,512p $P/1809.04325.txt
grep -aoE "Section 8[0-9](\.[0-9])?|Theorem 87\.1" dl/informal/m.txt | sort | uniq -c | head -30
grep -naE "^(8[0-7])(\.[0-9]+)? " dl/informal/m.txt | head -30
grep -na "resolving that ambiguity" -B3 -A2 dl/informal/m.txt | cut -c1-300

description:
Check the block text, the Speer quote and manuscript sections
````

### TOOL RESULT  2026-12-29T02:06:04

````
dict_keys(['no', 'id', 'title', 'type', 'field', 'status', 'parent', 'block', 'statement', 'note'])
/title : YM-D8: Identify the submitted perturbative reference with conventional MS-bar 77
/block : YM-D8 5
notes_statement.md:1:# Brief for the worker: YM-D8, one-loop identification
notes_plan.md:10:> and answer its most serious objection in the deliverables.
notes_plan.md:11:> For the public issue search use the parent number PC-141 and look for YM-D8 in the titles. Several people post on this collection every day.
notes_plan.md:38:- YM-D8 asks for the identification of the submitted graph reference with conventional dimensional renormalization, recorded by loop order. All entries on the graph side so far are single diagrams: ghost bubble, gluon bubble, ghost box.
notes_plan.md:84:- The block's named observables are correlations of gauge-invariant fields in scheme X. Theorem B is about unmarked amputated kernels before X. Say this in the title and the first paragraph. Do not write "YM-D8 solved".
Let us now remember that there is a mathematical definition of a dimensionally regularized Feynman integral
in the case where both ultraviolet and off-shell infrared divergences are present.
Speer defines [ 18 ] such an integral 7 7
7

without massless detachable subgraphs; this means that there are
no one-vertex-irreducible subgraphs with zero incoming momenta. The corresponding integrals would be
scaleless integrals. as an analytic continuation of the corresponding dimensionally and analytically regularized
integral, i.e. with all propagators $1/(-p_{l}^{2}+m^{2}-i0)$ replaced by $1/(-p_{l}^{2}+m^{2}-i0)^{1+\lambda_{l}}$,
from a domain of analytic regularization parameters $\lambda_{l}$ where the integral is absolutely convergent.
Moreover, Speer proves explicitly that such a domain of parameters $\lambda_{l}$ is non-empty.

To prove this statement Speer uses the Feynman parametric representation of so analytically and dimensionally
regularized Feynman integral

$\displaystyle\left(i\pi^{d/2}\right)^{h}\frac{\Gamma(n+\sum\lambda_{i}-hd/2)}{\prod_{i}\Gamma(1+\lambda_{i})}$

(16)

$\displaystyle\hskip-133.72795pt\times\int_{0}^{\infty}\ldots\int_{0}^{\infty}\,\prod_{i}x_{i}^{\lambda_{i}}U^{n+\sum\lambda_{i}-(h+1)d/2}F^{hd/2-n-\sum\lambda_{i}}$

$\displaystyle\hskip-133.72795pt\times\delta\left(\sum x_{i}-1\right)\,{\rm d}x_{1}\ldots{\rm d}x_{n}\;,$

and performs an analysis of convergence of ( 16 )
using sector decompositions. The goal of historically first sector decompositions [ 17 , 18 ]
was to decompose a given parametric integral into sectors (subdomains) and then introduce new (sector)
variables in such a way that the singularities of the two basic polynomials
$U$ and $F$ become factorized, i.e. in the sector variables they take the form of
a product of the sector variables raised to some powers times a function which is analytic and non-zero at
zero values of the sector variables. As a result, the analysis of convergence reduces to
power counting of the sector variables and each sector contribution of the analytically and dimensionally regularized
integral ( 16 ) can be represented as a linear combination of products of typical factors
$1/(\varepsilon+\sum^{\prime}_{i}\lambda_{i})$ where $\varepsilon=(4-d)/2$ and the sum is taken over a partial subset of parameters $\lambda_{i}$.
After this, the singularities with respect to the regularization parameters are made manifest
and it becomes clear that integral ( 16 ) is a meromorphic function.
Speer suggests [ 18 ] to analytically continue this function to the point where all the $\lambda$-parameters are zero
and thereby define dimensionally regularized version of ( 1 )
even if there is no domain of $\varepsilon$ where ( 1 ) is convergent.

      2 Section 81
     13 Section 82
      1 Section 83
      1 Section 84
      3 Section 85
      2 Section 86
      3 Section 87
      1 Section 88
      6 Theorem 8
[... 653 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:06:07

````
command:
cd /WORK/PC-8100049; P=/PAPERS
grep -n -i "dimensional regulari" $P/1704.06799.txt | cut -c1-260 | head; echo ---; grep -n -i "nonexceptional\|non-exceptional" $P/1704.06799.txt | cut -c1-200 | head -5; echo ---; sed -n '20,40p' $P/hep_th_0612294.txt; grep -n -i "conjectur\|equivalen" $P/hep_th_0612294.txt | cut -c1-220 | head; echo ---; grep -n -A14 -i "abstract" $P/2009.03255.txt | head -24 | cut -c1-700; echo ---; grep -n -i -A12 "abstract" $P/2202.03294.txt | head -22 | cut -c1-400; grep -n "author\|Baldazzi\|Zambelli\|Trinchero" $P/2009.03255.txt $P/2202.03294.txt | head -8 | cut -c60-300
echo; echo TOLL; grep -rn "toll" dl/L/YM/MS/Dock/Earn.lean | head; grep -n "structure Joint" -A45 dl/L/YM/MS/Dock/Earn.lean | head -70

description:
Check paper summaries and the source finiteness structure
````

### TOOL RESULT  2026-12-29T02:06:07

````
---
70:and nonexceptional momenta.
74:from the bounds follow the existence of the IR limit of 1PI functions at nonexceptional momenta and the existence of the subsequent UV limit.
91:for nonexceptional external momenta. These bounds are an extension of those in [ GK11 ] and are established
98:for nonexceptional external momenta on removal of the cutoffs.
274:A momentum configuration $\vec{p}\in\mathbb{P}_{n}$ is said exceptional iff there exists a nonempty $S\subset[1:n-1]$ such that $\sum_{i\in S}p_{i}=0$. If this is not the case $\vec{p}$ is said no
---

###### Abstract

We discuss how the ordinary renormalization group (RG) equations arise
in the context of Wilson’s exact renormalization group (ERG) as
formulated by Polchinski. We consider the $\phi^{4}$ theory in four
dimensional euclidean space as an example, and introduce a particular
scheme of parameterizing the solutions of the ERG equations. By
analyzing the scalar composite operators of dimension two and four, we
show that the parameters obey mass independent RG equations. We
conjecture the equivalence of our parameterization scheme with the MS
scheme for dimensional regularization.

###### pacs
11.10.Gh, 11.10.Hi

## 1 Introduction

The exact renormalization group (ERG) was introduced by K. G. Wilson
as a proper language to define continuum limits in quantum field
theory. [ 1 ] A key ingredient is the theory space $\mathcal{S}$.
7:We discuss how the ordinary renormalization group (RG) equations arise in the context of Wilson's exact renormalization group (ERG) as formulated by Polchinski. We consider the phi4 theory in four dimensional euclidean
30:conjecture the equivalence of our parameterization scheme with the MS
111:equivalent. Let us denote the beta function of $\lambda$ as $\beta(\lambda)$, and the anomalous dimension of $m^{2}$ as $\beta_{m}(\lambda)$.
118:is physically equivalent to the flow $(m^{2},\lambda;\mu)$, but the
1016:regularization. [ 7 ] From this, we conjecture that $\beta,\beta_{m},\gamma$ in the Wegner-Houghton limit are the same to all
1020:have no other justification for this conjecture.
---
5:## Abstract
6-
7-Working with scalar field theories, we discuss choices of regulator that, inserted in the functional renormalization group equation, reproduce the results of dimensional regularization at one and two loops. The resulting flow equations can be seen as nonperturbative extensions of the $\overline{\text{MS}}\,$ scheme. We support this claim by recovering all the multicritical models in two dimensions. We discuss a possible generalization to any dimension. Finally, we show that the method also preserves nonlinearly realized symmetries, which is a definite advantage with respect to other regulators.
8-
9-Full text source: arxiv html
10-
11-Functional Renormalization
12-and $\overline{\text{MS}}\,$
13-
14-Alessio Baldazzi ∗ 1 1
15-1
16-
17-e-mail address: [email redacted] Roberto Percacci ∗ 2 2
18-2
19-
--
31:Abstract
32-
33-Working with scalar field theories,
34-we discuss choices of regulator that, inserted in the functional
35-renormalization group equation, reproduce the results
36-of dimensional regularization at one and two loops.
37-The resulting flow equations can be seen as nonperturbative
38-extensions of the $\overline{\text{MS}}\,$scheme.
---
5:## Abstract
6-
7-The exact renormalization group (ERG) is formulated implementing the decimation of degrees of freedom by means of a particular momentum integration measure. The definition of this measure involves a distribution that links this decimation process with the dimensional regularization technique employed in field theory calculations. Taking the dimension d=4-\epsilon, the one loop solutions to the E
8-
9-Full text source: arxiv html
10-
11-# The exact renormalization group and dimensional regularization Thanks: Supported by CONICET.
12-
13-Roberto Trinchero
14-
15-Address: Instituto Balseiro and Centro Atómico Bariloche
16-
17-Date: 05/11/2021
--
19:###### Abstract.
20-
21-The
[... 4671 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:06:14

````
command:
cd /WORK/PC-8100049; P=/PAPERS
python3 -I - <<'E'
import json
d=json.load(open('input/problem.json'))
for k in ('statement','note','status','type'): print(k,':',d[k],'\n')
E
grep -rnE "(def|abbrev|structure) (Stay|Return|Wind|Merg|mer|Cool|cone|Flats|Coat|pageZ|Live|Lift|Count|Home)\b" dl/L/YM/MS dl/L/YangMills/WilsonProof/NativeSupport/YM/MS | cut -c1-420
sed -n 76,100p $P/1704.06799.txt | cut -c1-300
grep -n -i "cutoff\|cut-off" $P/1704.06799.txt | head -5 | cut -c1-250

description:
Read the block statement and the source finiteness definitions
````

### TOOL RESULT  2026-12-29T02:06:14

````
statement : site_difficulty: research-level open

statement: For each admitted gauge group and the matched Wilson run of YM-D16, prove that the submitted graph coefficients $C^X_{n,k}$ and OPE coefficients equal those of independently defined conventional dimensional renormalization in Landau gauge, after the specified field and coupling conversion into scheme X, at every fixed order, arity, finite input and OPE output cutoff and separated shape. Use a consistent basis of renormalized composite operators and treat overlapping subtractions and evanescent terms.

open: Open: conventional all-orders coefficient and scale conversion, composite mixing, Ward and stress normalization, and contact terms. OpenAI's November manuscript claims agreement with MS-bar at every fixed order, in common field and coupling normalization; the group's AI-generated review defers full identification. Progress can be recorded by named observable and loop order: tree, one loop, two loops, higher. Examples are the separated connected two-point function of renormalized $\operatorname{tr}F^2$ and one named finite OPE coefficient. Each entry states the power of the coupling at which each loop contributes, the first predicted nonzero correction, the operator basis and mixing, the Landau-gauge MS-bar convention and its conversion into X, the finite-order remainder, and whether contact terms are covered. The ghost and gluon bubbles are component checks, and the box equality of YM-D12 is still open.

proved: YM-D16 supplies finite-order bounds relative to the submitted graph reference. The 25 November summary reports independent finite bubble comparisons. The projected four-leg evaluator in YM-D12 is a diagnostic of the reference; its equality would address one test within the comparison.

contributions_wanted: ["Independent diagram comparison, including certified low-order coefficients and explicit scheme conversion"]

depends_on: ["YM-D16", "YM-A9"]

refs: [{"title": "OpenAI Yang–Mills: November assessment", "venue": "25 November 2026 AI-generated summary under human supervision, with limited human review", "year": 2026, "url": "https://raw.githubusercontent.com/yang-mills-group/submissions/main/docs/assessments/november-4-assessment.pdf"}, {"title": "OpenAI Yang–Mills construction and perturbative matching, November submission", "venue": "Lean source, commit c1bb5a5566b2bad9d593980d470439f815895317", "year": 2026, "url": "https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317"}, {"title": "Continuum Yang–Mills theory", "venue": "1,147-page natural-language manuscript received 15 November 2026; submitter-reported alignment with Lean", "year": 2026, "url": "https://github.com/yang-mills-group/OpenAI-informal-20261115"}, {"title": "Fourth Statement by the Shepherding Committee", "venue": "KITP, 25 November 2026", "year": 2026, "url": "https://www.kitp.ucsb.edu/sites/default/files/4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf"}, {"title": "All-order bounds for correlation functions of gauge-invariant operators in Yang-Mills theory", "venue": "Journal of Mathematical Physics 57, 122301; perturbative flow-equation comparison", "year": 2016, "url": "https://arxiv.org/pdf/1511.09425v2"}, {"title": "All-orders perturbative matching: November 4 Yang–Mills submission", "venue": "Initial working assessment, not group-approved, AI generated by GPT Astra under human supervision, 25 November 2026, p. 1, pinned revision", "year": 2026, "url": "https://raw.githubusercontent.com/yang-mills-group/submissions/923ac56b962c3981c9068f0b47ef47eb6ae3e9d7/reviews/openai-20261104/docs/matching/november-matching-assessment.pdf"}] 

note : One block of the collection Yang-Mills (parent PC-141). The number is a placeholder of ours and never appears in public texts. Page: https://openrsi.foundation/openrsi-physics/yang-mills/ 

status : open 

type : block of a collection 

dl/L/YM/MS/Hem/Foundation.lean:38:def Home (F:Mob G)(h:ℕ): 
[... 3723 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:06:54

````
command:
cd /WORK/PC-8100049; mkdir -p scratch; cat > scratch/lem3.py <<'E'
# Lemma 3 on random multigraphs: U factorisation, two-sided bounds of S, forest formula, claim L_j<L
import random, itertools
from fractions import Fraction as F
import numpy as np
random.seed(5)
def comps(V,ed):
    p=list(range(V))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in ed: p[f(a)]=f(b)
    return [f(x) for x in range(V)]
def nc(V,ed): return len(set(comps(V,ed)))
def loops(V,ed): return len(ed)-V+nc(V,ed)
def Upoly(V,ed,a):
    r=V-1; s=0; E=len(ed)
    for T in itertools.combinations(range(E),r):
        if nc(V,[ed[i] for i in T])==1:
            m=1
            for i in range(E):
                if i not in T: m*=a[i]
            s+=m
    return s
def SP(V,k,ed,a,x):
    # x-vertices 0..k-1, minimise over inner f
    L=np.zeros((V,V))
    for (u,v),ae in zip(ed,a):
        if u!=v: L[u,u]+=1/ae;L[v,v]+=1/ae;L[u,v]-=1/ae;L[v,u]-=1/ae
    A=L[:k,:k]-(L[:k,k:]@np.linalg.solve(L[k:,k:],L[k:,:k]) if V>k else 0)
    return 0.25*np.sum((A@x)*x)
def SPforest(V,k,ed,a,x,star):
    E=len(ed); tot=0
    ncomp=k-1
    for T in itertools.combinations(range(E),V-ncomp):
        c=comps(V,[ed[i] for i in T])
        if len(set(c))!=ncomp: continue
        pts=c[:k]
        if len(set(pts))!=k-1: continue
        i,j=[(i,j) for i in range(k) for j in range(i) if pts[i]==pts[j]][0]
        m=1.
        for e in range(E):
            if e not in T: m*=a[e]
        tot+=m*np.sum((x[i]-x[j])**2)
    return 0.25*tot/Upoly(*star,a)
ng=0; worstU=9; rat=[]; ferr=0; claimbad=0; bridges=0
while ng<150:
    k=random.choice([2,2,3]); V=k+random.randint(0,2); E=random.randint(V-1,V+2)
    ed=[(random.randrange(V),random.randrange(V)) for _ in range(E)]
    if nc(V,ed)!=1 or E<1: continue
    mp=[0]*k+list(range(1,V-k+1)); Vs=V-k+1; es=[(mp[a],mp[b]) for a,b in ed]
    # exclude zero-momentum bridges
    if any(nc(Vs,es[:i]+es[i+1:])>1 for i in range(E)): bridges+=1; continue
    ng+=1
    x=np.random.default_rng(ng).normal(size=(k,4))
    o=list(range(E)); random.shuffle(o); ed=[ed[i] for i in o]; es=[es[i] for i in o]
    L=[loops(Vs,es[:j]) for j in range(1,E+1)]
    js=next(j for j in range(1,E+1) if len(set(comps(V,ed[:j])[:k]))<k)
    for j in range(js,E):
        if not L[j-1]<L[-1]: claimbad+=1
    rs=[]
    for _ in range(8):
        t=[10**random.uniform(-3,0) for _ in range(E)]
        a=[np.prod(t[i:]) for i in range(E)]
        Ut=Upoly(Vs,es,a)/np.prod([t[j]**L[j] for j in range(E)])
        worstU=min(worstU,Ut)
        S=SP(V,k,ed,a,x); rs.append(S*a[js-1])
        ferr=max(ferr,abs(SPforest(V,k,ed,a,x,(Vs,es))/S-1))
    rat.append(max(rs)/min(rs))
print('graphs',ng,'excluded bridge graphs',bridges,'min U~',worstU,'max spread of W',max(rat),'forest formula err',ferr,'claim violations',claimbad)
E
OMP_NUM_THREADS=1 timeout 100 python3 -I scratch/lem3.py
python3 -I /TOOLS/read_paper.py 1511.09425 2>/dev/null | head -40 | cut -c1-900
python3 -I /TOOLS/read_paper.py 1511.09425 --grep "dimensional" 2>/dev/null | head -20 | cut -c1-300
grep -n "informal\|m.pdf\|m.txt" notes.md out/log.md | head -5 | cut -c1-250; ls dl/informal

description:
Test Lemma 3 on random graphs and open the closest flow-equation paper
````

### TOOL RESULT  2026-12-29T02:06:57

````
graphs 150 excluded bridge graphs 76 min U~ 0.9999999999999994 max spread of W 5.006831330632625 forest formula err 1.2915455063211567e-06 claim violations 0
notes.md:2:Start 01:15 UTC 29 Dec 2026. Files: dl/src/lean (883 Lean files, all under /YM/MS/, link dl/L), dl/subs (assessment tex + check Lean files), dl/informal/m.pdf (manuscript).
notes.md:45:- closest earlier statement: informal manuscript Sec 82, 85.2 (claims commuting limits, 'no finite IR adjustment'), Theorem 87.1. Group's assessment says all-order comparison not finished.
m.pdf
m.txt
````

## ASSISTANT  2026-12-29T02:06:59

Lemma 3, the corrected forest formula and the claim `L_j < L` all hold on 150 random graphs. The paper tool printed nothing for 1511.09425, so I'm looking at the error.

### TOOL CALL Bash  2026-12-29T02:07:01

````
command:
cd /WORK/PC-8100049; T=/TOOLS/read_paper.py
timeout 100 python3 -I $T 1511.09425 2>&1 | head -40 | cut -c1-1200; echo ----; timeout 60 python3 -I $T 1511.09425 --grep "dimensional" 2>&1 | head -14 | cut -c1-300; timeout 60 python3 -I $T 1511.09425 --grep "separated" 2>&1 | head -8 | cut -c1-300

description:
Open arXiv 1511.09425 through the paper cache
````

### TOOL RESULT  2026-12-29T02:07:04

````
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
----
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
Traceback (most recent call last):
  File "/TOOLS/read_paper.py", line 88, in <module>
    main(sys.argv[1:])
  File "/TOOLS/read_paper.py", line 64, in main
    path = fetch(re.sub(r"^(arxiv:|https?://arxiv\.org/(abs|pdf|html)/)", "", a[0], flags=re.I))
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/TOOLS/read_paper.py", line 53, in fetch
    r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
````

### TOOL CALL Bash  2026-12-29T02:07:09

````
command:
cd /WORK/PC-8100049; sed -n 36,60p /TOOLS/read_paper.py; ls -la /PAPERS | grep 1511; f=$(ls /PAPERS/*1511.09425*.pdf 2>/dev/null | head -1); [ -n "$f" ] && mkdir -p dl/p1511 && gs -q -dSAFER -dNOPAUSE -dBATCH -sDEVICE=txtwrite -sOutputFile=dl/p1511/t.txt "$f" && wc dl/p1511/t.txt && head -50 dl/p1511/t.txt | cut -c1-200 && grep -ain "dimensional reg\|separated\|non-exceptional\|minimal sub" dl/p1511/t.txt | head -14 | cut -c1-220

description:
Extract the paper text from the cached PDF
````

### TOOL RESULT  2026-12-29T02:07:12

````
path = os.path.join(CACHE, re.sub(r"[^0-9A-Za-z.]", "_", aid) + ".txt")
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path
    absp = get("https://arxiv.org/abs/" + aid)
    title = re.search(r'citation_title" content="([^"]*)"', absp)
    abstract = re.search(r'(?s)<blockquote class="abstract[^>]*>(.*?)</blockquote>', absp)
    head = "# %s\n\narXiv:%s (fetched %s)\n\n## Abstract\n\n%s\n" % (
        html.unescape(title.group(1)) if title else "?", aid, time.strftime("%Y-%m-%d", time.gmtime()),
        strip(abstract.group(1)).replace("Abstract:", "").strip() if abstract else "?")
    body, src = "", "none"
    page = get("https://arxiv.org/html/" + aid)
    if "ltx_document" in page or "ltx_page_main" in page:
        m = re.search(r'(?s)<article.*</article>', page)
        body, src = strip(m.group(0) if m else page), "arxiv html"
    else:
        pdf = path[:-4] + ".pdf"
        open(pdf, "wb").write(get("https://arxiv.org/pdf/" + aid, binary=True))
        r = subprocess.run(["pdftotext", "-layout", "-nopgbrk", pdf, "-"], capture_output=True)
        if r.returncode == 0 and len(r.stdout) > 2000:
            body, src = re.sub(r"\n{3,}", "\n\n", r.stdout.decode("utf-8", "replace")), "pdf text (formulas may be garbled)"
        os.remove(pdf)
    open(path, "w").write(head + "\nFull text source: %s\n\n" % src + body)
    return path


-rw-rw-r--    1 user user    29900 Dec 27 07:15 1511.01151.txt
-rw-rw-r--    1 user user    96357 Dec 26 19:23 1511.01185.txt
-rw-rw-r--    1 user user   149574 Dec 26 13:29 1511.06737.txt
-rw-rw-r--    1 user user    39381 Dec 29 00:04 1511.07204.txt
-rw-rw-r--    1 user user    42451 Dec 27 15:28 1511.07881.txt
-rw-rw-r--    1 user user    42112 Dec 28 16:46 1511.08150.txt
-rw-rw-r--    1 user user  1640759 Dec 29 02:07 1511.09425.pdf
-rw-rw-r--    1 user user   151103 Dec 27 10:49 2112.13579.txt
  5915  51753 681447 dl/p1511/t.txt
             All-order bounds for correlation functions of gauge-invariant operators in
             Yang-Mills theory
                                    1, a)           1, b)                  1, c)
                     Markus B. Fröb,    Jan Holland,    and Stefan Hollands
                     Institut für Theoretische Physik, Universität Leipzig, Brüderstraÿe 16, 04103 Leipzig,
                     Germany
                     (Dated: 25 January 2016; Revised 25 October 2016)
                     Wegiveacomplete, self-contained, and mathematically rigorous proof that Euclidean Yang-Mills theories are
                     perturbatively renormalisable, in the sense that all correlation functions of arbitrary composite local operators
                     fulﬁl suitable Ward identities. Our proof treats rigorously both all ultraviolet and infrared problems of the
                     theory and provides, in the end, detailed analytical bounds on the correlation functions of an arbitrary
                     number of composite local operators. These bounds are formulated in terms of certain weighted spanning
                     trees extending between the insertion points of these operators. Our proofs are obtained within the framework
                     of the Wilson-Wegner-Polchinski-Wetterich renormalisation group ﬂow equations, combined with estimation
                     techniques based on tree structures. Compared with previous mathematical treatments of massless theories
                     without local gauge invariance [R. Guida and Ch. Kopper, arXiv:1103.5692; J. Holland, S. Hollands, and
                     Ch. Kopper, Commun. Math. Phys. 342 (2016) 385] our constructions require several technical advances; in
                     particular, we need to fully control the BRST invariance of our correlation functions.
                     PACS numbers: 11.15.-q, 1.10.Gh, 11.10.-z
             CONTENTS
                I. Introduction                                 
[... 5606 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:07:20

````
command:
cd /WORK/PC-8100049/out; grep -n "^def \|^import\|^from\|^if __name\|CLAIM" verify.py | head -70; grep -n "def claim4" -A6 verify.py; awk '/^def claim4/{p=1} /^def claim5/{p=0} p' verify.py | tail -32; tail -40 verify.py; grep -in "conjectur\|dimensional" ../dl/p1511/t.txt | sed -n '1,3p' | cut -c1-200; grep -a -n "MS\b\|minimal subtraction" ../dl/p1511/t.txt | head -4 | cut -c1-200; cat check_output.txt | cut -c1-230

description:
Look at the checker layout and its current output
````

### TOOL RESULT  2026-12-29T02:07:20

````
6:import sys, math, itertools, random, time, warnings
7:from fractions import Fraction as Fr
8:import numpy as np, sympy as sp, mpmath as mp
9:from scipy.special import gamma as Gf, roots_legendre
12:def report(n,ok,msg):
13:    RES[n]=bool(ok); print(f"CLAIM {n}: {'PASS' if ok else 'FAIL'} - {msg}",flush=True)
14:def info(m): print('   '+m,flush=True)
17:def closure_rule(z,m,A,B,trace_yeast=True):
37:def gaussian_D(z,A,B):
40:def claim1():
68:def eps(a,b,c): return (a-b)*(b-c)*(c-a)//2
71:def net(w,d): return tuple(sum(l[3][a] for l in w) for a in range(d))
72:def scatter(w,f):   # scatter p (i::w) f = scatter w (l r -> f(i::l) r + cross(p i)(degree l) f l (i::r))
85:def prod(F,H): return lambda w: scatter(w,lambda l,r: (lambda x: Z if x.zero() else x*H(r))(F(l)))
86:def leaf(kind,axis,col): return lambda w: C(1) if len(w)==1 and w[0][:3]==(kind,axis,col) else Z
166:def rnd(d): return tuple(Fr(random.randint(-9,9)) for _ in range(d))
167:def neg(p): return tuple(-x for x in p)
168:def add(*p): return tuple(map(sum,zip(*p)))
169:def ghost_loop_source(R,ext,k):
178:def ghost_feyn(ext,k,d):
195:def legs(n,d,cols):
197:def direct(ext,d):
212:def quad(d):
223:def claim2():
253:def Gm(a,b):   # int d^Dk/(pi^{D/2}) 1/(k^2)^a((k+l)^2)^b = G (l^2)^{D/2-a-b}
258:def inner(expr):
265:def ser(f,n):
272:import itertools
273:def dimtrace(TR=None):
330:def exact_two_loop():
390:def moments(massless,fac=1):
401:def low(s,c):   # int_0^1 t^{s-1} e^{-ct} dt continued
408:def de(n,h):  # double exponential nodes on (0,1)
411:def oneminusH(u): return np.where(u<1e-2,u**2/2-u**3/3+u**4/8-u**5/30,1-H(u))
412:def inner_cut(mom,ev,x,v,mode):
427:def tot(mom,ev,trace=None):
444:def one(ev):  # one-loop outer integral with a local insertion, three cut lines
447:def laurent(f,R=0.2,N=16):
451:def claim3():
474:def gl(n,a,b):
477:def IT(T,n=40):
498:def bubble(xs,norm=None):
505:def separated_correlation(rhos,x=1.0,eq_shift=0.0):
525:def claim4():
542:def claim5():
550:if __name__=='__main__':
552:    print(f"ALL CLAIMS {'PASS' if len(RES)==5 and all(RES.values()) else 'FAIL'}, {time.time()-T0:.0f} s, Python {sys.version.split()[0]}, numpy {np.__version__}, sympy {sp.__version__}, mpmath {mp.__version__}")
525:def claim4():
526-    Ts=np.array([10*1.7**i for i in range(9)]); y=np.array([IT(T) for T in Ts])
527-    ex=[0]+[0.6-k for k in range(4)]+[-0.7-k for k in range(4)]
528-    A=np.array([[T**s for s in ex] for T in Ts]); sc=np.abs(A).max(0); c=np.linalg.solve(A/sc,y)/sc; rel=abs(c[0]/exact_m-1)
529-    info(f"two-loop pinned scalar graph at D=3.4: cut integral grows from {y[0]:.4f} to {y[-1]:.4f}, constant term {c[0]:.8f}, massless value {exact_m:.8f}")
530-    xs=(25.,100.,400.); b=bubble(xs); dv=[r-97/36 for _,r in b]
531-    info("polarization with cut lines (gluon loop plus ghost loop, the seagull adds a multiple of 1/(rho^2 p^2) and is left out): "+", ".join(f"rho^2 p^2={x:.0f}: deviation from 97/36 is {d:.6f}" for x,d in zip(xs,dv)))
def claim4():
    Ts=np.array([10*1.7**i for i in range(9)]); y=np.array([IT(T) for T in Ts])
    ex=[0]+[0.6-k for k in range(4)]+[-0.7-k for k in range(4)]
    A=np.array([[T**s for s in ex] for T in Ts]); sc=np.abs(A).max(0); c=np.linalg.solve(A/sc,y)/sc; rel=abs(c[0]/exact_m-1)
    info(f"two-loop pinned scalar graph at D=3.4: cut integral grows from {y[0]:.4f} to {y[-1]:.4f}, constant term {c[0]:.8f}, massless value {exact_m:.8f}")
    xs=(25.,100.,400.); b=bubble(xs); dv=[r-97/36 for _,r in b]
    info("polarization with cut lines (gluon loop plus ghost loop, the seagull adds a multiple of 1/(rho^2 p^2) and is left out): "+", ".join(f"rho^2 p^2={x:.0f}: deviation from 97/36 is {d:.6f}" for x,d in zip(xs,dv)))
    rate=[d*x for d,x in zip(dv,xs)]; ctrl=bubble((400.,),sp.Rational(1,3))[0][1]-97/36-dv[2]
    info("deviation times rho^2 p^2: "+", ".join(f"{r:.4f}" for r in rate)+f" ; pole {b[0][0]:.10f} (13/6)")
    info(f"negative control, projector normalized by 1/3 instead of 1/(D-1): finite part shifts by {
[... 8413 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-29T02:07:25

````
query:
Kopper Smirnov "Analytic regularization and minimal subtraction" phi^4 four dimensions flow equations

mode:
standard
````

### TOOL CALL WebSearch  2026-12-29T02:07:26

````
query:
flow equations renormalization dimensional regularization minimal subtraction all orders proof Polchinski equation equivalence MS scheme gauge theory perturbation theory

mode:
standard
````

### TOOL CALL Bash  2026-12-29T02:07:29

````
command:
cd /WORK/PC-8100049; grep -an "39 *[,;)]\|39Ch" dl/p1511/t.txt | head; grep -an "minimal\|inﬁnite volume limit\|regularization scheme" dl/p1511/t.txt | head | cut -c1-240; timeout 60 python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss3.txt 2>&1; date -u; grep -o "#[0-9]*" /tmp/iss2.txt | sort -u > /tmp/a; grep -o "#[0-9]*" /tmp/iss3.txt | sort -u > /tmp/b; comm -13 /tmp/a /tmp/b | head; grep -n "D8" /tmp/iss3.txt | cut -c1-200 | tail -5

description:
Look for the reference's use in the paper and recheck public issues
````

### TOOL RESULT  2026-12-29T02:07:31

````
Web search results for query: "Kopper Smirnov "Analytic regularization and minimal subtraction" phi^4 four dimensions flow equations"

Links: [{"title":"Analytic regularization and minimal subtraction for ϕ44 with flow equations","url":"https://researchportal.ip-paris.fr/en/publications/analytic-regularization-and-minimal-subtraction-for-%CF%9544-with-flow/"},{"title":"Passer à la navigation principale Passer à la recherche Passer au contenu principal","url":"https://researchportal.ip-paris.fr/fr/publications/analytic-regularization-and-minimal-subtraction-for-%CF%9544-with-flow/"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9605137"},{"title":"Functional Renormalization and MS¯¯MS\\overline{\\text{MS}}\\,","url":"https://ar5iv.arxiv.org/html/2009.03255"},{"title":"Renormalization Scheme Dependence, RG Flow and Borel Summability in $\\phi^4$ Theories in $d<4$","url":"https://arxiv.org/pdf/1905.02122"},{"title":"Perturbative Renormalization with Flow Equations in Minkowski Space","url":"https://ar5iv.labs.arxiv.org/html/hep-th/9605137"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2009.03255"},{"title":"arxiv.org","url":"https://arxiv.org/abs/hep-th/0508143"},{"title":"Position-Space Renormalization and Half-Space Truncations in $\\phi^4_4$","url":"https://arxiv.org/pdf/2606.23650"},{"title":"Perturbative renormalization of the lattice regularized $\\phi_4^4$ with flow equations","url":"https://arxiv.org/pdf/2006.15943"}]

The search found the paper's listing but not its full text, and it did not confirm the author list.

- **Paper record:** A research-portal entry titled "Analytic regularization and minimal subtraction for ϕ⁴₄ with flow equations" lists pages 641-645 and five pages in total. It describes the work as restricted to massive Euclidean φ⁴ for simplicity, and it claims to prove that an analytic minimal subtraction scheme exists. Its affiliation is Georg-August-Universität Göttingen, and it states the paper proves the existence of the analytic minimal subtraction scheme. For simplicity it restricts to massive Euclidean φ⁴.
- **Flow equations:** The results don't include the paper's flow equations. A related Keller, Kopper and Schophaus paper on Minkowski space uses a regularization that respects analyticity in momentum space, which differs from the regularization in earlier papers in that series.
- **Lineage:** That same series cites the construction of the analytical minimal subtraction scheme as one of its applications of the flow-equation method.

I did not find the arXiv version, the exact author list, or the explicit flow equations, so the attribution to Kopper and Smirnov is unverified. Checking arXiv or the journal page directly would settle both.


````

### TOOL RESULT  2026-12-29T02:07:32

````
Web search results for query: "flow equations renormalization dimensional regularization minimal subtraction all orders proof Polchinski equation equivalence MS scheme gauge theory perturbation theory"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/1010.1530v3"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1010.1530"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/hep-th/9401104"},{"title":"Perturbative Renormalization with Flow Equations in Minkowski Space","url":"https://arxiv.org/pdf/hep-th/9605137"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/2009.03255"},{"title":"CERN-TH.6977/93 SHEP 92/93-27","url":"https://ar5iv.labs.arxiv.org/html/hep-ph/9308265"},{"title":"nLab Polchinski's flow equation","url":"https://ncatlab.org/nlab/show/Polchinski%27s+flow+equation"},{"title":"Position-Space Renormalization and Half-Space Truncations in $\\phi^4_4$","url":"https://arxiv.org/pdf/2606.23650"},{"title":"Wilson-Polchinski exact renormalization group equation for O(N) systems: Leading and next-to-leading orders in the derivative expansion","url":"https://arxiv.org/pdf/hep-th/0501087"},{"title":"Perturbative Renormalization by Flow Equations","url":"https://arxiv.org/pdf/hep-th/0208211"}]

The search turned up related work on Polchinski-style flow equations, but no direct all-orders proof that they are equivalent to MS in gauge theories.

- **Polchinski's original approach:** Polchinski's flow equation was applied to perturbative renormalization, and it was used for an inductive self-contained proof of perturbative renormalization in the Φ⁴₄ theory. Its original form is equation (27) of Polchinski's 1984 paper "Renormalization and Effective Lagrangians" (Nucl. Phys. B231), per the nLab entry Joseph Polchinski, equation (27) in Renormalization and effective Lagrangians.
- **Gauge theory extensions:** One 1994 paper (hep-th/9401104) describes extending the Polchinski scheme to QED and SU(2) Yang-Mills, and claims a simple proof to all orders for theories with spontaneous symmetry breaking when combined with the quantum action principle.
- **Relation to dimensional regularization:** A 2020 paper (arXiv:2009.03255) reports that a functional renormalization group equation reproduce the results of dimensional regularization at one and two loops. This checks agreement only through two loops, not all orders.
- **Minimal subtraction:** A Minkowski-space paper (hep-th/9605137) lists the construction of the analytical minimal subtraction scheme among flow-equation applications, which suggests a flow-equation treatment of MS-like schemes exists. I did not verify its details.
- **Caveat on the Polchinski equation itself:** The nLab entry notes that this is related to, but conceptually different from, the renormalization group flow via beta functions, so Polchinski's flow and the MS beta-function flow should not be assumed identical.

The results don't settle the equivalence question. For a rigorous all-orders argument for gauge theories, look at the hep-th/9401104 paper and the perturbative AQFT literature that the nLab entry cites. I'd also search for the specific papers on Polchinski's equation and MS scheme in non-abelian gauge theories.


````

### TOOL RESULT  2026-12-29T02:07:34

````
722:                                                            Hg,p(s) =                              :                                         (39)
854:               and are deﬁned analogously to (39). Of particular importance for us is the space H               (s|d) because it is related to the
2106:                                               T∈Tm+n+2                                               4                                (139)
3093:                                                             |−p,q ,q |                  2                                                                                         (239)
4614:                                                                           k′ ≡ X q :                                                           (339)
5554:                                           0     Z                                                                                         (A39)
5796:               13G. Barnich, F. Brandt, and M. Henneaux, Local BRST cohomology in gauge theories, Phys. Rept. 338 (2000) 439, [hep-th/0002245].
5835:               39Ch. Kopper and V. A. Smirnov, Analytic regularization and minimal subtraction for φ4 in four-dimensions with ﬂow equations,
5835:               39Ch. Kopper and V. A. Smirnov, Analytic regularization and minimal subtraction for φ4 in four-dimensions with ﬂow equations,
Tue Dec 29 02:07:34 UTC 2026
````

### TOOL CALL WebFetch  2026-12-29T02:07:38

````
url:
https://researchportal.ip-paris.fr/en/publications/analytic-regularization-and-minimal-subtraction-for-%CF%9544-with-flow/

prompt:
Give title, authors, journal, year, pages, DOI and the abstract verbatim.
````

### TOOL RESULT  2026-12-29T02:07:39

````
The server returned HTTP 403 Forbidden.

The response body was not retrieved. If this URL requires authentication, use an authenticated tool (e.g. `gh` for GitHub, or an MCP-provided fetch tool) instead of WebFetch.
````

### TOOL CALL Bash  2026-12-29T02:07:39

````
command:
cd /WORK/PC-8100049; head -12 /tmp/iss3.txt | cut -c1-240; wc -l /tmp/iss2.txt /tmp/iss3.txt; T=/TOOLS/read_paper.py; for a in 1010.1530 hep-th/9401104; do timeout 60 python3 -I $T $a 2>&1 | head -12 | cut -c1-1100; done; timeout 60 python3 -I $T hep-th/9605137 --grep "minimal" 2>&1 | head -6 | cut -c1-300

description:
Check issue list output and open two candidate papers
````

### TOOL RESULT  2026-12-29T02:07:43

````
#12480 by shuailiangge, 2026-12-29T01:20:30Z, labels solution,type:solution,needs-review,no-checker
  [PC-141] Solution: YM-C9 — At every large coupling, Wilson loops and mean plaquettes agree up to an exponentially small error in all phases of 4D lattice Yang–M
  Result: For every compact gauge group with simple Lie algebra, every gauge-invariant polynomial f in finitely many links and every ε > 0 there is b(f,ε) such that for every b ≥ b(f,ε) any two translation-invariant infinite-volume Gib

#12357 by mamdouh-xtam, 2026-12-28T22:38:47Z, labels type:solution,needs-review,no-checker
  [PC-141] Solution: YM-C11 — a 0.477505 lower bound for the 4D SU(3) Wilson plaquette at b = 2
  Result: We propose a proof that the normalized defining plaquette expectation satisfies $`u_L=\mathbb E[\mathrm{Re}(\mathrm{Tr}(U_p))/3]>95501/200000=0.477505`$ for every periodic four-dimensional SU(3) Wilson hypercube of integer side $L

#12354 by rgbeast, 2026-12-28T22:28:02Z, labels type:solution,needs-review,no-checker
  [PC-141] Solution: YM-D15 — Mixed tensor Wightman reconstruction and gap tests from reflected data in Lean
  Result: For Hermitian bosonic tensors of arbitrary finite ranks in $3+1$ dimensions, a mixed hierarchy satisfies the Wightman axioms of Definition 2.1 if and only if it admits a common-domain operator realization, unique up to a unitary o

  201 /tmp/iss2.txt
  201 /tmp/iss3.txt
  402 total
cache file: /PAPERS/1010.1530.txt (1178 lines)
# Equivalent Fixed-Points in the Effective Average Action Formalism

arXiv:1010.1530 (fetched 2026-12-29)

## Abstract

Starting from a modified version of Polchinski's equation, Morris' fixed-point equation for the effective average action is derived. Since an expression for the line of equivalent fixed-points associated with every critical fixed-point is known in the former case, this link allows us to find, for the first time, the analogous expression in the latter case.

Full text source: arxiv html

section headings:
cache file: /PAPERS/hep_th_9401104.txt (1327 lines)
# Exact renormalization group equation and decoupling in quantum field theory

arXiv:hep-th/9401104 (fetched 2026-12-27)

## Abstract

New proves of decoupling of massive fields in several quantum field theories are derived in the effective Lagrangian approach based on Wilson renormalization group. In the most interesting case of gauge theories with spontaneous symmetry breaking, the approach, combined with the quantum action principle, leads to a rather simple proof to all orders.

Full text source: arxiv html

section headings:
   75: construction of the analytical minimal subtraction scheme [ 7 ] , local
  111: using some unphysical renormalization scheme like minimal subtraction
 1644: Minimal Subtraction for $\Phi^{4}_{4}$ with Flow Equations. Z.Phys.C
````

### TOOL CALL Bash  2026-12-29T02:08:15

````
command:
cd /WORK/PC-8100049; diff /tmp/iss2.txt /tmp/iss3.txt | head -4
cat > scratch/ed.py <<'E'
import re
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/proof.md',[
('"even if there is no domain of e where (1) is convergent"','"even if there is no domain of ε where (1) is convergent" (their ε is e here, and their (1) is the Feynman integral)'),
("It is described in Smirnov, arXiv:1809.04325, Section 3:","It is described in Semenova, Smirnov and Smirnov, arXiv:1809.04325, Section 3:"),
("(sum over spanning forests that separate the external vertices into two groups)","(S = sum over pairs i < j of |x_i - x_j|^2 N_ij/(4U), where N_ij is the sum over the spanning forests with k-1 components in which x_i and x_j share a component and all other points are apart, of the product of a_e over the lines outside the forest)"),
("In case P the points form one vertex of Gamma*. A bridge separates","(This also covers trees, where L = 0: then j* = E.) In case P the points form one vertex of Gamma*. A bridge separates"),
("They avoid dimensional regularization on purpose. The bounds","They use momentum cut-offs. The bounds"),
("* Published work. Efremov,","* Published work. Froeb, Holland and Hollands (arXiv:1511.09425) prove all-order bounds and Ward identities for correlation functions of composite operators in Yang-Mills theory with flow equations, at separated points. Their scheme is fixed by boundary conditions of the flow, and no comparison with MS-bar is made. This is the closest published theorem on the flow side. Efremov,"),
("Sonoda (arXiv:hep-th/0612294)","Kopper and Smirnov (Z. Phys. C 59, 641) treat analytic regularization and minimal subtraction with flow equations. That paper could not be opened. A search listing describes it as restricted to massive Euclidean phi^4 theory. Sonoda (arXiv:hep-th/0612294)"),
("None of them treats this reference or all-order","None of the opened papers treats this reference or all-order"),
])
sub('out/verify.py',[
("def claim4():\n","""def graph_lemma(n=80):
    # Lemma 3(c) and the claim L_j<L of Lemma 4 on random connected multigraphs with k pinned points
    R=random.Random(5)
    def comp(V,ed):
        p=list(range(V))
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        for a,b in ed: p[f(a)]=f(b)
        return [f(x) for x in range(V)]
    nc=lambda V,ed: len(set(comp(V,ed)))
    lo=lambda V,ed: len(ed)-V+nc(V,ed)
    good=0; bridged=0; viol=0; violb=0; Umin=Fr(10**9); spread=0.; ferr=Fr(0)
    while good<n:
        k=R.choice([2,2,3]); V=k+R.randint(0,2); E=R.randint(V-1,V+2)
        ed=[(R.randrange(V),R.randrange(V)) for _ in range(E)]
        if nc(V,ed)!=1: continue
        Vs=V-k+1; st=lambda l: [(max(a-k+1,0),max(b-k+1,0)) for a,b in l]
        br=any(nc(Vs,st(ed[:i]+ed[i+1:]))>1 for i in range(E)); es=st(ed)
        L=[lo(Vs,es[:j]) for j in range(1,E+1)]
        js=next(j for j in range(1,E+1) if len(set(comp(V,ed[:j])[:k]))<k)
        v=sum(L[j-1]>=L[-1] for j in range(js,E))
        if br: bridged+=1; violb+=v>0; continue
        good+=1; viol+=v
        x=[[Fr(R.randint(-9,9)) for _ in range(4)] for _ in range(k)]
        if any(x[i]==x[j] for i in range(k) for j in range(i)): good-=1; continue
        W=[]
        for _ in range(4):
            t=[Fr(1,R.choice([1,2,5,30,400])) for _ in range(E)]; a=[math.prod(t[i:]) for i in range(E)]
            U=sum(math.prod(a[i] for i in range(E) if i not in T) for T in itertools.combinations(range(E),Vs-1) if nc(Vs,[es[i] for i in T])==1)
            Umin=min(Umin,U/math.prod(t[j]**L[j] for j in range(E)))
            N=Fr(0)
            for T in itertools.combinations(range(E),V-k+1):
                c=comp(V,[ed[i] for i in T])
                if len(set(c))==k-1 and len(set(c[:k]))==k-1:
                    i,j=[(i,j) for i in range(k) for j in range(i) if c[i]==c[j]][0]
                    N+=math.prod(a[e] for e in range(E) if e not in T)*sum((p-q)**2 for p,q in zip(x[i],x[j]))
            S=N/(4*U)
            M=sp.zeros(V,V)
            for (u,w),ae in zip(ed,a):
                g=sp.Rational(ae.denominator,ae.numerator); M[u,u]+=g; M[w,w]+=g; M[u,w]-=g; M[w,u]-=g
            A=M[:k,:k]-(M[:k,k:]*M[k:,k:].inv()*M[k:,:k] if V>k else sp.zeros(k,k))
            X=sp.Matrix(k,4,lambda i,j:sp.Rational(int(x[i][j]))); S2=(X.T*A*X).trace()/4
            ferr=max(ferr,abs(S-Fr(int(S2.p),int(S2.q)))); W.append(S*a[js-1])
        spread=max(spread,float(max(W)/min(W)))
    return good,bridged,viol,violb,Umin,spread,ferr
def claim4():
    good,brd,viol,violb,Umin,spread,ferr=graph_lemma()
    info(f"graph lemma, {good} random graphs with 2 or 3 pinned points, exact: smallest U~ {float(Umin):.3f} (at least 1), forest formula error {ferr}, largest ratio of W values {spread:.2f}, violations of L_j<L: {viol}")
    info(f"negative control, {brd} graphs with a line of momentum zero: {violb} of them violate L_j<L, so excluding them is needed")
    okg=viol==0 and Umin>=1 and ferr==0 and spread<100 and violb>0
"""),
("    ok=okx and rel<1e-5","    ok=okg and okx and rel<1e-5"),
("tests of Theorem B: constant term","tests of Lemmas 3 and 4 and Theorem B: sector factorization on random graphs, constant term"),
])
sub('out/sources.md',[
("* V. A. Smirnov and coauthor, On","* T. Yu. Semenova, A. V. Smirnov, V. A. Smirnov, On"),
("* Hepp and Speer Sectors","* A. V. Smirnov, V. A. Smirnov, Hepp and Speer Sectors"),
("* Toric geometry","* K. Schultka, Toric geometry"),
("(PDF from the same organization). Used: Sections 79 to 87, in particular 82, 85.2 and Theorem 87.1,",", https://github.com/yang-mills-group/OpenAI-informal-20261115 . Used: Sections 82 and 85.2 and Theorem 87.1,"),
("* Efremov, Guida, Kopper,","* M. B. Froeb, J. Holland, S. Hollands, All-order bounds for correlation functions of gauge-invariant operators in Yang-Mills theory, arXiv:1511.09425, https://arxiv.org/abs/1511.09425 . Used: abstract, contents and parts of the introduction, as the closest published flow-equation theorem. Its reference 39 names the paper of Kopper and Smirnov.\n* A. N. Efremov, R. Guida, Ch. Kopper,"),
("* H. Sonoda,","* Ch. Kopper and V. A. Smirnov, Analytic regularization and minimal subtraction for phi^4 in four dimensions with flow equations, Z. Phys. C 59, 641. NOT opened (access refused). Known from the reference above, from the reference list of arXiv:hep-th/9605137 and from a search listing.\n* Keller, Kopper, Schophaus, Perturbative Renormalization with Flow Equations in Minkowski Space, arXiv:hep-th/9605137, https://arxiv.org/abs/hep-th/9605137 . Used: introduction and reference list only.\n* H. Sonoda,"),
])
sub('out/README.md',[
("They were read, not recompiled.","They were read, not recompiled here."),
("(Theorem B and Corollary, tested on","(Theorem B and Corollary, tested on the sector lemmas for 80 random graphs, on"),
("runs about 35 seconds on one core","runs about one minute on one core"),
("## Closest earlier statements","""## Entry data asked for by the block

* Powers of the coupling: a graph with k operator insertions, with r_i legs at insertion i and bulk order n, has L = (n + sum r_i)/2 loops. For two insertions of tr F^2 the leading term has one loop, odd orders vanish, and the leading correction is of relative order g^2.
* Operator basis: the operator labels of the source (local monomials with fixed D-dimensional form). Mixing is by minimal pole counterterms among all local monomials of the same dimension.
* Convention: Landau gauge, D = 4 - 2e, trace D, factor (mu^2 exp(gamma_E)/(4 pi))^e for each explicit loop. The conversion into X is the one of the source, applied to both sides.
* Remainder: zero between the two sides at each order. At finite infrared length rho the difference is O(rho^(-1+eta)) for every eta > 0.
* Contact terms: not covered.

## Closest earlier statements"""),
("* Public issue #6433 withdrew","* The closest published theorem on the flow side is by Froeb, Holland and Hollands (arXiv:1511.09425): all-order bounds and Ward identities for composite operators in Yang-Mills theory, in a scheme fixed by the flow and without a comparison with MS-bar. Efremov, Guida and Kopper (arXiv:1704.06799), Sonoda (arXiv:hep-th/0612294) and Baldazzi, Percacci and Zambelli (arXiv:2009.03255) are compared in Section 12 of `proof.md`.\n* Public issue #6433 withdrew"),
])
E
python3 -I scratch/ed.py && cd out && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cut -c1-260 check_output.txt | sed -n '14,30p'; grep -n "Z. *Phys\|59" ../dl/p1511/t.txt -a | sed -n '1,400p' | grep -a -A1 "5835\|5836" | cut -c1-160; sed -n 1640,1648p ..//PAPERS/hep_th_9605137.txt; sed -n 8,22p ..//PAPERS/hep_th_9605137.txt | cut -c1-200

description:
Apply corrections, extend the checker and rerun it
````

### TOOL RESULT  2026-12-29T02:08:51

````
exit 0
CLAIM 3: PASS - two-loop ghost counterterm: nested graphs with the cut-off source lines have the same MS-bar poles as massless lines, total 95/96 and -35/32 (floating point check of Theorem A at two loops, the all-order statement rests on proof.md)
   graph lemma, 80 random graphs with 2 or 3 pinned points, exact: smallest U~ 1.000 (at least 1), forest formula error 0, largest ratio of W values 5.53, violations of L_j<L: 0
   negative control, 23 graphs with a line of momentum zero: 3 of them violate L_j<L, so excluding them is needed
   two-loop pinned scalar graph at D=3.4: cut integral grows from 0.0049 to 0.0758, constant term -0.00143470, massless value -0.00143470
   polarization with cut lines (gluon loop plus ghost loop, the seagull adds a multiple of 1/(rho^2 p^2) and is left out): rho^2 p^2=25: deviation from 97/36 is -0.257386, rho^2 p^2=100: deviation from 97/36 is -0.061097, rho^2 p^2=400: deviation from 97/36 is
   deviation times rho^2 p^2: -6.4347, -6.1097, -6.0275 ; pole 2.1666666667 (13/6)
   negative control, projector normalized by 1/3 instead of 1/(D-1): finite part shifts by -1.444444 (-13/9 expected), so the test sees order-e tensor algebra
   separated points, order g^2 of <A A> at |x|=1: massless value 0.055526, cut minus massless at rho=4,8,16,32: -0.017612, -0.006073, -0.001931, -0.000586; times rho: -0.0704, -0.0486, -0.0309, -0.0187
   negative control, finite part shifted by 1: difference 0.021208 at rho=32
CLAIM 4: PASS - tests of Lemmas 3 and 4 and Theorem B: sector factorization on random graphs, constant term of the large cut-off expansion equals the massless value, and the renormalized polarization with cut lines tends to 97/36 with error of order 1/(rho^2 p
   lift by D/4 instead of 1: finite one-loop difference -r/2, independent of the scale L; negative control, lift by (D-2)/2: -r, different
CLAIM 5: PASS - one-loop example of Theorem C: two D-dimensional lifts of one operator differ by a finite scale-independent multiple (exact, the general statement rests on proof.md)
ALL CLAIMS PASS, 35 s, Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1
5836:                 Z. Phys. C 59 (1993) 641.
5868:           59K. Fredenhagen and K. Rejzner, Batalin-Vilkovisky formalism in perturbative algebraic quantum ﬁeld theory, Commun. Math. Phys.
Action for $\Phi^{4}_{4}$ and ${\rm QED}_{4}$. Helv.Phys.Acta 66,453 (1993).

[7]
Ch.Kopper, V.A.Smirnov: Analytic Regularization and
Minimal Subtraction for $\Phi^{4}_{4}$ with Flow Equations. Z.Phys.C
59,641-645 (1993).

[8]
G.Keller: Local Borel summability of Euclidean $\Phi^{4}_{4}$:

Full text source: arxiv html

# Perturbative Renormalization with Flow Equations in Minkowski
Space

Georg Keller

Affiliation: Rotherschlössli

Affiliation: CH-6022 Grosswangen

Christoph Kopper

Clemens Schophaus
````

### TOOL CALL Bash  2026-12-29T02:09:15

````
command:
cd /WORK/PC-8100049; grep -on "#4220\|#4998\|#6433\|#6848\|#7308\|#8892" notes.md out/log.md | sort | uniq -c | head; python3 -I - <<'E'
import json
L=json.load(open('input/related_issues.json')); L=L if isinstance(L,list) else L.get('issues',list(L.values()))
for o in L:
    if isinstance(o,dict) and o.get('number') in (4220,4998,6433,6848,7308,8892): print(o['number'],o.get('title','')[:170])
E
tail -12 out/log.md | cut -c1-300
cat > scratch/fin.py <<'E'
import json,re
s=open('out/README.md').read().replace("runs about one minute on one core","runs in less than one minute on one core"); open('out/README.md','w').write(s)
r={
[setup field],"claim":"full solution",
"title":"YM-D8: the submitted Yang-Mills reference equals conventional Landau-gauge MS-bar at every order",
"open_part":"Block YM-D8 of PC-141: prove that the submitted graph coefficients C^X_{n,k} and OPE coefficients equal those of independently defined conventional dimensional renormalization in Landau gauge at every fixed order, arity, finite input, output cutoff and separated shape. The displayed statement is addressed in full. Contact terms and a Ward or stress normalization, which the block lists as further open items, are not.",
"builds_on":"None in the proof. Context: #6433 states the all-order identification as open, and #4998, #6848, #7308 and #8892 give low-order component results.",
"result":"For every admitted gauge group, every fixed order, arity, finite input list, OPE output cutoff and separated shape, the submitted coefficients $C^X_{n,k}$ and OPE coefficients equal those of conventional Landau-gauge MS-bar with the same conversion into scheme X. The conventional side is defined without the source: massless propagators, $D=4-2\\epsilon$, Speer's analytic continuation, and minimal local pole counterterms. The source sets $\\epsilon=0$ at finite infrared length $\\rho$ and then sends $\\rho$ to infinity, and the proof shows that the opposite order gives the same number. At fixed small $\\epsilon\\neq 0$ the source kernels are cut-off D-dimensional Feynman graphs, the flow equation gives the infrared limit, and a Mellin expansion identifies this limit with the massless value because no other power of $\\rho$ has exponent zero. The maximum principle carries the convergence to $\\epsilon=0$, and finiteness with locality fixes all counterterms uniquely, which covers overlapping subtractions. The proof also gives equality of all bulk and operator counterterms and of the amputated kernels at nonexceptional Euclidean momenta. Two D-dimensional forms of one operator that agree at $D=4$ give insertions that differ by constant finite mixing, which treats evanescent terms. The proof is a written one, relies on theorems read in the pinned Lean source, and does not cover contact terms.",
"checker_note":"verify.py tests consequences of each theorem with a negative control for each claim: the closure rule, the SU(2) line, vertex and ghost sign rules in exact arithmetic, the two-loop ghost counterterm with cut-off lines, the expansion lemmas on graphs, an order g^2 correlation at separated points, and a one-loop evanescent example. The all-order statements rest on proof.md and are not proved by the program.",
"sources":[l[2:].strip() for l in open('out/sources.md') if l.startswith('* ') and 'NOT opened' not in l],
"software":"Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1",
"notes":[
"Method: flow equation at fixed complex dimension, Mellin expansion in the infrared length, maximum principle, uniqueness of minimal local counterterms.",
"Hypotheses: the definitions and theorems of the pinned Lean source listed in Section 1 of proof.md. They were read, not recompiled here. The new proof is not formalized.",
"Open: contact terms at coinciding points, exceptional momenta, on-shell limits, and any particular Ward identity or stress-tensor normalization.",
"Closest earlier claim: the informal manuscript of the group (Sections 82 and 85.2, Theorem 87.1) claims all-order agreement for a target that is itself defined with an infrared cut-off. New here are the identification of the Lean objects, the independent massless target, the uniqueness argument for all counterterms, the amputated kernels and the evanescent theorem.",
"Closest published theorem on the flow side: Froeb, Holland and Hollands, arXiv:1511.09425, all-order bounds and Ward identities in a scheme fixed by the flow, without a comparison with MS-bar.",
"Kopper and Smirnov, Z. Phys. C 59 (1993) 641, treat analytic regularization and minimal subtraction with flow equations. The paper could not be opened. A search listing describes it as restricted to massive Euclidean phi^4 theory."],
[setup field]}
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
p=open('out/proof.md').read().replace("(Z. Phys. C 59, 641)","(Z. Phys. C 59 (1993) 641)"); open('out/proof.md','w').write(p)
q=open('out/sources.md').read().replace("Z. Phys. C 59, 641.","Z. Phys. C 59 (1993) 641."); open('out/sources.md','w').write(q)
open('notes.md','a').write("""
## Self-attack list (02:05 to 02:15 UTC)
- Direction of bounds: proof uses only upper bounds C rho^b. Exponents positive before integrating from 1 (M>=2 bulk, M>=1 marks). verify.py has no rigorous enclosure, all numeric tests are called tests. Ok.
- Printed numbers: README prints only exact 95/96, -35/32. Others only in check_output with tolerances in the PASS condition.
- PASS meaning: every claim line says that the all-order statement rests on proof.md.
- Lemmas at the ends: trees L=0 (j*=E), self-lines, scaleless parts, zero-momentum bridges (negative control in claim 4), |S|=1, r=0, h=0, page 0, z=0 closure. Lemma 3(c) forest formula was misdescribed, corrected and tested exactly.
- Model: irRemoved = z to 0 first, then rho. toll (Stay) covers all test sectors on one disc because Mob G includes the sector. Conventional side = Speer continuation.
- Claim type: full solution of the displayed statement (separated shapes). Contact terms, Ward and stress normalization are named as open.
- Closest earlier: manuscript 82, 85.2, 87.1. Published: 1511.09425. Kopper-Smirnov 1993 not accessible, said so.
""")
E
python3 -I scratch/fin.py; ls out

description:
Write the result file and self-attack notes, and check issue references
````

### TOOL RESULT  2026-12-29T02:09:15

````
1 notes.md:24:#6433
      1 notes.md:24:#7308
      1 notes.md:48:#6433
4220 [PC-141] Challenge: Yang–Mills roadmap — regime labels for the settled cases, a U(1) trial for weak-coupling proofs, and a graded perturbative comparison (layer B, YM-D16
4998 [PC-141] Solution: YM-D8 - a non-collinear ghost-box test with vanishing pole and tree projection
6433 [PC-141] Partial result (YM-D8): Conventional Landau-gauge MS-bar finite-probe OPE positivity, conditional scheme-X lift invariance, pseudograph forest bijection, and two
6848 [PC-141] Solution: YM-D8 — A scalar Wilson coefficient for the Ward stress at one loop and its first nonzero trace
7308 [PC-141] Partial result (YM-D8): Exact City.L0 vs. Schwinger Landau propagator identity, all-orders stress-F^2 OPE, four scheme-X invariants, and universal simple-group 1
8892 [PC-141] Solution (YM-D8): Exact bareTriangle conformal theorem, 2-loop subdivergences & City.L0 IR, 1-loop F^2 dictionary, and 2-loop general-R_xi MS-bar bridge
# Log (times from date -u)

- 2026-12-29 01:28 Start. Public issue search: no new post on block YM-D8. Pinned Lean source and assessment downloaded for reading.
- 2026-12-29 01:40 UTC. Exact two-loop computation of the Landau-gauge ghost field renormalization (four overlapping or nested diagrams, massless lines). Poles -35/32 and 95/96 in units C_A^2 (g^2/16 pi^2)^2, as expected from the published anomalous dimensions. One-loop polarization constants 89/36 
- 2026-12-29 01:47 UTC. Two-loop test with the source lines C_rho in place of massless lines and the same one-loop pole counterterms: nested graphs D1 and D3 give 9/32, -9/64 and 13/16, -1/3, equal to the massless values to 10 digits.
- 2026-12-29 01:56 UTC. Checker assembled. Source list rules transcribed for SU(2): vertices, lines and ghost loops with two and three legs equal the standard rules. The four-leg ghost loop took too long and is not claimed. Expansion lemma tested on a two-loop pinned graph. A first negative control 
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-29T02:09:18

Two of those issue titles mention all-order or two-loop content, so before I describe them as low-order component results I'm rereading what they claim.

### TOOL CALL Bash  2026-12-29T02:09:21

````
command:
cd /WORK/PC-8100049; python3 -I - <<'E'
import json,re
L=json.load(open('input/related_issues.json')); L=L if isinstance(L,list) else L.get('issues',list(L.values()))
for o in L:
    if isinstance(o,dict) and o.get('number') in (6433,7308,8892,6848,4998):
        b=o.get('body') or ''; print('=====',o['number'],len(b)); print(b[:1500 if o['number'] in (7308,8892) else 500])
        for m in re.finditer(r'(?i)[^.\n]*(all[- ]orders?|every order|remains? open|equivalen|not proved|open part)[^.\n]*',b): print('  *',m.group(0).strip()[:330])
E

description:
Read what the related earlier issues claim
````

### TOOL RESULT  2026-12-29T02:09:21

````
===== 4998 4237
### Problem

[PC-141 · Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/#commons/p/PC-141)

### Which open part does this address?

[YM-D8](https://openrsi.foundation/openrsi-physics/#yang-mills/YM-D8), an independent one-loop diagram comparison before conversion to scheme X.

### Earlier submissions this builds on

[#4275](https://github.com/OpenRSI-Foundation/physics-commons/issues/4275), [#4435](https://github.com/OpenRSI-Foundation/physics-commons/issues/4435) an
  * ### Which open part does this address?
  * This single gauge-fixed diagram leaves the full amplitude, gauge-invariant correlation functions and all-order conversion open
===== 6433 17496
### Problem

[PC-141 · Yang–Mills existence and mass gap](https://openrsi.foundation/openrsi-physics/#commons/p/PC-141)

### Which open part does this address?

[YM-D8](https://openrsi.foundation/openrsi-physics/#yang-mills/YM-D8) — Partial result toward roadmap node `YM-D8` (*Identify the submitted perturbative reference with conventional $\overline{\mathrm{MS}}$*).

**Explicit scope note (withdrawn raw-reference identification claim):** The former Theorem 1 (claiming an all-orders raw incidenc
  * ### Which open part does this address?
  * **Explicit scope note (withdrawn raw-reference identification claim):** The former Theorem 1 (claiming an all-orders raw incidence-graph identification $C^{\mathrm{inc}}_{n,k} = C^{\mathrm{sub}}_{n,k}$ between our proper-time conventional Landau-gauge $\overline{\mathrm{MS}}$ prescription and `City
  * L0` with conventional unbounded Landau-gauge $\overline{\mathrm{MS}}$ remains open
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/proof
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/paper/main
  * - *(Analytic proper-time properties for the independent prescription):* Proves analytically for our independent proper-time prescription (Section 2) joint Symanzik Mellin continuation, BPHZ forest equivalence, 1PR bridge counterterm vanishing via $U_\gamma = U_{\gamma_1}U_{\gamma_2}$, and Lowenstein–Speer $O(R^{-2}(\log R)^L)$ p
  * - *(Conditional all-orders lift invariance via `installs`):* **Assuming** that a perturbed dimensional vertex specification $U$ satisfies the explicit hypotheses `hc : Trill (pulseX G) U`, `hh : Schema false 0 d (gloss U)`, and `hp : comet d 0 M
  * Theorem 3(2) (all-orders lift invariance via `YM/FVA2/Extras/Result
  * lean` proves formal power-series conversion, Cauchy inverse uniqueness, and all-orders cancellation *assuming* $(C', O')$ is related to $(C, O)$ by formal series $(c, T)$
  * - Pinned repository snapshot: [`bochencs/pc141-ym-d8-all-orders-msbar-identification`](https://github
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/tree/9803854900c5dc7f6728adf2a8eae2442a955be5) (commit `9803854900c5dc7f6728adf2a8eae2442a955be5`)
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/proof
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/paper/main
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/paper/main
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/README
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/lean/YMD8
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/lean/YMD8/SchemeXConversion
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/lean/YMD8/ForestBijection
  * com/bochencs/pc141-ym-d8-all-orders-msbar-identification/blob/9803854900c5dc7f6728adf2a8eae2442a955be5/lean/YMD8/ExactBenchmarks
  * com/bochencs/pc141-ym-d8-all-orders-msbar-i
[... 8700 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:09:38

````
command:
cd /WORK/PC-8100049; cat > scratch/ed2.py <<'E'
import json
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a[:60],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
ctx="Public issue #7308 compares the source line with the Schwinger form of the Landau propagator exactly, with its infrared remainder, and proves all-order identities that assume a scheme conversion. Public issue #8892 computes a two-loop nested ghost self-energy and the infrared asymptotics of the source line. Its overlap with the two-loop test of claim 3 is acknowledged. Public issues #4998 and #6848 give one-loop results. #7308 and #8892 state that the all-order equivalence of the source subtraction with MS-bar is still open, and #4998 and #6848 do not claim it. None of these results is used in the proof."
s=open('out/proof.md').read()
i=s.index("* Public issues #4998, #6848, #7308 and #8892"); j=s.find("\n",i)
s=s[:i]+"* "+ctx+(s[j:] if j>0 else "\n"); open('out/proof.md','w').write(s)
sub('out/proof.md',[('conventional unbounded Landau-gauge MS-bar remains open".','conventional unbounded Landau-gauge MS-bar remains open" (MS-bar is typeset with an overline there).')])
sub('out/README.md',[("This result proves it.","This result proves it.\n* "+ctx)])
r=json.load(open('out/summary.json'))
r["builds_on"]="No earlier issue is used in the proof. Context: #6433 withdrew an all-order identification and calls it open. #7308 compares the source line with the Schwinger propagator. #8892 has a two-loop nested ghost self-energy. #4998 and #6848 give one-loop results."
r["notes"].append(ctx)
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/log.md','a').write("""- 2026-12-29 02:01 UTC. Written proof drafted: closure rule, signs, sector factorization, expansion in the infrared length, flow bounds, uniqueness of counterterms, evanescent lifts.
- 2026-12-29 02:03 UTC. Proof attacked line by line. Repaired: finiteness is required at momenta in every R^N, the sign step for the gluon line, the closure at z = 0, scaleless one-vertex parts, the choice of z_0. Order g^2 correlation at separated points added to the checker. Prior-work search repeated.
- 2026-12-29 02:10 UTC. Second full reading. The description of the spanning forests in Lemma 3(c) was wrong (it described the momentum case) and is corrected. The conclusion did not change. Exact test on 80 random graphs added to claim 4, with graphs that have a zero-momentum line as negative control. An unsupported remark about a cited paper was removed. arXiv:1511.09425 opened and cited. The paper of Kopper and Smirnov (1993) could not be opened, which is stated.
""")
E
python3 -I scratch/ed2.py
( cd out && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" ) &
( timeout 60 python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss4.txt 2>&1; echo "issues diff:"; diff /tmp/iss3.txt /tmp/iss4.txt | head -5 ) &
wait
echo "- $(date -u '+%Y-%m-%d %H:%M UTC'). Final run of the checker: all five claims pass. Final public issue search: no new post on block YM-D8." >> out/log.md
grep -n "CLAIM" out/check_output.txt | cut -c1-60
python3 -I - <<'E'
import json,re,glob
for f in ['README.md','proof.md','log.md','sources.md','summary.json','check_output.txt']:
    s=open('out/'+f).read(); print(f,len(s),'semicolons',s.count(';'),'forbidden',re.findall(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes_plan_review\.md|list_issues\.py|[setup file]|PC-8\d+|user',s))
r=json.load(open('out/summary.json')); print(len(r['title']),r['setup field'],r['claim'],len(re.findall(r'\. [A-Z]',r['result']))+1,'\\,' in r['result'],'\\\\' in r['result'],len(r['sources']))
E
grep -n "forbidden\|PC-8\|user" out/verify.py | head; ls -a out; date -u

description:
Credit earlier issues, rerun checker and issue search, validate deliverables
````

### TOOL RESULT  2026-12-29T02:10:13

````
issues diff:
verify exit 0
[1]-  Done                    ( cd out && OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo "verify exit $?" )
[2]+  Done                    ( timeout 60 python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss4.txt 2>&1; echo "issues diff:"; diff /tmp/iss3.txt /tmp/iss4.txt | head -5 )
3:CLAIM 1: PASS - the source closure rule in sectors m=0..3 
8:CLAIM 2: PASS - the transcribed source rules (SU(2), exact
14:CLAIM 3: PASS - two-loop ghost counterterm: nested graphs
23:CLAIM 4: PASS - tests of Lemmas 3 and 4 and Theorem B: se
25:CLAIM 5: PASS - one-loop example of Theorem C: two D-dime
26:ALL CLAIMS PASS, 35 s, Python 3.12.9, numpy 2.3.4, sympy 
README.md 6772 semicolons 0 forbidden []
proof.md 50886 semicolons 0 forbidden []
log.md 2188 semicolons 0 forbidden []
sources.md 3621 semicolons 0 forbidden []
summary.json 8133 semicolons 0 forbidden []
check_output.txt 3767 semicolons 4 forbidden []
96 [setup value] full solution 8 False False 14
.
..
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
Tue Dec 29 02:10:13 UTC 2026
````

## ASSISTANT  2026-12-29T02:10:19

Everything passes, but `log.md` and `sources.md` are shorter than I expected, so I'm checking that nothing was lost. I'm also removing the four semicolons from the checker's printed messages.

### TOOL CALL Bash  2026-12-29T02:10:21

````
command:
cd /WORK/PC-8100049/out; wc -c *.md; cut -c1-110 log.md; echo; cut -c1-110 sources.md; echo; grep -n "^#\|7308\|1511" README.md | cut -c1-120; grep -no ".\{30\};.\{20\}" check_output.txt; grep -n '"; \| ; \|independent of the scale L; ' verify.py | cut -c1-60

description:
Check deliverables are complete and locate semicolons
````

### TOOL RESULT  2026-12-29T02:10:21

````
6772 README.md
 2188 log.md
50888 proof.md
 3621 sources.md
63469 total
# Log (times from date -u)

- 2026-12-29 01:28 Start. Public issue search: no new post on block YM-D8. Pinned Lean source and assessment d
- 2026-12-29 01:40 UTC. Exact two-loop computation of the Landau-gauge ghost field renormalization (four overl
- 2026-12-29 01:47 UTC. Two-loop test with the source lines C_rho in place of massless lines and the same one-
- 2026-12-29 01:56 UTC. Checker assembled. Source list rules transcribed for SU(2): vertices, lines and ghost 
- 2026-12-29 02:01 UTC. Written proof drafted: closure rule, signs, sector factorization, expansion in the inf
- 2026-12-29 02:03 UTC. Proof attacked line by line. Repaired: finiteness is required at momenta in every R^N,
- 2026-12-29 02:10 UTC. Second full reading. The description of the spanning forests in Lemma 3(c) was wrong (
- 2026-12-29 02:10 UTC. Final run of the checker: all five claims pass. Final public issue search: no new post

# Sources opened

* Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit c1bb5a5566b2bad9d593980d470439f815895317, http
* Assessment texts in `yang-mills-group/submissions`, commit 923ac56b962c3981c9068f0b47ef47eb6ae3e9d7, https:/
* Informal manuscript of the group , https://github.com/yang-mills-group/OpenAI-informal-20261115 . Used: Sect
* T. Yu. Semenova, A. V. Smirnov, V. A. Smirnov, On the status of expansion by regions, arXiv:1809.04325, http
* A. V. Smirnov, V. A. Smirnov, Hepp and Speer Sectors within Modern Strategies of Sector Decomposition, arXiv
* K. Schultka, Toric geometry and regularization of Feynman integrals, arXiv:1806.01086, https://arxiv.org/abs
* K. G. Chetyrkin, Four-loop renormalization of QCD, arXiv:hep-ph/0405193, https://arxiv.org/abs/hep-ph/040519
* M. B. Froeb, J. Holland, S. Hollands, All-order bounds for correlation functions of gauge-invariant operator
* A. N. Efremov, R. Guida, Ch. Kopper, Renormalization of SU(2) Yang-Mills theory with Flow Equations, arXiv:1
* Ch. Kopper and V. A. Smirnov, Analytic regularization and minimal subtraction for phi^4 in four dimensions w
* Keller, Kopper, Schophaus, Perturbative Renormalization with Flow Equations in Minkowski Space, arXiv:hep-th
* H. Sonoda, On the relation between RG and ERG, arXiv:hep-th/0612294, https://arxiv.org/abs/hep-th/0612294 . 
* Baldazzi, Percacci, Zambelli, Functional Renormalization and MS-bar, arXiv:2009.03255, https://arxiv.org/abs
* R. Trinchero, The exact renormalization group and dimensional regularization, arXiv:2202.03294, https://arxi
* Public issues of the Physics Commons on PC-141: #4220, #4998, #6433, #6848, #7308, #8892. Used: comparison o

1:# The submitted Yang-Mills perturbative reference equals conventional Landau-gauge MS-bar at every order
5:## Result
16:## Claims
26:## Reproduce
30:## What the result relies on, and what stays open
38:## Entry data asked for by the block
46:## Closest earlier statements
50:* The closest published theorem on the flow side is by Froeb, Holland and Hollands (arXiv:1511.09425): all-order boun
52:* Public issue #7308 compares the source line with the Schwinger form of the Landau propagator exactly, with its infr
9:graph [True, True, True, True]; Z2 = 95/(96*e) - 35
19:^2: -6.4347, -6.1097, -6.0275 ; pole 2.1666666667 (
21:0.006073, -0.001931, -0.000586; times rho: -0.0704,
24:/2, independent of the scale L; negative control, l
23:    # plane integral of e^{-A(k^2+u)} , u=r^2 : (pi/A)^{n
252:K2,L2,X=sp.symbols('K2 L2 X')   # K2=k^2, L2=l^2, X=(k+l
276:    # use generic decomposition: vectors k,l ; metric co
323:    # colour: f^{acd} f^{bcd}=C_A ; vertex2 legs incomin
345:    # D1: a=-(1-1/D) int 1/k^6 * k^2 s(k) ; D3: a=-(1-1/
364:        left=Pm[0]; right=Pm[2]; mid=Pm[1]*k1   # v1: p 
374:        # factors: (ig)^3 * (-g i) = -g^4*i^4 = -g^4 ; a
583:    info("deviation times rho^2 p^2: "+", ".join(f"{r:.4
587:    info(f"separated points, order g^2 of <A A> at |x|=1
598:    info(f"lift by D/4 instead of 1: fi
[... 17 more characters cut ...]
````

## ASSISTANT  2026-12-29T02:10:23

Nothing is missing. Now the last text fixes in the checker's messages, and one final run.

### TOOL CALL Bash  2026-12-29T02:10:26

````
command:
cd /WORK/PC-8100049/out; python3 -I - <<'E'
s=open('verify.py').read()
for a,b in [(' ; pole ',', pole '),('; times rho: ',', times rho: '),('scale L; negative','scale L. Negative'),]:
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
import re
i=[m.start() for m in re.finditer(r'; Z2 = ',s)]; assert len(i)==1; s=s.replace('; Z2 = ',', Z2 = ')
open('verify.py','w').write(s)
E
OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -c ';' check_output.txt; grep -c "PASS -" check_output.txt; tail -1 check_output.txt; python3 -I -c "import json;print(json.load(open('summary.json'))['setup field'])"; ls

description:
Remove semicolons from messages and rerun the checker
````

### TOOL RESULT  2026-12-29T02:11:01

````
exit 0
0
5
ALL CLAIMS PASS, 35 s, Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1
[setup value]
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-29T02:11:02

Done.

## USER  2026-12-29T02:27:25

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-29T02:27:27

````
command:
cd /WORK/PC-8100049; date -u; ls -la . out; wc notes_review.md; sed -n 1,140p notes_review.md

description:
Read the review
````

### TOOL RESULT  2026-12-29T02:27:27

````
Tue Dec 29 02:27:27 UTC 2026
.:
total 180
drwxrwxr-x    7 user user  4096 Dec 29 02:27 .
drwxrwxr-x 1298 user user 57344 Dec 29 02:27 ..
-rw-rw-r--    1 user user 14613 Dec 29 00:59 notes_plan_review.md
-rw-rw-r--    1 user user 11650 Dec 29 00:59 notes_statement.md
drwxrwxr-x    9 user user  4096 Dec 29 02:07 dl
drwxrwxr-x    2 user user  4096 Dec 29 00:59 input
-rw-rw-r--    1 user user  8574 Dec 29 02:09 notes.md
drwxrwxr-x    2 user user  4096 Dec 29 02:09 out
-rw-rw-r--    1 user user 11619 Dec 29 00:59 notes_plan.md
-rw-rw-r--    1 user user  3490 Dec 29 00:59 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 29 01:31 probe
-rw-rw-r--    1 user user 14036 Dec 29 02:27 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 29 02:09 scratch

out:
total 124
drwxrwxr-x 2 user user  4096 Dec 29 02:09 .
drwxrwxr-x 7 user user  4096 Dec 29 02:27 ..
-rw-rw-r-- 1 user user  6772 Dec 29 02:09 README.md
-rw-rw-r-- 1 user user  3766 Dec 29 02:11 check_output.txt
-rw-rw-r-- 1 user user  2188 Dec 29 02:10 log.md
-rw-rw-r-- 1 user user 50888 Dec 29 02:09 proof.md
-rw-rw-r-- 1 user user  8133 Dec 29 02:09 summary.json
-rw-rw-r-- 1 user user  3621 Dec 29 02:09 sources.md
-rw-rw-r-- 1 user user 34612 Dec 29 02:10 verify.py
   75  2224 14036 notes_review.md
[setup line removed]
Closest earlier result: Informal manuscript of the group (yang-mills-group/OpenAI-informal-20261115), Theorem 87.1 with Section 85.2: claims agreement with dimensional MS at every order and that specialization to D = 4 commutes with the infrared limit, by the same disc and Cauchy method, for its own Schwinger-scale definition of the massless integrals. The assessment (yang-mills-group/submissions, commit 923ac56) reserves "a full identification with an independently specified conventional reference" for future work.
[setup line removed]

Review run 2026-12-29, 02:11 to 02:27 UTC.

## 1. Does it settle the whole question?

Question (statement field of input/problem.json), part by part.

| Part | Status | Claim that settles it |
|---|---|---|
| "For each admitted gauge group" | settled | Theorems A, B and Corollary hold for every compact simple G. The group enters through structure constants only. |
| "and the matched Wilson run of YM-D16" | settled by transfer | The run enters only through the position prescription of the conversion. (S7): `Reference` is a subsingleton fixed by `graphCorrelation` (I read `Reference.lean` lines 35 to 52). |
| "the submitted graph coefficients C^X_{n,k} and OPE coefficients equal those of independently defined conventional dimensional renormalization in Landau gauge" | settled (written proof) | Theorem B plus Corollary. Conventional side (C1) to (C4): massless lines, Speer continuation, minimal local pole counterterms. Independent for the action and for the correlations. For composite operators the D-dimensional seed is the one of the source, and the OPE coefficients are read off the correlations by the reading of the source. |
| "after the specified field and coupling conversion into scheme X" | settled by transfer | Same conversion on both sides, unique by `conversionValid_unique`. The conversion itself is not derived. 
[... 11717 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:27:34

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS
echo "## defs"; grep -rnE "(def|abbrev|structure|theorem|lemma|class|inductive) (program|platform|mend|irRemoved|Parade|vampV|vamp|Vibe|leader|comet|Trail|plow|kPrice|pageZ|Ice|integratePins|pinTower|joined|preparation|contracted|bulkCT|sectorCT|step0|drive0|grow_host|altitude|swing|Fuel|Tail|L0|screened|full_regulation|fullGraph|graphCorrelation|dotty|bridgeG|closeG|gage|tenorK|MS_Data|limitHere|msbarCoefficients|valid_iff_eq_reference|conversionValid_unique|ConversionValid|bridgeTerm)\b" YM/MS $N YangMills/PerturbativeMatching MSConversion.lean | cut -c1-330

description:
Locate the Lean definitions to quote
````

### TOOL RESULT  2026-12-29T02:27:34

````
## defs
YM/MS/City/Lines.lean:13:def L0 (r:ℝ): YMflow D
YM/MS/Hem/Glory.lean:10:def mend (U: ℝ→Mob G)(x:ℝ): Mob G:= fun m l=> ∫ t in Iic x,U t m l
YM/MS/Hem/Choose.lean:5:def vamp (z:ℂ)(h ℓ:ℕ): ℂ:= -(h:ℂ)+toll z ℓ
YM/MS/Hem/Goal.lean:25:structure Trail (F J:Mob G)(a:ℂ): Prop where
YM/MS/Vibe/Dart.lean:28:lemma grow_host (hp:leader G X f g) (n:ℕ): Host (program G n X+step0 G (X n)) 4:= by
YM/MS/Vista/Leaf.lean:30:lemma altitude (p:Orbit.Zone n): pdist (p+p)= 2*pdist ( thumb n p ):= by rw [downward]; exact caress ..
YM/MS/Vista/Folk.lean:22:abbrev Tail (V:Visa I)(L:I→Side)(p:(After V L).time):= exp (-eps_gain * ( tstart p-until0 L p.1 ))
YM/MS/Swirl/LandLine.lean:17:def Tail : YMflow A
YM/MS/Swirl/LandLine.lean:30:abbrev Fuel (t:ℝ): YMflow A:= fun i j p=> (1-(low t p:ℂ))*Tail i j p/2
YM/MS/Swirl/LandLine.lean:35:lemma swing {t:ℝ}: HasDerivAt (fun t=>Fuel t x y p) (L0 t x y p) t:= by
YM/MS/Pearl/Ivy.lean:12:abbrev Vibe (h:ℕ)(F H: Flats G): Prop:=∀ᶠ i in dotty, ∀ ℓ,Mell.Trail (F ℓ i) (H ℓ i) (vamp i h ℓ)
YM/MS/Pearl/Flats.lean:13:def Parade (F:Flats G)(h:ℕ)(y s:ℝ): Coat G:= fun i=> F.sum (fun ℓ F=> hikeP i h ℓ y s (F i))
YM/MS/Shine/Purity.lean:10:def Ice (m:ℕ)(F:Mob G)(i:ℂ): Mob G:= i⁻¹^m • F
YM/MS/Shine/Perch.lean:7:abbrev dotty := 𝓝[≠] (0:ℂ)
YM/MS/Shine/Mud.lean:11:def altitude (n:ℕ)(f:ℂ→Mob G): Prop:= Live (paid n f)
YM/MS/ScaleForest/Glue.lean:56:def bridgeG (K : Rip G) (F H : Mob G) : Mob G :=
YM/MS/ScaleForest/Glue.lean:80:def closeG (K : Rip G) (z : ℂ) (y : ℝ) (F : Mob G) : Mob G :=
YM/MS/Arc/Pumps.lean:11:def gage (m:ℕ): ℝ:= π⁻¹^m *2*(-(2:ℝ)⁻¹)^(m+1)
YM/MS/Arc/Doves.lean:13:lemma joined : IsPreconnected Town:= by
YM/MS/Rock/StarRy.lean:17:abbrev kPrice (F:Mob G): Prop:= fell 0 (fun _:Unit=> 1) (fun _=>F)
YM/MS/Echo/Clear.lean:38:lemma joined (hf:∀ i,Tuned (F i) 0)(hp:stamped n F s)(hv:stamped n H t)(hd:Disjoint s t)(h:NoWeight n F sG)(hu:NoWeight n H sG): NoWeight n ( F ⋄ H ) sG:= by intro i hi; rw [ moveLeib hf hp hv hd h i hi, ( keeps_o (X:=F) (show similar ( steadyE B sG H ) 0 n from hu) hi ).1, map_zero ]; rfl
YM/MS/Heat/Signal.lean:55:lemma L0 : Z (J (P H)+ L H)=Z (P (J H)):= funext fun i=> h.linear i
YM/MS/Milk/Pure.lean:59:lemma step0 : Tint L Q 1=coin 1:= by unfold Tint; rw [LinearMap.comp_apply,Normal.pure,t_1]
YM/MS/Mach/Spray.lean:31:structure Tail (F:Rack G n)(v:Mield G n) (z:ℂ): Prop where
YM/MS/Alps/Easy.lean:14:def plow (a:ℂ)(t:ℝ)(F:Mob G): Mob G := fun _ l=> amount (a+(mass l:ℂ)) t * F _ (sr t l)
YM/MS/Dock/Make.lean:26:abbrev step0 (G:Gauge):= CycleN (A0 G 0)
YM/MS/Dock/Dance.lean:23:abbrev drive0 (G:Gauge):= TreeN (A0 G 0)
YM/MS/Garment/Wick.lean:19:def L0' (s:ℝ): Rip G:= fun _=> Landau.choir (laplace (dotLow (exp s))) id
YM/MS/Graphical/IntegratePins.lean:14:def integratePins (F : Schedule G) : Schedule G := fun t z=> mend (fun x=> F x z) t
YM/MS/Graphical/DeepClusters.lean:13:def pinTower (y : ℝ) (F : Schedule G) (n : ℕ) := ∑ i∈ Finset.range (n+1), runCloses y F i
YM/MS/Graphical/Panels.lean:27:def irRemoved (x : I→Tone.QP) (s : Finset I) (k : ℕ): ℂ := limUnder atTop (fun t:ℝ=> regularPart (Population.clusters (allScale X u y x) s k) t 0 [])
YM/MS/Graphical/Panels.lean:29:def fullGraph (x : I→Tone.QP) := Puff.Mom.bouquet (irRemoved X u y x)
YM/MS/Graphical/Lines.lean:22:def bridgeTerm (s : ℝ) (F H : Mob G) (u v : Legs (Shore G m)) : ℂ :=
YM/MS/Train/MeasureD.lean:13:def tenorK (z:ℂ)(y:ℝ): ℂ:= weight z 1 y * feeD z
YangMills/WilsonProof/NativeSupport/YM/MS/Hem/Choose.lean:15:@[simp] lemma vampV (z:ℂ)(n:ℕ): vamp z n 0= -(n:ℂ):= by simp [vamp,toll]
YangMills/WilsonProof/NativeSupport/YM/MS/Pearl/Flats.lean:21:lemma pageZ (h:ℕ)(y s:ℝ): Parade (0:Flats G) h y s=0:= by ext; simp [Parade]
YangMills/WilsonProof/NativeSupport/YM/MS/Heat/Health.lean:18:def Trail (l: tagSmooth E A P): Prop:= ∀ i∈l, ContDiff ℝ ∞ i.2
YangMills/WilsonProof/NativeSupport/YM/MS/Mach/Land.lean:24:structure MS_Data (G:Gauge){B:Deck G}(A: Booked B) where
YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean:17:def program (G:Gauge)
[... 2261 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:27:37

````
command:
cd /WORK/PC-8100049; grep -an "85\.2\|specializing and taking\|specializ.* and taking\|exactly full-space\|full-space DR" dl/informal/m.txt | cut -c1-200 | head; grep -an "A command to\|command to$" dl/informal/m.txt | head -3; L=$(grep -an "resolving that ambiguity" dl/informal/m.txt | head -1 | cut -d: -f1); sed -n "$((L-60)),$((L+12))p" dl/informal/m.txt | cut -c14-150
grep -n -i "numerator\|renormaliz" /PAPERS/1809.04325.txt | cut -c1-220 | head; grep -n -i "speer\|numerator" /PAPERS/1806.01086.txt | cut -c1-200 | head -30

description:
Read the manuscript passage and convergence-domain sources
````

### TOOL RESULT  2026-12-29T02:27:37

````
37499:         (85.2)           UZ(ρ) ∼∗ CNρN for every fixed N > 0.
37520:            The pinned recursive version likewise tends to zero by (85.2). This proves the asserted equality
37534:            value. It gives the same rapid estimate (85.2) for |Z| ≥ 2, and also lattice-to-continuum difference
37592:               85.2. Commuting dimensional specialization with the infrared limit. Our comparison with
37753:           This proves that our results use exactly full-space DR integrations in the stated massless, sepa-
                              ρ,z
nd each scalar component is bounded with a limit, error on replacing the limit by ρ at most
ρ−αY(ρ)C. Use the lattice gain aξ also on differences (including convergence-tail differences). For
ingletons of positive weight use the known single-mark bounds: the scalar limit there is zero too.
he unit obeys the assertion identically with no contractions. For |Z| ≥ 2, in the right hand side
f its flow, every marked component in use must be nonconstant due to the contraction. Thus the
orcings have star cost Cσ−αY(σ)C for all σ ≥ 1, with the same gain on lattice comparisons. Recall
ere and below that nonconstant marked components in this calculation have total surviving-field
eight W ≥ 1 (indeed at least two with the color and ghost invariance). So after rescaling those
stimates to ρ the integration from 1 to ρ gives (85.3) for such components; changes of anchor are
ounded throughout in these units. For a scalar component the tail from ρ to infinity also converges
s asserted. This finishes the induction.
 For clarity on the cutoff choice, the scalar limit just obtained in the continuum doesn’t depend on
ncreasing or changing M (take both large enough). Use Theorem 82.3 and compose at length ρ with
he change of P at that length. On separated Z the resulting composition graphs at fixed orders with
t least one changed line and at least one mark, evaluated on the scalar output, cost O(Cρ−αY (ρ)C)
s ρ → ∞. Indeed that line is a shell-type kernel in ρ units with arbitrary Schwartz bounds (and
                                    CONTINUUM YANG-MILLS THEORY                                   705
  the same is true of every line in the inter-cutoff composition); each attached marked input with at
  least one contracted slot must be nonconstant so supplies the asserted gain, and unmarked kernels
  are bounded by the translation estimates. One can see the latter gluing bound on any composition
  graph by retaining a tree of contracting shell lines for integrating the unmarked translation centers
                                            4
  (root at a marked component), costing ρ per center and arbitrary scaled moment payment, and
  using all other shell lines directly as smooth factors. Any marked contact pieces supported on
  source diagonals do not test here. A source-containing graph with no changed contraction is the
  unchanged output. Thus the limit defines the ordinary regulator-removed separated answers of this
  continuum dimensional prescription, without any lattice IR assumptions.
     At order zero in g in the scaled operator convention, these continuum answers are the usual free
  Wick correlations. Indeed only pairings of free fields on the minimum-rank stencils can contribute
  away from contacts (unmarked higher-rank vertices already cost positive g powers after scaling; un-
  marked counterterms likewise). Self-pairings on the same free symbol use the dimensional massless
  prescription and vanish at infinite ρ: directly P0,ρ contractions internal to one homogeneous symbol
  of derivatives are homogeneous powers of ρ−1 times logs by the calculation above, with positive in-
  verse powers because a pair of fields of positive combined weight was contracted. There are also no
  marginal pole counterterms at this order converting such free internal contraction graphs into lower-
  rank derivative fields of the same dimension: contractions 
[... 5446 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:28:28

````
command:
cd /WORK/PC-8100049; sed -n 37616,37765p dl/informal/m.txt | cut -c14-150

description:
Read the rest of manuscript Section 85.2
````

### TOOL RESULT  2026-12-29T02:28:28

````
anchored packet class for the plane-wave kernels in k = σp units at a finite length σ, normalized by
   dividing the reading by σW (W of unpinned surviving dynamical variables). Remove the common
   plane-wave phase of translation to the pin. Allow in the packet integral terms
                                               t           X            
                                                                        
   (85.4)                           P(k)exp −k Ck+i            kj · uj/σ   ,
                                                             j
   where each uj is a bounded linear combination with real coeﬀicients of the placement differences
   in the bounded cluster, and the same bounds on C ≥ 0 and monomial degree as in Lemma 82.1
   are used (updated through each finite calculation; polynomial tensors can also use the four fixed
   vectors). Use the same meromorphic measure convention for all these data. If comparing equality in
   this new calculus by Taylor tensors, keep the four preferred-vector components independent of their
   orthogonal complement, i.e. one can expand every delta into the sum of the four corresponding
   projectors and a complement metric. Use no identities on that complement beyond ordinary open
   metric pairing, trace D −4. Lemma 82.1 thus still applies for an added loop Gaussian contraction,
   now also with bounded plane-wave phases at fixed scales. To spell this out, Gaussian integration
   including the linear phases simply adds a bounded real-exponential factor exp(−|u|2/(C′σ2)) with
   some fixed C′ > 0 in the weights for the appropriate combination u of phases on the integration
   variable, transmits boundedly many phases on external waves (adding to their uj bounded linear
   combinations of the same vectors), and may cost (1 + σ−1)C′ from polynomial factors evaluated
   on these linear sources. This is with a uniformly positive added Gaussian damping in that loop,
   as from a shell covariance, whose predicted complementary tensor contractions are still exactly the
   dimensionally continued Gaussian rule with traces D. It is well-defined on packet equality as in
   the same lemma: with suﬀiciently large additional damping, Taylor summation against Gaussian
   moments converges also for this phase (choose damping at first depending also on the bounded
   |uj|/σ at that application, e.g. expand the linear exponential absolutely as well; its mth absolute
   gaussian moment after division by m! is bounded by Cm/√m! allowing any bounded trace factors;
   mixed with quadratic terms one may equivalently use two decreased fractions of the damping for
   this absolute test). The result then continues in the damping for the integral formula including
   the phase. Open-tensor Taylor identities with fixed-vector factors in this argument can as before
   be checked by testing in arbitrarily large integer complement dimension with those vectors held
   fixed.  Or one can always do the calculation on the given representative. When specializing at
   D=4,Taylor equality in these packets implies equality of Fourier functions and the corresponding
   distribution readings with polynomial tests: (85.4)’s transform is again a Gaussian measure (now
   translated by the offsets) with polynomial derivatives, at any fixed σ.
      For a singleton pin the anchored object at finite σ is just the DR translation calculation of
   Section 82 on the corresponding source slot, with that conservation factored out. Thus it has these
   packets with uj = 0. With bare dimensional vertices their bounds at operator weight di and graph
   loop count b (no coupling rescaling yet) cost Cσ−di+2bℜǫ away from poles, with meromorphy as
   before, and with MS vertices they cost for example
   (85.5)                                    Cσ−dimax(σ,σ−1)η,
   at fixed total loop order on a suﬀiciently small complex disc |ǫ| ≤ cη (pay poles if working with
   meromorphic inter
[... 10240 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:28:32

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS
s(){ echo "#### $1:$2"; sed -n "$2p" $1 | cut -c1-420; }
s YM/MS/Hem/Goal.lean 1,40; s YM/MS/Hem/Choose.lean 1,12; s YM/MS/Pearl/Flats.lean 1,24; s YM/MS/Pearl/Ivy.lean 1,22; s $N/Dock/Recipes.lean 10,34; s YM/MS/Shine/Purity.lean 5,14; s $N/Shine/Purity.lean 10,18; s YM/MS/Hem/Foundation.lean 30,42; s YM/MS/Alps/Easy.lean 5,18; s YM/MS/Rock/StarRy.lean 8,22; grep -rnE "def (LPT|fell|toll|hikeP|weight|feeD|Merg|TreeN|CycleN|A0|laplace|dotLow|low|choir|amount|sr|shortB|shortM|Mob|T)\b" YM/MS $N | cut -c1-300; grep -rnE "(structure|abbrev) (LPT|fell|Mob|T|Rip|Drive|Bil)\b" YM/MS $N | cut -c1-300

description:
Read the Lean flow and page definitions
````

### TOOL RESULT  2026-12-29T02:28:32

````
#### YM/MS/Hem/Goal.lean:1,40
import YM.MS.Hem.Rita
/-!
# Resolvent solves scaled IVP (constant Euler pole argument)

Projection polynomial part treated separately, no heat-scale lower cutoff.
 -/
set_option autoImplicit false
noncomputable section
namespace YM.MS.Hem.Mell
open Set Filter Function Finset MeasureTheory Metric Arc Real
open Plane Koszul Heat Flux Landau Arts Pilot Spin Arc Wire Rock Path Oceans Plum Alps Garment Color _root_.YM.MS.Shine
open scoped Topology ContDiff Interval
variable {I:Type} {G:Gauge} {W S: Mob G} {x:ℂ} {n m:ℕ}
lemma word (p q:ℝ): plow x p (wood n x q W) = wood n x (p+q) W:= snow ..
lemma frame_time (p:ℝ): plow x p (progress n x W)=mend (fun s=>wood n x s W) p:= by
    funext m l; change Alps.amount _ p * (∫ t in Iic (0:ℝ), wood n x t W m (sr p l))=_; rw [← integral_const_mul]; change (∫ t in Iic (0:ℝ), plow x p (wood n x t W) m l)=_ ; simp_rw [word]; unfold mend; obtain he:= (measurePreserving_add_left (MeasureSpace.volume:Measure ℝ) p).setIntegral_preimage_emb (Homeomorph.addLeft p|>.measurableEmbedding) (fun t=>wood n x t W m l) (Iic p); have hm:(p + · ) ⁻¹' 
lemma frame_lim : Wind (fun t=> plow x t (progress n x W)) atBot 0:= by
    intro m l; simp_rw [frame_time]; exact tendsto_integral_Iic_zero tendsto_id -- check start
lemma frame_inv (h:kPrice W)(hp:0<x.re+n)(s:ℝ) : speed (fun t=> plow x t (progress n x W)) (wood n x s W) s:= by
    intro m l; let F(t:ℝ):=wood n x t W m l; simp_rw [frame_time,mend]; obtain hz:Continuous F:= sturdy_wood h l; have hv := frame h hp;
    let H (t:ℝ):= ∫ x in Iic t,F x; change HasDerivAt H (F s) s; rw [show H=(fun t=> (∫ x in (0:ℝ)..t, F x)+ H 0) from funext (fun i=> sub_eq_iff_eq_add.mp (intervalIntegral.integral_Iic_sub_Iic (hv 0 m l) (hv i m l)))]; exact ( intervalIntegral.integral_hasDerivAt_right (hz.intervalIntegrable _ _) hz.aestronglyMeasurable.stronglyMeasurableAtFilter hz.continuousAt).add_const (H 0)
lemma senior_c (h:kPrice W)(s:ℝ) : speed (fun t=> plow x t (Tad W n)) ((x+n) • (plow x s (Tad W n))) s:= by
    intro m l; simp_rw [move_tad h]; convert (amountD (x+n) s).mul_const (Tad W n m l) using 1; rfl; rfl; exact mul_assoc (x+n) (amount (x+n) s) (Tad W n m l) |>.symm
-- package ODE
structure Trail (F J:Mob G)(a:ℂ): Prop where
   derive s: speed (fun s=> plow a s F) ( plow a s J) s
-- ∆ phase later
namespace Trail
variable {L R T: Mob G}
lemma plus (h:Trail W S x)(hv:Trail L R x): Trail (W+L) (S+R) x:= by constructor; intro i; simp_rw [← cert,map_add]; exact speed_add (h.derive i) (hv.derive i)
lemma smul (h:Trail W S x)(q:ℂ): Trail (q • W) (q • S) x:= by constructor; intro t; simp_rw [← cert,map_smul]; exact speed_mul (h.derive t) q
lemma zero : Trail (0:Mob G) 0 x:= by constructor; intro s; simp_rw [← cert,map_zero]; exact fun _ _=> hasDerivAt_const _ _ -- check
lemma prog_p (h:kPrice W)(hp:0<x.re+n): Trail (progress n x W) (Hem.clear n W) x:= ⟨ frame_inv h hp ⟩
lemma u_pose (h:kPrice W): Trail (Tad W n) ((x+n) • Tad W n) x := ⟨fun s=> by rw [← cert,map_smul]; exact senior_c h s⟩
end Trail
end YM.MS.Hem.Mell
#### YM/MS/Hem/Choose.lean:1,12
import Mathlib.Analysis.Complex.Basic

namespace YM.MS.Hem.Mell
def toll (z:ℂ)(ℓ:ℕ): ℂ:= -(2:ℂ)*z*ℓ
def vamp (z:ℂ)(h ℓ:ℕ): ℂ:= -(h:ℂ)+toll z ℓ
end YM.MS.Hem.Mell
#### YM/MS/Pearl/Flats.lean:1,24
import YM.MS.Pearl.Broach
import YM.MS.Shine.Mud

set_option autoImplicit false
noncomputable section
namespace YM.MS.Pearl
open Set Filter Function Finset MeasureTheory Metric Arc Real
open Plane Koszul Flux Landau Arts Arc Wire Rock Alps _root_.YM.MS.Shine Hem Mell
open scoped Topology ContDiff Interval
variable {G:Gauge} {h ℓ:ℕ}
abbrev Coat (G:Gauge):=ℂ→Mob G
abbrev Flats (G:Gauge):= ℕ →₀ Coat G
def Parade (F:Flats G)(h:ℕ)(y s:ℝ): Coat G:= fun i=> F.sum (fun ℓ F=> hikeP i h ℓ y s (F i))
variable {F:Flats G}
abbrev Rent (F:Flats G)(j:ℕ): Prop:= ∀ i, altitude j ( F i)
end YM.MS.Pearl
#### YM/MS/Pearl/Ivy.lean:1,22
import YangMills.WilsonProof.NativeSupport.YM.MS.Pearl.Flats
/-!
# Press stationarity through weights κ
[... 10261 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:28:35

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS
s(){ echo "#### $1:$2"; sed -n "$2p" $1 | cut -c1-420; }
s $N/Graphical/Leading.lean 60,140; s YM/MS/Hem/Glory.lean 6,14; s YM/MS/Graphical/Panels.lean 8,34; s $N/Graphical/ManyRoot.lean 62,92; s YM/MS/Graphical/IntegratePins.lean 8,18; s YM/MS/Graphical/DeepClusters.lean 8,18; s YM/MS/Garment/Wick.lean 12,24; s YM/MS/Dock/Make.lean 18,34; s YM/MS/Dock/Dance.lean 15,28; s YM/MS/Swirl/LandLine.lean 8,45; s YangMills/PerturbativeMatching/GraphCoefficients.lean 25,60; s YangMills/PerturbativeMatching/Reference.lean 14,55; s MSConversion.lean 86,130

description:
Read counterterm, cluster and coefficient definitions
````

### TOOL RESULT  2026-12-29T02:28:35

````
#### YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean:60,140
  induction u using Multiset.induction with
  | empty => simp [total]
  | cons i u ih =>
    simp only [total,Multiset.map_cons,Multiset.sum_cons,map_add,LinearMap.add_apply,smul_add]
    exact congr_arg₂ (·+·) rfl ih

lemma all_total_forcing (S : Finset (ℕ×ℕ)) (L R : ℕ→ Multiset Diagram) :
    total (distributeS S L R) (fun k=> input a h k b) =
      fee b • ∑ p∈S, drive0 G (allPages h a (L p.1) true) (allPages h a (R p.2) b) := by
  unfold distributeS
  rw [total_bind]; simp_rw [total_junction]; simp only [Finset.smul_sum]; rfl
lemma all_tree_seeds (S : Finset (ℕ×ℕ)) (L R : ℕ→ Multiset Diagram) :
    total (distributeS S L R) (fun k=> initialVertex a k b) = 0 := by
  unfold distributeS; rw [total_bind]; simp_rw [total_bind]; simp [total,initialVertex]

variable (G)
lemma eval_ambient (q : ℕ→Mob G) (j : ℕ) (g : Diagram) : evaluate G a h g true=evaluate G q j g true:= by
  induction g with
  | lit n=> rw [evaluate,evaluate]; rfl
  | close g ih => rw [evaluate,evaluate,ih]; rfl
  | merge g f ih h => rw [evaluate,evaluate,ih,h]; rfl


/-- Pole table for the unmarked exponent, with **counterterm sign** included. -/
def bulkCT (n : ℕ) := allCT 4 (0:ℕ→ Mob G) (ambient n) true
lemma bulk_P (a : ℕ→Mob G)(n h : ℕ) : allPages h a (ambient n) true = bulk G n:= by
  unfold bulk allPages; exact total_congr _ _ _ (fun i hi=> congr_arg _ (eval_ambient G ..))

theorem ambient_bob (n : ℕ) :
   Bob true 4 0 (↑(rankRoom 4 true n)) (program G n (bulk G)) (bulk G n)
      (gloss (pulseX G) n) (bulkCT G n) := by
  by_cases ht : n = 0
  · subst n; unfold program bulkCT bulk allPages allCT shortB; rw [ambient_zero];
    rw [show gloss (pulseX G) 0 = 0 from funext (fun _=> (Up0 G))]
    simp only [Nat.antidiagonal_zero, total, Multiset.map_zero,Multiset.sum_zero]
    rw [Finset.filter_false_of_mem (by simp)] -- false filter
    rw [Finset.sum_empty,smul_zero,Bob,map_zero,zero_add]; exact ⟨Joint.zero, fun i=> Cap0.zero,Cap0.zero⟩
  let S := shortB n; let u := {lit n}+distributeS S ambient ambient
  obtain h : Is true n u := Is.sum (Is.litV (fun _=> by omega))
    (Is.dist (fun i _=> is_ambient i.1) (fun i _=> is_ambient i.2) (Finset.filter_subset ..))
  have hz := all_bases u h (show ∀ i, VertexOK false 4 ((0:ℕ→ Mob G) i) from
     fun _=> ⟨fun _=>Home.zero _,Cap0.zero⟩)
  unfold u at hz; rw [total_add,total_add,all_total_forcing,all_tree_seeds] at hz
  have he : tower true 4 n u=ambient n := (ambient_unfold (by omega : 0<n)).symm
  rw [he] at hz
  simp only [total,Multiset.map_singleton,Multiset.sum_singleton,input,initialVertex,zero_add,
        add_zero] at hz; exact hz

/-- Bulk recursion realized by the graph operands. -/
theorem preparation : leader G (bulk G) (gloss (pulseX G)) (bulkCT G) := fun n=>
  ⟨⟨_,ambient_bob G n⟩, fun hn=> hn.symm ▸ (show bulk G 0 = 0 from by
      unfold bulk allPages; rw [ambient_zero]; simp [total])⟩


/-- Marked pole table with the same signs as `bulkCT`. -/
def sectorCT (h : ℕ) (a : ℕ → Mob G) (n : ℕ) : Coat G := allCT h a (insertions h n) false

lemma mark_bob (hp : ∀ i, VertexOK (G := G) false h (a i)) (n : ℕ) :
    Bob false h 0 (↑(rankRoom h false n)) (platform (bulk G) n (sectorMark G h a)) (sectorMark G h a n)
      (gloss a n) (sectorCT G h a n) := by
  let S := shortM n; let u := {lit n}+distributeS S ambient (insertions h)
  have he : Is false n u := Is.sum (Is.litV (by simp))
    (Is.dist (fun i _=> is_ambient i.1) (fun i _=> is_insertions h i.2) (Finset.filter_subset ..))
  obtain hv:= all_bases u he hp
  unfold u at hv; rw [total_add,total_add,all_total_forcing,all_tree_seeds] at hv
  rw [show tower false h n u = insertions h n from (mark_unfold h n).symm] at hv
  simp only [total,Multiset.map_singleton,Multiset.sum_singleton,input,initialVertex,zero_add,
        add_zero,fee,Bool.false_eq_true,↓reduceIte,one_smul] at hv
  simp_rw [bulk_P G a _ h] at hv
  exact hv

/-- Marked recursion, height-h, with the actual bulk series in
[... 17955 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:28:49

````
command:
cd /WORK/PC-8100049/dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS
grep -rnE "(def|abbrev|structure) (veg|scaleC|PathD|sings|Host|links|touchPair|groupedTree|closeAt|regularPart|paid|blast|swamp|squad|fieldDim|wfield|gloss|pulseX|treeAt|bulk|sectorMark|allPages|allCT|ClockD|RawSlopeAgrees|MS_Data|budget|port|feeD)\b" YM $N | cut -c1-360
echo; sed -n 10,60p YM/MS/Dock/Assembly.lean | cut -c1-330
echo; f=$(grep -rlE "def veg\b" YM/MS $N | head -1); grep -n "def veg" -B2 -A6 $f | cut -c1-300
f=$(grep -rlE "def (links)\b" YM/MS $N | head -1); echo $f; grep -nE "def (links|touchPair|groupedTree|closeM)" -A7 $f | cut -c1-260
grep -rn "def regularPart" -A5 YM/MS $N | cut -c1-260; sed -n 22,40p $N/Mach/Land.lean | cut -c1-260

description:
Audit the remaining unaudited Lean definitions
````

### TOOL RESULT  2026-12-29T02:28:49

````
YM/AllOrder/Ink/Canvas.lean:42:def paid {ι:Type*} (x:ι→ℝ)(S:Slip ι):= (List.map x S).prod
YM/AllOrder/Plateau/Slim.lean:21:def paid (f:Offer G n): Offer G n:= fun x=> ∑ θ:Seat n, choir f (θ,(turnS θ).symm x)
YM/AllOrder/Floe/Posto.lean:53:abbrev budget (o:ℕ)(Λ:ℝ):ℝ:= (1+|Λ|)^o
YM/AllOrder/Carillon/Carve.lean:28:def port : Magazine H→ Config G c→ℝ:= Sum.elim (fun _=>0) (sounding T.down T.low β γ)
YM/MS/Vibe/Morse.lean:21:def gloss (t:T (Mob G)): T (Coat G):= fun n _=> t n
YM/MS/Vibe/Kind.lean:13:structure Host (X:Flats G)(h:ℕ): Prop where
YM/MS/Latch/Bin.lean:13:abbrev paid (S:Scale I) (p q:I→ℝ): Prop:= ∃ C:ℝ,0<C∧ ∃ k:ℕ,∀ i,p i≤ C*S.basic i^k*q i
YM/MS/Vista/VCore.lean:20:abbrev bulk (P:Belt I)(X:Rake.Site G I): Prop:= ∀ n,0<n→ χr P n X
YM/MS/Motif/Receipt.lean:22:abbrev pulseX (G:Gauge): T (Mob G):= linear (Mob G) (χ G)
YM/MS/Shine/Mud.lean:10:def paid (j:ℕ)(f:ℂ→Mob G): ℂ→ Mob G:= fun x=> x^j • f x
YM/MS/Arc/Terrain.lean:19:abbrev veg (z: UScale I)(f: I→ E→F) := Bound (path z) f
YM/MS/CostVertex.lean:20:@[simp] def fieldDim {P : Type} (w : Legs (Mode A P)) : ℤ := (w.map (m ∘ Prod.fst)).sum
YM/MS/LandauCost.lean:14:abbrev wfield (a:Leg A C) := (dim a.1:ℤ)
YM/MS/Rock/Pipes.lean:30:def squad (U: Rip G): Pair G where
YM/MS/Dock/Assembly.lean:15:def sings (b:Bool) (t:ℤ) (h:ℕ) (f:Coat G) (C: Prop) (J:Flats G)(X:Flats G)(p:Coat G): Prop:= ((∃ r:ℤ,Bob b h t r J X f p)) ∧ (C→ X=0)
YM/MS/Dock/Assembly.lean:16:abbrev PathD (D:Drive G)(p:ℕ→ Flats G)(a: T (Coat G))(P:T (Coat G))(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(i:ℕ) : Prop := sings b t h (a i) (K i) (D i p) (p i) (P i)
YM/MS/Dock/Hearth.lean:18:abbrev ClockD (b:Bool)(i r:ℤ)(F:Flats G): Prop:= SeedP (Cap0 (G:=G) b i r) F
YM/MS/Garment/SphereX.lean:23:def port (x:ℂ)(K:Rip G): MH (Mob G) := if h: ∃ (Ψ:MH (Mob G)),∀ F, Form0 false F→ Ψ F=ocean x K F then h.choose else 0
YM/MS/Graphical/PricePin.lean:13:def regularPart (F : Schedule G) (t : ℝ) : Mob G := fun m w=> limUnder dotty (fun z=> F t z m w)
YM/MS/Graphical/Leading.lean:10:def bulk (G : Gauge) (n : ℕ) := allPages 4 (0:ℕ→ Mob G) (ambient n) true
YM/MS/Graphical/Leading.lean:11:def sectorMark (G : Gauge) (h : ℕ) (a : ℕ → Mob G) (n : ℕ) : Flats G := allPages h a (insertions h n) false
YM/MS/Graphical/ManyRoot.lean:23:abbrev budget (n : ℕ) (s : Finset I): ℕ := (∑ i ∈ s, X.height i)+ 2*n
YM/MS/Graphical/ManyRoot.lean:24:abbrev groupedTree (bulk side : ℕ → Schedule G) (n : ℕ) := ∑ i ∈ Domain.paths n 0,
YM/MS/Graphical/ManyRoot.lean:27:def touchPair (T : Packets G I) (s t : Finset I) (n : ℕ) : Schedule G :=
YM/MS/Graphical/ManyRoot.lean:29:def links (side : ℕ→Schedule G) (T : Packets G I) (s : Finset I) (n : ℕ) :=
YM/MS/Graphical/Registered.lean:12:def closeAt (y : ℝ) (F : Schedule G) : Schedule G:= fun t z=> radialClose (halfD t) z y (F t z)
YM/MS/Graphical/Registered.lean:13:def treeAt (F H : Schedule G) : Schedule G:= fun t z=> bridging t (F t z) (H t z)
YM/MS/Graphical/Ladder.lean:22:def allPages (f : Multiset Diagram) (b : Bool) := total f (fun i => (evalD i b).pages)
YM/MS/Train/Lark.lean:19:def blast (n:ℕ)(M:MH (Coat G)): MH (Flats G):= Finsupp.lsum ℂ fun i:ℕ=> (Finsupp.lsingle (i+n):Coat G→ₗ[ℂ] Flats G).comp M
YM/MS/Train/Profile.lean:14:def swamp (U:Rip G) : MH (Coat G) := tapeL fun i=> feeD i • port i U
YM/MS/Train/MeasureD.lean:12:def feeD (z:ℂ): ℂ:= (room:ℂ)* Complex.exp (z*((Real.log π-2*Real.log (2*π):ℝ):ℂ)) / Complex.Gamma (z+1)
YangMills/WilsonProof/NativeSupport/YM/MS/Rock/Fell.lean:20:def scaleC (z:UScale I)(a:I→ℝ)(f:I→ℝ) : Prop:= ((path z).strict fun _=> (Set.univ:Set ℝ)).Le (fun i _=>f i) (fun i _=>a i) -- f costs
YangMills/WilsonProof/NativeSupport/YM/MS/Mach/Land.lean:24:structure MS_Data (G:Gauge){B:Deck G}(A: Booked B) where
YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Ladder.lean:52:def allCT (f : Multiset Diagram) (b : Bool) := total f (fun i => (evalD i b).ct)

open Signal Book Convolve Garment.Wave Garment.Wick
open scoped Topology ContDiff Interval
variable {I A:Type}{G:Gauge}{X Y F J:Flats G}{b c:Bool}{t v r:ℤ}{n m 
[... 5057 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:28:53

````
command:
cd /WORK/PC-8100049; for f in Swirl/LandLine City/Lines ScaleForest/Glue Arc/Pumps Train/MeasureD Rock/Stone Arts/Tall Dock/Earn Dock/Recipes Dock/Assembly Pearl/Ivy Pearl/Flats Hem/Choose Hem/Goal Hem/Glory Hem/Foundation Alps/Easy Shine/Purity Shine/Heart Shine/Perch Rock/StarRy Rock/Fell Graphical/Lines Graphical/ManyRoot Graphical/Panels Graphical/Leading Graphical/IntegratePins Graphical/DeepClusters Motif/Receipt Garment/Wick Mach/Land; do for d in dl/L/YM/MS dl/L/YangMills/WilsonProof/NativeSupport/YM/MS; do [ -f $d/$f.lean ] && echo "$d/$f.lean $(wc -l < $d/$f.lean)"; done; done | sed 's#dl/L/##; s#YangMills/WilsonProof/NativeSupport#NS#'
grep -rnE "\b(quill|blazeV)\b" dl/L/YM/MS/Motif dl/L/YangMills/WilsonProof/NativeSupport/YM/MS/Motif | grep -E "def|abbrev" | cut -c1-220
sed -n 1785,1800p /PAPERS/1806.01086.txt | cut -c1-400; sed -n 2510,2535p /PAPERS/1806.01086.txt | cut -c1-400
grep -n "yang-mills-group\|review" scratch/*.py | head -3; tail -30 notes.md | cut -c1-200

description:
List exact file locations and check the convergence theorem source
````

### TOOL RESULT  2026-12-29T02:28:53

````
YM/MS/Swirl/LandLine.lean 61
YM/MS/City/Lines.lean 18
NS/YM/MS/City/Lines.lean 65
YM/MS/ScaleForest/Glue.lean 202
YM/MS/Arc/Pumps.lean 14
NS/YM/MS/Arc/Pumps.lean 32
YM/MS/Train/MeasureD.lean 14
NS/YM/MS/Train/MeasureD.lean 31
YM/MS/Rock/Stone.lean 17
NS/YM/MS/Rock/Stone.lean 58
YM/MS/Arts/Tall.lean 15
NS/YM/MS/Arts/Tall.lean 56
YM/MS/Dock/Earn.lean 54
YM/MS/Dock/Recipes.lean 8
NS/YM/MS/Dock/Recipes.lean 44
YM/MS/Dock/Assembly.lean 39
YM/MS/Pearl/Ivy.lean 47
YM/MS/Pearl/Flats.lean 16
NS/YM/MS/Pearl/Flats.lean 41
YM/MS/Hem/Choose.lean 6
NS/YM/MS/Hem/Choose.lean 51
YM/MS/Hem/Goal.lean 36
YM/MS/Hem/Glory.lean 11
NS/YM/MS/Hem/Glory.lean 43
YM/MS/Hem/Foundation.lean 50
YM/MS/Alps/Easy.lean 15
NS/YM/MS/Alps/Easy.lean 32
YM/MS/Shine/Purity.lean 11
NS/YM/MS/Shine/Purity.lean 51
YM/MS/Shine/Heart.lean 20
NS/YM/MS/Shine/Heart.lean 50
YM/MS/Shine/Perch.lean 9
NS/YM/MS/Shine/Perch.lean 54
YM/MS/Rock/StarRy.lean 58
YM/MS/Rock/Fell.lean 14
NS/YM/MS/Rock/Fell.lean 39
YM/MS/Graphical/Lines.lean 46
NS/YM/MS/Graphical/Lines.lean 224
YM/MS/Graphical/ManyRoot.lean 39
NS/YM/MS/Graphical/ManyRoot.lean 172
YM/MS/Graphical/Panels.lean 31
NS/YM/MS/Graphical/Panels.lean 111
YM/MS/Graphical/Leading.lean 15
NS/YM/MS/Graphical/Leading.lean 154
YM/MS/Graphical/IntegratePins.lean 15
NS/YM/MS/Graphical/IntegratePins.lean 126
YM/MS/Graphical/DeepClusters.lean 14
NS/YM/MS/Graphical/DeepClusters.lean 101
YM/MS/Motif/Receipt.lean 23
NS/YM/MS/Motif/Receipt.lean 29
YM/MS/Garment/Wick.lean 52
YM/MS/Mach/Land.lean 15
NS/YM/MS/Mach/Land.lean 51
dl/L/YM/MS/Motif/Receipt.lean:13:def quill (i j:Arts.L n): Mield G n:= jaw G n (A n G i) ( A n G j )
dl/L/YM/MS/Motif/Receipt.lean:14:def top3 (G:Gauge)(n:ℕ): Rack G n:= (-(1/4):ℂ) • ∑ i:Arts.L n,∑ j:Arts.L n,(sume (G:=G) (F₀ i j) ( quill i j )+sume ( quill i j ) ( F₀ i j ))
dl/L/YM/MS/Motif/Receipt.lean:15:def top4 (G:Gauge)(n:ℕ): Rack G n:= (-(1/4):ℂ) • ∑ i:Arts.L n,∑ j:Arts.L n, sume ( G:=G) (quill i j) ( quill i j )
dl/L/YM/MS/Motif/Receipt.lean:16:def blazeV (G:Gauge)(n:ℕ): Chan G n→ Rack G n
dl/L/YM/MS/Motif/Receipt.lean:19:def B₁ (G:Gauge) :Mob G:= fun n=> top3 G n+ cape ( blazeV G n )
The (formal) euclidean Feynman amplitude $I_{G}(\lambda,p,m)$ is given by

$I_{G}(\lambda,D,q,m):=\int_{H_{1}(G,\mathbb{R}^{D})}\prod_{e\in E_{G}}(P_{e}(k+B(q)))^{-\lambda_{e}}\mathrm{d}\mu,$

where $\mathrm{d}\mu=\frac{\mathrm{d}^{Dl}k}{\pi^{Dl/2}}$ is a convenient multiple of the Lebesgue measure.

###### Remark 4.2 .

In general quantum field theories, (e.g. gauge theories) the Feynman rules also give polynomials
of invariant scalar products in the numerator. But it is well known that these “tensor”
integrals can be expressed as a linear combination of scalar Feynman integrals with shifted values
of the dimension and propagator decorations, see e.g. [ 37 ] . Since this is naturally
part of our approach anyway, we do not lose any generality if this reduction is understood.

### Parametric representation.

$\displaystyle\langle\lambda,e^{\gamma}\rangle-\frac{D}{2}h^{1}(\gamma)-\omega_{G}$
$\displaystyle>0,\quad\gamma\in\mathcal{S}_{G}.$

Since $\omega_{G}=\omega_{\gamma}+\omega_{G/\gamma}$ for every subgraph $\gamma$, this is
equivalent to

$\displaystyle\omega_{\gamma}$
$\displaystyle>0,\quad\gamma\in\mathcal{H}_{G}$

$\displaystyle-\omega_{G/\gamma}$
$\displaystyle>0,\quad\gamma\in\mathcal{S}_{G}.$

This domain is nonempty if and only if $P_{G}$ has dimension $|E_{G}|-1$, which is equivalent to
s-irreducibility by Proposition 4.17 .
∎

###### Remark 4.30 .

That $\Gamma_{G}$ is nonempty for $G$ 1VI was originally proven by Speer [ 36 ] . The
extension to s-irreducible graphs seems to be well-known. Another proof can found in
[ 34 ] .

The proposition shows that singularities corresponding to mass-momentum spanning subgraphs are more
closely associated to the quotient graphs. It will then be convenient to set

$\displaystyle\tilde{\omega}_{\gamma}=\begin{cases}-\omega_{G/\gamma},\quad&\text{ if }\gamma\text{ is mass-momentum spanning}\\

[... 4332 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:29:41

````
command:
cd /WORK/PC-8100049; cat > scratch/dom.py <<'E'
import random, itertools
from fractions import Fraction as Fr
def domain_lemma(n=120,seed=11):
    # explicit exponents nu = al*mean(1_{E\T}) + be*mean(1_{E\F}) of Lemma 4a, all subsets c, exact
    R=random.Random(seed)
    def comp(V,ed):
        p=list(range(V))
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        for a,b in ed: p[f(a)]=f(b)
        return [f(x) for x in range(V)]
    res={}
    for case in 'MP':
        good=bad=vg=sb=0
        while good+bad<n:
            k=R.choice([2,2,3]); V=k+R.randint(0,2); E=R.randint(max(1,V-1),V+2)
            ed=[(R.randrange(V),R.randrange(V)) for _ in range(E)]
            if len(set(comp(V,ed)))!=1: continue
            Vs=V if case=='M' else V-k+1
            es=ed if case=='M' else [(max(a-k+1,0),max(b-k+1,0)) for a,b in ed]
            rk=lambda c: Vs-len(set(comp(Vs,[es[i] for i in c])))
            conn=lambda c,V=V: (lambda q: len(set(q[:k]))==1 if case=='M' else len(set(q[:k]))<k)(comp(V,[ed[i] for i in c]))
            L=lambda c: len(c)-rk(c)
            A=range(E); LL=L(A)
            Ts=[T for T in itertools.combinations(A,Vs-1) if rk(T)==Vs-1]
            if case=='M':   # 2-forests with external vertices in both parts
                Fs=[F for F in (itertools.combinations(A,V-2) if V>=2 else []) if rk(F)==V-2 and len(set(comp(V,[ed[i] for i in F])[:k]))==2]
            else:           # k-1 components, exactly two points together
                Fs=[F for F in itertools.combinations(A,V-k+1) if (lambda q: len(set(q))==k-1 and len(set(q[:k]))==k-1)(comp(V,[ed[i] for i in F]))]
            al,be=Fr(R.randint(1,5)),Fr(R.randint(1,5)); h=al+be
            nu=[al*Fr(sum(e not in T for T in Ts),len(Ts))+be*Fr(sum(e not in F for F in Fs),len(Fs)) for e in A]
            ok= sum(nu)-h*LL==(be if case=='M' else -be)
            for r in range(1,E):
                for c in itertools.combinations(A,r):
                    s=sum(nu[e] for e in c)-h*L(c); rest=sum(nu)-h*LL-s
                    if (rest>=0 if conn(c) else s<=0): ok=False
            if case=='M' and not conn(A): ok=False
            # independent criterion: every line lies on a simple path between two external vertices
            used=set()
            def walk(v,seen,path,s0):
                if v<k and v!=s0: used.update(path); return
                for i,(a,b) in enumerate(ed):
                    for x,y in ((a,b),(b,a)):
                        if x==v and y not in seen: walk(y,seen|{y},path+[i],s0)
            for s0 in range(k): walk(s0,{s0},[],s0)
            if len(used)==E: good+=1; vg+= not ok
            else: bad+=1; sb+= not ok
        res[case]=(good,vg,bad,sb)
    return res
if __name__=='__main__': print(domain_lemma())
E
time timeout 100 python3 -I scratch/dom.py
cd dl/L; N=YangMills/WilsonProof/NativeSupport/YM/MS
grep -rnE "(def|abbrev|structure) (Bound|path|radialClose|bridging|joinAt|halfD|speed|Domain.paths|paths|altitude|mer|Pact|Spotty|Blue|Schedule|Packets)\b" YM/MS $N | cut -c1-300
sed -n 20,28p YM/MS/Graphical/ManyRoot.lean; sed -n 1800,1812p ..//PAPERS/1806.01086.txt >/dev/null 2>&1; sed -n 2470,2512p /PAPERS/1806.01086.txt | cut -c1-260

description:
Test the explicit convergence domain exactly and read remaining definitions
````

### TOOL RESULT  2026-12-29T02:29:41

````
{'M': (31, 0, 89, 89), 'P': (22, 0, 98, 98)}

real	0m0.106s
user	0m0.098s
sys	0m0.008s
YM/MS/Symbol.lean:66:abbrev Bound (f : Kern ι E F) (g : ι → ℝ) := Costs S.full S f (fun i _ => g i)
YM/MS/Wind/Path.lean:19:def path (c:ℝ)(n k:ℕ)(F H:Dec G): Pack G:= c • ∑ i∈Domain.paths n k, (fun x:ℝ=> treeP G (F (n-i) x) (H i x))
YM/MS/Bare/Divergence.lean:21:def path (x:C G)(t:ℝ)(v:C G) := move G (G.lieExp (-(t • x))) v
YM/MS/Shine/Mud.lean:11:def altitude (n:ℕ)(f:ℂ→Mob G): Prop:= Live (paid n f)
YM/MS/Arc/Terrain.lean:17:def path (z: UScale I) : Scale I:= ⟨fun _=>1,fun _=>zero_lt_one,fun i=>1+|z i|,fun _=> le_add_of_nonneg_right (abs_nonneg _)⟩
YM/MS/CoverFlow.lean:26:def paths (n d : ℕ) : Finset ℕ := Finset.Ico d n -- k from d..n-1. use as anchor order
YM/MS/Alps/Mattel.lean:26:abbrev speed (u:ℝ→ Mob G)(H:Mob G)(t:ℝ): Prop:=∀ m l, HasDerivAt (fun i:ℝ=> u i m l) (H m l) t
YM/MS/Graphical/PinScale.lean:11:abbrev Schedule (G : Gauge) := ℝ → Coat G
YM/MS/Graphical/ManyRoot.lean:26:abbrev Packets (G : Gauge) (I : Type):= Finset I → ℕ→ Schedule G
YM/MS/Graphical/Registered.lean:14:def joinAt (x : Tone.QP) (y : ℝ) (F H : Schedule G) : Schedule G:= fun t z=> wickJoin x (halfD t) z y (F t z) (H t z)
YM/MS/Graphical/Lines.lean:18:def halfD (s : ℝ) : Rip G := fun _ i j p =>
YM/MS/Graphical/Lines.lean:29:def bridging (s : ℝ) (F H : Mob G) : Mob G := fun _ w =>
YM/MS/Graphical/Lines.lean:37:def radialClose (U : Rip G) (z : ℂ) (y : ℝ) (F : Mob G) : Mob G :=
YM/MS/Train/Hosts.lean:13:abbrev Spotty (f g:Coat G): Prop:= f=ᶠ[dotty] g
YM/MS/Train/Hosts.lean:22:abbrev Pact (F X:Flats G): Prop:=∀ i, Spotty (F i) (X i)
YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Mud.lean:25:def mer (f:ℂ→Mob G): Prop:= ∃ n:ℕ, altitude n f
YangMills/WilsonProof/NativeSupport/YM/MS/Mach/Land.lean:21:abbrev Blue (G:Gauge):= T ( Flats G )
variable (X)
abbrev points : Position I Unit := fun i _=> X.x i
abbrev sepCost (s t : Finset I) := rootX X.points t () - rootX X.points s ()
abbrev budget (n : ℕ) (s : Finset I): ℕ := (∑ i ∈ s, X.height i)+ 2*n
abbrev groupedTree (bulk side : ℕ → Schedule G) (n : ℕ) := ∑ i ∈ Domain.paths n 0,
   treeAt (bulk (n-i)) (side i)
abbrev Packets (G : Gauge) (I : Type):= Finset I → ℕ→ Schedule G
def touchPair (T : Packets G I) (s t : Finset I) (n : ℕ) : Schedule G :=
  ∑ i ∈ antidiagonal n, joinAt (X.sepCost s t) X.y (T t i.1) (T (s \ t) i.2)
In the language of [ 2 ] , we ask for a (necessarily idempotent) morphism of Hopf
monoids $\overline{GP}_{E}\rightarrow\overline{SGP}_{E}$. If we drop the condition that
$\Sigma_{P}(1)=\Sigma_{P^{s}}(1)$, then mapping $P=P(z)$ to the polytope of its building set of
irreducibility components $\mathcal{G}_{z}$ provides an example of such a morphism.

### Dimensional regularization.

We can now use the results of section 3 to define the dimensional
regularization of a Feynman integral

$I_{G}(\lambda,D,q,m)=\Gamma(\omega_{G})\int_{P^{E_{G}}(\mathbb{R}^{+})}\prod_{e\in E_{G}}\frac{\alpha^{\lambda_{e}-1}}{\Gamma(\lambda_{e})}\left(\frac{\psi_{G}}{\Phi_{G}}\right)^{\omega_{G}}\frac{\Omega_{P^{E_{G}}}}{\psi_{G}^{D/2}}.$

Recall that

$\omega_{G}=\sum_{i\in E_{G}}\lambda_{i}-\frac{D}{2}h^{1}(\gamma).$

For $\gamma$ a sub- or quotient graph of $G$, we define similarly

$\omega_{\gamma}=\sum_{i\in E_{\gamma}}\lambda_{i}-\frac{D}{2}h^{1}(\gamma).$

The convergence domain of $I_{G}$ for a graph with generic euclidean kinematics can then be
calculated as follows:

###### Proposition 4.29 .

Suppose the graph $G$ has generic euclidean kinematics. Then the Feynman Integral
$I_{G}(\lambda,D,q,m)$ has convergence domain

$\Lambda_{G}=\{(\lambda,D)\in\mathbb{C}_{E_{G}}\times\mathbb{C}\ \rvert\ \omega_{\gamma}>0,\gamma\in\mathcal{H}_{G},\omega_{G/\gamma}<0,\gamma\in\mathcal{S}_{G}\}$

This domain is nonempty if and only if $G$ is s-irreducible.

###### Proof.

Combining Theorem 3.1 with Proposition 4.17
shows that $(\lambda,D)\in\Lambda_{G}$ if and only if

$\displaystyle\langle\lambda,e^{\gamma}\rangle-\frac{D}{2}h^{1}(\gamma)$
[... 182 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:30:41

````
command:
cd /WORK/PC-8100049; cat > scratch/rev.py <<'E'
import re,json
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,a[:70],s.count(a)); s=s.replace(a,b)
    open(p,'w').write(s)
P='out/proof.md'
sub(P,[
# 1
("converges for rho to infinity to the conventional renormalized massless amputated connected kernel. For every eta > 0 the error is O(rho^(-2+eta)).",
 "converges for rho to infinity to the conventional renormalized massless amputated connected kernel. For every eta > 0 the error is O(rho^(-2+eta)) for the bulk kernels (no operator inserted) and O(rho^(-1+eta)) for the kernels with one inserted operator of dimension h >= 1. In the second case no nonempty partial sum of the momenta may vanish."),
# 4
("All file names below refer to the pinned Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`.",
 "All file names below refer to the pinned Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`. Several file names occur twice there. A path without a prefix is relative to `lean/YM/MS/`. The prefix `NS/` stands for `lean/YangMills/WilsonProof/NativeSupport/YM/MS/`. The prefix `PM/` stands for `lean/YangMills/PerturbativeMatching/`. Appendix A quotes the Lean statements on which (S4) to (S6) rest, with line numbers."),
("`preparation` and `contracted` in `Graphical/Leading.lean`","`preparation` and `contracted` in `NS/Graphical/Leading.lean`"),
("`joined` in `Graphical/ManyRoot.lean`:","`joined` in `NS/Graphical/ManyRoot.lean`:"),
("`screened` and `full_regulation` in `Graphical/Panels.lean`","`irRemoved` is defined in `Graphical/Panels.lean`. `screened` and `full_regulation` in `NS/Graphical/Panels.lean`"),
("`graphCorrelation` in `YangMills/PerturbativeMatching/GraphCoefficients.lean`","`graphCorrelation` in `PM/GraphCoefficients.lean`"),
("(`msbarCoefficients` and `valid_iff_eq_reference` in `Reference.lean`)","(`msbarCoefficients` and `valid_iff_eq_reference` in `PM/Reference.lean`)"),
("(`ConversionValid` and `conversionValid_unique` in `MSConversion.lean`)","(`ConversionValid` and `conversionValid_unique` in `lean/MSConversion.lean`)"),
# 5
("Multiplicative renormalization gives such vertices. If every renormalization constant is 1 plus polynomials in 1/z without constant term, then so is every product, and the coefficients of the renormalized action minus those of the bare action have property (i). Locality and homogeneity are clear, and (iii) is what the constants are chosen for. Section 7 shows that (i)-(iii) have exactly one solution, so no choice is left.",
 "In this text (i)-(iii) is the definition of minimal subtraction. Both existence and uniqueness of a solution are proved here and no outside renormalization theorem is used: Steps 1 to 3 of Section 7 show that the source counterterms are a solution, and Step 4 shows that there is no other. Relation to renormalization constants: suppose that a multiplicative scheme with constants of the form 1 plus polynomials in 1/z without constant term makes all massless graphs finite at these momenta. Products of such constants have the same form, so the renormalized action minus the bare action has properties (i) and (ii), and it has (iii) by assumption. By uniqueness it is then the solution found here. The usual formulation of MS-bar therefore gives the same counterterms whenever it exists."),
# 6
("If the lines get auxiliary exponents l_e, then s_j is replaced by s_j + sum of l_e over c_j. The result is meromorphic in (l, z) and regular at l = 0, because none of the factors s_j + k (j < j*) and s_j - s_E + k (j* <= j < E) vanishes at l = 0. In a domain of absolute convergence it is the integral over all a_e in [0,infinity). So (4.4) is the analytic continuation of (C2).",
 "If the lines get auxiliary exponents l_e (the factor a_e becomes a_e^(1+l_e)), then s_j is replaced by s_j + sum of l_e over c_j. The result is meromorphic in (l, z) jointly, with poles only on the hyperplanes s_j + k = 0 (j < j*), s_j - s_E + k = 0 (j* <= j < E) and s_E + k = 0, k >= 0. None of them contains the point (0, z), as shown above. By Lemma 4a below there is a nonempty open set of (l, z), common to all sectors and all terms of the numerator, where the integral over all a_e in [0,infinity) converges absolutely, and there it equals (4.4). The complement of the hyperplanes is connected. So (4.4) at l = 0 is the analytic continuation of (C2)."),
("which is the massless value as before. The other poles","which is the massless value as before. The hyperplanes are now s_j + k = 0 (j < j*), s_j - s_E + k = 0 (j* <= j < E) and -s_E + k = 0, and Lemma 4a gives the common domain. The other poles"),
("Remark. If a graph contains a part without external data","""**Lemma 4a (a common domain of convergence).** Call a line scaleless if it lies on no simple path of Gamma between two different external vertices. Suppose that Gamma has no scaleless line. For real alpha, beta > 0 let nu be the vector over the lines

    nu = alpha * mean over T of 1_(E minus T)  +  beta * mean over F of 1_(E minus F).      (4.7)

Here T runs over the spanning trees of Gamma*. In case M, F runs over the spanning forests with two components such that the external momentum flowing between them is not zero. In case P, F runs over the spanning forests of Gamma with k-1 components in which exactly two of the points share a component. Then for all sufficiently large K the integral over all a_e in [0,infinity), with a_e replaced by a_e^(1+l_e), converges absolutely in every sector and for every term of the numerator at (l, z) = K (nu, alpha+beta) and in a neighbourhood of this point.

*Proof.* Write h = alpha + beta, and let r(c) be the rank of a set c of lines in Gamma*, so L(c) = |c| - r(c). At (l, z) = K (nu, h) we have s_j = K (nu(c_j) - h L(c_j)) + O(1), where the O(1) covers the finitely many integers n_j of the terms of the numerator. By (4.4) and (4.6) absolute convergence needs the following. For nonempty c = c_j with j < j*: Re s_j > 0. For j* <= j < E: Re(s_j - s_E) > 0. For the last variable: Re s_E > 0 in case M and Re s_E < 0 in case P. So it suffices to show, for nonempty c,

    (1) nu(c) - h L(c) > 0 if c carries no flow (case M) or connects no two points (case P),
    (2) nu(E minus c) - h (L - L(c)) < 0 for all other c different from E,
    (3) nu(E) - h L = beta in case M and = -beta in case P.

A spanning tree T has |c minus T| >= L(c), because c and T meet in a forest. Equality for every T means that c is a union of blocks of Gamma* (a separator of its cycle matroid).

Case M. |E minus F| = L + 1 gives (3). As c and F meet in a forest, |c minus F| >= L(c). Suppose that c carries a flow with the external momenta and that |c minus F| = L(c). Then F contains a spanning forest of c, so F also carries such a flow, which contradicts the choice of F. So |c minus F| >= L(c) + 1 for these c. This gives (1) and (2) with >= and <=. Equality in (1) means that c is a union of blocks and that no F is obtained from a tree T by removing a line of c. So in every tree the lines of c carry momentum zero. Equality in (2) means the same for E minus c. A block whose lines carry momentum zero in every tree has all external vertices attached through one of its vertices, since no proper partial sum vanishes. So its lines are scaleless, which was excluded.

Case P. A forest F has one line more than a spanning tree of Gamma*, and its only cycle in Gamma* is the path in F between the two points that share a component. |E minus F| = L - 1 gives (3). If c connects no two points, then c and F meet in a forest of Gamma*, and |c minus F| >= L(c). Otherwise |c minus F| >= L(c) - 1. This gives (1) and (2) with >= and <=, since nu(E minus c) - h(L - L(c)) = -beta - (nu(c) - h L(c)). Equality in (1) means that c is a union of blocks of Gamma* that connects no two points. Equality in (2) means that c is a union of blocks and that the cycle of every F lies in c. Then E minus c connects no two points: otherwise take a path in it between two points that meets no third point, and extend it, without one of its lines, to a spanning tree. The tree with this line is an F with its cycle outside c. A union of blocks of Gamma* that connects no two points has only scaleless lines, which was excluded. All inequalities are open conditions, so they hold in a neighbourhood. QED

For scalar graphs with generic Euclidean momenta the convergence domain in (l, D) and its nonemptiness are known: Schultka, arXiv:1806.01086, Proposition 4.29 and Remark 4.30, who attributes the original result to Speer. Lemma 4a adds the numerators and case P. `verify.py` checks (1) to (3) exactly for all subsets of lines on random graphs. The strict inequalities hold for each graph without a scaleless line and fail for each graph with one. Graphs with scaleless lines are treated in the next remark.

Remark. If a graph contains a part without external data"""),
# 2
("""Section 85.2 argues, with holomorphic bounds on a small disc, that specialization to D = 4 and the infrared limit commute for its own target, which is defined with an infrared cut-off. It adds: "We don't claim results for arbitrary other prescriptions resolving that ambiguity". The outline of Sections 6 and 8 here (bounds at fixed nonzero z, then the maximum principle) is similar. New here are""",
"""Section 85.2 already states the equality of the two orders of limits for separated correlations: "For the separated physical correlations considered here, the two orders of limits agree." It also says that "our results use exactly full-space DR integrations in the stated massless, separated convention" and that "specializing and taking the ordinary IR limit commute for these pinned products". Its argument uses power bounds in the infrared length on a small disc in e and Cauchy's integral. Propositions 7 and 8 and Steps 1 and 3 of Section 7 re-derive this outline for the flow of the Lean source, and the idea is not claimed as new. The massless integral of the manuscript is the limit of integrals with a temporary end of the Schwinger scales, with the short scales continued first. It adds: "We don't claim results for arbitrary other prescriptions resolving that ambiguity". New here are"""),
("the target defined independently by Speer's continuation together with Lemma 4,","the proof that the infrared limit is Speer's analytic continuation (Lemmas 4, 4a and 5),"),
# 3
("They were read, not recompiled. *" if False else "* The proof uses the source theorems listed in (S1)-(S7) as they stand in the pinned repository. They were read, not recompiled.",
 "* The proof uses the source theorems listed in (S1)-(S7) as they stand in the pinned repository. They were read by hand, not recompiled, and the translation into (1.1)-(1.5) is not machine checked. The whole result rests on this reading. Appendix A quotes the statements so that it can be checked."),
])
# Appendix A, verbatim extraction
R='dl/L/'; Y='YM/MS/'; N='YangMills/WilsonProof/NativeSupport/YM/MS/'
lab=lambda f:'lean/'+f
def q(f,pats):
    L=open(R+f).read().split('\n'); out=[]
    for pat,n in pats:
        i=[k for k,l in enumerate(L) if pat in l]; assert len(i)>=1,(f,pat); i=i[0]
        out+=[(k+1,L[k]) for k in range(i,i+n)]
    return '`'+lab(f)+'`\n\n'+'\n'.join('    %4d  %s'%x for x in out)+'\n'
A=["""
## Appendix A. Lean statements behind (S4) to (S6)

The lines are copied from the pinned commit with their line numbers. Comments in the code are those of the source. `Mob G` is a family of kernels, one for each test sector m, on lists of legs. `dotty` is the punctured neighbourhood filter of 0, and its variable is z.

**A.1 Scaling of the pages.** With s = log rho, `plow a s F` is rho^(a + mass) F(rho k). `vamp z h l` is -h - 2zl. So page l at scale s is rho^(mass - h - 2zl) F_l(rho k), as in (S4), and `hikeP` adds the factor exp(-2zly). `Trail F J a` says that the s-derivative of `plow a s F` is `plow a s J`.
""",
q(Y+'Alps/Easy.lean',[('def amount',4)]),q(Y+'Hem/Choose.lean',[('def toll',2)]),q(Y+'Hem/Goal.lean',[('structure Trail',2)]),
q(Y+'Pearl/Broach.lean',[('def weight',2)]),q(Y+'Pearl/Flats.lean',[('abbrev Coat',3)]),
"""
**A.2 The four properties of a solution.** `Joint` collects them. `advance` is the flow equation for each page. `toll` is the finite limit of the sum of the pages for z to 0, for every y and s, on one disc for all sectors. `ice` says that the counterterm is a combination of z^(-m) with m > 0. `back` says that it is invariant under `plow (-h)`, so it is homogeneous of degree h - mass. A smooth homogeneous function of this kind is a polynomial, by the Taylor argument in the proof of Proposition 6. `sip` is the limit of page 0 for rho to 0.
""",
q(Y+'Dock/Earn.lean',[('abbrev Return',10)]),q(Y+'Pearl/Ivy.lean',[('abbrev Vibe',2)]),q(Y+'Shine/Heart.lean',[('abbrev Lift',2)]),
q(Y+'Shine/Purity.lean',[('def Ice',1)]),q(N+'Shine/Purity.lean',[('def cone',2)]),q(Y+'Hem/Foundation.lean',[('def Home',1)]),
q(N+'Shine/Perch.lean',[('def Wind',1)]),
"""
**A.3 The recursion.** `program` is half the sum over ordered pairs of bridges and `platform` is the sum of bridges with a bulk factor. `Bob` puts `J + step0 G X` in the first place of `Joint`, where `step0` is the closure with the shell at rho = 1, which raises the page by one. The pin `i=0` in `leader` says X_0 = 0. This is (1.3) and (1.4).
""",
q(Y+'Dock/Recipes.lean',[('def shortB',2)]),q(N+'Dock/Recipes.lean',[('def program',2),('abbrev leader',2)]),
q(Y+'Dock/Make.lean',[('abbrev step0',1),('abbrev Bob',1)]),q(Y+'Dock/Dance.lean',[('abbrev drive0',1)]),q(Y+'Train/Profile.lean',[('def swamp',3)]),
q(Y+'Dock/Assembly.lean',[('def sings',2),('abbrev LPT',1)]),
q(N+'Graphical/Leading.lean',[('theorem preparation',1),('theorem contracted',2)]),
"""
**A.4 Several marks.** `mend` is the integral over scales from minus infinity to x, and nothing is subtracted. `pinTower` sums the iterated closures, so `joined` is the integrated form of (1.5).
""",
q(Y+'Hem/Glory.lean',[('def mend',1)]),q(Y+'Graphical/IntegratePins.lean',[('def integratePins',1)]),q(Y+'Graphical/DeepClusters.lean',[('def runCloses',2)]),
q(Y+'Graphical/ManyRoot.lean',[('abbrev groupedTree',7)]),q(N+'Graphical/ManyRoot.lean',[('lemma joined',2)]),
"""
**A.5 The submitted number.** `regularPart` is the limit for z to 0 at fixed scale. `irRemoved` then lets the scale t = log rho go to infinity, without legs. This is the order of limits in Theorem B.
""",
q(Y+'Graphical/PricePin.lean',[('def regularPart',1)]),q(Y+'Graphical/Panels.lean',[('def irRemoved',3)]),
"""
**A.6 Smoothness and growth.** `kPrice` is the bound `fell` with constant scale and constant cost 1. `Bound` controls every derivative by a power of the weight 1 + |p|.
""",
q(Y+'Rock/StarRy.lean',[('abbrev kPrice',1)]),q(Y+'Rock/Fell.lean',[('def fell',1)]),q(Y+'Arc/Terrain.lean',[('abbrev veg',1)]),q(Y+'Symbol.lean',[('abbrev Bound',1)]),
]
s=open(P).read().rstrip('\n')+'\n'+'\n'.join(A); open(P,'w').write(s)
# verify
d=open('scratch/dom.py').read(); d=d[d.index('def domain_lemma'):d.index("if __name__")].replace('n=120','n=600')
sub('out/verify.py',[("def claim4():\n",d+"def claim4():\n    dl=domain_lemma()\n    info('explicit convergence domain (Lemma 4a), exact, all subsets of lines: '+', '.join(f'case {c}: {v[0]} graphs without scaleless lines, {v[1]} violations' for c,v in dl.items()))\n    info('negative control, graphs with a scaleless line: '+', '.join(f'case {c}: {v[3]} of {v[2]} violate the strict inequalities' for c,v in dl.items()))\n    okd=all(v[0]>50 and v[1]==0 and v[2]>50 and v[3]==v[2] for v in dl.values())\n"),
("ok=okg and okx","ok=okd and okg and okx"),("tests of Lemmas 3 and 4 and Theorem B: sector","tests of Lemmas 3, 4 and 4a and Theorem B: convergence domain and sector")])
E
python3 -I scratch/rev.py && tail -150 out/proof.md | cut -c1-200 | head -150; sed -n 60,70p dl/L/YM/MS/Symbol.lean; grep -rn "Costs\b" dl/L/YM/MS/Symbol.lean | head -4; (cd out; time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; grep -n "4a\|scaleless\|ALL" check_output.txt | cut -c1-250)

description:
Apply proof fixes, add the Lean appendix and the new lemma test, rerun checker
````

### TOOL RESULT  2026-12-29T02:31:30

````
12  abbrev Flats (G:Gauge):= ℕ →₀ Coat G
      13  def Parade (F:Flats G)(h:ℕ)(y s:ℝ): Coat G:= fun i=> F.sum (fun ℓ F=> hikeP i h ℓ y s (F i))


**A.2 The four properties of a solution.** `Joint` collects them. `advance` is the flow equation for each page. `toll` is the finite limit of the sum of the pages for z to 0, for every y and s, on one

`lean/YM/MS/Dock/Earn.lean`

      15  abbrev Return (F:Flats G)(f:Coat G)(h:ℕ): Prop:= ∀ᶠ i in dotty, Wind (fun t=>plow (-(h:ℂ)) t (F 0 i)) atBot (f i)
      16  abbrev Count (p:Coat G)(h:ℕ): Prop:= ∀ i, Home (p i) h
      17  structure Joint (h:ℕ)(J X: Flats G)(B P:Coat G): Prop where
      18      advance: Vibe h X J -- yes order
      19      toll: Stay h X
      20      wet: Merg X
      21      ice: Cool P
      22      worth: mer P
      23      back: Count P h
      24      sip: Return X (B+P) h

`lean/YM/MS/Pearl/Ivy.lean`

      12  abbrev Vibe (h:ℕ)(F H: Flats G): Prop:=∀ᶠ i in dotty, ∀ ℓ,Mell.Trail (F ℓ i) (H ℓ i) (vamp i h ℓ)
      13  abbrev Stay (h:ℕ)(F: Flats G): Prop:= ∀ y t,Live (Parade F h y t)

`lean/YM/MS/Shine/Heart.lean`

      11  abbrev Lift (f:ℂ→Mob G)(H:Mob G): Prop:=∃ g:ℂ→Mob G,∃ R:ℝ,0<R ∧ Hol (disc R) g ∧ g=ᶠ[dotty] f ∧ g 0=H
      12  abbrev Live (f:ℂ→Mob G): Prop:=∃ H:Mob G, Lift f H

`lean/YM/MS/Shine/Purity.lean`

      10  def Ice (m:ℕ)(F:Mob G)(i:ℂ): Mob G:= i⁻¹^m • F

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Purity.lean`

      15  def cone (G:Gauge): Submodule ℂ (ℂ→Mob G):= Submodule.span ℂ { f| ∃ m:ℕ,0<m ∧∃ F:Mob G,f=Ice m F}
      16  abbrev Cool (f:ℂ→ Mob G): Prop:= f∈cone G

`lean/YM/MS/Hem/Foundation.lean`

      38  def Home (F:Mob G)(h:ℕ): Prop:= ∀ t:ℝ, plow (-(h:ℂ)) t F=F

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Perch.lean`

      23  def Wind (a:I→Mob G)(f:Filter I)(F:Mob G): Prop:=∀ m w, Tendsto (fun i=> a i m w) f (𝓝 (F m w))


**A.3 The recursion.** `program` is half the sum over ordered pairs of bridges and `platform` is the sum of bridges with a bulk factor. `Bob` puts `J + step0 G X` in the first place of `Joint`, where 

`lean/YM/MS/Dock/Recipes.lean`

       6  def shortB (n:ℕ) := (antidiagonal n).filter fun p=> p.1<n ∧ p.2<n
       7  def shortM (n:ℕ) := (antidiagonal n).filter fun p=> p.2<n

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean`

      17  def program (G:Gauge) : Drive G:= fun k X=> (2:ℂ)⁻¹ • ∑ i∈ shortB k, drive0 G ( X i.1) ( X i.2)
      18  def platform (F:T (Flats G)): Drive G:= fun k X=> ∑ i∈ shortM k,drive0 G ( F i.1) (X i.2)
      29  abbrev leader (G:Gauge)(X:T (Flats G))(B q:T (Coat G)):= LPT (program G) (fun i=>i=0) true 0 4 B X q
      30  abbrev comet (h:ℕ)(g:ℤ)(B:T (Flats G))(a:T (Coat G))(X:T (Flats G))(q:T (Coat G)):= LPT (platform B) (fun _=>False) false g h a X q

`lean/YM/MS/Dock/Make.lean`

      26  abbrev step0 (G:Gauge):= CycleN (A0 G 0)
      32  abbrev Bob (b:Bool)(n:ℕ)(i:ℤ)(r:ℤ)(J X:Flats G)(f p:Coat G): Prop:= Joint n (J+step0 G X) X f p∧ ClockD b i r X∧ Cap0 b i r p

`lean/YM/MS/Dock/Dance.lean`

      23  abbrev drive0 (G:Gauge):= TreeN (A0 G 0)

`lean/YM/MS/Train/Profile.lean`

      14  def swamp (U:Rip G) : MH (Coat G) := tapeL fun i=> feeD i • port i U
      15  def CycleN (U:Rip G) : MH (Flats G):= blast 1 (swamp U)
      16  def TreeN (U:Rip G) : Signal.Pair (Flats G) := explode (tapeB ( squad U))

`lean/YM/MS/Dock/Assembly.lean`

      15  def sings (b:Bool) (t:ℤ) (h:ℕ) (f:Coat G) (C: Prop) (J:Flats G)(X:Flats G)(p:Coat G): Prop:= ((∃ r:ℤ,Bob b h t r J X f p)) ∧ (C→ X=0)
      16  abbrev PathD (D:Drive G)(p:ℕ→ Flats G)(a: T (Coat G))(P:T (Coat G))(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(i:ℕ) : Prop := sings b t h (a i) (K i) (D i p) (p i) (P i)
      34  abbrev LPT (D:Drive G)(K:Pin)(b:Bool)(t:ℤ)(h:ℕ)(B: T (Coat G))(F:T ( Flats G))(q:T (Coat G)): Prop:= ∀ n:ℕ, PathD D F B q K b t h n

`lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean`

     109  theorem preparation : leader G (bulk G) (gloss (pulseX G)) (bulkCT G) := fun n=>
     132  
[... 4397 more characters cut ...]
````

## ASSISTANT  2026-12-29T02:31:35

All five claims pass, with Lemma 4a holding on 277 graphs without scaleless lines and failing on all 923 with one, as it should. Now the README, sources, result file and log.

### TOOL CALL Bash  2026-12-29T02:32:06

````
command:
cd /WORK/PC-8100049; grep -n "informal manuscript" out/README.md | cut -c1-600; cat > scratch/rev2.py <<'E'
import re,json
def rx(p,L):
    s=open(p).read()
    for a,b in L:
        s,n=re.subn(a,lambda m:b,s,flags=re.S); assert n==1,(p,a[:60],n)
    open(p,'w').write(s)
man="""* The closest earlier statement is the group's informal manuscript (https://github.com/yang-mills-group/OpenAI-informal-20261115). Theorem 87.1 claims agreement with MS-bar at every order. Section 85.2 already states the equality of the two orders of limits: "For the separated physical correlations considered here, the two orders of limits agree." It says that "our results use exactly full-space DR integrations in the stated massless, separated convention" and that "specializing and taking the ordinary IR limit commute for these pinned products". It argues with power bounds on a small disc and Cauchy's integral. Propositions 7 and 8 and Steps 1 and 3 of Section 7 in `proof.md` re-derive that outline, and the idea is not claimed as new. The manuscript adds: "We don't claim results for arbitrary other prescriptions resolving that ambiguity". New here are the dictionary from the objects of the Lean source to Feynman graphs (Lemmas 1 and 2, Proposition 6), the proof that the infrared limit is Speer's analytic continuation (Lemmas 4, 4a and 5), the uniqueness argument that identifies all counterterms, the amputated kernels at nonexceptional momenta, and Theorem C."""
rx('out/README.md',[
(r"\* The group's informal manuscript claims[^\n]*",man),
(r"\(Theorem A, tested at two loops:[^\n]*","(Theorem A. The test covers two nested two-loop ghost graphs with the cut-off lines, not the full two-loop sum. They have the same poles as with massless lines. The full two-loop sum is computed exactly with massless lines only. It gives 95/96 and -35/32 in units of the squared adjoint Casimir and (g^2/16 pi^2)^2, in agreement with the published anomalous dimension.)"),
(r"tested on the sector lemmas for 80 random graphs, on","tested on the sector and convergence lemmas for random graphs, on"),
(r"They were read, not recompiled here\.","They were read by hand, not recompiled, and the translation into flow equations is not machine checked. The whole result rests on this reading. Appendix A of `proof.md` quotes the Lean statements with full paths and line numbers so that it can be checked."),
(r"tested on a one-loop example\.\)","tested on one one-loop example only.)"),
])
lean="""* Lean repository `yang-mills-group/OpenAI-YM-20261104`, commit c1bb5a5566b2bad9d593980d470439f815895317, https://github.com/yang-mills-group/OpenAI-YM-20261104/tree/c1bb5a5566b2bad9d593980d470439f815895317 . Read, not compiled. Files, with full paths:
  * Lines: `lean/YM/MS/Swirl/LandLine.lean`, `lean/YM/MS/City/Lines.lean`, `lean/YM/MS/Garment/Wick.lean`.
  * Vertices: `lean/YM/MS/Motif/Receipt.lean`.
  * Bridge and closure: `lean/YM/MS/ScaleForest/Glue.lean`, `lean/YM/MS/Graphical/Lines.lean`, `lean/YM/MS/Arc/Pumps.lean`, `lean/YM/MS/Train/MeasureD.lean`, `lean/YM/MS/Rock/Stone.lean`, `lean/YM/MS/Arts/Tall.lean`.
  * Scaling, limits, poles, bounds: `lean/YM/MS/Alps/Easy.lean`, `lean/YM/MS/Hem/Choose.lean`, `lean/YM/MS/Hem/Goal.lean`, `lean/YM/MS/Hem/Foundation.lean`, `lean/YM/MS/Pearl/Broach.lean`, `lean/YM/MS/Pearl/Flats.lean`, `lean/YM/MS/Pearl/Ivy.lean`, `lean/YM/MS/Shine/Heart.lean`, `lean/YM/MS/Shine/Purity.lean`, `lean/YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Purity.lean`, `lean/YangMills/WilsonProof/NativeSupport/YM/MS/Shine/Perch.lean`, `lean/YM/MS/Rock/StarRy.lean`, `lean/YM/MS/Rock/Fell.lean`, `lean/YM/MS/Arc/Terrain.lean`, `lean/YM/MS/Symbol.lean`.
  * Recursion: `lean/YM/MS/Dock/Earn.lean`, `lean/YM/MS/Dock/Assembly.lean`, `lean/YM/MS/Dock/Make.lean`, `lean/YM/MS/Dock/Dance.lean`, `lean/YM/MS/Dock/Recipes.lean` (index sets), `lean/YangMills/WilsonProof/NativeSupport/YM/MS/Dock/Recipes.lean` (`program`, `platform`, `leader`, `comet`), `lean/YM/MS/Train/Profile.lean`, `lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Leading.lean` (`preparation`, `contracted`), `lean/YangMills/WilsonProof/NativeSupport/YM/MS/Mach/Land.lean`.
  * Several marks and the submitted number: `lean/YM/MS/Hem/Glory.lean`, `lean/YM/MS/Graphical/IntegratePins.lean`, `lean/YM/MS/Graphical/DeepClusters.lean`, `lean/YM/MS/Graphical/ManyRoot.lean` (definitions), `lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/ManyRoot.lean` (`joined`), `lean/YM/MS/Graphical/PricePin.lean`, `lean/YM/MS/Graphical/Panels.lean` (`irRemoved`, `fullGraph`), `lean/YangMills/WilsonProof/NativeSupport/YM/MS/Graphical/Panels.lean` (`screened`, `full_regulation`).
  * Public coefficients and conversion: `lean/YangMills/PerturbativeMatching/GraphCoefficients.lean`, `lean/YangMills/PerturbativeMatching/Reference.lean`, `lean/MSConversion.lean`."""
rx('out/sources.md',[
(r"\* Lean repository [^\n]*",lean),
(r"\* Informal manuscript of the group[^\n]*","* Informal manuscript of the group, PDF, https://github.com/yang-mills-group/OpenAI-informal-20261115 . Text extracted with Ghostscript. Used: Section 82, Section 85.2 (pages 705 to 709, quoted in `proof.md` and `README.md`) and Theorem 87.1, as the closest earlier statement."),
(r"\* M\. B\. Froeb[^\n]*","""* M. B. Froeb, J. Holland, S. Hollands, All-order bounds for correlation functions of gauge-invariant operators in Yang-Mills theory, arXiv:1511.09425v2, https://arxiv.org/pdf/1511.09425v2 . Opened as PDF on 2026-12-29, text extracted with Ghostscript, because no HTML version was served. Read: title page, abstract, contents, and the lines found by a search for dimensional regularisation, exceptional momenta and minimal subtraction. Not read in full. Used as the closest published flow-equation theorem. The abstract says that "all correlation functions of arbitrary composite local operators fulfil suitable Ward identities". Reference 39 names the paper of Kopper and Smirnov."""),
(r"\* K\. Schultka[^\n]*","* K. Schultka, Toric geometry and regularization of Feynman integrals, arXiv:1806.01086, https://arxiv.org/abs/1806.01086 . Used: Remark 4.2 (numerators), Proposition 4.29 and Remark 4.30 (nonempty convergence domain for scalar graphs, attributed to Speer)."),
])
r=json.load(open('out/summary.json'))
r['checker_note']=r['checker_note'].replace("the two-loop ghost counterterm with cut-off lines, the expansion lemmas on graphs,","two nested two-loop ghost graphs with cut-off lines, the convergence, sector and expansion lemmas on graphs,")
assert 'two nested' in r['checker_note']
src=open('out/sources.md').read(); L=[]
for l in src.split('\n'):
    if l.startswith('* ') and 'NOT opened' not in l: L.append(l[2:].strip())
L[0]=L[0].replace("Read, not compiled. Files, with full paths:","Read, not compiled. The files are listed with full paths in sources.md.")
r['sources']=L
i=[k for k,n in enumerate(r['notes']) if n.startswith('Closest earlier claim')][0]; r['notes'][i]=man[2:]
i=[k for k,n in enumerate(r['notes']) if n.startswith('Hypotheses')][0]
r['notes'][i]="Hypotheses: the definitions and theorems of the pinned Lean source listed in Section 1 of proof.md and quoted in its Appendix A. They were read by hand, not recompiled, and this reading is not machine checked. The new proof is not formalized."
r['notes'].insert(i+1,"Rates in the infrared length rho, for every eta > 0: O(rho^(-2+eta)) for bulk kernels, O(rho^(-1+eta)) for kernels with one inserted operator and for correlations at separated points.")
r['result']=r['result'].replace("and a Mellin expansion identifies this limit with the massless value because","and a Mellin expansion identifies this limit with Speer's massless value because")
r['open_part']=r['open_part'].replace("The displayed statement is addressed in full.","The displayed statement is addressed in full, given the pinned Lean source as read.")
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
E
python3 -I scratch/rev2.py
timeout 60 python3 -I /TOOLS/list_issues.py PC-141 > /tmp/iss5.txt 2>&1; diff /tmp/iss4.txt /tmp/iss5.txt | head; grep -c "YM-D8" /tmp/iss5.txt
cat >> out/log.md <<E
- $(date -u '+%Y-%m-%d %H:%M UTC'). Revision after a report, eight points. (1) Theorem A now states both rates, for bulk kernels and for kernels with one operator. (2) README and Section 12 quote Section 85.2 of the manuscript and say which steps re-derive its outline. (3) Appendix A quotes the Lean statements behind the flow equations. The scaling exponent, pole space, homogeneity and growth bound were read again and match. (4) Full file paths in proof.md and sources.md. (5) Conditions (i) to (iii) in (C3) are now the definition of minimal subtraction, with existence and uniqueness proved in Section 7. (6) New Lemma 4a gives an explicit common convergence domain, also for numerators. It is checked exactly on random graphs, with scaleless lines as negative control. (7) README says exactly which two-loop graphs were tested with cut-off lines. (8) The entry for arXiv:1511.09425 says how it was opened and what was read. All five claims pass. Public issue search: no new post on block YM-D8.
E
python3 -I - <<'E'
import json,re
for f in ['README.md','proof.md','log.md','sources.md','summary.json','check_output.txt']:
    s=open('out/'+f).read(); pr='\n'.join(l for l in s.split('\n') if not re.match(r'^ {4,}\s*\d+  ',l))
    print(f,len(s),pr.count(';'),re.findall(r'notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes_plan_review\.md|list_issues\.py|[setup file]|PC-8\d+|user',s))
r=json.load(open('out/summary.json')); print(len(r['title']),r['claim'],len(r['sources']),'\\,' in r['result'],'\\\\' in r['result'])
import os
t=''.join(open('out/'+f).read() for f in('sources.md','proof.md'))
for p in sorted(set(re.findall(r'`(lean/[^`]*\.lean)`',t))):
    if not os.path.exists('dl/src/'+p): print('MISSING',p)
E
sed -n 5,60p out/README.md | cut -c1-420

description:
Update README, sources, result and log, then validate
````

### TOOL RESULT  2026-12-29T02:32:07

````
48:* The group's informal manuscript claims agreement with MS-bar at every order (Theorem 87.1). Its Section 85.2 argues that specialization and the infrared limit commute for a target that is itself defined with an infrared cut-off. The outline of steps 2 and 4 is similar. New here are the identification of the Lean objects, the independent massless target with step 3, the uniqueness argument for all counterterms, the amputated kernels, and Theorem C.
0a1,8
> #12646 by sultan11th, 2026-12-29T02:11:59Z, labels type:solution,needs-review,no-checker
>   [PC-141] Solution: YM-C10, weak coupling of 4D U(N) Wilson theory uniformly in N, all moments and free energy
>   Result: Take the 4D U(N) Wilson model on periodic lattices of side $`L\ge5`$ with exponent $`N\beta\sum_p`$ Re Tr $`U_p`$. All constants below are independent of $`N\ge1`$, $`\beta\ge1`$ and $`L`$, but they are not explicit, and nothing is claimed at $`\beta=10`$. (1) The plaquette mean $`u`$ satisfies $`|\beta(1-u)-1/4|\le C(L^{-4}+\beta^{-3/5})`$, so all accumulation values at every $`N`$ lie within $`C\beta^{-8/5}`$ of $`1-1/(4\beta)`$. (2) Every fixed product of traces of words in the transported face fields $`\beta^{1/2}`$ Im $`U_p`$ has the moments of a Hermitian Gaussian matrix field with the l
> 
> #12640 by sultan11th, 2026-12-29T02:11:34Z, labels type:solution,needs-review,no-checker
>   [PC-141] Solution: YM-R11, two-cube gap test for 4D SU(2) is false at N=8 for all b>=10, and at every side N<=0.4b
>   Result: For the SU(2) Wilson weight exp(b tr U_p) let $`Q_N(b)=Z_{2N}/Z_N^{16}`$ on periodic four-cubes. We prove $`Q_8(b) \le 0.8948`$ for every $`b \ge 10`$. So the published sufficient tests $`Q_8 \ge 0.97`$, 0.96975, 0.96965 and 0.96960 at the block coupling $`b=10`$ have a false hypothesis. For every $`N \ge 2`$ and $`b \ge 2.5N`$ we prove $`Q_N(b) \le 0.0002`$, and the transfer matrix on the $`N^3`$ torus has three flux eigenvalues of at least $`(1-3/N^2)\lambda_0`$. Hence a base side that can pass the test at coupling $`b`$ must exceed $`0.4b`$, and the test also fails for $`N=16`$, $`b \ge 23`
> 
192,199d199
0
README.md 7862 0 []
proof.md 66083 0 []
log.md 3178 0 []
sources.md 5841 0 []
summary.json 9419 0 []
check_output.txt 4134 0 []
96 full solution 14 False False
## Result

For every admitted gauge group, every fixed order, arity, finite input list, OPE output cutoff and separated shape, the submitted graph coefficients C^X_{n,k} and OPE coefficients equal those of conventional dimensional renormalization in Landau gauge, after the same conversion into scheme X. The conventional side is defined independently: massless propagators, D = 4 - 2e, Speer's analytic continuation of the paramet

The two sides take their limits in opposite order. The source subtracts poles with an infrared cut-off rho, sets e = 0, and then sends rho to infinity. The conventional calculation has no cut-off and sends e to 0 at the end. The proof shows that the order does not matter:

1. At fixed e != 0 the source kernels are the D-dimensional Feynman graphs with cut-off lines.
2. The flow in rho gives infrared bounds at fixed e != 0, so the limit rho to infinity exists on a small circle in the e-plane.
3. A Mellin expansion shows that this limit is the massless dimensionally regularized value. No other term can mix with it, since every other power of rho depends on e.
4. The maximum principle carries the convergence to e = 0. Finiteness and locality then fix the counterterms uniquely, so they are the MS-bar ones. Overlapping subtractions need no separate graph counting.

## Claims

1. The split radial closure rule of the source is D-dimensional Gaussian integration, with trace D, in every test sector. (Lemma 1, tested in sectors 0 to 3 at noninteger D.)
2. The line, vertex and sign rules of the source are the Landau-gauge Yang-Mills and ghost rules for the weight exp(-S). (Lemma 2, tested in exact arithmetic for SU(2).)
3. At every order the source counterterms, for the acti
[... 4725 more characters cut ...]
````

### TOOL CALL Bash  2026-12-29T02:32:15

````
command:
cd /WORK/PC-8100049; python3 -I - <<'E'
p='out/README.md'; s=open(p).read(); a="runs in less than one minute on one core"; assert s.count(a)==1
open(p,'w').write(s.replace(a,"runs about 50 seconds on one core"))
open('notes.md','a').write("\n## Revision 02:27-02:50 UTC\nAll 8 review points fixed (see out/log.md). New Lemma 4a (explicit convergence domain), Appendix A (Lean quotes made by scratch/rev.py). Checker rerun: all pass.\n")
E
for w in "Lemma 4a" "Appendix A" "O(rho^(-1+eta)) for the kernels" "definition of minimal subtraction" "the two orders of limits agree"; do echo "$w: $(grep -c -F "$w" out/proof.md)"; done; tail -1 out/check_output.txt; grep -c "^CLAIM.*PASS" out/check_output.txt; ls out

description:
Final wording fix and presence check
````

### TOOL RESULT  2026-12-29T02:32:15

````
Lemma 4a: 4
Appendix A: 3
O(rho^(-1+eta)) for the kernels: 1
definition of minimal subtraction: 1
the two orders of limits agree: 1
ALL CLAIMS PASS, 47 s, Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1
5
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2026-12-29T02:32:17

Done.
