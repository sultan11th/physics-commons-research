# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-90901. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-26T06:27:17 to 2026-12-26T07:11:52.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

## USER  2026-12-26T06:27:17

[Instruction text removed. It starts the work on PC-90901 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-26T06:27:20

````
command:
cd /WORK; date -u; ls -la . input out 2>/dev/null; wc notes_plan.md notes_statement.md notes_literature.md notes.md 2>/dev/null; python3 -I /TOOLS/list_issues.py PC-90901 | head -40; ls [agent-state path redacted] 2>/dev/null
````

### TOOL CALL Bash  2026-12-26T06:27:20

````
command:
cd /WORK; head -c 14000 notes_plan.md
````

### TOOL RESULT  2026-12-26T06:27:21

````
Sat Dec 26 06:27:20 UTC 2026
.:
total 172
drwxrwxr-x   7 user user  4096 Dec 26 06:27 .
drwxrwxr-x 608 user user 32768 Dec 26 06:25 ..
drwxrwxr-x   2 user user  4096 Dec 25 23:45 __pycache__
-rw-rw-r--   1 user user  7949 Dec 26 02:41 notes_statement.md
-rw-rw-r--   1 user user  7675 Dec 25 19:12 brief_v1_old_statement.md
drwxrwxr-x   3 user user  4096 Dec 25 23:53 dl
drwxrwxr-x   2 user user  4096 Dec 25 23:27 input
drwxrwxr-x   2 user user  4096 Dec 25 19:12 out
-rw-rw-r--   1 user user  8322 Dec 26 02:41 notes_plan.md
-rw-rw-r--   1 user user  6059 Dec 25 19:12 plan_v1_old_statement.md
-rw-rw-r--   1 user user  8296 Dec 26 06:23 notes_literature.md
-rw-rw-r--   1 user user  1067 Dec 25 23:47 probe_decay.py
-rw-rw-r--   1 user user   946 Dec 25 19:10 probe_embed.py
-rw-rw-r--   1 user user  1261 Dec 25 19:11 probe_gap.py
-rw-rw-r--   1 user user   671 Dec 25 23:47 probe_rank.py
-rw-rw-r--   1 user user  3777 Dec 25 19:10 probe_strip.py
-rw-rw-r--   1 user user  3790 Dec 25 23:45 probe_ti.py
-rw-rw-r--   1 user user   557 Dec 25 23:45 probe_ti_full.py
drwxrwxr-x   2 user user  4096 Dec 25 23:47 runs

input:
total 76
drwxrwxr-x 2 user user  4096 Dec 25 23:27 .
drwxrwxr-x 7 user user  4096 Dec 26 06:27 ..
-rw-rw-r-- 1 user user     2 Dec 26 06:27 accepted_results.json
-rw-rw-r-- 1 user user 10497 Dec 26 06:27 problem.json
-rw-rw-r-- 1 user user  4819 Dec 26 06:27 proposal_comments.md
-rw-rw-r-- 1 user user 13266 Dec 26 06:27 proposal_issue.md
-rw-rw-r-- 1 user user 10419 Dec 25 23:27 proposal_issue_v1_old.md
-rw-rw-r-- 1 user user   365 Dec 26 06:27 related_index.md
-rw-rw-r-- 1 user user  8442 Dec 26 06:27 related_issues.json

out:
total 16
drwxrwxr-x 2 user user 4096 Dec 25 19:12 .
drwxrwxr-x 7 user user 4096 Dec 26 06:27 ..
-rw-rw-r-- 1 user user 2001 Dec 25 23:54 log.md
-rw-rw-r-- 1 user user 1474 Dec 25 23:54 sources.md
   94  1565  8322 notes_plan.md
   78  1530  7949 notes_statement.md
   76  1352  8296 notes_literature.md
  248  4447 24567 total
#8553 by DavetheSlayer, 2026-12-26T04:56:22Z, labels type:solution,needs-review,no-checker
  [Partial progress] PC-90901: Exact spectral, thermodynamic, and dyadic-shell obstructions to quadratic Landauer convergence in locally interacting n-qubit therm
  Result: Partial progress 

1 issue(s) name PC-90901
````

### TOOL RESULT  2026-12-26T06:27:21

````
[setup line removed]

This replaces `plan_v1_old_statement.md`. The statement was tightened on 2026-12-25 to translation-invariant baths with a local term that does not depend on L.
The old folded-strip bath breaks that rule and is out.

## Main target
Theorem to prove (affirmative answer). Take D = 2, r = 1, beta = 1 and L odd. There are a fixed k, a fixed classical (diagonal) nearest-neighbour term h, and a
constant C such that max cooling with the bath H = sum_x T_x(h) on the L x L torus gives q_n <= n^-3 / 2 and Sigma_n <= C / n^2 for all large odd L.

The bath, per site: K copies (K = 5 or 6 is comfortable) of two Ising qubits sigma, tau and three ancilla qubits t, plus a few free qubits with generic fixed gaps.
- sigma and tau are independent Ising layers, antiferromagnetic along x and ferromagnetic along y, at low temperature. Because L is odd, each layer must hold a
  domain wall that winds along y. No position-dependent term is needed.
- The ancilla levels depend on s = sigma * tau. For both values of s the ancilla partition function is exactly 1, but the mean energy differs.
  So the walls do not feel the ancilla, and the bath energy counts the area between the two walls. That area is spread evenly over a range of order n.

## What counts as settled
- Explicit h with constants D, k, r, J, beta independent of L, the sequence of odd L, and explicit permutation unitaries.
- A complete proof of q_n <= n^-3 / 2 and Sigma_n <= C / n^2 along the sequence. The sequence may start at a large L_1.
- The k = 1 special case is listed separately and is not part of the main task. Say openly that it is not covered, unless it is proved too.

## Routes
Route A (preferred): characteristic function plus a smoothness inequality.
1. Rank lemma. Send (b, j) to (0, 2j + b), with overflow to b = 1. Sigma = E[E_target - E_j - ln 2] + h(q). Routine, checked by brute force.
2. Exact coexistence from the ancilla. Known by direct summation.
3. Smoothness gives the bound. Let G(E) = integral over u > 0 of e^-u P(E - u). Then x is a difference of ln G over O(1), so Sigma <= C * integral of G'^2 / G.
   For G >= 0 one has G'^2 <= 2 G sup|G''|. The energy range is O(n), so Sigma <= C n sup|G''|. It is enough that sup|G''| <= C / n^3.
   No analysis of the edges of the distribution is needed. Routine. The step from x to G'/G needs x = O(1), see step 6.
4. One-copy decay. |psi(theta)| <= C (L^2 |theta|)^-c for 1/L^2 <= |theta| <= log(L)/L, with some c > 0. Then K c > 3 gives integral theta^2 |psi|^K = O(n^-3).
   THIS IS THE HARD STEP. Tools are known (low-temperature contour expansion for a forced wall), but the write-up is not routine. See "Hardest step".
5. Larger theta. Free qubits give exp(-c n theta^2) for theta up to O(1). Beyond that, up to n^(1+eps), use fixed gaps with a Diophantine property (almost every choice
   works, 4 to 6 gaps). Above that, blur the counting function by 1/n, which moves each ranked energy by at most 1/n. Routine.
6. x = O(1) for energies below the infinite-temperature energy by a margin, by a counting argument. The rest has exponentially small Gibbs mass. Routine, to be written.
7. q_n is exponentially small. The median rank sits at the infinite-temperature energy, above both phases. Routine (Chernoff bound).

Hardest step, three ways to do it:
- (a) Contour expansion at large bond cost with small complex weights. The two walls are independent apart from the factor exp(i theta * area), so sum over their relative shift.
- (b) Two ranges. For theta <= L^(-1-eps) use the exact invariance of the weights under shifting tau against sigma, where the area is linear in the shift up to an
  error of about L^(1+eps). For theta near 1/L use wall roughness, since the area under one wall fluctuates by about L^(3/2).
- (c) The functional G'^2 / G is jointly convex, so one may condition on both layers up to relative shifts and average afterwards.
Note that the shift argument alone does not 
[... 4321 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:27:23

````
command:
cd /WORK; cat notes_statement.md; echo ------; cat notes_literature.md
````

### TOOL RESULT  2026-12-26T06:27:23

````
# Brief: translation-invariant local bath with quadratic convergence to the Landauer bound

Ignore `brief_v1_old_statement.md` and `plan_v1_old_statement.md`. They answer an older, weaker statement. `input/proposal_issue.md` holds the current text.

## Exact statement
- System: one qubit, rho_S = 1/2. Bath: n = k L^D qubits on the torus (Z/LZ)^D, k qubits per site, Gibbs state at fixed beta > 0.
- H = sum over x of T_x(h). One Hermitian h on the l1 ball of radius r, ||h|| <= J, strictly independent of L and n. L > 2r. Terms need not commute.
- Any joint unitary U_L. Need q_n = <1|sigma_S|1> <= n^-3 / 2.
- Sigma_n = beta Q_n + S(sigma_S) - ln 2 = D(sigma_SB || sigma_S x tau_B), natural logarithm, Q_n = Tr[H (sigma_B - tau_B)].
- Task: prove or disprove that fixed D, k, r, J, beta, C, one h, and an infinite sequence L_m with unitaries exist such that Sigma <= C / n_m^2 for all m >= 1.
- An affirmative answer needs explicit constants, explicit h, the sequence, explicit unitaries (max cooling is allowed) and a rigorous proof of both bounds.
- Special case k = 1 is listed as "also open". It is separate from the main task.

## The bar
- arXiv:1306.4352, Theorem 6 (cache line 455): lower bound of order 1 / log^2 d, so 1/n^2 is optimal in order.
- arXiv:2411.00944: Eq. (10) gives Omega(1/n) for non-interacting baths. Eqs. (14) to (16) give a non-local spectrum with about 2 pi^2 / n^2.
- Open statement: arXiv:2411.00944 Section V, cache line 214: "In this sense, it would be interesting to explore the potential of locally interacting reservoirs,
  such as Ising models close to criticality."
- Review thread (`input/proposal_comments.md`), heuristic: ancilla with equal free energy and different energy, dyadic blocks for n^-2, critical Ising for n^(-15/8).
  Credit the ancilla idea to it.

## Construction (beta = 1, D = 2, r = 1, L odd)
Per site x, for each copy a = 1..K, qubits sigma, tau (values +1, -1) and three qubits t. In units of ln 2 the energy is
- 3 if sigma(x) = sigma(x + e1), plus 3 if sigma(x) differs from sigma(x + e2), and the same for tau. The bond cost 3 may be raised to any fixed number.
- e(t | s) with s = sigma(x) tau(x). For s = + all eight levels are 3. For s = - the levels are 1, 2, 3, 4, 5, 6, 7, 7.
  Both sums of 2^-e are exactly 1. Gibbs means are 3 and 1.984375. Uniform means are 3 and 4.375.
Plus m free qubits per site with fixed gaps g_1..g_m (generic, m = 4 to 6). So k = 5K + m.
Why it works:
- Summing over t leaves two independent zero-field Ising layers per copy.
- An odd ring cannot be perfectly antiferromagnetic, so each row of each layer has an odd number of defects along x. At low temperature this is one wall winding along y.
- s = sigma tau has one sign between the two walls and the other sign outside. Bath energy = const + slope * (area with s = -) + noise of size L.
- Translating tau against sigma is an exact symmetry of the weights, so the relative wall position is uniform.
- Careful: a shift by one lattice step also flips the antiferromagnetic pattern, so s changes sign. Use shifts by 2, which still generate Z_L for odd L.

## Proof plan
Notation: P is the law of the bath energy, N(E) the number of states up to E, G(E) = e^-E N(E) / Z = integral over u > 0 of e^-u P(E - u).
1. Rank lemma. Sort states, ranks j = 0 .. 2^n - 1. Map (b, j) to (0, 2j + b) if 2j + b < 2^n, else to (1, 2j + b - 2^n).
   Sigma = sum_(j,b) (p_j / 2)[E_target - E_j - ln 2] + h(q), h the binary entropy, q the Gibbs mass of the top half of the ranks.
   With x = E_target - E_j - ln 2 and x >= -ln 2, up to the overflow Sigma = E[x + e^-x - 1] <= C E[x^2].
2. x solves G(E + ln 2 + x) = e^-x G(E) up to discreteness, so x is a difference of ln G. If x = O(1) then G(E') >= c G(E) on the interval, because N is increasing.
   Hence E[x^2] <= C integral G'^2 / G.
3. For G >= 0 with bounded second derivative, G'^2 <= 2 G sup|G''|. The energy range has length O(n), so Sigma <= C n sup|G''| + small terms.
4. sup|G''| <= C integral theta^2
[... 12251 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:27:24

````
command:
cd /WORK; cat out/log.md; echo -----; cat input/related_index.md; python3 -I -c "
import json
d=json.load(open('input/related_issues.json'))
print(type(d),len(d))
for i in (d if isinstance(d,list) else [d]):
  print({k:(v if len(str(v))<200 else '...') for k,v in i.items()}); print(i.get('body','')[:7500])
"; echo ----; cat input/proposal_comments.md
````

### TOOL RESULT  2026-12-26T06:27:24

````
- Fri Dec 25 19:09:20 UTC 2026 Read problem entry, thread, index. No earlier solution. Candidate route found: folded strip with one domain wall.
- Fri Dec 25 19:12:36 UTC 2026 Opened the four sources. Three quick searches found no local construction with 1/n^2.
- Fri Dec 25 19:12:36 UTC 2026 Strip probe: n^2 Sigma levels off near 600 for four strips of width 4, once the lattice floor delta^2/12 is subtracted. One strip gives n^(-3/2). A 1D chain gives 1/n.
- Fri Dec 25 19:12:36 UTC 2026 Dead end: a fixed lattice step for the energies leaves a floor delta^2/12, so the step must shrink like 1/n.
- Fri Dec 25 19:12:36 UTC 2026 Gap, rank formula and embedding checks passed. Decision: attempt a full proof of the affirmative answer.
- Fri Dec 25 23:30:38 UTC 2026 The statement was tightened to translation-invariant baths. The folded-strip bath no longer qualifies. Second look started.
- Fri Dec 25 23:49:11 UTC 2026 New candidate: two Ising layers, antiferromagnetic along x, on a torus with odd L. Each layer holds a forced wall. An ancilla makes the energy count the area between the walls.
- Fri Dec 25 23:49:11 UTC 2026 Wall-model numerics: n^2 Sigma is flat for four or more copies (873 and 876 at L = 41 and 61, lattice floor subtracted). One copy grows. Full enumeration at L = 3 and 5 agrees with the wall model.
- Fri Dec 25 23:49:11 UTC 2026 Dead ends: noisy cellular automata as a source of equal free energies (too heavy), and the full model at L = 5 with all frequencies (stopped at the time limit).
- Fri Dec 25 23:49:11 UTC 2026 Remaining hard step: power decay of the characteristic function of one copy, for theta between 1/L^2 and log(L)/L. Decision: attempt a full proof.
- Fri Dec 25 23:54:58 UTC 2026 Prior-work search. No public local or translation-invariant bath with 1/n^2 found. Zenodo 25345168 (17 December 2026) has the sharp law for unrestricted baths and the Fisher information mechanism, to be cited. Dead end: the Dobrushin and Hryniv paper could not be opened.
-----
# Issues that name PC-90901 (full bodies in related_issues.json, read one with a short script)

- #8553 by DavetheSlayer, 2026-12-26T04:56, labels type:solution,needs-review,no-checker: [Partial progress] PC-90901: Exact spectral, thermodynamic, and dyadic-shell obstructions to quadratic Landauer convergence in locally interacting n-q
  Result: Partial progress 
<class 'list'> 1
{'number': 8553, 'title': '[Partial progress] PC-90901: Exact spectral, thermodynamic, and dyadic-shell obstructions to quadratic Landauer convergence in locally interacting n-qubit thermal baths', 'labels': ['type:solution', 'needs-review', 'no-checker'], 'author': 'DavetheSlayer', 'created': '2026-12-26T04:56:22Z', 'state': 'OPEN', 'body': '...'}
### Problem
PC-90901

### Which open part does this address?
Addresses the main open question of PC-90901 (whether a translation-invariant, $L$-independent $(D, k, r, J)$-local $n$-qubit thermal bath on $(\mathbb{Z}/L\mathbb{Z})^D$ can achieve $\Sigma_{n_m} \le C / n_m^2$ at $q_{n_m} \le \frac{1}{2} n_m^{-3}$) by proving six unconditional structural theorems (ruling out clustering phases, 1D periodic Ising baths, $o(n^2)$-heat-capacity critical points under all unitaries, and $O(\sqrt{n})$-peaked Gaussian or bimodal first-order baths under max-cooling), constructing an explicit purely rational unrestricted bath achieving $\Sigma_n \le 20/n^2$, and establishing an Exact Conditional Reduction Theorem isolating the necessary and sufficient dyadic-shell conditions.

### Earlier submissions this builds on
None (first submission on PC-90901).

### Result
Partial progress

### Claim
We prove six unconditional theorems and an Exact Conditional Reduction Theorem for finite-size Landauer erasure with an $n$-qubit thermal bath ($d = 2^n$, $q_n \le \frac{1}{2} n^{-3}$), certified by 18 exact rational/integer positive certificates and 12 adversarial negative controls (pure Python 3 stdlib `int`/`Fraction`, zero floating-point checks):

1. **Theorem 1 (E
[... 11062 more characters cut ...]
````

## ASSISTANT  2026-12-26T06:38:48

I have a route to a complete proof. I'll check the exact demands in the problem text before fixing constants.

### TOOL CALL Bash  2026-12-26T06:38:49

````
command:
cd /WORK; python3 -I -c "
import json
d=json.load(open('input/problem.json'))
for k,v in d.items(): print('##',k,':',str(v)[:3800])
" | head -c 10500; echo; grep -n -i "explicit\|constant" input/proposal_issue.md | cut -c1-900 | head -20
````

### TOOL RESULT  2026-12-26T06:38:49

````
## id : PC-090901
## no : 90901
## title : Can a locally interacting n-qubit thermal bath achieve quadratic convergence to the Landauer bound?
## summary : **Model.** Consider finite-size Landauer erasure of a single qubit system $\mathsf{S}$ ($\mathcal{H}_{\mathsf{S}} = \mathbb{C}^2$) initialized in the maximally mixed state $\rho_{\mathsf{S}} = \mathbb{1}_{\mathsf{S}}/2$, coupled
## statement : **Model.** Consider finite-size Landauer erasure of a single qubit system $\mathsf{S}$ ($\mathcal{H}_{\mathsf{S}} = \mathbb{C}^2$) initialized in the maximally mixed state $\rho_{\mathsf{S}} = \mathbb{1}_{\mathsf{S}}/2$, coupled to a thermal reservoir $\mathsf{B}$ of $n$ qubits ($\mathcal{H}_{\mathsf{B}} = (\mathbb{C}^2)^{\otimes n}$, dimension $d_{\mathsf{B}} = 2^n$) initialized in its Gibbs state $\tau_{\mathsf{B}}^{(L)} = e^{-\beta H_{\mathsf{B}}^{(L)}} / \operatorname{Tr}(e^{-\beta H_{\mathsf{B}}^{(L)}})$ at fixed inverse temperature $\beta > 0$ (where $n = k L^D$ as defined below).

An erasure protocol applies an arbitrary joint unitary $U_L$ on $\mathcal{H}_{\mathsf{S}} \otimes \mathcal{H}_{\mathsf{B}}$ to produce $\sigma_{\mathsf{SB}}^{(L)} = U_L (\rho_{\mathsf{S}} \otimes \tau_{\mathsf{B}}^{(L)}) U_L^\dagger$, with reduced states $\sigma_{\mathsf{S}}^{(L)} = \operatorname{Tr}_{\mathsf{B}} \sigma_{\mathsf{SB}}^{(L)}$ and $\sigma_{\mathsf{B}}^{(L)} = \operatorname{Tr}_{\mathsf{S}} \sigma_{\mathsf{SB}}^{(L)}$. We require the final system state to satisfy

```math
\langle 1 | \sigma_{\mathsf{S}}^{(L)} | 1 \rangle = q_n \le \frac{1}{2} n^{-3}
```

(matching the $\alpha > 2$ scaling $q = \frac{1}{2}n^{-\alpha}$ used in Lipka-Bartosik and Perarnau-Llobet 2025, text following Eq. (15), so that the residual-error contribution to entropy production is $O(n^{-3} \log n) = o(n^{-2})$). The **entropy production** of the erasure process is

```math
\Sigma_n = \beta Q_n + \Delta S_{\mathsf{S}}^{(n)} = D\bigl(\sigma_{\mathsf{SB}}^{(L)} \,\big\|\, \sigma_{\mathsf{S}}^{(L)} \otimes \tau_{\mathsf{B}}^{(L)}\bigr) \ge 0,
```

where $Q_n = \operatorname{Tr}\bigl[H_{\mathsf{B}}^{(L)}(\sigma_{\mathsf{B}}^{(L)} - \tau_{\mathsf{B}}^{(L)})\bigr]$ is the heat dumped into the bath and $\Delta S_{\mathsf{S}}^{(n)} = S(\sigma_{\mathsf{S}}^{(L)}) - \ln 2$ (natural log; note $\Delta S_{\mathsf{S}}^{(n)} \to -\ln 2$ as $q_n \to 0$).

**Translation-invariance and locality constraint on the reservoir.** Fix a spatial dimension $D \in \mathbb{N}$, a unit-cell size $k \in \mathbb{N}$ (qubits per lattice site), a finite interaction range $r \in \mathbb{N}$, and a local interaction bound $J > 0$, all independent of $L$ and $n$. Let $B_r(0) = \{y \in \mathbb{Z}^D : \|y\|_1 \le r\}$ be the finite $\ell_1$-ball of radius $r$, and fix a single Hermitian operator $h = h^\dagger$ acting on the $k |B_r(0)|$ qubits belonging to the unit cells in $B_r(0)$ with operator norm $\|h\| \le J$, **strictly independent of $L$ and $n$**. For any integer $L > 2r$, place a unit cell of $k$ qubits at each site of the periodic cubic lattice $\Lambda_L = (\mathbb{Z}/L\mathbb{Z})^D$ (total qubit count $n = k L^D$), so that $B_r(0)$ embeds injectively into $\Lambda_L$ modulo $L$, and define the **translation-invariant, $L$-independent $(D, k, r, J)$-local** reservoir Hamiltonian

```math
H_{\mathsf{B}}^{(L)} = \sum_{x \in \Lambda_L} T_x(h),
```

where $T_x$ is the unitary translation operator shifting every lattice coordinate by $x \pmod L$ (acting identically across unit cells). Interactions need not be commuting; the single-qubit-per-site case is $k = 1$, while $k = 2$ accommodates one ancilla qubit per lattice spin. Note that any scalar operator $h \propto \mathbb{1}$ gives a maximally mixed Gibbs state and forces $q_n = 1/2$, violating $q_n \le \frac{1}{2} n^{-3}$ for all $n \ge 2$.

**Task.** Prove or disprove: there exist fixed constants $D \in \mathbb{N}$, $k \in \mathbb{N}$, $r \in \mathbb{N}$, $J > 0$, $\beta > 0$, and $C > 0$, a single fixed ($L$- and $n$-independent) local term $
[... 8468 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T06:42:49

````
command:
cd /WORK; date -u; mkdir -p out/src out/runs src_tmp
cat > notes.md <<'E'
# Notes PC-90901 (working memory)
Started 2026-12-26 06:27 UTC. COMPLETE ROUTE FOUND (07:xx): affirmative answer.
Bath: D=2,r=1,beta=1,L odd, k=64 = 10 copies type A (sigma,tau,t) + 10 type B + 4 free qubits, gaps 1,2^(1/4),2^(1/2),2^(3/4). Bond cost J=10
 (x-bond cost if equal, y-bond cost if different). Ancilla: s=+ both levels ln2. s=-: A levels ln9, ln(9/8). B levels ln17, ln(17/16).
Hard lemma (one copy decay) by SHIFT ONLY, no wall roughness: conditional on both walls, resum bubbles by cluster expansion with theta. Shift tau by 2 columns
 multiplies E[e^{i theta E}|walls] by EXACT ratio r^{+-1} (up to L^2 e^{-R}), r=exp(2L(g_- - g_+)(theta)). Geometric sum => |psi|<= C/(L|1-r|)+ C E[width]/L.
Resonances 2 L theta v in 2 pi Z killed by two species with speeds Delta_A, Delta_B (elementary bound on log of rational != 1; theta L <= C sqrt(log L)).
Wall width: E width <= C L^{2/3} sqrt(log L), from (i) Peierls quasi-geodesic by XOR with loop, (ii) exact band of layer transfer matrix (Jordan-Wigner) for
 f(y)=E S(y) conj S(0), S=sum (-1)^x e^{i pi x/L} sigma, (iii) bubble noise O(L). rows spaced L^{2/3}. So c0=1/3, K=10 suffices (10/3>3).
Small theta: |psi|<=C/(L^2 theta). Large theta: free qubits; gaps 2^{i/4} badly approximable. Blur eps=n^-1.05. Sigma <= C int G'^2/G <= C n sup|G''|.
Sharp: limsup n^2 Sigma <= (ln2)^2/2 * 64^2 * I(limit law), about 3.5e3.
Files: out/proof.md, out/verify.py. src_tmp for tests.
E
cat > src_tmp/t1.py <<'E'
import numpy as np, itertools, math
def layer(L,J):
    w=math.exp(-J); K=J/2; Ks=math.atanh(w)
    N=1<<L
    st=np.array(list(itertools.product([1,-1],repeat=L)))
    eq=(st==np.roll(st,-1,1)).sum(1)
    v1=np.exp(-J*eq/2)
    ham=(st[:,None,:]!=st[None,:,:]).sum(2)
    T=v1[:,None]*w**ham*v1[None,:]
    return st,T,K,Ks
for L,J in((3,1.7),(5,1.7),(7,2.5)):
    st,T,K,Ks=layer(L,J); w=math.exp(-J)
    pw=1<<np.arange(L-1,-1,-1)
    idx=lambda s:((1-s)//2)@pw
    flip=idx(-st); shift=idx(np.roll(st,1,1))
    A=np.cosh(2*K)*np.cosh(2*Ks); eps=lambda q:np.arccosh(A-np.cos(q))
    kap=(1-w*w)**(L/2)*math.exp(-K*L)
    for p in(1,-1):
        q=2*np.pi/L*(np.arange(L)+(0 if p==1 else .5))
        pred=[]
        for occ in itertools.product([0,1],repeat=L):
            if sum(occ)%2: pred.append(kap*math.exp(sum(eps(q)*(.5-np.array(occ)))))
        P=np.zeros((1<<L,1<<L)); P[np.arange(1<<L),flip]=1
        proj=(np.eye(1<<L)+p*P)/2
        ev=np.sort(np.linalg.eigvalsh(proj@T@proj))[::-1][:1<<(L-1)]
        pred=np.sort(pred)[::-1]
        print(L,p,'max rel err',np.max(np.abs(ev/pred-1)))
        # momentum check of the band
        U=np.zeros_like(P); U[shift,np.arange(1<<L)]=1
        for m in range(L):
            k=2*np.pi*m/L
            Pk=sum(np.exp(-1j*k*j)*np.linalg.matrix_power(U,j) for j in range(L))/L
            M=Pk@proj@T@proj; M=(M+M.conj().T)/2
            top=np.linalg.eigvalsh(M)[-1]
            Lam=kap*math.exp(eps(q).sum()/2)
            qq=k-(0 if p==1 else np.pi)
            if L<7: print('   mom',m,top/(Lam*math.exp(-eps(qq))))
E
cat > src_tmp/t2.py <<'E'
import numpy as np, math
from fractions import Fraction as F
from scipy.interpolate import BPoly
ln=math.log
DA=11/3*ln(2)-2*ln(3); DB=ln(2)-(ln(17)-16/17*4*ln(2)); print('Delta',DA,DB)
# density of sum via fourier
def fisher(scales):
    S=sum(scales); N=1<<16; X=S*1.0
    t=np.fft.rfftfreq(N,d=2*X/N)*2*np.pi
    ph=np.ones_like(t)
    for s in scales: ph=ph*np.sinc(t*s/2/np.pi)
    f=np.fft.irfft(ph*np.exp(-1j*t*0),N)/(2*X/N); fp=np.fft.irfft(1j*t*ph,N)/(2*X/N)
    m=f>1e-9*f.max()
    return (fp[m]**2/f[m]).sum()*(2*X/N)
I10=fisher([1]*10); print('I10',I10, 'I5',fisher([1]*5))
I=fisher([DA]*10+[DB]*10); print('I',I,'C*',.5*ln(2)**2*64**2*I,'Stam',.5*ln(2)**2*4096*I10/(DA**2+DB**2))
g=[2**(i/4) for i in range(4)]
print('hnorm',10*(40+ln(9))+10*(40+ln(17))+sum(g))
for L in(13,15,17,19):
    n=64*L*L; p=1/(1+math.e); M=L*L
    q=sum(math.comb(M,i)*p**i*(1-p)**(M-i) for i in range((M+1)//2,M+1)); print(L,q,.5/n**3,math.exp(-2*(.5-p)**2*M))
# straight-wall model: n^2 Sigma for the real parameters
def rho(e,th): return sum(np.exp(-x)*np.exp(1j*th*x) for x in e)
def run(L):
    n=64*L*L
    lp=[ln(2)]*2; A=[ln(9),ln(9/8)]; B=[ln(17),ln(17/16)]
    rng=n*0.35; N=1<<21
    h=0.02; th=2*np.pi*np.fft.fftfreq(N,d=h)
    msk=np.abs(th)<25/L; t=th[msk]
    psi=np.ones(len(t),complex)
    for e in(A,B):
        r=(rho(e,t)/rho(lp,t))**L; s=sum(r**d for d in range(0,L+1))  # crude: d = number of minus sites per row
        ds=np.arange(0,L)  # d uniform on 0..L-1
        s=sum(r**d for d in ds)/L*rho(lp,t)**(L*L)
        psi=psi*s**10
    for gi in g: psi=psi*((1+np.exp(-gi+1j*t*gi))/(1+math.exp(-gi)))**(L*L)
    full=np.zeros(N,complex); G=np.zeros(N,complex)
    # center: mean
    dt=1e-9
    return n,th,msk,t,psi,h,N
def sigma(L):
    n,th,msk,t,psi,h,N=run(L)
    i0=np.argmin(np.abs(t)); order=np.argsort(t); to=t[order]; ang=np.unwrap(np.angle(psi[order])); j=np.argmin(np.abs(to)); mean=(ang[j+1]-ang[j-1])/(to[j+1]-to[j-1])
    P=np.zeros(N,complex); P[msk]=psi*np.exp(-1j*t*mean)/(1-1j*t)
    G=np.real(np.fft.fft(P))/(N*h); G=np.fft.fftshift(G); E=(np.arange(N)-N//2)*h
    Pd=np.zeros(N,complex); Pd[msk]=psi*np.exp(-1j*t*mean); p=np.fft.fftshift(np.real(np.fft.fft(Pd)))/(N*h)
    m=G>1e-7*G.max(); lo,hi=np.where(m)[0][[0,-1]]
    E,G,p=E[lo:hi],G[lo:hi],p[lo:hi]
    lnN=np.log(G)+E   # increasing
    E2=np.interp(lnN+ln(2),lnN,E); x=E2-E-ln(2); ok=lnN+ln(2)<lnN[-1]
    return n,n*n*((p*(x+np.exp(-x)-1))[ok]).sum()*h,p.sum()*h
for L in(9,17,25): print(L,sigma(L))
E
PY=python3; python3 -c "import scipy" 2>/dev/null || PY=/TOOLS/python3; echo $PY; OMP_NUM_THREADS=4 $PY -I src_tmp/t1.py; OMP_NUM_THREADS=4 $PY -I src_tmp/t2.py
````

### TOOL RESULT  2026-12-26T06:42:50

````
Sat Dec 26 06:42:49 UTC 2026
python3
3 1 max rel err 6.439293542825908e-15
   mom 0 1.0000000000000002
   mom 1 1.0
   mom 2 1.0000000000000007
3 -1 max rel err 3.9968028886505635e-15
   mom 0 0.9999999999999991
   mom 1 0.9999999999999999
   mom 2 0.9999999999999996
5 1 max rel err 9.43689570931383e-15
   mom 0 1.0000000000000004
   mom 1 1.0000000000000002
   mom 2 1.0000000000000007
   mom 3 1.0000000000000002
   mom 4 1.0000000000000002
5 -1 max rel err 2.539080057317733e-13
   mom 0 1.0
   mom 1 1.0000000000000004
   mom 2 1.0000000000000007
   mom 3 1.0000000000000002
   mom 4 1.0000000000000007
7 1 max rel err 2.25075513782258e-11
7 -1 max rel err 1.0856360255218078e-10
Delta 0.34431508471691297 0.46942910449411135
I10 1.203579781289006 I5 2.4426213761492632
I 3.5435023968039916 C* 3486.692160247497 Stam 3494.3223501735106
hnorm 855.5895927218077
13 8.77771164161863e-11 3.9515726286507295e-13 1.4557397338515657e-08
15 9.174107534083948e-14 1.6744898834019205e-13 3.683288552764798e-11
17 3.727342535762829e-17 7.901991425948902e-14 3.966518332147197e-14
19 5.867603167945914e-21 4.054230874776264e-14 1.818046151412756e-17
9 (5184, np.float64(2911.4506178177003), np.float64(0.999999989170928))
17 (18496, np.float64(3291.767340461999), np.float64(0.9999999898204898))
25 (40000, np.float64(3391.7713896323585), np.float64(0.9999999900724263))
````

## ASSISTANT  2026-12-26T06:42:55

The spectrum, the momentum labels and the target constant all check out numerically. Next I'll open the sources the proof relies on, mainly the cluster expansion theorem.

### TOOL CALL Bash  2026-12-26T06:42:58

````
command:
cd /WORK; ls dl dl/*; mkdir -p dl/fv dl/ds; cd dl/fv; curl -s -L -m 90 -A "Mozilla/5.0 (compatible; generic-research-client)" -o ch5.pdf "https://www.unige.ch/math/folks/velenik/smbook/Cluster_Expansion.pdf"; file ch5.pdf; (pdftotext -layout ch5.pdf ch5.txt && grep -n "Theorem 5\.\|(5\.10)\|(5\.8)\|(5\.29)\|Kotec" ch5.txt | head -40)
cd ../ds; curl -s -L -m 60 -A "Mozilla/5.0 (compatible; generic-research-client)" -o proof.md "https://raw.githubusercontent.com/DavetheSlayer/physics-commons-solutions/559aad990dd66752bd4ccb0e469b0c2d7d08003f/pc-90901/proof.md"; wc proof.md; grep -n -i "translation-invariant\|open" proof.md | cut -c1-300 | head -12
````

### TOOL CALL WebSearch  2026-12-26T06:42:59

````
query:
Landauer erasure translation-invariant local Hamiltonian bath quadratic convergence 1/n^2 entropy production Ising domain wall proof 2026

mode:
extended
````

### TOOL RESULT  2026-12-26T06:43:00

````
dl:
prior1

dl/prior1:
cit.json
cit2.json
dro.html
f.txt
fsh.pdf
fsh.txt
g.txt
h1139951
h1557751
h1581816
hryniv.pdf
r25341997.json
r25345168.json
r25444623.json
zen1.json
zen2.json
zen3.json
zen4.json
ch5.pdf: HTML document, Unicode text, UTF-8 text, with very long lines (33488), with CRLF, LF line terminators
/bin/bash: line 2: pdftotext: command not found
  216  3982 30697 proof.md
3:**Problem:** Physics Commons **PC-90901** ([Issue #7733](https://github.com/OpenRSI-Foundation/physics-commons/issues/7733)) -- *Can a locally interacting $n$-qubit thermal bath achieve quadratic convergence to the Landauer bound?*
5:**Status:** **Partial progress** (six unconditional theorems plus an Exact Conditional Reduction Theorem, backed by 18 exact rational/integer positive certificates and 12 adversarial negative controls verified in pure Python 3 standard-library arithmetic with zero floating-point checks). We do not
15:- **Translation-invariant $(D, k, r, J)$-local reservoir:** for fixed $D, k, r \in \mathbb{N}$, $J > 0$, and an $L$-independent Hermitian operator $h = h^\dagger$ supported on the $\ell_1$-ball $B_r(0) = \{y \in \mathbb{Z}^D : \|y\|_1 \le r\}$ with $\|h\| \le J$, define on the periodic torus $\La
80:2. **(Clustering / finite-correlation-length $\Omega(1/n)$ obstruction)** *For a translation-invariant $(D, k, r, J)$-local Hamiltonian $H_{\mathsf{B}}^{(L)} = \sum_{x \in \Lambda_L} T_x(h)$ with $\|h\| \le J$ and $n = k L^D$,*
191:**Theorem 6 (Exact Conditional Reduction Theorem).** *Let $H_{\mathsf{B}}^{(L_m)} = \sum_{x \in \Lambda_{L_m}} T_x(h)$ be any translation-invariant $(D, k, r, J)$-local bath sequence ($\|h\| \le J$, $L_m \to \infty$, $n_m = k L_m^D$) at fixed $\beta > 0$ achieving $q_{\min}(n_m) \le \frac{1}{2}
````

### TOOL CALL WebSearch  2026-12-26T06:43:00

````
query:
Schultz Mattis Lieb two-dimensional Ising model as a soluble problem of many fermions transfer matrix eigenvalues cosh epsilon = cosh 2K cosh 2K* - cos q even odd sector

mode:
standard
````

### TOOL RESULT  2026-12-26T06:43:05

````
Web search results for query: "Schultz Mattis Lieb two-dimensional Ising model as a soluble problem of many fermions transfer matrix eigenvalues cosh epsilon = cosh 2K cosh 2K* - cos q even odd sector"

Links: [{"title":"two dimensional ising model as a soluble problem of many fermions","url":"https://collaborate.princeton.edu/en/publications/two-dimensional-ising-model-as-a-soluble-problem-of-many-fermions/"},{"title":"Reviews of Modern Physics","url":"https://research.ibm.com/publications/two-dimensional-ising-model-as-a-soluble-problem-of-many-fermions"},{"title":"Reviews of Modern Physics","url":"https://researcher.watson.ibm.com/publications/two-dimensional-ising-model-as-a-soluble-problem-of-many-fermions"},{"title":"tifr.res.in","url":"https://theory.tifr.res.in/~tridib/ReferenceMaterial/RevModPhys.36.856.pdf"},{"title":"Legerdemain in Mathematical Physics: Structure, Tricks, and Lacunae in Derivations of the Partition Function of the Two-Dimensional Ising Model and in Proofs of The Stability of Matter","url":"https://arxiv.org/pdf/2009.12016"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9710203"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/cond-mat/9807388"},{"title":"Exact solution of three-dimensional (3D) spinless fermions","url":"https://arxiv.org/pdf/2512.06000"},{"title":"s3df.slac.stanford.edu","url":"https://s3df.slac.stanford.edu/people/mpeskin/Physics212/Ising2d.pdf"},{"title":"Two-Dimensional Ising Model as a Soluble Problem of Many Fermions","url":"https://scilit.com/publications/72f29ceddd66bb42a4bb540444158512"}]

The search confirmed the paper's basic details but did not return the transfer-matrix eigenvalue formula or the even/odd sector treatment you asked about.

- **Publication:** The paper is by T. D. Schultz, D. C. Mattis, and E. H. Lieb, published in Reviews of Modern Physics, vol. 36 (3), 856-871, 1 July 1964, with DOI 10.1103/RevModPhys.36.856.
- **Main idea:** Per a 2026 arXiv paper, a two-dimensional (2D) Ising model serves as a soluble problem of many fermions. A later paper describes the method as application of the J-W transformations ... and then reduction of the problem to a problem of many fermions on a one-dimensional lattice.
- **Structure of the argument:** The paper's own introduction says the two-dimensional Ising model reduces in some ways to one of them, being just the diagonization of a quadratic form.
- **Lecture notes:** Mark Peskin's Physics 212 notes follow the Schultz–Mattis–Lieb method and refer readers to the paper for details, but the excerpt I saw did not include the eigenvalue formula.

I did not find a source that states the cosh ε = cosh 2K cosh 2K* − cos q relation or discusses the even and odd fermion-number sectors. To verify those, I'd need the full text (a PDF copy of the paper is listed at tifr.res.in) or a follow-up search on the eigenvalue formula.


````

### TOOL RESULT  2026-12-26T06:43:07

````
Web search results for query: "Landauer erasure translation-invariant local Hamiltonian bath quadratic convergence 1/n^2 entropy production Ising domain wall proof 2026"

Links: [{"title":"Minimizing Dissipation via Interacting Environments: Quadratic Convergence to Landauer Bound","url":"https://arxiv.org/pdf/2411.00944"},{"title":"Local and Global Erasure of Distributed Records","url":"https://arxiv.org/pdf/2608.05753"},{"title":"Quantum Mpemba Speedups in the Thermodynamics of Landauer Erasure","url":"https://qubitzoo.org/References/chattopadhyay-2026-quantum-mpemba-speedups-in"},{"title":"Generalized Landauer bound from absolute irreversibility","url":"https://arxiv.org/pdf/2310.05449"},{"title":"Approaching the Landauer Bound without Slowing Down","url":"https://arxiv.org/pdf/2407.03096"},{"title":"Approaching the Landauer Bound without Slowing Down","url":"https://arxiv.org/html/2407.03096"},{"title":"Minimizing Dissipation via Interacting Environments: Quadratic Convergence to Landauer Bound","url":"https://arxiv.org/html/2411.00944"},{"title":"Quantum Mpemba Speedups in the Thermodynamics of Landauer Erasure","url":"https://arxiv.org/html/2608.16254v1"},{"title":"Landauer's Principle: Energy Cost of Bit Erasure","url":"https://www.emergentmind.com/topics/landauer-s-principle"}]

The search didn't turn up a 2026 proof matching your exact specification (translation-invariant local Hamiltonian, Ising domain wall). It did surface the paper that appears to be the basis for your query, plus some related work.

- **The core result (arXiv 2411.00944):** The paper is titled Minimizing Dissipation via Interacting Environments: Quadratic Convergence to Landauer Bound. Its results table lists a 2π² n⁻² entropy production bound for Landauer erasure as "this work." The paper's main lower bound is different: for non-interacting environments, entropy production Σ can decay at most as O(1/n). The 1/n² scaling therefore depends on interactions in the environment.
- **Criticality caveat:** A separate appendix of the same paper states that criticality is not sufficient to experience a quadratic scaling of entropy production. This matters if your Ising domain-wall setting is near a phase transition.
- **Related but different:** An Ising-style "approaching Landauer without slowing down" paper (arXiv 2407.03096) reports entropy production that vanishes as N⁻¹ in the large-N limit, which is linear rather than quadratic. Its setting is degenerate coherent states, not a local bath.
- **Not what you asked for:** Other hits concerned quantum Mpemba speedups and distributed-record erasure. Neither addresses translation-invariant local Hamiltonians or domain walls.

To check the specific hypotheses (translation invariance, locality, the domain-wall case) and whether a 2026 proof exists, I'd need to read the full text of 2411.00944 and search for newer citing papers. I can run that search if you want.


````

### TOOL CALL Bash  2026-12-26T06:43:11

````
command:
cd /WORK; T=/TOOLS/read_paper.py; python3 -I $T math-ph/0304003 | cut -c1-300 | head -40; python3 -I $T math-ph/0304003 --lines 60-190 | cut -c1-400; for i in 2009.12016 cond-mat/9710203; do python3 -I $T $i | cut -c1-200| head -25; done
````

### TOOL RESULT  2026-12-26T06:43:17

````
cache file: /PAPERS/math_ph_0304003.txt (657 lines)
# Cluster expansions and correlation functions

arXiv:math-ph/0304003 (fetched 2026-12-26)

## Abstract

A cluster expansion is proposed, that applies to both continuous and discrete systems. The assumption for its convergence involves an extension of the neat Kotecky-Preiss criterion. Expressions and estimates for correlation functions are also presented. The results are applied to systems of interact

Full text source: arxiv html

section headings:
   13: # Cluster expansions & correlation functions
   38: ## 1. Introduction
   70: ## 2. Cluster expansions
   99: ###### Theorem 1 (Cluster expansion) .
  121: ###### Proof.
  225: ## 3. Correlation functions
  243: ###### Theorem 2 (Correlation functions) .
  268: ###### Theorem 3 (Decay of correlations) .
  313: ###### Proof of Theorem 3 .
  366: ###### Proof of Theorem 2 .
  390: ## 4. Illustrations
  396: ### 4.1. Classical interacting gas
  460: ### 4.2. Polymer models
  479: ### 4.3. Quantum interacting gas
  583: ## References
   60: 
   61: The goal of this paper is to present a general theorem that applies to both continuous and discrete
   62: systems. The condition for the convergence is given by an extension of the criterion of Kotecký
   63: and Preiss, see Equation ( 3 ) below, and the contribution of cluster terms involves explicit
   64: expressions. Furthermore, we derive expressions and
   65: estimates for correlation functions.
   66: 
   67: The theorems presented here are illustrated in Section 4 in three different situations,
   68: namely classical and quantum gases of interacting particles, and lattice polymer models.
   69: 
   70: ## 2. Cluster expansions
   71: 
   72: Let $({\mathbb{A}},{\mathcal{A}},\mu)$ be a measure space; $\mu$ is a complex measure and
   73: $|\mu|({\mathbb{A}})<\infty$, where $|\mu|$ is the total variation (absolute value) of $\mu$.
   74: Let $\zeta$ be a complex measurable symmetric function on ${\mathbb{A}}\times{\mathbb{A}}$.
   75: The partition function $Z$ is defined by
   76: 
   77: $Z=\sum_{n\;\geqslant\;0}\frac{1}{n!}\int{\rm d}\mu(A_{1})\dots\int{\rm d}\mu(A_{n})\prod_{1\;\leqslant\;i<j\;\leqslant\;n}\bigl(1+\zeta(A_{i},A_{j})\bigr).$
   78: 
   79: (1)
   80: 
   81: The term $n=0$ of the sum is understood to be 1.
   82: 
   83: We denote by ${\mathcal{G}}_{n}$ the set of all (unoriented)
   84: graphs with $n$ vertices, and ${\mathcal{C}}_{n}\subset{\mathcal{G}}_{n}$ the set of connected graphs of $n$ vertices.
   85: We introduce the following combinatorial function on finite sequences $(A_{1},\dots,A_{n})$ of ${\mathbb{A}}$:
   86: 
   87: $\varphi(A_{1},\dots,A_{n})=\begin{cases}1&\text{if }n=1\\
   88: \frac{1}{n!}\sum_{G\in{\mathcal{C}}_{n}}\prod_{(i,j)\in G}\zeta(A_{i},A_{j})&\text{if }n\;\geqslant\;2.\end{cases}$
   89: 
   90: (2)
   91: 
   92: The product is over edges of $G$. A sequence
   93: $(A_{1},\dots,A_{n})$ is a cluster if the graph with $n$ vertices and an edge between $i$ and $j$ whenever
   94: $\zeta(A_{i},A_{j})\neq 0$, is connected.
   95: 
   96: The cluster expansion allows to express the logarithm of the partition function as a sum (or an
   97: integral) over clusters.
   98: 
   99: ###### Theorem 1 (Cluster expansion) .
  100: 
  101: Assume that $|1+\zeta(A,A^{\prime})|\;\leqslant\;1$ for all $A,A^{\prime}\in{\mathbb{A}}$ , and that there exists a nonnegative
  102: function $a$ on ${\mathbb{A}}$ such that for all $A\in{\mathbb{A}}$ ,
  103: 
  104: $\int{\rm d}|\mu|(A^{\prime})\,|\zeta(A,A^{\prime})|\,\,{\rm e}^{a(A^{\prime})}\,\;\leqslant\;a(A),$
  105: 
  106: (3)
  107: 
  108: and $\int{\rm d}|\mu|(A)\,{\rm e}^{a(A)}\,<\infty$ . Then we have
  109: 
  110: $Z=\exp\Bigl\{\sum_{n\;\geqslant\;1}\int{\rm d}\mu(A_{1})\dots\int{\rm d}\mu(A_{n})\,\varphi(A_{1},\dots,A_{n})\Bigr\}.$
  111: 
  112: Combined sum and integrals converge absolutely. Furthermore, we have for all $A_{1}\in{\mathbb{A}}$
  113: 
  114: $1+\s
[... 6450 more characters cut ...]
````

## ASSISTANT  2026-12-26T06:45:07

Route is complete on paper, and Ueltschi's theorem gives exactly the expansion statement I need. I'm writing the full proof now.

### TOOL CALL Bash  2026-12-26T06:48:00

````
command:
cd /WORK; cat > out/proof.md <<'E'
# A translation-invariant local bath with entropy production of order 1/n^2

Logarithms are natural. `C`, `c` denote positive constants that do not depend on `L`. They may change from line to line. "Large L" means `L >= L_0` for a constant `L_0`.

## 0. Result

**Theorem.** Take `D = 2`, `r = 1`, `beta = 1`, `k = 64` and the classical nearest-neighbour term `h` of Section 1, with `||h|| <= 856`. Let `L` be odd, `n = 64 L^2`, and let `U_L` be the max-cooling permutation of Section 2. Then

1. `q_n <= exp(-2 (1/2 - 1/(1+e))^2 L^2) <= n^-3 / 2` for every odd `L >= 17`.
2. `limsup n^2 Sigma_n <= C* < 3500` as `L` runs through the odd integers, with `C* = (ln 2)^2/2 * 64^2 * I(S) / m^4`. Here `I` is the Fisher information, `S = Delta_A (U_1+...+U_10) + Delta_B (V_1+...+V_10)` with independent uniform variables on [0,1], `Delta_A = (11/3) ln 2 - 2 ln 3`, `Delta_B = (81/17) ln 2 - ln 17`, and `m` in `[1 - 3e-15, 1]` is a magnetization.

Consequently, with `L_m = 2m + 15`, there is a constant `C` with `q_n <= n^-3/2` and `Sigma_n <= C/n^2` for all `m >= 1`, and `C = 3500` works for all large `m`. (Every single `Sigma_n` is finite, so the finitely many remaining sizes only change the constant.) This answers the question in the affirmative.

By the lower bound of Reeb and Wolf (arXiv:1306.4352, Theorem 6) the order `1/n^2` cannot be improved.

**Idea.** On a torus of odd width, an Ising layer that is antiferromagnetic along x cannot satisfy all bonds. At low temperature each layer has exactly one long domain wall, which winds along y. Take two independent layers `sigma`, `tau`. The sign `sigma tau` changes across each wall. Ancilla qubits see this sign. They have the same partition function for both signs but a different mean energy. So the relative position of the two walls is exactly uniform, while the bath energy is linear in it, over a range of order `L^2`. A sum of 20 such energies has a smooth law on the scale `n`, and a smooth law on the scale `n` gives `Sigma = O(1/n^2)`.

## 1. The bath

Every site `x` of `(Z/LZ)^2` carries 10 copies of type A, 10 copies of type B and 4 free qubits. A copy has three qubits: two spins `sigma, tau` in {+1,-1} and an ancilla bit `t` in {0,1}. So `k = 20*3 + 4 = 64`. Put `J = 10` for the bond cost. The local term `h` is diagonal and is the sum of

- for each copy and for `eta = sigma, tau`: `J * 1[eta(0) = eta(e1)] + J * 1[eta(0) != eta(e2)]`,
- for each copy: `e(t(0) | s)` with `s = sigma(0) tau(0)`. For `s = +`: `e = ln 2` for both `t`. For `s = -`: levels `ln 9, ln(9/8)` in type A and `ln 17, ln(17/16)` in type B,
- for the free qubits: `g_i * (occupation of qubit i)` with `g_i = 2^(i/4)`, `i = 0,1,2,3`.

All terms are nonnegative and `||h|| <= 10(40 + ln 9) + 10(40 + ln 17) + sum g_i < 856`. The term uses the sites `0, e1, e2` only and does not depend on `L`.

**Ancilla.** `sum_t exp(-e(t|s)) = 1` for `s = +` and `s = -`, since `1/2+1/2 = 1/9+8/9 = 1/17+16/17 = 1`. Hence, after summing over `t`, the layers `sigma` and `tau` are independent, and each has the law `P(eta) = exp(-J |E(eta)|)/Z`, where `E(eta)` is its set of unsatisfied bonds. Put `rho_s(theta) = sum_t exp(-e(t|s)) exp(i theta e(t|s))`. Then `rho_s(0) = 1`. The ancilla means are `ln 2` for `s = +` and `ln 2 - Delta` for `s = -`, with `Delta_A = ln 2 - (2 ln 3 - (8/3) ln 2) = (11/3) ln 2 - 2 ln 3 = 0.3443...` and `Delta_B = ln 2 - (ln 17 - (64/17) ln 2) = 0.4694...`.

The 20 copies and the `4 L^2` free qubits are independent. With `psi_A, psi_B` the characteristic functions of the energy of one copy, and `phi_g(theta) = (1 + e^{-g+i theta g})/(1+e^{-g})`, the bath energy `E` has

`Psi(theta) = <e^{i theta E}> = psi_A^10 psi_B^10 prod_i phi_{g_i}^{L^2}`.   (1.1)

## 2. The protocol

Let `d = 2^n`, let `E_0 <= E_1 <= ... <= E_{d-1}` be the bath energies and `p_j = e^{-E_j}/Z`. The permutation `U_L` sends the joint basis state `(b, j)` (system bit `b`, bath rank `j`) to `(0, 2j+b)` if `2j+b < d` and to `(1, 2j+b-d)` otherwise. This is a max-cooling permutation, since the weights `p_j/2` are sorted by `2j+b`.

**Lemma 2.1.** `q_n = P(j >= d/2)`. Put `x_{j,b} = E_{2j+b} - E_j - ln 2` for `j < d/2`. Then `x_{j,b} >= -ln 2`, and with `F(x) = x + e^{-x} - 1`,

`Sigma_n <= sum_{j<d/2, b} (p_j/2) F(x_{j,b}) + h_2(q_n) + q_n (E_{d-1} - E_0)`,

with `h_2` the binary entropy.

*Proof.* The final system state is diagonal with weight `q_n` on 1, so `Sigma_n = <E_target - E_j> + h_2(q_n) - ln 2`. The part of `<E_target - E_j - ln 2>` with `j >= d/2` is at most `q_n (E_{d-1}-E_0)`. For `j < d/2`: `sum (p_j/2) x = sum (p_j/2) F(x) - sum (p_j/2)(e^{-x} - 1)`. Since `(p_j/2) e^{-x_{j,b}} = p_{2j+b}`, the last sum equals `1 - (1-q_n) = q_n >= 0`. Finally `E_{2j+b} >= E_j`. QED

**Lemma 2.2.** `q_n <= exp(-2(1/2-p)^2 L^2)` with `p = 1/(1+e)`, and this is at most `n^-3/2` for odd `L >= 17`.

*Proof.* `1 - q_n` is the sum of the `d` largest among the `2d` joint weights. So `1 - q_n` is at least the total weight of any `d` joint states. Let `z` be the string of the `L^2` free qubits with gap 1. Since `L^2` is odd, exactly half of all strings have `|z| <= (L^2-1)/2`. The joint states with this property (any system bit, any state of the other qubits) are exactly `d` many. Hence `q_n <= P(|z| > L^2/2)`. Under the Gibbs state `|z|` is binomial with parameters `L^2, p`, and Hoeffding's inequality gives the bound. With `a = 2(1/2-p)^2 > 0.1067`, the function `a L^2 - ln 2 - 3 ln(64 L^2)` is increasing for `L^2 > 3/a`, and it is positive at `L = 17`. QED

The bath energy range is at most `856 L^2 <= C n`. So the last two terms of Lemma 2.1 are exponentially small in `L^2`.

## 3. Reduction to a smooth energy law

Let `N(E) = #{j : E_j <= E}`. Fix a nonnegative even function `chi` in `C_c^infinity(-1,1)` with integral 1. Put `eps = n^-1.05`, `chi_eps(u) = chi(u/eps)/eps`, `N_s = N * chi_eps`. Then `N_s` is smooth and nondecreasing and `N(E-eps) <= N_s(E) <= N(E+eps)`. Define

`G(E) = e^{-E} N_s(E)/Z`,  `p~(E) = e^{-E} N_s'(E)/Z = G(E) + G'(E) >= 0`.

Since `e^{-E} N_s(E) = int_{u>0} e^{-u} e^{-(E-u)} N_s'(E-u) du`, we have `G(E) = int_0^infinity e^{-u} p~(E-u) du`. Moreover `p~ = P * chi~` with `P` the law of `E` and `chi~(u) = e^{-u} chi_eps(u)`. So the Fourier transform of `G` satisfies

`|G^(theta)| = |Psi(theta)| |chi~^(theta)| / |1 - i theta|`, `|chi~^(theta)| <= C_Q min(1, (eps |theta|)^{-Q})` for every `Q`.   (3.1)

**Lemma 3.1 (blurring the ranks).** For real `t` in `(0,d]` let `E~(t) = inf{E : N_s(E) >= t}`. If `t` is in `(j, j+1]` then `|E_j - E~(t)| <= eps`. For `t` in `(0,d/2]` put `x~(t) = E~(2t) - E~(t) - ln 2 >= -ln 2`. Then

`sum_{j<d/2,b} (p_j/2) F(x_{j,b}) <= e^{eps} int_0^{d/2} (e^{-E~(t)}/Z) [F(x~(t)) + 5 eps (|x~(t)| + 2 eps)] dt`.

*Proof.* `N_s(E) >= t > j` implies `N(E+eps) > j`, so `E + eps >= E_j`. Also `N_s(E_j+eps) >= N(E_j) >= j+1 >= t`. This gives the first claim. For `t` in the half interval `(j + b/2, j + (b+1)/2]` the number `2t` lies in `(2j+b, 2j+b+1]`. So the sum equals `int_0^{d/2} p_{j(t)} F(x(t)) dt` with `|x(t) - x~(t)| <= 2 eps`, and `p_{j(t)} <= e^{eps} e^{-E~(t)}/Z`. Both `x` and `x~` are at least `-ln 2`, and `|F'(y)| = |1 - e^{-y}| <= 2|y|` for `y >= -ln 2`. So `F(x) <= F(x~) + 2 eps * 2(|x~| + 2 eps)`. QED

The image of Lebesgue measure under `E~` is `dN_s`. So `int_0^{d/2} (e^{-E~(t)}/Z) f(E~(t)) dt = int f(E) p~(E) dE` over `E <= E~(d/2)`. Write `x~(E)` for `x~(N_s(E))`. By continuity of `N_s`, `N_s(E + ln 2 + x~(E)) = 2 N_s(E)`, that is

`G(E+Y) = e^{-x~} G(E)`, `Y = Y(E) = ln 2 + x~(E) >= 0`.   (3.2)

(For `dN_s`-almost every `E` one has `E~(N_s(E)) = E`.)

**Lemma 3.2 (bad energies).** There is a set `Bad` of energies with `int_Bad p~ dE <= exp(-c L^2)` such that `Y(E) <= 2` for all `E` outside `Bad` with `G(E) > 0`, for large `L`.

*Proof.* Let `N^<` and `N^>` count bath states with energy at most `E` for which the number `i` of excited gap-1 qubits is at most `0.3 L^2`, respectively larger. Exciting one more gap-1 qubit costs energy 1. A state with `i` excited qubits has `L^2 - i` such images, and each image arises from `i+1` states. For `i <= 0.3 L^2` and large `L` the ratio `(L^2-i)/(i+1)` is at least 2.3. Hence `N(E+1) >= 2.3 N^<(E)`. Let `Bad = {E : N(E+eps+1) < 2 N(E+eps)}`. Outside `Bad`, `N_s(E+2) >= N(E+2-eps) >= N(E+eps+1) >= 2N(E+eps) >= 2 N_s(E)`, so `Y <= 2`. If `E` is in `Bad` then `N^<(E+eps) < (2/2.3) N(E+eps)`, so `N(E+eps) <= 8 N^>(E+eps)`. Also `e^{-E'} N^>(E')/Z <= P(i > 0.3 L^2) =: P^>` for every `E'`, and `P^> <= exp(-c L^2)` by Hoeffding, since `1/(1+e) < 0.27`. Cover the energy range by `O(n)` unit intervals `[a,a+1]`. If `E'` in `Bad` is in `[a,a+1]`, then `int_{[a,E']} p~ <= e^{-a} N_s(E')/Z <= e^2 e^{-(E'+eps)} N(E'+eps)/Z <= 8 e^2 P^>`. Let `E'` tend to the supremum of `Bad` in the interval and sum over the intervals. QED

On `Bad` we use `F(x~) <= C n` and `|x~| <= C n`. This contributes `exp(-c L^2)`. Off `Bad`, `F(x~) <= x~^2`, because `F(x) <= (x^2/2) e^{max(-x,0)} <= x^2` for `x >= -ln 2`.

**Lemma 3.3.** `int_{not Bad, A} p~ x~^2 dE <= 2 e^2 int_{A+[0,2]} G'^2/G dE'` for every measurable set `A` of energies (over points with `G > 0`).

*Proof.* By (3.2), `-x~ = int_E^{E+Y} G'/G`. Cauchy-Schwarz and `Y <= 2` give `x~^2 <= 2 int_E^{E+2} (G'/G)^2`. Exchange the integrals and use `int_{E'-2}^{E'} p~ dE <= e^{2-E'} N_s(E')/Z = e^2 G(E')`. QED

**Proposition 3.4 (what is needed about the characteristic function).** Let `a_n` be real numbers and `gamma_n(u) = n G(n u + a_n)`. Suppose that `gamma_n -> f` in the sense that `gamma_n, gamma_n', gamma_n''` converge uniformly on R to `f, f', f''`, where `f` is a `C^2` probability density, positive exactly on a bounded open interval, unimodal, with finite `I(f) = int f'^2/f`. Then `limsup n^2 Sigma_n <= (ln 2)^2/2 * I(f)`.

*Proof.* In the variable `u` one has `int G'^2/G dE = n^-2 int gamma_n'^2/gamma_n du`. All energies with `G > 0` that matter lie in an interval of length `O(n)`, so `u` lies in a bounded interval `K` (it can be chosen independent of `n`, because `gamma_n -> f` forces `a_n` to be within `O(n)` of the energy range). For a nonnegative `C^2` function `g` on R, `g'^2 <= 2 g sup|g''|`. So `gamma_n'^2/gamma_n <= C`.

(a) *Small density.* Let `d0 > 0` and `A = {gamma_n < d0}`. Since `gamma_n'` is bounded, `gamma_n <= 2 d0` on `A + [0,2]` for large `n`. We claim `limsup int_{K, gamma_n <= 2 d0} gamma_n'^2/gamma_n du <= int_{0<f<=2 d0} f'^2/f du =: w(d0)`. Where `f > 0` this follows by bounded convergence (the set `f = 2 d0` is null for all but countably many `d0`). Consider points at distance at least `h` from the support of `f`. There `gamma_n, gamma_n', gamma_n''` tend to 0 uniformly. If `|g''| <= M` on `[u-h,u+h]` and `g >= 0`, then either `|g'(u)| <= M h` and `g'(u)^2 <= 2 M g(u)`, or `g(u) >= |g'(u)| h - M h^2/2 >= |g'(u)| h/2` and `g'^2/g <= 2|g'|/h`. So the integrand tends to 0 uniformly at these points. The remaining set has measure at most `2h` and the integrand is bounded by `C`. Let `h -> 0`. By Lemma 3.3 the part `A` contributes at most `2 e^2 (w(d0) + o(1)) n^-2` to `int p~ F(x~)`, and `w(d0) -> 0` as `d0 -> 0`.

(b) *Main part.* Let `gamma_n(u) >= d0`, `E = nu + a_n` not in `Bad`. On `[E,E+2]`, `gamma_n` changes by at most `C/n`, so `|G'/G| <= C(d0)/n` there and `|x~| <= C(d0)/n`. Hence `Y = ln 2 + O(1/n)`, `F(x~) <= (1/2 + o(1)) x~^2`, `x~^2 <= Y int_E^{E+Y} (G'/G)^2`, and `p~(E) = G(E)+G'(E) = (1+O(1/n)) G(E')` for `E'` in `[E,E+Y]`. Exchanging integrals gives a contribution of at most `(1/2+o(1)) (ln 2)^2 int_{gamma_n >= d0/2} G'^2/G dE'`, which is at most `((ln 2)^2/2 * I(f) + o(1)) n^-2`.

(c) *Blur.* By (a) and (b), `int p~ x~^2 = O(n^-2)` off `Bad`, so `int p~ |x~| = O(1/n)` and the blur terms in Lemma 3.1 are `O(eps/n + eps^2) = o(n^-2)`.

Let `n -> infinity` and then `d0 -> 0`, and use Lemmas 2.1, 2.2, 3.1. QED

*Remark.* The link between Fisher information and the optimal cost for unrestricted reservoirs is due to K. Choi (Zenodo 25345168). Only the version for a given finite bath is proved here.

## 4. Contours of one layer

A layer is a configuration `eta` in {+1,-1}^(torus) with weight `e^{-J|E(eta)|}`, `J = 10`. Identify an unsatisfied bond with the dual edge that crosses it. Dual vertices are the plaquettes. x-bonds are crossed by vertical dual edges, y-bonds by horizontal ones.

**Lemma 4.1.** `E(eta)` is an even subgraph (all degrees even). Every row contains an odd number of its vertical edges and every column an even number of its horizontal edges. Every such edge set is `E(eta)` for exactly two `eta`, which differ by a global flip.

*Proof.* Around a plaquette the product of the four factors `eta eta'` is 1. Two bonds are satisfied by a differing pair and two by an equal pair, so the number of unsatisfied ones is even. Around a row the number of differing pairs is even and `L` is odd, so the number of equal pairs is odd. Around a column the number of differing pairs is even. Conversely these conditions say that the prescribed products are consistent on all closed loops of the torus. QED

For a mod 2 class we write (horizontal winding, vertical winding). `E(eta)` has class (0,1).

A *trail* is a walk in the dual graph with distinct edges. The number of trails of length `l` from a given vertex is at most `4*3^{l-1}`. A connected even graph has a closed trail through all its edges (Euler). *Displacement* of a trail is measured in the universal cover `Z^2`, with the l1 norm `|.|`.

**Lemma 4.2 (loop exchange).** Let `pi` be a set of edges and `s` a mod 2 chain such that `pi + s` (mod 2) is even with class (0,0). Then `P(E contains pi) <= e^{-J(|pi| - |s|)}`.

*Proof.* `E -> E + pi + s` (mod 2) is a bijection of the configurations of Lemma 4.1. If `E` contains `pi`, then the edges of `pi` outside `s` are removed and at most `|s| - |pi cap s|` edges are added. So `|E'| <= |E| - |pi| + |s|`. QED

Put `l0 = ceil(20 ln L)`.

**Definition.** A *wall* is a connected even subgraph `Gamma` with `|Gamma| < 5L/4`, whose Euler circuits have displacement `(0, +L)` or `(0,-L)`, and such that every trail in `Gamma` with length `l >= l0` has `l <= (5/4)|displacement|`. A *small contour* is a connected nonempty even subgraph with fewer than `l0` edges. Let `Good` be the event that `E(eta)` is the vertex-disjoint union of one wall and of small contours.

**Lemma 4.3.** `P(not Good) <= L^-15` for large `L`.

*Proof.* (i) A trail with `l >= l0` and displacement less than `4l/5` can be closed by a shortest path `s` in the cover, `|s| < 4l/5`, to a loop that is contractible. By Lemma 4.2 the probability that some such trail exists is at most `L^2 sum_{l>=l0} (4/3) 3^l e^{-10 l/5} <= 3 L^2 (3e^{-2})^{l0} <= 3 L^{-16}`, since `ln(e^2/3) > 0.9`.

(ii) Assume there is no such trail. Let `K` be a component with at least `l0` edges. Its Euler circuit has nonzero displacement, so `|K| >= L`. The probability that some component or some union of two components, each with at least `L` edges, has class (0,0) is at most `L^2 T + L^4 T^2` with `T = sum_{l>=L} (4/3) (3e^{-10})^l`, by Lemma 4.2 with `s` empty. This is exponentially small. Outside this event every long component has nonzero class. Vertex-disjoint closed curves on the torus have intersection number 0 mod 2, and two nonzero classes in `Z_2^2` with intersection number 0 are equal. So two long components would have a union of class (0,0). Hence there is at most one long component. Small contours are contractible, since a closed trail with fewer than `L` edges has displacement 0. The total class is (0,1), so there is exactly one long component `Gamma`, with class (0,1).

(iii) `P(|Gamma| >= 5L/4) <= L^2 sum_{l >= 5L/4} (4/3) 3^l e^{-10(l-L)} <= C L^2 exp(L(1.25 ln 3 + 10 - 12.5)) <= C L^2 e^{-L}`, by Lemma 4.2 with `s` a straight vertical dual line. If `|Gamma| < 5L/4`, the displacement `(aL,bL)` of an Euler circuit has `|a|+|b| <= 1` and `b` odd. QED

A small contour `gamma` lifts to the plane. Let `V(gamma)` be the set of sites in the lifted picture that are separated from infinity by an odd number of edges. `gamma` has a bounding box with sides `a, b` and `2(a+b) <= |gamma|`. So `V(gamma)` lies in a box of l1 diameter at most `|gamma|/2`, and `|V(gamma)| <= |gamma|^2/16`. If `E(eta) = Gamma + sum gamma` then `eta = eta_Gamma * prod_gamma (-1)^{1[x in V(gamma)]}`, where `eta_Gamma` is one of the two configurations with `E(eta_Gamma) = Gamma`. So on `Good`, given `Gamma` and the sign of `eta_Gamma`, the small contours form a gas with weights `e^{-J|gamma|}`, whose only constraint is vertex-disjointness from each other and from `Gamma`. The number of small contours of length `l` with `x` in `V(gamma)` is at most `l 3^l`: the half line from `x` to the right meets `gamma` within distance `l/2` in a vertical edge, and an Euler circuit can start with this edge.

## 5. Cluster expansion

Consider one or two layers. A small contour now carries a layer index. Let `z` be complex with `|z| <= e^{-9}`, and let `zeta` be a complex function on the sites. Let `A` be a set of allowed small contours. Define

`Xi_A(z,zeta) = sum over S of prod_{gamma in S} z^{|gamma|} prod_x (1 + zeta_x 1[x is odd in S])`,

where `S` runs over finite sets of allowed contours such that contours of the same layer are vertex-disjoint, and `x` is odd in `S` if an odd number of `gamma` in `S` (both layers together) has `x` in `V(gamma)`.

**Polymers.** A polymer is `X = (S_X, B_X)` with a finite nonempty set `S_X` of contours as above and a finite set `B_X` of sites that are odd in `S_X`, such that the graph on `S_X union B_X` that joins `x` and `gamma` when `x in V(gamma)` is connected. Its weight is `w(X) = prod z^{|gamma|} prod_{x in B_X} zeta_x`. `X` and `Y` are compatible if contours of the same layer in `S_X` and `S_Y` are vertex-disjoint, no site of `B_X` lies in `V(gamma)` for a `gamma` in `S_Y`, and the same holds with `X, Y` exchanged. Expanding `prod_x (1 + zeta_x 1[...])` over subsets `B` of the odd sites and splitting the graph on `S union B` into connected components gives exactly `Xi_A = sum over finite families of pairwise compatible polymers of prod w(X)`. (A site of `B` is odd for its own component, because all contours around it belong to this component.)

Let `a(X) = sum_{gamma in S_X} |gamma| + |B_X|`.

**Hypothesis (H).** `sum_{x in V(gamma)} |zeta_x| <= e^{-3} |gamma|/4` for every small contour `gamma`.

**Lemma 5.1.** Under (H), with `r = 3 e^{-6}`:
(a) `sum_{X : some contour of X in a given layer passes through a given dual vertex} |w(X)| e^{2a(X)} <= eta_1 := (4/3) r^4/(1-r) < 5e-9`,
(b) `sum_{X : x in B_X} |w(X)| e^{2a(X)} <= e^3 |zeta_x|`,
(c) `sum_{X : x in V(gamma) for some gamma in S_X} |w(X)| e^{2a(X)} <= eta_2 := 2 sum_{l>=4} l r^l < 3e-8`,
(d) `sum_{Y incompatible with X} |w(Y)| e^{2a(Y)} <= a(X)` for every polymer `X`.

*Proof.* General fact: let a graph on a countable set of elements `e` with weights `y_e >= 0` and numbers `a_e >= 0` satisfy `sum_{e'~e} y_{e'} e^{a_{e'}} <= a_e` for all `e`. Then the sum of `prod y` over finite connected sets containing `e` is at most `y_e e^{a_e}`. This follows by induction on the maximal size: remove `e`, each remaining component contains a neighbour of `e`, so the sum is at most `y_e exp(sum_{e'~e} y_{e'} e^{a_{e'}})`. Apply it to the elements `gamma` with `y = (|z|e^2)^{|gamma|}`, `a_gamma = |gamma|`, and `x` with `y = e^2|zeta_x|`, `a_x = 1`. For `e = gamma` the condition is `sum_{x in V(gamma)} e^3 |zeta_x| <= |gamma|`, true by (H). For `e = x` it is `sum_{gamma: x in V(gamma)} (|z| e^3)^{|gamma|} <= eta_2 <= 1`, with both layers counted. The general fact gives (b), and (a) and (c) after summing `(|z|e^3)^{|gamma|}` over the contours through a vertex (at most `4*3^{l-1}` of length `l`) or around a site. For (d): `Y` incompatible with `X` has a contour that shares a vertex with a contour of `X` in the same layer, or a site of `B_Y` in some `V(gamma)`, `gamma in S_X`, or a contour around a site of `B_X`. The total is at most `sum_{gamma in S_X} (|gamma| eta_1 + sum_{x in V(gamma)} e^3|zeta_x|) + |B_X| eta_2 <= sum_{gamma} |gamma|(eta_1 + 1/4) + eta_2 |B_X| <= a(X)`. QED

By (d) the hypothesis of Theorem 1 of Ueltschi (arXiv:math-ph/0304003) holds for the weights `|w(X)| e^{a(X)}` and the function `a`. So

`log Xi_A = sum over clusters C = (X_1,...,X_k) of phi(C) prod w(X_i)`   (5.1)

converges absolutely. Clusters are sequences whose incompatibility graph is connected. Writing `w(C)` for the term of `C` and `a(C) = sum a(X_i)`, inequality (4) of that theorem gives, for any set `Q` of polymers,

`sum_{C with some X_i in Q} |w(C)| e^{a(C)} <= sum_{X in Q} |w(X)| e^{2a(X)}`.   (5.2)

**Geometry.** The bounding boxes of all contours of a cluster form a connected chain (incompatible polymers and linked contours have intersecting closed boxes, and each site of `B` lies in the box of a contour around it). So all contour vertices and `B`-sites of `C` lie in a set of l1 diameter at most `a(C)/2`. Clusters of diameter at least `R` carry a factor `e^{-2R}` in (5.2). Let `supp C` be the set of dual vertices on contours of `C`.

`log Xi_A` is an analytic function of `(z,zeta)` in the region where (H) holds with strict inequality and `|z| < e^{-9}`, as a uniform limit of polynomials.

**One layer, theta = 0.** Let `z = e^{-10}`. Let `b_L` be the probability that a site is odd in the one-layer gas on the torus with all small contours allowed. By translation invariance it does not depend on the site. Removing a contour shows `b_L <= sum_l l 3^l e^{-10 l} < 1.5e-15`. Put `m_L = 1 - 2 b_L`, so `m_L >= 1 - 3e-15`. By (5.1) and (5.2) `b_L` is a sum over clusters near the site, which converges to its infinite-volume value, so `m_L -> m` for some `m >= 1 - 3e-15`.

**Lemma 5.2 (bubbles around a wall).** Condition on `Good`, `Gamma` and the sign of `eta_Gamma`. Then

`|<eta(v)> - m_L eta_Gamma(v)| <= C e^{-dist(v,Gamma)}`, `|Cov(eta(v),eta(w))| <= C e^{-|v-w|}`.

*Proof.* `eta(v) = eta_Gamma(v)(1 - 2*1[v odd])`. Let `zeta` vanish except at `v` and `w`. Then (H) holds for `|zeta_v|,|zeta_w| <= 1/50`, because `2 e^3/50 < 1 <= |gamma|/4`. With `A` the contours vertex-disjoint from `Gamma`, `P(v odd) = d/dzeta_v log Xi_A` and `Cov(1[v odd],1[w odd]) = d^2/(dzeta_v dzeta_w) log Xi_A` at `zeta = 0`, for `v != w`. Only clusters with `v` in some `B` contribute to the first derivative. Those of diameter less than `dist(v,Gamma) - 1` consist of contours that are allowed with and without `Gamma`. So the difference to `b_L` comes from clusters of larger diameter, and (5.2), (b) and Cauchy's estimate on the disc of radius 1/50 bound it by `C e^{-dist}`. Only clusters containing both `v` and `w` in `B`-sets contribute to the mixed derivative, and they have diameter at least `|v-w|`. QED

## 6. The transfer matrix of one layer

Rows are configurations in {+1,-1}^L. Let `X_x, Y_x, Z_x` be Pauli matrices. The layer has `Z = Tr T^L` with

`T = V_1^{1/2} V_2 V_1^{1/2}`, `V_1 = exp(-J #{x : eta_x = eta_{x+1}}) = e^{-JL/2} exp(-K sum Z_x Z_{x+1})`, `V_2 = prod (1 + e^{-J} X_x) = (1-e^{-2J})^{L/2} exp(K* sum X_x)`,

`K = J/2`, `tanh K* = e^{-J} = e^{-2K}`. Hence `sinh 2K sinh 2K* = 1` and `0 < K* < K`. `T` is real symmetric, positive definite, and commutes with the flip `P = prod X_x`, the shift `U` and the reflection `x -> -x`.

**Lemma 6.1.** Let `Q_+ = (2 pi/L) Z / 2 pi Z` and `Q_- = (2 pi/L)(Z + 1/2)/2 pi Z`, and define `eps(q) > 0` by `cosh eps(q) = cosh 2K cosh 2K* - cos q`. On the sector `P = p` (`p = +1, -1`) the eigenvalues of `T` are `Lambda_p exp(-sum_{q in O} eps(q))`, where `O` runs over the subsets of `Q_p` with an odd number of elements, and `Lambda_p = kappa exp((1/2) sum_{q in Q_p} eps(q))` with a constant `kappa` that is the same for both sectors. The one-element sets give the *band*: `lambda_p(q) = Lambda_p e^{-eps(q)}`, `q in Q_p`. The band vector with label `q` can be chosen as an eigenvector of `U` with momentum `q` for `p = +` and `q + pi` for `p = -`.

*Proof.* Let `a_x = (prod_{y<x} X_y) Z_x`, `b_x = (prod_{y<x} X_y) Y_x`. These `2L` operators are self-adjoint, have square 1 and anticommute. One checks `X_x = i a_x b_x`, `Z_x Z_{x+1} = i b_x a_{x+1}` for `x < L`, and `Z_L Z_1 = -i P b_L a_1`. So on the sector `P = p`, `T` agrees with the operator `T_p` in which `sum Z_x Z_{x+1}` is replaced by `i sum b_x a_{x+1}` with `a_{L+1} := -p a_1`. `T_p` is a product of exponentials of quadratic forms, self-adjoint and positive. Conjugation `c -> T_p c T_p^{-1}` acts linearly on the span `W` of the `a_x, b_x`, preserves the anticommutator and is self-adjoint and positive for the inner product `2^{-L} Tr(c* c')`. In Fourier modes `a(k), b(k)` with `e^{ikL} = -p` conjugation by `V_2` acts as `[[c*, i s*],[-i s*, c*]]` and conjugation by `V_1` as `[[c, i s e^{ik}],[-i s e^{-ik}, c]]`, with `c = cosh 2K, s = sinh 2K, c* = cosh 2K*, s* = sinh 2K*`. Both have determinant 1, and the trace of the product is `2(c c* + s s* cos k) = 2(cosh 2K cosh 2K* + cos k)`. So the eigenvalues of the conjugation are `e^{+eps}, e^{-eps}` with `q = k - pi`. Since `L` is odd, `e^{ikL} = -p` means `e^{iqL} = p`, that is `q in Q_p`. Moreover `cosh eps >= cosh(2K - 2K*) > 1`.

Choose `eta_q` in `W` with `T_p eta_q^* T_p^{-1} = e^{-eps(q)} eta_q^*`, normalized to canonical anticommutation relations (invariance of the anticommutator forces the other anticommutators to vanish, and equal eigenvalues are orthogonalized). Then `T_p exp(sum eps(q) n_q)`, `n_q = eta_q^* eta_q`, commutes with all of `W`, so it is a scalar `Lambda_p`. Taking determinants, and using that the exponents `Z Z` and `X` are traceless, gives `Lambda_p = kappa exp((1/2) sum eps)`, `kappa = e^{-JL/2}(1-e^{-2J})^{L/2}`. `P` anticommutes with all of `W`, so `P = +-prod_q (1 - 2 n_q)`. Hence on `P = p` the sets `O` of occupied modes are either all sets of even size or all sets of odd size.

To decide the parity replace `K*` by `u K*`, `u in (0,1]`. All `eps` stay positive, because `cosh eps >= cosh(2K - 2uK*) > 1`, so the parity is constant in `u`. As `u -> 0` the operator tends to a multiple of `V_1`. Its largest eigenvalue on `P = p` has multiplicity `L >= 3`, from the `2L` rows with exactly one equal pair. In the even case the largest eigenvalue would be simple, and separated from the rest by a factor tending to `e^{-4K}`. So the parity is odd.

Momentum: on `P = p`, `U` maps products of two operators of `W` to the shifted products, with the convention `c_{L+1} = -p c_1`. For instance `U a_x a_L U^{-1} = Z_{x+1} (prod_{y>x} X_y) Z_1 = -P a_{x+1} a_1`. The band vectors are related by `eta_{q'}^* eta_q`, which changes the momentum by `q' - q` (up to one common sign, removed by relabelling `q -> -q`, which preserves `eps` and `Q_p`). So the momentum of label `q` is `q + phi_p`. The reflection maps momentum to its negative and preserves the eigenvalue, and in the band `eps(q') = eps(q)` only for `q' = +-q`. Hence `2 phi_p = 0` mod `2 pi`. (The band is separated from the other eigenvalues, see below.) `U^L = 1` gives `e^{iL(q + phi_p)} = 1`. For `p = +` this means `e^{iL phi} = 1`, so `phi = 0`. For `p = -` it means `e^{iL phi} = -1`, so `phi = pi`. QED

**Constants.** `eps` is even, real-analytic, increasing on `[0,pi]`, with `c q^2 <= eps(q) - eps(0) <= C q^2` and `|eps'(q)| <= C|q|`. `eps(0) = 2K - 2K*`, `eps(pi) = 2K + 2K*`. By Poisson summation `ln(Lambda_+/Lambda_-) = (1/2)(sum_{Q_+} eps - sum_{Q_-} eps) = O(L^{-3})`, since the Fourier coefficients of a smooth function decay faster than any power. So for large `L` every eigenvalue outside the band is at most `e^{-g}` times every band eigenvalue of either sector, with `g = 3 eps(0) - eps(pi) - 1 = 2J - 8K* - 1 > 18`.

**Lemma 6.2.** Let `u(x) = (-1)^x e^{i pi x/L}`. This is `L`-periodic, because `L` is odd. Let `S(y) = sum_x u(x) eta(x,y)` and `D(y) = E|S(y) - S(0)|^2`. There is `C` with `D(y) <= C L ln L` for all `y`.

*Proof.* First step, `y <= y0 := ceil(ln L)`. On `Good` let `S_Gamma(y) = sum_x u(x) eta_Gamma(x,y)`. Given `Gamma` and the sign, Lemma 5.2 bounds the variance of `S(y)` by `C L`, and `|<S(y)> - m_L S_Gamma(y)| <= C N_y` with `N_y = sum_x e^{-dist((x,y),Gamma)}`. We have `N_y <= C L` and `sum_y N_y <= C|Gamma| <= C L`. By translation invariance `E N_y <= C`, so `E N_y^2 <= C L`. Hence

`E[1_Good |S(y) - m_L S_Gamma(y)|^2] <= C L` for every `y`.   (6.1)

`|S_Gamma(y) - S_Gamma(0)|` is at most twice the number of columns `x` with `eta_Gamma(x,y) != eta_Gamma(x,0)`, which is at most the number `H` of horizontal edges of `Gamma` between these rows. `H <= |Gamma| <= 5L/4` and `E H <= C y` by translation invariance. So `E H^2 <= C L y`. With `|S| <= L` and Lemma 4.3 on the complement of `Good`, `D(y) <= C L (1+y)`.

Second step, `y0 <= y <= L/2`. (The rest follows from `D(L-y) = D(y)`.) We have `D(y) = 2 f(0) - 2 Re f(y)`, `f(y) = E[S(y) conj S(0)] = sum_{a,b} |S_ab|^2 lambda_a^{L-y} lambda_b^y / Z`, over an eigenbasis of `T` that is compatible with `P` and `U`, with `S = sum u(x) Z_x`. The reflection commutes with `T` and maps `S` to `S^*`, since `u(-x) = conj u(x)`. So the sums of `|S_ab|^2` over pairs of eigenspaces are symmetric, and `f(y) = sum |S_ab|^2 w_ab(y)` with `w_ab(y) = (lambda_a^{L-y} lambda_b^y + lambda_b^{L-y} lambda_a^y)/(2Z) >= 0`. Therefore

`f(y0) - f(y) <= sum_{a,b in band} |S_ab|^2 (w_ab(y0) - w_ab(y)) + sum_{a or b not in band} |S_ab|^2 w_ab(y0)`.

Note `sum_b |S_ab|^2 <= ||S||^2 <= L^2`. If exactly one of `a, b` is in the band, say `a`, then `w_ab(y0) <= e^{-g y0} lambda_a^L/Z`. These terms sum to at most `2 L^2 e^{-g y0} <= C`. If none is in the band, the sum is at most `2 L^2 sum_{a not in band} lambda_a^L/Z`. In each sector the ratio of the non-band part to the band part of `Tr T^L` is at most `X^2 e^X` with `X = sum_q e^{-L eps(q)} <= L e^{-L eps(0)}`. So this is exponentially small.

For the band: `S` flips the sign of `P`, so `S_ab` is nonzero only for `a, b` in different sectors. `S` changes the momentum by `+-(pi + pi/L)`. By the momenta in Lemma 6.1 the labels satisfy `q_b - q_a = +-pi/L` mod `2 pi`. With `delta = ln(lambda_a/lambda_b)`,

`w_ab(y0) - w_ab(y) = (lambda_a lambda_b)^{L/2} [cosh((L/2-y0) delta) - cosh((L/2-y) delta)]/Z <= (lambda_a lambda_b)^{L/2} (cosh(L delta/2) - 1)/Z`,

and `|L delta| <= C(|q_a| + 1/L)`. So the difference is at most `C (q_a^2 + L^{-2}) (lambda_a^L + lambda_b^L)/Z`. The band part is at most `C L^2 (sum q^2 e^{-L(eps(q)-eps(0))}/sum e^{-L(eps(q)-eps(0))} + L^{-2})`, where the sums run over `Q_+` or `Q_-`. The quadratic bounds on `eps` show that the ratio is at most `C/L`. So the band part is at most `C L`.

Hence `D(y) <= D(y0) + C L <= C L ln L`. QED

## 7. The wall is narrow

The *width* `w(Gamma)` of a wall is the difference between its largest and its smallest horizontal coordinate in the cover (one period of the lifted wall). At least `L` edges of `Gamma` are vertical, so `w < L/4`.

**Proposition 7.1.** `E[1_Good w(Gamma)] <= C L^{2/3} (ln L)^{1/2}`.

*Proof.* *Position of a row.* Lift `Gamma` to a curve with period `(0,L)`. Let `c_1 < ... < c_p`, `p` odd, be the half-integer columns of the vertical edges in row `y`. In the cover write `eta_Gamma(x,y) = (-1)^x eta'(x)`. Then `eta'` changes sign exactly at the `c_i` and satisfies `eta'(x+L) = -eta'(x)`. Summation by parts gives

`2i sin(pi/2L) S_Gamma(y) = sum_x eta'(x)[e^{i pi(x+1/2)/L} - e^{i pi(x-1/2)/L}] = 2 eta'_0 sum_i (-1)^{i+1} e^{i pi c_i/L}`,

where `eta'_0` is the value to the left of the wall. It is the same for all rows, since the region to the left of the lifted wall and to the right of its previous period is connected after removing bounded pockets, and `c_1` is the leftmost edge of the row. Fix a reference column `c*` in the range of `Gamma` and let `t(y) = sum_i (-1)^{i+1} sin(pi(c_i-c*)/L)`. All arguments lie in `[-pi/4, pi/4]`, where the sine is increasing. So the alternating sum lies between its first and last sine, and there is a real `e(y)` in `[c_1(y), c_p(y)]` with `sin(pi(e(y)-c*)/L) = t(y)`. Since `sin(pi/2L) <= pi/2L` and the cosine is at least `1/sqrt 2` on this range,

`|e(y) - e(y')| <= sqrt 2 (L/pi)|t(y)-t(y')| <= (sqrt 2/2) |S_Gamma(y) - S_Gamma(y')|`.   (7.1)

*Selected rows.* Let `y1 = ceil(L^{2/3})`, and let `0 = y_0 < y_1 < ... < y_{M-1} < L` be multiples of `y1`, `M <= L^{1/3} + 1`. All gaps, also the last one around the torus, are at most `y1`. Let `W = max_k |e(y_k) - e(y_0)|`. By (7.1), (6.1) and Lemma 6.2, `E[1_Good W^2] <= sum_k E[1_Good |S_Gamma(y_k)-S_Gamma(0)|^2] <= C M L ln L`. So `E[1_Good W] <= C L^{2/3} (ln L)^{1/2}`.

*Between the rows.* Shift the horizontal coordinate so that `e(y_0) = 0`. Let `B` and `-B'` be the largest and smallest coordinate of `Gamma`. We claim

`2B <= (9/4) W + B'/4 + (5/4) y1 + 2 l0 + 2`.   (7.2)

The same with left and right exchanged gives, after addition, `(7/4)(B+B') <= (9/2) W + (5/2) y1 + 4 l0 + 4`. So `w = B + B' <= 3W + 2 y1 + 3 l0 + 3`, and the proposition follows.

Proof of (7.2). Walk along the Euler circuit of `Gamma` in the cover, in the direction of increasing height, periodically with period `Pi = |Gamma| < 5L/4` in time and `(0,L)` in space. Let `v_k` be the lower end point of the leftmost vertical edge of row `y_k`. Its column `c_1(y_k)` is at most `e(y_k) <= W` and at least `-B'`. Choose one visit time `t_k` of `v_k` for `k = 0..M-1` and extend to all integers `k` by periodicity. Let `t_p` be a time at which the column is `B`. Since `t_k -> +-infinity` as `k -> +-infinity`, there is an integer `k` with `t_k <= t_p <= t_{k+1}`. Put `l = t_{k+1} - t_k`. The height difference is at most `y1`.

We show `l < Pi`. Otherwise `l = j Pi + l'` with `j >= 1`, `0 <= l' < Pi`. The part of the walk from `t_k` to `t_k + l'` has vertical displacement `h - jL` with `0 < h <= y1`, and the part from `t_k + l'` to `t_k + Pi` has vertical displacement `(j+1)L - h`. So `Pi >= (jL - h) + ((j+1)L - h) >= 3L - 2y1 > 5L/4`, a contradiction.

So the walk between `t_k` and `t_{k+1}` is a trail. Let `c, c'` be the larger and the smaller of the columns of `v_k, v_{k+1}`. The trail passes the column `B`, so `l >= 2B - c - c'`. If `l < l0`, then `B <= W + l0`, and (7.2) holds. Otherwise the wall property gives `l <= (5/4)(c - c' + y1)`, and `2B <= (9/4)c - c'/4 + (5/4)y1 <= (9/4)W + B'/4 + (5/4)y1`. QED

## 8. The characteristic function of one copy

Consider one copy of type `i` in {A,B}. Let `psi_i(theta)` be the characteristic function of its energy. Fix `kappa_max = (7 ln L / c_2)^{1/2}` with `c_2 = 2p(1-p)/pi^2`, `p = 1/(1+e)`.

**Proposition 8.1.** There are analytic functions `D_i(theta)` near 0 such that, with `r_i = exp(2L D_i(theta))`,

`|psi_i(theta)| <= C/(L |1 - r_i|) + C L^{-1/3}(ln L)^{1/2}` for real `0 < |theta| <= kappa_max/L`,   (8.1)

`|D_i(theta) + i theta Delta_i m_L^2| <= C theta^2 (ln L)^2`.   (8.2)

*Proof.* *Conditioning.* Up to an error `2L^{-15}` restrict to `Good` for both layers. Given the walls `Gamma_sigma, Gamma_tau` and the signs of `sigma_Gamma, tau_Gamma`, put `s0 = sigma_Gamma tau_Gamma`. The conditional expectation of `e^{i theta E}` on `Good` is

`F = e^{i theta J(|Gamma_sigma|+|Gamma_tau|)} prod_x rho_{s0(x)}(theta) * Xi_A(z,zeta)/Xi_A(e^{-J},0)`,   (8.3)

where `Xi_A` is the two-layer sum of Section 5, `z = e^{-J(1-i theta)}`, `zeta_x = rho_{-s0(x)}(theta)/rho_{s0(x)}(theta) - 1`, and `A` consists of the contours that are vertex-disjoint from the wall of their own layer. Indeed the sign at `x` is `s0(x)` if `x` is even in `S` and `-s0(x)` if it is odd. As a conditional expectation, `|F| <= 1` for real `theta`. There is a constant `C_1` with `|zeta_x| <= C_1|theta|` for complex `|theta| <= 1/10`. For `|theta| <= theta_L := min(1/10, 1/(6 C_1 l0))` hypothesis (H) holds, because `|V(gamma)| <= |gamma| l0/16` and `1/96 < e^{-3}/4`, and `|z| <= e^{-9}`.

*Bulk functions.* Let `f_+(theta)` and `f_-(theta)` be defined by `log Xi = L^2 f_s` for the two-layer sum on the torus with all small contours allowed and `s0 = s` constant. By translation invariance `f_s = sum_{C : v in supp C} w(C)/|supp C|` for every dual vertex `v`. By (5.2) and Lemma 5.1(a), `|f_s| <= 2 eta_1`. Put

`D = (ln rho_- + f_-) - (ln rho_+ + f_+)`.

`D` is analytic and bounded for `|theta| < theta_L`, and `D(0) = 0`, since `rho_s(0) = 1` and `zeta = 0` at `theta = 0`. *Derivative at 0:* `L^2 f_s'(0)` is the derivative of the logarithm of the partition sum. The factor `z^{|gamma|}` contributes the same amount for `s = +` and `s = -`. The factor `zeta` contributes `zeta'(0) L^2 P(x odd)`, with `zeta'(0) = i(mu_- - mu_+)` for `s = +` and the negative of this for `s = -`, where `mu_s` is the ancilla mean. The two layers are independent at `theta = 0`, so `P(x odd) = 2 b_L(1-b_L)`. Hence `D'(0) = i(mu_- - mu_+)(1 - 4 b_L(1-b_L)) = -i Delta m_L^2`. Cauchy's estimates on the disc of radius `theta_L >= c/ln L` give (8.2) for `|theta| <= theta_L/2`, which holds for `|theta| <= kappa_max/L` and large `L`.

*Shifting one wall.* Let `R = ceil(3 ln L)`. Let `I_sigma, I_tau` be the arcs of columns covered by the walls, enlarged by `R` on both sides. Suppose that `I_sigma` and `I_tau` are disjoint. They leave two arcs of columns `G_1, G_2`. On each of them `s0` is constant, and the two signs are opposite, since each row crosses each wall an odd number of times. For a dual vertex `v` let `g(v) = sum_{C : v in supp C} w(C)/|supp C|`, so `log Xi_A = sum_v g(v)`. Clusters through `v` with diameter at least `R` contribute at most `C e^{-2R} <= C L^{-6}`. The other ones see only the walls and the function `s0` within distance `R` of `v`. If `v` is not on a wall, `s0` is constant on the four sites around `v`, because all bonds around `v` are satisfied in both `sigma_Gamma` and `tau_Gamma`. So `s0` is constant on a neighbourhood of radius `R` of every `v` in the columns `G_1` and `G_2`, and there `g(v) = f_{s0} + O(L^{-6})`. For `v` in the columns `I_sigma`, `g(v)` depends up to `O(L^{-6})` only on `Gamma_sigma` and on `s0` near `v`, and the same holds for `tau`.

Now replace the layer `tau` by its translate by `2 e1`. This preserves the weights and the event `Good`. Assume that the arcs are disjoint before and after the shift. Away from the wall, `tau_Gamma` is invariant under a shift by two columns. So `s0` does not change in the columns `I_sigma`, it is translated in the columns `I_tau`, one of `G_1, G_2` gains two columns and the other loses two columns, and the signs on them stay the same. Therefore the product of the `rho` factors and `exp(sum_v g(v))` change exactly by the factor `r = exp(2L D)` or by `1/r`, according to which sign gains, up to a factor `exp(O(L^{-4}))`. The other factors in (8.3) do not change.

*Averaging.* The joint law of the two layers is invariant under translations of `tau` alone. So `psi(theta) = E[1_Good (1/L) sum_{j=0}^{L-1} F_j] + O(L^{-15})`, where `F_j` belongs to `tau` shifted by `2j e1`. Since `L` is odd, `2j` runs once through all residues. The number of `j` for which the arcs meet is at most `w(Gamma_sigma) + w(Gamma_tau) + 4R + 4`. The remaining `j` form at most three runs of consecutive integers, and in a run no wall is passed. In a run of length `N'`, `F_j = F_{j0} r^{+-(j-j0)}(1 + O(L^{-3}))` and `|F_j| <= 1`. So the sum over the run is at most `C/|1 - r| + O(L^{-2})`. (If the ratio is `1/r`, use `|1 - 1/r| = |1-r|/|r|` and `|r| = 1 + o(1)`.) With Proposition 7.1 this gives (8.1). QED

**Lemma 8.2 (two speeds).** There are constants `kappa_1, c, C > 0` such that for large `L`:
(a) if `L^{-1} <= L|theta| <= kappa_1` then `|1 - r_i| >= c L|theta|` for `i = A, B`,
(b) if `kappa_1 <= L|theta| <= kappa_max` then `max(|1-r_A|, |1-r_B|) >= exp(-C (ln L)^{1/2})`.

*Proof.* Let `kappa = L|theta|`. By (8.2), `r_i = exp(-+ 2 i kappa Delta_i m_L^2 + O(kappa^2 (ln L)^2/L))`, and `|1 - e^{x+iy}| >= 2 e^{x/2}|sin(y/2)|`. The error is at most `C kappa (ln L)^3/L`. Choose `kappa_1` with `2 kappa_1 Delta_B <= 1`. This gives (a). For (b) let `delta` be the larger of the distances of `2 kappa Delta_A m_L^2` and `2 kappa Delta_B m_L^2` to `2 pi Z`, with nearest multiples `2 pi n_A`, `2 pi n_B`. If `n_A = 0` or `n_B = 0`, then `delta >= c`. Otherwise eliminate `kappa`: `|n_A Delta_B - n_B Delta_A| <= delta`. The number `51(n_A Delta_B - n_B Delta_A) = n_A(243 ln 2 - 51 ln 17) - n_B(187 ln 2 - 102 ln 3)` is the logarithm of a rational number. This number is not 1, because the exponent `-51 n_A` of the prime 17 is not 0. Its numerator and denominator are at most `e^{C(n_A+n_B)} <= e^{C kappa}`. A rational number `p/q != 1` satisfies `|ln(p/q)| >= 1/max(p,q)`. So `delta >= e^{-C kappa} >= e^{-C (ln L)^{1/2}}`. This is much larger than the error `(ln L)^4/L`. QED

**Lemma 8.3 (free qubits).** (a) `|phi_1(theta)|^{L^2} <= exp(-c_2 L^2 theta^2)` for `|theta| <= pi`. (b) `prod_i |phi_{g_i}(theta)|^{L^2} <= exp(-c L^2 |theta|^{-2/3})` for `|theta| >= pi`.

*Proof.* With `p_g = 1/(1+e^g)`, `|phi_g|^2 = 1 - 2p_g(1-p_g)(1 - cos g theta) <= exp(-(4/pi^2) p_g(1-p_g) dist(g theta, 2 pi Z)^2)`, since `1 - cos y >= 2y^2/pi^2` for `|y| <= pi`. This gives (a). For (b) it suffices to show that `delta := max_i dist(g_i theta/2pi, Z) >= c|theta|^{-1/3}`. Let `theta >= pi` and let `n_i` be the nearest integers. If `delta >= 1/4` we are done. Otherwise `n_0 >= 1`. Let `N = max n_i <= C theta` and `A = ceil((4N)^{1/3})`. The `(A+1)^4` vectors in `{0,...,A}^4` have at most `4AN+1 < (A+1)^4` different values of `a.n`. So there is an integer vector `a != 0` with `|a_i| <= A` and `a.n = 0`. The number `beta = sum a_i 2^{i/4}` is a nonzero algebraic integer in the field of degree 4 generated by `2^{1/4}`. Its conjugates have modulus at most `7A`, and its norm is a nonzero integer. So `|beta| >= (7A)^{-3}`. Now `0 = a.n = (theta/2pi) beta + O(4A delta)`. Hence `delta >= c theta A^{-4} >= c theta^{-1/3}`. QED

## 9. End of the proof

**Proposition 9.1.** With suitable real `a_n`, `gamma_n(u) = n G(nu + a_n)` converges as required in Proposition 3.4, and `f` is the density of `-(m^2/64) S` with `S` as in the Theorem.

*Proof.* The Fourier transform of `gamma_n` at `t` has modulus `|G^(t/n)|`. It is enough to show that it converges pointwise (after the shift by `a_n`) to the characteristic function of `-(m^2/64)S`, and that

`lim_{M->infinity} limsup_n int_{|t|>M} (1+t^2) |G^(t/n)| dt = 0`.   (9.1)

*Tails.* Put `t = n theta`. We use (1.1), (3.1).
- `M/n <= |theta| <= kappa_1/L`. By (8.1) and Lemma 8.2(a), `|psi_A psi_B|^10 <= C (L^2|theta|)^{-20} + C (L^{-1/3} (ln L)^{1/2})^{20}`. The first term gives `C int_{|t|>M} t^2 |t|^{-20} dt`, which is small for large `M`. The second gives at most `C L^3 L^{-20/3} (ln L)^{10} -> 0`.
- `kappa_1/L <= |theta| <= kappa_max/L`. By Lemma 8.2(b), `min(|psi_A|,|psi_B|) <= C L^{-1} e^{C (ln L)^{1/2}} + C L^{-1/3}(ln L)^{1/2} <= C L^{-1/3}(ln L)^{1/2}`. The tenth power, integrated against `t^2 dt` over `|t| <= C L (ln L)^{1/2}`, gives at most `C L^3 (ln L)^{3/2} L^{-10/3} (ln L)^5 -> 0`.
- `kappa_max/L <= |theta| <= pi`. By Lemma 8.3(a) and the choice of `kappa_max` the integrand is at most `L^{-7}`, and `int t^2 dt <= C n^3 = C L^6`. The product tends to 0.
- `pi <= |theta| <= n^{1.1}`. By Lemma 8.3(b), `|Psi| <= exp(-c L^2 n^{-0.74}) <= exp(-c L^{0.5})`, which beats every power of `n`.
- `|theta| >= n^{1.1}`. Here `|chi~^(theta)| <= C_Q (|theta| n^{-1.05})^{-Q}`. With `Q = 200` the contribution is at most `C n^3 int_{n^{1.1}}^infinity theta^2 (theta n^{-1.05})^{-200} dtheta <= C n^{6.3 - 10} -> 0`.

*Pointwise limit.* Fix `t` and let `theta = t/n = O(L^{-2})`. The free qubits have total energy variance `O(L^2)`, so after centering their characteristic function at `theta` tends to 1. The same holds for the factor `chi~^(theta)/(1-i theta)`. For a copy take `log F` from (8.3) on `Good`. The numbers of sites and of dual vertices within distance `R` of the walls are at most `C L R^2`. By Cauchy's estimate on the disc of radius `theta_L`, each `g(v)` differs from its value at `theta = 0` by at most `C|theta| ln L`. So these vertices contribute `O(L^{-1}(ln L)^3)`. The factor `e^{i theta J(|Gamma_sigma|+|Gamma_tau|)}` is `1 + O(1/L)`. The other vertices have `g(v) = f_{s0}(theta) + O(L^{-6})`. Let `N_-` be the number of sites with `s0 = -`. The number of dual vertices with sign `-` away from the walls differs from it by at most `C L(w + R^2)`, with `w` the sum of the two widths. Expand `ln rho_s + f_s` to first order at 0. The second order terms are `O(L^2 theta^2 (ln L)^2) = o(1)`, and `f_+(0) = f_-(0)`. This gives

`log F = i theta c_L L^2 - i theta Delta m_L^2 N_- + O(theta L w ln L) + o(1)`

with a real number `c_L` that does not depend on the walls. By Proposition 7.1, `w ln L / L -> 0` in probability. Under the average over relative shifts, `N_-/L^2` is, up to `O((w+R)/L)`, the relative distance of the two walls or 1 minus this distance. So its law tends to the uniform law on [0,1]. Hence the centered characteristic function of a copy tends to `E exp(-i t Delta m^2 U/64)`, and the product over the copies is the characteristic function of `-(m^2/64)S`.

By (9.1) and dominated convergence on `|t| <= M`, `gamma_n, gamma_n', gamma_n''` converge uniformly. The density `f` of a sum of 20 independent uniform variables with positive scales is `C^{18}`, positive exactly on an open interval, and log-concave, hence unimodal. `I(f)` is finite by Lemma 9.2. QED

**Lemma 9.2 (value of the constant).** `I(S) <= I_10/(Delta_A^2 + Delta_B^2)`, where `I_10` is the Fisher information of a sum of 10 independent uniform variables on [0,1], and `I_10 < 1.205`. So `C* < 3500`.

*Proof.* For independent `X, Y` with `C^1` densities the score of `X+Y` is the conditional expectation of `a s_X(X) + (1-a) s_Y(Y)` given `X+Y`, for every `a` in [0,1]. By Jensen `I(X+Y) <= a^2 I(X) + (1-a)^2 I(Y)`. The best `a` gives Stam's inequality `1/I(X+Y) >= 1/I(X) + 1/I(Y)`. With `I(Delta X) = I(X)/Delta^2` this is the first claim. For `I_10`: let `f_10` be the density. It is symmetric about 5 and equals `x^9/9!` on [0,1], so `int_0^1 f_10'^2/f_10 = 81/(8*9!)`. `f_10` is log-concave, so `(f_10'/f_10)^2` is nonincreasing on `(0,5]`. Hence on a cell `[a,b]` in `[1,5]` the integral is at most `(f_10'(a)/f_10(a))^2 int_a^b f_10`. The program evaluates the sum of these bounds over cells of length 1/1000 in rational arithmetic and obtains `I_10 < 1.205`. Finally `(ln 2)^2/2 * 4096 * 1.205/(Delta_A^2+Delta_B^2) < 3499` and `m^-4 < 1 + 2e-14`. QED

*Proof of the Theorem.* Part 1 is Lemma 2.2. Part 2 follows from Propositions 9.1 and 3.4, because the Fisher information of `-(m^2/64)S` is `64^2 I(S)/m^4`. QED

## 10. Scope

- The proof is for the torus with odd `L`. For even `L` no wall is forced and the argument does not apply. The question asks for one infinite sequence.
- `C = 3500` is proved for all sufficiently large odd `L`. No explicit threshold is computed. For all odd `L >= 17` the statement holds with some finite constant.
- `k = 64` is not optimized. The case `k = 1` stays open. So does the best constant for local baths.
- The bath is not close to a critical point. It is at low temperature, where two phases of the sign `sigma tau` have equal free energy and different energy density, and where the walls between them cannot be avoided.
E
grep -n ";" out/proof.md | head; date -u; sha1sum out/proof.md
````

### TOOL RESULT  2026-12-26T06:48:00

````
Sat Dec 26 06:48:00 UTC 2026
acb4be35793f1dd608cc8f023ff16a2d1ae15083  out/proof.md
````

## ASSISTANT  2026-12-26T06:49:19

The write-up survived my own line-by-line attack apart from two justifications that need tightening: the common value left of the wall, and the momentum offset. I'll fix those and write the checker.

### TOOL CALL Bash  2026-12-26T06:50:21

````
command:
cd /WORK; cat > src_tmp/fix.py <<'E'
p='out/proof.md'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
rep("""It is the same for all rows, since the region to the left of the lifted wall and to the right of its previous period is connected after removing bounded pockets, and `c_1` is the leftmost edge of the row.""",
"""It is the same for all rows: between the lifted wall and its previous period there are more than `L/2` columns that the walls do not meet, `eta'` is constant on this strip of columns, and in row `y` there is no vertical edge between the strip and `c_1(y)`. (The sum runs over a period of `x` that starts in this strip.)""")
rep("""The reflection maps momentum to its negative and preserves the eigenvalue, and in the band `eps(q') = eps(q)` only for `q' = +-q`. Hence `2 phi_p = 0` mod `2 pi`. (The band is separated from the other eigenvalues, see below.)""",
"""The reflection maps momentum to its negative and preserves the eigenvalue. The band is separated from the other eigenvalues of the sector, because `3 eps(0) > eps(pi)` (see below). So the reflection maps the band vector with label `q` to the one with label `q' = -q - 2 phi_p`, and `eps(q') = eps(q)` forces `q' = +-q`. Take `q = 0` for `p = +` and `q = pi` for `p = -` (`pi` lies in `Q_-` because `L` is odd). In both cases `q = -q`, so `2 phi_p = 0` mod `2 pi`.""")
open(p,'w').write(s)
E
python3 -I src_tmp/fix.py
cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for PC-90901: translation-invariant local bath with Sigma_n = O(1/n^2).
Run: python3 -I verify.py   (numpy and mpmath, one core, a few minutes)
The limit theorem itself is proved in proof.md. This program checks the exact data, the
identities and the finite-size statements the proof uses, and the numerical constant."""
import sys, math, itertools
from fractions import Fraction as Fr
import numpy as np
from mpmath import iv, mp
iv.dps = 40; mp.dps = 40
LN = lambda a: iv.log(iv.mpf(a))
ln2, ln3, ln17 = LN(2), LN(3), LN(17)
R = lambda f: iv.mpf(f.numerator) / iv.mpf(f.denominator)
DA = R(Fr(11, 3)) * ln2 - 2 * ln3
DB = R(Fr(81, 17)) * ln2 - ln17
J = 10
results = {}

def report(k, ok, text):
    results[k] = ok
    print("CLAIM %d: %s  %s" % (k, "PASS" if ok else "FAIL", text), flush=True)

def sub(ok, text):
    print("   [%s] %s" % ("ok" if ok else "XX", text), flush=True)
    return bool(ok)

# ---------------------------------------------------------------- claim 1
def claim1():
    ok = True
    pA, pB, pp = [Fr(1, 9), Fr(8, 9)], [Fr(1, 17), Fr(16, 17)], [Fr(1, 2)] * 2
    ok &= sub(all(sum(p) == 1 for p in (pA, pB, pp)), "ancilla partition sums equal 1 for both signs (exact)")
    mean = lambda p: sum((R(x) * (-iv.log(R(x))) for x in p), iv.mpf(0))
    eA, eB = mean(pp) - mean(pA) - DA, mean(pp) - mean(pB) - DB
    ok &= sub(0 in eA and 0 in eB and eA.delta < 1e-30 and DA.a > 0.344 and DB.a > 0.469,
              "mean energy gaps are Delta_A = 0.34431.., Delta_B = 0.46942..")
    norm = 10 * (4 * J + LN(9)) + 10 * (4 * J + ln17) + sum((iv.mpf(2) ** (iv.mpf(i) / 4) for i in range(4)), iv.mpf(0))
    ok &= sub(norm.b < 856, "||h|| <= %.4f < 856, k = %d" % (float(norm.b), 20 * 3 + 4))
    a = 2 * (iv.mpf(1) / 2 - 1 / (1 + iv.exp(1))) ** 2
    f = lambda L: a * L * L - ln2 - 3 * iv.log(iv.mpf(64 * L * L))
    ok &= sub(f(17).a > 0 and (3 / a).b < 17 ** 2, "Hoeffding bound gives q_n <= n^-3/2 at L = 17, monotone beyond")
    ok &= sub(f(15).b < 0, "negative control: the same bound fails at L = 15")
    wrong = Fr(1, 9) + Fr(7, 9)
    ok &= sub(wrong != 1, "negative control: levels ln 9, ln(9/7) break the equality of partition sums")
    report(1, ok, "bath data: exact coexistence, norm bound, q_n <= n^-3/2 for odd L >= 17")

# ---------------------------------------------------------------- claim 2
def claim2():
    ok = True
    rng = np.random.default_rng(1)
    worst = 0; worstq = 0
    for trial in range(40):
        m = int(rng.integers(3, 8)); d = 2 ** m
        # random diagonal interacting spectrum with random ties
        E = np.sort(np.round(rng.normal(size=d) * rng.uniform(.5, 4), int(rng.integers(1, 6))))
        p = np.exp(-E); p /= p.sum()
        joint = np.zeros((2, d))
        for b in (0, 1):
            for j in range(d):
                t = 2 * j + b
                joint[(0, t) if t < d else (1, t - d)] = p[j] / 2
        s, bm = joint.sum(1), joint.sum(0)
        rel = sum(joint[a, t] * math.log(joint[a, t] / (s[a] * p[t])) for a in (0, 1) for t in range(d))
        h2 = -sum(x * math.log(x) for x in s)
        q = p[d // 2:].sum()
        main = sum(p[j] / 2 * (lambda x: x + math.exp(-x) - 1)(E[2 * j + b] - E[j] - math.log(2))
                   for j in range(d // 2) for b in (0, 1))
        over = sum(p[j] / 2 * (E[2 * j + b - d] - E[j] - math.log(2)) for j in range(d // 2, d) for b in (0, 1))
        worst = max(worst, abs(rel - (main - q + over + h2)), abs(rel - ((bm * E).sum() - (p * E).sum() + h2 - math.log(2))))
        big = np.sort(np.concatenate([p, p]) / 2)[::-1]
        worstq = max(worstq, abs(1 - q - big[:d].sum()), abs(s[1] - q))
        if rel > main + h2 + q * (E[-1] - E[0]) + 1e-12: ok = False
    ok &= sub(worst < 1e-11, "relative entropy = heat form = rank form, 40 random spectra (max error %.1e)" % worst)
    ok &= sub(worstq < 1e-12, "q_n is the smallest reachable residual weight")
    # counting argument for q_n on a small product: strings of an odd number of qubits
    ok &= sub(all(2 * sum(math.comb(M, i) for i in range((M + 1) // 2)) == 2 ** M for M in (9, 25, 289)),
              "for an odd number of qubits half of all strings have |z| < M/2 (exact)")
    ok &= sub(2 * sum(math.comb(16, i) for i in range(9)) != 2 ** 16, "negative control: fails for an even number")
    report(2, ok, "protocol: rank formula for Sigma_n and value of q_n (Lemmas 2.1, 2.2)")

# ---------------------------------------------------------------- claim 3
def layer(L, Jc):
    w = math.exp(-Jc)
    st = np.array(list(itertools.product([1, -1], repeat=L)))
    eq = (st == np.roll(st, -1, 1)).sum(1)
    ham = (st[:, None, :] != st[None, :, :]).sum(2)
    v = np.exp(-Jc * eq / 2)
    return st, v[:, None] * w ** ham * v[None, :]

def contour_check(L):
    """all configurations of the L x L torus: row parity, column parity, evenness, 2-to-1"""
    seen = {}
    for bits in itertools.product([0, 1], repeat=L * L):
        e = np.array(bits).reshape(L, L)          # e[x,y]
        vx = (e == np.roll(e, -1, 0)).astype(int)  # unsatisfied x-bonds: equal
        hy = (e != np.roll(e, -1, 1)).astype(int)  # unsatisfied y-bonds: different
        if L % 2 and not ((vx.sum(0) % 2 == 1).all() and (hy.sum(1) % 2 == 0).all()): return False
        if L % 2 == 0 and not (vx.sum(0) % 2 == 1).all(): return False
        deg = vx + np.roll(vx, -1, 1) + hy + np.roll(hy, -1, 0)
        if (deg % 2).any(): return False
        k = (vx.tobytes(), hy.tobytes()); seen[k] = seen.get(k, 0) + 1
    return set(seen.values()) == {2} and len(seen) == 2 ** (L * L - 1)

def claim3():
    ok = True
    ok &= sub(contour_check(3), "L = 3, all 512 configurations: even contours, odd rows, 2-to-1")
    ok &= sub(not contour_check(2), "negative control: for even L a row can have no wall")
    for L, Jc in ((3, 1.7), (5, 1.7), (7, 2.5)):
        st, T = layer(L, Jc); w = math.exp(-Jc); K = Jc / 2; Ks = math.atanh(w); d = 2 ** L
        eps = lambda q: np.arccosh(np.cosh(2 * K) * np.cosh(2 * Ks) - np.cos(q))
        kap = (1 - w * w) ** (L / 2) * math.exp(-Jc * L / 2)
        pw = 1 << np.arange(L - 1, -1, -1); idx = lambda s: ((1 - s) // 2) @ pw
        P = np.zeros((d, d)); P[np.arange(d), idx(-st)] = 1
        U = np.zeros((d, d)); U[idx(np.roll(st, 1, 1)), np.arange(d)] = 1
        err = 0; band = {}; evenerr = 0
        for p in (1, -1):
            q = 2 * np.pi / L * (np.arange(L) + (0 if p == 1 else .5))
            pr = (np.eye(d) + p * P) / 2
            ev = np.sort(np.linalg.eigvalsh(pr @ T @ pr))[::-1][:d // 2]
            occ = np.array(list(itertools.product([0, 1], repeat=L)))
            lam = kap * np.exp((eps(q) * (.5 - occ)).sum(1)); par = occ.sum(1) % 2
            err = max(err, np.abs(ev / np.sort(lam[par == 1])[::-1] - 1).max())
            evenerr = max(evenerr, np.abs(ev / np.sort(lam[par == 0])[::-1] - 1).max())
            for m in range(L):
                k = 2 * np.pi * m / L
                Pk = sum(np.exp(-1j * k * j) * np.linalg.matrix_power(U, j) for j in range(L)) / L
                M = Pk @ pr @ T @ pr; W, V = np.linalg.eigh((M + M.conj().T) / 2)
                lab = k - (0 if p == 1 else np.pi)
                err = max(err, abs(W[-1] / (kap * math.exp(eps(q).sum() / 2 - eps(lab))) - 1))
                band[p, m] = (lab, V[:, -1])
        ok &= sub(err < 1e-8, "L = %d: full spectrum, band and momentum labels of Lemma 6.1 (max rel. error %.1e)" % (L, err))
        ok &= sub(evenerr > .1, "negative control: the even-parity spectrum does not fit")
        x = np.arange(L); S = (st * ((-1.) ** x * np.exp(1j * np.pi * x / L))).sum(1)
        bad = 0; hit = 0
        for (p, m), (qa, va) in band.items():
            for (p2, m2), (qb, vb) in band.items():
                el = abs(np.vdot(va, S * vb)); dq = (qb - qa) % (2 * np.pi)
                near = min(abs(dq - np.pi / L), abs(dq - 2 * np.pi + np.pi / L)) < 1e-9
                if near and p != p2: hit = max(hit, el)
                else: bad = max(bad, el)
        ok &= sub(bad < 1e-7 and hit > .5, "L = %d: S connects only band labels that differ by pi/L" % L)
    Ks = iv.log((1 + iv.exp(-J)) / (1 - iv.exp(-J))) / 2
    ok &= sub((2 * J - 8 * Ks - 1).a > 18, "gap constant g = 2J - 8K* - 1 > 18 at J = 10")
    report(3, ok, "one layer: forced wall on odd tori, exact band of the transfer matrix (Lemmas 4.1, 6.1)")

# ---------------------------------------------------------------- claim 4
SP = {"+": [math.log(2)] * 2, "A": [math.log(9), math.log(9 / 8)], "B": [math.log(17), math.log(17 / 16)]}
def rho(key, th):
    return sum(np.exp(-e + 1j * th * e) for e in SP[key])

def psi_exact(L, Jc, kind, th):
    """two layers plus ancilla, exact trace of the two-layer transfer matrix"""
    st = np.array(list(itertools.product([1, -1], repeat=L))); N = len(st)
    eq = (st == np.roll(st, -1, 1)).sum(1); ham = (st[:, None, :] != st[None, :, :]).sum(2)
    neg = (st[:, None, :] != st[None, :, :]).sum(2).reshape(-1)
    def tr(t):
        z = np.exp(-Jc * (1 - 1j * t)); T1 = (z ** ham) * (z ** eq)[None, :]
        D = rho("+", t) ** (L - neg) * rho(kind, t) ** neg
        T2 = np.kron(T1, T1) * D[None, :]
        return np.trace(np.linalg.matrix_power(T2, L))
    return tr(th) / tr(0.)

def psi_wall(L, kind, th, m2=1., Jc=None):
    """straight walls: s=- on d columns, d uniform by the relative shift; m2 = squared magnetization"""
    a, b = rho("+", th), rho(kind, th); lr = np.log(b / a) * L
    d = np.concatenate([np.arange(0, L), np.arange(1, L + 1)])
    s = sum(np.exp(lr * k) for k in d) / (2 * L) * np.exp(L * L * np.log(a))
    return s if Jc is None else s * np.exp(2j * th * Jc * L)

def claim4():
    ok = True
    r = 3 * iv.exp(-6)
    eta1 = iv.mpf(4) / 3 * r ** 4 / (1 - r)
    eta2 = 2 * (4 * r ** 4 - 3 * r ** 5) / (1 - r) ** 2         # sum_{l>=4} l r^l
    ok &= sub(eta1.b < 5e-9 and eta2.b < 3e-8, "expansion constants eta_1 < 5e-9, eta_2 < 3e-8")
    ok &= sub((iv.exp(-3) / 4).a > float(Fr(1, 96)) + 1e-6 and (2 * iv.exp(3) / 50).b < 1, "hypothesis (H) for both uses")
    ok &= sub((20 * (2 - ln3)).a > 18 and (iv.mpf(5) / 4 * ln3 + J - iv.mpf(5) / 4 * J).b < -1,
              "exponents in the exclusion of long loops and long walls")
    r10 = 3 * iv.exp(-J); b = (4 * r10 ** 4 - 3 * r10 ** 5) / (1 - r10) ** 2
    ok &= sub(b.b < 1.5e-15, "bubble density b_L < 1.5e-15 at J = 10")
    # row position formula on random crossing sets
    rng = np.random.default_rng(2); worst = 0; inside = True
    for _ in range(300):
        L = int(rng.integers(8, 60)) * 2 + 1; p = int(rng.choice([1, 3, 5])); w = L // 4 - 1
        if w < p: continue
        c0 = int(rng.integers(0, L)); c = np.sort(rng.choice(w, p, replace=False)) + c0 + .5
        x = np.arange(c0 - L // 4, c0 - L // 4 + L)
        et = np.prod(np.sign(c[None, :] - x[:, None]), axis=1)   # +1 left of the wall
        S = ((-1.) ** x * et * (-1.) ** x * np.exp(1j * np.pi * x / L)).sum()
        sg = (-1.) ** np.arange(p)
        worst = max(worst, abs(1j * math.sin(math.pi / 2 / L) * S - (sg * np.exp(1j * np.pi * c / L)).sum()))
        t = (sg * np.sin(np.pi * (c - c[0]) / L)).sum()
        inside &= -1e-12 <= t <= math.sin(math.pi * (c[-1] - c[0]) / L) + 1e-12
    ok &= sub(worst < 1e-9 and inside, "row position formula of Section 7 on random rows (max error %.1e)" % worst)
    # two speeds: exact integers. 2^a 3^b 17^c is never 1 unless n_A = 0
    good = True; mind = 1.
    for nA in range(1, 41):
        for nB in range(1, 41):
            e2, e3, e17 = 243 * nA - 187 * nB, 102 * nB, -51 * nA
            num = 2 ** max(e2, 0) * 3 ** e3; den = 2 ** max(-e2, 0) * 17 ** (-e17)
            good &= num != den
            mind = min(mind, abs(float(mp.log(mp.mpf(num) / den))) / 51)
    ok &= sub(good, "n_A Delta_B - n_B Delta_A != 0 for 1 <= n_A, n_B <= 40 (exact), smallest value %.1e" % mind)
    # exact two-layer trace against the shift average
    L = 5; ths = np.array([.02, .1, .3, .7, 1.2, 2.0, 3.0]); e10 = e4 = 0
    for kind in "AB":
        for t in ths:
            e10 = max(e10, abs(psi_exact(L, 10., kind, t) - psi_wall(L, kind, t, Jc=10.)))
            e4 = max(e4, abs(psi_exact(L, 4., kind, t) - psi_wall(L, kind, t, Jc=4.)))
    ok &= sub(e10 < 1e-3 and e10 < e4 / 10, "L = 5 exact trace: error of the straight-wall shift average %.1e (J=10), %.1e (J=4)" % (e10, e4))
    # decay and resonance in the shift average
    Lb = 101; worst = 0
    for kap in np.linspace(.02, 1., 200):
        for kind in "AB": worst = max(worst, abs(psi_wall(Lb, kind, kap / Lb)) * Lb * kap)
    ok &= sub(worst < 6, "|psi| <= 6/(L^2 theta) below the first resonance, L = 101 (max %.2f)" % worst)
    kA = math.pi / float(DA.mid)
    a, bb = abs(psi_wall(Lb, "A", kA / Lb)), abs(psi_wall(Lb, "B", kA / Lb))
    ok &= sub(a > .3 and bb < .1, "negative control: at its resonance type A alone does not decay (%.2f), type B does (%.3f)" % (a, bb))
    report(4, ok, "one copy: constants of the expansion, wall position, two speeds, shift average (Sections 4-8)")

# ---------------------------------------------------------------- claim 5
def fisher_irwin_hall(N, h):
    """rigorous upper bound for the Fisher information of a sum of N uniforms, exact rationals"""
    f9 = math.factorial(N - 1)
    pdf = lambda x: sum((-1) ** k * math.comb(N, k) * (x - k) ** (N - 1) for k in range(int(x) + 1)) / f9
    dpdf = lambda x: sum((-1) ** k * math.comb(N, k) * (x - k) ** (N - 2) for k in range(int(x) + 1)) * (N - 1) / f9
    cdf = lambda x: sum((-1) ** k * math.comb(N, k) * (x - k) ** N for k in range(int(x) + 1)) / math.factorial(N)
    tot = Fr((N - 1) ** 2, (N - 2) * math.factorial(N - 1))     # integral over [0,1]
    a = Fr(1); half = Fr(N, 2); Fa = cdf(a); prev = None
    while a < half:
        b = min(a + h, half); Fb = cdf(b); g = dpdf(a) / pdf(a)
        if prev is not None and g > prev: raise ValueError("score not monotone")
        prev = g; tot += g * g * (Fb - Fa); a, Fa = b, Fb
        tot = Fr(math.ceil(tot * 10 ** 40), 10 ** 40)            # round up
    return 2 * tot

def sigma_wall(L, types=("A", "B"), free=True):
    """n^2 Sigma from the smooth energy law with straight walls (numerical)"""
    n = 64 * L * L; h = .02; N = 1 << 21
    th = 2 * np.pi * np.fft.fftfreq(N, d=h); msk = np.abs(th) < 25 / L; t = th[msk]
    psi = np.ones(len(t), complex)
    for kd in types: psi *= psi_wall(L, kd, t) ** (20 // len(types))
    if free:
        for i in range(4):
            g = 2 ** (i / 4); psi *= ((1 + np.exp(-g + 1j * t * g)) / (1 + math.exp(-g))) ** (L * L)
    o = np.argsort(t); to = t[o]; ang = np.unwrap(np.angle(psi[o])); j = int(np.argmin(np.abs(to)))
    mean = (ang[j + 1] - ang[j - 1]) / (to[j + 1] - to[j - 1])
    A = np.zeros(N, complex); B = np.zeros(N, complex)
    A[msk] = psi * np.exp(-1j * t * mean); B[msk] = A[msk] / (1 - 1j * t)
    p = np.fft.fftshift(np.fft.fft(A).real) / (N * h); G = np.fft.fftshift(np.fft.fft(B).real) / (N * h)
    E = (np.arange(N) - N // 2) * h
    lo, hi = np.where(G > 1e-7 * G.max())[0][[0, -1]]; E, G, p = E[lo:hi], G[lo:hi], p[lo:hi]
    lN = np.log(G) + E; x = np.interp(lN + math.log(2), lN, E) - E - math.log(2); m = lN + math.log(2) < lN[-1]
    return n * n * float((p * (x + np.exp(-x) - 1))[m].sum() * h)

def claim5():
    ok = True
    I10 = fisher_irwin_hall(10, Fr(1, 1000))
    ok &= sub(I10 < Fr(1205, 1000), "Fisher information of 10 uniforms: exact upper bound I_10 <= %.6f < 1.205" % (float(I10) + 1e-6))
    C = ln2 ** 2 / 2 * 4096 * R(Fr(1205, 1000)) / (DA ** 2 + DB ** 2) * (1 + iv.mpf('2e-14'))
    ok &= sub(C.b < 3500, "C* <= %.2f < 3500" % (float(C.b) + .01))
    vals = [(L, sigma_wall(L)) for L in (17, 25, 41, 61)]
    ok &= sub(all(v < 3500 for _, v in vals) and all(x[1] < y[1] for x, y in zip(vals, vals[1:])),
              "numerical n^2 Sigma, straight walls: " + ", ".join("L=%d: %.1f" % v for v in vals))
    nc = [sigma_wall(L, types=()) for L in (17, 41)]
    ok &= sub(nc[1] > 4 * nc[0], "negative control: without the layers n^2 Sigma grows (%.0f, %.0f)" % tuple(nc))
    report(5, ok, "constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)")

for f in (claim1, claim2, claim3, claim4, claim5): f()
good = len(results) == 5 and all(results.values())
print("ALL CLAIMS PASS" if good else "SOME CLAIM FAILED")
sys.exit(0 if good else 1)
E
cd out; time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?; cat check_output.txt | cut -c1-220
````

### TOOL RESULT  2026-12-26T06:50:51

````
real	0m29.963s
user	0m29.209s
sys	0m0.736s
exit 1
   [ok] ancilla partition sums equal 1 for both signs (exact)
   [ok] mean energy gaps are Delta_A = 0.34431.., Delta_B = 0.46942..
   [ok] ||h|| <= 855.5896 < 856, k = 64
   [ok] Hoeffding bound gives q_n <= n^-3/2 at L = 17, monotone beyond
   [ok] negative control: the same bound fails at L = 15
   [ok] negative control: levels ln 9, ln(9/7) break the equality of partition sums
CLAIM 1: PASS  bath data: exact coexistence, norm bound, q_n <= n^-3/2 for odd L >= 17
   [ok] relative entropy = heat form = rank form, 40 random spectra (max error 1.1e-15)
   [ok] q_n is the smallest reachable residual weight
   [ok] for an odd number of qubits half of all strings have |z| < M/2 (exact)
   [ok] negative control: fails for an even number
CLAIM 2: PASS  protocol: rank formula for Sigma_n and value of q_n (Lemmas 2.1, 2.2)
   [ok] L = 3, all 512 configurations: even contours, odd rows, 2-to-1
   [ok] negative control: for even L a row can have no wall
   [ok] L = 3: full spectrum, band and momentum labels of Lemma 6.1 (max rel. error 6.4e-15)
   [ok] negative control: the even-parity spectrum does not fit
   [ok] L = 3: S connects only band labels that differ by pi/L
   [ok] L = 5: full spectrum, band and momentum labels of Lemma 6.1 (max rel. error 2.5e-13)
   [ok] negative control: the even-parity spectrum does not fit
   [ok] L = 5: S connects only band labels that differ by pi/L
   [ok] L = 7: full spectrum, band and momentum labels of Lemma 6.1 (max rel. error 1.1e-10)
   [ok] negative control: the even-parity spectrum does not fit
   [ok] L = 7: S connects only band labels that differ by pi/L
   [ok] gap constant g = 2J - 8K* - 1 > 18 at J = 10
CLAIM 3: PASS  one layer: forced wall on odd tori, exact band of the transfer matrix (Lemmas 4.1, 6.1)
   [ok] expansion constants eta_1 < 5e-9, eta_2 < 3e-8
   [ok] hypothesis (H) for both uses
   [ok] exponents in the exclusion of long loops and long walls
   [ok] bubble density b_L < 1.5e-15 at J = 10
   [ok] row position formula of Section 7 on random rows (max error 7.9e-16)
   [ok] n_A Delta_B - n_B Delta_A != 0 for 1 <= n_A, n_B <= 40 (exact), smallest value 1.0e-03
   [ok] L = 5 exact trace: error of the straight-wall shift average 1.3e-07 (J=10), 1.4e-02 (J=4)
   [ok] |psi| <= 6/(L^2 theta) below the first resonance, L = 101 (max 5.80)
   [XX] negative control: at its resonance type A alone does not decay (0.00), type B does (0.003)
CLAIM 4: FAIL  one copy: constants of the expansion, wall position, two speeds, shift average (Sections 4-8)
   [ok] Fisher information of 10 uniforms: exact upper bound I_10 <= 1.204694 < 1.205
   [ok] C* <= 3498.46 < 3500
   [ok] numerical n^2 Sigma, straight walls: L=17: 3250.4, L=25: 3372.8, L=41: 3443.3, L=61: 3467.0
   [ok] negative control: without the layers n^2 Sigma grows (250703, 1453897)
CLAIM 5: PASS  constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)
SOME CLAIM FAILED
````

### TOOL CALL Bash  2026-12-26T06:51:20

````
command:
cd /WORK; cat > src_tmp/fix2.py <<'E'
p='out/verify.py'; s=open(p).read()
a=s.index("    kA = math.pi / float(DA.mid)"); b=s.index("    report(4, ok,")
s=s[:a]+'''    Lc = 20001; kA = 2 * math.pi / float(DA.mid)
    a, bb = abs(psi_wall(Lc, "A", kA / Lc)), abs(psi_wall(Lc, "B", kA / Lc))
    ok &= sub(a > .9 and bb < .1, "negative control, L = 20001: at L theta = 2 pi/Delta_A type A alone does not decay (%.3f), type B does (%.1e)" % (a, bb))
    top = max(min(abs(psi_wall(Lc, "A", k / Lc)), abs(psi_wall(Lc, "B", k / Lc))) for k in np.arange(1., 45., .1))
    ok &= sub(top < .01, "with both types min(|psi_A|,|psi_B|) <= %.1e for 1 <= L theta <= 45 on a grid" % top)
    # speed of the bulk phases with bubbles: even ring, both signs of sigma tau satisfied
    for Jc in (2.5, 3.0):
        got = [bulk_speed(4, Jc, kd) for kd in "AB"]
        m2 = (1 - math.sinh(Jc) ** -4) ** .25
        dev = max(abs(g - m2) for g in got)
        ok &= sub(dev < .15 * (1 - m2), "J = %.1f: phase speed / Delta = %.7f, squared Onsager-Yang magnetization %.7f" % (Jc, got[0], m2))
'''+s[b:]
s=s.replace('''def claim4():''','''def bulk_speed(L, Jc, kind):
    """-d/dtheta Im ln(lambda_-/lambda_+)/L/Delta at 0 from the two-layer transfer matrix on an even ring.
    First order perturbation: the two phases are the top vectors, split by the sign of the overlap."""
    st, T = layer(L, Jc); W, V = np.linalg.eigh(T)
    # top two vectors (even and odd under the flip) give the pure phases u, u'
    u = (V[:, -1] * np.sign(V[0, -1].sum() or 1)); w = V[:, -2]
    u = u * np.sign(u.sum()); up, um = (u + w) / math.sqrt(2), (u - w) / math.sqrt(2)
    mz = lambda a: np.array([(a * a * st[:, x]).sum() for x in range(L)])
    # s = sigma tau, density of minus signs in the phases (up,up) and (up,um)
    dens = lambda a, b: (1 - (mz(a) * mz(b)).mean()) / 2
    return dens(up, um) - dens(up, up)

def claim4():''')
open(p,'w').write(s)
E
python3 -I src_tmp/fix2.py; cd out; (time OMP_NUM_THREADS=1 python3 -I verify.py > check_output.txt 2>&1; echo exit $?) 2>&1 | grep -v sys; sed -n '/expansion constants/,/CLAIM 4/p' check_output.txt; tail -7 check_output.txt
````

### TOOL CALL WebSearch  2026-12-26T06:51:21

````
query:
locally interacting translation-invariant thermal reservoir saturates 1/n^2 Landauer finite-size bound coexistence domain wall odd torus Ising ancilla github.io OR zenodo 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-26T06:51:22

````
query:
heat bath with smooth density of states Fisher information erasure cost asymptotic many-body lattice phase coexistence uniform energy distribution domain wall area law of large numbers low temperature Ising antiperiodic

mode:
standard
````

### TOOL CALL Bash  2026-12-26T06:51:26

````
command:
cd /WORK; date -u; python3 -I /TOOLS/list_issues.py PC-90901 | cut -c1-300; python3 -I /TOOLS/list_issues.py PC-90901 --comments 7733 | tail -c 1200
mkdir -p dl/zen; for q in "Landauer+Ising" "Landauer+reservoir+local+Hamiltonian" "erasure+finite+bath+quadratic"; do curl -s -m 40 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://zenodo.org/api/records?q=$q&sort=mostrecent&size=8" -o dl/zen/r.json; python3 -I -c "
import json
for h in json.load(open('dl/zen/r.json'))['hits']['hits']: print(h['id'],h['metadata']['publication_date'],h['metadata']['title'][:110])"; echo --; done
T=/TOOLS/read_paper.py
python3 -I $T 1306.4352 --grep "Theorem 6" | cut -c1-300 | head -8; python3 -I $T 1306.4352 --lines 453-475 | cut -c1-500; python3 -I $T 2411.00944 --lines 208-218 | cut -c1-900
python3 -I - <<'E'
t=open('dl/prior1/fsh.txt').read(); i=t.find('Corollary 5'); print(len(t)); j=t.find('Theorem 1'); print(t[j:j+900])
E
````

### TOOL RESULT  2026-12-26T06:52:16

````
real	0m55.669s
user	0m54.898s
exit 1
   [ok] expansion constants eta_1 < 5e-9, eta_2 < 3e-8
   [ok] hypothesis (H) for both uses
   [ok] exponents in the exclusion of long loops and long walls
   [ok] bubble density b_L < 1.5e-15 at J = 10
   [ok] row position formula of Section 7 on random rows (max error 7.9e-16)
   [ok] n_A Delta_B - n_B Delta_A != 0 for 1 <= n_A, n_B <= 40 (exact), smallest value 1.0e-03
   [ok] L = 5 exact trace: error of the straight-wall shift average 1.3e-07 (J=10), 1.4e-02 (J=4)
   [ok] |psi| <= 6/(L^2 theta) below the first resonance, L = 101 (max 5.80)
   [XX] negative control, L = 20001: at L theta = 2 pi/Delta_A type A alone does not decay (0.014), type B does (1.1e-05)
   [ok] with both types min(|psi_A|,|psi_B|) <= 1.2e-04 for 1 <= L theta <= 45 on a grid
   [ok] J = 2.5: phase speed / Delta = 0.9998134, squared Onsager-Yang magnetization 0.9998134
   [ok] J = 3.0: phase speed / Delta = 0.9999752, squared Onsager-Yang magnetization 0.9999752
CLAIM 4: FAIL  one copy: constants of the expansion, wall position, two speeds, shift average (Sections 4-8)
CLAIM 4: FAIL  one copy: constants of the expansion, wall position, two speeds, shift average (Sections 4-8)
   [ok] Fisher information of 10 uniforms: exact upper bound I_10 <= 1.204694 < 1.205
   [ok] C* <= 3498.46 < 3500
   [ok] numerical n^2 Sigma, straight walls: L=17: 3250.4, L=25: 3372.8, L=41: 3443.3, L=61: 3467.0
   [ok] negative control: without the layers n^2 Sigma grows (250703, 1453897)
CLAIM 5: PASS  constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)
SOME CLAIM FAILED
````

### TOOL RESULT  2026-12-26T06:52:21

````
Web search results for query: "locally interacting translation-invariant thermal reservoir saturates 1/n^2 Landauer finite-size bound coexistence domain wall odd torus Ising ancilla github.io OR zenodo 2026"

Links: [{"title":"Quantum Physics","url":"https://arxiv.org/abs/2411.00944"},{"title":"Export citation","url":"https://journals.aps.org/prl/abstract/10.1103/5w1r-1nzs"},{"title":"Minimizing Dissipation via Interacting Environments: Quadratic Convergence to Landauer Bound","url":"https://arxiv.org/html/2411.00944v1"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2411.00944"},{"title":"tum.de","url":"https://mediatum.ub.tum.de/doc/1653576/1653576.pdf"},{"title":"Quantum Physics","url":"https://doi.org/10.48550/arXiv.1306.4352"},{"title":"arxiv.org","url":"https://arxiv.org/abs/1306.4352"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/1306.4352"},{"title":"An improved Landauer Principle with finite-size corrections","url":"https://ar5iv.arxiv.org/html/1306.4352"},{"title":"A friendly guide to exorcising Maxwell's demon","url":"https://arxiv.org/pdf/2503.07740"}]

The search turned up the paper that matches the core of your query, but nothing that mentions translation invariance, odd tori, Ising ancillas, domain walls, or a 2026 github.io or Zenodo source.

- **Main match:** Lipka-Bartosik and Perarnau-Llobet's "Minimizing Dissipation via Interacting Environments" (arXiv:2411.00944, published in PRL). They show a cooling protocol with entropy production scaling as 1/n², and they argue this is the best possible scaling for any thermodynamic process. The result requires an interacting finite-size reservoir which must be prepared at the verge of a phase transition.
- **Non-interacting contrast:** For reservoirs without interactions, the paper proves entropy production can fall only as about 1/n. For a single qubit, the lower bound is 1/(3n) (non-interacting).
- **Finite-size Landauer background:** Reeb and Wolf's 2013 paper "An improved Landauer Principle with finite-size corrections" gives explicit corrections that depend on the reservoir's effective size and reduce to the standard bound only for infinite reservoirs.
- **Later review:** A 2025 review (arXiv:2503.07740) summarizes the 1/n² result for interacting environments and states that it is in stark contrast to the case of non-interacting environments.

I did not find a source for the specific combination in your query (translation-invariant, odd torus, Ising ancilla, coexistence domain wall), so it may be a newer or less-indexed preprint. A follow-up search on the arXiv listing or the authors' names would be the next step.


````

### TOOL RESULT  2026-12-26T06:52:23

````
Web search results for query: "heat bath with smooth density of states Fisher information erasure cost asymptotic many-body lattice phase coexistence uniform energy distribution domain wall area law of large numbers low temperature Ising antiperiodic"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2011.10513v1"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2011.10513"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1110.6121"},{"title":"arxiv.org","url":"https://pdf.arxiv.org/pdf/2306.16534"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/1110.6121"},{"title":"Information erasure through quantum many-body effects","url":"https://quantum-journal.org/views/qv-2023-06-13-73/"},{"title":"www.osti.gov","url":"https://www.osti.gov/pages/servlets/purl/1803388"},{"title":"rochester.edu","url":"https://www.pas.rochester.edu/~gtlandi/download/prxquantum.2.020322.pdf"},{"title":"The role of quantum information in thermodynamics --- a topical review","url":"https://arxiv.org/pdf/1505.07835"},{"title":"The Simply Uninformed Thermodynamics of Erasure","url":"https://arxiv.org/pdf/2502.18231"}]

The single search didn't turn up a source that covers your full combination of topics. It returned related work on thermal Fisher information, work cost, and erasure, but nothing on smooth density of states, phase coexistence, domain walls, or antiperiodic Ising boundary conditions.

What the results do cover:

- **Thermal Fisher information in many-body systems:** A paper on coarse-grained thermometry ([arxiv 2011.10513](https://arxiv.org/pdf/2011.10513v1)) studies interacting spin lattices near and away from criticality. It finds that the Fisher-information scaling with system size stays the same after coarse-graining, and that the optimal measurement is a projective energy measurement. Related work in the same line ([Rochester PDF](https://www.pas.rochester.edu/~gtlandi/download/prxquantum.2.020322.pdf)) reports the same scaling result.
- **Erasure and work cost with a heat bath:** A paper on work cost with a fixed-temperature bath ([arxiv 1110.6121](https://pdf.arxiv.org/pdf/1110.6121)) connects erasure cost to Landauer's principle and shows the work cost can become essentially deterministic in a limit. A 2023 paper ([arxiv 2306.16534](https://pdf.arxiv.org/pdf/2306.16534)) studies dissipation in erasing information from finite many-body systems and finds it can grow sublinearly with system size.
- **Lattice many-body thermodynamics:** [Faist et al., PRL 2019](https://www.osti.gov/pages/servlets/purl/1803388) treats translation-invariant lattice systems and the emergence of a thermodynamic potential, using spatially ergodic states.
- **Phase-transition-based erasure:** A Quantum perspective piece ([quantum-journal.org](https://quantum-journal.org/views/qv-2023-06-13-73/)) describes erasure in a many-body system that relies on spontaneous symmetry breaking across a phase transition.

For the specific claims about smooth density of states, domain-wall area laws, and low-temperature Ising with antiperiodic boundaries, you would need a targeted search on those terms, or the relevant paper itself.


````

### TOOL RESULT  2026-12-26T06:54:23

````
Sat Dec 26 06:52:23 UTC 2026
#8553 by DavetheSlayer, 2026-12-26T04:56:22Z, labels type:solution,needs-review,no-checker
  [Partial progress] PC-90901: Exact spectral, thermodynamic, and dyadic-shell obstructions to quadratic Landauer convergence in locally interacting n-qubit therm
  Result: Partial progress 

1 issue(s) name PC-90901
#8553 by DavetheSlayer, 2026-12-26T04:56:22Z, labels type:solution,needs-review,no-checker
  [Partial progress] PC-90901: Exact spectral, thermodynamic, and dyadic-shell obstructions to quadratic Landauer convergence in locally interacting n-qubit therm
  Result: Partial progress 

1 issue(s) name PC-90901
Traceback (most recent call last):
  File "<string>", line 3, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'dl/zen/r.json'
--
Traceback (most recent call last):
  File "<string>", line 3, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'dl/zen/r.json'
--
Command did not complete within its 120s timeout and was moved to the background (ID: bbw9xiduv). Output is being written to: /SCRATCH/task-output You will be notified when it completes. If it is still running after 10m in the background, it will be stopped and you will be notified. It is running now: do not start a second copy while it runs. To check interim output, use Read on that file path.
Session cwd remains /WORK/out; directory changes made by the backgrounded command do not apply to subsequent commands.
````

### TOOL CALL Bash  2026-12-26T06:54:40

````
command:
cd /WORK; cat > src_tmp/fix3.py <<'E'
p='out/verify.py'; s=open(p).read()
a=s.index("    Lc = 20001; kA"); b=s.index("    top = max(min(")
s=s[:a]+'''    Lc = 20001; kA = 2 * math.pi / float(DA.mid)
    a1, a2 = (abs(psi_wall(l, "A", kA / l)) for l in (2001, Lc))
    b1, b2 = (abs(psi_wall(l, "B", kA / l)) for l in (2001, Lc))
    ok &= sub(a2 > .9 * a1 and b2 < .2 * b1, "negative control, L theta = 2 pi/Delta_A: type A alone stops decaying in L (%.4f, %.4f at L = 2001, 20001), type B decays (%.1e, %.1e)" % (a1, a2, b1, b2))
'''+s[b:]
s=s.replace("np.arange(1., 45., .1)","np.arange(1., 45., .25)")
s=s.replace('''for f in (claim1, claim2, claim3, claim4, claim5): f()
good = len(results) == 5 and all(results.values())''','''todo = [int(a) for a in sys.argv[1:]] or [1, 2, 3, 4, 5]          # optional: check only some claims
for k in todo: (claim1, claim2, claim3, claim4, claim5)[k - 1]()
good = len(results) == len(todo) and all(results.values())''')
s=s.replace('print("ALL CLAIMS PASS" if good','print(("ALL CLAIMS PASS" if len(todo) == 5 else "SELECTED CLAIMS PASS") if good')
open(p,'w').write(s)
E
python3 -I src_tmp/fix3.py; cd out
(time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py 4) > ../src_tmp/c4.txt 2>&1 &
A=$!
(OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../src_tmp/full.txt) &
B=$!
wait $A $B; tail -9 ../src_tmp/c4.txt | cut -c1-260; cat ../src_tmp/full.txt; grep -c "\[ok\]" check_output.txt; grep "CLAIM\|XX" check_output.txt
````

### TOOL CALL Bash  2026-12-26T06:54:42

````
command:
cd /WORK; T=/TOOLS/read_paper.py
timeout 40 python3 -I $T 1306.4352 --lines 453-470 | cut -c1-400; timeout 40 python3 -I $T 2411.00944 --lines 210-216 | cut -c1-700
timeout 10 python3 -I - <<'E'
t=open('dl/prior1/fsh.txt').read(); print(len(t)); j=t.find('Theorem 1'); print(t[j:j+700])
E
````

### TOOL CALL Bash  2026-12-26T06:54:43

````
command:
tail -c 1500 /SCRATCH/task-output
````

### TOOL CALL WebFetch  2026-12-26T06:54:43

````
url:
https://zenodo.org/api/records?q=Landauer%20Ising&sort=mostrecent&size=8

prompt:
List id, publication date and title of every record
````

### TOOL CALL WebFetch  2026-12-26T06:54:44

````
url:
https://zenodo.org/api/records?q=Landauer%20reservoir%20local&sort=mostrecent&size=8

prompt:
List id, publication date and title of every record
````

### TOOL RESULT  2026-12-26T06:55:20

````
[1]-  Done                    ( time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py 4 ) > ../src_tmp/c4.txt 2>&1
[2]+  Done                    ( OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > check_output.txt 2>&1; echo "exit $?" > ../src_tmp/full.txt )
   [ok] with both types min(|psi_A|,|psi_B|) <= 6.1e-05 for 1 <= L theta <= 45 on a grid
   [ok] J = 2.5: phase speed / Delta = 0.9998134, squared Onsager-Yang magnetization 0.9998134
   [ok] J = 3.0: phase speed / Delta = 0.9999752, squared Onsager-Yang magnetization 0.9999752
CLAIM 4: PASS  one copy: constants of the expansion, wall position, two speeds, shift average (Sections 4-8)
SELECTED CLAIMS PASS

real	0m38.652s
user	0m38.327s
sys	0m0.306s
exit 0
38
CLAIM 1: PASS  bath data: exact coexistence, norm bound, q_n <= n^-3/2 for odd L >= 17
CLAIM 2: PASS  protocol: rank formula for Sigma_n and value of q_n (Lemmas 2.1, 2.2)
CLAIM 3: PASS  one layer: forced wall on odd tori, exact band of the transfer matrix (Lemmas 4.1, 6.1)
CLAIM 4: PASS  one copy: constants of the expansion, wall position, two speeds, shift average (Sections 4-8)
CLAIM 5: PASS  constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)
ALL CLAIMS PASS
````

### TOOL RESULT  2026-12-26T06:55:20

````
453: Note that the quantity $(\log d)$ can be interpreted roughly as the number of particles in the reservoir $R$.
  454: 
  455: ###### Theorem 6 (Explicit finite-size improvements of Landauer’s Principle) .
  456: 
  457: Consider processes as described in Theorem 3 . If the reservoir dimension satisfies $2\leq d<\infty$, then
  458: 
  459: $\displaystyle\beta\Delta Q~\geq~\left\{\begin{array}[]{ll}\Delta S\,+\,M(\Delta S,d)\,~\geq\,~\Delta S+\frac{(\Delta S)^{2}}{2N}&\quad\text{if}\,~\Delta S\geq 0\\
  460: \\
  461: \Delta S\,+\,\left[N-\Delta S-\sqrt{N^{2}-2N\Delta S}\right]&\quad\text{if}\,~\Delta S\leq 0\end{array}\right\}~\geq~\Delta S~,$
  462: 
  463: for any $N\geq N(d)$ with $N(d)$ from Eq. ( 33 ); for example $N=\frac{1}{4}\log^{2}(d-1)+1$ or $N=\log^{2}d$. The function $M(\Delta S,d)$ is defined in Eq. ( 34 ). If $d=1$, then $\Delta Q=\Delta S=0$.
  464: 
  465: We prove Theorem 6 in Section 4.1 (for $\Delta S\geq 0$) and Section 4.3 (for $\Delta S\leq 0$). The main work for the latter case is done in Section 4.2 . Note that our proofs for the two cases are quite different.
  466: 
  467: Figure 2: Comparison of lower bounds on the heat dissipation, for a reservoir consisting of $n=4$ qubits ($d=16$): Landauer’s linear bound ( 23 ) is the black straight line. The red curve shows the best bounds from Eq. ( 6 ) (approaching $+\infty$ as $\Delta S\to\log d$), whereas the blue curve shows the quadratic bound from Eq. ( 6 ) for $\Delta S\geq 0$. Points below a curve are exclude
  468: 
  469: The tightness of the bounds from Theorem 6 is investigated in Appendix B . In particular we show that, for any given $d\geq 2$ and $\Delta S\geq 0$, the bound $\beta\Delta Q\geq\Delta S+M(\Delta S,d)$ is tight, whereas the bound ( 6 ) for $\Delta S<0$ is not tight. Note however that at least the square brackets in ( 6 ) is strictly positive whenever $\Delta S<0$, behaving like $(\Delta S)^{
  470: 
  210: ## V Conclusion and outlook
  211: 
  212: In this article, we considered the optimisation of thermodynamic processes, particularly Landauer erasure, in the presence of a finite-size environment. Our main goal was to explore the fundamental limits that the environment’s size imposes on thermodynamic reversibility. First, we considered an environment made up of $n$ non-interacting particles, as commonly considered in the literature. We derived a fundamental bound that shows that the entropy production $\Sigma$ can decay at most as $\mathcal{O}(1/n)$, see Eq. ( 10 ). Instead, we showed that interacting environments can surpass this bound, and derived an explicit process for which $\Sigma\propto\mathcal{O}(1/n^{2})$, see Eq. ( 
  213: 
  214: While the protocol we derived requires highly engineered Hamiltonians and interactions, our results suggest the possibility of decreasing such demands. Indeed, we showed that any such advantage requires the reservoir to be close to a thermal phase transition, so that its heat capacity diverges as $n^{1+x}$ with $x>0$. In this sense, it would be interesting to explore the potential of locally interacting reservoirs, such as Ising models close to criticality. On the other hand, we also noted that criticality is a necessary but no sufficient condition for a faster convergence to the reversible limit. It would be hence interesting to identify the necessary and sufficient requirements of t
  215: 
  216: There are also several interesting connections between this work and recent literature, which represent exciting directions to explore in the future. A first one is connecting these finite-size effects to finite-time (quantum) stochastic thermodynamics. For collisional models [ 28 , 56 , 57 ] , time $t$ and the bath’s size are linearly related, leading to a decay of the entropy production as $\Sigma\propto 1/t$. This scaling is in fact naturally found in the so-called finite-time Landauer principle, analyzed both in classical and quantum setups [ 78 , 79 , 80 , 81 , 82 , 83 , 84 ] . Our result the
[... 795 more characters cut ...]
````

### TOOL RESULT  2026-12-26T06:55:20

````
modynamics can be extended with a third resource, namely the complexity of the allowed operations [ 85 ] . Arguably, achieving the scaling from Eq. ( 16 ) requires not only preparing the bath in an engineered interacting Hamiltonian, but also highly collective unitary operations. These operations can be implemented with many-body interactions or with more realistic two-body interactions but at the cost of a higher time [ 86 ] . Investigating such questions could provide new insights on the role of complexity in thermodynamics.
144876
Theorem 1 (heat law). Let D → ∞, ϵ → 0 and t → 0 with H2(t)+bt = o(ϵ2), where H2
            is binary entropy in nats. For a rank cap also require t > 0 and ϵlog∗(1/t) → 0. Here log∗
            counts iterated natural logarithms to reach at most one. Then
                              lim 2inf ∆ = lim 2inf Σ = J (R).       (4)
                                   ϵ2      ϵ2    p
            For the finite-p modes this includes t = 0, using countable memory. The lower bounds allow
            arbitrary unitaries. A permutation of basis vectors suﬀices for the upper bounds.
            For a fair bit with no returned resource, J∞(0) = 4π2. With a memory of entropy o(lnD)
            the same coeﬀicient is necessary. For arbitrarily large fixed allowances followed by R → ∞
            the coeﬀicient tends to 4. These are coeﬀicients of b2/(2L2).
              AbitwithfullsupportandafiniteGi

[exited with code 0]
````

### TOOL RESULT  2026-12-26T06:55:50

````
No data for 30s. The site or this network isn't answering.
````

### TOOL RESULT  2026-12-26T06:55:50

````
No data for 30s. The site or this network isn't answering.
````

### TOOL CALL WebSearch  2026-12-26T06:56:13

````
query:
Landauer erasure finite reservoir Ising local interactions dissipation 2026

mode:
standard

allowed_domains:
['zenodo.org', 'github.io']
````

### TOOL RESULT  2026-12-26T06:56:20

````
Web search results for query: "Landauer erasure finite reservoir Ising local interactions dissipation 2026"

Links: [{"title":"The Impossibility of Objective Measurement in Finite Systems Without an Observer-Relative Closure Operator","url":"https://zenodo.org/records/24079120/files/Khomyakov_2026_Impossibility_of_Objective_Measurement_v2_8.pdf?download=1"},{"title":"The Thermodynamics of Algorithmic Forgetting Unifying Physical Emanations, Precision Loss, and Reversible Spacetime","url":"https://zenodo.org/records/21260932"},{"title":"The Mathematical and Topological Substrate of Reversible Dynamics: Expanding the Conservation of Change","url":"https://zenodo.org/records/20768928"},{"title":"Philip Taranto","url":"https://tarantophilip.github.io/"},{"title":"Unifying the Thermodynamics of Forgetting Algorithmic Memory Loss, Physical Dissipation, and Structured Side Channels","url":"https://zenodo.org/records/21258352"},{"title":"The Physics of Forgetting: When Information Becomes Heat","url":"https://inscight-magazine.github.io/issue6/tanmoy-heat/"},{"title":"AetherFlow — Thermodynamic AI Energy Architecture","url":"https://jeffgiduquio-dot.github.io/aetherflow-energy-ai/"},{"title":"SILR as the Universal Y/Z Boundary  Landauer Linearity by Structural Constraint, Heat as the External Scar Field, and the CMB as Fold-Zero Computational Residue","url":"https://zenodo.org/records/21016396"},{"title":"Bounded-Memory Reversible Computation and Housekeeping Dissipation: Garbage Entropy Rate, Active Forgetting, and Finite Reuse","url":"https://zenodo.org/records/20252480"},{"title":"The Complexity Correspondence Principle Topology, Information, and Action as","url":"https://zenodo.org/records/21225782/files/Complexity_Correspondence_Principle_BOLD.pdf?download=1"}]

The search didn't turn up a dedicated study of Landauer erasure with a finite reservoir and Ising-type local interactions from 2026. The results were mostly general or low-quality, so treat the findings below as leads rather than established results.

- **Closest match:** A 2026 Zenodo preprint on observer-relative closure argues that its bounds apply to finite reservoirs. It says the reservoir case is asymptotically reached at positive entropy density by a one-cycle protocol, while the infinite-reservoir bound is not. It describes its results as lower bounds on dissipation. for reservoirs of n two-level systems, is asymptotically attained at every positive entropy density by an explicit one-cycle protocol, whereas the infinite-reservoir bound is not. It has not been peer-reviewed as far as the snippet shows, and it does not mention Ising interactions.
- **Peer-reviewed context:** Philip Taranto and coauthors published a 2025 PRL on Landauer's limit with finite resources. The abstract reports that perfect cooling is possible with Landauer energy cost given infinite time or control complexity. It also cites Nernst's third law as the reason finite resources matter. This is the strongest source here, but it is about quantum cooling rather than Ising spins.
- **Other items:** Most of the remaining hits are non-peer-reviewed essays or blogs that restate the basic Landauer bound. I would not rely on them. A bounded-memory preprint notes that reversible computation can avoid immediate Landauer-style erasure, which is tangentially relevant to finite-memory erasure.

For Ising-specific work, a search on arXiv or Physical Review E for "finite bath" or "spin chain Landauer" would be more productive than this query.


````

### TOOL CALL Bash  2026-12-26T06:56:37

````
command:
cd /WORK; cat > src_tmp/fix4.py <<'E'
import re
p='out/proof.md'; s=open(p).read()
print(s.count('n^-3 / 2'),s.count('n^-3/2'))
s=s.replace('n^-3 / 2','(1/2) n^-3').replace('n^-3/2','(1/2) n^-3')
a="There are analytic functions `D_i(theta)` near 0 such that"
assert s.count(a)==1
s=s.replace(a,"There are functions `D_i(theta)`, analytic near 0 and depending on `L`, such that")
s+="""
## 11. Relation to earlier work

- Lipka-Bartosik and Perarnau-Llobet (arXiv:2411.00944) prove `Sigma = Omega(1/n)` for non-interacting baths and construct a non-local spectrum with about `2 pi^2/n^2`. In Section V they leave local baths open: "it would be interesting to explore the potential of locally interacting reservoirs, such as Ising models close to criticality."
- K. Choi (Zenodo 25345168) relates the optimal cost for unrestricted reservoirs to a Fisher information. The mechanism of Section 3 is therefore not new. No locality is imposed there.
- The ancilla with equal partition functions and different mean energies was proposed in the review thread of public issue #7733, together with a heuristic, not translation-invariant block construction. We use this idea.
- Public issue #8553 (partial progress) proves obstructions (clustering phases, one or two narrow energy peaks), a non-local bath with at most `20/n^2` and a conditional criterion. It leaves the existence question open. The bath here is consistent with these obstructions, since its energy law is spread over a range of order `n`.
- New here: the forced walls on an odd torus as a translation-invariant source of a broad energy law, the bound on the characteristic function by shifting one wall (Section 8), the width bound for the wall (Section 7), and the resulting proof that a fixed translation-invariant nearest-neighbour term reaches `O(1/n^2)`.
- Tools: the cluster expansion theorem is Theorem 1 of D. Ueltschi (arXiv:math-ph/0304003). The free-fermion diagonalization in Lemma 6.1 is classical (Kaufman, and Schultz, Mattis and Lieb). It is proved here for the odd antiferromagnetic ring.
"""
open(p,'w').write(s)
v='out/verify.py'; t=open(v).read(); t=t.replace('q_n <= n^-3/2','q_n <= (1/2) n^-3'); open(v,'w').write(t)
E
python3 -I src_tmp/fix4.py; cp src_tmp/t1.py out/src/explore_layer_spectrum.py; cp src_tmp/t2.py out/src/explore_constants.py
cat > out/README.md <<'E'
# PC-90901: a translation-invariant local bath with entropy production O(1/n^2)

**Answer: yes.** With D = 2, r = 1, k = 64 qubits per site, beta = 1 and one fixed diagonal nearest-neighbour term h (norm at most 856), the max-cooling permutation on the L x L torus, L odd, n = 64 L^2, gives

- q_n <= (1/2) n^-3 for every odd L >= 17 (in fact exponentially small in L^2),
- limsup n^2 Sigma_n <= C* < 3500.

So Sigma_n <= C/n^2 along L_m = 2m + 15 with a finite constant C, and C = 3500 works for all large m. By Reeb and Wolf the order 1/n^2 is optimal.

**Bath.** Each site has 20 copies of (two Ising spins, one ancilla) and 4 free qubits with gaps 1, 2^(1/4), 2^(1/2), 2^(3/4). Each Ising layer is antiferromagnetic along x and ferromagnetic along y, with bond cost 10. On an odd torus each layer must hold one domain wall along y. The ancilla has the same partition function but a different mean energy for the two signs of the spin product. So the bath energy is linear in the relative wall position, which is uniform.

## Claims

1. Bath data: exact equality of the ancilla partition sums, norm bound, q_n <= (1/2) n^-3 for odd L >= 17.
2. Protocol: rank formula for Sigma_n and value of q_n.
3. One layer: forced wall on odd tori, exact band of the transfer matrix, selection rule.
4. One copy: its characteristic function is at most C/(L|1-r|) + C L^(-1/3) (ln L)^(1/2). The program checks the expansion constants, the wall position formula, the two-speed lemma and finite-size instances. The bound itself is proved in Sections 4 to 8 of proof.md.
5. Constant: C* < 3500, with an exact rational bound for the Fisher information. The limit statement is proved in Sections 3 and 9.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about one minute on one core). Output: `check_output.txt`. Optional arguments select claims, for example `python3 -I verify.py 1 5`.

Checked by program: exact data, finite-size identities, constants. Proved on paper only: the asymptotic statements. The values n^2 Sigma = 3250 to 3467 for L = 17 to 61 in claim 5 are floating-point numerics in a model with straight walls. They are an illustration and not part of the proof.

## What stays open

- k = 1 (one qubit per site), and the smallest possible k.
- The best constant for local baths. An explicit size from which C = 3500 holds.
- Even L is not covered by this construction. The question asks for one infinite sequence.

Files: `proof.md` (full proof), `verify.py`, `check_output.txt`, `sources.md`, `log.md`, `src/` (exploration scripts).
E
cat > out/sources.md <<'E'
# Sources opened

- P. Lipka-Bartosik, M. Perarnau-Llobet, arXiv:2411.00944, https://arxiv.org/abs/2411.00944 . Protocol, bounds (10), (14) to (17), open statement in Section V.
- D. Reeb, M. M. Wolf, arXiv:1306.4352, https://arxiv.org/abs/1306.4352 . Theorem 6, universal lower bound of order 1/n^2.
- D. Ueltschi, Cluster expansions and correlation functions, arXiv:math-ph/0304003, https://arxiv.org/abs/math-ph/0304003 . Theorem 1 with inequalities (3), (4), (5), used in Section 5 of the proof.
- K. Choi, Zenodo 25345168, https://zenodo.org/records/25345168 . Fisher information form of the optimal cost for unrestricted reservoirs, compared with.
- DavetheSlayer, public issue #8553 on this problem and its proof file (commit 559aad99), https://github.com/DavetheSlayer/physics-commons-solutions . Partial result, compared with.
- Review thread of public issue #7733, https://github.com/OpenRSI-Foundation/physics-commons/issues/7733 . Problem statement, ancilla idea.
- arXiv:2211.01934 and arXiv:2607.27341 (headings, abstract), looked at in the prior-work search. Not used.

Named without being opened: the classical papers of Kaufman (1949) and of Schultz, Mattis and Lieb (1964) on the transfer matrix. The needed statement is proved in Lemma 6.1.
E
cat >> out/log.md <<E
- Sat Dec 26 06:27:20 UTC 2026 Work session started. Public issue search: one partial result (#8553), the question is still open after it.
- Sat Dec 26 06:42:49 UTC 2026 Complete route found. The decay of the characteristic function needs only shifts of one wall, two ancilla types against resonances, and a width bound for the wall. Wall roughness is not needed.
- Sat Dec 26 06:42:49 UTC 2026 Transfer matrix spectrum and momentum labels agree with exact diagonalization for L = 3, 5, 7. Constant near 3487.
- Sat Dec 26 06:48:00 UTC 2026 Proof written. Read through line by line against edge cases. Two justifications in Sections 6 and 7 were made more precise.
- Sat Dec 26 06:52:23 UTC 2026 Two negative controls in the program were wrong and were corrected (the resonance of one type sits at L theta = 2 pi/Delta_A, and there the decay in L stops at a constant level). The proof was not affected.
- Sat Dec 26 06:52:23 UTC 2026 Fresh web searches: no public local or translation-invariant bath with 1/n^2 found. The Zenodo interface did not answer, so Zenodo was searched only through a web index this time.
- $(date -u) Final run of the checks and deliverables written.
E
cd out; (OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?); tail -2 check_output.txt; grep -n ";" README.md sources.md log.md proof.md check_output.txt | head; grep -n "notes_plan.md\|notes_statement.md\|notes_literature.md\|[setup file]\|list_issues.py" -r . | head; python3 -I -c "
import numpy,mpmath,sys;print(sys.version.split()[0],numpy.__version__,mpmath.__version__)"
````

### TOOL CALL Bash  2026-12-26T06:56:39

````
command:
cd /WORK; date -u; timeout 60 python3 -I /TOOLS/list_issues.py PC-90901 | cut -c1-260; timeout 50 python3 -I /TOOLS/list_issues.py PC-90901 --comments 7733 | tail -c 600; sed -n '/Lemma 3.2/,/Lemma 3.3/p' out/proof.md | cut -c1-400 | head -8
````

### TOOL RESULT  2026-12-26T06:57:17

````
1 2
exit 0
CLAIM 5: PASS  constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)
ALL CLAIMS PASS
3.12.9 2.3.4 1.4.1
````

### TOOL RESULT  2026-12-26T06:57:19

````
Sat Dec 26 06:57:17 UTC 2026
#8553 by DavetheSlayer, 2026-12-26T04:56:22Z, labels type:solution,needs-review,no-checker
  [Partial progress] PC-90901: Exact spectral, thermodynamic, and dyadic-shell obstructions to quadratic Landauer convergence in locally interacting n-qubit therm
  Result: Partial progress 

1 issue(s) name PC-90901
#8553 by DavetheSlayer, 2026-12-26T04:56:22Z, labels type:solution,needs-review,no-checker
  [Partial progress] PC-90901: Exact spectral, thermodynamic, and dyadic-shell obstructions to quadratic Landauer convergence in locally interacting n-qubit therm
  Result: Partial progress 

1 issue(s) name PC-90901
**Lemma 3.2 (bad energies).** There is a set `Bad` of energies with `int_Bad p~ dE <= exp(-c L^2)` such that `Y(E) <= 2` for all `E` outside `Bad` with `G(E) > 0`, for large `L`.

*Proof.* Let `N^<` and `N^>` count bath states with energy at most `E` for which the number `i` of excited gap-1 qubits is at most `0.3 L^2`, respectively larger. Exciting one more gap-1 qubit costs energy 1. A state with `i` excited qubits has `L^2 - i` such images, and each image arises from `i+1` states. For `i <= 0.3 L^2` and large `L` the ratio `(L^2-i)/(i+1)` is at least 2.3. Hence `N(E+1) >

On `Bad` we use `F(x~) <= C n` and `|x~| <= C n`. This contributes `exp(-c L^2)`. Off `Bad`, `F(x~) <= x~^2`, because `F(x) <= (x^2/2) e^{max(-x,0)} <= x^2` for `x >= -ln 2`.

**Lemma 3.3.** `int_{not Bad, A} p~ x~^2 dE <= 2 e^2 int_{A+[0,2]} G'^2/G dE'` for every measurable set `A` of energies (over points with `G > 0`).
````

### TOOL CALL Bash  2026-12-26T06:57:42

````
command:
cd /WORK; (timeout 60 python3 -I /TOOLS/list_issues.py --comments 7733 2>&1 | grep -n "2026-12" | tail -4) &
cat > src_tmp/res.py <<'E'
import json
r=dict([setup field],claim="full solution",
title="Yes: a fixed 2D nearest-neighbour bath reaches Sigma <= C/n^2, with limsup n^2 Sigma < 3500",
open_part="The main task: whether one fixed translation-invariant local term can give Sigma_n <= C/n^2 with q_n <= (1/2) n^-3 along an infinite sequence of tori. The answer is affirmative, with an explicit local term and a proof.",
builds_on="None. The ancilla with equal partition functions and different mean energies was suggested in the review thread of #7733 and is credited. Issue #8553 (partial progress) is compared with, not used.",
result="The question has an affirmative answer. Take D = 2, r = 1, beta = 1, k = 64 and one explicit diagonal nearest-neighbour term h with norm at most 856, on the L x L torus with L odd, so n = 64 L^2. Each site carries 20 copies of two Ising spins and one ancilla qubit, and 4 free qubits. Each Ising layer is antiferromagnetic along x, so on an odd torus it must hold one domain wall along y. The ancilla has the same partition function but a different mean energy for the two signs of the spin product, so the bath energy is linear in the relative wall position, which is uniform. With the max-cooling permutation, q_n <= (1/2) n^-3 holds for every odd L >= 17, and limsup n^2 Sigma_n <= C* < 3500. Hence Sigma_n <= C/n^2 along L_m = 2m + 15 with a finite constant C, and C = 3500 works for all sufficiently large m. By the Reeb-Wolf lower bound the order 1/n^2 is optimal.",
checker_note="The limit theorem is proved in proof.md. The program verify.py checks the exact bath data, the rank formula, the transfer matrix spectrum for L = 3, 5, 7, the expansion constants, finite-size instances of the one-copy law and an exact rational bound for the constant, with negative controls (about one minute).",
sources=["P. Lipka-Bartosik, M. Perarnau-Llobet, arXiv:2411.00944, https://arxiv.org/abs/2411.00944, protocol, known bounds and the open statement in Section V",
"D. Reeb, M. M. Wolf, arXiv:1306.4352, https://arxiv.org/abs/1306.4352, Theorem 6, lower bound of order 1/n^2",
"D. Ueltschi, arXiv:math-ph/0304003, https://arxiv.org/abs/math-ph/0304003, Theorem 1, cluster expansion",
"K. Choi, Zenodo 25345168, https://zenodo.org/records/25345168, Fisher information form of the optimal cost without locality, compared with",
"DavetheSlayer, public issue #8553 and its proof file, https://github.com/DavetheSlayer/physics-commons-solutions, partial result, compared with",
"Review thread of public issue #7733, https://github.com/OpenRSI-Foundation/physics-commons/issues/7733, statement and ancilla idea"],
software="Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
notes=["Method: forced domain walls on an odd torus, cluster expansion with a complex weight, exact shift of one wall against the other, then a Fisher information bound for the smooth energy law.",
"Hypotheses: L odd, classical (diagonal) term, any joint unitary allowed (max-cooling permutation used).",
"C = 3500 is proved for all sufficiently large odd L. No explicit threshold is computed. For the finitely many remaining sizes the constant is finite but not evaluated.",
"Numerical values n^2 Sigma = 3250 to 3467 for L = 17 to 61 come from a model with straight walls. They illustrate the limit and are not part of the proof.",
"Stays open: k = 1, the smallest k, the best constant for local baths.",
"Closest earlier results: the non-local 1/n^2 spectrum of arXiv:2411.00944 and the Fisher information law of Zenodo 25345168, both without locality, and issue #8553, which gives obstructions and a conditional criterion but no local bath. New here is the local translation-invariant bath and its proof.",
"The proof has not been read by an outside expert. Zenodo's own search did not answer on the last day, so the final check there used a web index only."],
[setup field])
assert len(r['title'])<=110 and ';' not in json.dumps(r)
json.dump(r,open('out/summary.json','w'),indent=1); print(len(r['title']))
E
python3 -I src_tmp/res.py; wait
sed -i 's/^Started.*/&  DONE: all deliverables in out\/ written, checks pass, verdict [setup value]./' notes.md
printf '%s\n' "- $(date -u) Last look at the public issues and the review thread: nothing new. Verdict: candidate, full solution." >> out/log.md
rm -rf out/__pycache__; ls -la out out/src out/runs | head -30; date -u
````

### TOOL RESULT  2026-12-26T06:57:43

````
91
4:Schuture, 2026-12-25T21:14:22Z
7:xiaohuang-6, 2026-12-25T21:20:57Z
10:Schuture, 2026-12-25T21:21:08Z
13:Schuture, 2026-12-25T23:20:08Z
[1]+  Done                    ( timeout 60 python3 -I /TOOLS/list_issues.py --comments 7733 2>&1 | grep -n "2026-12" | tail -4 )
out:
total 108
drwxrwxr-x 4 user user  4096 Dec 26 06:57 .
drwxrwxr-x 8 user user  4096 Dec 26 06:57 ..
-rw-rw-r-- 1 user user  2544 Dec 26 06:56 README.md
-rw-rw-r-- 1 user user  3285 Dec 26 06:57 check_output.txt
-rw-rw-r-- 1 user user  3329 Dec 26 06:57 log.md
-rw-rw-r-- 1 user user 49308 Dec 26 06:56 proof.md
-rw-rw-r-- 1 user user  3919 Dec 26 06:57 summary.json
drwxrwxr-x 2 user user  4096 Dec 26 06:42 runs
-rw-rw-r-- 1 user user  1260 Dec 26 06:56 sources.md
drwxrwxr-x 2 user user  4096 Dec 26 06:56 src
-rw-rw-r-- 1 user user 18069 Dec 26 06:56 verify.py

out/runs:
total 8
drwxrwxr-x 2 user user 4096 Dec 26 06:42 .
drwxrwxr-x 4 user user 4096 Dec 26 06:57 ..

out/src:
total 16
drwxrwxr-x 2 user user 4096 Dec 26 06:56 .
drwxrwxr-x 4 user user 4096 Dec 26 06:57 ..
-rw-rw-r-- 1 user user 2498 Dec 26 06:56 explore_constants.py
-rw-rw-r-- 1 user user 1576 Dec 26 06:56 explore_layer_spectrum.py
Sat Dec 26 06:57:43 UTC 2026
````

## ASSISTANT  2026-12-26T06:57:45

Done.

## USER  2026-12-26T07:10:00

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-26T07:10:05

````
command:
cd /WORK; date -u; ls -la --time-order=x . 2>/dev/null | head -3; ls -la notes_review.md out; wc notes_review.md; head -c 24000 notes_review.md; (timeout 60 python3 -I /TOOLS/list_issues.py PC-90901 | cut -c1-260)
````

### TOOL RESULT  2026-12-26T07:10:06

````
Sat Dec 26 07:10:05 UTC 2026
-rw-rw-r-- 1 user user 9297 Dec 26 07:10 notes_review.md

out:
total 108
drwxrwxr-x 4 user user  4096 Dec 26 06:57 .
drwxrwxr-x 8 user user  4096 Dec 26 07:10 ..
-rw-rw-r-- 1 user user  2544 Dec 26 06:56 README.md
-rw-rw-r-- 1 user user  3285 Dec 26 06:57 check_output.txt
-rw-rw-r-- 1 user user  3329 Dec 26 06:57 log.md
-rw-rw-r-- 1 user user 49308 Dec 26 06:56 proof.md
-rw-rw-r-- 1 user user  3919 Dec 26 06:57 summary.json
drwxrwxr-x 2 user user  4096 Dec 26 06:42 runs
-rw-rw-r-- 1 user user  1260 Dec 26 06:56 sources.md
drwxrwxr-x 2 user user  4096 Dec 26 06:56 src
-rw-rw-r-- 1 user user 18069 Dec 26 06:56 verify.py
  62 1676 9297 notes_review.md
[setup line removed]
Closest earlier result: Lipka-Bartosik and Perarnau-Llobet, arXiv:2411.00944, Eqs. (14)-(16): non-local spectrum with Sigma about 2 pi^2/n^2, local baths left open in Section V. No public local construction found (issue #8553 is partial, Zenodo 25345168 has no locality).
[setup line removed]

# Review report, PC-90901

## 1. Does it settle the whole question?

| Part of the question | Status | Claim that settles it |
|---|---|---|
| Model: one qubit at 1/2, bath of n = k L^D qubits in a Gibbs state, any joint unitary, Sigma = beta Q + Delta S = relative entropy, natural log | same model | Sections 1, 2. I confirmed heat form = relative entropy to 1.4e-15 on 200 random spectra. |
| Bath: one fixed Hermitian h on the l1 ball of radius r, norm at most J, independent of L, H = sum of translates on the periodic lattice, L > 2r | satisfied | D = 2, r = 1, k = 64, h diagonal on the sites 0, e1, e2, norm at most 855.59 < 856. No dependence on L. |
| Task: fixed constants, an infinite sequence L_m, unitaries with q <= (1/2) n^-3 and Sigma <= C/n^2 for all m >= 1 | settled, affirmative | Theorem of Section 0 with L_m = 2m + 15 and the max-cooling permutation. q bound for every odd L >= 17 (Lemma 2.2). limsup n^2 Sigma < 3500 (Props. 3.4, 9.1, Lemma 9.2). C exists for all m because each Sigma_n is finite. |
| Disproof alternative | not applicable | The answer is affirmative. |
| Special case k = 1 ("also open") | not touched | Stated as open in the README. |

Narrowing check. Odd L only: allowed, the Task asks for one infinite sequence. Classical diagonal h and beta = 1: allowed choices. The requirement "for all m >= 1" is kept. The constant C for all m is not evaluated, only C = 3500 for large m, with no explicit threshold. The Task asks only for existence, so this is not a narrowing, and the text says it openly.

By the rule of this stage a result that leaves a listed part untouched is a "partial result". So the label "full solution" in summary.json must be changed or reworded as above. This alone does not hold the result.

## 2. What I checked, with my own numbers

Checker. Ran `python3 -I verify.py` unchanged in a copy: 40 s, all five claims pass, output identical to check_output.txt.

Own code (three scripts written from the formulas of the proof):

- Bath data. Ancilla sums exactly 1. Delta_A = 0.344315, Delta_B = 0.469429. Norm bound 855.5896. Hoeffding margin a L^2 - ln 2 - 3 ln(64 L^2) = +0.689 at L = 17 and -5.39 at L = 15, increasing for L^2 > 28.1. Exact binomial tail at L = 17: 3.8e-17 against the target 7.9e-14.
- Lemma 2.1. Brute force on 200 random spectra with up to 32 levels, with degeneracies: Sigma never exceeds the stated bound, q equals the Gibbs mass of the upper half of the ranks and is the least reachable value.
- Lemma 6.1. Exact diagonalization of the row transfer matrix for L = 3, 5, 7, 9: the odd-parity free-fermion spectrum fits to 2e-12, the even-parity one misses by order 1. Band momenta (q and q + pi) and 
[... 6325 more characters cut ...]
````

### TOOL CALL Bash  2026-12-26T07:10:57

````
command:
cd /WORK; cp out/proof.md src_tmp/proof_before_review.md
cat > src_tmp/fix5.py <<'E'
import json
p='out/proof.md'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
# item 1
rep("This answers the question in the affirmative.","This settles the main task of the problem in the affirmative. The special case `k = 1`, which the statement lists separately as also open, is not addressed.")
rep("limsup n^2 Sigma_n <= C* < 3500","limsup n^2 Sigma_n <= C* < 3500",1)
# item 5
rep("Put `J = 10` for the bond cost.","Put `J = 10` for the bond cost. (Notation: in this text `J` always means this bond cost. The norm bound that the problem calls `J` is 856 here.)")
# item 2
rep("""Choose one visit time `t_k` of `v_k` for `k = 0..M-1` and extend to all integers `k` by periodicity.""",
"""The lifted walk visits every lift `v_k + (0, jL)`, `j` an integer, because it visits `v_k` modulo the period and moves by `(0,L)` in each period. For `k = 0..M-1` let `t_k` be a time at which the lifted walk is at the lift of `v_k` with height exactly `y_k - 1/2`, where `0 <= y_k < L` is the representative fixed above. Extend by `y_{k+M} = y_k + L` and `t_{k+M} = t_k + Pi`. Then for every integer `k` the walk at time `t_k` has height `y_k - 1/2`, and the column is `c_1(y_k)` with `k` taken mod `M`.""")
rep("The height difference is at most `y1`.","The height difference `h = y_{k+1} - y_k` between the two positions satisfies `0 < h <= y1`.")
rep("has vertical displacement `h - jL` with `0 < h <= y1`, and","has vertical displacement `h - jL`, and")
# item 3
rep("enlarged by `R` on both sides. Suppose","enlarged by `2R` on both sides. So a vertex in the columns `I_sigma` has distance more than `2R` from `Gamma_tau` when the arcs are disjoint, and a vertex outside both arcs has distance more than `2R` from both walls. Suppose")
rep("""For `v` in the columns `I_sigma`, `g(v)` depends up to `O(L^{-6})` only on `Gamma_sigma` and on `s0` near `v`, and the same holds for `tau`.""",
"""For `v` in the columns `I_sigma`, the clusters of diameter less than `R` through `v` stay at distance more than `R` from `Gamma_tau`. So `g(v)` depends up to `O(L^{-6})` only on `Gamma_sigma` and on `s0` within distance `R` of `v`. On these sites `s0` is determined by `Gamma_sigma` and by the two signs on `G_1` and `G_2`, since `Gamma_tau` does not come near. The same holds with `sigma` and `tau` exchanged.""")
rep("So `s0` does not change in the columns `I_sigma`, it is translated in the columns `I_tau`,","So `s0` does not change within distance `R` of the columns `I_sigma`, it is translated within distance `R` of the columns `I_tau`,")
rep("`w(Gamma_sigma) + w(Gamma_tau) + 4R + 4`","`w(Gamma_sigma) + w(Gamma_tau) + 8R + 4`")
# item 4
rep("""Choose `eta_q` in `W` with `T_p eta_q^* T_p^{-1} = e^{-eps(q)} eta_q^*`, normalized to canonical anticommutation relations (invariance of the anticommutator forces the other anticommutators to vanish, and equal eigenvalues are orthogonalized).""",
"""*Modes.* Let `a(k) = L^{-1/2} sum_x e^{-ikx} a_x` and `b(k)` likewise, so `a(k)^* = a(-k)`. For `q in Q_p` put `k = q + pi` and let `eta_q^*` be the vector in the block `span(a(k), b(k))` with `T_p eta_q^* T_p^{-1} = e^{-eps(q)} eta_q^*`. It is unique up to a factor, because the block has the two different eigenvalues `e^{eps}` and `e^{-eps}`. Its adjoint `eta_q` lies in the block `-k` and has the eigenvalue `e^{+eps(q)}`. Normalize by `{eta_q, eta_q^*} = 1`. For `q != q'` the vectors `eta_q^*, eta_{q'}^*` lie in different blocks, so they are orthogonal for the inner product, which means `{eta_q, eta_{q'}^*} = 0`. Conjugation by `T_p` preserves anticommutators and multiplies `{eta_q^*, eta_{q'}^*}` by `e^{-eps(q)-eps(q')} != 1`, so these anticommutators vanish. Hence the `eta_q` are `L` canonical fermion modes that span `W` together with their adjoints.""")
rep("""For instance `U a_x a_L U^{-1} = Z_{x+1} (prod_{y>x} X_y) Z_1 = -P a_{x+1} a_1`. The band vectors are related by `eta_{q'}^* eta_q`, which changes the momentum by `q' - q` (up to one common sign, removed by relabelling `q -> -q`, which preserves `eps` and `Q_p`). So the momentum of label `q` is `q + phi_p`.""",
"""For instance `U a_x a_L U^{-1} = Z_{x+1} (prod_{y>x} X_y) Z_1 = -P a_{x+1} a_1`. The twisted shift `c_x -> c_{x+1}` is a linear map of `W` and multiplies `a(k)` and `b(k)` by `e^{ik}`. So it multiplies `eta_{q'}^*` by `e^{i(q'+pi)}` and `eta_q` by `e^{-i(q+pi)}`. Therefore, on `P = p`,

`U eta_{q'}^* eta_q U^{-1} = e^{i(q'-q)} eta_{q'}^* eta_q`.

Let `|q>` be the band vector in which only the mode `q` is occupied. Then `|q'>` is a multiple of `eta_{q'}^* eta_q |q>`. If `U|q> = e^{i mu}|q>`, then `U|q'> = e^{i(mu + q' - q)}|q'>`. So there is one number `phi_p` for each sector such that the momentum of label `q` is `q + phi_p` for all `q in Q_p`, with the same sign of `q` in both sectors.""")
# item 6/7
rep("No explicit threshold is computed. For all odd `L >= 17` the statement holds with some finite constant.",
"No explicit threshold is computed, and 3500 is not claimed as a bound for all odd `L >= 17`. For all these sizes the statement holds with some finite constant that is not evaluated.\n- At bond cost 10 a wall has a horizontal step with a rate of order `e^{-10}` per row. So the walls are practically straight up to sizes `L` of order `e^10`, and the wandering that Sections 6 and 7 control matters only for larger `L`. Numerical values at small `L` test the straight-wall regime only.\n- Sections 3 to 9 are a proof on paper. The program checks constants, identities and finite instances, not the limit.")
open(p,'w').write(s)

# checker wording
v='out/verify.py'; t=open(v).read()
a='"constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)"'; assert t.count(a)==1
a='"one copy: constants of the expansion, wall position, two speeds, shift average (Sections 4-8)"'; assert t.count(a)==1
t=t.replace(a,'"one copy: constants of the expansion, wall position, two speeds, finite instances of the shift average (Sections 4-8, the bound itself is proved on paper)"')
open(v,'w').write(t)

# README
f='out/README.md'; r=open(f).read()
def rr(a,b):
    global r
    assert r.count(a)==1,a[:50]; r=r.replace(a,b)
rr("# PC-90901: a translation-invariant local bath with entropy production O(1/n^2)","# PC-90901: full answer to the main task (a translation-invariant local bath with entropy production O(1/n^2)), special case k = 1 open")
rr("**Answer: yes.** With","**Main task: yes.** The special case k = 1, which the statement lists as also open, is not addressed. With")
rr("one fixed diagonal nearest-neighbour term h (norm at most 856)","one fixed diagonal nearest-neighbour term h (norm at most 856, this is the constant J of the problem)")
rr("and C = 3500 works for all large m.","and C = 3500 works for all sufficiently large m. It is not claimed for all m.")
rr("with bond cost 10.","with bond cost 10 (called J in the proof).")
rr("They are an illustration and not part of the proof.","They are an illustration and not part of the proof. At bond cost 10 walls bend only at sizes L of order e^10 and beyond, so these values test the straight-wall regime only.")
open(f,'w').write(r)

# summary.json
f='out/summary.json'; d=json.load(open(f))
d['claim']="partial result"
d['title']="Main task settled (yes): a fixed 2D local bath has Sigma <= C/n^2, special case k = 1 open"
d['open_part']="Full answer to the main task: one fixed translation-invariant local term gives Sigma_n <= C/n^2 with q_n <= (1/2) n^-3 along an infinite sequence of tori. The special case k = 1, listed in the statement as also open, is not addressed."
d['result']=d['result'].replace("The question has an affirmative answer. Take","The main task has an affirmative answer. The special case k = 1 stays open. Take").replace("norm at most 856,","norm at most 856 (the J of the problem),").replace("and C = 3500 works for all sufficiently large m. By","and C = 3500 works for all sufficiently large m (not claimed for all m). By").replace("With the max-cooling permutation, q_n","With the max-cooling permutation q_n")
d['checker_note']="The limit theorem is proved on paper in proof.md. The program verify.py checks the exact bath data, the rank formula, the transfer matrix spectrum for L = 3, 5, 7, constants and finite instances, and an exact rational bound for the constant given the limit theorem, with negative controls."
d['notes'][0:0]=["Claim type: full answer to the main task, special case k = 1 open. It is labelled a partial result because k = 1 is a listed part of the statement."]
d['notes']=[x.replace("They illustrate the limit and are not part of the proof.","They illustrate the limit and are not part of the proof. At bond cost 10 the walls bend only at sizes L of order e^10 and beyond.").replace("Stays open: k = 1, the","Stays open: k = 1 (one qubit per site), the") for x in d['notes']]
assert len(d['title'])<=110 and ';' not in json.dumps(d)
json.dump(d,open(f,'w'),indent=1)
import re
print(len(d['title']), len(re.findall(r'\. (?=[A-Z])',d['result']))+1,'sentences'); print(d['result'])
E
python3 -I src_tmp/fix5.py && diff src_tmp/proof_before_review.md out/proof.md | grep -c '^>'
cd out; (OMP_NUM_THREADS=1 timeout 115 python3 -I verify.py > check_output.txt 2>&1; echo exit $?); grep "CLAIM\|XX" check_output.txt; grep -n ";" *.md check_output.txt | head -4; grep -n "4R\|enlarged\|distance .R" proof.md | cut -c1-200
````

### TOOL RESULT  2026-12-26T07:11:37

````
90 9 sentences
The main task has an affirmative answer. The special case k = 1 stays open. Take D = 2, r = 1, beta = 1, k = 64 and one explicit diagonal nearest-neighbour term h with norm at most 856 (the J of the problem), on the L x L torus with L odd, so n = 64 L^2. Each site carries 20 copies of two Ising spins and one ancilla qubit, and 4 free qubits. Each Ising layer is antiferromagnetic along x, so on an odd torus it must hold one domain wall along y. The ancilla has the same partition function but a different mean energy for the two signs of the spin product, so the bath energy is linear in the relative wall position, which is uniform. With the max-cooling permutation q_n <= (1/2) n^-3 holds for every odd L >= 17, and limsup n^2 Sigma_n <= C* < 3500. Hence Sigma_n <= C/n^2 along L_m = 2m + 15 with a finite constant C, and C = 3500 works for all sufficiently large m (not claimed for all m). By the Reeb-Wolf lower bound the order 1/n^2 is optimal.
16
exit 0
CLAIM 1: PASS  bath data: exact coexistence, norm bound, q_n <= (1/2) n^-3 for odd L >= 17
CLAIM 2: PASS  protocol: rank formula for Sigma_n and value of q_n (Lemmas 2.1, 2.2)
CLAIM 3: PASS  one layer: forced wall on odd tori, exact band of the transfer matrix (Lemmas 4.1, 6.1)
CLAIM 4: PASS  one copy: constants of the expansion, wall position, two speeds, finite instances of the shift average (Sections 4-8, the bound itself is proved on paper)
CLAIM 5: PASS  constant: limsup n^2 Sigma_n <= C* < 3500 (Lemma 9.2, given Propositions 3.4 and 9.1)
ALL CLAIMS PASS
266:*Shifting one wall.* Let `R = ceil(3 ln L)`. Let `I_sigma, I_tau` be the arcs of columns covered by the walls, enlarged by `2R` on both sides. So a vertex in the columns `I_sigma` has distance mor
268:Now replace the layer `tau` by its translate by `2 e1`. This preserves the weights and the event `Good`. Assume that the arcs are disjoint before and after the shift. Away from the wall, `tau_Gamm
297:*Pointwise limit.* Fix `t` and let `theta = t/n = O(L^{-2})`. The free qubits have total energy variance `O(L^2)`, so after centering their characteristic function at `theta` tends to 1. The same
````

## ASSISTANT  2026-12-26T07:11:42

Checks pass. The result text has nine sentences and the limit is eight, so I'll merge two, then log the revision and do the last consistency pass.

### TOOL CALL Bash  2026-12-26T07:11:48

````
command:
cd /WORK; python3 -I - <<'E'
import json,re
f='out/summary.json'; d=json.load(open(f))
a="The main task has an affirmative answer. The special case k = 1 stays open. Take"
assert a in d['result']
d['result']=d['result'].replace(a,"The main task has an affirmative answer, and the special case k = 1 stays open. Take")
n=len(re.findall(r'\. (?=[A-Z])',d['result']))+1; assert n<=8 and ';' not in json.dumps(d); print(n,d['claim'],'|',d['title'])
json.dump(d,open(f,'w'),indent=1)
E
cat >> out/log.md <<E
- $(date -u) Revision after a review report. No fatal problem was reported. Changes:
  - Claim type changed from "full solution" to "partial result", worded as full answer to the main task with the special case k = 1 open. This replaces the verdict wording of the earlier entry.
  - Section 7: the visit times are now those of the lifted walk at the exact heights y_k. The earlier wording allowed a height error by a multiple of L.
  - Section 8: the arcs around the walls are enlarged by 2R instead of R, and the count of excluded shifts is adjusted. The bound (8.1) does not change.
  - Section 6: the fermion modes and the momentum labels are written out block by block. No sign choice is left.
  - Notation: J is the bond cost 10, the norm bound of the problem is 856.
  - Scope: 3500 is a bound for large m only, small-size numerics test the straight-wall regime, and the limit theorem is proved on paper only. These points are now stated in the proof, the README and the result file.
- $(date -u) Checker rerun after the revision: all five claims pass. Public issue search: only the partial result #8553, nothing new.
E
echo "
Revision after notes_review.md done $(date -u): claim now 'partial result' (main task settled, k=1 open), Sections 6,7,8 repaired, checker rerun ok." >> notes.md
rm -rf out/__pycache__; tail -1 out/check_output.txt; grep -rn ";" out/README.md out/log.md out/proof.md out/sources.md out/summary.json | head -3; grep -rnE "notes_plan\.md|notes_statement\.md|notes_literature\.md|notes_review\.md|[setup file]|list_issues\.py|full solution" out | cut -c1-160; grep -n "Choose one visit\|common sign\|4R + 4" out/proof.md; head -12 out/README.md | cut -c1-260
````

### TOOL RESULT  2026-12-26T07:11:48

````
8 partial result | Main task settled (yes): a fixed 2D local bath has Sigma <= C/n^2, special case k = 1 open
ALL CLAIMS PASS
out/log.md:19:- Sat Dec 26 06:57:43 UTC 2026 Last look at the public issues and the review thread: nothing new. Verdict: candidate, full solution.
out/log.md:21:  - Claim type changed from "full solution" to "partial result", worded as full answer to the main task with the special case k = 1 open. This rep
# PC-90901: full answer to the main task (a translation-invariant local bath with entropy production O(1/n^2)), special case k = 1 open

**Main task: yes.** The special case k = 1, which the statement lists as also open, is not addressed. With D = 2, r = 1, k = 64 qubits per site, beta = 1 and one fixed diagonal nearest-neighbour term h (norm at most 856, this is the constant J of the problem),

- q_n <= (1/2) n^-3 for every odd L >= 17 (in fact exponentially small in L^2),
- limsup n^2 Sigma_n <= C* < 3500.

So Sigma_n <= C/n^2 along L_m = 2m + 15 with a finite constant C, and C = 3500 works for all sufficiently large m. It is not claimed for all m. By Reeb and Wolf the order 1/n^2 is optimal.

**Bath.** Each site has 20 copies of (two Ising spins, one ancilla) and 4 free qubits with gaps 1, 2^(1/4), 2^(1/2), 2^(3/4). Each Ising layer is antiferromagnetic along x and ferromagnetic along y, with bond cost 10 (called J in the proof). On an odd torus ea

## Claims
````

## ASSISTANT  2026-12-26T07:11:50

Done.
