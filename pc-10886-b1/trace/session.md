# Redacted AI trajectory

Claude Code session on Physics Commons problem PC-10886. Model: claude-opus-5-6. All times are UTC. The record covers 2026-12-31T08:45:42 to 2026-12-31T09:34:17.

Removed: emails, tokens, session links, local paths (replaced by /WORK and similar), system reminders, harness messages (tool loading, background-task notices), model reasoning blocks and the summaries the harness writes when a long conversation is compacted. Some tool outputs are replaced by a note. Long tool outputs are cut to 4000 characters. Failed attempts are kept.

The result was produced by several sessions. This log shows the main session, which wrote the proof and the checker and made the corrections after the review. Three other kinds of session are not included: the preparation (a plan with a possible route and a problem summary), the literature search, and the independent review. Their notes appear below where the main session read them (notes_plan.md, notes_statement.md, notes_literature.md, notes_plan_review.md, notes_review.md).

Also removed: the instruction texts, the setup files of the project, setup lines (such as go or no-go decisions and estimated odds), the plan's section on alternative targets, and remarks on grades. Names of internal scripts, files and folders are replaced by neutral ones, so some names differ from the originals. Nothing else in the record was edited. Small text edits made to the public files after this session are not shown.

Numbers from PC-8100000 on are working numbers for single blocks of a collection. They have no public number of their own.

## USER  2026-12-31T08:45:42

[Instruction text removed. It starts the work on PC-10886 with the standing instructions of this project (work order, file formats, rules).]

### TOOL CALL Bash  2026-12-31T08:45:45

````
command:
cd /WORK/PC-8200016; date -u; ls -la . input out 2>/dev/null; wc *.md; cat notes_plan.md | cut -c1-1500 | head -80; python3 -I /TOOLS/list_issues.py PC-8200016 | head -40

description:
List folder, read the plan, and check public issues
````

### TOOL RESULT  2026-12-31T08:45:46

````
Thu Dec 31 08:45:45 UTC 2026
.:
total 144
drwxrwxr-x    6 user user  4096 Dec 31 08:45 .
drwxrwxr-x 1769 user user 69632 Dec 31 08:45 ..
-rw-rw-r--    1 user user  9125 Dec 31 08:43 notes_statement.md
drwxrwxr-x    2 user user  4096 Dec 31 08:43 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:43 input
drwxrwxr-x    2 user user  4096 Dec 31 08:43 out
-rw-rw-r--    1 user user 12681 Dec 31 08:43 notes_plan.md
-rw-rw-r--    1 user user  3195 Dec 31 08:43 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 08:43 probe

input:
total 24
drwxrwxr-x 2 user user 4096 Dec 31 08:43 .
drwxrwxr-x 6 user user 4096 Dec 31 08:45 ..
-rw-rw-r-- 1 user user    2 Dec 31 08:43 accepted_results.json
-rw-rw-r-- 1 user user  801 Dec 31 08:43 problem.json
-rw-rw-r-- 1 user user  355 Dec 31 08:43 related_index.md
-rw-rw-r-- 1 user user 3746 Dec 31 08:43 related_issues.json

out:
total 8
drwxrwxr-x 2 user user 4096 Dec 31 08:43 .
drwxrwxr-x 6 user user 4096 Dec 31 08:45 ..
   67  1689  9125 notes_statement.md
  113  2231 12681 notes_plan.md
   32   539  3195 notes_literature.md
  374  6987 40279 total
[setup line removed]

> **What this session has to deliver.** The problem is one block of a large collection. The block as a whole is too big for one session, and accepted results on it are partial results.
> So for this session "the whole question" in the instructions means the MAIN TARGET below, complete and as stated. The right claim is "partial result" (or "improvement of the published
> record" for a certified number the block asks for), with the open rest of the block named plainly. If the main target is established, the verdict is [setup value]. If only the fallback is reached,
> say so and give [setup value] only when it is strictly new and more than a sharper constant. An independent review of this plan by another model is running at the same time. Its report
> will appear in this folder as `notes_plan_review.md`, about 30 to 60 minutes after your start. Look for it every 15 minutes, read it as soon as it is there, follow its advice, and answer its most serious objection in the deliverables. Do not finish before it is there, unless 100 minutes have passed.
> For the public issue search use the parent number PC-10886 and look for B1 in the titles. Several people post on this collection every day.
> [setup lines removed]
[... 6688 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:45:46

````
command:
cd /WORK/PC-8200016; cat notes_statement.md | cut -c1-2500 | head -120; echo ------; cat notes_literature.md | cut -c1-1500 | head -70

description:
Read the brief and prior-work notes
````

### TOOL RESULT  2026-12-31T08:45:46

````
# Brief for the worker

## 1. Definitions
- Ising: weight exp(sum_{ij} K_ij s_i s_j), each unoriented edge once, K symmetric with zero diagonal. On Z^d all K = beta. G(x) = <s_0 s_x>, chi = sum G, H(n) = sum over the plane at height n of G, q(n) = H(n)/H(0), a = exp(-1/xi) = lim H(n)^(1/n).
- For f >= 0 put Y = sum f_j s_j, h_j = <s_j Y>, J = -U4(Y,Y,Y,Y)/2 = (3<Y^2>^2 - <Y^4>)/2, and s'_j = f_j h_j + (1/2) sum_i K_ij Cov(s_i s_j, Y^2). All s'_j >= 0 (Griffiths). The sum over ALL sites is sum_j s'_j = <Y^2> + sum_edges K_e d<Y^2>/dK_e.
- u4 = (1/V) U4(M,M,M,M), M the total spin.
- phi^4: weight exp(-sum(lambda phi^4/24 + r phi^2/2) + sum_edges phi_x phi_y). With kinetic term (1/2)(phi_x-phi_y)^2 the mass is r - 2d. r_c = inf{r : chi < infinity}.

## 2. Lemma 1 (K): sum_j s'_j^3/h_j^2 <= J at zero field
Counting measure, Z_F(a) = sum exp(energy + a.s). D = F-j, t = a_j, b = a|_D, k = K_j.
Operator: D_j H = d_j H_F(a) - 2e^{2t} H_D(b+k) + 2e^{-2t} H_D(b-k).
**Induction.** Let H_F be odd in a, H_empty = 0, and D_j H >= 0 on all induced subgraphs and all real fields. Claim P(F): E H_F(X + sum eps_l P_l) >= 0 for X, P_l >= 0 and independent signs with mean >= 0. Claim Q(F): E d_j H_F(X + sum eps_l P_l) >= 0 for fair signs.
- Q(F) from P(F-j): put a = X + sum eps_l P_l. Oddness gives -H_D(b-k) = H_D(k-b). So E d_j H_F >= 4 E[e^{2 delta a_j} H_D(k + delta b)] with a fair sign delta. The signs eps'_l = delta eps_l and delta are independent and fair, and delta a = delta X + sum eps'_l P_l. The factor exp(2 delta X_j + 2 sum eps'_l P_{l,j}) is a product tilt to plus. Apply P(F-j) with the deterministic part k >= 0.
- P(F) from Q(F): for fair signs the value at X=0 is 0 by oddness, then integrate along sX. A biased sign is a mixture of plus (absorb P_l in X) and a fair sign.
**Choice.** For numbers v_z >= 0: C_z = Z^2 Cov(s_z,Y), B_z = a_z C_z + (1/2) sum_w K_zw d_w C_z,
H = -(1/2) Z^2 U3(Y,Y,Y) - 3 sum v_z^2 B_z + 2 Z^2 <sum v_z^3 s_z>.
**Identities** (q = Cov(s_j,Y) >= 0, m_j the mean):
- Z^-2 D_j(-Z^2 U3/2) = q^3/(1-m_j^2)
- D_j B_z = 1{z=j} C_z
- Z^-2 D_j(Z^2 <sum v^3 s>) = v_j^3 (1+m_j^2)
Proof: split Z into w_+- = e^{+-t} Z_D(b+-k), p = w_+/Z. Then Z^2 p(1-p) = w_+w_- does not depend on t, and p' = 2p(1-p). The third cumulant is the average of the conditional ones plus 3p(1-p)d1 d2 + p(1-p)(1-2p)d1^3, with d1, d2 the differences of conditional mean and variance, and q = 2p(1-p)d1. C_z is w_+^2 and w_-^2 times conditional covariances plus a term constant in t. The shift +-K_zj of a_z on D comes from the term K_zj d_j/2. For z=j, C_j does not depend on t.
So Z^-2 D_j H >= q^3 - 3v_j^2 q + 2v_j^3 = (q-v_j)^2(q+2v_j) >= 0.
**End.** sum_j f_j d_j H(0) >= 0, divided by Z^2, reads J >= sum_z (3 v_z^2 s'_z - 2 v_z^3 h_z). It uses d_w d_f(Z^2 Cov(s_z,Y)) = Z^2 Cov(s_w s_z, Y^2) at 0. Take v_z = s'_z/h_z.
**Use:** by Hoelder sum_j s'_j <= J^{1/3} (sum_j h_j)^{2/3}.

## 3. Lemma 2 (F): 2 (h m_h + K m_K)^3 <= -m^2 m_hh
Torus, f = 1, v constant. P(F) itself at a = h.1 gives H >= 0, that is -m_hh/2 - 3v^2 (h m_h + K m_K) + 2v^3 m >= 0 per site. It uses (1/V) sum_z B_z/Z^2 = h m_h + K m_K. Take v = (h m_h + K m_K)/m.

## 4. Theorem I.B
M(K) = average of m(K,h) over h in [h0,2h0]. Jensen and Lemma 2 give (K M')^3 <= (1/2) avg(-m^2 m_hh) <= (1/2)(2m(h0))^2 m_h(h0)/h0 <= 2 m(h0)^3/h0^2 by GHS concavity. M >= m(h0). So K M' <= 2^{1/3} h0^{-2/3} M. Integrate from beta to beta+t, take h0 = (t/beta)^{3/2}, use log(1+x) <= x, M(beta) <= m(beta,2h0), M(beta+t) >= m_+(beta+t).

## 5. phi^4 (II.0) by Griffiths-Simon
Each phi_x = c S_x, S_x a sum of N spins, c = kappa N^{-3/4}, inner coupling K = (1 - b N^{-1/2})/N. The block weight tends to exp(-b phi^2/(2 kappa^2) - phi^4/(12 kappa^4)). So r = b/kappa^2 and lambda = 2/kappa^4.
In a block: s'_j = N^{-1/2} D_x/kappa^2 (1+o(1)), D_x = Cov(phi_x^2,Y^2)/2 = -d<Y^2>/dr_x. The parts f_j h_j and the edges between blocks are O(1/N) per spin, so they vanish against it. h_j = N^{-1/4} <phi_x Y>/kappa.
Block sum: N (s
[... 8326 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:45:49

````
command:
cd /WORK/PC-8200016; date -u; sed -n '80,113p' notes_plan.md | cut -c1-1800; cat input/problem.json | cut -c1-900; cat input/related_index.md; ls -la probe dl; cat setup_record.json; ls notes_plan_review.md first 2>/dev/null

description:
Read the rest of the plan and the problem input
````

### TOOL RESULT  2026-12-31T08:45:49

````
Exit code 2
Thu Dec 31 08:45:49 UTC 2026

All logs are in runs/.
- work/ising_id.py: deletion identities, residual at most 1.4e-8 (60 random signed-field cases, 5 sites). Prediction lemma, largest ratio 0.728 on up to 3000 random 8-site graphs (allowed 1).
- work/cyl.py: infinite cylinders (8-ring, 10-ring, 3x3 torus). -u4 over its lower bound is at least 1.0026 (allowed >= 1). q(2n)/q(n)^2 is at most 1.0142 (allowed 2).
- work/phi4b.py, n = 2 and 3 sites: more than 24000 resolved cases, largest ratio 0.9991.
- work/phi4_n4.py, 4 sites: 290 cases, largest ratio 0.9996.
- work/ring.py, phi^4 rings of 3 to 12 sites by exact series: 9275 cases, largest ratio 0.9991.
- work/claimA.py: d=2, X = log^3 chi (1+xi)^2 falls from 50.8 to 2.4 up to beta = 0.34. It was not computed closer to beta_c. (I.B) holds on an 8-ring cylinder. The largest ratio 1.0000 there includes the trivial case of equal couplings, so this is a weak test.
- FALSE ALARM, recorded on purpose: runs/phi4.log shows ratios up to 13.9 at n = 3 and 4. They come from a grid that was too coarse. work/worst.py replays all nine reported ratios above 1 with the exact parameters at full resolution. All nine fall below 1 (runs/worst.log and runs/worst2.log). The case 13.9 becomes 0.9999978, and the case 4.49 becomes 0.9936. The six n = 3 cases were run on two grids and agree to 1e-7, the three n = 4 cases on one grid.

## Closest earlier results

- #10056 (needs changes): gamma + 3 nu >= 3 and nu > 3/5, d=3, only after existence of the exponents, which uses a large archive of critical-point input. New here: a pointwise inequality below beta_c with a constant, all d, no critical input, phi^4.
- Wang, hexagon 2612.07776 Theorem 9.1: the cubic inequality for Ising with a common field. New here: any length or exponent consequence for nu, and phi^4.
- #8921 (accepted): nu >= 0.5000000000025 and the critical isotherm.
- arXiv:2404.05700: eta <= 1/2 for Ising and phi^4 in d=3, nothing on nu there.
- arXiv:2510.17637: conjectures nu >= 1/(2-eta), no proof. This is about 0.51 in d=3 and weaker than 3/5.
- arXiv:2610.17797: claims the exact value nu = 2^(1/3)/2 = 0.62996. Only the abstract was read. It uses numerical exponent estimates as input. It is not a usable proof for us, but a checker may bring it up.
- Fernandez, Froehlich, Sokal, (14.70) to (14.80): weaker lower bounds on -u4, and conjectured better ones.
- Goel, hexagon 2612.09784, and Huang, hexagon 2612.01421: fourth-cumulant lower bounds at the critical point. They do not give nu.

[section on alternative targets removed]

## Risks (also rivals)

- [remark on other contributors removed]
- Credit: Wang, #10056 and Xu must be named in the first paragraph.
- Grade: a checker may call this a short argument that combines public results, which is a type that never got an A. Part II is the answer to that.
- The 3/10 rests on #8921, which is accepted but unrefereed. State it as a corollary.
- graded.json is empty in this folder, so the comparison with B results used only the instructions, a_examples.json and public posts.

DONE
{
 "no": 8200016,
 "id": "PC-8200016",
 "title": "B1: Existence of critical exponents",
 "type": "block of a collection",
 "field": "3D Ising",
 "status": "open",
 "parent": "PC-10886",
 "block": "B1",
 "statement": "track: t3b\n\ngoal: Show that η, ν and the magnetization exponent exist as limits in d = 3. Duminil-Copin, ICM 2022 survey.\n\nnocount: Numerical evidence; results for a different model (hierarchical, large N, ε-expansion) unless the block says so; statements that assume the conclusion, such as existence of the limit.\n\ncheck: Expert
[... 2062 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:45:51

````
command:
cd /WORK/PC-8200016; python3 -I /TOOLS/list_issues.py PC-10886 > /tmp/iss10886.txt 2>&1; wc /tmp/iss10886.txt; head -3 /tmp/iss10886.txt | cut -c1-300; grep -n -i -E "B1\b|ising|phi\^4|nu " /tmp/iss10886.txt | cut -c1-260 | tail -40

description:
Search public issues on the parent problem
````

### TOOL RESULT  2026-12-31T08:45:52

````
105  2667 20695 /tmp/iss10886.txt
#14658 by fykuang02, 2026-12-30T04:10:56Z, labels type:solution,no-checker,accepted
  [PC-10886] Solution: 3D Ising B4 — From separated bond insertions to a joint spin and energy field and two-sided pressure scaling
  Result: Conditional on the listed spin and bond results of Huang and Goel, the normalized spin and centered energy converge jointly as random distributions with all joint test moments and exponential moments. When the first even dimension satisfies $E<3/2$ the energy field is a non-Gaussian functi
2:  [PC-10886] Solution: 3D Ising B4 — From separated bond insertions to a joint spin and energy field and two-sided pressure scaling
6:  [PC-10886] Solution: 3D Ising block N6, related result: certified non-Gaussianity ratio, 0.682 < min Q < 0.68304 on the Ising box
10:  [PC-10886] Solution (3D Ising Track 2, Block N2): Certified (1/2, 5/4] -> (0.515, 0.5195) x (1.345, 1.43) enclosure (2.51x tighter than #8389, 9.49x vs #6652), 
14:  [PC-10886] Solution (ising-3d N3): independent Lambda=5,7 Arb-certified enclosure without spin-2 gap or stress tensor (156 tiles, 100% replayed, partial result)
15:  Result: Assuming only 3D unitarity `(A0)` and relevant-scalar uniqueness `(H0)` (a unique relevant $\mathbb{Z}_2$-odd scalar $\sigma$ and at most one non-identity relevant $\mathbb{Z}_2$-even scalar $\epsilon$, with **no spin-2 gap $\Delta_{T'} \ge 11/2$*
18:  [PC-10886] Solution (3D Ising Track 3, Block B1): existence of the critical exponents η, ν and β as regular-variation limits for the nearest-neighbour Ising mod
19:  Result: For the nearest-neighbour Ising model on Z³ there exist 1.029 < p < 1.4999979 and p < Y ≤ 2 − p/3 such that the critical two-point function is regularly varying at infinity with index −p uniformly in direction (so η = p − 1 ∈ (0.029, 0
22:  [PC-10886] Solution (3D Ising Track 2, Blocks N3, N4, N5, N6): certified mixed-correlator island without a spin-2 gap, width 3.9×10⁻⁶ in Δσ, and two-sided bound
26:  [PC-10886] Solution: 3D Ising block N5, certified island (0.51811, 0.51820) x (1.41205, 1.41315) (width 9e-5 < 10^-4) on [1/2, 1081/2000], Z_2, one odd and at m
30:  [PC-10886] Solution: 3D Ising block N6, certified signed lambda_sse, r, lambda_eee bounds on [1/2, 1081/2000] (Delta_sigma width < 10^-4), Z_2, one relevant odd
34:  [PC-10886] Solution: Explicit anomalous-decay exponent 10^-11 for 3D Ising (block P4)
35:  Result: For the isotropic nearest-neighbour Ising ferromagnet on `Z^3` (unordered edges, zero-field free-boundary state `mu_beta`) with `eta_0 = 10^(-11)` and no CFT, scaling-limit, exponent-existence, or unrefereed-preprint premises, we prove `1/6 <= bet
38:  [PC-10886] Solution: 3D Ising block N5, certified island (0.5179, 0.5186) x (1.409, 1.4155) (Delta_sigma width 0.0007 < 10^-3) on [1/2, 1081/2000] under Z_2 and
42:  [PC-90691] Solution: 3D Ising block B5, pure-lattice decay bounds for doubly reflection-odd probes and conditional parity-odd scalar exclusion
43:  Result: Using a `tau`-filtered `Z_2^2` signed Hadamard `H_4` folding (zero unrefereed-preprint premises; ADCS15 as sole external statistical-mechanics premise), we prove two sets of results for zero-field nearest-neighbor Ising on `Z^3`. First (pure-latti
46:  [PC-10886] Solution: 3D Ising block N4, certified mixed-correlator island (0.517, 0.522) x (1.395, 1.435) for Delta_sigma in [1/2, 1081/2000] under Z_2 and sing
50:  [PC-10886] Solution: 3D Ising block N6, conditional certified signed bounds on lambda_eee and tighter lambda_sse (no spin-2 gap on R_Reeh/R_6652/R_bench; Delta_
54:  [PC-10886] Solution: 3D Ising block N2, certified single-correlator enclosure for Delta_sigma in (1/2, 5/4] under N1 assumptions (Delta_{T'} >= 11/2)
58:  [PC-90693] Solution: 3D Ising block P3, explicit critical separation of both magnetic ratios without unrefereed preprint premises
59:  Result: For the nearest-neighbor unit-coupling ferromagnetic Ising model on Z^3 (each unordered bond counted once; free-b
[... 3069 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:45:53

````
command:
cd /tmp; UA="Mozilla/5.0 (compatible; generic-research-client)"; for q in '"critical exponent" AND Ising AND "lower bound"' 'Ising AND nu AND "3/5"' '"phi^4" AND "critical exponent" AND rigorous' 'Ising AND "correlation length" AND inequality' '"cubic inequality" AND Ising'; do echo "== $q"; curl -s -G -A "$UA" "https://zenodo.org/api/records" --data-urlencode "q=$q" --data-urlencode "sort=mostrecent" --data-urlencode "size=12" | python3 -I -c "
import sys,json
try:
  d=json.load(sys.stdin)
  for h in d['hits']['hits']: print(h['id'],h['metadata'].get('publication_date'),h['metadata']['title'][:130])
except Exception as e: print('ERR',e)"; done

description:
Search Zenodo for the exact claim
````

### TOOL CALL WebSearch  2026-12-31T08:45:54

````
query:
rigorous lower bound correlation length exponent nu ≥ 3/5 three-dimensional Ising model phi^4 differential inequality fourth cumulant

mode:
standard
````

### TOOL RESULT  2026-12-31T08:47:04

````
== "critical exponent" AND Ising AND "lower bound"
15996066 2025-07-16 VFE Vibrational Field Equations Tier 8 by FatherTimeSDKP
25826672 2026-12-31 Working Notes in Mathematics and Statistics
== Ising AND nu AND "3/5"
19189889 2026-03-23 TEMPORALITÉ ÉMERGENTE DANS LES RÉSEAUX DYNAMIQUES NON-ÉQUILIBRE
19189659 2026-03-23 Temporalité émergente comme contrainte d'auto-cohérence dans les réseaux corrélationnels locaux
15996066 2025-07-16 VFE Vibrational Field Equations Tier 8 by FatherTimeSDKP
8379840 2023-09-26 ESPnet2 pretrained model, Pavel Denisov/catslu_asr_train_asr_conformer_xlsr_mbart_w15k_lr3e-5_nospecaug_init_attce-7kh-ave_lr5e-5_
8379925 2023-09-26 ESPnet2 pretrained model, Pavel Denisov/portmedia_dom_asr_train_asr_conformer_xlsr_mbart_w15k_lr3e-5_nospecaug_init_1k_lr5e-5_attc
8379958 2023-09-26 ESPnet2 pretrained model, Pavel Denisov/portmedia_lang_asr_train_asr_conformer_xlsr_mbart_w25k_lr2e-5_nospecaug_init_attcela_train
8379983 2023-09-26 ESPnet2 pretrained model, Pavel Denisov/portmedia_lang_asr_train_asr_conformer_xlsr_mbart_w25k_lr2e-5_nospecaug_init_attce_train_7
8379990 2023-09-26 ESPnet2 pretrained model, Pavel Denisov/media_asr_train_asr_conformer_xlsr_mbart_w25k_lr4e-5_nospecaug_init_attcela_init_7k-ave_lr
8380194 2023-09-26 ESPnet2 pretrained model, Pavel Denisov/slue-voxpopuli_asr_train_asr_conformer_xlsr_mbart_w40k_lr5e-5_nospecaug_init_attcela_train
8380248 2023-09-26 ESPnet2 pretrained model, Pavel Denisov/slurp_entity_asr_train_asr_conformer_d1024_h8_xlsr_mbart-ft_lr00005_espnet_nospecaug_init_
7377716 2022-11-29 ESPnet2 pretrained model, Pavel Denisov/slurp_entity_asr_train_asr_branchformer_xlsr_mbart_raw_en_hugging_face_facebook-mbart-larg
7377091 2022-11-29 ESPnet2 pretrained model, Pavel Denisov/slue-voxpopuli_asr_train_asr_branchformer_wavlm_mbart_raw_en_hugging_face_facebook-mbart-l
== "phi^4" AND "critical exponent" AND rigorous
== Ising AND "correlation length" AND inequality
25707196 2026-12-28 Dirichlet mass shifts for free Ising films and tubes
25690509 2026-12-27 Propagation and the longitudinal mass in weakly coupled Ising planes
25594436 2026-12-24 A half-weight bound for the zero-momentum mass in the disordered Ising model
25546162 2026-12-22 Thermal Critical Exponents and Hyperscaling Proved for 3D Ising Magnets
25190341 2026-12-14 Strict power decay of critical Ising correlations in three dimensions
25145609 2026-12-13 Polynomial one-arm decay, slab and truncation shifts, and correlation length for long-range and non-planar percolation
15996066 2025-07-16 VFE Vibrational Field Equations Tier 8 by FatherTimeSDKP
25556016 2026-12-22 Half-space predictions and an explicit bound on the transfer matrix gap by the heat-bath gap in lattice gauge theory
25517958 2026-12-22 Block-variance stability, hyperscaling-type and correlation-loss inequalities for the near-critical three-dimensional Ising model
25213678 2026-12-14 A uniform Lee–Yang gap in arbitrary real fields
20777030 2026-06-20 Logarithmic Bond Dimension Scaling in 2D PEPS Contraction via Successive Randomized Compression
18849705 2026-03-03 The Geometric Practice in Critical Phenomena
== "cubic inequality" AND Ising
Shell cwd was reset to /WORK/PC-8200016
````

### TOOL RESULT  2026-12-31T08:47:11

````
Web search results for query: "rigorous lower bound correlation length exponent nu ≥ 3/5 three-dimensional Ising model phi^4 differential inequality fourth cumulant"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2404.05700.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2404.05700v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2404.05700v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.05700v2"},{"title":"A New Rigorous Inequality for Critical Exponents in the Ising Model","url":"https://inspirehep.net/literature/100863"},{"title":"Mathematics > Probability","url":"https://arxiv.org/abs/2404.05700"},{"title":"A Monte Carlo study of leading order scaling corrections of phi^4 theory on a three dimensional lattice","url":"https://arxiv.org/pdf/hep-lat/9902026"},{"title":"Universal scaling behavior of non-equilibrium phase transitions","url":"https://arxiv.org/pdf/cond-mat/0501259"},{"title":"Critical Binder cumulant and universality: Fortuin-Kasteleyn clusters and order-parameter fluctuations","url":"https://arxiv.org/pdf/1310.4911"},{"title":"New lower bounds for the (near) critical Ising and $\\varphi^4$ models' two-point functions","url":"https://arxiv.org/pdf/2404.05700"}]

The search didn't turn up a rigorous proof of ν ≥ 3/5 for the 3D Ising model, or a differential inequality built on the fourth cumulant. The closest results are these:

- **Duminil-Copin and Panis (2024)** prove a bound on η, not ν. For d = 3 they establish η ≤ 1/2 if the critical exponent η exists. Their paper on the Ising and φ⁴ two-point functions is at arXiv:2404.05700. They also treat ν for d ≥ 4, where η = 0 and ν = 1/2.
- **A 1975 inequality** (Phys. Rev. B 14, 1976) is the most relevant match I found. It defines the correlation length through a φ-th moment of the magnetization correlation and gives a rigorous inequality for the Ising model in d dimensions, φν(φ) > 2Δ4−γ(φ>d). This bounds ν through other exponents rather than giving a fixed 3/5 value. I could not confirm from the snippet whether it yields ν ≥ 3/5 in d = 3, or whether it uses a fourth-cumulant differential inequality.
- **Numerical values** are far from any rigorous bound. One Monte Carlo study of the φ⁴ model on a 3D lattice reports ν = 0.6296(3)[4], which sits above 3/5.

For the specific 3/5 bound and the fourth-cumulant argument, I would check the 1975 paper's full text or later rigorous work on critical exponent inequalities. My search didn't reach either.


````

### TOOL CALL Bash  2026-12-31T08:47:19

````
command:
mkdir -p /WORK/PC-8200016/{runs,work}; cd /WORK/PC-8200016/work; cat > zen.py <<'E'
import sys,json,urllib.request,urllib.parse,re
from concurrent.futures import ThreadPoolExecutor
UA={"User-Agent":"Mozilla/5.0 (compatible; generic-research-client)"}
def q(s):
    u="https://zenodo.org/api/records?"+urllib.parse.urlencode({"q":s,"sort":"mostrecent","size":15})
    try:
        d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25))
        return s,[(h['id'],h['metadata'].get('publication_date'),h['metadata']['title'][:120],h['metadata'].get('description','')) for h in d['hits']['hits']]
    except Exception as e: return s,[('ERR',str(e)[:80],'','')]
seen=set()
with ThreadPoolExecutor(4) as ex:
    for s,r in ex.map(q,sys.argv[1:]):
        print("==",s)
        for i,dt,t,de in r:
            if i in seen or (dt and dt<'2026-12-01' and i!='ERR'): continue
            seen.add(i); print(i,dt,t)
            if i==25826672: print('   ',re.sub('<[^>]+>','',de)[:1500])
E
timeout 60 python3 -I zen.py '"critical exponent" AND Ising AND "lower bound"' 'Ising AND "phi^4" AND inequality' 'Ising AND "fourth cumulant"' 'Ising AND "correlation length exponent"' 'Ising AND "thermal" AND "cubic"' 'Ising AND Goel' '"Griffiths-Simon"' 'Ising AND hyperscaling' 2>&1 | cut -c1-1600

description:
Run several Zenodo searches in parallel
````

### TOOL CALL Bash  2026-12-31T08:47:20

````
command:
cd /TOOLS; for a in "2604.99999" ; do :; done; (timeout 50 python3 -I read_paper.py 2107.09243 --grep "Corollary 1.3" | head -30 | cut -c1-600) & (timeout 50 python3 -I read_paper.py 2404.05700 --grep "infrared" | head -20 | cut -c1-300) & wait

description:
Look up two source papers in the local cache
````

### TOOL CALL WebSearch  2026-12-31T08:47:21

````
query:
Ising model lattice phi^4 "nu" ≥ 3/(d+2) lower bound correlation length exponent new correlation inequality 2026

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T08:47:22

````
query:
Simon Griffiths 1973 "(φ^4)_2 field theory as a classical Ising model" approximation convergence of moments block spin proof

mode:
standard
````

### TOOL RESULT  2026-12-31T08:47:34

````
== "critical exponent" AND Ising AND "lower bound"
25826672 2026-12-31 Working Notes in Mathematics and Statistics
    Working notes. This volume collects theorems with complete proofs, one topic to a chapter. Each chapter states its hypotheses in full and can be read on its own. If it uses a result of another chapter, it says so. On every infinite abelian group, Rényi entropy has diminishing returns under convolution exactly for orders from 1 to 2. For models with a simply transitive amenable group, and under integrability conditions, the best uniform gain in predictive risk over the Jeffreys prior is the decrease of a mean divergence between two posteriors when one observation is added; under further hypotheses, the sample size times this divergence tends to twice the bottom of the Laplace spectrum of the Fisher metric. For any fixed number, at least two, of independent one-step moves of a reversible Markov kernel from the data, the Monte Carlo ratio statistics are e-values for every positive statistic exactly when the kernel is a positive operator. For a normal mean with identity covariance, a nonzero continuous target of compact support for the second-order gain over the sample mean is attainable for all large sample sizes exactly when the associated Schrödinger operator is subcritical. In logistic regression with integer covariates of full rank, the maximum likelihood estimate exists exactly when the score equations have their full number of complex solutions, counted with multiplicity; this number counts chambers on a torus. In the Bradley–Terry model with a translation-invariant prior,
== Ising AND "phi^4" AND inequality
25629161 2026-12-25 The Standard Model from One Polynomial
== Ising AND "fourth cumulant"
25742084 2026-12-29 Plane Response Bounds for Periodic and Antiperiodic Free Energies
25708288 2026-12-28 An explicit lower bound for the anomalous dimension of the three-dimensional Ising spin
25604724 2026-12-24 Conditional lower bounds for the anomalous dimension of the three-dimensional Ising model
== Ising AND "correlation length exponent"
25190341 2026-12-14 Strict power decay of critical Ising correlations in three dimensions
== Ising AND "thermal" AND "cubic"
25752939 2026-12-29 Critical crossover and joint continuum limits for symmetric stable random fields in the three-dimensional Ising model
25742221 2026-12-29 Overlap fluctuations in a common disorder: a quenched white noise limit and a fourth moment criterion
25674155 2026-12-27 Critical fields of the three-dimensional Ising model with fixed sparse bond changes
25645706 2026-12-26 Planar Tests for Near-Critical Ising Interfaces and the Cost of Phase Switching
25546162 2026-12-22 Thermal Critical Exponents and Hyperscaling Proved for 3D Ising Magnets
25577433 2026-12-23 Cosmic Growth, the Lyman-Alpha Forest, and the Galaxy-to-Cluster Boundary in Drift Theory
25539744 2026-12-22 The Coherence Dissipation Law on the C60 Operator: What the Graph Forces, What It Forbids, and the Open-System Form That
25536031 2026-12-22 Macroscopic O(L) Topological Energy Barriers and Finite-Temperature Self-Correction on Four-Dimensional Z^4 and Native D
25274572 2026-12-16 Passive quantum memory with periodic Pauli checks: Bounded lifetime under scalar noise in two dimensions and a decidabil
== Ising AND Goel
25811843 2026-12-30 Continuous Phase Transition Proven for Classical XY and Heisenberg Magnets in 3D and Higher
25767368 2026-12-29 The 3D Ising Model Has One Scaling Limit Just Above the Curie Point, with a Mass Gap
25754161 2026-12-29 The Spatial Distribution of the Thermal Response and the First Loss of Critical Correlations in Anisotropic Ising Models
25736242 2026-12-29 Quenched ratio mixing for the continuum random-field Ising model in three dimensions
25709223 2026-12-28 Free walls and Lee–Yang zeros in the critical temperature window of the three-dimensional Ising model
25701083 2026-12-28 Any Random Magnetic Field Lowers the 3D Ising Critical Temperature
257
[... 1707 more characters cut ...]
````

### TOOL RESULT  2026-12-31T08:47:34

````
7: We study the nearest-neighbour Ising and $\varphi^4$ models on $\mathbb Z^d$ with $d\geq 3$ and obtain new lower bounds on their two-point functions at (and near) criticality. Together with the classical infrared bound, these bounds turn into up-to constant estimates when $d\geq 5$. When $d=4
   27: We study the nearest-neighbour Ising and $\varphi^{4}$ models on $\mathbb{Z}^{d}$ with $d\geq 3$ and obtain new lower bounds on their two-point functions at (and near) criticality. Together with the classical infrared bound, these bounds turn into up to constant estimates when $d\geq 5$. When
   70: Since these models are reflection positive (see [ FSS76 , FILS78 , Bis09 ] ), the infrared bound and the Messager--Miracle-Solé (MMS) inequalities 1 1
  132: With this definition at hand, the Simon–Lieb inequality together with the infrared bound ( 1.6 ) yield the following result 3 3
  235: To begin, the infrared bound ( 1.6 ) allows to obtain a more explicit formulation of Theorem 1.3 . It can be interpreted as the fact that $\eta=0$ when $d\geq 4$.
  248: Let $c_{1},N_{1}>0$ be given by Theorem 1.3 . Let $\beta\leq\beta_{c}$ and $N_{1}\leq n\leq L(\beta)$. Using the infrared bound ( 1.6 ) gives
  369: whose finiteness at criticality allows to establish that some critical exponents exist and take their mean-field values. The condition $B(\beta_{c})<\infty$ also implies triviality of the critical scaling limits of the model, see [ Pan23 , Theorem D.2] . The infrared bound yields that this co
  609: where in the last inequality we used the monotonicity of the two-point function in $\Lambda$. The proof follows readily from the infrared bound ( 1.6 ) and from taking the limit $\Lambda\nearrow\mathbb{Z}^{d}$.
 1047: To prove that, one can use a first moment method together with the infrared bound (see [ Pan23 , Corollary 6.12] ). However, this bound not being sharp in dimension $3$, it is not sufficient to close the argument in this setup. It is possible to solve this issue by noticing that for $\beta<\b
 1259: Infrared bounds, phase transitions and continuous symmetry breaking.
   91: ###### Corollary 1.3.
   99: Note that boundary conditions can also be regarded as external fields imposed on the interior spins. Therefore Corollary 1.3 implies that spin correlations is maximised under free boundary conditions (if $V=U\cup\partial U$ with $U\cap\partial U=\emptyset$ and boundary conditions are imposed on $\pa
  107: Theorem 1.1 and Corollary 1.3 in fact hold for general Ising models whose single spin measure, i.e., the a priori distribution of each $\sigma_{u}$, belongs to the so-called Griffiths-Simon class $($see [ G69 , SG73 ] or [ ADC21 , Section 2] $)$, where the single spin measure can be approximated by 
  110: Recently, Corollary 1.3 has been used by Bauerschmidt and Dagallier to prove log-Sobolev inequalities for the $\phi^{4}_{2}$ and $\phi^{4}_{3}$ models [ BD22b ] and the near-critical Ising models [ BD22a ] . Such an extension holds because ( 1.3 ) and ( 1.4 ) are preserved if each $\sigma_{x}$ there
[1]-  Done                    ( timeout 50 python3 -I read_paper.py 2107.09243 --grep "Corollary 1.3" | head -30 | cut -c1-600 )
[2]+  Done                    ( timeout 50 python3 -I read_paper.py 2404.05700 --grep "infrared" | head -20 | cut -c1-300 )
Shell cwd was reset to /WORK/PC-8200016
````

### TOOL RESULT  2026-12-31T08:47:39

````
Web search results for query: "Simon Griffiths 1973 "(φ^4)_2 field theory as a classical Ising model" approximation convergence of moments block spin proof"

Links: [{"title":"the ph4 2 field theory as a classical ising model 1pijj0a1yb","url":"https://typeset.io/pdf/the-ph4-2-field-theory-as-a-classical-ising-model-1pijj0a1yb.pdf"},{"title":"www.projecteuclid.org","url":"https://www.projecteuclid.org/euclid.cmp/1103859251"},{"title":"link.springer.com","url":"https://link.springer.com/doi/10.1007/BF01645626"},{"title":"The Ising model limit of $\\phi ^{4}$ lattice fields","url":"https://www.ams.org/journals/proc/1977-066-01/S0002-9939-1977-0469019-6"},{"title":"Towards a variational Jordan-Lee-Preskill quantum algorithm","url":"https://arxiv.org/pdf/2109.05547"},{"title":"Thermal quantum criticality of the Ising model in two spatial dimensions","url":"https://arxiv.org/pdf/2612.00151"},{"title":"S0002 9939 1977 0469019 6","url":"https://www.ams.org/proc/1977-066-01/S0002-9939-1977-0469019-6/S0002-9939-1977-0469019-6.pdf"},{"title":"A random walk approach to high-dimensional critical phenomena","url":"https://arxiv.org/pdf/2605.21438"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/pdf/2211.00319"},{"title":"Quartic interaction","url":"https://en.wikipedia.org/wiki/Quartic_interaction"}]

The paper you're thinking of is by **Barry Simon and Robert B. Griffiths**, not "Simon Griffiths." It appeared in Communications in Mathematical Physics in 1973, vol. 33, pp. 145–164. The authors approximate a spatially cutoff (φ4)2 Euclidean field theory by an ensemble of spin 1/2 Ising spins with ferromagnetic pair interactions. That approximation is used to prove a Lee-Yang theorem and GHS-type correlation inequalities for the (φ4)2 theory.

The search did not return the specific convergence-of-moments argument or any block-spin proof details, so I can't confirm those parts of your query from these results. The results do show that the paper builds on earlier work: Guerra, Rosen and Simon showed how the P(φ)2 Euclidean field theory can be approximated by general Ising models. A later review also describes the result as a near-critical scaling limit of mean-field Ising models.

For the proof itself, the full text on Springer (doi 10.1007/BF01645626) or Project Euclid (euclid.cmp/1103859251) is the place to check.


````

### TOOL RESULT  2026-12-31T08:47:39

````
Web search results for query: "Ising model lattice phi^4 "nu" ≥ 3/(d+2) lower bound correlation length exponent new correlation inequality 2026"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/abs/2404.05700v2"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2404.05700v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2510.17637v2"},{"title":"www.arxiv.org","url":"https://www.arxiv.org/abs/2510.17637"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2404.05700.pdf"},{"title":"Export citation","url":"https://journals.aps.org/prb/abstract/10.1103/d575-y18d"},{"title":"Mathematics > Probability","url":"https://arxiv.org/abs/2404.05700"},{"title":"License: arXiv.org perpetual non-exclusive license","url":"https://arxiv.org/html/2510.17637"},{"title":"New lower bounds for the (near) critical Ising and $\\varphi^4$ models' two-point functions","url":"https://arxiv.org/pdf/2404.05700"},{"title":"Conjecture on the lower bound of the length-scale critical exponent $\\nu$ at continuous phase transitions","url":"https://arxiv.org/pdf/2510.17637"}]

I didn't find any result stating a bound of the form ν ≥ 3/(d+2), so I can't confirm that inequality from this search. The closest matches are:

- **Pelissetto and Vicari conjecture (arXiv:2510.17637, published in Phys. Rev. B, June 2026):** The authors propose ν ≥ 1/(2−η) for φ⁴ Landau-Ginzburg-Wilson theories. For unitary theories, where η ≥ 0, this gives ν ≥ 1/2. They support it with lattice-model arguments, ε-expansion results, and 2D minimal CFT checks, and they note it is stronger than the older ν > 1/d criterion. Its status is a conjecture, not a theorem. Here we conjecture a lower bound for the length-scale exponent ν, and the version of record is Phys. Rev. B 113, 235138 – Published 22 June, 2026.

- **Duminil-Copin and Panis (arXiv:2404.05700, Communications in Mathematical Physics):** This paper gives new lower bounds on two-point functions of the Ising and φ⁴ models for d ≥ 3. It shows that η=0 and ν=1/2 when d≥4. In d = 3, it gives a new bound on η when d = 3: if it exists, η ≤ 1/2.

If the 3/(d+2) form comes from a specific 2026 paper, the search didn't surface it. A search using the author names or the arXiv listing would be the next step.


````

### TOOL CALL Bash  2026-12-31T08:50:41

````
command:
cd /WORK/PC-8200016; ls notes_plan_review.md 2>/dev/null; python3 -I - <<'E'
import json,re
d=json.load(open('input/related_issues.json'))
for i in (d if isinstance(d,list) else [d]):
    b=i.get('body') or ''
    print(i.get('number'),len(b)); print(b[:3500])
E
ls /TOOLS

description:
Read the closest public issue
````

### TOOL RESULT  2026-12-31T08:50:41

````
10056 3215
### Problem

[PC-10886 · Exact leading operator data of the three-dimensional Ising conformal theory](https://openrsi.foundation/openrsi-physics/#commons/p/PC-10886)

### Which open part does this address?

Block B1 of the 3D Ising collection: show that η, ν and the magnetization exponent exist as limits for the nearest-neighbour model on Z³ (Duminil-Copin, ICM 2022).

### Earlier submissions this builds on

Track 3 results in #4785 and others in the 3D Ising collection; Huang, hexagonmath.org 2612.02399; Chang–Liu–Ma–Xu, hexagonmath.org 2612.03251

Related: [#8921](https://github.com/OpenRSI-Foundation/physics-commons/issues/8921) (block P4) gives an explicit lower bound on the decay exponent of the critical two-point function without assuming that the exponent exists.

### Result

For the nearest-neighbour Ising model on Z³ there exist 1.029 < p < 1.4999979 and p < Y ≤ 2 − p/3 such that the critical two-point function is regularly varying at infinity with index −p uniformly in direction (so η = p − 1 ∈ (0.029, 0.4999979) exists), the disordered lengths ξ_exp and ξ_2, the spontaneous magnetization m_+ and the susceptibility χ are regularly varying at the critical point with indices −1/Y, −1/Y, p/(2Y) and −(3−p)/Y, and χ(β_c−t)/(ξ_exp(β_c−t)³ m_+(β_c+t)²) tends to a finite positive limit. In particular the logarithmic exponents of η, ν and β exist. Also proved: β_mag < 1/2, an upper bound on the thermal exponent, exponential FK cluster tails on the thermal scale, and, under the extra hypothesis that no spin-even O(3)-invariant primary has dimension exactly 3, pure power laws.

### Claim

partial result

### Checker verdict

no checking program for this problem

### Materials

https://github.com/Schuture/physics-commons-solutions/tree/9be617c56d9ebf8f147ed0bea4e5a0fbf98cec9c/swarm/PC-010886-B1

### Sources used

- See SOURCES / references sections in the materials

### Tools used

GPT-6.3 Astra (OpenAI Codex CLI, effort "persistent"); every proof independently checked by Claude Opus 5.6 (Claude Code, 30–60 min review, verdict "sound" in each case; the review notes are in the materials under independent-check/); Claude for editing the submission text

### AI trajectory

Session records are kept and available on request.

### Contributors

Yixiong Chen | Johns Hopkins University | | Schuture | solver

### Notes

The proof uses a large Lean-certified input about the critical point (NERV-WMY ising-cubic-critical-lean, release beta-v1; replayed in two empty Lean environments) and recent unrefereed work of Huang and of Chang, Liu, Ma and Xu, credited in the materials; the translation of those statements into the hypotheses used here is the weakest point. "Exists" means regular variation: slowly varying corrections are not excluded, and no exponent value is determined. The result was produced by AI agents and checked by an independent AI review; the submitter is a maintainer of Physics Commons, so please review it like any other submission.

### Credit consent

- [x] I agree to be credited as an author on OpenRSI-Physics follow-up papers according to contribution (each listed contributor has agreed).
- [x] The website may show contributors' names and affiliations.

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
````

### TOOL CALL Bash  2026-12-31T08:50:42

````
command:
cd /TOOLS; timeout 60 python3 -I read_paper.py 2107.09243 --lines 60-112 | cut -c1-900; echo =====; timeout 60 python3 -I read_paper.py 2404.05700 --lines 40-80 | cut -c1-700

description:
Read the exact statements used from two arXiv papers
````

### TOOL RESULT  2026-12-31T08:50:42

````
60: where $Z_{g}$ is the normalizing constant known as the partition function. Since $\beta$ can be absorbed by the coupling constants $J$, we will assume $\beta=1$ unless specified otherwise. For more background on the Ising model, see e.g. [ B06 , FV17 ] . We will denote expectation with respect to $\mu_{g}$ by $\langle\cdot\rangle_{g}$. Note that when $g_{u}=\pm\infty$ for some $u\in V$, we must have $\sigma_{u}=\pm 1$, which effectively imposes a boundary condition at $u$ (this boundary condition has the same effect as removing $u$ from the graph and adding an extra field $\pm J_{uv}$ to each neighbour $v\sim u$ if $g_{u}=\pm\infty$). To impose $+$ or $-$ boundary conditions on a subset of vertices $V^{\prime}\subset V$, we can start with $g:V\to\mathbb{R}$, set $h\equiv\infty$ on $V^{\prime}$ and $h\equiv 0$ on $V\backslash V^{\prime}$, and then replace $g$ by $g^{+}_{V^{\prime}}
   61: 
   62: $\langle\sigma_{o}\rangle_{g^{+}_{V^{\prime}}}-\langle\sigma_{o}\rangle_{g^{-}_{V^{\prime}}}.$
   63: 
   64: Our main result is that
   65: 
   66: (1.2)
   67: 
   68: $\langle\sigma_{o}\rangle_{g^{+}_{V^{\prime}}}-\langle\sigma_{o}\rangle_{g^{-}_{V^{\prime}}}\leq\langle\sigma_{o}\rangle_{0^{+}_{V^{\prime}}}-\langle\sigma_{o}\rangle_{0^{-}_{V^{\prime}}}.$
   69: 
   70: Namely, the influence of the boundary spins $(\sigma_{v})_{v\in V^{\prime}}$ on $\sigma_{o}$ is maximized when the external fields on the interior spins $(\sigma_{v})_{v\in V\backslash V^{\prime}}$ are identically $0$.
   71: 
   72: We will in fact prove the following more general result where $h$ can take arbitrary values in $[0,\infty]$, not just in $\{0,\infty\}$.
   73: 
   74: ###### Theorem 1.1.
   75: 
   76: Let $g:V\to[-\infty,\infty]$ and $h:V\to[0,\infty]$ be such that $\min\{|g_{v}|,h_{v}\}<\infty$ for all $v\in V$. Then for any $o\in V$,
   77: 
   78: (1.3)
   79: 
   80: $\langle\sigma_{o}\rangle_{g+h}-\langle\sigma_{o}\rangle_{g-h}\leq\langle\sigma_{o}\rangle_{h}-\langle\sigma_{o}\rangle_{-h}.$
   81: 
   82: When $V$ is a tree and $h_{v}=\infty$ at some $v\in V$ and $0$ everywhere else, this result has been proved by N. Berger, C. Kenyon, E. Mossel, and Y. Peres in [ BKMY05 , Lemma 4.1] .
   83: 
   84: ###### Remark 1.2.
   85: 
   86: It is tempting to conjecture that $\langle\sigma_{o}\rangle_{\lambda g+h}-\langle\sigma_{o}\rangle_{\lambda g-h}$ is monotonically decreasing in $\lambda\geq 0$. However, this is not true in general. We will give a counterexample in Appendix A .
   87: 
   88: As a first corollary of Theorem 1.1 , we show that for the Ising model on finite graphs, spin-spin correlations are maximised when the external field vanishes.
   89: As communicated to us by R. van den Berg, S. Shlosman first conjectured this inequality and proved it for certain small graphs.
   90: 
   91: ###### Corollary 1.3.
   92: 
   93: Let $g:V\to[-\infty,\infty]$. Then for any $u,v\in V$,
   94: 
   95: (1.4)
   96: 
   97: $\langle\sigma_{u}\sigma_{v}\rangle_{g}-\langle\sigma_{u}\rangle_{g}\langle\sigma_{v}\rangle_{g}\leq\langle\sigma_{u}\sigma_{v}\rangle_{0}.$
   98: 
   99: Note that boundary conditions can also be regarded as external fields imposed on the interior spins. Therefore Corollary 1.3 implies that spin correlations is maximised under free boundary conditions (if $V=U\cup\partial U$ with $U\cap\partial U=\emptyset$ and boundary conditions are imposed on $\partial U$, then free boundary condition for $U$ means removing $\partial U$ from the graph).
  100: 
  101: ###### Remark 1.4.
  102: 
  103: It is also tempting to conjecture that the l.h.s. of ( 1.4 ) is decreasing in $\lambda\geq 0$ if $g=\lambda\widetilde{g}$, which would imply ( 1.4 ). However, this is not true in general either. We will give a counterexample in Appendix A . If $\widetilde{g}\geq 0$, then there is indeed monotonicity in $\lambda\geq 0$, which follows from the GHS inequality [ GHS70 ] since the l.h.s. of ( 1.4 ) equals $\frac{\partial^{2}\log Z_{g}}{\partial g_{
[... 6542 more characters cut ...]
````

### TOOL CALL WebSearch  2026-12-31T08:50:43

````
query:
hexagon 2612.07776 Wang Ising cubic inequality GHS thermal derivative third cumulant

mode:
standard
````

### TOOL RESULT  2026-12-31T08:50:49

````
Web search results for query: "hexagon 2612.07776 Wang Ising cubic inequality GHS thermal derivative third cumulant"

Links: [{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/2107.09243"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2603.09124v1"},{"title":"Graphical representations of Ising and Potts models","url":"https://arxiv.org/pdf/1011.2683"},{"title":"The Ising model on cubic maps: arbitrary genus","url":"https://arxiv.org/pdf/2504.00768"},{"title":"The phase transition of the quantum Ising model is sharp","url":"https://arxiv.org/pdf/0901.0328"},{"title":"Statistical Mechanics of Equilibrium and Nonequilibrium Phase Transitions: The Yang-Lee Formalism","url":"https://arxiv.org/pdf/cond-mat/0510278"},{"title":"arxiv.org","url":"https://arxiv.org/html/2503.21147v1"},{"title":"100 Years of the (Critical) Ising Model on the Hypercubic Lattice","url":"https://arxiv.org/pdf/2208.00864"},{"title":"Annealed central limit theorems for the Ising model on random graphs","url":"https://arxiv.org/pdf/1509.02695"},{"title":"Upper and lower bounds for the critical point of the three-dimensional Ising model","url":"https://arxiv.org/pdf/2611.31872"}]

I couldn't find arXiv 2612.07776 or any page by Wang on an Ising cubic inequality for the GHS thermal derivative of the third cumulant. The results were related but not the paper you asked about.

The closest hit was a 2026 arXiv preprint on a cumulant-ratio diagnostic for third-order transitions. It uses the normalized third cumulant of the energy as its main quantity, which probes the asymmetry of P (E) through the third cumulant. That is a thermodynamic setting, not an Ising cubic-inequality proof, so it may be only loosely connected.

For GHS background, one source describes the inequality as for h ≥ 0 and x ∈ G, the second derivative of the expected spin with respect to the field is nonpositive. A 2026 paper on the critical point of the 3D Ising model also lists the GHS inequality and notes that the magnetization is concave on [0,∞).

To find the target paper, try searching its exact title if you have it, or search the arXiv listing directly for the author name with "Ising" and "GHS."


````

### TOOL CALL Bash  2026-12-31T08:50:57

````
command:
cd /WORK/PC-8200016; mkdir -p dl/s1; cat > work/get.py <<'E'
import sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
UA={"User-Agent":"Mozilla/5.0 (compatible; generic-research-client)"}
def g(a):
    n,u=a.split('=',1)
    try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=30).read(8_000_000)
        open('dl/s1/'+n,'wb').write(b); return n,len(b),b[:60]
    except Exception as e: return n,'ERR',str(e)[:100]
with ThreadPoolExecutor(6) as ex:
    for r in ex.map(g,sys.argv[1:]): print(r)
E
B=https://raw.githubusercontent.com/Schuture/physics-commons-solutions/9be617c56d9ebf8f147ed0bea4e5a0fbf98cec9c/swarm/PC-010886-B1
timeout 60 python3 -I work/get.py "tree.json=https://api.github.com/repos/Schuture/physics-commons-solutions/git/trees/9be617c56d9ebf8f147ed0bea4e5a0fbf98cec9c?recursive=1" "hex.html=https://hexagonmath.org/abs/2612.07776" "hexpdf.pdf=https://hexagonmath.org/pdf/2612.07776" "i8921.json=https://api.github.com/repos/OpenRSI-Foundation/physics-commons/issues/8921" "xu.json=https://zenodo.org/api/records/25594436" "sg.pdf=https://projecteuclid.org/download/pdf_1/euclid.cmp/1103859251" "ma.json=https://zenodo.org/api/records/25749618" "th.json=https://zenodo.org/api/records/25754161"
grep -o '"path": *"swarm/PC-010886-B1[^"]*"' dl/s1/tree.json | head -40

description:
Download the closest sources in parallel
````

### TOOL CALL Bash  2026-12-31T08:50:58

````
command:
cat > /tmp/z.py <<'E'
E
curl -s -m 25 -A "Mozilla/5.0 (compatible; generic-research-client)" "https://hexagonmath.org/" | head -c 1500

description:
Check the hexagon site layout
````

### TOOL RESULT  2026-12-31T08:51:02

````
('tree.json', 6170487, b'{"sha":"9be617c56d9ebf8f147ed0bea4e5a0fbf98cec9c","url":"htt')
('hex.html', 95281, b'<!DOCTYPE html><html lang="en"><head><meta charSet="utf-8"/>')
('hexpdf.pdf', 507005, b'%PDF-1.7\n%\xbf\xf7\xa2\xfe\n1 0 obj\n<< /Type /ObjStm /Length 4531 /Filter')
('i8921.json', 11219, b'{"url":"https://api.github.com/repos/OpenRSI-Foundation/phys')
('xu.json', 5542, b'{"created": "2026-12-24T08:42:37.816193+00:00", "modified": ')
('sg.pdf', 1162, b'<html style="height:100%"><head><META NAME="ROBOTS" CONTENT=')
('ma.json', 4975, b'{"created": "2026-12-29T10:19:04.870337+00:00", "modified": ')
('th.json', 5269, b'{"created": "2026-12-29T12:27:47.814783+00:00", "modified": ')
"path":"swarm/PC-010886-B1"
"path":"swarm/PC-010886-B1/NOTES.md"
"path":"swarm/PC-010886-B1/README-submission.md"
"path":"swarm/PC-010886-B1/all.md"
"path":"swarm/PC-010886-B1/analytic_mass.md"
"path":"swarm/PC-010886-B1/audit_files.py"
"path":"swarm/PC-010886-B1/audit_files.txt"
"path":"swarm/PC-010886-B1/axial.md"
"path":"swarm/PC-010886-B1/bias.md"
"path":"swarm/PC-010886-B1/bootstrap"
"path":"swarm/PC-010886-B1/bootstrap/README.md"
"path":"swarm/PC-010886-B1/bootstrap/audit.py"
"path":"swarm/PC-010886-B1/bootstrap/audit.txt"
"path":"swarm/PC-010886-B1/bootstrap/blocks.md"
"path":"swarm/PC-010886-B1/bootstrap/check_positive.py"
"path":"swarm/PC-010886-B1/bootstrap/check_positive.txt"
"path":"swarm/PC-010886-B1/bootstrap/diagnose.py"
"path":"swarm/PC-010886-B1/bootstrap/explore"
"path":"swarm/PC-010886-B1/bootstrap/explore/README.md"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w10_k43.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w11_k43.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w11_k43b.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w12_k43.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w12_k43b.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w13_k43.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w13_k43b.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w7.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w7_k31.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w7_k33.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w7_k33b.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w7_k35.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w8_k35.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w8_k37.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w9_k37.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w9_k39b.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/advanced/w9_k41c.json"
"path":"swarm/PC-010886-B1/bootstrap/explore/blocklp.py"
"path":"swarm/PC-010886-B1/bootstrap/explore/diagnose.txt"
"path":"swarm/PC-010886-B1/bootstrap/explore/early"
````

### TOOL RESULT  2026-12-31T08:51:03

````
<!DOCTYPE html><html lang="en"><head><meta charSet="utf-8"/><meta name="viewport" content="width=device-width, initial-scale=1"/><link rel="stylesheet" crossorigin="anonymous" href="/_next/static/css/BXXXT0BQ.css" data-rsc-css-href="/_next/static/css/BXXXT0BQ.css" data-precedence="vite-rsc/importer-resources"/><link rel="modulepreload" fetchPriority="low" href="/_next/static/chunks/CYsDl51n.js" crossorigin=""/><script src="/_next/static/chunks/XKyaHtl9.js" type="module" async="" crossorigin=""></script><script src="/_next/static/chunks/CLvDmS2G.js" type="module" async="" crossorigin=""></script><script src="/_next/static/chunks/b_YYZhm9.js" type="module" async="" crossorigin=""></script><link rel="modulepreload" href="/_next/static/chunks/kxWCbdiu.js" crossorigin="" fetchPriority="low"/><link rel="modulepreload" href="/_next/static/chunks/G3TaynIF.js" crossorigin="" fetchPriority="low"/><link rel="modulepreload" href="/_next/static/chunks/DwLNApDI.js" crossorigin="" fetchPriority="low"/><link rel="modulepreload" href="/_next/static/chunks/CG4StsQ1.js" crossorigin="" fetchPriority="low"/><title>Hexagon</title><meta name="description" content="A repository for research-level works in the mathematical sciences and theoretical computer science."/><meta property="og:title" content="Hexagon"/><meta property="og:description" content="A repository for research-level works in the mathematical sciences and theoretical computer science."/><meta property="og:type" content="website"/><met
````

### TOOL CALL Bash  2026-12-31T08:51:10

````
command:
cd /WORK/PC-8200016; B=https://raw.githubusercontent.com/Schuture/physics-commons-solutions/9be617c56d9ebf8f147ed0bea4e5a0fbf98cec9c/swarm/PC-010886-B1
grep -o '"path": *"swarm/PC-010886-B1[^"]*\(thermal\|layers\|finite\)\.md"' dl/s1/tree.json
timeout 60 python3 -I work/get.py thermal.md=$B/thermal.md finite.md=$B/finite.md layers.md=$B/layers.md
pdftotext -layout dl/s1/hexpdf.pdf dl/s1/hex.txt; head -60 dl/s1/hex.txt | cut -c1-200; grep -n -i "Theorem 9.1\|cubic" dl/s1/hex.txt | head -20
grep -n -i "D2\|3/5\|nu >\|ν >" dl/s1/thermal.md | cut -c1-300 | head -30
for f in xu ma th; do python3 -I -c "
import json,re,sys
d=json.load(open('dl/s1/$f.json'))['metadata'];print('##',d['title'],[c['name'] for c in d['creators']]);print(re.sub('<[^>]+>','',d['description'])[:1300])"; done
python3 -I -c "
import json
d=json.load(open('dl/s1/i8921.json'));print(d['title']);b=d['body'];i=b.find('### Result');print(b[i:i+2600]);
import re;print(re.findall(r'https://github.com/\S+',b)[:8]); print([l['name'] for l in d['labels']])"; ls notes_plan_review.md 2>/dev/null

description:
Extract the key statements from the closest sources
````

### TOOL RESULT  2026-12-31T08:51:10

````
Exit code 2
"path":"swarm/PC-010886-B1/finite.md"
"path":"swarm/PC-010886-B1/layers.md"
"path":"swarm/PC-010886-B1/thermal.md"
('thermal.md', 7449, b'# A local cubic inequality and a stronger bound on the expon')
('finite.md', 20649, b'# Finite-graph estimates\n\n**Proved.** This file gives the fi')
('layers.md', 4743, b'# A plane sum, its spectral atom and two correlation lengths')
/bin/bash: line 15: pdftotext: command not found
head: cannot open 'dl/s1/hex.txt' for reading: No such file or directory
grep: dl/s1/hex.txt: No such file or directory
23:                       \le J(f,f,f,f). \tag{D2}
71:Take $v_z=s_z/h_z$ where $h_z>0$ and zero otherwise to get (D2). The inequality for arbitrary multipliers also forces $s_z=0$ when $h_z=0$.
73:## D2. Applying the inequality at criticality
75:Take $f=1_{Q_R}$ in an exhausting graph containing that cube. Since $\sum_z f_z h_z=G(f,f)$, Hölder and (D2) yield
88:**Computer-assisted (certified for the finite cases).** The [thermal tests](tests/thermal.py), [output](tests/thermal.txt), check (D2) including nonconstant weights and the conditional expansion in (D3). Logarithms of the rational Boltzmann factors are bounded above by truncating the series for $
## A half-weight bound for the zero-momentum mass in the disordered Ising model ['Xu, Shuyang']
For a zero-field, translation-invariant nearest-neighbour ferromagnetic Ising model with exponential decay, sum the spin two-point function over the hyperplane transverse to an axis of positive coupling. The normalized plane sum q satisfies q(2n) &le; 2q(n)&sup2;. We obtain this inequality by applying the covariance comparison of Ding, Song and Sun to a finite-volume regression and controlling the lateral boundary in free boxes. At least half of the spectral weight of the normalized plane sum lies at the endpoint corresponding to the axial inverse correlation length m. The directional second-moment length &xi;₂ satisfies 3/4 &le; (1 + 4&xi;₂&sup2;) tanh&sup2;(m/2) &le; 1. The same results hold for cylinders with finite periodic cross sections. The weight concerns the zero-transverse-momentum observable and gives no isolation or multiplicity statement for the full spectrum.
## A completely positive remainder in the GHS inequality ['Ma, Qianli']
In an Ising ferromagnet, the field at one site changes the mean spin at every other site in its component. We show that the cube of each such response vector makes a prescribed contribution to the negative third cumulant. After removing these contributions simultaneously, the remainder is a sum of tensor cubes of nonnegative vectors. The result holds on every finite graph with nonnegative fields. The coefficients are sharp for a single source and admit a common strict increase on any fixed connected graph with two or more sources. We prove the decomposition by taking residues of a Lee&ndash;Yang interpolation and inverting an alternating sum over pinned spins by independent bond percolation.
## The Spatial Distribution of the Thermal Response and the First Loss of Critical Correlations in Anisotropic Ising Models ['Xu, Shuyang']
We normalize the temperature derivative of the two-point function by the derivative of susceptibility. We prove that the resulting probability on displacements has largest atom equal to the inverse correlation volume up to subpower factors. Almost all its mass lies at the correlation length on the logarithmic scale. The same length determines the first fixed relative loss of the critical pair and the critical volume over which to compute the susceptibility. The model is the three-dimensional nearest-neighbor Ising ferromagnet in a region allowing three unequal couplings. We use the cutting and joining argument of Goel, keeping both distant rows in the cut, and compare two different square sums at the actual temperature. Integration up to the critical endpoint closes the estimate before any identification of critical exponents.AI systems were used extensively in the mathematic
[... 3141 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:51:18

````
command:
cd /WORK/PC-8200016; P=/TOOLS/python3; sed -n '1,30p;73,90p' dl/s1/thermal.md | cut -c1-700; $P -I - <<'E'
try:
    import pypdf as p
except Exception:
    try: import fitz as p
    except Exception as e: print('no pdf lib'); raise SystemExit
print(p.__name__)
if p.__name__=='pypdf':
    r=p.PdfReader('dl/s1/hexpdf.pdf'); t=[x.extract_text() for x in r.pages]
else:
    r=p.open('dl/s1/hexpdf.pdf'); t=[x.get_text() for x in r]
open('dl/s1/hex.txt','w').write('\n@@PAGE\n'.join(t)); print(len(t))
E
$P -I -c "import numpy,scipy,sympy,mpmath;print(numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)"; python3 -I -c "import numpy,mpmath;print('sys',numpy.__version__,mpmath.__version__)"; python3 -V
head -40 dl/s1/hex.txt | cut -c1-200; grep -n "Theorem 9\|φ4\|phi4\|ϕ4\|correlation length" dl/s1/hex.txt | head -20; which mutool pdftoppm

description:
Read the thermal note and extract the hexagon paper text
````

### TOOL RESULT  2026-12-31T08:51:18

````
Exit code 1
# A local cubic inequality and a stronger bound on the exponents

**Proved.** With $p,Y$ as in [exponents.md](exponents.md),
\[
 d_R\le C R^{-1} g_R^{1/3},\qquad
 Y\le 2-\frac p3,\qquad
 \nu\ge \frac{3}{6-p}>\frac35,\qquad
 \beta_{\rm mag}\ge\frac{3p}{2(6-p)}>\frac3{10},
 \qquad \gamma\ge \frac{3(3-p)}{6-p}>1 .\tag{D1}
\]
Thus $\beta_{\rm mag}+\gamma\ge3/2$. The lattice derivation uses [energy.md](energy.md) and the following localized form of [Yunkang Wang, Theorem 9.1, (9.1)–(9.5)](https://hexagonmath.org/pdf/2612.07776v1). That paper is dated 25 December 2026. Its Theorem 1.3 gives the lower bound $3/2$ on the exponent of the Lee–Yang edge if that exponent exists. The bound here also controls the critical response directly at each scale. It needs no complex-field argument or regular variation of an edge.

## D1. Finite graphs

Write $K_{ij}$ for the strengths of unoriented edges, entered symmetrically, with zero diagonal. The sum in the Hamiltonian uses each bond once. On a finite zero-field Ising ferromagnet take $Y_f=\sigma(f)$ with $f\ge0$ and set
\[
 h_j=G(j,f),\qquad
 s_j=f_j h_j+\frac12\sum_i K_{ji}\operatorname{Cov}(\sigma_j\sigma_i,Y_f^2).
\]
Then
\[
               \sum_{j:\,h_j>0}\frac{s_j^3}{h_j^2}
                       \le J(f,f,f,f). \tag{D2}
\]
Each $s_j$ is nonnegative by Griffiths. For a constant test on the entire graph, aggregation of the $s_j$ gives the zero-field form of the thermal derivative in Wang (9.1). We will aggregate over the support of a test in a much larger graph. Here is a proof to include the localization and constants.

Allow arbitrary real fields $a$ on a graph $F$. Let $Z$ be the partition function using **counting measure** on spin configurations. Write $\Gamma$ for covariance, $U_3$ for third joint cumulant and $m_j$ for the spin mean. Fix $Y=Y_f$ in this section and also numbers $v_j\ge0$, all restricted to the surviving sites on deletion. For a family $F\mapsto H_F(a)$ and $D=F-j$, $t=a_j$, $b=a|_D$, $k=(K_{ji})_{i\ne j}$, put
\[
 \mathcal D_j H=\partial_j H_F(a)
       -2e^{2t}H_D(b+k)+2e^{-2t}H_D(b-k).
## D2. Applying the inequality at criticality

Take $f=1_{Q_R}$ in an exhausting graph containing that cube. Since $\sum_z f_z h_z=G(f,f)$, Hölder and (D2) yield
\[
 \sum_{e\subset Q_R} K_e\operatorname{Cov}(B_e,Y_f^2)
   \le \sum_{z\in Q_R}s_z
   \le J(f,f,f,f)^{1/3}G(f,f)^{2/3}
   \le G(f,f)^{4/3}. \tag{D4}
\]
All signs are nonnegative and $J(f,f,f,f)\le G(f,f)^2$ by (F1). Pass to the infinite critical state, where $G(f,f)\asymp R^6 g_R$. For a lower bound on the far left use three disjoint small cubes of radii comparable with $R$, pairwise distances comparable with $R$ inside $Q_R$. Let one bond vary in the first, and the two summation sites of $Y_f^2$ in the second and third respectively. By (E1) the covariance for each choice is at least $c\,d_R g_R$. There are at least $c R^9$ choices at large $R$. This gives
\[
          c R^9 d_R g_R\le C (R^6 g_R)^{4/3},
\]
which proves (D1). For $\gamma>1$ in particular, the quantitative upper bound $p\le3/2-10^{-9}$ now gives a positive quantitative gap. This route to the strict thermal inequality is independent of the close-pair logarithmic argument (X4).

**Computer-assisted (certified for the finite cases).** The [thermal tests](tests/thermal.py), [output](tests/thermal.txt), check (D2) including nonconstant weights and the conditional expansion in (D3). Logarithms of the rational Boltzmann factors are bounded above by truncating the series for $2\operatorname{arctanh}$ with a geometric tail. The numerical ratios are summaries of rational comparisons.

no pdf lib
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'sympy'
sys 2.3.4 1.4.1
Python 3.12.9
head: cannot open 'dl/s1/hex.txt' for reading: No such file or directory
grep: dl/s1/hex.txt: No such file or directory
````

### TOOL CALL Bash  2026-12-31T08:54:34

````
command:
cd /WORK/PC-8200016; mkdir -p out/src out/runs; cat > out/verify.py <<'E'
#!/usr/bin/env python3
"""Checks for the claims of proof.md.  Run: python3 -I verify.py  (from inside out/)

EXACT parts use integers and fractions. FLOAT parts are tests of a written proof on
examples, and are labelled so. The theorems themselves rest on proof.md.
"""
import sys, math, random, itertools, time
from fractions import Fraction as Fr
import numpy as np
import mpmath as mp

T0 = time.time()
rng = random.Random(20261231)
bad = {k: [] for k in range(1, 6)}
def need(claim, cond, what):
    if not cond:
        bad[claim].append(what)
def say(s): print(s, flush=True)

# ---------------------------------------------------------------- exact Ising tools
def rfr(lo, hi, den=12):
    return Fr(rng.randint(int(lo*den), int(hi*den)), den)

class Ising:
    """sites V (tuple of labels), w[{i,j}] = exp(K_ij), x[i] = exp(a_i); counting measure."""
    def __init__(s, V, w, x):
        s.V = tuple(V); s.st = []; s.wt = []
        for c in itertools.product((1, -1), repeat=len(s.V)):
            sp = dict(zip(s.V, c)); t = Fr(1)
            for i in s.V: t *= x[i] if sp[i] == 1 else 1/x[i]
            for a, b in itertools.combinations(s.V, 2):
                k = w.get((a, b), Fr(1)); t *= k if sp[a]*sp[b] == 1 else 1/k
            s.st.append(sp); s.wt.append(t)
        s.Z = sum(s.wt)
    def E(s, g): return sum(t*g(c) for t, c in zip(s.wt, s.st))/s.Z

def lin(f, V): return lambda c: sum(f[i]*c[i] for i in V)

def cum(I, fs):
    """joint cumulants of order 2,3,4 by centring"""
    m = [I.E(g) for g in fs]
    h = [(lambda c, g=g, mm=mm: g(c)-mm) for g, mm in zip(fs, m)]
    P = lambda idx: I.E(lambda c: math.prod(h[i](c) for i in idx))
    n = len(fs)
    if n == 2: return P((0, 1))
    if n == 3: return P((0, 1, 2))
    return P((0, 1, 2, 3))-P((0, 1))*P((2, 3))-P((0, 2))*P((1, 3))-P((0, 3))*P((1, 2))

def log_up(w):
    """rational upper bound of log w, w >= 1: 2 artanh(y), series plus geometric tail"""
    y = (w-1)/(w+1); s = Fr(0); p = y
    for k in range(12):
        s += p/(2*k+1); p *= y*y
    return 2*(s+p/(25*(1-y*y)))

def replica(I, z, Y, ins):
    """d_{ins...} (Z^2 Cov(s_z,Y)) = 1/2 sum over two replicas, each derivative inserts s_w+s'_w"""
    tot = Fr(0)
    yv = [Y(c) for c in I.st]
    for a in range(len(I.st)):
        for b in range(a):           # symmetric, diagonal vanishes
            d = I.st[a][z]-I.st[b][z]
            if d == 0: continue
            e = 1
            for q in ins: e *= I.st[a][q]+I.st[b][q]
            if e: tot += I.wt[a]*I.wt[b]*d*(yv[a]-yv[b])*e
    return tot

# ---------------------------------------------------------------- CLAIM 1
def claim1():
    n_id = 0
    for case in range(14):
        n = 3 if case < 8 else 4
        V = tuple(range(n))
        w = {e: 1+rfr(0, 2) for e in itertools.combinations(V, 2)}
        x = {i: Fr(rng.randint(3, 20), rng.randint(3, 20)) for i in V}
        # a_i and K_ij enter the identities linearly, so they may be independent numbers here
        a = {i: rfr(-3, 3) for i in V}
        K = {}
        for e in w: K[e] = K[e[::-1]] = rfr(0, 3)
        f = {i: rfr(0, 2) for i in V}; v = {i: rfr(0, 2) for i in V}
        F = Ising(V, w, x); YF = lin(f, V); Z2 = F.Z**2
        for j in V:
            D = tuple(i for i in V if i != j)
            g = lambda i: w[(min(i, j), max(i, j))]
            DP = Ising(D, w, {i: x[i]*g(i) for i in D}); DM = Ising(D, w, {i: x[i]/g(i) for i in D})
            YD = lin(f, D); tp, tm = x[j]**2, x[j]**-2
            q = cum(F, [lambda c: c[j], YF]); mj = F.E(lambda c: c[j])
            need(1, q >= 0, 'q sign')
            # third cumulant
            u3 = cum(F, [YF]*3); u4j = cum(F, [YF, YF, YF, lambda c: c[j]])
            lhs = 2*mj*Z2*u3+Z2*u4j-2*tp*DP.Z**2*cum(DP, [YD]*3)+2*tm*DM.Z**2*cum(DM, [YD]*3)
            A = -lhs/2/Z2
            need(1, A == q**3/(1-mj**2), 'identity U3')
            # B_z
            Bs = {}
            for z in V:
                CF = replica(F, z, YF, ())
                l = (CF if z == j else 0)+a[z]*replica(F, z, YF, (j,))
                l += sum(K[(z, o)]*replica(F, z, YF, (o, j)) for o in V if o != z)/2
                if z != j:
                    for s, I, t in ((1, DP, tp), (-1, DM, tm)):
                        b = (a[z]+s*K[(z, j)])*replica(I, z, YD, ())
                        b += sum(K[(z, o)]*replica(I, z, YD, (o,)) for o in D if o != z)/2
                        l -= s*2*t*b
                need(1, l == (CF if z == j else 0), 'identity B')
                Bs[z] = l/Z2
            # Z^2 <sum v^3 s>
            S3F = lambda c: sum(v[i]**3*c[i] for i in V); S3D = lambda c: sum(v[i]**3*c[i] for i in D)
            l = 2*mj*Z2*F.E(S3F)+Z2*cum(F, [S3F, lambda c: c[j]])
            l += -2*tp*DP.Z**2*DP.E(S3D)+2*tm*DM.Z**2*DM.E(S3D)
            need(1, l == Z2*v[j]**3*(1+mj**2), 'identity mean')
            tot = A-3*sum(v[z]**2*Bs[z] for z in V)+2*l/Z2
            need(1, tot >= (q-v[j])**2*(q+2*v[j]) >= 0, 'D_j H >= 0')
            n_id += 1
    # the inequality itself, with K = log w bounded above by rationals (s' increases in K)
    worst = Fr(0); nk = 0
    for case in range(60):
        n = rng.choice((2, 3, 4, 5)); V = tuple(range(n))
        w = {}
        for e in itertools.combinations(V, 2):
            if rng.random() < .8: w[e] = 1+Fr(rng.randint(1, 40), rng.choice((10, 20, 40)))
        f = {i: Fr(rng.randint(0, 6), 3) for i in V}
        if not any(f.values()): f[0] = Fr(1)
        r, J = cubic_ratio(V, w, f)
        need(1, r <= 1, 'cubic inequality'); worst = max(worst, r); nk += 1
    # negative control: the constant cannot be 1.05 (small coupling is nearly an equality)
    r, J = cubic_ratio((0, 1), {(0, 1): Fr(101, 100)}, {0: Fr(1), 1: Fr(1)})
    need(1, Fr(21, 20)*r > 1, 'negative control 1 did not fail')
    say(f'  exact: {n_id} deletion steps, three identities each; {nk} instances of (K), largest ratio <= {math.ceil(float(worst)*1e4)/1e4}')
    say(f'  negative control: constant 1.05 is violated (ratio {float(Fr(21,20)*r):.4f} > 1)')

def cubic_ratio(V, w, f):
    I = Ising(V, w, {i: Fr(1) for i in V}); Y = lin(f, V)
    y2 = I.E(lambda c: Y(c)**2); y4 = I.E(lambda c: Y(c)**4); J = (3*y2**2-y4)/2
    s = Fr(0)
    for j in V:
        h = I.E(lambda c: c[j]*Y(c))
        t = f[j]*h
        for i in V:
            k = w.get((min(i, j), max(i, j)))
            if i != j and k:
                t += log_up(k)*(I.E(lambda c: c[i]*c[j]*Y(c)**2)-I.E(lambda c: c[i]*c[j])*y2)/2
        if h > 0: s += t**3/h**2
        else: need(1, t == 0, 'h=0 but s>0')
    return s/J, J

# ---------------------------------------------------------------- CLAIM 2
def chain_phi4(n, lam, r, Jc, m, box, f):
    """open chain; returns -U4(Y) and sum_x lam D_x^3/h_x^2, by the trapezoidal rule"""
    x = np.linspace(-box, box, m); lw = -lam*x**4/24-r*x**2/2
    M = np.exp(Jc*np.outer(x, x)+lw[None, :]/2+lw[:, None]/2-lw.max())
    M /= M.max(); e = np.exp(lw/2-lw.max()/2)
    fac = np.array([1, 1, 2, 6, 24.])
    def run(ins, xs):
        # polynomial in t of < exp(tY) * phi^ins at site xs >
        P = np.zeros((5, m)); P[0] = e
        for i in range(n):
            if i: P = P@M
            pw = np.array([(f[i]*x)**k/fac[k] for k in range(5)])
            P = np.array([sum(P[a]*pw[k-a] for a in range(k+1)) for k in range(5)])
            if ins and i == xs: P = P*x**ins
        return (P@e)*fac
    z = run(0, 0); y2, y4 = z[2]/z[0], z[4]/z[0]
    tot = 0.
    for s in range(n):
        h = run(1, s)[1]/z[0]; a = run(2, s)/z[0]
        D = (a[2]-a[0]*y2)/2
        tot += lam*D**3/h**2
    return 3*y2**2-y4, tot

def claim2():
    worst = 0.; cnt = 0; skipped = 0
    tests = []
    for n in (1, 2, 3, 5, 8):
        for lam in (0.02, 0.3, 2., 20., 300.):
            for r in (-3., -.5, .7, 2.5, 6.):
                if r < 0 and lam < 1: continue
                tests.append((n, lam, r))
    for n, lam, r in tests:
        f = [rng.choice((0., .5, 1., 2.)) for _ in range(n)]; f[0] = 1.
        rmin = r-2.2
        box = 1.3*max(math.sqrt(80/max(rmin, .3)) if rmin > 0 else 0, (24*60/lam)**.25,
                      (math.sqrt(12*max(-rmin, 0)/lam)+(24*40/lam)**.25))
        a = chain_phi4(n, lam, r, 1., 401, box, f); b = chain_phi4(n, lam, r, 1., 561, box*1.1, f)
        # resolved only if both grids agree
        if abs(a[0]-b[0]) > 1e-7*abs(b[0]) or abs(a[1]-b[1]) > 1e-7*abs(b[1]): skipped += 1; continue
        cnt += 1; q = b[1]/b[0]; worst = max(worst, q); need(2, q <= 1+1e-6, f'phi4 {n,lam,r} {q}')
    need(2, cnt >= 60, f'too few resolved phi4 cases {cnt}')
    # one site, 30 digits
    mp.mp.dps = 30; w1 = mp.mpf(0)
    def single(lam, r):
        g = lambda k: 2*mp.quad(lambda t: t**k*mp.exp(-lam*t**4/24-r*t*t/2), [0, .5, 1, 2, 4, 8, 16, 32])
        z = g(0); a, b = g(2)/z, g(4)/z
        return lam*((b-a*a)/2)**3/a**2/(3*a*a-b)
    for lam, r in ((.01, 1), (.1, 1), (1, 1), (10, 1), (100, 1), (1, 0), (1, -1), (1, -3)):
        q = single(mp.mpf(lam), mp.mpf(r)); w1 = max(w1, q); need(2, q <= 1, 'single site')
    q = single(mp.mpf('.01'), mp.mpf(1))
    need(2, q*mp.mpf('1.05') > 1, 'negative control 2 did not fail')
    # block limit: exact finite N sums for one block, constant 2/s^4 = lambda (s=1, b=1: lambda=2, r=1)
    prev = None; target = single(mp.mpf(2), mp.mpf(1)); errs = []
    for N in (100, 400, 1600, 6400):
        Kc = (1-mp.mpf(N)**-.5)/N; c = mp.mpf(N)**-.75
        S = np.arange(-N, N+1, 2, dtype=float)
        lg = np.array([math.lgamma(N+1)-math.lgamma((N+s)/2+1)-math.lgamma((N-s)/2+1) for s in S])
        l = lg+float(Kc)*S**2/2; p = np.exp(l-l.max()); p /= p.sum(); ph = S*float(c)
        m2, m4 = (p*ph**2).sum(), (p*ph**4).sum(); h = m2/float(c)
        # sum over the block of s'_j with f_j=c:  c*N*h/N ... = <phi Y> + (K/2c^2) Var(phi^2)
        A = m2+float(Kc/c**2)*(m4-m2**2)/2
        ratio = float(c)**2*A**3/m2**2/((3*m2**2-m4)/2)
        need(2, ratio <= 1+1e-9, 'block'); errs.append(abs(ratio-float(target)))
    need(2, errs[-1] < errs[0]/4 and errs[-1] < .03, f'block limit {errs}')
    say(f'  float test: {cnt} resolved phi^4 chains (1 to 8 sites), {skipped} unresolved and not counted, largest ratio {worst:.6f}')
    say(f'  one site, 30 digits: largest ratio {mp.nstr(w1,8)}; block limit error {errs[0]:.4f} (N=100) to {errs[-1]:.4f} (N=6400)')
    say(f'  negative control: 1.05 lambda is violated at lambda=0.01, r=1 (ratio {mp.nstr(q*mp.mpf("1.05"),6)} > 1)')

# ---------------------------------------------------------------- CLAIM 3
def claim3():
    n = 0; worst = Fr(0)
    for case in range(60):
        V = tuple(range(5)); S = (0, 1)
        w = {e: 1+rfr(0, 3) for e in itertools.combinations(V, 2) if rng.random() < .75}
        f = {2: rfr(0, 2), 3: rfr(0, 2), 4: 1+rfr(0, 1)}
        one = {i: Fr(1) for i in V}
        I = Ising(V, w, one); R = Ising((2, 3, 4), w, one); Y = lin(f, f)
        dif = I.E(lambda c: Y(c)**2)-R.E(lambda c: Y(c)**2)
        g = [I.E(lambda c: c[s]*Y(c)) for s in S]; k = I.E(lambda c: c[0]*c[1])
        # sup over lambda >= 0 of (g.l)^2/(l0^2+l1^2+2k l0 l1)
        l0, l1 = g[0]-k*g[1], g[1]-k*g[0]
        p = (g[0]*l0+g[1]*l1)/(1-k*k) if l0 >= 0 and l1 >= 0 else max(g[0], g[1])**2
        need(3, 0 <= dif <= p, 'prediction lemma'); n += 1
        if p: worst = max(worst, dif/p)
    # plane sums on ring(4) x path(9), exact integers. States by bits.
    A = 4; NS = 1 << A; ring_worst = Fr(0); ctrl = Fr(0); m = 0
    sp = [[1 if s >> i & 1 else -1 for i in range(A)] for s in range(NS)]; mag = [sum(s) for s in sp]
    for num, den in ((5, 4), (3, 2), (2, 1)):     # exp(2K) = num/den
        w2 = Fr(num, den)
        intra = [w2**(sum(1 for i in range(A) if s[i] == s[(i+1) % A])) for s in sp]
        T = [[w2**sum(1 for i in range(A) if a[i] == b[i]) for b in sp] for a in sp]
        def prop(v): return [intra[b]*sum(v[a]*T[a][b] for a in range(NS)) for b in range(NS)]
        N = 9; L = [intra[:]]
        for _ in range(N-1): L.append(prop(L[-1]))
        Zt = sum(L[-1]); back = [[Fr(1)]*NS]
        for _ in range(N-1): back.append([sum(T[a][b]*intra[b]*back[-1][b] for b in range(NS)) for a in range(NS)])
        def H(i, k):
            v = [mag[s]*L[i][s] for s in range(NS)]
            for _ in range(k-i): v = prop(v)
            return sum(v[s]*mag[s]*back[N-1-k][s] for s in range(NS))/Zt/A
        c = 4
        for i in range(0, 4):
            for k in range(5, 9):
                r = H(c, c)*H(i, k)/(H(i, c)*H(c, k)); need(3, r <= 2, 'plane sums')
                ring_worst = max(ring_worst, r); m += 1
        ctrl = max(ctrl, ring_worst)
    need(3, ctrl > 1, 'negative control 3 did not fail')
    say(f'  exact: prediction lemma on {n} graphs, largest ratio {float(worst):.4f}; plane sums, {m} triples, largest H(0)H(n+m)/(H(n)H(m)) = {float(ring_worst):.4f} (allowed 2)')
    say(f'  negative control: constant 1 in place of 2 is violated ({float(ctrl):.4f} > 1)')

# ---------------------------------------------------------------- CLAIM 4
def Aprime(d): return 3*(4*d*math.factorial(d)*25**d+1)
def cd(d): return Fr(1, 16*83**3*Aprime(d))

def claim4():
    # rational enclosure of e
    s = sum(Fr(1, math.factorial(k)) for k in range(25)); e_lo, e_hi = s, s+Fr(2, math.factorial(25))
    gap_lo = 1/(2*e_hi)-1/e_lo**2          # lower bound of 1/(2e)-exp(-2)
    need(4, Fr(4, 83) < gap_lo, '4/83 < 1/(2e)-1/e^2')
    need(4, not Fr(4, 82) < 1/(2*e_lo)-1/e_hi**2, 'negative control 4a did not fail')
    need(4, Fr(1, 83) < 1, 'chi step')
    # printed constants: c_3 >= 3.2e-14, 2c_3 >= 6.4e-14, c_2 >= 3.3e-12
    need(4, Aprime(3) == 3375003 and Aprime(2) == 30003, 'A values')
    need(4, cd(3) >= Fr(32, 10**15) and 2*cd(3) >= Fr(64, 10**15) and cd(2) >= Fr(36, 10**13), 'printed c_d')
    # four points: two pairings contain a pair at distance >= D/2 (exhaustive)
    pts2 = list(itertools.product(range(4), repeat=2)); cnt = 0
    dist = lambda a, b: max(abs(p-q) for p, q in zip(a, b))
    def pair_ok(P):
        D = max(dist(a, b) for a, b in itertools.combinations(P, 2))
        pr = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
        return sum(2*max(dist(P[a], P[b]), dist(P[c], P[d])) >= D for a, b, c, d in pr) >= 2
    for P in itertools.product(pts2, repeat=3):
        cnt += 1; need(4, pair_ok(((0, 0),)+P) , 'pairings')
    for P in itertools.product(range(12), repeat=3):
        cnt += 1; need(4, pair_ok(((0,),)+tuple((p,) for p in P)), 'pairings 1d')
    # moment lemma: sum n^d q^n <= d! (1-q)^(-d-1), exact through Eulerian polynomials
    for d in range(1, 7):
        eu = [sum((-1)**j*math.comb(d+1, j)*(k+1-j)**d for j in range(k+1)) for k in range(d)]
        need(4, sum(eu) == math.factorial(d) and min(eu) >= 0, 'Eulerian')
    # growth inequality on the infinite chain (closed forms, 30 digits) and on cylinders
    mp.mp.dps = 30; g1 = mp.mpf(0)
    for k in range(1, 60):
        b = mp.mpf(k)/20; chi = mp.exp(2*b); u4 = 3*mp.exp(6*b)-mp.exp(2*b)
        q = (2*b*chi)/((u4/2)**(mp.mpf(1)/3)*chi**(mp.mpf(2)/3)); g1 = max(g1, q); need(4, q <= 1, 'chain growth')
    g2 = 0.; ir = 0.; cx = 0.
    for A in (3, 4, 5, 6):
        NS = 1 << A; sp = np.array([[1. if s >> i & 1 else -1. for i in range(A)] for s in range(NS)]); M = sp.sum(1)
        en = (sp*np.roll(sp, 1, axis=1)).sum(1); X = sp@sp.T
        for b in (.1, .2, .3, .4, .5):
            def top(bb): return np.linalg.eigh(np.exp(bb*X+bb*(en[None]+en[:, None])/2))
            def stat(bb):
                ev, U = top(bb); o = U[:, -1]; q = ev/ev[-1]; q[-1] = 0
                c = U.T@(M*o); mu = c**2/A; chi = (mu*(1+q)/(1-q)).sum()
                return ev, U, q, mu, chi
            ev, U, q, mu, chi = stat(b); xi = -1/math.log(q[mu > 1e-12].max())
            dchi = (stat(b+1e-5)[4]-stat(b-1e-5)[4])/2e-5*b
            # u4 per site from a long periodic power series of the top eigenvalue in h (perturbation theory)
            l0 = ev[-1]; Tn = [email redacted](ev)@U.T/l0; D = [np.diag((M/2)**k/math.factorial(k)) for k in range(5)]
            V = [sum(D[i]@Tn@D[k-i] for i in range(k+1)) for k in range(5)]
            o = U[:, -1]; psi = [o]; lam = [1.]
            Rs = U[:, :-1]@np.diag(1/(1-ev[:-1]/l0))@U[:, :-1].T
            for k in range(1, 5):
                rhs = sum(V[i]@psi[k-i] for i in range(1, k+1)); lk = o@rhs
                rhs = rhs-sum(lam[i]*psi[k-i] for i in range(1, k)); lam.append(lk); psi.append(Rs@rhs)
            # log(1+l2 h^2+l4 h^4): chi = 2 l2/A, u4 = 24 (l4-l2^2/2)/A
            chi2 = 2*lam[2]/A; u4 = 24*(lam[4]-lam[2]**2/2)/A
            need(4, abs(chi2-chi) < 1e-7*chi, 'two ways for chi')
            g = dchi/((-u4/2)**(1/3)*chi**(2/3)); g2 = max(g2, g); need(4, g <= 1, 'cylinder growth')
            f = (mu*(1-q)).sum()*2*b; ir = max(ir, f); need(4, f <= 1+1e-9, 'H(0)-H(1) <= 1/(2J)')
            f = chi*b/(1+xi)**2; cx = max(cx, f); need(4, f <= 1, 'chi <= (1+xi)^2/J')
    say(f'  exact: 4/83 < 1/(2e)-1/e^2; A_2=30003, A_3=3375003; {cnt} four-point sets; moment lemma d<=6')
    say(f'  c_2 >= 3.6e-12, c_3 >= 3.2e-14 (exact comparison). Negative control: 4/82 fails')
    say(f'  float test: growth ratio {mp.nstr(g1,6)} on the chain, {g2:.4f} on cylinders; 2J(H(0)-H(1)) <= {ir:.4f}; J chi/(1+xi)^2 <= {cx:.4f}')

# ---------------------------------------------------------------- CLAIM 5
def claim5():
    mp.mp.dps = 40; w = mp.mpf(0); wc = mp.mpf(0); n = 0
    m = lambda b, h: mp.sinh(h)/mp.sqrt(mp.sinh(h)**2+mp.exp(-4*b))
    for b in ('.1', '.5', '1', '2'):
        for h in ('.001', '.03', '.3', '1', '3'):
            b_, h_ = mp.mpf(b), mp.mpf(h); M = m(b_, h_)
            mh = mp.diff(lambda t: m(b_, t), h_); mhh = mp.diff(lambda t: m(b_, t), h_, 2); mb = mp.diff(lambda t: m(t, h_), b_)
            q = 2*(h_*mh+b_*mb)**3/(-M*M*mhh); w = max(w, q); need(5, q <= 1, 'field inequality chain')
    # complete graphs (K = beta/N) and the chain: M(u+t,h0) <= e M(u,2h0), h0 = sqrt(2) t^(3/2), t = log ratio
    def cw(N):
        S = np.arange(-N, N+1, 2.); lg = np.array([math.lgamma(N+1)-math.lgamma((N+s)/2+1)-math.lgamma((N-s)/2+1) for s in S])
        def M(b, h):
            l = lg+b*S**2/(2*N)+h*S; p = np.exp(l-l.max()); return (p*S).sum()/p.sum()/N
        return M
    for M in (cw(20), cw(200), cw(2000), lambda b, h: float(m(mp.mpf(b), mp.mpf(h)))):
        for b in (.3, .8, .95, 1., 1.1, 1.6):
            for t in (.003, .03, .1, .3, 1.):
                h0 = math.sqrt(2)*t**1.5; q = M(b*math.exp(t), h0)/(math.e*M(b, 2*h0)); wc = max(wc, q); n += 1
                need(5, q <= 1, 'comparison')
    # exponent constants: kappa^(1/3) 4^(1/3) h0^(-2/3) t = 1 at h0 = 2 sqrt(kappa) t^(3/2): cube of the left side
    for kap in (Fr(1, 2), Fr(1), Fr(7, 3)): need(5, kap*4/(4*kap) == 1, 'constant')
    # phi^4 field form, one site: -M^2 M_hh >= lambda (-M_r)^3
    wp = mp.mpf(0); mp.mp.dps = 25
    for lam, r, h in ((.01, 1, .5), (1, 1, .3), (1, -2, .1), (10, 0, 1), (.1, 1, 2)):
        g = lambda k: mp.quad(lambda t: t**k*mp.exp(-lam*t**4/24-r*t*t/2+h*t), [-30, -10, -5, -2, 0, 2, 5, 10, 30])
        z = g(0); a = [g(k)/z for k in range(4)]
        k3 = a[3]-3*a[2]*a[1]+2*a[1]**3; mr = -(a[3]-a[2]*a[1])/2
        q = lam*(-mr)**3/(-a[1]**2*k3); wp = max(wp, q); need(5, q <= 1, 'phi4 field form')
        if lam == .01: need(5, 1.1*q > 1, 'negative control 5 did not fail'); qc = q
    say(f'  float test: field inequality, ratio {mp.nstr(w,6)} (chain), {mp.nstr(wp,6)} (phi^4 site); comparison on {n} cases, largest ratio {float(wc):.4f}')
    say(f'  negative control: 1.1 lambda is violated in the field form ({mp.nstr(1.1*qc,6)} > 1)')

TITLE = {1: 'cubic inequality for Ising: identities exact, inequality exact on instances',
         2: 'cubic inequality for lattice phi^4: tested on chains, block limit of the constant tested',
         3: 'q(n+m) <= 2 q(n) q(m): prediction lemma and plane sums exact on instances',
         4: 'main theorem: explicit constants and finite lemmas exact, analytic lemmas tested',
         5: 'magnetization comparison: constants exact, inequality tested on examples'}
if __name__ == '__main__':
    ok = True
    for k, fn in enumerate((claim1, claim2, claim3, claim4, claim5), 1):
        fn(); good = not bad[k]; ok &= good
        say(f'CLAIM {k}: {"PASS" if good else "FAIL"} ({TITLE[k]})')
        if not good: say('   problems: '+'; '.join(sorted(set(bad[k])))[:600])
    say('The theorems rest on the written proofs in proof.md. PASS refers to the checks named in each line.')
    print(f'time {time.time()-T0:.0f} s', file=sys.stderr)
    sys.exit(0 if ok else 1)
E
cd out; time OMP_NUM_THREADS=1 timeout 110 python3 -I verify.py > ../runs/v1.log 2>&1; tail -40 ../runs/v1.log | cut -c1-500; ls ../notes_plan_review.md 2>/dev/null; date -u

description:
Write the checker and run it once

timeout:
120000
````

### TOOL RESULT  2026-12-31T08:54:38

````
real	0m3.900s
user	0m3.666s
sys	0m0.232s
  exact: 48 deletion steps, three identities each; 60 instances of (K), largest ratio <= 1.0
  negative control: constant 1.05 is violated (ratio 1.0500 > 1)
CLAIM 1: PASS (cubic inequality for Ising: identities exact, inequality exact on instances)
  float test: 105 resolved phi^4 chains (1 to 8 sites), 0 unresolved and not counted, largest ratio 1.000000
  one site, 30 digits: largest ratio 0.99992971; block limit error 0.0103 (N=100) to 0.0011 (N=6400)
  negative control: 1.05 lambda is violated at lambda=0.01, r=1 (ratio 1.04993 > 1)
CLAIM 2: PASS (cubic inequality for lattice phi^4: tested on chains, block limit of the constant tested)
  exact: prediction lemma on 60 graphs, largest ratio 0.5823; plane sums, 48 triples, largest H(0)H(n+m)/(H(n)H(m)) = 1.0011 (allowed 2)
  negative control: constant 1 in place of 2 is violated (1.0011 > 1)
CLAIM 3: PASS (q(n+m) <= 2 q(n) q(m): prediction lemma and plane sums exact on instances)
  exact: 4/83 < 1/(2e)-1/e^2; A_2=30003, A_3=3375003; 5824 four-point sets; moment lemma d<=6
  c_2 >= 3.6e-12, c_3 >= 3.2e-14 (exact comparison). Negative control: 4/82 fails
  float test: growth ratio 0.484755 on the chain, 0.6939 on cylinders; 2J(H(0)-H(1)) <= 0.6194; J chi/(1+xi)^2 <= 0.4376
CLAIM 4: PASS (main theorem: explicit constants and finite lemmas exact, analytic lemmas tested)
  float test: field inequality, ratio 0.994395 (chain), 0.999907 (phi^4 site); comparison on 120 cases, largest ratio 0.3928
  negative control: 1.1 lambda is violated in the field form (1.0999 > 1)
CLAIM 5: PASS (magnetization comparison: constants exact, inequality tested on examples)
The theorems rest on the written proofs in proof.md. PASS refers to the checks named in each line.
time 4 s
Thu Dec 31 08:54:38 UTC 2026
````

### TOOL CALL Bash  2026-12-31T08:55:00

````
command:
cd /TOOLS; (timeout 60 python3 -I read_paper.py 1912.07973 --grep "Lebowitz" | cut -c1-420 | head -14; timeout 60 python3 -I read_paper.py 1912.07973 --grep "Griffiths" | cut -c1-420 | head -12) > /tmp/a1 2>&1 & (timeout 60 python3 -I read_paper.py 2208.00864 --grep "GHS" | cut -c1-420 | head -10; timeout 60 python3 -I read_paper.py 2208.00864 --grep "Griffiths" | cut -c1-350 | head -12;  timeout 60 python3 -I read_paper.py 2208.00864 --grep "Lebowitz" | cut -c1-350 | head -10) > /tmp/a2 2>&1 & (timeout 60 python3 -I read_paper.py 2510.17637 | head -5 | cut -c1-900) >/tmp/a3 2>&1 & wait 2>/dev/null; cat /tmp/a1; echo =====; cat /tmp/a2; echo ====; cat /tmp/a3

description:
Find opened sources for the classical correlation inequalities
````

### TOOL RESULT  2026-12-31T08:55:01

````
3052: J.L. Lebowitz, GHS and other inequalities ,
  259: through weak limits the statement is extended to systems of variables whose a-priori single spin distribution belongs to the Griffiths-Simon (G-S) class.
  343: In the next section, we present the Griffiths-Simon construction of random variables which can be obtained as local aggregates of ferromagnetically coupled Ising spins. It yields a useful link between the $\phi^{4}$ and Ising variables.
  344: Following that, in Section 3 we present the basics of Ising models’ random current representation, and the intuition based on random walk intersection probabilities. Section 4 contains a conditional proof of the improved tree diagram bound at criticality, derived under a power-law decay assumption o
  346: ## 2 The Griffiths-Simon class of measures
  350: In one direction one has ( 1.20 ) and the implications mentioned next to it. However, in this work we shall make use of another relation, which permits us to apply tools which are initially developed for general Ising models to the study of the $\varphi^{4}$ functional integral. This relation is bas
  354: A probability measure on $\rho(d\varphi)$ on $\mathbb{R}$ is said to belong to the Griffiths-Simon (GS) class if either of the following conditions is satisfied
  369: A random variable is said to be of Griffiths-Simon type if its probability distribution is in the GS class.
  372: Griffiths [ 23 ]
  373: for a proof that the Ising model’s Lee-Yang property as well as the Griffiths correlation inequalities hold also for a broader class of similar models with other notable spin variables. Subsequently, Simon and Griffiths [ 45 ] pointed out that upon taking weak limits this can be extended to cover al
  465: The switching lemma appeared as a combinatorial identity in Griffiths-Hurst-Sherman’s derivation of the GHS inequality [ 24 ] . Its greater potential for the geometrization of the correlation functions was developed in [ 1 ] , and works which followed. In this paper, we employ two generalizations of
  823: To bound the probability of $F_{2}$, condition on $\Gamma(\mathbf{n}_{1})$. The remaining current in $\mathbf{n}_{1}$ is a sourceless current with depleted coupling constants (see [ 3 , 12 , 13 ] for details on this type of reasoning). The probability that some $v\in\partial\Lambda_{n}$ and $w\in\pa
 1479: This statement is a mild extension of Simon’s inequality which was originally formulated for the n.n.f. Ising models [ 44 ] . Being spin-dimension balanced, it is valid also for the Griffiths-Simon class of variables and more general pair interactions 5 5
=====
   54: We tried to respect the timing of the appearance of the different notions pertaining to the model, and avoided as much as possible some tempting anachronisms. As a result, certain readers may be surprised by some statements, knowing that simpler and more natural versions exist nowadays. Also, the la
  326: GHS’s inequality [ 59 ] : for $h\geq 0$ and $x\in G$,
  172: We do not consider the magnetization $m^{*}(\beta)$ but rather the correlation $\langle\sigma_{0}\sigma_{\mathbf{g}}\rangle_{\Lambda_{n}^{+},\beta,0}$, where $\Lambda_{n}^{+}$ is the graph $\Lambda_{n}$ plus a vertex $\mathbf{g}$, sometimes referred to as Griffiths’ “ghost” vertex, connected to all 
  308: To tackle such questions, mathematical physicists started proving what we now call correlation inequalities using combinatorial arguments. Among the first such examples are Griffiths’ inequalities [ 57 ] : for every $\beta,h\geq 0$ and every $A,B\subset V$,
  408: What is now known as the universality hypothesis was explicitly formulated in parallel by Robert B. Griffiths and Kadanoff in 1971 [ 58 , 74 ] . Roughly speaking, it states that the critical properties of a physical system only depend on
  594: The Ising model can be thought of as a limiting case of a $\phi^{4}$ lattice model as it is obtained by letting $\lambda=b/2$ tend to infinity (the limit of the measures $\rho$ then for
[... 1483 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:55:04

````
command:
cd /WORK/PC-8200016; timeout 40 python3 -I work/get.py "p8921.md=https://raw.githubusercontent.com/wwwbxy123/physics-commons-solutions/53d89419b7f62ead7185a0e46953afbc51c5554b/pc-10886-p4/proof.md" "sgs.html=https://link.springer.com/article/10.1007/BF01645626" "wang.txt=https://hexagonmath.org/pdf/2612.07776v1"; grep -n "Theorem 2\|m_f(beta,h)\|m_f(\\\\beta" dl/s1/p8921.md | cut -c1-300 | head; python3 -I - <<'E'
import re,html
h=open('dl/s1/hex.html',errors='ignore').read()
t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S); t=html.unescape(re.sub(r'<[^>]+>',' ',t)); t=re.sub(r'\s+',' ',t)
print(len(t)); print(t[:2600])
i=[m.start() for m in re.finditer('Theorem 9.1',h)]; print('9.1 hits',len(i))
s=re.sub(r'<[^>]+>',' ',open('dl/s1/sgs.html',errors='ignore').read()) ; k=s.find('Abstract'); print(re.sub(r'\s+',' ',s[k:k+900]))
E

description:
Read the abstracts of the closest and classical sources
````

### TOOL RESULT  2026-12-31T08:55:06

````
('p8921.md', 222872, b'# An explicit anomalous-decay exponent $\\eta_0 = 10^{-11}$ f')
('sgs.html', 240090, b'\n\n<!DOCTYPE html>\n<html lang="en" class="no-js">\n    <head>\n')
('wang.txt', 507005, b'%PDF-1.7\n%\xbf\xf7\xa2\xfe\n1 0 obj\n<< /Type /ObjStm /Length 4531 /Filter')
42:Theorems 1 and 2 are proved below for the isotropic nearest-neighbour Ising ferromagnet on $\mathbb{Z}^3$ with no external theorem premises other than standard calculus, measure theory, and the spectral theorem for bounded self-adjoint operators, and with no assumption of a scaling limit, conform
55:**Theorem 2 (Explicit correlation-length, critical-isotherm, and block-spin bounds).** *For the isotropic nearest-neighbour Ising ferromagnet on $\mathbb{Z}^3$ with $\eta_0 = 10^{-11}$:*
70:**Corollary 1.1 (Transfer to $\beta_c$, unique Gibbs state, and lower/upper critical exponents).** *Using [DCT16, Theorem 2.1(2)] (originally proved on $\mathbb{Z}^d$ in [ABF87]), we have $\beta_\chi = \beta_c \in [\frac{1}{6}, \frac{13}{16}]$, so all conclusions of Theorems 1 and 2 hold with $\b
80:- **Relation to qualitative December 2026 preprints.** Several unrefereed December 2026 preprints establish qualitative strict anomalous decay ($\eta_0 > 0$ with no explicit numerical value) for the critical 3D nearest-neighbour Ising model: Shmalo [Shm26a, Theorem 1] (via compactness), Wang [Wan
95:Thus $L \le \max(L_0, M_0 r) \le L_0 r$. Because $L_0^{2\eta_0} = 10^{2 \times 10^{-9}} < 1.001$, the resulting constants in Theorem 1 are modest. Left-continuity of $G_\beta$ extends items 1–3 to $\beta = \beta_\chi$. Section 7 derives Theorem 2 and Corollary 1.1.
104:| Theorem 2 | `new` | Explicit numerical bounds on $\xi_2, \xi_{\mathrm{exp}}$ (exponent $1/(2-\eta_0)$), $m_{\mathrm{f}}, m_+$ (exponent $(1+\eta_0)/(5-\eta_0)$, $C_m = 10^6$), and block-spin large deviations ($c_{\mathrm{LD}} = 10^{-32}$). Individual classical inputs $\chi(\beta) \ge (6(\beta_
130:| Lemma 7.1 | `generalization/refinement` | Combines classical $\xi_2 \le \xi_{\mathrm{exp}}$ (cf. [Sok81]) with Theorem 1(4) to prove Theorem 2(a). |
777:## 7. Proof of Theorem 2 and Corollary 1.1
779:### 7.1. Correlation lengths (Theorem 2(a))
781:**Lemma 7.1.** *Theorem 2(a) holds (including existence of $m_{\mathrm{exp}}(\beta) \in (0, \infty)$ for $0 < \beta < \beta_\chi$).*
9533
 Integer thresholds and the Lee–Yang edge of the cubic Ising model · Hexagon Skip to main content HEXAGON beta Submit Guidelines About Who we are Sign in Physics / math-ph — Mathematical Physics / hexagon: 2612.07776 v 1 Integer thresholds and the Lee–Yang edge of the cubic Ising model Primarily AI-generated text Human understanding: all parts math-ph — Mathematical Physics math.PR — Probability Contributed by Yunkang Wang ↗ Version 1 / Dec 25, 2026 / HEX 1.0 Overview Provenance Tools References 34 History View PDF Download source Browse source files versions 1 Abstract We study the strong-field coefficients of the nearest-neighbour ferromagnetic Ising model on Z 3 \mathbb Z^3 Z 3 . At order n n n in sech ⁡ 2 h \operatorname{sech}^2 h sech 2 h , Hou's bond-polynomial representation gives a monotone Bernstein row of degree 6 n 6n 6 n in p = 1 − e − 2 K p=1-e^{-2K} p = 1 − e − 2 K . We interpret this row as the distribution function of an integer threshold. Deleting one bond yields a positive renewal series for a second array. A comparison between the arrays and an equal-weight moment estimate then give a uniform O ( log ⁡ 2 ( 2 n ) ) O(\log^2(2n)) O ( lo g 2 ( 2 n )) error in the logarithm of every positive entry, including the extreme ranks. The rate function and the Lee–Yang edge determine one another by a pair of variational formulae. A finite-graph differential inequality controls the change of magnetisation across the binomial averaging window. At criticality, one entry per row determines, and is determined by, the critical isotherm at the level of logarithmic exponents and regular variation. We also derive an Euler product with nonne
[... 1330 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T08:55:11

````
command:
cd /WORK/PC-8200016; C=/PAPERS; sed -n '55,68p' dl/s1/p8921.md | cut -c1-700; sed -n '30,41p' dl/s1/p8921.md | cut -c1-500; sed -n '308,332p' $C/2208.00864.txt | cut -c1-400; grep -n "truncated\|U_{4}" $C/1912.07973.txt | cut -c1-300 | head -12; grep -n -i "lebowitz" $C/2404.05700.txt | cut -c1-300 | head; grep -n "chi_{\?(\?\\\\beta,R\|chi_{\\\\beta,R}" dl/s1/p8921.md | head -4 | cut -c1-400; ls notes_plan_review.md 2>/dev/null; date -u

description:
Check exact statements and conventions in the cited sources
````

### TOOL RESULT  2026-12-31T08:55:11

````
**Theorem 2 (Explicit correlation-length, critical-isotherm, and block-spin bounds).** *For the isotropic nearest-neighbour Ising ferromagnet on $\mathbb{Z}^3$ with $\eta_0 = 10^{-11}$:*

*(a) (Correlation lengths.) For all $0 \le \beta < \beta_\chi$,*
$$\chi(\beta) \ge \frac{1}{6(\beta_\chi - \beta)}, \qquad \chi(\beta) \le 32 \max\bigl(1, \xi_2(\beta)\bigr)^{2 - \eta_0}, \qquad \xi_2(\beta) \le \xi_{\mathrm{exp}}(\beta).$$
*Moreover, for all $\beta$ with $0 < \beta_\chi - \beta \le \frac{1}{192}$,*
$$\xi_{\mathrm{exp}}(\beta) \ge \xi_2(\beta) \ge \frac{1}{14}\, (\beta_\chi - \beta)^{-1/(2 - \eta_0)}, \qquad \frac{1}{2 - \eta_0} = \frac{100000000000}{199999999999} = \frac{1}{2} + \frac{1}{4 \times 10^{11} - 2}.$$

*(b) (Critical isotherm and $\beta_\chi \le \beta_c$.) For all $0 \le \beta \le \beta_\chi$ and all $h \in (0, 1]$,*
$$0 \le m_{\mathrm{f}}(\beta, h) \le m_+(\beta, h) \le 10^6\, h^{(1 + \eta_0)/(5 - \eta_0)}, \qquad \frac{5 - \eta_0}{1 + \eta_0} = \frac{499999999999}{100000000001} = 5 - \frac{6}{10^{11} + 1}.$$
*In particular, $m_+(\beta, 0) = 0$ for all $0 \le \beta \le \beta_\chi$, so $\beta_\chi \le \beta_c$.*

*(c) (Block-spin large deviations.) For all $0 \le \beta \le \beta_\chi$, every nonempty finite subset $I \subset \mathbb{Z}^3$, and all $v \in (0, 1]$, with $S_I := \sum_{x \in I} \sigma_x$,*
$$\mu_\beta(S_I \ge v \lvert I \rvert) \le \exp\!\left(-10^{-32}\, \lvert I \rvert\, v^{6/(1 + \eta_0)}\right), \qquad \frac{6}{1 + \eta_0} = \frac{600000000000}{100000000001},$$
*and by spin-flip symmetry $\mu_\beta(\lvert S_I \rvert \ge v \lvert I \rvert) \le 2 \exp(-10^{-32} \lvert I \rvert v^{6/(1 + \eta_0)})$.*
Since $G_\beta$ is real and even, $F_\beta$ is real, continuous, $2\pi$-periodic, and even in each coordinate, and invariant under coordinate permutations. For $0 \le \beta < \beta_\chi$, Lemma 2.2 gives exponential decay of $G_\beta$, so the second-moment correlation length $\xi_2(\beta) \in [0, \infty)$ is well-defined by
$$\xi_2(\beta)^2 := \frac{1}{6 \chi(\beta)} \sum_{x \in \mathbb{Z}^3} \lVert x \rVert_2^2 G_\beta(x).$$
For $0 < \beta < \beta_\chi$, Lemma 7.1 shows that the inverse exponential correlation length $m_{\mathrm{exp}}(\beta) := \lim_{n \to \infty} (-n^{-1} \log g_\beta(n))$ exists in $(0, \infty)$; set $\xi_{\mathrm{exp}}(\beta) := 1 / m_{\mathrm{exp}}(\beta)$, and set $\xi_{\mathrm{exp}}(0) := 0$ (matching $\xi_2(0) = 0$). Throughout, $\log$ denotes the natural logarithm, $x_+ := \max(x, 0)$, $x_- := \max(-x, 0)$ (so $x = x_+ - x_-$), and the convention $0^0 := 1$ is used in power-series expansions

For any four-point functional in a zero-field Ising measure, write
$$J(x_1, x_2, x_3, x_4) := \frac{1}{2}\Bigl(G(x_1, x_2) G(x_3, x_4) + G(x_1, x_3) G(x_2, x_4) + G(x_1, x_4) G(x_2, x_3) - \langle \sigma_{x_1} \sigma_{x_2} \sigma_{x_3} \sigma_{x_4} \rangle\Bigr),$$
which is $-\frac{1}{2} U_4(x_1, x_2, x_3, x_4)$ in terms of the truncated four-point function $U_4$, and extend $J$ by multilinearity to finitely supported real functions $f_1, f_2, f_3, f_4$.

### 1.2. Main results

Fix the explicit rational exponent
$$\eta_0 := 10^{-11}.$$
To tackle such questions, mathematical physicists started proving what we now call correlation inequalities using combinatorial arguments. Among the first such examples are Griffiths’ inequalities [ 57 ] : for every $\beta,h\geq 0$ and every $A,B\subset V$,

$\langle\sigma_{A}\rangle_{G,\beta,h}\geq 0\qquad\text{ and }\qquad\langle\sigma_{A}\sigma_{B}\rangle_{G,\beta,h}\geq\langle\sigma_{A}\rangle_{G,\beta,h}\langle\sigma_{B}\rangle_{G,\beta,h}.$

(4.1)

A byproduct of the second inequality when applied to $B=\{x,y\}$ and summed over all edges $\{x,y\}$, is that correlations $\langle\sigma_{A}\rangle_{G,\beta,h}$ are increasing in $\beta$ (and also in $G$ with a little bit of additional work). One may derive the same for the spontaneous magnetisation $m^{*}(\beta)$, so that the definition of $\beta_{c}$ can now be rephrased as

$\beta_{c}=\inf\{\beta\geq 0:m^
[... 3587 more characters cut ...]
````

## ASSISTANT  2026-12-31T08:55:31

The cited statements check out. #8921 also has χ ≤ 32 max(1, ξ₂)^(2−η₀), so for d=3 Ising the exponent moves strictly above 3/5. I'm writing the full proof now.

### TOOL CALL Bash  2026-12-31T08:58:02

````
command:
cd /WORK/PC-8200016; cat > out/proof.md <<'E'
# The correlation length exponent is at least 3/(d+2) for the Ising model and for lattice phi^4 at every coupling

The engine is the cubic inequality of Yunkang Wang (hexagon 2612.07776, Theorem 9.1, 25 December 2026) in the local form of #10056 (file thermal.md, (D2)). The doubling of plane sums is due to Shuyang Xu (Zenodo 25594436, also #10056). Both are proved again here, so that the text can be checked alone. New are the phi^4 inequality with its tree-level constant (Theorem 2), the main theorem below the critical point without any critical input (Theorem 4), its uniformity in the lattice spacing (Corollary 4.3), and the comparison of magnetizations (Theorem 5).

## 0. Models, notation, results

**Models.** All graphs are finite until Section 4. Couplings are $J_{xy}=J_{yx}\ge0$, zero on the diagonal, and each edge is counted once.

- *Ising*: $s_x=\pm1$ with weight $\exp(\sum_{\{x,y\}}K_{xy}s_xs_y+\sum_x a_xs_x)$.
- *phi^4*: $\varphi_x\in\mathbb R$ with weight $\exp(-\sum_x(\lambda\varphi_x^4/24+r\varphi_x^2/2)+\sum_{\{x,y\}}J_{xy}\varphi_x\varphi_y+h\sum_x\varphi_x)$, where $\lambda>0$ and $r\in\mathbb R$.

On $\mathbb Z^d$ only nearest neighbours interact, with $J=\beta$ for Ising and $J=1$ for phi^4. With the kinetic term $\frac12(\varphi_x-\varphi_y)^2$ the mass term is $r-2d$. The letter $\varphi$ also denotes the Ising spin when both models are treated together. $U_3,U_4$ are joint cumulants. At zero field $U_4(Y,Y,Y,Y)=\langle Y^4\rangle-3\langle Y^2\rangle^2$.

**One parameter.** Put $u=\log\beta$, $\kappa=\frac12$ for Ising, and $u=-r$, $\kappa=1/\lambda$ for phi^4. Both models become more ordered as $u$ grows. On $\mathbb Z^d$, at zero field, with free boundary conditions:

- $G(x)=\langle\varphi_0\varphi_x\rangle$ is the limit over boxes, $\chi=\sum_xG(x)$, and $u_c=\sup\{u:\chi(u)<\infty\}$. So $u_c=\log\beta_c$, or $u_c=-r_c(\lambda)$.
- $H(n)=\sum_{y\in\mathbb Z^{d-1}}G((n,y))$, $q(n)=H(n)/H(0)$, and $\xi=-1/\log a$ with $a=\lim_n H(n)^{1/n}$. Section 4 shows that the limit exists, that $0<a<1$ for $u<u_c$, and that $\xi$ is the usual correlation length $-\lim n/\log G(ne_1)$.

**Theorem 1 (cubic inequality, Ising).** Finite graph, zero field, $f\ge0$, $Y=\sum f_js_j$, $h_j=\langle s_jY\rangle$ and
$$s'_j=f_jh_j+\tfrac12\sum_iK_{ij}\,\mathrm{Cov}(s_is_j,Y^2)\ge0 .$$
Then $\sum_{j:h_j>0}(s'_j)^3/h_j^2\le-\frac12U_4(Y,Y,Y,Y)$, and $s'_j=0$ if $h_j=0$.

**Theorem 2 (cubic inequality, phi^4).** Finite graph, zero field, any $J_{xy}\ge0$, any $\lambda_x>0$ and $r_x\in\mathbb R$ that may depend on the site, $f\ge0$, $Y=\sum f_x\varphi_x$. With $D_x=\frac12\mathrm{Cov}(\varphi_x^2,Y^2)=-\partial\langle Y^2\rangle/\partial r_x\ge0$,
$$-U_4(Y,Y,Y,Y)\ \ge\ \sum_{x:\langle\varphi_xY\rangle>0}\lambda_x\,\frac{D_x^3}{\langle\varphi_xY\rangle^2}.$$
The constant 1 in front of $\lambda_x$ is optimal. Consequently $-u_4\ge\lambda(-\partial_r\chi)^3/\chi^2$ on a finite transitive graph.

**Theorem 3 (plane sums).** For $u<u_c$ and $n,m\ge1$: $q(n+m)\le2q(n)q(m)$.

**Theorem 4 (main theorem).** Let $d\ge2$, $A'_d=3(4d\,d!\,25^d+1)$ and $c_d=1/(16\cdot83^3A'_d)$. For every $u<u_c$, for Ising and for phi^4 with every $\lambda>0$,
$$\kappa\,(u_c-u)^3\,\chi(u)\,(1+\xi(u))^d\ \ge\ c_d ,\qquad \chi(u)\le\frac{(1+\xi(u))^2}{J}. \tag{0.1}$$
Hence, for all $0<\beta<\beta_c$ and for all $\lambda>0$, $r>r_c(\lambda)$ respectively,
$$1+\xi\ \ge\ (2c_d\,\beta)^{\frac1{d+2}}\Big(\log\frac{\beta_c}{\beta}\Big)^{-\frac3{d+2}},\qquad 1+\xi\ \ge\ (c_d\,\lambda)^{\frac1{d+2}}\,(r-r_c)^{-\frac3{d+2}}. \tag{0.2}$$
So $\liminf\,\log\xi/\log(1/|u_c-u|)\ge3/(d+2)$ at the critical point. This is $3/5$ in $d=3$ and $3/4$ in $d=2$. Here $c_3\ge3.2\cdot10^{-14}$ and $c_2\ge3.6\cdot10^{-12}$.

**Theorem 5 (magnetization).** Let $d\ge1$ and let $m(u,h)$ be the magnetization per site in the field $h>0$, $m_+(u)=\lim_{h\downarrow0}m(u,h)$. For every $u$ and $t>0$,
$$m_+(u+t)\ \le\ e\;m\big(u,\,4\sqrt\kappa\;t^{3/2}\big).$$
For phi^4 this reads $m_+(r-t)\le e\,m(r,4t^{3/2}/\sqrt\lambda)$. For Ising $t=\log(\beta'/\beta)$ and $4\sqrt\kappa=2\sqrt2$.

If $u_c$ is infinite, Theorem 4 says nothing. For Ising with $d\ge2$ it is finite by the Peierls argument. No scaling limit, no existence of an exponent and no numerical input is used.

**Inputs quoted.** (G) Griffiths' inequalities (2208.00864, (4.1)). They give monotonicity of all $\langle\prod\varphi\rangle$ in the couplings, in $u$ and in the domain. (L) $U_4(x,y,z,t)\le0$ at zero field, which is read off from the random current formula (3.14) region of 1912.07973 (display for $U_4^\beta$ in Section 3). (DSS) $\mathrm{Cov}_g(s_x,s_y)\le\langle s_xs_y\rangle_0$ for every real field $g$ (Ding, Song and Sun, 2107.09243, Corollary 1.3). They are stated for Ising. Each passes to phi^4 by Lemma 2.1 below.

## 1. Theorem 1

### 1.1 Deleting a site

Let $F$ be a finite set, $a\in\mathbb R^F$ and $Z_F(a)=\sum_{s}\exp(\frac12\sum K_{ij}s_is_j+\sum a_is_i)$, a plain sum over $\{\pm1\}^F$. For $j\in F$ write $D=F\setminus j$, $t=a_j$, $b=a|_D$, $k=(K_{ij})_{i\in D}\ge0$. Then $Z_F=w_++w_-$ with $w_\pm=e^{\pm t}Z_D(b\pm k)$. Put $p=w_+/Z_F$. The product $w_+w_-$ does not depend on $t$, and $\partial_tp=2p(1-p)$.

For a family of functions $H_F(a)$, one for each induced subgraph, put
$$\mathcal D_jH=\partial_{a_j}H_F(a)-2e^{2t}H_D(b+k)+2e^{-2t}H_D(b-k).$$

**Lemma 1.1.** Suppose $H_\varnothing=0$, each $H_F$ is smooth and odd in $a$, and $\mathcal D_jH\ge0$ for all $F$, all $j\in F$ and all real $a$. Then $H_F(X)\ge0$ for all $X\in[0,\infty)^F$.

*Proof.* We prove by induction on $|F|$ the statement P(F): for $X,P_1,\dots,P_m\in[0,\infty)^F$ and independent signs $\varepsilon_l$ with $E\varepsilon_l\ge0$, $E\,H_F(X+\sum\varepsilon_lP_l)\ge0$. P($\varnothing$) is trivial.

*Step 1, statement Q(F): for fair independent signs and every $j$, $E\,\partial_jH_F(X+\sum\varepsilon_lP_l)\ge0$.* By hypothesis and oddness of $H_D$, with a fair sign $\delta$,
$$\partial_jH_F(a)\ge2e^{2t}H_D(k+b)+2e^{-2t}H_D(k-b)=4E_\delta\big[e^{2\delta t}H_D(k+\delta b)\big].$$
Insert $a=X+\sum\varepsilon_lP_l$ and put $\varepsilon'_l=\delta\varepsilon_l$. The signs $\delta,\varepsilon'_1,\dots,\varepsilon'_m$ are independent and fair. Also $\delta a=\delta X+\sum\varepsilon'_lP_l$. The factor $e^{2\delta t}=e^{2\delta X_j}\prod_le^{2\varepsilon'_lP_{l,j}}$ is a product, so after normalization it changes the law of the signs into independent signs with means $\tanh(2X_j)\ge0$ and $\tanh(2P_{l,j})\ge0$. P(D) with deterministic part $k$ and vectors $X|_D,P_l|_D$ gives Q(F).

*Step 2, P(F).* A sign with mean $\theta\ge0$ is $+1$ with probability $\theta$ and fair with probability $1-\theta$. When it is $+1$ we add $P_l$ to $X$. So it suffices to take fair signs. Then $\phi(\tau)=E\,H_F(\tau X+\sum\varepsilon_lP_l)$ satisfies $\phi(0)=0$ by oddness and symmetry, and $\phi'(\tau)=\sum_jX_jE\,\partial_jH_F\ge0$ by Q(F). So $\phi(1)\ge0$. $\square$

### 1.2 The function H

Fix $f\ge0$ and numbers $v_z\ge0$, restricted to the sites that are present. All means are taken in the field $a$. Put $Y=\sum f_is_i$, $m_i=\langle s_i\rangle$, $C_z=Z^2\mathrm{Cov}(s_z,Y)$,
$$B_z=a_zC_z+\tfrac12\sum_wK_{zw}\,\partial_{a_w}C_z,\qquad H=-\tfrac12Z^2U_3(Y,Y,Y)-3\sum_zv_z^2B_z+2Z^2\Big\langle\sum_zv_z^3s_z\Big\rangle .$$
$C_z$ is even in $a$ and the other pieces are odd. So $H$ is odd, and $H_\varnothing=0$.

**Lemma 1.2.** With $q=\mathrm{Cov}(s_j,Y)$: (i) $q\ge0$ for every real $a$. (ii) $Z^{-2}\mathcal D_j(-\frac12Z^2U_3)=q^3/(1-m_j^2)$. (iii) $\mathcal D_jB_z=C_j$ if $z=j$ and $0$ otherwise. (iv) $Z^{-2}\mathcal D_j(Z^2\langle\sum v_z^3s_z\rangle)=v_j^3(1+m_j^2)$.

*Proof.* Let $E_\pm$ be the measure on $D$ with field $b\pm k$. Under $s_j=\pm1$ the variable $Y$ has mean $y_\pm=E_\pm Y_D\pm f_j$, variance $V_\pm$ and third cumulant $\kappa_\pm$, all independent of $t$. Let $d_1=y_+-y_-$ and $d_2=V_+-V_-$. We use $Z^2p=w_+^2+w_+w_-$, $Z^2(1-p)=w_-^2+w_+w_-$, $Z^2p(1-p)=w_+w_-$.

(i) $q=2p(1-p)d_1$. By induction on the size of the graph, covariances $\mathrm{Cov}(s_i,Y_D)$ are nonnegative at all real fields, so $E_{b'}Y_D$ is nondecreasing in each $b'_i$, and $d_1\ge2f_j\ge0$. For one site $q=f_j(1-m_j^2)\ge0$.

(ii) The law of total cumulance gives $U_3(Y,Y,Y)=p\kappa_++(1-p)\kappa_-+3p(1-p)d_1d_2+p(1-p)(1-2p)d_1^3$. So $Z^2U_3=w_+^2\kappa_++w_-^2\kappa_-+w_+w_-[\kappa_++\kappa_-+3d_1d_2+(1-2p)d_1^3]$. The first two terms have derivatives $\pm2w_\pm^2\kappa_\pm$, and these are exactly the terms subtracted in $\mathcal D_j$. In the bracket only $1-2p$ depends on $t$. Hence $\mathcal D_j(Z^2U_3)=-4w_+w_-p(1-p)d_1^3=-4Z^2p^2(1-p)^2d_1^3=-Z^2q^3/(2p(1-p))$. Since $1-m_j^2=4p(1-p)$, (ii) follows.

(iii) Let $z\ne j$. With $c_\pm$ the covariance of $s_z$ and $Y_D$ under $E_\pm$ and $e$ the difference of the two conditional means of $s_z$, $C_z=w_+^2c_++w_-^2c_-+w_+w_-(c_++c_-+e\,d_1)$. The last term is constant in $t$. With $C_z^D$ the same quantity on $D$,
$$\partial_tC_z=2e^{2t}C^D_z(b+k)-2e^{-2t}C^D_z(b-k),\qquad\partial_t^2C_z=4e^{2t}C^D_z(b+k)+4e^{-2t}C^D_z(b-k). \tag{1.1}$$
Now $\partial_tB_z=a_z\partial_tC_z+\frac12\sum_{w\in D}K_{zw}\partial_w\partial_tC_z+\frac12K_{zj}\partial_t^2C_z$. On $D$ the field at $z$ is $a_z\pm K_{zj}$, so $B^D_z(b\pm k)=(a_z\pm K_{zj})C^D_z(b\pm k)+\frac12\sum_{w\in D}K_{zw}(\partial_wC^D_z)(b\pm k)$. By (1.1) all terms cancel in $\mathcal D_jB_z$. For $z=j$, $C_j=Z^2\cdot2p(1-p)d_1=2w_+w_-d_1$ does not depend on $t$. So $\partial_tB_j=C_j$, and there is no term on $D$.

(iv) For $z\ne j$, $Z^2m_z=w_+^2e_++w_-^2e_-+w_+w_-(e_++e_-)$ with the conditional means $e_\pm$, and $\mathcal D_j$ gives $0$ as before. For $z=j$, $Z^2m_j=w_+^2-w_-^2$ has derivative $2w_+^2+2w_-^2=2Z^2(p^2+(1-p)^2)=Z^2(1+m_j^2)$. $\square$

So, with $v=v_j$, $Z^{-2}\mathcal D_jH=\dfrac{q^3}{1-m_j^2}-3v^2q+2v^3(1+m_j^2)\ge q^3-3v^2q+2v^3=(q-v)^2(q+2v)\ge0$. Lemma 1.1 applies:

**Proposition 1.3.** $H_F(a)\ge0$ for every $a\in[0,\infty)^F$ and all $f,v\ge0$. $\square$

With $v=0$ this contains $U_3(Y,Y,Y)\le0$ for $a\ge0$, which is the GHS inequality along $f$.

### 1.3 End of the proof of Theorem 1

$s'_j\ge0$ by (G). Since $H_F\ge0$ on $[0,\infty)^F$ and $H_F(0)=0$, the derivative of $H_F$ at $0$ in the direction $f$ is nonnegative. At $a=0$, $\partial_fU_3(Y,Y,Y)=U_4(Y,Y,Y,Y)$, $\partial_f\langle s_z\rangle=h_z$, and $U_3$, $\langle s_z\rangle$ and $\partial_wC_z$ vanish. Moreover
$$Z^{-2}\partial_f\partial_{a_w}C_z=2h_wh_z+U_4(s_z,s_w,Y,Y)=\mathrm{Cov}(s_zs_w,Y^2),$$
because $Z^{-2}\partial_f\partial_wZ^2=2h_w$ at $a=0$ and $U_4(s_z,s_w,Y,Y)=\langle s_zs_wY^2\rangle-\langle s_zs_w\rangle\langle Y^2\rangle-2h_zh_w$. So $Z^{-2}\partial_fB_z=s'_z$, and
$$-\tfrac12U_4(Y,Y,Y,Y)\ \ge\ \sum_z\big(3v_z^2s'_z-2v_z^3h_z\big)\qquad\text{for all }v_z\ge0. \tag{1.2}$$
If $h_z=0$ then $s'_z=0$, otherwise $v_z\to\infty$ contradicts (1.2). Take $v_z=s'_z/h_z$ when $h_z>0$ and $0$ otherwise. $\square$

## 2. Theorem 2

**Lemma 2.1 (block spins, after Griffiths and Simon).** Let $s>0$, $b\in\mathbb R$, $N\ge b^2$, $K=(1-bN^{-1/2})/N\ge0$, $c=sN^{-3/4}$. Let $S$ be the sum of $N$ Ising spins that interact pairwise with coupling $K$. Put $\lambda=2/s^4$ and $r=b/s^2$. For finitely many such blocks (with their own $s_x,b_x$), coupled by $c_xc_yJ_{xy}$ between every spin of block $x$ and every spin of block $y$, and with field $c_xh_x$ on the spins of block $x$, all joint moments of $\varphi_x=c_xS_x$ converge as $N\to\infty$ to those of phi^4 with parameters $\lambda_x,r_x,J,h$.

*Proof.* The interaction between blocks is $\sum J_{xy}\varphi_x\varphi_y$ and the field term is $\sum h_x\varphi_x$. The energy inside a block is $\frac12K(S^2-N)$. So the block weight at $S\in\{-N,-N+2,\dots,N\}$ is, up to a constant, $W=2^{-N}\binom N{(N+S)/2}e^{KS^2/2}$. Let $I(\theta)=\frac12[(1+\theta)\log(1+\theta)+(1-\theta)\log(1-\theta)]=\sum_{k\ge1}\theta^{2k}/(2k(2k-1))$. So $I(\theta)\ge\theta^2/2+\theta^4/12$. Since $KS^2/2=S^2/(2N)-bS^2/(2N^{3/2})$ and $S=\varphi N^{3/4}/s$,
$$e^{KS^2/2-NI(S/N)}\le\exp\Big(-\frac{bS^2}{2N^{3/2}}-\frac{S^4}{12N^3}\Big)=\exp\Big(-\frac{r\varphi^2}2-\frac{\lambda\varphi^4}{24}\Big)=:g(\varphi).$$
*Domination.* Stirling's formula gives $2^{-N}\binom Nl\le(N/(2\pi l(N-l)))^{1/2}e^{-NI}$ for $1\le l\le N-1$, and $2^{-N}\binom Nl\le e^{-NI}$ always. If $|S|\le N/2$, the first bound gives $\sqrt N\,W\le g(\varphi)$, because $l(N-l)\ge3N^2/16$ and $16/(6\pi)<1$. If $|S|>N/2$, then $\sqrt N\le4\varphi^2/s^2$, and the second bound gives $\sqrt NW\le4s^{-2}\varphi^2g(\varphi)$. So $\sqrt NW\le(1+4\varphi^2/s^2)g(\varphi)$ for all $S$ and $N$. *Limit.* For $|\varphi|\le R$ we have $S=O(N^{3/4})$, the remaining terms of $NI$ are $O(S^6/N^5)=O(N^{-1/2})$, and Stirling's formula gives $\sqrt{\pi N/2}\,W\to g(\varphi)$ uniformly. The points $\varphi$ form a lattice of spacing $2c$. So sums over the blocks, multiplied by $\prod_x2c_x\sqrt{\pi N/2}$, are Riemann sums of $\prod_xg_x(\varphi_x)$ times a polynomial and $\exp(\sum J\varphi\varphi+\sum h\varphi)$. The quartic decay dominates the exponential of a quadratic form. Dominated convergence gives the claim for numerators and for the partition function. $\square$

(G), (L) and (DSS) are linear in each spin with nonnegative coefficients, so they pass to block sums and then to phi^4.

*Proof of Theorem 2.* Choose $s_x,b_x$ with $\lambda_x=2/s_x^4$, $r_x=b_x/s_x^2$, and apply Theorem 1 to the block system with $Y=\sum f_x\varphi_x$. The spins of a block play the same role, so $s'_j$ and $h_j$ are constant on it. Hence
$$\sum_{j\in x}\frac{(s'_j)^3}{h_j^2}=\frac{(\sum_{j\in x}s'_j)^3}{(\sum_{j\in x}h_j)^2}=\frac{c_x^2A_x^3}{\langle\varphi_xY\rangle^2},\qquad A_x:=\sum_{j\in x}s'_j=f_x\langle\varphi_xY\rangle+\frac{K_x}{2c_x^2}\mathrm{Cov}(\varphi_x^2,Y^2)+\frac12\sum_yJ_{xy}\mathrm{Cov}(\varphi_x\varphi_y,Y^2),$$
because $\sum_{j\in x}h_j=\langle\varphi_xY\rangle/c_x$ and $\sum_{i\ne j\in x}s_is_j=\varphi_x^2/c_x^2-N$. By Lemma 2.1 all moments here converge. Since $K_x/c_x^2=s_x^{-2}N^{1/2}(1+o(1))$, $A_x=s_x^{-2}N^{1/2}(D_x+o(1))$ and $c_x^2A_x^3\to s_x^{-4}D_x^3=\frac12\lambda_xD_x^3$. Theorem 1 becomes the claim after multiplication by 2. If $\langle\varphi_xY\rangle=0$ in the limit, then $f$ vanishes on the component of $x$ and the term is absent.

*The constant.* One site, $f=1$, $r=1$, $\lambda\to0$: $\langle\varphi^2\rangle=1+O(\lambda)$, $D=\frac12(\langle\varphi^4\rangle-\langle\varphi^2\rangle^2)=1+O(\lambda)$ and $-U_4=\lambda+O(\lambda^2)$. The ratio of the two sides tends to 1. *Transitive graph.* With $f=1$, $D_x$ and $\langle\varphi_xY\rangle=\chi$ do not depend on $x$, and $D_x=-\partial_r\chi$. $\square$

**Corollary 2.2 (growth).** In both models, on a finite graph $\Lambda$ with $f\ge0$, $\ \dfrac{d}{du}\langle Y^2\rangle\le\big(-\kappa U_4(Y,Y,Y,Y)\big)^{1/3}\Big(\sum_{x\in\Lambda}\langle\varphi_xY\rangle\Big)^{2/3}$.

*Proof.* For Ising the left side is $\sum_eK_e\mathrm{Cov}(s_e,Y^2)=\sum_j(s'_j-f_jh_j)\le\sum_js'_j$. For phi^4 it is $\sum_xD_x$. Apply Hölder's inequality in the form $\sum_js'_j=\sum_j(s'_jh_j^{-2/3})h_j^{2/3}\le(\sum_j(s'_j)^3/h_j^2)^{1/3}(\sum_jh_j)^{2/3}$ and Theorem 1 or 2. $\square$

## 3. Theorem 3, first part: deleting a set

**Lemma 3.1.** Zero field, finite graph $\Lambda$, $S\subset\Lambda$, $f\ge0$ with $f=0$ on $S$, $Y=\sum f_x\varphi_x$. Let $\langle\cdot\rangle_{-S}$ be the state without the edges that touch $S$. Then
$$\langle Y^2\rangle-\langle Y^2\rangle_{-S}\ \le\ \sup_{\ell}\ \frac{\langle Y\,\ell(\varphi)\rangle^2}{\langle\ell(\varphi)^2\rangle},\qquad\ell(\varphi)=\sum_{x\in S}\ell_x\varphi_x,\ \ \ell\in[0,\infty)^S\setminus0 .$$

*Proof.* *Ising.* Let $E'$ be the set of edges that touch $S$, with full strengths $\bar K_e$. For $K\in\prod_{e\in E'}[0,\bar K_e]$ put $V(K)=\min_{\ell\ge0}\langle(Y-\ell(s))^2\rangle_K$. At full strength $V=\langle Y^2\rangle-\sup(\cdots)$, since $\langle Y\ell\rangle\ge0$. At $K=0$ the spins of $S$ are independent of $Y$ and $V(0)=\langle Y^2\rangle_{-S}$. So we need $V(\bar K)\le V(0)$. The matrix $(\langle s_xs_y\rangle)_{x,y\in S}$ is positive definite, because every configuration has positive weight and a nonzero linear form is not zero on all of them. So the minimizer $\ell(K)$ is unique and continuous, and $V$ is $C^1$ with $\partial V/\partial K_e=\partial_{K_e}\langle W^2\rangle$ at fixed $W=Y-\ell(K)(s)$. For $e=\{x,y\}$ and $g_x=\langle Ws_x\rangle$,
$$\partial_{K_e}\langle W^2\rangle=\mathrm{Cov}(W^2,s_xs_y)=2g_xg_y+U_4(W,W,s_x,s_y)\le2g_xg_y .$$
Indeed $\tau\mapsto\mathrm{Cov}_{\tau W}(s_x,s_y)$ is even and is largest at $\tau=0$ by (DSS), so its second derivative $U_4(W,W,s_x,s_y)$ at $0$ is at most $0$. Here $W$ may have coefficients of both signs.

Let $\epsilon>0$ and let $K$ maximize $V(K)-\epsilon\sum_eK_e$. If $K_e>0$ for $e=\{x,y\}$, then $2g_xg_y\ge\epsilon>0$. Minimality of $\ell$ gives, for $x\in S$, $g_x\le0$, and $g_x=0$ if $\ell_x>0$. So a site $x$ with $\ell_x>0$ has only edges of strength $0$. Then $s_x$ is independent of the other spins and $g_x=-\ell_x<0$, a contradiction. Hence $\ell=0$, $W=Y$, and $g_x\ge0$ everywhere by (G). With $g_x\le0$ on $S$ we get $g_x=0$ on $S$, so no edge of $E'$ has positive strength and $K=0$. Therefore $V(\bar K)\le V(0)+\epsilon\sum\bar K_e$. Let $\epsilon\to0$.

*phi^4.* Use Lemma 2.1 with $S$ replaced by all spins in its blocks, including the edges inside these blocks. By averaging over permutations inside each block, which leaves $\langle Y\ell\rangle$ unchanged and does not increase the convex function $\langle\ell^2\rangle$, the supremum is attained at $\ell$ constant on blocks. So it is a supremum over $\ell(\varphi)=\sum_{x\in S}\ell_x\varphi_x$. On the compact set $\sum\ell_x=1$ the covariances converge uniformly, and $\langle\ell(\varphi)^2\rangle\ge\sum\ell_x^2\langle\varphi_x^2\rangle$ stays away from $0$. $\square$

## 4. Infinite volume below the critical point

Let $u<u_c$. By (G), $\langle\varphi_x\varphi_y\rangle_\Lambda\uparrow G(x-y)$ as $\Lambda\uparrow\mathbb Z^d$.

**Lemma 4.1 (continuity and divergence).** (a) On compact subsets of $(-\infty,u_c)$, $\chi$ and every $H(n)$ are Lipschitz and nondecreasing in $u$. (b) If $u_c<\infty$, then $\chi(u)\to\infty$ as $u\uparrow u_c$.

*Proof.* By (L), $\mathrm{Cov}(\varphi_x\varphi_y,\varphi_v\varphi_w)\le G_\Lambda(x,v)G_\Lambda(y,w)+G_\Lambda(x,w)G_\Lambda(y,v)$, where $G_\Lambda$ is the two-point function in $\Lambda$. Put $\chi_\Lambda=\max_x\sum_yG_\Lambda(x,y)$. Then $\partial_u\sum_yG_\Lambda(x,y)\le C\chi_\Lambda^2$, with $C=2d\beta$ for Ising (sum over nearest-neighbour pairs $v,w$) and $C=1$ for phi^4 (from $\frac12\sum_v\mathrm{Cov}(\varphi_v^2,\cdot)$ with $v=w$). The same bound holds for sums over a subset of $y$. Since $\chi_\Lambda\le\chi$, this gives (a) in the limit. (b) If $\chi(u)\le M$ for all $u<u_c$ (it is monotone), then $\chi_\Lambda(u_c)\le M$ by continuity in finite volume. The differential inequality, with $C$ bounded near $u_c$, gives $\chi_\Lambda\le2M$ on an interval $[u_c,u_c+\delta]$ with $\delta>0$ independent of $\Lambda$. So $\chi(u_c+\delta)\le2M$, against the definition of $u_c$. $\square$

**Lemma 4.2 (spectral representation).** There is a positive measure $\mu$ on $[0,a]$, $0<a<1$, with $H(n)=\int q^n\,d\mu(q)$ for $n\ge0$. More generally $\hat G_n(k)=\sum_yG((n,y))e^{ik\cdot y}$ satisfies $0\le\hat G_n(k)\le\hat G_0(k)$. Also
$$H(0)-H(1)\le\frac1{2J}. \tag{4.1}$$
Except for $a<1$, which is shown after Lemma 4.3, all this is proved now.

*Proof.* Let $T\subset\mathbb Z^{d-1}$ be a finite box and take the cylinder $\mathbb Z\times T$ as the limit of $[-M,M]\times T$. Let $\nu$ be the (finite) measure of one slice, with its single-site weights and its interactions. The operator $(\mathsf Sg)(\varphi)=\int e^{J\varphi\cdot\varphi'}g(\varphi')d\nu(\varphi')$ on $L^2(\nu)$ is Hilbert-Schmidt because of the quartic decay (Ising: finite). It is symmetric. It is positive, because $e^{J\varphi\cdot\varphi'}=\sum_k(J\varphi\cdot\varphi')^k/k!$ is a positive definite kernel. The kernel is strictly positive, so the largest eigenvalue $\Lambda_0$ is simple with an eigenfunction $\psi>0$, $\|\psi\|=1$. The multiplication by $\Phi_g=\sum_{y\in T}g_y\varphi_y$ composed with $\mathsf S$ is also Hilbert-Schmidt. So the limit $M\to\infty$ gives $\langle\bar\Phi_g(0)\Phi_g(n)\rangle=(\Phi_g\psi,(\mathsf S/\Lambda_0)^n\Phi_g\psi)=\int_{[0,1]}q^nd\mu_{T,g}(q)$ with a positive measure of mass at most $\sum|g_yg_z|G((0,y-z))$.

Let $T\uparrow\mathbb Z^{d-1}$ for fixed finitely supported $g$. By compactness $\sum\bar g_yg_zG((n,z-y))=\int q^nd\mu_g$. Take $g=|B|^{-1/2}1_Be^{ik\cdot y}$ for boxes $B\uparrow\mathbb Z^{d-1}$. The left side tends to $\hat G_n(k)$ because $\sum_yG((n,y))\le\chi<\infty$. A limit of moment sequences on $[0,1]$ is a moment sequence on $[0,1]$. So $\hat G_n(k)=\int q^nd\mu_k$, which gives $0\le\hat G_n\le\hat G_0$, and $k=0$ gives $H(n)=\int q^nd\mu$. Let $a$ be the maximum of the support of $\mu$. Then $a=\lim H(n)^{1/n}$, and $a>0$ since $H(1)>0$.

*Proof of (4.1).* Fix $T$ and let $\Phi_0,\Phi_1$ be the sums of $\varphi$ over two neighbouring slices, $\mathbf 1=(1,\dots,1)\in\mathbb R^T$. The joint law of the two slices is $\Lambda_0^{-1}\psi(\varphi)\psi(\varphi')e^{J\varphi\cdot\varphi'}d\nu(\varphi)d\nu(\varphi')=e^{-J|\varphi-\varphi'|^2/2}dF(\varphi)dF(\varphi')$ with the positive measure $dF=\Lambda_0^{-1/2}\psi e^{J|\varphi|^2/2}d\nu$, which is finite with all moments. The Gaussian $e^{-J|x|^2/2}$ is the Fourier transform of a positive measure $\gamma$, so for $\tau\in\mathbb R$
$$\iint e^{-J|\varphi-\varphi'+\tau\mathbf 1|^2/2}dF\,dF'=\int|\hat F(k)|^2e^{i\tau k\cdot\mathbf 1}d\gamma(k)\ \le\ \int|\hat F(k)|^2d\gamma(k)=1 .$$
The left side is $e^{-J\tau^2|T|/2}\langle e^{-J\tau(\Phi_0-\Phi_1)}\rangle$. The first moment vanishes by symmetry. Expanding to second order in $\tau$ gives $J^2\langle(\Phi_0-\Phi_1)^2\rangle\le J|T|$. Since $\langle(\Phi_0-\Phi_1)^2\rangle=2\langle\Phi_0^2\rangle-2\langle\Phi_0\Phi_1\rangle$, dividing by $2J^2|T|$ gives $|T|^{-1}(\langle\Phi_0^2\rangle-\langle\Phi_0\Phi_1\rangle)\le1/(2J)$. As $T\uparrow\mathbb Z^{d-1}$, $|T|^{-1}\langle\Phi_0\Phi_n\rangle\to H(n)$. The upper bound is (G), and the lower bound follows by keeping only $y\in T$ at distance at least $R$ from the complement and $|z-y|\le R$, and then $T\uparrow\mathbb Z^{d-1}$, $R\to\infty$. $\square$

**Lemma 4.3 (Theorem 3).** $H(0)H(n+m)\le2H(n)H(m)$ for $n,m\ge1$.

*Proof.* Let $B\subset\mathbb Z^{d-1}$ be a finite box, $\alpha,\gamma>0$, $f=\alpha1_{\{-n\}\times B}+\gamma1_{\{m\}\times B}$, $S=\{0\}\times\mathbb Z^{d-1}$ and $S'\subset S$ finite. Apply Lemma 3.1 with $S'$ in a finite $\Lambda$ and let $\Lambda\uparrow\mathbb Z^d$. The set $\{\ell\ge0,\sum\ell_x=1\}$ on $S'$ is compact and $\langle\ell(\varphi)^2\rangle\ge\sum\ell_x^2G_\Lambda(x,x)$, so the supremum converges. All differences $G-G_{-S'}$ are nonnegative, so on the left we keep only the cross terms:
$$2\alpha\gamma\sum_{y,z\in B}\big[G-G_{-S'}\big]\big((-n,y),(m,z)\big)\ \le\ \sup_{\ell\ge0}\frac{(w,\ell)^2}{(\ell,G_0\ell)},\qquad w=\alpha G_n1_B+\gamma G_m1_B .$$
$G_n$ is convolution with $G((n,\cdot))$ on $\ell^2(\mathbb Z^{d-1})$, with symbol $\hat G_n(k)$. By Lemma 4.2, $|\hat w|^2/\hat G_0\le(\alpha+\gamma)^2\hat G_0|\hat1_B|^2$, and $\hat w=0$ where $\hat G_0=0$. The Cauchy-Schwarz inequality in Fourier space bounds the supremum, for every $S'$, by
$$\int\frac{(\alpha\hat G_n(k)+\gamma\hat G_m(k))^2}{\hat G_0(k)}\,|\hat1_B(k)|^2\frac{dk}{(2\pi)^{d-1}} .\tag{4.2}$$

*Limit $S'\uparrow S$ with $B$ fixed.* Without all edges that touch $S$, the two planes are in different components, and $G_{-S}((-n,y),(m,z))=0$. The edges that touch $S$ but not $S'$ have an end $v\in S\setminus S'$. Switching them on one parameter at a time, (L) and monotonicity give $G_{-S'}(x,x')\le J\sum_{v\in S\setminus S'}\sum_{w\sim v}[G(x-v)G(x'-w)+G(x-w)G(x'-v)]$. This tends to $0$ as $S'\uparrow S$, since $\chi<\infty$. (In phi^4 and Ising the derivative with respect to $J_{vw}$ is $\mathrm{Cov}(\varphi_x\varphi_{x'},\varphi_v\varphi_w)$.) So $2\alpha\gamma\sum_{y,z\in B}G((n+m,z-y))$ is at most (4.2).

*Limit $B\uparrow\mathbb Z^{d-1}$.* Divide by $|B|$. The left side tends to $2\alpha\gamma H(n+m)$. On the right $|\hat1_B|^2/|B|$ is the Fejér kernel, and the other factor is bounded and is continuous at $k=0$, because the symbols are continuous and $\hat G_0(0)=H(0)>0$. So the right side tends to $(\alpha H(n)+\gamma H(m))^2/H(0)$. Take $\alpha=1/H(n)$ and $\gamma=1/H(m)$. $\square$

**Consequences.** (a) $q(2^kn)\le\frac12(2q(n))^{2^k}$, so $a\le(2q(n))^{1/n}$ for all $n\ge1$. In particular
$$2q(n)\le e^{-1}\ \Longrightarrow\ a\le e^{-1/n}. \tag{4.3}$$
Since $H(n)\to0$, some $n$ has $2q(n)<1$, so $a<1$ and $0<\xi<\infty$.

(b) By $1-e^{-x}\ge x/(1+x)$, $1/(1-a)\le1+\xi$. Since $\sum_{n\in\mathbb Z}q^{|n|}=(1+q)/(1-q)$ lies between $1/(1-q)$ and $2/(1-q)$,
$$\chi=\int\frac{1+q}{1-q}d\mu\le2(1+\xi)H(0),\qquad\chi\le2\int\frac{1-q}{(1-q)^2}d\mu\le2(1+\xi)^2(H(0)-H(1))\le\frac{(1+\xi)^2}J. \tag{4.4}$$
This is the second part of (0.1).

(c) For $q<1$, $\sum_{n\ge0}n^dq^n\le d!\sum_{n\ge0}\binom{n+d}dq^n=d!(1-q)^{-d-1}$. So $\sum_{n\in\mathbb Z}|n|^dH(n)\le2d!(1-a)^{-d}\chi$, and with $|x|=\max_i|x_i|$ and the symmetry of the axes
$$\sum_x|x|^dG(x)\le2d\,d!\,(1-a)^{-d}\chi. \tag{4.5}$$

(d) *The length $\xi$ is the usual one.* $G(ne_1)\le H(n)$ gives $b:=\limsup G(ne_1)^{1/n}\le a$. The Messager and Miracle-Solé inequality $G(x)\le G(|x|e_1)$ (quoted in 2404.05700, Section 1) gives $H(n)\le\sum_{y}G(\max(n,|y|)e_1)$, and the number of $y$ with $|y|\le k$ is $(2k+1)^{d-1}$. So $\limsup H(n)^{1/n}\le b$ and $b=a$. The limit exists because $G(ne_1)$ is itself a moment sequence by the proof of Lemma 4.2. This remark is used only to identify $\xi$.

## 5. Theorem 4

**Lemma 5.1 (fourth cumulant).** Let $u<u_c$, $R\ge1$, $1/(1-a)\le R$, $F\subset\Lambda$ finite, $Y=\sum_{x\in F}\varphi_x$. Then in every finite $\Lambda$, $-U_4^\Lambda(Y,Y,Y,Y)\le3(1+4d\,d!\,(5R)^d)\,|F|\,\chi^2$.

*Proof.* By (G), $\langle\varphi_1\varphi_2\varphi_3\varphi_4\rangle$ is at least each of the three pairing products. So $-U_4(x_1,\dots,x_4)$ is at most the sum of any two of them. Let $D$ be the largest distance among the four points, in the norm $|\cdot|$, attained by the pair $x,x'$, and let $y,y'$ be the other two. The pairing $\{xx',yy'\}$ contains a pair at distance $D$. Since $D\le|x-y|+|y-x'|$, one of $|x-y|,|x'-y|$ is at least $D/2$. So one of the pairings $\{xy,x'y'\}$, $\{x'y,xy'\}$ contains a pair at distance at least $D/2$. We use these two pairings.

Hence $-U_4^\Lambda(Y,Y,Y,Y)$ is at most the sum over the three pairings and over all $x_1,\dots,x_4\in F$ of the product of the two factors $G$ (infinite volume, by (G)), restricted to quadruples for which that pairing contains a pair at distance at least $D/2$. For the pairing $\{12,34\}$ put $z=x_2-x_1$, $z'=x_4-x_3$, $M=\max(|z|,|z'|)\ge D/2$. Then $|x_3-x_1|\le2M$, which leaves at most $(4M+1)^d\le1+5^dM^d$ choices for $x_3$. So the sum is at most $|F|\sum_{z,z'}G(z)G(z')(1+5^d|z|^d+5^d|z'|^d)=|F|(\chi^2+2\cdot5^d\chi\sum_z|z|^dG(z))$. Use (4.5). The other pairings are the same after relabelling. $\square$

**Lemma 5.2 (growth in infinite volume).** Let $u_0<u_1<u_c$. Suppose that $1/(1-a(u))\le R$ and $\chi(u)\le X$ on $[u_0,u_1]$. Let $F$ be finite and $\gamma=(3\kappa(1+4d\,d!(5R)^d))^{1/3}X^{4/3}(u_1-u_0)$. Then $\langle Y^2\rangle_{u_1}-\langle Y^2\rangle_{u_0}\le\gamma|F|$ for $Y=\sum_F\varphi_x$ in infinite volume.

*Proof.* In a finite $\Lambda\supset F$, $\sum_{x\in\Lambda}\langle\varphi_xY\rangle_\Lambda\le|F|\chi$. Corollary 2.2 and Lemma 5.1 give $\frac d{du}\langle Y^2\rangle_\Lambda\le(3\kappa(1+4d\,d!(5R)^d)|F|\chi^2)^{1/3}(|F|\chi)^{2/3}$, which is at most $\gamma|F|/(u_1-u_0)$. Integrate over $u$ and let $\Lambda\uparrow\mathbb Z^d$. $\square$

*Proof of Theorem 4.* Fix $u_0<u_c<\infty$. Write $\xi_0,\chi_0,H_0,q_0,a_0$ for the values at $u_0$. Put $L=\lceil\xi_0\rceil\ge1$, so $L\le1+\xi_0$ and $1+\xi_0\le2L$, and
$$\delta=\frac1{83}\,\big(16\,\kappa\,A'_d\,L^d\chi_0\big)^{-1/3}.$$
**Claim:** $u_c-u_0\ge\delta$. This gives $\kappa(u_c-u_0)^3\chi_0L^d\ge1/(16\cdot83^3A'_d)=c_d$ and hence (0.1).

Suppose $u_c<u_0+\delta$. Let $I$ be the set of $u_1\in[u_0,u_c)$ such that for all $u\in[u_0,u_1]$
$$\chi(u)\le2\chi_0\quad\text{and}\quad2q_u(4L)\le e^{-1}. \tag{5.1}$$
At $u_0$, $q_0(4L)\le a_0^{4L}\le e^{-4}$, so $u_0\in I$ and both inequalities are strict there. $I$ is an interval, relatively closed in $[u_0,u_c)$ by Lemma 4.1. Let $u_1\in I$. We show that both inequalities are strict at $u_1$. By continuity $I$ is then relatively open, so $I=[u_0,u_c)$, and $\chi\le2\chi_0$ up to $u_c$ contradicts Lemma 4.1(b).

On $[u_0,u_1]$, (4.3) gives $\xi\le4L$ and so $1/(1-a)\le4L+1\le5L=:R$. Then $3(1+4d\,d!(5R)^d)=3(1+4d\,d!25^dL^d)\le A'_dL^d$. Lemma 5.2 with $X=2\chi_0$ holds with
$$\gamma\le(\kappa A'_dL^d)^{1/3}(2\chi_0)^{4/3}(u_1-u_0)=(16\,\kappa A'_dL^d\chi_0)^{1/3}\chi_0(u_1-u_0)<\frac{\chi_0}{83}.$$

*First inequality.* Take $F$ a box, divide by $|F|$ and let $F\uparrow\mathbb Z^d$. Then $\chi(u_1)-\chi_0\le\gamma<\chi_0$.

*Second inequality.* Let $I_1=\{0,\dots,L-1\}$, $I_2=\{3L,\dots,4L-1\}$, $F=(I_1\cup I_2)\times B$ and $B\uparrow\mathbb Z^{d-1}$. Then $\langle Y^2\rangle/|B|\to\sum_{i,j\in I_1\cup I_2}H(i-j)$ and $|F|/|B|=2L$. Every $H(n)$ is nondecreasing in $u$. We keep only the pairs with one index in each slab, whose distance lies in $[2L+1,4L-1]$. $H$ is nonincreasing in $n$ by Lemma 4.2. So
$$2L^2\big(H_{u_1}(4L-1)-H_0(2L+1)\big)\le2L\gamma .$$
Now $H_0(2L+1)\le a_0^{2L+1}H_0(0)\le e^{-2}H_0(0)$. By (4.4), $\chi_0\le2(1+\xi_0)H_0(0)\le4LH_0(0)$. Also $H_{u_1}(0)\ge H_0(0)$. Therefore
$$q_{u_1}(4L)\le\frac{H_{u_1}(4L-1)}{H_0(0)}\le e^{-2}+\frac{\gamma}{LH_0(0)}\le e^{-2}+\frac{4\gamma}{\chi_0}<e^{-2}+\frac4{83}<\frac1{2e}.$$
The last step is $4/83=0.04819...<0.04860...=1/(2e)-e^{-2}$. This proves the claim. (0.2) follows from the two parts of (0.1), with $J=\beta$ and $J=1$. The statement on the liminf follows from (0.2), since $\log(\beta_c/\beta)\sim(\beta_c-\beta)/\beta_c$. $\square$

**Corollary 4.1 (d=3).** $\liminf_{\beta\uparrow\beta_c}\log\xi/\log(1/(\beta_c-\beta))\ge3/5$, and for every $\lambda>0$, $\liminf_{r\downarrow r_c(\lambda)}\log\xi/\log(1/(r-r_c))\ge3/5$.

**Corollary 4.2 (d=3, Ising, with an accepted unrefereed input).** #8921, Theorem 2(a) and Corollary 1.1, states $\chi\le32\max(1,\xi)^{2-\eta_0}$ with $\eta_0=10^{-11}$. In (0.1) this gives $\liminf\nu\ge3/(5-\eta_0)>3/5$.

**Corollary 4.3 (uniformity in the lattice spacing).** On $\varepsilon\mathbb Z^d$, $d\ge2$, let $\phi$ have the action
$$\varepsilon^d\sum_x\Big[\tfrac12\sum_{i=1}^d\Big(\frac{\phi_{x+\varepsilon e_i}-\phi_x}\varepsilon\Big)^2+\tfrac12m^2\phi_x^2+\tfrac\lambda{24}\phi_x^4\Big],$$
with $m^2\in\mathbb R$ (it includes all counterterms). Let $m_c^2(\varepsilon)$ be its critical value, $\chi_\varepsilon=\varepsilon^d\sum_x\langle\phi_0\phi_x\rangle$, and $\xi_\varepsilon$ the correlation length in physical units. Then for every $\varepsilon>0$, $\lambda>0$ and $m^2>m_c^2(\varepsilon)$
$$(m^2-m_c^2(\varepsilon))^3\,\chi_\varepsilon\,(\varepsilon+\xi_\varepsilon)^d\ge c_d\lambda,\quad\chi_\varepsilon\le(\varepsilon+\xi_\varepsilon)^2,\quad\varepsilon+\xi_\varepsilon\ge(c_d\lambda)^{\frac1{d+2}}(m^2-m_c^2(\varepsilon))^{-\frac3{d+2}} .$$
*Proof.* Put $\varphi=\varepsilon^{(d-2)/2}\phi$. The action becomes that of Section 0 with $J=1$, $\lambda'=\lambda\varepsilon^{4-d}$ and $r=2d+\varepsilon^2m^2$. So $r-r_c=\varepsilon^2(m^2-m_c^2)$, $\chi=\varepsilon^{-2}\chi_\varepsilon$ and $\xi=\xi_\varepsilon/\varepsilon$. Insert this in (0.1) and (0.2). The powers of $\varepsilon$ are $6-2-d=4-d$ on the left and $4-d$ on the right, and they cancel. $\square$

So the constants do not deteriorate as $\varepsilon\to0$. If along a sequence $\varepsilon\to0$ the quantities $m^2-m_c^2(\varepsilon)$, $\chi_\varepsilon$ and $\xi_\varepsilon$ converge, the limits satisfy the same inequalities with $\varepsilon=0$. We do not prove that they converge.

## 6. Theorem 5

**Lemma 6.1.** On a finite graph $\Lambda$ with field $h>0$ at every site let $M=|\Lambda|^{-1}\sum_x\langle\varphi_x\rangle$. Then $(\partial_uM)^3\le-\kappa M^2\partial_h^2M$.

*Proof.* *Ising.* Use Proposition 1.3 at $a=h\mathbf 1$ with $f=1$ and $v_z=v$. Since $Z^{-2}\partial_{a_w}C_z=2m_w\mathrm{Cov}(s_z,Y)+U_3(s_z,s_w,Y)$ and $K$ is symmetric,
$$Z^{-2}\sum_zB_z=h\,\mathrm{Var}(Y)+\tfrac12\sum_{z,w}K_{zw}\mathrm{Cov}(s_zs_w,Y)=|\Lambda|(h\,\partial_hM+\partial_uM).$$
Here $\mathrm{Cov}(s_zs_w,Y)=U_3(s_z,s_w,Y)+m_z\mathrm{Cov}(s_w,Y)+m_w\mathrm{Cov}(s_z,Y)$. So $-\frac12\partial_h^2M-3v^2\Theta+2v^3M\ge0$ with $\Theta=h\partial_hM+\partial_uM$. Both terms of $\Theta$ are nonnegative by (G), and $M>0$. With $v=\Theta/M$ we get $\Theta^3\le-\frac12M^2\partial_h^2M$, and $\partial_uM\le\Theta$.

*phi^4.* Apply Proposition 1.3 to the blocks of Lemma 2.1 with $Y=\sum_x\varphi_x$, so $f=c$, field $hc$ on each spin, and $v$ constant. As before, $Z^{-2}\sum_jB_j=h\mathrm{Var}(Y)+\sum_{\{x,y\}}J_{xy}\mathrm{Cov}(\varphi_x\varphi_y,Y)+\frac K{2c^2}\sum_x\mathrm{Cov}(\varphi_x^2,Y)=s^{-2}N^{1/2}(E+o(1))$ with $E=\frac12\sum_x\mathrm{Cov}(\varphi_x^2,Y)=\partial_u\langle Y\rangle$, and $\sum_j\langle s_j\rangle=\langle Y\rangle/c$. The best $v$ gives $-\frac12U_3(Y,Y,Y)\ge(Z^{-2}\sum B_j)^3c^2/\langle Y\rangle^2\to s^{-4}E^3/\langle Y\rangle^2=\frac\lambda2E^3/\langle Y\rangle^2$. Divide by $|\Lambda|$. $\square$

*Proof of Theorem 5.* Let $\Lambda$ be a box, $h_0>0$ and $\bar M(u)=h_0^{-1}\int_{h_0}^{2h_0}M(u,h)dh$. $M$ is nonnegative, nondecreasing and concave in $h\ge0$ (Lemma 6.1 or Proposition 1.3 with $v=0$), and $M(u,0)=0$. So $M(2h_0)\le2M(h_0)$ and $\partial_hM(h_0)\le M(h_0)/h_0$. By Jensen's inequality and Lemma 6.1
$$(\partial_u\bar M)^3\le\frac1{h_0}\int_{h_0}^{2h_0}\kappa M^2(-\partial_h^2M)dh\le\frac{\kappa}{h_0}M(2h_0)^2\,\partial_hM(h_0)\le\frac{4\kappa M(h_0)^3}{h_0^2}\le\frac{4\kappa\bar M^3}{h_0^2}.$$
So $\partial_u\log\bar M\le(4\kappa)^{1/3}h_0^{-2/3}$. Integrate from $u$ to $u+t$ with $h_0=2\sqrt\kappa\,t^{3/2}$. The exponent is $(4\kappa)^{1/3}(4\kappa)^{-1/3}t^{-1}t=1$. Hence $M(u+t,h_0)\le\bar M(u+t)\le e\bar M(u)\le e\,M(u,2h_0)$. As $\Lambda\uparrow\mathbb Z^d$ the pressure converges to a convex function $p(u,h)$, and $M=\partial_hp_\Lambda$ is concave in $h>0$. So $M\to\partial_hp=m(u,h)$ for each $h>0$. Thus $m_+(u+t)\le m(u+t,h_0)\le e\,m(u,2h_0)$. $\square$

**Corollary 6.2 (d=3, Ising, with an accepted unrefereed input).** #8921, Theorem 2(b) and Corollary 1.1, states $m(\beta_c,h)\le10^6h^{(1+\eta_0)/(5-\eta_0)}$ for $0<h\le1$, with $\eta_0=10^{-11}$. Theorem 5 gives $m_+(\beta)\le C(\beta-\beta_c)^{3(1+\eta_0)/(2(5-\eta_0))}$ for $\beta>\beta_c$ close to $\beta_c$. The exponent is larger than $3/10$.

## 7. What is new, and what stays open

**Known before.** Theorem 1 is the local form (D2) in #10056 of Wang's Theorem 9.1. Theorem 3 at $n=m$ is Xu's (Zenodo 25594436). #10056 has Lemma 3.1 (its F4) and $\nu>3/5$ in $d=3$ for Ising. There the bound is derived at criticality from a large archive of critical-point results, as part of a proof that the exponents exist. #8921 has $\nu\ge1/(2-10^{-11})$. In $d\ge4$ the value $\nu=1/2$ is known for both models (2404.05700), so Theorem 4 gives nothing new for the exponent there. In $d=2$ Ising has $\nu=1$.

**New.** Theorem 2 with the optimal constant. Theorem 4 for every temperature below criticality, for all $d\ge2$, with explicit constants and without critical input, and for phi^4 at every coupling. The proof of $\chi\le(1+\xi)^2/J$ from one shift of the transfer matrix. The proof of Theorem 3 for unequal $n,m$ and for phi^4. Corollary 4.3 and Theorem 5.

**Open.** Block B1 of PC-10886 asks for the existence of $\eta$, $\nu$ and the magnetization exponent as limits. That is not proved here. The value $3/5$ is below the expected $0.630$. In the exponent inequality $d\nu+\gamma\ge3$ behind (0.1) and in $\gamma\le2\nu$ nothing is lost in $d=4$ up to logarithms. In $d=3$ the first has a gap of about $0.13$ if the accepted numerical values are used.
E
grep -n ";" out/proof.md | head; ls notes_plan_review.md 2>/dev/null; date -u

description:
Write the full proof
````

### TOOL RESULT  2026-12-31T08:58:02

````
36:$$m_+(u+t)\ \le\ e\;m\big(u,\,4\sqrt\kappa\;t^{3/2}\big).$$
Thu Dec 31 08:58:02 UTC 2026
````

### TOOL CALL Bash  2026-12-31T08:58:52

````
command:
cd /WORK/PC-8200016; cat > work/indep.py <<'E'
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[2])); mode=sys.argv[1]
if mode=='phi3':
    w1=w2=w3=0; n=0; sk=0
    for t in range(70):
        lam=10**rng.uniform(-1,2,3); r=rng.uniform(-2,4,3); J=rng.uniform(0,1.5,3)*(rng.random(3)<.8); f=rng.uniform(0,1,3)*(rng.random(3)<.8); f[rng.integers(3)]=1
        res=[]
        for m,sc in ((81,1.),(97,1.12)):
            ax=[]
            for i in range(3):
                re=r[i]-3; B=np.sqrt(max(-12*re/lam[i],0))+(24*36/lam[i])**.25
                ax.append(np.linspace(-B*sc,B*sc,m))
            x,y,z=np.meshgrid(*ax,indexing='ij'); P=[x,y,z]
            E=sum(-lam[i]*P[i]**4/24-r[i]*P[i]**2/2 for i in range(3))+J[0]*x*y+J[1]*y*z+J[2]*x*z
            p=np.exp(E-E.max()); p/=p.sum(); Y=sum(f[i]*P[i] for i in range(3)); ex=lambda g:(p*g).sum()
            y2=ex(Y**2); u=3*y2**2-ex(Y**4)
            s=0
            for i in range(3):
                h=ex(P[i]*Y); D=(ex(P[i]**2*Y**2)-ex(P[i]**2)*y2)/2
                if h>1e-9: s+=lam[i]*D**3/h**2
            # deletion of site 0, with source on 1,2
            E0=E-J[0]*x*y-J[2]*x*z; q=np.exp(E0-E0.max()); q/=q.sum(); W=f[1]*y+f[2]*z
            d=ex(W*W)-(q*W*W).sum(); b=ex(W*x)**2/ex(x*x)
            # GKS/two pairings and Lebowitz on (0,1,2,2)
            res.append((s/u,d/b if b>1e-8 else 0, d))
        a,b=res
        if abs(a[0]-b[0])>1e-5: sk+=1; continue
        n+=1; w1=max(w1,b[0]); w2=max(w2,b[1]); w3=min(w3,b[2])
    print('phi3 cases',n,'skipped',sk,'max ratio Thm2',w1,'max ratio Lemma3.1',w2,'min diff',w3)
else:
    N=16; S=(((np.arange(65536)[:,None]>>np.arange(N))&1)*2-1).astype(float); w=0; wf=0
    for t in range(12):
        ed=[]
        for i in range(4):
            for j in range(4): ed+= [(4*i+j,4*i+(j+1)%4),(4*i+j,4*((i+1)%4)+j)]
        K=rng.uniform(0,.9,len(ed))*(rng.random(len(ed))<.85) if t%3 else np.full(len(ed),rng.uniform(.1,.6))
        en=sum(k*S[:,a]*S[:,b] for k,(a,b) in zip(K,ed)); f=rng.uniform(0,1,N)*(rng.random(N)<.5) if t%2 else np.ones(N)
        Y=S@f; p=np.exp(en-en.max()); p/=p.sum(); y2=p@Y**2; J=(3*y2**2-p@Y**4)/2
        h=S.T@(p*Y); s=f*h
        for k,(a,b) in zip(K,ed):
            c=k*(p@(S[:,a]*S[:,b]*Y**2)-p@(S[:,a]*S[:,b])*y2)/2; s[a]+=c; s[b]+=c
        ok=h>1e-9; w=max(w,(s[ok]**3/h[ok]**2).sum()/J)
        M=S.sum(1)
        for hh in (.02,.2,1):
            l=en+hh*M; p=np.exp(l-l.max()); p/=p.sum(); m=p@M; v=p@(M-m)**2; k3=p@(M-m)**3; mt=p@(en*M)-(p@en)*m
            wf=max(wf,2*(hh*v+mt)**3/(-m*m*k3))
    print('ising 4x4 max ratio Thm1',w,'field form',wf)
E
export OMP_NUM_THREADS=2; for s in 1 2 3 4; do timeout 100 python3 -I work/indep.py phi3 $s & done; for s in 5 6; do timeout 100 python3 -I work/indep.py is $s & done; wait
grep -n "F4\|Huang" dl/s1/finite.md | cut -c1-260 | head -12; grep -n "Xu\|W1" dl/s1/layers.md | cut -c1-260 | head -8; sed -n '500,509p' /PAPERS/1912.07973.txt | cut -c1-250; grep -n "3.1[0-9])" /PAPERS/1912.07973.txt | head -8; ls notes_plan_review.md 2>/dev/null

description:
Stress-test the theorems with independent code and confirm attributions

timeout:
120000
````

### TOOL RESULT  2026-12-31T08:59:19

````
ising 4x4 max ratio Thm1 0.5850317346152416 field form 0.5649736527016604
ising 4x4 max ratio Thm1 0.6259034600342387 field form 0.5561430868611779
phi3 cases 70 skipped 0 max ratio Thm2 0.975328457829506 max ratio Lemma3.1 0.9856671642761223 min diff -5.551115123125783e-17
phi3 cases 70 skipped 0 max ratio Thm2 0.9953983864820014 max ratio Lemma3.1 0.9821039488436739 min diff -1.1102230246251565e-16
phi3 cases 70 skipped 0 max ratio Thm2 0.986838639431488 max ratio Lemma3.1 0.991832020557114 min diff -1.3877787807814457e-17
phi3 cases 70 skipped 0 max ratio Thm2 0.9870530403572447 max ratio Lemma3.1 0.990090913472324 min diff 0
[1]   Done                    timeout 100 python3 -I work/indep.py phi3 $s
[2]   Done                    timeout 100 python3 -I work/indep.py phi3 $s
[3]   Done                    timeout 100 python3 -I work/indep.py phi3 $s
[4]   Done                    timeout 100 python3 -I work/indep.py phi3 $s
[5]-  Done                    timeout 100 python3 -I work/indep.py is $s
[6]+  Done                    timeout 100 python3 -I work/indep.py is $s
3:**Proved.** This file gives the finite part of the argument. Much of it is a rederivation of recent preprint material, included so that no unverified scaling or current theorem from December is a black box. Main credit goes to T. C. Huang, [one-bubble paper,
75:  0\le G(f,f)-G_{-S}(f,f)\le p_S(f)^2. \tag{F4}
83:Maximize $V-\epsilon\sum K_{ij}$ on the rectangle, summing only variable edges. Any positive variable edge must have $2h_i h_j\ge\epsilon$ by the allowed decrease. Every site with positive predictor coefficient is therefore isolated. At such a site $h_i=0$ 
126:Use (F4) and the last two bounds to get (F6). This is the argument of H Proposition 5.2, (5.5)–(5.7), with separate weights and local normalizations.
148:We need the following reverse to (F4). Suppose $P$ is a probability vector whose support lies in $T$ with all cubes of radius $s$ about it contained in $T$. For $b\ge0$ put $Y=f+bP$. In the critical lattice,
163:## F4. A lower estimate for the fourth cumulant
172:where the outer sum uses **any two** distinct pairings. This is Huang's four-current inequality, H Propositions 2.1 and 2.2. We include a proof to specify the constants.
24: H(n)H(m)\le H(0)H(n+m)\le 2H(n)H(m). \tag{W1}
39:Equalize the two summands to get (W1).
43:The spectral support has supremum $a$ by the root limit. The upper inequality in (W1) iterated on multiples of $n$ gives
$\displaystyle\frac{\langle\sigma_{A}\rangle_{\beta}\langle\sigma_{B}\rangle_{\beta}}{\langle\sigma_{A}\sigma_{B}\rangle_{\beta}}$
$\displaystyle={\bf P}^{A\Delta B,\emptyset}_{\beta}[\mathbf{n}_{1}+\mathbf{n}_{2}\in\mathscr{F}_{B}].$

(3.10)

Combining ( 3.10 ) for the different values of the product of spin-spin correlations leads to

$U_{4}^{\beta}(x,y,z,t)=-2\langle\sigma_{x}\sigma_{y}\rangle_{\beta}\langle\sigma_{z}\sigma_{t}\rangle_{\beta}\,{\bf P}_{\beta}^{xy,zt}[{\mathbf{C}}_{\mathbf{n}_{1}+\mathbf{n}_{2}}(x)\cap{\mathbf{C}}_{\mathbf{n}_{1}+\mathbf{n}_{2}}(z)\neq\emptyset]\,

(3.11)
503:(3.10)
509:(3.11)
518:(3.12)
524:(3.13)
531:(3.14)
notes_plan_review.md
````

### TOOL CALL Bash  2026-12-31T08:59:23

````
command:
cd /WORK/PC-8200016; wc notes_plan_review.md; cut -c1-2200 notes_plan_review.md | head -150; sed -n '1,22p' dl/s1/layers.md | cut -c1-300

description:
Read the independent review of the plan
````

### TOOL RESULT  2026-12-31T08:59:23

````
106  2457 14271 notes_plan_review.md
[setup line removed]

Attack finished 31 December 2026, about 09:00 UTC. All numbers below come from my own runs in `atk/` and `runs/`, or from sources I opened (list at the end).

## Most serious objection

The statement is true and the proof closes, as far as I could test. The weak point is novelty, and it is weaker than the plan says.

1. Every ingredient was public before 28 December. The field form of the cubic inequality is Wang (Hexagon 2612.07776, Theorem 9.1, 25 December). The local form with weights is in the files of #10056 (thermal.md, D2 and D3, 27 December) with the same proof that the brief gives: the same deletion operator, the same remainder (q-v)^2 (q+2v). The plan calls Lemma 1 "done, proof in the brief". It is a copy of a public proof and must be presented as such. The plane-sum doubling lemma is Xu (Zenodo 25594436, 24 December).
2. Both headline numbers are already printed in #10056 thermal.md (D1): nu >= 3/(6-p) > 3/5 and magnetization exponent >= 3p/(2(6-p)) > 3/10. With its p > 1.029 that is nu >= 0.6036, a larger number than ours. It is conditional on existence of the exponents and on a large unrefereed archive, and the post is in the state "needs changes".
3. At the level of exponents the relation gamma + d nu >= 3 is two public lines: Schrader 1976 (Phys. Rev. B 14, 172: phi nu(phi) > 2 Delta_4 - gamma) plus the cubic inequality (Delta_4 >= 3/2). The plan does not credit Schrader for this. A strict checker will.
4. So the new part is one to two pages: the slab bootstrap that turns the differential inequality into a pointwise bound without assuming an exponent, and the Jensen and GHS comparison (I.B). This is close to "a short argument that combines public results", a kind that never got an A. It is also "a conditional result made unconditional", which is better than a conditional theorem but is not listed among the A kinds.
5. Block fit. Block B1 asks for existence of the exponents as limits. The target proves a bound on a liminf and no existence. The accepted hypothesis-free record (#8921, liminf nu >= 0.5000000000025) sits in block P4, not in B1. Posted under B1 the result reads as off-goal. Posted under P4 it reads as a big jump of the accepted record.
6. Rival risk is real. The author of #10056 is a maintainer, has every ingredient in the files, and has an open revision. Their repository had one commit only (27 December) when I looked, and thermal.md at the head is identical to the pinned version.

In favour: on the hypothesis-free scale the jump is 0.5000000000025 to 0.6, which is 77 percent of the distance to 0.630, and (I.B) is a new comparison in the literal sense of A kind 1.

## Public work

Not found anywhere. Searches done by me, with wordings different from the prior-work notes:

- Block posts: blocks.json has one post, #10056. I downloaded its thermal.md, layers.md and finite.md at the pinned commit and at the head. Words slab, bootstrap interval, hypothesis-free, every beta do not occur. D1 is conditional (uses p and Y from the existence theorem, and the critical two-point bounds E1).
- Newer posts on PC-10886: 26 issues, newest #14658 (30 December) and #13271. Nothing on nu after 07:15 UTC.
- Neighbouring blocks, public issue search, 8 wordings (3/5 correlation length, hyperscaling inequality nu lower bound, gamma + 3 nu, phi^4 every coupling, magnetization exponent 3/10, Wang cubic inequality, correlation length lower bound without assuming exponents, 0.6 nu liminf). I read the Result fields of #8921 (P4), #15447 (B6), #13971 and #13612 (PC-627). None has the statement. #13971 bounds the log-derivative of chi by energy correlations, a different inequality.
- Zenodo, 26 queries with + words, 1 October to 31 December 2026, 54 distinct records. Abstracts read: 25546162 and 25549398 (Goel: nu = 1/(3-E) and magnetization exponent Delta/(3-E), built on Huang's scaling limit, so conditional), 25517958 (Yates: D(-t) xi^3 >=
[... 11261 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:00:03

````
command:
cd /WORK/PC-8200016; timeout 40 python3 -I work/get.py "schr.json=https://inspirehep.net/api/literature/100863?fields=titles,authors,abstracts,publication_info" "yates.json=https://zenodo.org/api/records/25517958" "goel.json=https://zenodo.org/api/records/25546162"; python3 -I - <<'E'
import json,re
d=json.load(open('dl/s1/schr.json'))['metadata'];print(d['titles'][0]['title'],[a['full_name'] for a in d['authors']],d.get('publication_info'));print(d.get('abstracts',[{}])[0].get('value','')[:900])
for f in ('yates','goel'):
    d=json.load(open(f'dl/s1/{f}.json'))['metadata'];print('##',d['title'],[c['name'] for c in d['creators']]);print(re.sub('<[^>]+>','',d['description'])[:1500])
E
python3 -I - <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r("**Corollary 4.1 (d=3).**","**Corollary 5.3 (d=3).**")
r("**Corollary 4.2 (d=3, Ising","**Corollary 5.4 (d=3, Ising")
r("**Corollary 4.3 (uniformity","**Corollary 5.5 (uniformity")
s=s.replace("Corollary 4.3","Corollary 5.5")
r(r"\le\ e\;m\big(u,\,4\sqrt\kappa\;t^{3/2}\big)",r"\le\ e\,m\big(u,\,4\sqrt\kappa\,t^{3/2}\big)")
r("which is read off from the random current formula (3.14) region of 1912.07973 (display for $U_4^\\beta$ in Section 3)","which is read off from the random current formula (3.11) of 1912.07973")
r("The doubling of plane sums is due to Shuyang Xu (Zenodo 25594436, also #10056).","The plane-sum bound of Theorem 3 is due to Shuyang Xu for $n=m$ (Zenodo 25594436) and is (W1) in #10056.")
r("Theorem 3 at $n=m$ is Xu's (Zenodo 25594436). #10056 has Lemma 3.1 (its F4) and $\\nu>3/5$ in $d=3$ for Ising. There the bound is derived at criticality from a large archive of critical-point results, as part of a proof that the exponents exist.",
"The deletion argument of Section 1 and the remainder $(q-v)^2(q+2v)$ are the ones of that file. Theorem 3 for Ising is Xu's for $n=m$ (Zenodo 25594436) and (W1) of #10056 for all $n,m$, and Lemma 3.1 for Ising is (F4) there, credited to Huang. For the exponents, if they exist, $\\gamma+d\\nu\\ge3$ follows in two lines from the cubic inequality, which gives $\\Delta_4\\ge3/2$, and from the relation $2\\Delta_4\\le d\\nu+\\gamma$ of Schrader (Phys. Rev. B 14, 172, 1976). #10056 (thermal.md, (D1)) states $\\nu\\ge3/(6-p)>3/5$ and a magnetization exponent above $3/10$ for $d=3$ Ising. With its $p>1.029$ the number is even larger than $3/5$. That derivation works at criticality and uses the existence of the exponents, which rests there on a large unrefereed archive. Pointwise near-critical bounds of a different kind are in Yates (Zenodo 25517958).")
r("The proof of Theorem 3 for unequal $n,m$ and for phi^4.","Theorem 3 and Lemma 3.1 for phi^4, and an infinite-volume proof of Theorem 3 without tori.")
r("**Open.** Block B1","**Open.** For phi^4 the approach to criticality is in the mass parameter $r$ at fixed $\\lambda$. Other paths to the critical line are not treated. Block B1")
open(p,'w').write(s)
v=open('out/verify.py').read()
import re as R
# printed strings and prose without semicolons
v=v.replace("three identities each; {nk}","three identities each. {nk}").replace("30 digits: largest ratio {mp.nstr(w1,8)}; block","30 digits: largest ratio {mp.nstr(w1,8)}. Block").replace("largest ratio {float(worst):.4f}; plane sums","largest ratio {float(worst):.4f}. Plane sums").replace("1/(2e)-1/e^2; A_2=30003, A_3=3375003; {cnt} four-point sets; moment","1/(2e)-1/e^2. A_2=30003, A_3=3375003. {cnt} four-point sets. Moment").replace("on cylinders; 2J(H(0)-H(1)) <= {ir:.4f}; J chi","on cylinders. Largest 2J(H(0)-H(1)) = {ir:.4f} and largest J chi").replace("(1+xi)^2 <= {cx:.4f}","(1+xi)^2 = {cx:.4f}").replace("(phi^4 site); comparison","(phi^4 site). Comparison")
v=v.replace("sites V (tuple of labels), w[{i,j}] = exp(K_ij), x[i] = exp(a_i); counting measure","sites V (tuple of labels), w[{i,j}] = exp(K_ij), x[i] = exp(a_i), counting measure").replace("open chain; returns","open chain, returns")
v=v.replace("largest ratio <= {math.ceil(float(worst)*1e4)/1e4}'","largest ratio at most {worst.numerator*10000//worst.denominator/1e4 if worst==1 else (worst.numerator*10000//worst.denominator+1)/1e4}'")
open('out/verify.py','w').write(v)
E
cd out; timeout 60 python3 -I verify.py > check_output.txt 2>../runs/err.txt; echo exit $?; grep -n ";" check_output.txt proof.md | head; grep CLAIM check_output.txt; cd ..; grep -n "Corollary\|Lemma [0-9]" out/proof.md | grep -o "^[0-9]*:\*\*[^*]*" | head -40

description:
Open the credited sources, correct the attributions, rerun the checker

timeout:
90000
````

### TOOL RESULT  2026-12-31T09:00:12

````
('schr.json', 4554, b'{"uuid":"[id]","links":{"bib')
('yates.json', 6464, b'{"created": "2026-12-22T10:44:42.282026+00:00", "modified": ')
('goel.json', 8010, b'{"created": "2026-12-22T22:55:25.136047+00:00", "modified": ')
A New Rigorous Inequality for Critical Exponents in the Ising Model ['Schrader, Robert'] [{'year': 1976, 'artid': '172', 'page_start': '172', 'journal_title': 'Phys.Rev.B', 'journal_volume': '14'}]
Defining the correlation length by the φth moment of the magnetization-magnetization correlation, we give a simple proof of the inequality φν(φ)>2Δ4−γ(φ>d) for the ferromagnetic Ising model in d dimensions. We briefly discuss the relevance of this inequality for the constructive φd4 approach.
## Block-variance stability, hyperscaling-type and correlation-loss inequalities for the near-critical three-dimensional Ising model ['Yates, Brandon']
I prove that in the nearest-neighbour Ising model on ℤ&sup3; at coupling K_c &minus; t, for all small t &gt; 0, the block variance per site of every cube of side r stays within relative error C r [D(t) + D(&minus;2t)]^(1/3) of its critical value, where D(h) = P(K_c + h) &minus; P(K_c) &minus; h P&prime;(K_c) is the tangent-subtracted pressure. At each fixed small t, with no exponent assumed, the axial correlation length &xi; satisfies D(&minus;t) &xi;(t)&sup3; &ge; c, the amplitude form of the hyperscaling inequality d&nu; &ge; 2 &minus; &alpha;, because a coupling defect confined to a cube of side D(&minus;t)^(&minus;1/3) costs too little relative entropy to move the critical block variance; a differential inequality for the susceptibility gives &xi;(t) &le; C/t. Run in reverse, the same entropy bookkeeping forces the critical covariance of the bond energy of a cube of side n, a fixed multiple of &xi;(t), with its squared magnetization to be at least c t^(&minus;1) exp[&minus;C n&sup3; t |D&prime;(&minus;t)|] times the second moment of the magnetization. Two further unconditional bounds sit beside these: for 0 &lt; &lambda; &le; 1/(4&chi;_t), with &chi;_t the susceptibility, every spin pair loses at most D(&minus;t)/&lambda; + C &lambda; &Sigma;_x G_{K_c&minus;t}(x)&sup2; of its critical correlation, and the critical covariance of two parallel bonds at distance t is at least c t^(&minus;9), by a weighted triangle inequality for bond covariances.
## Thermal Critical Exponents and Hyperscaling Proved for 3D Ising Magnets ['Goel, Dave']
As a magnet cools to its critical temperature, its correlation length and response to a weak magnetic field diverge. For the nearest-neighbor Ising ferromagnet on the cubic lattice, we prove that both follow power laws on a logarithmic scale, and we find the exponents. Let Δ be the dimension of the spin in the critical theory, and E the lowest positive dimension that is even under a spin flip. Then the correlation length has exponent 1/(3-E) and the susceptibility has exponent (3-2Δ)/(3-E), strictly greater than the mean-field value one. At criticality the energy correlations decay with exponent 2E. We prove hyperscaling for every even magnetic derivative of the pressure at zero field, and we find the exponents of the magnetization and of the field-dependent part of the pressure along every power-law path above the critical temperature. We build on the construction of the critical scaling limit (preprint, Hexagon 2612.02399) and assume neither a scaling ansatz nor numerical input.Lean 4 verification: Lean 4 source: https://github.com/david44hello/paper_3d-ising-thermal-exponents-hyperscaling/tree/v3/lean (checked with lake comparator using nanoda 0.4.32). 18 of 30 checked statements are proved as general statements, for all real p=2Δ and E with 1&lt;p&lt;E&lt;3 where these occur (the inequality γ&gt;1, the hyperscaling identity and the crossover value of Theorem 1.1 as statements about exponents, four steps of Section 9, the finite-graph Lee–Yang theorem with the pressure for
exit 0
CLAIM 1: PASS (cubic inequality for Ising: identities exact, in
[... 1032 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:00:25

````
command:
cd /WORK/PC-8200016; T=/TOOLS
(timeout 55 python3 -I $T/list_issues.py PC-10886 > runs/iss2.txt 2>&1; diff <(grep '^#' /tmp/iss10886.txt) <(grep '^#' runs/iss2.txt) && echo "no new issues") &
(timeout 55 python3 -I $T/list_citing.py 2404.05700 --grep Ising,exponent,length > runs/cit1.txt 2>&1) &
(timeout 55 python3 -I $T/list_citing.py 2107.09243 --grep Ising,exponent,length > runs/cit2.txt 2>&1) &
(timeout 55 python3 -I work/zen.py 'Ising AND "3/5"' 'Ising AND "without assuming"' '"lattice phi^4"' 'Ising AND "mean-field bound"' 'Ising AND Schuture' 'Ising AND "correlation length" AND "lower bound"' > runs/zen2.txt 2>&1) &
(curl -s -m 25 "https://api.github.com/repos/Schuture/physics-commons-solutions/commits?path=swarm/PC-010886-B1&per_page=5" | python3 -I -c "import sys,json;[print(c['sha'][:8],c['commit']['committer']['date'],c['commit']['message'][:80]) for c in json.load(sys.stdin)]") & wait 2>/dev/null
wc -l runs/cit*.txt; cut -c1-200 runs/cit1.txt | head -25; echo ==; cut -c1-200 runs/cit2.txt | head -15; echo ==; cut -c1-170 runs/zen2.txt | head -40; date -u

description:
Repeat the public search before finalising
````

### TOOL CALL WebSearch  2026-12-31T09:00:26

````
query:
doctoral thesis Ising phi^4 near-critical correlation length exponent rigorous lower bound beyond mean-field ν > 1/2 three dimensions

mode:
standard
````

### TOOL CALL WebSearch  2026-12-31T09:00:26

````
query:
github.io OR zenodo "Ising" "d nu + gamma >= 3" OR "ν ≥ 3/5" OR "gap exponent" "3/2" rigorous proof GHS cubic differential inequality

mode:
standard
````

### TOOL RESULT  2026-12-31T09:00:40

````
9be617c5 2026-12-27T00:47:47Z [PC-10886] Solution (3D Ising Track 3, Block B1): existence of the critical expo
no new issues
  10 runs/cit1.txt
  51 runs/cit2.txt
  61 total
== public issues that name 2404.05700: 3
  #9042 2026-12-26  [PC-90688] Solution (ising-3d B3): delta < 3/4 in X_R/R^3, delta < 1/72 at gamma=15/2 & 9/28 conditional, 2D damped gamma < 9, unm  type:solution,no-checker,accepted
  #8487 2026-12-26  [PC-90688] Solution: 3D Ising block B3, partial rotational invariance for energy (gamma < 9, near-record scales) and 1-2 energy n-  type:solution,no-checker,accepted
  #4763 2026-12-21  [PC-10886] Solution: Lattice rank bounds for critical odd and even local probes (3D Ising Track 3B)  type:solution,no-checker,accepted
== papers that cite 2404.05700: 7, 5 with ising/exponent/length
  2026-03-01  Triviality of the scaling limits of critical Ising and φ4 models with effective dimension at least four  10.1214/25-aop1782
  2024-10-04  An alternative approach for the mean-field behaviour of weakly self-avoiding walks in dimensions d>4\documentclass[12pt]{minimal}   2410.03649
  2024-10-04  An alternative approach for the mean-field behaviour of spread-out Bernoulli percolation in dimensions d>6\documentclass[12pt]{min  2410.03647
  2024-06-21  The incipient infinite cluster of the FK-Ising model in dimensions d≥3\documentclass[12pt]{minimal} \usepackage{amsmath} \usepacka  2406.15243
  2024-05-27  The Torus Plateau for the High-Dimensional Ising Model  2405.17353
==
== public issues that name 2107.09243: 8
  #9421 2026-12-26  [Challenge] PC-90272: Pre-proposal preprint Huang (hexagon:2612.02399v2, Cor. 14.10) already implies the full uniform susceptibili  type:challenge,challenge-upheld
  #9108 2026-12-26  [PC-646] Solution: 3D Ising block C1 — 4-star Union-Jack rigidity bound beta >= 4377/10000 = 0.4377 (2.66x #4695)  type:solution,checker-failed,accepted
  #8487 2026-12-26  [PC-90688] Solution: 3D Ising block B3, partial rotational invariance for energy (gamma < 9, near-record scales) and 1-2 energy n-  type:solution,no-checker,accepted
  #8404 2026-12-26  [PC-646] Solution: 3D Ising block C1, translation-symmetry breaking for all beta >= 2183/5000 = 0.4366  type:solution,checker-failed,accepted
  #8203 2026-12-26  [PC-90693] Solution: 3D Ising block P3, explicit critical separation of both magnetic ratios without unrefereed preprint premises  type:solution,no-checker,accepted
  #6989 2026-12-24  [PC-12657] Solution: Uniform log-Sobolev inequality for the 2D lattice sinh–Gordon model for all 0 < b² < 1  type:solution,no-checker,accepted
  #5656 2026-12-23  [PC-90693] Solution: Conditional subpower bounds for both magnetic gaps assuming the two Hexagon inputs  type:solution,no-checker,accepted
  #4331 2026-12-20  [PC-90272] Solution: Uniform bulk susceptibility retention in the critical 3D Ising model under arbitrary surface pinning  type:solution,no-checker,accepted
== papers that cite 2107.09243: 101, 74 with ising/exponent/length
  2026-12-26  Sharp asymptotic bound on the critical temperature of planar Ising ferromagnets  2612.42708
  2026-12-17  An upper gap for the near-critical planar Ising model  2612.28882
  2026-12-16  Scaling relations for the three-dimensional Ising model  2612.27027
  2026-12-16  Planted measures and planar Ising interfaces: Reconstruction, random-field limits, and quenched singularity  2612.27205
  2026-10-19  Berry--Esseen Bounds for High-Temperature Ising Models  2610.25746
==
== Ising AND "3/5"
25620566 2026-12-27 EPI FMAN_ Gobernatio Mentis FMAN_ Illatio FMAN_ Ratio FMAN_ Ratio Intueri FMAN_ Praecepta Ad LLM FMAN_IV_GUE–FMAN φ-FRAM
25582074 2026-12-24 A Unique Ground State Makes the 1D Quantum Spectral Gap Computable
25534726 2026-12-23 Critical droplets as hard spheres: Exponents and equation of state of the Ising universality class
25145609 2026-12-13 Polynomial one-arm decay, slab and truncation shifts, and correlation length for long-range and non-planar percolation
== Ising AND 
[... 1862 more characters cut ...]
````

### TOOL RESULT  2026-12-31T09:00:49

````
Web search results for query: "doctoral thesis Ising phi^4 near-critical correlation length exponent rigorous lower bound beyond mean-field ν > 1/2 three dimensions"

Links: [{"title":"arxiv.org","url":"https://arxiv.org/pdf/2404.05700.pdf"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2404.05700v1"},{"title":"arxiv.org","url":"https://arxiv.org/abs/2404.05700v2"},{"title":"Mathematics > Probability","url":"https://arxiv.org/abs/2404.05700"},{"title":"A New Rigorous Inequality for Critical Exponents in the Ising Model","url":"https://inspirehep.net/literature/100863"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.05700v2"},{"title":"arxiv.org","url":"https://arxiv.org/html/2404.05700v1"},{"title":"5 critical point","url":"https://www.math.csi.cuny.edu/~rosen/5-critical-point.pdf"},{"title":"New lower bounds for the (near) critical Ising and $\\varphi^4$ models' two-point functions","url":"https://arxiv.org/pdf/2404.05700"},{"title":"Non-perturbative states in the 3D phi^4 theory","url":"https://arxiv.org/pdf/hep-lat/9903011"}]

I didn't find a doctoral thesis on this topic, and no source I found proves a rigorous ν > 1/2 bound in three dimensions.

- **Duminil-Copin and Panis (2024, arXiv:2404.05700)** give new near-critical lower bounds on two-point functions for the Ising and φ⁴ models. They show that η = 0 and ν = 1/2 when d ≥ 4. For d = 3, they only obtain a bound on η: if the critical exponent η exists, it satisfies η ≤ 1/2. This bounds η rather than ν, so it doesn't settle the ν question.

- **A continuum φ⁴ paper (Rosen group, Rockefeller University)** states that the critical exponent ν governing the approach to infinite correlations is bounded below (rigorously) by its classical value, 1/2. That is the mean-field value itself, not a bound above it. The source is an older paper with no clear date in the result, so treat it with that caveat.

- **A 1975 paper (Phys. Rev. B 14, 172)** gives a rigorous inequality for the ferromagnetic Ising model in d dimensions that relates ν, the gap exponent Δ, and γ. It is a relation among exponents rather than a direct lower bound of ν > 1/2 in 3D. I didn't check whether it yields a usable bound in d = 3.

Overall, the strongest rigorous statement I found in three dimensions is ν ≥ 1/2. Searching for a thesis or a more recent result on the 3D ν bound, or for the exact context of the 1975 inequality, would be the next steps.


````

### TOOL RESULT  2026-12-31T09:00:51

````
Web search results for query: "github.io OR zenodo "Ising" "d nu + gamma >= 3" OR "ν ≥ 3/5" OR "gap exponent" "3/2" rigorous proof GHS cubic differential inequality"

Links: [{"title":"Ising critical exponents","url":"https://wikipedia.com/wiki/Ising_critical_exponents"},{"title":"Mathematics > Probability","url":"https://arxiv.org/abs/1205.6612v4"},{"title":"86 Aiz Fern highd","url":"https://webspace.science.uu.nl/~ferna107/papers/_86_Aiz_Fern_highd.pdf"},{"title":"Ising critical exponents on random trees and graphs","url":"https://arxiv.org/pdf/1211.3005"},{"title":"Rigorous lower bound of the dynamical critical exponent of the Ising model","url":"https://arxiv.org/pdf/2502.09908"},{"title":"pdf.arxiv.org","url":"https://pdf.arxiv.org/pdf/1612.08809"},{"title":"ar5iv.arxiv.org","url":"https://ar5iv.arxiv.org/html/1205.6612"},{"title":"New rigorous inequality for critical exponents in the Ising model","url":"https://scilit.net/publications/3ff4fa762446070d9928d289508d3859"},{"title":"Some Applications of the Lee-Yang Theorem","url":"https://arxiv.org/pdf/1205.6643"},{"title":"New critical exponent inequalities for percolation and the random cluster model","url":"https://arxiv.org/pdf/1901.10363"}]

The search didn't surface a github.io or Zenodo page, and it didn't find a source that states the "dν + γ ≥ 3" or "gap exponent 3/2" result or a cubic differential inequality proof. I shortened the query to a few keywords, so the operators and quoted phrases weren't used. The results below are related but don't confirm your target statement.

- **Ising magnetization exponent:** Camia, Garban and Newman prove the magnetization exponent on Z² is 1/15. They combine the GHS inequality with the RSW theorem, and the proof relies on the GHS inequality as well as the RSW theorem (arXiv:1205.6612).
- **High-dimensional bounds:** Aizenman and Fernández (J. Stat. Phys. 1986) derive inequalities for the critical exponents β and δ, defined as limits of logarithmic ratios. Their results are in high dimensions, not d = 2 or 3.
- **Differential inequality for a related model:** The Lee-Yang paper (arXiv:1205.6643) uses the GHS inequality to show that ∂²⟨σ_x⟩_h/∂h² ≤ 0 for h > 0, and it also records a bound on the exponent δ.
- **Closest analogue to a cubic differential inequality:** arXiv:1901.10363 applies a differential inequality to percolation and the random cluster model, and the differential inequality yields γ ≤ δ − 1 and Δ ≤ γ + 1, with quantitative versions derived from it. This is for percolation, not Ising.
- **Original rigorous Ising inequality:** A 1976 Physical Review B note (Scilit) gives a simple proof of the inequality for the ferromagnetic Ising model in dimensions, with the correlation length defined through a moment of the correlation. The abstract doesn't name the inequality, so I can't confirm it's the one you want.

Next steps: search for the exact phrase "dν + γ ≥ 3" with "Griffiths-Hurst-Sherman" or "Rushbrooke," or look for the Zenodo or github.io document directly by its title.


````

## ASSISTANT  2026-12-31T09:00:53

One new arXiv title looks close: 2612.27027, "Scaling relations for the three-dimensional Ising model". I'm checking it before I finalise.

### TOOL CALL Bash  2026-12-31T09:00:55

````
command:
cd /WORK/PC-8200016; timeout 45 python3 -I /TOOLS/read_paper.py 2612.27027 > runs/p27027.txt 2>&1; head -60 runs/p27027.txt | cut -c1-1300; C=/PAPERS/2612.27027.txt; grep -n -i "3/5\|nu\\\\geq\|nu \\\\ge\|\\\\nu\\\\ge\|tfrac{3}{5}\|frac{3}{5}\|lower bound" $C | cut -c1-260 | head -20

description:
Read the abstract of a possibly overlapping paper
````

### TOOL RESULT  2026-12-31T09:00:55

````
cache file: /PAPERS/2612.27027.txt (2383 lines)
# Scaling relations for the three-dimensional Ising model

arXiv:2612.27027 (fetched 2026-12-28)

## Abstract

For the critical Ising model on $\mathbb{Z}^3$, we establish scaling relations without assuming the existence of critical exponents. In particular, if the two-point exponent $\eta$ exists, then the free and wired FK one-arm exponents $\rho_{\mathrm{f}}, \rho_{\mathrm{w}}$ and the critical isotherm exponent $\delta$ exist and satisfy $\rho_{\mathrm{f}} = \rho_{\mathrm{w}} = (1+\eta)/2 = 3/(\delta+1)$. We also prove a Gladkov-type three-point inequality for FK-Ising on locally finite graphs. Combining our results with recent estimates of Huang [Hexagon: 2612.01421v1 , Hexagon: 2612.02399v2 ], we determine, up to multiplicative constants, the probability that a fixed number of prescribed points in $\mathbb{Z}^3$ belong to the same critical FK cluster.

Full text source: arxiv html

section headings:
   11: # Scaling relations for the
   28: ###### Abstract
   42: ## 1 Introduction
   75: ###### Theorem 1.1 .
   95: ###### Corollary 1.2 .
  117: ###### Proposition 1.3 .
  137: ###### Theorem 1.4 .
  156: ###### Theorem 1.5 .
  212: ###### Proposition 1.6 .
  226: ###### Proposition 1.7 .
  238: ### 1.1 Related works
  297: ### 1.2 Proof overview
  361: ## 2 From a single cluster to the free one-arm bound
  375: ### 2.1 One source and two targets
  389: ###### Proof of Theorem 1.4 .
  469: ###### Proposition 2.1 .
  477: ###### Proof.
  488: ### 2.2 An inequality on finite graphs
  495: ###### Proposition 2.2 .
  515: ###### Proof of Proposition 2.2 .
  550: ## 3 Comparison with free fluctuations
  552: ### 3.1 Motivation and the two estimates
  647: ###### Proposition 3.1 .
  667: ###### Proposition 3.2 .
  679: ### 3.2 Proofs of the exponent relations
  731: ###### Proof of Theorem 1.1 .
  884: ###### Proof of Corollary 1.2 .
  898: ### 3.3 Fixed-scale comparisons and annulus crossings
  906: ###### Proposition 3.3 .
  937: ###### Proof of Proposition 1.3 .
  967: ###### Proof of Proposition 3.3 .
  985: ###### Corollary 3.4 .
  999: ###### Proof.
 1091: ### 3.4 Connections among finitely many points
 1162: ###### Lemma 3.5 .
 1171: ###### Proof.
 1266: ###### Proof of Theorem 1.5 .
 1339: ### 3.5 Partitions of the marked points
 1345: ###### Corollary 3.6 .
 1355: ###### Proof.
 1391: ### 3.6 Magnetization and cluster volume
 1401: ###### Proposition 3.7 .
 1423: ###### Proof.
 1472: ## 4 The surface estimate
 1491: ### 4.1 Separation at fixed means
 1505: ###### Lemma 4.1 .
 1511: ###### Proof.
 1530: ###### Lemma 4.2 .
129:The free one-arm lower bound relies on a three-point estimate.
178:and ( 3.18 ), both proved under ( UB ). The lower bound for
304:( 1.4 ) to a plane gives the free one-arm lower bound
326:obtain the upper bound in Theorem 1.5 . For the lower bound we
626:Indeed, use $\ell^{1}$ shells for the lower bounds and maximum-norm
866:A larger surface sum gives a stronger bound. We have two lower bounds
893:$\rho\leq 3/4$. The lower bound ( 5.7 ) and the upper bound
960:Combining this lower bound with ( 5.6 ) at $r=R$ and
1023:Proposition 3.2 gives the lower bound on the negative logarithm.
1068:the strict lower bound on $\underline{\rho}_{\mathrm{f}}$ and $\underline{\rho}_{\mathrm{w}}$. Thus
1080:For the lower bound see Appendix A.1 . For the upper bound,
1100:lower bound, a second moment will require the upper bound with two
1151:In the induction for the lower bound we must control the probability
1250:most $\phi(A)G_{L}^{+}(x,w)$. Subtract the FKG lower bound for
1316:preceding lower bound. We obtain
1359:gives a lower bound on the maximum. To bound it from above, list the
1382:Each coarsening gives a lower bound by FKG and Theorem 1.5 .
1450:at radius $LR$ gives the lower bound $c\pi_{\mathrm{f}}(LR)\asymp\sqrt{g(R)}$.
1463:give the lower bound.
1503:In general this is a lower bound on the first-order change.
````

## ASSISTANT  2026-12-31T09:01:08

No overlap there, since that paper works only at criticality. The main target is fully proved, so I'm writing the remaining deliverables with the credit and scope points from the review built in.

### TOOL CALL Bash  2026-12-31T09:01:53

````
command:
cd /WORK/PC-8200016; cat > /tmp/w.py <<'E'
import json,subprocess
O='out/'
open(O+'README.md','w').write(r'''# nu >= 3/(d+2) for the Ising model and for lattice phi^4 at every coupling

PC-10886, block B1. This is a partial result. It does not prove that the critical exponents exist. It proves a lower bound on the growth of the correlation length that holds at every point below criticality, whether or not the exponents exist.

**Result.** Let xi be the correlation length and chi the susceptibility on Z^d, d >= 2, nearest neighbours.
- Ising, all 0 < beta < beta_c: `(log(beta_c/beta))^3 * chi * (1+xi)^d >= 2 c_d` and `chi <= (1+xi)^2/beta`.
- phi^4 with weight exp(-sum(lambda phi^4/24 + r phi^2/2) + sum_edges phi_x phi_y), all lambda > 0 and r > r_c(lambda): `(r-r_c)^3 * chi * (1+xi)^d >= c_d * lambda` and `chi <= (1+xi)^2`.
- So liminf nu >= 3/(d+2). This is 3/5 in d=3 and 3/4 in d=2. The constant is explicit: c_d = 1/(16 * 83^3 * 3(4 d d! 25^d + 1)), with c_3 >= 3.2e-14 and c_2 >= 3.6e-12.
- No existence of exponents, no scaling limit and no numerical input is used.

The previous hypothesis-free bound in d=3 was nu >= 1/(2 - 10^-11), about 0.5000000000025 (#8921, block P4). The expected value is about 0.630.

## Claims

1. (Theorem 1) Cubic inequality for finite Ising ferromagnets in local form. Known, proved again here.
2. (Theorem 2) Cubic inequality for phi^4 on every finite graph: -U4(Y,Y,Y,Y) >= sum_x lambda_x D_x^3 / <phi_x Y>^2 with D_x = -d<Y^2>/dr_x. The constant 1 is optimal (tree level).
3. (Theorem 3) Plane sums: q(n+m) <= 2 q(n) q(m) below criticality, for Ising (known) and phi^4.
4. (Theorem 4) The main bounds above. Corollary 5.5: for phi^4 on a lattice of spacing eps the bound reads (m^2 - m_c^2(eps))^3 chi (eps+xi)^d >= c_d lambda, with the same constant for every eps.
5. (Theorem 5) m_+(beta') <= e m(beta, 2 sqrt(2) t^(3/2)) with t = log(beta'/beta) > 0, for every beta. For phi^4: m_+(r-t) <= e m(r, 4 t^(3/2)/sqrt(lambda)). With the critical isotherm of #8921 the magnetization exponent of 3D Ising is above 3/10 in the limsup sense m_+ <= C t^(3/10).

All theorems are proved in `proof.md`. `verify.py` checks the algebra and the constants exactly and tests the inequalities on examples.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about 5 seconds, output in `check_output.txt`). Every claim has a negative control.

## What was known, and what is new

- The cubic inequality is due to Yunkang Wang (hexagon 2612.07776, Theorem 9.1). Its local form and the deletion proof of Section 1 are in #10056 (thermal.md, (D2)). The plane-sum bound is due to Shuyang Xu (Zenodo 25594436) and is (W1) in #10056. The deletion lemma behind it is (F4) in #10056.
- If the exponents exist, gamma + d nu >= 3 follows in two lines from the cubic inequality and Schrader's relation 2 Delta_4 <= d nu + gamma (Phys. Rev. B 14, 172, 1976).
- **Closest earlier result:** #10056, thermal.md, (D1). It states nu >= 3/(6-p) > 3/5 and a magnetization exponent above 3/10 for 3D Ising. It works at criticality and uses the existence of the exponents, which rests there on a large unrefereed archive.
- New here: the step from the differential inequality to a pointwise bound for every temperature below criticality, for all d >= 2, with explicit constants and without critical input. The phi^4 inequality with its optimal constant, and nu >= 3/(d+2) for phi^4 at every coupling, uniformly in the lattice spacing. The comparison in claim 5. A short proof of chi <= (1+xi)^2/J.

## What stays open

- Existence of eta, nu and the magnetization exponent as limits (the goal of block B1).
- Any value of nu above 3/5 by this method. The method cannot pass 3/(5-eta).
- For phi^4 the critical point is approached in r at fixed lambda. Other paths are not treated. Convergence to a continuum limit is not proved.
- In d >= 4 the value nu = 1/2 was known (arXiv 2404.05700), and in d = 2 Ising has nu = 1.
''')
src=["Y. Wang, Integer thresholds and the Lee-Yang edge of the cubic Ising model, hexagon 2612.07776, https://hexagonmath.org/abs/2612.07776, abstract page. The content of Theorem 9.1 is taken from its description in #10056",
"Physics Commons #10056, files thermal.md, layers.md, finite.md, https://github.com/Schuture/physics-commons-solutions/tree/9be617c56d9ebf8f147ed0bea4e5a0fbf98cec9c/swarm/PC-010886-B1, local cubic inequality (D2), exponent bounds (D1), plane sums (W1), deletion lemma (F4)",
"Physics Commons #8921, proof.md, Theorem 2 and Corollary 1.1, https://github.com/OpenRSI-Foundation/physics-commons/issues/8921, earlier bound on nu, critical isotherm, susceptibility bound",
"S. Xu, A half-weight bound for the zero-momentum mass in the disordered Ising model, Zenodo 25594436, https://zenodo.org/records/25594436, abstract, doubling of plane sums",
"J. Ding, J. Song, R. Sun, arXiv 2107.09243, https://arxiv.org/abs/2107.09243, Corollary 1.3 and Remark 1.5, covariance is largest at zero field",
"H. Duminil-Copin, R. Panis, arXiv 2404.05700, https://arxiv.org/abs/2404.05700, Section 1, Messager and Miracle-Sole inequality, known values for d >= 4",
"M. Aizenman, H. Duminil-Copin, arXiv 1912.07973, https://arxiv.org/abs/1912.07973, formula (3.11), sign of U4, and Section 2, Griffiths-Simon class",
"H. Duminil-Copin, 100 years of the (critical) Ising model on the hypercubic lattice, arXiv 2208.00864, https://arxiv.org/abs/2208.00864, (4.1), Griffiths inequalities",
"B. Simon, R. B. Griffiths, The (phi^4)_2 field theory as a classical Ising model, Commun. Math. Phys. 33 (1973) 145, https://link.springer.com/article/10.1007/BF01645626, abstract, block spin approximation (the proof used here is written out in proof.md)",
"R. Schrader, A new rigorous inequality for critical exponents in the Ising model, Phys. Rev. B 14, 172 (1976), https://inspirehep.net/literature/100863, abstract, relation between nu, Delta_4 and gamma",
"B. Yates, Zenodo 25517958, https://zenodo.org/records/25517958, abstract, pointwise near-critical bounds of a different kind",
"D. Goel, Zenodo 25546162, https://zenodo.org/records/25546162, abstract, nu = 1/(3-E) for 3D Ising from the critical scaling limit, no number",
"Q. Ma, Zenodo 25749618, https://zenodo.org/records/25749618, abstract, remainder in the GHS inequality, no temperature derivative",
"Scaling relations for the three-dimensional Ising model, arXiv 2612.27027, https://arxiv.org/abs/2612.27027, abstract and headings, critical point only, no overlap",
"A. Pelissetto, E. Vicari, arXiv 2510.17637, https://arxiv.org/abs/2510.17637, title and search abstract, conjecture nu >= 1/(2-eta), weaker than 3/5 in d=3"]
open(O+'sources.md','w').write('# Sources opened\n\n'+'\n'.join('- '+s+'.' for s in src)+'\n')
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
open(O+'log.md','w').write(f'''# Log (UTC)

- 2026-12-31 08:45. Start. Read the problem, the plan and the prior-work search. Public issue search on PC-10886: one post on block B1 (#10056).
- 2026-12-31 08:47. Searches on Zenodo and the web for the exact claim. Nothing found.
- 2026-12-31 08:50. Went through the deletion induction, the block limit and the slab argument by hand. Changes against the plan: the torus for the plane sums is replaced by a Fourier bound in infinite volume. The classical infrared bound is replaced by a shift of the transfer matrix, which gives chi <= (1+xi)^2/J. The fourth-cumulant constant is smaller, because a pair at distance D/2 instead of D/3 is available.
- 2026-12-31 08:54. verify.py written. All five claims pass and all negative controls fail as they should.
- 2026-12-31 08:58. proof.md written in full.
- 2026-12-31 08:59. Independent test with separate code: 280 random phi^4 triangles (3D grids at two resolutions, site-dependent parameters) and random 4 x 4 Ising tori. Largest ratio 0.9954 for Theorem 2, 0.9918 for Lemma 3.1, 0.626 for Theorem 1. No violation.
- 2026-12-31 08:59. Correction: the plane-sum bound for unequal distances is already in #10056 (W1). The text now says so.
- 2026-12-31 09:00. Second public search (issues, Zenodo, citing papers, thesis and web pages). No new post, no overlap. Schrader 1976 and Yates 2026 added to the credits.
- Dead end: phi^4 with the inverse temperature as parameter at fixed single-site measure. It needs a bound of Cov(phi_x^4, F) by Cov(phi_x^2, F) that we do not have. Listed as open.
- {now}. Deliverables written.
''')
r={[setup field],"claim":"partial result",
"title":"nu >= 3/5 in d=3 for Ising and for lattice phi^4 at every coupling, existence of exponents not assumed",
"open_part":"Block B1 of PC-10886 (critical exponents of the 3D Ising model). We prove a lower bound on the growth of the correlation length that holds without assuming that nu exists. Existence of the exponents as limits is not proved.",
"builds_on":"#10056 (local cubic inequality, plane sums, deletion lemma, all proved again here), #8921 (only for two corollaries: strict inequality above 3/5 and the magnetization exponent of 3D Ising)",
"result":"For the nearest-neighbour Ising model on $Z^d$, $d \\ge 2$, and every $0<\\beta<\\beta_c$ we prove $(\\log(\\beta_c/\\beta))^3 \\chi (1+\\xi)^d \\ge 2c_d$ and $\\chi \\le (1+\\xi)^2/\\beta$ with an explicit $c_d$, where $c_3 \\ge 3.2 \\cdot 10^{-14}$. Hence $\\liminf \\nu \\ge 3/(d+2)$, which is $3/5$ in $d=3$. No existence of exponents, no scaling limit and no numerical input is used. The same holds for lattice $\\varphi^4$ at every coupling $\\lambda>0$: $(r-r_c)^3 \\chi (1+\\xi)^d \\ge c_d \\lambda$ for all $r>r_c(\\lambda)$, and the bound is uniform in the lattice spacing. The engine for $\\varphi^4$ is a new cubic inequality on finite graphs, $-U_4(Y,Y,Y,Y) \\ge \\sum_x \\lambda_x D_x^3/\\langle\\varphi_x Y\\rangle^2$ with $D_x=-\\partial\\langle Y^2\\rangle/\\partial r_x$, whose constant is optimal. We also prove $m_+(\\beta') \\le e m(\\beta, 2\\sqrt{2} t^{3/2})$ with $t=\\log(\\beta'/\\beta)>0$ for every $\\beta$. With the critical isotherm of #8921 this gives $m_+ \\le C (\\beta-\\beta_c)^{3/10}$ just above $\\beta_c$ in $d=3$. The existence of the exponents, which is the goal of block B1, stays open.",
"checker_note":"verify.py checks the deletion identities, the constants and the finite lemmas in exact arithmetic and tests the inequalities on Ising and phi^4 examples, with a negative control for each claim. The theorems rest on the written proof in proof.md.",
"sources":src,
"software":"Python 3.12.9, numpy 2.3.4, mpmath 1.4.1",
"notes":["Method: cubic inequality for the fourth cumulant, Hoelder, a two-slab argument and a bootstrap in the temperature, with a spectral representation of plane sums.",
"Hypotheses: nearest-neighbour coupling, zero field, d >= 2 for the main theorem. For phi^4 the critical point is approached in r at fixed lambda.",
"Quoted inputs: Griffiths inequalities, negativity of U4, and the covariance comparison of Ding, Song and Sun.",
"Closest earlier result: #10056, thermal.md, (D1), nu >= 3/(6-p) > 3/5 for 3D Ising. It is derived at criticality and uses the existence of the exponents. New here: a pointwise bound for every temperature below criticality without that input, all d >= 2, explicit constants, and phi^4 at every coupling.",
"Credits: the cubic inequality is due to Wang (hexagon 2612.07776), the plane-sum doubling to Xu (Zenodo 25594436), and the exponent relation 2 Delta_4 <= d nu + gamma to Schrader (1976).",
"Earlier hypothesis-free bound: nu >= 1/(2 - 10^-11) in #8921 (block P4).",
"Open: existence of the exponents, values of nu above 3/5 without further input, other paths to the phi^4 critical line, convergence to a continuum limit."],
[setup field]}
assert len(r['title'])<=110; assert '\\,' not in r['result'] and '\\\\' not in r['result']
json.dump(r,open(O+'summary.json','w'),indent=1,ensure_ascii=False)
open('notes.md','w').write('''# Notes
Main target proved in full (out/proof.md, Theorems 1-5). phi^4 included. notes_plan_review.md read, its open steps 1-5 are all written out.
Main objection in notes_plan_review.md (novelty, credit, block fit): answered in README "What was known" and proof Section 7. Release stage: decide B1 or P4 (record moved is #8921 in P4).
Self-review:
- Direction of bounds: 4/83 < 1/(2e)-e^-2 tested with rational enclosures of e, lower bound of the gap used. log_up is an upper bound and s' increases in K, right direction. c_d printed as lower bounds (3.2e-14 <= 3.238e-14, 3.6e-12 <= 3.643e-12).
- A'_d: two pairings with a pair >= D/2, (4M+1)^d <= 1+5^d M^d, moment 2d d!(1-a)^-d, R=5L. Rechecked by hand, exhaustive check of the pairing step.
- Edge cases: L=1 for small xi, h_j=0 components, one-site graph (equality), a=0 excluded by H(1)>0, u_c infinite is vacuous.
- Limits: Lambda first with S' and B fixed, then S' up, then B up. gamma strict because u1-u0 < delta.
- Model: chi, xi as in the question. xi equals the axial length (remark (d), uses MMS).
- Printed floats in check_output are test ratios, no enclosures.
- Independent code: work/indep.py.
Not done: beta as parameter for phi^4 at fixed single-site measure (needs Cov(phi^4,F) <= C Cov(phi^2,F)).
''')
E
python3 -I /tmp/w.py && cp work/indep.py out/src/independent_test.py; cd out; for f in README.md proof.md sources.md log.md summary.json check_output.txt; do grep -c ";" $f; done; grep -n -i "notes_plan.md\|brief\|notes_literature.md\|attack\|PC-8[123]" *.md summary.json src/* | head; rmdir runs 2>/dev/null; ls -R . | head -20; tail -22 check_output.txt | cut -c1-230; ls ../out/__pycache__ 2>/dev/null

description:
Write README, result, sources, log and notes, then check style rules
````

### TOOL RESULT  2026-12-31T09:01:53

````
Exit code 2
0
0
0
0
0
0
.:
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
src
verify.py

./src:
independent_test.py
  exact: 48 deletion steps, three identities each. 60 instances of (K), largest ratio at most 1.0
  negative control: constant 1.05 is violated (ratio 1.0500 > 1)
CLAIM 1: PASS (cubic inequality for Ising: identities exact, inequality exact on instances)
  float test: 105 resolved phi^4 chains (1 to 8 sites), 0 unresolved and not counted, largest ratio 1.000000
  one site, 30 digits: largest ratio 0.99992971. Block limit error 0.0103 (N=100) to 0.0011 (N=6400)
  negative control: 1.05 lambda is violated at lambda=0.01, r=1 (ratio 1.04993 > 1)
CLAIM 2: PASS (cubic inequality for lattice phi^4: tested on chains, block limit of the constant tested)
  exact: prediction lemma on 60 graphs, largest ratio 0.5823. Plane sums, 48 triples, largest H(0)H(n+m)/(H(n)H(m)) = 1.0011 (allowed 2)
  negative control: constant 1 in place of 2 is violated (1.0011 > 1)
CLAIM 3: PASS (q(n+m) <= 2 q(n) q(m): prediction lemma and plane sums exact on instances)
  exact: 4/83 < 1/(2e)-1/e^2. A_2=30003, A_3=3375003. 5824 four-point sets. Moment lemma d<=6
  c_2 >= 3.6e-12, c_3 >= 3.2e-14 (exact comparison). Negative control: 4/82 fails
  float test: growth ratio 0.484755 on the chain, 0.6939 on cylinders. Largest 2J(H(0)-H(1)) = 0.6194 and largest J chi/(1+xi)^2 = 0.4376
CLAIM 4: PASS (main theorem: explicit constants and finite lemmas exact, analytic lemmas tested)
  float test: field inequality, ratio 0.994395 (chain), 0.999907 (phi^4 site). Comparison on 120 cases, largest ratio 0.3928
  negative control: 1.1 lambda is violated in the field form (1.0999 > 1)
CLAIM 5: PASS (magnetization comparison: constants exact, inequality tested on examples)
The theorems rest on the written proofs in proof.md. PASS refers to the checks named in each line.
````

### TOOL CALL Bash  2026-12-31T09:02:06

````
command:
cd /WORK/PC-8200016; python3 -I - <<'E'
s=open('out/log.md').read()
s=s.replace("- 2026-12-31 08:47. Searches","- 2026-12-31 08:45 to 08:54. Searches").replace("- 2026-12-31 08:50. Went","- 2026-12-31 08:45 to 08:54. Went").replace("- 2026-12-31 08:59. Independent","- 2026-12-31 08:58 to 09:00. Independent").replace("- 2026-12-31 08:59. Correction","- 2026-12-31 08:58 to 09:00. Correction")
open('out/log.md','w').write(s)
r=open('out/README.md').read()
a="With the critical isotherm of #8921 the magnetization exponent of 3D Ising is above 3/10 in the limsup sense m_+ <= C t^(3/10)."
assert a in r
open('out/README.md','w').write(r.replace(a,"With the critical isotherm of #8921 this gives m_+ <= C (beta-beta_c)^(3/10) just above beta_c for 3D Ising."))
E
cd out && timeout 60 python3 -I verify.py 2>/dev/null | cmp - check_output.txt && echo same; python3 -I -c "import json;d=json.load(open('summary.json'));print(d['setup field'],len(d['title']),len(d['sources']))"; timeout 30 python3 -I /TOOLS/list_issues.py PC-10886 | grep -c '^#'; date -u

description:
Fix log times, confirm the checker output is reproducible
````

### TOOL RESULT  2026-12-31T09:02:11

````
same
[setup value] 102 15
26
Thu Dec 31 09:02:11 UTC 2026
````

## ASSISTANT  2026-12-31T09:02:13

Done.

## USER  2026-12-31T09:15:06

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T09:15:11

````
command:
cd /WORK/PC-8200016; date -u; ls -la . out; wc notes_review.md; cut -c1-3000 notes_review.md | head -150

description:
Read the review
````

### TOOL RESULT  2026-12-31T09:15:11

````
Thu Dec 31 09:15:11 UTC 2026
.:
total 188
drwxrwxr-x    8 user user  4096 Dec 31 09:15 .
drwxrwxr-x 1790 user user 69632 Dec 31 09:14 ..
-rw-rw-r--    1 user user 14271 Dec 31 08:58 notes_plan_review.md
-rw-rw-r--    1 user user  9125 Dec 31 08:43 notes_statement.md
drwxrwxr-x    3 user user  4096 Dec 31 08:50 dl
drwxrwxr-x    2 user user  4096 Dec 31 08:43 input
-rw-rw-r--    1 user user  1248 Dec 31 09:01 notes.md
drwxrwxr-x    3 user user  4096 Dec 31 09:01 out
-rw-rw-r--    1 user user 12681 Dec 31 08:43 notes_plan.md
-rw-rw-r--    1 user user  3195 Dec 31 08:43 notes_literature.md
drwxrwxr-x    2 user user  4096 Dec 31 08:43 probe
-rw-rw-r--    1 user user 11591 Dec 31 09:15 notes_review.md
drwxrwxr-x    2 user user  4096 Dec 31 09:00 runs
drwxrwxr-x    2 user user  4096 Dec 31 08:58 work

out:
total 100
drwxrwxr-x 3 user user  4096 Dec 31 09:01 .
drwxrwxr-x 8 user user  4096 Dec 31 09:15 ..
-rw-rw-r-- 1 user user  3812 Dec 31 09:02 README.md
-rw-rw-r-- 1 user user  1749 Dec 31 09:00 check_output.txt
-rw-rw-r-- 1 user user  1634 Dec 31 09:02 log.md
-rw-rw-r-- 1 user user 37149 Dec 31 09:00 proof.md
-rw-rw-r-- 1 user user  6024 Dec 31 09:01 summary.json
-rw-rw-r-- 1 user user  2701 Dec 31 09:01 sources.md
drwxrwxr-x 2 user user  4096 Dec 31 09:01 src
-rw-rw-r-- 1 user user 20676 Dec 31 09:00 verify.py
   94  2046 11591 notes_review.md
[setup line removed]
Closest earlier result: Commons #10056, thermal.md (D1): nu >= 3/(6-p) > 3/5 for 3D Ising at criticality, given that the exponents exist. For claim 5: Y. Wang, hexagon 2612.07776, Theorem 9.1 and (9.6), which already has the Ising magnetization comparison in a stronger form.
[setup line removed]

# Does it settle the whole question?

Question (input/problem.json): "Show that η, ν and the magnetization exponent exist as limits in d = 3."

- eta exists as a limit: not touched. No claim.
- nu exists as a limit: not touched. Theorem 4 gives only liminf log xi / log(1/(beta_c-beta)) >= 3/5, without assuming existence. That is a bound, not existence.
- magnetization exponent exists as a limit: not touched. Corollary 6.2 gives m_+ <= C (beta-beta_c)^(3/10+), and it rests on #8921.
- Nothing in the question was narrowed silently. The README says in its second sentence that existence is not proved. The label "partial result" is right.

# Reason for HOLD (one fatal problem, fixable)

**F1. Theorem 5 (claim 5) is listed as new, and for Ising it is already public, in a stronger form, in the paper the submission names as its engine.**

- Wang, hexagon 2612.07776v1, Section 9, Theorem 9.1, (9.1): `2(h m_h + K m_K)^3 <= -m^2 m_hh` and `0 <= K d_K log m <= h^(-2/3)`, on every finite graph with common field h > 0.
  The first part is exactly Lemma 6.1 for Ising (kappa = 1/2). The submission does not credit it in Section 6.
- Wang (9.6): `0 <= log( m(K2,h)/m(K1,h) ) <= h^(-2/3) log(K2/K1)` for 0 < K1 <= K2, and "This integrated form passes directly to the lattice."
  Put t = log(K2/K1) and h = t^(3/2). Then m_+(K2) <= m(K2,h) <= e m(K1, t^(3/2)). Theorem 5 states m_+(beta') <= e m(beta, 2 sqrt(2) t^(3/2)). Since m grows with the field, Wang's line implies Theorem 5 for Ising and is stronger (field t^(3/2) in place of 2.83 t^(3/2), same constant e).
- Wang Section 10.1 uses exactly this comparison ("With K1 
[... 9370 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:15:27

````
command:
cd /WORK/PC-8200016; ls dl dl/*| head -30; which gs; [ -f dl/hex/wang.txt ] || { mkdir -p dl/hex; timeout 60 gs -q -dSAFER -dBATCH -dNOPAUSE -sDEVICE=txtwrite -o dl/hex/wang.txt dl/s1/hexpdf.pdf; }; wc -l dl/hex/wang.txt; grep -n "9\.1\|(9\.[0-9])\|10\.[12]\|Lee.Yang theorem\|φ4\|phi" dl/hex/wang.txt | cut -c1-160 | head -50

description:
Extract the text of Wang's paper and locate the sections
````

### TOOL RESULT  2026-12-31T09:15:28

````
dl:
s1

dl/s1:
finite.md
goel.json
hex.html
hexpdf.pdf
i8921.json
layers.md
ma.json
p8921.md
schr.json
sg.pdf
sgs.html
th.json
thermal.md
tree.json
wang.txt
xu.json
yates.json
/usr/bin/gs
1624 dl/hex/wang.txt
grep: dl/hex/wang.txt: binary file matches
````

### TOOL CALL Bash  2026-12-31T09:15:30

````
command:
cd /WORK/PC-8200016; timeout 40 python3 -I work/get.py "demin.json=https://zenodo.org/api/records/25154316" >/dev/null; python3 -I -c "
import json,re
d=json.load(open('dl/s1/demin.json'))['metadata'];print(d['title'],[c['name'] for c in d['creators']],d['publication_date']);print(re.sub('<[^>]+>','',d['description'])[:1800])"; T=/TOOLS/read_paper.py; timeout 40 python3 -I $T 1205.6643 --grep "Lee-Yang" | cut -c1-420 | head -14; timeout 40 python3 -I $T 2208.00864 --grep "Yang" | cut -c1-300 | head -8; timeout 40 python3 -I $T 2404.05700 --grep "Glimm" | cut -c1-260 | head -5; timeout 40 python3 -I $T 1205.6643 | head -8 | cut -c1-900

description:
Open the Demin record and a Lee-Yang source
````

### TOOL RESULT  2026-12-31T09:15:32

````
Slab thresholds and correlation lengths for the Ising model in dimension three and above ['Demin, Daniil'] 2026-12-13
For the nearest-neighbour Ising model on Z^d (d &gt;= 3), we prove polynomial upper bounds on the correlation length on both sides of the phase transition. In dimension three, the free FK-Ising threshold in the slab Z^2 x [-n, n] differs from the bulk threshold by at most C n^{-1/6192}, and every power C_1 &gt; 68 suffices in the subcritical correlation length bound C (beta_c - beta)^{-C_1}. In the ordered phase, we bound the correlation lengths for truncated plus-state spin correlations and exponential FK weak mixing by powers of (beta - beta_c)^{-1} near criticality, using the reciprocal of a lower limit of negative logarithmic decay rates for the ordered-phase correlations. We prove global Holder continuity of the spontaneous magnetization and, in dimension three, m(beta_c + t) &lt;= C_gamma t^gamma for every 0 &lt; gamma &lt; 1/176257. The proof uses Pei's arm estimates: a comparison of boundary partitions at a selected inverse temperature yields a free surface estimate, and a comparison of two random currents then extends control to every larger inverse temperature.
    1: # Some Applications of the Lee-Yang Theorem
    7: For lattice systems of statistical mechanics satisfying a Lee-Yang property (i.e., for which the Lee-Yang circle theorem holds), we present a simple proof of analyticity of (connected) correlations as functions of an external magnetic field h, for Re h > 0 or Re h < 0. A survey of models known to ha
   11: # SOME APPLICATIONS OF THE LEE-YANG THEOREM
   23: For lattice systems of statistical mechanics satisfying a Lee-Yang property (i.e., for which the Lee-Yang circle theorem holds), we present a simple proof of analyticity of (connected) correlations as functions of an external magnetic field $h$, for $\textrm{Re}\ \!h\neq 0$. A survey of models known
   32: In this note, we offer a short review of the present “status quo” regarding this so-called Lee-Yang theorem (Section 2), and then sketch some applications, using some novel arguments. Our main results can be found in Sections 3 and 4 . Here is a brief summary. For simplicity, we consider models on t
   57: For certain choices of $(\Phi,\mu_{0})$ (see Section 2 for an overview), the partition function $Z_{\beta,\Lambda}(\Phi)$ is known to be non-zero in the regions $\mathbb{H}_{\pm}=\{h\in\mathbb{C}:\pm\mathrm{Re}\ \!h>0\}$. This is the famous Lee-Yang theorem.
   60: Assuming that the pair $(\Phi,\mu_{0})$ and the boundary conditions imposed at $\partial{\Lambda}$ are such that the Lee-Yang theorem holds (and under suitable assumptions on the decay of the measure $\mu_{0}$ at infinity),
   63: &\text{have a unique thermodynamic limit analytic in $ $ in the Lee-Yang regions $ $},\end{split}$
   68: At first, $\Lambda$ is chosen to be a rectangle and periodic boundary conditions are imposed at $\partial\Lambda$. But the result can be seen to hold for arbitrary boundary conditions for which the Lee-Yang theorem is valid.
   69: Earlier results of this kind can be found in [ 11 , 12 ] , where the example of the Ising ferromagnet is treated. Our methods enable us to extend ( 1.4 ) to systems of multi-component spins ($N\geq 2$) satisfying a Lee-Yang theorem, as discussed at the end of Section 3 . Such systems include the rot
   73: ## 2 The Lee-Yang theorem - a tour d’horizon
   75: In this section, we present an overview of classical (and quantum) lattice systems for which a Lee-Yang theorem is known to hold. For the sake of clarity, the models of interest are divided into four groups.
  109: In the (physically most relevant) case of positive measures, Lieb and Sokal [ 18 ] have obtained rather deep insights regarding the Lee-Yang property ( 2.4 ). In order to summarize salient features of their findings, we introduce some further notation. For any $a\geq 0$ and $n\in\mathbb{N}$, let $\m
  110: We denote by $\overline{\mathcal{P}}_{a+}(O
[... 3016 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:15:35

````
command:
cd /WORK/PC-8200016; tr -d '\000' < dl/hex/wang.txt > dl/hex/w.txt; sed -n '970,1140p' dl/hex/w.txt | cut -c1-190; sed -n '365,370p' /PAPERS/2208.00864.txt | cut -c1-900; sed -n '76,108p' /PAPERS/1205.6643.txt | cut -c1-500; grep -n "Glimm\|GPPS22\|beta_{c}.*in(0\|in(0,\\\\infty)" /PAPERS/2404.05700.txt | cut -c1-220 | head

description:
Read Wang's Sections 9 and 10 and the Lee-Yang statements
````

### TOOL RESULT  2026-12-31T09:15:36

````
c
                  This provides a lower bound on a zero-free region. It leaves the actual complex temperature
                  singularities undetermined.
                  9     Athermal differential inequality
                  The next estimate controls how much changing the coupling can alter a small-Ąeld measurement.
                  Wegive the Ąnite-graph argument, including its use of real Ąelds of both signs. No assumption of
                  translation invariance is needed here. For comparison, Ding, Song and Sun [11] and Ho [15] study
                  covariance comparisons under changes of site Ąelds. Here we couple an odd-function deletion
                  inequality to differentiation in the bond strength as well as in the Ąeld.
                  Theorem 9.1. On a Ąnite graph with couplings KJij, Jij ≥ 0, common Ąeld h > 0 and average
                 magnetisation m,
                                                         3        2                                  −2/3
                                       2(hm +Km ) ≤−m m ,                      0 ≤ K∂ logm≤h              :               (9.1)
                                             h        K               hh               K
                  For any Ąnite zero-Ąeld ferromagnet and any two sites i,j, the matrix with entries −U4(i,j,k,l)
                 indexed by k,l is positive semideĄnite. Here Ur denotes a joint cumulant of spins.
                  9.1    Adeletion lemma for signed Ąelds
                  Consider a family of real C1 odd functions F          of a Ąeld vector a, on all induced subgraphs of a
                                                                     G
                  given graph. The empty-graph function is zero. Write a = (b,t) with t = aj, D = G − j and
                  k = (KJ )       ≥0. Suppose for every j and every real a
                            ji i̸=j
                                               ∂jF (b,t) ≥ 2e2tF (b+k)−2e−2tF (b−k):                                      (9.2)
                                                   G               D                    D
                  The functions may have extra parameters consistently restricted on deletion. If X,P1,:::,Pr are
                  nonnegative vectors and ϵ independent fair signs, then
                                               l
                                          E∂ F (X+P ϵP)≥0,                   EF (X+P ϵP)≥0:                               (9.3)
                                             j  G          l l  l                G         l  l l
                  The second assertion also holds for independent signs biased towards +.
                  Integer thresholds and the LeeŰYang edge     December 2026                                                 17
                  Statistical mechanics  / Ising model                                                          Yunkang Wang
                     Indeed induct on the number of vertices. Average (9.2), reverse all signs in its second term
                  and use oddness. Up to a positive factor the right side becomes the expectation on D of
                                                         F k+δX♣ +P ϵP♣ 
                                                           D           D       l l l D
                  under the product law tilted by exp(2δX +2P ϵ P ) with an extra fair sign δ before tilting.
                                                                 j        l l  l,j      Q
                  The positive prefactor for the normalised tilt is 4cosh(2Xj)            l cosh(2Pl,j). All bias is towards
                 +, so the induction hypothesis applies. This proves the derivative assertion. Integrate in the
                  direction of X from zero base Ąeld, where the fair-sign average vanishes. Finally decompose
                  each positively biased sign into a mixture of a deterministic plus sign and a fai
[... 14981 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:16:56

````
command:
cd /WORK/PC-8200016; cp -r out runs/out_before_review; cat > /tmp/e.py <<'E'
p='out/proof.md'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
cut("The engine is the cubic inequality","## 0. Models",r'''The engine is the cubic inequality of Yunkang Wang (hexagon 2612.07776, Section 9, Theorem 9.1, 25 December 2026). The deletion lemma, the remainders and the choice of the function $H$ in Section 1 are his. The local form with weights is (D2) of #10056 (file thermal.md). The plane-sum bound of Theorem 3 is due to Shuyang Xu for $n=m$ (Zenodo 25594436) and is (W1) in #10056. All this is proved again here, so that the text can be checked alone. For Ising, Theorem 5 is Wang's (9.6). New are the phi^4 inequality with its tree-level constant (Theorem 2), the main theorem below the critical point without any critical input (Theorem 4), its uniformity in the lattice spacing (Corollary 5.5), and the phi^4 case of Theorem 5.

''')
cut("**Theorem 5 (magnetization).**","If $u_c$ is infinite",r'''**Theorem 5 (magnetization).** Let $d\ge1$ and let $m(u,h)$ be the magnetization per site in the field $h>0$, $m_+(u)=\lim_{h\downarrow0}m(u,h)$. For every $u$, $t>0$ and $h>0$,
$$m(u+t,h)\le\exp\big((9\kappa/8)^{1/3}h^{-2/3}t\big)\,m(u,h),\qquad m_+(u+t)\ \le\ e\,m\big(u,\,(9\kappa/8)^{1/2}\,t^{3/2}\big).$$
For Ising, $t=\log(\beta'/\beta)$ and the field is $\frac34t^{3/2}$. This case is due to Wang ((9.1) and (9.6), stated there with the constant 1 in place of $(9/16)^{1/3}$, which his proof gives). For phi^4 it reads $m_+(r-t)\le e\,m(r,\frac3{2\sqrt2}\,t^{3/2}/\sqrt\lambda)$, and this case is new.

''')
r("If $u_c$ is infinite, Theorem 4 says nothing. For Ising with $d\\ge2$ it is finite by the Peierls argument.","For $d\\ge2$ the critical point $u_c$ is finite, for Ising by the Peierls argument and for phi^4 at every $\\lambda>0$ by Lemma 4.0. So Theorem 4 is never empty.")
r("(L) $U_4(x,y,z,t)\\le0$","(LY) The Lee-Yang theorem: for Ising with $K_{ij}\\ge0$ and complex fields $a_x$, $Z\\ne0$ if $\\mathrm{Re}\\,a_x>0$ for all $x$ (2208.00864, Section 4.1.2). It is used only in Theorem 5. (L) $U_4(x,y,z,t)\\le0$")
r("They are stated for Ising. Each passes to phi^4 by Lemma 2.1 below.","They are stated for Ising. (G), (L) and (DSS) pass to phi^4 by Lemma 2.1 below.")
r("## 1. Theorem 1\n","## 1. Theorem 1\n\nThis section follows Wang, Sections 9.1 and 9.2. The weights $f$ and the site-dependent numbers $v_z$ are those of #10056.\n")
r("By (G), $\\langle\\varphi_x\\varphi_y\\rangle_\\Lambda\\uparrow G(x-y)$ as $\\Lambda\\uparrow\\mathbb Z^d$.\n",r'''By (G), $\langle\varphi_x\varphi_y\rangle_\Lambda\uparrow G(x-y)$ as $\Lambda\uparrow\mathbb Z^d$.

**Lemma 4.0 (the critical point of phi^4 is finite).** For $d\ge2$ and every $\lambda>0$, $-\infty<r_c(\lambda)\le2d$.

*Proof.* *Upper bound.* Let $r>2d$ and switch on $J$ from $0$ to $1$ in a finite $\Lambda$. With $\chi_\Lambda=\max_x\sum_yG_\Lambda(x,y)$, (L) gives $\partial_J\sum_yG_\Lambda(x,y)\le2d\chi_\Lambda^2$, as in the proof of Lemma 4.1. At $J=0$, $\chi_\Lambda=\langle\varphi^2\rangle_0\le1/r$ by integration by parts ($1=\langle r\varphi^2+\lambda\varphi^4/6\rangle_0$). So $1/\chi_\Lambda\ge r-2d>0$ at $J=1$, uniformly in $\Lambda$, and $\chi<\infty$.

*Lower bound.* Write $\varphi_x=\rho_xs_x$ with $\rho_x=|\varphi_x|$. Given $\rho$, the signs form an Ising model with couplings $\rho_x\rho_y$. The law of $\rho$ in $\Lambda$ has the density $Z(\rho)/E_0Z$ with respect to the product law $P_0$ of independent $|\varphi_x|$ at $J=0$, where $Z(\rho)$ is the partition function of the signs. $Z$ is nondecreasing in each $\rho_x$ by (G). So is $g(\rho)=\rho_0\rho_x\langle s_0s_x\rangle_\rho$. Harris' inequality for the product law gives $\langle\varphi_0\varphi_x\rangle_\Lambda=E_0[gZ]/E_0Z\ge E_0g$. Fix $\tau\ge1$ and call a site open if $\rho_x\ge\tau$. By (G), $g\ge\tau^2\langle s_0s_x\rangle'$, where $\langle\cdot\rangle'$ has coupling $\tau^2$ between open neighbours and $0$ otherwise, if $0$ and $x$ are open. By the Fortuin-Kasteleyn representation $\langle s_0s_x\rangle'$ is the probability that $0$ and $x$ are connected, and the random cluster measure dominates independent bonds of density $\tanh(\tau^2)$. So $G(x)\ge\tau^2P(0\leftrightarrow x)$ for independent percolation on $\mathbb Z^d$ with site density $p_1=P_0(\rho\ge\tau)$ and bond density $\tanh(\tau^2)$. For $\lambda$ fixed and $r\to-\infty$ the law of $|\varphi|$ at $J=0$ concentrates near $\sqrt{6|r|/\lambda}\to\infty$. So we can first take $\tau$ large and then $-r$ large to make both densities as close to $1$ as we like. Then the cluster of $0$ is infinite with positive probability, by the Peierls argument in a plane. Hence $\chi\ge\tau^2E|C(0)|=\infty$, and $r_c\ge r>-\infty$. $\square$
''')
r("We use these two pairings.","We use $\\{xx',yy'\\}$ and this second pairing.")
r("The deletion argument of Section 1 and the remainder $(q-v)^2(q+2v)$ are the ones of that file.","The deletion lemma, the remainder $(q-v)^2(q+2v)$ and the zero-field form of the inequality for $\\chi$ on the lattice are in Wang's paper (Sections 9.1 and 9.2, and (10.2)). Lemma 6.1 for Ising is the first part of his (9.1). Theorem 5 for Ising is his (9.6), and Corollary 6.2 is (9.6) together with the critical isotherm of #8921. His paper has no bound on the correlation length.")
i=s.index("**Lemma 6.1.** On a finite graph"); 
r("**Lemma 6.1.** On a finite graph","For Ising, Lemma 6.1 is the first part of (9.1) in Wang's Theorem 9.1, and the proof of Theorem 5 is his Section 9.3. We give both, since the phi^4 case follows the same lines.\n\n**Lemma 6.1.** On a finite graph")
old=s[s.index("*Proof of Theorem 5.* Let"):s.index("**Corollary 6.2")]
new=r'''**Lemma 6.2.** In the setting of Lemma 6.1, $-\partial_h^2M\le\frac98\,M/h^2$.

*Proof.* *Ising, with field $hc$ at every site, $c>0$.* $Z(h)$ is a finite sum of exponentials in $h$, so it is entire of order 1. It is even, $Z(0)>0$, and by (LY) and evenness all its zeros are $\pm i\theta_k$ with $\theta_k>0$. Hadamard's theorem gives $Z(h)=Z(0)\prod_k(1+h^2/\theta_k^2)$ with $\sum\theta_k^{-2}<\infty$. The linear exponential factor is absent by evenness. So $\partial_h\log Z=\sum_k2h/(h^2+\theta_k^2)$. For $g=h/(h^2+\theta^2)$ and $\omega=h^2/(h^2+\theta^2)\in(0,1)$, $-h^2g''/g=6\omega-8\omega^2=\frac98-8(\omega-\frac38)^2\le\frac98$. Sum over $k$. *phi^4.* $M$ and $\partial_h^2M$ are combinations of moments of $\varphi$. Apply the Ising case to the blocks of Lemma 2.1, where $\partial_h\log Z=\langle\sum\varphi_x\rangle$, and let $N\to\infty$. $\square$

*Proof of Theorem 5.* On a finite box, Lemmas 6.1 and 6.2 give $(\partial_uM)^3\le\frac98\kappa M^3/h^2$, so $\partial_u\log M\le(9\kappa/8)^{1/3}h^{-2/3}$. Integrate from $u$ to $u+t$. As $\Lambda\uparrow\mathbb Z^d$ the pressure converges to a convex function $p(u,h)$, and $M=\partial_hp_\Lambda$ is concave in $h>0$ (Proposition 1.3 with $v=0$ and Lemma 2.1). So $M\to\partial_hp=m(u,h)$ for each $h>0$. This gives the first inequality. In the second take $h=(9\kappa/8)^{1/2}t^{3/2}$, for which the exponent is 1, and use $m_+(u+t)\le m(u+t,h)$. $\square$

**Remark 6.3 (without the Lee-Yang theorem).** A weaker constant follows from concavity alone. Let $\bar M(u)=h_0^{-1}\int_{h_0}^{2h_0}M(u,h)dh$. $M$ is nonnegative, nondecreasing and concave in $h\ge0$ with $M(u,0)=0$, so $M(2h_0)\le2M(h_0)$ and $\partial_hM(h_0)\le M(h_0)/h_0$. By Jensen's inequality and Lemma 6.1
$$(\partial_u\bar M)^3\le\frac1{h_0}\int_{h_0}^{2h_0}\kappa M^2(-\partial_h^2M)dh\le\frac{\kappa}{h_0}M(2h_0)^2\,\partial_hM(h_0)\le\frac{4\kappa M(h_0)^3}{h_0^2}\le\frac{4\kappa\bar M^3}{h_0^2}.$$
Integration with $h_0=2\sqrt\kappa\,t^{3/2}$ gives $M(u+t,h_0)\le\bar M(u+t)\le e\bar M(u)\le e\,M(u,2h_0)$, and so $m_+(u+t)\le e\,m(u,4\sqrt\kappa\,t^{3/2})$.

'''
s=s.replace(old,new)
s=s.replace("**Corollary 6.2 (d=3","**Corollary 6.4 (d=3"); r("Corollary 6.2 is (9.6)","Corollary 6.4 is (9.6)")
r("The exponent is larger than $3/10$.","The exponent is larger than $3/10$. For Ising, Theorem 5 is Wang's (9.6), so this corollary combines two known results. Without #8921, and with an unrefereed proof, Demin (Zenodo 25154316) has $m_+(\\beta_c+t)\\le C_\\gamma t^\\gamma$ for every $\\gamma<1/176257$ in $d=3$. That exponent is much smaller, and it does not need the isotherm of #8921.")
r("Corollary 5.5 and Theorem 5.","Corollary 5.5. Lemma 4.0 is included for completeness, without a claim of novelty. Theorem 5 for phi^4, and the proof in Remark 6.3 that does not use the Lee-Yang theorem.")
r("#8921 has $\\nu\\ge1/(2-10^{-11})$.","Classical is $\\nu\\ge\\frac12$, from $\\gamma\\ge1$ and $\\gamma\\le2\\nu$. #8921 (accepted, unrefereed) has $\\nu\\ge1/(2-10^{-11})$ without assuming that $\\nu$ exists.")
open(p,'w').write(s)
v=open('out/verify.py').read()
def q(a,b):
    global v
    assert v.count(a)==1,(v.count(a),a[:60]); v=v.replace(a,b)
q("c_2 >= 3.3e-12","c_2 >= 3.6e-12")
q("# complete graphs (K = beta/N) and the chain: M(u+t,h0) <= e M(u,2h0), h0 = sqrt(2) t^(3/2), t = log ratio",
"# complete graphs (K = beta/N) and the chain, t = log ratio: M(u+t,h) <= e M(u,h) at h = (3/4) t^(3/2),\n    # and the form of Remark 6.3, M(u+t,h0) <= e M(u,2h0) at h0 = sqrt(2) t^(3/2)")
q("wc = max(wc, q); n += 1\n","n += 1; wr = max(wr, q)\n                h1 = .75*t**1.5; q1 = M(b*math.exp(t), h1)/(math.e*M(b, h1)); wc = max(wc, q1); need(5, q1 <= 1, 'comparison, Theorem 5')\n")
q("w = mp.mpf(0); wc = mp.mpf(0); n = 0","w = mp.mpf(0); wc = 0.; wr = 0.; n = 0")
q("    # exponent constants: kappa^(1/3) 4^(1/3) h0^(-2/3) t = 1 at h0 = 2 sqrt(kappa) t^(3/2): cube of the left side\n    for kap in (Fr(1, 2), Fr(1), Fr(7, 3)): need(5, kap*4/(4*kap) == 1, 'constant')\n",
'''    # exact: 6x-8x^2 = 9/8 - 8(x-3/8)^2, a quadratic identity checked at more than three points
    for k in range(9):
        x = Fr(k, 8); need(5, 6*x-8*x*x == Fr(9, 8)-8*(x-Fr(3, 8))**2, 'Lee-Yang summand')
    need(5, Fr(9, 8)*Fr(1, 2) == Fr(3, 4)**2, 'Ising field constant 3/4')
    # Lemma 6.2 on complete graphs: -h^2 M_hh / M <= 9/8, from cumulants
    wl = 0.; N = 200; S = np.arange(-N, N+1, 2.)
    lg = np.array([math.lgamma(N+1)-math.lgamma((N+s)/2+1)-math.lgamma((N-s)/2+1) for s in S])
    for b in (.5, .9, 1., 1.05, 1.2, 1.5):
        for h in (.001, .01, .05, .2, 1.):
            l = lg+b*S**2/(2*N)+h*S; p = np.exp(l-l.max()); p /= p.sum(); a = p@S; c3 = p@(S-a)**3
            wl = max(wl, -h*h*c3/a); need(5, -h*h*c3/a <= 1.125, 'Lemma 6.2')
''')
q("        q = lam*(-mr)**3/(-a[1]**2*k3); wp = max(wp, q); need(5, q <= 1, 'phi4 field form')\n",
'''        q = lam*(-mr)**3/(-a[1]**2*k3); wp = max(wp, q); need(5, q <= 1, 'phi4 field form')
        need(5, -h*h*k3/a[1] <= mp.mpf(9)/8, 'Lemma 6.2, phi4 site')
        for t in (.05, .5, 2.):         # comparison for phi^4, field (9/(8 lambda))^(1/2) t^(3/2)
            hh = mp.sqrt(mp.mpf(9)/(8*lam))*mp.mpf(t)**1.5; B = 30 if lam >= 1 else 60
            def mg(rr):
                e = lambda x: -lam*x**4/24-rr*x*x/2+hh*x
                xs = [mp.mpf(j)*B/400 for j in range(-400, 401)]; top = max(e(x) for x in xs); ws = [mp.exp(e(x)-top) for x in xs]
                return sum(x*y for x, y in zip(xs, ws))/sum(ws)
            qq = mg(r-t)/(mp.e*mg(r)); wq = max(wq, qq); need(5, qq <= 1, 'phi4 comparison')
''')
q("wp = mp.mpf(0); mp.mp.dps = 25","wp = mp.mpf(0); wq = mp.mpf(0); mp.mp.dps = 25")
q("Comparison on {n} cases, largest ratio {float(wc):.4f}'","-h^2 M_hh/M at most {wl:.4f} (allowed 1.125)')\n    say(f'  float test: comparison of Theorem 5 on {n} Ising cases, largest ratio {wc:.4f}, form of Remark 6.3 {wr:.4f}, phi^4 site {mp.nstr(wq,5)}")
v=v.replace("largest ratio {wc:.4f}, form of Remark 6.3 {wr:.4f}, phi^4 site {mp.nstr(wq,5)})","largest ratio {wc:.4f}, form of Remark 6.3 {wr:.4f}, phi^4 site {mp.nstr(wq,5)}')")
open('out/verify.py','w').write(v)
E
python3 -I /tmp/e.py && grep -n "phi^4 site {mp.nstr(wq" out/verify.py | cut -c1-240 && cd out && time (timeout 100 python3 -I verify.py > ../runs/v2.log 2>../runs/v2.err); tail -12 ../runs/v2.log | cut -c1-260; tail -3 ../runs/v2.err; grep -n ";" proof.md | head -3

description:
Back up, repair the proof and checker, rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-31T09:17:01

````
373:    say(f'  float test: comparison of Theorem 5 on {n} Ising cases, largest ratio {wc:.4f}, form of Remark 6.3 {wr:.4f}, phi^4 site {mp.nstr(wq,5)}')

real	0m4.642s
user	0m4.424s
sys	0m0.215s
  exact: prediction lemma on 60 graphs, largest ratio 0.5823. Plane sums, 48 triples, largest H(0)H(n+m)/(H(n)H(m)) = 1.0011 (allowed 2)
  negative control: constant 1 in place of 2 is violated (1.0011 > 1)
CLAIM 3: PASS (q(n+m) <= 2 q(n) q(m): prediction lemma and plane sums exact on instances)
  exact: 4/83 < 1/(2e)-1/e^2. A_2=30003, A_3=3375003. 5824 four-point sets. Moment lemma d<=6
  c_2 >= 3.6e-12, c_3 >= 3.2e-14 (exact comparison). Negative control: 4/82 fails
  float test: growth ratio 0.484755 on the chain, 0.6939 on cylinders. Largest 2J(H(0)-H(1)) = 0.6194 and largest J chi/(1+xi)^2 = 0.4376
CLAIM 4: PASS (main theorem: explicit constants and finite lemmas exact, analytic lemmas tested)
  float test: field inequality, ratio 0.994395 (chain), 0.999907 (phi^4 site). -h^2 M_hh/M at most 0.8460 (allowed 1.125)
  float test: comparison of Theorem 5 on 120 Ising cases, largest ratio 0.6704, form of Remark 6.3 0.3928, phi^4 site 0.68607
  negative control: 1.1 lambda is violated in the field form (1.0999 > 1)
CLAIM 5: PASS (magnetization comparison: constants exact, inequality tested on examples)
The theorems rest on the written proofs in proof.md. PASS refers to the checks named in each line.
time 5 s
````

## ASSISTANT  2026-12-31T09:17:09

The proof is repaired and the checker passes. Theorem 5 now has a sharper constant, and new lemma tests were added. Next I'm updating the other deliverables and repeating the public search.

### TOOL CALL Bash  2026-12-31T09:17:36

````
command:
cd /WORK/PC-8200016; (timeout 50 python3 -I /TOOLS/list_issues.py PC-10886 > runs/iss3.txt 2>&1; diff <(grep '^#' /tmp/iss10886.txt) <(grep '^#' runs/iss3.txt) && echo "no new issues") & (timeout 50 python3 -I work/zen.py 'Ising AND "correlation length"' 'Ising AND "cubic"' '"phi^4" AND "correlation length"' 'Ising AND "critical exponents"' | grep "2026-12-3\|==\|ERR" | cut -c1-160) & wait
cat > /tmp/w2.py <<'E'
import json,subprocess
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
sub('out/README.md',[
("# nu >= 3/(d+2) for the Ising model and for lattice phi^4 at every coupling\n","# liminf nu >= 3/(d+2) for the Ising model and for lattice phi^4 at every coupling\n\nHere liminf nu means the lower limit of log xi / log(1/distance to the critical point). It is defined whether or not nu exists.\n"),
("The previous hypothesis-free bound in d=3 was nu >= 1/(2 - 10^-11), about 0.5000000000025 (#8921, block P4).","Earlier bounds in d=3 that do not assume that nu exists: the classical nu >= 1/2 (from gamma >= 1 and gamma <= 2 nu), and nu >= 1/(2 - 10^-11), about 0.5000000000025, in #8921 (block P4, accepted, unrefereed)."),
("all lambda > 0 and r > r_c(lambda):","all lambda > 0 and r > r_c(lambda), where r_c(lambda) is finite (Lemma 4.0):"),
("5. (Theorem 5) m_+(beta') <= e m(beta, 2 sqrt(2) t^(3/2)) with t = log(beta'/beta) > 0, for every beta. For phi^4: m_+(r-t) <= e m(r, 4 t^(3/2)/sqrt(lambda)). With the critical isotherm of #8921 this gives m_+ <= C (beta-beta_c)^(3/10) just above beta_c for 3D Ising.",
"5. (Theorem 5) For phi^4 at every lambda, r and t > 0: m_+(r-t) <= e m(r, 1.0607 t^(3/2)/sqrt(lambda)), exact constant 3/(2 sqrt(2)). The same proof gives m_+(beta') <= e m(beta, (3/4) t^(3/2)) for Ising with t = log(beta'/beta) > 0. The Ising case is known (Wang, (9.6)). With the critical isotherm of #8921 it gives m_+ <= C (beta-beta_c)^(3/10) just above beta_c for 3D Ising."),
("- The cubic inequality is due to Yunkang Wang (hexagon 2612.07776, Theorem 9.1). Its local form and the deletion proof of Section 1 are in #10056 (thermal.md, (D2)).","- The cubic inequality, the deletion lemma and the remainders of Section 1 are due to Yunkang Wang (hexagon 2612.07776, Section 9, Theorem 9.1). The local form with weights is (D2) in #10056 (thermal.md).\n- **Claim 5 for Ising is not new.** Lemma 6.1 for Ising is the first part of Wang's (9.1). His (9.6) is the comparison m(K2,h) <= exp(h^(-2/3) log(K2/K1)) m(K1,h), which gives the field t^(3/2). His proof gives the constant 3/4 used here. Corollary 6.4 is (9.6) together with the isotherm of #8921. An unconditional bound with a much smaller exponent, m_+(beta_c+t) <= C t^g for g < 1/176257, is in Demin (Zenodo 25154316)."),
("The comparison in claim 5. A short proof","The phi^4 case of claim 5, and a proof of the comparison without the Lee-Yang theorem (Remark 6.3, weaker constant). A short proof"),
("- Any value of nu above 3/5 by this method. The method cannot pass 3/(5-eta).","- Any value above 3/5 without further input. In d=3 the argument combines chi <= C xi^(2-eta) with chi xi^3 >= c t^(-3), and we do not see how it could give more than 3/(5-eta). This is a remark, not a theorem."),
])
sub('out/sources.md',[
("https://hexagonmath.org/abs/2612.07776, abstract page. The content of Theorem 9.1 is taken from its description in #10056","https://hexagonmath.org/pdf/2612.07776v1, text of the PDF, Sections 9 and 10 read. Theorem 9.1, deletion lemma, remainders (9.4) and (9.5), field scale and (9.6), zero-field form (10.2)"),
("(4.1), Griffiths inequalities","(4.1), Griffiths inequalities, and Section 4.1.2, Lee-Yang theorem"),
])
s=open('out/sources.md').read()
s+="- D. Demin, Slab thresholds and correlation lengths for the Ising model in dimension three and above, Zenodo 25154316, https://zenodo.org/records/25154316, abstract, unconditional bound on the magnetization above the critical point.\n- J. Froehlich, P.-F. Rodriguez, Some applications of the Lee-Yang theorem, arXiv 1205.6643, https://arxiv.org/abs/1205.6643, Section 2, survey of models with the Lee-Yang property.\n"
open('out/sources.md','w').write(s)
r=json.load(open('out/summary.json'))
r['title']="liminf nu >= 3/5 in d=3 for Ising and for lattice phi^4 at every coupling, existence of nu not assumed"
a=r['result']; i=a.index("We also prove $m_+"); j=a.index("The existence of the exponents, which")
a=a[:i]+"For $\\varphi^4$ we also prove $m_+(r-t) \\le e m(r, h_t)$ with $h_t = (9/(8\\lambda))^{1/2} t^{3/2}$ for all $\\lambda, t>0$ and all $r$, which extends the known Ising comparison of Wang (hexagon 2612.07776, (9.6)). "+a[j:]
a=a.replace("for all $r>r_c(\\lambda)$, and","for all $r>r_c(\\lambda)$ (which is finite), and")
r['result']=a
r['builds_on']="#10056 (local form of the cubic inequality, plane sums, deletion lemma for sets, all proved again here), #8921 (only for two corollaries: strict inequality above 3/5 and the magnetization of 3D Ising)"
r['sources']=[l[2:].rstrip().rstrip('.') for l in open('out/sources.md') if l.startswith('- ')]
n=r['notes']
n[0]="Method: cubic inequality for the fourth cumulant, Hoelder, a two-slab argument and a bootstrap in the temperature, with a spectral representation of plane sums."
n[2]="Quoted inputs: Griffiths inequalities, negativity of U4, the covariance comparison of Ding, Song and Sun, and (only for the magnetization comparison) the Lee-Yang theorem."
n[4]="Credits: the cubic inequality, its deletion proof and the Ising magnetization comparison are due to Wang (hexagon 2612.07776, Theorem 9.1 and (9.6)), the plane-sum doubling to Xu (Zenodo 25594436), and the exponent relation 2 Delta_4 <= d nu + gamma to Schrader (1976)."
n[5]="Earlier bounds that do not assume that nu exists: the classical nu >= 1/2, and nu >= 1/(2 - 10^-11) in #8921 (block P4, accepted, unrefereed)."
n.insert(5,"The corollary m_+ <= C (beta-beta_c)^(3/10) for 3D Ising combines Wang's (9.6) with the isotherm of #8921 and is not claimed as new. Demin (Zenodo 25154316) has a much smaller exponent without #8921.")
assert len(r['title'])<=110 and '\\,' not in a and '\\\\' not in a and ';' not in json.dumps(r)
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
open('out/log.md','a').write(f'''- 2026-12-31 09:15. The report of an independent review arrived. Its main point is correct: Theorem 5 for Ising was listed as new, but it follows from (9.6) in Wang's paper, in a stronger form. The cause was that only the abstract page of that paper had been read.
- {now}. Read Sections 9 and 10 of hexagon 2612.07776v1. Corrected the credits: the deletion lemma, the remainders, Lemma 6.1 for Ising and Theorem 5 for Ising are Wang's. Theorem 5 is now stated in his stronger pointwise form with the field constant (9 kappa/8)^(1/2), and extended to phi^4. The earlier averaging proof is kept as Remark 6.3. Added Lemma 4.0 (the critical point of phi^4 is finite), the comparison with Demin, the classical bound nu >= 1/2, and the smaller corrections of the report.
- {now}. verify.py extended for the new form of Theorem 5 and Lemma 6.2, and a stale comment corrected. All five claims pass. Repeated the public issue and Zenodo search: no overlap with Theorem 4.
''')
open('notes.md','a').write('\nRevision after notes_review.md: F1 (Wang (9.1),(9.6) credit, Theorem 5 restated and extended to phi^4), Demin added, m1-m7 all done. m4 answered by a proof (Lemma 4.0). Old out/ in runs/out_before_review.\n')
E
python3 -I /tmp/w2.py && cd out && timeout 60 python3 -I verify.py > check_output.txt 2>/dev/null; echo exit $?; grep -c "PASS (" check_output.txt; grep -c ";" *.md summary.json check_output.txt; grep -n "6\.2\|6\.4\|2\\\\sqrt2\|2 sqrt(2)" *.md | cut -c1-170; grep -n -i "notes_review.md\|brief\|attack\|notes_plan.md\|PC-8[123]" * src/* 2>/dev/null; python3 -I -c "
import json;r=json.load(open('summary.json'));print(len(r['title']),r['result'])"

description:
Repeat the public search, update all deliverables, run final checks

timeout:
120000
````

### TOOL RESULT  2026-12-31T09:17:42

````
no new issues
[1]-  Done                    ( timeout 50 python3 -I /TOOLS/list_issues.py PC-10886 > runs/iss3.txt 2>&1; diff <(grep '^#' /tmp/iss10886.txt) <(grep '^#' runs/iss3.txt) && echo "no new issues" )
== Ising AND "correlation length"
25797279 2026-12-30 A Unified Exact Solution of the Three-Dimensional Ising Equation of State
25774685 2026-12-30 The effectively long-range regime of critical long-range percolation: equivalent conditions and one-arm asymptotics
== Ising AND "cubic"
== "phi^4" AND "correlation length"
== Ising AND "critical exponents"
[2]+  Done                    ( timeout 50 python3 -I work/zen.py 'Ising AND "correlation length"' 'Ising AND "cubic"' '"phi^4" AND "correlation length"' 'Ising AND "critical exponents"' | grep "2026-12-3\|==\|ERR" | cut -c1-160 )
exit 0
5
README.md:0
log.md:0
proof.md:0
sources.md:0
summary.json:0
check_output.txt:0
README.md:21:5. (Theorem 5) For phi^4 at every lambda, r and t > 0: m_+(r-t) <= e m(r, 1.0607 t^(3/2)/sqrt(lambda)), exact constant 3/(2 sqrt(2)). The same proof gives m_
README.md:32:- **Claim 5 for Ising is not new.** Lemma 6.1 for Ising is the first part of Wang's (9.1). His (9.6) is the comparison m(K2,h) <= exp(h^(-2/3) log(K2/K1)) m(
log.md:15:- 2026-12-31 09:17. verify.py extended for the new form of Theorem 5 and Lemma 6.2, and a stale comment corrected. All five claims pass. Repeated the public iss
proof.md:37:For Ising, $t=\log(\beta'/\beta)$ and the field is $\frac34t^{3/2}$. This case is due to Wang ((9.1) and (9.6), stated there with the constant 1 in place of $
proof.md:236:**Lemma 6.2.** In the setting of Lemma 6.1, $-\partial_h^2M\le\frac98\,M/h^2$.
proof.md:240:*Proof of Theorem 5.* On a finite box, Lemmas 6.1 and 6.2 give $(\partial_uM)^3\le\frac98\kappa M^3/h^2$, so $\partial_u\log M\le(9\kappa/8)^{1/3}h^{-2/3}$. 
proof.md:246:**Corollary 6.4 (d=3, Ising, with an accepted unrefereed input).** #8921, Theorem 2(b) and Corollary 1.1, states $m(\beta_c,h)\le10^6h^{(1+\eta_0)/(5-\eta_0)
proof.md:250:**Known before.** Theorem 1 is the local form (D2) in #10056 of Wang's Theorem 9.1. The deletion lemma, the remainder $(q-v)^2(q+2v)$ and the zero-field form
102 For the nearest-neighbour Ising model on $Z^d$, $d \ge 2$, and every $0<\beta<\beta_c$ we prove $(\log(\beta_c/\beta))^3 \chi (1+\xi)^d \ge 2c_d$ and $\chi \le (1+\xi)^2/\beta$ with an explicit $c_d$, where $c_3 \ge 3.2 \cdot 10^{-14}$. Hence $\liminf \nu \ge 3/(d+2)$, which is $3/5$ in $d=3$. No existence of exponents, no scaling limit and no numerical input is used. The same holds for lattice $\varphi^4$ at every coupling $\lambda>0$: $(r-r_c)^3 \chi (1+\xi)^d \ge c_d \lambda$ for all $r>r_c(\lambda)$ (which is finite), and the bound is uniform in the lattice spacing. The engine for $\varphi^4$ is a new cubic inequality on finite graphs, $-U_4(Y,Y,Y,Y) \ge \sum_x \lambda_x D_x^3/\langle\varphi_x Y\rangle^2$ with $D_x=-\partial\langle Y^2\rangle/\partial r_x$, whose constant is optimal. For $\varphi^4$ we also prove $m_+(r-t) \le e m(r, h_t)$ with $h_t = (9/(8\lambda))^{1/2} t^{3/2}$ for all $\lambda, t>0$ and all $r$, which extends the known Ising comparison of Wang (hexagon 2612.07776, (9.6)). The existence of the exponents, which is the goal of block B1, stays open.
````

### TOOL CALL Bash  2026-12-31T09:17:47

````
command:
curl -s -m 25 -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/25797279 | python3 -I -c "import sys,json,re;d=json.load(sys.stdin)['metadata'];print(re.sub('<[^>]+>','',d['description'])[:900])"; cd /WORK/PC-8200016/out; ls -R | head -20; tail -4 log.md | cut -c1-200

description:
Check the one new Zenodo hit and list final files
````

### TOOL RESULT  2026-12-31T09:17:47

````
We construct an absolutely convergent series for the equation of state of the nearest-neighbour Ising ferromagnet on the simple cubic lattice. At every positive temperature and for h &ge; 0, 1 &minus; m is a power series in sech&sup2; h with nonnegative coefficients. At zero field, one minus their sum gives the spontaneous magnetization. A conditional spin probability on a finite lattice gives each coefficient exactly. Enlarging the region yields a second expansion for the same pressure, magnetization and bond energy, with error bounds uniform down to zero field. The decay of the pressure increments determines the axial correlation length. An independent calculation reproduces all 1,224 tabulated integers through order 34. A partial Lean 4 formalization establishes the stabilization of fixed-order inverse moments of the Lee&ndash;Yang zeros on periodic cubes.
.:
README.md
check_output.txt
log.md
proof.md
summary.json
sources.md
src
verify.py

./src:
independent_test.py
- 2026-12-31 09:01. Deliverables written.
- 2026-12-31 09:15. The report of an independent review arrived. Its main point is correct: Theorem 5 for Ising was listed as new, but it follows from (9.6) in Wang's paper, in a stronger form. The ca
- 2026-12-31 09:17. Read Sections 9 and 10 of hexagon 2612.07776v1. Corrected the credits: the deletion lemma, the remainders, Lemma 6.1 for Ising and Theorem 5 for Ising are Wang's. Theorem 5 is now 
- 2026-12-31 09:17. verify.py extended for the new form of Theorem 5 and Lemma 6.2, and a stale comment corrected. All five claims pass. Repeated the public issue and Zenodo search: no overlap with Th
````

## ASSISTANT  2026-12-31T09:17:49

Done.

## USER  2026-12-31T09:32:01

[Instruction text removed. It asks to fix every problem in the review report, rerun the checker and update the files.]

### TOOL CALL Bash  2026-12-31T09:32:12

````
command:
cd /WORK/PC-8200016; date -u; ls -la --time-sort=yes 2>/dev/null | head -5; ls -la review* ; wc notes_review.md; cut -c1-3500 notes_review.md | head -150

description:
Read the new review
````

### TOOL RESULT  2026-12-31T09:32:12

````
Thu Dec 31 09:32:12 UTC 2026
-rw-rw-r-- 1 user user 9009 Dec 31 09:32 notes_review.md
  60 1559 9009 notes_review.md
[setup line removed]
Closest earlier result: #10056, thermal.md (D1): nu >= 3/(6-p) > 3/5 for 3D Ising, derived at criticality and conditional on existence of the exponents (unrefereed archive, state "needs changes"). Engine: Wang, hexagon 2612.07776v1, Theorem 9.1 and (10.2). Unconditional record before this: liminf nu >= 1/(2-1e-11) in #8921.
[setup line removed]

## Does it settle the whole question?

Question (input/problem.json): "Show that eta, nu and the magnetization exponent exist as limits in d = 3."

- eta exists as a limit: not touched.
- nu exists as a limit: not settled. One-sided bound only: liminf log xi / log(1/(beta_c-beta)) >= 3/5 (Theorem 4, Corollary 5.3). No upper bound, no existence.
- magnetization exponent exists as a limit: not settled. One-sided bound m_+ <= C (beta-beta_c)^(3/10+) (Corollary 6.4), which the text itself calls a combination of two known results (Wang (9.6) and #8921).
- Narrowing: none hidden. The text says in README, proof.md section 7 and summary.json that existence is not proved. The phi^4 statements are for a different model, and the block's "nocount" line may exclude them for this block. Only the Ising statement counts toward B1.

So "partial result" is correct and "full solution" would be wrong. The submission claims "partial result".

## What I checked

1. Statement. Same model (nearest-neighbour Ising on Z^d, free boundary, zero field), xi is the exponential length (identified in 4(d)). u = log beta, so u_c - u = log(beta_c/beta). Constants recomputed: A'_2 = 30003, A'_3 = 3375003, c_2 = 3.6432e-12, c_3 = 3.2387e-14 (text: >= 3.6e-12 and >= 3.2e-14, rounded the safe way). 4/83 = 0.048193 < 1/(2e) - e^-2 = 0.048604. The field constant 3/(2 sqrt 2) = 1.06066 is printed as 1.0607, rounded up, which is the safe direction because m increases with the field.

2. Proof, read line by line.
   - Section 1 (Wang's deletion lemma and Theorem 1). Checked the identities of Lemma 1.2 and the end of the proof by hand. Own test ref/t1.py, exact enumeration, 1500 random graphs with 1 to 8 sites, random f >= 0: largest ratio lhs/rhs of Theorem 1 is 1 + 1.8e-15 (equality cases such as one site). Proposition 1.3 at 1500 random a >= 0, v >= 0: smallest H/Z^2 = 1.4e-7 >= 0.
   - Section 2 (block spins). Scaling checked by hand: lambda = 2/s^4, r = b/s^2, K/c^2 = sqrt(N)/s^2, limit of c^2 A^3 is (lambda/2) D^3. Domination bound checked. Own test ref/t2.py and ref/t3.py, phi^4 on 1 to 3 sites by grid quadrature: largest ratio 0.99998 (one site, small lambda). Tree level: 0.999930 at lambda = 0.01 (checker: 0.99992971). A coarse 71^3 grid gave four false ratios above 1 (up to 2.78). On 121^3 and 181^3 grids these are 0.867 to 0.979. So this was my grid, not the theorem.
   - Section 3 (Lemma 3.1). Variational argument checked by hand (KKT, envelope, DSS for mixed-sign W). Own test: 1500 random Ising instances with nonnegative least squares for the supremum, largest (lhs - rhs)/<Y^2> = 1.7e-16.
   - Section 4. Checked (4.1) (shift of the Gaussian kernel), Lemma 4.3 (Fourier bound, limits S' and B), (4.3) to (4.5). Own transfer-matrix test on cylinders Z x C_w, w = 1..5, 8 values of beta: largest H(0)H(n+m)/(H(n)H(m)) = 1.0075 (allowed 2), largest 2J(H(0)-H(1)) = 0.614 (allowed 1), largest J chi/(1+xi)^2 = 0.422 (allowed 1). Checker reports 1.0011, 0.6194, 0.4376 on other geometries.
   - Section 5 (main theorem). Lemma 5.1 counting, Lemma 5.2, and the bootstrap were redone by hand: L = ceil(xi_0), R = 5L, gamma < chi_0/83, first inequality chi(u1) < 2 chi_0, second inequality q(4L) < e^-2 + 4/83 < 1/(2e). Open and closed steps use Lemma 4.1(a). No 
[... 5117 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:33:27

````
command:
cd /WORK/PC-8200016; cp -r out runs/out_before_review2; cat > /tmp/e3.py <<'E'
def load(p): return open(p).read()
def mk(p):
    S=[load(p)]
    def r(a,b,cnt=1):
        assert S[0].count(a)==cnt,(p,S[0].count(a),a[:70]); S[0]=S[0].replace(a,b)
    def cut(a,b,new):
        i=S[0].index(a); j=S[0].index(b,i); S[0]=S[0][:i]+new+S[0][j:]
    return S,r,cut
S,r,cut=mk('out/proof.md')
r(r"$A'_d=3(4d\,d!\,25^d+1)$ and $c_d=1/(16\cdot83^3A'_d)$",r"$A'_d=3(4d\,d!\,20^d+1)$ and $c_d=1/(16A'_d)$")
r(r"$c_3\ge3.2\cdot10^{-14}$ and $c_2\ge3.6\cdot10^{-12}$",r"$c_3\ge3.6\cdot10^{-8}$ and $c_2\ge3.2\cdot10^{-6}$")
cut("**Consequences.** (a)","(b) By $1-e^{-x}",r'''**Consequences.** (a) $q(2^kn)\le\frac12(2q(n))^{2^k}$, so $a\le(2q(n))^{1/n}$. Since $H(n)\to0$, some $n$ has $2q(n)<1$, so $a<1$ and $0<\xi<\infty$. Moreover $q(n)\ge\frac12a^n$ for $n\ge1$, and $q(0)=1$. With $\frac{1+q}{1-q}=\frac2{1-q}-1$ under the integral of Lemma 4.2, this gives
$$\frac1{1-a}=\frac12+\frac12\sum_{n\in\mathbb Z}a^{|n|}\ \le\ \frac{\chi}{H(0)}=\frac1{H(0)}\int\frac{1+q}{1-q}\,d\mu(q)\ \le\ \frac2{1-a}-1 . \tag{4.3}$$
So $\chi/H(0)$ determines $1/(1-a)$ up to a factor 2.

''')
r(r"Since $\sum_{n\in\mathbb Z}q^{|n|}=(1+q)/(1-q)$ lies between $1/(1-q)$ and $2/(1-q)$,"+"\n"+r"$$\chi=\int\frac{1+q}{1-q}d\mu\le2(1+\xi)H(0),\qquad\chi\le",r"Hence"+"\n"+r"$$\chi=\int\frac{1+q}{1-q}d\mu\le")
r("(c) For $q<1$, $\\sum_{n\\ge0}n^dq^n","(c) For $q<1$, $\\sum_{n\\in\\mathbb Z}q^{|n|}=(1+q)/(1-q)\\ge1/(1-q)$ and $\\sum_{n\\ge0}n^dq^n")
r("(d) *The length $\\xi$ is the usual one.* $G(ne_1)\\le H(n)$ gives $b:=\\limsup G(ne_1)^{1/n}\\le a$.","(d) *The length $\\xi$ is the usual one, for both models.* $G(ne_1)\\le H(n)$ gives $b:=\\limsup G(ne_1)^{1/n}\\le a<1$.")
r("(quoted in 2404.05700, Section 1)","(quoted in 2404.05700, Section 1, for Ising and phi^4)")
r("and the number of $y$ with $|y|\\le k$ is $(2k+1)^{d-1}$. So $\\limsup H(n)^{1/n}\\le b$ and $b=a$.","and the number of $y$ with $|y|\\le k$ is $(2k+1)^{d-1}$. Let $b<b'<1$. For large $n$, $G(ke_1)\\le b'^k$ for all $k\\ge n$, so $H(n)\\le(2n+1)^{d-1}b'^n+\\sum_{k>n}(2k+1)^{d-1}b'^k\\le C(b')(2n+1)^{d-1}b'^n$. So $\\lim H(n)^{1/n}\\le b'$ for every such $b'$, and $a=b$.")
cut("*Proof of Theorem 4.* Fix","The statement on the liminf follows from (0.2)",r'''*Proof of Theorem 4.* Fix $u_0<u_c<\infty$ and write $\xi_0,\chi_0,H_0(0),a_0$ for the values at $u_0$. Put
$$\delta=\big(16\,\kappa\,A'_d\,(1+\xi_0)^d\chi_0\big)^{-1/3}.$$
**Claim:** $u_c-u_0\ge\delta$. This gives $\kappa(u_c-u_0)^3\chi_0(1+\xi_0)^d\ge1/(16A'_d)=c_d$, which is the first part of (0.1).

Suppose $u_c<u_0+\delta$. Let $I$ be the set of $u_1\in[u_0,u_c)$ with $\chi(u_1)\le2\chi_0$. Since $\chi$ is nondecreasing and continuous (Lemma 4.1), $I$ is an interval that contains $u_0$ and is closed in $[u_0,u_c)$. Let $u_1\in I$ and $u\in[u_0,u_1]$. Since $H_u(0)\ge H_0(0)$ by (G), (4.3) at $u$ and at $u_0$ gives
$$\frac1{1-a(u)}\le\frac{\chi(u)}{H_u(0)}\le\frac{2\chi_0}{H_0(0)}\le\frac4{1-a_0}\le4(1+\xi_0)=:R. \tag{5.1}$$
So the correlation length cannot grow by more than a constant factor as long as $\chi$ does not double. Now $3(1+4d\,d!(5R)^d)=3(1+4d\,d!\,20^d(1+\xi_0)^d)\le A'_d(1+\xi_0)^d$. Lemma 5.2 with $X=2\chi_0$ holds with
$$\gamma\le(\kappa A'_d(1+\xi_0)^d)^{1/3}(2\chi_0)^{4/3}(u_1-u_0)=(16\,\kappa A'_d(1+\xi_0)^d\chi_0)^{1/3}\chi_0(u_1-u_0)=\frac{u_1-u_0}\delta\,\chi_0<\chi_0 .$$
Take $F$ a box, divide by $|F|$ and let $F\uparrow\mathbb Z^d$. Then $\langle Y^2\rangle/|F|\to\chi$ and $\chi(u_1)-\chi_0\le\gamma<\chi_0$. So $\chi(u_1)<2\chi_0$, and by continuity $I$ is also open in $[u_0,u_c)$. Hence $I=[u_0,u_c)$, and $\chi\le2\chi_0$ up to $u_c$ contradicts Lemma 4.1(b). This proves the claim. The second part of (0.1) is (4.4). (0.2) follows from the two parts, with $J=\beta$ and $J=1$. ''')
r("**Corollary 5.3 (d=3).**",r'''**Remark 5.6 (the weaker limsup form).** The bound $\limsup\log\xi/\log(1/(u_c-u))\ge3/(d+2)$ follows in a few lines from known facts. By the cubic inequality for $\chi$ (for Ising, Wang's (10.2)) and the classical bounds $-u_4\le C\xi^d\chi^2$ and $\chi\le C\xi^2$, $\partial_u\chi\le C\xi^{d/3}\chi^{4/3}$. Suppose $\xi\le C(u_c-u)^{-s}$ near $u_c$ with $s<3/d$. Integrate $\partial_u\chi^{-1/3}\ge-C(u_c-u)^{-sd/3}$ up to $u_c$, where $\chi^{-1/3}\to0$. This gives $\chi\ge c(u_c-u)^{sd-3}$, and $\chi\le C\xi^2$ gives $2s\ge3-sd$. The new content of Theorem 4 is the pointwise form, which gives the liminf. It needs the values of $\xi$ and $\chi$ at one and the same $u$, and so a control of the growth of $\xi$. That control is (5.1), and it comes from the plane-sum bound of Theorem 3.

**Corollary 5.3 (d=3).**''')
r("states $\\chi\\le32\\max(1,\\xi)^{2-\\eta_0}$ with $\\eta_0=10^{-11}$.","states $\\chi\\le32\\max(1,\\xi_2)^{2-\\eta_0}$ with the second-moment length $\\xi_2$ and $\\eta_0=10^{-11}$, and also $\\xi_2\\le\\xi$ for the exponential length $\\xi$ used here. So $\\chi\\le32\\max(1,\\xi)^{2-\\eta_0}$.")
r("By the Fortuin-Kasteleyn representation $\\langle s_0s_x\\rangle'$ is the probability that $0$ and $x$ are connected, and the random cluster measure dominates independent bonds of density $\\tanh(\\tau^2)$.","By the Fortuin-Kasteleyn representation $\\langle s_0s_x\\rangle'$ is the probability that $0$ and $x$ are connected in the random cluster measure with $q=2$ and $p=1-e^{-2\\tau^2}$ on the open sites. This measure dominates independent bonds of density $p/(p+2(1-p))=\\tanh(\\tau^2)$.")
cut("For $\\lambda$ fixed and $r\\to-\\infty$ the law","Hence $\\chi\\ge\\tau^2E",r'''The density $p_1$ tends to $1$ as $r\to-\infty$ with $\lambda$ and $\tau$ fixed: with $w^2=6|r|/\lambda$ the law of $\varphi$ at $J=0$ has density proportional to $\exp(-\frac\lambda{24}(\varphi^2-w^2)^2)$. For $w\ge\max(1,\tau)$ its integral over $|\varphi|<\tau$ is at most $2\tau\exp(-\frac\lambda{24}(w^2-\tau^2)^2)$, and its total integral is at least that over $|\varphi-w|\le1/w$, which is at least $\frac2w\exp(-\frac{9\lambda}{24})$ because there $|\varphi^2-w^2|\le3$. The ratio tends to $0$ as $w\to\infty$. So we first take $\tau$ large and then $-r$ large, and $\epsilon:=1-p_1^2\tanh(\tau^2)$ is as small as we like.

*Percolation.* Work in one coordinate plane. Call an edge good if its bond and both its end sites are open. It is bad with probability $\epsilon$. If the cluster of $0$ in the plane is finite, or if $0$ is closed, a circuit of the dual lattice around $0$ crosses only bad edges. There are at most $n3^n$ circuits of length $n$ around $0$. An edge of the plane shares an end with 6 other edges, so among the $n$ crossed edges there are at least $n/7$ with no common ends, and these are bad independently. So the probability is at most $\sum_{n\ge4}n3^n\epsilon^{n/7}$, which is less than $1$ for small $\epsilon$. The cluster $C(0)$ is then infinite with positive probability. ''')
r("The proof of $\\chi\\le(1+\\xi)^2/J$ from one shift","The unconditional limsup form is a short consequence of known facts (Remark 5.6), and the liminf form is not. The use of (4.3) in (5.1) replaces a longer argument in an earlier version and was suggested by an independent review. The proof of $\\chi\\le(1+\\xi)^2/J$ from one shift")
r("With its $p>1.029$ the number is even larger than $3/5$.","With its $p>1.029$ the number is about $0.6035$, which is larger than $3/5$.")
r("**Open.** For phi^4","**Open.** Only the Ising statements concern the model of block B1. Lattice phi^4 is a different model. For phi^4")
s=S[0]
# order: remark after corollaries
i=s.index("**Remark 5.6"); j=s.index("**Corollary 5.3 (d=3).**",i); rem=s[i:j]; s=s[:i]+s[j:]
k=s.index("## 6. Theorem 5"); s=s[:k]+rem+s[k:]
open('out/proof.md','w').write(s)

S,r,cut=mk('out/verify.py')
r("return 3*(4*d*math.factorial(d)*25**d+1)","return 3*(4*d*math.factorial(d)*20**d+1)")
r("return Fr(1, 16*83**3*Aprime(d))","return Fr(1, 16*Aprime(d))")
cut("    # rational enclosure of e\n","    # four points: two",'''    # printed constants: c_3 >= 3.6e-8, 2c_3 >= 7.2e-8, c_2 >= 3.2e-6
    need(4, Aprime(3) == 1728003 and Aprime(2) == 19203, 'A values')
    need(4, cd(3) >= Fr(36, 10**9) and 2*cd(3) >= Fr(72, 10**9) and cd(2) >= Fr(32, 10**7), 'printed c_d')
    for d in range(2, 7):               # 3(1+4 d d! (5R)^d) <= A'_d X^d for R = 4X, X = 1+xi >= 1
        for X in (Fr(1), Fr(9, 8), Fr(3), Fr(50)):
            need(4, 3*(1+4*d*math.factorial(d)*(20*X)**d) <= Aprime(d)*X**d, 'A step')
    for q in (Fr(k, 17) for k in range(17)): need(4, (1+q)/(1-q) == 2/(1-q)-1, '(4.3) algebra')
''')
r("def pair_ok(P):","def pair_ok(P, th=Fr(1, 2)):")
r("return sum(2*max(dist(P[a], P[b]), dist(P[c], P[d])) >= D for a, b, c, d in pr) >= 2","return sum(max(dist(P[a], P[b]), dist(P[c], P[d])) >= th*D for a, b, c, d in pr) >= 2")
r("    # moment lemma: sum","    need(4, not pair_ok(((0,), (10,), (5,), (5,)), Fr(3, 5)), 'negative control 4 did not fail')\n    # moment lemma: sum")
r("g2 = 0.; ir = 0.; cx = 0.","g2 = 0.; ir = 0.; cx = 0.; lo = 9.; up = 0.")
r("            f = (mu*(1-q)).sum()*2*b;","            aa = q[mu > 1e-12].max(); rat = chi/mu.sum(); lo = min(lo, rat*(1-aa)); up = max(up, rat/(2/(1-aa)-1))\n            need(4, rat*(1-aa) >= 1-1e-9 and rat <= (2/(1-aa)-1)*(1+1e-9), '(4.3)')\n            f = (mu*(1-q)).sum()*2*b;")
r("  exact: 4/83 < 1/(2e)-1/e^2. A_2=30003, A_3=3375003. {cnt} four-point sets. Moment lemma d<=6","  exact: A_2=19203, A_3=1728003, constants of the window step, {cnt} four-point sets, moment lemma d<=6")
r("  c_2 >= 3.6e-12, c_3 >= 3.2e-14 (exact comparison). Negative control: 4/82 fails","  c_2 >= 3.2e-6, c_3 >= 3.6e-8 (exact comparison). Negative control: distance 3D/5 in place of D/2 fails")
r("largest J chi/(1+xi)^2 = {cx:.4f}')","largest J chi/(1+xi)^2 = {cx:.4f}')\n    say(f'  float test of (4.3) on cylinders: smallest (1-a)chi/H(0) = {lo:.4f} (allowed 1), largest chi/H(0) over its upper bound = {up:.4f} (allowed 1)')")
r("    print(f'time {time.time()-T0:.0f} s', file=sys.stderr)\n","")
r("T0 = time.time()\n","")
r("import sys, math, random, itertools, time","import sys, math, random, itertools")
open('out/verify.py','w').write(S[0])
E
python3 -I /tmp/e3.py && cd out && timeout 100 python3 -I verify.py > check_output.txt 2>../runs/v3.err; echo exit $?; tail -14 check_output.txt | cut -c1-230; tail -3 ../runs/v3.err; grep -n "83\|25^d\|slab\|(4\.3)\|4L\|30003\|10^{-1[24]}" proof.md verify.py | cut -c1-150; grep -c ";" proof.md

description:
Back up, install the shorter proof and better constant, rerun the checker

timeout:
120000
````

### TOOL RESULT  2026-12-31T09:33:31

````
Exit code 1
exit 0
CLAIM 2: PASS (cubic inequality for lattice phi^4: tested on chains, block limit of the constant tested)
  exact: prediction lemma on 60 graphs, largest ratio 0.5823. Plane sums, 48 triples, largest H(0)H(n+m)/(H(n)H(m)) = 1.0011 (allowed 2)
  negative control: constant 1 in place of 2 is violated (1.0011 > 1)
CLAIM 3: PASS (q(n+m) <= 2 q(n) q(m): prediction lemma and plane sums exact on instances)
  exact: A_2=19203, A_3=1728003, constants of the window step, 5824 four-point sets, moment lemma d<=6
  c_2 >= 3.2e-6, c_3 >= 3.6e-8 (exact comparison). Negative control: distance 3D/5 in place of D/2 fails
  float test: growth ratio 0.484755 on the chain, 0.6939 on cylinders. Largest 2J(H(0)-H(1)) = 0.6194 and largest J chi/(1+xi)^2 = 0.4376
  float test of (4.3) on cylinders: smallest (1-a)chi/H(0) = 1.1215 (allowed 1), largest chi/H(0) over its upper bound = 1.0000 (allowed 1)
CLAIM 4: PASS (main theorem: explicit constants and finite lemmas exact, analytic lemmas tested)
  float test: field inequality, ratio 0.994395 (chain), 0.999907 (phi^4 site). -h^2 M_hh/M at most 0.8460 (allowed 1.125)
  float test: comparison of Theorem 5 on 120 Ising cases, largest ratio 0.6704, form of Remark 6.3 0.3928, phi^4 site 0.68607
  negative control: 1.1 lambda is violated in the field form (1.0999 > 1)
CLAIM 5: PASS (magnetization comparison: constants exact, inequality tested on examples)
The theorems rest on the written proofs in proof.md. PASS refers to the checks named in each line.
proof.md:199:Suppose $u_c<u_0+\delta$. Let $I$ be the set of $u_1\in[u_0,u_c)$ with $\chi(u_1)\le2\chi_0$. Since $\chi$ is nondecreasing and continuou
proof.md:247:**New.** Theorem 2 with the optimal constant. Theorem 4 for every temperature below criticality, for all $d\ge2$, with explicit constants
verify.py:269:    for q in (Fr(k, 17) for k in range(17)): need(4, (1+q)/(1-q) == 2/(1-q)-1, '(4.3) algebra')
verify.py:316:            need(4, rat*(1-aa) >= 1-1e-9 and rat <= (2/(1-aa)-1)*(1+1e-9), '(4.3)')
verify.py:322:    say(f'  float test of (4.3) on cylinders: smallest (1-a)chi/H(0) = {lo:.4f} (allowed 1), largest chi/H(0) over its upper bound = {up
0
````

## ASSISTANT  2026-12-31T09:33:40

The checker passes with the new constant. Now I'm checking how the edited proof reads, updating the other deliverables, and repeating the public search.

### TOOL CALL Bash  2026-12-31T09:33:57

````
command:
cd /WORK/PC-8200016; (timeout 50 python3 -I /TOOLS/list_issues.py PC-10886 > runs/iss4.txt 2>&1; diff <(grep '^#' /tmp/iss10886.txt) <(grep '^#' runs/iss4.txt) && echo "no new issues") & (timeout 50 python3 -I work/zen.py 'Ising AND "correlation length"' 'Ising AND "critical exponent"' 'Ising AND "lower bound" AND exponent' 2>&1 | grep "2026-12-3\|ERR" | cut -c1-150) & wait
cat > /tmp/w3.py <<'E'
import json,subprocess
def sub(p,L):
    s=open(p).read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:60]); s=s.replace(a,b)
    open(p,'w').write(s)
now=subprocess.run(['date','-u','+%Y-%m-%d %H:%M'],capture_output=True,text=True).stdout.strip()
sub('out/README.md',[
("whether or not the exponents exist.\n","whether or not the exponents exist. Only the Ising statements concern the model of block B1. The phi^4 statements are for a different model.\n\n**Closest earlier result.** #10056, thermal.md, (D1), states a larger number for 3D Ising, nu >= 3/(6-p) with p > 1.029, about 0.6035. It works at criticality and uses the existence of the exponents, which rests there on a large unrefereed archive. The bound here is smaller and needs no such input.\n"),
("c_d = 1/(16 * 83^3 * 3(4 d d! 25^d + 1)), with c_3 >= 3.2e-14 and c_2 >= 3.6e-12","c_d = 1/(48 (4 d d! 20^d + 1)), with c_3 >= 3.6e-8 and c_2 >= 3.2e-6"),
("- **Closest earlier result:** #10056, thermal.md, (D1). It states nu >= 3/(6-p) > 3/5 and a magnetization exponent above 3/10 for 3D Ising. It works at criticality and uses the existence of the exponents, which rests there on a large unrefereed archive.\n",
"- The weaker statement limsup nu >= 3/(d+2) follows in a few lines from the cubic inequality (Wang, (10.2)) and the classical bounds -u4 <= C xi^d chi^2 and chi <= C xi^2 (Remark 5.6). The step to the liminf needs a control of the growth of xi, and this comes from the plane-sum bound of Xu and #10056 (W1).\n- #10056 (D1) also has a magnetization exponent above 3/10 for 3D Ising, under the existence of the exponents.\n"),
])
s=open('out/README.md').read()
i=s.index("New here: the step from"); s=s[:i]+s[i:].replace("New here: the step from the differential inequality to a pointwise bound","New here: the step from the differential inequality to a pointwise bound (and so to the liminf)",1)
open('out/README.md','w').write(s)
r=json.load(open('out/summary.json'))
a=r['result']; assert a.count("3.2 \\cdot 10^{-14}")==1
r['result']=a.replace("3.2 \\cdot 10^{-14}","3.6 \\cdot 10^{-8}")
r['checker_note']="verify.py checks the deletion identities, the constants and the finite lemmas in exact arithmetic and tests the inequalities on Ising and phi^4 examples, with a negative control for each claim. The theorems rest on the written proof in proof.md."
n=r['notes']
n[0]="Method: cubic inequality for the fourth cumulant, Hoelder, and a bootstrap in the temperature. The plane-sum bound shows that the correlation length cannot grow by more than a constant factor while chi does not double."
k=[i for i,x in enumerate(n) if x.startswith("Closest earlier result")][0]
n[k]="Closest earlier result: #10056, thermal.md, (D1), nu >= 3/(6-p) for 3D Ising with p > 1.029, about 0.6035, a larger number. It is derived at criticality and uses the existence of the exponents. New here: a pointwise bound for every temperature below criticality without that input, all d >= 2, explicit constants, and phi^4 at every coupling."
n.insert(k+1,"The limsup form of nu >= 3/(d+2) follows in a few lines from Wang's (10.2) and classical bounds. The new content is the pointwise form, which gives the liminf.")
n.insert(k+2,"Only the Ising statements concern the model of block B1. The phi^4 statements are for a different model.")
t=json.dumps(r); assert ';' not in t and len(r['title'])<=110 and '\\,' not in r['result']
json.dump(r,open('out/summary.json','w'),indent=1,ensure_ascii=False)
open('out/log.md','a').write(f'''- 2026-12-31 09:32. A second report arrived. It found no fatal problem and listed text points. It also suggested a shorter route for the main proof.
- {now}. Main proof (Section 5) shortened along that route. The plane-sum bound gives 1/(1-a) <= chi/H(0) <= 2/(1-a) - 1, so chi <= 2 chi_0 alone controls the correlation length, and the two-slab argument is gone. The constant improves from c_3 >= 3.2e-14 to c_3 >= 3.6e-8, and c_2 >= 3.2e-6.
- {now}. Other points: Remark 5.6 on the limsup form, the larger conditional number of #10056 moved to the top of the README, the second-moment length of #8921 named in Corollary 5.4, full arguments in Lemma 4.0 and remark (d) of Section 4, the model of block B1 named. verify.py adapted to the new constants, with a test of (4.3) and a new negative control. It no longer prints its running time, so check_output.txt is reproduced exactly. All five claims pass. Public issue and Zenodo search repeated, no overlap.
''')
open('notes.md','a').write('\nSecond revision: shorter bootstrap via (4.3), c_d=1/(48(4d d!20^d+1)). Points 2-7 of the second review done, 1 is declared. Old out/ in runs/out_before_review2.\n')
E
python3 -I /tmp/w3.py; cd out; timeout 60 python3 -I verify.py 2>&1 | cmp - check_output.txt && echo same; cat *.md summary.json check_output.txt | grep -c ";"; grep -n -i "slab\|e-14\|83^3\|notes_review.md\|brief\b\|attack" README.md summary.json proof.md log.md sources.md | cut -c1-130; sed -n '158,176p;190,212p' proof.md | cut -c1-900

description:
Repeat the search, update deliverables, verify consistency

timeout:
120000
````

### TOOL RESULT  2026-12-31T09:34:03

````
no new issues
[1]-  Done                    ( timeout 50 python3 -I /TOOLS/list_issues.py PC-10886 > runs/iss4.txt 2>&1; diff <(grep '^#' /tmp/iss10886.txt) <(grep '^#' runs/iss4.txt) && echo "no new issues" )
25797279 2026-12-30 A Unified Exact Solution of the Three-Dimensional Ising Equation of State
25774685 2026-12-30 The effectively long-range regime of critical long-range percolation: equivalent conditions and one-arm asymptotics
25826672 2026-12-31 Working Notes in Mathematics and Statistics
25779467 2026-12-30 The Ising Model: Seven Selected Results and Their Proofs in Outline
25825477 2026-12-31 Quenched complexity in spherical, spiked, SK and Ising 2+p spin glasses: research drafts with certificates
[2]+  Done                    ( timeout 50 python3 -I work/zen.py 'Ising AND "correlation length"' 'Ising AND "critical exponent"' 'Ising AND "lower bound" AND exponent' 2>&1 | grep "2026-12-3\|ERR" | cut -c1-150 )
same
0
summary.json:25:  "D. Demin, Slab thresholds and correlation lengths for the Ising model in dimension three and above, Zenodo 25154
log.md:5:- 2026-12-31 08:45 to 08:54. Went through the deletion induction, the block limit and the slab argument by hand. Changes 
log.md:17:- 2026-12-31 09:33. Main proof (Section 5) shortened along that route. The plane-sum bound gives 1/(1-a) <= chi/H(0) <= 
sources.md:18:- D. Demin, Slab thresholds and correlation lengths for the Ising model in dimension three and above, Zenodo 2515431

**Lemma 4.3 (Theorem 3).** $H(0)H(n+m)\le2H(n)H(m)$ for $n,m\ge1$.

*Proof.* Let $B\subset\mathbb Z^{d-1}$ be a finite box, $\alpha,\gamma>0$, $f=\alpha1_{\{-n\}\times B}+\gamma1_{\{m\}\times B}$, $S=\{0\}\times\mathbb Z^{d-1}$ and $S'\subset S$ finite. Apply Lemma 3.1 with $S'$ in a finite $\Lambda$ and let $\Lambda\uparrow\mathbb Z^d$. The set $\{\ell\ge0,\sum\ell_x=1\}$ on $S'$ is compact and $\langle\ell(\varphi)^2\rangle\ge\sum\ell_x^2G_\Lambda(x,x)$, so the supremum converges. All differences $G-G_{-S'}$ are nonnegative, so on the left we keep only the cross terms:
$$2\alpha\gamma\sum_{y,z\in B}\big[G-G_{-S'}\big]\big((-n,y),(m,z)\big)\ \le\ \sup_{\ell\ge0}\frac{(w,\ell)^2}{(\ell,G_0\ell)},\qquad w=\alpha G_n1_B+\gamma G_m1_B .$$
$G_n$ is convolution with $G((n,\cdot))$ on $\ell^2(\mathbb Z^{d-1})$, with symbol $\hat G_n(k)$. By Lemma 4.2, $|\hat w|^2/\hat G_0\le(\alpha+\gamma)^2\hat G_0|\hat1_B|^2$, and $\hat w=0$ where $\hat G_0=0$. The Cauchy-Schwarz inequality in Fourier space bounds the supremum, for every $S'$, by
$$\int\frac{(\alpha\hat G_n(k)+\gamma\hat G_m(k))^2}{\hat G_0(k)}\,|\hat1_B(k)|^2\frac{dk}{(2\pi)^{d-1}} .\tag{4.2}$$

*Limit $S'\uparrow S$ with $B$ fixed.* Without all edges that touch $S$, the two planes are in different components, and $G_{-S}((-n,y),(m,z))=0$. The edges that touch $S$ but not $S'$ have an end $v\in S\setminus S'$. Switching them on one parameter at a time, (L) and monotonicity give $G_{-S'}(x,x')\le J\sum_{v\in S\setminus S'}\sum_{w\sim v}[G(x-v)G(x'-w)+G(x-w)G(x'-v)]$. This tends to $0$ as $S'\uparrow S$, since $\chi<\infty$. (In phi^4 and Ising the derivative with respect to $J_{vw}$ is $\mathrm{Cov}(\varphi_x\varphi_{x'},\varphi_v\varphi_w)$.) So $2\alpha\gamma\sum_{y,z\in B}G((n+m,z-y))$ is at most (4.2).

*Limit $B\uparrow\mathbb Z^{d-1}$.* Divide by $|B|$. The left side tends to $2\alpha\gamma H(n+m)$. On the right $|\hat1_B|^2/|B|$ is the Fejér kernel, and the other factor is bounded and is continuous at $k=0$, because the symbols are continuous and $\hat G_0(0)=H(0)>0$. So the right side tends to $(\alpha H(n)+\gamma H(m))^2/H(0)$. Take $\alpha=1/H(n)$ and $\gamma=1/H(m)$. $\square$

**Consequences.** (a) $q(2^kn)\le\frac12(2q(n))^{2^k}$, so $a\le(2q(n))^{1/n}$. Since $H(n)\to0$, some $n$ has $2q(n)<1$, so $a<1$ and $0<\xi<\infty$. Moreover $q(n)\ge\frac12a^n$ for $n\ge1$, and $q(0)=1$. With $\frac{1+q}{1-q}=\frac2{1-q}-1$ under the integral of Lemma 4.2, this gives
$$\frac1{1-a}=\frac12+\frac12\sum_{n\in\mathbb Z}a^{|n|}\ \le\ \fra
[... 4067 more characters cut ...]
````

### TOOL CALL Bash  2026-12-31T09:34:08

````
command:
for i in 25826672 25779467; do curl -s -m 25 -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/$i > /tmp/z$i.json & done; wait; python3 -I - <<'E'
import json,re
for i in (25826672,25779467):
    t=re.sub('<[^>]+>','',json.load(open(f'/tmp/z{i}.json'))['metadata']['description'])
    print(i,len(t)); print([x.strip()[:420] for x in re.split(r'(?<=[.;]) ',t) if re.search('Ising|exponent|correlation length',x)][:8])
E

description:
Check two new Zenodo records for overlap
````

### TOOL RESULT  2026-12-31T09:34:09

````
[1]-  Done                    curl -s -m 25 -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/$i > /tmp/z$i.json
[2]+  Done                    curl -s -m 25 -A "Mozilla/5.0 (compatible; generic-research-client)" https://zenodo.org/api/records/$i > /tmp/z$i.json
25826672 183249
["Computer-assisted proof that no positive multiple of Calabi's Kähler–Einstein metric on the tube over a ball comes from an exponential family, or immerses even locally in projective Hilbert space, in any dimension n ≥ 10;", 'For logistic regression with an intercept and one covariate, at doses rational up to shift and scale, the maximum likelihood estimate has a formula valid on an open range of real counts and totals, with roots, exponentials, logarithms, trigonometric functions and indefinite integrals over the data allowed, exactly when there are two distinct doses or three equally spaced ones.', 'Convex functions with a simple cubic variance function, the class that contains the exponential families of that name, correspond one to one, up to affine changes, to commutative associative algebras with a Lorentzian form, a chosen element and a base point, and such a function gives an infinitely divisible family exactly when its Kähler metric has nonpositive holomorphic sectional curvature at every point of its con', 'For the squared norm of a section of a positively curved line bundle on a projective manifold of dimension at least two, the polynomially slow relaxation exponents of continuous-time Langevin sampling are differences of log canonical thresholds of the zero divisor;', 'for the posterior of two Gaussian components with known variance and bounded means fitted to data from one, the relaxation time of the continuous-time Langevin diffusion has, with high probability, an explicit exponent.', 'and for the Ising model with known generic couplings and generic densities, the number of complex solutions for the fields is at least the number of acyclic orientations of the graph, with equality exactly when every block is complete, and at most n! on n vertices, with equality exactly for complete graphs.', 'When k independent copies of the data are compared with one random step in all of them, for the closed neighbourhood walk on a regular graph, the largest mean of the ratio statistic over joint statistics grows at an exact exponential rate given by the Shannon capacity of the graph;', 'For a real analytic loss on a compact surface whose zero set is connected and whose critical points off the zero set all have a negative Hessian direction, the polynomially slow relaxation exponents of continuous-time Langevin sampling are bar lengths of the filtration of the zero set by the local learning coefficient;']
25779467 865
['How long does a magnet remember its initial state, and how long does a weak field take to reverse it? This collection presents seven results from the author&#x27;s Ising preprints, with proof outlines and links to the original papers.', 'Each chapter identifies the regime and inputs for its conclusions, including static hypotheses for the dynamical exponent and conformal scaling results for the anomalous dimension bound.OpenAI Codex assisted with drafting and internal checks.']
````

### TOOL CALL Bash  2026-12-31T09:34:13

````
command:
python3 -I - <<'E'
import json,re
t=re.sub('<[^>]+>','',json.load(open('/tmp/z25826672.json'))['metadata']['description'])
for m in re.finditer(r'Ising|correlation length|critical exponent|susceptib|phi\^?4|φ',t): print(m.start(),t[max(0,m.start()-110):m.start()+130].replace('\n',' '))
E

description:
Search the long record for Ising or critical exponent statements
````

### TOOL RESULT  2026-12-31T09:34:13

````
7068 ertex, the activities are a rational function of the densities exactly when the graph is chordal; and for the Ising model with known generic couplings and generic densities, the number of complex solutions for the fields is at least the num
19124 al to its weight, the pairs form a connected graph, and the ratios of compared weights are at most a constant φ, then an exact draw with probabilities proportional to the weights takes on average order φ² log²n / λ samples for n items, with
19216 t most a constant φ, then an exact draw with probabilities proportional to the weights takes on average order φ² log²n / λ samples for n items, with λ the spectral gap of the law of the pairs; this removes a factor n² from the bound of Fota
32522 s, but at its strictest level this test has worst size 1/n for n units, however long the list, and if a share φ of the re-draws of a full test is left out after looking at the data, the level α can rise to about α+φ(1-α) at any sample size.
32626 share φ of the re-draws of a full test is left out after looking at the data, the level α can rise to about α+φ(1-α) at any sample size. If the volume where a known loss with minimum 0 is at most a behaves like a constant times a^λ times a 
49588 bound up to σ² below 5/9809 L² D² in dimension d ≥ 3, establish a log-free exponent-level phase transition at critical exponent α = 1/2 under σ² = c₀ N⁻²ᵅ L² D² where randomization beats all deterministic predetermined nonnegative schedules
75984  for all p ≥ 3, all real q above p − 1, and all positive β (in a weighted sense when β ≠ 1). For a zero-field Ising model on any finite reduced tree with rational couplings tₑ ≠ 0, ±1 that are p-units, we show via a direct polynomial factor
80514 t superior at most 5.556082. In higher dimensions there are explicit lower bounds for positive rules. For the Ising chain and the Curie--Weiss model we compare polynomials, rational functions and coresets near the Lee--Yang edge. For indepe
112059 th all degrees d the least number is about d²/ln d for large d, and exactly 8 for d = 3. For percolation, the Ising model and every random-cluster model with cluster weight q ≥ 1 on a finite graph, P(i~k)P(j~l) ≤ P(i~j)P(k~l) holds for all 
116005 ive for all finite plane graphs and all edge parameters of the random-cluster model if and only if q = 2, the Ising model; and on every finite connected plane graph the difference between the even-connection probability of 2n boundary point
118231 auge, unique up to a factor, that lasts until the solution becomes infinite, are conserved. For ferromagnetic Ising models without field on finite plane graphs with distinct terminals on the outer face, the inverse of the matrix of correlat
125699 ith the diagonal deleted) visits the open dense set of fully connected boundary correlations of ferromagnetic Ising models without field on at most one interval, while the same flow on the off-diagonal entries of the negative inverse correl
133806 ers and continuous morphisms from (1, ∞) to the nonzero reals at nonnegative real parameters. In a zero-field Ising model with s ≥ 2 separator spins, the matrix of odd Walsh coefficients of single-spin conditional means has sharp rank bound
134356 rior leaves the law unchanged conditional on remaining in the cone with positive probability. In a zero-field Ising model on exactly six spins, all observed, seven edges suffice to make the inverse correlation entry for two nonadjacent spin
181668  and distinguish one and two uniform marginal tests for arbitrary probability convolution on two circles. For Ising models on simple graphs of bounded degree with a linear number of edges, we prove that a linear number of positively reweigh
````

## ASSISTANT  2026-12-31T09:34:15

Done.
