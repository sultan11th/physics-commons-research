# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-4481. Model: claude-opus-5-6. All times are UTC. The record covers 2027-01-02T03:54:27 to 2027-01-02T04:46:14.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2027-01-02T03:54:27

[Instruction text removed. It starts the work on PC-4481 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2027-01-02T03:54:30

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null | head -50; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-4481 | head -60
````

### TOOL CALL Bash  2027-01-02T03:54:31

````
command:
cd /WORK; cat notes_plan.md | head -150
````

### TOOL RESULT  2027-01-02T03:54:31

````
Sat Jan  2 03:54:30 UTC 2027
.:
total 172
drwxrwxr-x    7 user user  4096 Jan  2 03:54 .
drwxrwxr-x 2208 user user 73728 Jan  2 03:54 ..
-rw-rw-r--    1 user user  5652 Jan  2 03:47 notes_statement.md
-rw-rw-r--    1 user user 15904 Jan  2 03:48 code_search.md
drwxrwxr-x    8 user user  4096 Jan  2 03:53 dl
drwxrwxr-x    2 user user  4096 Jan  1 10:27 input
drwxrwxr-x    2 user user  4096 Jan  1 10:33 out
-rw-rw-r--    1 user user  4925 Jan  1 10:33 notes_plan.md
-rw-rw-r--    1 user user  7409 Jan  2 03:54 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  1 10:31 probe
drwxrwxr-x    2 user user  4096 Jan  2 03:53 runs
-rw-rw-r--    1 user user     0 Jan  2 03:54 setup_record.json.lock

input:
total 28
drwxrwxr-x 2 user user 4096 Jan  1 10:27 .
drwxrwxr-x 7 user user 4096 Jan  2 03:54 ..
-rw-rw-r-- 1 user user    2 Jan  1 10:27 accepted_results.json
-rw-rw-r-- 1 user user 3452 Jan  1 10:27 problem.json
-rw-rw-r-- 1 user user  362 Jan  1 10:27 related_index.md
-rw-rw-r-- 1 user user 5172 Jan  1 10:27 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Jan  1 10:33 .
drwxrwxr-x 7 user user 4096 Jan  2 03:54 ..
-rw-rw-r-- 1 user user  976 Jan  2 03:54 log.md
-rw-rw-r-- 1 user user 2238 Jan  2 03:54 sources.md
   65   839  4925 notes_plan.md
   69   911  5652 notes_statement.md
   46  1157  7409 notes_literature.md
  180  2907 17986 total
#18661 by fykuang02, 2027-01-01T19:03:49Z, labels type:solution,no-checker,accepted
  [PC-4481] Solution: A four-replica filter for the signed zero-coupling density and a direct test of eta-bar
  Result: At nonzero temperature, 144/T² times the disorder-averaged product of the four pair probabilities, minus the product of two normalized one-site averages, recovers the zero-temperature disconnected excitation-field density in a controlled low-temperature limit. With bimodal bonds and independent Gaussian fields the per-pair bias is O((1+N)T) on a finite graph of N spins. For Gaussian bonds and uniform positive field I give a local-probe version with explicit smoothing error relative to the smoothed measure. 

#6108 by xiaohuang-6, 2026-12-24T00:35:53Z, labels type:solution,no-checker,not-accepted
  [PC-4481] Partial result: Temperature irrelevance (y_T = -2 + eps/4 + O(eps^2)), local ZTFP basin control, multi-replica chi_q scaling dictionary, and 6D EA aud
  Result: (no Result field)

2 issue(s) name PC-4481
````

### TOOL RESULT  2027-01-02T03:54:31

````
[setup line removed]

## Main target
Answer "No" to the title conjecture, in the M-layer (1/M, eps = 8-D) setting where the fixed point was found.
1. Temperature is RELEVANT at the zero-temperature fixed point (ZTFP) for the spin-glass sector: scaling variable T xi^theta,
   y_T = +theta = 2 - eps/4 + O(eps^2). The folklore value is y_T = -theta.
2. A T>0 critical branch ending at the T=0 critical point is not in the ZTFP basin. It crosses over at xi_T ~ T^(-1/theta).
   For small eps (6<D<8) it goes to the Gaussian fully connected (FC) fixed point, with nu=1/2 and eta=0.
3. Dictionary: ZTFP exponents show up only for xi, L << T^(-1/theta), or in scaling at fixed T L^theta. eta-bar becomes directly
   measurable from E[tanh^2(J_eff/T)], with J_eff taken from the thermal two-spin marginal.

## What counts as settled
- y_T with a derivation at tree level and at O(eps), explaining why the sign differs from the RFIM and Migdal-Kadanoff cases.
- The basin statement with the destination for small eps.
- The finite-T susceptibility dictionary with crossover functions, including eta-bar.
Destination of the flow for D <= 6 is not asked. Say that it stays unknown.

## Routes
A. Moment spectrum plus loop scaling (best).
  A1 T=0: R = du/dh is 0 or 1, so all moment eigenvalues lambda_q coincide. Routine (degeneracy noted in 2103.17080).
  A2 lambda_1 - lambda_q = (T/2) H_{q-1} a + o(T), H = harmonic number, a = edge weight. Derived here, checked. Proof routine.
  A3 P(J) at T=0 has J ~ 1/L, so T enters as T L = T xi^2 and y_T = 2 at tree level. Routine.
  A4 One loop: L_A L_B/(L_A+L_B) is replaced by const/T for L >> 1/T, so D_uc drops from 8 to 6 and g^2 ~ 1/T. Checked numerically for
     one diagram. Analytic form routine to hard.
  A5 y_T = theta at O(eps). Energy homogeneity plus scaling of the joint law of soft energies gives it to all orders, but that scaling
     law is an assumption (same status as Eqs. 7 and 10 of the source). A direct one-loop check is OPEN. This is the hard step.
  A6 Small eps: couplings at xi_T are O(eps), and the FC Gaussian point is stable for D>6. Known stability, matching routine.
B. Direct one-loop M-layer calculation of chi_2(T)/T to first order in T, reading y_T off the logs. One open step (the log coefficient).
   Trap: 1/nu = 2 - eps/4 equals theta at this order, so mixing of T with t cannot be told apart by the exponent alone.
   Use the splitting lambda_1 - lambda_2, not the shift of h_c(T).
C. Exact large-M or hierarchical tree model with the T-flow solved in full. Fallback only, since it is narrower.

## Probe
- `probe/moments.py`, `runs/m.log`: Bethe lattice c=3, J=+-1, Gaussian field (sd 0.7, 1.0, 1.5), full cavity fixed point. At T=0 all
  K*lambda_q are equal. At T=0.02: (l1-l3)/(l1-l2) = 1.502 to 1.504 (theory 3/2), q=4 gives 1.837 to 1.841 (theory 11/6), and the slope
  matches a/2 to about 0.1 percent (0.19065 against 0.19058 at sd 1.0). lambda_1 has no linear splitting, which fits T being irrelevant in the RFIM.
- `probe/loop_long.py`, `runs/long_*.log`: two parallel arms of length L, line-connected R^2. T*loop/lambda_2^(2L) is a function of LT:
  linear in LT when small (1.28 gives 2.8 to 3.0 at T=0.02 to 0.08), then flat at about 14 to 17 for LT >= 20. T=0.04 is flat at 21.
  One seed per T, no error bars, so that outlier is unexplained (probably lambda_2 noise). iid interior fields, not the cavity ones.
- `runs/loop.log` is the first, shorter run. Its T <= 0.08 rows are not asymptotic. Do not use them.
- No counterexample to the "No" answer appeared.

## The bar
- 2502.21089 (PNAS 2025): T=0 exponents. For T>0 only "common folklore" that theta>0 makes T irrelevant.
- 2103.17080 (PRL 2022): says replicon and longitudinal/anomalous eigenvalues merge at T=0, draws no conclusion on relevance.
- Issue #6108 (partial, not accepted): asserts y_T = -theta by power counting. The probe contradicts it.
- Two rounds of web search found no pape
[... 924 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T03:54:31

````
command:
cd /WORK; head -c 14000 notes_statement.md
````

### TOOL RESULT  2027-01-02T03:54:31

````
# Brief: PC-4481
## Exact statement (from input/problem.json, field `statement`)
"For a short-range Ising spin glass in an external field, start from the candidate zero-temperature renormalization-group fixed point found
in the Bethe-lattice M-layer expansion in eps = 8 - D. Its stiffness exponent is theta = 2 + eta - eta-bar = 2 - eps/4 + O(eps^2), where eta and
eta-bar describe the connected and disconnected zero-temperature scaling sectors. Determine the scaling of a small positive temperature near
that fixed point. If a continuous finite-temperature spin-glass critical branch approaches the zero-temperature endpoint, determine whether its
nearby part lies in the same basin. Specify which combinations of finite-temperature multi-replica susceptibilities, such as the connected two-
and three-point overlap susceptibilities, can recover nu, eta and theta, and how eta-bar can be inferred or tested. In the zero-temperature
calculation the disconnected sector is the part of the two-site excitation-field distribution with zero effective interaction between the sites."
Success: all three parts answered, no unproved step in the main statement. No numeric tolerance. Verification is by experts.

## Claimed answer
No. T is relevant, y_T = +theta. The branch leaves the ZTFP at xi_T ~ T^(-1/theta), and for small eps it ends at the FC Gaussian point.

## Source formulas (2502.21089, cache /PAPERS/2502.21089.txt)
- Eq 6 (line ~150): FT P2 ~ P1(u)P1(u') [ -delta(J)/(k^2+t)^2 + 1/(k^2+t+|J|)^3 ]. So |J| enters as a mass, J ~ 1/L ~ r^-2.
- Eq 7: general D form, J scales as xi^-theta (variable |J|/t^(nu theta)). Eq 8: sum rule linking disconnected and connected parts.
- Eq 10: P2(r, dE) ~ r^-(D-4+eta-bar+theta) f2(r/xi, dE/t^(nu theta)). Excitation energies also scale as xi^-theta.
- Eq 19-21: chi3^2/chi2^3 ~ xi^(D-theta), chi2dis/chi2 ~ xi^theta, lambda = -xi^-D chi2dis chi3^2/chi2^4. For D>=8 chi_q ~ xi^(4q-6).
- Eq 23 (line 314): nu=1/2+eps/16, eta=-eps/16, eta-bar=3eps/16, omega=-eps. Lines 411-515: one-loop integrals I2, I3, I4, lambda_c (Eq 39).
- Conclusions (lines 517-534): folklore claim, "no finite temperature correlations that tend to the disconnected" ones, and the remark that
  for 6<D<8 two stable fixed points could compete.

## Derivation so far
1. u(h) = T atanh(tanh(J/T) tanh(h/T)). Near the edge h=|J|, du/dh = 1/(1+exp(2(h-|J|)/T)).
2. Integral of [step - (du/dh)^q] over an edge = (T/2) H_{q-1}. First-order perturbation of the transfer operator K_q gives
   lambda_1 - lambda_q = (T/2) H_{q-1} a, a = lambda * sum over edges of l(edge) r(edge) / <l,r> (l, r = T=0 left and right eigenvectors).
3. H_0 = 0: the mean response (q=1, critical in the RFIM) has no linear splitting. The spin glass needs q=2 (replicon), which does.
   This is the difference from the RFIM. Spell it out.
4. T=0 parallel arms: f(J) ~ |J|, so f(JA+JB)-f(JA)-f(JB) averages to -min(JA,JB), which gives L_A L_B/(L_A+L_B). For J << T, f ~ J^2/T, the sign
   average kills the first cross term, and the next is ~ JA^2 JB^2/T^3. With E[J^2] ~ T lambda_2^L the loop is ~ 1/T. Hence D_uc = 6.
5. Homogeneity: weights depend only on energy/T. If all soft energies scale as xi^-theta, the variable is T xi^theta exactly.
   NOT proved beyond tree level. It needs the joint scaling of soft energies or a one-loop check.

## Dictionary to prove
- chi2/T = xi^(2-eta) F2(T xi^theta). chi3 (same normalisation) similar. Use data at fixed T L^theta, or xi << T^(-1/theta).
- J_eff = (T/4) log(p++ p-- / (p+- p-+)) from the thermal two-spin marginal. E[tanh^2(J_eff/T)] tends to the connected mass, which by the sum
  rule is minus the disconnected part. So it scales as xi^(4-eta-bar) in the window. This answers the "apparently there are no" remark.
  Not yet tested numerically.
- Deep in the T>0 regime the same ratios give FC Gaussian values for 6<D<8, not theta.

## Traps
- 1/nu = theta = 2 - eps/4 at O(eps). Test the splitting, not the h_c(T) shift.
- 1409.1011 (Migdal
[... 1624 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T03:54:32

````
command:
cd /WORK; head -c 12000 notes_literature.md
````

### TOOL RESULT  2027-01-02T03:54:32

````
[setup line removed]
Closest earlier result: arXiv 2103.17080, Supplementary Sec. VI (T -> 0 limit: at any T>0 only the replicon eigenvalue is critical, the limits do not commute) and arXiv 2502.21089, conclusions (T irrelevant as "common folklore", not computed). Neither gives y_T. Public issue #7540 Sec. 5 has xi_T ~ T^(-1/theta) as a heuristic.

CLEAR applies to targets 1 and 2. Target 3 (dictionary, eta-bar estimator) is PARTLY KNOWN since 2027-01-01 (issue #18661, accepted).
One gap: the most relevant thesis (Palazzi, Sapienza 2025) could not be opened, only its abstract. See Theses.

## By source type
- Papers: opened 2103.17080, 2502.21089, 2602.03488, 1708.09581, 1409.1011, 1102.1675, 0707.0480, 2207.06142, 2610.38724 (by grep and line range, not in full). None computes the scaling of a small T at this fixed point.
- Citing papers: list_citing.py on 2502.21089 (5 papers), 2103.17080 (21), 2602.03488 (3), 1409.1011 (30), 0707.0480 (7). Only filtered titles were read, plus abstracts of 2610.38724, 2601.19192, 2612.43423, 2609.38220. No title announces a finite-T M-layer calculation.
- Public issues: #18661, #6108 (with review thread), #7540 (with thread), #9419, #4306, #12755, #4798 (the last four by keyword). Details below.
- Theses: list_citing.py --thesis, three wordings, and two web searches. Match: S. Palazzi, "The M-Layer construction: a diagrammatic framework for critical behavior in lattice models", Sapienza 2025, https://iris.uniroma1.it/handle/11573/1756842. FAILED to open: that server and the national deposit copy (tesidottorato.depositolegale.it/handle/20.500.14242/352602) both answer with a browser challenge. The abstract (OpenAlex) names only the zero-temperature spin glass in a field. Someone should open the PDF in a browser and look for "finite temperature" before release.
- GitHub: files from code_search.md: fykuang02 PC-4481 (README, log) and PC-5696, Schuture PC-004480 (solution, report), xiaohuang-6 spin-glass-field-fp, pc-5698 and pc-1549, DelicateNorman spin-glass-signed-paths, TianyuCodings PC-002211. Read by keyword, the first two also in the relevant sections. One web search with "github". No claim that T is relevant. The other listed files have unrelated titles and were not opened.
- Zenodo and personal pages: two Zenodo API queries ("spin glass" with "zero-temperature", and with "in a field"), OpenAlex queries, and web searches with "github.io", "Zenodo", "preprint", 2026. Found only the dataset of 2602.03488 (zenodo.org/records/18939528) and unrelated spin-glass records. No personal page found.

## Target 1: temperature is relevant, y_T = +theta
Abstract statement: for a transfer operator family K_q (q-th moments of a random response du/dh) whose leading eigenvalues coincide at T=0 because the response is 0 or 1, a small T splits them linearly, and the T=0 critical point with energies shrinking as xi^(-theta) has the growing scaling variable T xi^theta.
Queries: "temperature relevant operator M-layer 8-D", "zero-temperature fixed point unstable to temperature", "percolation-like T=0 critical point temperature relevant", "replicon longitudinal eigenvalue splitting linear in T", "T=0 upper critical dimension 8 versus 6 crossover".
Found:
- 2103.17080 line 262 poses the question. Lines 269 and 895-898: the three eigenvalues merge only as T -> 0, and for any T>0 the replicon is the only critical one. Lines 900-960 (Eqs. 38-42): low-T moments, and the T -> 0 limit of the T>0 loop stays replicon dominated, also checked at finite z. So the degeneracy, its lifting at T>0 and the non-commuting limits are PUBLIC. No linear splitting coefficient, no crossover length, no y_T. The constants C_1(2)=2, C_1(4)=8/3, C_1(6)=46/15 in Eq. 38 are the same kind of edge integral as our (T/2)H_(q-1). Cite them.
- 2502.21089 line 523: T irrelevant if theta>0, called "common folklore". Line 534: two stable fixed points for 6<D<8 if T is irrelevant.
- 2602.03488 line 1040: attraction at T>0 is still called a crucial point.
- Issue #6108 (not accepted):
[... 3408 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T03:54:36

````
command:
cd /WORK; cat input/problem.json | head -c 3500; echo; cat out/log.md; cat out/sources.md; ls probe runs dl; P=/PAPERS; ls $P | grep -E "2502.21089|2103.17080|2602.03488|2207.06142"; wc $P/2502.21089.txt $P/2103.17080.txt
````

### TOOL RESULT  2027-01-02T03:54:36

````
{
 "id": "PC-004481",
 "no": 4481,
 "title": "Irrelevance of temperature and zero-temperature fixed-point control of the finite-temperature spin-glass transition in a field below D = 8",
 "summary": "For a short-range Ising spin glass in an external field, start from the candidate zero-temperature renormalization-group fixed point found in the Bethe-lattice M-layer…",
 "statement": "For a short-range Ising spin glass in an external field, start from the candidate zero-temperature renormalization-group fixed point found in the Bethe-lattice M-layer expansion in ε = 8 − D. Its stiffness exponent is θ = 2 + η − η̄ = 2 − ε/4 + O(ε²), where η and η̄ describe the connected and disconnected zero-temperature scaling sectors. Determine the scaling of a small positive temperature near that fixed point. If a continuous finite-temperature spin-glass critical branch approaches the zero-temperature endpoint, determine whether its nearby part lies in the same basin. Specify which combinations of finite-temperature multi-replica susceptibilities, such as the connected two- and three-point overlap susceptibilities, can recover ν, η and θ, and how η̄ can be inferred or tested. In the zero-temperature calculation the disconnected sector is the part of the two-site excitation-field distribution with zero effective interaction between the sites.",
 "field": "statistical",
 "sub": "disordered-systems-and-spin-glasses",
 "also": [
  "condensed_matter",
  "mathematical_physics"
 ],
 "tags": [
  "spin glasses",
  "zero-temperature fixed point",
  "renormalization group",
  "M-layer expansion",
  "critical exponents",
  "stiffness exponent"
 ],
 "type": "conjecture",
 "status": "open",
 "recently_solved": false,
 "year": 2025,
 "evidence": "E3",
 "tier": "research_frontier",
 "checked": "2026-12-01",
 "sources": [
  {
   "title": "Critical exponents of the spin glass transition in a field at zero temperature",
   "venue": "Proc. Natl. Acad. Sci. U.S.A. 122 (37) (2025) e2511882122",
   "year": 2025,
   "url": "https://arxiv.org/abs/2502.21089",
   "role": "posed"
  },
  {
   "title": "Long-range spin glass in a field at zero temperature",
   "venue": "Phys. Rev. B 114, 014410 (2026)",
   "year": 2026,
   "url": "https://arxiv.org/abs/2602.03488",
   "role": "restated as open"
  }
 ],
 "verification": "expert",
 "settled": [
  {
   "text": "Computes T > 0 critical exponents of the 5D Ising spin glass in a magnetic field and notes that testing them against the (8 - D) zero-temperature Bethe-lattice expansion remains an open task requiring reduced uncertainties.",
   "url": "https://arxiv.org/abs/2510.14446",
   "locator": ""
  }
 ],
 "still_open": "For a short-range Ising spin glass in an external field, start from the candidate zero-temperature renormalization-group fixed point found in the Bethe-lattice M-layer expansion in ε = 8 − D. Its stiffness exponent is θ = 2 + η − η̄ = 2 − ε/4 + O(ε²), where η and η̄ describe the connected and…",
 "still_open_source": {
  "url": "https://arxiv.org/abs/2602.03488",
  "locator": "Sec. V (Conclusions)"
 },
 "difficulty": 2,
 "entry_point": "Compute the scaling dimension of temperature at the zero-temperature fixed point to first order in epsilon.",
 "importance": 1,
 "importance_why": "Would clarify the renormalization-group fixed point controlling the spin-glass transition in a field below eight dimensions in the M-layer framework."
}
# Log
- 2027-01-01 10:27 UTC. Started. Read the problem entry and the one earlier public issue (a partial result).
- 2027-01-01 10:30 UTC. Read the sources. Moment eigenvalues on the Bethe lattice split linearly in T, with harmonic-number ratios.
- 2027-01-01 10:31 UTC. First loop test. Chains too short for T up to 0.08, so those rows were not asymptotic.
- 2027-01-01 10:32 UTC. Longer chains. The loop term depends on LT and levels off as 1/T. One run (T=0.04) levels off higher than the others.
- 2027-01-01 10:33 UTC. Wrote the plan: attempt, with the answer that temperature is relev
[... 3276 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T03:54:36

````
command:
P=/PAPERS; sed -n '95,345p' $P/2502.21089.txt | cut -c1-900
````

### TOOL RESULT  2027-01-02T03:54:36

````
The $J_{ij}$’s and the $H_{i}$’s are quenched random variables, in particular, we will consider the cases of i) Gaussian distributed $J$’s with $\mathbb{E}_{J}[J_{ij}]=0$ and constant field $H_{i}=H\ \forall i\in\mathcal{L}$; and ii) Bimodal distributed $J_{ij}=\pm 1$ with zero means and Gaussian distributed random fields $H_{i}$’s with variance $\Delta^{2}$ and zero means. In the first case, the transition will occur at some critical value $H_{c}$ of the field while in the second case, it will occur at some critical value $\Delta_{c}$ of the variance.

On the Bethe lattice, the above model has a zero-temperature transition and we are interested in assessing the fate of this transition in finite-dimensional models. To do so we have considered the $M$-layer lattice. The aforementioned construction yields a random finite-dimensional lattice characterized by the number of layers $M$. In any dimension, when $M$ goes to infinity all observables of the model converge to the Bethe lattice result, therefore a phase transition is observed with the Bethe lattice critical exponents. At finite values of $M$ there are $\mathcal{O}(1/M)$ corrections that are harmless above the upper critical dimension $D>D_{\text{uc}}=8$, but are expected to alter the critical behavior for $D<8$ Angelini et al. (2022) .
In the following, we will consider the first $1/M$ corrections to various observables and show that for $D<8$ they do not destroy the transition leading instead to an expansion of the critical exponents in powers of $\epsilon\equiv 8-D$. A similar conclusion will be found for the corresponding long-range models.

Given a realization of the disorder, we consider for each spin $\sigma_{i}$ the local field $h_{i}$, defined as usual such that i) $\sigma_{i}$ is oriented along $h_{i}$ in the ground state and ii) $\Delta E_{i}=2|h_{i}|$ is the “excitation energy”, i.e. the energy difference between the ground state and the ground state where $\sigma_{i}$ is constrained in the direction opposite to $h_{i}$.
We stress that the local field $h_{i}$ is a complicated function of all $J_{ij}$’s and of the external fields $H_{i}$’s in the system.
The single-site probability density over the disorder that $h_{i}$ is equal to $h$ is given by $P_{1}(x_{1},h)$ where $x_{1}$ is the position of $\sigma_{i}$.
Due to the translational invariance of the disorder, the distribution is the same for all spins i.e. $P_{1}(x_{1},h)=P_{1}(h)$.

Since either the $J_{ij}$’s or the $H_{i}$’s obey continuous distributions, $P_{1}(h)$ is also continuous, therefore one could expect the probability of finding two spins at a finite distance with the exact same local field to be zero. It turns out that this is not the case and that for each value of $\Delta E$ there is a finite probability density over the disorder of finding a cluster of spins with $|h_{i}|=\Delta E/2$.
Therefore, for a given realization of the disorder, the whole system is partitioned in clusters of spins with the same excitation energy. In the PM phase, each cluster contains a finite number of sites and extends over a finite region of the lattice. The clusters are related to the concept of avalanches, indeed one can show that, if a spin is forced in the opposite direction of its local field, all the spins in the same cluster are also flipped in the new ground state. For the sake of readability we postpone to Sec. ( 2 ) a detailed discussion of clusters and avalanches. The clusters with nearly zero excitation energy $\Delta E=0^{+}$ are of particular importance at the critical point: we call them “soft” clusters as they can be flipped with zero energy cost. We will see that approaching the de Almeida-Thouless line de Almeida and Thouless (1978) , the typical size of the soft cluste

The notion of clusters allows us to straightforwardly define correlation functions. A generic multi-point correlation function $\mathcal{P}_{q}(x_{1},\dots,x_{q};\Delta E)$ is defined as the probability density over the disorder tha
[... 21701 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:00:31

````
command:
cd /WORK; P=/PAPERS; sed -n '515,536p' $P/2502.21089.txt; echo ======; sed -n '1036,1044p' $P/2602.03488.txt; echo =====; sed -n '260,271p;890,900p' $P/2103.17080.txt; find dl -type f | head -40; cat input/related_index.md
````

### TOOL RESULT  2027-01-02T04:00:31

````
\showmatmethods

## 3 Conclusions

Until now no perturbative stable RG fixed point (FP) was found for the spin glass model in a field below the upper critical dimension $D_{\text{uc}}^{\text{\tiny FC}}=6$. Several authors then look at this absence as an indication of the disappearance of the SG phase below the upper-critical dimension.
In this work, we follow a perturbative RG approach through a loop-expansion around the Bethe lattice solution of the model, and we are able to find a perturbative FP, different from the MF one, that is stable below $D_{\text{uc}}=8$. This FP is a $T=0$ one and thus has different properties compared to standard $T\neq 0$ FPs. In particular, the associated independent critical exponents are three and not just two. We thus computed the exponents $\nu$, $\eta$ and $\overline{\eta}$ inside an $\epsilon$-expansion around $D=8$.
Our computations are done directly at $T=0$. This would be impossible using standard field-theoretical methods both because the MF FC SG model around which one expands has no transition in field exactly at $T=0$, and because the Lagrangian is not well defined at $T=0$.
The $M$-layer expansion that we used instead is well defined even at $T=0$, and moreover the expansion is performed around the Bethe lattice solution that has a $T=0$ transition at a critical value of the field.
One could wonder if the results that we obtained are valid also for $T>0$. Following common folklore, if the exponent $\theta$ is positive, the temperature should be an irrelevant parameter and the critical line at $T>0$ should be controlled by the $T=0$ FP. The exponents measured at finite temperature should thus be the ones associated with the $T=0$ fixed point, as first conjectured for the RFIM Bray and Moore (1985) and then numerically verified.

We thus believe that now it is crucial to perform more precise numerical simulations, both on SR and LR models, to numerically check our estimates for the critical exponents.
In order to compute numerically the functions $P^{con}(x_{1},x_{2};u,u^{\prime},J)$ and $P^{dis}(x_{1},x_{2};u,u^{\prime})$ we should compute the triplet $(u,u^{\prime},J)$ between spins at positions $x_{1}$ and $x_{2}$ on a given realization of the disorder and then average over many realizations.
To do this we should compute the ground state configuration of the whole system and the three excited states obtained forcing the two spins in the three possible configurations other than the ground state. Inverting equation $E_{ij}(\sigma_{i},\sigma_{j})=u\,\sigma_{i}+u^{\prime}\,\sigma_{j}+J\,\sigma_{i}\,\sigma_{j}$ one obtains the triplet $(u,u^{\prime},J)$. This procedure is computationally demanding, alternatively one could consider standard finite-temperature simulations.
Indeed, while a detailed analysis of the implications of the present work for finite-temperature observables is left for future work, we expect that the exponents $\nu$ and $\eta$, measured at $T\neq 0$ from the correlation length and from the two-point susceptibilities correspond to the ones we computed at $T=0$. This is what happens in the RFIM. Besides we remark that, according to our results, $\eta$ is negative and $\nu$ is larger than $1/2$ below the upper critical dimension, in qualitative agreement with the finite-temperature numerical estimates $\eta\approx-0.3$ and $\nu\approx 1.46$ in four dimensions ($\epsilon=4$) Baños et al. (Janus Collaboration) (2012) .
Numerical data in dimension six could not be used to obtain estimates, however, they are compatible with our results inside the numerical error Aguilar-Janita et al. (2024) .
In order to extract the other exponents, we note that Eqs. ( 19 ) should remain valid for $T>0$ as well. Thus, a finite-temperature cubic connected function such as those measured in Fernandez et al. (2022) should obey the scaling laws of $\chi_{3}$ and therefore on could extract $\theta$ from the ratio $\chi_{3}^{2}/\chi_{2}^{3}\propto\xi^{D-\theta}$ or similar.
Apparently there are 
[... 7508 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:00:33

````
command:
cd /WORK; grep -rln "xi_T\|T b^" dl | head; grep -n -i "theta" runs/prior_4480.log | head -30; P=/PAPERS; grep -n -i "chi_{2}\|disconnected\|table s1\|finite temp" $P/2502.21089.txt | cut -c1-260 | sed -n '1,60p'; /TOOLS/python3 -c "import numpy,scipy,mpmath,sympy,sys;print(sys.version,numpy.__version__,scipy.__version__,mpmath.__version__,sympy.__version__)"; python3 -c "import numpy,scipy,mpmath;print(numpy.__version__)"
````

### TOOL RESULT  2027-01-02T04:00:33

````
dl/gh2/sch_solution.md
64:This approach has been applied to the spin glass model in a field and at finite temperature in several papers
135:An important property of the triplets distribution is that, at any distance $|x_{1}-x_{2}|$, there is a finite probability of having $J=0$, see for instance Table S1 in the Supplementary Information.
165:two correlation lengths $\xi_{dis}$ and $\xi_{con}$ can be identified, respectively associated with the disconnected and connected functions.
183:Much as in ( 6 ) the function $\widehat{P}_{1}(u)$ is positive definite and model-dependent (at variance with $f_{dis}$ and $f_{con}$ that are universal). Given that, by definition, i) $P_{2}(x_{1},x_{2};u,u^{\prime},J)$ is normalized with respect to $(u,u
276:Analogously to the connected susceptibility $\chi_{2}$ we introduce the disconnected susceptibility as:
278:$\chi_{2}^{dis}\equiv\sum_{x_{2}}P^{dis}(x_{1},x_{2};0,0)\propto\\
283:Thus we have $\chi_{3}^{2}/\chi_{2}^{3}\propto t^{\nu(D-\theta)}$, while from Eqs. ( 20 ) and ( 10 ) we find $\chi^{dis}_{2}/\chi_{2}\propto t^{\nu\theta}$. If the previous scaling laws hold, the quantity
285:$\lambda\equiv-\xi^{-D}\frac{\chi^{dis}_{2}\,\chi_{3}^{2}}{\chi_{2}^{4}}$
292:Note that we put a minus sign in the definition of $\lambda$ to have a positive value at the critical point since $\chi_{2}^{dis}$ is negative .
308:From ( 22 ) it follows that $\chi_{3}^{2}/\chi_{2}^{3}\propto\xi^{D-\theta}$ must be replaced by $\chi_{3}^{2}/\chi_{2}^{3}\propto\xi^{6}$ and $\chi^{dis}_{2}/\chi_{2}\propto\xi^{\theta}$ must be replaced by $\chi^{dis}_{2}/\chi_{2}\propto\xi^{2}$ for $D>8
342:$\chi_{2}\propto\xi^{\rho-1}\,,\ \chi_{2}^{dis}\propto\xi^{2(\rho-1)-\overline{\eta}}\,,\ \chi_{q}\propto\xi^{\rho-2-\overline{\eta}+\frac{q}{2}(1+\overline{\eta})}.$
354:Note that $\overline{\eta}$ depends on $\epsilon$ while $\eta$ sticks to its mean-field value $\eta=0$ also for $\epsilon>0$ as usual for long-range interactions Fisher et al. (1972) . At finite temperature, it has been suggested that there is a correspond
373:Finally, because of the analogy with percolation, it is important to remark that it is possible to find clusters that are “disconnected” in the sense of percolation. By this, we mean that we can find clusters such that there is at least one couple of s
411:We have computed the susceptibilities up to one loop order in powers of $1/M$, following the prescriptions of the precedent section, using for $\chi_{2}$ and $\chi_{2}^{dis}$ the diagrams in Fig. 1 and for $\chi_{3}$ the diagrams in Fig. 2 . Diagrams invol
413:Figure 1 : Diagrams considered for the computation of the observables $\chi_{2}$ and $\chi_{2}^{dis}$ up to one-loop order. The diagram on the left gives the leading $\mathcal{O}(1/M)$ contribution, and the diagram on the right gives the first $\mathcal{O}
419:$\chi_{2}\propto\,m^{-2}\left(1+\frac{1}{(4\pi)^{D/2}}\frac{u}{2}\,I_{4}+\mathcal{O}\left(u^{2}\right)\right)\,,$
427:$\chi_{2}^{dis}\propto m^{-4}\left(1+\frac{u}{(4\pi)^{D/2}}\left(I_{4}-I_{2}\right)+\mathcal{O}\left(u^{2}\right)\right)\,,$
492:$Q(\lambda)\equiv\frac{\partial\ln\chi_{2}}{\partial\ln m^{2}}\Bigg|_{g\ \text{fixed}}\,,\ \ \ Q^{dis}(\lambda)\equiv\frac{\partial\ln\chi_{2}^{dis}}{\partial\ln m^{2}}\Bigg|_{g\ \text{fixed}}\,.$
497:The scaling laws $\chi_{2}\propto m^{\eta-2}$, $\chi_{2}^{dis}\propto m^{\overline{\eta}-4}$ for $m\rightarrow 0$ imply that $\eta$ and $\overline{\eta}$ are related to the effective exponents functions evaluated at the critical point $m=0$ (i.e. $\lambda=
523:One could wonder if the results that we obtained are valid also for $T>0$. Following common folklore, if the exponent $\theta$ is positive, the temperature should be an irrelevant parameter and the critical line at $T>0$ should be controlled by the $T=0$ F
530:In order to extract the other exponents, we note that Eqs. ( 19 ) should remain valid for $T>0$ as well. Thus, a finite-temperature cubic connected function such as those measured in Fernandez
[... 451 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:00:39

````
command:
cd /WORK; grep -n "T b\|xi_T\|T^{-1\|window\|irrelevan" dl/gh2/sch_solution.md | cut -c1-500 | head -20; echo; python3 -I - <<'E'
import json
d=json.load(open('dl/gh2/i18661.json'))
b=d if isinstance(d,str) else (d.get('body') or str(d)) if isinstance(d,dict) else str(d)
print(b[:5000])
d=json.load(open('dl/gh2/i6108.json')); print(type(d), list(d)[:5] if isinstance(d,dict) else len(d))
E
ls -la dl/thesis2 | head; python3 -I - <<'E'
import json
d=json.load(open('/WORK/dl/thesis2/c6108.json'))
for c in d: print(c['user']['login'],c['created_at'],c['body'][:3000]); print('--')
E
````

### TOOL RESULT  2027-01-02T04:00:39

````
9:We consider the short-range Edwards–Anderson Ising spin glass in a uniform field. Write $G^*$ for the Gaussian fixed point of the finite-temperature replicon theory and $Z^*$ for the candidate non-Gaussian fixed point of the $T=0$ Bethe $M$-layer expansion. The problem assumes a continuous finite-temperature dAT line and local irrelevance of temperature at $Z^*$.
18:**Near zero temperature.** Local irrelevance describes trajectories already close to $Z^*$. Whether the $M=1$ lattice transition at $(0,H_c)$ flows there is an additional physical question. If it does, and the critical trajectory varies continuously into a region attracted to $Z^*$, a segment with small positive $T$ flows there as well. Section 4.3 gives the resulting boundary argument, with the assumptions needed to translate it into field intervals. It allows more than one boundary or an in
353:3. Both fixed points are attracting on the relevant part of the **critical surface**, with continuous dependence of the critical initial data and finite-scale RG flow on $s$, including from $T>0$ at the cold endpoint. This uses the stipulated local irrelevance of temperature at $Z^*$ and presumes no further untuned instability along the line.
378:At $T=0$ the growing loop parameter is $u=g m^{D-8}$ with $g\propto1/M$. Setting $u$ of order one suggests a Ginzburg length $\xi_G^{(8)}\sim M^{1/(8-D)}$. Independently, the cluster scaling in [Angelini et al., Eqs. (14)–(17)](https://arxiv.org/pdf/2502.21089#page=4) involves $\Delta E\,\xi^\theta$. If one uses the thermal window $\Delta E\sim T$ as a cutoff for that **excitation-energy** scaling, it gives a length $\xi_T\sim T^{-1/\theta}$. Equating the two scales yields the heuristic es
382:Replacing an excitation-energy argument by a temperature window is an extra hypothesis. It is distinct from the RG temperature scaling field near $Z^*$, which would vary as $T b^{y_T}$ with $y_T<0$ under coarse graining by $b$. The latter decreases with $b$, whereas the window variable $T b^\theta$ grows. Local temperature irrelevance alone therefore does not derive this crossover estimate.
401:At positive temperature write $\beta=1/T$, $m=\tanh(\beta h_{\rm tot})$, $m_k=\mathbb E[m^k]$. We estimate the total-field density $P_1(0)$ in a window of half-width $\max(0.02,0.25/\sqrt z)$, and form the Sherrington–Kirkpatrick (SK) proxies
429:At the lowest tabulated temperatures for $z=3,14,16$, the ratios $w_1^{\rm SK}/[(16/15)P_1(0)/T^2]$ are $1.0117,0.9896,0.9988$ and $w_2^{\rm SK}/w_1^{\rm SK}$ are $0.4965,0.5081,0.5007$. These are consistent with the predicted ratio $1/2$ over the sampled range. The fixed density window and finite populations limit the inference as $T\to0$.
437:- **The physical endpoints.** At low field the Gaussian assignment is perturbative. At high field, even assuming local temperature irrelevance, attraction of the $M=1$ critical endpoint to $Z^*$ and continuity into its basin from $T>0$ require physical input. Identifying the temperature eigenvalue specifically with $-\theta$ would require a finite-temperature analysis.

### Problem

[PC-4481](https://openrsi.foundation/openrsi-physics/commons/p/PC-004481/) · Irrelevance of temperature and zero-temperature fixed-point control of the finite-temperature spin-glass transition in a field below D = 8

### Result

At nonzero temperature, 144/T² times the disorder-averaged product of the four pair probabilities, minus the product of two normalized one-site averages, recovers the zero-temperature disconnected excitation-field density in a controlled low-temperature limit. With bimodal bonds and independent Gaussian fields the per-pair bias is O((1+N)T) on a finite graph of N spins. For Gaussian bonds and uniform positive field I give a local-probe version with explicit smoothing error relative to the smoothed measure.

### Which open part does this address?

A finite-temperature estimator for the disconnected sector and a direct conditional test of the barred exponent.

### E
[... 10411 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:01:05

````
command:
P=/PAPERS; sed -n '409,515p' $P/2502.21089.txt | cut -c1-900; grep -n "sum of four\|u_{i}\|FT\[" $P/2502.21089.txt | head; cat /WORK/runs/m.log | head -30
````

### TOOL RESULT  2027-01-02T04:01:05

````
### 2.2 Critical Exponents below $D_{\text{uc}}=8$

We have computed the susceptibilities up to one loop order in powers of $1/M$, following the prescriptions of the precedent section, using for $\chi_{2}$ and $\chi_{2}^{dis}$ the diagrams in Fig. 1 and for $\chi_{3}$ the diagrams in Fig. 2 . Diagrams involving tadpoles can be shown to be irrelevant with the help of the condition given by ( 8 ), see section C.1. in the SI Appendix.

Figure 1 : Diagrams considered for the computation of the observables $\chi_{2}$ and $\chi_{2}^{dis}$ up to one-loop order. The diagram on the left gives the leading $\mathcal{O}(1/M)$ contribution, and the diagram on the right gives the first $\mathcal{O}(1/M^{2})$ correction.

Figure 2 : Diagrams considered for the computation of the observable $\chi_{3}$ up to one-loop order. From left to right the diagrams give contributions of order $\mathcal{O}(1/M^{2})$, $\mathcal{O}(1/M^{3})$, $\mathcal{O}(1/M^{3})$.

The results, expressed in terms of $m\equiv\xi^{-1}$ , are:

$\chi_{2}\propto\,m^{-2}\left(1+\frac{1}{(4\pi)^{D/2}}\frac{u}{2}\,I_{4}+\mathcal{O}\left(u^{2}\right)\right)\,,$

(28)

$\chi_{3}\propto m^{-6}\left(1+\frac{u}{(4\pi)^{D/2}}\left(\frac{3}{2}I_{4}-I_{3}\right)+\mathcal{O}\left(u^{2}\right)\right)\,,$

(29)

$\chi_{2}^{dis}\propto m^{-4}\left(1+\frac{u}{(4\pi)^{D/2}}\left(I_{4}-I_{2}\right)+\mathcal{O}\left(u^{2}\right)\right)\,,$

(30)

where $u\equiv g\,m^{D-8}$ and $g$ is a $\mathcal{O}(1/M)$ quantity that depends on the microscopic details of the model, see the SI Appendix. As we will now see its actual value is irrelevant for the computation of the critical exponents leading to universal behavior.
5 5
5

The expansions in Eqs. ( 28 , 29 , 30 ) depend on a single microscopic $\mathcal{O}(1/M)$ parameter $u$. To be fair in the parenthesis there are other $\mathcal{O}(1/M)$ corrections that depend on additional model-dependent parameters. These corrections, however, can be safely neglected at the critical point $m\approx 0$ because they are sub-leading in $m$ with respect to $u\propto m^{D-8}$. .
We also have:

$I_{2}\equiv\int^{\infty}_{0}\int^{\infty}_{0}\,dL_{a}\,dL_{b}\frac{L_{a}^{2}L_{b}\,e^{-(L_{a}+L_{b})}}{(L_{a}+L_{b})^{D/2+1}}\,=\frac{1}{12}\Gamma\left(\frac{\epsilon}{2}\right)\,,$

(31)

$I_{3}\equiv\int^{\infty}_{0}\int^{\infty}_{0}\int^{\infty}_{0}dL_{a}\,dL_{b}\,dL_{c}\frac{L_{a}L_{b}+L_{c}L_{b}+L_{a}L_{c}}{(L_{a}+L_{b}+L_{c})^{D/2+1}}\,\times\\
e^{-(L_{a}+L_{b}+L_{c})}\,=\frac{1}{8}\Gamma\left(\frac{\epsilon}{2}\right)\,,$

(32)

$I_{4}\equiv\int^{\infty}_{0}\int^{\infty}_{0}dL_{a}\,dL_{b}\frac{L_{a}^{2}L_{b}^{2}e^{-(L_{a}+L_{b})}}{(L_{a}+L_{b})^{D/2+2}}=\frac{1}{30}\Gamma\left(\frac{\epsilon}{2}\right)\,,$

(33)

with $\epsilon\equiv 8-D$.
Inserting Eqs. ( 28 , 29 , 30 ) into the definition of the renormalized coupling constant, ( 21 ), we obtain at second order in $u$:

$\lambda=u-\frac{4}{15}\frac{u^{2}}{(4\pi)^{D/2}}\Gamma\left(4-\frac{D}{2}\right)+\mathcal{O}(u^{3})\,.$

(34)

According to the scaling laws, $\lambda$ has a finite value $\lambda_{c}$ at the critical point for $D<8$, but we cannot easily read that value from the above series because $u$ instead diverges at the critical point $m=0$, according to its definition $u\equiv g\,m^{D-8}$. Therefore it is convenient to transform the series in powers of $u$ into series in powers of $\lambda$. To determine the critical value of $\lambda$ we follow ref. Parisi (1988) , Chap. 8, and introduce the $\beta$ function as:

$\beta\equiv m^{2}\frac{\partial}{\partial m^{2}}\Bigg|_{g\text{ fixed}}\lambda=\frac{1}{2}(D-8)u\frac{\partial}{\partial u}\Bigg|_{m^{2}\text{ fixed}}\lambda\,.$

(35)

From ( 34 ) and ( 35 ) we obtain the $\beta$ function in powers of $u$, and then, computing $u$ as a function of $\lambda$, inverting ( 34 ):

$u=\lambda+\frac{4}{15}\frac{\lambda^{2}}{(4\pi)^{D/2}}\Gamma\left(4-\frac{D}{2}\right)+\mathcal{O}(\lambda^{3})\,,$

(36)

we get to second order in $\lambda$:

$\beta(\lambda)=-\frac{\epsi
[... 6134 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:01:06

````
command:
P=/PAPERS; sed -n '900,943p' $P/2103.17080.txt | cut -c1-900; grep -n "J=0\|lambda^{L}\|lambda^{\|a L\|L^{2}" $P/2502.21089.txt | cut -c1-400| tail -40
````

### TOOL RESULT  2027-01-02T04:01:06

````
$\displaystyle m_{a}=$
$\displaystyle 1-C_{1}(a)\left[\frac{Te^{-H^{2}/2}}{\sqrt{2\pi}}-\left(\frac{Te^{-H^{2}/2}}{\sqrt{2\pi}}\right)^{2}(H^{2}-1)+\left(\frac{Te^{-H^{2}/2}}{\sqrt{2\pi}}\right)^{3}\frac{3H^{4}-10H^{2}+5}{2}\right]+$

$\displaystyle-C_{2}(a)\frac{T^{3}e^{-H^{2}/2}}{2\sqrt{2\pi}}(H^{2}-1)\;,$

(38)

with $C_{1}(a)\equiv\int^{\infty}_{-\infty}(1-\tanh^{a}(x))dx$ and $C_{2}(a)\equiv\int^{\infty}_{-\infty}x^{2}(1-\tanh^{a}(x))dx$, whose numerical values are $C_{1}(2)=2$, $C_{1}(4)=8/3$, $C_{1}(6)=46/15$, $C_{2}(2)=\pi^{2}/6$, $C_{2}(4)=2(3+\pi^{2})/9$, $C_{2}(6)=4/3+23\,\pi^{2}/90$.

Substituting expression ( 38 ) in the coefficients defined in Eq. ( 36 ) we find $b_{1}=O(T^{6})$, $b_{2}=O(T^{6})$, $b_{3}=O(T^{4})$ and $b_{4}=O(T^{2})$, implying that in the $T=0$ limit the dominating term for the response function is the one coming from the replicon, as for $T\neq 0$, that has a behaviour $\lambda_{R}^{\Sigma(\vec{L})}$.
This result is different from what we computed directly at $T=0$ and finite $z$.

One may attempt to improve this result, obtained in the $z\to\infty$ limit, by using the actual values of the magnetization moments computed at finite $z$ in the Bethe solution. This would represent the simplest idea to go beyond the $z=\infty$ result.
However, we find that the coefficients entering the expansions up to the second order in $T$ of the magnetization moments,

$\displaystyle m_{2}$
$\displaystyle=$
$\displaystyle 1+m_{2}^{(1)}T+m_{2}^{(2)}T^{2}+O(T^{3})\;,$

(39)

$\displaystyle m_{4}$
$\displaystyle=$
$\displaystyle 1+m_{4}^{(1)}T+m_{4}^{(2)}T^{2}+O(T^{3})\;,$

(40)

$\displaystyle m_{6}$
$\displaystyle=$
$\displaystyle 1+m_{6}^{(1)}T+m_{6}^{(2)}T^{2}+O(T^{3})\;,$

(41)

do satisfy the following relations

$\frac{m_{4}^{(1)}}{m_{2}^{(1)}}=\frac{m_{4}^{(2)}}{m_{2}^{(2)}}=\frac{4}{3}\qquad\frac{m_{6}^{(1)}}{m_{2}^{(1)}}=\frac{m_{6}^{(2)}}{m_{2}^{(2)}}=\frac{23}{15}\;,$

(42)

independently on the distribution of the cavity fields. This implies that using the non-Gaussian cavity fields obtained at finite $z$ would not change the result obtained in the $z\to\infty$ limit, that is using Gaussian fields. This is true up to second order in $T$, and this is enough as the leading term $b_{4}$ is of that order of magnitude. We checked this result numerically for a BL with a finite and small value for $z$.

The results of this Section prove that computing the leading term of the correlation at $T>0$, where the only critical eigenvalue is the replicon, inevitably produces a wrong result in the $T\to 0$ limit, where the degeneracy among different eigenvalue plays an important role. This is true both in the fully connected model ($z\to\infty$) and also for $z$ finite within the Bethe solution.
The only way to perform the right computation is by working directly at $T=0$ as we have done in the present work.
135:An important property of the triplets distribution is that, at any distance $|x_{1}-x_{2}|$, there is a finite probability of having $J=0$, see for instance Table S1 in the Supplementary Information.
136:Therefore we can define two additional distributions $P^{dis}(x_{1},x_{2};u,u^{\prime})$ and $P^{con}(x_{1},x_{2};u,u^{\prime},J)$, that take into account triplets with respectively $J=0$ and $|J|>0$:
143:where $P^{con}(x_{1},x_{2},u,u^{\prime},J)$ is regular at $J=0$. Note that triplets with strictly vanishing $J$ are also present in the RFIM, whose critical behavior is described by a zero temperature fixed point.
177:The scaling function $f_{\xi}$ is such that $\xi_{con}$ is finite unless both $t$ and $J$ vanish and $\xi_{con}\propto t^{-\nu}$ for $J=0$ and $\xi_{con}\propto|J|^{-1/\theta}$ for $t=0$.
180:The scaling variable $\jmath$ in $f_{con}(\varrho,\jmath)$ and $f_{\xi}(\jmath)$ defines the lines of approach of the point $(t=0,J=0)$ and goes from $\jmath=0$, corresponding to $J=0$, to $\jmath=\infty$ corresponding to the line $t=0$.
466:$u=\lambda+\frac{4}{15}\frac{\lambda^{2}}{(4\pi)^{D/2}}\Gamma\left
[... 211 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:01:54

````
command:
cd /WORK; mkdir -p out/src out/runs
cat > notes.md <<'E'
# Notes (session started 2027-01-02 03:54 UTC)
ROUTE D (new, exact, replaces A5/B): two-spin marginal at T: weights exp[(u s + u' s' + J s s')/T], J=J_ij(T) thermal effective coupling,
independent of local fields at i,j. c=<ss'>-<s><s'>.
L1: int int du du' c^q = a_q T^2 sgn(J)^q F_q(2|J|/T), a_q=int sech^{2q}, F_q(a)=1/2 int [sinh a/(cosh a+cosh z)]^q dz,
  F_1=a, F_{q+1}=coth a F_q - F_q'/q, F_q=a-H_{q-1}+exp small. (F_2=a coth a-1)
T1: any finite graph: K_q/(2 a_q T) = E|J0| - (T/2)H_{q-1} P(J0!=0) + o(T). E|J(T)|=E|J0|+O(T^2).
  P(J0!=0) = minus integral of P^dis (exact), E|J0| ~ chi_2. So rel. correction ~ T r^{theta}, theta=2+eta-etabar. y_T=+theta.
T2 (basin): W=E c^2/a_2-E c^4/a_4 <= E c^2/a_2 (trivial), W/T^2 -> disconnected mass, Ec^2/T -> connected. ratio <= 12/(5T). Needs r^theta growth: contradiction.
T3: W = finite-T function that tends to P^dis. chi_3/T -> P_3.
CAUTION: rho=E c^4/E c^2 -> const<1 alone does NOT prove relevance (amplitude dressing of end spins, as in RFIM droplets). Only the growth r^theta does.
RFIM: q=1, H_0=0, K_1=4T E J(T) exactly, no linear term.
phi = nu*theta = 1+O(eps^2).
E
cat > probe/t1.py <<'E'
import numpy as np, math
rng=np.random.default_rng(1)
def aq(q): return math.sqrt(math.pi)*math.gamma(q)/math.gamma(q+.5)
def Fq(q,a):
    z=np.linspace(-60-a,60+a,40001); s=np.sinh(a)/(np.cosh(a)+np.cosh(z)); return .5*np.sum(s**q)*(z[1]-z[0])
def closed(a):
    C=1/math.tanh(a); return [a,a*C-1,1.5*a*C*C-1.5*C-.5*a,2.5*a*C**3-2.5*C*C-1.5*a*C+2/3]
for a in (.7,2.,9.): print(a,[Fq(q,a) for q in (1,2,3,4)],closed(a))
T=.5;J=.37
x=np.arange(-12,12,.03)
for J in (.37,-.8):
  u,v=np.meshgrid(x,x)
  e=[np.exp((u*s+v*t+J*s*t)/T-(abs(u)+abs(v))/T) for s in(1,-1) for t in(1,-1)]
  Z=sum(e);c=4*(e[0]*e[3]-e[1]*e[2])/Z**2
  for q in(1,2,3,4): print(q,(c**q).sum()*.03**2, aq(q)*T*T*np.sign(J)**q*Fq(q,2*abs(J)/T))
E
/usr/bin/env python3 -I probe/t1.py
````

### TOOL RESULT  2027-01-02T04:01:54

````
0.7 [np.float64(0.699999999999311), np.float64(0.15823514506168482), np.float64(0.04272894184549147), np.float64(0.012343622713047656)] [0.7, 0.15823514506184022, 0.042728941845532664, 0.012343622713057667]
2.0 [np.float64(2.000000000002215), np.float64(1.0746294414562862), np.float64(0.6720934084236354), np.float64(0.445534349465458)] [2.0, 1.0746294414550963, 0.6720934084228913, 0.44553434946496584]
9.0 [np.float64(9.000000000002194), np.float64(8.00000027414159), np.float64(7.500000776730819), np.float64(7.166668159206514)] [9.0, 8.000000274139639, 7.500000776728992, 7.166668159204764]
1 0.7400000000000316 0.7399999999995239
2 0.21392218765285353 0.21392218765270668
3 0.087431770528871 0.087431770528811
4 0.04076159200981881 0.04076159200979084
1 -1.6000000000000683 -1.6000000000005883
2 0.7368838882998976 0.7368838883001371
3 -0.4605373893862237 -0.4605373893863735
4 0.3232393010545975 0.3232393010547028
````

### TOOL CALL Bash  2027-01-02T04:02:57

````
command:
cd /WORK; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the five claims. Run: python3 -I verify.py  (numpy only, a few minutes on one core).
Claims 1 to 5 are proved in proof.md. This program tests them on independent instances:
full enumeration of small graphs with loops, a transfer calculation on long chains, and exact fractions.
Every claim has at least one negative control, which must fail."""
import math
import sys
from fractions import Fraction as Fr
from itertools import product

import numpy as np

RESULTS = {}


def check(n, name, ok, info=""):
    RESULTS.setdefault(n, []).append(bool(ok))
    print(f"   [{'ok' if ok else 'BAD'}] {name} {info}")


def claim(n, text):
    good = all(RESULTS[n])
    print(f"CLAIM {n}: {'PASS' if good else 'FAIL'}  {text}\n")
    return good


# ---------------------------------------------------------------- closed forms
def a_(q):                      # integral of sech^{2q}
    return math.sqrt(math.pi) * math.gamma(q) / math.gamma(q + 0.5)


def H_(n):                      # harmonic number
    return sum(1.0 / k for k in range(1, n + 1))


def F_closed(q, a):
    """F_q(a) from the recursion F_{q+1} = coth(a) F_q - F_q'/q, F_1 = a (q = 1..4)."""
    a = np.asarray(a, float)
    small = a < 0.3
    b = np.where(small, 1.0, a)
    C = 1 / np.tanh(b)
    val = {1: b, 2: b * C - 1, 3: 1.5 * b * C**2 - 1.5 * C - 0.5 * b,
           4: 2.5 * b * C**3 - 2.5 * C**2 - 1.5 * b * C + 2.0 / 3}[q]
    if q == 1:
        return a
    if np.any(small):           # cancellations at small a: direct quadrature, tabulated in a
        out = np.array(val)
        out[small] = F_quad(q, a[small])
        return out
    return val


_z = np.linspace(-45, 45, 1801)
_ch = np.cosh(_z)


def F_quad(q, a):
    a = np.atleast_1d(np.asarray(a, float))
    out = np.empty(a.shape)
    for k in range(0, a.size, 2000):
        s = np.sinh(a[k:k + 2000])[:, None] / (np.cosh(a[k:k + 2000])[:, None] + _ch[None, :])
        out[k:k + 2000] = 0.5 * (s**q).sum(1) * (_z[1] - _z[0])
    return out


# ---------------------------------------------------------------- small graphs with loops
class Graph:
    """Moebius ladder on 8 sites (3-regular, many loops), bimodal couplings, Gaussian fields."""
    n = 8
    edges = [(k, (k + 1) % 8) for k in range(8)] + [(k, k + 4) for k in range(4)]
    S = np.array(list(product([1, -1], repeat=8)))

    def __init__(self, rng, samples, sd):
        self.K = rng.choice([-1.0, 1.0], size=(samples, len(self.edges)))
        self.h = rng.normal(0, sd, size=(samples, self.n))
        self.bond = np.array([[s[a] * s[b] for a, b in self.edges] for s in self.S], float).T

    def energy(self, drop=()):
        h = self.h.copy()
        h[:, list(drop)] = 0
        return -self.K @ self.bond - h @ self.S.T

    def triplet(self, T, i, j):
        """(v_i, v_j, J) of the two-site marginal without the local fields at i and j (T=0 allowed)."""
        E = self.energy((i, j))
        F = {}
        for a in (1, -1):
            for b in (1, -1):
                e = E[:, (self.S[:, i] == a) & (self.S[:, j] == b)]
                m = e.min(1)
                F[a, b] = m if T == 0 else m - T * np.log(np.exp(-(e - m[:, None]) / T).sum(1))
        pp, pm, mp, mm = F[1, 1], F[1, -1], F[-1, 1], F[-1, -1]
        return -(pp + pm - mp - mm) / 4, -(pp - pm + mp - mm) / 4, -(pp - pm - mp + mm) / 4


def claim1():
    print("Claim 1. Exact identity for probe-field integrated connected moments.")
    rng = np.random.default_rng(101)
    g = Graph(rng, 4, 1.0)
    worst = 0.0
    for T in (0.3, 0.8, 2.0):
        for i, j in ((0, 1), (0, 2), (0, 3)):
            _, _, J = g.triplet(T, i, j)
            # direct: full enumeration of all 256 states at every pair of probe fields
            step, lim = 0.12 * T, 6 + 14 * T
            x = np.arange(-lim, lim, step)
            E = g.energy()
            si, sj = g.S[:, i], g.S[:, j]
            for k in range(4):
                w = np.exp(-(E[k] - E[k].min()) / T)
                W = {(a, b): w[(si == a) & (sj == b)].sum() for a in (1, -1) for b in (1, -1)}
                X, Y = np.meshgrid(x, x, indexing="ij")
                p = {ab: W[ab] * np.exp((ab[0] * X + ab[1] * Y - abs(X) - abs(Y)) / T) for ab in W}
                Z = sum(p.values())
                mi = sum(ab[0] * p[ab] for ab in p) / Z
                mj = sum(ab[1] * p[ab] for ab in p) / Z
                c = sum(ab[0] * ab[1] * p[ab] for ab in p) / Z - mi * mj
                for q in (1, 2, 3, 4):
                    lhs = (c**q).sum() * step**2
                    rhs = a_(q) * T * T * np.sign(J[k])**q * F_closed(q, np.array([2 * abs(J[k]) / T]))[0]
                    worst = max(worst, abs(lhs - rhs) / (T * T))
    check(1, "int int c^q = a_q T^2 sgn(J)^q F_q(2|J|/T), q=1..4, T=0.3, 0.8, 2.0", worst < 1e-6, f"worst error/T^2 {worst:.1e}")
    a = np.array([0.5, 1.0, 3.0, 8.0, 20.0])
    dev = max(np.max(abs(F_closed(q, a) - F_quad(q, a))) for q in (1, 2, 3, 4))
    check(1, "closed forms from the recursion agree with quadrature", dev < 1e-9, f"{dev:.1e}")
    lim = max(abs(F_closed(q, np.array([20.0]))[0] - (20 - H_(q - 1))) for q in (1, 2, 3, 4))
    bad = max(abs(F_closed(q, np.array([20.0]))[0] - (20 - H_(q))) for q in (1, 2, 3, 4))
    check(1, "F_q(a) - a -> -H_{q-1}", lim < 1e-9, f"{lim:.1e}")
    check(1, "negative control: -H_q instead of -H_{q-1} fails", bad > 0.1)
    return claim(1, "exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)")


def claim2():
    print("Claim 2. First order in T on a finite graph with loops (8 sites, 6000 disorder samples).")
    rng = np.random.default_rng(202)
    g = Graph(rng, 6000, 1.0)
    for i, j in ((0, 2), (0, 3)):
        _, _, J0 = g.triplet(0, i, j)
        J0 = np.where(abs(J0) < 1e-12, 0, J0)
        M1, M0 = abs(J0).mean(), (J0 != 0).mean()
        rows, shift = [], []
        for T in (0.04, 0.02, 0.01, 0.005):
            _, _, J = g.triplet(T, i, j)
            shift.append((abs(J).mean() - M1) / T)
            rows.append([(0.5 * T * F_closed(q, 2 * abs(J) / T).mean() - M1) / (-0.5 * T * M0) for q in (2, 3, 4)])
        err = [max(abs(r[k] - H_(k + 1)) for k in range(3)) for r in rows]
        check(2, f"pair {i, j}: slopes/(-M0/2) -> H_1, H_2, H_3 = 1, 1.5, 1.8333",
              err[-1] < 0.03 and err[-1] < err[0], f"got {np.round(rows[-1], 4)} at T=0.005, errors by T {np.round(err, 4)}")
        check(2, f"pair {i, j}: E|J(T)| has no linear term", abs(shift[-1]) < 0.01 and abs(shift[-1]) < abs(shift[0]),
              f"(E|J(T)|-E|J0|)/T = {np.array2string(np.array(shift), precision=5)}")
        check(2, f"pair {i, j}: negative control, H_q in place of H_(q-1) fails",
              max(abs(rows[-1][k] - H_(k + 2)) for k in range(3)) > 0.1)
    return claim(2, "first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)")


# ---------------------------------------------------------------- long chains (tree level)
class Chain:
    """Law of (|J|, v) along a chain with couplings +-1 and Gaussian fields, by a deterministic grid recursion.
    Linear deposition keeps the mean of |J| exactly."""

    def __init__(self, T, sd=1.0, nj=420, nu=121):
        self.T = T
        self.J = np.concatenate([[0.0], np.geomspace(1e-9, 1.0, nj)])
        self.u = np.linspace(-1, 1, nu)
        g = np.linspace(-1 - 5.5 * sd, 1 + 5.5 * sd, 521)
        P = np.exp(-(g[None, :] - self.u[:, None])**2 / (2 * sd * sd))
        self.P = P / P.sum(1, keepdims=True)
        J, G = self.J[:, None], g[None, :]
        # decimate a spin with couplings J (left), 1 (right) and total field G
        def f(x):
            return abs(x) if T == 0 else T * np.logaddexp(x / T, -x / T)
        A, B, C, D = f(J + 1 + G), f(-J - 1 + G), f(J - 1 + G), f(-J + 1 + G)
        Jn = np.clip((A + B - C - D) / 4, 0, 1)
        Jn[Jn < 1e-13] = 0
        un = np.clip((A + D - B - C) / 4, -1, 1)
        k = np.clip(np.searchsorted(self.J, Jn, side="right") - 1, 0, nj - 1)
        self.wj = (Jn - self.J[k]) / (self.J[k + 1] - self.J[k])
        y = (un + 1) / 2 * (nu - 1)
        l = np.clip(y.astype(int), 0, nu - 2)
        self.wu, self.k, self.l, self.nu, self.nj = y - l, k, l, nu, nj
        self.f = np.zeros((nj + 1, nu))
        self.f[-1, (nu - 1) // 2] = 1.0

    def step(self):
        h = self.f @ self.P
        out = np.zeros((self.nj + 1) * self.nu)
        for dk, wk in ((0, 1 - self.wj), (1, self.wj)):
            for dl, wl in ((0, 1 - self.wu), (1, self.wu)):
                out += np.bincount(((self.k + dk) * self.nu + self.l + dl).ravel(), (h * wk * wl).ravel(), out.size)
        self.f = out.reshape(self.nj + 1, self.nu)

    def law(self):
        return self.J, self.f.sum(1)


def chain_data():
    Ls = (10, 20, 40, 60)
    data = {}
    for T in (0.0, 0.0025, 0.1, 0.2, 0.4):
        c = Chain(T)
        for L in range(2, 61):
            c.step()
            if L in Ls:
                J, p = c.law()
                if T == 0:
                    data[T, L] = ((p * J).sum(), p[1:].sum())
                else:
                    data[T, L] = tuple((p * F_closed(q, 2 * J / T)).sum() for q in (1, 2, 4))
    return Ls, data


def claim3(Ls, data):
    print("Claim 3. Temperature eigenvalue y_T = +theta = 2 + eta - etabar = 2 - eps/4 + O(eps^2).")
    # exact coefficients of Gamma(eps/2) in the one-loop integrals, by Beta functions
    fac = math.factorial
    I2 = Fr(fac(2) * fac(1), fac(4))
    I3 = 3 * Fr(1, fac(4))
    I4 = Fr(fac(2) * fac(2), fac(5))
    check(3, "I2, I3, I4 = 1/12, 1/8, 1/30 (times Gamma(eps/2))", (I2, I3, I4) == (Fr(1, 12), Fr(1, 8), Fr(1, 30)))
    c2, c3, cd = I4 / 2, Fr(3, 2) * I4 - I3, I4 - I2
    b = cd + 2 * c3 - 4 * c2                    # lambda = u + b Gamma u^2
    lam = -1 / (2 * b)                          # lambda_c/(4 pi)^4 = lam * eps, from beta = -(eps/2)(lambda - b Gamma lambda^2...)
    check(3, "lambda_c = (15/8)(4 pi)^4 eps", b == Fr(-4, 15) and lam == Fr(15, 8), f"b={b}, lambda_c={lam}")
    # d ln(1 + c Gamma(eps/2) u)/d ln m^2 = -c * lambda_c/(4 pi)^4, since u ~ (m^2)^(-eps/2)
    eta, etabar = 2 * (-c2 * lam), 2 * (-cd * lam)
    theta1 = eta - etabar
    check(3, "eta = -eps/16, etabar = 3 eps/16, theta = 2 - eps/4", (eta, etabar, theta1) == (Fr(-1, 16), Fr(3, 16), Fr(-1, 4)),
          f"{eta}, {etabar}, {theta1}")
    nu1 = Fr(1, 16)
    check(3, "crossover exponent nu*theta = 1 + 0*eps", 2 * nu1 + theta1 / 2 == 0)
    # tree level, theta = 2, length r ~ L^(1/2): M0/M1 grows linearly in L
    B = [data[0.0, L][1] / data[0.0, L][0] for L in Ls]
    loc = math.log(B[3] / B[2]) / math.log(Ls[3] / Ls[2])
    check(3, "tree level: M0/M1 ~ L = r^2 at T=0", abs(loc - 1) < 0.06, f"M0/M1 = {np.round(B, 3)} at L={Ls}, local exponent in L {loc:.3f}")
    # slope of ln(K4/K2) in T from the finite-T chain compared with the exact law -(5/12) M0/M1
    T = 0.0025
    sl = [(1 - data[T, L][2] / data[T, L][1]) / T for L in Ls]
    rel = [s / (5 / 12 * b_) for s, b_ in zip(sl, B)]
    check(3, "chain at T=0.0025: slope of 1-rho equals (5/12) M0/M1 and grows with L", max(abs(r - 1) for r in rel) < 0.12,
          f"ratio {np.round(rel, 3)}")
    check(3, "negative control: y_T = -theta would need a slope decreasing with L", sl[3] > 4 * sl[0], f"slopes {np.round(sl, 2)}")
    return claim(3, "exponent arithmetic exact, growth of the thermal slope seen at tree level (the general statement is Theorem 2)")


def claim4(Ls, data):
    print("Claim 4. The two sectors of the fixed point cannot coexist beyond r ~ T^(-1/theta) at T > 0.")
    rng = np.random.default_rng(404)
    g = Graph(rng, 3000, 1.0)
    worst = 0.0
    for T in (0.02, 0.1, 0.5, 2.0):
        E = g.energy()
        w = np.exp(-(E - E.min(1)[:, None]) / T)
        w /= w.sum(1)[:, None]
        m = w @ g.S
        for j in (1, 2, 3, 4):
            c = w @ (g.S[:, 0] * g.S[:, j]) - m[:, 0] * m[:, j]
            e2, e4 = (c**2).mean() / a_(2), (c**4).mean() / a_(4)
            m0, m1 = 12 / 5 * (e2 - e4) / T**2, e2 / T
            worst = max(worst, m0 / m1 * 5 * T / 12)
    check(4, "M0hat/M1hat <= 12/(5T) for plain disorder averages on the graph", worst <= 1, f"largest ratio/bound {worst:.3f}")
    for T in (0.1, 0.2, 0.4):
        r = []
        for L in Ls:
            _, f2, f4 = data[T, L]
            r.append((6 / 5 * (f2 - f4)) / (T / 2 * f2))
        b0 = [data[0.0, L][1] / data[0.0, L][0] for L in Ls]
        check(4, f"chain T={T}: M0hat/M1hat below 12/(5T)={12 / 5 / T:.1f}", max(r) <= 12 / 5 / T,
              f"T>0: {np.round(r, 2)}, T=0 law: {np.round(b0, 2)}")
    b60 = data[0.0, 60][1] / data[0.0, 60][0]
    check(4, "negative control: the T=0 ratio at L=60 violates the bound for T=0.4", b60 > 12 / 5 / 0.4, f"{b60:.1f} > 6.0")
    return claim(4, "inequality tested on graphs and chains (the exclusion itself is Theorem 3)")


def claim5():
    print("Claim 5. Finite-temperature functions that recover the connected and the disconnected sector.")
    rng = np.random.default_rng(505)
    sd = 1.0
    g = Graph(rng, 60, sd)
    dens = lambda x: np.exp(-x * x / (2 * sd * sd)) / (sd * math.sqrt(2 * math.pi))
    i, j = 0, 2
    vi0, vj0, J0 = g.triplet(0, i, j)
    J0 = np.where(abs(J0) < 1e-12, 0, J0)
    t = (np.arange(4000) + 0.5) / 4000 * 2 - 1
    P2 = np.mean([0 if J == 0 else abs(J) * np.mean(dens(-np.sign(J) * abs(J) * t - a) * dens(abs(J) * t - b)) * 2
                  for a, b, J in zip(vi0, vj0, J0)])
    N0 = np.mean([0 if J == 0 else dens(-J - a) * dens(abs(J) - b) + dens(J - a) * dens(-abs(J) - b)
                  for a, b, J in zip(vi0, vj0, J0)])
    errs = []
    for T in (0.08, 0.04, 0.02):
        vi, vj, J = g.triplet(T, i, j)
        y = np.arange(-1.6, 1.6, 0.2 * T)
        U, V = np.meshgrid(y, y, indexing="ij")
        e2 = e4 = 0.0
        for a, b, JJ in zip(vi, vj, J):
            # c from the 2x2 weights, Gaussian average over the local fields u = H_i + v_i, u' = H_j + v_j
            E = [(s * U + r * V + JJ * s * r) / T for s, r in ((1, 1), (-1, -1), (1, -1), (-1, 1))]
            top = np.maximum(np.maximum(E[0], E[1]), np.maximum(E[2], E[3]))
            p = [np.exp(x - top) for x in E]
            c = 4 * (p[0] * p[1] - p[2] * p[3]) / (p[0] + p[1] + p[2] + p[3])**2
            w = dens(U - a) * dens(V - b) * (0.2 * T)**2
            e2 += (c**2 * w).sum() / 60
            e4 += (c**4 * w).sum() / 60
        W = e2 / a_(2) - e4 / a_(4)
        errs.append((12 / 5 * W / T**2 / N0 - 1, e2 / a_(2) / T / P2 - 1))
    check(5, "(12/5) W/T^2 -> N0, the disconnected mass", abs(errs[-1][0]) < 0.06 and abs(errs[-1][0]) < abs(errs[0][0]),
          f"N0={N0:.5f}, relative errors at T=0.08, 0.04, 0.02: {np.round([e[0] for e in errs], 4)}")
    check(5, "E c^2/(a_2 T) -> P2(0), the connected function", abs(errs[-1][1]) < 0.06 and abs(errs[-1][1]) < abs(errs[0][1]),
          f"P2={P2:.5f}, relative errors {np.round([e[1] for e in errs], 4)}")
    check(5, "negative control: W/T (wrong power) does not converge to N0", abs(12 / 5 * W / T / N0 - 1) > 0.5)
    # three points: integrate over H_0 alone, full enumeration for everything else
    k = 3
    E = g.energy((0,))
    up, dn = g.S[:, 0] == 1, g.S[:, 0] == -1
    Eu, Ed = E[:, up], E[:, dn]
    v0 = (Ed.min(1) - Eu.min(1)) / 2
    su, sd_ = g.S[up][Eu.argmin(1)], g.S[dn][Ed.argmin(1)]
    both = (su[:, j] != sd_[:, j]) & (su[:, k] != sd_[:, k])
    P3 = np.mean(both * dens(-v0))
    e3 = []
    for T in (0.08, 0.04, 0.02):
        x = np.arange(-5, 5, 0.1 * T)
        tot = 0.0
        pu = np.exp(-(Eu - Eu.min(1)[:, None]) / T)
        pd = np.exp(-(Ed - Ed.min(1)[:, None]) / T)
        for s in range(60):
            zu, zd = pu[s].sum(), pd[s].sum()
            lo = (Ed[s].min() - Eu[s].min() + 2 * x) / T + math.log(zu / zd)
            pr = 1 / (1 + np.exp(-np.clip(lo, -700, 700)))
            def mean(f):
                return pr * (pu[s] @ f[up]) / zu + (1 - pr) * (pd[s] @ f[dn]) / zd
            s0, sj, sk = g.S[:, 0], g.S[:, j], g.S[:, k]
            m0, mj, mk = mean(s0), mean(sj), mean(sk)
            c = (mean(s0 * sj) - m0 * mj) * (mean(sj * sk) - mj * mk) * (mean(sk * s0) - mk * m0)
            tot += (c * dens(x)).sum() * 0.1 * T / 60
        e3.append(tot / (a_(3) * T) / P3 - 1)
    check(5, "E[c_ij c_jk c_ki]/(a_3 T) -> P3(0)", abs(e3[-1]) < 0.06 and abs(e3[-1]) < abs(e3[0]),
          f"P3={P3:.5f}, relative errors {np.round(e3, 4)}")
    return claim(5, "low-temperature limits of the replica observables (tested, proved in Theorems 1, 4 and 5)")


if __name__ == "__main__":
    ok = [claim1(), claim2()]
    Ls, data = chain_data()
    ok += [claim3(Ls, data), claim4(Ls, data), claim5()]
    print("ALL PASS" if all(ok) else "SOME CHECK FAILED")
    sys.exit(0 if all(ok) else 1)
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo rc; cat check_output.txt
````

### TOOL RESULT  2027-01-02T04:03:04

````
real	0m7.087s
user	0m6.950s
sys	0m0.132s
rc
Claim 1. Exact identity for probe-field integrated connected moments.
   [ok] int int c^q = a_q T^2 sgn(J)^q F_q(2|J|/T), q=1..4, T=0.3, 0.8, 2.0 worst error/T^2 4.4e-13
   [ok] closed forms from the recursion agree with quadrature 1.5e-11
   [ok] F_q(a) - a -> -H_{q-1} 0.0e+00
   [ok] negative control: -H_q instead of -H_{q-1} fails 
CLAIM 1: PASS  exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)

Claim 2. First order in T on a finite graph with loops (8 sites, 6000 disorder samples).
   [ok] pair (0, 2): slopes/(-M0/2) -> H_1, H_2, H_3 = 1, 1.5, 1.8333 got [1.0007 1.4993 1.8315] at T=0.005, errors by T [0.0181 0.0081 0.0041 0.0018]
   [ok] pair (0, 2): E|J(T)| has no linear term (E|J(T)|-E|J0|)/T = [-0.00546 -0.00295 -0.00167 -0.00096]
   [ok] pair (0, 2): negative control, H_q in place of H_(q-1) fails 
   [ok] pair (0, 3): slopes/(-M0/2) -> H_1, H_2, H_3 = 1, 1.5, 1.8333 got [1.0011 1.5001 1.8325] at T=0.005, errors by T [0.021  0.0089 0.003  0.0011]
   [ok] pair (0, 3): E|J(T)| has no linear term (E|J(T)|-E|J0|)/T = [-0.00601 -0.00324 -0.00184 -0.001  ]
   [ok] pair (0, 3): negative control, H_q in place of H_(q-1) fails 
CLAIM 2: PASS  first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)

Claim 3. Temperature eigenvalue y_T = +theta = 2 + eta - etabar = 2 - eps/4 + O(eps^2).
   [ok] I2, I3, I4 = 1/12, 1/8, 1/30 (times Gamma(eps/2)) 
   [ok] lambda_c = (15/8)(4 pi)^4 eps b=-4/15, lambda_c=15/8
   [ok] eta = -eps/16, etabar = 3 eps/16, theta = 2 - eps/4 -1/16, 3/16, -1/4
   [ok] crossover exponent nu*theta = 1 + 0*eps 
   [ok] tree level: M0/M1 ~ L = r^2 at T=0 M0/M1 = [ 6.357 12.39  24.641 37.35 ] at L=(10, 20, 40, 60), local exponent in L 1.026
   [ok] chain at T=0.0025: slope of 1-rho equals (5/12) M0/M1 and grows with L ratio [0.994 0.988 0.977 0.963]
   [ok] negative control: y_T = -theta would need a slope decreasing with L slopes [ 2.63  5.1  10.03 14.98]
CLAIM 3: PASS  exponent arithmetic exact, growth of the thermal slope seen at tree level (the general statement is Theorem 2)

Claim 4. The two sectors of the fixed point cannot coexist beyond r ~ T^(-1/theta) at T > 0.
   [ok] M0hat/M1hat <= 12/(5T) for plain disorder averages on the graph largest ratio/bound 0.900
   [ok] chain T=0.1: M0hat/M1hat below 12/(5T)=24.0 T>0: [ 6.2  10.59 16.38 19.67], T=0 law: [ 6.36 12.39 24.64 37.35]
   [ok] chain T=0.2: M0hat/M1hat below 12/(5T)=12.0 T>0: [ 5.94  8.85 11.14 11.76], T=0 law: [ 6.36 12.39 24.64 37.35]
   [ok] chain T=0.4: M0hat/M1hat below 12/(5T)=6.0 T>0: [5.03 5.83 5.99 6.  ], T=0 law: [ 6.36 12.39 24.64 37.35]
   [ok] negative control: the T=0 ratio at L=60 violates the bound for T=0.4 37.4 > 6.0
CLAIM 4: PASS  inequality tested on graphs and chains (the exclusion itself is Theorem 3)

Claim 5. Finite-temperature functions that recover the connected and the disconnected sector.
   [ok] (12/5) W/T^2 -> N0, the disconnected mass N0=0.09737, relative errors at T=0.08, 0.04, 0.02: [-0.0263 -0.0125 -0.0045]
   [ok] E c^2/(a_2 T) -> P2(0), the connected function P2=0.08468, relative errors [-0.0514 -0.0275 -0.0156]
   [ok] negative control: W/T (wrong power) does not converge to N0 
   [ok] E[c_ij c_jk c_ki]/(a_3 T) -> P3(0) P3=0.04499, relative errors [-0.0171 -0.0012 -0.0001]
CLAIM 5: PASS  low-temperature limits of the replica observables (tested, proved in Theorems 1, 4 and 5)

ALL PASS
````

## ASSISTANT  2027-01-02T04:04:05

The check program passes all five claims, including on graphs with loops. Next I'm repeating the prior-work search on this exact identity, then I'll write the proof.

### TOOL CALL Bash  2027-01-02T04:04:07

````
command:
cd /WORK; T=/TOOLS; (python3 -I $T/list_citing.py 2502.21089 --grep temperature,irrelevant,disconnected,zero-temperature,overlap | tail -25; echo ====; python3 -I $T/list_citing.py 2103.17080 --grep temperature,irrelevant,disconnected | tail -25; echo ===; python3 -I $T/list_citing.py 2602.03488 | tail -12) 2>&1 | cut -c1-260; python3 -I $T/list_issues.py PC-4481 | tail -4 | cut -c1-300
````

### TOOL CALL WebSearch  2027-01-02T04:04:08

````
query:
spin glass in a field zero-temperature fixed point temperature relevant or irrelevant M-layer Bethe lattice 8-epsilon finite temperature crossover

mode:
extended
````

### TOOL CALL WebSearch  2027-01-02T04:04:09

````
query:
low temperature expansion connected correlation functions spin glass effective coupling two-spin marginal "zero temperature" disconnected correlation linear in temperature moments of connected correlation tanh harmonic number

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T04:04:10

````
query:
doctoral thesis spin glass in a field zero temperature fixed point M-layer expansion finite temperature Palazzi OR Perrupato OR Angelini Sapienza

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T04:04:10

````
query:
github.io OR zenodo spin glass field zero-temperature fixed point temperature relevant perturbation replicon eigenvalue degeneracy T=0 crossover length T^(-1/theta)

mode:
standard
````

### TOOL RESULT  2027-01-02T04:05:05

````
== public issues that name 2502.21089: 7
  #12755 2026-12-29  [PC-2211] Solution: Quenched-constrained glasses: (1+s)-replica S_s reduction and conditional equivalence to Edwards-Anderson spin  type:solution,no-checker,accepted
  #9419 2026-12-26  [Challenge] PC-5697: Disputed upper-critical-dimension card has one-sided checker prejudging non-Gaussian d = 7 AT transition (d_u  type:challenge,challenge-partly-upheld
  #7540 2026-12-25  [PC-4480] Solution: Spin glass in a field, 6<D<8: conditional basin switching on the dAT line, with a two-loop T=0 M-layer expansi  type:solution,no-checker,accepted
  #7346 2026-12-25  [PC-2972] Partial result: Audited & extended 3D Gaussian EA overlap benchmarks (T/sigma>=0.680), exact checks, and 3D Migdal-Kadan  type:solution,no-checker,not-accepted
  #6108 2026-12-24  [PC-4481] Partial result: Temperature irrelevance (y_T = -2 + eps/4 + O(eps^2)), local ZTFP basin control, multi-replica chi_q sca  type:solution,no-checker,not-accepted
  #4798 2026-12-21  [PC-1549] Solution: Certified two-loop RG exhaustiveness, Borel-wedge/bifurcation enclosures, CHRSY19 unitarity/CCFS bounds, and 5  type:solution,no-checker,accepted
  #4306 2026-12-20  [PC-5698] Solution: Certified two-loop (6-d) and Bethe M-layer (8-d) comparison, scheme bounds, replicon identities, and 5D EA dat  type:solution,no-checker,accepted
== papers that cite 2502.21089 (INSPIRE only, the list can be incomplete, so add a web search for the title): 0, 0 with temperature/irrelevant/disconnected/zero-temperature/overlap
====
== public issues that name 2103.17080: 3
  #9419 2026-12-26  [Challenge] PC-5697: Disputed upper-critical-dimension card has one-sided checker prejudging non-Gaussian d = 7 AT transition (d_u  type:challenge,challenge-partly-upheld
  #7540 2026-12-25  [PC-4480] Solution: Spin glass in a field, 6<D<8: conditional basin switching on the dAT line, with a two-loop T=0 M-layer expansi  type:solution,no-checker,accepted
  #4798 2026-12-21  [PC-1549] Solution: Certified two-loop RG exhaustiveness, Borel-wedge/bifurcation enclosures, CHRSY19 unitarity/CCFS bounds, and 5  type:solution,no-checker,accepted
== papers that cite 2103.17080: 21, 3 with temperature/irrelevant/disconnected
  2026-08-03  Rich phase structure and multiple critical temperatures in a coupled Ising–Potts model  10.1080/01411594.2026.2736880
  2026-02-03  Long-range spin glass in a field at zero temperature  2602.03488
  2025-02-28  Critical exponents of the spin-glass transition in a field at zero temperature  2502.21089
===
== public issues that name 2602.03488: 2
  #9419 2026-12-26  [Challenge] PC-5697: Disputed upper-critical-dimension card has one-sided checker prejudging non-Gaussian d = 7 AT transition (d_u  type:challenge,challenge-partly-upheld
  #7540 2026-12-25  [PC-4480] Solution: Spin glass in a field, 6<D<8: conditional basin switching on the dAT line, with a two-loop T=0 M-layer expansi  type:solution,no-checker,accepted
== papers that cite 2602.03488: 3
  2026-12-27  Phase transitions in 1D spin glass models with power law interactions with and without a random field  2612.43423
  2026-01-27  Evidence of the de Almeida-Thouless transition in three-dimensional spin glasses.  2601.19192
  2025-02-28  Critical exponents of the spin-glass transition in a field at zero temperature  2502.21089
  [PC-4481] Partial result: Temperature irrelevance (y_T = -2 + eps/4 + O(eps^2)), local ZTFP basin control, multi-replica chi_q scaling dictionary, and 6D EA aud
  Result: (no Result field)

2 issue(s) name PC-4481
````

### TOOL RESULT  2027-01-02T04:05:11

````
Web search results for query: "low temperature expansion connected correlation functions spin glass effective coupling two-spin marginal "zero temperature" disconnected correlation linear in temperature moments of connected correlation tanh harmonic number"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/cond-mat/0005412"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1708.09581"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/cond-mat/0005412"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/cond-mat/9705215"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/cond-mat/9705215"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1708.09581v1"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/0909.2556"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0811.3574.pdf"},{"title":"Spatial correlation functions in 3-d Ising spin glasses","url":"https://arxiv.org/pdf/cond-mat/0408088"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/0909.02556.pdf"}]

The search didn't turn up the specific result you described (the effective two-spin coupling, the tanh and harmonic-number moments, or a linear-in-temperature disconnected correlation). The closest hits are below.

- **Bethe-lattice 1/M expansion (arXiv 1708.09581):** This paper builds a one-loop topological expansion around the Bethe solution and computes correlations connected over disorder. It also notes that the approach can handle zero temperature, where the Bethe model has a field-driven transition. Its main calculations are at T > 0 in the high-connectivity limit. This looks like the closest match to your query. The paper also extracts connected and thermally disconnected correlations from a four-spin function, which is relevant to your disconnected-correlation question.
- **Inverse Ising small-correlation expansion (arXiv 0811.3574):** This work expands couplings and fields in terms of magnetizations and connected correlations, with an integral over inverse temperature. It is tested on the Sherrington-Kirkpatrick model and may help with the effective-coupling side of your question.
- **Connected correlations in 3-d Ising spin glasses (arXiv cond-mat/0408088):** This paper contrasts droplet and mean-field pictures of how connected two-spin correlations behave at low temperature. It gives the droplet prediction of decay to zero and the mean-field prediction of nonzero long-range limits.

I did not find sources on the tanh or harmonic-number moment expansions. A follow-up search on the Bethe-lattice expansion's explicit formulas, or on low-temperature moments of the tanh coupling expansion, would be the next step.


````

### TOOL RESULT  2027-01-02T04:05:11

````
Web search results for query: "spin glass in a field zero-temperature fixed point temperature relevant or irrelevant M-layer Bethe lattice 8-epsilon finite temperature crossover"

Links: [{"title":"Critical exponents of the spin glass transition in a field at zero temperature","url":"https://arxiv.org/pdf/2502.21089"},{"title":"(PDF) The Bethe lattice spin glass revisited","url":"https://www.researchgate.net/publication/1822682_The_Bethe_lattice_spin_glass_revisited"},{"title":"Critical exponents of the spin-glass transition in a field at zero temperature","url":"https://www.pnas.org/doi/10.1073/pnas.2511882122"},{"title":"Ising spin glass at zero temperature on the Bethe lattice","url":"https://journals.aps.org/prb/abstract/10.1103/PhysRevB.37.7649"},{"title":"[2502.21089] Critical exponents of the spin glass transition in a field at zero temperature","url":"https://arxiv.org/abs/2502.21089"},{"title":"Unexpected Upper Critical Dimension for Spin Glass Models in a Field Predicted by the Loop Expansion around the Bethe Solution at Zero Temperature","url":"https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.128.075702"},{"title":"(PDF) Critical exponents of the spin glass transition in a field at zero temperature","url":"https://www.researchgate.net/publication/389510606_Critical_exponents_of_the_spin_glass_transition_in_a_field_at_zero_temperature"},{"title":"Critical exponents of the spin-glass transition in a field at zero temperature - PubMed","url":"https://pubmed.ncbi.nlm.nih.gov/40928874/"},{"title":"Unexpected upper critical dimension for spin glass models in a field predicted by the loop expansion around the Bethe solution at zero temperature","url":"https://arxiv.org/pdf/2103.17080"},{"title":"A numerical study of the overlap probability distribution and its sample-to-sample fluctuations in a mean-field model","url":"https://arxiv.org/pdf/1108.0759"}]

The search didn't turn up a direct answer to your finite-temperature crossover question. The results cover the zero-temperature fixed point, but none says whether it controls crossover at finite temperature.

- **Zero-temperature fixed point:** A 2025 paper reports an ε-expansion around D_uc = 8, built from the M-layer expansion with 1/M as the small parameter, and finds a new zero-temperature fixed point for the spin glass in a field in D < 8 (Computing analytically and numerically these non-standard diagrams at first order in the 1/M expansion, we construct an ε-expansion around the upper critical dimension D_uc=8, with ε=D_uc−D.). Its companion PRL states that the generalized Ginzburg criterion gives an upper critical dimension of at least 8, versus the classical finite-temperature replica result of 6 (the upper critical dimension below which mean-field theory fails is DU≥8, at variance with the classical result DU=6 yielded by finite-temperature replica field theory.).
- **Bethe lattice:** The Bethe lattice has a zero-temperature transition at a finite critical field (a zero-temperature transition occurs in the Bethe lattice for a finite value of the external field). The M-layer expansion is built around this solution, and when M goes to infinity all observables of the model converge to the Bethe lattice result.
- **Finite temperature:** A separate Bethe-lattice study finds that the transition line in the temperature–field plane behaves as H_c(T) ∝ (T − T_c)^{3/2} near zero-field T_c (the exponent is the same one found in the SK model). This describes the finite-T phase boundary but not the crossover from the T = 0 fixed point.

The sources don't say whether the T = 0 fixed point is relevant or irrelevant under finite-temperature perturbations, or what the crossover exponent is. Checking the full text of arXiv 2502.21089 (published in PNAS) would be the next step.


````

### TOOL RESULT  2027-01-02T04:05:11

````
Web search results for query: "doctoral thesis spin glass in a field zero temperature fixed point M-layer expansion finite temperature Palazzi OR Perrupato OR Angelini Sapienza"

Links: [{"title":"tesidottorato.depositolegale.it","url":"https://tesidottorato.depositolegale.it/handle/20.500.14242/352602"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2502.21089"},{"title":"meetings-archive.aps.org","url":"https://meetings-archive.aps.org/mar/2023/ll05/9"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.03488"},{"title":"SAVERIO PALAZZI","url":"https://phd.uniroma1.it/web/SAVERIO-PALAZZI_nT1943691_EN.aspx"},{"title":"Unexpected upper critical dimension for spin glass models in a field predicted by the loop expansion around the Bethe solution at zero temperature","url":"https://arxiv.org/pdf/2103.17080"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2207.06142"},{"title":"iris.cnr.it","url":"https://iris.cnr.it/handle/20.500.14243/554922"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2502.21089"},{"title":"Angelini Critical exponents 2025","url":"https://iris.uniroma1.it/retrieve/[id]/Angelini_Critical-exponents_2025.pdf"}]

The main match is Saverio Palazzi's Sapienza doctoral thesis, *The M-Layer Construction: A Diagrammatic Framework for Critical Behavior in Lattice Models*. The repository record lists Tommaso Rizzo, Maria Chiara Angelini, and Federico Ricci-Tersenghi as supervisors, and dates it December 2025. The thesis applies the method to the Edwards–Anderson spin glass in a magnetic field at zero temperature, and it claims a transition in a field below the upper critical dimension.

The closely related published work is Angelini, Palazzi, Parisi, and Rizzo's 2025 paper on the zero-temperature spin-glass transition in a field. It builds an ε-expansion around an upper critical dimension of 8, and finds a new zero-temperature fixed point for dimensions below 8. The classical finite-temperature replica approach gives 6 instead, as the generalized Ginzburg criterion reveals in a conference abstract by the same group.

Two other results from the search:
- A February 2026 arXiv preprint (2602.03488) by Angelini, Palazzi, Parisi, and Rizzo applies the same loop expansion to a one-dimensional long-range model, as a proxy for higher dimensions.
- "Perrupato" most likely refers to Gianmarco Perrupato, whose 2022 paper on Ising spin glasses on random graphs at zero temperature uses the M-layer expansion to estimate an upper critical dimension of at least 8. That is a separate paper, not a thesis.

I did not open the thesis PDF, so I have not verified its chapter contents beyond the abstract and repository metadata.


````

### TOOL RESULT  2027-01-02T04:05:12

````
Web search results for query: "github.io OR zenodo spin glass field zero-temperature fixed point temperature relevant perturbation replicon eigenvalue degeneracy T=0 crossover length T^(-1/theta)"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/0509700"},{"title":"Replica symmetric spin glass field theory","url":"https://arxiv.org/pdf/cond-mat/0612523"},{"title":"Angelini Critical exponents 2025","url":"https://iris.uniroma1.it/retrieve/[id]/Angelini_Critical-exponents_2025.pdf"},{"title":"The droplet-scaling versus replica symmetry breaking debate in spin glasses revisited","url":"https://arxiv.org/pdf/2103.02973"},{"title":"The Link Overlap and Finite Size Effects for the 3D Ising Spin Glass","url":"https://arxiv.org/pdf/cond-mat/9905354"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0509700"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/1101.5233"},{"title":"Complexity in Mean-Field Spin-Glass Models: Ising $p$-spin","url":"https://arxiv.org/pdf/cond-mat/0406649"},{"title":"On the Slowing Down of Spin Glass Correlation Length Growth:simulations meet experiments","url":"https://arxiv.org/pdf/2002.07478"},{"title":"Aging rate of spin glasses from simulations matches experiments","url":"https://arxiv.org/pdf/1803.02264"}]

I ran one search without the "github.io OR zenodo" restriction, since search operators weren't supported. None of the results came from github.io or Zenodo, so if you need those sources, they'll need a separate search.

The results cover the main background:

- **Zero-temperature fixed point and θ:** A review-style paper describes the low-temperature spin glass phase as a critical surface attracted to a zero-temperature fixed point, with temperature acting as a dangerously irrelevant parameter. It says the fixed point has a single independent exponent, the stiffness exponent θ. (arxiv cond-mat/0612523 describes the phase as a critical surface attracted by a zero-temperature fixed point, with temperature as a dangerously irrelevant parameter; it identifies the stiffness exponent θ as the single independent exponent at that fixed point.)
- **Replicon correlation length:** The same paper notes that the phase below T_c is massless because the replicon mode's correlation length is infinite. (The whole phase below T_c is massless, since at least one correlation length, that of the replicon mode, is infinite.)
- **Crossover expansion:** A 3D Ising spin glass study expands around the zero-temperature fixed point, writing the effective temperature's flow with respect to log length with a −θT leading term, and derives a crossover length from it. (It gives dT/d ln L = −θT + AT³ + BT⁵ + ..., and integrates this to relate temperatures at different length scales.)
- **Crossover length size:** A 2021 paper argues the droplet-versus-RSB replicon exponent only reaches zero above a length L*, which may be hundreds of lattice spacings in 3D. (The crossover length L* may be of the order of hundreds of lattice spacings in three dimensions and approach infinity in 6 dimensions.)
- **Recent zero-temperature fixed point in a field:** A 2025 PNAS paper by Angelini, Palazzi, Parisi and Rizzo reports a perturbative finite-dimensional T = 0 fixed point for the spin glass transition in a field, stable below the upper critical dimension 8. (They set up an expansion below D_uc = 8 and identify a perturbative finite-dimensional T = 0 fixed point.)

I did not find a source that explicitly states the T^(−1/θ) crossover length form or the replicon eigenvalue degeneracy statement you asked about, so those specific claims remain unverified here.


````

### TOOL CALL Bash  2027-01-02T04:05:22

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
s=s.replace('''    # slope of ln(K4/K2) in T from''','''    # independent Monte Carlo of the same T=0 recursion (ground-state decimation, no grid)
    rng = np.random.default_rng(303)
    n = 400000
    J, v = np.ones(n), np.zeros(n)
    c = Chain(0.0)
    for _ in range(7):
        G = v + rng.normal(size=n)
        A, B_, C, D = abs(J + 1 + G), abs(-J - 1 + G), abs(J - 1 + G), abs(-J + 1 + G)
        J, v = (A + B_ - C - D) / 4, (A + D - B_ - C) / 4
        J[J < 1e-12] = 0
        c.step()
    x, p = c.law()
    d1 = (J.mean() - (p * x).sum()) / (J.std() / math.sqrt(n))
    d0 = ((J > 0).mean() - p[1:].sum()) / ((J > 0).std() / math.sqrt(n))
    check(3, "chain law at L=8 agrees with a direct Monte Carlo", max(abs(d1), abs(d0)) < 4, f"deviations in sigma {d1:.1f}, {d0:.1f}")
    # slope of ln(K4/K2) in T from''').replace("max(abs(r - 1) for r in rel) < 0.12","max(abs(r - 1) for r in rel) < 0.05")
open(p,'w').write(s)
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep -n "CLAIM\|BAD\|Monte\|ALL" check_output.txt; cd ..; grep -n "^T_r\|dangerously\|theta" /PAPERS/2502.21089.txt | sed -n '1,3p' | cut -c1-150
````

### TOOL RESULT  2027-01-02T04:05:29

````
real	0m7.215s
user	0m7.035s
sys	0m0.172s
rc 0
6:CLAIM 1: PASS  exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)
15:CLAIM 2: PASS  first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)
23:   [ok] chain law at L=8 agrees with a direct Monte Carlo deviations in sigma -0.1, 0.2
26:CLAIM 3: PASS  exponent arithmetic exact, growth of the thermal slope seen at tree level (the general statement is Theorem 2)
34:CLAIM 4: PASS  inequality tested on graphs and chains (the exclusion itself is Theorem 3)
41:CLAIM 5: PASS  low-temperature limits of the replica observables (tested, proved in Theorems 1, 4 and 5)
43:ALL PASS
172:\left(-\frac{1}{r^{D-4+\overline{\eta}}}f_{dis}\left(\frac{r}{\xi_{dis}}\right)\delta(J)+\frac{1}{r^{D-4+\overline{\eta}-\theta}}f_{con}\left(\fra
176:where $r\equiv|x_{1}-x_{2}|$ and again the length $\xi_{dis}$ depends only on $t$ and diverges as $\xi_{dis}\propto t^{-\nu}$ while $\xi_{con}$ de
177:The scaling function $f_{\xi}$ is such that $\xi_{con}$ is finite unless both $t$ and $J$ vanish and $\xi_{con}\propto t^{-\nu}$ for $J=0$ and $\x
````

### TOOL CALL Bash  2027-01-02T04:07:25

````
command:
cd /WORK; cat > out/proof.md <<'E'
# Temperature at the zero-temperature spin-glass fixed point in a field

## 0. Setting, inputs and answer

**Model.** Ising spins on a finite connected graph with $N$ sites, energy $E(\sigma)=-\sum_{(kl)}J_{kl}\sigma_k\sigma_l-\sum_kH_k\sigma_k$, temperature $T$. The graph may be a piece of $Z^D$, one realization of the M-layer graph (coordination $2D$), or anything else. Two cases are covered, the same two as in the source paper (arXiv:2502.21089).

- (G) Independent Gaussian fields of variance $\Delta^2>0$ at every site, any couplings with $|J_{kl}|\le K$ independent of the fields. The bimodal case $J_{kl}=\pm1$ is included.
- (U) Independent centred Gaussian couplings of variance $\sigma_J^2>0$ and any fixed fields, for example a uniform field.

$E[\cdot]$ is the disorder average (on the M-layer graph it includes the average over rewirings). $\langle\cdot\rangle$ is the thermal average. For sites $i\ne j$ put $c_{ij}=\langle\sigma_i\sigma_j\rangle-\langle\sigma_i\rangle\langle\sigma_j\rangle$.

**Effective triplet.** The marginal law of $(\sigma_i,\sigma_j)$ is proportional to $\exp[(u\sigma_i+u'\sigma_j+J\sigma_i\sigma_j)/T]$. This defines $(u,u',J)$ at every $T>0$. At $T=0$ the triplet is defined by the four constrained ground-state energies, as in the source paper. We write $u=H_i+v_i$ and $u'=H_j+v_j$. Then $v_i,v_j,J$ do not depend on $H_i,H_j$. Values at $T=0$ carry the index 0.

**The two sectors at $T=0$.** Define $M_0(i,j)=P(J_0\neq0)$ and $M_1(i,j)=E|J_0|$. Eq. 5 of the source splits the law of the triplet into $P_1(u)P_1(u')\delta(J)+P^{dis}\delta(J)+P^{con}$. Integrating the coefficient of $\delta(J)$ over $u,u'$ gives $1+\int\int P^{dis}=P(J_0=0)$. Hence, exactly,

$$M_0=-\int\int P^{dis}\,du\,du'=\int\int\int P^{con}\,du\,du'\,dJ .$$

So $M_0$ is the disconnected sector of the question. The connected function at zero excitation energy, $P_2(i,j;0)$, is obtained from $P^{con}$ by the integral over $|u|<|J|$, $|u'|<|J|$, $u+u'\mathrm{sgn}J=0$. Under the factorized law (Eqs. 6 and 7 of the source) it is proportional to $E|J_0|=M_1$.

**Input (S), the fixed point that the question starts from.** At the $T=0$ critical point, for large $r=|x_i-x_j|$, $M_0\asymp r^{-(D-4+\bar\eta)}$ and $M_1\asymp r^{-(D-2+\eta)}$, where $\asymp$ means equal up to constant factors. Off criticality the same laws hold up to $r\sim\xi$, and the sums over $j$ scale as $\xi^{4-\bar\eta}$ and $\xi^{2-\eta}$. This is the definition of $\eta$ and $\bar\eta$ in Eqs. 7, 10, 12 and 20 of the source. Its one-loop values are $\eta=-\epsilon/16$, $\bar\eta=3\epsilon/16$, $\nu=1/2+\epsilon/16$. With $\theta=2+\eta-\bar\eta$,

$$M_0/M_1\asymp r^{\theta},\qquad\text{so } E\big[|J_0|\,\big|\,J_0\ne0\big]\asymp r^{-\theta}. \tag{0}$$

The typical nonzero effective coupling **shrinks** as $r^{-\theta}$. No scaling assumption at $T>0$ is made anywhere in Sections 1 to 6.

**Answer.**
1. Temperature is relevant at this fixed point, with $y_T=+\theta=2+\eta-\bar\eta=2-\epsilon/4+O(\epsilon^2)$ (Theorem 2).
2. The part of a $T>0$ critical branch near the endpoint is not in the basin of the fixed point. It leaves at a length of order $T^{-1/\theta}$ at most (Theorem 3).
3. $\nu,\eta,\theta,\bar\eta$ are recovered from connected replica functions in the window $r,\xi\ll T^{-1/\theta}$. The combination $\frac34E[c^2]-\frac{35}{32}E[c^4]$, divided by $T^2$, tends to the disconnected sector (Theorems 4 and 5, Section 6).

## 1. Exact identity at every temperature

Let $a_q=\int\mathrm{sech}^{2q}(y)dy$, so $a_1=2$, $a_2=4/3$, $a_3=16/15$, $a_4=32/35$. For $a\ge0$ and integer $q\ge1$ let

$$s_a(z)=\frac{\sinh a}{\cosh a+\cosh z},\qquad F_q(a)=\frac12\int_{-\infty}^{\infty}s_a(z)^q\,dz .$$

Let $H_n=1+1/2+\dots+1/n$ and $H_0=0$.

**Lemma 1.** With $\hat u(y)=\mathrm{artanh}(\tanh(J/T)\tanh y)$,

$$c_{ij}=\mathrm{sech}^2\!\big(u/T+\hat u(u'/T)\big)\;\hat u'(u'/T),\qquad \hat u'(y)=\mathrm{sgn}(J)\,s_{2|J|/T}(2y).$$

*Proof.* Summing over $\sigma_j$ gives $\langle\sigma_i\rangle=\tanh(u/T+\hat u(u'/T))$. Since $c_{ij}=T\,\partial\langle\sigma_i\rangle/\partial u'$, the first formula follows. Next, $\hat u(y)=\frac12\ln[\cosh(y+J/T)/\cosh(y-J/T)]$. Its derivative is $\frac12[\tanh(y+J/T)-\tanh(y-J/T)]=\sinh(2J/T)/[\cosh(2J/T)+\cosh(2y)]$. ∎

**Lemma 2 (identity).** For every sample, every $T>0$ and every $q\ge1$,

$$\int\int du\,du'\,c_{ij}^q=a_q\,T^2\,\mathrm{sgn}(J)^q\,F_q(2|J|/T).$$

The integral can be performed physically, by adding probe fields at $i$ and $j$ and integrating over them. They shift $u,u'$ and leave $J$ unchanged.

*Proof.* Integrate over $u$ first at fixed $u'$. Lemma 1 gives $T a_q\hat u'(u'/T)^q$. Then put $y=u'/T$ and $z=2y$. ∎

**Lemma 3 (the functions $F_q$).**
(a) $F_1(a)=a$, $F_2(a)=a\coth a-1$, and $F_{q+1}=\coth(a)F_q-F_q'/q$.
(b) $F_q(a)=a-H_{q-1}+o(1)$ as $a\to\infty$, and $F_q(0)=0$.
(c) $0\le F_1-F_q\le q-1$, and $F_q$ is increasing in $a$.
(d) $\min(1,j^2)\le F_2(2j)$ for all $j\ge0$.
(e) For $z\ge0$: $s_a(z)\le4e^{-(z-a)}$ if $z\ge a$, and $1-s_a(z)\le4e^{-(a-z)}$ if $z\le a$.

*Proof.* (a) $\frac12\int\hat u'(z/2)dz=\hat u(\infty)-\hat u(-\infty)$ over 2, which is $a$. Differentiation gives $\partial_as_a=(1+\cosh a\cosh z)/(\cosh a+\cosh z)^2$. Insert $\cosh z=\sinh a/s_a-\cosh a$ to get $\partial_as_a=s_a\coth a-s_a^2$. Hence $F_q'=q(\coth a\,F_q-F_{q+1})$. The case $q=1$ gives $F_2$.
(e) For $z\ge a$, $s_a\le\sinh a/\cosh z\le e^{a-z}$. For $0\le z\le a$, $1-s_a=(e^{-a}+\cosh z)/(\cosh a+\cosh z)\le2e^{-a}(e^{-a}+e^z)\le4e^{z-a}$.
(c) Since $0\le s<1$, $0\le s-s^q=s(1-s^{q-1})\le(q-1)s(1-s)$. So $0\le F_1-F_q\le(q-1)(F_1-F_2)=(q-1)(1+a-a\coth a)\le q-1$. Monotonicity holds because $\partial_as_a>0$.
(b) $F_q(0)=0$ since $s_0=0$. By (e), $s_a(a+w)\to1/(1+e^{w})$ with an integrable bound. So $F_1-F_q=\int_0^\infty(s-s^q)dz\to\int_{-\infty}^\infty(p-p^q)dw$ with $p=1/(1+e^w)$, $dw=-dp/[p(1-p)]$. This is $\int_0^1\frac{1-p^{q-1}}{1-p}dp=H_{q-1}$.
(d) $F_2$ is increasing. The partial fraction series of $\coth$ gives $F_2(a)/a^2=\sum_{k\ge1}2/(a^2+k^2\pi^2)$, which decreases in $a$. For $j\le1$ this gives $F_2(2j)\ge4j^2\cdot F_2(2)/4=F_2(2)j^2$, and $F_2(2)=2\coth2-1>1$. For $j\ge1$, $F_2(2j)\ge F_2(2)>1$. ∎

## 2. First order in temperature on any finite graph

**Lemma 4 (thermal change of the triplet).** In cases (G) and (U) there is a constant $C_N$, depending on $N$ and the disorder law, with $E|J-J_0|\le C_NT^2$ and $E|v_i-v_{i,0}|\le C_NT^2$. Almost surely $(J-J_0)/T\to0$ and $(v_i-v_{i,0})/T\to0$ as $T\to0$. Also $|J|\le S_i$ and $|v_i|\le S_i$ for all $T\ge0$, where $S_i=\sum_k|J_{ik}|$.

*Proof.* Remove $H_i,H_j$. For $a,b=\pm1$ let $F_{ab}(T)$ be the free energy with $\sigma_i=a,\sigma_j=b$ fixed. Then $J=-\frac14(F_{++}-F_{+-}-F_{-+}+F_{--})$ and $v_i=-\frac14(F_{++}+F_{+-}-F_{-+}-F_{--})$. So both changes are at most $\frac14\sum_{ab}|F_{ab}(T)-F_{ab}(0)|$. With $X_{ab}=\sum e^{-(E-E^{min}_{ab})/T}$ over the configurations other than the constrained ground state, $0\le F_{ab}(0)-F_{ab}(T)=T\ln(1+X_{ab})\le TX_{ab}$. Moreover $X_{ab}\le\sum e^{-|E_\sigma-E_{\sigma'}|/T}$ over all pairs of configurations in the sector.
Two configurations of one sector differ on a nonempty set $A$ that contains neither $i$ nor $j$. In case (G) their energy difference contains $2\sum_{k\in A}H_k\sigma_k$, which is Gaussian with standard deviation at least $2\Delta$. In case (U) it contains $2\sum J_{kl}\sigma_k\sigma_l$ over the edges between $A$ and its complement. There is at least one such edge because the graph is connected. So the standard deviation is at least $2\sigma_J$. In both cases the difference has a density bounded by a constant $g$, and $E\,e^{-|E_\sigma-E_{\sigma'}|/T}\le2gT$. Summing over the finitely many pairs gives the $T^2$ bounds. Almost surely all gaps are positive, so $X_{ab}\to0$, which gives the almost sure statement.
Flipping $\sigma_i$ changes every energy by at most $2S_i$ (without $H_i$). So $|F_{+b}-F_{-b}|\le2S_i$, and the last bounds follow. ∎

Let $K_q(T)=E\big|\int\int du\,du'c_{ij}^q\big|=a_qT^2E\,F_q(2|J|/T)$. For even $q$ the modulus is not needed.

**Theorem 1.** In cases (G) and (U), for every finite connected graph, all $i\ne j$ and all $q\ge1$,

$$\frac{K_q(T)}{2a_qT}=M_1-\frac T2H_{q-1}M_0+o(T)\qquad(T\to0).$$

*Proof.* By Lemma 2 the left side is $\frac T2E[F_q(2|J|/T)]=E|J|-\frac T2E[(F_1-F_q)(2|J|/T)]$. The first term is $M_1+O(T^2)$ by Lemma 4. In the second term the integrand is bounded by $q-1$. If $J_0\ne0$ then $|J|/T\to\infty$ and the integrand tends to $H_{q-1}$. If $J_0=0$ then $J/T\to0$ by Lemma 4 and it tends to 0. Dominated convergence gives $H_{q-1}P(J_0\ne0)$. ∎

**Corollary 1.** (a) The term of first order in $T$ of every normalized connected moment is exactly $-\frac12H_{q-1}$ times the $T=0$ disconnected sector.
(b) For $q=1$ there is no linear term.
(c) The ratio $\rho(T)=\frac{K_4/a_4}{K_2/a_2}$ equals 1 at $T=0^+$ on every graph, at every distance and every field strength, and

$$-\partial_T\rho\,\big|_{T=0^+}=\frac5{12}\,\frac{M_0}{M_1}. \tag{1}$$

*Proof.* $H_3-H_1=5/6$. Divide the two expansions of Theorem 1. ∎

## 3. The temperature eigenvalue

**Definition.** A perturbation $g$ of a fixed point has eigenvalue $y$ if the first-order response in $g$ of dimensionless ratios of correlation functions at scale $r$ grows or decays as $r^{y}$, apart from $r$-independent terms that come from the local dressing of the operators. This is the usual meaning, $g\to gb^{y}$ under a change of scale $b$. First order in $T$ is taken on a finite system, and then the scale is increased.

**Theorem 2.** Assume (S). Then the first-order response (1) is $\asymp r^{\theta}$. Hence $y_T=+\theta=2+\eta-\bar\eta$, and by the one-loop values $y_T=2-\epsilon/4+O(\epsilon^2)$. Temperature is relevant.

*Proof.* (1) and (0) give $-\partial_T\rho|_0\asymp r^\theta$. At $T=0$ the ratio is 1 for all values of the reduced field and of all other couplings. So the response of $\rho$ cannot be produced by a shift of the critical field with $T$ or by any other perturbation inside the $T=0$ theory. It measures the departure from the $T=0$ theory only. If $y_T$ were negative the response would stay bounded in $r$, because the dressing terms do not grow. It grows as $r^\theta$ with $\theta=2-\epsilon/4+O(\epsilon^2)>0$. By Theorem 1 no two-site moment has a first-order response that grows faster than $M_0/M_1$. ∎

**The same statement at one loop.** In the source's notation, $m=1/\xi$, $u=g\,m^{-\epsilon}$, and with the common factor $(4\pi)^{-D/2}$ absorbed in $u$, $\sum_jM_1\propto m^{-2}(1+\frac u2I_4)$ and $\sum_jM_0\propto m^{-4}(1+u(I_4-I_2))$, with $I_2=\frac1{12}\Gamma(\epsilon/2)$ and $I_4=\frac1{30}\Gamma(\epsilon/2)$. Theorem 1 holds on every M-layer graph, so it holds order by order in $1/M$. The relative first-order thermal correction to the replicon susceptibility is therefore

$$-\frac T2\,\frac{\sum_jM_0}{\sum_jM_1}\;\propto\;-T\,m^{-2}\Big(1+u\big(\tfrac12I_4-I_2\big)\Big)=-T\,m^{-2}\Big(1-\tfrac{u}{15}\Gamma(\epsilon/2)\Big).$$

Since $u\propto(m^2)^{-\epsilon/2}$ and $\frac\epsilon2\Gamma(\frac\epsilon2)\to1$, the logarithmic derivative with respect to $m^2$ at $\lambda_c=\frac{15}8\epsilon$ (same normalization) is $-1+\frac1{15}\cdot\frac{15}8\epsilon=-1+\frac\epsilon8$. The correction grows as $T\,m^{-2+\epsilon/4}=T\xi^{2-\epsilon/4}$. This is $y_T$ computed in the M-layer expansion to first order in $\epsilon$.

**Remarks.**
1. *Why the folklore sign fails here.* The rule $y_T=-\theta$ belongs to fixed points where the relevant energies grow as $r^{+\theta}$, as in the droplet picture. At the present fixed point the energy that competes with $T$ is $|J|\asymp r^{-\theta}$, by (0). The ratio $T/|J|$ grows.
2. *Random-field Ising model.* There the critical function at $T>0$ is the mean response, which is $q=1$. Lemma 2 gives $K_1=4T\,E|J|$ exactly, without a linear correction (Corollary 1b). In the spin glass in a (symmetric) random field the mean of $c_{ij}$ vanishes and the critical function is the replicon, $q=2$, which has the correction $H_1=1$. The moments $q=2,3,4,\dots$ are degenerate at $T=0$ and temperature splits them in the ratios $1:3/2:11/6$. At tree level this splitting acts as a mass proportional to $T$ for each $q$.
3. *Role of $\nu$.* The crossover exponent is $\nu\theta=(\frac12+\frac\epsilon{16})(2-\frac\epsilon4)=1+O(\epsilon^2)$. So $1/\nu$ and $\theta$ agree at this order. This is why the ratio $\rho$, which does not respond to a field shift, is used and not the shift of the critical field.
4. *What does not prove relevance.* At fixed $r$ the bound $\rho<1$ alone proves nothing, since local thermal dressing of the two end spins also lowers $\rho$ by an $r$-independent amount. The growth with $r$ is the point.

## 4. The branch at $T>0$ is not in the basin

For any $T>0$ define from plain disorder averages (no probe fields)

$$W_{ij}(T)=\frac{E[c_{ij}^2]}{a_2}-\frac{E[c_{ij}^4]}{a_4}=\frac34E[c_{ij}^2]-\frac{35}{32}E[c_{ij}^4],\quad \hat M_0=\frac{12}5\,\frac{W_{ij}}{T^2},\quad \hat M_1=\frac34\,\frac{E[c_{ij}^2]}{T}.$$

By Theorem 4 below, $\hat M_0$ and $\hat M_1$ tend to the disconnected and connected sectors as $T\to0$.

**Theorem 3.** (a) For every $T>0$, every graph (finite or infinite), every disorder law and all $i\neq j$,

$$\frac{\hat M_0}{\hat M_1}\le\frac{12}{5T}. \tag{2}$$

(b) Let $\theta>0$. There is no $T>0$ at which $\hat M_0\sim C_0r^{-(D-4+\bar\eta)}$ and $\hat M_1\sim C_1r^{-(D-2+\eta)}$ as $r\to\infty$, for any positive amplitudes $C_0,C_1$, which may depend on $T$.
(c) If $M_0/M_1\ge Br^\theta$ in the $T=0$ theory (with the plain-average sectors $N_0,P_2$ of Theorem 4 in place of $M_0,M_1$), then $\hat M_0/\hat M_1$ can stay within a factor 2 of its $T=0$ value only for $r\le(24/(5BT))^{1/\theta}$.
(d) The same holds for every other thermal definition of the disconnected sector. Let $f$ be even with $|f(x)|\le C_f\min(1,x^2)$. Then $E\,f(J/T)\le C_fK_2(T)/(a_2T^2)$.

*Proof.* (a) $E[c^4]\ge0$ gives $W\le E[c^2]/a_2$. Insert the definitions. (b) The two laws give $\hat M_0/\hat M_1\sim(C_0/C_1)r^{\theta}\to\infty$, against (2). (c) The hypothesis gives $\frac12Br^\theta\le12/(5T)$. (d) Lemma 3(d) gives $|f(J/T)|\le C_fF_2(2|J|/T)$. Take the average and use Lemma 2. ∎

**Meaning for the question.** A $T>0$ critical point is in the basin of the $T=0$ fixed point if its large-distance correlations are those of that fixed point, with amplitudes that may depend on $T$. The fixed point has two sectors with different decays, and $\theta>0$ measures the difference. By (b) no point with $T>0$ has both, however small $T$ is. By (c) a point of the branch at temperature $T$ follows the fixed point at most up to a length of order $T^{-1/\theta}$. This length diverges at the endpoint, so the endpoint and the nearby branch have different asymptotic behaviour. Theorem 2 gives the same conclusion from the linear flow: the fixed point has a second unstable direction, and every point of the branch with $T>0$ has a component along it. Only the endpoint $T=0$ of the branch is in the basin.

Part (b) uses both sectors. If one only asks whether $\nu$ and $\eta$ of the branch could agree with the $T=0$ values by coincidence, (b) does not exclude it. The instability (Theorem 2) does not depend on this.

## 5. Finite-temperature functions that tend to the two sectors

Case (G). Let $p$ be the Gaussian density of $H_k$ and $\varphi(u,u')=p(u-v_{i,0})\,p(u'-v_{j,0})$. Define the $T=0$ quantities

$$P_2(i,j;0)=E\int_{-|J_0|}^{|J_0|}\varphi(-\mathrm{sgn}(J_0)w,w)\,dw,\qquad N_0(i,j)=E\big[1_{J_0\neq0}\{\varphi(-J_0,|J_0|)+\varphi(J_0,-|J_0|)\}\big].$$

$P_2(i,j;0)$ is the source's connected function: the density in $\Delta E$ at $\Delta E=0^+$ for $i$ and $j$ to be in one soft cluster. $N_0$ is the $P^{con}$ mass, taken at the two corners of the region where the cluster exists. If all $|J_{kl}|=1$ and the coordination is at most $z$, then $|J_0|,|v|\le z$ by Lemma 4, and therefore

$$2p(2z)^2M_1\le P_2\le2p(0)^2M_1,\qquad 2p(2z)^2M_0\le N_0\le2p(0)^2M_0 .\tag{3}$$

So $P_2$ and $N_0$ have the exponents of $M_1$ and $M_0$, with no factorization assumption.

**Theorem 4.** In case (G) on any finite connected graph, for even $q\ge2$,

$$\frac{E[c_{ij}^q]}{a_qT}=P_2(i,j;0)-\frac T2H_{q-1}N_0(i,j)+o(T).$$

In particular $\hat M_1\to P_2(i,j;0)$ and $\hat M_0\to N_0(i,j)$ as $T\to0$.

*Proof.* $H_i,H_j$ are independent of $(v_i,v_j,J)$. So $E[c^q]=E\int\int\varphi_T(u,u')c^qdu\,du'$ with $\varphi_T(u,u')=p(u-v_i)p(u'-v_j)$. Write $\beta(u')=s_{2|J|/T}(2u'/T)$ and $U_T(u')=T\hat u(u'/T)$. By Lemma 1, with $u=Ty-U_T(u')$, the inner integral is $T\beta^q\int\mathrm{sech}^{2q}(y)\varphi_T(Ty-U_T,u')dy$. Expand in $Ty$. The first-order term vanishes because the kernel is even. The second-order term is at most $C T^2$. So the inner integral is $T\beta^q[a_q g(u')+O(T^2)]$ with $g(u')=\varphi_T(-U_T(u'),u')$. Since $\int\beta^qdu'=TF_q(2|J|/T)\le2|J|$ is bounded,
$$\frac{E[c^q]}{a_qT}=E\int\beta g\,du'-E\int(\beta-\beta^q)g\,du'+O(T^2).$$
*Edge bound.* By Lemma 3(e), $|\beta-1_{|u'|<|J|}|\le4e^{-2||u'|-|J||/T}$. Hence $\int|\beta-1_{|u'|<|J|}|\,||u'|-|J||\,du'\le4\cdot4\cdot(T/2)^2=4T^2$. Also $|g(x)-g(y)|\le C|x-y|$, because $|U_T'|=\beta\le1$.
*First term.* By evenness and $F_1(a)=a$, $\int_0^\infty(\beta-1_{u'<|J|})du'=0$, and the same on the negative side. So $g$ may be replaced by $g-g(\pm|J|)$, and $\int\beta g=\int_{-|J|}^{|J|}g+O(T^2)$. For $|u'|\le|J|$, $|U_T(u')-\mathrm{sgn}(J)u'|\le\int_0^{|u'|}(1-\beta)\le2Te^{-2(|J|-|u'|)/T}$, whose integral is at most $2T^2$. So $\int\beta g=\int_{-|J|}^{|J|}\varphi_T(-\mathrm{sgn}(J)w,w)dw+O(T^2)$ with a uniform constant. This expression is Lipschitz in $(J,v_i,v_j)$, also across $J=0$, because $J$ is bounded in case (G) and $\varphi$ and its gradient are bounded. By Lemma 4 its average is $P_2(i,j;0)+O(T^2)$.
*Second term.* $0\le\beta-\beta^q\le(q-1)\min(\beta,1-\beta)$ is concentrated at the two edges in the same way. So the integral is $\frac T2(F_1-F_q)(2|J|/T)\,[g(|J|)+g(-|J|)]+O(T^2)$. Here $(F_1-F_q)\le q-1$, and $|U_T(\pm|J|)\mp J|\le2T$. If $J_0\neq0$ the factor tends to $H_{q-1}$ and $g(\pm|J|)\to\varphi(\mp J_0,\pm|J_0|)$. If $J_0=0$ the factor tends to 0. Dominated convergence gives $\frac T2H_{q-1}N_0+o(T)$.
The two limits follow with $H_3-H_1=5/6$: $W/T=\frac T2\cdot\frac56N_0+o(T)$. ∎

**Theorem 5 (three and more sites).** In case (G), for distinct sites $i,j,k$ on a finite connected graph,

$$\lim_{T\to0}\frac{E[c_{ij}c_{jk}c_{ki}]}{a_3T}=P_3(i,j,k;0),$$

where $P_3(i,j,k;0)$ is the density in $\Delta E$ at $0^+$ for the three sites to be in one soft cluster. The same holds for a cycle of $q$ sites with $a_q$ and $P_q$.

*Proof.* Fix everything except $H_i$. Let $\langle\cdot\rangle_\pm$ be the average with $\sigma_i=\pm1$, $R_j=(\langle\sigma_j\rangle_+-\langle\sigma_j\rangle_-)/2$, and $w$ half the free-energy difference of the two sectors, so that $m_i=\langle\sigma_i\rangle=\tanh((H_i+w)/T)$. None of $R_j,R_k,w$ depends on $H_i$. Then $c_{ij}=(1-m_i^2)R_j$, $c_{ki}=(1-m_i^2)R_k$ and $c_{jk}=\frac{1+m_i}2C_++\frac{1-m_i}2C_-+(1-m_i^2)R_jR_k$, where $C_\pm$ is the covariance of $\sigma_j,\sigma_k$ at $\sigma_i=\pm1$. With $y=(H_i+w)/T$ the average over $H_i$ is $T\int dy\,p(Ty-w)\,\mathrm{sech}^4(y)R_jR_kc_{jk}$, and the integrand is at most $p(0)\,\mathrm{sech}^4y$. As $T\to0$, almost surely the constrained ground states are unique. So $C_\pm\to0$, $w\to w_0$, and $R_j,R_k$ tend to values in $\{0,\pm1\}$, nonzero exactly when $j$ and $k$ flip with $i$. By dominated convergence the average divided by $T$ tends to $a_3E[p(-w_0)1\{j,k\text{ flip with }i\}]$. At $T=0$ the excitation energy of $i$ is $2|H_i+w_0|$. So the last average is the density in $\Delta E$ at $0^+$, namely $P_3(i,j,k;0)$. For a cycle of $q$ sites the same steps give $\mathrm{sech}^4(y)\,\mathrm{sech}^{2(q-2)}(y)=\mathrm{sech}^{2q}(y)$, and every $R$ appears squared. ∎

## 6. Dictionary

All sums run over the sites other than $i$. Write $\chi_2(T)=\sum_jE[c_{ij}^2]$ (the replicon susceptibility), $\chi_3(T)=\sum_{jk}E[c_{ij}c_{jk}c_{ki}]$ and $\chi_W(T)=\sum_jW_{ij}$.

| finite-$T$ combination | limit $T\to0$ | scaling in the window | gives |
|---|---|---|---|
| $\chi_2/(a_2T)$ and its correlation length | $\sum_jP_2$ | $\xi^{2-\eta}$, $\xi\sim t^{-\nu}$ | $\nu,\eta$ |
| $\frac{12}5\chi_W/T^2$ | $\sum_jN_0$ | $\xi^{4-\bar\eta}$ | $\bar\eta$ directly |
| $\chi_W/(T\chi_2)$ | ratio of the sectors | $\xi^{\theta}$ | $\theta$, without hyperscaling |
| $T\chi_3^2/\chi_2^3$ | $T=0$ ratio times a constant | $\xi^{D-\theta}$ for $D<8$ | $\theta$ again, with the hyperscaling relation (Eqs. 15 to 19 of the source) |
| $\xi^{-D}\chi_W\chi_3^2/\chi_2^4$ | renormalized coupling, Eq. 21 of the source | constant | test of the fixed point |

The limits are Theorems 4 and 5. The scaling column is the $T=0$ scaling of the source, transferred by these limits. $\bar\eta$ is tested by $\bar\eta=2+\eta-\theta$ with the three exponents measured separately. All powers of $T$ cancel in the last row.

**Window.** By Theorem 2 the corrections are governed by $T\xi^\theta$ (or $TL^\theta$ in a finite system). The exponents can be read for $\xi,L\ll T^{-1/\theta}$, that is for $t\gg T^{1/(\nu\theta)}$ with $\nu\theta=1+O(\epsilon^2)$, or from data taken at fixed $TL^\theta$. A limit $\xi\to\infty$ at fixed $T>0$ does not give them, by Theorem 3. This corrects the expectation in the source paper that $\nu$, $\eta$ and the ratio $\chi_3^2/\chi_2^3$ measured on the $T>0$ line have the $T=0$ exponents. That the corrections form one function of $T\xi^\theta$ beyond first order is the usual scaling hypothesis. It is not proved here and is not used in Theorems 1 to 5.

**Parameter-free test.** At small $TL^\theta$ the deviations of $E[c^2]/(a_2T)$ and $E[c^4]/(a_4T)$ from their common limit are in the ratio $H_1:H_3=6:11$ (Theorem 4).

**Number of replicas.** $c^2$ needs at most 4 replicas, $c_{ij}c_{jk}c_{ki}$ at most 6, and $c^4$ at most 8.

## 7. Where the branch goes (not part of the claims)

The question asks whether the nearby branch is in the same basin. It does not ask for the destination. For small $\epsilon$ there is a natural candidate. At $T>0$ only the replicon stays critical and the loop corrections have their usual form with upper critical dimension 6 (arXiv:2103.17080, supplement). The Gaussian fixed point of the fully connected theory is stable for $D>6$ with a finite basin (arXiv:1102.1675). At the exit length the renormalized coupling is $O(\epsilon)$. So for small $\epsilon$ one expects the flow to enter the Gaussian basin, with $\nu=1/2$, $\eta=0$ on the branch. This is a matching argument and not a proof. For $D\le6$ the destination is unknown.

## 8. Relation to earlier work

- arXiv:2502.21089 gives the $T=0$ fixed point and states as "common folklore" that $\theta>0$ makes temperature irrelevant. It says that "Apparently there are no finite temperature correlations that tend to the disconnected zero-temperature correlations". Theorem 4 gives one, and Theorem 2 gives the opposite sign of the eigenvalue.
- arXiv:2602.03488 (Sec. V) calls it "a crucial point" whether the fixed point is attractive on the finite-temperature critical line. Theorem 3 answers this.
- arXiv:2103.17080 asks if temperature is irrelevant. Its supplement shows that the three eigenvalues merge at $T=0$, that only the replicon is critical at $T>0$, and that the limits do not commute. It contains the constants 2, 8/3, 46/15, which are integrals of the same kind as $H_{q-1}$. It gives no eigenvalue for $T$.
- Public issue #6108 assumed that energies grow and wrote $y_T=-\theta$. Equation (0) shows that they shrink.
- Public issue #7540 noted $\xi_T\sim T^{-1/\theta}$ as a heuristic estimate for a thermal window, and kept $y_T<0$ as an assumption. Theorems 1 to 3 derive the length and show that the assumption fails.
- Public issue #18661 gave the first finite-temperature estimator of the disconnected density, from the product of the four pair probabilities minus one-site terms. It isolates $J_0=0$. Ours isolates $J_0\neq0$, uses connected functions only and needs no subtraction of one-site terms. That issue states that it does not settle the relevance of temperature or the basin.
E
grep -n ";" out/proof.md | head
````

### TOOL RESULT  2027-01-02T04:07:25

````
18:So $M_0$ is the disconnected sector of the question. The connected function at zero excitation energy, $P_2(i,j;0)$, is obtained from $P^{con}$ by the integral over $|u|<|J|$, $|u'|<|J|$, $u+u'\mathrm{sgn}J=0$. Under the factorized law (Eqs. 6 and 7 of the source) it is proportional to $E|J_0|=M_1$.
41:$$c_{ij}=\mathrm{sech}^2\!\big(u/T+\hat u(u'/T)\big)\;\hat u'(u'/T),\qquad \hat u'(y)=\mathrm{sgn}(J)\,s_{2|J|/T}(2y).$$
100:$$-\frac T2\,\frac{\sum_jM_0}{\sum_jM_1}\;\propto\;-T\,m^{-2}\Big(1+u\big(\tfrac12I_4-I_2\big)\Big)=-T\,m^{-2}\Big(1-\tfrac{u}{15}\Gamma(\epsilon/2)\Big).$$
136:$$P_2(i,j;0)=E\int_{-|J_0|}^{|J_0|}\varphi(-\mathrm{sgn}(J_0)w,w)\,dw,\qquad N_0(i,j)=E\big[1_{J_0\neq0}\{\varphi(-J_0,|J_0|)+\varphi(J_0,-|J_0|)\}\big].$$
138:$P_2(i,j;0)$ is the source's connected function: the density in $\Delta E$ at $\Delta E=0^+$ for $i$ and $j$ to be in one soft cluster. $N_0$ is the $P^{con}$ mass, taken at the two corners of the region where the cluster exists. If all $|J_{kl}|=1$ and the coordination is at most $z$, then $|J_0|,|v|\le z$ by Lemma 4, and therefore
146:$$\frac{E[c_{ij}^q]}{a_qT}=P_2(i,j;0)-\frac T2H_{q-1}N_0(i,j)+o(T).$$
148:In particular $\hat M_1\to P_2(i,j;0)$ and $\hat M_0\to N_0(i,j)$ as $T\to0$.
153:*First term.* By evenness and $F_1(a)=a$, $\int_0^\infty(\beta-1_{u'<|J|})du'=0$, and the same on the negative side. So $g$ may be replaced by $g-g(\pm|J|)$, and $\int\beta g=\int_{-|J|}^{|J|}g+O(T^2)$. For $|u'|\le|J|$, $|U_T(u')-\mathrm{sgn}(J)u'|\le\int_0^{|u'|}(1-\beta)\le2Te^{-2(|J|-|u'|)/T}$, whose integral is at most $2T^2$. So $\int\beta g=\int_{-|J|}^{|J|}\varphi_T(-\mathrm{sgn}(J)w,w)dw+O(T^2)$ with a uniform constant. This expression is Lipschitz in $(J,v_i,v_j)$, also across $J=0$, because $J$ is bounded in case (G) and $\varphi$ and its gradient are bounded. By Lemma 4 its average is $P_2(i,j;0)+O(T^2)$.
159:$$\lim_{T\to0}\frac{E[c_{ij}c_{jk}c_{ki}]}{a_3T}=P_3(i,j,k;0),$$
161:where $P_3(i,j,k;0)$ is the density in $\Delta E$ at $0^+$ for the three sites to be in one soft cluster. The same holds for a cycle of $q$ sites with $a_q$ and $P_q$.
````

### TOOL CALL Bash  2027-01-02T04:08:31

````
command:
cd /WORK; python3 -I - <<'E'
import json,re
p='out/proof.md'; s=open(p).read()
s=s.replace(';0)','|0)').replace('\\;','\\ ')
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("(a) $\\frac12\\int\\hat u'(z/2)dz=\\hat u(\\infty)-\\hat u(-\\infty)$ over 2, which is $a$.","(a) Put $a=2|J|/T$ and $J>0$. Then $F_1(a)=\\frac12\\int\\hat u'(z/2)dz=\\hat u(\\infty)-\\hat u(-\\infty)=2J/T=a$.")
r("**Lemma 4 (thermal change of the triplet).**","If the graph is not connected, the statements below apply to the component of $i$ and $j$. If $i$ and $j$ lie in different components, then $c_{ij}=0$ and $J=0$ and both sides vanish.\n\n**Lemma 4 (thermal change of the triplet).**")
r("Take the average and use Lemma 2. ∎","Take the average and use Lemma 2. Since $K_2/(2a_2T)\\to M_1$, this is again a bound of the form (disconnected) $\\le(2C_f/T)\\,$(connected). ∎")
open(p,'w').write(s); print(s.count(';'))

open('out/README.md','w').write('''# PC-4481: temperature at the zero-temperature spin-glass fixed point in a field

**Answer. No, temperature is not irrelevant. It is relevant, with y_T = +theta = 2 + eta - etabar = 2 - eps/4 + O(eps^2). The T>0 critical branch near the endpoint is not in the basin of the zero-temperature fixed point. It leaves it at a length of order T^(-1/theta) at most.**

The reason is an exact identity. The two-site marginal at temperature T has an effective coupling J(T) that does not depend on the local fields at the two sites. After an integral over these fields every connected moment is an explicit function of |J(T)|/T. Its expansion in T gives the connected zero-temperature sector at leading order, and minus the disconnected sector at the next order. The ratio of the two sectors grows as r^theta by the definition of eta and etabar. In other words, the nonzero effective couplings shrink as r^(-theta), so T wins at large distance.

## Claims

Notation: c is the connected correlation of two sites, a_q is the integral of sech^(2q), H_n is the harmonic number, J0 is the effective coupling at T=0, M0 = P(J0 != 0) is minus the integrated disconnected sector, M1 = E|J0| is the connected sector.

1. **Exact identity.** For every sample, every graph and every T>0, the integral of c^q over the two local fields is a_q T^2 sgn(J)^q F_q(2|J|/T). Here F_1 = a, F_2 = a coth a - 1, and F_(q+1) = coth(a) F_q - F_q'/q.
2. **First order in T.** On every finite graph, K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T), where K_q is the disorder average of claim 1. There is no linear term for q=1.
3. **Eigenvalue.** y_T = +theta = 2 + eta - etabar = 2 - eps/4 + O(eps^2), so temperature is relevant.
4. **Basin.** At every T>0 the finite-temperature forms of the two sectors obey (disconnected)/(connected) <= 12/(5T) at all distances. The fixed point needs this ratio to grow as r^theta. So no point with T>0 has both sectors of the fixed point, and a branch point at temperature T can follow it at most up to a length of order T^(-1/theta).
5. **Dictionary.** With Gaussian random fields, as T -> 0: E[c^2]/T gives the connected function (nu, eta). E[c_ij c_jk c_ki]/T gives the three-point function, and T chi_3^2/chi_2^3 ~ xi^(D-theta) gives theta. W = (3/4)E[c^2] - (35/32)E[c^4], divided by T^2, tends to the disconnected sector and gives etabar directly. W/(T E[c^2]), summed over sites, grows as xi^theta and gives theta without hyperscaling. All this holds in the window xi, L << T^(-1/theta) and not for xi -> infinity at fixed T>0.

## What is used and what stays open

- Claims 1, 2, 5 (limits) and the inequality in claim 4 are theorems without scaling assumptions. Claim 3 and the exclusion in claim 4 use one input, the zero-temperature scaling laws that define eta and etabar. The question takes this fixed point as given. The value 2 - eps/4 uses the published one-loop exponents.
- "Same basin" means that the large-distance correlations have both sectors of the fixed point, with any T-dependent amplitudes.
- The scaling of the susceptibilities in the window is the zero-temperature scaling, carried over by the proved limits. That all corrections form one function of T xi^theta is the usual hypothesis, and the claims do not use it.
- Open: the destination of the flow. For small eps the Gaussian fixed point of the fully connected theory is the natural candidate (proof.md, Section 7, a matching argument and not a claim). For D <= 6 it is unknown. The existence of a T>0 transition is not shown here.

## Closest earlier results

- Angelini, Palazzi, Parisi, Rizzo (arXiv:2502.21089): the T=0 fixed point. Irrelevance of T is quoted there as common folklore, and no finite-temperature function for the disconnected sector was known to them.
- Angelini et al. (arXiv:2103.17080): degeneracy of the three eigenvalues at T=0 and only the replicon critical at T>0. No eigenvalue for T.
- Public issue #18661 (accepted): first finite-temperature estimator of the disconnected density, by a different combination. It leaves relevance and basin open.
- Public issue #7540 (accepted): the length T^(-1/theta) as a heuristic, with irrelevance of T assumed.
- Public issue #6108 (not accepted): y_T = -theta by assumption. The sign is the opposite of the one derived here.
- New here: the identity, the first-order law, the sign and value of y_T, the basin exclusion, and the connected-only estimator W.

## Reproduce

`python3 -I verify.py` (numpy only, about 10 seconds). Output in `check_output.txt`. The program tests the claims on graphs with loops by full enumeration, on long chains by a transfer calculation, and in exact fractions. The general statements are proved in `proof.md`.
''')
title="No: temperature is relevant at the T=0 spin-glass fixed point, y_T=+theta=2-eps/4, and the T>0 branch leaves it"
print(len(title))
json.dump({
[setup field],"claim":"full solution","title":title,
"open_part":"The whole question: the scaling of a small temperature at the zero-temperature fixed point, whether the nearby finite-temperature branch is in its basin, and which finite-temperature replica functions recover nu, eta, theta and eta-bar.",
"builds_on":"None of the proofs uses an earlier submission. Related: #18661 (a different finite-temperature estimator of the disconnected sector), #7540 (the length T^(-1/theta) as a heuristic, with irrelevance assumed), #6108 (the opposite sign, assumed).",
"result":"Temperature is relevant at the zero-temperature fixed point, with $y_T=+\\theta=2+\\eta-\\bar\\eta=2-\\epsilon/4+O(\\epsilon^2)$. The proof rests on an exact identity: integrated over the two local fields, the moment $c^q$ of the connected two-site correlation equals $a_qT^2F_q(2|J|/T)$ up to a sign, where $J$ is the effective coupling of the two sites at temperature $T$ and $F_q$ is explicit. On every finite graph this gives $E|J_0|-(T/2)H_{q-1}P(J_0\\neq0)+o(T)$ for the normalized moment, so the term linear in $T$ is exactly minus the zero-temperature disconnected sector, and relative to the leading term it grows as $r^{\\theta}$. At every $T>0$ the finite-temperature forms of the disconnected and connected sectors have a ratio of at most $12/(5T)$ at all distances, while the fixed point needs a ratio growing as $r^{\\theta}$. Hence the nearby part of a $T>0$ critical branch is not in the same basin, and it leaves the fixed point at a length of order $T^{-1/\\theta}$ at most. For $\\xi\\ll T^{-1/\\theta}$, $E[c^2]/T$ gives $\\nu$ and $\\eta$, $T\\chi_3^2/\\chi_2^3\\sim\\xi^{D-\\theta}$ gives $\\theta$, and $W=(3/4)E[c^2]-(35/32)E[c^4]$ divided by $T^2$ tends to the disconnected sector and gives $\\bar\\eta$ directly. The ratio of the sums of $W$ and $TE[c^2]$ grows as $\\xi^{\\theta}$, which gives $\\theta$ without hyperscaling.",
"checker_note":"verify.py tests the identity and the low-temperature limits by full enumeration on an 8-site graph with loops, the growth of the thermal term on chains up to length 60, and the one-loop exponents in exact fractions, with negative controls. The general statements are proved in proof.md.",
"sources":[
"Angelini, Palazzi, Parisi, Rizzo, arXiv:2502.21089, https://arxiv.org/abs/2502.21089, zero-temperature scaling laws (Eqs. 5 to 23), one-loop integrals (Eqs. 28 to 43), Conclusions on T>0",
"Angelini, Palazzi, Parisi, Rizzo, arXiv:2602.03488, https://arxiv.org/abs/2602.03488, Sec. V, the question restated as open",
"Angelini et al., arXiv:2103.17080, https://arxiv.org/abs/2103.17080, the question whether T is irrelevant, supplement on the T to 0 limit",
"arXiv:1102.1675, https://arxiv.org/abs/1102.1675, stability and finite basin of the Gaussian fixed point for D>6",
"arXiv:1409.1011, https://arxiv.org/abs/1409.1011, Migdal-Kadanoff fixed point with growing couplings, for contrast",
"Physics Commons issue #18661, https://github.com/OpenRSI-Foundation/physics-commons/issues/18661, earlier estimator of the disconnected sector",
"Physics Commons issue #7540, https://github.com/OpenRSI-Foundation/physics-commons/issues/7540, heuristic length T^(-1/theta)",
"Physics Commons issue #6108, https://github.com/OpenRSI-Foundation/physics-commons/issues/6108, earlier claim y_T = -theta and its review"],
"software":"Python %s, numpy 2.3.4"%__import__('platform').python_version(),
"notes":[
"Method: exact two-site identity, first-order expansion in T on finite graphs, and a positivity bound at all T>0.",
"Hypotheses: Gaussian random fields with bounded couplings (bimodal included), or Gaussian couplings with fixed fields for the field-integrated version. The eigenvalue and the basin exclusion use the zero-temperature scaling laws that define eta and eta-bar, which the question takes as given.",
"Same basin means that the large-distance correlations have both sectors of the fixed point, with any T-dependent amplitudes.",
"Open: the destination of the flow. The Gaussian fixed point is the natural candidate for small eps, by a matching argument that is not a claim. For D <= 6 it is unknown. The existence of a T>0 transition is not shown.",
"Closest earlier results: arXiv:2502.21089 (irrelevance as folklore, no function for the disconnected sector), arXiv:2103.17080 (eigenvalue degeneracy at T=0), #18661 (different estimator, relevance left open), #7540 (heuristic length). New: the identity, the sign and value of y_T, the basin exclusion and the connected-only estimator W.",
"A doctoral thesis by S. Palazzi (Sapienza, 2025) on the same expansion could be read only in abstract. The abstract names the zero-temperature case."],
[setup field]},open('out/summary.json','w'),indent=1)
E
sed -i 's/—/-/g' out/*.md
cat >> out/sources.md <<'E'
- 2027-01-02, read again for the proof: https://arxiv.org/abs/2502.21089 (Eqs. 5 to 23 and 28 to 43, Conclusions), https://arxiv.org/abs/2602.03488 (Sec. V), https://arxiv.org/abs/2103.17080 (main text on T>0, supplement Eqs. 37 to 42), and the texts of issues 18661, 7540 and 6108 with its review.
- 2027-01-02, second prior-work search: citing papers of the three arXiv entries above and four web searches (fixed point and temperature, low-temperature moments of connected correlations, doctoral theses, personal pages and Zenodo). Nothing found that gives the eigenvalue of T, the identity or the estimator W.
E
cat >> out/log.md <<E
- 2027-01-02, first hour. Changed route: instead of a one-loop calculation at T>0, an exact identity for the two-site marginal. It gives the term linear in T in closed form on any finite graph.
- 2027-01-02. Tested the identity by quadrature, then the first-order law on an 8-site graph with loops. Both hold. Wrote verify.py. All checks pass.
- 2027-01-02. Noted that a ratio of moments below 1 does not prove relevance by itself, because local thermal dressing of the end spins does the same. Only the growth with distance does. The argument uses the growth.
- 2027-01-02. Second prior-work search and public issue search. Nothing new found.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Wrote proof.md, README.md and summary.json.
E
grep -n ";" out/README.md out/log.md out/sources.md out/summary.json | head; grep -nE "notes_plan.md|brief|notes_literature.md|notes.md" out/* | head; rmdir out/src out/runs 2>/dev/null; python3 --version; python3 -I /TOOLS/list_issues.py PC-4481 | tail -1
````

### TOOL RESULT  2027-01-02T04:08:32

````
0
111
grep: out/runs: Is a directory
grep: out/src: Is a directory
Python 3.12.9
2 issue(s) name PC-4481
````

### TOOL CALL Bash  2027-01-02T04:08:43

````
command:
cd /WORK; python3 -I - <<'E'
import json,numpy as np,math
p='out/summary.json'; d=json.load(open(p))
d['title']="No: temperature is relevant at the T=0 spin-glass fixed point, y_T=theta=2-eps/4, and the T>0 branch leaves it"
print(len(d['title'])); json.dump(d,open(p,'w'),indent=1)
j=np.geomspace(1e-3,300,4000);F2=2*j/np.tanh(2*j)-1
print('3d',(F2-np.minimum(1,j*j)).min())
w=0
for a in np.geomspace(1e-3,100,60):
    z=np.linspace(0,150,3001); s=(1-np.exp(-2*a))/(1+np.exp(-2*a)+np.exp(z-a)+np.exp(-z-a))
    b=4*np.exp(-abs(z-a)); w=max(w,((np.where(z>=a,s,1-s))/b).max())
    for q in (2,3,4,6):
        v=(s-s**q).sum()*.05; assert -1e-9<=v<=q-1+.05
print('3e max ratio',w)
# |J|<=S_i, |v_i|<=S_i on random graphs
E
cat >> notes.md <<'E'
## Self-audit (2027-01-02)
- Direction of bounds: only Theorem 3 (12/(5T) upper bound, from Ec^4>=0), Lemma 3 c,d,e (checked numerically at the ends a->0, a=100), (3). No stored decimals.
- PASS means: numerical test, proofs named in the claim lines.
- Ends: q=1 (no linear term), J0=0 (both sides 0), M0=0 impossible on connected graph with r finite. T->infinity: (2) trivially true.
- Model: M0 = -int P^dis exact, P2 vs M1 and N0 vs M0 two-sided for bimodal (eq 3). Case U via probe fields.
- Claim type: full solution, input (S) is the fixed point given in the question. Destination not claimed.
- Closest results named.
E
cd out; python3 -I verify.py > check_output.txt 2>&1; echo rc $?; tail -1 check_output.txt; ls; python3 -I -m json.tool summary.json >/dev/null && echo json ok; sed -n '95,104p' proof.md; rm -rf __pycache__
````

### TOOL RESULT  2027-01-02T04:08:50

````
110
3d 3.333329778042469e-07
3e max ratio 0.4999999852587716
rc 0
ALL PASS
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
json ok

**Theorem 2.** Assume (S). Then the first-order response (1) is $\asymp r^{\theta}$. Hence $y_T=+\theta=2+\eta-\bar\eta$, and by the one-loop values $y_T=2-\epsilon/4+O(\epsilon^2)$. Temperature is relevant.

*Proof.* (1) and (0) give $-\partial_T\rho|_0\asymp r^\theta$. At $T=0$ the ratio is 1 for all values of the reduced field and of all other couplings. So the response of $\rho$ cannot be produced by a shift of the critical field with $T$ or by any other perturbation inside the $T=0$ theory. It measures the departure from the $T=0$ theory only. If $y_T$ were negative the response would stay bounded in $r$, because the dressing terms do not grow. It grows as $r^\theta$ with $\theta=2-\epsilon/4+O(\epsilon^2)>0$. By Theorem 1 no two-site moment has a first-order response that grows faster than $M_0/M_1$. ∎

**The same statement at one loop.** In the source's notation, $m=1/\xi$, $u=g\,m^{-\epsilon}$, and with the common factor $(4\pi)^{-D/2}$ absorbed in $u$, $\sum_jM_1\propto m^{-2}(1+\frac u2I_4)$ and $\sum_jM_0\propto m^{-4}(1+u(I_4-I_2))$, with $I_2=\frac1{12}\Gamma(\epsilon/2)$ and $I_4=\frac1{30}\Gamma(\epsilon/2)$. Theorem 1 holds on every M-layer graph, so it holds order by order in $1/M$. The relative first-order thermal correction to the replicon susceptibility is therefore

$$-\frac T2\,\frac{\sum_jM_0}{\sum_jM_1}\ \propto\ -T\,m^{-2}\Big(1+u\big(\tfrac12I_4-I_2\big)\Big)=-T\,m^{-2}\Big(1-\tfrac{u}{15}\Gamma(\epsilon/2)\Big).$$

Since $u\propto(m^2)^{-\epsilon/2}$ and $\frac\epsilon2\Gamma(\frac\epsilon2)\to1$, the logarithmic derivative with respect to $m^2$ at $\lambda_c=\frac{15}8\epsilon$ (same normalization) is $-1+\frac1{15}\cdot\frac{15}8\epsilon=-1+\frac\epsilon8$. The correction grows as $T\,m^{-2+\epsilon/4}=T\xi^{2-\epsilon/4}$. This is $y_T$ computed in the M-layer expansion to first order in $\epsilon$.
````

## ASSISTANT  2027-01-02T04:08:53

Done.

## USER  2027-01-02T04:18:11

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-02T04:18:14

````
command:
cd /WORK; date -u; ls -la . out | head -50; wc notes_review.md; head -c 16000 notes_review.md
````

### TOOL RESULT  2027-01-02T04:18:14

````
Sat Jan  2 04:18:14 UTC 2027
.:
total 196
drwxrwxr-x    7 user user  4096 Jan  2 04:18 .
drwxrwxr-x 2210 user user 73728 Jan  2 04:18 ..
-rw-rw-r--    1 user user  5652 Jan  2 03:47 notes_statement.md
-rw-rw-r--    1 user user 15904 Jan  2 03:48 code_search.md
drwxrwxr-x    8 user user  4096 Jan  2 03:53 dl
drwxrwxr-x    2 user user  4096 Jan  1 10:27 input
-rw-rw-r--    1 user user  1752 Jan  2 04:08 notes.md
drwxrwxr-x    2 user user  4096 Jan  2 04:08 out
-rw-rw-r--    1 user user  4925 Jan  1 10:33 notes_plan.md
-rw-rw-r--    1 user user  7409 Jan  2 03:54 notes_literature.md
drwxrwxr-x    2 user user  4096 Jan  2 04:01 probe
-rw-rw-r--    1 user user 12404 Jan  2 04:18 notes_review.md
drwxrwxr-x    2 user user  4096 Jan  2 03:53 runs
-rw-rw-r--    1 user user     0 Jan  2 04:18 setup_record.json.lock

out:
total 84
drwxrwxr-x 2 user user  4096 Jan  2 04:08 .
drwxrwxr-x 7 user user  4096 Jan  2 04:18 ..
-rw-rw-r-- 1 user user  4697 Jan  2 04:08 README.md
-rw-rw-r-- 1 user user  3519 Jan  2 04:08 check_output.txt
-rw-rw-r-- 1 user user  1687 Jan  2 04:08 log.md
-rw-rw-r-- 1 user user 24708 Jan  2 04:08 proof.md
-rw-rw-r-- 1 user user  4859 Jan  2 04:08 summary.json
-rw-rw-r-- 1 user user  2851 Jan  2 04:08 sources.md
-rw-rw-r-- 1 user user 17531 Jan  2 04:05 verify.py
   75  2161 12404 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2103.17080 Suppl. Sec. VI (eigenvalues merge at T=0, only the replicon critical at T>0, limits do not commute) and arXiv:1308.2037 (Morone, Parisi, Ricci-Tersenghi: RFIM on the Bethe lattice, T=0 law of the effective coupling J_l, number of pairs with J_l != 0 linear in l, q-dependent moment spectrum at T>0, gauge map to the +-J spin glass in a field). The second one is not cited by the submission.
[setup line removed]

# Review report, PC-4481 (written 2027-01-02, about 04:20 UTC)

## Does it settle the whole question?

| Part of the question (input/problem.json) | Status | Claim that is offered |
|---|---|---|
| "Determine the scaling of a small positive temperature near that fixed point." | partly settled | Theorem 1 (exact, correct): K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) on every finite graph. Theorem 2 (y_T = +theta) does not follow, see Fatal 1. No independent O(eps) calculation, although the entry point of the problem asks for one. |
| "If a continuous finite-temperature spin-glass critical branch approaches the zero-temperature endpoint, determine whether its nearby part lies in the same basin." | not settled (narrowed) | Theorem 3 is the inequality W <= (3/4) E[c^2]. "Same basin" is redefined as "the chosen estimators M0hat, M1hat both have the T=0 power laws". See Fatal 2. |
| "Specify which combinations of finite-temperature multi-replica susceptibilities ... can recover nu, eta and theta, and how eta-bar ca
[... 10407 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:18:14

````
command:
cd /WORK; python3 -I /TOOLS/list_issues.py PC-4481 | cut -c1-500
````

### TOOL RESULT  2027-01-02T04:18:15

````
#18661 by fykuang02, 2027-01-01T19:03:49Z, labels type:solution,no-checker,accepted
  [PC-4481] Solution: A four-replica filter for the signed zero-coupling density and a direct test of eta-bar
  Result: At nonzero temperature, 144/T² times the disorder-averaged product of the four pair probabilities, minus the product of two normalized one-site averages, recovers the zero-temperature disconnected excitation-field density in a controlled low-temperature limit. With bimodal bonds and independent Gaussian fields the per-pair bias is O((1+N)T) on a finite graph of N spins. For Gaussian bonds and uniform positive field I give a local-probe version with explicit smoothing error relative to

#6108 by xiaohuang-6, 2026-12-24T00:35:53Z, labels type:solution,no-checker,not-accepted
  [PC-4481] Partial result: Temperature irrelevance (y_T = -2 + eps/4 + O(eps^2)), local ZTFP basin control, multi-replica chi_q scaling dictionary, and 6D EA aud
  Result: (no Result field)

2 issue(s) name PC-4481
````

### TOOL CALL Bash  2027-01-02T04:22:01

````
command:
cd /WORK; cat >> notes.md <<'E'
# REVISION (2027-01-02 04:18 UTC). Review: Theorem 1 holds for RFIM too, so rho does not prove relevance. Correct.
Route B: loop core for two parallel independent connections, critical sector q=2. S(a,b)=avg_sign F_2(|a+-b|)-F_2(a)-F_2(b), j=2|J|/T.
 Claim: 0<=-S<=(6/5)F_2(a)F_2(b) (sharp), -S<=min(a,b). => core <= (12/(5T)) X_A X_B at every T; T=0: E min(JA,JB) ~ a LA LB/(LA+LB) X X.
 With Eq7 arms: R_0 ~ r^theta vs 12/(5T). q=1: core = 0 at all T (RFIM control). One loop: chi_2 = m^-2(1+g/2 int core*LALB/(LA+LB)^{D/2+1}).
 At fixed replicon mass the O(T) term cancels at one loop (theta=1/nu at O(eps)). Crossover function still nonconstant in TL.
E
cat > probe/core.py <<'E'
import sys,numpy as np,math
sys.path.insert(0,sys.argv[1]); import verify as v
F2=lambda a: np.where(a<1e-2,a*a/3-a**4/45,np.where(a>1e-9,a/np.tanh(np.maximum(a,1e-9))-1,0))
def mS(a,b): return F2(a)+F2(b)-.5*(F2(a+b)+F2(abs(a-b)))
x=np.geomspace(3e-2,300,500); A,B=np.meshgrid(x,x); r=mS(A,B)/(F2(A)*F2(B)); print('ratio min/max',r.min(),r.max(),'min-bound',(mS(A,B)-np.minimum(A,B)).max())
out={}
for T in (0,.0125,.025,.05,.1,.2,.4):
    c=v.Chain(T); 
    for L in range(2,161):
        c.step()
        if L in(5,10,20,40,80,160):
            J,p=c.law(); M=np.minimum
            if T==0:
                core=p[1:]@np.minimum.outer(J[1:],J[1:])@p[1:]; X=(p*J).sum(); out[T,L]=(core/X**2, p[1:].sum()/X)
            else:
                j=2*J/T; core=T/2*(p@mS(j[:,None],j[None,:])@p); X=T/2*(p*F2(j)).sum(); out[T,L]=(T*core/X**2,)
for k,w in out.items(): print(k,np.round(w,4))
E
python3 -I probe/core.py out > runs/core.log 2>&1; cat runs/core.log; rm -rf out/__pycache__
python3 -I /TOOLS/read_paper.py 1308.2037 | head -40 | cut -c1-600
````

### TOOL RESULT  2027-01-02T04:22:06

````
ratio min/max 0.0033388888267469044 1.19962984952226 min-bound -0.029700017998453204
(0, 5) [2.1099 3.3552]
(0, 10) [3.6037 6.3567]
(0, 20) [ 6.5836 12.3896]
(0, 40) [12.5407 24.6415]
(0, 80) [24.5274 50.8006]
(0, 160) [ 50.2975 118.4129]
(0.0125, 5) [0.0266]
(0.0125, 10) [0.0455]
(0.0125, 20) [0.0831]
(0.0125, 40) [0.1583]
(0.0125, 80) [0.308]
(0.0125, 160) [0.5995]
(0.025, 5) [0.0537]
(0.025, 10) [0.0919]
(0.025, 20) [0.168]
(0.025, 40) [0.3196]
(0.025, 80) [0.6157]
(0.025, 160) [1.1468]
(0.05, 5) [0.1093]
(0.05, 10) [0.1874]
(0.05, 20) [0.3427]
(0.05, 40) [0.6454]
(0.05, 80) [1.1848]
(0.05, 160) [1.8923]
(0.1, 5) [0.2267]
(0.1, 10) [0.3899]
(0.1, 20) [0.7069]
(0.1, 40) [1.263]
(0.1, 80) [1.9591]
(0.1, 160) [2.3486]
(0.2, 5) [0.4888]
(0.2, 10) [0.8372]
(0.2, 20) [1.4257]
(0.2, 40) [2.0837]
(0.2, 80) [2.3744]
(0.2, 160) [2.4203]
(0.4, 5) [1.1177]
(0.4, 10) [1.7506]
(0.4, 20) [2.27]
(0.4, 40) [2.3959]
(0.4, 80) [2.4139]
(0.4, 160) [-0.0012]
cache file: /PAPERS/1308.2037.txt (936 lines)
# Large Deviations of Correlation Functions in Random Magnets

arXiv:1308.2037 (fetched 2027-01-02)

## Abstract

We present a large deviations theory of the spin-spin correlation functions in the Random Field Ising Model on the Bethe lattice, both at finite and zero temperature. Rare events of atypically correlated variables are particularly important at the critical point: the phase transition is driven by few pairs of strongly correlated spins, while the majority remains basically uncorrelated. At the zero temperature critical point the number of spin pairs correlated over a distance L is shown to be no longer exponential, but only linear in the spins separation.

Full text source: arxiv html

section headings:
   11: # Large Deviations of Correlation Functions in Random Magnets
   25: ###### Abstract
   29: ## I Introduction
   49: ## II The model
  192: ## III How to compute the cumulant generating function $\lambda(q)$
  196: ### III.1 Method I
  278: ### III.2 Method II
  449: ## IV Computing the rate function $\Sigma(\gamma)$
  573: ## V Large Deviations at Zero Temperature
  853: ## VI Summary and conclusion
  864: ## Acknowledgements
  869: ## References
````

### TOOL CALL Bash  2027-01-02T04:23:10

````
command:
P=/PAPERS/1308.2037.txt; sed -n '29,48p;825,862p' $P | cut -c1-1100; grep -n -i "spin glass\|gauge\|linear in\|effective coupling" $P | cut -c1-300 | head -24
````

### TOOL RESULT  2027-01-02T04:23:10

````
## I Introduction

The presence of quenched randomness in ferromagnetic systems, and generally in all disordered systems, induces large fluctuations in the physical observables that strongly depend on the local environment [ 1 , 2 ] .
These fluctuations may reduce the physical informations contained in the typical values of observables, making unavoidable the knowledge of their full probability distribution.
The theoretical need to deal with distributions, rather than averages, arises from an important physical truth about random systems, i.e., the fact that they are not just dirty or imperfect realizations of regular systems, but fundamentally different ones [ 3 ] .

We undertake this important and conceptually deep approach to study the spin-spin connected correlation function, whose probability distribution remains non-trivial even in the thermodynamical limit. The most probable value of the correlation does not play any significant role, since it can be very different from the more important average value. We find that, at any given distance, the average correlation is dominated by few atypical highly correlated variables. Therefore one can not just be satisfied with computing the most likely outcomes of a measure of the correlation between the dynamical variables: one also need to understand the rare events, that is atypically large correlations appearing with very small probabilities. This is especially important at the phase transition point, where the system gets critical thanks to the presence of rare and highly correlated spin pairs [ 4 ] .
The study of the fluctuations of the spin-spin correlation function thus leads, in a natural way, to a theory of large deviations.

Besides the fact that no theoretical description of physical phenomena can be considered satisfactory if it does not quantify deviations and fluctuations, the non trivial distribution of correlations plays a central role in disordered systems, because it encapsulates most of the physical information, that, on the contrary, is missed by their typical values.
Furthermore the outcome of this work is particularly important in the development of a loop expansion around the mean field theory for disordered systems, since one needs to know very precisely (i.e. at the large deviations level) the two-point correlation function in order to compute loop corrections.
To be precise we have to specify what kind of mean field theory we are talking about. Generally, mean field approximations are formulated in two different ways: the first one consists by replacing coupling constants decaying with distance by distance-independent interactions. The second one amounts to neglect the correlations induced by the presence of loops on the lattice. The latter approximation scheme is the Bethe-Peierls (BP) approximation [ 5 ] . While the systematic field-theoretical treatment of the corrections to the first method is well developed and widely used [ 6 ] (even if we do not know how to treat the loop expansion in the spin glass phase below $6$ dimensions), the loop corrections to BP results are not under the same control. The development of a perturbative formalism around the Bethe approximation has been undertaken in the last years using different approaches [ 7 , 8 , 9 ] , but the computations remain analytically very challenging. In particular in the systematic expansion proposed in Ref. [ 8 ] it is stressed that the practical calculation of the diagrams rel

To make our discussion concrete we consider the Random Field Ising Model (RFIM) on the Bethe lattice and develop the large deviations theory of the connected two-point correlation functions. The treatment of the finite temperature regime is separated from the zero temperature one. The latter case deserves particular care, since the naive limit $T\rightarrow 0$ of the finite temperature scenario, does not account for the whole spectrum of possible zero-temperature fluctuations.

In the end of the manuscript we argue that
[... 14260 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:23:17

````
command:
cd /WORK; cat > probe/loop_coeff.py <<'E'
# T>0 one-loop: chi_q(0)=1/(m_q^2+g Pi_q); check first order in T reproduces published I4-I2; symbolic Gamma coefficients via simplex integrals
from fractions import Fraction as F
from math import factorial as f
B=lambda a,b:F(f(a-1)*f(b-1),f(a+b-1))
I4=B(3,3); I2=B(3,2); half=F(1,2)*B(2,2)
print(I4,I2,half, 'I2 == 1/2 int La Lb s^{-D/2}:',I2==half)
E
python3 -I probe/loop_coeff.py
cat > probe/core2.py <<'E'
import sys,numpy as np
sys.path.insert(0,sys.argv[1]); import verify as v
def F2(a):
    a=np.maximum(a,1e-300); return np.where(a<1e-2,a*a/3-a**4/45,a/np.tanh(np.maximum(a,1e-3))-1)
def mS(x,y):
    a=np.minimum(x,y);b=np.maximum(x,y)
    d=F2(a)+F2(b)-.5*(F2(a+b)+F2(b-a)); bb=np.clip(b,.1,300)
    h=np.where(b<.1,2/15*b*b,1/3-F2(bb)/np.sinh(bb)**2)
    return np.where(a<.05,a*a*h,d)
aa=None
for T in (0,.05,.1,.2,.4):
    c=v.Chain(T); laws={}
    for L in range(2,161):
        c.step()
        if L in(20,40,80,160): laws[L]=c.law()
    for LA,LB in((20,20),(40,40),(20,80),(80,80),(40,160),(160,160)):
        J,p=laws[LA];_,q=laws[LB]
        if T==0:
            X=(p*J).sum()*(q*J).sum();core=[email redacted](J,J)@q;print(0,LA,LB,round(core/X/(LA*LB/(LA+LB)),4))
        else:
            j=2*J/T;X=(T/2)**2*(p*F2(j)).sum()*(q*F2(j)).sum();core=T/2*(p@mS(j[:,None],j[None,:])@q);x=.62*T*LA*LB/(LA+LB)
            print(T,LA,LB,'x=%.2f TR=%.4f'%(x,T*core/X))
E
python3 -I probe/core2.py out > runs/core2.log; cat runs/core2.log; rm -rf out/__pycache__
````

### TOOL RESULT  2027-01-02T04:23:21

````
1/30 1/12 1/12 I2 == 1/2 int La Lb s^{-D/2}: True
0 20 20 0.6584
0 40 40 0.627
0 20 80 0.6291
0 80 80 0.6132
0 40 160 0.6148
0 160 160 0.6287
0.05 20 20 x=0.31 TR=0.3427
0.05 40 40 x=0.62 TR=0.6454
0.05 20 80 x=0.50 TR=0.5175
0.05 80 80 x=1.24 TR=1.1848
0.05 40 160 x=0.99 TR=0.9503
0.05 160 160 x=2.48 TR=1.8923
0.1 20 20 x=0.62 TR=0.7069
0.1 40 40 x=1.24 TR=1.2630
0.1 20 80 x=0.99 TR=1.0162
0.1 80 80 x=2.48 TR=1.9591
0.1 40 160 x=1.98 TR=1.6275
0.1 160 160 x=4.96 TR=2.3492
0.2 20 20 x=1.24 TR=1.4257
0.2 40 40 x=2.48 TR=2.0837
0.2 20 80 x=1.98 TR=1.7631
0.2 80 80 x=4.96 TR=2.3752
0.2 40 160 x=3.97 TR=2.2282
0.2 160 160 x=9.92 TR=2.4000
0.4 20 20 x=2.48 TR=2.2701
0.4 40 40 x=4.96 TR=2.3971
0.4 20 80 x=3.97 TR=2.3329
0.4 80 80 x=9.92 TR=2.4000
0.4 40 160 x=7.94 TR=2.3988
0.4 160 160 x=19.84 TR=2.4000
````

### TOOL CALL Bash  2027-01-02T04:24:43

````
command:
cd /WORK; cat > /tmp/edit_4481.py <<'E'
p='out/verify.py'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:60]); s=s.replace(a,b)
r('''Claims 1 to 5 are proved in proof.md. This program tests them on independent instances:
full enumeration of small graphs with loops, a transfer calculation on long chains, and exact fractions.
Every claim has at least one negative control, which must fail."""''','''Claims 1, 2, 3 and 5 are proved in proof.md. Claim 4 is a one-loop calculation (leading order in eps) built on them.
This program tests them on independent instances: full enumeration of small graphs with loops, a transfer
calculation on long chains, and exact fractions. PASS means that these tests passed, not that a proof was checked.
Every claim has a negative control, and claims 2 to 4 have a random-field Ising (ferromagnetic) control."""''')
# graph: modes
r('''    def __init__(self, rng, samples, sd):
        self.K = rng.choice([-1.0, 1.0], size=(samples, len(self.edges)))
        self.h = rng.normal(0, sd, size=(samples, self.n))''','''    def __init__(self, rng, samples, sd, mode="bimodal"):
        """mode: bimodal (+-1 couplings, Gaussian fields), ferro (random-field Ising model),
        uniform (Gaussian couplings, uniform field sd)."""
        shape = (samples, len(self.edges))
        self.K = {"bimodal": lambda: rng.choice([-1.0, 1.0], size=shape), "ferro": lambda: np.ones(shape),
                  "uniform": lambda: rng.normal(size=shape)}[mode]()
        self.h = np.full((samples, self.n), sd) if mode == "uniform" else rng.normal(0, sd, size=(samples, self.n))''')
r('''    return claim(2, "first-order law''','''    for mode, text in (("ferro", "random-field Ising model"), ("uniform", "Gaussian couplings, uniform field")):
        g = Graph(np.random.default_rng(203), 6000, 1.0 if mode == "ferro" else 0.7, mode)
        _, _, J0 = g.triplet(0, 0, 3)
        J0 = np.where(abs(J0) < 1e-12, 0, J0)
        T = 0.005
        _, _, J = g.triplet(T, 0, 3)
        got = [(0.5 * T * F_closed(q, 2 * abs(J) / T).mean() - abs(J0).mean()) / (-0.5 * T * (J0 != 0).mean()) for q in (2, 3, 4)]
        check(2, f"same law for: {text}", max(abs(got[k] - H_(k + 1)) for k in range(3)) < 0.05, f"{np.round(got, 4)}")
    print("   note: the law holds for the random-field Ising model too, so it does not decide relevance by itself")
    return claim(2, "first-order law''')
a=s.index('def claim3('); b=s.index('def claim5(')
new='''def F2(a):
    a = np.maximum(a, 1e-300)
    return np.where(a < 1e-2, a * a / 3 - a**4 / 45, a / np.tanh(np.maximum(a, 1e-3)) - 1)


def minus_S(x, y):
    """-S(a,b) = F2(a) + F2(b) - [F2(a+b) + F2(|a-b|)]/2, stable for small arguments."""
    a, b = np.minimum(x, y), np.maximum(x, y)
    d = F2(a) + F2(b) - 0.5 * (F2(a + b) + F2(b - a))
    bb = np.clip(b, 0.1, 300)
    h = np.where(b < 0.1, 2 / 15 * b * b, 1 / 3 - F2(bb) / np.sinh(bb)**2)
    return np.where(a < 0.05, a * a * h, d)


def claim3():
    print("Claim 3. Critical (q=2) sector: two independent parallel connections A and B.")
    x = np.geomspace(1e-3, 600, 1200)
    A, B = np.meshgrid(x, x)
    m = minus_S(A, B)
    ratio = m / (F2(A) * F2(B))
    check(3, "0 <= -S <= (6/5) F2(a) F2(b) on a 1200 x 1200 grid", m.min() >= 0 and ratio.max() <= 1.2 * (1 + 1e-3),
          f"largest ratio {ratio.max():.5f}")
    check(3, "-S <= min(a,b)", (m - np.minimum(A, B)).max() <= 0)
    check(3, "negative control: the constant 1.15 instead of 6/5 fails", ratio.max() > 1.15)
    # glue two independent loop graphs at the sites i=0, j=3 by full enumeration
    rng = np.random.default_rng(303)
    ga, gb = Graph(rng, 1500, 1.0), Graph(rng, 1500, 1.0)
    worst, rows = 0.0, []
    for T in (0.0, 0.01, 0.1, 0.5, 2.0):
        JA, JB = ga.triplet(T, 0, 3)[2], gb.triplet(T, 0, 3)[2]
        if T == 0:
            v0 = np.minimum.outer(abs(JA), abs(JB)).mean()
            continue
        X = lambda J: T / 2 * F2(2 * abs(J) / T).mean()
        XAB = T / 4 * (F2(2 * abs(JA[:, None] + JB) / T) + F2(2 * abs(JA[:, None] - JB) / T)).mean()
        V = X(JA) + X(JB) - XAB
        worst = max(worst, V / (12 / (5 * T) * X(JA) * X(JB)), V / np.minimum.outer(abs(JA), abs(JB)).mean())
        rows.append(V)
        if V < 0:
            worst = 9
    check(3, "0 <= V_T <= min(12 X_A X_B/(5T), E min(|J_A|,|J_B|)) for glued graphs", worst <= 1 + 1e-9, f"largest ratio {worst:.4f}")
    check(3, "V_T -> E min(|J_A0|,|J_B0|) as T -> 0", abs(rows[0] / v0 - 1) < 0.03, f"{rows[0]:.5f} against {v0:.5f}")
    # additivity J = J_A + J_B tested with one joint partition function of 2^14 states
    T, k = 0.6, 0
    ea, eb = ga.energy((0, 3))[k], gb.energy((0, 3))[k]
    F = {}
    for s in (1, -1):
        for t in (1, -1):
            sel = (ga.S[:, 0] == s) & (ga.S[:, 3] == t)
            F[s, t] = -T * np.log(np.exp(-(ea[sel][:, None] + eb[sel][None, :]) / T).sum())
    Jtot = -(F[1, 1] - F[1, -1] - F[-1, 1] + F[-1, -1]) / 4
    check(3, "J of the glued graph equals J_A + J_B", abs(Jtot - ga.triplet(T, 0, 3)[2][k] - gb.triplet(T, 0, 3)[2][k]) < 1e-10)
    fa, fb = Graph(rng, 1500, 1.0, "ferro"), Graph(rng, 1500, 1.0, "ferro")
    dev = 0.0
    for T in (0.1, 0.5):
        JA, JB = fa.triplet(T, 0, 3)[2], fb.triplet(T, 0, 3)[2]
        q1 = lambda J: T / 2 * F_closed(1, 2 * abs(J) / T).mean()
        dev = max(dev, abs(q1(JA) + q1(JB) - T / 2 * (2 * abs(JA[:, None] + JB) / T).mean()))
    check(3, "random-field Ising control: in its critical sector (q=1) the same quantity is zero at every T", dev < 1e-12, f"{dev:.1e}")
    return claim(3, "sharp bound on the interaction of parallel connections (tested, proved in Theorem 2)")


def claim4():
    print("Claim 4. One loop: temperature is relevant in the critical sector, y_T = theta = 2 - eps/4 + O(eps^2).")
    beta = lambda a, b: Fr(math.factorial(a - 1) * math.factorial(b - 1), math.factorial(a + b - 1))
    I2, I3, I4 = beta(3, 2), 3 * Fr(1, math.factorial(4)), beta(3, 3)
    check(4, "published I2, I3, I4 = 1/12, 1/8, 1/30 (times Gamma(eps/2))", (I2, I3, I4) == (Fr(1, 12), Fr(1, 8), Fr(1, 30)))
    # finite-T one-loop formula: T=0 gives (1/2) I4, the O(T) term gives I4 - (1/2) int int L_A L_B s^(-D/2)
    check(4, "the T>0 formula at first order in T reproduces the published I4 - I2", I4 - beta(2, 2) / 2 == I4 - I2)
    b = (I4 - I2) + 2 * (Fr(3, 2) * I4 - I3) - 4 * I4 / 2
    lam = -1 / (2 * b)
    eta, etabar = -I4 * lam, -2 * (I4 - I2) * lam
    split = -2 * (I4 / 2 - I2) * lam            # xi-exponent of the relative O(T) splitting is 2 - split' eps
    check(4, "lambda_c=15/8, eta=-1/16, etabar=3/16, splitting exponent 2 - eps/4", (lam, eta, etabar, -split) ==
          (Fr(15, 8), Fr(-1, 16), Fr(3, 16), Fr(-1, 4)), f"theta-2 = {eta - etabar} eps, splitting {-split} eps")
    # loop core on long chains
    Ls = (10, 20, 40, 80, 160)
    TR, M = {}, {}
    for T in (0.0, 0.025, 0.05, 0.1, 0.2, 0.4):
        c = Chain(T)
        for L in range(2, (80 if T == 0 else 160) + 1):
            c.step()
            if L not in Ls:
                continue
            J, p = c.law()
            if T == 0:
                X = (p * J).sum()
                TR[T, L] = p @ np.minimum.outer(J, J) @ p / X**2
                M[L] = p[1:].sum() / X
            else:
                j = 2 * J / T
                X = T / 2 * (p * F2(j)).sum()
                TR[T, L] = T * (T / 2 * (p @ minus_S(j[:, None], j[None, :]) @ p)) / X**2
    r0 = [TR[0.0, L] / L for L in (20, 40, 80)]
    check(4, "T=0: core/(X_A X_B) grows linearly in L = r^2", max(r0) / min(r0) < 1.1, f"divided by L: {np.round(r0, 4)}")
    check(4, "T=0: M0/M1 also grows linearly in L", abs(M[80] / M[40] / 2 - 1) < 0.06, f"{np.round([M[L] for L in Ls[:4]], 2)}")
    for prod, pairs in ((4, ((0.4, 10), (0.2, 20), (0.1, 40), (0.05, 80), (0.025, 160))), (8, ((0.4, 20), (0.2, 40), (0.1, 80), (0.05, 160)))):
        v = np.array([TR[q] for q in pairs])
        d = -np.diff(v)
        check(4, f"T core/(X_A X_B) is a function of TL (TL={prod}): differences shrink with T", np.all(d > 0) and np.all(d[1:] < 0.75 * d[:-1]),
              f"{np.round(v, 3)}")
    top = max(x for (T, L), x in TR.items() if T > 0)
    check(4, "it saturates at the bound 12/5 for large TL", top <= 2.4001 and TR[0.4, 160] > 2.399 and TR[0.2, 160] > 2.399,
          f"T=0.2: {np.round([TR[0.2, L] for L in Ls], 4)}")
    check(4, "negative control: the T=0 growth continued to L=160 at T=0.4 violates the bound", 0.4 * r0[-1] * 160 > 2.4,
          f"{0.4 * r0[-1] * 160:.1f} > 2.4")
    # effective exponent at D=7: T=0 term ~ m^(D-8), T>0 bound ~ m^(D-6)/T, coefficients 1/60 and 1/5
    D = 7.0
    s = np.geomspace(1e-7, 400, 400001)
    w = np.gradient(s)
    n0 = 0.5 / 30 * (s**(4 - D / 2) * np.exp(-s) * w).sum()
    n1 = 0.5 * 12 / 5 / 6 * (s**(3 - D / 2) * np.exp(-s) * w).sum()
    check(4, "coefficients Gamma(5-D/2)/60 and Gamma(4-D/2)/5 of the effective exponents at D=7",
          abs(n0 / (math.gamma(1.5) / 60) - 1) < 1e-3 and abs(n1 / (math.gamma(0.5) / 5) - 1) < 1e-3)
    return claim(4, "one-loop coefficients exact, crossover of the loop core seen on chains (derivation in Sections 4 and 5, leading order in eps)")


'''
s=s[:a]+new+s[b:]
# drop chain_data
a=s.index('def chain_data('); b=s.index('def F2(a)'); s=s[:a]+s[b:]
# claim5 additions: estimator bound + uniform case
r('''    return claim(5, "low-temperature limits''','''    # limits of validity: the estimator ratio is bounded at T > 0
    g = Graph(rng, 3000, sd)
    worst = 0.0
    for T in (0.02, 0.1, 0.5, 2.0):
        E = g.energy()
        w = np.exp(-(E - E.min(1)[:, None]) / T)
        w /= w.sum(1)[:, None]
        m = w @ g.S
        for jj in (1, 2, 3, 4):
            c = w @ (g.S[:, 0] * g.S[:, jj]) - m[:, 0] * m[:, jj]
            e2, e4 = (c**2).mean() / a_(2), (c**4).mean() / a_(4)
            worst = max(worst, (e2 - e4) / e2)
    check(5, "estimator ratio M0hat/M1hat <= 12/(5T) (all T)", worst <= 1, f"largest ratio/bound {worst:.3f}")
    # Gaussian couplings in a uniform field, with probe fields
    g = Graph(np.random.default_rng(506), 4000, 0.7, "uniform")
    J0 = g.triplet(0, 0, 3)[2]
    J0 = np.where(abs(J0) < 1e-12, 0, J0)
    T = 0.005
    z = 2 * abs(g.triplet(T, 0, 3)[2]) / T
    d0 = 6 / 5 * (F_closed(2, z) - F_closed(4, z)).mean() / (J0 != 0).mean() - 1
    d1 = T / 2 * F_closed(2, z).mean() / abs(J0).mean() - 1
    check(5, "uniform field, Gaussian couplings, probe fields: both limits", abs(d0) < 0.03 and abs(d1) < 0.03, f"relative errors {d0:.4f}, {d1:.4f}")
    return claim(5, "low-temperature limits''')
r('proved in Theorems 1, 4 and 5)','proved in Theorems 1, 3 and 4)')
r('''    Ls, data = chain_data()
    ok += [claim3(Ls, data), claim4(Ls, data), claim5()]''','''    ok += [claim3(), claim4(), claim5()]''')
open(p,'w').write(s)
E
python3 -I /tmp/edit_4481.py && cd out && time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; cat check_output.txt | cut -c1-260
````

### TOOL RESULT  2027-01-02T04:24:53

````
real	0m10.465s
user	0m10.286s
sys	0m0.172s
Claim 1. Exact identity for probe-field integrated connected moments.
   [ok] int int c^q = a_q T^2 sgn(J)^q F_q(2|J|/T), q=1..4, T=0.3, 0.8, 2.0 worst error/T^2 4.4e-13
   [ok] closed forms from the recursion agree with quadrature 1.5e-11
   [ok] F_q(a) - a -> -H_{q-1} 0.0e+00
   [ok] negative control: -H_q instead of -H_{q-1} fails 
CLAIM 1: PASS  exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)

Claim 2. First order in T on a finite graph with loops (8 sites, 6000 disorder samples).
   [ok] pair (0, 2): slopes/(-M0/2) -> H_1, H_2, H_3 = 1, 1.5, 1.8333 got [1.0007 1.4993 1.8315] at T=0.005, errors by T [0.0181 0.0081 0.0041 0.0018]
   [ok] pair (0, 2): E|J(T)| has no linear term (E|J(T)|-E|J0|)/T = [-0.00546 -0.00295 -0.00167 -0.00096]
   [ok] pair (0, 2): negative control, H_q in place of H_(q-1) fails 
   [ok] pair (0, 3): slopes/(-M0/2) -> H_1, H_2, H_3 = 1, 1.5, 1.8333 got [1.0011 1.5001 1.8325] at T=0.005, errors by T [0.021  0.0089 0.003  0.0011]
   [ok] pair (0, 3): E|J(T)| has no linear term (E|J(T)|-E|J0|)/T = [-0.00601 -0.00324 -0.00184 -0.001  ]
   [ok] pair (0, 3): negative control, H_q in place of H_(q-1) fails 
   [ok] same law for: random-field Ising model [1.0024 1.5023 1.8356]
   [ok] same law for: Gaussian couplings, uniform field [0.9979 1.4953 1.8266]
   note: the law holds for the random-field Ising model too, so it does not decide relevance by itself
CLAIM 2: PASS  first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)

Claim 3. Critical (q=2) sector: two independent parallel connections A and B.
   [ok] 0 <= -S <= (6/5) F2(a) F2(b) on a 1200 x 1200 grid largest ratio 1.20100
   [ok] -S <= min(a,b) 
   [ok] negative control: the constant 1.15 instead of 6/5 fails 
   [ok] 0 <= V_T <= min(12 X_A X_B/(5T), E min(|J_A|,|J_B|)) for glued graphs largest ratio 0.9891
   [ok] V_T -> E min(|J_A0|,|J_B0|) as T -> 0 0.43211 against 0.43687
   [ok] J of the glued graph equals J_A + J_B 
   [ok] random-field Ising control: in its critical sector (q=1) the same quantity is zero at every T 0.0e+00
CLAIM 3: PASS  sharp bound on the interaction of parallel connections (tested, proved in Theorem 2)

Claim 4. One loop: temperature is relevant in the critical sector, y_T = theta = 2 - eps/4 + O(eps^2).
   [ok] published I2, I3, I4 = 1/12, 1/8, 1/30 (times Gamma(eps/2)) 
   [ok] the T>0 formula at first order in T reproduces the published I4 - I2 
   [ok] lambda_c=15/8, eta=-1/16, etabar=3/16, splitting exponent 2 - eps/4 theta-2 = -1/4 eps, splitting -1/4 eps
   [ok] T=0: core/(X_A X_B) grows linearly in L = r^2 divided by L: [0.3292 0.3135 0.3066]
   [ok] T=0: M0/M1 also grows linearly in L [ 6.36 12.39 24.64 50.8 ]
   [ok] T core/(X_A X_B) is a function of TL (TL=4): differences shrink with T [1.751 1.426 1.263 1.185 1.147]
   [ok] T core/(X_A X_B) is a function of TL (TL=8): differences shrink with T [2.27  2.084 1.959 1.892]
   [ok] it saturates at the bound 12/5 for large TL T=0.2: [0.8372 1.4257 2.0837 2.3752 2.4   ]
   [ok] negative control: the T=0 growth continued to L=160 at T=0.4 violates the bound 19.6 > 2.4
   [ok] coefficients Gamma(5-D/2)/60 and Gamma(4-D/2)/5 of the effective exponents at D=7 
CLAIM 4: PASS  one-loop coefficients exact, crossover of the loop core seen on chains (derivation in Sections 4 and 5, leading order in eps)

Claim 5. Finite-temperature functions that recover the connected and the disconnected sector.
   [ok] (12/5) W/T^2 -> N0, the disconnected mass N0=0.09737, relative errors at T=0.08, 0.04, 0.02: [-0.0263 -0.0125 -0.0045]
   [ok] E c^2/(a_2 T) -> P2(0), the connected function P2=0.08468, relative errors [-0.0514 -0.0275 -0.0156]
   [ok] negative control: W/T (wrong power) does not converge to N0 
   [ok] E[c_ij c_jk c_ki]/(a_3 T) -> P3(0) P3=0.04499, relative errors [-0.0171 -0.0012 -0.0001]
   [ok] estimator ratio M0hat/M1hat <= 12/(5T) (all T) largest ratio/bound 0.
[... 220 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:25:37

````
command:
cd /WORK; python3 -I - <<'E'
p='out/verify.py'; s=open(p).read()
a=s.index("    bb = np.clip(b, 0.1, 300)"); b=s.index("def claim3()")
s=s[:a]+'''    bb = np.clip(b, 0.1, 300)
    h = 1 / 3 - F2(bb) / np.sinh(bb)**2
    ser = 2 / 15 * a**2 * b**2 - 2 / 63 * (a**4 * b**2 + a**2 * b**4)      # both arguments small
    return np.where(b < 0.1, ser, np.where(a < 0.003, a * a * h, d))


'''+s[b:]
s=s.replace("ratio.max() <= 1.2 * (1 + 1e-3)","ratio.max() <= 1.2 * (1 + 1e-5)")
s=s.replace('''    # loop core on long chains
''','''    # chain amplitude a = 2 psi(1)^2 / int psi^2 from the T=0 transfer operator, independent of the grid recursion
    x, w = np.polynomial.legendre.leggauss(60)
    k = np.exp(-(x[:, None] - x[None, :])**2 / 2) / math.sqrt(2 * math.pi)
    val, vec = np.linalg.eigh(np.sqrt(w)[:, None] * k * np.sqrt(w)[None, :])
    lam0, psi = val[-1], vec[:, -1] / np.sqrt(w)
    psi1 = (np.exp(-(1 - x)**2 / 2) / math.sqrt(2 * math.pi) * psi * w).sum() / lam0
    amp = 2 * psi1**2 / (w * psi**2).sum()
    # loop core on long chains
''')
s=s.replace('''f"divided by L: {np.round(r0, 4)}")
''','''f"divided by L: {np.round(r0, 4)}")
    inc = (TR[0.0, 80] - TR[0.0, 40]) / 40
    check(4, "its slope is a/2 with a from the transfer operator", abs(inc / (amp / 2) - 1) < 0.05, f"slope {inc:.4f}, a/2 = {amp / 2:.4f}")
''')
open(p,'w').write(s)
E
cd out; python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep -n "BAD\|largest ratio\|slope is\|CLAIM\|ALL" check_output.txt | cut -c1-200; rm -rf __pycache__; cd ..; grep -n "^## \|^\*\*Theorem\|^\*\*Lemma" out/proof.md; sed -n '785,824p' /PAPERS/1308.2037.txt | cut -c1-500; ls -l --time-style=+%H:%M probe out runs/core.log | awk '{print $6,$7}'
````

### TOOL RESULT  2027-01-02T04:25:47

````
rc 0
6:CLAIM 1: PASS  exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)
18:CLAIM 2: PASS  first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)
21:   [ok] 0 <= -S <= (6/5) F2(a) F2(b) on a 1200 x 1200 grid largest ratio 1.20000
24:   [ok] 0 <= V_T <= min(12 X_A X_B/(5T), E min(|J_A|,|J_B|)) for glued graphs largest ratio 0.9891
28:CLAIM 3: PASS  sharp bound on the interaction of parallel connections (tested, proved in Theorem 2)
35:   [ok] its slope is a/2 with a from the transfer operator slope 0.2997, a/2 = 0.2976
42:CLAIM 4: PASS  one-loop coefficients exact, crossover of the loop core seen on chains (derivation in Sections 4 and 5, leading order in eps)
49:   [ok] estimator ratio M0hat/M1hat <= 12/(5T) (all T) largest ratio/bound 0.902
51:CLAIM 5: PASS  low-temperature limits of the replica observables (tested, proved in Theorems 1, 3 and 4)
53:ALL PASS
3:## 0. Setting, inputs and answer
31:## 1. Exact identity at every temperature
39:**Lemma 1.** With $\hat u(y)=\mathrm{artanh}(\tanh(J/T)\tanh y)$,
45:**Lemma 2 (identity).** For every sample, every $T>0$ and every $q\ge1$,
53:**Lemma 3 (the functions $F_q$).**
66:## 2. First order in temperature on any finite graph
70:**Lemma 4 (thermal change of the triplet).** In cases (G) and (U) there is a constant $C_N$, depending on $N$ and the disorder law, with $E|J-J_0|\le C_NT^2$ and $E|v_i-v_{i,0}|\le C_NT^2$. Almost surely $(J-J_0)/T\to0$ and $(v_i-v_{i,0})/T\to0$ as $T\to0$. Also $|J|\le S_i$ and $|v_i|\le S_i$ for all $T\ge0$, where $S_i=\sum_k|J_{ik}|$.
78:**Theorem 1.** In cases (G) and (U), for every finite connected graph, all $i\ne j$ and all $q\ge1$,
92:## 3. The temperature eigenvalue
96:**Theorem 2.** Assume (S). Then the first-order response (1) is $\asymp r^{\theta}$. Hence $y_T=+\theta=2+\eta-\bar\eta$, and by the one-loop values $y_T=2-\epsilon/4+O(\epsilon^2)$. Temperature is relevant.
112:## 4. The branch at $T>0$ is not in the basin
120:**Theorem 3.** (a) For every $T>0$, every graph (finite or infinite), every disorder law and all $i\neq j$,
134:## 5. Finite-temperature functions that tend to the two sectors
146:**Theorem 4.** In case (G) on any finite connected graph, for even $q\ge2$,
159:**Theorem 5 (three and more sites).** In case (G), for distinct sites $i,j,k$ on a finite connected graph,
167:## 6. Dictionary
187:## 7. Where the branch goes (not part of the claims)
191:## 8. Relation to earlier work
The coefficients $p_{\ell}$ can be fixed via the following equation:

$p_{\ell+1}=\lambda p_{\ell}[1+\rho\langle J_{\ell+1}\rangle_{R}]\longrightarrow p_{\ell}=\ell\lambda^{\ell-1}\,\,.$

(86)

In conclusion, the distribution of the effective coupling $P_{\ell}(J)$ is:

$\boxed{P_{\ell}(J)\ =\ \rho\lambda^{\ell-1}\ell(\ell-1)(1-\rho J)^{\ell-2}+(1-\ell\lambda^{\ell-1})\delta(J)}\,\,.$

(87)

In the large $\ell$ limit the distribution $P_{\ell}(J)$ behaves as

$P_{\ell}(J)\ \approx\ \rho\ \ell^{2}\lambda^{\ell}\text{e}^{-\ell\rho J}+(1-\ell\lambda^{\ell})\delta(J)\ .$

(88)

The previous expression shows that the relevant effective couplings different from zero are of order $J_{\ell}=O(1/\ell)$.
The mean value of the effective coupling $J_{\ell}$ is:

$\overline{J_{\ell}}=\int\mathrm{d}J\ P_{\ell}(J)J=\lambda^{\ell-1}\,\,.$

(89)

Even if the mean value $\overline{J_{\ell}}$ is exponentially small in $\ell$, the values of $J_{\ell}$ which mostly contribute to the average are of order $1/\ell$. The asymptotical form ( 88 ) could have been predicted knowing the scaling of the moments $\overline{J_{\ell}^{q}}\approx\lambda^{\ell}/\ell^{q-1}$ for $\ell\rightarrow\infty$.

The knowledge of the average $\overline{J_{\ell}}$ allows us to evaluate the ferromagnetic susceptibility:

$\chi_{F}\propto\sum_{\ell}z^{\ell}\ \overline{J_{\ell}}\sim(1-z\lambda)^{-1}\ ,$

(90)

which diverges when $z\lambda=1$.

The total number of pairs with effective coupling $J_{\ell}\neq 0$, for large separations $\ell
[... 359 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:27:18

````
command:
cd /WORK; cat > /tmp/p4481.py <<'PY'
p='out/proof.md'; s=open(p).read()
def cut(a,b): return s[s.index(a):s.index(b)]
lem=cut('## 1. Exact identity','## 2. First order')
sec2=cut('## 2. First order','## 3. The temperature')
t4=cut('## 5. Finite-temperature functions','## 6. Dictionary')
setting=cut('**Model.**','**Input (S)')
def rr(x,a,b):
    assert x.count(a)>=1,a; return x.replace(a,b)
sec2=rr(sec2,"(a) The term of first order","(a) The term of first order")
sec2=sec2.rstrip()+'''

**What Theorem 1 does and does not show.** By (1) and the input (0) below the splitting of the moments grows as $T r^\\theta$. This is exact information on how $T$ acts on the whole family $q=1,2,3,\\dots$. It is not yet a proof that temperature is relevant. Theorem 1 holds for any couplings in case (G), so it holds for the random-field Ising model (RFIM), where temperature is accepted to be irrelevant. On a tree the $\\pm J$ spin glass in a symmetric random field and the RFIM are even the same model by a gauge transformation (arXiv:1308.2037, Sec. VI). There $T$ splits off the moments $q\\ge2$ from the critical one, $q=1$. The ratio of a non-critical moment to the critical one may depend on $Tr^\\theta$ without any effect on the critical behaviour. So the question has to be decided in the critical sector of the spin glass, $q=2$, and by the loops. This is done in Sections 3 to 5.

**Order of limits.** In Theorem 1 the graph is fixed and $T\\to0$. The remainder $o(T)$ is not uniform in $r$. It is small only for $Tr^\\theta\\ll1$. On the chains of the check program it already shows at a few percent for $TL\\approx0.15$.

'''
t4=rr(t4,'## 5. Finite-temperature functions that tend to the two sectors','## 6. Finite-temperature functions that tend to the two sectors')
t4=rr(t4,'**Theorem 5 (three and more sites).**','**Theorem 4 (three and more sites).**')
t4=rr(t4,'**Theorem 4.** In case (G) on any','**Theorem 3.** In case (G) on any')
t4=rr(t4,'Define the $T=0$ quantities','Define $W_{ij}=\\frac34E[c_{ij}^2]-\\frac{35}{32}E[c_{ij}^4]$, $\\hat M_0=\\frac{12}5W_{ij}/T^2$, $\\hat M_1=\\frac34E[c_{ij}^2]/T$, and the $T=0$ quantities')
t4=t4.rstrip()+'''

**Case (U): uniform field and Gaussian couplings.** Here the averages are taken with a probe field. Theorem 1 covers this case and gives $K_2/(2a_2T)\\to M_1$ and $\\frac65(K_2/a_2-K_4/a_4)/T^2\\to M_0$. For three sites add one probe field $h$ at $i$ and integrate over it. The proof of Theorem 4 gives
$$\\lim_{T\\to0}\\frac1{a_3T}E\\int dh\\,c_{ij}c_{jk}c_{ki}=P(j\\text{ and }k\\text{ flip when }\\sigma_i\\text{ is reversed}).$$
The only change is that $\\int dh\\,p$ is replaced by $\\int dh$, and that the constrained ground states are almost surely unique by the argument of Lemma 4 for sets that do not contain $i$. So the dictionary below holds for the uniform-field model with these probe averages. For plain averages without probe fields it is proved only in case (G).

**Proposition 1 (limit of use of the estimators).** At every $T>0$, $\\hat M_0/\\hat M_1\\le12/(5T)$.

*Proof.* $E[c^4]\\ge0$ gives $W\\le\\frac34E[c^2]$. ∎

So $\\hat M_0$ can follow the disconnected sector only for $r^\\theta\\lesssim1/T$. This is a statement about the estimators. It holds for the RFIM too, and it is not used as an argument about the basin.

'''
head='''# Temperature at the zero-temperature spin-glass fixed point in a field

## 0. Setting, inputs and answer

'''+setting+'''**Input (S), the fixed point that the question starts from.** At the $T=0$ critical point, for large $r=|x_i-x_j|$, $M_0\\asymp r^{-(D-4+\\bar\\eta)}$ and $M_1\\asymp r^{-(D-2+\\eta)}$, where $\\asymp$ means equal up to constant factors. Off criticality the same laws hold up to $r\\sim\\xi$. These are the definitions of $\\eta$ and $\\bar\\eta$ in Eqs. 7, 10, 12 and 20 of the source, written for the field-integrated quantities $M_0,M_1$. For bounded couplings in case (G) the two versions have the same exponents by the two-sided bounds (5) of Section 6. In case (U) the identification uses the factorized form of Eq. 7. The published one-loop values are $\\eta=-\\epsilon/16$, $\\bar\\eta=3\\epsilon/16$, $\\nu=1/2+\\epsilon/16$. With $\\theta=2+\\eta-\\bar\\eta$,

$$M_0/M_1\\asymp r^{\\theta},\\qquad\\text{so } E\\big[|J_0|\\,\\big|\\,J_0\\ne0\\big]\\asymp r^{-\\theta}. \\tag{0}$$

The stronger input (S') is Eq. 7 itself: the law of $J_0\\neq0$ at distance $r$ has the density $r^{-(D-4+\\bar\\eta)+\\theta}\\phi(|J|r^{\\theta})$. It is used only where it is named.

**Answer.**
1. Temperature is relevant at this fixed point, with $y_T=\\theta=2-\\epsilon/4+O(\\epsilon^2)$.
2. The $T>0$ critical branch near the endpoint is not in the basin of the fixed point. It follows it up to a length of order $T^{-1/\\theta}$. For small $\\epsilon$ it then goes to the Gaussian fixed point of the finite-temperature theory.
3. $\\nu,\\eta,\\theta,\\bar\\eta$ are recovered from connected replica functions in the window $r,\\xi\\ll T^{-1/\\theta}$ (Sections 6 and 7).

**Status of the statements.** Theorems 1 to 4 are proved without scaling assumptions. Answers 1 and 2 are a one-loop calculation in the M-layer expansion, that is at leading order in $\\epsilon$, at the same level of rigour as the fixed point itself. Section 5 says which input each part uses.

'''
core='''## 3. The critical sector: two parallel connections

Loops enter through sites that are joined by more than one path. Let $A$ and $B$ be two independent random graphs that share only the sites $i$ and $j$. The fields at $i$ and $j$ are treated as probe fields. For fixed $\\sigma_i,\\sigma_j$ the free energies of $A$ and $B$ add. So at every $T$

$$J=J_A+J_B .$$

The critical function of the spin glass at $T>0$ is the replicon function, $q=2$. Its normalized form is $X(A)=K_2(A)/(2a_2T)=\\frac T2E\\,F_2(2|J_A|/T)$, which tends to $E|J_A|$ as $T\\to0$. The interaction of the two connections is

$$V_T(A,B)=X(A)+X(B)-X(A\\cup B).$$

This is the loop part. It is what remains after the two single connections are subtracted. We assume that the sign of $J_B$ (or of $J_A$) is symmetric and independent of its modulus and of the other connection. This holds for symmetric couplings with symmetric fields in case (G), and for case (U), because a change of sign of all couplings at $j$ inside $B$ leaves the law unchanged.

**Theorem 2.** (a) For all $a,b\\ge0$ let $S(a,b)=\\frac12[F_2(a+b)+F_2(|a-b|)]-F_2(a)-F_2(b)$. Then

$$0\\le-S(a,b)\\le\\tfrac65F_2(a)F_2(b),\\qquad -S(a,b)\\le\\min(a,b),$$

and the constant $6/5$ is the best possible.
(b) At every $T>0$, for all independent $A,B$ as above,

$$0\\le V_T(A,B)\\le\\min\\Big\\{\\frac{12}{5T}X(A)X(B),\\ E\\min(|J_A|,|J_B|)\\Big\\}. \\tag{2}$$

(c) On finite graphs, $V_T(A,B)\\to V_0(A,B)=E\\min(|J_{A,0}|,|J_{B,0}|)$ as $T\\to0$.
(d) Under (S'), for two connections between sites at distance $r$, $V_0(A,B)/(X_0(A)X_0(B))\\asymp r^{\\theta}$.
(e) In the critical sector of the RFIM, which is $q=1$ with $J_A,J_B\\ge0$, the same quantity is zero at every $T$.

*Proof.* (a) The partial fractions of $\\coth$ give $F_2(a)=\\sum_{k\\ge1}\\varphi_k(a)$ with $\\varphi_k(a)=2a^2/(a^2+k^2\\pi^2)$. Put $x=a^2/(k\\pi)^2$, $y=b^2/(k\\pi)^2$, $p=xy$, $s=1+x+y$. Then $\\varphi_k(a)=2x/(1+x)$. The contribution of $k$ to $-S$ is
$$2\\Big[1-\\frac1{1+x}-\\frac1{1+y}+\\frac{s}{s^2-4p}\\Big]=\\frac{2p}{s+p}\\Big[1+\\frac{s+4}{s^2-4p}\\Big].$$
For the first form use $\\frac1{1+(\\sqrt x+\\sqrt y)^2}+\\frac1{1+(\\sqrt x-\\sqrt y)^2}=\\frac{2s}{s^2-4p}$. For the second use $(p-1)(s^2-4p)+s(s+p)=p(s^2-4p+s+4)$ and $(1+x)(1+y)=s+p$. Now $s^2-4p=1+2(x+y)+(x-y)^2\\ge2s-1>0$. So the contribution is nonnegative. Since $(s+4)/(2s-1)\\le5$ for $s\\ge1$, it is at most $12p/(s+p)=3\\varphi_k(a)\\varphi_k(b)$. Hence $-S\\le3\\sum_k\\varphi_k(a)\\varphi_k(b)$.
Let $w_k(a)=\\varphi_k(a)/F_2(a)$, which is a probability distribution on $k$, proportional to $1/(a^2+k^2\\pi^2)$. Each $w_k(a)$ decreases in $k$. For $a'>a$ the ratio $w_k(a')/w_k(a)$ increases in $k$, so $w(a')$ is stochastically larger than $w(a)$. Therefore $\\sum_kw_k(a)w_k(b)$ decreases in $a$ and in $b$. Its supremum is the limit $a,b\\to0$, where $w_k=6/(\\pi^2k^2)$ and the sum is $\\frac{36}{\\pi^4}\\cdot\\frac{\\pi^4}{90}=\\frac25$. This gives $-S\\le3\\cdot\\frac25F_2(a)F_2(b)$. For $a,b\\to0$, $F_2(a)=a^2/3-a^4/45+\\dots$ gives $-S=\\frac2{15}a^2b^2+\\dots$ and $F_2F_2=\\frac19a^2b^2+\\dots$, with ratio $6/5$.
For the last bound let $a\\ge b$. $F_2''(a)=2\\,\\mathrm{csch}^2(a)F_2(a)\\ge0$, so $F_2$ is convex and $F_2(a)\\le\\frac12[F_2(a+b)+F_2(a-b)]$. So $-S\\le F_2(b)\\le F_1(b)=b$.
(b) With the sign average, $V_T=\\frac T2E[-S(2|J_A|/T,2|J_B|/T)]$. Insert (a) and use independence, $\\frac T2\\cdot\\frac65\\cdot(\\frac2T)^2=\\frac{12}{5T}$.
(c) $\\frac T2F_2(2x/T)\\to x$ locally uniformly in $x\\ge0$, and $|a|+|b|-\\frac12(|a+b|+|a-b|)=\\min(|a|,|b|)$. Use Lemma 4 and dominated convergence with the bound $\\min(|J_A|,|J_B|)\\le S_i$.
(d) For the density of (S'), $E\\min(|J_A|,|J_B|)\\propto r^{-2(D-4+\\bar\\eta)}r^{-\\theta}$ and $E|J_A|\\,E|J_B|\\propto r^{-2(D-4+\\bar\\eta)}r^{-2\\theta}$.
(e) $F_1(a)=a$ is linear, so $F_1(a+b)-F_1(a)-F_1(b)=0$. ∎

**Reading.** At $T=0$ the loop part of the critical function, measured in units of the critical functions of its two arms, grows as $r^\\theta$. This growth moves the upper critical dimension from 6 to 8 and produces the fixed point below 8. At any $T>0$ it is cut off at $12/(5T)$. The cut is reached at $r\\sim T^{-1/\\theta}$. Unlike the splitting of Section 2, this concerns only the critical replicon function, and it is absent for the critical function of the RFIM.

## 4. The crossover function at tree level

**Lemma 5 (moment eigenvalues).** Consider a long chain with unit couplings $|J|=1$ and independent total side fields with a symmetric, smooth, positive density $Q$. Let $\\lambda$ be the top eigenvalue and $\\psi$ the eigenvector of the symmetric kernel $Q(v-u)$ on $[-1,1]$. Then the functions $K_q$ of the chain decay as $\\lambda_q^L$ with

$$\\lambda_q=\\lambda\\big(1-\\tfrac{aT}2H_{q-1}+O(T^2)\\big),\\qquad a=\\frac{\\psi(1)^2+\\psi(-1)^2}{\\int\\psi^2}.$$

*Proof.* By Lemma 1 the field integral of $c^q$ along a chain is a product of $q$-th powers of the responses $\\hat u'$. So $K_q$ is given by the powers of the operator $(\\mathcal T_q\\phi)(u)=\\int dh\\,Q(h-u)\\,\\hat u'(h)^q\\,\\phi(\\hat u(h))$, where here $\\hat u(h)$ and $\\hat u'(h)$ are taken in the units of the fields. At $T=0$ the response is 1 for $|h|<1$ and 0 otherwise, and $\\hat u(h)=h$ inside. So $\\mathcal T_q$ is the kernel $Q$ on $[-1,1]$ for every $q$. At small $T$ the response differs from the step only near $h=\\pm1$, and $\\int(\\hat u'^q-1_{|h|<1})dh=TF_q(2/T)-2=-TH_{q-1}$ up to exponentially small terms, half at each edge, by Lemma 3. First-order perturbation theory for the simple top eigenvalue gives $\\delta\\lambda_q=-\\frac T2H_{q-1}\\sum_\\pm\\psi(\\pm1)\\int Q(\\pm1-u)\\psi(u)du/\\int\\psi^2$, and $\\int Q(\\pm1-u)\\psi(u)du=\\lambda\\psi(\\pm1)$. ∎

On the Bethe lattice the density $Q$ also depends on $T$, but only at order $T^2$, because the rounding of $\\hat u$ is odd about each edge.

At $T=0$ the law of $J$ on a chain of length $L$ is, for large $L$, $c\\,\\lambda^La^2L^2e^{-aL|J|}$ for the nonzero part (Eq. 6 of the source in Fourier space, and Eq. 88 of arXiv:1308.2037, where $a$ is called $\\rho$). So $X_0=c\\lambda^L$, $M_0/M_1=aL$, and by Theorem 2(c)

$$\\frac{V_0}{X_0(A)X_0(B)}=\\frac{aL_AL_B}{L_A+L_B}. \\tag{3}$$

With $r^2\\sim L$ this is $r^{\\theta}$ with $\\theta=2$. At $T>0$ write $R=V_T/(X(A)X(B))$. By (2), $R\\le12/(5T)$. By (3), $R$ starts as $aL_AL_B/(L_A+L_B)$. In the scaling limit $T\\to0$, $L\\to\\infty$ the lengths and $T$ enter through $J/T$ with $J\\sim1/(aL)$, so $TR$ is a function of $aTL_A$ and $aTL_B$. The check program computes it. It starts with slope $a/2$ for equal arms (slope 0.2997 measured at $T=0$, and $a/2=0.2976$ from the formula of Lemma 5), and it saturates at the value $12/5$. The approach to a function of $TL$ has corrections of order $T$ (at $TL=4$: 1.263, 1.185, 1.147 for $T=0.1,0.05,0.025$). The temperature enters the critical sector through $TL=T\\xi^2$, which grows. So $y_T=2$ at leading order.

The plateau is exactly $12/5$ because for $aTL\\gg1$ all $J$ are small against $T$ in the modes that survive, and there $-S/(F_2F_2)\\to6/5$.

## 5. One loop at $T>0$, the eigenvalue and the basin

Measure $J$ and $T$ in units in which $a=1$. In the one-loop calculation of the source only one diagram contributes to $\\chi_2$: two cubic vertices joined by two arms. At $T>0$ it is obtained in the same way, with the arms of Section 4. The legs factor out. After integration over the field at a site between two connections, $\\int dg\\,F_q(2|J_{12}(g)|/T)=T\\,F_q(2|J_1|/T)F_q(2|J_2|/T)$, which follows from Lemma 1 and the chain rule for responses. The density of the vertex fields may be taken at zero, because all effective couplings are of order $1/L$ and $T$ is small. These are the approximations of Eq. 6 of the source. The part of the law of an arm with $J=0$ cancels the connected mass, as in Eq. 5, and $S(a,0)=0$. So for each $q$ the normalized function $\\hat\\chi_q$ satisfies

$$\\hat\\chi_q(k)^{-1}=k^2+m_{0,q}^2+\\frac g{2(4\\pi)^{D/2}}\\int\\!\\!\\int dL_AdL_B\\,\\frac{V^{(q)}(L_A,L_B)}{(L_A+L_B)^{D/2}}\\,e^{-k^2L_AL_B/(L_A+L_B)},\\quad m_{0,q}^2=t+\\tfrac T2H_{q-1}, \\tag{4}$$

where $V^{(q)}$ is the quantity of Section 3 with $F_q$ in place of $F_2$.

**Check 1, $T=0$.** $V=e^{-m^2(L_A+L_B)}L_AL_B/(L_A+L_B)$. With $m=1/\\xi$ defined from the $k^2$ term, $\\chi_2=m^{-2}(1+\\frac u2(4\\pi)^{-D/2}I_4)$ with $I_4=\\int\\int L_A^2L_B^2(L_A+L_B)^{-D/2-2}e^{-(L_A+L_B)}=\\frac1{30}\\Gamma(\\frac\\epsilon2)$ and $u=gm^{D-8}$. This is Eq. 28 of the source.

**Check 2, first order in $T$.** By Theorem 1 and Lemma 4, applied to the arms, $V^{(q)}=V_0-\\frac T2H_{q-1}L_AL_Be^{-t(L_A+L_B)}+o(T)$. So the coefficient of $-\\frac T2H_{q-1}$ in $\\hat\\chi_q(0)$ is $\\hat\\chi^2[1-\\frac g2(4\\pi)^{-D/2}\\int\\int L_AL_B(L_A+L_B)^{-D/2}e^{-t(L_A+L_B)}]$. The integral gives $I_2=\\frac1{12}\\Gamma(\\frac\\epsilon2)$, and the result is $m^{-4}(1+u(4\\pi)^{-D/2}(I_4-I_2))$. This is the published one-loop disconnected susceptibility (Eq. 30), as Theorem 1 requires. So (4) is a calculation at $T>0$ that reproduces two independent published results.

**Eigenvalue to first order in $\\epsilon$.** By Check 2 the relative size of the thermal term is $T\\,m^{-2}(1+u(4\\pi)^{-D/2}(\\frac12I_4-I_2))=T\\,m^{-2}(1-\\frac u{15}(4\\pi)^{-D/2}\\Gamma(\\frac\\epsilon2))$. Here $u\\propto(m^2)^{-\\epsilon/2}$, $\\frac\\epsilon2\\Gamma(\\frac\\epsilon2)\\to1$, and $\\lambda_c=\\frac{15}8(4\\pi)^4\\epsilon$. The logarithmic derivative with respect to $m^2$ at the fixed point is $-1+\\frac1{15}\\cdot\\frac{15}8\\epsilon=-1+\\frac\\epsilon8$. So the renormalized temperature is $T\\xi^{2-\\epsilon/4}$. To all orders its exponent is $\\theta=2+\\eta-\\bar\\eta$ by Theorem 1 and (0), with the same factor $H_{q-1}$ for all $q$. So $T$ is a single scaling perturbation with this exponent.

**It acts on the critical sector.** In (4) with $q=2$ write $V=e^{-m^2(L_A+L_B)}R$, with $m^2=t+\\frac T2$ the replicon mass. $R$ does not depend on $t$. So a shift of the critical field is already absorbed in $m$, and what remains is the change of $R$ from (3) to at most $12/(5T)$. Let $Q=\\partial\\ln\\chi_2/\\partial\\ln m^2$, which is $-1+\\eta/2$ at a fixed point. From (4),

$$T=0:\\quad Q+1=-\\frac{g\\,\\Gamma(5-\\frac D2)}{60(4\\pi)^{D/2}}\\,m^{D-8},\\qquad T>0,\\ 6<D<8:\\quad|Q+1|\\le\\frac{g\\,\\Gamma(4-\\frac D2)}{5(4\\pi)^{D/2}}\\,\\frac{m^{D-6}}T .$$

(The second line uses $\\int\\int L_AL_B(L_A+L_B)^{-D/2}m^2e^{-m^2(L_A+L_B)}=\\frac16\\Gamma(4-\\frac D2)m^{D-6}$.) At $T=0$ the loop grows as $\\xi^{8-D}$ and is stopped only by the fixed point, where $Q+1=-\\epsilon/32$, that is $\\eta=-\\epsilon/16$. At $T>0$ it decays as $\\xi^{-(D-6)}$ once $T\\xi^2\\gg1$. So an arbitrarily small $T$ changes the critical function itself at large scale. Temperature is relevant at the fixed point, with positive eigenvalue for small $\\epsilon$.

**Inputs for the value.** The sign and the leading value 2 follow from Theorem 2 and the one-loop formula (4). The correction $-\\epsilon/4$ is the one-loop exponent of the thermal perturbation computed above. That the argument of the crossover function in the critical sector is the same variable $T\\xi^\\theta$ beyond leading order follows from Theorem 2(d) and (2) for arms that contain loops, and this uses (S'), the scaling law of $J$ at $T=0$. No scaling assumption at $T>0$ is made.

**First order at fixed $\\xi$.** At one loop the term linear in $T$ of $R$ cancels: $(1-\\frac T2(L_A+L_B))e^{\\frac T2(L_A+L_B)}=1+O(T^2)$. This reflects $1/\\nu=\\theta$ at order $\\epsilon$: in the function $q=2$ alone the linear term looks like a shift of the critical field. The dependence on $T\\xi^\\theta$ is then seen in the full function $R$ and not in its first derivative.

**The basin.** Take a critical branch $H_c(T)$ that ends at the $T=0$ critical point. For $T\\xi^\\theta\\ll1$ the loop is that of the $T=0$ theory and the flow is near the fixed point. At $\\xi_T\\sim T^{-1/\\theta}$ the coupling of the critical sector is still of order $\\epsilon$. Beyond $\\xi_T$ the loop is bounded by the ordinary cubic bubble with coupling $\\frac{12}{5T}g$, by (2). For $6<D<8$ this is irrelevant, and the dimensionless strength decays as $(\\xi/\\xi_T)^{-(D-6)}$ from a value of order $\\epsilon$. So for small $\\epsilon$ the branch flows to the Gaussian fixed point of the finite-temperature theory, with $\\nu=1/2$, $\\eta=0$. This fixed point is known to be stable for $D>6$ with a finite basin (arXiv:1102.1675). Every point of the branch with $T>0$ near the endpoint leaves the $T=0$ fixed point. Only the endpoint is in its basin. So the nearby branch is **not** in the same basin.

**Comparison with the RFIM.** There the splitting of the non-critical moments also depends on $T\\xi^\\theta$, but by Theorem 2(e) the loop part of the critical sector $q=1$ that is considered here vanishes at all $T$, and Lemma 5 gives $\\lambda_1=\\lambda+O(T^2)$. The mechanism that makes $T$ relevant in the spin glass is absent. This agrees with the accepted irrelevance of temperature in the RFIM. We do not compute its eigenvalue $-\\theta$ here.

**Crossover exponent.** $\\nu\\theta=(\\frac12+\\frac\\epsilon{16})(2-\\frac\\epsilon4)=1+O(\\epsilon^2)$. The $T=0$ behaviour is seen for $t\\gg T^{1/(\\nu\\theta)}$.

**What is not covered.** The flow argument is perturbative in $\\epsilon$, as is the fixed point. For $D\\le6$ the bound (2) still removes the $T=0$ growth, but the finite-temperature cubic coupling is then itself relevant and the destination is unknown. The existence of a $T>0$ transition is not shown.

'''
dic='''## 7. Dictionary

All sums run over the sites other than $i$. Write $\\chi_2(T)=\\sum_jE[c_{ij}^2]$ (the replicon susceptibility), $\\chi_3(T)=\\sum_{jk}E[c_{ij}c_{jk}c_{ki}]$ and $\\chi_W(T)=\\sum_jW_{ij}$.

| finite-$T$ combination | limit $T\\to0$ | scaling in the window | gives |
|---|---|---|---|
| $\\chi_2/(a_2T)$ and its correlation length | $\\sum_jP_2$ | $\\xi^{2-\\eta}$, $\\xi\\sim t^{-\\nu}$ | $\\nu,\\eta$ |
| $\\frac{12}5\\chi_W/T^2$ | $\\sum_jN_0$ | $\\xi^{4-\\bar\\eta}$ | $\\bar\\eta$ directly |
| $\\chi_W/(T\\chi_2)$ | ratio of the sectors | $\\xi^{\\theta}$ | $\\theta$, without hyperscaling |
| $T\\chi_3^2/\\chi_2^3$ | $T=0$ ratio times a constant | $\\xi^{D-\\theta}$ for $D<8$ | $\\theta$ again, with the hyperscaling relation (Eqs. 15 to 19 of the source, which proposes this ratio) |
| $\\xi^{-D}\\chi_W\\chi_3^2/\\chi_2^4$ | renormalized coupling, Eq. 21 of the source | constant | test of the fixed point |

**What is proved and what is input.** The limits are Theorems 3 and 4, at fixed finite size. The scaling column is the $T=0$ scaling of the source. $\\bar\\eta$ is tested by $\\bar\\eta=2+\\eta-\\theta$ with the three exponents measured separately. All powers of $T$ cancel in the last row.

**Window.** The exponents can be read for $\\xi,L\\ll T^{-1/\\theta}$, that is for $t\\gg T^{1/(\\nu\\theta)}$, or from data taken at fixed $TL^\\theta$. The size of the window follows from Sections 2 and 5. That all corrections form one function of $T\\xi^\\theta$ is the usual scaling hypothesis beyond the orders computed here. For $\\xi\\to\\infty$ at fixed $T>0$ these combinations do not give the $T=0$ exponents. For small $\\epsilon$ they give the Gaussian ones. This differs from the expectation in the source that $\\nu$, $\\eta$ and $\\chi_3^2/\\chi_2^3$ measured on the $T>0$ line have the $T=0$ exponents.

**Parameter-free test.** At small $TL^\\theta$ the deviations of $E[c^2]/(a_2T)$ and $E[c^4]/(a_4T)$ from their common limit are in the ratio $H_1:H_3=6:11$ (Theorem 3).

**Number of replicas.** $c^2$ needs at most 4 replicas, $c_{ij}c_{jk}c_{ki}$ at most 6, and $c^4$ at most 8.

## 8. Relation to earlier work

- arXiv:2502.21089 gives the $T=0$ fixed point and states as "common folklore" that $\\theta>0$ makes temperature irrelevant. It says that "Apparently there are no finite temperature correlations that tend to the disconnected zero-temperature correlations". Theorem 3 gives one.
- arXiv:2602.03488 (Sec. V) calls it "a crucial point" whether the fixed point is attractive on the finite-temperature critical line.
- arXiv:2103.17080 asks if temperature is irrelevant. Its supplement shows that the three eigenvalues merge at $T=0$, that only the replicon is critical at $T>0$, that the limits do not commute, and that the $T>0$ loop of the highly connected model has the usual form. It contains the constants 2, 8/3, 46/15, which are integrals of the same kind as $H_{q-1}$. It gives no eigenvalue for $T$ and no crossover at small $T$.
- arXiv:1308.2037 treats the RFIM on the Bethe lattice. It has the $T=0$ law of the effective coupling on a chain (Eqs. 87 and 88), the number of pairs with nonzero coupling that is linear in the distance (Eq. 91), the spectrum of moments at $T>0$, and the gauge map to the $\\pm J$ spin glass in a field. So the tree-level input (3) and the linear growth of $M_0/M_1$ are known from there. We found no expansion of the moment spectrum in $T$ with harmonic numbers, no field-integrated identity and no loop term in the parts read.
- arXiv:1102.1675 gives the stability and the finite basin of the Gaussian fixed point for $D>6$.
- Public issue #6108 assumed that energies grow and wrote $y_T=-\\theta$.
- Public issue #7540 noted $\\xi_T\\sim T^{-1/\\theta}$ as a heuristic estimate for a thermal window, and kept $y_T<0$ as an assumption.
- Public issue #18661 gave the first finite-temperature estimator of the disconnected density, from the product of the four pair probabilities minus one-site terms. It isolates $J_0=0$. The function $W$ isolates $J_0\\neq0$, uses connected functions only and needs no subtraction of one-site terms. That issue states that it does not settle the relevance of temperature or the basin.
- New here: Lemma 2, Theorem 1, Theorem 2 with the sharp constant, the one-loop formula (4) at $T>0$, the sign and value of $y_T$ and the exit from the basin, and the function $W$.
'''
t4=t4.replace('\\tag{3}','\\tag{5}')
open(p,'w').write(head+lem+sec2+core+t4+dic)
PY
python3 -I /tmp/p4481.py; cd out; grep -n ";" proof.md | grep -v '\\;' | head; grep -n '\\;\|Theorem 5\|(3)' proof.md | cut -c1-160; grep -n "^## \|^\*\*Theorem\|^\*\*Prop" proof.md | cut -c1-90; sed -n '78,92p' proof.md | cut -c1-500
````

### TOOL RESULT  2027-01-02T04:27:19

````
149:With $r^2\sim L$ this is $r^{\theta}$ with $\theta=2$. At $T>0$ write $R=V_T/(X(A)X(B))$. By (2), $R\le12/(5T)$. By (3), $R$ starts as $aL_AL_B/(L_A+L_B)$. 
167:**It acts on the critical sector.** In (4) with $q=2$ write $V=e^{-m^2(L_A+L_B)}R$, with $m^2=t+\frac T2$ the replicon mass. $R$ does not depend on $t$. So 
253:- arXiv:1308.2037 treats the RFIM on the Bethe lattice. It has the $T=0$ law of the effective coupling on a chain (Eqs. 87 and 88), the number of pairs with
3:## 0. Setting, inputs and answer
33:## 1. Exact identity at every temperature
68:## 2. First order in temperature on any finite graph
80:**Theorem 1.** In cases (G) and (U), for every finite connected graph, all $i\ne j$ and
98:## 3. The critical sector: two parallel connections
110:**Theorem 2.** (a) For all $a,b\ge0$ let $S(a,b)=\frac12[F_2(a+b)+F_2(|a-b|)]-F_2(a)-F
135:## 4. The crossover function at tree level
153:## 5. One loop at $T>0$, the eigenvalue and the basin
185:## 6. Finite-temperature functions that tend to the two sectors
197:**Theorem 3.** In case (G) on any finite connected graph, for even $q\ge2$,
210:**Theorem 4 (three and more sites).** In case (G), for distinct sites $i,j,k$ on a fin
222:**Proposition 1 (limit of use of the estimators).** At every $T>0$, $\hat M_0/\hat M_1
228:## 7. Dictionary
248:## 8. Relation to earlier work
Let $K_q(T)=E\big|\int\int du\,du'c_{ij}^q\big|=a_qT^2E\,F_q(2|J|/T)$. For even $q$ the modulus is not needed.

**Theorem 1.** In cases (G) and (U), for every finite connected graph, all $i\ne j$ and all $q\ge1$,

$$\frac{K_q(T)}{2a_qT}=M_1-\frac T2H_{q-1}M_0+o(T)\qquad(T\to0).$$

*Proof.* By Lemma 2 the left side is $\frac T2E[F_q(2|J|/T)]=E|J|-\frac T2E[(F_1-F_q)(2|J|/T)]$. The first term is $M_1+O(T^2)$ by Lemma 4. In the second term the integrand is bounded by $q-1$. If $J_0\ne0$ then $|J|/T\to\infty$ and the integrand tends to $H_{q-1}$. If $J_0=0$ then $J/T\to0$ by Lemma 4 and it tends to 0. Dominated convergence gives $H_{q-1}P(J_0\ne0)$. ∎

**Corollary 1.** (a) The term of first order in $T$ of every normalized connected moment is exactly $-\frac12H_{q-1}$ times the $T=0$ disconnected sector.
(b) For $q=1$ there is no linear term.
(c) The ratio $\rho(T)=\frac{K_4/a_4}{K_2/a_2}$ equals 1 at $T=0^+$ on every graph, at every distance and every field strength, and

$$-\partial_T\rho\,\big|_{T=0^+}=\frac5{12}\,\frac{M_0}{M_1}. \tag{1}$$

*Proof.* $H_3-H_1=5/6$. Divide the two expansions of Theorem 1. ∎
````

### TOOL CALL Bash  2027-01-02T04:28:10

````
command:
cd /WORK; python3 -I - <<'E'
import json,re
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("On the chains of the check program it already shows at a few percent for $TL\\approx0.15$.","On a chain, where $r^2\\sim L$, the full crossover at $TL$ of order one is computed in Section 4.")
r("Theorems 1 to 4 are proved without scaling assumptions.","Theorems 1 to 4 are proved without scaling assumptions, except part (d) of Theorem 2, which uses (S').")
open(p,'w').write(s)
v='out/verify.py'; t=open(v).read()
a='''    # glue two independent loop graphs'''
assert t.count(a)==1
t=t.replace(a,'''    # series composition at a middle site with a flat field: int dg F_q(j12(g)) = T F_q(j1) F_q(j2)
    T, dev = 0.4, 0.0
    lc = lambda z: T * np.logaddexp(z / T, -z / T)
    for J1, J2 in ((0.3, 0.7), (1.0, 0.15)):
        gg = np.arange(-14, 14, 0.01)
        J12 = (lc(gg + J1 + J2) + lc(gg - J1 - J2) - lc(gg + J1 - J2) - lc(gg - J1 + J2)) / 4
        for q in (1, 2, 3, 4):
            rhs = T * F_quad(q, 2 * J1 / T)[0] * F_quad(q, 2 * J2 / T)[0]
            dev = max(dev, abs(F_quad(q, 2 * abs(J12) / T).sum() * 0.01 / rhs - 1))
    check(3, "series composition factorizes for q=1..4 (used for the legs in the one-loop formula)", dev < 1e-6, f"{dev:.1e}")
'''+a)
open(v,'w').write(t)

open('out/README.md','w').write('''# PC-4481: temperature at the zero-temperature spin-glass fixed point in a field

**Answer. No, temperature is not irrelevant. In the M-layer expansion, at leading order in eps = 8 - D, it is relevant, with y_T = theta = 2 - eps/4 + O(eps^2). The T>0 critical branch near the endpoint is not in the basin of the zero-temperature fixed point. It leaves it at a length of order T^(-1/theta), and for small eps it goes to the Gaussian fixed point.**

The reason lies in the loops of the critical (replicon) sector. At T=0 the interaction of two parallel connections, in units of their own critical functions, grows as r^theta. This growth is what produces the fixed point below D=8. At every T>0 it is bounded by 12/(5T). In the random-field Ising model the same quantity is zero in the critical sector at every T, so the mechanism is absent there.

## Claims

Notation: c is the connected correlation of two sites, J(T) is the effective coupling of the two sites at temperature T, J0 is its value at T=0, a_q is the integral of sech^(2q), H_n is the harmonic number, M0 = P(J0 != 0) is minus the integrated disconnected sector, M1 = E|J0| is the connected sector.

1. **Exact identity.** For every sample, every graph and every T>0, the integral of c^q over the two local fields is a_q T^2 sgn(J)^q F_q(2|J|/T), with F_1 = a, F_2 = a coth a - 1 and F_(q+1) = coth(a) F_q - F_q'/q.
2. **First order in T.** On every finite graph, K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T), where K_q is the disorder average of claim 1. The remainder is not uniform in the distance. The law holds for the random-field Ising model too, so it does not decide relevance by itself.
3. **Critical sector.** For two independent parallel connections A and B, the replicon function X satisfies 0 <= X(A) + X(B) - X(AB) <= (12/(5T)) X(A) X(B) at every T>0, where AB is the joined graph. The constant comes from the sharp inequality with 6/5. As T -> 0 the middle term tends to E min(|J_A|,|J_B|).
4. **Eigenvalue and basin (one loop).** The one-loop formula at T>0 reproduces the published T=0 susceptibility and, at first order in T, the published disconnected one. It gives y_T = theta = 2 - eps/4 + O(eps^2). For 6 < D < 8 and any T>0 the loop correction to the exponent of the replicon susceptibility decays as xi^(-(D-6))/T, while at T=0 it grows as xi^(8-D). So the nearby T>0 branch is not in the basin.
5. **Dictionary.** As T -> 0: E[c^2]/T gives the connected function (nu, eta). E[c_ij c_jk c_ki]/T gives the three-point function, and T chi_3^2/chi_2^3 ~ xi^(D-theta) gives theta. W = (3/4)E[c^2] - (35/32)E[c^4], divided by T^2, tends to the disconnected sector and gives etabar directly. W/(T E[c^2]), with both summed over sites, grows as xi^theta. This holds for xi, L << T^(-1/theta).

## What is proved, what is used, what stays open

- Claims 1, 2, 3 and the limits in claim 5 are theorems. Plain averages in claim 5 need Gaussian random fields. For Gaussian couplings in a uniform field the limits are proved with averages over a probe field.
- Claim 4 is a perturbative calculation at leading order in eps, like the fixed point itself. It uses the diagram and the small-coupling approximations of the source paper. It is not a mathematical proof.
- The sign of y_T and its leading value 2 follow from claim 3 and the one-loop formula. The term -eps/4 is the one-loop exponent of the thermal perturbation. That the critical sector depends on the same variable T xi^theta beyond leading order uses the zero-temperature scaling law of J (Eq. 7 of the source).
- The scaling of the combinations in claim 5 is the zero-temperature scaling of the source, carried over by the proved limits.
- Open: orders beyond those computed, the destination of the flow for D <= 6, and the existence of a T>0 transition in a given finite dimension.

## Closest earlier results

- Angelini, Palazzi, Parisi, Rizzo (arXiv:2502.21089): the T=0 fixed point. Irrelevance of T is quoted there as common folklore, and no finite-temperature function for the disconnected sector was known to them.
- Angelini et al. (arXiv:2103.17080): the three eigenvalues merge at T=0, only the replicon is critical at T>0, and the limits do not commute. No eigenvalue for T.
- Morone, Parisi, Ricci-Tersenghi (arXiv:1308.2037): random-field Ising model on the Bethe lattice, with the T=0 law of J on a chain, the linear number of pairs with nonzero J, the moment spectrum at T>0, and the gauge map to the spin glass.
- Public issue #18661 (accepted): first finite-temperature estimator of the disconnected density, by a different combination. It leaves relevance and basin open.
- Public issue #7540 (accepted): the length T^(-1/theta) as a heuristic, with irrelevance of T assumed.
- Public issue #6108 (not accepted): y_T = -theta by assumption.
- New here: the identity, the first-order law, the sharp bound in the critical sector, the one-loop formula at T>0 with the sign and value of y_T, the exit from the basin, and the connected-only estimator W.

## Reproduce

`python3 -I verify.py` (numpy only, about 15 seconds). Output in `check_output.txt`. The program tests the claims by full enumeration of graphs with loops, by a transfer calculation on chains up to length 160, and in exact fractions. It includes random-field Ising controls. PASS means that these tests passed. The arguments are in `proof.md`.
''')
title="No: temperature is relevant at the T=0 spin-glass fixed point (one loop, y_T=2-eps/4), T>0 branch leaves it"
print(len(title))
d=json.load(open('out/summary.json'))
d.update(title=title,claim="full solution",[setup field],[setup field])
d["open_part"]="The whole question, within the eps = 8 - D expansion in which the fixed point is defined: the scaling of a small temperature, whether the nearby finite-temperature branch is in the basin, and which finite-temperature replica functions recover nu, eta, theta and eta-bar."
d["result"]=("Temperature is relevant at the zero-temperature fixed point, with $y_T=\\theta=2-\\epsilon/4+O(\\epsilon^2)$, in a one-loop M-layer calculation at $T>0$. "
"The decisive step is in the critical replicon sector: for two independent parallel connections A and B with replicon functions $X$, we prove $0\\le X(A)+X(B)-X(AB)\\le(12/(5T))X(A)X(B)$ at every $T>0$, while at $T=0$ the same quantity, in units of $X(A)X(B)$, grows as $r^{\\theta}$. "
"So for $6<D<8$ the loop correction to the exponent grows as $\\xi^{8-D}$ at $T=0$ but decays as $\\xi^{-(D-6)}/T$ at any $T>0$. "
"Hence the nearby part of a $T>0$ critical branch is not in the same basin: it leaves the fixed point at a length of order $T^{-1/\\theta}$, and for small $\\epsilon$ it flows to the Gaussian fixed point. "
"In the random-field Ising model the same quantity vanishes in the critical sector at every $T$, so the mechanism is absent there. "
"An exact identity gives, on every finite graph, the normalized moment of order $q$ of the connected correlation $c$ as $E|J_0|-(T/2)H_{q-1}P(J_0\\neq0)+o(T)$, with $J_0$ the effective coupling at $T=0$. "
"For $\\xi\\ll T^{-1/\\theta}$, $E[c^2]/T$ gives $\\nu$ and $\\eta$, $T\\chi_3^2/\\chi_2^3\\sim\\xi^{D-\\theta}$ gives $\\theta$, and $W=(3/4)E[c^2]-(35/32)E[c^4]$ divided by $T^2$ tends to the disconnected sector and gives $\\bar\\eta$ directly. "
"The eigenvalue and the basin statement are perturbative in $\\epsilon$, as is the fixed point.")
d["checker_note"]="verify.py tests the identity, the sharp bound and the low-temperature limits by full enumeration on 8-site graphs with loops, the crossover of the loop term on chains up to length 160, and the one-loop coefficients in exact fractions, with negative controls and random-field Ising controls. The theorems are proved in proof.md, and the one-loop step is derived there."
d["sources"].insert(3,"Morone, Parisi, Ricci-Tersenghi, arXiv:1308.2037, https://arxiv.org/abs/1308.2037, zero-temperature law of the effective coupling (Eqs. 87 to 91), gauge map to the spin glass (Sec. VI)")
d["notes"]=[
"Method: exact two-site identity, sharp inequality for two parallel connections in the replicon sector, and the one-loop M-layer formula at T>0.",
"Proved: the identity, the first-order law in T, the bound at every T>0, and the low-temperature limits of the estimators. Plain averages need Gaussian random fields, and for a uniform field with Gaussian couplings a probe field is used.",
"Perturbative, not a theorem: the eigenvalue and the basin statement (leading order in eps, same diagram and approximations as the source). That T xi^theta is the variable of the critical sector beyond leading order uses the T=0 scaling law of the effective coupling, Eq. 7 of arXiv:2502.21089.",
"The first-order law also holds for the random-field Ising model and does not decide relevance alone. The loop term of the critical sector does.",
"Open: higher orders, the destination of the flow for D <= 6, the existence of a T>0 transition in a given dimension.",
"Closest earlier results: arXiv:2502.21089 (irrelevance as folklore), arXiv:2103.17080 (eigenvalue degeneracy at T=0, limits do not commute), arXiv:1308.2037 (law of the effective coupling in the random-field Ising model), #18661 (different estimator, relevance left open), #7540 (heuristic length). New: the identity, the sharp bound, the one-loop formula at T>0 with the sign and value of y_T, the exit from the basin, the connected-only estimator W.",
"A doctoral thesis by S. Palazzi (Sapienza, 2025) on the same expansion could be read only in abstract. The abstract names the zero-temperature case."]
json.dump(d,open('out/summary.json','w'),indent=1)
l=open('out/log.md').read()
l=l.replace("- 2027-01-02, first hour. Changed","- 2027-01-02, between 03:54 and 04:01 UTC. Changed")
l=re.sub(r"- 2027-01-02\. ","- 2027-01-02, between 04:01 and 04:08 UTC (exact time not recorded). ",l)
open('out/log.md','w').write(l)
E
cat >> out/sources.md <<'E'
- 2027-01-02, https://arxiv.org/abs/1308.2037 : F. Morone, G. Parisi, F. Ricci-Tersenghi, Large Deviations of Correlation Functions in Random Magnets. Read: abstract, introduction, Sec. V (Eqs. 60 to 92), Sec. VI. Used: T=0 law of the effective coupling on a chain, linear number of pairs with nonzero coupling, gauge map to the spin glass in a field.
- Issues 18661, 7540 and 6108 were read from the public issue pages and the linked repositories. From 18661: the estimator with the factor 144/T^2, and the note that it "does not establish temperature irrelevance, the positive-temperature basin". From 7540 (solution, Sec. 5): the estimate xi_T ~ T^(-1/theta) as a heuristic, and y_T < 0 as an assumption.
E
cat >> out/log.md <<E
- 2027-01-02 04:18 UTC. Independent report received. Main objection: the first-order law in T holds for the random-field Ising model too, where temperature is irrelevant, so it cannot prove relevance. The objection is correct. The old basin argument, a bound on two estimators, had the same defect. Both arguments withdrawn.
- 2027-01-02 04:22 UTC. New route in the critical sector: the loop term of two parallel connections. On chains T times the term is a function of TL and levels off at 12/5. Found and proved the sharp bound with constant 6/5.
- 2027-01-02 04:25 UTC. One-loop formula at T>0. It reproduces the published coefficients I4 and I4 - I2. Added random-field Ising controls, glued graphs and the uniform-field case to verify.py. Read arXiv:1308.2037 and cited it.
- $(date -u '+%Y-%m-%d %H:%M') UTC. Rewrote proof.md, README.md and summary.json. Claim 4 is now stated as a one-loop result. Limits of the order T -> 0 and the inputs are stated.
E
grep -n "^- Gauss\|Morone" out/sources.md | head -3; sed -n '1,24p' /PAPERS/1308.2037.txt | head -24
cd out; time python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep -n "BAD\|CLAIM\|ALL\|series comp" check_output.txt; rm -rf __pycache__; grep -n ";" README.md log.md sources.md summary.json | head; grep -n ";" proof.md | grep -v '\\;' | head -3; grep -nE "notes_plan.md|brief|notes_literature.md|notes.md|notes_review.md" * | head; python3 -I /TOOLS/list_issues.py PC-4481 | tail -1
````

### TOOL CALL WebSearch  2027-01-02T04:28:11

````
query:
Morone Parisi Ricci-Tersenghi "Large Deviations of Correlation Functions in Random Magnets" Random Field Ising Model Bethe lattice authors

mode:
standard
````

### TOOL CALL WebSearch  2027-01-02T04:28:11

````
query:
one-loop M-layer expansion finite temperature spin glass in field crossover upper critical dimension 8 to 6 low temperature replicon parallel paths effective coupling

mode:
standard
````

### TOOL RESULT  2027-01-02T04:28:22

````
107
19:- 2027-01-02, https://arxiv.org/abs/1308.2037 : F. Morone, G. Parisi, F. Ricci-Tersenghi, Large Deviations of Correlation Functions in Random Magnets. Read: abstract, introduction, Sec. V (Eqs. 60 to 92), Sec. VI. Used: T=0 law of the effective coupling on a chain, linear number of pairs with nonzero coupling, gauge map to the spin glass in a field.
# Large Deviations of Correlation Functions in Random Magnets

arXiv:1308.2037 (fetched 2027-01-02)

## Abstract

We present a large deviations theory of the spin-spin correlation functions in the Random Field Ising Model on the Bethe lattice, both at finite and zero temperature. Rare events of atypically correlated variables are particularly important at the critical point: the phase transition is driven by few pairs of strongly correlated spins, while the majority remains basically uncorrelated. At the zero temperature critical point the number of spin pairs correlated over a distance L is shown to be no longer exponential, but only linear in the spins separation.

Full text source: arxiv html

# Large Deviations of Correlation Functions in Random Magnets

F. Morone

Affiliation: Dipartimento di Fisica, Università “La Sapienza”, P.le A. Moro 2, I-00185, Rome, Italy

G. Parisi

Affiliation: Dipartimento di Fisica, INFN – Sezione di Roma1, CNR-IPCF UOS Roma Kerberos, Università “La Sapienza”, P.le A. Moro 2, I-00185, Rome, Italy

F. Ricci-Tersenghi

Affiliation: Dipartimento di Fisica, INFN – Sezione di Roma1, CNR-IPCF UOS Roma Kerberos, Università “La Sapienza”, P.le A. Moro 2, I-00185, Rome, Italy


real	0m10.981s
user	0m10.780s
sys	0m0.192s
rc 0
6:CLAIM 1: PASS  exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)
18:CLAIM 2: PASS  first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)
24:   [ok] series composition factorizes for q=1..4 (used for the legs in the one-loop formula) 8.5e-14
29:CLAIM 3: PASS  sharp bound on the interaction of parallel connections (tested, proved in Theorem 2)
43:CLAIM 4: PASS  one-loop coefficients exact, crossover of the loop core seen on chains (derivation in Sections 4 and 5, leading order in eps)
52:CLAIM 5: PASS  low-temperature limits of the replica observables (tested, proved in Theorems 1, 3 and 4)
54:ALL PASS
2 issue(s) name PC-4481
````

### TOOL RESULT  2027-01-02T04:28:25

````
Web search results for query: "Morone Parisi Ricci-Tersenghi "Large Deviations of Correlation Functions in Random Magnets" Random Field Ising Model Bethe lattice authors"

Links: [{"title":"iris.uniroma1.it","url":"https://iris.uniroma1.it/handle/11573/626025"},{"title":"iris.cnr.it","url":"https://iris.cnr.it/handle/20.500.14243/259703"},{"title":"Large Deviations of Correlation Functions in Random Magnets","url":"https://arxiv.org/pdf/1308.2037"},{"title":"BaityJesi Multifractality 2024","url":"https://iris.uniroma1.it/retrieve/[id]/BaityJesi_Multifractality_2024.pdf"},{"title":"texto completo","url":"https://zaguan.unizar.es/record/132228/files/texto_completo.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2309.06752"},{"title":"Universality and Deviations in Disordered Systems","url":"https://arxiv.org/pdf/0901.1100"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1403.1828"},{"title":"arxiv.org","url":"https://arxiv.org/abs/cond-mat/0002309"},{"title":"New loop expansion for the Random Magnetic Field Ising Ferromagnets at zero temperature","url":"https://arxiv.org/pdf/1906.04437"}]

The search confirms the paper and its authors. It is by F. Morone, Giorgio Parisi, and Federico Ricci-Tersenghi, published in Physical Review B 89:21 (2014), article 214202. The record lists it as "F., Morone" without spelling out the first name, so I would not expand the initial. The arXiv version is 1308.2037.

The paper develops a large-deviations framework for spin-spin correlation functions in the random field Ising model on the Bethe lattice, covering both finite and zero temperature. We present a large deviations theory of the spin-spin correlation functions in the random field Ising model on the Bethe lattice, both at finite and zero temperature.


````

### TOOL RESULT  2027-01-02T04:28:29

````
Web search results for query: "one-loop M-layer expansion finite temperature spin glass in field crossover upper critical dimension 8 to 6 low temperature replicon parallel paths effective coupling"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2602.03488"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/1708.09581v1"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2502.21089"},{"title":"Bethe $M$-layer construction on the Ising model","url":"https://arxiv.org/pdf/2403.01171"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2103.17080v1"},{"title":"Unexpected upper critical dimension for spin glass models in a field predicted by the loop expansion around the Bethe solution at zero temperature","url":"https://arxiv.org/pdf/2103.17080"},{"title":"ar5iv.labs.arxiv.org","url":"https://ar5iv.labs.arxiv.org/html/2502.21089"},{"title":"Critical exponents of the spin glass transition in a field at zero temperature","url":"https://arxiv.org/pdf/2502.21089"},{"title":"web3.arxiv.org","url":"https://web3.arxiv.org/pdf/1708.09581"},{"title":"We gratefully acknowledge support from","url":"https://export.arxiv.org/abs/2103.17080v1"}]

The search turned up the main background for this topic, but not the specific crossover calculation you described.

- **Two upper critical dimensions.** Standard replica field theory at finite temperature gives an upper critical dimension of 6 for the field-driven spin glass transition. A loop expansion around the Bethe lattice at zero temperature instead gives 8 (The Ginzburg criterion, from both the paramagnetic and spin-glass phase, reveals that the upper critical dimension below which mean-field theory fails is $D_\text{U}=8$, at variance with the classic results $D_\text{U}=6$ yielded by finite-temperature replica field theory.). The 8 result is attributed to finite connectivity plus zero temperature (The different outcome follows from two crucial properties: finite-connectivity of the lattice and zero temperature.).
- **Finite-temperature M-layer checks.** Earlier work applied the M-layer construction to spin glass in a field at finite temperature in the high-connectivity limit. There, the results are completely equivalent to the well known ones, found by standard field-theoretical methods. The construction is also used to recover standard loop results for the Ising model.
- **Zero-temperature epsilon expansion.** A 2025 paper uses a first-order 1/M expansion to build an epsilon expansion around D=8 at zero temperature. It reports a new zero-temperature fixed-point associated with the spin glass transition in a field in dimensions $D<8$. The 1/M expansion is the source of the loop diagrams there.
- **Replicon and Bray–Roberts.** The field-theoretic one-loop analysis in a field is due to Bray and Roberts, and it was restricted to the replicon sector, which is the critical eigenvalue sector (limiting at the sector associated with the critical eigenvalue, the so called replicon.).

**Gaps:** None of the results I found discuss parallel replica paths, an effective coupling, or an explicit crossover from D=8 to D=6 as temperature rises. The closest material is the finite-temperature high-connectivity comparison and the zero-temperature D=8 work. For the crossover itself you would need the Angelini/Palazzi/Parisi/Rizzo papers directly, or a search on the Bray–Roberts one-loop calculation.


````

### TOOL CALL Bash  2027-01-02T04:28:41

````
command:
cd /WORK; python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
a="because the rounding of $\\hat u$ is odd about each edge."
assert s.count(a)==1
s=s.replace(a,"because $\\hat u$ changes by an amount of order $T$ on intervals of width of order $T$.")
open(p,'w').write(s)
# independent check of the per-mode algebra in Theorem 2(a)
import random
from fractions import Fraction as F
for _ in range(2000):
    u,v=F(random.randint(0,50),random.randint(1,20)),F(random.randint(0,50),random.randint(1,20)) # sqrt x, sqrt y
    x,y=u*u,v*v; P=x*y; S=1+x+y; f=lambda z:2*z/(1+z)
    lhs=f(x)+f(y)-(f((u+v)**2)+f((u-v)**2))/2
    assert lhs==2*P/(S+P)*(1+(S+4)/(S*S-4*P)) and 0<=lhs<=3*f(x)*f(y)
print('mode algebra exact ok')
E
cat >> notes.md <<'E'
Revision done 04:3x UTC. Fatal 1: relevance now from critical sector loop (Theorem 2 + one-loop (4)), RFIM controls. Fatal 2: old Theorem 3 is now Prop 1 (estimators only). Fatal 3: claim 4 labelled one-loop, inputs listed (S'), y_T computed from T>0 formula.
Minor 1 order of limits stated, 2 (S)/(5)/case U stated, 3 probe-field version for case U, 4 1308.2037 cited, 5 issues quoted in sources, 6 times added.
E
python3 -I -m json.tool out/summary.json > /dev/null && echo ok; echo "- $(date -u '+%Y-%m-%d %H:%M') UTC. Last checks: exact-fraction test of the algebra in Theorem 2, full run of verify.py, public issue search (nothing new) and two web searches (no finite-temperature crossover of this kind found)." >> out/log.md; ls out
````

### TOOL RESULT  2027-01-02T04:28:41

````
mode algebra exact ok
ok
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
````

## ASSISTANT  2027-01-02T04:28:48

The reviewer was right: the earlier proof did not show that temperature is relevant. I withdrew that argument and replaced it. All three parts of the question are now answered, but parts 1 and 2 are one-loop results at leading order in ε, not theorems.

**Serious problems**
- **Relevance of temperature (Fatal 1):** the old argument also applied to the random-field Ising model, where temperature is accepted to be irrelevant. The new argument uses the loops of the critical sector of the spin glass.
    - **Bound:** I proved a sharp bound on how two parallel connections interact. At T=0 this interaction, relative to the two connections, grows as r^θ. At any T>0 it is capped at 12/(5T).
    - **Random-field Ising check:** the same quantity is exactly zero in that model's critical sector.
- **Basin (Fatal 2):** the old theorem is now only a remark about the two estimators. The new basin statement comes from the one-loop flow at T>0. The branch leaves the fixed point at a length of order T^(-1/θ), and for small ε it goes to the Gaussian fixed point.
- **Claim type (Fatal 3):** the T>0 one-loop formula reproduces two published T=0 results and gives y_T = 2 − ε/4. Title, README and `summary.json` now say this is a one-loop result.

**Minor problems**
- The order of limits and the inputs are stated.
- The uniform-field case is covered, using averages over a probe field.
- arXiv:1308.2037 is read and cited.
- `sources.md` now says what was taken from the related issues.
- The log has times. For the four older entries only a time range could be recovered.

`verify.py` passes all five claims in about 11 seconds, now with random-field Ising controls. The public issue search shows nothing new.

**For the release decision:** I kept "full solution" because the fixed point itself is defined only in this expansion. Using T·ξ^θ as the critical-sector variable beyond leading order also relies on the source paper's T=0 scaling law (Eq. 7). A strict reader could still call this a partial result. The Palazzi thesis could still be read only in abstract.

Done.

## USER  2027-01-02T04:42:36

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2027-01-02T04:42:40

````
command:
cd /WORK; date -u; ls -la --time-style=+%H:%M notes_review.md out; wc notes_review.md; head -c 18000 notes_review.md
````

### TOOL RESULT  2027-01-02T04:42:40

````
Sat Jan  2 04:42:40 UTC 2027
-rw-rw-r-- 1 user user 9895 04:42 notes_review.md

out:
total 100
drwxrwxr-x 2 user user  4096 04:23 .
drwxrwxr-x 7 user user  4096 04:42 ..
-rw-rw-r-- 1 user user  5366 04:28 README.md
-rw-rw-r-- 1 user user  4365 04:28 check_output.txt
-rw-rw-r-- 1 user user  3033 04:28 log.md
-rw-rw-r-- 1 user user 34598 04:28 proof.md
-rw-rw-r-- 1 user user  5558 04:28 summary.json
-rw-rw-r-- 1 user user  3559 04:28 sources.md
-rw-rw-r-- 1 user user 23195 04:28 verify.py
  55 1664 9895 notes_review.md
[setup line removed]
Closest earlier result: arXiv:2103.17080 (main text and Supplementary Sec. VI): at any T>0 only the replicon eigenvalue is critical and the T -> 0 limit does not commute, with the relevance of T posed as a question. arXiv:2502.21089 Conclusions quote irrelevance only as "common folklore". Neither gives y_T, a crossover length or a loop bound.
[setup line removed]

Review session 2027-01-02, 04:28 to 04:43 UTC. Own code in `ref/` (t1.py, t2.py, t3.py), logs in `runs/`.

## Does it settle the whole question?

1. "Determine the scaling of a small positive temperature near that fixed point." SETTLED (perturbatively). Claim: T is relevant, y_T = theta = 2 - eps/4 + O(eps^2). Sign and leading value 2 come from an explicit tree-level and one-loop calculation (Theorem 2, Sections 4 and 5). The equality y_T = theta beyond leading order uses the exact first-order law (Theorem 1) plus the T=0 scaling law of J (Eq. 7 of the source), which is the premise of the question.
2. "If a continuous finite-temperature critical branch approaches the zero-temperature endpoint, determine whether its nearby part lies in the same basin." SETTLED (perturbatively). Claim: no. It leaves at xi_T ~ T^(-1/theta), and for small eps it goes to the Gaussian point. The matching at xi_T is a standard crossover argument, not a proof. Stated as such.
3. "Specify which combinations of finite-temperature multi-replica susceptibilities ... can recover nu, eta and theta, and how eta-bar can be inferred or tested." SETTLED. Table in Section 7, limits proved in Theorems 3 and 4, eta-bar from W = (3/4)E[c^2] - (35/32)E[c^4]. Valid only in the window xi, L << T^(-1/theta). Proved for Gaussian random fields. For a uniform field with Gaussian couplings only with probe-field integration. Bimodal couplings in a uniform field are not covered.

No word of the question was narrowed beyond the eps expansion that the question itself names. Model, quantities and conventions (theta = 2 + eta - eta-bar, disconnected sector = J=0 part) match `input/problem.json` and the source.

## What I checked and how

Checker: copied to `ref/run/`, ran `python3 -I verify.py` (other-env python, 10.6 s). ALL PASS. Output is identical to `check_output.txt` (diff empty).

Own tests (system python3, scipy and mpmath):
- a_q = 2, 4/3, 16/15, 32/35. Confirmed by quadrature.
- Lemma 2: two spins from the 4 Boltzmann weights, 2D field integral of c^q against a_q T^2 sgn(J)^q F_q(2|J|/T), q=1..4, four (T,J) pairs with both signs. Worst error/T^2 = 4.6e-13.
- Lemma 3: F_2 and F_3 closed forms against quadrature (errors below 2e-14). F_q(a) - a + H_(q-1) = 0 at a=12 to 6 digits. Part (d): min of F_2(2j)/min(1,j^2) = 1.0747 > 1.
- Theorem 2(a) at 40 digits (mpmath), 6000 random (a,b) in [1e-4, 200]: max of -S/(F2 F2) = 1.19999999, min(-S) > 0, -S - min(a,b) < 0. Ratio 1.1999996 at a=b=1e-3, so 6/5 is sharp. I also read the proof algebra: (s+4)/(2s-1) <= 5 for s >= 1, 12p/(s+p) = 3 phi phi, sum 36/(pi^4 k^4) = 2/5, F_2'' = 2 csch^2 F_2. All correct.
- Series facto
[... 6444 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:42:41

````
command:
python3 -I /TOOLS/list_issues.py PC-4481 | cut -c1-300
````

### TOOL RESULT  2027-01-02T04:42:42

````
#18661 by fykuang02, 2027-01-01T19:03:49Z, labels type:solution,no-checker,accepted
  [PC-4481] Solution: A four-replica filter for the signed zero-coupling density and a direct test of eta-bar
  Result: At nonzero temperature, 144/T² times the disorder-averaged product of the four pair probabilities, minus the product of two normalized one-site averages, recovers the zero-temperature disconnected excitation-field density in a controlled low-temperature limit. With bimodal bonds and indep

#6108 by xiaohuang-6, 2026-12-24T00:35:53Z, labels type:solution,no-checker,not-accepted
  [PC-4481] Partial result: Temperature irrelevance (y_T = -2 + eps/4 + O(eps^2)), local ZTFP basin control, multi-replica chi_q scaling dictionary, and 6D EA aud
  Result: (no Result field)

2 issue(s) name PC-4481
````

### TOOL CALL Bash  2027-01-02T04:43:20

````
command:
cd /WORK; cat > /tmp/v4481.py <<'PY'
p='out/verify.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('''def claim4():
    print("Claim 4. One loop: temperature is relevant in the critical sector, y_T = theta = 2 - eps/4 + O(eps^2).")
''','''def loop_formula(D=7.0):
    """Numerical evaluation of the loop integral in formula (4) of proof.md at small T, in units a = 1, m = 1.
    Arms have the T=0 law L^2 exp(-L|J|) exp(-L), which is enough for the value at T=0 and the term linear in T.
    Returns Pi(0), the k^2 coefficient at T=0, and -(d Pi_q/dT)/(H_(q-1)/2) for q=2 and 4."""
    tab = np.linspace(0, 1, 4001)
    f4 = F_quad(4, tab)
    def F(q, a):
        if q == 2:
            return F2(a)
        return np.where(a < 1, np.interp(a, tab, f4), F_closed(4, np.maximum(a, 1.0)))
    gx, wx = np.polynomial.legendre.leggauss(8)
    gx, wx = (gx + 1) / 2, wx / 2
    gs, ws = np.polynomial.legendre.leggauss(16)
    top = 5.0                                   # s = L_A + L_B = y^2 removes the root singularity at D=7
    gs, ws = (gs + 1) / 2 * top, ws / 2 * top
    gj, wj = np.polynomial.legendre.leggauss(160)
    gj, wj = (gj + 1) / 2, wj / 2
    def core(LA, LB, q, T):
        # J = z^3 * 40 / L clusters nodes at small J
        JA, JB = gj**3 * 40 / LA, gj**3 * 40 / LB
        pA = wj * 3 * gj**2 * 40 / LA * LA**2 * np.exp(-LA * JA)
        pB = wj * 3 * gj**2 * 40 / LB * LB**2 * np.exp(-LB * JB)
        if T == 0:                              # E min(J_A, J_B) as an integral of the product of the two tails
            x = gj * 40 / (LA + LB)
            return (wj * 40 / (LA + LB) * LA * LB * np.exp(-(LA + LB) * x)).sum()
        a, b = (2 * JA / T)[:, None], (2 * JB / T)[None, :]
        return T / 2 * (pA @ (F(q, a) + F(q, b) - 0.5 * (F(q, a + b) + F(q, abs(a - b)))) @ pB)
    def integral(q, T, k2=False):
        tot = 0.0
        for y, w in zip(gs, ws):
            t = y * y
            for x, v in zip(gx, wx):
                LA, LB = t * x, t * (1 - x)
                tot += w * 2 * y * v * t * core(LA, LB, q, T) * t**(-D / 2) * math.exp(-t) * (LA * LB / t if k2 else 1)
        return tot
    slopes = []
    for q in (2, 4):
        p1, p2, p0 = integral(q, 0.01), integral(q, 0.02), integral(q, 0)
        d1, d2 = (p1 - p0) / 0.01, (p2 - p0) / 0.02
        slopes.append(-(2 * d1 - d2) / (H_(q - 1) / 2))
    return integral(2, 0, True), slopes


def claim4():
    print("Claim 4. Temperature is relevant: y_T = theta, leading order 2 computed in the critical sector, T=0 exponents give 2 - eps/4.")
''')
r('''    # finite-T one-loop formula: T=0 gives (1/2) I4, the O(T) term gives I4 - (1/2) int int L_A L_B s^(-D/2)
    check(4, "the T>0 formula at first order in T reproduces the published I4 - I2", I4 - beta(2, 2) / 2 == I4 - I2)
''','''    k2, slopes = loop_formula()
    G = math.gamma(0.5)
    check(4, "formula (4) integrated at D=7, T=0: k^2 term equals the published I4", abs(k2 / (G / 30) - 1) < 2e-3, f"ratio {k2 / (G / 30):.5f}")
    check(4, "formula (4) integrated at D=7, T=0.01 and 0.02: linear term equals 2 I2 for q=2 and q=4",
          all(abs(x / (G / 6) - 1) < 0.02 for x in slopes), f"ratios {np.round([x / (G / 6) for x in slopes], 4)}")
    check(4, "negative control: 2 I4 in place of 2 I2 fails", abs(slopes[0] / (G / 15) - 1) > 0.5)
''')
r('"lambda_c=15/8, eta=-1/16, etabar=3/16, splitting exponent 2 - eps/4"','"arithmetic on the published coefficients: lambda_c=15/8, eta=-1/16, etabar=3/16, splitting exponent 2 - eps/4"')
r('''    TR, M = {}, {}
''','''    TR, M, UN = {}, {}, {}
''')
r('''        c = Chain(T)
        for L in range(2, (80''','''        c, laws = Chain(T), {}
        for L in range(2, (80''')
r('''            J, p = c.law()
            if T == 0:
                X =''','''            J, p = c.law()
            laws[L] = p
            if T == 0:
                X =''')
r('''                TR[T, L] = T * (T / 2 * (p @ minus_S(j[:, None], j[None, :]) @ p)) / X**2
''','''                mS = minus_S(j[:, None], j[None, :])
                TR[T, L] = T * (T / 2 * (p @ mS @ p)) / X**2
                if L // 4 in laws:                                      # unequal arms L/4 and L
                    o = laws[L // 4]
                    UN[T, L] = T * (T / 2 * (o @ mS @ p)) / (X * T / 2 * (o * F2(j)).sum())
''')
r('''    top = max(x for (T, L), x in TR.items() if T > 0)
''','''    v = np.array([UN[q] for q in ((0.2, 40), (0.1, 80), (0.05, 160))])
    check(4, "the same for unequal arms L/4 and L (TL=8)", v[0] > v[1] > v[2] and v[1] - v[2] < 0.75 * (v[0] - v[1]), f"{np.round(v, 3)}")
    top = max(x for (T, L), x in list(TR.items()) + list(UN.items()) if T > 0)
''')
r('"one-loop coefficients exact, crossover of the loop core seen on chains (derivation in Sections 4 and 5, leading order in eps)"','"formula (4) integrated numerically, crossover of the loop core seen on chains (perturbative derivation in Sections 4 and 5, not a proof)"')
open(p,'w').write(s)
PY
python3 -I /tmp/v4481.py; cd out; time python3 -I verify.py > check_output.txt 2>&1; echo rc $?; sed -n '/^Claim 4/,/^CLAIM 4/p' check_output.txt | cut -c1-230; tail -1 check_output.txt; rm -rf __pycache__
````

### TOOL CALL Bash  2027-01-02T04:43:21

````
command:
cd /WORK; grep -n "commute\|one loop\|one-loop\|One loop\|function of \$aTL\|TL\$=\|at \$TL" out/proof.md out/README.md out/summary.json | cut -c1-330
````

### TOOL RESULT  2027-01-02T04:43:31

````
real	0m11.044s
user	0m10.867s
sys	0m0.168s
rc 1
Claim 4. Temperature is relevant: y_T = theta, leading order 2 computed in the critical sector, T=0 exponents give 2 - eps/4.
   [ok] published I2, I3, I4 = 1/12, 1/8, 1/30 (times Gamma(eps/2)) 
   [ok] formula (4) integrated at D=7, T=0: k^2 term equals the published I4 ratio 1.00000
   [BAD] formula (4) integrated at D=7, T=0.01 and 0.02: linear term equals 2 I2 for q=2 and q=4 ratios [0.9002 0.9456]
   [ok] negative control: 2 I4 in place of 2 I2 fails 
   [ok] arithmetic on the published coefficients: lambda_c=15/8, eta=-1/16, etabar=3/16, splitting exponent 2 - eps/4 theta-2 = -1/4 eps, splitting -1/4 eps
   [ok] T=0: core/(X_A X_B) grows linearly in L = r^2 divided by L: [0.3292 0.3135 0.3066]
   [ok] its slope is a/2 with a from the transfer operator slope 0.2997, a/2 = 0.2976
   [ok] T=0: M0/M1 also grows linearly in L [ 6.36 12.39 24.64 50.8 ]
   [ok] T core/(X_A X_B) is a function of TL (TL=4): differences shrink with T [1.751 1.426 1.263 1.185 1.147]
   [ok] T core/(X_A X_B) is a function of TL (TL=8): differences shrink with T [2.27  2.084 1.959 1.892]
   [ok] the same for unequal arms L/4 and L (TL=8) [1.155 1.016 0.95 ]
   [ok] it saturates at the bound 12/5 for large TL T=0.2: [0.8372 1.4257 2.0837 2.3744 2.3999]
   [ok] negative control: the T=0 growth continued to L=160 at T=0.4 violates the bound 19.6 > 2.4
   [ok] coefficients Gamma(5-D/2)/60 and Gamma(4-D/2)/5 of the effective exponents at D=7 
CLAIM 4: FAIL  formula (4) integrated numerically, crossover of the loop core seen on chains (perturbative derivation in Sections 4 and 5, not a proof)
SOME CHECK FAILED
````

### TOOL RESULT  2027-01-02T04:43:31

````
out/proof.md:20:**Input (S), the fixed point that the question starts from.** At the $T=0$ critical point, for large $r=|x_i-x_j|$, $M_0\asymp r^{-(D-4+\bar\eta)}$ and $M_1\asymp r^{-(D-2+\eta)}$, where $\asymp$ means equal up to constant factors. Off criticality the same laws hold up to $r\sim\xi$. These are the definitions of 
out/proof.md:31:**Status of the statements.** Theorems 1 to 4 are proved without scaling assumptions, except part (d) of Theorem 2, which uses (S'). Answers 1 and 2 are a one-loop calculation in the M-layer expansion, that is at leading order in $\epsilon$, at the same level of rigour as the fixed point itself. Section 5 says wh
out/proof.md:96:**Order of limits.** In Theorem 1 the graph is fixed and $T\to0$. The remainder $o(T)$ is not uniform in $r$. It is small only for $Tr^\theta\ll1$. On a chain, where $r^2\sim L$, the full crossover at $TL$ of order one is computed in Section 4.
out/proof.md:149:With $r^2\sim L$ this is $r^{\theta}$ with $\theta=2$. At $T>0$ write $R=V_T/(X(A)X(B))$. By (2), $R\le12/(5T)$. By (3), $R$ starts as $aL_AL_B/(L_A+L_B)$. In the scaling limit $T\to0$, $L\to\infty$ the lengths and $T$ enter through $J/T$ with $J\sim1/(aL)$, so $TR$ is a function of $aTL_A$ and $aTL_B$. The chec
out/proof.md:153:## 5. One loop at $T>0$, the eigenvalue and the basin
out/proof.md:155:Measure $J$ and $T$ in units in which $a=1$. In the one-loop calculation of the source only one diagram contributes to $\chi_2$: two cubic vertices joined by two arms. At $T>0$ it is obtained in the same way, with the arms of Section 4. The legs factor out. After integration over the field at a site between two 
out/proof.md:163:**Check 2, first order in $T$.** By Theorem 1 and Lemma 4, applied to the arms, $V^{(q)}=V_0-\frac T2H_{q-1}L_AL_Be^{-t(L_A+L_B)}+o(T)$. So the coefficient of $-\frac T2H_{q-1}$ in $\hat\chi_q(0)$ is $\hat\chi^2[1-\frac g2(4\pi)^{-D/2}\int\int L_AL_B(L_A+L_B)^{-D/2}e^{-t(L_A+L_B)}]$. The integral gives $I_2=\fra
out/proof.md:173:**Inputs for the value.** The sign and the leading value 2 follow from Theorem 2 and the one-loop formula (4). The correction $-\epsilon/4$ is the one-loop exponent of the thermal perturbation computed above. That the argument of the crossover function in the critical sector is the same variable $T\xi^\theta$ be
out/proof.md:175:**First order at fixed $\xi$.** At one loop the term linear in $T$ of $R$ cancels: $(1-\frac T2(L_A+L_B))e^{\frac T2(L_A+L_B)}=1+O(T^2)$. This reflects $1/\nu=\theta$ at order $\epsilon$: in the function $q=2$ alone the linear term looks like a shift of the critical field. The dependence on $T\xi^\theta$ is then
out/proof.md:252:- arXiv:2103.17080 asks if temperature is irrelevant. Its supplement shows that the three eigenvalues merge at $T=0$, that only the replicon is critical at $T>0$, that the limits do not commute, and that the $T>0$ loop of the highly connected model has the usual form. It contains the constants 2, 8/3, 46/15, whi
out/proof.md:258:- New here: Lemma 2, Theorem 1, Theorem 2 with the sharp constant, the one-loop formula (4) at $T>0$, the sign and value of $y_T$ and the exit from the basin, and the function $W$.
out/README.md:14:4. **Eigenvalue and basin (one loop).** The one-loop formula at T>0 reproduces the published T=0 susceptibility and, at first order in T, the published disconnected one. It gives y_T = theta = 2 - eps/4 + O(eps^2). For 6 < D < 8 and any T>0 the loop correction to the exponent of the replicon susceptibility decay
out/README.md:21:- The sign of y_T and its leading value 2 follow from claim 3 and the one-loop formula. The term -eps/4 is the one-loop exponent of the thermal perturbation. That the critical sector depends on the same variable T xi^theta beyond leading order uses the zero-temperature scaling law of J (Eq. 7 of the source).
out/README.md:28:- Angelini et al. (arXiv:2103.17080): the three eigenvalues merge at T=0, only the replicon is critical at T>0, and the limits do not commute. No e
[... 1758 more characters cut ...]
````

### TOOL CALL Bash  2027-01-02T04:44:28

````
command:
cd /WORK; cat > probe/loop_diag.py <<'PY'
# why does the linear term of formula (4) come out 0.90, 0.95 of 2 I2?  2-D grid refinement against exact 1-D reduction
import sys, math, numpy as np
src=open(sys.argv[1]).read().split('if __name__')[0]
g={'__name__':'x'}; exec(compile(src,'v','exec'),g)
F2,F_closed,F_quad=g['F2'],g['F_closed'],g['F_quad']
tab=np.linspace(0,1,4001); f4=F_quad(4,tab)
def F(q,a): return F2(a) if q==2 else np.where(a<1,np.interp(a,tab,f4),F_closed(4,np.maximum(a,1.)))
def two(LA,LB,q,T,n):
    x,w=np.polynomial.legendre.leggauss(n); x,w=(x+1)/2,w/2
    JA,JB=x**3*40/LA,x**3*40/LB
    pA=w*3*x**2*40*LA*np.exp(-LA*JA); pB=w*3*x**2*40*LB*np.exp(-LB*JB)
    a,b=(2*JA/T)[:,None],(2*JB/T)[None,:]
    return T/2*(pA@(F(q,a)+F(q,b)-.5*(F(q,a+b)+F(q,abs(a-b))))@pB)
x0,w0=np.polynomial.legendre.leggauss(12)
def one(LA,LB,q,T):
    e=np.concatenate([[0],np.geomspace(1e-3*T,40/min(LA,LB),60)])
    h=np.diff(e)/2; J=((e[1:]+e[:-1])/2)[:,None]+h[:,None]*x0; w=(h[:,None]*w0).ravel(); J=J.ravel()
    EA,EB=np.exp(-LA*J),np.exp(-LB*J)
    s=LA*LA*LB*LB*J*np.exp(-LA*J) if abs(LA-LB)<1e-9 else LA*LA*LB*LB*(EA-EB)/(LB-LA)
    d=LA*LA*LB*LB*(EA+EB)/(LA+LB)
    return T/2*(w*(LA*LA*LB*EA+LA*LB*LB*EB-.5*(s+d))*F(q,2*J/T)).sum()
for LA,LB in ((.3,.5),(1,2),(3,1)):
  for q in (2,4):
    V0=LA*LB*LA*LB/(LA+LB)
    for T in (.02,.01):
        ex=one(LA,LB,q,T); H=sum(1/k for k in range(1,q))
        f=lambda v:(V0-v)/(T/2*H*LA*LB)
        print(LA,LB,q,T,'1D %.5f'%f(ex),'2D',*['%d:%.4f'%(n,f(two(LA,LB,q,T,n))) for n in (160,640,2000)])
PY
OMP_NUM_THREADS=1 /usr/bin/env python3 -I probe/loop_diag.py out/verify.py
````

### TOOL RESULT  2027-01-02T04:44:35

````
0.3 0.5 2 0.02 1D -105.25502 2D 160:-105.2551 640:-105.2550 2000:-105.2550
0.3 0.5 2 0.01 1D -211.50251 2D 160:-211.5028 640:-211.5025 2000:-211.5025
0.3 0.5 4 0.02 1D -56.96144 2D 160:-56.9614 640:-56.9614 2000:-56.9614
0.3 0.5 4 0.01 1D -114.91254 2D 160:-114.9125 640:-114.9125 2000:-114.9125
1 2 2 0.02 1D 34.31444 2D 160:34.3144 640:34.3144 2000:34.3144
1 2 2 0.01 1D 67.65715 2D 160:67.6572 640:67.6571 2000:67.6571
1 2 4 0.02 1D 19.15594 2D 160:19.1559 640:19.1559 2000:19.1559
1 2 4 0.01 1D 37.35057 2D 160:37.3506 640:37.3506 2000:37.3506
3 1 2 0.02 1D 50.97386 2D 160:50.9739 640:50.9739 2000:50.9739
3 1 2 0.01 1D 100.98678 2D 160:100.9867 640:100.9868 2000:100.9868
3 1 4 0.02 1D 28.23697 2D 160:28.2370 640:28.2370 2000:28.2370
3 1 4 0.01 1D 55.52733 2D 160:55.5274 640:55.5273 2000:55.5273
````

### TOOL CALL Bash  2027-01-02T04:44:54

````
command:
cd /WORK; python3 -I - <<'PY'
p='probe/loop_diag.py'; s=open(p).read()
i=s.index('for LA,LB in')
s=s[:i]+'''
G=math.sqrt(math.pi)
def lin(core,q,T,ns,top):
    """-(Pi(T)-Pi(0))/(T H/2) over 2 I2=G/6, integrand contribution split at s=0.05"""
    x,w=np.polynomial.legendre.leggauss(ns); x,w=(x+1)/2*top,w/2*top
    u,v=np.polynomial.legendre.leggauss(8); u,v=(u+1)/2,v/2
    H=sum(1/k for k in range(1,q)); lo=hi=0
    for y,wy in zip(x,w):
        t=y*y
        for a,b in zip(u,v):
            LA,LB=t*a,t*(1-a)
            c=wy*2*y*b*t*(LA*LB/t-core(LA,LB,q,T))*t**-3.5*math.exp(-t)/(T/2*H)
            if t<.05: lo+=c
            else: hi+=c
    return lo/(G/6),hi/(G/6)
for q in (2,4):
  for T in (.04,.02,.01,.005):
    r=[lin(one,q,T,n,top) for n,top in ((16,5.),(32,6.))]
    o=lin(lambda a,b,q,T:two(a,b,q,T,160),q,T,16,5.)
    print(q,T,'1D(16) %.5f %.5f sum %.5f'%(*r[0],sum(r[0])),'1D(32) sum %.5f'%sum(r[1]),'| 2D160 %.5f %.5f sum %.5f'%(*o,sum(o)),flush=True)
'''
open(p,'w').write(s)
PY
time OMP_NUM_THREADS=1 python3 -I probe/loop_diag.py out/verify.py
````

### TOOL RESULT  2027-01-02T04:44:57

````
2 0.04 1D(16) 0.24877 0.74475 sum 0.99353 1D(32) sum 0.99353 | 2D160 0.23255 0.74446 sum 0.97701
2 0.02 1D(16) 0.24879 0.74794 sum 0.99674 1D(32) sum 0.99674 | 2D160 0.21632 0.74725 sum 0.96357
2 0.01 1D(16) 0.24881 0.74956 sum 0.99836 1D(32) sum 0.99836 | 2D160 0.18386 0.74802 sum 0.93188
2 0.005 1D(16) 0.24881 0.75037 sum 0.99918 1D(32) sum 0.99918 | 2D160 0.11892 0.74716 sum 0.86608
4 0.04 1D(16) 0.24876 0.74238 sum 0.99113 1D(32) sum 0.99113 | 2D160 0.23992 0.74226 sum 0.98218
4 0.02 1D(16) 0.24879 0.74674 sum 0.99552 1D(32) sum 0.99552 | 2D160 0.23108 0.74642 sum 0.97750
4 0.01 1D(16) 0.24880 0.74895 sum 0.99775 1D(32) sum 0.99775 | 2D160 0.21338 0.74818 sum 0.96156
4 0.005 1D(16) 0.24881 0.75006 sum 0.99887 1D(32) sum 0.99887 | 2D160 0.17796 0.74838 sum 0.92634

real	0m3.412s
user	0m3.381s
sys	0m0.028s
````

### TOOL CALL Bash  2027-01-02T04:45:10

````
command:
cd /WORK; cat > /tmp/v4481b.py <<'PY'
p='out/verify.py'; s=open(p).read()
i=s.index('    def core(LA, LB, q, T):\n        # J = z^3'); j=s.index('    def integral(q, T, k2=False):')
s=s[:i]+'''    gn, wn = np.polynomial.legendre.leggauss(12)
    def core(LA, LB, q, T):
        if T == 0:                              # E min(J_A, J_B) as an integral of the product of the two tails
            x = gj * 40 / (LA + LB)
            return (wj * 40 / (LA + LB) * LA * LB * np.exp(-(LA + LB) * x)).sum()
        # J_A, J_B, J_A + J_B and |J_A - J_B| have explicit densities, so each term is a one-dimensional integral.
        # The panels are graded down to J << T: V_0 is of order s and the linear term of order T s^2 at small s,
        # so a relative error e of the J integral would be amplified to e/(T s).
        edge = np.concatenate([[0], np.geomspace(1e-3 * T, 40 / min(LA, LB), 60)])
        h = np.diff(edge)[:, None] / 2
        J = (edge[:-1, None] + h + h * gn).ravel()
        w = (h * wn).ravel()
        eA, eB = np.exp(-LA * J), np.exp(-LB * J)
        total = (LA * LB)**2 * (J * eA if abs(LA - LB) < 1e-9 else (eA - eB) / (LB - LA))
        diff = (LA * LB)**2 * (eA + eB) / (LA + LB)
        return T / 2 * (w * (LA**2 * LB * eA + LA * LB**2 * eB - (total + diff) / 2) * F(q, 2 * J / T)).sum()
'''+s[j:]
a='all(abs(x / (G / 6) - 1) < 0.02 for x in slopes)'
assert s.count(a)==1; s=s.replace(a,'all(abs(x / (G / 6) - 1) < 1e-3 for x in slopes)')
a='np.round([x / (G / 6) for x in slopes], 4)'
assert s.count(a)==1; s=s.replace(a,'np.round([x / (G / 6) for x in slopes], 5)')
open(p,'w').write(s)
PY
python3 -I /tmp/v4481b.py; cd out; python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep -n "formula (4)\|^CLAIM\|control: 2 I4\|unequal" check_output.txt | cut -c1-220; tail -1 check_output.txt; rm -rf __pycache__
echo; sed -n '8,31p;147,181p' proof.md
````

### TOOL CALL Bash  2027-01-02T04:45:11

````
command:
cd /WORK; cat out/README.md; echo =====; cat out/summary.json; echo =====; tail -12 out/log.md | cut -c1-400; echo ====; grep -n "uniform\|probe" out/proof.md | cut -c1-420; echo ===; grep -n "^[0-9]\|^- \|^\*\*" notes_review.md | cut -c1-700 | head -40
````

### TOOL RESULT  2027-01-02T04:45:20

````
rc 0
6:CLAIM 1: PASS  exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)
18:CLAIM 2: PASS  first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)
29:CLAIM 3: PASS  sharp bound on the interaction of parallel connections (tested, proved in Theorem 2)
33:   [ok] formula (4) integrated at D=7, T=0: k^2 term equals the published I4 ratio 1.00000
34:   [ok] formula (4) integrated at D=7, T=0.01 and 0.02: linear term equals 2 I2 for q=2 and q=4 ratios [0.99999 0.99998]
35:   [ok] negative control: 2 I4 in place of 2 I2 fails 
42:   [ok] the same for unequal arms L/4 and L (TL=8) [1.155 1.016 0.95 ]
46:CLAIM 4: PASS  formula (4) integrated numerically, crossover of the loop core seen on chains (perturbative derivation in Sections 4 and 5, not a proof)
55:CLAIM 5: PASS  low-temperature limits of the replica observables (tested, proved in Theorems 1, 3 and 4)
ALL PASS

- (U) Independent centred Gaussian couplings of variance $\sigma_J^2>0$ and any fixed fields, for example a uniform field.

$E[\cdot]$ is the disorder average (on the M-layer graph it includes the average over rewirings). $\langle\cdot\rangle$ is the thermal average. For sites $i\ne j$ put $c_{ij}=\langle\sigma_i\sigma_j\rangle-\langle\sigma_i\rangle\langle\sigma_j\rangle$.

**Effective triplet.** The marginal law of $(\sigma_i,\sigma_j)$ is proportional to $\exp[(u\sigma_i+u'\sigma_j+J\sigma_i\sigma_j)/T]$. This defines $(u,u',J)$ at every $T>0$. At $T=0$ the triplet is defined by the four constrained ground-state energies, as in the source paper. We write $u=H_i+v_i$ and $u'=H_j+v_j$. Then $v_i,v_j,J$ do not depend on $H_i,H_j$. Values at $T=0$ carry the index 0.

**The two sectors at $T=0$.** Define $M_0(i,j)=P(J_0\neq0)$ and $M_1(i,j)=E|J_0|$. Eq. 5 of the source splits the law of the triplet into $P_1(u)P_1(u')\delta(J)+P^{dis}\delta(J)+P^{con}$. Integrating the coefficient of $\delta(J)$ over $u,u'$ gives $1+\int\int P^{dis}=P(J_0=0)$. Hence, exactly,

$$M_0=-\int\int P^{dis}\,du\,du'=\int\int\int P^{con}\,du\,du'\,dJ .$$

So $M_0$ is the disconnected sector of the question. The connected function at zero excitation energy, $P_2(i,j|0)$, is obtained from $P^{con}$ by the integral over $|u|<|J|$, $|u'|<|J|$, $u+u'\mathrm{sgn}J=0$. Under the factorized law (Eqs. 6 and 7 of the source) it is proportional to $E|J_0|=M_1$.

**Input (S), the fixed point that the question starts from.** At the $T=0$ critical point, for large $r=|x_i-x_j|$, $M_0\asymp r^{-(D-4+\bar\eta)}$ and $M_1\asymp r^{-(D-2+\eta)}$, where $\asymp$ means equal up to constant factors. Off criticality the same laws hold up to $r\sim\xi$. These are the definitions of $\eta$ and $\bar\eta$ in Eqs. 7, 10, 12 and 20 of the source, written for the field-integrated quantities $M_0,M_1$. For bounded couplings in case (G) the two versions have the same exponents by the two-sided bounds (5) of Section 6. In case (U) the identification uses the factorized form of Eq. 7. The published one-loop values are $\eta=-\epsilon/16$, $\bar\eta=3\epsilon/16$, $\nu=1/2+\epsilon/16$. With $\theta=2+\eta-\bar\eta$,

$$M_0/M_1\asymp r^{\theta},\qquad\text{so } E\big[|J_0|\,\big|\,J_0\ne0\big]\asymp r^{-\theta}. \tag{0}$$

The stronger input (S') is Eq. 7 itself: the law of $J_0\neq0$ at distance $r$ has the density $r^{-(D-4+\bar\eta)+\theta}\phi(|J|r^{\theta})$. It is used only where it is named.

**Answer.**
1. Temperature is relevant at this fixed point, with $y_T=\theta=2-\epsilon/4+O(\epsilon^2)$.
2. The $T>0$ critical branch near the endpoint is not in the basin of the fixed point. It follows it up to a length of order $T^{-1/\theta}$. For small $\epsilon$ it then goes to the Gaussian fixed point of the finite-temperature theory.
3. $\nu,\eta,\theta,\bar\eta$ are recovered from connected replica functions in the window $r,\xi\ll T^{-1/\theta}$ (Sections 6 and 7).

**Status of the statements.** Theorems 1 to 4 are proved without scaling assumptions, except p
[... 7245 more characters cut ...]
````

### TOOL RESULT  2027-01-02T04:45:20

````
# PC-4481: temperature at the zero-temperature spin-glass fixed point in a field

**Answer. No, temperature is not irrelevant. In the M-layer expansion, at leading order in eps = 8 - D, it is relevant, with y_T = theta = 2 - eps/4 + O(eps^2). The T>0 critical branch near the endpoint is not in the basin of the zero-temperature fixed point. It leaves it at a length of order T^(-1/theta), and for small eps it goes to the Gaussian fixed point.**

The reason lies in the loops of the critical (replicon) sector. At T=0 the interaction of two parallel connections, in units of their own critical functions, grows as r^theta. This growth is what produces the fixed point below D=8. At every T>0 it is bounded by 12/(5T). In the random-field Ising model the same quantity is zero in the critical sector at every T, so the mechanism is absent there.

## Claims

Notation: c is the connected correlation of two sites, J(T) is the effective coupling of the two sites at temperature T, J0 is its value at T=0, a_q is the integral of sech^(2q), H_n is the harmonic number, M0 = P(J0 != 0) is minus the integrated disconnected sector, M1 = E|J0| is the connected sector.

1. **Exact identity.** For every sample, every graph and every T>0, the integral of c^q over the two local fields is a_q T^2 sgn(J)^q F_q(2|J|/T), with F_1 = a, F_2 = a coth a - 1 and F_(q+1) = coth(a) F_q - F_q'/q.
2. **First order in T.** On every finite graph, K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T), where K_q is the disorder average of claim 1. The remainder is not uniform in the distance. The law holds for the random-field Ising model too, so it does not decide relevance by itself.
3. **Critical sector.** For two independent parallel connections A and B, the replicon function X satisfies 0 <= X(A) + X(B) - X(AB) <= (12/(5T)) X(A) X(B) at every T>0, where AB is the joined graph. The constant comes from the sharp inequality with 6/5. As T -> 0 the middle term tends to E min(|J_A|,|J_B|).
4. **Eigenvalue and basin (one loop).** The one-loop formula at T>0 reproduces the published T=0 susceptibility and, at first order in T, the published disconnected one. It gives y_T = theta = 2 - eps/4 + O(eps^2). For 6 < D < 8 and any T>0 the loop correction to the exponent of the replicon susceptibility decays as xi^(-(D-6))/T, while at T=0 it grows as xi^(8-D). So the nearby T>0 branch is not in the basin.
5. **Dictionary.** As T -> 0: E[c^2]/T gives the connected function (nu, eta). E[c_ij c_jk c_ki]/T gives the three-point function, and T chi_3^2/chi_2^3 ~ xi^(D-theta) gives theta. W = (3/4)E[c^2] - (35/32)E[c^4], divided by T^2, tends to the disconnected sector and gives etabar directly. W/(T E[c^2]), with both summed over sites, grows as xi^theta. This holds for xi, L << T^(-1/theta).

## What is proved, what is used, what stays open

- Claims 1, 2, 3 and the limits in claim 5 are theorems. Plain averages in claim 5 need Gaussian random fields. For Gaussian couplings in a uniform field the limits are proved with averages over a probe field.
- Claim 4 is a perturbative calculation at leading order in eps, like the fixed point itself. It uses the diagram and the small-coupling approximations of the source paper. It is not a mathematical proof.
- The sign of y_T and its leading value 2 follow from claim 3 and the one-loop formula. The term -eps/4 is the one-loop exponent of the thermal perturbation. That the critical sector depends on the same variable T xi^theta beyond leading order uses the zero-temperature scaling law of J (Eq. 7 of the source).
- The scaling of the combinations in claim 5 is the zero-temperature scaling of the source, carried over by the proved limits.
- Open: orders beyond those computed, the destination of the flow for D <= 6, and the existence of a T>0 transition in a given finite dimension.

## Closest earlier results

- Angelini, Palazzi, Parisi, Rizzo (arXiv:2502.21089): the T=0 fixed point. Irrelevance of T is quoted there as common folklore, and no finite-temper
[... 18629 more characters cut ...]
````

## ASSISTANT  2027-01-02T04:45:27

The checker passes, with the linear term of formula (4) now integrated directly (ratios 0.99999 and 0.99998). Next, the wording points across all deliverables.

### TOOL CALL Bash  2027-01-02T04:45:57

````
command:
cd /WORK; cat > /tmp/d4481.py <<'PY'
import json
def ed(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a[:70]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('out/proof.md',[
('1. Temperature is relevant at this fixed point, with $y_T=\\theta=2-\\epsilon/4+O(\\epsilon^2)$.',
 '1. Temperature is relevant at this fixed point, with $y_T=\\theta$. The leading value 2 is computed here in the critical sector. The published $T=0$ exponents then give $\\theta=2-\\epsilon/4+O(\\epsilon^2)$.'),
('Section 5 says which input each part uses.','Section 5 says which input each part uses. The matching at the length $T^{-1/\\theta}$ in Answer 2 is a crossover argument and not a proof.'),
('so $TR$ is a function of $aTL_A$ and $aTL_B$. The check program computes it.',
 'so $TR$ is expected to be a function of $aTL_A$ and $aTL_B$. We do not prove this. It is supported by the numbers below, and it is not needed: the argument of Section 5 uses only the proved bound (2) and the $T=0$ limit (3). The check program computes $TR$.'),
('(at $TL=4$: 1.263, 1.185, 1.147 for $T=0.1,0.05,0.025$)',
 '(equal arms at $TL=4$: 1.263, 1.185, 1.147 for $T=0.1,0.05,0.025$, and unequal arms $L/4$ and $L$ at $TL=8$: 1.155, 1.016, 0.950 for $T=0.2,0.1,0.05$)'),
('So (4) is a calculation at $T>0$ that reproduces two independent published results.',
 'So (4) is a calculation at $T>0$ that reproduces two independent published results. The check program also integrates (4) numerically at $D=7$ with the arms of the $T=0$ law: the $k^2$ term at $T=0$ gives $I_4$, and the term linear in $T$ gives $2I_2$ for $q=2$ and $q=4$.'),
('So $T$ is a single scaling perturbation with this exponent.',
 'So $T$ is a single scaling perturbation with this exponent. The term $-\\epsilon/4$ is thus a consequence of the published $T=0$ results (Eqs. 28 and 30), carried over to $T>0$ by Theorem 1. It is not an independent calculation in the critical sector.'),
('The correction $-\\epsilon/4$ is the one-loop exponent of the thermal perturbation computed above.',
 'The one-loop formula does not fix the $O(\\epsilon)$ term in the critical sector, for the reason given in the next paragraph. The correction $-\\epsilon/4$ is $\\theta$ from the published $T=0$ exponents, which enters through the splitting of the moments (Theorem 1).'),
('Only the endpoint is in its basin. So the nearby branch is **not** in the same basin.',
 '''Only the endpoint is in its basin. So the nearby branch is **not** in the same basin.

The matching at $\\xi_T$ is heuristic. The flow is followed by the $T=0$ theory below $\\xi_T$ and by the bound (2) above it, and the region around $\\xi_T$ is not controlled beyond this bound. Three things are not done. The size of the Gaussian basin is not compared quantitatively with a coupling of order $\\epsilon$. The other cubic couplings of the finite-temperature theory are not computed. The diagrams of $\\chi_3$ at $T>0$ are not computed. That the branch leaves the $T=0$ fixed point rests on the growth of $T\\xi^\\theta$ and the bound (2). That it arrives at the Gaussian fixed point rests also on this matching.'''),
('We do not compute its eigenvalue $-\\theta$ here.',
 'We do not compute its eigenvalue $-\\theta$ here. One warning is needed. Formula (4) takes the density of the vertex fields as constant, which drops terms of relative order $T$. The zero found for $q=1$ is a statement about the kept term only. It does not mean that the RFIM has no one-loop correction: its known one-loop term comes from the dropped pieces.'),
('For plain averages without probe fields it is proved only in case (G).',
 'For plain averages without probe fields it is proved only in case (G). Bimodal couplings in a uniform field are not covered by either case.'),
])
ed('out/README.md',[
('In the M-layer expansion, at leading order in eps = 8 - D, it is relevant, with y_T = theta = 2 - eps/4 + O(eps^2).',
 'In the M-layer expansion near D = 8 it is relevant, with y_T = theta. The leading value 2 is computed here, and the published T=0 exponents give theta = 2 - eps/4 + O(eps^2) with eps = 8 - D.'),
('4. **Eigenvalue and basin (one loop).**','4. **Eigenvalue and basin (perturbative, leading order).**'),
('It gives y_T = theta = 2 - eps/4 + O(eps^2). For 6 < D < 8','Temperature is relevant in the critical sector with leading value y_T = 2. The value y_T = theta = 2 - eps/4 + O(eps^2) follows from the published T=0 exponents through claim 2. For 6 < D < 8'),
('For Gaussian couplings in a uniform field the limits are proved with averages over a probe field.',
 'For Gaussian couplings in a uniform field the limits are proved only with averages over a probe field, not for plain averages. Bimodal couplings in a uniform field are not covered.'),
('The term -eps/4 is the one-loop exponent of the thermal perturbation.','The one-loop formula does not fix the term -eps/4 in the critical sector. This term is theta from the published one-loop exponents at T=0 (Eqs. 28 and 30 of the source), carried over by claim 2.'),
('- The scaling of the combinations in claim 5',
 '''- The matching at the length T^(-1/theta) is a heuristic crossover argument. The size of the Gaussian basin is not compared quantitatively with a coupling of order eps. The other cubic couplings and the diagrams of chi_3 at T>0 are not computed.
- That T times the loop term depends on T and L only through TL is seen in the chain numbers, with corrections of order T. It is not proved and not needed. The argument uses the proved bound and the T=0 limit.
- The scaling of the combinations in claim 5'''),
('with irrelevance of T assumed.','with irrelevance of T assumed. The answer given here contradicts that assumption. The length itself is the same.'),
('the one-loop formula at T>0 with the sign and value of y_T,','the one-loop formula at T>0 with the sign and leading value of y_T,'),
('and in exact fractions. It includes','by numerical integration of the one-loop formula at D = 7, and by exact fractions for the arithmetic on published coefficients. It includes'),
('by a transfer calculation on chains up to length 160, by','by a transfer calculation on chains up to length 160 (equal and unequal arms), by'),
])
p='out/summary.json'; r=json.load(open(p))
r['title']='No: temperature is relevant at the T=0 spin-glass fixed point, y_T=theta (leading order), T>0 branch leaves it'
def rr(k,a,b,i=None):
    v=r[k] if i is None else r[k][i]
    assert v.count(a)==1,(k,a); v=v.replace(a,b)
    if i is None: r[k]=v
    else: r[k][i]=v
rr('result','Temperature is relevant at the zero-temperature fixed point, with $y_T=\\theta=2-\\epsilon/4+O(\\epsilon^2)$, in a one-loop M-layer calculation at $T>0$.',
 'Temperature is relevant at the zero-temperature fixed point, with $y_T=\\theta$: the leading value 2 is computed in the critical sector at $T>0$, and the published $T=0$ exponents give $\\theta=2-\\epsilon/4+O(\\epsilon^2)$.')
rr('result','The eigenvalue and the basin statement are perturbative in $\\epsilon$, as is the fixed point.','The eigenvalue and the basin statement are perturbative in $\\epsilon$, as is the fixed point, and the matching at the length $T^{-1/\\theta}$ is a crossover argument, not a proof.')
rr('checker_note','and the one-loop coefficients in exact fractions,','and the one-loop formula at $T>0$ by numerical integration at D = 7 against the published coefficients,')
n=r['notes']
i=[k for k,x in enumerate(n) if x.startswith('Proved:')][0]; rr('notes','and for a uniform field with Gaussian couplings a probe field is used.','for a uniform field with Gaussian couplings only probe-field averages are proved, and bimodal couplings in a uniform field are not covered.',i)
i=[k for k,x in enumerate(n) if x.startswith('Perturbative')][0]
n[i]+=' The one-loop formula does not fix the term -eps/4 in the critical sector. It is theta from the published T=0 exponents.'
n.insert(i+1,'Heuristic: the matching at the length T^(-1/theta). The size of the Gaussian basin against a coupling of order eps, the other cubic couplings and the chi_3 diagrams at T>0 are not computed.')
i=[k for k,x in enumerate(n) if x.startswith('Closest')][0]; rr('notes','#7540 (heuristic length)','#7540 (heuristic length, with irrelevance assumed, which this result contradicts)',i); rr('notes','with the sign and value of y_T','with the sign and leading value of y_T',i)
json.dump(r,open(p,'w'),indent=1,ensure_ascii=False); print('title',len(r['title']))
PY
python3 -I /tmp/d4481.py
T=$(date -u '+%Y-%m-%d %H:%M'); cat >> out/log.md <<EOF
- $T UTC. Second report received. It confirms the theorems and the algebra and asks for more exact wording and a better check of the one-loop formula.
- $T UTC. Wording: y_T = theta, with the leading value 2 computed here and the term -eps/4 taken from the published T=0 exponents. The matching at T^(-1/theta) is called heuristic, with the list of what is not computed. The TL scaling on chains is called numerical support. Limits of the uniform-field case and a warning on the random-field Ising comparison added.
- $T UTC. verify.py now integrates formula (4) numerically at D=7 in place of a check of fractions only. The first version failed for the linear term (ratios 0.900 and 0.946 to the expected value). Cause: a product grid in the two couplings whose small errors are amplified by 1/T at short arms. The error grew as T decreased, and an exact reduction to one-dimensional integrals gave 0.9984 at T=0.01 and 0.9992 at T=0.005 for q=2. With this reduction and extrapolation in T the ratios are 0.99999 and 0.99998. The tolerance was set to 0.001. Unequal arms on chains added. All claims pass.
EOF
cat >> notes.md <<'EOF'
## Second review round
All 7 points addressed (wording, loop_formula in verify.py, heuristic matching, TL scaling, uniform field, RFIM warning, #7540). Diagnosis of the failed 2-D quadrature: probe/loop_diag.py.
EOF
cd out; OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo rc $?; grep "^CLAIM\|^ALL" check_output.txt | cut -c1-110; rm -rf __pycache__
python3 -I -c "import json;json.load(open('summary.json'));print('json ok')"
grep -n ";" README.md proof.md log.md sources.md summary.json check_output.txt | cut -c1-160 | head
grep -nE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|notes\.md|list_issues\.py|[setup file]|probe/" * | head
grep -n "18661\|7540\|Palazzi" sources.md | cut -c1-300; grep -n "one-loop\|one loop" README.md summary.json | cut -c1-120; ls
cd ..; (python3 -I /TOOLS/list_issues.py PC-4481 | cut -c1-200 | head -12)
````

### TOOL RESULT  2027-01-02T04:46:09

````
title 110
rc 0
CLAIM 1: PASS  exact finite-temperature identity (tested by enumeration, proved in Lemmas 1 to 3)
CLAIM 2: PASS  first-order law K_q/(2 a_q T) = M1 - (T/2) H_(q-1) M0 + o(T) (tested, proved in Theorem 1)
CLAIM 3: PASS  sharp bound on the interaction of parallel connections (tested, proved in Theorem 2)
CLAIM 4: PASS  formula (4) integrated numerically, crossover of the loop core seen on chains (perturbative der
CLAIM 5: PASS  low-temperature limits of the replica observables (tested, proved in Theorems 1, 3 and 4)
ALL PASS
json ok
13:- https://github.com/OpenRSI-Foundation/physics-commons/issues/18661 and https://github.com/fykuang02/open-problem (problems/PC-4481/README.md) : four-replica estimator for the disconnected sector.
15:- https://github.com/OpenRSI-Foundation/physics-commons/issues/7540 and https://github.com/Schuture/physics-commons-solutions (swarm/PC-004480/solution.md, Secs. 4.3 and 5) : conditional basin boundary, heuristic length T^(-1/theta).
16:- https://iris.uniroma1.it/handle/11573/1756842 : S. Palazzi, doctoral thesis, 2025. Abstract only (read through OpenAlex), full text not accessible.
17:- 2027-01-02, read again for the proof: https://arxiv.org/abs/2502.21089 (Eqs. 5 to 23 and 28 to 43, Conclusions), https://arxiv.org/abs/2602.03488 (Sec. V), https://arxiv.org/abs/2103.17080 (main text on T>0, supplement Eqs. 37 to 42), and the texts of issues 18661, 7540 and 6108 with its review
20:- Issues 18661, 7540 and 6108 were read from the public issue pages and the linked repositories. From 18661: the estimator with the factor 144/T^2, and the note that it "does not establish temperature irrelevance, the positive-temperature basin". From 7540 (solution, Sec. 5): the estimate xi_T ~ 
README.md:14:4. **Eigenvalue and basin (perturbative, leading order).** The one-loop formula at T>0 reproduces the publi
README.md:21:- The sign of y_T and its leading value 2 follow from claim 3 and the one-loop formula. The one-loop formul
README.md:35:- New here: the identity, the first-order law, the sharp bound in the critical sector, the one-loop formula
README.md:39:`python3 -I verify.py` (numpy only, about 15 seconds). Output in `check_output.txt`. The program tests the 
summary.json:8: "checker_note": "verify.py tests the identity, the sharp bound and the low-temperature limits by full enu
summary.json:10:  "Angelini, Palazzi, Parisi, Rizzo, arXiv:2502.21089, https://arxiv.org/abs/2502.21089, zero-temperature
summary.json:22:  "Method: exact two-site identity, sharp inequality for two parallel connections in the replicon sector,
summary.json:24:  "Perturbative, not a theorem: the eigenvalue and the basin statement (leading order in eps, same diagra
summary.json:28:  "Closest earlier results: arXiv:2502.21089 (irrelevance as folklore), arXiv:2103.17080 (eigenvalue dege
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
verify.py
#18661 by fykuang02, 2027-01-01T19:03:49Z, labels type:solution,no-checker,accepted
  [PC-4481] Solution: A four-replica filter for the signed zero-coupling density and a direct test of eta-bar
  Result: At nonzero temperature, 144/T² times the disorder-averaged product of the four pair probabilities, minus the product of two normalized one-site averages, recovers the zero-temperature disco

#6108 by xiaohuang-6, 2026-12-24T00:35:53Z, labels type:solution,no-checker,not-accepted
  [PC-4481] Partial result: Temperature irrelevance (y_T = -2 + eps/4 + O(eps^2)), local ZTFP basin control, multi-replica chi_q scaling dictionary, and 6D EA aud
  Result: (no Result field)

2 issue(s) name PC-4481
````

## ASSISTANT  2027-01-02T04:46:11

Done.
